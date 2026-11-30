#!/usr/bin/env python3
"""K2's unit - the favourite bought at a price in [0.80, 0.95) within the day before a market's end and held to
settlement, live at 0.10 contract on Kalshi, from the Kalshi host in Stockholm (CANON PART II, K2; TZ-59).

The key Kalshi reads was born on this host (TZ-58): /etc/kalshi-bot holds its private half, which no mode prints,
and its Key ID; its scopes are read and write::trade - it trades and cannot withdraw. The account holds what the
Boss entrusts to K2, and this unit never lets its money out and not back - its fills' cost and fees less its
settlements' revenue, the venue's own records - pass LIMIT, so that it cannot lose more even were every open
position to lose at once.

    serve          the unit, as systemd runs it: every SCAN_S Kalshi's markets ending within LOOKAHEAD_S, page by
                   page; in each, the markets in their last day whose favourite's ask lies in [LO, HI); one market a
                   series and day of its end, bought at its ask for SIZE contract, immediate or cancel, under the
                   ceiling; every LEDGER_S the venue's fills, settlements, positions and balance, each fill known by
                   the venue's record of its order and the account's positions read again until they agree; its
                   positions settled, grouped into K2's units, and K2's reading at every CHECK_EVERY units; reports
                   and the one command that acts, «Стоп», in the Boss's pinned Telegram chat. It stops - every
                   resting order of its subaccount cancelled, a stop record that holds across restarts and boots,
                   exit 3 - on «Стоп», on its realized loss reaching LOSS_STOP, on K2 reading NO EARN, on its money
                   and the venue's balance apart RECON_STRIKES reads running, on a fill or settlement not its own,
                   on a fill unconfirmed for PENDING_MAX_S, on its key refused, on the clock and on the disk floor.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    logins         G-LOGINS: every login this host accepted since its boot, the accounts that can log in and
                   their keys (map section 7 item 212); exit 4 on FAIL
    find-chat      the bot's chat pinned: the one private chat that sent /start in its last day of updates
    ready          G-READY: the account and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts - the reads, Telegram, one scan and its
                   first position bought through the unit's own order path, its fill confirmed by the venue's fills
                   and positions, its fee and the balance read; then the stop's drill: the Boss's «Стоп», every
                   resting order cancelled, the stop record written. Its record is prove-N.json; exit 4 on FAIL
    reprove        G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it, its order path
                   TZ-59b's and proved there - every record of the account read naming subaccount SUB and read naming
                   none, the two equal while no other subaccount has traded; the venue's records ingested, every order
                   of the unit's confirmed and its subaccount's cash on shard 0, as Kalshi lists it, reconciled;
                   then the stop's drill. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
                   the unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it: its file, its state, its exits
    selftest       every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi
                   and Telegram

Ed25519 and Kalshi's client are TZ-58's, the test's capital and reading K0's: each taken by name from its frozen file
beside this one, by that file's SHA-256 - nothing else of either file runs (load_frozen). IPv4 alone: every lookup
asks AF_INET, every socket is AF_INET, the audit hook refusing any other. No mode prints the private key, the bot's
token, an address, the chat's id, or more of the Key ID or an order's id than its first eight characters.

Written for CryptoTZ/TZ-59-k2-unit.md, corrected by CryptoTZ/TZ-59a-k2-unit.md - the hook lets every mode open the
null device, the self-test runs every mode under its own policy - and by CryptoTZ/TZ-59b-k2-unit.md, which replaces
both: G-LOGINS admits the Boss's own root login of 2026-11-28 15:07:03 UTC and dates wtmp's sessions, the image's
before the boot set apart; and by CryptoTZ/TZ-63-km1-account.md: K2's money lives on the account's primary
subaccount, SUB, and every read of the account and the cancel of every order name it - where none is named Kalshi
serves the fills, settlements and orders of every subaccount, and KM1 trades from a subaccount of its own - and the
mode reprove proves this code over the unit's own state before it serves it; and by CryptoTZ/TZ-63a-k2-balance.md:
SUB's cash is read from Kalshi's listing of subaccount balances, since the balance_breakdown of GET /portfolio/balance
counts every subaccount's cash on a shard, read naming one or not (TZ-63's report). The TZ is the specification.
"""

import ast
import base64
import builtins
import collections
import contextlib
import datetime
import decimal
import email.utils
import hashlib
import http.client
import io
import json
import math
import os
import re
import socket
import ssl
import subprocess
import sys
import time
import traceback
import types
import urllib.parse
from decimal import Decimal as D
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("k2-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "k2-bot.py"

# ---- where it lives -----------------------------------------------------------------------------------------------

SVC = "/root/k2-bot-svc"                 # this file and the two frozen files it takes rules from
ETC = "/etc/kalshi-bot"                  # the key, its Key ID, the bot's token and the pinned chat
VAR = "/var/lib/k2-bot"                  # the unit's state, orders, journal, prove records and stop
UNIT = "k2-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
CAPTURE_MARK = "/var/lib/btc-recorder"   # the capture host's identity (map section 6): never this unit's host
PRIMARY = "/root/btc-5m-twap"
LIVE_HOSTNAME = "vs-2348"                # the live host in Sofia, by its first label (map section 7 item 180)
LIVE_HOST_KEY = ("ssh-ed25519", "SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw")
KALSHI_HOST_KEY = ("ssh-ed25519", "SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI")   # map section 6
EXECUTOR_KEY = "SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II"   # the Executor's key to this host
B_SSH_AT = 1795909320                    # 2026-11-28T23:42:00Z: TZ-58's B-SSH; before it root took passwords
BOSS_LOGIN_AT = 1795878423               # 2026-11-28T15:07:03Z: the Boss's own root login by password (TZ-59b)
HOST_KEY_DIR = "/etc/ssh"
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/l1-bot", "/etc/l1-bot",
             "/var/lib/adv3-bot", "/etc/adv3-bot", "/var/lib/liq-guard", "/etc/liq-guard")

FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask",
              "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["C60", "ALPHA_INV", "dec60", "bet_log", "threshold", "reading"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR, svc=SVC):
        self.etc, self.var, self.svc = etc, var, svc
        self.key, self.pub, self.keyid = etc + "/ed25519.key", etc + "/ed25519.pub", etc + "/key-id"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.state = var + "/state.json"
        self.orders = var + "/orders.jsonl"
        self.series = var + "/series.json"
        self.stop = var + "/stop.json"
        self.stops = var + "/stops"
        self.journal = var + "/journal"


P = Paths()

# ---- the venues -----------------------------------------------------------------------------------------------------

UA = "btc-5m-twap-k2"
K_HOST = "external-api.kalshi.com"       # Kalshi's recommended production host (TZ-58 section 1.6)
K_PREFIX = "/trade-api/v2"
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second, half the Basic tier's read budget
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- K2's terms: TZ-59 section 1 -----------------------------------------------------------------------------------

LO, HI = Fr(4, 5), Fr(19, 20)            # K0's band: a price p with 0.80 <= p < 0.95
SPREAD_MAX = Fr(1, 20)                   # the favourite's own bid within 0.05 of its ask
SIZE, SIZE_TEXT = Fr(1, 10), "0.10"      # contracts an order
LIMIT = Fr(50)                           # USD: money out and not back never passes it
LOSS_STOP = LIMIT - 1                    # USD: the realized loss at which the unit stops
WINDOW_S = 86400                         # a market's last day
LATE_S = 21600                           # bought at most this long past its expected end
CLOSE_GUARD_S = 60                       # and never in its last minute before its close
LOOKAHEAD_S = 7 * 86400                  # the listing: markets closing within a week
PAGE_LIMIT, PAGES_MAX = 1000, 400        # a listing page, and the pages a pass reads at most
SHARD = 0                                # the account's money is on shard 0 alone
SUB = 0                                  # the account's primary subaccount, K2's (TZ-63): every read of the account
                                         # and the cancel of every order name it - unnamed, Kalshi serves them all
FEE_TYPES = ("quadratic", "quadratic_with_maker_fees")
ATTESTED = ("Sports", "Elections", "Entertainment")
ATTEST_MARGIN_S = 3600                   # attested categories skipped an hour before the attestation ends
TAKER = Fr(7, 100)
CENTICENT = Fr(1, 10000)
SALT = "TZ-59-K2"

# K2's reading: Ville's inequality on two betting capitals over its units, K0's bet_log and reading
DELTA = Fr(1, 100)                       # NO EARN's null: at least one cent a contract
M_E, M_N = Fr(1, 2), (1 + DELTA) / 2     # x = (y + 1) / 2: EARN's null mean x at most 1/2, NO EARN's at least
D_E, D_N = Fr(1, 100), Fr(1, 100)        # the alternatives: +2 cents (EARN) and -1 cent (NO EARN) a contract
CAP_E, CAP_N = Fr(1, 2) / M_E, Fr(1, 2) / (1 - M_N)   # 1 and 100/99: every factor at least 1/2
CHECK_EVERY = 100                        # the reading is made at every 100th unit
SETTLE_LAG_S = 3600                      # a unit counts once final an hour before the check
K0_MEAN = Fr(38, 1000)                   # K0 on Kalshi: +3.80 cents a contract after the fee (TZ-56a)

# cadences and bounds
SCAN_S, LEDGER_S, TG_POLL_S, TG_IDLE_S = 300, 60, 5, 20
ATTEST_S, HEALTH_S = 3600, 3600
DAILY_AT_S = 300                         # the day's summary five minutes into the UTC day
REMIND_S = 86400                         # the attestation's reminder a day before it ends
READS, READ_GAP_S = 30, 1.0              # the prove's reads of its fill and of the balance
PENDING_MAX_S = 600                      # a fill unconfirmed this long stops the unit
RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
PROVE_ORDERS = 5                         # the prove's orders at most, until one fills
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
DISK_FLOOR = 2147483648 + 100000000      # journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 96000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 230,208,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60

# ---- the audit hook: TZ-59b section 2 as a pure function, and the hook that applies it ----------------------------

IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST),
       "reprove": (K_HOST, TG_HOST), "find-chat": (TG_HOST,), "clear-stop": (TG_HOST,)}
EXECS = {"logins": ("journalctl", "last"), "unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove", "reprove")
WRITERS = {"serve": "var", "prove": "var", "reprove": "var", "clear-stop": "var", "find-chat": "chat"}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS


class GuardError(RuntimeError):
    pass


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


def _write_ok(mode, p, paths):
    if mode == "selftest":
        return _under(p, paths.var) or _under(p, paths.etc) or "/k2-selftest-" in p
    where = WRITERS.get(mode)
    if where == "var":
        return _under(p, paths.var)
    return where == "chat" and p in (paths.chat, paths.chat + ".new")


def policy(mode, event, args, paths=None):
    """None where TZ-59b section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    paths = paths or P
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in EXECS:
            return None
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if isinstance(addr, (str, bytes)) and mode in EXECS:
            return None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        return "a listing under another unit's tree" if p and any(_under(p, r) for r in PROTECTED) else None
    if event in CHANGE_EVENTS:
        paths_ = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths_ = paths_[:1]
        for p in paths_:
            if p is not None and not _write_ok(mode, p, paths):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        if any(_under(p, r) for r in PROTECTED):
            return "an open under another unit's tree"
        if p == paths.key and mode not in SIGNING + ("selftest",):
            return "the private key opened in mode %s" % mode
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if _writing(wmode, flags) and not _write_ok(mode, p, paths):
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


HOOK_PATHS = [P]
sys.addaudithook(_audit)

# ---- small helpers -------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def day_text(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%d")


def iso_epoch(s):
    """An ISO-8601 instant as epoch seconds, a float; None where it does not read. Pure."""
    try:
        return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except (AttributeError, ValueError):
        return None


def fr(x):
    """A fixed-point dollar or count string as a Fraction; None where it is not one. Pure."""
    if not isinstance(x, str) or not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", x):
        return None
    return Fr(x)


def fx(s):
    """A Fraction from its own text, as this unit writes it. Pure."""
    return Fr(s) if isinstance(s, str) else None


def sub_cash(rows, sub, shard):
    """A subaccount's cash on a shard from Kalshi's listing of subaccount balances, GET
    /portfolio/subaccounts/balances: the balance of its one row; None where the listing did not read or holds no such
    row, or more than one (TZ-63a). Pure."""
    found = [r for r in rows or [] if isinstance(r, dict) and r.get("subaccount_number") == sub and
             r.get("exchange_index") == shard]
    return fr(found[0].get("balance")) if len(found) == 1 else None


def usd(x, places=2):
    """Dollars for a message: a comma, a minus sign where negative. Pure."""
    q = D(x.numerator) / D(x.denominator)
    return format(q.quantize(D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN), "f").replace(".", ",")


def usd_signed(x, places=2):
    return ("+" if x >= 0 else "") + usd(x, places)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    with open(path, "rb") as fh:
        return sha256_bytes(fh.read())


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


def ensure_dir(path):
    os.makedirs(path, mode=0o700, exist_ok=True)


def write_private(path, data):
    """A new file of `data`, created exclusively, 0600, flushed to the disk."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)


def write_atomic(path, data):
    """`data` into `path` by a new file renamed over it, 0600, flushed to the disk."""
    tmp = path + ".new"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)


def file_state(path):
    try:
        st = os.stat(path)
    except OSError:
        return "absent"
    return "file mode %04o uid %d bytes %d" % (st.st_mode & 0o7777, st.st_uid, st.st_size)


def private_file_ok(path):
    try:
        st = os.stat(path)
    except OSError:
        return False
    return os.path.isfile(path) and not os.path.islink(path) and st.st_mode & 0o077 == 0 and st.st_uid == \
        os.getuid()


def meminfo(text):
    found = {}
    for line in text.split("\n"):
        f = line.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            found[f[0][:-1]] = int(f[1]) * (1024 if len(f) > 2 and f[2] == "kB" else 1)
    return found


def mem_available():
    return meminfo(read_text("/proc/meminfo", "")).get("MemAvailable", 0)


def disk_available(path="/"):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize


def floors(read=mem_available, sleep=time.sleep, disk=disk_available, mem_floor=MEM_FLOOR, disk_floor=DISK_FLOOR):
    """At a mode's start: MemAvailable read up to MEM_READS times MEM_WAIT_S apart, the first at or above its floor
    passing; the available bytes of / at or above DISK_FLOOR."""
    for k in range(1, MEM_READS + 1):
        m = read()
        out("MemAvailable read %d: %d bytes, floor %d" % (k, m, mem_floor))
        if m >= mem_floor:
            break
        assert k < MEM_READS, "BLOCKED: MemAvailable below %d at %d reads" % (mem_floor, MEM_READS)
        sleep(MEM_WAIT_S)
    avail = disk()
    out("available on /: %d bytes, floor %d" % (avail, disk_floor))
    assert avail >= disk_floor, "BLOCKED: %d bytes available on /, below %d" % (avail, disk_floor)


def peak_line():
    import resource
    return "peak %d bytes; refused %d; lookups %d, requests %d" % (
        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(REFUSED), COUNTS["lookups"],
        COUNTS["requests"])

# ---- the frozen files: TZ-58's Ed25519 and Kalshi's client, K0's capital and reading ------------------------------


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
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source - its
    own lines, under its own name - after its bytes are asserted at `sha`; every name they read is one of them or of
    `env`. Nothing else of the file runs."""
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


def frozen(svc=None):
    """TZ-58's signing and client and K0's test, loaded once from the files beside this one."""
    if not RULES:
        here = svc or os.path.dirname(os.path.abspath(__file__))
        RULES["k"] = load_frozen(os.path.join(here, FROZEN["tz58"][0]), FROZEN["tz58"][1], TZ58_NAMES,
                                 {"base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os,
                                  "re": re, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA, "K_HOST": K_HOST,
                                  "K_PREFIX": K_PREFIX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                                  "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
        RULES["t"] = load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], TZ56_NAMES,
                                 {"decimal": decimal, "D": D, "Fr": Fr})
    return RULES["k"], RULES["t"]

# ---- the network: IPv4 alone, one kept connection a host -----------------------------------------------------------


def resolve4(host):
    infos = socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)
    addrs = [i[4][0] for i in infos if i[0] == socket.AF_INET]
    assert addrs, "no IPv4 address for %s" % host
    RESOLVED.update(addrs)
    return addrs[0]


class Conn4(http.client.HTTPSConnection):
    """An HTTPS connection over a socket of AF_INET this process opens itself to an address it resolved."""

    def connect(self):
        addr = resolve4(self.host)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        try:
            sock.connect((addr, self.port))
            self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
        except BaseException:
            sock.close()
            raise


class Link:
    """One host's kept connection: TZ-58's transport's answer - (status, headers, body, None, ms) - over one
    connection reused while the host keeps it, opened again after an error or a close. A request is sent once: an
    error raises, and the caller decides."""

    def __init__(self, host, timeout=TIMEOUT_S):
        self.host, self.timeout, self.conn, self.ctx = host, timeout, None, ssl.create_default_context()

    def close(self):
        if self.conn is not None:
            self.conn.close()
            self.conn = None

    def __call__(self, method, host, path_qs, headers, body=None, timeout=None):
        assert host == self.host, "a link of %s asked for %s" % (self.host, host)
        COUNTS["requests"] += 1
        if self.conn is None:
            self.conn = Conn4(self.host, 443, timeout=timeout or self.timeout, context=self.ctx)
        self.conn.timeout = timeout or self.timeout
        if self.conn.sock is not None:
            self.conn.sock.settimeout(self.conn.timeout)
        t0 = time.perf_counter_ns()
        try:
            self.conn.request(method, path_qs, body=body, headers=dict(headers))
            resp = self.conn.getresponse()
            data = resp.read()
            hdrs = {k.lower(): v for k, v in resp.getheaders()}
            if resp.will_close:
                self.close()
        except BaseException:
            self.close()
            raise
        if hdrs.get("content-encoding") == "gzip":
            import gzip
            data = gzip.decompress(data)
        return resp.status, hdrs, data, None, (time.perf_counter_ns() - t0) // 1000000

# ---- Telegram: the Boss's pinned chat, the reports and the one command that acts -----------------------------------

KEYBOARD = {"keyboard": [[{"text": "Стоп"}, {"text": "Статус"}]], "resize_keyboard": True, "is_persistent": True}


def tg_command(text):
    """A message's command: stop, status, start, or other. Pure."""
    t = " ".join((text or "").split()).casefold()
    if t in ("стоп", "/stop", "stop"):
        return "stop"
    if t in ("статус", "/status", "status"):
        return "status"
    if t.startswith("/start"):
        return "start"
    return "other"


def chat_commands(updates, chat):
    """The pinned chat's commands among Telegram updates, in order: (update_id, command); every other chat's message
    is ignored. Pure."""
    found = []
    for u in updates:
        m = u.get("message") if isinstance(u, dict) else None
        if not isinstance(m, dict) or not isinstance(u.get("update_id"), int):
            continue
        if (m.get("chat") or {}).get("id") != chat:
            continue
        found.append((u["update_id"], tg_command(m.get("text"))))
    return found


def start_chats(updates):
    """The private chats that sent /start among Telegram updates, sorted. Pure."""
    found = set()
    for u in updates:
        m = u.get("message") if isinstance(u, dict) else None
        c = (m or {}).get("chat") if isinstance(m, dict) else None
        if isinstance(c, dict) and c.get("type") == "private" and isinstance(c.get("id"), int) \
                and tg_command(m.get("text")) == "start":
            found.add(c["id"])
    return sorted(found)


class TgError(RuntimeError):
    pass


class Tg:
    """The bot's own Telegram: its token in the request path alone, never printed; its one chat."""

    def __init__(self, link, token, chat):
        self.link, self.token, self.chat, self.sent = link, token, chat, 0

    def call(self, method, wait=0, **params):
        body = json.dumps(params).encode("utf-8")
        try:
            status, _h, data, _s, _ms = self.link("POST", TG_HOST, "/bot%s/%s" % (self.token, method),
                                                 [("User-Agent", UA), ("Content-Type", "application/json"),
                                                  ("Accept", "application/json")], body, timeout=TIMEOUT_S + wait)
        except (OSError, http.client.HTTPException, ssl.SSLError) as exc:
            raise TgError("telegram %s: %s" % (method, type(exc).__name__))
        try:
            doc = json.loads(data.decode("utf-8"))
        except ValueError:
            doc = None
        if not (isinstance(doc, dict) and doc.get("ok") is True):
            raise TgError("telegram %s: %s %s" % (method, doc.get("error_code") if isinstance(doc, dict) else status,
                                                  doc.get("description") if isinstance(doc, dict) else ""))
        return doc["result"]

    def send(self, text, silent=False):
        self.call("sendMessage", chat_id=self.chat, text=text[:4000], reply_markup=KEYBOARD,
                  disable_web_page_preview=True, disable_notification=silent)
        self.sent += 1

    def updates(self, offset, wait=0):
        params = {"timeout": int(wait), "allowed_updates": ["message"]}
        if offset is not None:
            params["offset"] = offset
        return self.call("getUpdates", wait=wait, **params)


def read_token(paths):
    assert private_file_ok(paths.token), "BLOCKED: %s: %s" % (paths.token, file_state(paths.token))
    t = (read_text(paths.token) or "").strip()
    assert re.fullmatch(r"[0-9]{5,12}:[A-Za-z0-9_-]{30,64}", t), "BLOCKED: %s holds no bot token" % paths.token
    return t


def read_chat(paths):
    assert private_file_ok(paths.chat), "BLOCKED: %s: %s" % (paths.chat, file_state(paths.chat))
    c = (read_text(paths.chat) or "").strip()
    assert re.fullmatch(r"-?[0-9]+", c), "BLOCKED: %s holds no chat" % paths.chat
    return int(c)

# ---- K2's rule: the market, its last day, its favourite and its key - pure -----------------------------------------


def market_end(m):
    """The instant a market's last day ends: its expected expiration where Kalshi gives one before its close - a game,
    which closes when it is decided - else its close; None where its close does not read. Pure."""
    c, e = iso_epoch(m.get("close_time")), iso_epoch(m.get("expected_expiration_time"))
    if c is None:
        return None
    return e if e is not None and e < c else c


def market_ok(m):
    """A binary market of Kalshi's trading now on the shard that holds the account's money. Pure."""
    return (isinstance(m, dict) and m.get("market_type") == "binary" and m.get("status") == "active"
            and m.get("exchange_index") == SHARD and isinstance(m.get("ticker"), str)
            and isinstance(m.get("event_ticker"), str) and "-" in m["event_ticker"])


def in_window(m, now):
    """Whether `now` lies in the market's last day: from its end less WINDOW_S, until LATE_S past its end and
    CLOSE_GUARD_S before its close. Pure."""
    c, e = iso_epoch(m.get("close_time")), market_end(m)
    return e is not None and c is not None and e - WINDOW_S <= now < min(e + LATE_S, c - CLOSE_GUARD_S)


def series_of(m):
    return m["event_ticker"].split("-", 1)[0]


def key_of(m):
    """K2's key: the market's series and the UTC day of its end - K0's group; one position a key. Pure."""
    return "%s|%s" % (series_of(m), day_text(market_end(m)))


def favourite(m):
    """(side, its price, the order's Yes price text, the size at it) where the favourite can be bought in [LO, HI):
    Yes at its ask, or No at its ask - 1 less the Yes bid, an order selling Yes at the Yes bid; the book two-sided,
    its two faces agreeing, its spread at most SPREAD_MAX and at least SIZE at the price. None otherwise. Pure."""
    yb, ya = fr(m.get("yes_bid_dollars")), fr(m.get("yes_ask_dollars"))
    nb, na = fr(m.get("no_bid_dollars")), fr(m.get("no_ask_dollars"))
    sb, sa = fr(m.get("yes_bid_size_fp")), fr(m.get("yes_ask_size_fp"))
    if None in (yb, ya, nb, na, sb, sa) or na != 1 - yb or nb != 1 - ya:
        return None
    if not (0 < yb < ya < 1) or ya - yb > SPREAD_MAX:
        return None
    if LO <= ya < HI and sa >= SIZE:
        return ("yes", ya, m["yes_ask_dollars"], sa)
    if LO <= na < HI and sb >= SIZE:
        return ("no", na, m["yes_bid_dollars"], sb)
    return None


def rank(ticker):
    """A market's place among its key's candidates of one page: SHA-256 of the salt and its ticker. Pure."""
    return hashlib.sha256(("%s|%s" % (SALT, ticker)).encode("utf-8")).hexdigest()


def page_candidates(markets, now, owned, refused, skip):
    """One listing page's candidates, by rank: for every key neither owned nor skipped, its best-ranked market in its
    last day whose favourite can be bought in the band and which the venue has not refused; with the page's counts.
    Pure."""
    best, n = {}, collections.Counter()
    for m in markets:
        n["markets"] += 1
        if not market_ok(m):
            continue
        n["active"] += 1
        if not in_window(m, now):
            continue
        n["window"] += 1
        f = favourite(m)
        if f is None:
            continue
        n["band"] += 1
        k = key_of(m)
        if k in owned or k in skip or m["ticker"] in refused:
            n["taken"] += 1
            continue
        r = rank(m["ticker"])
        if k not in best or r < best[k][0]:
            best[k] = (r, m, f)
    return [(m, f) for _r, m, f in sorted(best.values(), key=lambda x: x[0])], n


def series_allowed(s, now, attest_exp):
    """(allowed, why not) of a market's series: a quadratic taker fee, and a category the location attestation
    gates only while it holds ATTEST_MARGIN_S ahead. Pure."""
    if not isinstance(s, dict):
        return False, "series unread"
    if s.get("fee_type") not in FEE_TYPES:
        return False, "fee type %s" % s.get("fee_type")
    if s.get("category") in ATTESTED and not (isinstance(attest_exp, (int, float))
                                              and now < attest_exp - ATTEST_MARGIN_S):
        return False, "attestation"
    return True, None


def fee_model(p, count, mult):
    """Kalshi's taker fee of a fill, M x 0.07 x C x P x (1 - P) rounded up to a millionth of a dollar - its trade
    fee (its fee-rounding page). Pure."""
    raw = Fr(mult) * TAKER * count * p * (1 - p)
    return Fr(math.ceil(raw * 1000000), 1000000)


def max_cost(p, mult):
    """The most an order of SIZE at `p` takes from the account: its price, its trade fee and a centicent of the
    balance's rounding. Pure."""
    return SIZE * p + fee_model(p, SIZE, mult) + CENTICENT


def order_body(ticker, coid, side, yes_text):
    """K2's order: SIZE contract, immediate or cancel, at the favourite's ask - Yes bought at the Yes ask, or No
    bought by selling Yes at the Yes bid. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": SIZE_TEXT, "price": yes_text, "time_in_force": "immediate_or_cancel",
            "self_trade_prevention_type": "taker_at_cross"}

# ---- the venue's records: fills, settlements, the ledger and K2's reading - pure ----------------------------------


def fill_row(f):
    """A fill as K2 counts it: (fill id, ticker, order id, side, count, the side's price, fee, executed); None where
    it does not read. Pure."""
    if not isinstance(f, dict):
        return None
    side = f.get("outcome_side") or f.get("side")
    count, fee = fr(f.get("count_fp")), fr(f.get("fee_cost"))
    price = fr(f.get("%s_price_dollars" % side)) if side in ("yes", "no") else None
    t = iso_epoch(f.get("created_time")) if f.get("created_time") else f.get("ts")
    fid = f.get("fill_id") or f.get("trade_id")
    if None in (count, fee, price, t) or not isinstance(fid, str) or not isinstance(f.get("ticker"), str):
        return None
    return {"id": fid, "ticker": f["ticker"], "oid": f.get("order_id"), "side": side, "count": count,
            "price": price, "fee": fee, "t": float(t)}


def settle_row(s):
    """A settlement as K2 counts it: (ticker, revenue in dollars, result, settled); None where it does not read.
    Pure."""
    if not isinstance(s, dict) or not isinstance(s.get("ticker"), str) or not isinstance(s.get("revenue"), int):
        return None
    t = iso_epoch(s.get("settled_time"))
    if t is None:
        return None
    return {"ticker": s["ticker"], "revenue": Fr(s["revenue"], 100), "result": s.get("market_result"), "t": t,
            "fee": fr(s.get("fee_cost"))}


def ledger(fills, settles):
    """K2's money from the venue's records: OUT, every fill's price and fee; BACK, every settlement's revenue; the
    open cost, the fills of markets not settled; the realized loss. Pure."""
    by_t = collections.defaultdict(lambda: Fr(0))
    for f in fills.values():
        by_t[f["ticker"]] += f["count"] * f["price"] + f["fee"]
    out_ = sum(by_t.values(), Fr(0))
    back = sum((s["revenue"] for s in settles.values()), Fr(0))
    open_cost = sum((v for t, v in by_t.items() if t not in settles), Fr(0))
    at_risk = out_ - back
    return {"out": out_, "back": back, "open": open_cost, "at_risk": at_risk, "realized": at_risk - open_cost}


def recon_reading(balance, b0, led, n):
    """Whether the venue's balance on shard 0 is the start's less OUT plus BACK, within RECON_TOL and a centicent a
    record. Pure."""
    if balance is None:
        return None, None
    diff = balance - (b0 - led["out"] + led["back"])
    return abs(diff) <= RECON_TOL + CENTICENT * n, diff


def event_part(ticker):
    """A market's event less its series: the part a game's markets share across series, and the markets of every
    series whose events carry a date alone share - KXNFLGAME-26DEC07DALSEA-SEA's 26DEC07DALSEA. Pure."""
    event = ticker.rsplit("-", 1)[0]
    return event.split("-", 1)[1] if "-" in event else event


def positions_of(keys, fills, settles):
    """K2's positions: every key whose market has a fill of ours - its key, ticker, event part, the day of its end,
    side, contracts, cost and fee, and its settlement's instant and revenue where it settled. Pure."""
    by_t = collections.defaultdict(list)
    for f in fills.values():
        by_t[f["ticker"]].append(f)
    found = []
    for key, rec in keys.items():
        t = rec["ticker"]
        fs = by_t.get(t)
        if not fs:
            continue
        s = settles.get(t)
        count = sum((f["count"] for f in fs), Fr(0))
        found.append({"key": key, "ticker": t, "part": event_part(t), "day": key.rsplit("|", 1)[1],
                      "side": rec.get("side"), "count": count,
                      "cost": sum((f["count"] * f["price"] + f["fee"] for f in fs), Fr(0)),
                      "price": sum((f["count"] * f["price"] for f in fs), Fr(0)) / count,
                      "settled": s["t"] if s else None, "revenue": s["revenue"] if s else None})
    return found


def day_end(day):
    """The end of a UTC day given as YYYY-MM-DD, epoch seconds. Pure."""
    return datetime.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc).timestamp() + 86400


def units_of(positions, now):
    """K2's test units: its positions grouped by event part and day of end - a game's markets bought in several
    series, every series' markets of one date alone - each unit's y the money of its positions a contract, revenue less
    cost and fee over their contracts. A unit is final once no position can join it - LATE_S past its day's end -
    and every position of it settled: its instant the later of the two. Those final SETTLE_LAG_S before `now`, in the
    order of their instants, then part and day: (instant, part, day, y, positions, contracts). Pure."""
    groups = collections.defaultdict(list)
    for p in positions:
        groups[(p["part"], p["day"])].append(p)
    found = []
    for (part, day), ps in groups.items():
        if any(p["settled"] is None for p in ps):
            continue
        t = max(max(p["settled"] for p in ps), day_end(day) + LATE_S)
        if t > now - SETTLE_LAG_S:
            continue
        count = sum((p["count"] for p in ps), Fr(0))
        y = (sum((p["revenue"] for p in ps), Fr(0)) - sum((p["cost"] for p in ps), Fr(0))) / count
        found.append((t, part, day, y, len(ps), count))
    return sorted(found)


def x_of(y):
    """A unit's money a contract, y in (-1, 1), as x = (y + 1) / 2 in (0, 1). Pure."""
    assert -1 < y < 1, "a unit's money %s outside (-1, 1)" % y
    return (y + 1) / 2


def check_reading(T, ys, n):
    """K2's reading at a check of the first n units: the EARN and NO EARN capitals' logs - K0's bet_log - and K0's
    reading of them. Pure but for T, K0's frozen test."""
    xs = [x_of(y) for y in ys[:n]]
    le = T.bet_log(xs, M_E, D_E, CAP_E, True)
    ln = T.bet_log(xs, M_N, D_N, CAP_N, False)
    return le, ln, T.reading(le, ln)

# ---- the unit's records --------------------------------------------------------------------------------------------


class Journal:
    """The unit's journal: one JSON line an event, a file a UTC day under paths.journal, 0600, appended and flushed;
    the events that move money or stop the unit synced to the disk."""
    SYNC = ("order", "result", "fill", "settle", "stop", "start", "error", "reading", "recon")

    def __init__(self, paths, clock=time.time):
        self.paths, self.clock, self.fh, self.day, self.lines = paths, clock, None, None, 0

    def write(self, kind, **fields):
        t = self.clock()
        d = day_text(t)
        if d != self.day:
            self.close()
            ensure_dir(self.paths.journal)
            fd = os.open(os.path.join(self.paths.journal, d + ".jsonl"), os.O_WRONLY | os.O_CREAT | os.O_APPEND,
                         0o600)
            self.fh, self.day = os.fdopen(fd, "a", encoding="utf-8"), d
        rec = {"t": round(t, 3), "k": kind}
        rec.update(fields)
        self.fh.write(json.dumps(rec, sort_keys=True, separators=(",", ":"), default=str) + "\n")
        self.fh.flush()
        self.lines += 1
        if kind in self.SYNC:
            os.fsync(self.fh.fileno())

    def close(self):
        if self.fh is not None:
            self.fh.flush()
            os.fsync(self.fh.fileno())
            self.fh.close()
            self.fh = None


def stop_record(paths):
    return load_json(paths.stop) if os.path.exists(paths.stop) else None


def write_stop(paths, rec):
    """The stop record by exclusive create; one that stands is kept. True where this call wrote it."""
    try:
        write_private(paths.stop, (json.dumps(rec, sort_keys=True, indent=1) + "\n").encode())
        return True
    except FileExistsError:
        return False


def prove_paths(paths):
    if not os.path.isdir(paths.var):
        return []
    found = sorted((int(m.group(1)), n) for n in os.listdir(paths.var)
                   for m in [re.fullmatch(r"prove-([0-9]+)\.json", n)] if m)
    return [os.path.join(paths.var, n) for _i, n in found]


def proved(paths, code_sha):
    """The last prove record of this code that read PASS, or None."""
    for p in reversed(prove_paths(paths)):
        rec = load_json(p) or {}
        if rec.get("code_sha256") == code_sha and rec.get("pass") is True:
            return rec
    return None


def append_order(paths, rec):
    """One line of the unit's own orders, appended and synced: the record a restart rebuilds its keys from."""
    fd = os.open(paths.orders, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        os.write(fd, (json.dumps(rec, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8"))
        os.fsync(fd)
    finally:
        os.close(fd)


def replay_orders(lines):
    """The unit's orders, keys, tickers and refusals from its order lines, in order: an order's later line replaces
    its fields. Pure."""
    orders, keys, tickers, refused, skip = {}, {}, {}, {}, {}
    for ln in lines:
        if not ln.strip():
            continue
        r = json.loads(ln)
        o = orders.setdefault(r["coid"], {})
        o.update(r)
        if r.get("status") in ("filled", "unknown", "lost"):
            keys.setdefault(o["key"], {"ticker": o["ticker"], "side": o["side"], "coid": r["coid"],
                                       "t": o.get("t"), "series": o.get("series"), "category": o.get("category")})
            tickers[o["ticker"]] = o["key"]
        if r.get("status") == "refused":
            if r.get("scope") == "series-day":
                skip[o["key"]] = r.get("why")
            else:
                refused[o["ticker"]] = r.get("why")
    return orders, keys, tickers, refused, skip


def code_sha():
    return sha256_file(os.path.abspath(__file__))

# ---- the unit ------------------------------------------------------------------------------------------------------


class Stop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


class Unit:
    """K2 live: its own orders from orders.jsonl, the venue's fills and settlements read again from the venue, its
    small state in state.json."""

    def __init__(self, paths, k, tg, T, clock=time.time, sleep=time.sleep, mono=time.monotonic, journal=None,
                 max_orders=None):
        self.paths, self.k, self.tg, self.T = paths, k, tg, T
        self.clock, self.sleep, self.mono = clock, sleep, mono
        self.j = journal or Journal(paths, clock)
        self.max_orders = max_orders
        self.st = load_json(paths.state) or {}
        lines = (read_text(paths.orders, "") or "").split("\n")
        self.orders, self.keys, self.tickers, self.refused, self.skip = replay_orders(lines)
        self.series = load_json(paths.series) or {}
        self.fills, self.settles, self.positions = {}, {}, {}
        self.balance = None
        self.due = collections.defaultdict(float)
        self.hour = collections.Counter()
        self.placed_now = 0
        self.strikes = collections.Counter()
        self.stop_reason = None
        self.series_dirty = False

    # -- state -----------------------------------------------------------------------------------------------------

    def save(self):
        write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def save_series(self):
        write_atomic(self.paths.series, json.dumps(self.series, sort_keys=True).encode("utf-8"))

    def b0(self):
        return fx(self.st["b0"])

    def pending(self):
        """Orders of ours whose outcome is not yet the venue's record: sent with no answer, or filled by the
        create's answer and not yet confirmed by the venue's fills and positions."""
        return {c: o for c, o in self.orders.items() if o.get("status") == "sent" or
                (o.get("status") in ("filled", "unknown") and not o.get("confirmed"))}

    def led(self):
        return ledger(self.fills, self.settles)

    def at_risk(self):
        """Money out and not back, the venue's records - plus every pending order at its most."""
        extra = sum((fx(o["max"]) for o in self.pending().values()
                     if not any(f["oid"] == o.get("oid") for f in self.fills.values())), Fr(0))
        return self.led()["at_risk"] + extra

    # -- the venue's reads -------------------------------------------------------------------------------------------

    def call(self, method, path, query=None, body=None):
        r = self.k.call(method, path, query=query, body=body)
        if r.status == 401:
            self.strikes["auth"] += 1
            self.j.write("refused", path=path, status=401, said=self.K.said(r.doc) if r.doc else r.err)
            if self.strikes["auth"] >= AUTH_STRIKES:
                raise Stop("AUTH", "Kalshi refused the key %d times running" % AUTH_STRIKES)
        elif r.status == 200 or r.status == 201:
            self.strikes["auth"] = 0
            self.clock_check(r.headers)
        return r

    def clock_check(self, headers):
        d = (headers or {}).get("date")
        try:
            t = email.utils.parsedate_to_datetime(d).timestamp() if d else None
        except (TypeError, ValueError):
            t = None
        if t is None:
            return
        if abs(self.clock() - t) > CLOCK_SKEW_S + 1:
            self.strikes["clock"] += 1
            if self.strikes["clock"] >= CLOCK_STRIKES:
                raise Stop("CLOCK", "the host's clock %d s from Kalshi's" % round(self.clock() - t))
        else:
            self.strikes["clock"] = 0

    def pages(self, path, query, key, cap=50):
        """Every page of a cursored read, at most `cap`: the items under `key`; None where a page does not read."""
        found, cursor = [], ""
        for _n in range(cap):
            q = dict(query)
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", path, query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                return None
            found += [x for x in r.doc.get(key) or [] if isinstance(x, dict)]
            cursor = r.doc.get("cursor") or ""
            if not cursor:
                return found
        return None

    def read_balance(self):
        """Subaccount SUB's cash on shard SHARD, its own row of Kalshi's listing of subaccount balances: the
        balance_breakdown of GET /portfolio/balance counts every subaccount's cash on a shard, read naming one or not
        (TZ-63's report, F4). None where the listing does not read or holds no such row once."""
        return sub_cash(self.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances"), SUB, SHARD)

    def read_fills(self, since):
        rows = self.pages("/portfolio/fills", {"min_ts": int(since), "limit": 1000, "subaccount": SUB}, "fills")
        if rows is None:
            return None
        found = []
        for f in rows:
            row = fill_row(f)
            if row is None:
                raise Stop("FOREIGN", "a fill the unit cannot read")
            found.append(row)
        return found

    def read_settles(self, since):
        rows = self.pages("/portfolio/settlements", {"min_ts": int(since), "limit": 1000, "subaccount": SUB},
                          "settlements")
        if rows is None:
            return None
        found = []
        for s in rows:
            row = settle_row(s)
            if row is None:
                raise Stop("FOREIGN", "a settlement the unit cannot read")
            found.append(row)
        return found

    def read_positions(self):
        rows = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                          "market_positions")
        if rows is None:
            return None
        return {p["ticker"]: fr(p.get("position_fp")) for p in rows if isinstance(p.get("ticker"), str)}

    # -- the ledger: fills known, positions agreeing, settlements, the balance reconciled --------------------------

    def ingest(self, fills, settles):
        """The venue's new fills and settlements: each one of ours or the unit stops. A fill of an order of ours the
        unit lost its answer to is its own where its market is one of its keys'."""
        oids = {o.get("oid"): c for c, o in self.orders.items() if o.get("oid")}
        for f in fills or ():
            if f["id"] in self.fills:
                continue
            coid = oids.get(f["oid"])
            if coid is not None and self.orders[coid].get("status") == "none":
                self.note(coid, status="unknown")
            if coid is None:
                lost = [c for c, o in self.orders.items() if o.get("ticker") == f["ticker"] and
                        o.get("status") in ("unknown", "lost", "sent") and not o.get("oid")]
                if f["ticker"] in self.tickers and lost:
                    coid = lost[0]
                    self.note(coid, oid=f["oid"], status="unknown")
                    oids[f["oid"]] = coid
                else:
                    raise Stop("FOREIGN", "a fill on %s by an order not the unit's" % f["ticker"])
            self.fills[f["id"]] = f
            self.j.write("fill", ticker=f["ticker"], side=f["side"], count=str(f["count"]), price=str(f["price"]),
                         fee=str(f["fee"]), oid=self.K.mask(f["oid"]))
            self.hour["fills"] += 1
        for s in settles or ():
            if s["ticker"] in self.settles:
                continue
            if s["ticker"] not in self.tickers:
                raise Stop("FOREIGN", "a settlement of %s, not a market of the unit's" % s["ticker"])
            self.settles[s["ticker"]] = s
            self.j.write("settle", ticker=s["ticker"], revenue=str(s["revenue"]), result=s["result"])
            self.hour["settles"] += 1

    def confirm(self, positions):
        """Every pending order whose fills the venue lists, summing to its fill, and whose market's position is the
        sum of the unit's fills on it - or the market settled - is confirmed; one pending past PENDING_MAX_S stops
        the unit."""
        by_oid = collections.defaultdict(lambda: Fr(0))
        by_t = collections.defaultdict(lambda: Fr(0))
        for f in self.fills.values():
            by_oid[f["oid"]] += f["count"]
            by_t[f["ticker"]] += f["count"] if f["side"] == "yes" else -f["count"]
        now = self.clock()
        for coid, o in list(self.pending().items()):
            if o.get("status") == "sent":
                continue
            got = by_oid.get(o.get("oid"), Fr(0))
            want = got if o.get("status") == "unknown" else fx(o.get("fill"))
            pos = (positions or {}).get(o["ticker"], Fr(0)) if positions is not None else None
            agree = want is not None and got == want and want > 0 and positions is not None and (
                pos == by_t[o["ticker"]] or o["ticker"] in self.settles)
            if agree:
                self.note(coid, confirmed=True)
            elif now - o.get("t", now) > PENDING_MAX_S:
                raise Stop("UNCONFIRMED", "the fill of %s on %s unconfirmed for %d s" % (
                    self.K.mask(o.get("oid")), o["ticker"], PENDING_MAX_S))

    def ledger_cycle(self):
        start = self.st["start_ts"]
        fills = self.read_fills(max(start - 60, self.st.get("fills_ts", start) - 3600))
        settles = self.read_settles(max(start - 60, self.st.get("settles_ts", start) - 86400))
        positions = self.read_positions()
        if fills is None or settles is None:
            self.j.write("ledger", read=False)
            return
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(self.st.get("fills_ts", start), max(f["t"] for f in fills))
        if settles:
            self.st["settles_ts"] = max(self.st.get("settles_ts", start), max(s["t"] for s in settles))
        self.confirm(positions)
        self.positions = positions if positions is not None else self.positions
        led = self.led()
        if not self.pending():
            self.balance = self.read_balance()
            ok, diff = recon_reading(self.balance, self.b0(), led, len(self.fills) + len(self.settles))
            if ok is False:
                self.strikes["recon"] += 1
                self.j.write("recon", ok=False, diff=str(diff), strikes=self.strikes["recon"])
                if self.strikes["recon"] >= RECON_STRIKES:
                    raise Stop("UNRECONCILED", "the balance %s from the unit's money for %d reads" % (
                        usd(diff, 4), RECON_STRIKES))
            elif ok:
                self.strikes["recon"] = 0
        if led["realized"] >= LOSS_STOP:
            raise Stop("LOSS", "the realized loss %s USD at its stop %s" % (usd(led["realized"]), usd(LOSS_STOP)))
        self.check()
        self.save()

    def positions_held(self):
        return positions_of(self.keys, self.fills, self.settles)

    def check(self):
        """K2's reading at every CHECK_EVERY units final an hour before now: EARN reported once, NO EARN stops the
        unit."""
        ys = [u[3] for u in units_of(self.positions_held(), self.clock())]
        rd = self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        while len(ys) >= rd["n"] + CHECK_EVERY and rd["verdict"] == "UNDECIDABLE":
            n = rd["n"] + CHECK_EVERY
            le, ln, verdict = check_reading(self.T, ys, n)
            rd.update({"n": n, "earn": format(le, "f"), "no_earn": format(ln, "f"), "verdict": verdict,
                       "at": self.clock()})
            self.j.write("reading", n=n, earn=rd["earn"], no_earn=rd["no_earn"], verdict=verdict)
            self.save()
            if verdict == "EARN":
                self.report("K2 · проверка после %d единиц: EARN — бот зарабатывает на своих сделках (ошибка не "
                            "больше 1 из 400). Бот продолжает; следующий шаг — за Архитектором." % n)
            elif verdict == "NO EARN":
                raise Stop("NO EARN", "K2 read NO EARN at %d units" % n)

    # -- the scan: a pass over the markets ending within LOOKAHEAD_S, one page at a time ----------------------------

    def trading(self):
        r = self.call("GET", "/exchange/status")
        if r.status != 200 or not isinstance(r.doc, dict):
            return False
        shard = [x for x in r.doc.get("exchange_index_statuses") or [] if isinstance(x, dict)
                 and x.get("exchange_index") == SHARD]
        return r.doc.get("trading_active") is True and (not shard or shard[0].get("trading_active") is True)

    def series_doc(self, s):
        rec = self.series.get(s)
        if rec and self.clock() - rec.get("read", 0) < 86400:
            return rec.get("doc")
        r = self.call("GET", "/series/" + urllib.parse.quote(s, safe=""))
        doc = r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
        if isinstance(doc, dict):
            doc = {k: doc.get(k) for k in ("ticker", "category", "fee_type", "fee_multiplier")}
            self.series[s] = {"read": self.clock(), "doc": doc}
            self.series_dirty = True
        return doc

    def scan_pass(self):
        if not self.trading():
            self.j.write("scan", trading=False)
            return
        t0 = self.clock()
        n, pages, cursor = collections.Counter(), 0, ""
        complete = False
        while pages < PAGES_MAX:
            q = {"min_close_ts": int(t0), "max_close_ts": int(t0) + LOOKAHEAD_S, "mve_filter": "exclude",
                 "limit": PAGE_LIMIT}
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", "/markets", query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                n["page_errors"] += 1
                break
            pages += 1
            cands, c = page_candidates(r.doc.get("markets") or [], self.clock(), self.keys, self.refused, self.skip)
            n.update(c)
            for m, f in cands:
                if self.max_orders is not None and self.placed_now >= self.max_orders:
                    break
                n[self.try_order(m, f)] += 1
            self.between()
            cursor = r.doc.get("cursor") or ""
            if not cursor:
                complete = True
                break
            if self.max_orders is not None and self.placed_now >= self.max_orders:
                break
        self.j.write("scan", pages=pages, complete=complete, s=round(self.clock() - t0, 1), **dict(n))
        self.st["scans"] = self.st.get("scans", 0) + 1

    def between(self):
        """Between two pages: the series read saved, the Boss's commands, and the ledger when due."""
        if self.series_dirty:
            self.save_series()
            self.series_dirty = False
        self.poll(0)
        if self.stop_reason:
            raise Stop(self.stop_reason)
        if self.clock() >= self.due["ledger"]:
            self.due["ledger"] = self.clock() + LEDGER_S
            self.ledger_cycle()

    def note(self, coid, **fields):
        rec = {"coid": coid}
        rec.update(fields)
        append_order(self.paths, rec)
        o = self.orders.setdefault(coid, {})
        o.update(rec)
        if rec.get("status") in ("filled", "unknown", "lost"):
            self.keys.setdefault(o["key"], {"ticker": o["ticker"], "side": o["side"], "coid": coid, "t": o.get("t"),
                                            "series": o.get("series"), "category": o.get("category")})
            self.tickers[o["ticker"]] = o["key"]
        if rec.get("status") == "refused":
            if rec.get("scope") == "series-day":
                self.skip[o["key"]] = rec.get("why")
            else:
                self.refused[o["ticker"]] = rec.get("why")

    def try_order(self, m, f):
        """One candidate: its series allowed, the ceiling, then one order - its answer recorded before anything
        else. Returns what became of it."""
        side, p, yes_text, _avail = f
        s = series_of(m)
        doc = self.series_doc(s)
        ok, why = series_allowed(doc, self.clock(), self.st.get("attest_exp"))
        if not ok:
            return "series:" + why
        mult = Fr(str(doc.get("fee_multiplier", 1)))
        cost = max_cost(p, mult)
        if self.at_risk() + cost > LIMIT:
            return "ceiling"
        key, coid = key_of(m), "k2-" + os.urandom(8).hex()
        self.note(coid, key=key, ticker=m["ticker"], event=m["event_ticker"], side=side, price=str(p), yes=yes_text,
                  max=str(cost), mult=str(mult), t=self.clock(), e=market_end(m), series=s,
                  category=doc.get("category"), status="sent")
        self.placed_now += 1
        r = self.call("POST", "/portfolio/events/orders", body=order_body(m["ticker"], coid, side, yes_text))
        if r.status == 201 and isinstance(r.doc, dict):
            fill = fr(r.doc.get("fill_count"))
            oid = r.doc.get("order_id")
            status = "filled" if fill and fill > 0 else "none"
            self.note(coid, oid=oid, fill=str(fill), status=status, avg=r.doc.get("average_fill_price"),
                      fee=r.doc.get("average_fee_paid"))
            self.j.write("result", coid=coid, ticker=m["ticker"], side=side, status=status, fill=str(fill),
                         oid=self.K.mask(oid), ms=r.ms)
            if status == "filled":
                self.hour["bought"] += 1
            return status
        if r.status == 429:
            self.note(coid, status="none", why="429")
            self.j.write("result", coid=coid, ticker=m["ticker"], status="none", http=429)
            return "none"
        if r.status == 0 or r.status == 408 or r.status >= 500:
            o = self.find_order(m["ticker"], coid)
            if o is not None:
                fill = fr(o.get("fill_count_fp")) or Fr(0)
                status = "filled" if fill > 0 else "none"
                self.note(coid, oid=o.get("order_id"), fill=str(fill), status=status, found=True)
            else:
                self.note(coid, status="lost", why=r.err or str(r.status))
                status = "lost"
            self.j.write("result", coid=coid, ticker=m["ticker"], status=status, unknown=True)
            return status
        words = self.K.said(r.doc) if r.doc else str(r.err)
        attested = r.status == 403 or "attest" in words.lower() or "region" in words.lower()
        self.note(coid, status="refused", why="%s %s" % (r.status, words)[:300],
                  scope="series-day" if attested else "market")
        self.j.write("result", coid=coid, ticker=m["ticker"], status="refused", http=r.status, said=words[:300])
        return "refused"

    def find_order(self, ticker, coid):
        """An order whose create's answer was lost, looked up by its client id in the market's orders, at most
        READS reads READ_GAP_S apart; None where it is not found."""
        for n in range(READS):
            r = self.call("GET", "/portfolio/orders", query={"ticker": ticker, "limit": 100, "subaccount": SUB})
            if r.status == 200 and isinstance(r.doc, dict):
                for o in r.doc.get("orders") or []:
                    if isinstance(o, dict) and o.get("client_order_id") == coid:
                        return o
            if n + 1 < READS:
                self.sleep(READ_GAP_S)
        return None

    # -- the attestation, the floor and the reports ----------------------------------------------------------------

    def attest_cycle(self):
        r = self.call("GET", "/api_keys")
        exp = r.doc.get("api_key_region_expiration_ts") if r.status == 200 and isinstance(r.doc, dict) else None
        if isinstance(exp, (int, float)):
            self.st["attest_exp"] = exp
        exp = self.st.get("attest_exp")
        now = self.clock()
        rem = self.st.setdefault("reminded", [])
        if isinstance(exp, (int, float)):
            if exp - REMIND_S <= now < exp and str(exp) + "/day" not in rem:
                rem.append(str(exp) + "/day")
                self.report("K2: подтверждение местоположения в Kalshi истекает %s UTC. Подтвердите его в "
                            "приложении Kalshi — иначе спорт, выборы и развлечения бот пропускает." % utc(exp)[:16])
            if now >= exp - ATTEST_MARGIN_S and str(exp) + "/off" not in rem:
                rem.append(str(exp) + "/off")
                self.report("K2: подтверждение местоположения истекает — спорт, выборы и развлечения "
                            "пропускаются, пока вы его не обновите.")
        self.j.write("attest", exp=exp)

    def health(self):
        avail = disk_available()
        if avail < DISK_FLOOR:
            raise Stop("DISK", "%d bytes available on /" % avail)

    def report(self, text, silent=False):
        try:
            self.tg.send(text, silent=silent)
        except TgError as exc:
            self.j.write("tg", error=str(exc)[:200])

    def status_text(self):
        led = self.led()
        ms = [p for p in self.positions_held() if p["settled"] is not None]
        won = sum(1 for p in ms if p["revenue"] > p["cost"])
        cnt = sum((p["count"] for p in ms), Fr(0))
        mean = ((sum((p["revenue"] for p in ms), Fr(0)) - sum((p["cost"] for p in ms), Fr(0))) / cnt) if cnt else None
        rd = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        thr = format(self.T.threshold(), ".2f").replace(".", ",")
        exp = self.st.get("attest_exp")
        n_open = len([t for t in self.tickers if t not in self.settles])
        lines = ["K2 · Kalshi · фаворит 0,80–0,95 до расчёта, по 0,10 контракта",
                 "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
                 utc(self.st.get("start_ts", 0))[:16].replace("T", " "),
                 "Открытых позиций: %d, в них %s $" % (n_open, usd(led["open"])),
                 "Рассчитано: %d — выиграли %d, проиграли %d" % (len(ms), won, len(ms) - won),
                 "Итог рассчитанных: %s $ · на контракт %s ¢ (K0: +3,80 ¢)" % (
                     usd_signed(-led["realized"]), usd_signed(mean * 100) if mean is not None else "—"),
                 "Под риском: %s $ из лимита %s $" % (usd(led["at_risk"]), usd(LIMIT, 0)),
                 "Проверка: %s после %d единиц · EARN %s / NO EARN %s из %s" % (
                     rd.get("verdict"), rd.get("n", 0), (rd.get("earn") or "0")[:4].replace(".", ","),
                     (rd.get("no_earn") or "0")[:4].replace(".", ","), thr),
                 "Сверка с балансом: %s" % ("да" if self.strikes["recon"] == 0 else "расходится, %d чтения" %
                                           self.strikes["recon"]),
                 "Спорт, выборы, развлечения: %s" % (
                     "до %s UTC" % utc(exp - ATTEST_MARGIN_S)[:16].replace("T", " ")
                     if isinstance(exp, (int, float)) and self.clock() < exp - ATTEST_MARGIN_S else "пропускаются")]
        return "\n".join(lines)

    def digests(self):
        now = self.clock()
        h = int(now // 3600)
        if self.st.get("hour") is None:
            self.st["hour"] = h
        if h > self.st["hour"]:
            if self.hour:
                led = self.led()
                self.report("K2 · %s–%s UTC: куплено %d, исполнений %d, рассчитано %d; под риском %s $ из %s." % (
                    utc(self.st["hour"] * 3600)[11:16], utc(h * 3600)[11:16], self.hour["bought"],
                    self.hour["fills"], self.hour["settles"], usd(led["at_risk"]), usd(LIMIT, 0)), silent=True)
            self.hour = collections.Counter()
            self.st["hour"] = h
        d = day_text(now - DAILY_AT_S)
        if self.st.get("daily") is None:
            self.st["daily"] = d
        if d != self.st["daily"]:
            self.report("K2 · итог дня %s\n%s" % (self.st["daily"], self.status_text()))
            self.st["daily"] = d

    # -- Telegram: the Boss's commands ----------------------------------------------------------------------------

    def poll(self, wait):
        """The pinned chat's commands since the last read: «Стоп» sets the stop, «Статус» and /start answer."""
        if wait == 0 and self.clock() < self.due["tg"]:
            return
        self.due["tg"] = self.clock() + TG_POLL_S
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            if wait:
                self.sleep(min(wait, 5))
            return
        if not ups:
            return
        self.st["tg_offset"] = max(u.get("update_id", 0) for u in ups if isinstance(u, dict)) + 1
        for _uid, cmd in chat_commands(ups, self.tg.chat):
            self.j.write("command", cmd=cmd)
            if cmd == "stop":
                self.stop_reason = "Стоп"
            elif cmd in ("status", "start"):
                self.report(self.status_text())
        self.save()

    # -- the stop --------------------------------------------------------------------------------------------------

    def stop(self, reason, detail=""):
        """Every resting order of its subaccount, SUB, cancelled and read gone, the stop record written, the Boss
        told. Returns 3, the exit systemd does not restart."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = None
        for n in range(READS):
            q = self.k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
            if q.status == 200 and isinstance(q.doc, dict) and not q.doc.get("orders"):
                gone = n + 1
                break
            self.sleep(READ_GAP_S)
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "cancel_all": r.status, "resting_gone": gone,
               "code_sha256": code_sha()}
        write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = reason
        self.save()
        label = {"drill": "проверка кнопки «Стоп» пройдена", "Стоп": "кнопка «Стоп»"}.get(reason, reason)
        self.report("K2 остановлен: %s%s. Открытые позиции держатся до расчёта; новых покупок нет. Запуск снова — "
                    "только на хосте.\n\n%s" % (label, (" — " + detail) if detail and reason != "drill" else "",
                                                 self.status_text()))
        return 3

    # -- the run ---------------------------------------------------------------------------------------------------

    @property
    def K(self):
        return RULES["k"]

    def resolve_sent(self):
        """An order sent before a restart with no answer recorded: looked up by its client id - filled, none, or
        lost, its fill then adopted where the venue lists one on its market."""
        for coid, o in list(self.orders.items()):
            if o.get("status") != "sent":
                continue
            f = self.find_order(o["ticker"], coid)
            if f is not None:
                fill = fr(f.get("fill_count_fp")) or Fr(0)
                self.note(coid, oid=f.get("order_id"), fill=str(fill), status="filled" if fill > 0 else "none",
                          found=True)
            else:
                self.note(coid, status="lost", why="sent before a restart and not found")
            self.j.write("result", coid=coid, ticker=o["ticker"], status=self.orders[coid]["status"], resolved=True)

    def load_venue(self):
        """The venue's fills and settlements since the unit's start, read whole: the money the unit stands on."""
        self.resolve_sent()
        start = self.st["start_ts"]
        fills, settles = self.read_fills(start - 60), self.read_settles(start - 60)
        assert fills is not None and settles is not None, "the venue's fills or settlements did not read"
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(f["t"] for f in fills)
        if settles:
            self.st["settles_ts"] = max(s["t"] for s in settles)

    def run(self, max_loops=None):
        """The unit's loop until a stop: commands, the ledger, the scan, the attestation, the floor and the reports
        when each is due; between them a long poll of the chat. Returns 3 after a stop."""
        try:
            self.load_venue()
            self.j.write("start", b0=self.st["b0"], keys=len(self.keys), fills=len(self.fills),
                         settles=len(self.settles), code_sha256=code_sha())
            out("SERVE start: %d keys, %d fills, %d settlements, at risk %s" % (
                len(self.keys), len(self.fills), len(self.settles), usd(self.led()["at_risk"])))
            self.report("K2 запущен: покупает фаворита 0,80–0,95 по 0,10 контракта и держит до расчёта. Лимит %s $."
                        " Кнопки: «Стоп», «Статус».\n\n%s" % (usd(LIMIT, 0), self.status_text()))
            loops = 0
            while max_loops is None or loops < max_loops:
                loops += 1
                now = self.clock()
                if self.stop_reason:
                    raise Stop(self.stop_reason)
                if now >= self.due["ledger"]:
                    self.due["ledger"] = now + LEDGER_S
                    self.ledger_cycle()
                if now >= self.due["scan"]:
                    self.due["scan"] = now + SCAN_S
                    self.placed_now = 0
                    self.scan_pass()
                if now >= self.due["attest"]:
                    self.due["attest"] = now + ATTEST_S
                    self.attest_cycle()
                if now >= self.due["health"]:
                    self.due["health"] = now + HEALTH_S
                    self.health()
                self.digests()
                self.save()
                wait = min(self.due["ledger"], self.due["scan"]) - self.clock()
                if wait >= 1:
                    self.due["tg"] = 0
                    self.poll(int(min(wait, TG_IDLE_S)))
                elif wait > 0:
                    self.sleep(wait)
            return 0
        except Stop as s:
            return self.stop(s.reason, s.detail)

# ---- the host: its identity, KH, and its logins, G-LOGINS (map section 7 item 212) --------------------------------


def host_keys(directory=HOST_KEY_DIR):
    K, _T = frozen()
    found = []
    for name in sorted(os.listdir(directory) if os.path.isdir(directory) else ()):
        if name.startswith("ssh_host_") and name.endswith("_key.pub"):
            found += K.key_fingerprints(read_text(os.path.join(directory, name), ""))
    return found


def first_label(name):
    return (name or "").strip().split(".")[0]


def kh_checks(label, osrel, pyver, capture_paths, keys, etc_present):
    """KH1 to KH5: the Kalshi host by what a read of it prints - TZ-58's KH, the host key the map pins. Pure."""
    return {"KH1 Ubuntu 24.04": osrel.get("ID") == "ubuntu" and osrel.get("VERSION_ID") == "24.04",
            "KH2 Python 3.12": pyver.startswith("3.12."),
            "KH3 not the capture host": not any(capture_paths),
            "KH4 not the live host in Sofia": label != LIVE_HOSTNAME and LIVE_HOST_KEY not in keys,
            "KH5 the Kalshi host's own key, %s, and %s present" % (KALSHI_HOST_KEY[1], ETC):
                KALSHI_HOST_KEY in keys and etc_present}


def assert_kalshi_host():
    K, _T = frozen()
    keys = host_keys()
    checks = kh_checks(first_label(socket.gethostname()), K.os_release(read_text("/etc/os-release", "")),
                       sys.version.split()[0], [os.path.exists(CAPTURE_MARK), os.path.exists(PRIMARY)], keys,
                       os.path.isdir(ETC))
    return all(checks.values()), checks


ACCEPT_RE = re.compile(r"Accepted (\S+) for (\S+) from (\S+) port \d+ ssh2(?:: (\S+) (SHA256:\S+))?")


def accepted_logins(lines):
    """Every sshd acceptance among the journal's lines of the form 'EPOCH ...': (epoch, method, user, address,
    fingerprint). Pure."""
    found = []
    for ln in lines:
        m = ACCEPT_RE.search(ln)
        head = ln.split(" ", 1)[0]
        if m and re.fullmatch(r"[0-9]+(\.[0-9]+)?", head):
            found.append((float(head), m.group(1), m.group(2), m.group(3), m.group(5)))
    return found


def wtmp_sessions(text):
    """The sessions `last -i -w --time-format iso` prints, wtmp's own lines and reboots aside: (user, line,
    address, start) - the start in epoch seconds, None where it does not read. Pure."""
    found = []
    for ln in text.split("\n"):
        f = ln.split()
        if len(f) < 3 or f[0] in ("reboot", "wtmp", "shutdown") or ln.startswith("wtmp "):
            continue
        found.append((f[0], f[1], f[2], iso_epoch(f[3]) if len(f) > 3 else None))
    return found


def login_shells(passwd):
    """The accounts whose shell lets them log in: (name, home). Pure."""
    found = []
    for ln in passwd.split("\n"):
        f = ln.split(":")
        if len(f) >= 7 and f[6] and not f[6].endswith(("nologin", "false", "sync")):
            found.append((f[0], f[5]))
    return found


def boss_login(accepted):
    """The Boss's own root login by password at BOSS_LOGIN_AT, the one acceptance TZ-59b admits from an address not
    the capture host's: its address, or None where the journal holds none such, or more than one. Pure."""
    hits = [a for a in accepted if a[1] == "password" and a[2] == "root" and BOSS_LOGIN_AT <= a[0] < BOSS_LOGIN_AT + 1]
    return hits[0][3] if len(hits) == 1 else None


def session_kind(s, boot, own_addr, boss_addr):
    """A wtmp session's place: before this boot, the capture host's, a console, the Boss's own - from his login's
    address, begun at or after it and before B-SSH - or foreign. Pure."""
    user, line, addr, start = s
    if start is not None and start < boot:
        return "before this boot"
    if addr == own_addr:
        return "the capture host"
    if not IPV4.fullmatch(addr or "") or addr == "0.0.0.0":
        return "a console"
    if boss_addr is not None and addr == boss_addr and start is not None and BOSS_LOGIN_AT - 60 <= start < B_SSH_AT:
        return "the Boss's own login"
    return "ANOTHER ADDRESS"


def logins_reading(boot, first_entry, accepted, sessions, own_addr, keys_by_user, wtmp_read=True):
    """G-LOGINS: the journal holds the boot's start; every acceptance is root's from the capture host's address -
    by the Executor's key, or by root's password before TZ-58's B-SSH, its B-ACCESS - but the Boss's own root login
    by password at BOSS_LOGIN_AT; every network session of this boot is from that address or his login's, begun
    after it and before B-SSH, the image's sessions before the boot set apart; root's one authorized key is the
    Executor's and no other account holds one. Pure."""
    boss = boss_login(accepted)
    foreign = [a for a in accepted if not (a[2] == "root" and a[3] == own_addr and (
        (a[1] == "publickey" and a[4] == EXECUTOR_KEY) or (a[1] == "password" and a[0] < B_SSH_AT)))
        and not (boss is not None and a[1] == "password" and a[2] == "root" and BOSS_LOGIN_AT <= a[0] <
                 BOSS_LOGIN_AT + 1)]
    kinds = [session_kind(s, boot, own_addr, boss) for s in sessions]
    checks = {"L1 the journal holds this boot from its first minute": first_entry is not None and
              first_entry <= boot + 60,
              "L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, "
              "or the Boss's own at 15:07:03": own_addr is not None and boss != own_addr and not foreign,
              "L3 wtmp read, every network session of this boot from the capture host or the Boss's own login":
                  wtmp_read and own_addr is not None and "ANOTHER ADDRESS" not in kinds,
              "L4 root's one authorized key the Executor's": keys_by_user.get("root") == [EXECUTOR_KEY],
              "L5 no other account holds a key": all(not v for u, v in keys_by_user.items() if u != "root")}
    return all(checks.values()), checks, len(foreign)

# ---- the modes -----------------------------------------------------------------------------------------------------


def run_cmd(argv, timeout=60):
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout,
                        env=dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER=""))
    return cp.returncode, cp.stdout, cp.stderr


def mode_host():
    ok, checks = assert_kalshi_host()
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    out("KH %s: %d of %d" % ("PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def mode_logins(kh=None, passwd="/etc/passwd"):
    ok, checks = (kh or assert_kalshi_host)()
    assert ok, "BLOCKED: not the Kalshi host"
    K, _T = frozen()
    with open("/proc/stat", encoding="utf-8") as fh:
        boot = int([ln for ln in fh.read().split("\n") if ln.startswith("btime ")][0].split()[1])
    first, acc, n_lines = None, [], 0
    env = dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER="")
    with subprocess.Popen(["journalctl", "-b", "-o", "short-unix", "--no-pager", "-q"], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True, errors="replace", env=env) as pr:
        for ln in pr.stdout:
            n_lines += 1
            h = ln.split(" ", 1)[0]
            if first is None and re.fullmatch(r"[0-9]+(\.[0-9]+)?", h):
                first = float(h)
            if "Accepted " in ln:
                acc += accepted_logins([ln.rstrip("\n")])
    assert pr.returncode == 0, "journalctl: exit %s" % pr.returncode
    rc, lw, se = run_cmd(["last", "-i", "-w", "--time-format", "iso", "-f", "/var/log/wtmp"])
    sessions = wtmp_sessions(lw if rc == 0 else "")
    own = (os.environ.get("SSH_CONNECTION") or "").split(" ")[0] or None
    users = login_shells(read_text(passwd, ""))
    keys_by_user = {}
    for u, home in users:
        ak = os.path.join(home, ".ssh", "authorized_keys")
        keys_by_user[u] = [fp for _t, fp in K.key_fingerprints(read_text(ak, "") or "")]
    out("LOGINS booted %s; the journal's first entry %s; %d lines" % (utc(boot), utc(first) if first else "none",
                                                                      n_lines))
    boss = boss_login(acc)
    for t, meth, user, addr, fp in acc:
        mine = boss is not None and addr == boss and meth == "password" and BOSS_LOGIN_AT <= t < BOSS_LOGIN_AT + 1
        out("ACCEPTED %s %s for %s from %s%s" % (utc(t), meth, user, "the capture host" if addr == own else
                                                  "the Boss's own login's address" if mine else "ANOTHER ADDRESS",
                                                  (" key " + fp) if fp else ""))
    out("BOSS LOGIN at %s: %s" % (utc(BOSS_LOGIN_AT), "one, from an address not the capture host's" if boss is not
                                  None and boss != own else "none, or not one" if boss is None else "the capture host"))
    for s in sessions:
        out("SESSION %s on %s at %s: %s" % (s[0], s[1], utc(s[3]) if s[3] is not None else "an unread instant",
                                           session_kind(s, boot, own, boss)))
    for u, fps in sorted(keys_by_user.items()):
        out("ACCOUNT %s can log in; authorized keys %s" % (u, fps or "none"))
    ok, checks, n_foreign = logins_reading(boot, first, acc, sessions, own, keys_by_user, rc == 0)
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    out("G-LOGINS %s: %d of %d; acceptances %d, foreign %d; sessions %d" % (
        "PASS" if ok else "FAIL", sum(checks.values()), len(checks), len(acc), n_foreign, len(sessions)))
    return 0 if ok else 4


def load_key(paths):
    K, _T = frozen()
    kid = (read_text(paths.keyid, "") or "").strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % paths.keyid
    assert private_file_ok(paths.key), "BLOCKED: %s: %s" % (paths.key, file_state(paths.key))
    with open(paths.key, encoding="ascii") as fh:
        seed = K.seed_of(fh.read())
    assert K.public_pem(K.ed_public(seed)) == read_text(paths.pub), "BLOCKED: the key's two halves differ"
    return kid, seed


def open_venue(paths, transport=None, tg_transport=None, need_tg=True):
    K, T = frozen(paths.svc if os.path.isdir(paths.svc) else None)
    kid, seed = load_key(paths)
    k = K.Kalshi(transport or Link(K_HOST), kid, seed)
    tg = Tg(tg_transport or Link(TG_HOST), read_token(paths), read_chat(paths)) if need_tg else None
    return K, T, k, tg


def ready_flow(paths, k, tg, K, clock=time.time):
    """G-READY's reads and checks. Returns (ok, checks, facts)."""
    f = {}
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    keys = k.call("GET", "/api_keys")
    mine = [x for x in (keys.doc or {}).get("api_keys", []) if isinstance(x, dict) and
            x.get("api_key_id") == k.key_id] if keys.status == 200 and isinstance(keys.doc, dict) else []
    f["scopes"] = sorted(mine[0].get("scopes") or []) if mine else None
    f["attest_exp"] = (keys.doc or {}).get("api_key_region_expiration_ts") if keys.status == 200 else None
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    f["shard0"] = sub_cash((sb.doc or {}).get("subaccount_balances") if sb.status == 200 and isinstance(
        sb.doc, dict) else None, SUB, SHARD)
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
    f["resting"] = len(rest.doc.get("orders") or []) if rest.status == 200 and isinstance(rest.doc, dict) else None
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 1000, "subaccount": SUB})
    f["positions"] = len(pos.doc.get("market_positions") or []) if pos.status == 200 and isinstance(
        pos.doc, dict) else None
    try:
        me = tg.call("getMe")
        f["bot"] = bool(me.get("is_bot"))
    except TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    checks = {"R1 the exchange trading": f["trading"],
              "R2 this key listed, read and write::trade": bool(f["scopes"]) and "read" in f["scopes"] and (
                  "write::trade" in f["scopes"] or "write" in f["scopes"]),
              "R3 the balance on shard 0 at least %s USD" % usd(LIMIT, 0): f["shard0"] is not None and
              f["shard0"] >= LIMIT,
              "R4 no resting order": f["resting"] == 0,
              "R5 no open position": f["positions"] == 0,
              "R6 the bot answers, its chat pinned": f["bot"]}
    return all(checks.values()), checks, f


def print_checks(name, checks):
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("%s %s: %d of %d" % (name, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return ok


def mode_ready(paths=P, transport=None, tg_transport=None):
    if transport is None:
        floors()
    K, _T, k, tg = open_venue(paths, transport, tg_transport)
    ok, checks, f = ready_flow(paths, k, tg, K)
    out("ACCOUNT %s" % {x: (str(v) if isinstance(v, Fr) else v) for x, v in f.items()})
    return 0 if print_checks("G-READY", checks) else 4


def mode_find_chat(paths=P, tg_transport=None, wait_s=1800, sleep=time.sleep, clock=time.time):
    """The one private chat that sent /start among the bot's updates, read every 30 s for at most wait_s: pinned
    into chat-id by exclusive create, and told so."""
    if os.path.exists(paths.chat):
        out("CHAT pinned already: %s" % file_state(paths.chat))
        return 0
    tg = Tg(tg_transport or Link(TG_HOST), read_token(paths), None)
    me = tg.call("getMe")
    out("BOT is_bot %s" % me.get("is_bot"))
    t_end = clock() + wait_s
    while True:
        chats = start_chats(tg.call("getUpdates", allowed_updates=["message"]))
        if len(chats) == 1:
            write_private(paths.chat, ("%d\n" % chats[0]).encode())
            tg.chat = chats[0]
            tg.send("K2 подключён к этому чату. Отсюда — отчёты и кнопки «Стоп» и «Статус».")
            out("CHAT pinned: one private chat sent /start; %s" % file_state(paths.chat))
            return 0
        assert len(chats) < 2, "BLOCKED: %d private chats sent /start; none pinned" % len(chats)
        if clock() >= t_end:
            out("CHAT none sent /start within %d s" % wait_s)
            return 4
        sleep(30)


def new_state(b0, clock):
    return {"v": 1, "start_ts": int(clock()), "b0": str(b0), "limit": str(LIMIT), "size": SIZE_TEXT,
            "code_sha256": code_sha(), "reading": {"n": 0, "verdict": "UNDECIDABLE"}}


def prove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE: G-READY; Telegram; the state begun; one scan by the unit's own code, at most PROVE_ORDERS orders
    until one fills - G-BUY; its fill read in the venue's fills and positions within READS reads - G-FILL; its fee
    within Kalshi's model - G-FEE; the balance the start's less its cost - G-LEDGER; and the stop's drill - G-STOP.
    Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    ok, checks, f = ready_flow(paths, k, tg, K, clock)
    rec["ready"] = {c: v for c, v in checks.items()}
    rec["facts"] = {x: (str(v) if isinstance(v, Fr) else v) for x, v in f.items()}
    print_checks("G-READY", checks)
    if not ok:
        rec["pass"] = False
        return rec
    tg.send("K2 · проверка связи: бот на хосте в Стокгольме говорит с этим чатом.")
    rec["tg"] = True
    assert not os.path.exists(paths.state), "BLOCKED: a state stands already"
    st = new_state(f["shard0"], clock)
    st["attest_exp"] = f.get("attest_exp")
    write_private(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep, max_orders=PROVE_ORDERS)
    u.st["tg_offset"] = None
    filled = None
    t0 = clock()
    u.load_venue()
    if u.trading():
        # the prove's pass: pages until one order of ours fills, at most PROVE_ORDERS orders
        cursor, pages = "", 0
        while filled is None and u.placed_now < PROVE_ORDERS and pages < PAGES_MAX:
            q = {"min_close_ts": int(t0), "max_close_ts": int(t0) + LOOKAHEAD_S, "mve_filter": "exclude",
                 "limit": PAGE_LIMIT}
            if cursor:
                q["cursor"] = cursor
            r = u.call("GET", "/markets", query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                break
            pages += 1
            cands, _n = page_candidates(r.doc.get("markets") or [], clock(), u.keys, u.refused, u.skip)
            for m, fav in cands:
                if u.placed_now >= PROVE_ORDERS:
                    break
                what = u.try_order(m, fav)
                out("PROVE order on %s %s at %s: %s" % (m["ticker"], fav[0], fav[1], what))
                if what == "filled":
                    filled = [c for c, o in u.orders.items() if o.get("ticker") == m["ticker"] and
                              o.get("status") == "filled"][0]
                    break
            cursor = r.doc.get("cursor") or ""
            if not cursor:
                break
        rec["pages"], rec["orders"] = pages, u.placed_now
    rec["G-BUY"] = filled is not None
    if filled is None:
        rec["pass"] = False
        u.save()
        return rec
    o = u.orders[filled]
    rec["market"] = {"ticker": o["ticker"], "side": o["side"], "price": o["price"], "series": o.get("series"),
                     "category": o.get("category")}
    # G-FILL: the venue's fills and positions read until they agree with the create's answer
    got_n = None
    for n in range(1, READS + 1):
        u.ledger_cycle_quiet()
        if u.orders[filled].get("confirmed"):
            got_n = n
            break
        sleep(READ_GAP_S)
    rec["fill_reads"] = got_n
    rec["G-FILL"] = got_n is not None
    fs = [x for x in u.fills.values() if x["oid"] == o.get("oid")]
    mult = fx(o["mult"])
    rec["G-FEE"] = bool(fs) and all(Fr(0) <= x["fee"] <= fee_model(x["price"], x["count"], mult) + CENTICENT
                                    for x in fs)
    rec["fill"] = [{"count": str(x["count"]), "price": str(x["price"]), "fee": str(x["fee"]),
                    "model": str(fee_model(x["price"], x["count"], mult))} for x in fs]
    # G-LEDGER: the balance read until it is the start's less the fill's cost and fee
    want = u.b0() - sum((x["count"] * x["price"] + x["fee"] for x in fs), Fr(0))
    bal_n = None
    for n in range(1, READS + 1):
        b = u.read_balance()
        if b is not None and abs(b - want) <= 2 * CENTICENT:
            bal_n = n
            break
        sleep(BALANCE_GAP_S)
    rec["balance_reads"], rec["G-LEDGER"] = bal_n, bal_n is not None
    u.save()
    # G-STOP: the drill - the Boss's «Стоп» read by the unit's own poll, the unit's own stop
    stop_ok = False
    if rec["G-FILL"] and rec["G-FEE"] and rec["G-LEDGER"]:
        tg.send("K2 · проверка кнопки «Стоп»: нажмите «Стоп» в течение 30 минут. Бот остановится и запишет "
                "остановку; затем его запустят снова на хосте.")
        t_ask = clock()
        while clock() - t_ask < drill_wait and not u.stop_reason:
            u.due["tg"] = 0
            u.poll(20)
        if u.stop_reason == "Стоп":
            u.stop("drill", "проверка кнопки")
            sr = stop_record(paths) or {}
            stop_ok = sr.get("reason") == "drill" and sr.get("cancel_all") == 204 and sr.get(
                "resting_gone") is not None
            rec["drill_s"] = round(sr.get("t", 0) - t_ask, 1)
    rec["G-STOP"] = stop_ok
    rec["pass"] = all(rec.get(g) for g in ("G-BUY", "G-FILL", "G-FEE", "G-LEDGER", "G-STOP"))
    return rec


def _ledger_cycle_quiet(self):
    """The prove's read of the venue: fills, settlements and positions, the pending orders confirmed - nothing
    stops it but a foreign record."""
    start = self.st["start_ts"]
    fills, settles = self.read_fills(start - 60), self.read_settles(start - 60)
    self.ingest(fills or [], settles or [])
    self.confirm(self.read_positions())


Unit.ledger_cycle_quiet = _ledger_cycle_quiet


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep,
               drill_wait=DRILL_WAIT_S):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    floors() if transport is None else None
    ensure_dir(paths.var)
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    rec = prove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep, drill_wait=drill_wait)
    n = len(prove_paths(paths)) + 1
    write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                             default=str) + "\n").encode())
    for g in ("G-BUY", "G-FILL", "G-FEE", "G-LEDGER", "G-STOP"):
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: %s; fill reads %s, balance reads %s, drill %s s" % (
        n, {x: rec.get(x) for x in ("market", "fill")}, rec.get("fill_reads"), rec.get("balance_reads"),
        rec.get("drill_s")))
    out("G-PROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it - its order path TZ-59b's,
    proved by TZ-59b's prove, and only its reads of the account and its cancel changed. Q1 to Q6 read; G-READS - every
    record of the account read naming subaccount SUB and read naming none, the two equal while no other subaccount
    has traded, and SUB's cash on shard 0 listed once by Kalshi's listing of subaccount balances; G-LEDGER - the
    venue's records ingested by the unit's own reads, every order of its confirmed and SUB's cash on shard 0
    reconciled with its money, at most READS reads; G-STOP - the drill: the Boss's «Стоп», every
    resting order of subaccount SUB cancelled, the stop record. Each ask of the Boss printed before it is sent.
    Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock(), "kind": "reprove"}
    st = load_json(paths.state) or {}
    prior = [r for r in (load_json(p) or {} for p in prove_paths(paths))
             if r.get("pass") is True and r.get("code_sha256") != rec["code_sha256"]]
    sx = k.call("GET", "/exchange/status")
    keys = k.call("GET", "/api_keys")
    mine = [x for x in (keys.doc or {}).get("api_keys", []) if isinstance(x, dict) and
            x.get("api_key_id") == k.key_id] if keys.status == 200 and isinstance(keys.doc, dict) else []
    scopes = sorted(mine[0].get("scopes") or []) if mine else None
    try:
        bot = bool(tg.call("getMe").get("is_bot"))
    except TgError:
        bot = False
    checks = {"Q1 the exchange trading": sx.status == 200 and isinstance(sx.doc, dict) and
              sx.doc.get("trading_active") is True,
              "Q2 this key listed, read and write::trade, bound to no other subaccount": bool(scopes) and
              "read" in scopes and ("write::trade" in scopes or "write" in scopes) and
              mine[0].get("subaccount") in (None, SUB),
              "Q3 the unit's state, its start and B0": isinstance(st.get("start_ts"), int) and bool(st.get("b0")),
              "Q4 a prove of an earlier code of the unit's read PASS": bool(prior),
              "Q5 no stop record stands": stop_record(paths) is None,
              "Q6 the bot answers, its chat pinned": bot}
    rec["checks"] = checks
    rec["prior"] = sorted({r.get("code_sha256") for r in prior})
    if not print_checks("G-REPROVE Q", checks):
        rec["pass"] = False
        return rec
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep)
    start = int(u.st["start_ts"])
    reads, equal = {}, True
    for name, path, query, key, ident in (
            ("fills", "/portfolio/fills", {"min_ts": start - 60, "limit": 1000}, "fills",
             lambda x: x.get("fill_id") or x.get("trade_id")),
            ("settlements", "/portfolio/settlements", {"min_ts": start - 60, "limit": 1000}, "settlements",
             lambda x: "%s|%s" % (x.get("ticker"), x.get("revenue"))),
            ("positions", "/portfolio/positions", {"count_filter": "position", "limit": 1000}, "market_positions",
             lambda x: "%s|%s" % (x.get("ticker"), x.get("position_fp"))),
            ("resting", "/portfolio/orders", {"status": "resting", "limit": 100}, "orders",
             lambda x: x.get("order_id"))):
        named = u.pages(path, dict(query, subaccount=SUB), key)
        bare = u.pages(path, query, key)
        a = None if named is None else sorted(str(ident(x)) for x in named)
        b = None if bare is None else sorted(str(ident(x)) for x in bare)
        same = a is not None and a == b
        equal = equal and same
        reads[name] = {"named": None if a is None else len(a), "bare": None if b is None else len(b), "equal": same}
        out("G-READS %s: %s naming subaccount %d, %s naming none: %s" % (
            name, reads[name]["named"], SUB, reads[name]["bare"], "equal" if same else "APART"))

    rows = u.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances")
    mine = sub_cash(rows, SUB, SHARD)
    others = None if rows is None else sum((fr(x.get("balance")) or Fr(0) for x in rows
                                            if x.get("subaccount_number") != SUB and x.get("exchange_index") == SHARD),
                                           Fr(0))
    whole = k.call("GET", "/portfolio/balance")
    bd = {x.get("exchange_index"): x.get("balance") for x in (whole.doc or {}).get("balance_breakdown") or []
          if isinstance(x, dict)} if whole.status == 200 and isinstance(whole.doc, dict) else {}
    top = k.call("GET", "/portfolio/balance", query={"subaccount": SUB, "exchange_index": SHARD})
    topd = fr(top.doc.get("balance_dollars")) if top.status == 200 and isinstance(top.doc, dict) else None
    six = lambda x: None if x is None else usd(x, 6)
    reads["balance"] = {"subaccount": six(mine), "others": six(others), "breakdown": six(fr(bd.get(SHARD))),
                        "top-level": six(topd), "listed": mine is not None}
    equal = equal and mine is not None
    out("G-READS cash on shard %d: subaccount %d %s and the other subaccounts %s, as Kalshi lists them; the "
        "balance_breakdown %s; the top-level balance_dollars of a read naming subaccount %d and shard %d %s: %s" % (
            SHARD, SUB, six(mine), six(others), six(fr(bd.get(SHARD))), SUB, SHARD, six(topd),
            "listed" if mine is not None else "NOT LISTED"))
    rec["reads"], rec["G-READS"] = reads, equal
    led_reads, diff = None, None
    if equal:
        try:
            u.load_venue()
            for n in range(1, READS + 1):
                u.ledger_cycle_quiet()
                if not u.pending():
                    ok_, diff = recon_reading(u.read_balance(), u.b0(), u.led(), len(u.fills) + len(u.settles))
                    if ok_:
                        led_reads = n
                        break
                sleep(BALANCE_GAP_S)
        except Stop as s:
            rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.save()
    led = u.led()
    rec["ledger"] = {"fills": len(u.fills), "settlements": len(u.settles), "keys": len(u.keys),
                     "out": str(led["out"]), "back": str(led["back"]), "at_risk": str(led["at_risk"]),
                     "diff": None if diff is None else str(diff), "reads": led_reads}
    rec["G-LEDGER"] = led_reads is not None
    out("G-LEDGER %s: fills %d, settlements %d, keys %d; at risk %s; the balance less the unit's money %s, at read %s"
        % ("PASS" if rec["G-LEDGER"] else "FAIL", len(u.fills), len(u.settles), len(u.keys), usd(led["at_risk"], 4),
           "unread" if diff is None else usd(diff, 6), led_reads))
    stop_ok = False
    if rec["G-READS"] and rec["G-LEDGER"]:
        ask = ("K2 · проверка кнопки «Стоп» после обновления кода: нажмите «Стоп» в течение 30 минут. Бот "
               "остановится и запишет остановку; затем его запустят снова на хосте.")
        out("ASK the Boss in Telegram: %s" % ask)
        tg.send(ask)
        t_ask = clock()
        while clock() - t_ask < drill_wait and not u.stop_reason:
            u.due["tg"] = 0
            u.poll(20)
        if u.stop_reason == "Стоп":
            u.stop("drill", "проверка кнопки")
            sr = stop_record(paths) or {}
            stop_ok = sr.get("reason") == "drill" and sr.get("cancel_all") == 204 and sr.get(
                "resting_gone") is not None
            rec["drill_s"] = round(sr.get("t", 0) - t_ask, 1)
    rec["G-STOP"] = stop_ok
    rec["pass"] = all(rec.get(g) for g in ("G-READS", "G-LEDGER", "G-STOP"))
    return rec


def mode_reprove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep,
                 drill_wait=DRILL_WAIT_S):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    floors() if transport is None else None
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if proved(paths, code_sha()):
        out("G-REPROVE read PASS for this code already: not run again")
        return 0
    rec = reprove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep, drill_wait=drill_wait)
    n = len(prove_paths(paths)) + 1
    write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                             default=str) + "\n").encode())
    for g in ("G-READS", "G-LEDGER", "G-STOP"):
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("REPROVE record prove-%d.json: prior %s; drill %s s" % (n, [s[:12] for s in rec.get("prior", [])],
                                                                rec.get("drill_s")))
    out("G-REPROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def clear_stop(paths, tg_transport=None, clock=time.time):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    rec = stop_record(paths)
    assert rec is not None, "no stop record stands"
    ensure_dir(paths.stops)
    n = len([x for x in os.listdir(paths.stops) if x.endswith(".json")]) + 1
    name = {"Стоп": "stop"}.get(rec.get("reason")) or re.sub(r"[^A-Za-z0-9]+", "-", str(rec.get("reason"))).strip("-")
    dest = os.path.join(paths.stops, "%d-%s.json" % (n, name or "stop"))
    os.rename(paths.stop, dest)
    tg = Tg(tg_transport or Link(TG_HOST), read_token(paths), read_chat(paths))
    ups = tg.updates(None, 0)
    st = load_json(paths.state) or {}
    if ups:
        st["tg_offset"] = max(u["update_id"] for u in ups if isinstance(u, dict)) + 1
        tg.updates(st["tg_offset"], 0)
    write_atomic(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    out("CLEARED the stop record %s into %s; the chat read past %s update(s)" % (rec.get("reason"), dest,
                                                                                 len(ups or [])))
    return 0


def mode_status(paths=P):
    st = load_json(paths.state) or {}
    orders, keys, tickers, refused, skip = replay_orders((read_text(paths.orders, "") or "").split("\n"))
    status = collections.Counter(o.get("status") for o in orders.values())
    out("STATUS started %s; b0 %s; keys %d; orders %s; refused %d; skipped %d; scans %s; reading %s; stop %s" % (
        utc(st["start_ts"]) if st.get("start_ts") else "never", st.get("b0"), len(keys), dict(status), len(refused),
        len(skip), st.get("scans"), st.get("reading"), (stop_record(paths) or {}).get("reason")))
    return 0


def mode_unit(label):
    rc, so, se = run_cmd(["systemctl", "show", UNIT, "-p", "LoadState", "-p", "ActiveState", "-p", "SubState",
                          "-p", "Result", "-p", "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p",
                          "UnitFileState", "-p", "MemoryPeak", "-p", "ActiveEnterTimestamp"])
    out("UNIT %s %s" % (label, " ".join(so.split())))
    same = os.path.exists(UNIT_FILE) and read_text(UNIT_FILE) == read_text(os.path.join(SVC, "k2-bot.service"))
    out("UNIT FILE %s byte for byte the service's copy: %s" % (UNIT_FILE, same))
    return 0


def mode_serve(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, max_loops=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    rec = stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), utc(rec.get("t", 0)), peak_line()))
        return 3
    if transport is None:
        ok, checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
        floors()
    assert proved(paths, code_sha()) or transport is not None, "BLOCKED: no prove of this code read PASS"
    st = load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts") and st.get("b0"), "BLOCKED: no state of the unit's"
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep)
    try:
        rc = u.run(max_loops=max_loops)
    except Exception:
        u.j.write("error", trace=traceback.format_exc()[-2000:])
        u.report("K2: ошибка в работе, systemd перезапустит бот через минуту.")
        raise
    out("SERVE exit %d; %s" % (rc, peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi and Telegram --------------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s

    def mono(self):
        return self.t


class Fake:
    """Kalshi's Trade API and Telegram's Bot API as this unit uses them, in process: Ed25519 signatures verified,
    immediate-or-cancel orders matched at the book's touch, fills listed after `lag` reads, settlements paid."""

    def __init__(self, clock, K, pub, kid, b0=Fr(5550, 100), chat=777001, lag=1):
        self.clock, self.K, self.pub, self.kid, self.chat, self.lag = clock, K, pub, kid, chat, lag
        self.balance, self.markets, self.series = b0, [], {}
        self.subs = {}                   # the other subaccounts' balances on shard 0 (TZ-63)
        self.fills, self.settles, self.orders, self.positions = [], [], [], {}
        self.updates, self.sent, self.uid = [], [], 100
        self.attest = int(clock()) + 7 * 86400
        self.trading, self.fail_next, self.refuse = True, None, {}
        self.reads = collections.Counter()
        self.log = []

    # Kalshi
    def kalshi(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        q = dict(urllib.parse.parse_qsl(qs))
        p = path[len(K_PREFIX):]
        self.log.append((method, p))
        signed = "KALSHI-ACCESS-SIGNATURE" in h
        self.reads["signed"] += 1 if signed else 0
        if signed and self.reads["signed"] > 60:
            if h["KALSHI-ACCESS-KEY"] != self.kid:
                return self.reply(401, {"error": {"code": "authentication_error", "message": "bad key"}})
        elif signed:
            msg = self.K.pre_sign(h["KALSHI-ACCESS-TIMESTAMP"], method, path_qs)
            ok = h["KALSHI-ACCESS-KEY"] == self.kid and self.K.ed_verify(
                self.pub, msg, base64.b64decode(h["KALSHI-ACCESS-SIGNATURE"]))
            if not ok:
                return self.reply(401, {"error": {"code": "authentication_error", "message": "bad signature"}})
        if self.fail_next == (method, p):
            self.fail_next = None
            raise OSError(104, "connection reset")
        if method == "GET" and p == "/exchange/status":
            return self.reply(200, {"trading_active": self.trading, "exchange_index_statuses": [
                {"exchange_index": 0, "trading_active": self.trading}]})
        if method == "GET" and p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "name": "k1-stockholm", "key_type":
                                                  "ed25519", "scopes": ["read", "write::trade"]}],
                                    "api_key_region_expiration_ts": self.attest})
        sub = int(q["subaccount"]) if "subaccount" in q else None
        mine = lambda x: sub is None or x.get("_sub", 0) == sub
        bare = lambda x: {k: v for k, v in x.items() if not k.startswith("_")}
        if method == "GET" and p == "/portfolio/balance":
            # as TZ-63 measured Kalshi: the breakdown counts every subaccount's cash on a shard, named or not; the
            # top-level balance the named subaccount's, as Kalshi's page says
            bal = self.balance if not sub else self.subs.get(sub, Fr(0))
            whole = self.balance + sum(self.subs.values(), Fr(0))
            return self.reply(200, {"balance": int(bal * 100), "balance_dollars": "%.6f" % float(bal),
                                    "balance_breakdown": [{"exchange_index": 0, "balance": "%.4f" % float(whole)},
                                                          {"exchange_index": 2, "balance": "0.0000"}]})
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            rows = [{"subaccount_number": n, "exchange_index": 0, "balance": "%.6f" % float(v),
                     "updated_ts": int(self.clock())} for n, v in [(0, self.balance)] + sorted(self.subs.items())]
            return self.reply(200, {"subaccount_balances": rows})
        if method == "GET" and p == "/portfolio/orders":
            rows = [bare(o) for o in self.orders if (q.get("ticker") in (None, o["ticker"]))
                    and q.get("status") in (None, o["status"]) and mine(o)]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/positions":
            rows = [{"ticker": t, "position_fp": "%.2f" % float(v), "exchange_index": 0}
                    for t, v in sorted(self.positions.items()) if v and not sub]
            return self.reply(200, {"market_positions": rows, "event_positions": [], "cursor": ""})
        if method == "GET" and p == "/portfolio/fills":
            self.reads["fills"] += 1
            rows = [f for f in self.fills if f["_seen"] <= self.reads["fills"] and mine(f) and
                    q.get("order_id") in (None, f["order_id"]) and f["ts"] >= int(q.get("min_ts", 0))]
            return self.reply(200, {"fills": [bare(f) for f in rows], "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            rows = [bare(s) for s in self.settles if iso_epoch(s["settled_time"]) >= int(q.get("min_ts", 0))
                    and mine(s)]
            return self.reply(200, {"settlements": rows, "cursor": ""})
        if method == "GET" and p == "/markets":
            start = int(q.get("cursor") or 0)
            page = self.markets[start:start + int(q.get("limit", 1000))]
            nxt = start + len(page)
            return self.reply(200, {"markets": page, "cursor": str(nxt) if nxt < len(self.markets) else ""})
        if method == "GET" and p.startswith("/series/"):
            s = urllib.parse.unquote(p[len("/series/"):])
            return self.reply(200, {"series": self.series[s]}) if s in self.series else self.reply(404, {})
        if method == "POST" and p == "/portfolio/events/orders":
            return self.order(json.loads(body.decode("utf-8")))
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders:
                if o["status"] == "resting" and mine(o):
                    o["status"] = "canceled"
            return self.reply(204, None)
        return self.reply(404, {"error": {"code": "not_found", "message": p}})

    def reply(self, status, doc):
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(self.clock(), usegmt=True)}, data, None, 3

    def market(self, ticker):
        return [m for m in self.markets if m["ticker"] == ticker][0]

    def order(self, b):
        t = b["ticker"]
        if t in self.refuse:
            return self.reply(self.refuse[t][0], {"error": {"code": self.refuse[t][1], "message": "refused"}})
        m = self.market(t)
        oid = "%08x-0000-4000-8000-%012x" % (len(self.orders) + 1, len(self.orders) + 1)
        count, price = Fr(b["count"]), Fr(b["price"])
        assert b["time_in_force"] == "immediate_or_cancel" and b["count"] == SIZE_TEXT
        if b["side"] == "bid":
            ask = Fr(m["yes_ask_dollars"])
            fill = count if ask <= price else Fr(0)
            side, px = "yes", ask
        else:
            bid = Fr(m["yes_bid_dollars"])
            fill = count if bid >= price else Fr(0)
            side, px = "no", 1 - bid
        fee = fee_model(px, fill, Fr(1)) if fill else Fr(0)
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": t,
                            "status": "executed" if fill else "canceled", "fill_count_fp": "%.2f" % float(fill)})
        if fill:
            self.balance -= fill * px + fee
            self.positions[t] = self.positions.get(t, Fr(0)) + (fill if side == "yes" else -fill)
            yp = px if side == "yes" else 1 - px
            self.fills.append({"fill_id": "f-%d" % (len(self.fills) + 1), "trade_id": "x", "order_id": oid,
                               "ticker": t, "market_ticker": t, "outcome_side": side, "book_side":
                               "bid" if side == "yes" else "ask", "count_fp": "%.2f" % float(fill),
                               "yes_price_dollars": "%.4f" % float(yp), "no_price_dollars": "%.4f" % float(1 - yp),
                               "is_taker": True, "fee_cost": "%.6f" % float(fee), "created_time":
                               iso(self.clock()), "ts": int(self.clock()), "exchange_index": 0,
                               "_seen": self.reads["fills"] + self.lag})
        return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"],
                                "fill_count": "%.2f" % float(fill), "remaining_count": "0.00", "ts_ms": 1})

    def settle(self, ticker, result):
        pos = self.positions.pop(ticker, Fr(0))
        won = (pos > 0 and result == "yes") or (pos < 0 and result == "no")
        rev = int(abs(pos) * 100) if won else 0
        self.balance += Fr(rev, 100)
        self.settles.append({"ticker": ticker, "event_ticker": ticker.rsplit("-", 1)[0], "market_result": result,
                             "revenue": rev, "settled_time": iso(self.clock()), "fee_cost": "0.0000",
                             "yes_count_fp": "0.00", "no_count_fp": "0.00", "exchange_index": 0})

    # Telegram
    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name = path_qs.rsplit("/", 1)[1]
        params = json.loads(body.decode("utf-8")) if body else {}
        if name == "getMe":
            return self.tg_ok({"id": 1, "is_bot": True, "first_name": "K2"})
        if name == "getUpdates":
            off = params.get("offset")
            rows = [u for u in self.updates if off is None or u["update_id"] >= off]
            if off is not None:
                self.updates = [u for u in self.updates if u["update_id"] >= off]
            if not rows and params.get("timeout"):
                self.clock.sleep(params["timeout"])
            return self.tg_ok(rows)
        if name == "sendMessage":
            assert params["chat_id"] == self.chat
            self.sent.append((params["text"], params.get("disable_notification")))
            return self.tg_ok({"message_id": len(self.sent)})
        return 404, {}, b'{"ok": false, "error_code": 404}', None, 1

    def tg_ok(self, result):
        return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1

    def push(self, text, chat=None, kind="private"):
        self.uid += 1
        self.updates.append({"update_id": self.uid, "message": {"text": text, "chat": {
            "id": self.chat if chat is None else chat, "type": kind}}})


def syn_market(ticker, now, yes_bid, yes_ask, end_in=3600, close_in=None, size="10.00", status="active", shard=0,
               early=False):
    close = now + (close_in if close_in is not None else end_in)
    ev = ticker.rsplit("-", 1)[0]
    m = {"ticker": ticker, "event_ticker": ev, "market_type": "binary", "status": status, "exchange_index": shard,
         "close_time": iso(close), "yes_bid_dollars": yes_bid, "yes_ask_dollars": yes_ask,
         "no_bid_dollars": "%.4f" % (1 - float(yes_ask)), "no_ask_dollars": "%.4f" % (1 - float(yes_bid)),
         "yes_bid_size_fp": size, "yes_ask_size_fp": size}
    if early:
        m["expected_expiration_time"] = iso(now + end_in)
    return m


def remove_tree(root):
    for d, sub, files in os.walk(root, topdown=False):
        for f in files:
            os.remove(os.path.join(d, f))
        for s in sub:
            os.rmdir(os.path.join(d, s))
    os.rmdir(root)


def mode_selftest():
    passed = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        passed[0] += 1

    def fails(fn, exc=AssertionError):
        try:
            fn()
        except exc:
            return True
        return False

    class under:
        """A flow under its own mode's audit policy, as its host runs it - never under the selftest's, which writes
        wherever its temporary tree lies: TZ-59's logins met its own policy first on the host (TZ-59a)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    here = os.path.dirname(os.path.abspath(__file__))
    K, T = frozen(here)
    # TZ-58's Ed25519 against RFC 8032's first vector, and the pre-sign text
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a",
       "RFC 8032 vector 1: the public key")
    ok(K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1: the signature")
    ok(K.pre_sign("1796000000123", "GET", "/trade-api/v2/portfolio/fills?min_ts=1") ==
       b"1796000000123GET/trade-api/v2/portfolio/fills", "the pre-sign text drops the query")
    ok(load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], ["ALPHA_INV"], {}).ALPHA_INV == 400,
       "a frozen constant by name")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["tz56"][0]), "0" * 64, ["ALPHA_INV"], {})),
       "a frozen file at another hash refused")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], ["bet_log"], {})),
       "a frozen rule whose names env lacks refused")
    # K2's terms
    ok((LO, HI, SPREAD_MAX, SIZE, LIMIT, LOSS_STOP) == (Fr(4, 5), Fr(19, 20), Fr(1, 20), Fr(1, 10), Fr(50),
                                                        Fr(49)), "the terms")
    ok((M_E, M_N, D_E, D_N, CAP_E, CAP_N) == (Fr(1, 2), Fr(101, 200), Fr(1, 100), Fr(1, 100), Fr(1), Fr(100, 99)),
       "the test's constants")
    ok(MEM_FLOOR == 230208000 and DISK_FLOOR == 2247483648, "the floors")
    ok(utc(B_SSH_AT) == "2026-11-28T23:42:00Z" and utc(BOSS_LOGIN_AT) == "2026-11-28T15:07:03Z",
       "B-SSH's instant and the Boss's own login's")
    # the market, its window, its favourite
    now = 1796000000
    g = syn_market("KXNFLGAME-26DEC07DALSEA-SEA", now, "0.8600", "0.8800", end_in=7200, close_in=200000,
                   early=True)
    ok(market_end(g) == now + 7200 and in_window(g, now), "a game's end is its expected expiration")
    ok(not in_window(g, now + 7200 + LATE_S) and in_window(g, now + 7200 + LATE_S - 1), "LATE_S past the end")
    ok(not in_window(g, now + 7200 - WINDOW_S - 1) and in_window(g, now + 7200 - WINDOW_S), "the last day's start")
    w = syn_market("KXHIGHNY-26DEC01-B40", now, "0.0500", "0.0800", end_in=5000)
    ok(market_end(w) == now + 5000 and not in_window(w, now + 5000 - CLOSE_GUARD_S), "the last minute out")
    ok(favourite(g) == ("yes", Fr(22, 25), "0.8800", Fr(10)), "Yes at its ask")
    ok(favourite(w) is None, "No at 0.95 is out of the band")
    w2 = syn_market("KXHIGHNY-26DEC01-B41", now, "0.0600", "0.0800", end_in=5000)
    ok(favourite(w2) == ("no", Fr(47, 50), "0.0600", Fr(10)), "No at 1 less the Yes bid")
    ok(favourite(syn_market("A-B-C", now, "0.7800", "0.8400")) is None, "a spread above 0.05")
    ok(favourite(syn_market("A-B-C", now, "0.8000", "0.8000")) is None, "a crossed or locked book")
    ok(favourite(syn_market("A-B-C", now, "0.8400", "0.8500", size="0.05")) is None, "under SIZE offered")
    bad = syn_market("A-B-C", now, "0.8400", "0.8500")
    bad["no_ask_dollars"] = "0.1700"
    ok(favourite(bad) is None, "the book's two faces disagree")
    ok(favourite(syn_market("A-B-C", now, "0.9300", "0.9500")) is None, "0.95 is out")
    ok(favourite(syn_market("A-B-C", now, "0.7900", "0.8000"))[:2] == ("yes", Fr(4, 5)), "0.80 is in")
    ok(not market_ok(syn_market("A-B-C", now, "0.84", "0.85", shard=2)) and
       not market_ok(syn_market("A-B-C", now, "0.84", "0.85", status="initialized")), "shard 0, active")
    ok(key_of(g) == "KXNFLGAME|%s" % day_text(now + 7200), "the key: series and the day of the end")
    a1 = syn_market("S1-E1-A", now, "0.8600", "0.8800")
    a2 = syn_market("S1-E2-B", now, "0.8600", "0.8800")
    cands, c = page_candidates([a1, a2, w2, syn_market("S9-E-X", now, "0.5", "0.51")], now, {}, {}, {})
    ok(len(cands) == 2 and c["band"] == 3 and c["window"] == 4, "one candidate a key")
    ok(cands[0][0]["ticker"] == min(("S1-E1-A", "S1-E2-B"), key=rank) or cands[1][0]["ticker"] in
       ("S1-E1-A", "S1-E2-B"), "the key's best-ranked market")
    ok(page_candidates([a1], now, {key_of(a1): {}}, {}, {})[0] == [], "an owned key")
    ok(page_candidates([a1], now, {}, {"S1-E1-A": "x"}, {})[0] == [], "a refused market")
    sp = {"fee_type": "quadratic", "category": "Sports"}
    ok(series_allowed(sp, now, now + 7200) == (True, None) and series_allowed(sp, now, now + 3000)[0] is False
       and series_allowed(sp, now, None)[0] is False, "the attestation gates Sports")
    ok(series_allowed({"fee_type": "flat", "category": "Economics"}, now, None)[0] is False and
       series_allowed({"fee_type": "quadratic_with_maker_fees", "category": "Economics"}, now, None)[0],
       "the fee types")
    ok(fee_model(Fr(88, 100), SIZE, 1) == Fr(740, 1000000) and fee_model(Fr(88, 100), Fr(1), 1) == Fr(7392, 1000000),
       "the trade fee: 0.07 x 0.10 x 0.88 x 0.12 = 0.000739..., up to 0.000740")
    ok(max_cost(Fr(88, 100), 1) == Fr(88, 1000) + Fr(740, 1000000) + CENTICENT, "an order's most")
    ok(order_body("T", "k2-x", "no", "0.0600") == {"ticker": "T", "client_order_id": "k2-x", "side": "ask",
                                                    "count": "0.10", "price": "0.0600", "time_in_force":
                                                    "immediate_or_cancel", "self_trade_prevention_type":
                                                    "taker_at_cross"}, "No by selling Yes at the Yes bid")
    # the records and the reading
    fy = fill_row({"fill_id": "f1", "ticker": "T", "order_id": "o", "outcome_side": "no", "count_fp": "0.10",
                   "yes_price_dollars": "0.0600", "no_price_dollars": "0.9400", "fee_cost": "0.000395",
                   "created_time": "2026-11-29T10:00:00Z"})
    ok(fy["price"] == Fr(94, 100) and fy["count"] == SIZE and fy["fee"] == Fr(395, 1000000), "a No fill's price")
    ok(fill_row({"fill_id": "f1"}) is None and settle_row({"ticker": "T", "revenue": "10"}) is None, "unreadable")
    sx = settle_row({"ticker": "T", "revenue": 10, "settled_time": "2026-11-29T12:00:00Z", "market_result": "no"})
    ok(sx["revenue"] == Fr(1, 10), "revenue in cents")
    led = ledger({"f1": fy}, {"T": sx})
    ok(led["out"] == Fr(94, 1000) + Fr(395, 1000000) and led["back"] == Fr(1, 10) and led["open"] == 0 and
       led["realized"] == led["at_risk"], "the ledger")
    ok(recon_reading(Fr(50), Fr(50), led, 2)[0] is True and recon_reading(Fr(51), Fr(50), led, 2)[0] is False,
       "the reconciliation")
    ps = positions_of({"S|2026-11-29": {"ticker": "S-26NOV29-T", "side": "no"}},
                      {"f1": dict(fy, ticker="S-26NOV29-T")}, {"S-26NOV29-T": sx})
    ok(len(ps) == 1 and ps[0]["part"] == "26NOV29" and ps[0]["day"] == "2026-11-29", "a position's event part")
    us = units_of(ps, day_end("2026-11-29") + LATE_S + SETTLE_LAG_S)
    ok(len(us) == 1 and us[0][3] == (Fr(1, 10) - Fr(94, 1000) - Fr(395, 1000000)) / SIZE and
       units_of(ps, day_end("2026-11-29") + LATE_S + SETTLE_LAG_S - 1) == [], "a unit final LATE_S past its day")
    p2 = dict(ps[0], key="R|2026-11-29", ticker="R-26NOV29-U", count=Fr(1, 10), cost=Fr(9, 100), revenue=Fr(0))
    us = units_of(ps + [p2], day_end("2026-11-29") + LATE_S + SETTLE_LAG_S)
    ok(len(us) == 1 and us[0][4] == 2 and us[0][3] == (Fr(1, 10) - Fr(94, 1000) - Fr(395, 1000000) - Fr(9, 100)) /
       (2 * SIZE), "a game's markets in two series one unit")
    ok(units_of(ps + [dict(p2, settled=None)], day_end("2026-11-29") + LATE_S + SETTLE_LAG_S) == [],
       "a unit with a position unsettled is not final")
    ok(event_part("KXNFLGAME-26DEC07DALSEA-SEA") == "26DEC07DALSEA" and event_part("KXHIGHNY-26DEC01-B40") ==
       "26DEC01", "the event part")
    ok(x_of(Fr(0)) == Fr(1, 2) and fails(lambda: x_of(Fr(1))), "x")
    # K0's bet_log on K2's x against this file's own float path, and the reading's crossing
    ys = [Fr(12, 100) if i % 8 else Fr(-88, 100) for i in range(2000)]
    le, ln_, verdict = check_reading(T, ys, 2000)
    c80 = decimal.Context(prec=80)
    refs = []
    for m0, d0, cap0, up in ((M_E, D_E, CAP_E, True), (M_N, D_N, CAP_N, False)):
        lr, sx_, sv = D(0), D(0), D(0)
        q = lambda f: c80.divide(D(f.numerator), D(f.denominator))
        for i, y in enumerate(ys):
            x = q((y + 1) / 2)
            v = c80.divide(c80.add(D(1) / 4, sv), D(i + 1))
            lam = min(c80.divide(q(d0), v), q(cap0))
            lr = c80.add(lr, c80.ln(c80.add(D(1), c80.multiply(lam, c80.subtract(x, q(m0)) if up else
                                                                 c80.subtract(q(m0), x)))))
            sx_ = c80.add(sx_, x)
            mu = c80.divide(c80.add(D(1) / 2, sx_), D(i + 2))
            sv = c80.add(sv, c80.multiply(c80.subtract(x, mu), c80.subtract(x, mu)))
        refs.append(lr)
    ok(abs(le - refs[0]) < D("1e-50") and abs(ln_ - refs[1]) < D("1e-50"),
       "K0's bet_log on K2's units equals this file's own 80-digit path: %s, %s" % (le, ln_))
    ok(verdict == ("EARN" if refs[0] >= c80.ln(D(400)) else "NO EARN" if refs[1] >= c80.ln(D(400))
                   else "UNDECIDABLE"), "the reading")
    ok(check_reading(T, [Fr(-88, 100)] * 500, 500)[2] == "NO EARN", "a losing run reads NO EARN")
    ok(accepted_logins(["1795909200.1 h sshd[9]: Accepted password for root from 10.0.0.5 port 4 ssh2",
                        "1795909400.2 h sshd[9]: Accepted publickey for root from 10.0.0.5 port 5 ssh2: ED25519 "
                        + EXECUTOR_KEY]) == [(1795909200.1, "password", "root", "10.0.0.5", None),
                                             (1795909400.2, "publickey", "root", "10.0.0.5", EXECUTOR_KEY)],
       "sshd's acceptances")
    acc = accepted_logins(["1795909200.1 h sshd[9]: Accepted password for root from 10.0.0.5 port 4 ssh2"])
    b0 = BOSS_LOGIN_AT - 6203                # the Kalshi host's boot, 2026-11-28T13:23:40Z
    ek = {"root": [EXECUTOR_KEY]}
    ok(logins_reading(b0, b0 + 6, acc, [("root", "pts/0", "10.0.0.5", 1795909250.0),
                                       ("root", "tty1", "0.0.0.0", b0 + 100)], "10.0.0.5", ek)[0],
       "B-ACCESS's password and a console pass")
    late = accepted_logins(["1795909500.1 h sshd[9]: Accepted password for root from 10.0.0.5 port 4 ssh2"])
    ok(not logins_reading(b0, b0 + 6, late, [], "10.0.0.5", ek)[0], "a password after B-SSH fails")
    other = accepted_logins(["1795909200.1 h sshd[9]: Accepted password for root from 10.0.0.9 port 4 ssh2"])
    ok(not logins_reading(b0, b0 + 6, other, [], "10.0.0.5", ek)[0], "another address fails")
    ok(not logins_reading(b0, b0 + 6, [], [], "10.0.0.5", ek, False)[0], "wtmp unread fails")
    ok(not logins_reading(b0, b0 + 6, [], [], "10.0.0.5", {"root": [EXECUTOR_KEY, "SHA256:x"]})[0]
       and not logins_reading(b0, b0 + 100, [], [], "10.0.0.5", ek)[0], "a second key, a journal that starts late")
    boss = accepted_logins(["%d.4 h sshd[9]: Accepted password for root from 10.0.0.9 port 7 ssh2" % BOSS_LOGIN_AT])
    image = [("linuxuser", "pts/0", "10.0.0.7", b0 - 86400 * k) for k in range(1, 160)]
    mine = ("root", "pts/0", "10.0.0.9", BOSS_LOGIN_AT + 1.0)
    ok(boss_login(boss) == "10.0.0.9" and logins_reading(b0, b0 + 6, boss + acc, image + [mine], "10.0.0.5", ek)[0],
       "the Boss's own login at 15:07:03, his session after it and the image's sessions before the boot pass")
    ok(not logins_reading(b0, b0 + 6, boss, [("root", "pts/0", "10.0.0.9", B_SSH_AT + 5.0)], "10.0.0.5", ek)[0]
       and not logins_reading(b0, b0 + 6, [], [mine], "10.0.0.5", ek)[0]
       and not logins_reading(b0, b0 + 6, boss + boss, [mine], "10.0.0.5", ek)[0]
       and not logins_reading(b0, b0 + 6, boss, [mine, ("linuxuser", "pts/0", "10.0.0.7", b0 + 50.0)], "10.0.0.5",
                              ek)[0]
       and not logins_reading(b0, b0 + 6, boss, [("root", "pts/0", "10.0.0.8", None)], "10.0.0.5", ek)[0],
       "his address after B-SSH, his session with no login, two logins at his instant, a session of this boot from a "
       "third address, an unread instant: each fails")
    ok(login_shells("root:x:0:0:root:/root:/bin/bash\nsync:x:4:65534:sync:/bin:/bin/sync\nd:x:1:1::/:"
                    "/usr/sbin/nologin\n") == [("root", "/root")], "the accounts that can log in")
    ok(wtmp_sessions("root     pts/0        10.0.0.5 2026-11-28T23:40:00+00:00 - 2026-11-28T23:41:00+00:00\n"
                     "reboot   system boot  0.0.0.0 2026-11-28T13:23:40+00:00\n\nwtmp begins x\n") ==
       [("root", "pts/0", "10.0.0.5", 1795909200.0)], "wtmp's sessions, each with its start")
    ok(tg_command("  Стоп ") == "stop" and tg_command("статус") == "status" and tg_command("/start x") == "start",
       "the commands")
    ok(chat_commands([{"update_id": 5, "message": {"text": "Стоп", "chat": {"id": 9}}},
                      {"update_id": 6, "message": {"text": "Стоп", "chat": {"id": 8}}}], 9) == [(5, "stop")],
       "another chat's command is ignored")
    ok(start_chats([{"update_id": 1, "message": {"text": "/start", "chat": {"id": 3, "type": "private"}}},
                    {"update_id": 2, "message": {"text": "/start", "chat": {"id": 4, "type": "group"}}}]) == [3],
       "the private chats that sent /start")
    ok(usd(Fr(-12345, 1000)) == "-12,34" and usd_signed(Fr(5, 100)) == "+0,05", "money in messages")
    # the audit hook's policy
    tp = Paths(etc="/tmp/k2-selftest-etc", var="/tmp/k2-selftest-var")
    ok(policy("serve", "socket.__new__", (None, socket.AF_INET6), tp) is not None and
       policy("serve", "socket.__new__", (None, socket.AF_INET), tp) is None, "IPv4 alone")
    ok(policy("serve", "socket.getaddrinfo", ("evil.example", 443, socket.AF_INET), tp) is not None and
       policy("serve", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is None and
       policy("find-chat", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is not None,
       "the hosts a mode may reach")
    ok(policy("serve", "open", (tp.var + "/state.json", "w", None), tp) is None and
       policy("serve", "open", ("/etc/passwd", "w", None), tp) is not None and
       policy("status", "open", (tp.key, "r", None), tp) is not None and
       policy("reprove", "open", (tp.key, "r", None), tp) is None and
       policy("reprove", "open", (tp.var + "/prove-2.json", "xb", None), tp) is None and
       policy("logins", "open", ("/var/lib/l1-bot/x", "r", None), tp) is not None, "writes, the key, other units")
    ok(policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is not None and
       policy("unit", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is None, "processes by mode")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR), tp) is None for m in
           ("serve", "host", "logins", "find-chat", "ready", "prove", "reprove", "clear-stop", "status", "unit",
            "selftest")) and
       policy("logins", "open", ("/dev/sda", None, os.O_RDWR), tp) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the flows, on a temporary tree and the stand-in
    root = "/tmp/k2-selftest-%d" % os.getpid()
    paths = Paths(etc=root + "/etc", var=root + "/var", svc=here)
    HOOK_PATHS[0] = paths
    try:
        os.makedirs(paths.etc, mode=0o700)
        os.makedirs(paths.var, mode=0o700)
        kseed = hashlib.sha256(b"btc-5m-twap TZ-59 selftest").digest()
        write_private(paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed).encode())
        write_private(paths.pub, K.public_pem(K.ed_public(kseed)).encode())
        kid = "9238c066-0000-4000-8000-000000000001"
        write_private(paths.keyid, (kid + "\n").encode())
        write_private(paths.token, b"123456789:" + b"A" * 35 + b"\n")
        clk = Clock(now)
        fk = Fake(clk, K, K.ed_public(kseed), kid)
        # find-chat: none, then the Boss's /start
        with under("find-chat"):
            ok(mode_find_chat(paths, fk.telegram, wait_s=60, sleep=clk.sleep, clock=clk) == 4, "no /start: exit 4")
            fk.push("/start")
            ok(mode_find_chat(paths, fk.telegram, sleep=clk.sleep, clock=clk) == 0 and read_chat(paths) == fk.chat,
               "the chat pinned")
        fk.series = {"S%d" % i: {"ticker": "S%d" % i, "category": "Climate and Weather" if i % 3 else "Sports",
                                 "fee_type": "quadratic", "fee_multiplier": 1} for i in range(1, 9)}
        fk.markets = [syn_market("S%d-E%d-M" % (i, i), now, "0.8600", "0.8800" if i % 2 else "0.8700",
                                 end_in=3600 * i) for i in range(1, 9)]
        fk.markets.append(syn_market("S1-E9-N", now, "0.0600", "0.0800", end_in=3600))
        # ready: the balance short, then funded
        fk.balance = Fr(550, 100)
        with under("ready"):
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 4, "G-READY FAIL under 50 USD")
            fk.balance = Fr(5550, 100)
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 0, "G-READY PASS")
        # the prove: one buy, its fill listed after two reads, the drill
        fk.lag = 2
        fk.push("Стоп")
        with under("prove"):
            rc = mode_prove(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, drill_wait=120)
        rec = load_json(paths.var + "/prove-1.json")
        ok(rc == 0 and rec["pass"] and rec["fill_reads"] >= 2 and rec["G-FEE"] and rec["G-LEDGER"],
           "G-PROVE PASS: %s" % {g: rec.get(g) for g in ("G-BUY", "G-FILL", "G-FEE", "G-LEDGER", "G-STOP")})
        ok((stop_record(paths) or {}).get("reason") == "drill", "the drill's stop record")
        with under("serve"):
            ok(mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep) == 3, "G-HOLD: exit 3")
            n_log = len(fk.log)
            ok(mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep) == 3 and len(fk.log) == n_log,
               "a held unit makes no request")
        fk.push("Стоп")
        with under("clear-stop"):
            ok(clear_stop(paths, fk.telegram) == 0 and stop_record(paths) is None, "the stop cleared")
        # serve: a pass buys one market a key under the ceiling; a lost answer is found by its client id
        fk.lag = 1
        fk.fail_next = ("POST", "/portfolio/events/orders")
        fk.refuse["S5-E5-M"] = (400, "invalid_order")
        fk.refuse["S8-E8-M"] = (429, "too_many_requests")
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        orders = replay_orders(read_text(paths.orders).split("\n"))
        ok(rc == 0 and len(orders[1]) >= 6, "keys bought: %d" % len(orders[1]))
        ok("S5-E5-M" in orders[3], "a refused market is not ordered again")
        ok("S8-E8-M" not in orders[3] and not [k for k in orders[1] if k.startswith("S8|")],
           "a 429 leaves the market and its key free")
        ok(len({o["key"] for o in orders[0].values() if o.get("status") in ("filled", "unknown", "lost")}) ==
           len(orders[1]), "one order filled a key")
        ok(max(collections.Counter(f["ticker"].split("-")[0] for f in fk.fills).values()) == 1,
           "at most one market of a series' day")
        st = load_json(paths.state)
        ok(st["scans"] >= 1 and abs(fk.balance - (fx(st["b0"]) - sum(Fr(f["count_fp"]) * Fr(
            f["%s_price_dollars" % f["outcome_side"]]) + Fr(f["fee_cost"]) for f in fk.fills))) < Fr(1, 1000000),
           "the stand-in's balance is the start's less every fill")
        # a restart with two orders sent and no answer: one the venue never took - lost, its key kept; one it
        # filled - found by its client id, its fill the unit's own
        for i in (10, 11):
            fk.series["S%d" % i] = {"ticker": "S%d" % i, "category": "Economics", "fee_type": "quadratic",
                                    "fee_multiplier": 1}
            fk.markets.append(syn_market("S%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=7200))
        for i, coid in ((10, "k2-restart-a"), (11, "k2-restart-b")):
            m = fk.market("S%d-E%d-M" % (i, i))
            with under("serve"):
                append_order(paths, {"coid": coid, "key": key_of(m), "ticker": m["ticker"], "side": "yes",
                                     "price": "22/25", "yes": "0.8800", "max": str(max_cost(Fr(22, 25), 1)),
                                     "mult": "1", "t": clk(), "e": market_end(m), "series": "S%d" % i,
                                     "category": "Economics", "status": "sent"})
        fk.order(order_body("S11-E11-M", "k2-restart-b", "yes", "0.8800"))
        n_fills = len(fk.fills)
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=2)
        after = replay_orders(read_text(paths.orders).split("\n"))[0]
        ok(rc == 0 and after["k2-restart-a"]["status"] == "lost" and after["k2-restart-b"]["status"] == "filled"
           and after["k2-restart-b"].get("confirmed") and len(fk.fills) == n_fills,
           "orders sent before a restart resolved: %s, %s" % (after["k2-restart-a"]["status"],
                                                             after["k2-restart-b"]["status"]))
        # settlements: the status, a digest an hour on
        for f in list(fk.fills):
            fk.settle(f["ticker"], "yes" if f["outcome_side"] == "yes" else "no")
        clk.sleep(3700)
        fk.push("Статус")
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=2)
        ok(rc == 0 and any("Рассчитано: " in t for t, _s in fk.sent), "«Статус» answered")
        ok(any(s for _t, s in fk.sent), "a silent digest")
        # a foreign fill stops the unit
        fk.fills.append(dict(fk.fills[0], fill_id="f-x", order_id="zzzz", ticker="OTHER-X-Y", _seen=0))
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=2)
        ok(rc == 3 and stop_record(paths)["reason"] == "FOREIGN", "FOREIGN stops it")
        fk.fills.pop()
        fk.push("x")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # the balance moved by hand stops it after RECON_STRIKES reads
        fk.balance += 5
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=30)
        ok(rc == 3 and stop_record(paths)["reason"] == "UNRECONCILED", "UNRECONCILED stops it")
        fk.balance -= 5
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # «Стоп» stops it
        fk.push("Стоп")
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        ok(rc == 3 and stop_record(paths)["reason"] == "Стоп" and any("K2 остановлен" in t for t, _s in fk.sent),
           "«Стоп» stops it")
        with under("status"):
            ok(mode_status(paths) == 0, "status")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # TZ-63: KM1's fill, settlement and resting order on subaccount 1, and its balance, are not K2's - the unit
        # names subaccount SUB on every read and runs on; a read naming none lists them, as TZ-59b's code read
        km = dict(fk.fills[0], fill_id="f-km1", order_id="km1-order", ticker="KM-E1-M", _seen=0, _sub=1,
                  subaccount_number=1, is_taker=False, fee_cost="0.000000")
        fk.fills.append(km)
        fk.settles.append({"ticker": "KM-E1-N", "event_ticker": "KM-E1", "market_result": "yes", "revenue": 10,
                           "settled_time": iso(clk()), "fee_cost": "0.0000", "yes_count_fp": "0.10",
                           "no_count_fp": "0.00", "exchange_index": 0, "_sub": 1})
        fk.orders.append({"order_id": "km1-rest", "client_order_id": "km1-x", "ticker": "KM-E1-M", "status":
                          "resting", "fill_count_fp": "0.00", "_sub": 1})
        fk.subs[1] = Fr(50)
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        ok(rc == 0 and stop_record(paths) is None,
           "KM1's fill, settlement, resting order and balance on subaccount 1 leave K2 running")
        # TZ-63a: the breakdown counts subaccount 1's cash, as TZ-63 measured Kalshi; the unit's balance does not
        whole = json.loads(fk.kalshi("GET", K_HOST, K_PREFIX + "/portfolio/balance?subaccount=0", [])[2])
        ok(abs(fr(whole["balance_breakdown"][0]["balance"]) - fk.balance - Fr(50)) <= Fr(1, 10000),
           "the stand-in as TZ-63 measured Kalshi: the balance_breakdown counts every subaccount's cash on the shard")
        with under("reprove"):
            K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
            mine_ = Unit(paths, k_, tg_, T_, clock=clk, sleep=clk.sleep).read_balance()
        ok(mine_ is not None and abs(mine_ - fk.balance) <= Fr(1, 10 ** 6),
           "the unit's balance its subaccount's own, %s: subaccount 1's 50 USD not counted" % (
               usd(mine_, 4) if mine_ is not None else None))
        listed = json.loads(fk.kalshi("GET", K_HOST, K_PREFIX + "/portfolio/fills?min_ts=0", [])[2])["fills"]
        ok(any(f["fill_id"] == "f-km1" for f in listed), "a read naming no subaccount lists KM1's fill")
        fk.push("Стоп")
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        ok(rc == 3 and [o["status"] for o in fk.orders if o["order_id"] == "km1-rest"] == ["resting"] and
           stop_record(paths).get("resting_gone") is not None, "«Стоп» cancels its own subaccount's orders alone")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # G-REPROVE over the unit's state, after a prove of an earlier code - TZ-59b's in production, stood in here
        p1 = load_json(paths.var + "/prove-1.json")
        os.remove(paths.var + "/prove-1.json")
        write_private(paths.var + "/prove-1.json", (json.dumps(dict(p1, code_sha256="0" * 64)) + "\n").encode())
        K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
        with under("reprove"):
            neg = reprove_flow(paths, k_, tg_, K_, T_, clock=clk, sleep=clk.sleep, drill_wait=60)
        ok(neg["G-READS"] is False and neg["pass"] is False and stop_record(paths) is None and
           not os.path.exists(paths.var + "/prove-2.json"),
           "G-REPROVE's reads FAIL while another subaccount has traded, and no drill is asked")
        fk.fills.remove(km)
        fk.settles = [s for s in fk.settles if s.get("_sub", 0) == 0]
        fk.orders = [o for o in fk.orders if o.get("_sub", 0) == 0]
        fk.push("Стоп")
        with under("reprove"):
            rc = mode_reprove(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, drill_wait=120)
        rec2 = load_json(paths.var + "/prove-2.json") or {}
        ok(rc == 0 and rec2.get("pass") is True and rec2.get("code_sha256") == code_sha() and
           rec2.get("prior") == ["0" * 64] and proved(paths, code_sha()) is not None,
           "G-REPROVE PASS: %s" % {g: rec2.get(g) for g in ("G-READS", "G-LEDGER", "G-STOP")})
        ok((stop_record(paths) or {}).get("reason") == "drill" and rec2.get("G-STOP") is True,
           "the reprove's drill: the stop record")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # losses up to the stop: every new market lost
        fk.markets = [syn_market("L%d-E%d-M" % (i, i), clk(), "0.9000", "0.9200", end_in=1800)
                      for i in range(1, 600)]
        fk.series.update({"L%d" % i: {"ticker": "L%d" % i, "category": "Economics", "fee_type": "quadratic",
                                      "fee_multiplier": 1} for i in range(1, 600)})
        stopped = None
        for _r in range(40):
            with under("serve"):
                rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=2)
            for t in list(fk.positions):
                fk.settle(t, "no")
            clk.sleep(SCAN_S)
            if rc == 3:
                stopped = stop_record(paths)["reason"]
                break
        ok(stopped in ("NO EARN", "LOSS"), "a losing run stops: %s" % stopped)
        with under("serve"):
            u = Unit(paths, *open_venue(paths, fk.kalshi, fk.telegram)[2:3], tg=None, T=T, clock=clk)
            u.load_venue()
            ok(u.led()["at_risk"] <= LIMIT, "the ceiling held: %s" % u.led()["at_risk"])
            n_units = len(units_of(u.positions_held(), clk() + 3 * 86400))
            clk.sleep(3 * 86400)
            u.st["reading"] = {"n": 0, "verdict": "UNDECIDABLE"}
            try:
                u.check()
                reason = None
            except Stop as st_:
                reason = st_.reason
        ok(n_units >= 500 and reason == "NO EARN" and u.st["reading"]["n"] == CHECK_EVERY,
           "the units of a losing run read NO EARN at the first check: %d units, %s" % (n_units, reason))
        # G-LOGINS, the unit's read of systemd and KH under their own policies: journalctl, last and systemctl stood
        # in by scripts on PATH, each writing to its stderr, which subprocess discards to the null device - the path
        # TZ-59 blocked on; the host and its accounts by a stand-in, root's one key not the Executor's
        bindir, home = root + "/bin", root + "/home"
        os.makedirs(home + "/.ssh", mode=0o700)
        os.makedirs(bindir, mode=0o700)
        with open("/proc/stat", encoding="utf-8") as fh:
            boot = int([ln for ln in fh.read().split("\n") if ln.startswith("btime ")][0].split()[1])
        stubs = {"journalctl": "printf '%d.000001 h kernel: Linux\\n%d.5 h sshd[9]: Accepted publickey for root "
                               "from 10.0.0.5 port 5 ssh2: ED25519 %s\\n'" % (boot, boot + 9, EXECUTOR_KEY),
                 "last": "printf 'root     pts/0        10.0.0.5 %s\\nlinuxuser pts/0        10.0.0.7 "
                         "2026-01-01T00:00:00+00:00\\nreboot   system boot  0.0.0.0 2026-11-28T13:23:40+00:00\\n'" %
                 utc(boot + 30).replace("Z", "+00:00"),
                 "systemctl": "printf 'LoadState=not-found\\nActiveState=inactive\\n'"}
        for name, body in sorted(stubs.items()):
            write_private(os.path.join(bindir, name), ("#!/bin/sh\n%s\necho 'a warning' >&2\n" % body).encode())
            os.chmod(os.path.join(bindir, name), 0o700)
        write_private(root + "/passwd", ("root:x:0:0:root:%s:/bin/bash\nd:x:1:1::/:/usr/sbin/nologin\n" %
                                         home).encode())
        write_private(home + "/.ssh/authorized_keys", b"ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIA== stand-in\n")
        saved = {v: os.environ.get(v) for v in ("PATH", "SSH_CONNECTION")}
        os.environ["PATH"] = bindir + ":" + (saved["PATH"] or "/usr/bin:/bin")
        os.environ["SSH_CONNECTION"] = "10.0.0.5 50000 10.0.0.9 22"
        buf, n_refused = io.StringIO(), len(REFUSED)
        try:
            with under("logins"), contextlib.redirect_stdout(buf):
                rc_l = mode_logins(kh=lambda: (True, {}), passwd=root + "/passwd")
            with under("unit"), contextlib.redirect_stdout(buf):
                rc_u = mode_unit("selftest")
            with under("host"):
                kh = assert_kalshi_host()
        finally:
            for v, x in saved.items():
                if x is None:
                    os.environ.pop(v, None)
                else:
                    os.environ[v] = x
        text = buf.getvalue()
        sys.stdout.write(text)
        ok(rc_l == 4 and "L1 the journal holds this boot from its first minute PASS" in text and
           "ACCEPTED %s publickey for root from the capture host key %s" % (utc(boot + 9), EXECUTOR_KEY) in text and
           "SESSION root on pts/0 at %s: the capture host" % utc(boot + 30) in text and
           "SESSION linuxuser on pts/0 at 2026-01-01T00:00:00Z: before this boot" in text and
           "L4 root's one authorized key the Executor's FAIL" in text and
           "G-LOGINS FAIL: 4 of 5; acceptances 1, foreign 0; sessions 2" in text,
           "G-LOGINS under its own policy, its children's stderr discarded: exit %s" % rc_l)
        ok(rc_u == 0 and "UNIT selftest LoadState=not-found ActiveState=inactive" in text and len(kh) == 2 and
           len(REFUSED) == n_refused, "the unit's read of systemd and KH under their own policies, nothing refused")
    finally:
        HOOK_PATHS[0] = P
        remove_tree(root)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], peak_line()))
    return 0

# ---- main ----------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("K2 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    try:
        if mode == "serve":
            rc = mode_serve()
        elif mode == "host":
            rc = mode_host()
        elif mode == "logins":
            rc = mode_logins()
        elif mode == "find-chat":
            rc = mode_find_chat()
        elif mode == "ready":
            rc = mode_ready()
        elif mode == "prove":
            rc = mode_prove()
        elif mode == "reprove":
            rc = mode_reprove()
        elif mode == "clear-stop":
            rc = clear_stop(P)
        elif mode == "status":
            rc = mode_status()
        elif mode == "unit" and len(argv) == 3:
            rc = mode_unit(argv[2])
        elif mode == "selftest":
            rc = mode_selftest()
        else:
            out("usage: k2-bot.py serve|host|logins|find-chat|ready|prove|reprove|clear-stop|status|unit LABEL|"
                "selftest")
            rc = 2
    finally:
        out("END %s; %s" % (mode, peak_line()))
    return rc


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
