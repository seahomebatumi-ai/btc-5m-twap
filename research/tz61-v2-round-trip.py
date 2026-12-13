#!/usr/bin/env python3
"""TZ-61 - a Protocol V2 order's round trip from the live host in Sofia, at no cost: the bot's account, its session
key and the venue's client at its pinned version, through L1's own order path - engine/l1-bot.py's round_trip, taken
from the file map section 0 freezes - on one V2 market and, where one qualifies, one V2 negative-risk market. The
capture host's instrument of this run too.

On the capture host, from /root/tz61-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-61, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees; host on a live host's tree of its
                      own and rt's flow on stand-ins, each under its own audit policy; L1's round trip itself

On the live host, from /root/tz61-work:
    host LABEL        under /usr/bin/python3 -I: the live host by its fixed facts, and L1's files, unit, client and
                      floors as this run needs them; exit 4 where a condition fails. LABEL before or after
    rt                under /root/l1-env/bin/python -I: G-GEO, G-READY, the selection of TZ-61 section 1, and per kind
                      one post-only buy at the lowest price of its tick and its minimum size - placed, seen in the
                      wallet's open orders, cancelled by its id, seen gone, no fill, the wallet's pUSD unchanged: L1's
                      round_trip itself - its V2 position's balance read before and after; the record
                      /var/lib/l1-bot/tz61-rt.json, written once; exit 4 where a gate fails
    selftest          as on the capture host, under /usr/bin/python3 -I

engine/l1-bot.py is loaded from beside this file's directory, engine/ under the same root, by its SHA-256 - map section
0's frozen row - and installs its own audit hook beside this file's: both hold. rt sets L1's mode to prove, whose
policy - IPv4 alone, its hosts, writes under /var/lib/l1-bot - is the one L1's prove ran under (TZ-53); this file's hook
narrows it to TZ-61 section 2: five hosts, no Telegram and no websocket, the session key the one credential opened, one
file written. No mode prints a key, an address, an order's id or a market's full condition id; a price, size or
outcome of a market is neither printed nor kept but this run's own order's.

Written for CryptoTZ/TZ-61-v2-round-trip.md, its capture-host modes TZ-72's instrument's under TZ-61's names, the
reclaim's floor the recorder's since the reward book's stop. The TZ is the specification.
"""

import asyncio
import collections
import datetime
import decimal
import hashlib
import importlib.util
import io
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time
import traceback
import types
import urllib.parse

if not __debug__:
    sys.stderr.write("tz61: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz61-v2-round-trip.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-08-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 91, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-61-"
OWN_TZ = "CryptoTZ/TZ-61-v2-round-trip.md"
BRANCH = "tz-61-v2-round-trip"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz61-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-60's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/etc/kalshi-bot",
             "/var/lib/km1-bot", "/root/km1-bot-svc", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc")
DISK_FLOOR = 4361691000                   # the capture host, while reclaim copies: the recorder's floor, 2,000,000,000
#                                           free, and one day of the consumer's drain, 2,361,691,000 (map section 6)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the live host (map section 6, live host and its identity; section 3, the units and L1's trees)
LIVE_HOSTNAME = "vs-2348"
LIVE_HOST_KEY = ("ssh-ed25519", "SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw")
EXECUTOR_KEY = ("ssh-ed25519", "SHA256:1xbA0Mhjj0NDXcLaefl9D8run7ZKh/oo0xUOmc06Qzo")
AUTHORIZED_KEYS = "/root/.ssh/authorized_keys"
L1_ETC = "/etc/l1-bot"
L1_VAR = "/var/lib/l1-bot"
L1_SVC = "/root/l1-bot-svc"
L1_ENV = "/root/l1-env"
SESSION_KEY = L1_ETC + "/session-key"
ACCOUNT = L1_VAR + "/account.json"
STOP = L1_VAR + "/stop.json"
RECORD = L1_VAR + "/tz61-rt.json"
L1_SHA = "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214"         # map section 0: engine/l1-bot.py
L1_UNIT = "l1-bot.service"
L1_UNIT_FILE = "/etc/systemd/system/" + L1_UNIT
L1_UNIT_SHA = "a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266"    # map section 0: its unit file
SSHD_DROPIN = "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"
SSHD_SHA = "94fff8f1f044b31d393eecf24700dabc5b7316c70a37d0f3984cbc5957563624"      # TZ-49's SSHD_SHA256
SELFTEST_ROOT = "/tmp/l1-bot-selftest"    # L1's self-tests' tree: removed by TZ-60 (map section 7 item 193)
CLIENT_SITE = L1_ENV + "/lib/python3.12/site-packages"
CLIENT_DIST = "polymarket_client-0.20.0.dist-info"
LIVE_MEM_FLOOR = 274917678                # engine/l1-bot.py's MEM_FLOOR: TZ-52's client floor
LIVE_DISK_FLOOR = 2447483648              # engine/l1-bot.py's DISK_FLOOR, bytes available on /
# The unit file and the drop-in as their frozen bytes hold them, so that the self-test builds a live host of its
# own and reads it under host's own audit policy (map section 7 items 219 and 240)
L1_UNIT_TEXT = ("# btc-5m-twap: L1's unit, rule W live at the minimum size from the live host in Sofia (TZ-53, CANO"
                'N PART II).\n'
                '# Installed byte for byte as /etc/systemd/system/l1-bot.service on the live host alone. Its stop i'
                's\n'
                "# systemctl disable --now; the Boss's is «Стоп» in its Telegram chat; the last, the session key's "
                'revocation.\n'
                '[Unit]\n'
                "Description=L1 - rule W live at the minimum size, the bot's orders from the live host\n"
                'Wants=network-online.target\n'
                'After=network-online.target time-sync.target\n'
                'StartLimitIntervalSec=3600\n'
                'StartLimitBurst=5\n'
                '\n'
                '[Service]\n'
                'Type=simple\n'
                'WorkingDirectory=/root/l1-bot-svc\n'
                'ExecStart=/root/l1-env/bin/python -B -u /root/l1-bot-svc/l1-bot.py serve\n'
                'Environment=LC_ALL=C TZ=UTC\n'
                'Restart=on-failure\n'
                'RestartSec=30\n'
                'RestartPreventExitStatus=2 3\n'
                'TimeoutStopSec=60\n'
                'MemoryMax=384M\n'
                'NoNewPrivileges=yes\n'
                'PrivateTmp=yes\n'
                'ProtectSystem=strict\n'
                'ReadWritePaths=/var/lib/l1-bot\n'
                'StandardOutput=append:/var/lib/l1-bot/service.log\n'
                'StandardError=append:/var/lib/l1-bot/service.log\n'
                '\n'
                '[Install]\n'
                'WantedBy=multi-user.target\n')
SSHD_TEXT = ('# btc-5m-twap, TZ-49: root by key alone. Installed byte for byte as\n'
             '# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz49-live-host.py; named to sort\n'
             '# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n'
             'PasswordAuthentication no\n'
             'KbdInteractiveAuthentication no\n'
             'PermitRootLogin prohibit-password\n')
LIVE = types.SimpleNamespace(root="", hostname=None, version=None, host_key=LIVE_HOST_KEY, executor=EXECUTOR_KEY,
                             mem_floor=LIVE_MEM_FLOOR, disk_floor=LIVE_DISK_FLOOR)   # the live host, read as itself
LS = (L1_ETC, SESSION_KEY, L1_ETC + "/relayer-key", L1_ETC + "/telegram-token", L1_ETC + "/chat-id", L1_VAR, ACCOUNT,
      STOP, RECORD, L1_ENV, L1_SVC, L1_SVC + "/l1-bot.py", SELFTEST_ROOT, WORK)

# the selection: TZ-61 section 1, fixed before its data
NET_HOSTS = ("polymarket.com", "clob.polymarket.com", "gamma-api.polymarket.com", "relayer-v2.polymarket.com",
             "polygon.drpc.org")          # L1's geo, CLOB, gamma, relayer and RPC hosts: no Telegram, no websocket
GAMMA_PATH = "/markets/keyset"
LIST_LIMIT = 100                          # one page of gamma's keyset listing
END_MIN_S = 172800                        # a market ending two days after the read at least
MIN_BID = 50                              # thousandths: the order's token shows a best bid of 0.05 at least
BOOKS_MAX = 10                            # book replies read per kind at most
SIZE_MIN, SIZE_MAX = 100, 2000            # hundredths: a market's minimum order size from 1 to 20 shares, the range
#                                           in which engine/l1-bot.py's prove_order takes it for its order's size
KINDS = ("v", "v-nr")                     # a V2 market not negative-risk; a V2 negative-risk market
CASH_MIN = 200000                         # six-decimal units: the largest order's reserve, 20 shares at 0.01
KEY_DAYS = 7                              # the session key's authorization valid this long at least
CID = re.compile(r"0x[0-9a-fA-F]{64}")
ADDRESS_LIKE = re.compile(r"0x[0-9a-fA-F]{40,}")

# ---- the audit hook: TZ-61 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim")
LIVE_MODES = ("host", "rt")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "selftest": (),
         "host": ("systemctl", "timedatectl"), "rt": ("file", "timedatectl")}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")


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


def _exclusive(wmode, flags):
    if isinstance(wmode, str):
        return "x" in wmode
    return isinstance(flags, int) and bool(flags & os.O_EXCL)


def _write_ok(mode, p, excl):
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; rt, its record by
    exclusive create and nothing else; host, nothing. Pure."""
    if mode == "selftest":
        return _under(p, WORK)
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    if mode == "rt":
        return p == RECORD and excl
    return False


def policy(mode, event, args):
    """None where TZ-61 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in ("rt", "selftest"):
            return None                    # asyncio's self-pipe: it never connects
        if fam == socket.AF_INET and mode == "rt":
            return None
        return "a socket of family %r in mode %s" % (fam, mode)
    if event == "socket.getaddrinfo":
        host = args[0] if args else None
        if isinstance(host, bytes):
            host = host.decode("ascii", "replace")
        fam = args[2] if len(args) > 2 else None
        if mode == "rt" and host in NET_HOSTS and fam == socket.AF_INET:
            return None
        return "a lookup of %r in family %r in mode %s" % (host, fam, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if mode == "rt" and isinstance(addr, tuple) and len(addr) == 2 and isinstance(addr[0], str) \
                and IPV4.fullmatch(addr[0]):
            return None
        return "a connection to %r in mode %s" % (addr, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or another unit's own tree"
        if p and _under(p, L1_ETC):
            return "a listing of L1's credentials"
        return None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or another unit's own tree"
        if _under(p, L1_ETC):
            return None if mode == "rt" and p == SESSION_KEY and not _writing(wmode, flags) else \
                "an open of %s in mode %s: the session key alone, in rt alone" % (p, mode)
        if _under(p, L1_VAR) and mode not in LIVE_MODES:
            return "an open of L1's record in mode %s" % mode
        if _writing(wmode, flags) and not _write_ok(mode, p, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    why = policy(MODE[0], event, args)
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


def file_state(path):
    """A path's kind, mode, owner and size - never its content."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return "absent"
    kind = "dir" if os.path.isdir(path) and not os.path.islink(path) else (
        "file" if os.path.isfile(path) and not os.path.islink(path) else "other")
    return "%s mode %04o uid %d bytes %d" % (kind, st.st_mode & 0o7777, st.st_uid, st.st_size)


def names_in(path):
    """A directory's names, sorted, or None where the host does not yield them."""
    try:
        return sorted(os.listdir(path))
    except OSError:
        return None


def sha_of(path):
    """A regular file's SHA-256, or None where the host does not yield it."""
    try:
        return sha256_file(path)[0] if os.path.isfile(path) else None
    except OSError:
        return None


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def run(argv, timeout=20):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def run_read(argv):
    """`run`, guarded: a command the host does not run is a fact unreadable - (None, '', why) - never the end of the
    read (map section 7 item 240). A refusal by the hook is not caught."""
    try:
        return run(argv)
    except (OSError, subprocess.SubprocessError) as exc:
        return None, "", "unreadable: %s" % type(exc).__name__


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024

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


def map_reading(txt):
    """The map's revision, anchors and fingerprint rows as its text holds them. Pure."""
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", txt, re.M)
    return rev, dict(ANCHOR_ROW.findall(txt)), ROW.findall(txt)


def key_fingerprints(text):
    """(type, SHA256:...) of every public key line of a text. Pure."""
    import base64
    found = []
    for ln in text.split("\n"):
        f = ln.split()
        for i, w in enumerate(f[:-1]):
            if w.startswith("ssh-") or w.startswith("ecdsa-") or w.startswith("sk-"):
                try:
                    blob = base64.b64decode(f[i + 1], validate=True)
                except ValueError:
                    break
                found.append((w, "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")))
                break
    return found


def live_gate(hostname, osrel, version, present, keys, pinned=LIVE_HOST_KEY):
    """LH1 to LH5 (map section 6, live host identity): its name's first label, Ubuntu 24.04, Python 3.12, no capture's
    store and no primary checkout, its pinned host key among its own. Pure."""
    lines = osrel.split("\n")
    return {"LH1 the name's first label": hostname.split(".")[0] == LIVE_HOSTNAME,
            "LH2 Ubuntu 24.04": "ID=ubuntu" in lines and 'VERSION_ID="24.04"' in lines,
            "LH3 Python 3.12": tuple(version[:2]) == (3, 12),
            "LH4 no capture and no primary checkout": not present,
            "LH5 its pinned host key": pinned in keys}


def path_expect(label):
    """What `host` asserts of LS's paths: (path, the kinds and modes it may read as). Pure."""
    rec = "absent" if label == "before" else "file mode 0600 uid 0"
    return ((L1_ETC, "dir mode 0700 uid 0"), (SESSION_KEY, "file mode 0600 uid 0 bytes 67"),
            (L1_ETC + "/relayer-key", "file mode 0600 uid 0"), (L1_ETC + "/telegram-token", "file mode 0600 uid 0"),
            (L1_ETC + "/chat-id", "file mode 0600 uid 0"), (L1_VAR, "dir mode 0700 uid 0"),
            (ACCOUNT, "file mode 0600 uid 0"), (STOP, "file mode 0600 uid 0"), (RECORD, rec),
            (L1_ENV, "dir"), (L1_SVC, "dir mode 0700 uid 0"), (L1_SVC + "/l1-bot.py", "file mode 0600 uid 0"),
            (SELFTEST_ROOT, "absent"), (WORK, "dir"))


def path_ok(state, want):
    """A path's state against its expectation: equal where the expectation is absent, else beginning with it. Pure."""
    return state == want if want == "absent" else state == want or state.startswith(want + " ")


def unit_ok(props):
    """L1's unit installed, enabled and not running: its stop record keeps it so (map section 3, the units). Pure."""
    return (props.get("LoadState") == "loaded" and props.get("UnitFileState") == "enabled"
            and props.get("ActiveState") in ("inactive", "failed") and props.get("MainPID") == "0")


def iso(t):
    return datetime.datetime.fromtimestamp(int(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def listing_path(t):
    """Gamma's keyset page of the open V2 markets ending END_MIN_S after t at least, the largest volume first. Pure."""
    q = [("limit", LIST_LIMIT), ("closed", "false"), ("version", "v2"), ("end_date_min", iso(t + END_MIN_S)),
         ("order", "volumeNum"), ("ascending", "false")]
    return GAMMA_PATH + "?" + urllib.parse.urlencode(q)


def _dec(x):
    if isinstance(x, bool) or x is None:
        return None
    try:
        return decimal.Decimal(str(x))
    except decimal.InvalidOperation:
        return None


def thousandths(x):
    """A price as the venue writes it, in thousandths; None where it is not a multiple of 0.001 inside (0, 1). Pure."""
    d = _dec(x)
    if d is None or not d.is_finite():
        return None
    v = d * 1000
    return int(v) if v == v.to_integral_value() and 0 < v < 1000 else None


def hundredths(x):
    """A size as the venue writes it, in hundredths of a share; None where it is not a positive multiple of 0.01.
    Pure."""
    d = _dec(x)
    if d is None or not d.is_finite():
        return None
    v = d * 100
    return int(v) if v == v.to_integral_value() and v > 0 else None


def epoch(s):
    """An instant as gamma writes it, 2026-12-10T15:00:00Z, in epoch seconds; None otherwise. Pure."""
    try:
        return int(datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc).timestamp())
    except (TypeError, ValueError):
        return None


def doc_kind(m, t, kind_of):
    """A listed market's kind for this run and its facts: v where its document reads a V2 market - version v2, open,
    taking orders on its book, trading-eligible, no game's market (no order delay, no game start), its two position
    IDs V2's by L1's own kind_of and equal to its clobTokenIds, its tick 0.01 or 0.001, its minimum size from 1 to 20
    shares, its end END_MIN_S after t at least - that is not negative-risk; v-nr the same that is; else None and the
    first test it fails. Pure but for kind_of, L1's."""
    if not isinstance(m, dict):
        return None, "shape", None
    if m.get("version") != "v2":
        return None, "version", None
    if not all(m.get(k) is True for k in ("active", "acceptingOrders", "enableOrderBook", "tradingEligible")) \
            or m.get("closed") is not False:
        return None, "state", None
    if m.get("secondsDelay") not in (None, 0) or m.get("gameStartTime") not in (None, ""):
        return None, "a game's market", None
    nr = m.get("negRisk")
    if not isinstance(nr, bool):
        return None, "negRisk", None
    pids = m.get("positionIds")
    if not (isinstance(pids, list) and len(pids) == 2 and all(isinstance(p, str) and p.isdigit() for p in pids)):
        return None, "positionIds", None
    if kind_of({"token_ids": list(pids), "neg_risk": nr}) != "v":
        return None, "not V2 position IDs", None
    try:
        ct = json.loads(m.get("clobTokenIds") or "null")
    except (TypeError, ValueError):
        ct = None
    if ct != pids:
        return None, "clobTokenIds", None
    tick = thousandths(m.get("orderPriceMinTickSize"))
    if tick not in (10, 1):
        return None, "tick", None
    size = hundredths(m.get("orderMinSize"))
    if size is None or not SIZE_MIN <= size <= SIZE_MAX:
        return None, "minimum size", None
    end = epoch(m.get("endDate"))
    if end is None or end < t + END_MIN_S:
        return None, "end", None
    cid, slug = m.get("conditionId"), m.get("slug")
    if not (isinstance(cid, str) and CID.fullmatch(cid)):
        return None, "conditionId", None
    if not (isinstance(slug, str) and slug):
        return None, "slug", None
    return ("v-nr" if nr else "v"), "ok", {"slug": slug, "id": str(m.get("id")), "cid": cid, "toks": list(pids),
                                          "tick": tick, "size": size, "end": end, "neg_risk": nr}


def book_facts(doc):
    """A /book reply's best bid and best ask in thousandths - the most over its bids and the least over its asks, the
    reply putting the worst first (map section 6) - its tick, minimum size, negative risk and version; None where it
    is malformed. Pure."""
    if not isinstance(doc, dict) or not isinstance(doc.get("bids", []), list) or \
            not isinstance(doc.get("asks", []), list):
        return None
    side = {}
    for name in ("bids", "asks"):
        px = []
        for lv in doc.get(name) or []:
            if not isinstance(lv, dict):
                return None
            p, s = thousandths(lv.get("price")), hundredths(lv.get("size"))
            if p is None or s is None:
                return None
            px.append(p)
        side[name] = px
    return {"bid": max(side["bids"]) if side["bids"] else None, "ask": min(side["asks"]) if side["asks"] else None,
            "tick": thousandths(doc.get("tick_size")), "size": hundredths(doc.get("min_order_size")),
            "neg_risk": doc.get("neg_risk"), "version": doc.get("version")}


def book_verdict(b, facts):
    """Whether a token's book takes this run's order: a V2 book of the document's negative risk, its tick 0.01 or
    0.001 and its minimum size from 1 to 20 shares; a best bid of MIN_BID at least, so that a bid at the tick stands
    far below every bid shown; and no ask at or below the tick, so that a bid there crosses nothing. (ok, why). Pure."""
    if b is None:
        return False, "book unreadable"
    if b["version"] != "v2":
        return False, "book version"
    if b["neg_risk"] is not facts["neg_risk"]:
        return False, "book negative risk"
    if b["tick"] not in (10, 1):
        return False, "book tick"
    if b["size"] is None or not SIZE_MIN <= b["size"] <= SIZE_MAX:
        return False, "book minimum size"
    if b["bid"] is None or b["bid"] < MIN_BID:
        return False, "no bid of 0.05"
    if b["ask"] is not None and b["ask"] <= b["tick"]:
        return False, "an ask at the tick"
    return True, "ok"


def market_of(c, kind):
    """The market as engine/l1-bot.py's round_trip reads it: slug, kind, toks - the chosen token first - cid,
    min_order in hundredths and book.tick in thousandths. Pure."""
    toks = [c["toks"][c["oi"]], c["toks"][1 - c["oi"]]]
    return types.SimpleNamespace(slug=c["slug"], kind=kind, toks=toks, cid=c["cid"], min_order=c["size"],
                                 book=types.SimpleNamespace(tick=c["tick"]))


def shown(c):
    """A chosen market as the record keeps it: its condition id cut to ten characters and its position IDs to twelve
    digits. Pure."""
    return {"slug": c["slug"], "id": c["id"], "cid": c["cid"][:10] + "...", "toks": [t[:12] + "..." for t in c["toks"]],
            "oi": c["oi"], "tick": c["tick"], "size": c["size"], "end": utc(c["end"]), "neg_risk": c["neg_risk"],
            "i": c["i"]}


def ready61(f, acct, now, max_read):
    """G-READY's checks from L1's account reads. Pure."""
    until = acct.get("valid_until")
    return {"a Deposit Wallet signed for by the session key": f["session"] is True,
            "not in closed-only mode": f["closed_only"] is False,
            "the V2 exchange's pUSD allowance the maximum": isinstance(f["allowance"].get("v"), int)
            and f["allowance"]["v"] >= max_read,
            "the key authorized %d days ahead at least" % KEY_DAYS: isinstance(until, int)
            and until >= now + KEY_DAYS * 86400,
            "no open order of the wallet by the key": f["open"] == 0,
            "its pUSD on chain at least the largest order's reserve, 0.200000": isinstance(f["cash"], int)
            and f["cash"] >= CASH_MIN}


def gates_of(rec):
    """The run's gates from its record, and its PASS: G-RT-VNR is None where no V2 negative-risk market qualified.
    Pure."""
    g = dict(rec["gates"])
    g["G-RT-V"] = (rec["rt"].get("v") or {}).get("pass") is True
    vnr = rec["rt"].get("v-nr")
    g["G-RT-VNR"] = None if vnr is None and "v-nr" not in (rec.get("select") or {}).get("chosen", {}) \
        else (vnr or {}).get("pass") is True
    bal = rec["v2_balance"]
    g["G-V2BAL"] = bool(bal) and set(bal) == set(rec["rt"]) and all(
        isinstance(b["before"], int) and b["before"] == b["after"] for b in bal.values())
    g["G-CLEAN"] = rec.get("open_after") == 0
    need = ("G-GEO", "G-READY", "G-SELECT", "G-RT-V", "G-V2BAL", "G-CLEAN")
    return g, all(g.get(n) is True for n in need) and g["G-RT-VNR"] is not False


def placed_count(rec):
    return sum(1 for r in rec["rt"].values() for p in r.get("placements", [])
               if p["result"] == "live" or p["result"].startswith("accepted"))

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
    create and its SHA-256 checked; an earlier session's directory checked reclaimable and not live."""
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
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), DISK_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the live host: L1's code, its account and the round trips ------------------------------------------------------


def l1_path():
    """engine/l1-bot.py under the root this file stands in: the stage's or the worktree's."""
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "l1-bot.py")


def load_l1(path=None):
    """engine/l1-bot.py as a module, after its bytes are asserted at map section 0's SHA-256. Loading it installs its
    own audit hook, its mode unset until the caller sets it, and its IPv4-only lookup."""
    path = path or l1_path()
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == L1_SHA, "BLOCKED: %s is not engine/l1-bot.py at map section 0's %s" % (
        path, L1_SHA[:12])
    spec = importlib.util.spec_from_file_location("l1bot", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["l1bot"] = mod
    spec.loader.exec_module(mod)
    assert mod.SELF_SHA == L1_SHA, "BLOCKED: the module loaded is not the bytes read"
    return mod


async def balance61(venue, tok):
    """The CLOB's view of the wallet's V2 position in hundredths of a share, through L1's balance_of and
    CONDITIONAL-V2; the refusal's words where it is not served."""
    try:
        return await venue.balance_of("v", tok)
    except Exception as exc:      # the record holds the venue's words (map section 7 item 191)
        return "error %s" % type(exc).__name__


async def select61(l1, net, now):
    """TZ-61 section 1's selection: one listing page; each market's document judged by doc_kind; of a qualifying
    market of a kind not yet chosen, its first position's book and then its second's, until one qualifies - two
    books a market, so BOOKS_MAX, ten, is five markets a kind. No price, size or outcome is kept: of the listing its
    status, bytes and SHA-256, of each book its status, bytes and verdict."""
    status, body, reason = await net.call("GET", "gamma", listing_path(now))
    doc = l1.json_of(body) if status == 200 else None
    ms = doc.get("markets") if isinstance(doc, dict) else None
    sel = {"listing": {"path": listing_path(now), "status": status if status is not None else reason,
                       "bytes": len(body), "sha256": sha256_bytes(body),
                       "markets": len(ms) if isinstance(ms, list) else None},
           "considered": [], "chosen": {}, "books": {k: 0 for k in KINDS}}
    if not isinstance(ms, list):
        return sel
    for i, m in enumerate(ms):
        kind, why, facts = doc_kind(m, now, l1.kind_of)
        row = {"i": i, "slug": str(m.get("slug"))[:80] if isinstance(m, dict) else None, "kind": kind, "why": why}
        if kind is not None and kind in sel["chosen"]:
            row["why"] = "its kind chosen already"
        elif kind is not None and sel["books"][kind] >= BOOKS_MAX:
            row["why"] = "its kind's books read: %d" % BOOKS_MAX
        elif kind is not None:
            row["books"] = []
            for oi in (0, 1):
                sel["books"][kind] += 1
                st, bb, rr = await net.call("GET", "clob", "/book?token_id=" + facts["toks"][oi])
                b = book_facts(l1.json_of(bb)) if st == 200 else None
                ok, w = book_verdict(b, facts)
                row["books"].append({"outcome": oi, "status": st if st is not None else rr, "bytes": len(bb),
                                     "verdict": w})
                if ok:
                    sel["chosen"][kind] = dict(facts, oi=oi, tick=b["tick"], size=b["size"], i=i)
                    break
        sel["considered"].append(row)
        if all(k in sel["chosen"] for k in KINDS):
            break
    return sel


async def rt_flow(l1, acct, net_fn, venue_fn, chain_fn, clock=time.time):
    """G-GEO, G-READY, the selection and the round trips, and the record of every one; every order of the key
    cancelled on every exit by cancel_all, and the wallet's open orders read after it."""
    rec = {"tz": "TZ-61", "code_sha256": sha256_file(os.path.abspath(__file__))[0], "l1_sha256": l1.SELF_SHA,
           "at": utc(clock()), "gates": {}, "rt": {}, "v2_balance": {}, "times": {}}
    g = rec["gates"]
    net = net_fn()
    venue = None
    try:
        reading, country, st = await l1.geo_read(net)
        rec["geo"] = {"reading": reading, "country": country, "status": st}
        g["G-GEO"] = reading == "PASS"
        if not g["G-GEO"]:
            return rec
        venue = await venue_fn()
        chain = chain_fn(net)
        f = await l1.account_reads(venue, chain)
        checks = ready61(f, acct, clock(), l1.MAX_READ)
        rec["ready"] = {"facts": l1.ready_lines(f), "checks": checks, "may buy on": l1.kinds_usable(f),
                        "may sell on": sorted(x for x, v in f["approved"].items() if v is True),
                        "cash": f["cash"], "clob_cash": f["clob_cash"]}
        g["G-READY"] = all(checks.values())
        if not g["G-READY"]:
            return rec
        rec["times"]["select"] = utc(clock())
        sel = await select61(l1, net, int(clock()))
        rec["select"] = dict(sel, chosen={k: shown(c) for k, c in sel["chosen"].items()})
        g["G-SELECT"] = "v" in sel["chosen"]
        if not g["G-SELECT"]:
            return rec
        unit = types.SimpleNamespace(chain=chain, v=venue, c=l1.C, counts=collections.Counter(), clock=clock)
        for kind in KINDS:
            c = sel["chosen"].get(kind)
            if c is None:
                continue
            m = market_of(c, kind)
            rec["times"][kind] = utc(clock())
            b0 = await balance61(venue, m.toks[0])
            r = await l1.round_trip(unit, m)
            b1 = await balance61(venue, m.toks[0])
            rec["rt"][kind] = r
            rec["v2_balance"][kind] = {"before": b0, "after": b1}
            if any(p["result"] == "refused" for p in r.get("placements", [])):
                rec["stopped"] = "the venue refused %s's order: no other order is sent" % kind
                break
        return rec
    except Exception as exc:     # the record is written on every exit (map section 7 item 192)
        rec["error"] = {"words": l1.said(exc), "trace": l1.scrub("".join(traceback.format_exception(exc)))[-3000:]}
        return rec
    finally:
        if venue is not None:
            try:
                n, nn = await venue.cancel_all()
                rec["last_cancel_all"] = {"canceled": n, "not_canceled": nn}
            except Exception as exc:
                rec["last_cancel_all"] = "error %s" % l1.said(exc)
            try:
                rec["open_after"] = len(await venue.open_orders())
            except Exception as exc:
                rec["open_after"] = "error %s" % l1.said(exc)
            await venue.close()
        await net.close()
        rec["gates"], rec["pass"] = gates_of(rec)
        rec["orders"] = placed_count(rec)
        rec["at_end"] = utc(clock())


def rt_lines(rec, units):
    """The record as the report quotes it, a line a fact: no key, address, order id or full condition id. Pure but
    for units, L1's."""
    lines = ["RT G-GEO %s" % rec.get("geo")]
    rd = rec.get("ready") or {}
    lines.append("RT READY %s" % rd.get("facts"))
    lines.append("RT READY may buy on %s; may sell on %s" % (rd.get("may buy on"), rd.get("may sell on")))
    for name, v in (rd.get("checks") or {}).items():
        lines.append("RT G-READY %s: %s" % (name, "PASS" if v else "FAIL"))
    sel = rec.get("select") or {}
    lines.append("RT SELECT listing %s" % sel.get("listing"))
    for row in sel.get("considered", []):
        lines.append("RT SELECT %s" % row)
    for k, c in sorted((sel.get("chosen") or {}).items()):
        lines.append("RT CHOSEN %s %s" % (k, c))
    lines.append("RT SELECT books read %s" % sel.get("books"))
    for k in KINDS:
        r = rec["rt"].get(k)
        if r is None:
            continue
        lines.append("RT G-RT %s (%s): placements %s; seen in %s reads %s; cancel %s; gone in %s reads; matched %s; "
                     "balance %s -> %s" % (k, r.get("market"), [(p["outcome"], p["result"], p["ms"], p["words"])
                                                                  for p in r.get("placements", [])],
                                           r.get("seen_reads"), r.get("seen"), r.get("cancel"), r.get("gone_reads"),
                                           r.get("matched"), units(r["balance"]["before"]),
                                           units(r["balance"]["after"])))
        for name, v in r["checks"].items():
            lines.append("RT G-RT %s %s: %s" % (k, name, "PASS" if v else "FAIL"))
        lines.append("RT V2 balance %s: %s" % (k, rec["v2_balance"].get(k)))
    for key in ("stopped", "error", "last_cancel_all", "open_after", "times"):
        if key in rec:
            lines.append("RT %s %s" % (key, rec[key]))
    for name in ("G-GEO", "G-READY", "G-SELECT", "G-RT-V", "G-RT-VNR", "G-V2BAL", "G-CLEAN"):
        v = rec["gates"].get(name)
        lines.append("RT %s: %s" % (name, "PASS" if v is True else ("not read" if v is None else "FAIL")))
    lines.append("G-RT61 %s; orders placed %d; at %s to %s" % ("PASS" if rec["pass"] else "FAIL", rec["orders"],
                                                             rec["at"], rec.get("at_end")))
    return lines


def is_live(h=LIVE):
    """The live host by its fixed facts (LH1 to LH5), read under h.root - the host's own, or a self-test's tree - each
    guarded: a fact the host does not yield fails its condition (map section 7 item 240)."""
    keys = []
    for n in names_in(h.root + "/etc/ssh") or []:
        if n.startswith("ssh_host_") and n.endswith("_key.pub"):
            keys += key_fingerprints(read_text(os.path.join(h.root + "/etc/ssh", n), "") or "")
    present = [p for p in (CAPTURE_MARK, PRIMARY) if os.path.exists(h.root + p)]
    osrel = read_text(h.root + "/etc/os-release", "") or ""
    return live_gate(h.hostname or socket.gethostname(), osrel, h.version or sys.version_info, present, keys,
                     h.host_key), keys


def mode_host(label, h=LIVE):
    """The live host gate and the facts this run starts and ends from, each a condition: L1's paths by kind, mode,
    owner and size - never a file's content but the code's and the unit file's SHA-256 - its unit installed and
    stopped, its code the frozen row's, the Executor's key among root's, the drop-in TZ-49 installed, the client's
    pinned version, the floors, the clock; root's authorized keys printed, any but the Executor's reported and not
    gated. Every fact read under h.root and guarded: one the host does not yield fails its condition. Exit 4 where any
    condition fails."""
    assert label in ("before", "after"), "host takes before or after"
    gate, keys = is_live(h)
    for k, v in gate.items():
        out("%s: %s" % (k, "PASS" if v else "FAIL"))
    out("the host's keys: %s" % keys)
    assert all(gate.values()), "BLOCKED: not the live host"
    cond = {}
    for p, want in path_expect(label):
        st = file_state(h.root + p)
        cond["PATH %s" % p] = path_ok(st, want)
        out("PATH %s: %s" % (p, st))
    names = names_in(h.root + L1_VAR)
    out("L1's record: %s" % ("unreadable" if names is None else "%d names: %s" % (len(names), names)))
    rc, so, se = run_read(["systemctl", "show", L1_UNIT, "-p", "LoadState", "-p", "UnitFileState", "-p",
                           "ActiveState", "-p", "SubState", "-p", "Result", "-p", "ExecMainStatus", "-p", "NRestarts",
                           "-p", "MainPID", "-p", "InactiveEnterTimestamp"])
    props = dict(ln.split("=", 1) for ln in so.strip().split("\n") if "=" in ln)
    out("UNIT %s exit %s: %s" % (L1_UNIT, rc, "; ".join("%s=%s" % kv for kv in sorted(props.items())) or se.strip()))
    cond["the unit installed, enabled and not running"] = rc == 0 and unit_ok(props)
    cond["the unit file the frozen row's"] = sha_of(h.root + L1_UNIT_FILE) == L1_UNIT_SHA
    cond["L1's code the frozen row's"] = sha_of(h.root + L1_SVC + "/l1-bot.py") == L1_SHA
    cond["the staged copy the frozen row's"] = sha_of(l1_path()) == L1_SHA
    ak = key_fingerprints(read_text(h.root + AUTHORIZED_KEYS, "") or "")
    out("SSHD root's authorized keys: %d; the Executor's among them: %s; any other, reported and not gated: %s" % (
        len(ak), h.executor in ak, [x for x in ak if x != h.executor]))
    cond["the Executor's key among root's authorized keys"] = h.executor in ak
    cond["the sshd drop-in TZ-49's"] = sha_of(h.root + SSHD_DROPIN) == SSHD_SHA
    site = names_in(h.root + CLIENT_SITE)
    dists = None if site is None else [n for n in site if n.startswith("polymarket_client-")]
    out("CLIENT %s" % ("unreadable" if dists is None else dists))
    cond["the client polymarket-client 0.20.0 alone"] = dists == [CLIENT_DIST]
    mem = {}
    for ln in (read_text(h.root + "/proc/meminfo", "") or "").split("\n"):
        f = ln.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            mem[f[0][:-1]] = int(f[1]) * 1024
    try:
        total, avail = fs_bytes(h.root + "/")
    except OSError:
        total, avail = -1, -1
    out("HOST %s: kernel %s; MemTotal %d MemAvailable %d SwapTotal %d SwapFree %d; / %d bytes, %d available" % (
        label, os.uname().release, mem.get("MemTotal", -1), mem.get("MemAvailable", -1), mem.get("SwapTotal", -1),
        mem.get("SwapFree", -1), total, avail))
    cond["MemAvailable at least %d" % h.mem_floor] = mem.get("MemAvailable", 0) >= h.mem_floor
    cond["/ available at least %d" % h.disk_floor] = avail >= h.disk_floor
    rc, so, se = run_read(["timedatectl", "show", "-p", "NTP", "-p", "NTPSynchronized", "-p", "TimeUSec"])
    out("CLOCK exit %s: %s" % (rc, "; ".join(x for x in so.split("\n") if x) or se.strip()))
    cond["the clock NTP-synchronized"] = rc == 0 and "NTPSynchronized=yes" in so.split("\n")
    for k, v in cond.items():
        out("HOST %s %s: %s" % (label, k, "PASS" if v else "FAIL"))
    ok = all(cond.values())
    out("HOST %s %s: %d of %d" % (label, "PASS" if ok else "FAIL", sum(cond.values()), len(cond)))
    return 0 if ok else 4


def mode_rt():
    gate, _keys = is_live()
    assert all(gate.values()), "BLOCKED: rt runs on the live host"
    assert not os.path.exists(RECORD), "BLOCKED: %s stands: the round trips run once" % RECORD
    l1 = load_l1()
    l1.MODE[0] = "prove"
    l1.assert_live()
    assert l1.floors(), "BLOCKED: below a floor"
    assert l1.ntp_synchronized(), "BLOCKED: the clock is not NTP-synchronized"
    k = l1.client()
    key_hex, acct = l1.load_session_key(l1.P), l1.load_account(l1.P)
    rec = asyncio.run(rt_flow(l1, acct, l1.Net, lambda: l1.Venue.open(k, k.PRODUCTION, key_hex, acct),
                              lambda net: l1.Chain(net, acct["wallet"])))
    data = (json.dumps(rec, sort_keys=True, indent=1, default=str) + "\n").encode()
    assert not ADDRESS_LIKE.search(data.decode("utf-8", "replace")), "the record holds an address-like string"
    nb = l1.write_private(RECORD, data)
    out("RT record %s: %d bytes, 0600, sha256 %s" % (RECORD, nb, sha256_bytes(data)))
    for ln in rt_lines(rec, l1.units):
        out(ln)
    out("RT lookups %d, requests %d (L1's counts)" % (l1.COUNTS["lookups"], l1.COUNTS["requests"]))
    return 0 if rec["pass"] else 4

# ---- the self-test -------------------------------------------------------------------------------------------------


class FakeNet:
    """The geoblock, gamma's listing and the CLOB's books, served from literals."""

    def __init__(self, geo, listing, books):
        self.geo, self.listing, self.books, self.calls, self.closed = geo, listing, books, [], False

    async def call(self, method, kind, path, body=None, timeout=15):
        self.calls.append((kind, path))
        if kind == "geo":
            return 200, json.dumps(self.geo).encode(), None
        if kind == "gamma":
            return 200, json.dumps(self.listing).encode(), None
        if kind == "clob" and path.startswith("/book?token_id="):
            b = self.books.get(path.split("=", 1)[1])
            return (200, json.dumps(b).encode(), None) if b is not None else (404, b"{}", None)
        return 404, b"", None

    async def close(self):
        self.closed = True


class FakeChain:
    def __init__(self, cash, allowance):
        self.c, self.a = cash, allowance

    async def cash(self):
        return self.c

    async def allowance(self, spender):
        return self.a.get(spender, 0)

    async def approved(self, token, operator):
        return True


class FakeVenue:
    """The session key's venue as engine/l1-bot.py's Venue answers: an order placed rests and is listed, a cancel by
    id lists it gone; refuse makes the venue refuse every order in its own words; fill fills the next order whole."""

    def __init__(self, refuse=False, fill=False, chain=None):
        self.orders, self.n, self.refuse, self.fill, self.chain, self.placed = {}, 0, refuse, fill, chain, []
        self.balances, self.canceled_all, self.closed = {}, 0, False

    def is_session(self):
        return True

    async def closed_only(self):
        return False

    async def clob_cash(self):
        return self.chain.c

    async def open_orders(self, pages=20):
        return [dict(o) for o in self.orders.values()]

    async def place(self, tok, op, px, size, tick, perf=None):
        self.placed.append((tok, op, px, size, tick))
        if self.refuse:
            return {"result": "refused", "oid": None, "ms": 5, "words": "invalid_order: invalid order version"}
        self.n += 1
        oid = "0x" + "%064x" % self.n
        if self.fill:
            self.balances[tok] = self.balances.get(tok, 0) + size
            self.chain.c -= px * size * 10
            self.fill = False
            return {"result": "accepted matched", "oid": oid, "ms": 5, "words": None}
        self.orders[oid] = {"id": oid, "asset": tok, "side": op, "price": px, "size": size, "matched": 0,
                            "status": "LIVE"}
        return {"result": "live", "oid": oid, "ms": 5, "words": None}

    async def cancel(self, oids):
        got = {o for o in oids if self.orders.pop(o, None) is not None}
        return got, {o: "not found" for o in oids if o not in got}

    async def cancel_all(self):
        n = len(self.orders)
        self.orders.clear()
        self.canceled_all += 1
        return n, 0

    async def fills_of(self, cid, after_s, oids):
        return {}

    async def balance_of(self, kind, tok):
        assert kind == "v"
        return self.balances.get(tok, 0)

    async def close(self):
        self.closed = True


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-72's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-60-k0-poly-third-look.md",
                       "CryptoReports/TZ-60-k0-poly-third-look-report.md", "CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-61-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-61-v2-round-trip-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0],
       "NUMBER: TZ-60's and TZ-62's files are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-61-v2-round-trip\nd\trefs/pull/68/head\n"
                             "e\trefs/tags/rewardbook-streams-1796692600\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-60-k0-poly-third-look\nd\trefs/heads/tz-61a-v2-round-trip\n")[1],
       "refs: TZ-60's branch and a TZ-61a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(DISK_FLOOR == 2000000000 + 2361691000, "the store's floor: the recorder's and one day of the consumer's drain")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz60-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1796688000) == "2026-12-08T00:00:00Z" and iso(1796688000) == "2026-12-08T00:00:00Z",
       "a masked UUID, the instant")
    # the hook: the capture host's modes, as TZ-72's
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("refs", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture"),
                   (policy("number", "open", (ACCOUNT, "r", None)), "L1's record in a capture mode"),
                   (policy("selftest", "open", (SESSION_KEY, "r", None)), "the session key in selftest")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("number", "subprocess.Popen", ("git", ["git"])) is None and
       policy("scratch", "open", (WORK + "/logs/x", "a", None)) is None, "the hook allows each capture mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR)) is None for m in CAPTURE_MODES + ("selftest", "host", "rt"))
       and policy("number", "open", ("/dev/sda", None, os.O_RDWR)) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the hook: the live host's modes (TZ-61 section 2)
    ok(policy("rt", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET)) is None and
       policy("rt", "socket.getaddrinfo", ("api.telegram.org", 443, socket.AF_INET)) is not None and
       policy("rt", "socket.getaddrinfo", ("ws-subscriptions-clob.polymarket.com", 443, socket.AF_INET)) is not None
       and policy("rt", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET6)) is not None and
       policy("rt", "socket.getaddrinfo", ("data-api.polymarket.com", 443, socket.AF_INET)) is not None and
       policy("host", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET)) is not None,
       "rt looks up its five hosts alone, in AF_INET; host none")
    ok(policy("rt", "socket.__new__", (None, socket.AF_INET)) is None and
       policy("rt", "socket.__new__", (None, socket.AF_INET6)) is not None and
       policy("selftest", "socket.__new__", (None, socket.AF_UNIX)) is None and
       policy("selftest", "socket.__new__", (None, socket.AF_INET)) is not None and
       policy("rt", "socket.connect", (None, ("104.18.1.1", 443))) is None and
       policy("rt", "socket.connect", (None, ("2606:4700::1", 443, 0, 0))) is not None,
       "rt: IPv4 sockets and connections alone; asyncio's self-pipe in rt and selftest")
    ok(policy("rt", "open", (SESSION_KEY, "r", None)) is None and
       policy("rt", "open", (L1_ETC + "/relayer-key", "r", None)) is not None and
       policy("rt", "open", (L1_ETC + "/telegram-token", "r", None)) is not None and
       policy("host", "open", (SESSION_KEY, "r", None)) is not None and
       policy("rt", "open", (SESSION_KEY, "w", None)) is not None and
       policy("rt", "os.listdir", (L1_ETC,)) is not None,
       "the session key the one credential opened, in rt alone, never written, its directory never listed")
    ok(policy("rt", "open", (RECORD, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is None and
       policy("rt", "open", (RECORD, None, os.O_WRONLY | os.O_CREAT | os.O_TRUNC)) is not None and
       policy("rt", "open", (STOP, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is not None and
       policy("rt", "open", (L1_VAR + "/prove-2.json", None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is not None and
       policy("rt", "open", (ACCOUNT, "r", None)) is None and policy("host", "open", (ACCOUNT, "w", None)) is not None
       and policy("host", "open", (STOP, "r", None)) is None and
       policy("rt", "os.remove", (STOP,)) is not None and policy("host", "os.mkdir", (WORK + "/x",)) is not None,
       "rt writes its record alone, by exclusive create; host writes nothing; neither touches the stop record")
    ok(policy("host", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("host", "subprocess.Popen", ("timedatectl", ["timedatectl"])) is None and
       policy("rt", "subprocess.Popen", ("timedatectl", ["timedatectl"])) is None and
       policy("rt", "subprocess.Popen", ("file", ["file"])) is None and
       policy("rt", "subprocess.Popen", ("systemctl", ["systemctl"])) is not None and
       policy("selftest", "subprocess.Popen", ("git", ["git"])) is not None,
       "host runs systemctl and timedatectl; rt timedatectl and file, as L1's prove; selftest nothing")
    # the live host's readings
    osr = 'PRETTY_NAME="Ubuntu 24.04.5 LTS"\nID=ubuntu\nVERSION_ID="24.04"\n'
    good = live_gate("vs-2348.example", osr, (3, 12, 3), [], [("ssh-rsa", "SHA256:x"), LIVE_HOST_KEY])
    ok(all(good.values()) and len(good) == 5, "LH1 to LH5 on the live host's facts")
    ok(not live_gate("vultr", osr, (3, 12, 3), [], [LIVE_HOST_KEY])["LH1 the name's first label"] and
       not live_gate("vs-2348", osr.replace("24.04", "22.04"), (3, 12, 3), [], [LIVE_HOST_KEY])["LH2 Ubuntu 24.04"]
       and not live_gate("vs-2348", osr, (3, 13, 0), [], [LIVE_HOST_KEY])["LH3 Python 3.12"] and
       not live_gate("vs-2348", osr, (3, 12, 3), [CAPTURE_MARK], [LIVE_HOST_KEY])[
           "LH4 no capture and no primary checkout"] and
       not live_gate("vs-2348", osr, (3, 12, 3), [], [("ssh-ed25519", "SHA256:y")])["LH5 its pinned host key"],
       "each LH fails on its own fact")
    ok(path_ok("file mode 0600 uid 0 bytes 67", "file mode 0600 uid 0 bytes 67") and
       path_ok("file mode 0600 uid 0 bytes 310", "file mode 0600 uid 0") and
       not path_ok("file mode 0644 uid 0 bytes 310", "file mode 0600 uid 0") and
       not path_ok("file mode 0600 uid 0 bytes 3100", "file mode 0600 uid 0 bytes 310") and
       path_ok("absent", "absent") and not path_ok("dir mode 0700 uid 0 bytes 4096", "absent") and
       path_ok("dir mode 0755 uid 0 bytes 4096", "dir"),
       "a path's state against its expectation: a prefix, word for word, or absent")
    pe = dict(path_expect("before"))
    ok(pe[RECORD] == "absent" and dict(path_expect("after"))[RECORD] == "file mode 0600 uid 0" and
       pe[SELFTEST_ROOT] == "absent" and pe[STOP] == "file mode 0600 uid 0" and len(path_expect("before")) == len(LS)
       and [p for p, _w in path_expect("before")] == list(LS), "LS's expectations: the record absent before, a file "
                                                               "after; the stop record standing; L1's test tree absent")
    ok(unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "inactive", "MainPID": "0"}) and
       unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "failed", "MainPID": "0"}) and
       not unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "active", "MainPID": "88"}) and
       not unit_ok({"LoadState": "loaded", "UnitFileState": "disabled", "ActiveState": "inactive", "MainPID": "0"}),
       "L1's unit: installed, enabled and not running")
    import base64
    blob = b"\x00\x00\x00\x0bssh-ed25519" + b"\x01" * 36
    ok(key_fingerprints("ssh-ed25519 " + base64.b64encode(blob).decode() + " c") == [
        ("ssh-ed25519", "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("="))] and
       key_fingerprints("# a comment\n") == [], "a key's fingerprint")
    # the selection's readings
    t0 = 1796688000                                   # 2026-12-08 00:00:00 UTC
    ok(listing_path(t0) == "/markets/keyset?limit=100&closed=false&version=v2&end_date_min=2026-12-10T00%3A00%3A00Z"
                           "&order=volumeNum&ascending=false", "the listing's request")
    ok(thousandths("0.01") == 10 and thousandths(0.001) == 1 and thousandths("0.455") == 455 and
       thousandths("1") is None and thousandths("0") is None and thousandths("0.0005") is None and
       thousandths(True) is None and hundredths("5") == 500 and hundredths(20) == 2000 and
       hundredths("0.001") is None and hundredths("0") is None and epoch("2026-12-10T15:00:00Z") == t0 + 2 * 86400 +
       15 * 3600 and epoch("2026-12-10") is None, "prices, sizes and instants as the venue writes them")
    V2A = str((7 << 200) | 3)
    V2B = str(5 << 200)
    CTFA = str(int("a1" * 32, 16))

    def kind_of(member):                              # a stand-in for L1's, until L1 is loaded below
        return "v" if all(int(x) & (((1 << 64) - 1) << 40) == 0 for x in member["token_ids"]) else "c"

    def doc(**kw):
        d = {"version": "v2", "active": True, "closed": False, "acceptingOrders": True, "enableOrderBook": True,
             "tradingEligible": True, "negRisk": False, "positionIds": [V2A, V2B],
             "clobTokenIds": json.dumps([V2A, V2B]), "orderPriceMinTickSize": 0.01, "orderMinSize": 5,
             "endDate": "2026-12-31T12:00:00Z", "conditionId": "0x" + "ab" * 32, "slug": "will-x", "id": "7"}
        d.update(kw)
        return d

    k1, w1, f1 = doc_kind(doc(), t0, kind_of)
    ok(k1 == "v" and w1 == "ok" and f1["tick"] == 10 and f1["size"] == 500 and f1["toks"] == [V2A, V2B] and
       f1["neg_risk"] is False and doc_kind(doc(negRisk=True), t0, kind_of)[0] == "v-nr",
       "a V2 market: v; negative-risk: v-nr")
    fails = (("version", doc(version="v1")), ("state", doc(closed=True)), ("state", doc(acceptingOrders=False)),
             ("state", doc(tradingEligible=None)), ("a game's market", doc(secondsDelay=1)),
             ("a game's market", doc(gameStartTime="2026-12-08 03:05:00+00")), ("negRisk", doc(negRisk=None)),
             ("positionIds", doc(positionIds=[V2A])), ("not V2 position IDs", doc(positionIds=[CTFA, V2B],
                                                                                 clobTokenIds=json.dumps([CTFA, V2B]))),
             ("clobTokenIds", doc(clobTokenIds=json.dumps([V2B, V2A]))), ("tick", doc(orderPriceMinTickSize=0.1)),
             ("minimum size", doc(orderMinSize=50)), ("minimum size", doc(orderMinSize=0.5)),
             ("end", doc(endDate="2026-12-09T23:59:59Z")), ("conditionId", doc(conditionId="0x12")),
             ("slug", doc(slug="")), ("shape", "x"))
    ok([w for w, d in fails if doc_kind(d, t0, kind_of)[1] != w] == [], "each document test fails on its own field")
    ok(doc_kind(doc(endDate="2026-12-10T00:00:00Z"), t0, kind_of)[0] == "v", "an end exactly two days on qualifies")
    bk = {"bids": [{"price": "0.02", "size": "100"}, {"price": "0.43", "size": "12.5"}],
          "asks": [{"price": "0.99", "size": "3"}, {"price": "0.47", "size": "10"}], "tick_size": "0.01",
          "min_order_size": "5", "neg_risk": False, "version": "v2"}
    b1 = book_facts(bk)
    ok(b1 == {"bid": 430, "ask": 470, "tick": 10, "size": 500, "neg_risk": False, "version": "v2"} and
       book_verdict(b1, f1) == (True, "ok"), "a book: its best bid the most and its best ask the least; it qualifies")
    bv = (("book version", dict(bk, version="v1")), ("book negative risk", dict(bk, neg_risk=True)),
          ("book tick", dict(bk, tick_size="0.1")), ("book minimum size", dict(bk, min_order_size="50")),
          ("no bid of 0.05", dict(bk, bids=[{"price": "0.04", "size": "1"}])), ("no bid of 0.05", dict(bk, bids=[])),
          ("an ask at the tick", dict(bk, asks=[{"price": "0.01", "size": "1"}])), ("book unreadable", None),
          ("book unreadable", dict(bk, bids=[{"price": "x", "size": "1"}])))
    ok([w for w, b in bv if book_verdict(book_facts(b) if b is not None else None, f1)[1] != w] == [],
       "each book test fails on its own field")
    ok(book_verdict(book_facts(dict(bk, asks=[])), f1) == (True, "ok") and
       book_verdict(book_facts(dict(bk, tick_size="0.001", asks=[{"price": "0.002", "size": "1"}])), f1) ==
       (True, "ok"),
       "no ask crosses nothing; at a tick of 0.001 an ask at 0.002 crosses nothing")
    mm = market_of(dict(f1, oi=1, i=3), "v")
    ok(mm.toks == [V2B, V2A] and mm.min_order == 500 and mm.book.tick == 10 and mm.cid == "0x" + "ab" * 32 and
       mm.kind == "v" and mm.slug == "will-x", "the market as round_trip reads it: the chosen token first")
    sh = shown(dict(f1, oi=1, i=3))
    ok(sh["cid"] == "0xabababab..." and all(len(t) == 15 for t in sh["toks"]) and
       not ADDRESS_LIKE.search(json.dumps(sh)),
       "a chosen market as the record keeps it: no full condition id")
    fr = {"session": True, "closed_only": False, "allowance": {"c": 1 << 256, "n": 1 << 256, "v": (1 << 256) - 1},
          "cash": 26940000, "open": 0}
    acct = {"valid_until": t0 + 162 * 86400}
    ok(all(ready61(fr, acct, t0, 1 << 255).values()) and len(ready61(fr, acct, t0, 1 << 255)) == 6,
       "G-READY: six checks hold")
    ok(not all(ready61(dict(fr, allowance={"v": 10 ** 6}), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, cash=CASH_MIN - 1), acct, t0, 1 << 255).values()) and
       all(ready61(dict(fr, cash=CASH_MIN), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, open=1), acct, t0, 1 << 255).values()) and
       not all(ready61(fr, {"valid_until": t0 + 6 * 86400}, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, closed_only=True), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, session=False), acct, t0, 1 << 255).values()), "G-READY: each check fails on its own")
    # the capture host's copies into the store - every file write of the self-test, before L1 is loaded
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
    # host under its own audit policy, on a live host's tree of its own, its processes stood in by scripts on PATH
    # alone (map section 7 items 219 and 240): every fact holding before and after, then four facts the host does not
    # yield - each failing its condition, none ending the read
    ok(sha256_bytes(L1_UNIT_TEXT.encode()) == L1_UNIT_SHA and sha256_bytes(SSHD_TEXT.encode()) == SSHD_SHA,
       "the unit file's and the drop-in's texts: their frozen bytes")
    lv, bindir = TMP + "/live", TMP + "/bin"

    def put(path, data, mode):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "xb") as fh:
            fh.write(data)
        os.chmod(path, mode)

    def key_line(seed, name):
        import base64
        line = "ssh-ed25519 %s %s\n" % (base64.b64encode(b"\x00\x00\x00\x0bssh-ed25519\x00\x00\x00\x20" +
                                                         bytes([seed]) * 32).decode(), name)
        return line, key_fingerprints(line)[0]

    host_line, host_fp = key_line(5, "root@" + LIVE_HOSTNAME)
    exec_line, exec_fp = key_line(7, "executor")
    other_line, other_fp = key_line(9, "other")
    for d, m in ((L1_ETC, 0o700), (L1_VAR, 0o700), (L1_SVC, 0o700), (L1_ENV, 0o755), (WORK, 0o755),
                 (CLIENT_SITE + "/" + CLIENT_DIST, 0o755)):
        os.makedirs(lv + d, exist_ok=True)
        os.chmod(lv + d, m)
    put(lv + SESSION_KEY, b"0x" + b"1" * 64 + b"\n", 0o600)
    for name in ("relayer-key", "telegram-token", "chat-id"):
        put(lv + L1_ETC + "/" + name, b"x\n", 0o600)
    put(lv + ACCOUNT, b"{}\n", 0o600)
    put(lv + STOP, b"{}\n", 0o600)
    with open(l1_path(), "rb") as fh:
        put(lv + L1_SVC + "/l1-bot.py", fh.read(), 0o600)
    put(lv + L1_UNIT_FILE, L1_UNIT_TEXT.encode(), 0o644)
    put(lv + SSHD_DROPIN, SSHD_TEXT.encode(), 0o644)
    put(lv + "/etc/ssh/ssh_host_ed25519_key.pub", host_line.encode(), 0o644)
    put(lv + "/etc/os-release", b'NAME="Ubuntu"\nVERSION_ID="24.04"\nID=ubuntu\n', 0o644)
    put(lv + AUTHORIZED_KEYS, (exec_line + other_line).encode(), 0o600)
    put(lv + "/proc/meminfo", b"MemTotal: 1898892 kB\nMemAvailable: 1421640 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n",
        0o644)
    put(bindir + "/systemctl", b"#!/bin/sh\nprintf 'LoadState=loaded\\nUnitFileState=enabled\\nActiveState=failed\\n"
                               b"SubState=failed\\nResult=exit-code\\nExecMainStatus=3\\nNRestarts=0\\nMainPID=0\\n'\n",
        0o755)
    put(bindir + "/timedatectl", b"#!/bin/sh\nprintf 'NTP=yes\\nNTPSynchronized=yes\\n'\n", 0o755)
    hv = types.SimpleNamespace(root=lv, hostname=LIVE_HOSTNAME, version=(3, 12), host_key=host_fp, executor=exec_fp,
                               mem_floor=1, disk_floor=1)

    def host_run(label):
        """mode_host under host's own policy, PATH its stand-ins alone, its lines kept out of the self-test's log."""
        path0, so0 = os.environ.get("PATH"), sys.stdout
        os.environ["PATH"], sys.stdout, MODE[0] = bindir, io.StringIO(), "host"
        try:
            rc = mode_host(label, hv)
            return rc, sys.stdout.getvalue()
        finally:
            MODE[0], sys.stdout = "selftest", so0
            if path0 is None:
                del os.environ["PATH"]
            else:
                os.environ["PATH"] = path0

    def host_failed(text, label):
        return sorted(ln.split("] HOST %s " % label, 1)[1][:-len(": FAIL")] for ln in text.split("\n")
                      if "] HOST %s " % label in ln and ln.endswith(": FAIL"))

    rc_b, txt_b = host_run("before")
    ok(rc_b == 0 and "HOST before PASS: 24 of 24" in txt_b and "LH5 its pinned host key: PASS" in txt_b and
       "the Executor's among them: True; any other, reported and not gated: [('ssh-ed25519', '%s')]" % other_fp[1]
       in txt_b and "CLOCK exit 0: NTP=yes; NTPSynchronized=yes" in txt_b,
       "host before, under its own policy on a tree of its own: 24 of 24, another key reported and not gated")
    put(lv + RECORD, b"{}\n", 0o600)
    rc_a, txt_a = host_run("after")
    ok(rc_a == 0 and "HOST after PASS: 24 of 24" in txt_a, "host after: the record a file 0600, 24 of 24")
    os.chmod(lv + STOP, 0o644)
    os.remove(lv + SSHD_DROPIN)
    shutil.rmtree(lv + CLIENT_SITE)
    os.remove(bindir + "/timedatectl")
    os.remove(lv + AUTHORIZED_KEYS)
    put(lv + AUTHORIZED_KEYS, other_line.encode(), 0o600)
    rc_g, txt_g = host_run("after")
    ok(rc_g == 4 and "HOST after FAIL: 19 of 24" in txt_g and host_failed(txt_g, "after") ==
       sorted(["PATH " + STOP, "the sshd drop-in TZ-49's", "the client polymarket-client 0.20.0 alone",
               "the clock NTP-synchronized", "the Executor's key among root's authorized keys"]) and
       "CLIENT unreadable" in txt_g and "CLOCK exit None: unreadable: FileNotFoundError" in txt_g,
       "facts the host does not yield - a mode, a file, a directory, a command, a key - each failing its condition, "
       "none ending the read")
    shutil.rmtree(TMP)
    # L1's own code, loaded from beside this file by its SHA-256: no file is written from here on
    l1 = load_l1()
    l1.MODE[0] = "selftest"
    ok(l1.SELF_SHA == L1_SHA and l1.MEM_FLOOR == LIVE_MEM_FLOOR and l1.DISK_FLOOR == LIVE_DISK_FLOOR and
       set(NET_HOSTS) == {l1.GEO_HOST, l1.CLOB_HOST, l1.GAMMA_HOST, l1.RELAYER_HOST, l1.RPC_HOST} and
       l1.SDK_VERSION == "0.20.0" and l1.L1_ETC == L1_ETC and l1.L1_VAR == L1_VAR and l1.SVC == L1_SVC and
       l1.P.key == SESSION_KEY and l1.P.account == ACCOUNT and l1.P.stop == STOP and l1.UNIT == L1_UNIT and
       l1.LIVE_HOSTNAME == LIVE_HOSTNAME and l1.LIVE_HOST_KEY == LIVE_HOST_KEY and l1.C.seen_reads == 10,
       "L1's file at the frozen row's bytes: its floors, hosts, client, paths, unit and host identity this file's")
    ok(l1.kind_of({"token_ids": [V2A, V2B], "neg_risk": True}) == "v" and
       l1.kind_of({"token_ids": [CTFA, CTFA], "neg_risk": True}) == "n" and
       [w for w, d in fails if doc_kind(d, t0, l1.kind_of)[1] != w] == [] and
       doc_kind(doc(), t0, l1.kind_of)[0] == "v", "L1's kind_of: V2 position IDs by their reserved bits; "
                                                    "the document tests by it")
    ok(l1.price_text(10, 10) == "0.01" and l1.price_text(1, 1) == "0.001" and l1.size_text(500) == "5.00" and
       l1.reserve_of("BUY", 10, SIZE_MAX) == CASH_MIN, "L1's order texts at this run's prices and sizes; the largest "
                                                       "reserve CASH_MIN")
    bad = "0x" + "cd" * 20
    ok(l1.said("refused for " + bad + " key 019a2b3c-4d5e-6f70-8192-a3b4c5d6e7f8") == "refused for 0x… key <uuid>",
       "L1's said masks an address and a UUID")
    l1.C.seen_gap_s = 0.0                 # the stand-in lists an order at once and its cancel at once

    def listing_of(*docs_):
        return {"markets": list(docs_), "next_cursor": None}

    V3A, V3B = str((9 << 200) | 1), str(11 << 200)
    V4A, V4B = str((13 << 200) | 7), str(17 << 200)
    d_v = doc(slug="a-v2", positionIds=[V2A, V2B], clobTokenIds=json.dumps([V2A, V2B]))
    d_thin = doc(slug="b-thin", positionIds=[V4A, V4B], clobTokenIds=json.dumps([V4A, V4B]))
    d_nr = doc(slug="c-nr", negRisk=True, positionIds=[V3A, V3B], clobTokenIds=json.dumps([V3A, V3B]),
               orderPriceMinTickSize=0.001, conditionId="0x" + "cd" * 32)
    d_ctf = doc(slug="d-v1", version="v1")
    books = {V2A: dict(bk, bids=[{"price": "0.03", "size": "9"}]), V2B: bk,
             V3A: dict(bk, tick_size="0.001", neg_risk=True), V4A: dict(bk, bids=[]), V4B: dict(bk, bids=[])}
    geo_ok = {"blocked": False, "country": "BG", "ip": "192.0.2.1", "region": "22"}

    def run_flow(listing, venue_kw=None, geo=geo_ok, allowance_v=(1 << 256) - 1, cash=26940000, bks=None):
        chain = FakeChain(cash, {l1.EXCHANGES["c"]: (1 << 256) - 1, l1.EXCHANGES["n"]: (1 << 256) - 1,
                                 l1.EXCHANGES["v"]: allowance_v})
        venue = FakeVenue(chain=chain, **(venue_kw or {}))
        net = FakeNet(geo, listing, books if bks is None else bks)
        clock = [t0]

        def tick():
            clock[0] += 1
            return clock[0]

        async def vopen():
            return venue
        rec = asyncio.run(rt_flow(l1, {"valid_until": t0 + 162 * 86400, "wallet": "0x" + "ee" * 20},
                                  lambda: net, vopen, lambda _n: chain, clock=tick))
        return rec, venue, net

    rec, venue, net = run_flow(listing_of(d_ctf, d_v, d_thin, d_nr))
    ok(rec["pass"] and rec["gates"] == {"G-GEO": True, "G-READY": True, "G-SELECT": True, "G-RT-V": True,
                                        "G-RT-VNR": True, "G-V2BAL": True, "G-CLEAN": True}
       and rec["orders"] == 2 and venue.canceled_all == 1 and venue.closed and net.closed,
       "both kinds: two round trips through L1's round_trip, every gate PASS, cancel_all on the way out")
    ok(venue.placed == [(V2B, "BUY", 10, 500, 10), (V3A, "BUY", 1, 500, 1)] and
       rec["select"]["chosen"]["v"]["oi"] == 1 and rec["select"]["chosen"]["v-nr"]["oi"] == 0 and
       rec["select"]["books"] == {"v": 2, "v-nr": 1} and [r["why"] for r in rec["select"]["considered"]] ==
       ["version", "ok", "its kind chosen already", "ok"] and len(net.calls) == 5,
       "the selection: a v1 document passed over; the V2 market's first token without a bid of 0.05, its second "
       "chosen; a second V2 market passed over unread; the negative-risk market's first token; the walk ends once "
       "both kinds are chosen; each order a buy at the tick")
    ok(all(r["checks"] == {"placed live": True, "seen in the wallet's open orders": True, "cancelled by its id": True,
                           "seen gone from them": True, "no fill in its trades": True,
                           "the wallet's pUSD on chain unchanged": True} for r in rec["rt"].values()) and
       rec["v2_balance"] == {"v": {"before": 0, "after": 0}, "v-nr": {"before": 0, "after": 0}},
       "L1's six checks per kind, and the V2 balance read before and after")
    text = json.dumps(rec, sort_keys=True, default=str)
    lines = rt_lines(rec, l1.units)
    ok(not ADDRESS_LIKE.search(text) and not ADDRESS_LIKE.search("\n".join(lines)) and
       lines[-1].startswith("G-RT61 PASS; orders placed 2"), "the record and its lines: no address, no full id")
    rec, venue, net = run_flow(listing_of(d_v, d_thin))
    ok(rec["pass"] and rec["gates"]["G-RT-VNR"] is None and rec["orders"] == 1 and
       any(x.startswith("RT G-RT-VNR: not read") for x in rt_lines(rec, l1.units)),
       "no negative-risk market qualified: G-RT-VNR not read, the run PASS on the V2 kind")
    rec, venue, net = run_flow(listing_of(d_v, d_nr), {"refuse": True})
    ok(not rec["pass"] and not rec["gates"]["G-RT-V"] and "v-nr" not in rec["rt"] and rec.get("stopped") and
       venue.placed == [(V2B, "BUY", 10, 500, 10)] and rec["orders"] == 0 and
       rec["rt"]["v"]["placements"][0]["words"] == "invalid_order: invalid order version",
       "the venue refuses the V2 order: its words kept, no other order sent, FAIL")
    rec, venue, net = run_flow(listing_of(d_v), {"fill": True})
    ok(not rec["pass"] and not rec["gates"]["G-RT-V"] and not rec["gates"]["G-V2BAL"] and
       rec["v2_balance"]["v"] == {"before": 0, "after": 500}, "a fill: G-RT and G-V2BAL FAIL")
    rec, venue, net = run_flow(listing_of(d_v), geo=dict(geo_ok, blocked=True))
    ok(not rec["pass"] and rec["gates"]["G-GEO"] is False and venue.placed == [] and venue.canceled_all == 0 and
       [k for k, _p in net.calls] == ["geo"], "a geoblock read of blocked: no venue opened, nothing sent")
    rec, venue, net = run_flow(listing_of(d_v), allowance_v=10 ** 6)
    ok(not rec["pass"] and rec["gates"]["G-READY"] is False and venue.placed == [] and venue.canceled_all == 1 and
       [k for k, _p in net.calls] == ["geo"], "the V2 exchange's allowance short: no selection, no order")
    rec, venue, net = run_flow(listing_of(d_thin, d_ctf), bks=books)
    ok(not rec["pass"] and rec["gates"]["G-SELECT"] is False and venue.placed == [],
       "no V2 market's book qualifies: G-SELECT FAIL, no order")
    many = [doc(slug="m%d" % i, positionIds=[V4A, V4B], clobTokenIds=json.dumps([V4A, V4B])) for i in range(7)]
    rec, venue, net = run_flow(listing_of(*many))
    ok(rec["select"]["books"]["v"] == BOOKS_MAX and sum(1 for _k, p in net.calls if p.startswith("/book")) == BOOKS_MAX
       and rec["select"]["considered"][-1]["why"] == "its kind's books read: %d" % BOOKS_MAX,
       "at most BOOKS_MAX books read a kind")
    MODE[0], l1.MODE[0] = "rt", "prove"
    try:
        rec, venue, net = run_flow(listing_of(d_ctf, d_v, d_thin, d_nr))
    finally:
        MODE[0], l1.MODE[0] = "selftest", "selftest"
    ok(rec["pass"] and rec["orders"] == 2 and "error" not in rec and venue.canceled_all == 1 and venue.closed,
       "rt's flow under rt's own audit policy and L1's prove's: both kinds, every gate PASS, nothing refused")
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "selftest": (0, mode_selftest),
         "host": (1, mode_host), "rt": (0, mode_rt)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-61 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hook %d; exit %s" % (peak(), len(REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
