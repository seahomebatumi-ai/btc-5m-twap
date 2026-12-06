#!/usr/bin/env python3
"""The location attestation's reader for KM1 (TZ-71; map section 7 item 238 (4)). Kalshi refuses KM1's key, restricted to
subaccount 1, its GET /api_keys (TZ-64, measured: 403); the attestation it reads there is the account's, which every key
of the account shares (Kalshi's changelog, 2026-08-16). This reader asks it with K2's key - the account's key bound to no
subaccount, which TZ-58 measured reading it - and writes its end where KM1 reads it, once an hour by its timer.

    read       one read: GET /api_keys signed by K2's key; Kalshi's status, the number of keys it listed and its
               api_key_region_expiration_ts - absent where the account never attested - written into
               /var/lib/kalshi-attest/attest.json by a new file renamed over it; exit 0 where Kalshi answered 200,
               4 otherwise, the record written either way
    selftest   every rule of this file on literals, a temporary tree and an in-process stand-in of Kalshi

It places, amends and cancels nothing, reads nothing of the account but its keys' listing, and writes nothing but its
record and its own log. Ed25519, the signature and Kalshi's client are TZ-58's, taken by name from its frozen file beside
this one by that file's SHA-256 - nothing else of it runs. IPv4 alone: every lookup asks AF_INET, every socket is AF_INET,
the audit hook refusing any other. No mode prints the private key, an address, or more of a Key ID than its first eight
characters.

Written for CryptoTZ/TZ-71-km1-v2.md. The TZ is the specification.
"""

import ast
import base64
import builtins
import gzip
import hashlib
import http.client
import json
import os
import re
import resource
import socket
import ssl
import sys
import time
import types
import urllib.parse

if not __debug__:
    sys.stderr.write("kalshi-attest: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "kalshi-attest.py"
SVC = "/root/kalshi-attest-svc"          # this file and TZ-58's frozen file
VAR = "/var/lib/kalshi-attest"           # its record and its log
KEY_DIR = "/etc/kalshi-bot"              # K2's key: ed25519.key, ed25519.pub, key-id - read, never printed
FROZEN = ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07")
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "resolve4", "Conn4", "https", "Reply", "err_of", "json_of",
              "Kalshi", "mask", "said", "UUID_ANY", "HEX_LONG"]
UA = "btc-5m-twap-attest"
K_HOST = "external-api.kalshi.com"
K_PREFIX = "/trade-api/v2"
TIMEOUT_S, READ_MAX, BODY_MAX = 15, 16777216, 67108864
GAP_S, BALANCE_GAP_S, RETRY_429, RETRY_WAIT_S = 0.25, 1.1, 3, 2.0


class Paths:
    def __init__(self, var=VAR, keys=KEY_DIR):
        self.var, self.keys = var, keys
        self.record, self.log = var + "/attest.json", var + "/service.log"
        self.key, self.pub, self.keyid = keys + "/ed25519.key", keys + "/ed25519.pub", keys + "/key-id"


P = Paths()

# ---- the audit hook: this file's scope as a pure function, and the hook that applies it ---------------------------

IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS
HOOK_PATHS = [P]


class GuardError(RuntimeError):
    pass


def _under(p, root):
    return p == root or p.startswith(root + "/")


def _path(p):
    if isinstance(p, bytes):
        p = os.fsdecode(p)
    return os.path.abspath(p) if isinstance(p, str) else None


def policy(mode, event, args, paths=None):
    """None where this file's scope allows the event in this mode; otherwise the reason it is refused. Pure."""
    paths = paths or P
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        return None if fam == socket.AF_INET and mode == "read" else "a socket of family %r in mode %s" % (fam, mode)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if mode == "read" and host == K_HOST else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if mode == "read" and isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from Kalshi's name"
    if event == "subprocess.Popen":
        return "a process in mode %s" % mode
    if event in ("os.listdir", "os.scandir"):
        return None
    writable = (paths.var,) if mode == "read" else (paths.var, "/tmp/kalshi-attest-selftest-")
    if event in CHANGE_EVENTS:
        for a in args[:2]:
            p = _path(a) if isinstance(a, (str, bytes)) else None
            if p is not None and not any(_under(p, w) or p.startswith(w) for w in writable):
                return "%s of %s in mode %s" % (event, p, mode)
            if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                         "shutil.rmtree"):
                break
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        w = bool(set(wmode) & set("wax+")) if isinstance(wmode, str) else isinstance(flags, int) and bool(
            flags & WRITE_FLAGS)
        if w and not any(_under(p, x) or p.startswith(x) for x in writable):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- the frozen file, the key, the record --------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return sha256_bytes(fh.read())


def free_names(tree):
    """The names a module's code reads and never binds, builtins aside. Pure."""
    bound = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            bound.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(n.name)
        elif isinstance(n, ast.arg):
            bound.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            bound.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            bound.update((a.asname or a.name).split(".")[0] for a in n.names)
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return used - bound - set(dir(builtins))


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after
    its bytes are asserted at `sha`; every name they read is one of them or of `env`. Nothing else of the file runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    tree = ast.parse(data, filename=path)
    keep, found = [], []
    for node in tree.body:
        name = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
        if name in names:
            keep.append(node)
            found.append(name)
    assert sorted(found) == sorted(names), "BLOCKED: %s lacks %s" % (path, sorted(set(names) - set(found)))
    mod = ast.Module(body=keep, type_ignores=[])
    free = free_names(mod) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in names})


def frozen(here=None):
    here = here or os.path.dirname(os.path.abspath(__file__))
    return load_frozen(os.path.join(here, FROZEN[0]), FROZEN[1], TZ58_NAMES,
                       {"base64": base64, "gzip": gzip, "hashlib": hashlib, "http": http, "json": json, "os": os,
                        "re": re, "socket": socket, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA,
                        "K_HOST": K_HOST, "K_PREFIX": K_PREFIX, "TIMEOUT_S": TIMEOUT_S, "READ_MAX": READ_MAX,
                        "BODY_MAX": BODY_MAX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                        "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S, "RESOLVED": RESOLVED, "COUNTS": COUNTS})


def read_text(path):
    with open(path, encoding="ascii") as fh:
        return fh.read()


def load_key(K, paths):
    """K2's key: its Key ID, and the private half's seed whose public half is the one on file. Never printed."""
    kid = read_text(paths.keyid).strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % paths.keyid
    st = os.stat(paths.key)
    assert st.st_mode & 0o077 == 0 and st.st_uid == 0, "BLOCKED: %s is not root's alone" % paths.key
    seed = K.seed_of(read_text(paths.key))
    assert K.public_pem(K.ed_public(seed)) == read_text(paths.pub), "BLOCKED: the key's two halves differ"
    return kid, seed


def record_of(status, doc, now):
    """The record KM1 reads (its attest_of): the instant, Kalshi's status, the keys it listed, and the attestation's
    end - None where the field is absent, the account having never attested, or Kalshi did not answer 200. Pure."""
    rec = {"t": round(now, 3), "http": status, "keys": None, "exp": None}
    if status == 200 and isinstance(doc, dict):
        keys = doc.get("api_keys")
        rec["keys"] = len(keys) if isinstance(keys, list) else None
        exp = doc.get("api_key_region_expiration_ts")
        rec["exp"] = exp if isinstance(exp, (int, float)) and not isinstance(exp, bool) else None
    return rec


def write_record(paths, rec):
    """The record into its file by a new file renamed over it, 0600, flushed to the disk."""
    tmp = paths.record + ".new"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, (json.dumps(rec, sort_keys=True) + "\n").encode("utf-8"))
        os.fsync(fd)
    finally:
        os.close(fd)
    os.rename(tmp, paths.record)


def read_once(paths=P, transport=None, clock=time.time, here=None):
    """One read of GET /api_keys by K2's key, its record written. Returns the record."""
    K = frozen(here)
    kid, seed = load_key(K, paths)
    k = K.Kalshi(transport or K.https, kid, seed, clock=clock)
    r = k.call("GET", "/api_keys")
    rec = record_of(r.status, r.doc, clock())
    if r.status != 200:
        rec["said"] = (K.said(r.doc) if r.doc else str(r.err))[:200]
    write_record(paths, rec)
    return rec


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def peak_line():
    return "peak %d bytes; refused %d; lookups %d, requests %d" % (
        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(REFUSED), COUNTS["lookups"], COUNTS["requests"])


def mode_read(paths=P, transport=None, clock=time.time, here=None):
    assert os.path.isdir(paths.var), "BLOCKED: %s absent" % paths.var
    rec = read_once(paths, transport, clock, here)
    out("ATTEST GET /api_keys by K2's key: status %s, %s key(s) listed; the account's attestation %s%s" % (
        rec["http"], rec["keys"], ("ends " + utc(rec["exp"]) + (" (past)" if rec["exp"] < clock() else ""))
        if rec["exp"] is not None else ("absent: never attested" if rec["http"] == 200 else "unread"),
        ("; Kalshi said: " + rec["said"]) if rec.get("said") else ""))
    out("END read; %s" % peak_line())
    return 0 if rec["http"] == 200 else 4

# ---- the self-test --------------------------------------------------------------------------------------------------


def mode_selftest():
    passed = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        passed[0] += 1

    here = os.path.dirname(os.path.abspath(__file__))
    K = frozen(here)
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a",
       "RFC 8032 vector 1, by TZ-58's Ed25519")
    try:
        load_frozen(os.path.join(here, FROZEN[0]), "0" * 64, ["UA"], {})
        refused = False
    except AssertionError:
        refused = True
    ok(refused, "the frozen file at another hash refused")
    # the record: Kalshi's answer as KM1 reads it
    now = 1796200000.0
    ok(record_of(200, {"api_keys": [{}, {}], "api_key_region_expiration_ts": 1796300000}, now) ==
       {"t": now, "http": 200, "keys": 2, "exp": 1796300000}, "an attestation's end")
    ok(record_of(200, {"api_keys": [{}]}, now)["exp"] is None and record_of(403, {"error": {}}, now) ==
       {"t": now, "http": 403, "keys": None, "exp": None} and
       record_of(200, {"api_keys": [], "api_key_region_expiration_ts": True}, now)["exp"] is None,
       "never attested, refused, a field not a number")
    # the policy
    tp = Paths(var="/tmp/kalshi-attest-selftest-x/var", keys="/tmp/kalshi-attest-selftest-x/keys")
    ok(policy("read", "socket.__new__", (None, socket.AF_INET6), tp) is not None and
       policy("read", "socket.__new__", (None, socket.AF_INET), tp) is None and
       policy("selftest", "socket.__new__", (None, socket.AF_INET), tp) is not None, "IPv4 alone, in read alone")
    ok(policy("read", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is None and
       policy("read", "socket.getaddrinfo", ("api.telegram.org", 443, socket.AF_INET), tp) is not None,
       "Kalshi's name alone")
    ok(policy("read", "open", (tp.record, "w", None), tp) is None and
       policy("read", "open", ("/var/lib/km1-bot/state.json", "w", None), tp) is not None and
       policy("read", "open", (tp.key, "r", None), tp) is None and
       policy("read", "subprocess.Popen", ("sh", ["sh"]), tp) is not None, "its writes, its reads, no process")
    # one read against a stand-in of Kalshi: the signature verified, the record written, KM1 reads it
    root = "/tmp/kalshi-attest-selftest-%d" % os.getpid()
    paths = Paths(var=root + "/var", keys=root + "/keys")
    HOOK_PATHS[0] = paths
    seen = []
    kseed = hashlib.sha256(b"btc-5m-twap TZ-71 attest selftest").digest()
    kid = "a77e5700-0000-4000-8000-000000000071"

    def fake(status, doc):
        def transport(method, host, path_qs, headers, body=None, timeout=None):
            h = dict(headers)
            good = K.ed_verify(K.ed_public(kseed), K.pre_sign(h["KALSHI-ACCESS-TIMESTAMP"], method, path_qs),
                               base64.b64decode(h["KALSHI-ACCESS-SIGNATURE"]))
            seen.append((method, host, path_qs, h.get("KALSHI-ACCESS-KEY") == kid and good, h.get("User-Agent")))
            return status, {}, json.dumps(doc).encode("utf-8"), None, 3
        return transport

    try:
        os.makedirs(paths.var, mode=0o700)
        os.makedirs(paths.keys, mode=0o700)
        for p, data in ((paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed)),
                        (paths.pub, K.public_pem(K.ed_public(kseed))), (paths.keyid, kid + "\n")):
            fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            os.write(fd, data.encode("ascii"))
            os.close(fd)
        MODE[0] = "read"
        try:
            rc = mode_read(paths, fake(200, {"api_keys": [{"api_key_id": kid}],
                                             "api_key_region_expiration_ts": int(now) + 86400}),
                           clock=lambda: now, here=here)
            rec = json.load(open(paths.record))
            rc2 = mode_read(paths, fake(403, {"error": {"code": "forbidden", "message": "no", "details": ""}}),
                            clock=lambda: now + 3600, here=here)
            rec2 = json.load(open(paths.record))
        finally:
            MODE[0] = "selftest"
        ok(rc == 0 and rec == {"t": now, "http": 200, "keys": 1, "exp": int(now) + 86400} and
           seen[0][:3] == ("GET", K_HOST, "/trade-api/v2/api_keys") and seen[0][3] is True and seen[0][4] == UA,
           "one signed GET /api_keys by K2's key, its record written")
        ok(rc2 == 4 and rec2["http"] == 403 and rec2["exp"] is None and rec2["t"] == now + 3600 and
           not os.path.exists(paths.record + ".new"), "a refusal recorded, exit 4, nothing left half-written")
        ok(len(seen) == 2 and not REFUSED, "two requests, nothing refused by the hook")
    finally:
        HOOK_PATHS[0] = P
        for d, sub, files in os.walk(root, topdown=False):
            for f in files:
                os.remove(os.path.join(d, f))
            for s in sub:
                os.rmdir(os.path.join(d, s))
        os.rmdir(root)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], peak_line()))
    return 0


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("ATTEST %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    if mode == "read":
        return mode_read()
    if mode == "selftest":
        return mode_selftest()
    out("usage: kalshi-attest.py read|selftest")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
