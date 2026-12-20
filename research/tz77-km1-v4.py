#!/usr/bin/env python3
"""TZ-77 - KM1's fourth version put in the place of the third, which stopped itself on 2026-12-19: the stop and its
host read, KM1's own records and Kalshi's of subaccount 1 copied for a Release, the start of the fourth version decided
by checks fixed before any of it was read - its own start and ledger run dry over Kalshi's records of that minute among
them - and KM1 read twenty minutes after it.

On the capture host, from /root/tz77-work, under /root/tz04a-env, over TZ-56a's committed instrument loaded by its
SHA-256 from this file's directory:
    fingerprint     contract section 1 steps 3 and 4, asserted (TZ-56a's code)
    number          CANON hard rule 2, of the number TZ-77 (TZ-56a's code)
    scratch OWN     the UUID directories beside this session's, each named live or earlier (TZ-56a's code)
    unpack STREAM   the Kalshi host's stream split into its files, each held to its own trailer (G-RECORDS)
    pack            the Release's set: its assets, their bytes and SHA-256, its notes
    verify          G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE... CANON hard rule 15 (TZ-56a's code)
On the Kalshi host, from /root/tz77-work there, under /usr/bin/python3, standard library alone:
    why             KM1's stop record, its unit, its state, its log's and journal's ends, the host's room, memory and
                    largest directories, the attestation's record; G-STUDIO by TZ-72's committed reader
    records         to standard output one gzip stream: KM1's record files, Kalshi's own rows of subaccount 1 - fills,
                    settlements, positions, resting orders - and KM1's trades as a table, every UUID cut to eight
                    characters and no secret in any line; its log, the results and the order its stop names among it,
                    to standard error
    decide          TZ-77 section 1.4's table and checks, the last of them the fourth version's own start and ledger
                    run dry: exit 0 START, 5 HOLD, 6 RUNNING
    live SINCE      G-LIVE: KM1 as it runs since the epoch second SINCE; exit 4 on FAIL
On both:
    selftest WAS NEW   this file's own checks over KM1's third version in the directory WAS, stopped on its own
                    stand-in of Kalshi as on 2026-12-19, and the fourth's in NEW over the tree it left, every mode
                    under its own policy; on the capture host TZ-56a's 67 after them

The fourth version's code is loaded from /root/tz77-work/engine by the SHA-256 of its files and runs here unable to
write, to send a message or to make any request but GET: Reader overrides every path of it that would, GetOnly refuses
the rest, and two audit hooks, KM1's own under its mode `ready` and this file's, refuse every write on the Kalshi host
whatever asks for it. No mode prints or copies a private key, a token, a chat's id, a whole Key ID or order id, or an
address.

Written for CryptoTZ/TZ-77-km1-v4.md. The TZ is the specification.
"""

import collections
import contextlib
import gzip
import hashlib
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time
import types
import zlib
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz77: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz77-km1-v4.py"

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

MAP_REVISION = "2026-12-20-b"
MAP_ROWS = {"frozen": 97, "tracked": 2, "reported": 1}
NUMBER = "TZ-77-"
OWN_TZ = "CryptoTZ/TZ-77-km1-v4.md"
BRANCH = "tz-77-km1-v4"
TAG = "tz-77-km1-records"
UA = "btc-5m-twap-tz77"
WORK = "/root/tz77-work"
STAGED = WORK + "/engine"                # the fourth version and its files, on the Kalshi host
RECORDS = WORK + "/records"               # unpack's files on the capture host, whole
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
ST_ROOT = WORK + "/selftest"
DISK_FLOOR = 4361691000                   # free bytes while writing: the capture host's 2,000,000,000 and a day's drain
DISK_GATE = 5661691000                    # the floor and this run's bound, 1,300,000,000

K0_NAME = "tz56-k0-favourite.py"          # TZ-56a's instrument: map section 0, a frozen row
K0_SHA256 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"
T72_NAME = "tz72-km1-v3.py"               # TZ-72's instrument, its G-STUDIO alone: a frozen row
T72_SHA256 = "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34"

# KM1 on the Kalshi host: its fourth version, this TZ's, and the third as TZ-72 installed it, the files beside both
UNIT = "km1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
SVC = "/root/km1-bot-svc"
VAR = "/var/lib/km1-bot"
ETC = "/etc/kalshi-bot/km1"
ATTEST = "/var/lib/kalshi-attest/attest.json"
KM1_FILES = {"km1-bot.py": "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2",
             "k2-bot.py": "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906",
             "tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
             "tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07",
             "km1-bot.service": "4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6"}
WAS_FILES = dict(KM1_FILES, **{"km1-bot.py": "83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499"})
OTHERS = ("/var/lib/k2-bot", "/root/k2-bot-svc", "/root/kalshi-attest-svc", "/etc/shadow", "/root/.ssh",
          "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/ed25519.pub", "/etc/kalshi-bot/key-id",
          "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id")      # never opened by this file on that host
K_HOST = "external-api.kalshi.com"

# TZ-77 section 1.4: what KM1's stop allows, fixed before its record was read
CLEAR = ("UNCONFIRMED", "UNRECONCILED", "DISK", "CLOCK", "AUTH", "Стоп")
FINAL = ("NO EARN", "LOSS")
KM1_DISK_FLOOR = 2247483648               # KM1's own (its DISK_FLOOR): under it KM1 holds
ROOM = KM1_DISK_FLOOR + 1000000000        # `/` at a start: KM1's floor and a billion bytes over it
MEM_FLOOR = 230208000                     # KM1's own (its MEM_FLOOR), at the start of its serve
CYCLES, CYCLE_GAP_S = 3, 5                # the dry run's passes of KM1's ledger, and the pause between two
TRIES, TRY_GAP_S = 10, 60                 # the dry run again while Kalshi's records are apart: its lag clears itself
SCANS = 2                                 # G-LIVE's complete passes of the scan, at least

RECORD_NAMES = re.compile(r"state\.json|orders\.jsonl|series\.json|stop\.json|service\.log|prove-[0-9]+\.json|"
                          r"stops/[0-9]+-[A-Za-z0-9-]+\.json|journal/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl")
NEED = ("km1--orders.jsonl", "km1--state.json", "km1--trades.csv", "venue--fills.jsonl", "venue--settlements.jsonl",
        "venue--positions.jsonl", "venue--resting.jsonl")
MARK = b"\x1e"                            # a line of the stream's own, never of a file's
UUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
FORMS = (("a bot token's form", re.compile(r"[0-9]{8,10}:[A-Za-z0-9_-]{35}")),
         ("a private key's form", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY")),
         ("an IPv4 address", re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")))
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- this file's audit hook: TZ-77 section 2's reads, writes, requests and processes --------------------------------

MODE, ROOT = [None], [""]                 # ROOT: the self-test's tree stands for the Kalshi host's root
REFUSED = []
CAPTURE = {"fingerprint": "fingerprint", "number": "number", "scratch": "scratch", "unpack": "pack", "pack": "pack",
           "verify": "verify", "reclaim": "reclaim"}        # the mode TZ-56a's own hook runs each under
KALSHI = ("why", "records", "decide", "live")
EXECS = {"why": ("systemctl", "journalctl", "du", "docker"), "decide": ("systemctl",), "live": ("systemctl",)}
NET = ("records", "decide")
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGES = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown", "os.utime",
           "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "os.listdir", "os.scandir", "socket.__new__", "socket.getaddrinfo", "subprocess.Popen",
          "urllib.Request") + CHANGES


class GuardError(RuntimeError):
    pass


def under(p, root):
    return p == root or p.startswith(root + "/")


def path_of(p):
    p = os.fsdecode(p) if isinstance(p, bytes) else p
    return os.path.abspath(p) if isinstance(p, str) else None


def writing(wmode, flags):
    if isinstance(wmode, str):
        return bool(set(wmode) & set("wax+"))
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def policy(mode, event, args, root=""):
    """None where TZ-77 section 2 allows the event in a mode of the Kalshi host's; otherwise the reason it is refused:
    no write anywhere, no other unit's file, KM1's credentials in the two modes that sign alone, Kalshi's name alone
    looked up, and the processes each mode names. The capture host's modes are TZ-56a's hook's to govern. Pure."""
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event == "socket.__new__":
        return None if mode in NET and len(args) > 1 and args[1] == socket.AF_INET else "a socket in mode %s" % mode
    if event == "socket.getaddrinfo":
        host = args[0].decode("ascii", "replace") if isinstance(args[0], bytes) else args[0]
        return None if mode in NET and host == K_HOST else "a lookup of %r in mode %s" % (host, mode)
    if event == "urllib.Request":
        return "a request by urllib in mode %s" % mode
    if event in CHANGES:
        return "%s in mode %s" % (event, mode)
    p = path_of(args[0]) if args else None
    if p is None or p == os.devnull:
        return None
    if any(under(p, root + o) for o in OTHERS):
        return "another unit's or a credential's path in mode %s" % mode
    if under(p, root + ETC) and mode not in NET:
        return "KM1's credentials in mode %s" % mode
    if event == "open" and writing(args[1] if len(args) > 1 else None, args[2] if len(args) > 2 else None):
        return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] not in KALSHI:
        return
    why = policy(MODE[0], event, args, ROOT[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers -------------------------------------------------------------------------------------------------

LOG = [sys.stdout]                        # records' standard output is its stream: its log goes to standard error


def out(msg):
    LOG[0].write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    LOG[0].flush()


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(float(t)))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def tail_of(path, lines, most=1 << 16):
    """The last `lines` lines of a file, from its last `most` bytes."""
    with open(path, "rb") as fh:
        fh.seek(0, os.SEEK_END)
        fh.seek(max(0, fh.tell() - most))
        return fh.read().decode("utf-8", "replace").split("\n")[:-1][-lines:]


def run(argv, timeout=60):
    cp = subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def cut(text):
    """A text with every UUID cut to its first eight characters and every form a secret or an address takes masked.
    Pure."""
    text = UUID_RE.sub(lambda m: m.group(0)[:8] + "...", text)
    for label, pat in FORMS:
        text = pat.sub("<%s>" % label, text)
    return text


def load_file(path, sha, name):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(name)
    mod.__file__ = path
    sys.modules[name] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


def is_kalshi_host():
    return os.path.isdir("/etc/kalshi-bot") and not os.path.exists("/var/lib/btc-recorder")


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024


def money(x, places=4):
    """A dollar figure for print, signed; every comparison is made on the exact Fraction."""
    n = round(abs(x) * 10 ** places)
    return "%s%d.%0*d" % ("-" if x < 0 and n else "+", n // 10 ** places, places, n % 10 ** places)


def plain(x, places=4):
    return money(abs(x), places)[1:]


def exact(x):
    """A Fraction as its exact text: a decimal number of at most six decimals, else the fraction itself. Pure."""
    n = x * 10 ** 6
    if n.denominator != 1:
        return str(x)
    s = "%s%d.%06d" % ("-" if n < 0 else "", abs(n) // 10 ** 6, abs(n) % 10 ** 6)
    return s.rstrip("0").rstrip(".")

# ---- why: KM1's stop and its host, read ------------------------------------------------------------------------------


def class_of(stop, props):
    """TZ-77 section 1.4's table: FINAL, the stop KM1's own measurement made; CLEAR, one that a start may follow; READ,
    one the Architect reads first - an order, a fill or a settlement not KM1's, a fill that took liquidity, or any
    other ground; RUNNING, no stop record and systemd running KM1; with no stop record and KM1 not running, CLEAR.
    Pure."""
    if stop is not None:
        r = stop.get("reason")
        return "FINAL" if r in FINAL else "CLEAR" if r in CLEAR else "READ"
    return "RUNNING" if props.get("ActiveState") in ("active", "activating", "reloading") else "CLEAR"


def unit_props():
    rc, so, _se = run(["systemctl", "show", UNIT, "-p", "ActiveState", "-p", "SubState", "-p", "Result", "-p",
                       "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p", "UnitFileState", "-p",
                       "ExecMainStartTimestamp", "-p", "ExecMainExitTimestamp", "-p", "MemoryPeak"])
    assert rc == 0, "systemctl show: exit %s" % rc
    return dict(ln.split("=", 1) for ln in so.splitlines() if "=" in ln)


def load_json(path):
    text = read_text(path)
    return json.loads(text) if text else None


def meminfo():
    text = read_text(ROOT[0] + "/proc/meminfo", "")
    return {m.group(1): int(m.group(2)) * 1024 for m in re.finditer(r"^(\w+):\s+(\d+) kB$", text, re.M)}


STATVFS = [os.statvfs]                    # the self-test's own in its place


def free_bytes():
    st = STATVFS[0](ROOT[0] or "/")
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def journal_days(var):
    d = var + "/journal"
    return sorted(n for n in os.listdir(d) if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl", n))


def mode_why():
    """KM1's stop and its host, each fact under a guard of its own: one the host does not yield is named and the read
    goes on (CANON PART VI, its eighth rule)."""
    r, unread = ROOT[0], []

    def fact(name, fn):
        try:
            return fn()
        except Exception as exc:
            unread.append(name)
            out("WHY unread %s: %s: %s" % (name, type(exc).__name__, cut(str(exc))[:200]))
            return None

    stop = fact("the stop record", lambda: load_json(r + VAR + "/stop.json"))
    props = fact("the unit", unit_props) or {}
    out("WHY the stop record: %s" % (cut(json.dumps(stop, sort_keys=True, ensure_ascii=False)) if stop else "none"))
    if stop and isinstance(stop.get("t"), (int, float)):
        out("WHY stopped at %s" % utc(stop["t"]))
    out("WHY the unit: %s" % " ".join("%s=%s" % kv for kv in sorted(props.items())))
    out("WHY the stop history: %s" % (fact("the stop history", lambda: " ".join(sorted(
        os.listdir(r + VAR + "/stops")))) or "none"))
    st = fact("the state", lambda: load_json(r + VAR + "/state.json")) or {}
    out("WHY the state: %s" % json.dumps({k: st.get(k) for k in (
        "start_ts", "b0", "ceil", "scans", "reading", "hold", "cash", "cash_t", "attest_exp", "attest_read",
        "attest_src", "digest_mark", "fills_ts", "settles_ts")}, sort_keys=True))
    out("WHY its files: %s" % (fact("its files", lambda: " ".join("%s:%d" % (
        os.path.relpath(os.path.join(d, n), r + VAR), os.path.getsize(os.path.join(d, n)))
        for d, _s, ns in sorted(os.walk(r + VAR)) for n in sorted(ns))) or "unread"))

    def journal():
        days, last = journal_days(r + VAR), []
        for n in days:
            c = collections.Counter()
            with open(r + VAR + "/journal/" + n, encoding="utf-8", errors="replace") as fh:
                for ln in fh:
                    m = re.search(r'"k":"([a-z_]+)"', ln)
                    k = m.group(1) if m else "unread"
                    c[k] += 1
                    if k in ("start", "stop", "term", "hold", "unhold", "error", "reading"):
                        last.append(cut(ln.strip())[:600])
            out("WHY the journal of %s: %s" % (n[:10], " ".join("%s:%d" % kv for kv in sorted(c.items()))))
        for ln in last[-60:]:
            out("WHY event: %s" % ln)
        for ln in tail_of(r + VAR + "/journal/" + days[-1], 40):
            out("WHY the journal's end: %s" % cut(ln)[:400])
    fact("the journal", journal)
    for ln in fact("the service log", lambda: tail_of(r + VAR + "/service.log", 40)) or []:
        out("WHY the log's end: %s" % cut(ln)[:400])
    for ln in (fact("systemd's lines of KM1", lambda: run(["journalctl", "-u", UNIT, "-o", "short-iso", "-n", "40",
                                                           "-q", "--no-pager"])[1]) or "").splitlines():
        out("WHY systemd: %s" % cut(ln)[:300])
    oom = fact("the kernel's lines", lambda: run(["journalctl", "-k", "-o", "short-iso", "-q", "--no-pager"],
                                                 timeout=300)[1]) or ""
    oom = [ln for ln in oom.splitlines() if "Out of memory" in ln or "oom-kill" in ln]
    out("WHY the kernel out of memory: %d lines%s" % (len(oom), "".join("; " + cut(ln)[:200] for ln in oom[-3:])))
    mem, (size, avail) = fact("the memory", meminfo) or {}, fact("the room", free_bytes) or (0, 0)
    out("WHY `/`: %d bytes, %d available; KM1 holds below %d; a start needs %d" % (size, avail, KM1_DISK_FLOOR,
                                                                                        ROOM))
    out("WHY the memory: %s" % " ".join("%s=%s" % (k, mem.get(k)) for k in ("MemTotal", "MemAvailable", "SwapTotal",
                                                                           "SwapFree")))
    boot = re.search(r"^btime (\d+)$", read_text(r + "/proc/stat", ""), re.M)
    out("WHY booted %s" % (utc(int(boot.group(1))) if boot else "unread"))

    def largest():
        rows = [ln.split("\t", 1) for ln in run(["du", "-x", "-B1", "-d", "3", r or "/"], timeout=900)[1].splitlines()]
        rows = sorted(((int(a), p) for a, p in rows if a.isdigit()), reverse=True)
        for a, p in [x for x in rows if x[0] >= 100000000][:30]:
            out("WHY room taken: %14d %s" % (a, p))
    fact("the largest directories", largest)
    for ln in (fact("Docker's room", lambda: run(["docker", "system", "df", "--format",
                                                  "{{.Type}}: {{.Size}}, {{.Reclaimable}} to free"])[1]) or
               "").splitlines():
        out("WHY Docker: %s" % ln[:200])
    at = fact("the attestation's record", lambda: load_json(r + ATTEST)) or {}
    out("WHY the attestation: %s" % json.dumps({k: at.get(k) for k in ("http", "keys", "exp", "t")}, sort_keys=True))
    if isinstance(at.get("exp"), (int, float)):
        out("WHY the attestation ends %s" % utc(at["exp"]))

    def studio():
        t72 = load_file(os.path.join(HERE, T72_NAME), T72_SHA256, "tz72")
        t72.MODE[0] = "studio"
        try:
            lines, _rc = t72.studio_report(t72.studio_facts(root=r or "/"))
        finally:
            t72.MODE[0] = None
        for ln in lines:
            out(ln)
    fact("G-STUDIO", studio)
    cls = class_of(stop, props)
    out("G-WHY %s: class %s; %s" % ("READ" if not {"the stop record", "the unit"} & set(unread) else "UNREAD", cls,
                                    "nothing unread" if not unread else "unread: " + ", ".join(unread)))
    return 0 if not {"the stop record", "the unit"} & set(unread) else 4

# ---- KM1's own code over Kalshi's records, unable to write, to send or to order ------------------------------------


class GetOnly:
    """KM1's client of Kalshi with every request but a GET refused, its last answer that was no 200 kept in words."""

    def __init__(self, k):
        self.k, self.n, self.last = k, 0, "none"

    def call(self, method, path, query=None, body=None):
        assert method == "GET" and body is None, "refused: %s %s, a request other than a read" % (method, path)
        self.n += 1
        r = self.k.call(method, path, query=query)
        if r.status != 200:
            self.last = cut("%s: HTTP %s %s" % (path, r.status, json.dumps(r.doc) if r.doc else r.err))[:300]
        return r


class Quiet:
    """KM1's journal with no file: its events kept in memory, counted."""

    def __init__(self):
        self.kinds = collections.Counter()

    def write(self, kind, **_fields):
        self.kinds[kind] += 1


def reader_class(km1):
    class Reader(km1.Unit):
        """KM1's unit over its own records: every order's line, state, report, order, cancel, hold and stop of it
        kept in memory or refused."""

        def note(self, coid, **fields):
            self.orders.setdefault(coid, {}).update(dict(fields, coid=coid))
            if fields.get("key"):
                self.idx[fields["key"]][coid] = None

        def save(self):
            return None

        save_series = save

        def report(self, text, silent=False):
            return True

        def hold(self, reason, detail="", said=""):
            raise km1.Wait(reason, detail)

        def refuse(self, *_a, **_k):
            raise AssertionError("refused: an order, a cancel or a stop by a reader")

        place = cancel = stop = shutdown = scan_pass = book_cycle = step = turn = begin = idle = run = refuse

    return Reader


def load_km1(svc):
    """KM1's code and the files it loads, each at its SHA-256, the code executed from the bytes read."""
    return load_version(svc, KM1_FILES, "km1_bot")


def load_version(svc, files, name):
    for n, sha in sorted(files.items()):
        got = sha256_file(os.path.join(svc, n))
        assert got == sha, "BLOCKED: %s/%s sha256 %s, required %s" % (svc, n, got, sha)
    return load_file(os.path.join(svc, "km1-bot.py"), files["km1-bot.py"], name)


@contextlib.contextmanager
def km1_ready(km1, paths):
    """KM1's own hook beside this file's, under its mode `ready`: its two hosts' names alone, no write, no process."""
    was = km1.MODE[0], km1.HOOK_PATHS[0]
    km1.MODE[0], km1.HOOK_PATHS[0] = "ready", paths
    try:
        yield
    finally:
        km1.MODE[0], km1.HOOK_PATHS[0] = was


def open_reader(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    _K, T, k, _tg = km1.open_venue(paths, transport=transport, need_tg=False)
    return reader_class(km1)(paths, GetOnly(k), None, T, clock=clock, sleep=sleep, journal=Quiet()), T


def dry_holds(rec):
    """Whether a dry run stands: no stop of KM1's own code, nothing apart, the cash reconciled at the last pass, the
    clock held, no order resting and no hold of KM1's left. Pure."""
    return (rec["stop"] is None and not rec["apart"] and rec["cash reconciled"] is True and not rec["clock strikes"] and
            not rec["resting"] and rec["hold"] is None)


def dry_run(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    """KM1's own start and CYCLES passes of its own ledger over Kalshi's records now: (the reader, T, what it read).
    It stands where KM1's code raised no stop and no hold, every record of Kalshi's agreed with every other and with
    KM1's but where its own lag explains it (confirm), the cash reconciled at the last pass, the clock held and no
    order of subaccount 1 rests."""
    u, T = open_reader(km1, paths, transport, clock, sleep)
    said = None
    try:
        u.load_venue()
        for n in range(CYCLES):
            if n:
                sleep(CYCLE_GAP_S)
            u.ledger_cycle()
    except (km1.Stop, km1.Wait) as s:
        said = "%s: %s" % (s.reason, cut(str(s.detail)))
    except AssertionError as exc:
        said = "an assert of KM1's: %s" % cut(str(exc))
    ok, diff = u.R.recon_reading(u.balance, u.b0(), u.led(), len(u.fills) + len(u.settles))
    rec = {"stop": said, "apart": sorted(w for w, (_since, lag) in u.mismatch.items() if not lag),
           "lagging": sorted(u.lag), "with no record": sum(1 for o in u.orders.values() if o.get("status") == "gone"),
           "cash less KM1's money": None if diff is None else str(diff),
           "cash reconciled": ok is True or ok is False and u.owes(diff),
           "clock strikes": u.strikes["clock"], "resting": len(u.resting),
           "hold": u.st.get("hold"), "reading": (u.st.get("reading") or {}).get("verdict"), "requests": u.k.n,
           "fills": len(u.fills), "settlements": len(u.settles)}
    rec["holds"] = dry_holds(rec)
    return u, T, rec

# ---- KM1's trades and its results ------------------------------------------------------------------------------------

CSV = "day,ticker,category,side,contracts,price,cost,first_fill,settled,result,revenue,profit"


def trades_of(u):
    """KM1's positions by its own ledger (positions_held), each with its category, its first fill and its market's
    result: dicts, the settled first in the order they settled, then the open by day."""
    cats = {o["ticker"]: o.get("category") for o in u.orders.values() if o.get("ticker")}
    first = {}
    for f in u.fills.values():
        first[f["ticker"]] = min(f["t"], first.get(f["ticker"], f["t"]))
    rows = [dict(p, category=cats.get(p["ticker"]) or "-", first=first[p["ticker"]],
                 result=(u.settles.get(p["ticker"]) or {}).get("result")) for p in u.positions_held()]
    return sorted(rows, key=lambda p: (p["settled"] is None, p["settled"] or 0, p["day"], p["ticker"]))


def csv_line(p):
    done = p["settled"] is not None
    return ",".join([p["day"], p["ticker"], p["category"].replace(",", " "), str(p["side"]), exact(p["count"]),
                     "%.6f" % float(p["price"]), exact(p["cost"]), utc(p["first"]), utc(p["settled"]) if done else "",
                     str(p["result"]) if done else "", exact(p["revenue"]) if done else "",
                     exact(p["revenue"] - p["cost"]) if done else ""])


def band(p):
    return "0.80-0.85" if p < Fr(17, 20) else "0.85-0.90" if p < Fr(9, 10) else "0.90-0.95"


def result_line(label, rows):
    n, won = len(rows), sum(1 for p in rows if p["revenue"] > p["cost"])
    c, cost = sum((p["count"] for p in rows), Fr(0)), sum((p["cost"] for p in rows), Fr(0))
    r = sum((p["revenue"] - p["cost"] for p in rows), Fr(0))
    return "RESULT %s: settled %d, won %d, lost %d; contracts %s; cost %s; result %s USD%s" % (
        label, n, won, n - won, plain(c, 2), plain(cost), money(r), "; %s cents a contract; won %s%%, needed %s%%" % (
            money(r / c * 100, 3), plain(Fr(100 * won, n), 2), plain(cost / c * 100, 2)) if c else "")


def results(km1, u, T, now):
    """KM1's results from Kalshi's records through KM1's own ledger, and its reading at every 100th unit made again
    from them."""
    R, rows = km1.k2(), trades_of(u)
    done = [p for p in rows if p["settled"] is not None]
    lines = [result_line("all", done)]
    for label, key in (("settled on", lambda p: utc(p["settled"])[:10]), ("price", lambda p: band(p["price"])),
                       ("category", lambda p: p["category"])):
        groups = collections.defaultdict(list)
        for p in done:
            groups[key(p)].append(p)
        lines += [result_line("%s %s" % (label, g), groups[g]) for g in sorted(groups)]
    held = [p for p in rows if p["settled"] is None]
    led = u.led()
    lines.append("RESULT not settled: %d positions, contracts %s, cost %s USD" % (
        len(held), plain(sum((p["count"] for p in held), Fr(0)), 2), plain(sum((p["cost"] for p in held), Fr(0)))))
    lines.append("RESULT the cash of subaccount 1 %s; KM1's start %s less out %s plus back %s; fees %s; fills %d, "
                 "settlements %d" % ("unread" if u.balance is None else plain(u.balance), plain(u.b0()),
                                     plain(led["out"]), plain(led["back"]),
                                     plain(sum((f["fee"] for f in u.fills.values()), Fr(0))), len(u.fills),
                                     len(u.settles)))
    ys = [x[3] for x in R.units_of(u.positions_held(), now)]
    lines.append("READING KM1's own record: %s" % json.dumps(u.st.get("reading"), sort_keys=True))
    for n in range(km1.CHECK_EVERY, len(ys) + 1, km1.CHECK_EVERY):
        le, ln, verdict = R.check_reading(T, ys, n)
        lines.append("READING at %d units from Kalshi's records: EARN %.3f, NO EARN %.3f, threshold %.3f: %s" % (
            n, le, ln, T.threshold(), verdict))
    mean = sum(ys, Fr(0)) / len(ys) if ys else Fr(0)
    lines.append("READING units final %d; their mean %s cents a contract" % (len(ys), money(mean * 100, 3)))
    return rows, lines

# ---- records: one stream, its lines scrubbed, each file held to its own trailer ------------------------------------


class Scrub:
    """A line with every UUID cut and every secret of KM1's, and every form one takes, masked and counted."""

    def __init__(self, secrets):
        assert all(secrets.values()), "a secret of KM1's is empty"
        self.secrets, self.counts = secrets, collections.Counter()

    def line(self, raw):
        text = raw.decode("utf-8", "replace")
        text, n = UUID_RE.subn(lambda m: m.group(0)[:8] + "...", text)
        self.counts["uuids cut"] += n
        for label, value in self.secrets.items():
            pat = r"(?<![0-9])%s(?![0-9])" if label == "chat-id" else "%s"
            text, n = re.subn(pat % re.escape(value), "<%s>" % label, text)
            self.counts[label] += n
        for label, pat in FORMS:
            text, n = pat.subn("<%s>" % label, text)
            self.counts[label] += n
        return text.encode("utf-8")


class Stream:
    """Files one after another in one gzip stream: a line of the stream's own names each, another closes it with its
    lines, its bytes and its SHA-256 as written."""

    def __init__(self, raw):
        self.raw, self.z, self.files = raw, zlib.compressobj(6, zlib.DEFLATED, 31), 0

    def put(self, data):
        c = self.z.compress(data)
        if c:
            self.raw.write(c)

    def mark(self, kind, doc):
        self.put(MARK + kind.encode() + b" " + json.dumps(doc, sort_keys=True).encode("utf-8") + b"\n")

    def file(self, name, lines):
        self.mark("FILE", {"name": name})
        h, n, size, last = hashlib.sha256(), 0, 0, b"\n"
        for ln in lines:
            assert not ln.startswith(MARK), "%s holds the stream's own mark" % name
            self.put(ln)
            h.update(ln)
            n, size, last = n + 1, size + len(ln), ln[-1:]
        if last != b"\n":
            self.put(b"\n")
        doc = {"name": name, "lines": n, "bytes": size, "sha256": h.hexdigest(), "whole": last == b"\n"}
        self.mark("END", doc)
        self.files += 1
        return doc

    def close(self):
        self.mark("DONE", {"files": self.files})
        self.raw.write(self.z.flush())
        self.raw.flush()


def file_lines(path, scrub):
    with open(path, "rb") as fh:
        for ln in fh:
            yield scrub.line(ln)


def row_lines(rows, scrub):
    for x in rows:
        yield scrub.line((json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode())


def record_files(var):
    keep, left = [], []
    for d, sub, names in os.walk(var):
        sub.sort()
        for n in sorted(names):
            p = os.path.join(d, n)
            rel = os.path.relpath(p, var)
            (keep if RECORD_NAMES.fullmatch(rel) and not os.path.islink(p) else left).append(rel)
    return sorted(keep), sorted(left)


def records_flow(km1, paths, raw, transport=None, clock=time.time, sleep=time.sleep):
    """KM1's record files, Kalshi's own rows of subaccount 1 and KM1's trades, in one stream; its results in the log.
    Nothing is asked of Kalshi but what KM1 reads of its own account. Where Kalshi's rows do not read, KM1's own files
    leave all the same, the stream closed whole, and the exit is 4."""
    secrets = {n: (read_text(paths.etc + "/" + n, "") or "").strip() for n in ("telegram-token", "chat-id", "key-id")}
    scrub, st = Scrub(secrets), Stream(raw)
    keep, left = record_files(paths.var)
    for rel in keep:
        doc = st.file("km1--" + rel.replace("/", "--"), file_lines(os.path.join(paths.var, rel), scrub))
        out("RECORD %s: %d lines, %d bytes, sha256 %s" % (doc["name"], doc["lines"], doc["bytes"], doc["sha256"]))
    for rel in left:
        out("LEFT %s: not a record of KM1's" % cut(rel))
    u = None
    try:
        u, T = open_reader(km1, paths, transport, clock, sleep)
        venue_files(km1, u, st, scrub)
        for ln in stopped_order(km1, u):
            out(ln)
    except (km1.Stop, km1.Wait, AssertionError) as exc:
        st.close()
        out("G-STREAM FAIL: Kalshi's rows did not read: %s; the last answer that was no 200 %s; KM1's own files sent, "
            "%d in all" % (cut(str(getattr(exc, "detail", exc))), u.k.last if u else "none", st.files))
        return 4
    said = None
    try:
        u.load_venue()
        u.reconcile()
    except (km1.Stop, km1.Wait) as s:     # what KM1's own code makes of them: its trades as far as it read
        said = "%s: %s" % (s.reason, cut(str(s.detail)))
    out("LEDGER KM1's own code over them: %s" % (said or "no stop"))
    rows, lines = results(km1, u, T, clock())
    doc = st.file("km1--trades.csv", (scrub.line((ln + "\n").encode()) for ln in [CSV] + [csv_line(p) for p in rows]))
    out("TRADES %s: %d lines, %d bytes, sha256 %s" % (doc["name"], doc["lines"], doc["bytes"], doc["sha256"]))
    for ln in lines:
        out(ln)
    st.close()
    out("SCRUBBED %s" % " ".join("%s:%d" % kv for kv in sorted(scrub.counts.items())))
    out("G-STREAM PASS: %d files; %d requests, every one a read" % (st.files, u.k.n))
    return 0


def stopped_order(km1, u):
    """The order KM1's stop names, as Kalshi lists its record now: a line each, its identifier cut."""
    m = re.search(r"the record of (\S+)'s order ([0-9a-f]{8})", str((load_json(u.paths.stop) or {}).get("detail")))
    if not m:
        return ["STOPPED ORDER none named by the stop"]
    rows = u.pages("/portfolio/orders", {"ticker": m.group(1), "limit": 100, "subaccount": km1.SUB}, "orders")
    found = [x for x in rows or [] if str(x.get("order_id")).startswith(m.group(2))]
    return ["STOPPED ORDER %s on %s: %s" % (m.group(2), m.group(1), cut(json.dumps({k: x.get(k) for k in (
        "status", "fill_count_fp", "initial_count_fp", "created_time", "last_update_time", "expiration_time")},
        sort_keys=True))) for x in found] or ["STOPPED ORDER %s on %s: not listed by Kalshi; orders of its market "
                                              "%s" % (m.group(2), m.group(1), "unread" if rows is None else len(rows))]


def venue_files(km1, u, st, scrub):
    """Kalshi's own rows of subaccount 1 since KM1's start, each listing whole, a file of the stream each."""
    start = u.st["start_ts"] - 60
    for name, path, query, key in (
            ("fills", "/portfolio/fills", {"min_ts": start, "limit": 1000, "subaccount": km1.SUB}, "fills"),
            ("settlements", "/portfolio/settlements", {"min_ts": start, "limit": 1000, "subaccount": km1.SUB},
             "settlements"),
            ("positions", "/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": km1.SUB},
             "market_positions"),
            ("resting", "/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": km1.SUB}, "orders")):
        rows = u.pages(path, query, key)
        assert rows is not None, "Kalshi's %s of subaccount %d did not read" % (name, km1.SUB)
        doc = st.file("venue--%s.jsonl" % name, row_lines(rows, scrub))
        out("VENUE %s: %d rows, %d bytes, sha256 %s" % (name, doc["lines"], doc["bytes"], doc["sha256"]))


def unpack_flow(src, dest):
    """The stream split into its files under `dest`, each against its own trailer, the last line the stream's own;
    then no form of a secret, of an address or of a whole UUID in any of them. (ok, docs, counts)."""
    os.mkdir(dest)
    docs, counts, cur, fh, held, done = [], collections.Counter(), None, None, None, None
    h, n, size = hashlib.sha256(), 0, 0
    with gzip.open(src, "rb") as gz:
        for ln in gz:
            assert done is None, "a line after the stream's end"
            if not ln.startswith(MARK):
                assert fh is not None, "a line outside a file"
                if held is not None:
                    fh.write(held)
                    h.update(held)
                held = ln
                n, size = n + 1, size + len(ln)
                text = ln.decode("utf-8")
                for label, pat in FORMS + (("a whole UUID", UUID_RE),):
                    counts[label] += len(pat.findall(text))
                continue
            kind, doc = ln[1:].split(b" ", 1)
            doc = json.loads(doc)
            if kind == b"FILE":
                assert fh is None and re.fullmatch(r"(km1|venue)--[A-Za-z0-9._-]+", doc["name"]), doc
                cur, h, n, size, held = doc["name"], hashlib.sha256(), 0, 0, None
                fh = open(os.path.join(dest, cur), "xb")
            elif kind == b"END":
                if held is not None:
                    held = held if doc["whole"] else held[:-1]
                    size -= 0 if doc["whole"] else 1
                    fh.write(held)
                    h.update(held)
                fh.close()
                got = {"name": cur, "lines": n, "bytes": size, "sha256": h.hexdigest(), "whole": doc["whole"]}
                assert got == doc, "%s as unpacked %s, as sent %s" % (cur, got, doc)
                docs.append(doc)
                fh = held = None
            else:
                assert kind == b"DONE" and fh is None, kind
                done = doc["files"]
    assert done == len(docs), "the stream ended after %d files, %s said" % (len(docs), done)
    names = {d["name"] for d in docs}
    return set(NEED) <= names and not sum(counts.values()), docs, counts


def mode_unpack(src):
    ok, docs, counts = unpack_flow(src, RECORDS)
    for d in docs:
        out("UNPACKED %s: %d lines, %d bytes, sha256 %s" % (d["name"], d["lines"], d["bytes"], d["sha256"]))
    for label, n in sorted(counts.items()):
        out("COUNT %s: %d" % (label, n))
    out("G-RECORDS %s: %d files, each as sent; %d of %d needed; forms found %d" % (
        "PASS" if ok else "FAIL", len(docs), len(set(NEED) & {d["name"] for d in docs}), len(NEED),
        sum(counts.values())))
    return 0 if ok else 4

# ---- decide: the table and the checks ------------------------------------------------------------------------------


def decide_checks(cls, stop, props, files, same_unit, proved, avail, mem, dry):
    """TZ-77 section 1.4's checks, every one needed for a start. Pure."""
    return {"D1 the table allows a start: class %s, the stop %s" % (cls, (stop or {}).get("reason")): cls == "CLEAR",
            "D2 KM1's third version, its files and its unit file as TZ-72 installed them, the unit enabled, its prove "
            "on record": files == WAS_FILES and same_unit and props.get("UnitFileState") == "enabled" and proved,
            "D3 the fourth version's own start and ledger, run dry on Kalshi's records now: no stop, nothing apart "
            "but by Kalshi's lag, the cash reconciled, no order resting": dry is not None and dry["holds"],
            "D4 its reading not NO EARN": dry is not None and dry["reading"] in ("UNDECIDABLE", "EARN"),
            "D5 `/` at least %d bytes available: %d" % (ROOM, avail): avail >= ROOM,
            "D6 MemAvailable at least %d bytes: %d" % (MEM_FLOOR, mem): mem >= MEM_FLOOR}


def decide_flow(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    r = ROOT[0]
    stop, props = load_json(paths.stop), unit_props()
    cls = class_of(stop, props)
    if cls == "RUNNING":
        out("DECIDE RUNNING: no stop record, the unit %s" % props.get("ActiveState"))
        return 6
    files = {n: sha256_file(os.path.join(paths.svc, n)) for n in KM1_FILES}
    same = read_text(r + UNIT_FILE) == read_text(os.path.join(paths.svc, UNIT))
    proved = km1.k2().proved(paths, WAS_FILES["km1-bot.py"]) is not None
    dry = None
    with km1_ready(km1, paths):
        for n in range(1, TRIES + 1):
            if cls != "CLEAR":
                break
            _u, _T, dry = dry_run(km1, paths, transport, clock, sleep)
            out("DRY RUN %d of %d at most: %s" % (n, TRIES, json.dumps(dry, sort_keys=True, default=str)))
            if dry["holds"] or dry["reading"] == "NO EARN" or n == TRIES:
                break
            sleep(TRY_GAP_S)
    checks = decide_checks(cls, stop, props, files, same, proved, free_bytes()[1], meminfo().get("MemAvailable", 0),
                           dry)
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    bad = [c.split(" ", 1)[0] for c, v in checks.items() if not v]
    out("DECIDE %s" % ("START: %d of %d" % (len(checks), len(checks)) if not bad else "HOLD: %s" % " ".join(bad)))
    return 0 if not bad else 5

# ---- live: KM1 since its start ---------------------------------------------------------------------------------------


def events_since(var, since):
    """KM1's journal's events at or after `since`: their dicts, from the day files that can hold one."""
    found = []
    for n in journal_days(var):
        if n[:10] >= utc(since)[:10]:
            with open(var + "/journal/" + n, encoding="utf-8") as fh:
                found += [e for e in (json.loads(ln) for ln in fh if ln.endswith("\n")) if e.get("t", 0) >= since]
    return found


def live_checks(props, stop, events):
    c = collections.Counter(e.get("k") for e in events)
    scans = [e for e in events if e.get("k") == "scan" and e.get("complete") is True]
    live = sum(1 for e in events if e.get("k") == "result" and e.get("status") == "live")
    checks = {"L1 the unit active and running": props.get("ActiveState") == "active" and
              props.get("SubState") == "running",
              "L2 no stop record": stop is None,
              "L3 one start since, the fourth version's, no error, no stop: starts %d, errors %d" % (
                  c["start"], c["error"]): [e.get("code_sha256") for e in events if e.get("k") == "start"] == [
                      KM1_FILES["km1-bot.py"]] and c["error"] == c["stop"] == 0,
              "L4 at least %d complete passes of the scan: %d" % (SCANS, len(scans)): len(scans) >= SCANS,
              "L5 bids placed and resting since: %d" % live: live > 0}
    return checks, c


def mode_live(since):
    r = ROOT[0]
    props, stop = unit_props(), load_json(r + VAR + "/stop.json")
    events = events_since(r + VAR, int(since))
    checks, c = live_checks(props, stop, events)
    out("LIVE the unit: %s" % " ".join("%s=%s" % kv for kv in sorted(props.items())))
    out("LIVE events since %s: %s" % (utc(int(since)), " ".join("%s:%d" % kv for kv in sorted(c.items()))))
    for e in events:
        if e.get("k") in ("start", "hold", "unhold", "stop", "error", "reading", "norecord", "command"):
            out("LIVE event: %s" % cut(json.dumps(e, sort_keys=True, ensure_ascii=False))[:600])
    out("LIVE `/` %d bytes available; MemAvailable %s" % (free_bytes()[1], meminfo().get("MemAvailable")))
    for name, v in checks.items():
        out("%s %s" % (name, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("G-LIVE %s: %d of %d" % ("PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return 0 if ok else 4

# ---- the capture host: TZ-56a's instrument pointed at this TZ, and the Release's set --------------------------------

K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
          "VERIFY_FILE": VERIFY_FILE, "BRANCH": BRANCH, "TAG": TAG, "UA": UA,
          "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": MAP_REVISION, "MAP_ROWS": MAP_ROWS, "NUMBER": NUMBER, "OWN_TZ": OWN_TZ,
          "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE}


def capture():
    """TZ-56a's instrument from its committed bytes, its paths and its identity this TZ's."""
    k0 = load_file(os.path.join(HERE, K0_NAME), K0_SHA256, "tz56")
    for name, value in K0_SET.items():
        setattr(k0, name, value)
    return k0


def release_assets(k0, records, dest):
    """Every unpacked file as one gzip member under `dest`: the Release's assets, their bytes and SHA-256. A file that
    holds a form of a secret, of an address or of a whole UUID stops the pack before any is made."""
    names, forms = sorted(os.listdir(records)), FORMS + (("a whole UUID", UUID_RE),)
    for name in names:
        with open(os.path.join(records, name), encoding="utf-8") as fh:
            n = sum(len(pat.findall(ln)) for ln in fh for _label, pat in forms)
        assert not n, "%s holds %d forms of a secret, of an address or of a whole UUID: not packed" % (name, n)
    os.makedirs(dest, exist_ok=True)
    assets = []
    for name in names:
        path = os.path.join(dest, name + ".gz")
        k0.gz_file_once(os.path.join(records, name), path)
        assets.append({"asset": name + ".gz", "bytes": os.path.getsize(path), "sha256": sha256_file(path)})
    return assets


def mode_pack(k0):
    st, wt = k0.load_state(), K0_SET["WT"]
    commit = k0.git("rev-parse", "HEAD", tree=wt)
    remote = [ln.split("\t")[0] for ln in k0.git("ls-remote", "origin", "refs/heads/" + BRANCH,
                                                 tree=k0.PRIMARY).split("\n") if "\t" in ln]
    assert remote == [commit], "BLOCKED: the branch's commit %s is not on origin: %s" % (commit, remote)
    assets = release_assets(k0, RECORDS, RELEASE_DIR)
    for a in assets:
        out("asset %-40s %11d bytes sha256 %s" % (a["asset"], a["bytes"], a["sha256"]))
    doc = {"tag": TAG, "commit": commit, "repo": k0.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(RELEASE_NOTES, (
        "TZ-77: KM1's records on the Kalshi host as its stop left them - its state, orders, series, prove and stop "
        "records, journal and service log - and Kalshi's own rows of subaccount 1 since KM1's start: fills, "
        "settlements, positions and resting orders; and KM1's trades, km1--trades.csv, made of them by KM1's own "
        "ledger. Every UUID is cut to its first eight characters; no file holds a token, a chat's id, a Key ID or an "
        "address. Specification: CryptoTZ/TZ-77-km1-v4.md; instrument: research/tz77-km1-v4.py at %s; the unit that "
        "made them: engine/km1-bot.py, its third version, 83ad1562.\n" % commit).encode("utf-8"))
    st["pack"] = {"set_sha256": sha256_file(RELEASE_SET), "commit": commit, "assets_n": len(assets),
                  "bytes_total": doc["bytes_total"]}
    k0.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit,
                                                                    st["pack"]["set_sha256"]))
    return 0

# ---- the self-test: literals, and KM1's own code and stand-in of Kalshi on a tree of its own -----------------------


class World:
    """A Kalshi host under a root of its own: KM1's tree as its third version, `was`, writes it, over the stand-in of
    Kalshi and Telegram of the fourth, `km1` (KFake), the host's processes stood in by scripts on PATH."""

    def __init__(self, was, km1, svc, root, now=1796100000, markets=4):
        self.was, self.km1, self.svc, self.root, self.clk = was, km1, svc, root, km1.Clock(now)
        K, T, R = was.frozen(svc)
        self.K, self.T, self.R = K, T, R
        self.paths = km1.Paths(etc=root + ETC, var=root + VAR, svc=svc, attest=root + ATTEST)
        for d in (self.paths.etc, self.paths.var, root + "/proc", root + "/etc/systemd/system", root + "/bin",
                  os.path.dirname(root + ATTEST)):
            os.makedirs(d)
        seed, self.kid = hashlib.sha256(b"tz77").digest(), "cad5ba43-0000-4000-8000-000000000001"
        R.write_private(self.paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + seed).encode())
        R.write_private(self.paths.pub, K.public_pem(K.ed_public(seed)).encode())
        self.token = "987654321:" + "B" * 35
        for path, text in ((self.paths.keyid, self.kid), (self.paths.token, self.token), (self.paths.chat, "777002")):
            R.write_private(path, (text + "\n").encode())
        self.fk = km1.KFake(self.clk, K, K.ed_public(seed), self.kid)
        for i in range(1, markets + 1):
            t = "S%d-26DEC%02dX-A" % (i, i)
            self.fk.series["S%d" % i] = {"ticker": "S%d" % i, "category": "Economics", "fee_multiplier": 1,
                                         "fee_type": "quadratic"}
            self.fk.markets.append(km1.syn(t, now, "0.8600", "0.8800", end_in=40000))
            self.fk.books[t] = {"yes": {Fr(86, 100): Fr(40)}, "no": {Fr(12, 100): Fr(30)}}
        R.write_atomic(self.paths.state, json.dumps(km1.new_state(Fr(50), self.clk)).encode())
        os.mkdir(self.paths.stops)
        self.put(VAR + "/stops/1-reprove.json", "{}")
        self.put(VAR + "/prove-1.json", json.dumps({"code_sha256": WAS_FILES["km1-bot.py"], "pass": True}))
        self.put(UNIT_FILE, read_text(os.path.join(svc, UNIT)))
        self.put(ATTEST, json.dumps({"http": 200, "keys": 2, "exp": now + 300000, "t": now}))
        self.put("/proc/meminfo", "MemTotal:  1000000 kB\nMemAvailable:  400000 kB\nSwapTotal:  9 kB\nSwapFree:  9 kB\n")
        self.put("/proc/stat", "cpu 1\nbtime %d\n" % (now - 900000))
        self.props()
        for name, body in (("systemctl", 'case "$2" in km1-bot.service) cat "%s/props";; *) exit 1;; esac' % root),
                           ("journalctl", 'echo "2026-12-20T01:02:03+0000 h k[1]: Out of memory 0bad0bad-1111-4111-8111-'
                                          '222222222222 at 10.1.2.3"'),
                           ("du", 'printf "900000000\\t/var\\n5\\t/x\\n2000000000\\t/\\n"'),
                           ("docker", 'echo "Images: 1GB, 1GB to free"')):
            self.put("/bin/" + name, "#!/bin/sh\n%s\n" % body)
            os.chmod(root + "/bin/" + name, 0o755)

    def put(self, path, text, mode="w"):
        with open(self.root + path, mode, encoding="utf-8") as fh:
            fh.write(text)

    def props(self, **kw):
        d = dict({"ActiveState": "failed", "SubState": "failed", "Result": "exit-code", "ExecMainStatus": "3",
                  "NRestarts": "0", "MainPID": "0", "UnitFileState": "enabled"}, **kw)
        self.put("/props", "".join("%s=%s\n" % kv for kv in sorted(d.items())))

    def drive(self, km1, seconds, acts=()):
        """KM1's own loop, the version's given, for `seconds` of its clock, each act at its own second; its stop, as its
        run makes it."""
        K, R, p = self.K, self.R, self.paths
        u = km1.Unit(p, K.Kalshi(self.fk.kalshi, self.kid, K.seed_of(read_text(p.key))),
                          R.Tg(self.fk.telegram, R.read_token(p), R.read_chat(p)), self.T, clock=self.clk,
                          sleep=self.clk.sleep)
        u.load_venue()
        u.loaded = True
        u.st["digest_slot"], u.st["digest_mark"] = km1.slot_of(self.clk()), u.mark(self.clk())
        u.j.write("start", orders=len(u.orders), code_sha256=(KM1_FILES if km1 is self.km1 else WAS_FILES)["km1-bot.py"])
        t0, acts = self.clk(), sorted(acts, key=lambda a: a[0])
        try:
            while self.clk() - t0 < seconds:
                while acts and self.clk() - t0 >= acts[0][0]:
                    acts.pop(0)[1]()
                u.step()
        except km1.Stop as s:
            u.stop(s.reason, s.detail)
            return s.reason
        u.j.write("term", cancel_all=204, resting_gone=1)
        u.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": 1})
        u.save()
        return None

    def settle(self, i, result):
        t = "S%d-26DEC%02dX-A" % (i, i)
        self.fk.settle(t, result)
        self.fk.markets = [m for m in self.fk.markets if m["ticker"] != t]
        self.fk.books.pop(t, None)

    def stopped(self, reason, detail="x"):
        if os.path.exists(self.paths.stop):
            os.remove(self.paths.stop)
        if reason is not None:
            self.put(VAR + "/stop.json", json.dumps({"reason": reason, "detail": detail, "t": self.clk()}))

    def tree(self):
        return {os.path.join(d, n): sha256_file(os.path.join(d, n)) for d, _s, ns in os.walk(self.root) for n in ns}


def mode_selftest(was_svc, svc):
    import io
    checks = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: %s" % what
        checks[0] += 1

    def fails(fn, exc=AssertionError, has=""):
        try:
            fn()
        except exc as e:
            return has in str(e)
        return False

    @contextlib.contextmanager
    def host(w, mode):
        """A mode as the Kalshi host runs it: its own policy, the world's root and the world's processes; its log."""
        was, log = (MODE[0], ROOT[0], LOG[0], STATVFS[0], os.environ.get("PATH", "")), io.StringIO()
        os.environ["PATH"] = w.root + "/bin:" + was[4]
        MODE[0], ROOT[0], LOG[0] = mode, w.root, log
        STATVFS[0] = lambda _p: types.SimpleNamespace(f_blocks=9 * 10 ** 6, f_bavail=w.free, f_frsize=1000)
        try:
            yield log
        finally:
            MODE[0], ROOT[0], LOG[0], STATVFS[0] = was[:4]
            os.environ["PATH"] = was[4]

    def decide(w, sleep=None):
        with host(w, "decide") as log:
            rc = decide_flow(km1, w.paths, transport=w.fk.kalshi, clock=w.clk, sleep=sleep or w.clk.sleep)
        return rc, log.getvalue()

    was, km1 = load_version(was_svc, WAS_FILES, "km1_was"), load_km1(svc)
    for m, d in ((was, was_svc), (km1, svc)):
        m.frozen(d)[0].Kalshi._pace = lambda _self, _path: None      # the stand-in's requests need no pause
    if os.path.exists(ST_ROOT):
        shutil.rmtree(ST_ROOT)
    os.makedirs(ST_ROOT)
    # this file's own policy, the table, the texts
    r = "/r"
    ok(all(policy(m, "open", (p, "r", 0), r) for m in KALSHI for p in (r + o for o in OTHERS)),
       "another unit's and a credential's files refused in every mode")
    ok(all(policy(m, "open", (r + p, "r", 0), r) for m in KALSHI for p in (
        "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/telegram-token", "/var/lib/k2-bot/state.json", "/etc/shadow",
        "/root/k2-bot-svc/k2-bot.py", "/root/.ssh/id", "/root/kalshi-attest-svc/x")), "K2's key and the rest by name")
    good = {"stop": None, "apart": [], "cash reconciled": True, "clock strikes": 0, "resting": 0, "hold": None}
    ok(dry_holds(good) and not any(dry_holds(dict(good, **{k: v})) for k, v in (
        ("stop", "NO EARN: x"), ("apart", ["position T"]), ("cash reconciled", False), ("clock strikes", 1),
        ("resting", 1), ("hold", {"t": 1}))), "a dry run stands on every one of its readings")
    ok(policy("why", "open", (r + ETC + "/chat-id", "r", 0), r) and policy("live", "open", (r + ETC + "/key-id", "r", 0), r)
       and policy("records", "open", (r + ETC + "/chat-id", "r", 0), r) is None, "KM1's credentials where it signs alone")
    ok(all(policy(m, "open", (r + VAR + "/state.json", "a", 0), r) and
           policy(m, "open", (r + VAR + "/orders.jsonl", None, os.O_WRONLY | os.O_APPEND), r) and
           policy(m, "open", (r + VAR + "/state.json", "r", 0), r) is None and
           policy(m, "open", (os.devnull, "w", 0), r) is None and
           all(policy(m, e, (r + VAR + "/x",), r) for e in CHANGES) for m in KALSHI), "no write in any mode")
    ok(policy("why", "subprocess.Popen", ("du", ["du"]), r) is None and policy("records", "subprocess.Popen",
                                                                              ("systemctl", ["systemctl"]), r) and
       policy("decide", "subprocess.Popen", (None, ["systemctl", "show"]), r) is None and
       policy("decide", "subprocess.Popen", (None, ["bash"]), r), "the processes each mode names")
    ok(policy("records", "socket.getaddrinfo", (K_HOST, 443, 2), r) is None and
       policy("records", "socket.getaddrinfo", ("api.telegram.org", 443, 2), r) and
       policy("why", "socket.getaddrinfo", (K_HOST, 443, 2), r) and
       policy("decide", "socket.__new__", (None, socket.AF_INET, 1, 0), r) is None and
       policy("decide", "socket.__new__", (None, socket.AF_INET6, 1, 0), r) and
       policy("live", "socket.__new__", (None, socket.AF_INET, 1, 0), r) and
       policy("records", "urllib.Request", ("https://" + K_HOST,), r), "Kalshi's name alone, over IPv4")
    run_, off = {"ActiveState": "active"}, {"ActiveState": "failed"}
    ok([class_of({"reason": x}, off) for x in ("NO EARN", "LOSS", "FOREIGN", "TAKER", "drill", "new")] ==
       ["FINAL", "FINAL", "READ", "READ", "READ", "READ"] and
       all(class_of({"reason": x}, off) == "CLEAR" for x in CLEAR) and class_of(None, run_) == "RUNNING" and
       class_of(None, {"ActiveState": "activating"}) == "RUNNING" and class_of(None, off) == "CLEAR" and
       class_of({"reason": "NO EARN"}, run_) == "FINAL", "the table")
    stops = [set(re.findall(r'(?:Stop|stop)\("([^"]+)"', read_text(os.path.join(d, "km1-bot.py")).split(
        "def mode_selftest")[0])) for d in (was_svc, svc)]
    ok(set(CLEAR + FINAL) | {"FOREIGN", "TAKER", "drill", "prove", "reprove"} == stops[0] | {"Стоп"} and
       stops[0] - stops[1] == {"UNCONFIRMED", "UNRECONCILED", "DISK", "CLOCK", "AUTH"} and stops[1] < stops[0],
       "every ground the third version stops on is in the table; the fourth stops on none of the five that end by "
       "themselves")
    ok(cut("x 0bad0bad-1111-4111-8111-222222222222 10.1.2.3 987654321:" + "B" * 35) ==
       "x 0bad0bad... <an IPv4 address> <a bot token's form>" and cut("v1.2.3.4.5 1.2.3") == "v1.2.3.4.5 1.2.3", "cut")
    ok((money(Fr(-5, 10 ** 6)), money(Fr(-1, 2)), money(Fr(14, 1000)), plain(Fr(86, 1000)), plain(Fr(7), 2)) ==
       ("+0.0000", "-0.5000", "+0.0140", "0.0860", "7.00") and exact(Fr(86, 1000)) == "0.086" and
       exact(Fr(-1, 2)) == "-0.5" and exact(Fr(3)) == "3" and exact(Fr(0)) == "0", "figures")
    ok([band(Fr(x, 100)) for x in (80, 84, 85, 89, 90, 94)] == ["0.80-0.85"] * 2 + ["0.85-0.90"] * 2 + ["0.90-0.95"] * 2,
       "the price bands")
    ok(ROOM == km1.DISK_FLOOR + 10 ** 9 and KM1_DISK_FLOOR == km1.DISK_FLOOR and MEM_FLOOR == km1.MEM_FLOOR and
       K_HOST == km1.K_HOST and {v[0]: v[1] for v in km1.FROZEN.values()} ==
       {v[0]: v[1] for v in was.FROZEN.values()} == {k: v for k, v in KM1_FILES.items() if k not in (
           "km1-bot.py", UNIT)} and WAS_FILES["km1-bot.py"] != KM1_FILES["km1-bot.py"],
       "KM1's own floors, host and files")
    with open(os.path.join(ST_ROOT, "km1-bot.py"), "w") as fh:
        fh.write("x = 1\n")
    ok(fails(lambda: load_file(os.path.join(ST_ROOT, "km1-bot.py"), KM1_FILES["km1-bot.py"], "x"), has="BLOCKED"),
       "a file at another SHA-256 is not executed")
    # KM1's third version stopped by its own code as on 2026-12-19: a bid filled whole, its fill and the cash listed,
    # its order's record in no listing
    w = World(was, km1, was_svc, ST_ROOT + "/was", markets=8)
    w.free = 8 * 10 ** 6
    hit = [(400, lambda i=i: w.fk.hit("S%d-26DEC%02dX-A" % (i, i), Fr(1, 10))) for i in (1, 2, 3)]

    def unlisted():
        w.fk.norec.add([o["order_id"] for o in w.fk.orders if o["ticker"] == "S4-26DEC04X-A"][-1])
        w.fk.hit("S4-26DEC04X-A", Fr(1, 10))
    got = w.drive(was, 4000, hit + [(700, lambda: w.settle(2, "no")), (900, lambda: w.settle(1, "yes")),
                                    (1000, unlisted)])
    stop = load_json(w.paths.stop)
    ok(got == stop["reason"] == "UNCONFIRMED" and 1600 <= w.clk() - 1796100000 <= 1800 and
       re.fullmatch(r"the record of S4-26DEC04X-A's order [0-9a-f]{8}\.\.\. not found for 600 s", stop["detail"]),
       "the third version stops itself as on 2026-12-19: %s" % stop)
    with open(w.paths.var + "/service.log", "w", encoding="utf-8") as fh:
        fh.write("a %s b 777002 c %s d 0bad0bad-1111-4111-8111-222222222222 e 10.1.2.3 f 1777002\n"
                 "-----BEGIN PRIVATE KEY-----\nthe end, no newline" % (w.token, w.kid))
    before, asked = w.tree(), len(w.fk.log)
    with host(w, "why") as log:
        rc = mode_why()
    txt = log.getvalue()
    ok(rc == 0 and "G-WHY READ: class CLEAR; nothing unread" in txt and '"reason": "UNCONFIRMED"' in txt and
       "WHY stopped at " in txt and "WHY event: " in txt and "WHY the kernel out of memory: 1 lines" in txt and
       "WHY room taken:     2000000000 /\n" in txt and "G-STUDIO PASS: the studio is not installed" in txt and
       "WHY the attestation ends " in txt and "WHY Docker: Images: 1GB" in txt and " fill:4" in txt, "why's lines")
    ok(not any(x in txt for x in (w.token, w.kid, "0bad0bad-1111", "10.1.2.3")) and "cad5ba43..." in txt and
       w.tree() == before and len(w.fk.log) == asked and not REFUSED, "why prints no secret, writes and asks nothing")
    rc, txt = decide(w)
    ok(rc == 0 and txt.count("DRY RUN ") == 1 and "DECIDE START: 6 of 6" in txt and '"apart": []' in txt and
       '"with no record": 0' in txt and txt.count(" PASS\n") == 6, "the fourth version reads the order's record still "
                                                                   "unlisted and starts")
    w.fk.down.add("/portfolio/fills")
    rc, txt = decide(w, sleep=lambda x: (w.clk.sleep(x), w.fk.down.clear()))
    ok(rc == 0 and txt.count("DRY RUN ") == 2 and '"stop": "READ: "' in txt and "DECIDE START: 6 of 6" in txt,
       "an account unread waited out by dry runs, then START")
    w.settle(3, "no")
    w.fk.settles[-1]["_seen"] = 10 ** 9
    rc, txt = decide(w)
    ok(rc == 0 and '"lagging": ["S3-26DEC03X-A"]' in txt and '"apart": []' in txt, "a settlement listed late: START")
    w.fk.settles.pop()
    w.fk.positions["S3-26DEC03X-A"] = Fr(1, 10)
    ok(w.tree() == before and {m for m, _p, _q in w.fk.log[asked:]} == {"GET"} and not REFUSED,
       "decide writes nothing and asks Kalshi for reads alone")
    # its records, streamed, unpacked and read back
    raw = io.BytesIO()
    with host(w, "records") as log, km1_ready(km1, w.paths):
        rc = records_flow(km1, w.paths, raw, transport=w.fk.kalshi, clock=w.clk, sleep=w.clk.sleep)
    txt = log.getvalue()
    ok(rc == 0 and w.tree() == before and {m for m, _p, _q in w.fk.log[asked:]} == {"GET"} and not REFUSED,
       "records writes nothing and asks Kalshi for reads alone")
    src = ST_ROOT + "/stream.gz"
    with open(src, "wb") as fh:
        fh.write(raw.getvalue())
    good, docs, counts = unpack_flow(src, ST_ROOT + "/out")
    names = [d["name"] for d in docs]
    ok(good and set(NEED) <= set(names) and "km1--stop.json" in names and "km1--prove-1.json" in names and
       any(n.startswith("km1--journal--2026-12-0") for n in names) and not sum(counts.values()), "the stream unpacked")
    log_copy = read_text(ST_ROOT + "/out/km1--service.log")
    ok(log_copy == "a <telegram-token> b <chat-id> c cad5ba43... d 0bad0bad... e <an IPv4 address> f 1777002\n"
       "<a private key's form>-----\nthe end, no newline" and "SCRUBBED a bot token's form:0 a private key's form:1 an "
       "IPv4 address:1 chat-id:1 key-id:0 telegram-token:1" in txt, "every secret and form masked, counted")
    ok(read_text(ST_ROOT + "/out/km1--state.json") == read_text(w.paths.state) and
       len(read_text(ST_ROOT + "/out/venue--fills.jsonl").splitlines()) == 4 and
       len(read_text(ST_ROOT + "/out/venue--settlements.jsonl").splitlines()) == 2, "a file with nothing to cut whole")
    rows = read_text(ST_ROOT + "/out/km1--trades.csv").splitlines()
    ok(rows[0] == CSV and [x.split(",")[1:7] + x.split(",")[9:] for x in rows[1:]] ==
       [["S2-26DEC02X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "no", "0", "-0.086"],
        ["S1-26DEC01X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "yes", "0.1", "0.014"],
        ["S3-26DEC03X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "", "", ""],
        ["S4-26DEC04X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "", "", ""]], "the trades, to the cent")
    ok("RESULT all: settled 2, won 1, lost 1; contracts 0.20; cost 0.1720; result -0.0720 USD; -36.000 cents a "
       "contract; won 50.00%, needed 86.00%" in txt and "RESULT not settled: 2 positions, contracts 0.20, cost 0.1720 "
       "USD" in txt and "RESULT price 0.85-0.90: settled 2" in txt and "LEDGER KM1's own code over them: no stop" in txt
       and "fills 4, settlements 2" in txt and "READING units final 0" in txt, "the results")
    ok("STOPPED ORDER " + stop["detail"].split("order ")[1][:8] + " on S4-26DEC04X-A: not listed by Kalshi; orders of "
       "its market 0" in txt, "the order the stop names, not listed")
    with host(w, "records"), km1_ready(km1, w.paths):
        u, _T = open_reader(km1, w.paths, w.fk.kalshi, w.clk, w.clk.sleep)
        norec, w.fk.norec = w.fk.norec, set()
        listed = stopped_order(km1, u)
        w.fk.norec = norec
    text = read_text(w.paths.stop)
    w.stopped("DISK")
    none = stopped_order(km1, u)
    w.put(VAR + "/stop.json", text)
    ok(len(listed) == 1 and '"status": "executed"' in listed[0] and '"fill_count_fp": "0.10"' in listed[0] and
       none == ["STOPPED ORDER none named by the stop"], "its record once listed; a stop that names none")
    # a stream cut short, changed or lacking a file
    blob = gzip.decompress(raw.getvalue())

    def bad(data, has, name):
        with open(src, "wb") as fh:
            fh.write(gzip.compress(data))
        return fails(lambda: unpack_flow(src, ST_ROOT + "/" + name), has=has)
    ok(bad(blob[:blob.rindex(MARK)], "the stream ended", "b1") and
       bad(blob.replace(b"0.860000", b"0.870000", 1), "as sent", "b2") and
       bad(blob + b"x\n", "after the stream's end", "b3"), "a stream cut short, changed or run on is refused")
    i, j = blob.index(MARK + b'FILE {"name": "venue--resting'), blob.index(MARK + b'FILE {"name": "km1--trades')
    with open(src, "wb") as fh:
        fh.write(gzip.compress(blob[:i] + blob[j:].replace(b'DONE {"files": %d}' % len(docs), b'DONE {"files": %d}' % (
            len(docs) - 1))))
    ok(unpack_flow(src, ST_ROOT + "/b4")[0] is False, "a stream that lacks a needed file fails G-RECORDS")
    raw, kid, w.fk.kid = io.BytesIO(), w.fk.kid, "another"
    with host(w, "records") as log, km1_ready(km1, w.paths):
        rc = records_flow(km1, w.paths, raw, transport=w.fk.kalshi, clock=w.clk, sleep=w.clk.sleep)
    w.fk.kid = kid
    with open(src, "wb") as fh:
        fh.write(raw.getvalue())
    good, docs, _counts = unpack_flow(src, ST_ROOT + "/b5")
    ok(rc == 4 and "G-STREAM FAIL: Kalshi's rows did not read: Kalshi's fills of subaccount 1 did not read; the last "
       "answer that was no 200 /portfolio/fills: HTTP 401" in log.getvalue() and not good and
       {"km1--stop.json", "km1--orders.jsonl"} <= {d["name"] for d in docs} and w.tree() == before,
       "KM1's key refused: its own files sent whole all the same, and no PASS")
    # the reader refuses what KM1 would do, and both hooks refuse a write whatever asks for it
    with host(w, "decide"), km1_ready(km1, w.paths):
        u, _T = open_reader(km1, w.paths, w.fk.kalshi, w.clk, w.clk.sleep)
        ok(all(fails(lambda f=f: getattr(u, f)(), has="refused") for f in (
            "place", "cancel", "stop", "shutdown", "scan_pass", "book_cycle", "step", "turn", "begin", "idle",
            "run")) and
           fails(lambda: u.k.call("POST", "/portfolio/events/orders", body={}), has="refused") and
           fails(lambda: u.k.call("DELETE", "/portfolio/events/orders"), has="refused") and
           fails(lambda: u.hold("UNRECONCILED", "1"), km1.Wait), "no order, cancel, stop or hold by a reader")
        u.note("km1-x", key="k", status="sent")
        ok(u.orders["km1-x"]["status"] == "sent" and u.save() is None and u.report("x") is True and
           w.tree() == before, "a reader's notes stay in memory")
        ok(fails(lambda: w.R.append_order(w.paths, {"coid": "x"}), (GuardError, km1.GuardError)) and
           fails(lambda: w.R.write_atomic(w.paths.state, b"x"), (GuardError, km1.GuardError)) and
           fails(lambda: open(w.paths.state, "a"), (GuardError, km1.GuardError)) and w.tree() == before,
           "a write by KM1's own functions refused")
    n_refused = len(REFUSED) + len(km1.REFUSED)
    ok(n_refused >= 3, "the refusals counted")
    REFUSED.clear()
    km1.REFUSED.clear()
    # the table and the checks over the same world: each ground, each condition
    for reason, want in (("NO EARN", 5), ("LOSS", 5), ("FOREIGN", 5), ("TAKER", 5), ("DISK", 0), ("Стоп", 0),
                         ("UNRECONCILED", 0), (None, 0)):
        w.stopped(reason)
        rc, txt = decide(w)
        ok(rc == want and ("DECIDE START" in txt) == (want == 0) and (want == 0 or "HOLD: D1 D3 D4" in txt),
           "the ground %s: %s" % (reason, want))
    w.props(ActiveState="active", SubState="running")
    ok(decide(w)[0] == 6, "no stop record and KM1 running: RUNNING")
    w.stopped("DISK")
    for change, undo, d in (
            (lambda: setattr(w, "free", ROOM // 1000), lambda: setattr(w, "free", 8 * 10 ** 6), "HOLD: D5"),
            (lambda: w.put("/proc/meminfo", "MemAvailable:  224812 kB\n"),
             lambda: w.put("/proc/meminfo", "MemAvailable:  400000 kB\n"), "HOLD: D6"),
            (lambda: w.props(UnitFileState="disabled"), lambda: w.props(), "HOLD: D2"),
            (lambda: w.put(UNIT_FILE, "\n", "a"), lambda: w.put(UNIT_FILE, read_text(os.path.join(was_svc, UNIT))),
             "HOLD: D2"),
            (lambda: w.put(VAR + "/prove-1.json", "{}"), lambda: w.put(VAR + "/prove-1.json", json.dumps(
                {"code_sha256": WAS_FILES["km1-bot.py"], "pass": True})), "HOLD: D2"),
            (lambda: setattr(w.fk, "cash", w.fk.cash + 5), lambda: setattr(w.fk, "cash", w.fk.cash - 5), "HOLD: D3"),
            (lambda: w.fk.positions.update({"S3-26DEC03X-A": Fr(2, 10)}),
             lambda: w.fk.positions.update({"S3-26DEC03X-A": Fr(1, 10)}), "HOLD: D3")):
        change()
        rc, txt = decide(w)
        undo()
        ok(rc == 5 and d + "\n" in txt and decide(w)[0] == 0, "a condition unmet: %s" % d)
    ok("%d" % ROOM in txt and not decide_checks("CLEAR", {}, {"UnitFileState": "enabled"}, KM1_FILES, True, True, ROOM,
                                                MEM_FLOOR, {"holds": True, "reading": "EARN"})[
            "D2 KM1's third version, its files and its unit file as TZ-72 installed them, the unit enabled, its prove "
            "on record"] and
       all(decide_checks("CLEAR", {}, {"UnitFileState": "enabled"}, WAS_FILES, True, True, ROOM, MEM_FLOOR,
                         {"holds": True, "reading": "EARN"}).values()), "D2's files, and the bounds themselves")
    foreign = {"fill_id": "f-x", "order_id": "another", "ticker": "S9-X-A", "outcome_side": "yes", "count_fp": "1.00",
               "yes_price_dollars": "0.8600", "fee_cost": "0.00", "is_taker": False, "ts": 1796100001, "_seen": 0}
    w.fk.fills.append(foreign)
    rc, txt = decide(w)
    ok(rc == 5 and "FOREIGN: a fill on S9-X-A" in txt and "HOLD: D3" in txt, "a fill not KM1's: HOLD")
    w.fk.fills.pop()
    rest = {"order_id": "0bad0bad-9", "client_order_id": "zz", "ticker": "S9-X-A", "side": "bid", "status": "resting",
            "_hist": [(0, "resting")], "_exp": w.clk() + 10 ** 6, "_fill": Fr(0), "_rem": Fr(1), "_y": Fr(1, 2)}
    w.fk.orders.append(rest)
    ok(decide(w)[0] == 5, "an order resting on subaccount 1: HOLD")
    w.fk.orders.pop()
    # the third version's stop cleared by its own code; the fourth proved over its tree by its own reprove, its stop
    # cleared, started - and G-LIVE
    w.put(VAR + "/stop.json", json.dumps(stop))
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        rcs = [was.clear_stop(w.paths, tg_transport=w.fk.telegram),
               km1.mode_reprove(w.paths, w.fk.kalshi, w.fk.telegram, clock=w.clk, sleep=w.clk.sleep),
               km1.clear_stop(w.paths, tg_transport=w.fk.telegram)]
    ok(rcs == [0, 0, 0] and "G-REPROVE PASS" in said.getvalue() and not os.path.exists(w.paths.stop) and
       sorted(n for n in os.listdir(w.paths.stops)) == ["1-reprove.json", "2-UNCONFIRMED.json", "3-reprove.json"] and
       load_json(w.paths.var + "/prove-2.json")["code_sha256"] == KM1_FILES["km1-bot.py"],
       "the fourth version proved over the third's tree: %s" % said.getvalue()[-900:])
    w.clk.sleep(60)
    since = w.clk()
    ok(w.drive(km1, 900) is None, "the fourth version runs on after its start")
    w.props(ActiveState="active", SubState="running", Result="success")
    with host(w, "live") as log:
        rc = mode_live(str(int(since)))
    txt = log.getvalue()
    ok(rc == 0 and "G-LIVE PASS: 5 of 5" in txt and w.kid not in txt, "G-LIVE")
    ev = events_since(w.root + VAR, since)
    p = {"ActiveState": "active", "SubState": "running"}
    ok([all(live_checks(*x)[0].values()) for x in (
        (p, None, ev), (dict(p, ActiveState="failed"), None, ev), (p, {"reason": "x"}, ev),
        (p, None, ev + [{"k": "error"}]), (p, None, ev + [{"k": "start"}]), (p, None, ev + [{"k": "stop"}]),
        (p, None, [e for e in ev if e["k"] != "scan"]), (p, None, [e for e in ev if e["k"] != "result"]),
        (p, None, [dict(e, code_sha256="0") if e["k"] == "start" else e for e in ev]))] ==
       [True] + [False] * 8, "G-LIVE's checks, each failing alone")
    # why where a fact does not read
    w.put(VAR + "/stop.json", "{")
    with host(w, "why") as log:
        rc = mode_why()
    ok(rc == 4 and "WHY unread the stop record" in log.getvalue() and "G-WHY UNREAD" in log.getvalue() and
       "G-STUDIO" in log.getvalue(), "an unreadable stop record named, the read gone on")
    ok(not REFUSED and not km1.REFUSED and not was.REFUSED, "nothing else refused")
    shutil.rmtree(ST_ROOT)
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))
    return 0



def selftest_capture(k0):
    """What the capture host adds: TZ-56a's code pointed here, and the Release's assets made twice to the same bytes."""
    os.makedirs(ST_ROOT + "/records")
    for name, data in (("km1--state.json", b"{}\n"), ("venue--fills.jsonl", b"a\n" * 999)):
        with open(ST_ROOT + "/records/" + name, "wb") as fh:
            fh.write(data)
    a, b = (release_assets(k0, ST_ROOT + "/records", ST_ROOT + "/release") for _n in range(2))
    assert a == b and [x["asset"] for x in a] == ["km1--state.json.gz", "venue--fills.jsonl.gz"], "SELFTEST FAIL: pack"
    with gzip.open(ST_ROOT + "/release/venue--fills.jsonl.gz", "rb") as fh:
        assert fh.read() == b"a\n" * 999, "SELFTEST FAIL: an asset's bytes"
    assert all(getattr(k0, n) == v for n, v in K0_SET.items()) and set(CAPTURE) | set(KALSHI) == {
        "fingerprint", "number", "scratch", "unpack", "pack", "verify", "reclaim", "why", "records", "decide", "live"}
    with open(ST_ROOT + "/records/km1--x.json", "w", encoding="utf-8") as fh:
        fh.write("{}\nat 10.1.2.3\n")
    try:
        release_assets(k0, ST_ROOT + "/records", ST_ROOT + "/release")
        said = ""
    except AssertionError as exc:
        said = str(exc)
    assert "km1--x.json holds 1 forms" in said and not os.path.exists(ST_ROOT + "/release/km1--x.json.gz"), \
        "SELFTEST FAIL: a file that holds an address packed"
    shutil.rmtree(ST_ROOT)
    out("SELFTEST PASS: the capture host's 4 of 4 checks")

# ---- main -----------------------------------------------------------------------------------------------------------


def main(argv):
    assert argv, "modes: %s" % " ".join(sorted(CAPTURE) + sorted(KALSHI) + ["selftest"])
    mode, rest = argv[0], argv[1:]
    n = {"scratch": 1, "unpack": 1, "live": 1, "selftest": 2, "reclaim": -1}.get(mode, 0)
    assert (mode in CAPTURE or mode in KALSHI or mode == "selftest") and (len(rest) == n or n < 0 and rest), argv
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode == "selftest" or (mode in KALSHI) == is_kalshi_host(), "BLOCKED: %s on the other host" % mode
    k0, rc = None, 1
    LOG[0] = sys.stderr if mode == "records" else sys.stdout
    try:
        if mode in CAPTURE:
            k0 = capture()
            k0.MODE[0] = CAPTURE[mode]
            fn = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "verify": k0.mode_verify,
                  "scratch": k0.mode_scratch, "unpack": mode_unpack, "pack": lambda: mode_pack(k0),
                  "reclaim": lambda *t: k0.mode_reclaim(list(t))}[mode]
            rc = fn(*rest) or 0
            return rc
        if mode == "selftest":
            rc = mode_selftest(*rest)     # before TZ-56a's file: its hook refuses the Kalshi host's processes
            if not is_kalshi_host():
                k0 = capture()
                k0.MODE[0] = "selftest"
                k0.mode_selftest()
                k0.MODE[0] = "pack"
                selftest_capture(k0)
            return rc
        MODE[0] = mode
        if mode in ("why", "live"):
            rc = mode_why() if mode == "why" else mode_live(rest[0])
            return rc
        km1 = load_km1(STAGED)
        if mode == "decide":
            rc = decide_flow(km1, km1.P)
        else:
            with km1_ready(km1, km1.P):
                rc = records_flow(km1, km1.P, sys.stdout.buffer)
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hooks %d; exit %s" % (
            peak(), len(REFUSED) + (len(k0.REFUSED) if k0 else 0), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        out("ASSERT %s" % cut(str(exc)))
        sys.exit(1)
