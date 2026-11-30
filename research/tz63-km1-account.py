#!/usr/bin/env python3
"""TZ-63 - KM1's account on Kalshi: a subaccount of its own funded with the Boss's deposit, KM1's key restricted to
it, the admin key that made them deleted, and K2 reading its own subaccount alone - the instrument of this run.

On the capture host, from /root/tz63-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-63, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files, and TZ-62's tree where its run left it, into the forensic store; an
                      earlier session's directory checked
    selftest          every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi

On the Kalshi host, from /root/tz63-work/engine, under /usr/bin/python3:
    keygen            G-KEYGEN: the admin key and KM1's key, each born here by the kernel's 32 bytes, its private
                      half 0600 and never printed; the admin key's public half printed for the Boss to register
    keyid ID          G-KEYID: the Key ID the Boss sent, read at Kalshi first - I1 it signs as the admin key, read
                      and the broad write, bound to no subaccount; I2 no other key of its name - and only then
                      written into /etc/kalshi-bot/admin/key-id; exit 4 on FAIL, nothing written
    account           G-ACCOUNT, by the admin key: A1 the admin key read and write; A2 the account's usage tier
                      Advanced, by Kalshi's own grant where it is Basic; A3 subaccount 1, made where none is; A4 and
                      A5 KM1's key registered restricted to subaccount 1, read and write::trade; A6 KM1's key reads its
                      subaccount alone; A7 K2's key as it was; exit 4 on FAIL
    fund SINCE        G-FUND, by the admin key, with K2 stopped: the deposits applied since SINCE; their credited sum
                      found as the excess of subaccount 0 over K2's own money, by K2's own functions; that sum moved
                      to subaccount 1 on shard 0, once, by a transfer whose id is written first; subaccount 1 holding
                      it and K2's money reconciled on subaccount 0; exit 4 on FAIL
    admin-delete      G-ADMIN-GONE: the admin key deleted at Kalshi, refused there, absent from the account's keys as
                      K2's key lists them, then its files removed from this host; exit 4 on FAIL

Ed25519 and Kalshi's client are TZ-58's, the transport and K2's ledger, reconciliation and host checks K2's - each
taken by name from its file beside this one, by that file's SHA-256, nothing else of either running (load_frozen).
IPv4 alone on the Kalshi host. No mode prints a private key, an address, or more of a Key ID, a deposit's or a
transfer's id than its first eight characters. No mode places, amends or cancels an order.

Written for CryptoTZ/TZ-63-km1-account.md. The TZ is the specification.
"""

import ast
import base64
import builtins
import collections
import datetime
import hashlib
import http.client
import json
import os
import re
import resource
import shutil
import socket
import ssl
import subprocess
import sys
import time
import types
import urllib.parse
import uuid
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz63: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz63-km1-account.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-30-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 78, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-63-"
OWN_TZ = "CryptoTZ/TZ-63-km1-account.md"
BRANCH = "tz-63-km1-account"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz63-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ("/root/tz62-work",)             # TZ-62's tree on the capture host, where its run left it (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- the Kalshi host: where the keys live, and the account's terms (TZ-63 section 1) -----------------------------

ETC = "/etc/kalshi-bot"                     # K2's key, its Key ID, its bot's token and chat - TZ-58's directory
K2_VAR = "/var/lib/k2-bot"                  # K2's records: of them this file reads state.json alone, in fund
K2_UNIT = "k2-bot.service"
FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "k2": ("k2-bot.py", "176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1")}
FROZEN_DIRS = {"tz58": "research", "k2": "engine"}   # beside this file on the Kalshi host; in the checkout, by folder
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "private_pem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi",
              "mask", "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
K2_NAMES = ["iso_epoch", "fr", "fill_row", "settle_row", "ledger", "recon_reading", "kh_checks", "resolve4", "Conn4",
            "Link", "CENTICENT", "SHARD", "SUB", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "KALSHI_HOST_KEY"]
RECON_TOL = Fr(1, 100)                      # K2's own, engine/k2-bot.py: RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
UA = "btc-5m-twap-tz63"
K_HOST = "external-api.kalshi.com"          # Kalshi's recommended production host (TZ-58 section 1.6)
K_PREFIX = "/trade-api/v2"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1             # K2's pacing: at most 10 requests a second, the balance once a second
RETRY_429, RETRY_WAIT_S = 5, 2.0
ADMIN_NAME, KM1_NAME, K2_NAME = "km1-admin", "km1-stockholm", "k1-stockholm"
KM1_SUB = 1                                 # KM1's subaccount - the first numbered one, made by this run
KM1_SCOPES = ["read", "write::trade"]       # it reads and trades its subaccount; it cannot transfer or manage keys
TIERS_OK = ("advanced", "expert", "premier", "paragon", "prime", "prestige")
SINCE_MIN = 1795996800                      # 2026-11-30T00:00:00Z: a deposit created since is KM1's (TZ-63 section 1.6)
READS, READ_GAP_S = 30, 1.0                 # a read after a write, again until it agrees: K2's bound
DEPOSIT_MIN_CENTS = 1000                    # Kalshi's least deposit, 10 USD: an excess below it is no deposit
FUND_READS, FUND_GAP_S = 360, 30            # G-FUND waits three hours for the deposit, read every 30 s
PEAK_BOUND = 48000000                       # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 115104000                       # MemAvailable at a Kalshi-host mode's start: 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 2147483648 + 100000000         # journald keeps 2G free on the Kalshi host (TZ-58 section 1.4)
MEM_READS, MEM_WAIT_S = 5, 60

# ---- the audit hook: TZ-63 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "fund": ("systemctl",), "selftest": ()}
NET = {"keyid": (K_HOST,), "account": (K_HOST,), "fund": (K_HOST,), "admin-delete": (K_HOST,)}
KEYS_OPENED = {"account": ("admin", "km1"), "fund": ("admin",), "admin-delete": ("admin", "k2"),
               "keygen": ("admin", "km1"), "keyid": ("admin",)}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")


class GuardError(RuntimeError):
    pass


class KPaths:
    """Every path a Kalshi-host mode reads or writes; the self-test builds one over a temporary tree."""

    def __init__(self, etc=ETC, work=WORK, k2var=K2_VAR):
        self.etc, self.work, self.k2var = etc, work, k2var
        self.admin, self.km1 = etc + "/admin", etc + "/km1"
        self.state = k2var + "/state.json"
        self.fund = work + "/fund"

    def key(self, who):
        return {"admin": self.admin + "/ed25519.key", "km1": self.km1 + "/ed25519.key",
                "k2": self.etc + "/ed25519.key"}[who]

    def pub(self, who):
        return {"admin": self.admin + "/ed25519.pub", "km1": self.km1 + "/ed25519.pub",
                "k2": self.etc + "/ed25519.pub"}[who]

    def kid(self, who):
        return {"admin": self.admin + "/key-id", "km1": self.km1 + "/key-id", "k2": self.etc + "/key-id"}[who]


KP = KPaths()
HOOK_KP = [KP]


def _under(p, root):
    return p == root or p.startswith(root + "/")


def _path(p):
    if isinstance(p, bytes):
        p = os.fsdecode(p)
    return os.path.abspath(p) if isinstance(p, str) else None


def _writing(wmode, flags):
    if isinstance(wmode, str):
        return bool(set(wmode) & set("wax+"))
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def _exclusive(wmode, flags):
    if isinstance(wmode, str):
        return "x" in wmode
    return isinstance(flags, int) and bool(flags & os.O_EXCL)


def _write_ok(mode, p, kp, excl):
    """Where a mode may write - by exclusive create where it makes a key's file. Pure."""
    if mode == "selftest":
        return _under(p, WORK) or "/tz63-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    if _under(p, kp.work):
        return True
    if mode == "keygen":
        return (p in (kp.admin, kp.km1) or _under(p, kp.admin) or _under(p, kp.km1)) and (excl or p in (
            kp.admin, kp.km1))
    if mode == "keyid":
        return p == kp.kid("admin") and excl
    if mode == "account":
        return p == kp.kid("km1") and excl
    if mode == "admin-delete":
        return p in (kp.admin, kp.key("admin"), kp.pub("admin"), kp.kid("admin"))
    return False


def policy(mode, event, args, kp=None):
    """None where TZ-63 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    kp = kp or KP
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in ("fund",):
            return None
        if mode not in NET:
            return "a socket in mode %s" % mode
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if isinstance(addr, (str, bytes)) and mode in ("fund",):
            return None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if mode in NET and isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        return "a listing under a capture's or a unit's own tree" if p and any(_under(p, r) for r in PROTECTED) \
            else None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, kp, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        writing = _writing(wmode, flags)
        if p == kp.state and mode in ("fund", "selftest") and not writing:
            return None                  # K2's state, read by fund for its start and B0 alone
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or a unit's own tree"
        for who in ("admin", "km1", "k2"):
            if p == kp.key(who) and not writing and mode != "selftest" and who not in KEYS_OPENED.get(mode, ()):
                return "the %s key opened in mode %s" % (who, mode)
        if writing and not _write_ok(mode, p, kp, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args, HOOK_KP[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers --------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 20):
    h, n = hashlib.sha256(), 0
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def fs_bytes(path):
    st = os.statvfs(path)
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def load_json(path):
    t = read_text(path)
    try:
        return json.loads(t) if t is not None else None
    except ValueError:
        return None


def write_excl(path, data, mode=0o600):
    """A new file of `data`, created exclusively at `mode`, flushed to the disk."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)


def stat_of(path):
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def private_file_ok(path):
    s = stat_of(path)
    return s is not None and s[0] and s[2] & 0o077 == 0 and s[3] == os.getuid()


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def dollars(x):
    """A Fraction of dollars as a fixed-point text, six places. Pure."""
    q = abs(x)
    whole, rest = divmod(q.numerator * 1000000 // q.denominator, 1000000)
    return "%s%d.%06d" % ("-" if x < 0 else "", whole, rest)


def run(argv, timeout=20):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024


def meminfo(text):
    found = {}
    for line in text.split("\n"):
        f = line.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            found[f[0][:-1]] = int(f[1]) * (1024 if len(f) > 2 and f[2] == "kB" else 1)
    return found


def floors(sleep=time.sleep):
    """At a Kalshi-host mode's start: MemAvailable read up to MEM_READS times MEM_WAIT_S apart, the first at or above
    MEM_FLOOR passing; the available bytes of / at or above DISK_FLOOR."""
    for k in range(1, MEM_READS + 1):
        m = meminfo(read_text("/proc/meminfo", "")).get("MemAvailable", 0)
        out("MemAvailable read %d: %d bytes, floor %d" % (k, m, MEM_FLOOR))
        if m >= MEM_FLOOR:
            break
        assert k < MEM_READS, "BLOCKED: MemAvailable below %d at %d reads" % (MEM_FLOOR, MEM_READS)
        sleep(MEM_WAIT_S)
    avail = fs_bytes("/")[1]
    out("available on /: %d bytes, floor %d" % (avail, DISK_FLOOR))
    assert avail >= DISK_FLOOR, "BLOCKED: %d bytes available on /, below %d" % (avail, DISK_FLOOR)

# ---- the frozen files: TZ-58's Ed25519 and client; K2's transport, ledger, reconciliation and host checks --------


def _bound_names(tree):
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            names.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(n.name)
        elif isinstance(n, ast.arg):
            names.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            names.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            names.update((a.asname or a.name).split(".")[0] for a in n.names)
    return names


def free_names(tree):
    """The names a module's code reads and never binds, builtins aside. Pure."""
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return used - _bound_names(tree) - set(dir(builtins))


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at `sha`; every name they read is one of them or of `env`. Nothing else of the file runs."""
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


RULES = {}


def frozen_path(here, key):
    """A frozen file beside this one - the Kalshi host's stage - or in its own folder of the checkout. Pure."""
    name = FROZEN[key][0]
    beside = os.path.join(here, name)
    return beside if os.path.isfile(beside) else os.path.join(os.path.dirname(here), FROZEN_DIRS[key], name)


def frozen(here=None):
    """TZ-58's signing and client, and K2's transport, money and host checks, loaded once from their files."""
    if not RULES:
        here = here or os.path.dirname(os.path.abspath(__file__))
        RULES["k"] = load_frozen(frozen_path(here, "tz58"), FROZEN["tz58"][1], TZ58_NAMES,
                                 {"base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os,
                                  "re": re, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA, "K_HOST": K_HOST,
                                  "K_PREFIX": K_PREFIX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                                  "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
        RULES["2"] = load_frozen(frozen_path(here, "k2"), FROZEN["k2"][1], K2_NAMES,
                                 {"collections": collections, "datetime": datetime, "re": re, "Fr": Fr,
                                  "socket": socket, "ssl": ssl, "http": http, "time": time, "RESOLVED": RESOLVED,
                                  "COUNTS": COUNTS, "TIMEOUT_S": TIMEOUT_S, "RECON_TOL": RECON_TOL, "ETC": ETC})
    return RULES["k"], RULES["2"]

# ---- the readings: pure ---------------------------------------------------------------------------------------------


def number_reading(names, own):
    tz = [n for n in names if n.startswith("CryptoTZ/" + NUMBER)]
    rp = [n for n in names if n.startswith("CryptoReports/" + NUMBER)]
    return tz == [own] and not rp, tz, rp


def refs_reading(text):
    kinds, branch = {}, False
    for ln in text.split("\n"):
        if "\t" not in ln:
            continue
        ref = ln.split("\t", 1)[1].strip()
        branch = branch or ref == "refs/heads/" + BRANCH
        if ref in ("HEAD", "refs/heads/main"):
            k = ref
        elif ref.startswith("refs/heads/tz-"):
            k = "refs/heads/tz-*"
        elif ref.startswith("refs/pull/"):
            k = "refs/pull/*/" + ref.rsplit("/", 1)[1]
        elif ref.startswith("refs/tags/pairbook-streams-") or ref.startswith("refs/tags/rewardbook-streams-"):
            k = ref.split("-streams-", 1)[0] + "-streams-*" + ("^{}" if ref.endswith("^{}") else "")
        else:
            k = ref
        kinds[k] = kinds.get(k, 0) + 1
    return kinds, branch


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text)))


def map_reading(txt):
    """The map's revision, anchors and fingerprint rows as its text holds them. Pure."""
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", txt, re.M)
    return rev, dict(ANCHOR_ROW.findall(txt)), ROW.findall(txt)


def key_of(keys, kid):
    """The one listed key of this id, or None. Pure."""
    found = [x for x in keys or [] if isinstance(x, dict) and x.get("api_key_id") == kid]
    return found[0] if len(found) == 1 else None


def admin_ok(k):
    """A1: the admin key listed, read and write, bound to no subaccount. Pure."""
    return k is not None and {"read", "write"} <= set(k.get("scopes") or []) and k.get("subaccount") is None


def km1_ok(k):
    """A5: KM1's key listed, restricted to subaccount KM1_SUB, read and write::trade alone, Ed25519. Pure."""
    return (k is not None and k.get("subaccount") == KM1_SUB and sorted(k.get("scopes") or []) == sorted(KM1_SCOPES)
            and k.get("key_type") in ("ed25519", None) and k.get("name") == KM1_NAME)


def k2_ok(k):
    """A7: K2's key as TZ-58 made it - read and write::trade, bound to no subaccount. Pure."""
    return (k is not None and k.get("subaccount") is None and "read" in (k.get("scopes") or []) and
            ("write::trade" in (k.get("scopes") or []) or "write" in (k.get("scopes") or [])))


def numbered_subs(rows):
    """The numbered subaccounts a balances read lists, sorted; None where it did not read. Pure."""
    if rows is None:
        return None
    return sorted({r.get("subaccount_number") for r in rows if isinstance(r, dict) and
                   isinstance(r.get("subaccount_number"), int) and r.get("subaccount_number") != 0})


def sub_balance(rows, sub, shard=0):
    """A subaccount's balance on a shard from a balances read, a Fraction; None where it is not listed. Pure."""
    found = [r for r in rows or [] if isinstance(r, dict) and r.get("subaccount_number") == sub and
             r.get("exchange_index") == shard]
    if len(found) != 1 or not isinstance(found[0].get("balance"), str):
        return None
    t = found[0]["balance"]
    return Fr(t) if re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", t) else None


def breakdown(doc):
    """A balance read's breakdown by shard, Fractions. Pure."""
    found = {}
    for x in (doc or {}).get("balance_breakdown") or []:
        if isinstance(x, dict) and isinstance(x.get("balance"), str) and \
                re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", x["balance"]):
            found[x.get("exchange_index")] = Fr(x["balance"])
    return found


def deposits_since(deps, since):
    """(applied, pending) of the deposits created at or after `since`, each in order of its creation. Pure."""
    mine = sorted((d for d in deps or [] if isinstance(d, dict) and isinstance(d.get("created_ts"), (int, float))
                   and d["created_ts"] >= since), key=lambda d: d["created_ts"])
    return [d for d in mine if d.get("status") == "applied"], [d for d in mine if d.get("status") != "applied"]


def credited(applied):
    """The two readings of what the applied deposits credited, in cents: their amounts, and their amounts less their
    fees - Kalshi's Deposit carries both and names neither as the credit. Pure."""
    gross = sum(int(d.get("amount_cents") or 0) for d in applied)
    net = sum(int(d.get("amount_cents") or 0) - int(d.get("fee_cents") or 0) for d in applied)
    return sorted({gross, net})


def fund_match(bal0, b0, led, n, cands, recon):
    """The credited sum the excess of subaccount 0 over K2's money is: the candidate closest to it, where K2's own
    reconciliation reads subaccount 0 less it reconciled; None otherwise, or where two candidates are as close.
    Pure but for K2's recon_reading."""
    if bal0 is None or not cands:
        return None
    excess = bal0 - (b0 - led["out"] + led["back"])
    ranked = sorted(cands, key=lambda c: abs(excess - Fr(c, 100)))
    if len(ranked) > 1 and abs(excess - Fr(ranked[0], 100)) == abs(excess - Fr(ranked[1], 100)):
        return None
    best = ranked[0]
    return best if best > 0 and recon(bal0 - Fr(best, 100), b0, led, n)[0] else None


def keys_after(keys, akid, k2kid, kkid):
    """D3: the admin key absent; K2's and KM1's listed as made. Pure."""
    return key_of(keys, akid) is None and k2_ok(key_of(keys, k2kid)) and km1_ok(key_of(keys, kkid))

# ---- the capture host's modes ---------------------------------------------------------------------------------------


def mode_fingerprint():
    assert is_capture_host(), "BLOCKED: fingerprint runs on the capture host"
    with open(os.path.join(PRIMARY, "SYSTEM-MAP.md"), "rb") as fh:
        raw = fh.read()
    rev, found, rows = map_reading(raw.decode("utf-8"))
    assert rev == [MAP_REVISION], "BLOCKED: map revision %r, required %s" % (rev, MAP_REVISION)
    assert found == ANCHORS, "BLOCKED: anchors %r" % found
    for k, rel in sorted(ANCHOR_FILES.items()):
        h = sha256_file(os.path.join(PRIMARY, rel))[0][:12]
        assert h == ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, ANCHORS[k])
        out("re-derived %s %s sha256[:12] %s equal" % (k, rel, h))
    states = {k: sum(1 for r in rows if r[3] == k) for k in MAP_ROWS}
    assert states == MAP_ROWS and len(rows) == sum(MAP_ROWS.values()), "BLOCKED: rows %r" % states
    for path, lines, nbytes, state, sha in rows:
        if state == "reported":
            continue
        with open(os.path.join(PRIMARY, path), "rb") as fh:
            blob = fh.read()
        got = (blob.count(b"\n"), len(blob), sha256_bytes(blob))
        if state == "frozen":
            want = (int(lines.replace(",", "")), int(nbytes.replace(",", "")), sha)
            assert got == want, "BLOCKED: frozen row %s: %r, the map %r" % (path, got, want)
        out("%-48s %6d lines %8d bytes %s %s%s" % (path, got[0], got[1], got[2], state,
                                                  " equal" if state == "frozen" else ""))
    out("SYSTEM-MAP.md %d lines %d bytes sha256 %s" % (raw.count(b"\n"), len(raw), sha256_bytes(raw)))
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, 4 re-derived; rows %d: frozen %d of %d equal, tracked %d, "
        "reported %d" % (MAP_REVISION, len(rows), states["frozen"], MAP_ROWS["frozen"], states["tracked"],
                         states["reported"]))
    return 0


def mode_number():
    assert is_capture_host(), "BLOCKED: number runs on the capture host"
    names = git("ls-tree", "--name-only", "origin/main", "--", "CryptoTZ/", "CryptoReports/").split("\n")
    ok, tz, rp = number_reading(names, OWN_TZ)
    out("origin/main %s: %d paths under CryptoTZ/ and CryptoReports/; of the number %s: %s and %s" % (
        git("rev-parse", "origin/main"), len(names), NUMBER, tz, rp))
    out("NUMBER %s" % ("PASS - 2 of 2" if ok else "FAIL"))
    assert ok, "BLOCKED: of the number %s, CryptoTZ/ holds %s and CryptoReports/ %s" % (NUMBER, tz, rp)
    return 0


def mode_refs():
    assert is_capture_host(), "BLOCKED: refs runs on the capture host"
    text = git("ls-remote", "origin")
    kinds, branch = refs_reading(text)
    for ln in text.split("\n"):
        if ln.endswith("\tHEAD") or ln.endswith("\trefs/heads/main"):
            out("REF %s" % ln)
    for k in sorted(kinds):
        out("REFS %-40s %d" % (k, kinds[k]))
    out("REFS %d lines; refs/heads/%s %s" % (sum(kinds.values()), BRANCH, "PRESENT" if branch else "absent"))
    assert not branch, "BLOCKED: refs/heads/%s exists on origin already" % BRANCH
    return 0


def mode_methods(label):
    """The authentication methods the Kalshi host's sshd offers root, read from outside by one connection that offers
    no key and can answer no prompt. Of ssh's text, which carries the address, nothing is printed but the methods."""
    assert label in ("before", "after"), "methods takes before or after"
    assert is_capture_host(), "BLOCKED: methods runs on the capture host"
    try:
        rc, so, se = run(["ssh", "-T", "-v", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o",
                          "PubkeyAuthentication=no", "-o", "PreferredAuthentications=password,keyboard-interactive",
                          "-o", "NumberOfPasswordPrompts=0", ALIAS, "true"], timeout=60)
    except subprocess.TimeoutExpired:
        rc, so, se = None, "", ""
    found = methods_of(so + "\n" + se)
    out("METHODS %s: the methods the Kalshi host's sshd offers root, from outside: %s; ssh exit %s" % (
        label, found, "none, past 60 s" if rc is None else rc))
    if label == "before":
        return 0
    ok = found == METHODS_ONLY
    out("G-SSH %s alone, from outside: %s" % (",".join(METHODS_ONLY), "PASS" if ok else "FAIL"))
    return 0 if ok else 4


def proc_start_times():
    with open("/proc/stat", encoding="utf-8") as fh:
        btime = int([ln for ln in fh.read().split("\n") if ln.startswith("btime ")][0].split()[1])
    hz = os.sysconf("SC_CLK_TCK")
    found = []
    for pid in sorted((p for p in os.listdir("/proc") if p.isdigit()), key=int):
        try:
            with open("/proc/%s/cmdline" % pid, "rb") as fh:
                argv = fh.read().split(b"\0")
            with open("/proc/%s/stat" % pid, encoding="utf-8") as fh:
                fields = fh.read().rsplit(")", 1)[1].split()
        except OSError:
            continue
        a0 = argv[0].decode("utf-8", "replace") if argv else ""
        if a0 == "claude" or a0.endswith("/claude.exe"):
            found.append((int(pid), btime + int(fields[19]) / hz, a0))
    return found


def birth(path):
    rc, so, se = run(["stat", "-c", "%W", path])
    assert rc == 0, se
    return int(so.strip())


def mode_scratch(own):
    assert is_capture_host(), "BLOCKED: scratch runs on the capture host"
    parent = os.path.dirname(own)
    procs = proc_start_times()
    for pid, t, a0 in procs:
        out("running %d started %s %s" % (pid, utc(t), a0))
    for name in sorted(os.listdir(parent)):
        path = os.path.join(parent, name)
        if path == own or not UUID.fullmatch(name) or not os.path.isdir(path):
            continue
        b = birth(path)
        owner = [pid for pid, t, _a in procs if t - 1 <= b <= t + LIVE_S]
        out("%s born %s: %s" % (name, utc(b), ("live, process %s" % owner) if owner else "earlier"))
    return 0


def reclaimable(tree):
    if tree in (WORK,) + EARLIER:
        return True
    return (tree.startswith("/tmp/") and os.path.isdir(tree) and not os.path.islink(tree)
            and UUID.fullmatch(os.path.basename(tree)) is not None
            and "btc-5m-twap" in os.path.basename(os.path.dirname(tree)))


def pristine(tree):
    rc, so, _se = run(["git", "-C", tree, "status", "--porcelain", "--ignored"])
    assert rc == 0 and so == "", "reclaim: %s holds %r" % (tree, so[:400])
    head, up = git("rev-parse", "HEAD", tree=tree), git("rev-parse", "@{u}", tree=tree)
    assert up == head, "reclaim: %s is at %s, its upstream at %s" % (tree, head, up)
    out("reclaim: %s skipped: no file but its HEAD's, and HEAD %s is its upstream's" % (tree, head))


def tree_count(root):
    return sum(len(f) for _d, _s, f in os.walk(root))


def copy_tree(tree, store, skip, floor, avail=lambda p: fs_bytes(p)[1]):
    """Every file under `tree` but those under `skip` into `store` by exclusive create, named by the tree's name and
    its path; each checked by its SHA-256. Returns (considered, copied, held)."""
    considered = copied = held = 0
    for dirpath, dirnames, filenames in os.walk(tree):
        dirnames[:] = sorted(d for d in dirnames if os.path.join(dirpath, d) not in skip)
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            considered += 1
            rel = os.path.relpath(path, tree)
            h = sha256_file(path)[0]
            dest = os.path.join(store, os.path.basename(tree) + "--" + rel.replace("/", "--"))
            if os.path.exists(dest):
                assert sha256_file(dest)[0] == h, "reclaim: %s exists with another sha256" % dest
                held += 1
                out("R held   %s %s" % (h, dest))
                continue
            size = os.path.getsize(path)
            assert avail(store) - size >= floor, "BLOCKED: reclaim: %d bytes available, %s is %d" % (
                avail(store), path, size)
            with open(path, "rb") as src, open(dest, "xb") as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
            assert sha256_file(dest)[0] == h, "reclaim: %s did not copy whole" % dest
            copied += 1
            out("R copied %s %s" % (h, dest))
    return considered, copied, held


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked - and TZ-62's the same way, where left; an earlier session's directory checked
    reclaimable and not live."""
    assert is_capture_host(), "BLOCKED: reclaim runs on the capture host"
    assert trees and all(reclaimable(t) for t in trees), "reclaim: %r" % (trees,)
    procs = proc_start_times()
    for t in trees:
        if t not in (WORK,) + EARLIER:
            b = birth(t)
            owner = [p for p, s, _a in procs if s - 1 <= b <= s + LIVE_S]
            assert not owner, "reclaim: %s belongs to the running process %s" % (t, owner)
    before = tree_count(FORENSICS)
    considered = copied = held = 0
    for tree in trees:
        if tree not in (WORK,) + EARLIER:
            out("reclaim: %s, an earlier session's directory of %d files: nothing of it is kept" % (
                tree, tree_count(tree)))
            continue
        wt, tmp = tree + "/wt", tree + "/selftest-tmp"
        if os.path.isdir(wt):
            pristine(wt)
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), RECLAIM_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host: identity, keys and a client ---------------------------------------------------------------


def host_keys(directory="/etc/ssh"):
    K, _T = frozen()
    found = []
    for name in sorted(os.listdir(directory) if os.path.isdir(directory) else ()):
        if name.startswith("ssh_host_") and name.endswith("_key.pub"):
            found += K.key_fingerprints(read_text(os.path.join(directory, name), ""))
    return found


def assert_kalshi_host():
    """KH by K2's own kh_checks: the Kalshi host and no other."""
    K, T = frozen()
    checks = T.kh_checks(socket.gethostname().strip().split(".")[0], K.os_release(read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(CAPTURE_MARK), os.path.exists(PRIMARY)],
                         host_keys(), os.path.isdir(ETC))
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    assert all(checks.values()), "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]


def load_key(kp, who):
    """(Key ID, seed) of a key of this host's: its id a UUID, its private file 0600, its two halves agreeing."""
    K, _T = frozen()
    kid = (read_text(kp.kid(who), "") or "").strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % kp.kid(who)
    assert private_file_ok(kp.key(who)), "BLOCKED: %s: %s" % (kp.key(who), stat_of(kp.key(who)))
    seed = K.seed_of(read_text(kp.key(who)))
    assert K.public_pem(K.ed_public(seed)) == read_text(kp.pub(who)), "BLOCKED: the %s key's halves differ" % who
    return kid, seed


def client(kp, who, link, clock=time.time, sleep=time.sleep):
    K, _T = frozen()
    kid, seed = load_key(kp, who)
    return K.Kalshi(link, kid, seed, clock=clock, sleep=sleep), kid


def pages(c, path, query, key, cap=50):
    """Every item of a cursored read, at most `cap` pages; None where a page does not read."""
    found, cursor = [], ""
    for _n in range(cap):
        q = dict(query)
        if cursor:
            q["cursor"] = cursor
        r = c.call("GET", path, query=q)
        if r.status != 200 or not isinstance(r.doc, dict):
            return None
        found += [x for x in r.doc.get(key) or [] if isinstance(x, dict)]
        cursor = r.doc.get("cursor") or ""
        if not cursor:
            return found
    return None


def said_of(r):
    K, _T = frozen()
    return K.said(r.doc) if r.doc is not None else (r.err or "")


def print_checks(name, checks):
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("%s %s: %d of %d" % (name, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return ok

# ---- the Kalshi host's flows ----------------------------------------------------------------------------------------


def keygen_flow(kp, urandom=os.urandom):
    """G-KEYGEN: the admin key and KM1's, each born here by the kernel's 32 bytes - its directory 0700, its two files
    0600 by exclusive create, its private file read back to the same public half, its signature verified and one bit
    changed refused. Returns (checks, the admin key's public PEM, the two keys' public DER SHA-256)."""
    K, _T = frozen()
    for d in (kp.admin, kp.km1):
        assert not os.path.exists(d), "BLOCKED: %s exists: no key is ever made over another" % d
    checks, pems, ders = collections.OrderedDict(), {}, {}
    for who, d in (("admin", kp.admin), ("km1", kp.km1)):
        os.mkdir(d, 0o700)
        os.chmod(d, 0o700)
        seed = urandom(32)
        pub = K.ed_public(seed)
        write_excl(kp.key(who), K.private_pem(seed).encode("ascii"))
        write_excl(kp.pub(who), K.public_pem(pub).encode("ascii"))
        st, me = os.stat(d), os.getuid()
        checks["%s a its directory 0700 and both files 0600, this user's" % who] = (
            (st.st_mode & 0o7777, st.st_uid) == (0o700, me) and stat_of(kp.key(who))[2:] == (0o600, me)
            and stat_of(kp.pub(who))[2:] == (0o600, me))
        back = K.seed_of(read_text(kp.key(who)))
        checks["%s b its private file read back to the same public half" % who] = (
            back == seed and K.public_pem(K.ed_public(back)) == read_text(kp.pub(who)))
        msg = b"TZ-63 G-KEYGEN " + who.encode("ascii")
        sig = K.ed_sign(seed, msg)
        checks["%s c its signature verified, one bit changed refused" % who] = (
            K.ed_verify(pub, msg, sig) and not K.ed_verify(pub, msg, bytes([sig[0] ^ 1]) + sig[1:]))
        pems[who] = K.public_pem(pub)
        ders[who] = sha256_bytes(K.SPKI_PREFIX + pub)
    return checks, pems["admin"], ders


def account_flow(kp, link, clock=time.time, sleep=time.sleep):
    """G-ACCOUNT, A1 to A7, by the admin key - each step reading first what it would make, so that a second run
    makes nothing twice. Returns (checks, facts)."""
    K, _T = frozen()
    a, akid = client(kp, "admin", link, clock, sleep)
    checks, facts = collections.OrderedDict(), {}
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    me = key_of(keys, akid)
    facts["admin"] = {"status": r.status, "scopes": sorted(me.get("scopes") or []) if me else None,
                      "subaccount": me.get("subaccount") if me else "absent"}
    checks["A1 the admin key listed, read and write, bound to no subaccount"] = admin_ok(me)
    if not checks["A1 the admin key listed, read and write, bound to no subaccount"]:
        return checks, facts
    # A2 the usage tier: Advanced or above, by Kalshi's own permanent grant where it is Basic
    lim = a.call("GET", "/account/limits")
    tier0 = lim.doc.get("usage_tier") if lim.status == 200 and isinstance(lim.doc, dict) else None
    up = None
    if tier0 not in TIERS_OK:
        u = a.call("POST", "/account/api_usage_level/upgrade", body={})
        up = (u.status, said_of(u) if u.status != 201 else "")
        lim = a.call("GET", "/account/limits")
    tier = lim.doc.get("usage_tier") if lim.status == 200 and isinstance(lim.doc, dict) else None
    facts["tier"] = {"before": tier0, "upgrade": up, "after": tier,
                     "grants": (lim.doc or {}).get("grants") if isinstance(lim.doc, dict) else None}
    checks["A2 the account's usage tier Advanced or above"] = tier in TIERS_OK
    if not checks["A2 the account's usage tier Advanced or above"]:
        return checks, facts
    # A3 subaccount 1: made where no numbered subaccount is
    rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
    before = numbered_subs(rows)
    made = None
    if before == []:
        c = a.call("POST", "/portfolio/subaccounts", body={})
        made = (c.status, (c.doc or {}).get("subaccount_number") if isinstance(c.doc, dict) else said_of(c))
    after = before
    for _n in range(READS):
        rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
        after = numbered_subs(rows)
        if after == [KM1_SUB]:
            break
        sleep(READ_GAP_S)
    facts["subaccounts"] = {"before": before, "made": made, "after": after,
                            "km1 balance": None if rows is None else str(sub_balance(rows, KM1_SUB))}
    checks["A3 subaccount 1 exists, and no other numbered subaccount"] = (
        (after == [KM1_SUB] and (made is None or made == (201, KM1_SUB))) or
        (after == [] and made == (201, KM1_SUB)))        # a pair Kalshi lists only once it is funded
    if not checks["A3 subaccount 1 exists, and no other numbered subaccount"]:
        return checks, facts
    # A4 KM1's key: registered by its public half, restricted to subaccount 1, read and write::trade
    kkid, how = (read_text(kp.kid("km1"), "") or "").strip() or None, "kept"
    if kkid is None:
        c = a.call("POST", "/api_keys", body={"name": KM1_NAME, "public_key": read_text(kp.pub("km1")),
                                              "scopes": KM1_SCOPES, "subaccount": KM1_SUB})
        how = "%s %s" % (c.status, "" if c.status == 201 else said_of(c))
        if c.status == 201 and isinstance(c.doc, dict):
            kkid = c.doc.get("api_key_id")
        elif c.status == 0 or c.status >= 500:
            r = a.call("GET", "/api_keys")
            named = [x for x in (r.doc or {}).get("api_keys") or [] if isinstance(x, dict) and
                     x.get("name") == KM1_NAME and x.get("subaccount") == KM1_SUB] if r.status == 200 else []
            kkid = named[0].get("api_key_id") if len(named) == 1 else None
            how += "; looked up by its name: %d found" % len(named)
        if isinstance(kkid, str) and K.UUID_ANY.fullmatch(kkid):
            write_excl(kp.kid("km1"), (kkid + "\n").encode("ascii"))
        else:
            kkid = None
    facts["km1 key"] = {"id": K.mask(kkid), "how": how}
    checks["A4 KM1's key registered, its Key ID written"] = kkid is not None and os.path.isfile(kp.kid("km1"))
    if kkid is None:
        return checks, facts
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    kx = key_of(keys, kkid)
    facts["km1 listed"] = None if kx is None else {x: kx.get(x) for x in ("name", "scopes", "subaccount", "key_type")}
    checks["A5 KM1's key listed: subaccount 1, read and write::trade alone, Ed25519"] = km1_ok(kx)
    # A6 KM1's key reads its own subaccount and no other
    m, _kid = client(kp, "km1", link, clock, sleep)
    b1 = m.call("GET", "/portfolio/balance")
    s1 = m.call("GET", "/portfolio/subaccounts/balances")
    b0 = m.call("GET", "/portfolio/balance", query={"subaccount": 0})
    s1subs = sorted({x.get("subaccount_number") for x in (s1.doc or {}).get("subaccount_balances") or []
                     if isinstance(x, dict)}) if s1.status == 200 and isinstance(s1.doc, dict) else None
    facts["km1 reads"] = {"balance": (b1.status, {k: str(v) for k, v in breakdown(b1.doc).items()}
                                      if b1.status == 200 else said_of(b1)),
                          "subaccounts": (s1.status, s1subs), "subaccount 0": (b0.status, said_of(b0))}
    a6 = "A6 KM1's key reads its subaccount alone: its balance, no subaccount's balances but 1's, subaccount 0 refused"
    checks[a6] = (b1.status == 200 and s1subs is not None and set(s1subs) <= {KM1_SUB} and 400 <= b0.status < 500 and
                  b0.status != 429)
    if not (km1_ok(kx) and checks[a6]):
        d = a.call("DELETE", "/api_keys/" + kkid)
        facts["km1 deleted"] = (d.status, "" if d.status in (200, 204) else said_of(d))
        out("KM1's key not as made: deleted at Kalshi by the admin key, %s" % (facts["km1 deleted"],))
    # A7 K2's key, as it was
    k2kid = (read_text(kp.kid("k2"), "") or "").strip()
    kk = key_of(keys, k2kid)
    facts["k2 listed"] = None if kk is None else {x: kk.get(x) for x in ("name", "scopes", "subaccount", "key_type")}
    checks["A7 K2's key listed as TZ-58 made it, bound to no subaccount"] = k2_ok(kk)
    net = a.call("GET", "/portfolio/subaccounts/netting")
    facts["netting"] = (net.status, (net.doc if net.status == 200 else said_of(net)))
    return checks, facts


def k2_money(c, kp):
    """K2's money on subaccount 0 by K2's own functions over the venue's records read naming subaccount 0: (B0, its
    fills, its settlements, its ledger, the record count); None where a read did not read."""
    _K, T = frozen()
    st = load_json(kp.state) or {}
    assert isinstance(st.get("start_ts"), int) and isinstance(st.get("b0"), str), "BLOCKED: no state of K2's"
    start = st["start_ts"]
    fs = pages(c, "/portfolio/fills", {"min_ts": start - 60, "limit": 1000, "subaccount": T.SUB}, "fills")
    ss = pages(c, "/portfolio/settlements", {"min_ts": start - 60, "limit": 1000, "subaccount": T.SUB}, "settlements")
    if fs is None or ss is None:
        return None
    fills, settles = {}, {}
    for f in fs:
        row = T.fill_row(f)
        assert row is not None, "BLOCKED: a fill on subaccount 0 K2's rules cannot read"
        fills[row["id"]] = row
    for s in ss:
        row = T.settle_row(s)
        assert row is not None, "BLOCKED: a settlement on subaccount 0 K2's rules cannot read"
        settles[row["ticker"]] = row
    return Fr(st["b0"]), fills, settles, T.ledger(fills, settles), len(fills) + len(settles)


def sub0_shard0(c):
    r = c.call("GET", "/portfolio/balance", query={"subaccount": 0})
    return breakdown(r.doc) if r.status == 200 and isinstance(r.doc, dict) else None


def k2_active():
    rc, so, _se = run(["systemctl", "show", K2_UNIT, "-p", "ActiveState", "--value"])
    return so.strip()


def fund_flow(kp, link, since, clock=time.time, sleep=time.sleep, reads=FUND_READS, gap=FUND_GAP_S,
              k2_state=k2_active):
    """G-FUND, F0 to F6, by the admin key. Returns (checks, facts)."""
    K, T = frozen()
    a, _akid = client(kp, "admin", link, clock, sleep)
    checks, facts = collections.OrderedDict(), {}
    state = k2_state()
    facts["k2 unit"] = state
    checks["F0 K2's unit not active"] = state not in ("active", "activating", "reloading", "deactivating")
    if not checks["F0 K2's unit not active"]:
        return checks, facts
    target, asked, last, unread, steady = None, False, {}, 0, None
    for i in range(1, reads + 1):
        deps = pages(a, "/portfolio/deposits", {"limit": 100}, "deposits")
        unread = unread + 1 if deps is None else 0
        applied, pending = deposits_since(deps, since)
        for d in applied + pending:
            line = "%s %s %s %s cents, fee %s, created %s, finalized %s" % (
                K.mask(d.get("id")), d.get("status"), d.get("type"), d.get("amount_cents"), d.get("fee_cents"),
                utc(d["created_ts"]), utc(d["finalized_ts"]) if isinstance(d.get("finalized_ts"), (int, float))
                else "-")
            if line != last.get(d.get("id")):
                out("DEPOSIT %s" % line)
                last[d.get("id")] = line
        if deps is None and unread >= 2:
            m = k2_money(a, kp)
            bd = sub0_shard0(a)
            if m is not None and bd is not None and bd.get(0) is not None:
                b0, _f, _s, led, n = m
                excess = bd[0] - (b0 - led["out"] + led["back"])
                cents = round(excess * 100) if excess > 0 else 0
                out("FUND read %d: the deposits do not read, %d reads running; the excess on shard 0 %s" % (
                    i, unread, dollars(excess)))
                if not asked:
                    out("ASK the Boss: deposit now - USDC, on the network he used on 2026-11-29; read every %d s for "
                        "%d s" % (gap, gap * reads))
                    asked = True
                if cents >= DEPOSIT_MIN_CENTS and steady == cents and T.recon_reading(
                        bd[0] - Fr(cents, 100), b0, led, n)[0]:
                    target = cents
                    facts["match"] = {"applied": None, "credited": None, "excess": dollars(excess), "read": i}
                    out("FUND the excess itself, %d cents, steady over two reads: the credited sum" % cents)
                    break
                steady = cents
        elif deps is None:
            out("FUND read %d: the deposits did not read" % i)
        elif not applied:
            if not asked:
                out("ASK the Boss: deposit now - USDC, on the network he used on 2026-11-29; read every %d s for %d "
                    "s" % (gap, gap * reads))
                asked = True
        else:
            m1 = k2_money(a, kp)
            bd = sub0_shard0(a)
            m2 = k2_money(a, kp)
            if m1 is None or m2 is None or bd is None or (m1[1], m1[2]) != (m2[1], m2[2]):
                out("FUND read %d: K2's records moved, or did not read, between two reads; read again" % i)
            else:
                b0, _f, _s, led, n = m2
                cands = credited(applied)
                bal0 = bd.get(0)
                t = fund_match(bal0, b0, led, n, cands, T.recon_reading)
                excess = None if bal0 is None else bal0 - (b0 - led["out"] + led["back"])
                out("FUND read %d: %d applied since %s, credited %s cents; subaccount 0 by shard %s; K2's money "
                    "B0 %s out %s back %s; the excess on shard 0 %s; %s" % (
                        i, len(applied), utc(since), cands, {k: dollars(v) for k, v in sorted(bd.items())},
                        dollars(b0), dollars(led["out"]), dollars(led["back"]),
                        "unread" if excess is None else dollars(excess),
                        "the credited sum %d cents" % t if t else "no candidate reconciles"))
                other = [k for k, v in bd.items() if k != 0 and any(abs(v - Fr(c, 100)) <= RECON_TOL for c in cands)]
                if other:
                    out("DEPOSIT on shard %s, not shard 0: the Boss moves it to Default (index 0) in Kalshi's Exchange "
                        "Indexes settings" % other)
                facts["match"] = {"applied": len(applied), "credited": cands, "excess": None if excess is None
                                  else dollars(excess), "read": i}
                if t:
                    target = t
                    break
        if i < reads:
            sleep(gap)
    checks["F1 a deposit applied since %s, its credited sum the excess of subaccount 0 over K2's money" %
           utc(since)] = target is not None
    if target is None:
        return checks, facts
    # the transfer, once: its id written before it is sent, the same id sent again where its answer was lost
    os.makedirs(kp.fund, mode=0o700, exist_ok=True)
    tid_path = kp.fund + "/transfer-id"
    if os.path.exists(tid_path):
        tid = (read_text(tid_path) or "").strip()
    else:
        tid = str(uuid.uuid4())
        write_excl(tid_path, (tid + "\n").encode("ascii"))
    body = {"client_transfer_id": tid, "from_subaccount": 0, "to_subaccount": KM1_SUB, "amount_cents": target,
            "exchange_index": 0}
    answers = []
    for _n in range(3):
        r = a.call("POST", "/portfolio/subaccounts/transfer", body=body)
        answers.append(r.status)
        if r.status in (200, 201, 409):
            break
        if r.status != 0 and r.status < 500:
            break
        sleep(READ_GAP_S)
    facts["transfer"] = {"id": K.mask(tid), "cents": target, "answers": answers}
    out("TRANSFER %s cents from subaccount 0 to %d on shard 0, id %s: answers %s" % (target, KM1_SUB, K.mask(tid),
                                                                                    answers))
    checks["F2 the transfer answered 200, or 409 for this id sent before"] = bool(answers) and answers[-1] in (
        200, 201, 409)
    # the balances read until subaccount 1 holds the sum and K2's money reconciles on subaccount 0
    s1, rec, nread = None, None, None
    for n in range(1, READS + 1):
        rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
        s1 = sub_balance(rows, KM1_SUB)
        m = k2_money(a, kp)
        bd = sub0_shard0(a)
        if m is not None and bd is not None:
            b0, _f, _s, led, cnt = m
            rec = T.recon_reading(bd.get(0), b0, led, cnt)
        if s1 == Fr(target, 100) and rec is not None and rec[0]:
            nread = n
            break
        sleep(READ_GAP_S)
    facts["after"] = {"subaccount 1": None if s1 is None else dollars(s1),
                      "k2 diff": None if rec is None or rec[1] is None else dollars(rec[1]), "read": nread}
    checks["F3 subaccount 1 holds the credited sum on shard 0"] = s1 == Fr(target, 100)
    checks["F4 K2's money reconciles on subaccount 0, by K2's own reconciliation"] = rec is not None and rec[0] is True
    tr = pages(a, "/portfolio/subaccounts/transfers", {"limit": 100}, "transfers", cap=1)
    mine = [x for x in tr or [] if x.get("from_subaccount") == 0 and x.get("to_subaccount") == KM1_SUB and
            x.get("amount_cents") == target and (x.get("created_ts") or 0) >= since]
    facts["transfers listed"] = None if tr is None else len(mine)
    checks["F5 the transfer listed once among the account's transfers"] = len(mine) == 1
    return checks, facts


def delete_flow(kp, link, clock=time.time, sleep=time.sleep):
    """G-ADMIN-GONE, D1 to D4: the admin key deleted at Kalshi and refused there, absent from the account's keys as
    K2's key lists them, then its three files removed. Returns (checks, facts)."""
    K, _T = frozen()
    checks, facts = collections.OrderedDict(), {}
    a, akid = client(kp, "admin", link, clock, sleep)
    d = a.call("DELETE", "/api_keys/" + akid)
    facts["delete"] = (d.status, "" if d.status in (200, 204) else said_of(d))
    checks["D1 the admin key's deletion answered 204, or the key gone already"] = d.status in (200, 204, 401, 404)
    gone = None
    for n in range(1, READS + 1):
        r = a.call("GET", "/api_keys")
        if r.status == 401:
            gone = n
            break
        sleep(READ_GAP_S)
    facts["refused at read"] = gone
    checks["D2 a request signed by the admin key refused, 401"] = gone is not None
    k2, k2kid = client(kp, "k2", link, clock, sleep)
    r = k2.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    kkid = (read_text(kp.kid("km1"), "") or "").strip()
    facts["keys"] = None if keys is None else [
        {"id": K.mask(x.get("api_key_id")), "name": x.get("name"), "scopes": x.get("scopes"),
         "subaccount": x.get("subaccount")} for x in keys]
    checks["D3 the account's keys as K2's key lists them: K2's and KM1's as made, none of the admin's id, name"] = (
        keys is not None and keys_after(keys, akid, k2kid, kkid) and
        not [x for x in keys if isinstance(x, dict) and x.get("name") == ADMIN_NAME])
    for p in (kp.key("admin"), kp.pub("admin"), kp.kid("admin")):
        if os.path.exists(p):
            os.remove(p)
    if os.path.isdir(kp.admin):
        os.rmdir(kp.admin)
    checks["D4 the admin key's files removed from this host"] = not os.path.exists(kp.admin)
    return checks, facts

# ---- the Kalshi host's modes ----------------------------------------------------------------------------------------


def mode_keygen(kp=KP, urandom=os.urandom):
    if kp is KP:
        assert_kalshi_host()
        floors()
    checks, pem_admin, ders = keygen_flow(kp, urandom)
    ok = print_checks("G-KEYGEN", checks)
    out("PUBLIC KEY of %s, to register in the Boss's Kalshi account - its private half stays in %s:" % (
        ADMIN_NAME, kp.key("admin")))
    for ln in pem_admin.rstrip("\n").split("\n"):
        out("  " + ln)
    out("the public keys' SHA-256, of their DER: %s %s, %s %s" % (ADMIN_NAME, ders["admin"], KM1_NAME, ders["km1"]))
    assert ok, "BLOCKED: G-KEYGEN %d of %d" % (sum(checks.values()), len(checks))
    return 0


def keyid_flow(kp, link, kid, clock=time.time, sleep=time.sleep):
    """G-KEYID: the Key ID the Boss sent, read at Kalshi before it is written - I1 the key it names signs as the
    admin key, holds read and the broad write, and is bound to no subaccount; I2 no other key is named km1-admin.
    Kalshi's web form may register a pasted key with child scopes alone, and a child scope never grants its parent,
    so the file is written only where both hold - a registration without the broad write is asked again before
    anything else runs. Returns (checks, facts)."""
    K, _T = frozen()
    assert K.UUID_ANY.fullmatch(kid or ""), "keyid takes the Key ID Kalshi showed, a UUID"
    assert private_file_ok(kp.key("admin")), "BLOCKED: %s: %s" % (kp.key("admin"), stat_of(kp.key("admin")))
    seed = K.seed_of(read_text(kp.key("admin")))
    assert K.public_pem(K.ed_public(seed)) == read_text(kp.pub("admin")), "BLOCKED: the admin key's halves differ"
    assert not os.path.exists(kp.kid("admin")), "BLOCKED: %s exists" % kp.kid("admin")
    a = K.Kalshi(link, kid, seed, clock=clock, sleep=sleep)
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    me = key_of(keys, kid)
    named = sorted(str(x.get("api_key_id")) for x in keys or [] if isinstance(x, dict) and x.get("name") == ADMIN_NAME)
    facts = {"status": r.status, "said": "" if r.status == 200 else said_of(r),
             "scopes": sorted(me.get("scopes") or []) if me else None,
             "subaccount": me.get("subaccount") if me else "absent", "keys named km1-admin": len(named)}
    checks = collections.OrderedDict()
    checks["I1 the Key ID signs as the admin key: read and write, bound to no subaccount"] = admin_ok(me)
    checks["I2 no other key named km1-admin"] = keys is not None and named == [kid]
    if all(checks.values()):
        write_excl(kp.kid("admin"), (kid + "\n").encode("ascii"))
        facts["written"] = "%s %s" % (kp.kid("admin"), oct(stat_of(kp.kid("admin"))[2]))
    else:
        out("ASK the Boss: register km1-admin again - Kalshi answered %s; its scopes %s; keys named km1-admin %d" % (
            r.status, facts["scopes"], len(named)))
    return checks, facts


def mode_keyid(kid, kp=KP, transport=None, **kw):
    return venue_mode("G-KEYID", keyid_flow, kp, transport, args=(kid,), **kw)


def venue_mode(name, flow, kp, transport, args=(), **kw):
    """A Kalshi-host mode that reads the venue: the host, the floors, its flow, its checks printed."""
    _K, T = frozen()
    if transport is None:
        assert_kalshi_host()
        floors()
        transport = T.Link(K_HOST)
    checks, facts = flow(kp, transport, *args, **kw)
    for k, v in facts.items():
        out("%s %s" % (name.upper(), masked(json.dumps({k: v}, sort_keys=True, default=str))))
    return 0 if print_checks(name, checks) else 4


def mode_account(kp=KP, transport=None, **kw):
    return venue_mode("G-ACCOUNT", account_flow, kp, transport, **kw)


def mode_fund(since, kp=KP, transport=None, **kw):
    s = int(since)
    assert s >= SINCE_MIN, "fund takes an instant at or after %d, 2026-11-30T00:00:00Z" % SINCE_MIN
    return venue_mode("G-FUND", fund_flow, kp, transport, args=(s,), **kw)


def mode_delete(kp=KP, transport=None, **kw):
    return venue_mode("G-ADMIN-GONE", delete_flow, kp, transport, **kw)

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi -------------------------------


class FakeKalshi:
    """Kalshi's Trade API as this file's flows use it, in process: each key's Ed25519 signature verified, keys with
    scopes and subaccounts - a restricted key refused every subaccount but its own and every key's endpoint - the
    usage tier and its grant, subaccounts and their balances on shard 0, transfers idempotent on their id, deposits
    applied after a number of reads, and K2's fills and settlements on subaccount 0."""

    def __init__(self, K, clock, tier="basic"):
        self.K, self.clock, self.tier = K, clock, tier
        self.keys, self.subs, self.other = {}, {0: Fr(0)}, {}
        self.deposits, self.transfers, self.fills, self.settles = [], [], [], []
        self.tids, self.log, self.lose_next, self.apply_at = set(), [], None, None
        self.dep_reads, self.upgrade_ok, self.n, self.dep_broken, self.ignore_sub = 0, True, 0, False, False

    def add_key(self, kid, pub, name, scopes, subaccount=None):
        self.keys[kid] = {"pub": pub, "name": name, "scopes": list(scopes), "subaccount": subaccount}

    def reply(self, status, doc):
        return status, {"date": "x"}, b"" if doc is None else json.dumps(doc).encode("utf-8"), None, 2

    def err(self, status, code):
        return self.reply(status, {"error": {"code": code, "message": code, "details": ""}})

    def rows(self, only=None):
        return [{"subaccount_number": s, "exchange_index": 0, "balance": "%.4f" % float(b), "updated_ts": 1}
                for s, b in sorted(self.subs.items()) if only is None or s == only]

    def __call__(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        q = dict(urllib.parse.parse_qsl(qs))
        p = path[len(K_PREFIX):]
        self.log.append((method, p))
        kid = h.get("KALSHI-ACCESS-KEY")
        k = self.keys.get(kid)
        if k is None or not self.K.ed_verify(k["pub"], self.K.pre_sign(h["KALSHI-ACCESS-TIMESTAMP"], method, path_qs),
                                             base64.b64decode(h["KALSHI-ACCESS-SIGNATURE"])):
            return self.err(401, "authentication_error")
        doc = json.loads(body.decode("utf-8")) if body else {}
        locked, write = k["subaccount"], "write" in k["scopes"]
        if locked is not None:
            if "subaccount" in q and int(q["subaccount"]) != locked:
                return self.err(400, "subaccount_not_allowed")
            if p.startswith("/api_keys") or (method == "POST" and p.startswith("/portfolio/subaccounts")) or \
                    p.startswith("/account/api_usage_level"):
                return self.err(403, "forbidden_for_restricted_key")
        sub = int(q["subaccount"]) if "subaccount" in q else locked
        rv = self.serve(method, p, q, doc, kid, locked, write, k, sub)
        if self.lose_next == (method, p):
            self.lose_next = None
            raise OSError(104, "connection reset")
        return rv

    def serve(self, method, p, q, doc, kid, locked, write, k, sub):
        if method == "GET" and p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": i, "name": x["name"], "scopes": x["scopes"],
                                                  "subaccount": x["subaccount"], "key_type": "ed25519"}
                                                 for i, x in sorted(self.keys.items())],
                                    "api_key_region_expiration_ts": 1796556033})
        if method == "POST" and p == "/api_keys":
            if not write:
                return self.err(403, "missing_write_scope")
            self.n += 1
            nk = "%08x-1111-4111-8111-%012x" % (self.n, self.n)
            der = self.K.unpem(doc["public_key"], "PUBLIC KEY")
            self.add_key(nk, der[len(self.K.SPKI_PREFIX):], doc["name"], doc.get("scopes") or ["read", "write"],
                         None if self.ignore_sub else doc.get("subaccount"))
            return self.reply(201, {"api_key_id": nk})
        if method == "DELETE" and p.startswith("/api_keys/"):
            t = p.rsplit("/", 1)[1]
            if not write:
                return self.err(403, "missing_write_scope")
            if t not in self.keys:
                return self.err(404, "not_found")
            del self.keys[t]
            return self.reply(204, None)
        if method == "GET" and p == "/account/limits":
            g = [{"exchange_instance": "event_contract", "level": "advanced", "source": "manual"}] \
                if self.tier != "basic" else []
            return self.reply(200, {"usage_tier": self.tier, "read": {"refill_rate": 200, "bucket_capacity": 200},
                                    "write": {"refill_rate": 100, "bucket_capacity": 100}, "grants": g})
        if method == "POST" and p == "/account/api_usage_level/upgrade":
            if not self.upgrade_ok:
                return self.err(403, "no_api_order_found")
            self.tier = "advanced"
            return self.reply(201, None)
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            return self.reply(200, {"subaccount_balances": self.rows(locked)})
        if method == "POST" and p == "/portfolio/subaccounts":
            if not write:
                return self.err(403, "missing_write_scope")
            if self.tier == "basic":
                return self.err(403, "subaccount_creation_requires_advanced_api_usage_level")
            n = max(self.subs) + 1
            self.subs[n] = Fr(0)
            return self.reply(201, {"subaccount_number": n})
        if method == "POST" and p == "/portfolio/subaccounts/transfer":
            if not (write or "write::transfer" in k["scopes"]):
                return self.err(403, "missing_transfer_scope")
            if doc["client_transfer_id"] in self.tids:
                return self.err(409, "duplicate_client_transfer_id")
            amt = Fr(doc["amount_cents"], 100)
            f, t = doc["from_subaccount"], doc["to_subaccount"]
            if self.subs.get(f, Fr(0)) < amt or t not in self.subs:
                return self.err(400, "insufficient_balance")
            self.subs[f] -= amt
            self.subs[t] += amt
            self.tids.add(doc["client_transfer_id"])
            self.transfers.append({"transfer_id": "t-%d" % len(self.transfers), "from_subaccount": f,
                                   "to_subaccount": t, "amount_cents": doc["amount_cents"], "exchange_index": 0,
                                   "created_ts": int(self.clock())})
            return self.reply(200, {})
        if method == "GET" and p == "/portfolio/subaccounts/transfers":
            return self.reply(200, {"transfers": list(self.transfers), "cursor": ""})
        if method == "GET" and p == "/portfolio/subaccounts/netting":
            return self.reply(200, {"netting_configs": [{"subaccount_number": s, "enabled": False,
                                                         "exchange_index": 0} for s in sorted(self.subs)]})
        if method == "GET" and p == "/portfolio/deposits":
            if self.dep_broken:
                return self.err(500, "internal_error")
            self.dep_reads += 1
            for d in self.deposits:
                if d["status"] == "pending" and self.apply_at is not None and self.dep_reads >= self.apply_at:
                    d["status"], d["finalized_ts"] = "applied", int(self.clock())
                    self.subs[0] += Fr(d["amount_cents"] - d["fee_cents"], 100)
            return self.reply(200, {"deposits": [dict(d) for d in self.deposits], "cursor": ""})
        if method == "GET" and p == "/portfolio/balance":
            s = sub or 0
            bd = [{"exchange_index": 0, "balance": "%.4f" % float(self.subs.get(s, Fr(0)))}]
            bd += [{"exchange_index": e, "balance": "%.4f" % float(v)} for e, v in sorted(self.other.items())
                   if s == 0]
            return self.reply(200, {"balance": int(self.subs.get(s, Fr(0)) * 100), "balance_breakdown": bd})
        if method == "GET" and p == "/portfolio/fills":
            return self.reply(200, {"fills": [dict(f) for f in self.fills if not sub], "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            return self.reply(200, {"settlements": [dict(s) for s in self.settles if not sub], "cursor": ""})
        return self.err(404, "not_found")


def iso_of(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    class under:
        """A flow under its own mode's audit policy, as its host runs it (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    # the capture host's readings, TZ-59b's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-62-km0-maker.md", "CryptoReports/TZ-62-km0-maker-report.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-63-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-63-km1-account-report.md"], OWN_TZ)[0], "NUMBER")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-63-km1-account\nd\trefs/pull/59/head\n"
                             "e\trefs/tags/rewardbook-streams-2026-11-30T00\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000 and MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and DISK_FLOOR == 2247483648,
       "the floors")
    ok(reclaimable(WORK) and all(reclaimable(t) for t in EARLIER) and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree and TZ-62's")
    ok(utc(SINCE_MIN) == "2026-11-30T00:00:00Z" and masked("a 9238c066-0000-4000-8000-000000000001 b") ==
       "a 9238c066... b" and dollars(Fr(-1, 3)) == "-0.333333" and dollars(Fr(5000, 100)) == "50.000000",
       "the instant, a masked UUID, dollars")
    # the hook
    kp_t = KPaths(etc="/tmp/tz63-selftest-x/etc", work="/tmp/tz63-selftest-x/work", k2var="/tmp/tz63-selftest-x/k2")
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET), kp_t), "a socket in fingerprint"),
                   (policy("account", "socket.__new__", (None, socket.AF_INET6), kp_t), "IPv6"),
                   (policy("account", "socket.getaddrinfo", ("evil.example", 443, socket.AF_INET), kp_t),
                    "a lookup of another host"),
                   (policy("keygen", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t), "keygen's network"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"]), kp_t), "ssh in number"),
                   (policy("account", "subprocess.Popen", ("systemctl", ["systemctl"]), kp_t), "a process in account"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None), kp_t), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/l1-bot/x", "r", None), kp_t), "another unit's tree"),
                   (policy("fund", "open", (kp_t.state, "w", None), kp_t), "K2's state written"),
                   (policy("account", "open", ("/var/lib/k2-bot/orders.jsonl", "r", None), kp_t), "K2's records"),
                   (policy("fund", "open", (kp_t.key("km1"), "r", None), kp_t), "KM1's key in fund"),
                   (policy("account", "open", (kp_t.key("k2"), "r", None), kp_t), "K2's key in account"),
                   (policy("keyid", "open", (kp_t.kid("admin"), "w", None), kp_t), "a Key ID not by exclusive create"),
                   (policy("keyid", "open", (kp_t.key("km1"), "r", None), kp_t), "KM1's key in keyid"),
                   (policy("account", "open", (kp_t.kid("admin"), "xb", None), kp_t), "the admin Key ID in account"),
                   (policy("keygen", "open", (kp_t.etc + "/ed25519.key", "xb", None), kp_t), "K2's key made over")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("account", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t) is None and
       policy("fund", "open", (kp_t.state, "r", None), kp_t) is None and
       policy("keygen", "open", (kp_t.key("admin"), "xb", None), kp_t) is None and
       policy("keyid", "open", (kp_t.kid("admin"), "xb", None), kp_t) is None and
       policy("keyid", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t) is None and
       policy("keyid", "open", (kp_t.key("admin"), "r", None), kp_t) is None and
       policy("account", "open", (kp_t.kid("km1"), "xb", None), kp_t) is None and
       policy("admin-delete", "os.remove", (kp_t.key("admin"),), kp_t) is None and
       policy("admin-delete", "open", (kp_t.key("k2"), "r", None), kp_t) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", None), kp_t) is None and
       policy("methods", "subprocess.Popen", ("ssh", ["ssh"]), kp_t) is None,
       "the hook allows each mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR), kp_t) is None for m in
           CAPTURE_MODES + ("keygen", "keyid", "account", "fund", "admin-delete", "selftest")) and
       policy("fund", "open", ("/dev/sda", None, os.O_RDWR), kp_t) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the pure readings of the Kalshi host's flows
    _K, T = frozen()
    ok(admin_ok({"scopes": ["read", "write"], "subaccount": None}) and
       not admin_ok({"scopes": ["read", "write::trade"], "subaccount": None}) and
       not admin_ok({"scopes": ["read", "write"], "subaccount": 1}) and not admin_ok(None), "A1's reading")
    ok(km1_ok({"name": KM1_NAME, "scopes": ["write::trade", "read"], "subaccount": 1, "key_type": "ed25519"}) and
       not km1_ok({"name": KM1_NAME, "scopes": ["read", "write"], "subaccount": 1}) and
       not km1_ok({"name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": None}), "A5's reading")
    ok(numbered_subs([{"subaccount_number": 0}, {"subaccount_number": 1}, {"subaccount_number": 1}]) == [1] and
       numbered_subs([]) == [] and numbered_subs(None) is None and
       sub_balance([{"subaccount_number": 1, "exchange_index": 0, "balance": "50.0000"}], 1) == Fr(50),
       "the subaccounts and a balance")
    deps = [{"id": "d1", "status": "applied", "amount_cents": 5100, "fee_cents": 0, "created_ts": SINCE_MIN - 1},
            {"id": "d2", "status": "applied", "amount_cents": 5000, "fee_cents": 30, "created_ts": SINCE_MIN + 5},
            {"id": "d3", "status": "pending", "amount_cents": 100, "fee_cents": 0, "created_ts": SINCE_MIN + 9}]
    app, pend = deposits_since(deps, SINCE_MIN)
    ok([d["id"] for d in app] == ["d2"] and [d["id"] for d in pend] == ["d3"] and credited(app) == [4970, 5000],
       "deposits since 2026-11-30, their two credited readings")
    led = {"out": Fr(30), "back": Fr(10)}
    ok(fund_match(Fr(31) + Fr(4970, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) == 4970 and
       fund_match(Fr(31) + Fr(5000, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) == 5000 and
       fund_match(Fr(31) + Fr(4985, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) is None and
       fund_match(Fr(31), Fr(51), led, 100, [4970, 5000], T.recon_reading) is None,
       "the credited sum: net or gross as the balance reads, neither where it reconciles neither, none where nothing "
       "came")
    ok(keys_after([{"api_key_id": "k2", "scopes": ["read", "write::trade"], "subaccount": None},
                   {"api_key_id": "km", "name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": 1}],
                  "ad", "k2", "km") and
       not keys_after([{"api_key_id": "ad", "scopes": ["read", "write"]},
                       {"api_key_id": "k2", "scopes": ["read", "write::trade"]},
                       {"api_key_id": "km", "name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": 1}],
                      "ad", "k2", "km"), "D3's reading")
    # the flows, on a temporary tree and the stand-in
    root = "/tmp/tz63-selftest-%d" % os.getpid()
    kp = KPaths(etc=root + "/etc", work=root + "/work", k2var=root + "/k2")
    HOOK_KP[0] = kp
    K, T = frozen()
    clk = Clock(SINCE_MIN + 3600)
    try:
        for d in (kp.etc, kp.work, kp.k2var):
            os.makedirs(d, mode=0o700)
        k2seed = hashlib.sha256(b"btc-5m-twap TZ-63 selftest k2").digest()
        write_excl(kp.key("k2"), K.private_pem(k2seed).encode("ascii"))
        write_excl(kp.pub("k2"), K.public_pem(K.ed_public(k2seed)).encode("ascii"))
        k2kid = "9238c066-0000-4000-8000-000000000001"
        write_excl(kp.kid("k2"), (k2kid + "\n").encode("ascii"))
        seeds = iter(hashlib.sha256(b"btc-5m-twap TZ-63 selftest %d" % i).digest() for i in range(9))
        with under("keygen"):
            checks, pem_admin, ders = keygen_flow(kp, urandom=lambda _n: next(seeds))
        ok(all(checks.values()) and len(checks) == 6 and pem_admin.startswith("-----BEGIN PUBLIC KEY-----\n"),
           "G-KEYGEN: 6 of 6 - two keys, each 0700 and 0600, read back, signing")
        try:
            with under("keygen"):
                keygen_flow(kp, urandom=lambda _n: next(seeds))
            ok(False, "a key made over another")
        except AssertionError:
            ok(True, "a key never made over another")
        fk = FakeKalshi(K, clk)
        admin_kid = "aaaaaaaa-0000-4000-8000-00000000000a"
        admin_pub = K.ed_public(K.seed_of(read_text(kp.key("admin"))))
        child, twice = FakeKalshi(K, clk), FakeKalshi(K, clk)
        child.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write::trade", "write::transfer"])
        twice.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write"])
        twice.add_key("bbbbbbbb-0000-4000-8000-00000000000b", admin_pub, ADMIN_NAME, ["read", "write::trade"])
        with under("keyid"):
            r_child = mode_keyid(admin_kid, kp, transport=child, clock=clk, sleep=clk.sleep)
            r_twice = mode_keyid(admin_kid, kp, transport=twice, clock=clk, sleep=clk.sleep)
        ok(r_child == 4 and not os.path.exists(kp.kid("admin")),
           "G-KEYID: a key registered with child scopes alone asked again, its Key ID not written")
        ok(r_twice == 4 and not os.path.exists(kp.kid("admin")),
           "G-KEYID: a second key of the admin key's name asked again, its Key ID not written")
        fk.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write"])
        fk.add_key(k2kid, K.ed_public(k2seed), K2_NAME, ["read", "write::trade"])
        with under("keyid"):
            ok(mode_keyid(admin_kid, kp, transport=fk, clock=clk, sleep=clk.sleep) == 0 and
               (read_text(kp.kid("admin")) or "").strip() == admin_kid, "G-KEYID: the admin key's Key ID written")
        # K2's money on subaccount 0: two fills, one settled; its state; the balance its own exactly
        start = int(clk()) - 86400
        write_excl(kp.state, json.dumps({"start_ts": start, "b0": "51"}).encode("utf-8"))
        for i, (t, side, yp) in enumerate((("S1-E1-M", "yes", "0.8800"), ("S2-E2-M", "no", "0.0600"))):
            fk.fills.append({"fill_id": "f-%d" % i, "trade_id": "x", "order_id": "o-%d" % i, "ticker": t,
                             "outcome_side": side, "count_fp": "0.10", "yes_price_dollars": yp,
                             "no_price_dollars": "%.4f" % (1 - float(yp)), "fee_cost": "0.000740",
                             "created_time": iso_of(start + 100 + i), "ts": start + 100 + i, "exchange_index": 0})
        fk.settles.append({"ticker": "S1-E1-M", "revenue": 10, "settled_time": iso_of(start + 900),
                           "market_result": "yes", "fee_cost": "0.0000"})
        fills = {f["fill_id"]: T.fill_row(f) for f in fk.fills}
        lg = T.ledger(fills, {"S1-E1-M": T.settle_row(fk.settles[0])})
        fk.subs[0] = Fr(51) - lg["out"] + lg["back"]
        # G-ACCOUNT: the tier granted, subaccount 1 made, KM1's key registered and read
        with under("account"):
            checks, facts = account_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(checks.values()) and len(checks) == 7 and facts["tier"]["before"] == "basic" and
           facts["tier"]["after"] == "advanced" and facts["subaccounts"]["made"] == (201, 1),
           "G-ACCOUNT: 7 of 7 - the tier granted, subaccount 1 made: %s" % {c[:3]: v for c, v in checks.items()})
        kkid = (read_text(kp.kid("km1")) or "").strip()
        ok(fk.keys[kkid]["subaccount"] == 1 and fk.keys[kkid]["scopes"] == KM1_SCOPES and
           facts["km1 reads"]["subaccount 0"][0] == 400, "KM1's key restricted to subaccount 1, subaccount 0 refused")
        n_log = len(fk.log)
        with under("account"):
            checks2, facts2 = account_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(checks2.values()) and facts2["subaccounts"]["made"] is None and facts2["km1 key"]["how"] == "kept" and
           facts2["tier"]["upgrade"] is None and not [x for x in fk.log[n_log:] if x[0] == "POST"],
           "G-ACCOUNT a second time: nothing made twice")
        loose = FakeKalshi(K, clk, tier="advanced")
        loose.subs[1], loose.ignore_sub = Fr(0), True
        for kid_ in (admin_kid, k2kid):
            loose.add_key(kid_, fk.keys[kid_]["pub"], fk.keys[kid_]["name"], fk.keys[kid_]["scopes"])
        os.remove(kp.kid("km1"))
        with under("account"):
            c_l, f_l = account_flow(kp, loose, clock=clk, sleep=clk.sleep)
        lkid = (read_text(kp.kid("km1")) or "").strip()
        ok(c_l["A5 KM1's key listed: subaccount 1, read and write::trade alone, Ed25519"] is False and
           f_l.get("km1 deleted", (None,))[0] == 204 and lkid not in loose.keys,
           "KM1's key registered without its restriction is deleted at Kalshi at once")
        os.remove(kp.kid("km1"))
        write_excl(kp.kid("km1"), (kkid + "\n").encode("ascii"))
        bad = FakeKalshi(K, clk)
        bad.add_key(admin_kid, fk.keys[admin_kid]["pub"], ADMIN_NAME, ["read", "write::trade"])
        with under("account"):
            c3, _f3 = account_flow(kp, bad, clock=clk, sleep=clk.sleep)
        bad2 = FakeKalshi(K, clk)
        bad2.upgrade_ok = False
        bad2.add_key(admin_kid, fk.keys[admin_kid]["pub"], ADMIN_NAME, ["read", "write"])
        with under("account"):
            c4, _f4 = account_flow(kp, bad2, clock=clk, sleep=clk.sleep)
        ok(list(c3.values()) == [False] and list(c4.values()) == [True, False] and not bad2.subs.get(1),
           "an admin key without write, and a tier Kalshi does not grant, each stop G-ACCOUNT before any subaccount")
        # G-FUND: K2 stopped; the deposit pending two reads, then applied; its sum moved to subaccount 1, once
        fk.deposits.append({"id": "dep-0001-x", "status": "pending", "type": "crypto", "amount_cents": 5000,
                            "fee_cents": 0, "created_ts": SINCE_MIN + 7200})
        fk.apply_at = 3
        with under("fund"):
            c5, f5 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=4, gap=30,
                               k2_state=lambda: "active")
        ok(list(c5.values()) == [False] and fk.dep_reads == 0, "F0: no fund while K2's unit runs")
        with under("fund"):
            c6, f6 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=10, gap=30,
                               k2_state=lambda: "inactive")
        ok(all(c6.values()) and len(c6) == 6 and fk.subs[1] == Fr(50) and
           fk.subs[0] == Fr(51) - lg["out"] + lg["back"] and f6["match"]["read"] == 3,
           "G-FUND: 6 of 6 - the deposit found at its third read, 50.00 moved, K2's money its own: %s" % (
               {c[:3]: v for c, v in c6.items()},))
        with under("fund"):
            c7, _f7 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=3, gap=30,
                                k2_state=lambda: "inactive")
        ok(c7.get("F1 a deposit applied since %s, its credited sum the excess of subaccount 0 over K2's money" %
                  utc(SINCE_MIN)) is False and fk.subs[1] == Fr(50) and len(fk.transfers) == 1,
           "G-FUND a second time: the excess gone, nothing moved twice")
        # a lost answer: the same id sent again, refused 409, the money moved once
        fk2 = FakeKalshi(K, clk, tier="advanced")
        for kid_, x in fk.keys.items():
            fk2.add_key(kid_, x["pub"], x["name"], x["scopes"], x["subaccount"])
        fk2.subs = {0: Fr(51) - lg["out"] + lg["back"] + Fr(4970, 100), 1: Fr(0)}
        fk2.fills, fk2.settles = list(fk.fills), list(fk.settles)
        fk2.deposits = [{"id": "dep-0002-y", "status": "applied", "type": "crypto", "amount_cents": 5000,
                         "fee_cents": 30, "created_ts": SINCE_MIN + 60, "finalized_ts": SINCE_MIN + 900}]
        fk2.lose_next = ("POST", "/portfolio/subaccounts/transfer")
        os.remove(kp.fund + "/transfer-id")
        with under("fund"):
            c8, f8 = fund_flow(kp, fk2, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=2, gap=30,
                               k2_state=lambda: "inactive")
        ok(all(c8.values()) and f8["transfer"]["answers"] == [0, 409] and fk2.subs[1] == Fr(4970, 100) and
           len(fk2.transfers) == 1, "a lost answer: the id sent again, 409, 49.70 - the net credit - moved once")
        # the deposits unread twice running: the excess itself, steady over two reads, moved
        fk3 = FakeKalshi(K, clk, tier="advanced")
        for kid_, x in fk.keys.items():
            fk3.add_key(kid_, x["pub"], x["name"], x["scopes"], x["subaccount"])
        fk3.subs = {0: Fr(51) - lg["out"] + lg["back"] + Fr(50), 1: Fr(0)}
        fk3.fills, fk3.settles, fk3.dep_broken = list(fk.fills), list(fk.settles), True
        os.remove(kp.fund + "/transfer-id")
        with under("fund"):
            c_x, f_x = fund_flow(kp, fk3, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=5, gap=30,
                                 k2_state=lambda: "inactive")
        ok(all(c_x.values()) and fk3.subs[1] == Fr(50) and f_x["match"]["read"] == 3 and len(fk3.transfers) == 1,
           "the deposits unread: the excess itself, 50.00, steady over two reads, moved once")
        # G-ADMIN-GONE
        with under("admin-delete"):
            c9, f9 = delete_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(c9.values()) and len(c9) == 4 and admin_kid not in fk.keys and not os.path.exists(kp.admin),
           "G-ADMIN-GONE: 4 of 4 - deleted, refused, absent, its files removed")
        ok(sorted(x["name"] for x in fk.keys.values()) == [K2_NAME, KM1_NAME] and os.path.isfile(kp.key("km1")) and
           os.path.isfile(kp.key("k2")), "K2's and KM1's keys kept, on Kalshi and on the host")
    finally:
        HOOK_KP[0] = KP
        for d, sub, files in os.walk(root, topdown=False):
            for f in files:
                os.remove(os.path.join(d, f))
            for s in sub:
                os.rmdir(os.path.join(d, s))
        os.rmdir(root)
    # the capture host's copies into the store
    os.makedirs(TMP + "/tree/logs", exist_ok=True)
    os.makedirs(TMP + "/store", exist_ok=True)
    os.makedirs(TMP + "/tree/skip", exist_ok=True)
    for rel, data in (("logs/a.log", b"a\n"), ("rec.json", b"{}\n"), ("skip/x", b"x")):
        with open(os.path.join(TMP, "tree", rel), "xb") as fh:
            fh.write(data)
    c = copy_tree(TMP + "/tree", TMP + "/store", (TMP + "/tree/skip",), 0, avail=lambda p: 1 << 40)
    ok(c == (2, 2, 0) and sorted(os.listdir(TMP + "/store")) == ["tree--logs--a.log", "tree--rec.json"],
       "copied by exclusive create, the skipped tree left")
    ok(copy_tree(TMP + "/tree", TMP + "/store", (TMP + "/tree/skip",), 0, avail=lambda p: 1 << 40) == (2, 0, 2),
       "held the second time")
    try:
        copy_tree(TMP + "/tree", TMP + "/store2", (), 1 << 41, avail=lambda p: 1 << 40)
        ok(False, "the floor")
    except (AssertionError, FileNotFoundError):
        ok(True, "the floor")
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "keygen": (0, mode_keygen), "keyid": (1, mode_keyid), "account": (0, mode_account), "fund": (1, mode_fund),
         "admin-delete": (0, mode_delete), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() in (WORK, WORK + "/engine"), "run from %s or %s/engine" % (WORK, WORK)
    out("TZ-63 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hook %d; lookups %d, requests %d; exit %s" % (
            peak(), len(REFUSED), COUNTS["lookups"], COUNTS["requests"], rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
