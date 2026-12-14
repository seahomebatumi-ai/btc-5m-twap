#!/usr/bin/env python3
"""TZ-73 - the live host in Sofia retired before its term ends on 2026-12-18: L1's session key revoked by the owner's
one signature through TZ-51's B-REVOKE and its revocation read by this file through the key itself, before and after;
L1's records copied to the capture host and checked file by file; every file of L1 removed from the live host, its
credentials overwritten first, each removal read; the Executor's key taken from root's authorized keys; and, the live
host refusing that key, the capture host's access to it removed.

On the capture host, from /root/tz73-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-73, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files - L1's copied records among them - into the forensic store
    room LOG          the room for the copy that LOG's inventory names, and every forensic name it will take
    verify LOG        G-COPY: the copy under /root/tz73-work/l1 equal, file by file, to LOG's inventory
    forget            G-FORGET: the live host refusing the Executor's key read first; then that key, its alias and
                      its pinned host keys removed from root's SSH files, every other alias read unchanged
    selftest          every rule of this file on literals and temporary trees; each mode the hosts run, on a tree of
                      its own, under that mode's own audit policy

On the live host, from /, the file read from standard input (python3 -I -B - MODE):
    host LABEL        under /usr/bin/python3: the live host by its fixed facts; LABEL before - L1's files, unit,
                      client and floors as TZ-61 left them - or after - each of them gone; exit 4 where one fails
    page              under /usr/bin/python3: G-PAGE - the signing page as GitHub Pages serves it, byte for byte
    revlog            under /usr/bin/python3: G-RELAYER - B-REVOKE's log, every run of it, masked
    key LABEL         under /root/l1-env/bin/python: whether the session key acts for the wallet, read through
                      TZ-51's own client() - LABEL before: G-ACTS; after: G-RELAYER and G-REFUSED
    inventory         under /usr/bin/python3: every directory and file of L1's records, its mode, size and SHA-256
    remove            under /usr/bin/python3: G-REMOVE - L1's unit disabled and its file removed, its credentials
                      overwritten with zeros, every tree of L1 removed, each removal read
    unkey             under /usr/bin/python3: G-UNKEY - the Executor's key taken from root's authorized keys
    selftest          as on the capture host

TZ-51's instrument, research/tz51-l1-account.py at its SHA-256 - kept by TZ-51 at /var/lib/l1-bot/ for B-REVOKE, and
staged on the capture host from its branch's commit - is loaded by `key` and by the self-test, and installs its own
audit hook beside this file's: both hold. No mode prints a key, an address, a token or a transaction's hash; the
address of a host is printed nowhere.

Written for CryptoTZ/TZ-73-sofia-retire.md, its capture-host modes TZ-61's instrument's under TZ-73's names. The TZ
is the specification.
"""

import asyncio
import base64
import datetime
import hashlib
import hmac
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
import types

if not __debug__:
    sys.stderr.write("tz73: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz73-sofia-retire.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-13-c"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 92, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-73-"
OWN_TZ = "CryptoTZ/TZ-73-sofia-retire.md"
BRANCH = "tz-73-sofia-retire"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz73-work"
WT = WORK + "/wt"
STAGE = WORK + "/stage"
COPY = WORK + "/l1"                       # L1's records as B-RETIRE's tar extracts them, each under its own path
CAPTURE_TMP = WORK + "/selftest-tmp"
LIVE_TMP = "/tmp/tz73-selftest"           # the self-test's tree on the live host, made and removed by it
EARLIER = ()                              # no earlier TZ's tree stands: TZ-61's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/etc/kalshi-bot",
             "/var/lib/km1-bot", "/root/km1-bot-svc", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc",
             "/root/.ssh/kalshi-host", "/root/.ssh/kalshi-host.pub")
DISK_FLOOR = 4361691000                   # the capture host, while reclaim copies: the recorder's floor, 2,000,000,000
#                                           free, and one day of the consumer's drain, 2,361,691,000 (map section 6)
COPY_SLACK = 10000000                     # the logs and the stage beside the copy and its forensic copy
NAME_MAX = 255                            # bytes of one forensic file's name, ext4's limit
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
HEX_RE = re.compile(r"0x[0-9a-fA-F]{6,}")
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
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
CREDS = (SESSION_KEY, L1_ETC + "/relayer-key", L1_ETC + "/telegram-token", L1_ETC + "/chat-id")
ACCOUNT = L1_VAR + "/account.json"
STOP = L1_VAR + "/stop.json"
RECORD61 = L1_VAR + "/tz61-rt.json"
TZ51_LIVE = L1_VAR + "/tz51-l1-account.py"  # TZ-51's instrument, kept by its section 3.10 for B-REVOKE
TZ51_STAGE = STAGE + "/research/tz51-l1-account.py"
TZ51_SHA = "73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0"   # TZ-51 section 0.1, commit bfbb104
TZ51_WORK = "/root/tz51-work"             # B-REVOKE's own tree: its line makes it, this TZ copies and removes it
REVOKE_LOG = TZ51_WORK + "/logs/90-B-REVOKE.log"
REVOKE_ARG = "tz51-l1-account.py"        # one whole argument of B-REVOKE's python and of its timeout
L1_SHA = "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214"         # map section 0: engine/l1-bot.py
L1_UNIT = "l1-bot.service"
L1_UNIT_FILE = "/etc/systemd/system/" + L1_UNIT
L1_WANTS = "/etc/systemd/system/multi-user.target.wants/" + L1_UNIT
L1_UNIT_SHA = "a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266"    # map section 0: its unit file
SVC_FILES = {"l1-bot.py": L1_SHA, "l1-bot.service": L1_UNIT_SHA,           # TZ-53's report: L1's code as installed,
             "tz33-reward-book-capture.py": "a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670",
             "tz45-l0-rule-w.py": "4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4"}  # each a row's
DROPINS = (("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf",                 # TZ-49's three, research/tz49-live-host.py's
            "94fff8f1f044b31d393eecf24700dabc5b7316c70a37d0f3984cbc5957563624"),         # constants: kept (section 1.6)
           ("/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf",
            "91c7364c9ee1dec70c1651e7c976546d86a46f95b39ea8dd369ef83589439200"),
           ("/etc/sysctl.d/zz-btc-5m-twap-swap.conf",
            "3b31709b0c1c7026c71013150868a982296a36daa7b3635fd9eabe4929331a04"))
L1_SELFTEST = "/tmp/l1-bot-selftest"      # L1's self-tests' tree: removed by TZ-60 (map section 7 item 193)
CLIENT_SITE = L1_ENV + "/lib/python3.12/site-packages"
CLIENT_DIST = "polymarket_client-0.20.0.dist-info"
LIVE_MEM_FLOOR = 274917678                # engine/l1-bot.py's MEM_FLOOR: TZ-52's client floor
LIVE_DISK_FLOOR = 2447483648              # engine/l1-bot.py's DISK_FLOOR and TZ-51's LIVE_FLOOR, bytes on /
TZWORK_RE = re.compile(r"tz[0-9]+[a-z]?-work")
PRIVTMP_RE = re.compile(r"systemd-private-[0-9a-f]{32}-l1-bot\.service-[A-Za-z0-9]+")
PRIVTMP_DIRS = ("/tmp", "/var/tmp")
TREES = (L1_ETC, L1_VAR, L1_SVC, L1_ENV, TZ51_WORK)                         # removed whole by remove
UNIT_PATHS = (L1_WANTS, L1_UNIT_FILE)
INV_ROOTS = (L1_VAR, L1_SVC, TZ51_WORK)   # L1's records, its code as installed and B-REVOKE's tree: copied
LS_BEFORE = ((L1_ETC, "dir mode 0700 uid 0"), (SESSION_KEY, "file mode 0600 uid 0 bytes 67"),
             (CREDS[1], "file mode 0600 uid 0"), (CREDS[2], "file mode 0600 uid 0"),
             (CREDS[3], "file mode 0600 uid 0"), (L1_VAR, "dir mode 0700 uid 0"), (ACCOUNT, "file mode 0600 uid 0"),
             (STOP, "file mode 0600 uid 0"), (RECORD61, "file mode 0600 uid 0"),
             (TZ51_LIVE, "file mode 0600 uid 0"), (L1_ENV, "dir"),
             (L1_SVC, "dir mode 0700 uid 0"), (L1_SVC + "/l1-bot.py", "file mode 0600 uid 0"),
             (L1_SELFTEST, "absent"), (TZ51_WORK, "absent"), (LIVE_TMP, "absent"))
LS_AFTER = tuple((p, "absent") for p in TREES + UNIT_PATHS + (L1_SELFTEST, LIVE_TMP))
LIVE = types.SimpleNamespace(root="", hostname=None, version=None, host_key=LIVE_HOST_KEY, executor=EXECUTOR_KEY,
                             mem_floor=LIVE_MEM_FLOOR, disk_floor=LIVE_DISK_FLOOR, svc=SVC_FILES,
                             unit_sha=L1_UNIT_SHA, tz51_sha=TZ51_SHA, dropins=DROPINS)   # the live host, read as itself

# the venue and the signing page (map section 6; TZ-51 sections 1.3 and 4.11)
UA = "btc-5m-twap-tz73"
CLOB_HOST, RELAYER_HOST = "clob.polymarket.com", "relayer-v2.polymarket.com"
PAGE_HOST, PAGE_PATH = "seahomebatumi-ai.github.io", "/btc-5m-twap/l1-sign.html"
PAGE_URL = "https://" + PAGE_HOST + PAGE_PATH
PAGE_SHA = "f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528"   # map section 0: docs/l1-sign.html
PAGE_MAX = 1 << 20
TZ51_MODE = "ready"                       # TZ-51's own mode whose policy reads the session key through its client
KEY_BEFORE_READS, KEY_AFTER_READS, KEY_GAP_S, REFUSALS = 6, 60, 10.0, 2
UNSETTLED = (408, 425, 429)               # statuses that decide nothing, beside every 5xx
STAMP_RE = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{9}Z)$")
ACCEPT_RE = re.compile(r"OWNER revoke: the relayer accepted the request, status ([A-Z_]+)")
CONFIRM_TEXT = "OWNER revoke: the relayer's transaction confirmed"
GAUTH_RE = re.compile(r"G-AUTH revoke (PASS|FAIL)")
NOSIG_TEXT = "no owner's signature"
EXIT_RE = re.compile(r"^exit=([0-9]+)$")
TZ51_FORMATS = ('"OWNER %s: the relayer accepted the request, status %s" % (op, resp.status)',
                '"OWNER %s: the relayer\'s transaction confirmed" % op',
                '"G-AUTH %s %s: the key %s for the wallet" % (op, "PASS" if good else "FAIL",',
                '"G-AUTH %s FAIL: no owner\'s signature in %d links" % (op, LINKS)',
                'acct["revoked_at"] = int(time.time())')

# the capture host's access to the live host (map section 3, the trees on the host; TZ-47's B-ACCESS)
SSH_DIR = "/root/.ssh"
ACCESS_KEY = SSH_DIR + "/live-host"
ACCESS_PUB = ACCESS_KEY + ".pub"
SSH_CONFIG = SSH_DIR + "/config"
KNOWN_HOSTS = SSH_DIR + "/known_hosts"
ALIAS = "live-host"
ALIAS_BLOCK = (("hostname", None), ("hostkeyalias", ALIAS), ("user", "root"), ("identityfile", ACCESS_KEY),
               ("identitiesonly", "yes"), ("serveraliveinterval", "15"), ("serveralivecountmax", "4"))
DENIED = "Permission denied (publickey"
TMP_SUFFIX = ".tz73"
ROOT = [""]                               # the root every path of the hosts' modes is read under: "" on a host

# ---- the audit hook: TZ-73 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
SELF_TMP = [None]                         # the self-test's own tree, set by selftest alone
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim", "room", "verify", "forget")
LIVE_MODES = ("host", "page", "revlog", "key", "inventory", "remove", "unkey")
NET = {"page": (PAGE_HOST,), "key": (CLOB_HOST, RELAYER_HOST)}
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "forget": ("ssh",),
         "host": ("systemctl", "timedatectl"), "remove": ("systemctl",), "key": ("file",), "selftest": ()}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile", "shutil.copytree")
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


def _exclusive(wmode, flags):
    if isinstance(wmode, str):
        return "x" in wmode
    return isinstance(flags, int) and bool(flags & os.O_EXCL)


def _overwrite(wmode, flags):
    """An open that writes an existing file in place: no create, no truncation, no append."""
    if isinstance(wmode, str):
        return wmode in ("r+b", "rb+")
    return isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR) and not flags & (
        os.O_CREAT | os.O_TRUNC | os.O_APPEND)


def removable(p, root=""):
    """Whether remove may remove `p`: under one of L1's trees, B-REVOKE's tree, an earlier TZ's work tree under /root,
    a private temporary directory of L1's unit, or one of the unit's two files. Pure."""
    if any(_under(p, root + t) for t in TREES) or p in tuple(root + u for u in UNIT_PATHS):
        return True
    rr = root + "/root/"
    if p.startswith(rr) and TZWORK_RE.fullmatch(p[len(rr):].split("/", 1)[0]):
        return True
    for d in PRIVTMP_DIRS:
        dd = root + d + "/"
        if p.startswith(dd) and PRIVTMP_RE.fullmatch(p[len(dd):].split("/", 1)[0]):
            return True
    return False


def _write_ok(mode, p, wmode, flags, root):
    """Where a mode may write: the self-test its own tree; a capture mode its work tree, reclaim the forensic store by
    exclusive create, forget the access key in place and its two new files by exclusive create; remove the four
    credentials in place; unkey the authorized keys' new file by exclusive create. Pure."""
    if mode == "selftest":
        return SELF_TMP[0] is not None and _under(p, SELF_TMP[0])
    if mode == "forget":
        return (p == root + ACCESS_KEY and _overwrite(wmode, flags)) or (
            p in (root + SSH_CONFIG + TMP_SUFFIX, root + KNOWN_HOSTS + TMP_SUFFIX) and _exclusive(wmode, flags))
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and _exclusive(wmode, flags))
    if mode == "remove":
        return p in tuple(root + c for c in CREDS) and _overwrite(wmode, flags)
    if mode == "unkey":
        return p == root + AUTHORIZED_KEYS + TMP_SUFFIX and _exclusive(wmode, flags)
    return False


def _change_ok(mode, event, p, root):
    """Where a mode may remove, rename or make: the self-test its own tree; a capture mode its work tree; forget the
    access key's pair and its two files replaced; remove L1's paths (removable); unkey the authorized keys. Pure."""
    if mode == "selftest":
        return SELF_TMP[0] is not None and _under(p, SELF_TMP[0])
    if mode == "forget":
        return (event == "os.remove" and p in (root + ACCESS_KEY, root + ACCESS_PUB, root + SSH_CONFIG + TMP_SUFFIX,
                                               root + KNOWN_HOSTS + TMP_SUFFIX)) or (
            event == "os.rename" and p in (root + SSH_CONFIG + TMP_SUFFIX, root + SSH_CONFIG,
                                           root + KNOWN_HOSTS + TMP_SUFFIX, root + KNOWN_HOSTS))
    if mode in CAPTURE_MODES:
        return _under(p, WORK)
    if mode == "remove":
        return event in ("os.remove", "os.rmdir", "shutil.rmtree") and removable(p, root)
    if mode == "unkey":
        return (event == "os.remove" and p in (root + AUTHORIZED_KEYS, root + AUTHORIZED_KEYS + TMP_SUFFIX)) or (
            event == "os.rename" and p in (root + AUTHORIZED_KEYS + TMP_SUFFIX, root + AUTHORIZED_KEYS))
    return False


def policy(mode, event, args, root=""):
    """None where TZ-73 section 2 allows the event in this mode; otherwise the reason it is refused. Every path of the
    hosts is taken under `root` - "" on a host, a self-test's tree in its run. Pure."""
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in ("key", "selftest"):
            return None                    # asyncio's self-pipe: it never connects
        if fam == socket.AF_INET and mode in NET:
            return None
        return "a socket of family %r in mode %s" % (fam, mode)
    if event == "socket.getaddrinfo":
        host = args[0] if args else None
        if isinstance(host, bytes):
            host = host.decode("ascii", "replace")
        fam = args[2] if len(args) > 2 else None
        if fam == socket.AF_INET and host in NET.get(mode, ()):
            return None
        return "a lookup of %r in family %r in mode %s" % (host, fam, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if mode in NET and isinstance(addr, tuple) and len(addr) == 2 and isinstance(addr[0], str) \
                and IPV4.fullmatch(addr[0]):
            return None
        return "a connection to %r in mode %s" % (addr, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or another unit's own tree"
        if p and _under(p, root + L1_ETC) and mode != "remove":
            return "a listing of L1's credentials in mode %s" % mode
        if p and _under(p, root + SSH_DIR):
            return "a listing of root's SSH files"
        return None
    if event in CHANGE_EVENTS:
        n = 1 if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                           "shutil.rmtree") else 2
        raw = [os.fsdecode(a) for a in args[:n] if isinstance(a, (str, bytes))]
        for a in raw:
            if not a.startswith("/"):
                return "%s of a relative path, %r: every change names an absolute path, never a name under a " \
                       "directory's descriptor" % (event, a)
        for p in (os.path.normpath(a) for a in raw):
            if p is not None and any(_under(p, r) for r in PROTECTED):
                return "%s of %s: a capture's or another unit's own tree" % (event, p)
            if p is not None and not _change_ok(mode, event, p, root):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        writing = _writing(wmode, flags)
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or another unit's own tree"
        if _under(p, root + L1_ETC):
            if mode == "key" and p == root + SESSION_KEY and not writing:
                return None
            if mode == "remove" and p in tuple(root + c for c in CREDS) and _overwrite(wmode, flags):
                return None
            return "an open of %s in mode %s: the session key read by key alone, the credentials overwritten by " \
                   "remove alone" % (p, mode)
        if p == root + ACCESS_KEY and not (mode == "forget" and _overwrite(wmode, flags)):
            return "an open of the access key in mode %s: forget overwrites it, nothing reads it" % mode
        if _under(p, root + L1_VAR) and mode not in LIVE_MODES and not (
                mode == "selftest" and p == TZ51_LIVE and not writing):
            return "an open of L1's record in mode %s" % mode
        if writing and not _write_ok(mode, p, wmode, flags, root):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    why = policy(MODE[0], event, args, ROOT[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)
_GAI = socket.getaddrinfo


def gai4(host, port, family=0, type=0, proto=0, flags=0):
    """socket.getaddrinfo with AF_INET asked of every lookup that asks for no family, any other family refused: IPv4
    alone (map section 7 item 181)."""
    if family in (0, socket.AF_UNSPEC):
        family = socket.AF_INET
    if family != socket.AF_INET:
        raise GuardError("a lookup of %r in family %r: IPv4 alone" % (host, family))
    COUNTS["lookups"] += 1
    return _GAI(host, port, family, type, proto, flags)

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
    except OSError as exc:
        return "unreadable: %s" % type(exc).__name__
    kind = "link" if os.path.islink(path) else ("dir" if os.path.isdir(path) else (
        "file" if os.path.isfile(path) else "other"))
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
        return sha256_file(path)[0] if os.path.isfile(path) and not os.path.islink(path) else None
    except OSError:
        return None


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def mask_line(text):
    """A line as this run prints a log it did not write: every hexadecimal string of six digits or more after 0x
    masked, every IPv4 address and every UUID's tail. Pure."""
    return IPV4.sub("<ipv4>", HEX_RE.sub("0x...", masked(text)))


def run(argv, timeout=20, stdin=None):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=stdin,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def run_read(argv, timeout=20):
    """`run`, guarded: a command the host does not run is a fact unreadable - (None, '', why) - never the end of the
    read (map section 7 item 240). A refusal by the hook is not caught."""
    try:
        return run(argv, timeout=timeout, stdin=subprocess.DEVNULL)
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


def props_of(text):
    return dict(ln.split("=", 1) for ln in text.strip().split("\n") if "=" in ln)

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


def path_ok(state, want):
    """A path's state against its expectation: equal where the expectation is absent, else beginning with it. Pure."""
    return state == want if want == "absent" else state == want or state.startswith(want + " ")


def unit_installed(props):
    """L1's unit installed, enabled and not running: its stop record keeps it so (map section 3, the units). Pure."""
    return (props.get("LoadState") == "loaded" and props.get("UnitFileState") == "enabled"
            and props.get("ActiveState") in ("inactive", "failed") and props.get("MainPID") == "0")


def unit_gone(props):
    """L1's unit not found by systemd and running nothing. Pure."""
    return props.get("LoadState") == "not-found" and props.get("ActiveState") in ("inactive", "failed") and \
        props.get("MainPID") in ("0", None)


def work_trees(names):
    """The names under /root that are a TZ's work tree. Pure."""
    return [n for n in names or () if TZWORK_RE.fullmatch(n)]


def revlog_reading(text):
    """B-REVOKE's log - each run begun by its `date -u` stamp and ended by its exit line - as TZ-51's revoke flow
    writes it: per run, the relayer's acceptance and its status, its transaction confirmed, TZ-51's own G-AUTH line,
    no owner's signature, an exception, the exit. G-RELAYER: the relayer accepted a revocation in some run, its status
    not FAILED. Pure."""
    runs = []
    for ln in text.split("\n"):
        st = STAMP_RE.search(ln)
        if st and len(ln.strip()) <= len(st.group(1)) + 16:   # a stamp line, an OSC marker before it at most
            runs.append({"start": st.group(1), "accepted": [], "confirmed": False, "gauth": None, "nosig": False,
                         "error": None, "exit": None})
            continue
        if not runs:
            continue
        r = runs[-1]
        m = ACCEPT_RE.search(ln)
        if m:
            r["accepted"].append(m.group(1))
        r["confirmed"] = r["confirmed"] or CONFIRM_TEXT in ln
        g = GAUTH_RE.search(ln)
        if g:
            r["gauth"] = g.group(1)
        r["nosig"] = r["nosig"] or NOSIG_TEXT in ln
        if re.match(r"^[A-Za-z_.]*(Error|Exception|Timeout)[A-Za-z_.]*: ", ln) or ln.startswith("AssertionError"):
            r["error"] = mask_line(ln.split(":", 1)[0])
        e = EXIT_RE.match(ln.strip())
        if e:
            r["exit"] = int(e.group(1))
    accepted = [i + 1 for i, r in enumerate(runs) if any(s != "FAILED" for s in r["accepted"])]
    return runs, accepted, bool(accepted)


def revoke_again(runs, most=3):
    """Whether B-REVOKE is handed to the Boss again: no run had the relayer accept a revocation, the last run ended,
    and not on a BLOCK of TZ-51's own - an AssertionError, which a second run repeats - and fewer than `most` runs
    were made. A run without the owner's signature, cut by its hour's bound or by the Boss's terminal, or refused by
    the relayer, is handed again. Pure."""
    return bool(runs) and not any(any(s != "FAILED" for s in r["accepted"]) for r in runs) and \
        runs[-1]["exit"] is not None and runs[-1]["error"] != "AssertionError" and len(runs) < most


def acts_verdict(result):
    """One read's verdict: 'acts', 'refused' - a status of 4xx the venue answers that decides - or 'unsettled'. Pure."""
    kind, val = result
    if kind == "acts":
        return "acts"
    if kind == "refused" and isinstance(val, int) and 400 <= val < 500 and val not in UNSETTLED:
        return "refused"
    return "unsettled"


def key_reading(label, results):
    """G-ACTS (before): the first read that decides reads acts. G-REFUSED (after): REFUSALS reads in a row read
    refused. Returns (pass, the read that decided it or None). Pure."""
    run_ = 0
    for i, r in enumerate(results, 1):
        v = acts_verdict(r)
        if label == "before":
            if v != "unsettled":
                return v == "acts", i
            continue
        run_ = run_ + 1 if v == "refused" else 0
        if run_ >= REFUSALS:
            return True, i
    return False, None


def key_done(label, results):
    """Whether the reads may stop: before, at the first that decides; after, at REFUSALS refusals in a row. Pure."""
    passed, at = key_reading(label, results)
    return at is not None if label == "before" else passed


def inventory_line(kind, path, mode=None, sha=None, size=None):
    """One entry as inventory prints it and verify parses it. Pure."""
    if kind == "DIR":
        return "INV DIR %04o %s" % (mode, path)
    if kind == "FILE":
        return "INV FILE %s %d %04o %s" % (sha, size, mode, path)
    return "INV OTHER %s %s" % (mode, path)


INV_RE = re.compile(r"INV (DIR) ([0-7]{4}) (/\S.*)$|INV (FILE) ([0-9a-f]{64}) ([0-9]+) ([0-7]{4}) (/\S.*)$|"
                    r"INV (OTHER) (\S+) (/\S.*)$")
INV_TOTAL_RE = re.compile(r"INVENTORY roots ([0-9]+): files ([0-9]+), bytes ([0-9]+), directories ([0-9]+), "
                          r"other ([0-9]+)$")


def parse_inventory(text):
    """inventory's printed lines: {path: (kind, mode, sha, size)} and its total line's figures, or None. Pure."""
    entries, total = {}, None
    for ln in text.split("\n"):
        m = INV_RE.search(ln)
        if m:
            if m.group(1):
                entries[m.group(3)] = ("DIR", int(m.group(2), 8), None, None)
            elif m.group(4):
                entries[m.group(8)] = ("FILE", int(m.group(7), 8), m.group(5), int(m.group(6)))
            else:
                entries[m.group(11)] = ("OTHER", m.group(10), None, None)
            continue
        t = INV_TOTAL_RE.search(ln)
        if t:
            total = tuple(int(x) for x in t.groups())
    return entries, total


def forensic_name(path):
    """The name reclaim gives the copy of a live file: the work tree's name, then l1, then the file's path. Pure."""
    return os.path.basename(WORK) + "--" + ("l1" + path).replace("/", "--")


def room_reading(avail, nbytes, floor=DISK_FLOOR, slack=COPY_SLACK):
    """Whether the copy and its forensic copy fit over the floor. Pure."""
    return avail - 2 * nbytes - slack >= floor


def verify_reading(want, got):
    """want: inventory's entries; got: the copy's, read the same way under COPY. (pass, missing, extra, differ).
    Pure."""
    missing = sorted(p for p in want if p not in got)
    extra = sorted(p for p in got if p not in want)
    differ = sorted(p for p in want if p in got and got[p] != want[p])
    others = sorted(p for p, e in want.items() if e[0] == "OTHER")
    return not (missing or extra or differ or others), missing, extra, differ + others


def without_key(text, executor):
    """root's authorized keys without the Executor's key: (new text, removed, the other keys); the new text '' where
    no key is left, comments and blank lines not counting. Pure."""
    kept, removed = [], 0
    for ln in text.split("\n"):
        fp = key_fingerprints(ln)
        if fp and fp[0] == executor:
            removed += 1
            continue
        kept.append(ln)
    others = key_fingerprints("\n".join(kept))
    body = "\n".join(kept).strip("\n")
    return (body + "\n" if others else ""), removed, others


def config_blocks(text):
    """An ssh_config's lines grouped: (start, end, the Host line's patterns or None) for each Host or Match section,
    and the lines before the first. Pure."""
    lines = text.split("\n")
    heads = [i for i, ln in enumerate(lines) if re.match(r"^\s*(Host|Match)\s", ln, re.I)]
    blocks = []
    for j, s in enumerate(heads):
        e = heads[j + 1] if j + 1 < len(heads) else len(lines)
        m = re.match(r"^\s*Host\s+(.*)$", lines[s], re.I)
        blocks.append((s, e, m.group(1).split() if m else None))
    return lines, blocks


def config_without_alias(text):
    """root's ssh_config without TZ-47's block of the alias: (new text, why) - new text None where the block is not
    exactly TZ-47's, or the alias is not alone on its Host line, or it is named twice. The blank line TZ-47's printf
    wrote before the block goes with it. Pure."""
    lines, blocks = config_blocks(text)
    mine = [b for b in blocks if b[2] is not None and ALIAS in b[2]]
    if not mine:
        return None, "no Host block of %s" % ALIAS
    if len(mine) > 1:
        return None, "%d Host blocks name %s" % (len(mine), ALIAS)
    s, e, pats = mine[0]
    if pats != [ALIAS] or lines[s] != "Host " + ALIAS:
        return None, "the Host line is not TZ-47's"
    body = lines[s + 1:e]
    while body and body[-1].strip() == "":
        body = body[:-1]
    if len(body) != len(ALIAS_BLOCK):
        return None, "the block holds %d lines, TZ-47's %d" % (len(body), len(ALIAS_BLOCK))
    for ln, (k, v) in zip(body, ALIAS_BLOCK):
        f = ln.split()
        if not ln.startswith("  ") or len(f) != 2 or f[0].lower() != k or (v is not None and f[1] != v):
            return None, "a line of the block is not TZ-47's: %s" % k
    start = s - 1 if s > 0 and lines[s - 1].strip() == "" else s
    end = s + 1 + len(body)
    new = lines[:start] + lines[end:]
    return "\n".join(new), "ok"


def config_aliases(text):
    """The literal names of every Host line but the alias's: the names whose resolution must not move. Pure."""
    _lines, blocks = config_blocks(text)
    names = set()
    for _s, _e, pats in blocks:
        for p in pats or ():
            if p != ALIAS and not set(p) & set("*?!"):
                names.add(p)
    return sorted(names)


def host_matches(field, name):
    """Whether a known_hosts host field names `name` - a hashed pattern by its HMAC-SHA1, a plain one by equality -
    and whether it names anything else beside it. (match, other). Pure."""
    match, other = False, False
    for pat in field.split(","):
        if pat.startswith("|1|"):
            parts = pat.split("|")
            try:
                salt, want = base64.b64decode(parts[2]), base64.b64decode(parts[3])
            except (IndexError, ValueError):
                other = True
                continue
            if hmac.new(salt, name.encode(), hashlib.sha1).digest() == want:
                match = True
            else:
                other = True
        elif pat == name:
            match = True
        else:
            other = True
    return match, other


def known_hosts_without(text, name):
    """known_hosts without the lines that pin `name`: (new text, the removed lines' key fingerprints, why) - new text
    None where a line names it beside another host. Pure."""
    kept, removed = [], []
    for ln in text.split("\n"):
        f = ln.split()
        if not f or f[0].startswith("#"):
            kept.append(ln)
            continue
        i = 1 if f[0].startswith("@") else 0
        if len(f) <= i:
            kept.append(ln)
            continue
        match, other = host_matches(f[i], name)
        if match and other:
            return None, [], "a line names %s beside another host" % name
        if match:
            removed += key_fingerprints(" ".join(f[i + 1:]))
            continue
        kept.append(ln)
    return "\n".join(kept), removed, "ok"


def forget_reading(shut, before, after, key_gone, pub_gone, removed_fps, g_live, pinned=LIVE_HOST_KEY):
    """G-FORGET's conditions. Pure."""
    return {"the live host refused the Executor's key": shut,
            "the access key removed": key_gone, "its public half removed": pub_gone,
            "the alias resolves to no host": g_live.get("hostname") == ALIAS and ACCESS_KEY not in g_live.get(
                "identityfile", []),
            "every other alias resolves unchanged": before == after,
            "the pinned host key among the known_hosts lines removed": pinned in removed_fps}


def literal_reading(sha_by, tz49_text):
    """This file's hashes of L1's code, its unit file, the signing page and TZ-49's drop-ins against map section 0's
    frozen rows and research/tz49-live-host.py's constants, which they quote. Pure."""
    rows = {"l1-bot.py": "engine/l1-bot.py", "l1-bot.service": "deploy/systemd/l1-bot.service",
            "tz33-reward-book-capture.py": "research/tz33-reward-book-capture.py",
            "tz45-l0-rule-w.py": "research/tz45-l0-rule-w.py"}
    lit = {"L1's code %s" % n: SVC_FILES[n] == sha_by.get(path) for n, path in sorted(rows.items())}
    lit["the unit file"] = L1_UNIT_SHA == sha_by.get("deploy/systemd/l1-bot.service")
    lit["the signing page"] = PAGE_SHA == sha_by.get("docs/l1-sign.html")
    for (path, sha), name in zip(DROPINS, ("SSHD_SHA256", "JOURNALD_SHA256", "SYSCTL_SHA256")):
        m = re.search(r'^%s = "([0-9a-f]{64})"$' % name, tz49_text, re.M)
        lit["TZ-49's %s" % path] = m is not None and m.group(1) == sha
    return lit


def page_reading(status, body):
    """G-PAGE: GitHub Pages serves the signing page at map section 0's bytes. Pure."""
    return status == 200 and isinstance(body, bytes) and sha256_bytes(body) == PAGE_SHA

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
    with open(os.path.join(PRIMARY, "research/tz49-live-host.py"), encoding="utf-8") as fh:
        lit = literal_reading({r[0]: r[4] for r in rows if r[3] == "frozen"}, fh.read())
    for k, v in lit.items():
        out("LITERAL %s: %s" % (k, "equal" if v else "DIFFERS"))
    assert all(lit.values()), "BLOCKED: a literal of this file differs from the committed artifact it quotes"
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, 4 re-derived; rows %d: frozen %d of %d equal, tracked %d, "
        "reported %d; literals %d of %d equal" % (MAP_REVISION, len(rows), states["frozen"], MAP_ROWS["frozen"],
                                                 states["tracked"], states["reported"], sum(lit.values()), len(lit)))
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
    create and its SHA-256 checked - L1's copied records among them; an earlier session's directory checked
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
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), DISK_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0


def mode_room(log, base=WORK, floor=DISK_FLOOR):
    """The room for the copy LOG's inventory names: avail less twice its bytes and COPY_SLACK at DISK_FLOOR at least,
    and every forensic name NAME_MAX bytes at most. Exit 1 where either fails - a BLOCK before any copy."""
    entries, total = parse_inventory(read_text(log, "") or "")
    assert total is not None, "BLOCKED: %s holds no inventory's total" % log
    nfiles, nbytes = total[1], total[2]
    files = [p for p, e in entries.items() if e[0] == "FILE"]
    assert len(files) == nfiles and sum(entries[p][3] for p in files) == nbytes, "BLOCKED: the inventory's lines " \
                                                                                 "and its total differ"
    longest = max((len(forensic_name(p).encode()) for p in files), default=0)
    avail = fs_bytes(base)[1]
    ok = room_reading(avail, nbytes, floor)
    out("ROOM the copy %d files, %d bytes; available %d; less twice the copy and %d, over the floor %d: %d; the "
        "longest forensic name %d bytes" % (nfiles, nbytes, avail, COPY_SLACK, floor,
                                            avail - 2 * nbytes - COPY_SLACK - floor, longest))
    assert ok, "BLOCKED: no room for the copy over the floor"
    assert longest <= NAME_MAX, "BLOCKED: a forensic name of %d bytes" % longest
    out("ROOM PASS")
    return 0


def scan_tree(base, roots):
    """The entries under base+root for each root, read as inventory reads the live host: {live path: entry}."""
    found = {}
    for r in roots:
        top = base + r
        if not os.path.lexists(top):
            continue
        for dirpath, dirnames, filenames in os.walk(top):
            dirnames.sort()
            st = os.lstat(dirpath)
            found[dirpath[len(base):] or "/"] = ("DIR", st.st_mode & 0o7777, None, None)
            for name in sorted(filenames) + sorted(d for d in dirnames if os.path.islink(os.path.join(dirpath, d))):
                p = os.path.join(dirpath, name)
                st = os.lstat(p)
                if os.path.isfile(p) and not os.path.islink(p):
                    found[p[len(base):]] = ("FILE", st.st_mode & 0o7777, sha256_file(p)[0], st.st_size)
                else:
                    found[p[len(base):]] = ("OTHER", "link" if os.path.islink(p) else "special", None, None)
    return found


def mode_verify(log, copy=COPY):
    """G-COPY: every directory and file of LOG's inventory under COPY at its mode, size and SHA-256, and nothing more.
    Exit 4 on FAIL."""
    want, total = parse_inventory(read_text(log, "") or "")
    assert total is not None and want, "BLOCKED: %s holds no inventory" % log
    got = scan_tree(copy, INV_ROOTS)
    good, missing, extra, differ = verify_reading(want, got)
    files = [e for e in got.values() if e[0] == "FILE"]
    out("VERIFY the copy: %d entries, %d files, %d bytes; the inventory: %d entries, %d files, %d bytes" % (
        len(got), len(files), sum(e[3] for e in files), len(want), total[1], total[2]))
    for what, ps in (("missing", missing), ("extra", extra), ("differing", differ)):
        for p in ps:
            out("VERIFY %s %s" % (what, p))
    out("G-COPY %s: %d missing, %d extra, %d differing" % ("PASS" if good else "FAIL", len(missing), len(extra),
                                                           len(differ)))
    return 0 if good else 4


def ssh_g(cfg, alias, known):
    """`ssh -F cfg -G alias` - a resolution, no connection - as {keyword: value, identityfile: [...]}, and the SHA-256
    of its whole output. Its lines are never printed: hostname is an address."""
    rc, so, se = run(["ssh", "-F", cfg, "-o", "UserKnownHostsFile=" + known, "-G", alias], stdin=subprocess.DEVNULL)
    assert rc == 0, "ssh -G %s: exit %s" % (alias, rc)
    d = {"identityfile": []}
    for ln in so.split("\n"):
        f = ln.split(" ", 1)
        if len(f) == 2:
            if f[0] == "identityfile":
                d["identityfile"].append(f[1])
            else:
                d.setdefault(f[0], f[1])
    return d, sha256_bytes(so.encode())


def shut_read(cfg, known):
    """G-SHUT: one connection to the alias by the Executor's key, BatchMode, its command `true`: the live host must
    answer that the key is refused. (refused, exit). stderr is matched and never printed: it names the address."""
    rc, _so, se = run(["ssh", "-F", cfg, "-o", "UserKnownHostsFile=" + known, "-o", "BatchMode=yes", "-o",
                       "ConnectTimeout=30", ALIAS, "true"], timeout=60, stdin=subprocess.DEVNULL)
    return rc == 255 and DENIED in se, rc


def overwrite_zeros(path):
    """A regular file overwritten in place with zeros of its own length and synced; its length."""
    n = os.lstat(path).st_size
    fd = os.open(path, os.O_WRONLY)
    try:
        left = n
        while left > 0:
            left -= os.write(fd, b"\0" * min(left, 1 << 16))
        os.fsync(fd)
    finally:
        os.close(fd)
    return n


def remove_tree(top):
    """A tree removed bottom-up by absolute paths alone - never shutil.rmtree, whose removals name a path relative to
    a directory's descriptor, which the hook cannot read - a link never followed. The entries removed."""
    if os.path.islink(top) or not os.path.isdir(top):
        os.remove(top)
        return 1
    n = 0
    for dirpath, dirnames, filenames in os.walk(top, topdown=False):
        for name in filenames:
            os.remove(os.path.join(dirpath, name))
            n += 1
        for name in dirnames:
            p = os.path.join(dirpath, name)
            if os.path.islink(p):
                os.remove(p)
                n += 1
        os.rmdir(dirpath)
        n += 1
    return n


def replace_text(path, text, mode):
    """path's text replaced by `text`: written to path+TMP_SUFFIX by exclusive create at `mode`, synced, renamed."""
    tmp = path + TMP_SUFFIX
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        os.fchmod(fd, mode)
        os.write(fd, text.encode())
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)


def mode_forget(root=None, pinned=LIVE_HOST_KEY):
    """G-FORGET: the live host refusing the Executor's key read first, and nothing changed otherwise; then the key and
    its public half removed - the key overwritten first - TZ-47's block of the alias removed from root's ssh_config
    and the alias's pinned host keys from its known_hosts, every other literal alias of the config resolving byte for
    byte as before. Exit 4 on FAIL; nothing changed where a check before the change fails."""
    r = ROOT[0] if root is None else root
    cfg, known, key, pub = r + SSH_CONFIG, r + KNOWN_HOSTS, r + ACCESS_KEY, r + ACCESS_PUB
    ctext, ktext = read_text(cfg), read_text(known)
    assert ctext is not None and ktext is not None, "BLOCKED: %s or %s unreadable" % (cfg, known)
    new_c, why_c = config_without_alias(ctext)
    new_k, removed_fps, why_k = known_hosts_without(ktext, ALIAS)
    aliases = config_aliases(ctext)
    out("FORGET the config: %s; its other literal aliases: %s; known_hosts: %s, %d lines of %s, keys %s" % (
        why_c, aliases, why_k, len(removed_fps), ALIAS, removed_fps))
    assert new_c is not None and new_k is not None, "BLOCKED: forget changes nothing: %s; %s" % (why_c, why_k)
    assert pinned in removed_fps, "BLOCKED: the pinned host key is not among the alias's known_hosts lines"
    before = {a: ssh_g(cfg, a, known)[1] for a in aliases}
    shut, rc = shut_read(cfg, known)
    out("G-SHUT the live host refuses the Executor's key: %s (ssh exit %s)" % ("PASS" if shut else "FAIL", rc))
    assert shut, "BLOCKED: the live host does not read as refusing the key - nothing is changed"
    cmode, kmode = os.lstat(cfg).st_mode & 0o7777, os.lstat(known).st_mode & 0o7777
    n = overwrite_zeros(key) if os.path.isfile(key) and not os.path.islink(key) else 0
    for p in (key, pub):
        if os.path.lexists(p):
            os.remove(p)
    replace_text(cfg, new_c, cmode)
    replace_text(known, new_k, kmode)
    after = {a: ssh_g(cfg, a, known)[1] for a in aliases}
    g_live = ssh_g(cfg, ALIAS, known)[0]
    cond = forget_reading(shut, before, after, not os.path.lexists(key), not os.path.lexists(pub), removed_fps,
                          g_live, pinned)
    out("FORGET the key overwritten, %d bytes; the config %04o and known_hosts %04o kept their modes" % (
        n, os.lstat(cfg).st_mode & 0o7777, os.lstat(known).st_mode & 0o7777))
    for k, v in cond.items():
        out("G-FORGET %s: %s" % (k, "PASS" if v else "FAIL"))
    ok = all(cond.values())
    out("G-FORGET %s: %d of %d" % ("PASS" if ok else "FAIL", sum(cond.values()), len(cond)))
    return 0 if ok else 4

# ---- the live host's modes ------------------------------------------------------------------------------------------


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


def assert_live(h=LIVE):
    gate, keys = is_live(h)
    for k, v in gate.items():
        out("%s: %s" % (k, "PASS" if v else "FAIL"))
    out("the host's keys: %s" % keys)
    assert all(gate.values()), "BLOCKED: not the live host"


def unit_props(h=LIVE):
    rc, so, se = run_read(["systemctl", "show", L1_UNIT, "-p", "LoadState", "-p", "UnitFileState", "-p",
                           "ActiveState", "-p", "SubState", "-p", "Result", "-p", "ExecMainStatus", "-p",
                           "NRestarts", "-p", "MainPID"])
    props = props_of(so)
    out("UNIT %s exit %s: %s" % (L1_UNIT, rc, "; ".join("%s=%s" % kv for kv in sorted(props.items())) or se.strip()))
    return rc, props


def privtmp(h=LIVE):
    return [d + "/" + n for d in PRIVTMP_DIRS for n in names_in(h.root + d) or [] if PRIVTMP_RE.fullmatch(n)]


def revoke_procs(h=LIVE):
    """The processes running TZ-51's instrument: those whose argument vector holds its file's name as one whole
    argument, read from /proc under h.root - B-REVOKE's python and its timeout; a shell whose command text merely
    names the file is not one (CANON PART III, fingerprint gates). None where /proc yields no listing."""
    names = names_in(h.root + "/proc")
    if names is None:
        return None
    found = []
    for pid in sorted((p for p in names if p.isdigit()), key=int):
        try:
            with open(h.root + "/proc/%s/cmdline" % pid, "rb") as fh:
                argv = [a.decode("utf-8", "replace") for a in fh.read().split(b"\0") if a]
        except OSError:
            continue
        if REVOKE_ARG in argv:
            found.append(int(pid))
    return found


def assert_no_revoke(h=LIVE):
    """BLOCKED while B-REVOKE's run stands on the host: its log is not final, and its files are in use."""
    procs = revoke_procs(h)
    out("TZ-51's instrument running: %s" % ("unreadable" if procs is None else (procs or "none")))
    assert procs == [], "BLOCKED: TZ-51's instrument runs, or /proc is unreadable - B-REVOKE's run has not ended"


def mode_host(label, h=LIVE):
    """The live host gate and the facts this run starts and ends from, each a condition. before: L1's paths by kind,
    mode, owner and size - never a credential's content - its unit installed and stopped, its code, unit file and
    TZ-51's instrument at their SHA-256, no work tree of a TZ, the Executor's key among root's, TZ-49's three drop-ins,
    the client's pinned version, the floors, the clock. after: every path of L1 and of B-REVOKE gone, the unit not
    found, no private temporary directory of it, no work tree of a TZ, the drop-ins kept, the Executor's key still
    among root's. Every fact read under h.root and guarded. Exit 4 where any condition fails."""
    assert label in ("before", "after"), "host takes before or after"
    assert_live(h)
    cond = {}
    for p, want in (LS_BEFORE if label == "before" else LS_AFTER):
        st = file_state(h.root + p)
        cond["PATH %s" % p] = path_ok(st, want)
        out("PATH %s: %s" % (p, st))
    names = names_in(h.root + L1_VAR)
    out("L1's record: %s" % ("unreadable or absent" if names is None else "%d names: %s" % (len(names), names)))
    trees = work_trees(names_in(h.root + "/root"))
    out("TZ work trees under /root: %s" % trees)
    cond["no work tree of a TZ under /root"] = names_in(h.root + "/root") is not None and not trees
    rc, props = unit_props(h)
    if label == "before":
        cond["the unit installed, enabled and not running"] = rc == 0 and unit_installed(props)
        cond["the unit file the frozen row's"] = sha_of(h.root + L1_UNIT_FILE) == h.unit_sha
        svc = names_in(h.root + L1_SVC)
        got = {n: sha_of(h.root + L1_SVC + "/" + n) for n in svc or ()}
        out("L1's code: %s" % ("unreadable" if svc is None else ["%s %s" % (n, (got[n] or "unreadable")[:12])
                                                                   for n in svc]))
        cond["L1's code the four frozen rows'"] = svc is not None and got == h.svc
        cond["TZ-51's instrument at its SHA-256"] = sha_of(h.root + TZ51_LIVE) == h.tz51_sha
    else:
        cond["the unit not found"] = rc == 0 and unit_gone(props)
        pt = privtmp(h)
        out("private temporary directories of the unit: %s" % pt)
        cond["no private temporary directory of the unit"] = not pt and all(
            names_in(h.root + d) is not None for d in PRIVTMP_DIRS)
    ak = key_fingerprints(read_text(h.root + AUTHORIZED_KEYS, "") or "")
    out("SSHD root's authorized keys: %d; the Executor's among them: %s; any other, reported and not gated: %s" % (
        len(ak), h.executor in ak, [x for x in ak if x != h.executor]))
    cond["the Executor's key among root's authorized keys"] = h.executor in ak
    drop = [(p, sha_of(h.root + p) == s) for p, s in h.dropins]
    out("DROPINS %s" % drop)
    cond["TZ-49's three drop-ins at their bytes" + (", kept" if label == "after" else "")] = all(v for _p, v in drop)
    if label == "before":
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
            label, os.uname().release, mem.get("MemTotal", -1), mem.get("MemAvailable", -1),
            mem.get("SwapTotal", -1), mem.get("SwapFree", -1), total, avail))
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


def fetch_page(url=PAGE_URL):
    """The signing page over IPv4 alone, this TZ's agent on its request, no proxy: (status, body)."""
    import urllib.request
    socket.getaddrinfo = gai4
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
        COUNTS["requests"] += 1
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))    # no proxy carries a request
        with opener.open(req, timeout=30) as resp:
            return resp.status, resp.read(PAGE_MAX + 1)
    finally:
        socket.getaddrinfo = _GAI


def mode_page(fetch=None, h=LIVE):
    """G-PAGE, read from the live host - as TZ-51's G-PAGE read it - before B-REVOKE is handed over: GitHub Pages
    serves docs/l1-sign.html at map section 0's bytes. Exit 4 on FAIL."""
    assert_live(h)
    try:
        status, body = (fetch or fetch_page)()
    except OSError as exc:
        status, body = "unreadable: %s" % type(exc).__name__, None
    ok = page_reading(status, body)
    out("PAGE %s: status %s, %s bytes, sha256 %s" % (PAGE_URL, status, len(body) if body is not None else "no",
                                                    sha256_bytes(body) if body is not None else "none"))
    out("G-PAGE %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 4


def revlog_lines(h=LIVE):
    """B-REVOKE's log printed, each line masked, and its reading. Returns G-RELAYER."""
    text = read_text(h.root + REVOKE_LOG)
    assert text is not None, "BLOCKED: %s does not stand: B-REVOKE has not run" % REVOKE_LOG
    for ln in text.split("\n"):
        if ln:
            out("REVLOG| %s" % mask_line(ln))
    runs, accepted, ok = revlog_reading(text)
    for i, r in enumerate(runs, 1):
        out("REVLOG run %d begun %s: relayer accepted %s; transaction confirmed %s; TZ-51's G-AUTH %s; no owner's "
            "signature %s; an exception %s; exit %s" % (i, r["start"], r["accepted"] or "no", r["confirmed"],
                                                      r["gauth"], r["nosig"], r["error"], r["exit"]))
    assert runs and all(r["exit"] is not None for r in runs), "BLOCKED: a run of B-REVOKE has not ended"
    out("G-RELAYER %s: the relayer accepted the revocation in run(s) %s of %d" % ("PASS" if ok else "FAIL",
                                                                              accepted, len(runs)))
    out("REVLOG B-REVOKE handed to the Boss again: %s" % ("yes" if revoke_again(runs) else "no"))
    return ok


def mode_revlog(h=LIVE):
    """G-RELAYER from B-REVOKE's log. Exit 4 on FAIL."""
    assert_live(h)
    return 0 if revlog_lines(h) else 4


def load_tz51(path):
    """TZ-51's instrument as a module: its bytes read once, asserted at its SHA-256, and those bytes compiled and run -
    no second read, no cached bytecode looked for. Running it installs its own audit hook, its mode unset until the
    caller sets it."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == TZ51_SHA, "BLOCKED: %s is not TZ-51's instrument at %s" % (path, TZ51_SHA[:12])
    mod = types.ModuleType("tz51")
    mod.__file__ = path
    sys.modules["tz51"] = mod
    exec(compile(data, path, "exec"), mod.__dict__)
    return mod, data


async def acts_once(k, env, key_hex, wallet, session, first_items):
    """TZ-51's `registered`, one read, its refusal's status kept: ('acts', n) where the session key's client is made
    for the wallet and lists its open orders; ('refused', status) where the venue answers a status the client raises
    as RequestRejectedError; ('unsettled', the exception's type) otherwise. A refusal by either hook is not caught."""
    try:
        c = await k.AsyncSecureClient.create(private_key=key_hex, wallet=wallet, environment=env)
        try:
            assert c.wallet_type == "DEPOSIT_WALLET" and c._ctx.signer_type == "SESSION_KEY", "not a session key"
            items = await first_items(c.list_wallet_open_orders(signer_addresses=[session]))
            return "acts", len(items)
        finally:
            await c.close()
    except k.RequestRejectedError as exc:
        return "refused", getattr(exc, "status", None)
    except Exception as exc:                        # noqa: B902 - every other failure is a read that decides nothing
        if type(exc).__name__ == "GuardError" or isinstance(exc, AssertionError):
            raise
        return "unsettled", type(exc).__name__


async def key_flow(label, read, reads, gap, sleep=None):
    """The reads of `key`: one at a time, `gap` seconds apart, until key_done or `reads` reads. Returns them."""
    sleep = sleep or asyncio.sleep
    results = []
    for i in range(1, reads + 1):
        r = await read()
        results.append(r)
        out("KEY %s read %d: %s" % (label, i, "acts, %d open orders on the first page" % r[1] if r[0] == "acts" else
                                    "%s, %s (%s)" % (r[0], r[1], acts_verdict(r))))
        if key_done(label, results):
            break
        if i < reads:
            await sleep(gap)
    return results


def mode_key(label, h=LIVE, tz51=None, k=None, env=None, sleep=None):
    """G-ACTS (before) or G-RELAYER and G-REFUSED (after): whether the session key acts for the wallet, read through
    TZ-51's client() - its pinned version and terms asserted - each read the session key's client made and the
    wallet's open orders listed by it, as TZ-51's `registered` reads it. Exit 4 where a gate fails."""
    assert label in ("before", "after"), "key takes before or after"
    assert_live(h)
    mem = {}
    for ln in (read_text(h.root + "/proc/meminfo", "") or "").split("\n"):
        f = ln.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            mem[f[0][:-1]] = int(f[1]) * 1024
    assert mem.get("MemAvailable", 0) >= h.mem_floor, "BLOCKED: MemAvailable %s under %d" % (
        mem.get("MemAvailable"), h.mem_floor)
    relayer = None
    if label == "after":
        relayer = revlog_lines(h)
    if tz51 is None:
        tz51, _data = load_tz51(h.root + TZ51_LIVE)
        tz51.MODE[0] = TZ51_MODE
    k = k or tz51.client()
    env = env if env is not None else k.PRODUCTION
    key_hex = tz51.load_session_key(h.root + SESSION_KEY)
    acct = tz51.load_account(h.root + ACCOUNT)
    wallet = acct.get("wallet")
    assert isinstance(wallet, str) and re.fullmatch(r"0x[0-9a-f]{40}", wallet), "BLOCKED: the account names no wallet"
    session = k.Account.from_key(key_hex).address
    assert acct.get("session_key") == session.lower(), "BLOCKED: the account's session key is not this key"
    out("ACCOUNT the wallet and the session key read, addresses withheld; TZ-51's revoked_at recorded: %s" % (
        "revoked_at" in acct))
    results = asyncio.run(key_flow(label, lambda: acts_once(k, env, key_hex, wallet, session, tz51.first_items),
                                   KEY_BEFORE_READS if label == "before" else KEY_AFTER_READS, KEY_GAP_S, sleep))
    passed, at = key_reading(label, results)
    if label == "before":
        out("G-ACTS %s: %s" % ("PASS" if passed else "FAIL", "the session key acts for the wallet at read %s" % at
                               if passed else "no read found it acting: %s" % [acts_verdict(r) for r in results]))
        return 0 if passed else 4
    out("G-REFUSED %s: %s" % ("PASS" if passed else "FAIL", "refused at %d reads in a row, the last read %s" % (
        REFUSALS, at) if passed else "not refused at %d reads in a row in %d reads" % (REFUSALS, len(results))))
    return 0 if relayer and passed else 4


def mode_inventory(h=LIVE):
    """Every directory and file under L1's record, its code as installed and B-REVOKE's tree: kind, mode, size and
    SHA-256 by path, and the totals - the copy's manifest. BLOCKED while B-REVOKE's run stands; exit 4 where a root
    is absent or an entry is neither a directory nor a regular file."""
    assert_live(h)
    assert_no_revoke(h)
    found = scan_tree(h.root, INV_ROOTS)
    present = [r for r in INV_ROOTS if r in found]
    for p in sorted(found):
        kind, mode, sha, size = found[p]
        out(inventory_line(kind, p, mode, sha, size))
    files = [e for e in found.values() if e[0] == "FILE"]
    other = [p for p, e in found.items() if e[0] == "OTHER"]
    out("INVENTORY roots %d: files %d, bytes %d, directories %d, other %d" % (
        len(present), len(files), sum(e[3] for e in files), sum(1 for e in found.values() if e[0] == "DIR"),
        len(other)))
    ok = len(present) == len(INV_ROOTS) and not other
    out("INVENTORY %s" % ("PASS" if ok else "FAIL: roots present %s, other %s" % (present, other)))
    return 0 if ok else 4


def mode_remove(h=LIVE):
    """G-REMOVE: L1's unit disabled and stopped, its four credentials overwritten with zeros, every tree of L1, B-REVOKE's
    tree, any earlier TZ's work tree, the unit's private temporary directories and its two unit files removed, systemd
    reloaded; then every one of them read absent and the unit not found. BLOCKED while B-REVOKE's run stands; exit 4
    on FAIL."""
    assert_live(h)
    assert_no_revoke(h)
    rc, props = unit_props(h)
    assert rc == 0 and props.get("MainPID") == "0" and props.get("ActiveState") not in ("active", "activating",
                                                                                         "reloading"), \
        "BLOCKED: L1's unit is running or unread"
    rc, so, se = run_read(["systemctl", "disable", "--now", L1_UNIT])
    out("REMOVE systemctl disable --now %s: exit %s %s" % (L1_UNIT, rc, mask_line(se.strip())[:200]))
    for c in CREDS:
        p = h.root + c
        if os.path.isfile(p) and not os.path.islink(p):
            out("REMOVE %s overwritten with zeros, %d bytes" % (c, overwrite_zeros(p)))
    extra = ["/root/" + n for n in work_trees(names_in(h.root + "/root"))] + privtmp(h)
    for t in TREES + tuple(x for x in extra if x not in TREES) + UNIT_PATHS:
        p = h.root + t
        if os.path.lexists(p):
            out("REMOVE %s removed: %d entries" % (t, remove_tree(p)))
        else:
            out("REMOVE %s absent already" % t)
    for argv in (["systemctl", "daemon-reload"], ["systemctl", "reset-failed", L1_UNIT]):
        rc, so, se = run_read(argv)
        out("REMOVE %s: exit %s %s" % (" ".join(argv), rc, mask_line(se.strip())[:200]))
    cond = {}
    for t in TREES + UNIT_PATHS:
        cond["%s absent" % t] = not os.path.lexists(h.root + t)
    cond["no work tree of a TZ under /root"] = names_in(h.root + "/root") is not None and not work_trees(
        names_in(h.root + "/root"))
    cond["no private temporary directory of the unit"] = not privtmp(h) and all(
        names_in(h.root + d) is not None for d in PRIVTMP_DIRS)
    rc, props = unit_props(h)
    cond["the unit not found"] = rc == 0 and unit_gone(props)
    for k_, v in cond.items():
        out("G-REMOVE %s: %s" % (k_, "PASS" if v else "FAIL"))
    ok = all(cond.values())
    out("G-REMOVE %s: %d of %d" % ("PASS" if ok else "FAIL", sum(cond.values()), len(cond)))
    return 0 if ok else 4


def mode_unkey(h=LIVE):
    """G-UNKEY: the Executor's key taken from root's authorized keys - the file written anew without its line, or
    removed where no key is left - and read again. The last change this run makes on the live host. Exit 4 on FAIL."""
    assert_live(h)
    p = h.root + AUTHORIZED_KEYS
    text = read_text(p)
    assert text is not None, "BLOCKED: %s unreadable" % AUTHORIZED_KEYS
    before = key_fingerprints(text)
    new, removed, others = without_key(text, h.executor)
    out("UNKEY root's authorized keys: %d; the Executor's among them: %s" % (len(before), h.executor in before))
    if removed:
        if new:
            replace_text(p, new, 0o600)
        else:
            os.remove(p)
    after = key_fingerprints(read_text(p, "") or "")
    ok = h.executor not in after and after == others
    out("UNKEY lines removed %d; root's authorized keys now %d, the file %s; others kept: %s" % (
        removed, len(after), file_state(p), others))
    out("G-UNKEY %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 4

# ---- the self-test --------------------------------------------------------------------------------------------------


class FakeRejected(Exception):
    def __init__(self, status):
        super().__init__("rejected %s" % status)
        self.status = status


class FakePages:
    def __init__(self, items):
        self.items = items

    async def first_page(self):
        return self


class FakeClient:
    def __init__(self, k):
        self.k, self.wallet_type, self._ctx = k, "DEPOSIT_WALLET", types.SimpleNamespace(signer_type="SESSION_KEY")

    def list_wallet_open_orders(self, signer_addresses):
        return FakePages(self.k.answers.pop(0))

    async def close(self):
        self.k.closed += 1


class FakeK:
    """The client's names acts_once and key use: create answers from `answers` in turn - a list of open orders, a
    status to raise, or an exception."""
    RequestRejectedError = FakeRejected
    PRODUCTION = "production"
    SESSION = "0x" + "F" * 40

    def __init__(self, answers):
        self.answers, self.closed, k = list(answers), 0, self
        self.Account = types.SimpleNamespace(from_key=lambda _h: types.SimpleNamespace(address=FakeK.SESSION))

        class ASC:
            @staticmethod
            async def create(private_key, wallet, environment):
                a = k.answers[0]
                if isinstance(a, (int, BaseException)):
                    k.answers.pop(0)
                    raise FakeRejected(a) if isinstance(a, int) else a
                return FakeClient(k)
        self.AsyncSecureClient = ASC


async def fake_first(pages):
    return list((await pages.first_page()).items)


def fake_tz51():
    """TZ-51's names key uses, standing in: its loads read the files under the run's root as TZ-51's do."""
    def load_session_key(path):
        return read_text(path).strip()

    def load_account(path):
        return json.loads(read_text(path))
    return types.SimpleNamespace(load_session_key=load_session_key, load_account=load_account, first_items=fake_first,
                                 client=None)


def _blocked(fn, *a):
    """fn's exit, or BLOCKED where it stops on an assert - the self-test's reading of a mode that must stop."""
    try:
        return fn(*a)
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        return "BLOCKED"


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    capture = is_capture_host()
    tmp = CAPTURE_TMP if capture else LIVE_TMP
    tz51_src = TZ51_STAGE if capture else TZ51_LIVE
    assert not os.path.lexists(tmp), "BLOCKED: %s stands" % tmp
    with open(tz51_src, "rb") as fh:
        tz51_bytes = fh.read()
    assert sha256_bytes(tz51_bytes) == TZ51_SHA, "BLOCKED: %s is not TZ-51's instrument" % tz51_src
    SELF_TMP[0] = tmp
    # the capture host's readings, TZ-61's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-72-km1-v3.md", "CryptoReports/TZ-72-km1-v3-report.md",
                       "CryptoTZ/TZ-71a-km1-v2.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-73-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-73-sofia-retire-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-72-km1-v3.md"], OWN_TZ)[0],
       "NUMBER: TZ-72's files are another number's; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-73-sofia-retire\nd\trefs/pull/69/head\n"
                             "e\trefs/tags/rewardbook-streams-1796692600\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-61-v2-round-trip\nd\trefs/heads/tz-73a-sofia-retire\n")[1],
       "refs: TZ-61's branch and a TZ-73a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    sha_by = {"engine/l1-bot.py": L1_SHA, "deploy/systemd/l1-bot.service": L1_UNIT_SHA,
              "research/tz33-reward-book-capture.py": SVC_FILES["tz33-reward-book-capture.py"],
              "research/tz45-l0-rule-w.py": SVC_FILES["tz45-l0-rule-w.py"], "docs/l1-sign.html": PAGE_SHA}
    t49 = "".join('%s = "%s"\n' % (k_, s_) for k_, (_p, s_) in zip(("SSHD_SHA256", "JOURNALD_SHA256",
                                                                     "SYSCTL_SHA256"), DROPINS))
    lit = literal_reading(sha_by, t49)
    ok(len(lit) == 9 and all(lit.values()) and not all(literal_reading(dict(sha_by, **{"docs/l1-sign.html": "0" * 64}),
                                                                       t49).values())
       and not all(literal_reading(sha_by, t49.replace("SYSCTL_SHA256", "X")).values()),
       "the literals against the map's rows and TZ-49's constants: 9 equal; a row or a constant moved, a FAIL")
    ok(DISK_FLOOR == 2000000000 + 2361691000, "the store's floor: the recorder's and one day of the consumer's drain")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz61-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       mask_line("at 0x" + "ab" * 20 + " from 192.0.2.7 id 9238c066-0000-4000-8000-000000000001") ==
       "at 0x... from <ipv4> id 9238c066..." and mask_line("tx 0xabc12") == "tx 0xabc12" and
       utc(1797292800) == "2026-12-15T00:00:00Z", "a masked line: an address, a host, a UUID; a short hex kept")
    # the hook: the capture host's modes
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("refs", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("verify", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("forget", "open", ("/root/.ssh/kalshi-host", "rb", None)), "the Kalshi host's key"),
                   (policy("forget", "os.remove", ("/root/.ssh/kalshi-host",)), "the Kalshi host's key removed"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture"),
                   (policy("verify", "open", (ACCOUNT, "r", None)), "L1's record in a capture mode"),
                   (policy("room", "os.listdir", (SSH_DIR,)), "a listing of root's SSH files")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("number", "subprocess.Popen", ("git", ["git"])) is None and
       policy("scratch", "open", (WORK + "/logs/x", "a", None)) is None and
       policy("verify", "open", (COPY + ACCOUNT, "rb", None)) is None, "the hook allows each capture mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR)) is None for m in CAPTURE_MODES + LIVE_MODES +
           ("selftest",)) and policy("number", "open", ("/dev/sda", None, os.O_RDWR)) is not None,
       "the null device opened in every mode, a sink; no other device")
    ok(policy("forget", "open", (ACCESS_KEY, None, os.O_WRONLY)) is None and
       policy("forget", "open", (ACCESS_KEY, "rb", None)) is not None and
       policy("verify", "open", (ACCESS_KEY, None, os.O_WRONLY)) is not None and
       policy("forget", "open", (SSH_CONFIG + TMP_SUFFIX, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is None and
       policy("forget", "open", (SSH_CONFIG, None, os.O_WRONLY | os.O_TRUNC)) is not None and
       policy("forget", "os.rename", (SSH_CONFIG + TMP_SUFFIX, SSH_CONFIG)) is None and
       policy("forget", "os.rename", (KNOWN_HOSTS + TMP_SUFFIX, KNOWN_HOSTS)) is None and
       policy("forget", "os.remove", (ACCESS_PUB,)) is None and policy("forget", "os.remove", (SSH_CONFIG,)) is not None
       and policy("forget", "subprocess.Popen", ("ssh", ["ssh"])) is None and
       policy("forget", "subprocess.Popen", ("ssh-keygen", ["ssh-keygen"])) is not None,
       "forget: the access key overwritten, never read; the config and known_hosts replaced by rename; ssh alone")
    # the hook: the live host's modes (TZ-73 section 2)
    ok(policy("key", "socket.getaddrinfo", (CLOB_HOST, 443, socket.AF_INET)) is None and
       policy("key", "socket.getaddrinfo", (RELAYER_HOST, 443, socket.AF_INET)) is None and
       policy("key", "socket.getaddrinfo", ("gamma-api.polymarket.com", 443, socket.AF_INET)) is not None and
       policy("key", "socket.getaddrinfo", (CLOB_HOST, 443, socket.AF_INET6)) is not None and
       policy("page", "socket.getaddrinfo", (PAGE_HOST, 443, socket.AF_INET)) is None and
       policy("page", "socket.getaddrinfo", (CLOB_HOST, 443, socket.AF_INET)) is not None and
       policy("host", "socket.getaddrinfo", (CLOB_HOST, 443, socket.AF_INET)) is not None and
       policy("remove", "socket.__new__", (None, socket.AF_INET)) is not None,
       "key looks up the CLOB and the relayer alone, page the signing page's host alone, in AF_INET; the rest none")
    ok(policy("key", "socket.__new__", (None, socket.AF_INET)) is None and
       policy("key", "socket.__new__", (None, socket.AF_INET6)) is not None and
       policy("key", "socket.__new__", (None, socket.AF_UNIX)) is None and
       policy("page", "socket.__new__", (None, socket.AF_UNIX)) is not None and
       policy("key", "socket.connect", (None, ("104.18.1.1", 443))) is None and
       policy("key", "socket.connect", (None, ("2606:4700::1", 443, 0, 0))) is not None,
       "key: IPv4 sockets and connections alone, and asyncio's self-pipe")
    ok(policy("key", "open", (SESSION_KEY, "r", None)) is None and
       policy("key", "open", (CREDS[1], "r", None)) is not None and
       policy("host", "open", (SESSION_KEY, "r", None)) is not None and
       policy("inventory", "open", (SESSION_KEY, "rb", None)) is not None and
       policy("key", "open", (SESSION_KEY, "w", None)) is not None and
       policy("key", "os.listdir", (L1_ETC,)) is not None and policy("host", "os.listdir", (L1_ETC,)) is not None,
       "the session key read by key alone, never written; the credentials' directory listed by no read")
    ok(policy("remove", "open", (SESSION_KEY, None, os.O_WRONLY)) is None and
       policy("remove", "open", (CREDS[3], None, os.O_WRONLY)) is None and
       policy("remove", "open", (SESSION_KEY, "rb", None)) is not None and
       policy("remove", "open", (SESSION_KEY, None, os.O_WRONLY | os.O_TRUNC)) is not None and
       policy("remove", "open", (L1_ETC + "/other", None, os.O_WRONLY)) is not None and
       policy("remove", "os.listdir", (L1_ETC,)) is None,
       "remove overwrites the four credentials in place and reads none")
    ok(policy("remove", "shutil.rmtree", (L1_VAR,)) is None and policy("remove", "os.remove", (ACCOUNT,)) is None and
       policy("remove", "os.rmdir", (L1_ENV + "/lib",)) is None and
       policy("remove", "os.rmdir", ("/root/tz53-work",)) is None and
       policy("remove", "os.rmdir", ("/tmp/systemd-private-" + "a" * 32 + "-l1-bot.service-Ab12",)) is None and
       policy("remove", "os.remove", (L1_UNIT_FILE,)) is None and policy("remove", "os.remove", (L1_WANTS,)) is None
       and policy("remove", "os.rmdir", ("/root",)) is not None and
       policy("remove", "os.remove", (DROPINS[0][0],)) is not None and
       policy("remove", "os.remove", (AUTHORIZED_KEYS,)) is not None and
       policy("remove", "os.rmdir", ("/root/tz73-other",)) is not None and
       policy("remove", "os.rmdir", ("/tmp/systemd-private-" + "a" * 32 + "-ssh.service-Ab12",)) is not None and
       "a relative path" in (policy("remove", "os.remove", ("session-key",)) or "") and
       policy("host", "os.remove", (ACCOUNT,)) is not None and policy("key", "os.remove", (ACCOUNT,)) is not None,
       "remove removes L1's trees, B-REVOKE's, a TZ's work tree, the unit's private tmp and files alone, by absolute "
       "path; no other mode removes")
    ok(policy("unkey", "open", (AUTHORIZED_KEYS + TMP_SUFFIX, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is None and
       policy("unkey", "open", (AUTHORIZED_KEYS, None, os.O_WRONLY | os.O_TRUNC)) is not None and
       policy("unkey", "os.rename", (AUTHORIZED_KEYS + TMP_SUFFIX, AUTHORIZED_KEYS)) is None and
       policy("unkey", "os.remove", (AUTHORIZED_KEYS,)) is None and
       policy("remove", "os.rename", (AUTHORIZED_KEYS + TMP_SUFFIX, AUTHORIZED_KEYS)) is not None,
       "unkey replaces root's authorized keys by rename, or removes them; no other mode")
    ok(policy("host", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("host", "subprocess.Popen", ("timedatectl", ["timedatectl"])) is None and
       policy("remove", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("key", "subprocess.Popen", ("file", ["file"])) is None and
       policy("key", "subprocess.Popen", ("systemctl", ["systemctl"])) is not None and
       policy("unkey", "subprocess.Popen", ("systemctl", ["systemctl"])) is not None and
       policy("inventory", "subprocess.Popen", ("tar", ["tar"])) is not None and
       policy("selftest", "subprocess.Popen", ("git", ["git"])) is not None,
       "host runs systemctl and timedatectl, remove systemctl, key file; the others nothing")
    ok(policy("inventory", "open", (ACCOUNT, "rb", None)) is None and
       policy("inventory", "open", (ACCOUNT, "w", None)) is not None and
       policy("host", "open", (STOP, "w", None)) is not None and policy("revlog", "open", (REVOKE_LOG, "r", None))
       is None and policy("page", "open", (WORK + "/x", "w", None)) is not None and
       policy("selftest", "open", (TZ51_LIVE, "rb", None)) is None and
       policy("selftest", "open", (ACCOUNT, "rb", None)) is not None,
       "the live reads write nothing; the self-test reads TZ-51's file alone of L1's record")
    ok(policy("selftest", "open", ("/root/x", "w", None)) is not None and
       policy("remove", "os.remove", (tmp + L1_UNIT_FILE,), tmp) is None and
       policy("remove", "os.remove", (L1_UNIT_FILE,), tmp) is not None and
       policy("key", "open", (tmp + SESSION_KEY, "r", None), tmp) is None and
       policy("host", "open", (tmp + SESSION_KEY, "r", None), tmp) is not None,
       "the hook takes every path of the hosts under its root")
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
       path_ok("dir mode 0755 uid 0 bytes 4096", "dir") and not path_ok("link mode 0777 uid 0 bytes 9", "dir"),
       "a path's state against its expectation: a prefix, word for word, or absent")
    ok(len(LS_BEFORE) == 16 and len(LS_AFTER) == 9 and all(w == "absent" for _p, w in LS_AFTER) and
       dict(LS_BEFORE)[TZ51_WORK] == "absent" and dict(LS_BEFORE)[LIVE_TMP] == "absent",
       "the paths before and after: B-REVOKE's tree and the self-test's absent before; everything of L1 absent after")
    ok(unit_installed({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "failed", "MainPID": "0"}) and
       not unit_installed({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "active",
                           "MainPID": "88"}) and
       unit_gone({"LoadState": "not-found", "ActiveState": "inactive", "MainPID": "0"}) and
       not unit_gone({"LoadState": "not-found", "ActiveState": "failed", "MainPID": "77"}) and
       not unit_gone({"LoadState": "loaded", "ActiveState": "inactive", "MainPID": "0"}),
       "L1's unit: installed and stopped before; not found after")
    ok(work_trees(["tz51-work", "tz73-work", "tz61a-work", "l1-env", "tz51-work-x", "snap"]) ==
       ["tz51-work", "tz73-work", "tz61a-work"] and work_trees(None) == [], "a TZ's work tree by its name")
    blob = b"\x00\x00\x00\x0bssh-ed25519" + b"\x01" * 36
    ok(key_fingerprints("ssh-ed25519 " + base64.b64encode(blob).decode() + " c") == [
        ("ssh-ed25519", "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("="))] and
       key_fingerprints("# a comment\n") == [], "a key's fingerprint")
    # B-REVOKE's log, as TZ-51's revoke flow writes it
    s1, s2 = "2026-12-15T10:00:00.123456789Z", "2026-12-15T10:20:00.000000001Z"
    happy = ("%s\n[2026-12-15T10:00:01Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed\n"
             "[2026-12-15T10:02:00Z] OWNER revoke link 1: the owner's signature, recovered to the owner\n"
             "[2026-12-15T10:02:01Z] OWNER revoke: the relayer accepted the request, status PENDING\n"
             "[2026-12-15T10:02:09Z] OWNER revoke: the relayer's transaction confirmed\n"
             "[2026-12-15T10:02:20Z] KEY read 1: refused, status 401\n"
             "[2026-12-15T10:02:20Z] G-AUTH revoke PASS: the key does not act for the wallet\nexit=0\n" % s1)
    runs, acc, okr = revlog_reading(happy)
    ok(okr and acc == [1] and runs[0]["confirmed"] and runs[0]["gauth"] == "PASS" and runs[0]["exit"] == 0 and
       runs[0]["start"] == s1, "B-REVOKE's log: accepted, confirmed, TZ-51's PASS, exit 0")
    crash = ("\x1b]133;C\x07%s\n[2026-12-15T10:02:01Z] OWNER revoke: the relayer accepted the request, status FENCED\n"
             "Traceback (most recent call last):\n  File \"x\", line 1\npolymarket.errors.TimeoutError: Timed out "
             "waiting for transaction 0x%s after 100 polls (200s)\nexit=1\n" % (s1, "cd" * 32))
    runs, acc, okr = revlog_reading(crash)
    ok(okr and acc == [1] and runs[0]["error"] == "polymarket.errors.TimeoutError" and runs[0]["exit"] == 1 and
       not runs[0]["confirmed"], "B-REVOKE's log: the relayer accepted, then TZ-51's wait failed: G-RELAYER PASS")
    nosig = ("%s\n[x] OWNER revoke link 1: no owner's signature\n[x] OWNER revoke link 2: no owner's signature\n"
             "[x] G-AUTH revoke FAIL: no owner's signature in 3 links\nexit=4\n%s\n[x] OWNER revoke: the relayer "
             "accepted the request, status PENDING\n[x] G-AUTH revoke PASS: the key does not act for the wallet\n"
             "exit=0\n" % (s1, s2))
    runs, acc, okr = revlog_reading(nosig)
    ok(okr and acc == [2] and runs[0]["nosig"] and runs[0]["exit"] == 4 and runs[1]["exit"] == 0 and len(runs) == 2,
       "B-REVOKE's log: a first run without a signature, a second accepted")
    ok(not revlog_reading("%s\n[x] G-AUTH revoke FAIL: no owner's signature in 3 links\nexit=4\n" % s1)[2] and
       not revlog_reading("%s\n[x] OWNER revoke: the relayer accepted the request, status FAILED\nexit=1\n" % s1)[2]
       and not revlog_reading("")[2] and revlog_reading("%s\n[x] OWNER revoke: the relayer accepted the request, "
                                                        "status PENDING\n" % s1)[0][0]["exit"] is None,
       "B-REVOKE's log: no signature, FAILED, nothing: G-RELAYER FAIL; a run not ended read as such")
    r_nosig = revlog_reading("%s\n[x] G-AUTH revoke FAIL: no owner's signature in 3 links\nexit=4\n" % s1)[0]
    r_block = revlog_reading("%s\nTraceback (most recent call last):\nAssertionError: BLOCKED: MemAvailable below "
                             "274917678 at 5 reads\nexit=1\n" % s1)[0]
    ok(revoke_again(r_nosig) and not revoke_again(r_nosig * 3) and revoke_again(r_nosig * 2) and
       not revoke_again(revlog_reading(nosig)[0]) and not revoke_again(revlog_reading(crash)[0]) and
       not revoke_again([]) and not revoke_again(r_block) and r_block[0]["error"] == "AssertionError" and
       revoke_again(revlog_reading("%s\n[x] OWNER revoke: the relayer accepted the request, status FAILED\n"
                                   "exit=1\n" % s1)[0]) and
       revoke_again(revlog_reading("%s\nTraceback (most recent call last):\nKeyboardInterrupt\nexit=130\n" % s1)[0])
       and revoke_again(revlog_reading("%s\n[x] MemAvailable read 1: 1 bytes\nexit=124\n" % s1)[0]) and
       not revoke_again(revlog_reading("%s\n[x] OWNER revoke link 1: no answer yet\n" % s1)[0]),
       "B-REVOKE handed again where no revocation was accepted - no signature, its hour's bound, an interrupt, a "
       "relayer's FAILED - three runs at most; never on TZ-51's own BLOCK, never while a run stands")
    # the session key's reads
    ok(acts_verdict(("acts", 0)) == "acts" and acts_verdict(("refused", 401)) == "refused" and
       acts_verdict(("refused", 400)) == "refused" and acts_verdict(("refused", 403)) == "refused" and
       acts_verdict(("refused", 429)) == "unsettled" and acts_verdict(("refused", 503)) == "unsettled" and
       acts_verdict(("refused", None)) == "unsettled" and acts_verdict(("unsettled", "ConnectError")) == "unsettled",
       "a read's verdict: 4xx refuses, 408, 425, 429, 5xx and errors decide nothing")
    A, R, U = ("acts", 0), ("refused", 401), ("refused", 503)
    ok(key_reading("before", [A]) == (True, 1) and key_reading("before", [U, U, A]) == (True, 3) and
       key_reading("before", [R]) == (False, 1) and key_reading("before", [U] * 6) == (False, None) and
       key_done("before", [U, A]) and not key_done("before", [U]), "G-ACTS: the first read that decides")
    ok(key_reading("after", [R, R]) == (True, 2) and key_reading("after", [A, R, U, R, R]) == (True, 5) and
       key_reading("after", [R, A, R]) == (False, None) and key_reading("after", [A] * 60) == (False, None) and
       key_done("after", [A, R, R]) and not key_done("after", [R, U]),
       "G-REFUSED: two refusals in a row; acts or an unsettled read breaks the row")
    fk = FakeK([[{"id": 1}], 401, 503, ConnectionError("x")])
    got = [asyncio.run(acts_once(fk, None, "0x" + "1" * 64, "0x" + "e" * 40, "0x" + "f" * 40, fake_first))
           for _i in range(4)]
    ok(got == [("acts", 1), ("refused", 401), ("refused", 503), ("unsettled", "ConnectionError")] and fk.closed == 1,
       "acts_once: acts, a refusal's status kept, an error unsettled; the client closed")
    try:
        asyncio.run(acts_once(FakeK([GuardError("refused")]), None, "k", "w", "s", fake_first))
        ok(False, "a hook's refusal is not caught")
    except GuardError:
        ok(True, "a hook's refusal is not caught")
    # the inventory, the copy, the room - pure
    ent = {L1_VAR: ("DIR", 0o700, None, None), ACCOUNT: ("FILE", 0o600, "a" * 64, 310),
           L1_VAR + "/journal/2026-11-21.jsonl": ("FILE", 0o600, "b" * 64, 1 << 20)}
    text_i = "\n".join("[t] " + inventory_line(e[0], p, e[1], e[2], e[3]) for p, e in sorted(ent.items())) + \
        "\n[t] INVENTORY roots 3: files 2, bytes %d, directories 1, other 0\n" % (310 + (1 << 20))
    pe, tot = parse_inventory(text_i)
    ok(pe == ent and tot == (3, 2, 310 + (1 << 20), 1, 0), "the inventory's lines parsed back")
    ok(verify_reading(ent, dict(ent))[0] and verify_reading(ent, {k_: v for k_, v in ent.items() if k_ != ACCOUNT})[1]
       == [ACCOUNT] and verify_reading(ent, dict(ent, **{L1_VAR + "/x": ("FILE", 0o600, "c" * 64, 1)}))[2] ==
       [L1_VAR + "/x"] and verify_reading(ent, dict(ent, **{ACCOUNT: ("FILE", 0o644, "a" * 64, 310)}))[3] ==
       [ACCOUNT] and verify_reading(ent, dict(ent, **{ACCOUNT: ("FILE", 0o600, "d" * 64, 310)}))[3] == [ACCOUNT] and
       not verify_reading(dict(ent, **{L1_VAR + "/l": ("OTHER", "link", None, None)}),
                          dict(ent, **{L1_VAR + "/l": ("OTHER", "link", None, None)}))[0],
       "G-COPY: equal reads PASS; a file missing, extra, of another mode or hash, or a link, each FAIL")
    ok(room_reading(DISK_FLOOR + 2 * 100 + COPY_SLACK, 100) and
       not room_reading(DISK_FLOOR + 2 * 100 + COPY_SLACK - 1, 100) and
       forensic_name(L1_VAR + "/journal/a.jsonl") == "tz73-work--l1--var--lib--l1-bot--journal--a.jsonl",
       "the room: twice the copy and the slack over the floor; a forensic name as reclaim gives it")
    # root's authorized keys, the config and known_hosts - pure

    def key_line(seed, name):
        line = "ssh-ed25519 %s %s" % (base64.b64encode(b"\x00\x00\x00\x0bssh-ed25519\x00\x00\x00\x20" +
                                                       bytes([seed]) * 32).decode(), name)
        return line, key_fingerprints(line)[0]
    exec_line, exec_fp = key_line(7, "executor")
    other_line, other_fp = key_line(9, "other")
    host_line, host_fp = key_line(5, "root@" + LIVE_HOSTNAME)
    ok(without_key(exec_line + "\n", exec_fp) == ("", 1, []) and
       without_key("# c\n" + exec_line + "\n" + other_line + "\n", exec_fp) == ("# c\n" + other_line + "\n", 1,
                                                                                [other_fp]) and
       without_key(other_line + "\n", exec_fp) == (other_line + "\n", 0, [other_fp]),
       "the Executor's key alone removed: no key left, the file goes; another key and a comment kept")
    cfg0 = ("Host github.com\n  User git\n\nHost live-host\n  HostName 192.0.2.10\n  HostKeyAlias live-host\n"
            "  User root\n  IdentityFile /root/.ssh/live-host\n  IdentitiesOnly yes\n  ServerAliveInterval 15\n"
            "  ServerAliveCountMax 4\n\nHost kalshi-host\n  HostName 192.0.2.20\n  User root\n")
    new_c, why = config_without_alias(cfg0)
    ok(why == "ok" and new_c == "Host github.com\n  User git\n\nHost kalshi-host\n  HostName 192.0.2.20\n  User root\n"
       and config_aliases(cfg0) == ["github.com", "kalshi-host"],
       "the alias's block and the blank line before it removed; every other line kept")
    ok(config_without_alias(cfg0.replace("  User root\n  IdentityFile", "  User admin\n  IdentityFile"))[0] is None and
       config_without_alias(cfg0.replace("Host live-host\n", "Host live-host other\n"))[0] is None and
       config_without_alias(cfg0 + "Host live-host\n  User root\n")[0] is None and
       config_without_alias("Host x\n  User a\n")[0] is None and
       config_without_alias(cfg0.replace("  ServerAliveCountMax 4\n", ""))[0] is None,
       "a block not TZ-47's, the alias beside another, named twice or absent: nothing removed")
    salt = b"s" * 20
    hashed = "|1|%s|%s" % (base64.b64encode(salt).decode(), base64.b64encode(hmac.new(
        salt, ALIAS.encode(), hashlib.sha1).digest()).decode())
    hashed_k = "|1|%s|%s" % (base64.b64encode(salt).decode(), base64.b64encode(hmac.new(
        salt, b"kalshi-host", hashlib.sha1).digest()).decode())
    kh = "%s %s\n%s %s\n%s %s\n" % (hashed, host_line.rsplit(" ", 1)[0], hashed_k, other_line.rsplit(" ", 1)[0],
                                    ALIAS, exec_line.rsplit(" ", 1)[0])
    new_k, fps, why_k = known_hosts_without(kh, ALIAS)
    ok(why_k == "ok" and fps == [host_fp, exec_fp] and new_k == "%s %s\n" % (hashed_k, other_line.rsplit(" ", 1)[0])
       and known_hosts_without("%s,192.0.2.1 %s\n" % (ALIAS, host_line), ALIAS)[0] is None and
       host_matches(hashed, ALIAS) == (True, False) and host_matches(hashed_k, ALIAS) == (False, True),
       "known_hosts: the alias's hashed and plain lines removed, another host's kept; a line naming two refused")
    ok(page_reading(200, b"x") is False and page_reading(404, None) is False, "G-PAGE: another page or none FAIL")
    g0 = {"hostname": ALIAS, "identityfile": ["~/.ssh/id_ed25519"]}
    fr = forget_reading(True, {"kalshi-host": "a"}, {"kalshi-host": "a"}, True, True, [host_fp], g0, host_fp)
    ok(all(fr.values()) and len(fr) == 6 and
       not forget_reading(True, {"kalshi-host": "a"}, {"kalshi-host": "b"}, True, True, [host_fp], g0, host_fp)[
           "every other alias resolves unchanged"] and
       not forget_reading(True, {}, {}, True, True, [host_fp], dict(g0, hostname="192.0.2.10"), host_fp)[
           "the alias resolves to no host"] and
       not forget_reading(True, {}, {}, True, True, [host_fp], dict(g0, identityfile=[ACCESS_KEY]), host_fp)[
           "the alias resolves to no host"] and
       not forget_reading(False, {}, {}, True, True, [host_fp], g0, host_fp)["the live host refused the Executor's key"]
       and not forget_reading(True, {}, {}, True, True, [exec_fp], g0, host_fp)[
           "the pinned host key among the known_hosts lines removed"],
       "G-FORGET's six conditions, each failing on its own fact")
    # every mode the hosts run that reads or changes them, on trees of its own, under each mode's own audit policy
    # (map section 7 items 219 and 240): a live host's tree, its processes stood in by scripts on PATH; a capture
    # host's SSH files, ssh stood in for the connection and itself for -G
    lv, bindir, cp_ = tmp + "/live", tmp + "/bin", tmp + "/capture"

    def put(path, data, mode):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "xb") as fh:
            fh.write(data)
        os.chmod(path, mode)

    def as_mode(mode, fn, *a, root=lv):
        """fn under `mode`'s own policy, its paths under `root`, PATH the stand-ins first, its lines kept out of the
        self-test's log."""
        path0, so0 = os.environ.get("PATH"), sys.stdout
        os.environ["PATH"], sys.stdout, MODE[0], ROOT[0] = bindir + ":/usr/bin:/bin", io.StringIO(), mode, root
        try:
            return fn(*a), sys.stdout.getvalue()
        finally:
            MODE[0], ROOT[0], sys.stdout = "selftest", "", so0
            if path0 is None:
                del os.environ["PATH"]
            else:
                os.environ["PATH"] = path0

    def failed(text, prefix):
        return sorted(ln.split("] " + prefix + " ", 1)[1][:-len(": FAIL")] for ln in text.split("\n")
                      if "] " + prefix + " " in ln and ln.endswith(": FAIL"))

    try:
        for d, m in ((L1_ETC, 0o700), (L1_VAR, 0o700), (L1_VAR + "/journal", 0o700), (L1_SVC, 0o700),
                     (L1_ENV + "/bin", 0o755), (CLIENT_SITE + "/" + CLIENT_DIST, 0o755), ("/root/.ssh", 0o700),
                     ("/tmp", 0o1777), ("/var/tmp", 0o1777), ("/etc/systemd/system/multi-user.target.wants", 0o755)):
            os.makedirs(lv + d, exist_ok=True)
            os.chmod(lv + d, m)
        put(lv + SESSION_KEY, b"0x" + b"1" * 64 + b"\n", 0o600)
        for c in CREDS[1:]:
            put(lv + c, b"secret\n", 0o600)
        put(lv + ACCOUNT, json.dumps({"owner": "0x" + "a" * 40, "wallet": "0x" + "e" * 40,
                                      "session_key": FakeK.SESSION.lower()}).encode(), 0o600)
        put(lv + STOP, b"{}\n", 0o600)
        put(lv + RECORD61, b"{}\n", 0o600)
        put(lv + L1_VAR + "/journal/2026-11-21.jsonl", b"{\"a\": 1}\n", 0o600)
        put(lv + L1_VAR + "/service.log", b"started\n", 0o644)
        put(lv + TZ51_LIVE, b"tz51\n", 0o600)
        svc = {}
        for name in SVC_FILES:
            put(lv + L1_SVC + "/" + name, name.encode(), 0o600)
            svc[name] = sha256_bytes(name.encode())
        put(lv + L1_UNIT_FILE, b"[Unit]\n", 0o644)
        os.symlink(lv + L1_UNIT_FILE, lv + L1_WANTS)
        drop = []
        for p_, _s in DROPINS:
            put(lv + p_, p_.encode(), 0o644)
            drop.append((p_, sha256_bytes(p_.encode())))
        put(lv + "/etc/ssh/ssh_host_ed25519_key.pub", (host_line + "\n").encode(), 0o644)
        put(lv + "/etc/os-release", b'NAME="Ubuntu"\nVERSION_ID="24.04"\nID=ubuntu\n', 0o644)
        put(lv + AUTHORIZED_KEYS, (exec_line + "\n" + other_line + "\n").encode(), 0o600)
        put(lv + "/proc/meminfo", b"MemTotal: 1898892 kB\nMemAvailable: 1421640 kB\nSwapTotal: 0 kB\n"
                                  b"SwapFree: 0 kB\n", 0o644)
        put(lv + "/tmp/systemd-private-" + "b" * 32 + "-l1-bot.service-Zz9/tmp/x", b"x", 0o600)
        state = tmp + "/unit-state"
        put(state, b"installed\n", 0o644)
        put(bindir + "/systemctl", ("#!/bin/sh\nS=%s\ncase \"$1\" in\n"
                                    "show) if [ \"$(cat $S)\" = installed ]; then printf 'LoadState=loaded\\n"
                                    "UnitFileState=enabled\\nActiveState=failed\\nSubState=failed\\nResult=exit-code\\n"
                                    "ExecMainStatus=3\\nNRestarts=0\\nMainPID=0\\n'; else printf "
                                    "'LoadState=not-found\\nUnitFileState=\\nActiveState=inactive\\nSubState=dead\\n"
                                    "MainPID=0\\n'; fi;;\n"
                                    "disable) rm -f %s; echo disabled > $S;;\n"
                                    "daemon-reload) echo gone > $S;;\nreset-failed) exit 0;;\n*) exit 1;;\nesac\n" % (
                                        state, lv + L1_WANTS)).encode(), 0o755)
        put(bindir + "/timedatectl", b"#!/bin/sh\nprintf 'NTP=yes\\nNTPSynchronized=yes\\n'\n", 0o755)
        hv = types.SimpleNamespace(root=lv, hostname=LIVE_HOSTNAME, version=(3, 12), host_key=host_fp,
                                   executor=exec_fp, mem_floor=1, disk_floor=1, svc=svc,
                                   unit_sha=sha256_bytes(b"[Unit]\n"), tz51_sha=sha256_bytes(b"tz51\n"), dropins=drop)
        rc, txt = as_mode("host", mode_host, "before", hv)
        ok(rc == 0 and "HOST before PASS: 27 of 27" in txt and "any other, reported and not gated: "
           "[('ssh-ed25519', '%s')]" % other_fp[1] in txt and "TZ work trees under /root: []" in txt,
           "host before, under its own policy on a tree of its own: 27 of 27, another key reported and not gated")
        rc, txt = as_mode("page", mode_page, lambda: (200, b"another page"), hv)
        ok(rc == 4 and "G-PAGE FAIL" in txt and "PAGE %s: status 200, 12 bytes" % PAGE_URL in txt,
           "page under its own policy: another page's bytes FAIL")
        sl = []

        async def nosleep(s):
            sl.append(s)
        rc, txt = as_mode("key", mode_key, "before", hv, fake_tz51(), FakeK([503, [], [{"id": 1}]]), None, nosleep)
        ok(rc == 0 and "KEY before read 1: refused, 503 (unsettled)" in txt and "KEY before read 2: acts, 0 open " \
           "orders" in txt and "G-ACTS PASS: the session key acts for the wallet at read 2" in txt and sl == [10.0],
           "key before under its own policy: the session key read, an unsettled read, then it acts")
        os.makedirs(lv + TZ51_WORK + "/logs")
        put(lv + REVOKE_LOG, happy.encode(), 0o644)
        put(lv + TZ51_WORK + "/tz51-l1-account.py", b"tz51\n", 0o600)
        rc, txt = as_mode("revlog", mode_revlog, hv)
        ok(rc == 0 and "G-RELAYER PASS: the relayer accepted the revocation in run(s) [1] of 1" in txt and
           "REVLOG| exit=0" in txt and "REVLOG B-REVOKE handed to the Boss again: no" in txt,
           "revlog under its own policy, on B-REVOKE's log")
        rc, txt = as_mode("key", mode_key, "after", hv, fake_tz51(), FakeK([[], 401, [], 403, 401]), None, nosleep)
        ok(rc == 0 and "G-RELAYER PASS" in txt and "G-REFUSED PASS: refused at 2 reads in a row, the last read 5" in
           txt and "revoked_at recorded: False" in txt, "key after under its own policy: refused twice in a row")
        rc, txt = as_mode("key", mode_key, "after", hv, fake_tz51(), FakeK([[]] * 60), None, nosleep)
        ok(rc == 4 and "G-REFUSED FAIL: not refused at 2 reads in a row in 60 reads" in txt,
           "key after: a key that still acts, sixty reads, FAIL")
        put(lv + "/proc/77/cmdline", b"bash\0-c\0cd /root/tz51-work && { timeout --foreground 3600 "
                                     b"/root/l1-env/bin/python -B tz51-l1-account.py revoke; }\0", 0o444)
        put(lv + "/proc/4242/cmdline", b"/root/l1-env/bin/python\0-B\0tz51-l1-account.py\0revoke\0", 0o444)
        rc, txt = as_mode("inventory", _blocked, mode_inventory, hv)
        ok(rc == "BLOCKED" and "TZ-51's instrument running: [4242]" in txt and "INV " not in txt,
           "inventory while B-REVOKE's python runs: BLOCKED before any read; a shell naming the file is not it")
        remove_tree(lv + "/proc/4242")
        rc, txt_inv = as_mode("inventory", mode_inventory, hv)
        inv_e, inv_t = parse_inventory(txt_inv)
        ok(rc == 0 and inv_t == (3, 12, inv_t[2], 5, 0) and inv_e[ACCOUNT][0] == "FILE" and SESSION_KEY not in inv_e
           and "INVENTORY PASS" in txt_inv,
           "inventory under its own policy: L1's record, its code and B-REVOKE's tree, 12 files in 5 directories; "
           "no credential")
        os.makedirs(tmp + "/logs")
        put(tmp + "/logs/inv.log", txt_inv.encode(), 0o644)
        for r_ in INV_ROOTS:
            shutil.copytree(lv + r_, cp_ + "/l1" + r_, symlinks=True)
        rc, txt = as_mode("room", mode_room, tmp + "/logs/inv.log", tmp, 0, root="")
        rc2, txt2 = as_mode("room", _blocked, mode_room, tmp + "/logs/inv.log", tmp, fs_bytes(tmp)[1] + 1, root="")
        ok(rc == 0 and "ROOM PASS" in txt and rc2 == "BLOCKED" and "no room for the copy" in txt2,
           "room under its own policy: room over the floor PASS, none BLOCKED")
        rc, txt = as_mode("verify", mode_verify, tmp + "/logs/inv.log", cp_ + "/l1", root="")
        ok(rc == 0 and "G-COPY PASS: 0 missing, 0 extra, 0 differing" in txt, "verify under its own policy: equal")
        os.chmod(cp_ + "/l1" + ACCOUNT, 0o644)
        put(cp_ + "/l1" + L1_VAR + "/extra", b"x", 0o600)
        rc, txt = as_mode("verify", mode_verify, tmp + "/logs/inv.log", cp_ + "/l1", root="")
        ok(rc == 4 and "G-COPY FAIL: 0 missing, 1 extra, 1 differing" in txt, "verify: a mode moved, a file extra")
        put(lv + "/proc/78/cmdline", b"timeout\0--foreground\0003600\0/root/l1-env/bin/python\0-B\0"
                                     b"tz51-l1-account.py\0revoke\0", 0o444)
        rc, txt = as_mode("remove", _blocked, mode_remove, hv)
        ok(rc == "BLOCKED" and "TZ-51's instrument running: [78]" in txt and os.path.exists(lv + SESSION_KEY) and
           "REMOVE" not in txt, "remove while B-REVOKE's timeout stands: BLOCKED, nothing changed")
        remove_tree(lv + "/proc/78")
        rc, txt = as_mode("remove", mode_remove, hv)
        ok(rc == 0 and "G-REMOVE PASS: 10 of 10" in txt and "REMOVE %s overwritten with zeros, 67 bytes" %
           SESSION_KEY in txt and "REMOVE /tmp/systemd-private-%s-l1-bot.service-Zz9 removed" % ("b" * 32) in txt and
           not os.path.lexists(lv + L1_ETC) and os.path.exists(lv + DROPINS[0][0]) and
           os.path.exists(lv + AUTHORIZED_KEYS), "remove under its own policy: the credentials overwritten, every "
                                                 "tree and file of L1 gone, the drop-ins and root's keys kept")
        rc, txt = as_mode("host", mode_host, "after", hv)
        ok(rc == 0 and "HOST after PASS: 14 of 14" in txt, "host after under its own policy: 14 of 14")
        rc, txt = as_mode("unkey", mode_unkey, hv)
        ok(rc == 0 and "G-UNKEY PASS" in txt and key_fingerprints(read_text(lv + AUTHORIZED_KEYS, "")) == [other_fp]
           and os.lstat(lv + AUTHORIZED_KEYS).st_mode & 0o7777 == 0o600,
           "unkey under its own policy: the Executor's key alone gone, another kept, 0600")
        rc, txt = as_mode("host", mode_host, "after", hv)
        ok(rc == 4 and failed(txt, "HOST after") == ["the Executor's key among root's authorized keys"],
           "host after once the key is gone: that condition alone fails")
        os.remove(lv + DROPINS[1][0])
        remove_tree(lv + "/var/tmp")
        rc, txt = as_mode("host", mode_host, "after", hv)
        ok(rc == 4 and failed(txt, "HOST after") == sorted(["the Executor's key among root's authorized keys",
                                                            "TZ-49's three drop-ins at their bytes, kept",
                                                            "no private temporary directory of the unit"]),
           "facts the host does not yield - a file, a directory - each failing its condition, none ending the read")
        put(lv + AUTHORIZED_KEYS + "x", b"", 0o600)
        os.remove(lv + AUTHORIZED_KEYS + "x")
        put(cp_ + ACCESS_KEY, b"-----BEGIN OPENSSH PRIVATE KEY-----\nAAAA\n-----END OPENSSH PRIVATE KEY-----\n",
            0o600)
        put(cp_ + ACCESS_PUB, (exec_line + "\n").encode(), 0o644)
        put(cp_ + SSH_CONFIG, cfg0.encode(), 0o600)
        put(cp_ + KNOWN_HOSTS, kh.encode(), 0o644)
        real_ssh = shutil.which("ssh", path="/usr/bin:/bin") or "/usr/bin/ssh"
        put(bindir + "/ssh", ("#!/bin/sh\nfor a in \"$@\"; do [ \"$a\" = -G ] && exec %s \"$@\"; done\n"
                              "[ -e %s/accept ] && exit 0\necho 'root@192.0.2.10: Permission denied (publickey).' >&2"
                              "\nexit 255\n" % (real_ssh, tmp)).encode(), 0o755)
        put(tmp + "/accept", b"", 0o644)
        rc, txt = as_mode("forget", _blocked, mode_forget, cp_, host_fp, root=cp_)
        ok(rc == "BLOCKED" and os.path.exists(cp_ + ACCESS_KEY) and "G-SHUT the live host refuses the Executor's key:"
                                                                    " FAIL (ssh exit 0)" in txt,
           "forget while the live host still takes the key: nothing changed")
        os.remove(tmp + "/accept")
        rc, txt = as_mode("forget", _blocked, mode_forget, cp_, other_fp, root=cp_)
        ok(rc == "BLOCKED" and os.path.exists(cp_ + ACCESS_KEY) and "the pinned host key is not among" in txt,
           "forget where the alias's pinned keys are not the live host's: nothing changed")
        rc, txt = as_mode("forget", mode_forget, cp_, host_fp, root=cp_)
        ok(rc == 0 and "G-FORGET PASS: 6 of 6" in txt and not os.path.lexists(cp_ + ACCESS_KEY) and
           not os.path.lexists(cp_ + ACCESS_PUB) and read_text(cp_ + SSH_CONFIG) == new_c and
           read_text(cp_ + KNOWN_HOSTS) == new_k and "192.0.2" not in txt and
           os.lstat(cp_ + SSH_CONFIG).st_mode & 0o7777 == 0o600 and
           os.lstat(cp_ + KNOWN_HOSTS).st_mode & 0o7777 == 0o644 and not os.path.lexists(cp_ + SSH_CONFIG + TMP_SUFFIX),
           "forget under its own policy: the key and its pair gone, the alias's block and pins removed, every other "
           "alias resolving as before, no address printed")
        rc, txt = as_mode("forget", _blocked, mode_forget, cp_, host_fp, root=cp_)
        ok(rc == "BLOCKED" and "no Host block of live-host" in txt, "forget a second time: nothing to remove, BLOCKED")
    finally:
        if os.path.lexists(tmp):
            remove_tree(tmp)
    ok(not os.path.lexists(tmp), "the self-test's tree removed")
    SELF_TMP[0] = None
    # TZ-51's instrument, loaded by its SHA-256 from the stage or from L1's record: no file is written from here on
    tz51, data = load_tz51(tz51_src)
    tz51.MODE[0] = TZ51_MODE
    src51 = data.decode("utf-8")
    ok(tz51.SESSION_KEY_FILE == SESSION_KEY and tz51.ACCOUNT_FILE == ACCOUNT and tz51.L1_ETC == L1_ETC and
       tz51.L1_VAR == L1_VAR and tz51.WORK == TZ51_WORK and tz51.LIVE_HOSTNAME == LIVE_HOSTNAME and
       tz51.LIVE_HOST_KEY == LIVE_HOST_KEY and tz51.EXECUTOR_KEY == EXECUTOR_KEY and tz51.CLOB_HOST == CLOB_HOST and
       tz51.RELAYER_HOST == RELAYER_HOST and tz51.SDK_VERSION == "0.20.0" and tz51.PAGE_URL == PAGE_URL and
       set(NET["key"]) <= set(tz51.NET[TZ51_MODE]) and TZ51_MODE in tz51.READS[tz51.SESSION_KEY_FILE] and
       TZ51_MODE in tz51.CLIENT_MODES and tz51.EXECS[TZ51_MODE] == EXECS["key"] and
       (tz51.READY_TRIES, tz51.READY_GAP_S, tz51.LINKS) == (30, 10, 3),
       "TZ-51's instrument at its SHA-256: its paths, hosts, client, page, identity and process this file's; its "
       "mode ready reads the session key and reaches the CLOB and the relayer")
    ok(all(f in src51 for f in TZ51_FORMATS), "TZ-51's revoke flow prints the lines revlog reads and writes revoked_at "
                                              "on its own PASS")
    got = [asyncio.run(acts_once(FakeK(a), None, "k", "w", "s", tz51.first_items)) for a in ([401], [[]])]
    ok(got == [("refused", 401), ("acts", 0)], "acts_once through TZ-51's own first_items, under TZ-51's mode ready")
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "room": (1, mode_room),
         "verify": (1, mode_verify), "forget": (0, mode_forget), "selftest": (0, mode_selftest),
         "host": (1, mode_host), "page": (0, mode_page), "revlog": (0, mode_revlog), "key": (1, mode_key),
         "inventory": (0, mode_inventory), "remove": (0, mode_remove), "unkey": (0, mode_unkey)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    capture = is_capture_host()
    assert mode not in CAPTURE_MODES or capture, "BLOCKED: %s runs on the capture host" % mode
    assert mode not in LIVE_MODES or not capture, "BLOCKED: %s runs on the live host" % mode
    want = WORK if capture else "/"
    assert os.getcwd() == want, "run from %s" % want
    MODE[0] = mode
    out("TZ-73 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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
