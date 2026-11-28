#!/usr/bin/env python3
"""TZ-58 - K1, the Kalshi host: the Vultr server in Stockholm reached from the capture host over SSH, root by key
alone under a guard, its journal bounded and its swap its own; Polymarket's and Kalshi's answers read from its address
over IPv4 alone before any key exists; an Ed25519 key born on the host, whose private half never leaves it, registered
by the Boss in his Kalshi account; Kalshi's authenticated reads; and one order's round trip at no cost - one contract
bid at 0.01, post-only, far under the market's best bid, read back and cancelled - beside a sports market's probe and
the stop's own path, every resting order of the account cancelled at once.

On the capture host, from /root/tz58-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-58, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside, before or
                      after B-SSH; after it G-SSH's K6, exit 4 on FAIL
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   section 9: the work tree's files into the forensic store; an earlier session's directory checked
On the Kalshi host, from /root/tz58-work, under its system python3:
    host LABEL FP     the host's facts, KH1 to KH5 and G-SPEC, before or after B-CONFIGURE; FP the ED25519 key the
                      capture host pinned under the alias; exit 1 BLOCKED on KH, 4 on G-SPEC's FAIL
    venues            G-PLACE, G-KALSHI and G-CLOCK, anonymously; exit 1 BLOCKED on any of them FAIL
    files             B-SSH's and B-CONFIGURE's files and both scripts into files/, from this file's constants
    sshd              G-SSH's K1 to K5 after B-SSH; exit 4 on FAIL
    verify            G-SWAP and G-LOG after B-CONFIGURE; exit 4 on FAIL
    keygen            G-KEYGEN: the Ed25519 key born in /etc/kalshi-bot, its public half printed, OpenSSL's reading of
                      both halves; exit 1 BLOCKED on FAIL
    keyid ID          the Key ID Kalshi gave the public half, into /etc/kalshi-bot/key-id
    auth              G-AUTH: Kalshi's authenticated reads; exit 1 BLOCKED on FAIL
    roundtrip         G-RT, G-SPORT and G-STOP; exit 4 where G-RT or G-STOP reads FAIL
On either host:
    selftest          every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi

IPv4 alone, in this process: every socket it opens is AF_INET, every name is resolved in AF_INET alone, and its audit
hook refuses an AF_INET6 socket and a lookup in any other family; it refuses as well every open and listing under a
capture's store or a unit's record or credentials. No mode prints an address of either host, the private
key, or more of the Key ID, an order's id or the account's user id than their first eight characters. Every order is
one contract, a bid of 0.01 on a market whose best bid is at least 0.10, post-only, good till cancelled and expiring by
itself 600 s after it is sent. The standard library alone, and OpenSSL's command line in keygen and selftest.

Written for CryptoTZ/TZ-58-kalshi-host.md. The TZ is the specification.
"""

import base64
import datetime
import email.utils
import gzip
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
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz58: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz58-kalshi-host.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-28-e"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 73, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-58-"
OWN_TZ = "CryptoTZ/TZ-58-kalshi-host.md"
BRANCH = "tz-58-kalshi-host"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz58-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
FILES = WORK + "/files"
RT_DIR = WORK + "/rt"
FORENSICS = "/root/btc-forensics"
KEYDIR = "/etc/kalshi-bot"
KEYFILE = KEYDIR + "/ed25519.key"
PUBFILE = KEYDIR + "/ed25519.pub"
IDFILE = KEYDIR + "/key-id"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot")
LIVE_HOSTNAME = "vs-2348"                  # the live host in Sofia, by its host name's first label (map section 6)
LIVE_HOST_KEY = ("ssh-ed25519", "SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
HOST_KEY_DIR = "/etc/ssh"
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
HEX_LONG = re.compile(r"(?:0x)?[0-9a-fA-F]{16,}")

UA = "btc-5m-twap-tz58"
GEO_HOST, GEO_PATH = "polymarket.com", "/api/geoblock"
K_HOST = "external-api.kalshi.com"          # Kalshi's recommended production host (its api_environments page)
K_PREFIX = "/trade-api/v2"
TIMEOUT_S, READ_MAX, BODY_MAX = 10, 16777216, 67108864
TRIES, TRY_GAP_S = 3, 30
PLACE_COUNTRY = "SE"                         # the place decided for K's bot (map section 7 item 207)
CLOCK_SKEW_MAX_S = 3
SPEC_MEM_MIN = 900000000                     # G-SPEC: nine tenths of the 1 GB sold
SPEC_DISK_MIN = 20000000000                  # ... and four fifths of the 25 GB

GAP_S, BALANCE_GAP_S = 0.25, 1.1             # at most 4 requests a second; the balance's own bucket, 1 a second
READS, READ_GAP_S = 30, 1.0                  # an order read back, or read gone: at most 30 reads 1 s apart
TRADING_READS, TRADING_WAIT_S = 30, 60
RETRY_429, RETRY_WAIT_S = 3, 2.0
LIST_PAGES_MAX, LIST_LIMIT, SERIES_MAX = 5, 1000, 300   # class S: the listing's pages, and the series read
W_SERIES_MAX = 100                           # class W: the series whose open markets are read, at most
CLOSE_MIN_S, CLOSE_MAX_S = 7200, 259200      # markets closing from 2 h on; class S's listing to 3 days ahead
BID_MIN = Fr(1, 10)
ORDER_PRICE, ORDER_COUNT, ORDER_TTL_S = "0.0100", "1", 600
W_CATEGORIES = ("Climate and Weather", "Economics", "Financials")
S_CATEGORY = "Sports"
FEE_TYPE = "quadratic"                       # no maker fee: a fill of the order would cost 0.01 and no fee
KEY_NAME = "k1-stockholm"

SWAPPINESS = 10
SWAP_NEW, SWAP_NEW_BYTES = "/swapfile", 1073741824
JOURNALD_DROPIN = "/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf"
SYSCTL_DROPIN = "/etc/sysctl.d/zz-btc-5m-twap-swap.conf"
SSHD_DROPIN = "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"
JOURNALD_TEXT = ("# btc-5m-twap, TZ-58: the Kalshi host's system journal, bounded. Installed byte for byte as\n"
                 "# /etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf from research/tz58-kalshi-host.py;\n"
                 "# named to sort after every other drop-in, so its values win. Sizes in units of 1,024 bytes.\n"
                 "[Journal]\n"
                 "Storage=persistent\n"
                 "SystemMaxUse=512M\n"
                 "SystemKeepFree=2G\n"
                 "SystemMaxFileSize=64M\n"
                 "RuntimeMaxUse=64M\n"
                 "ForwardToSyslog=no\n")
SYSCTL_TEXT = ("# btc-5m-twap, TZ-58: the Kalshi host swaps only under memory pressure. Installed byte for byte as\n"
               "# /etc/sysctl.d/zz-btc-5m-twap-swap.conf from research/tz58-kalshi-host.py; named to sort last.\n"
               "vm.swappiness = 10\n")
SSHD_TEXT = ("# btc-5m-twap, TZ-58: root by key alone on the Kalshi host. Installed byte for byte as\n"
             "# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz58-kalshi-host.py; named to sort\n"
             "# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n"
             "PasswordAuthentication no\n"
             "KbdInteractiveAuthentication no\n"
             "PermitRootLogin prohibit-password\n")
JOURNALD_SHA256 = "ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97"
SYSCTL_SHA256 = "fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37"
SSHD_SHA256 = "2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9"
BSSH_TEXT = r"""# B-SSH, TZ-58 section 0.7: root by key alone on the Kalshi host, under a guard.
# Written by research/tz58-kalshi-host.py files; run on the Kalshi host as bash /root/tz58-work/files/b-ssh.sh.
# Every step is gated on the one before it.
cd /root/tz58-work || exit 1
{
  date -u +%FT%T.%NZ
  D=/etc/ssh/sshd_config.d/00-btc-5m-twap.conf
  ls -la /etc/ssh/sshd_config.d
  grep -nE '^[[:space:]]*(Include|PermitRootLogin|PasswordAuthentication|KbdInteractiveAuthentication)[[:space:]]' \
    /etc/ssh/sshd_config
  test ! -e "$D" &&
    printf '%s  %s\n' 2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9 files/sshd.conf |
      sha256sum -c --strict - &&
    systemd-run --quiet --collect --unit=tz58-ssh-revert --on-active=300 --timer-property=AccuracySec=1s \
      /bin/sh -c "rm -f $D; systemctl reload ssh.service" &&
    echo "guard armed: 300 s from now the drop-in is removed and sshd reloaded, unless a new connection stops it" &&
    install -m 0644 files/sshd.conf "$D" &&
    sshd -t &&
    { ! systemctl is-active --quiet ssh.service || systemctl reload ssh.service; } &&
    sshd -T > sshd-T.txt &&
    grep -E '^(port|permitrootlogin|pubkeyauthentication|passwordauthentication|kbdinteractiveauthentication) ' \
      sshd-T.txt &&
    grep -qx 'passwordauthentication no' sshd-T.txt &&
    grep -qx 'kbdinteractiveauthentication no' sshd-T.txt &&
    grep -qx 'pubkeyauthentication yes' sshd-T.txt
  r=$?
  if [ "$r" != 0 ] && systemctl is-active --quiet tz58-ssh-revert.timer; then
    rm -f "$D"
    systemctl reload ssh.service
    systemctl stop tz58-ssh-revert.timer
    echo "reverted at once: the drop-in removed, sshd reloaded, the guard stopped"
  fi
  echo "B-SSH exit=$r"
} >> logs/43-B-SSH.log 2>&1
tail -n 30 logs/43-B-SSH.log
"""
BCONF_TEXT = r"""# B-CONFIGURE, TZ-58 section 3.4: the journal bounded, rsyslog off, the host's own swap, swappiness 10.
# Written by research/tz58-kalshi-host.py files; run on the Kalshi host: bash /root/tz58-work/files/b-configure.sh.
# Every step is gated on the one before it; what the host carries is printed before anything is added.
cd /root/tz58-work || exit 1
{
  date -u +%FT%T.%NZ
  J=/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf
  C=/etc/sysctl.d/zz-btc-5m-twap-swap.conf
  ls -la /etc/systemd/journald.conf.d /etc/sysctl.d 2>&1
  cat /proc/swaps
  grep -nE '^[[:space:]]*[^#[:space:]]+[[:space:]]+[^[:space:]]+[[:space:]]+swap[[:space:]]' /etc/fstab
  { printf '%s  %s\n' ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97 files/journald.conf
    printf '%s  %s\n' fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37 files/sysctl.conf
  } | sha256sum -c --strict - &&
    test ! -e "$J" && test ! -e "$C" &&
    install -d -m 0755 /etc/systemd/journald.conf.d &&
    install -m 0644 files/journald.conf "$J" &&
    install -m 0644 files/sysctl.conf "$C" &&
    systemctl restart systemd-journald.service &&
    sysctl -p "$C"
  r1=$?
  echo "files exit=$r1"
  r2=1
  if [ "$r1" = 0 ]; then
    if [ "$(systemctl show -p LoadState --value rsyslog.service)" = loaded ]; then
      systemctl disable --now rsyslog.service && systemctl stop syslog.socket
      r2=$?
    else
      echo "rsyslog not installed"
      r2=0
    fi
  fi
  echo "rsyslog exit=$r2"
  r3=1
  if [ "$r2" = 0 ]; then
    n=$(awk 'NR > 1' /proc/swaps | wc -l)
    if [ "$n" -ge 1 ]; then
      r3=0
      for f in $(awk 'NR > 1 && $2 == "file" {print $1}' /proc/swaps); do
        ls -l "$f"
        { [ "$(stat -c %a:%u "$f")" = 600:0 ] || { chown root:root "$f" && chmod 0600 "$f"; }; } || r3=1
        ls -l "$f"
      done
      echo "swap adopted: $n active"
    else
      test ! -e /swapfile &&
        fallocate -l 1073741824 /swapfile && chmod 0600 /swapfile && mkswap /swapfile && swapon /swapfile &&
        printf '/swapfile none swap sw 0 0\n' >> /etc/fstab && ls -l /swapfile
      r3=$?
      echo "swap made: /swapfile"
    fi
    cat /proc/swaps
  fi
  echo "swap exit=$r3"
  [ "$r1$r2$r3" = 000 ]
  echo "B-CONFIGURE exit=$?"
} >> logs/60-B-CONFIGURE.log 2>&1
tail -n 40 logs/60-B-CONFIGURE.log
"""
BSSH_SHA256 = "1fd890f1b1fd1043379dcae85825e639c8f8cd9526dc4d32b6d23b985c6907fb"
BCONF_SHA256 = "ccf95200cab74590ef95a50abaffe734c294ae27d7148ccf377c73d5e0446c12"
SSHD_IN_FORCE = (("passwordauthentication", "no"), ("kbdinteractiveauthentication", "no"),
                 ("permitrootlogin", "without-password"), ("pubkeyauthentication", "yes"))
#   sshd -T prints prohibit-password as without-password: the first name OpenSSH 9.6's table holds for the value
METHODS_ONLY = ["publickey"]
JOURNAL_MAX_USE = 536870912                 # SystemMaxUse=512M, as journald's own MAX_USE field carries it
JOURNAL_KEEP_FREE = 2147483648              # SystemKeepFree=2G, DISK_KEEP_FREE
USAGE_ID = "ec387f577b844b8fa948f33cad9a75e6"   # journald's usage message, SD_MESSAGE_JOURNAL_USAGE in systemd 255

STREAM_FLOOR = 7300000000    # research/tz33-reward-book-capture.py line 190
PEAK = 445535636             # fourteen slots of 31,823,974 bytes (TZ-46; map section 6)
CAPTURE_FLOOR = STREAM_FLOOR + PEAK + 50000000                     # 7,795,535,636 bytes available on /var/lib
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
KH_WORK_MAX = 100000000
KH_FLOOR = JOURNAL_KEEP_FREE + SWAP_NEW_BYTES + KH_WORK_MAX        # 3,321,225,472 bytes available on /
PEAK_BOUND = 48000000        # bytes: above every peak of this file's modes in the Architect's runs (TZ-58 section 0.4)
MEM_FLOOR = 115104000        # MemAvailable at a mode's start: 2 x ceil(PEAK_BOUND x 1.199)
MEM_READS, MEM_WAIT_S = 5, 60
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}
SETTING_RE = re.compile(r"([A-Za-z]+)=(.*)")
HEADER_RE = re.compile(r"# (/[^ ]+)")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
RTF_UP, RTF_REJECT = 0x0001, 0x0200

# ---- the audit hook: TZ-58 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"venues": (GEO_HOST, K_HOST), "auth": (K_HOST,), "roundtrip": (K_HOST,)}
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "host": ("systemctl", "timedatectl", "sshd", "systemd-analyze", "ss", "apt-config", "ufw"),
         "venues": ("timedatectl",), "sshd": ("sshd",), "verify": ("systemctl", "systemd-analyze", "journalctl"),
         "keygen": ("openssl",), "selftest": ("openssl",)}
SIGNING = ("keygen", "auth", "roundtrip")
KEY_WRITERS = ("keygen", "keyid")
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
LISTINGS = ("os.listdir", "os.scandir")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen") + CHANGE_EVENTS \
    + LISTINGS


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


def _write_ok(mode, p, exclusive):
    if _under(p, WORK):
        return True
    if mode in KEY_WRITERS and _under(p, KEYDIR):
        return True
    return mode == "reclaim" and _under(p, FORENSICS) and exclusive


def policy(mode, event, args):
    """None where TZ-58 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in LISTINGS:
        p = _path(args[0]) if args else None
        if p is not None and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or a unit's own tree"
        return None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, False):
                return "%s of %s" % (event, p)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None:
            return None
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or a unit's own tree"
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if p == KEYFILE and mode not in SIGNING:
            return "the private key opened in mode %s" % mode
        if _writing(wmode, flags) and not _write_ok(mode, p, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0]) if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers --------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def record(kind, obj):
    out("RECORD %s %s" % (kind, json.dumps(obj, sort_keys=True, separators=(",", ":"))))


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 20):
    h, n = hashlib.sha256(), 0
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def meminfo(text):
    """The fields of /proc/meminfo in bytes. Pure."""
    found = {}
    for line in text.split("\n"):
        f = line.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            found[f[0][:-1]] = int(f[1]) * (1024 if len(f) > 2 and f[2] == "kB" else 1)
    return found


def mem_available():
    return meminfo(read_text("/proc/meminfo", ""))["MemAvailable"]


def fs_bytes(path):
    st = os.statvfs(path)
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def floors(disk, disk_floor, read=mem_available, sleep=time.sleep, statf=fs_bytes):
    """At a mode's start: MemAvailable read up to five times 60 s apart, the first at or above MEM_FLOOR passing;
    the available bytes of `disk` at or above disk_floor."""
    for k in range(1, MEM_READS + 1):
        m = read()
        out("MemAvailable read %d: %d bytes, floor %d" % (k, m, MEM_FLOOR))
        if m >= MEM_FLOOR:
            break
        assert k < MEM_READS, "BLOCKED: MemAvailable below %d at %d reads" % (MEM_FLOOR, MEM_READS)
        sleep(MEM_WAIT_S)
    avail = statf(disk)[1]
    out("available on %s: %d bytes, floor %d" % (disk, avail, disk_floor))
    assert avail >= disk_floor, "BLOCKED: %d bytes available on %s, below %d" % (avail, disk, disk_floor)
    return avail


def run(argv, timeout=20, stdin=None):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, input=stdin,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def try_run(argv, timeout=20):
    """run, with (None, "", the error) where the command is not installed."""
    try:
        return run(argv, timeout)
    except FileNotFoundError as exc:
        return None, "", str(exc)


def show(unit, props):
    args = ["systemctl", "show", unit]
    for p in props:
        args += ["-p", p]
    rc, so, se = run(args)
    assert rc == 0, "systemctl show %s: %s" % (unit, se.strip())
    return dict(ln.split("=", 1) for ln in so.split("\n") if "=" in ln)


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def first_label(name):
    return (name or "").strip().split(".")[0]


def write_excl(path, data, perm):
    """A new file of `data`, created exclusively with `perm`, flushed to disk."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, perm)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(path, perm)


def stat_of(path):
    """(regular, size, mode, uid) of a file, or None. Pure of the file system's answer."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def mask(s):
    """An identifier's first eight characters - never more of a Key ID, an order's id or a user's id. Pure."""
    s = "" if s is None else str(s)
    return s[:8] + "..." if len(s) > 8 else s


def said(doc):
    """The venue's own words in an error reply - its code, message and details - each UUID and long hexadecimal
    string masked to its first eight characters. Pure."""
    if isinstance(doc, dict) and isinstance(doc.get("error"), dict):
        doc = doc["error"]
    if not isinstance(doc, dict):
        return json.dumps(str(doc)[:300])
    text = json.dumps({k: doc.get(k) for k in ("code", "message", "details") if k in doc}, sort_keys=True)
    text = UUID_ANY.sub(lambda m: m.group(0)[:8] + "...", text)
    return HEX_LONG.sub(lambda m: m.group(0)[:8] + "...", text)

# ---- Ed25519, RFC 8032 section 5.1: the one implementation this file signs with -------------------------------------

ED_P = 2 ** 255 - 19
ED_L = 2 ** 252 + 27742317777372353535851937790883648493
ED_D = -121665 * pow(121666, ED_P - 2, ED_P) % ED_P
ED_I = pow(2, (ED_P - 1) // 4, ED_P)


def _ed_x(y, sign):
    if y >= ED_P:
        return None
    x2 = (y * y - 1) * pow(ED_D * y * y + 1, ED_P - 2, ED_P) % ED_P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (ED_P + 3) // 8, ED_P)
    if (x * x - x2) % ED_P:
        x = x * ED_I % ED_P
    if (x * x - x2) % ED_P:
        return None
    return ED_P - x if (x & 1) != sign else x


ED_GY = 4 * pow(5, ED_P - 2, ED_P) % ED_P
ED_GX = _ed_x(ED_GY, 0)
ED_G = (ED_GX, ED_GY, 1, ED_GX * ED_GY % ED_P)


def _ed_add(a, b):
    p = ED_P
    t1 = (a[1] - a[0]) * (b[1] - b[0]) % p
    t2 = (a[1] + a[0]) * (b[1] + b[0]) % p
    t3 = 2 * a[3] * b[3] * ED_D % p
    t4 = 2 * a[2] * b[2] % p
    e, f, g, h = t2 - t1, t4 - t3, t4 + t3, t2 + t1
    return (e * f % p, g * h % p, f * g % p, e * h % p)


def _ed_mul(s, pt):
    q = (0, 1, 1, 0)
    while s > 0:
        if s & 1:
            q = _ed_add(q, pt)
        pt = _ed_add(pt, pt)
        s >>= 1
    return q


def _ed_enc(pt):
    zi = pow(pt[2], ED_P - 2, ED_P)
    x, y = pt[0] * zi % ED_P, pt[1] * zi % ED_P
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def _ed_dec(s):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, "little")
    sign, y = y >> 255, y & ((1 << 255) - 1)
    x = _ed_x(y, sign)
    return None if x is None else (x, y, 1, x * y % ED_P)


def _ed_expand(seed):
    assert isinstance(seed, bytes) and len(seed) == 32, "an Ed25519 seed is 32 bytes"
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed_public(seed):
    return _ed_enc(_ed_mul(_ed_expand(seed)[0], ED_G))


def ed_sign(seed, msg):
    a, prefix = _ed_expand(seed)
    pub = _ed_enc(_ed_mul(a, ED_G))
    r = int.from_bytes(hashlib.sha512(prefix + msg).digest(), "little") % ED_L
    rs = _ed_enc(_ed_mul(r, ED_G))
    k = int.from_bytes(hashlib.sha512(rs + pub + msg).digest(), "little") % ED_L
    return rs + ((r + k * a) % ED_L).to_bytes(32, "little")


def ed_verify(pub, msg, sig):
    if len(sig) != 64:
        return False
    a, r = _ed_dec(pub), _ed_dec(sig[:32])
    s = int.from_bytes(sig[32:], "little")
    if a is None or r is None or s >= ED_L:
        return False
    k = int.from_bytes(hashlib.sha512(sig[:32] + pub + msg).digest(), "little") % ED_L
    lhs, rhs = _ed_mul(s, ED_G), _ed_add(r, _ed_mul(k, a))
    return (lhs[0] * rhs[2] - rhs[0] * lhs[2]) % ED_P == 0 and (lhs[1] * rhs[2] - rhs[1] * lhs[2]) % ED_P == 0


PKCS8_PREFIX = bytes.fromhex("302e020100300506032b657004220420")   # RFC 8410: an Ed25519 private key, PKCS#8
SPKI_PREFIX = bytes.fromhex("302a300506032b6570032100")            # RFC 8410: its public key, SubjectPublicKeyInfo


def pem(label, der):
    b = base64.b64encode(der).decode("ascii")
    return "-----BEGIN %s-----\n%s\n-----END %s-----\n" % (label, "\n".join(b[i:i + 64] for i in range(0, len(b), 64)),
                                                         label)


def unpem(text, label):
    lines = text.strip().split("\n")
    assert lines[0] == "-----BEGIN %s-----" % label and lines[-1] == "-----END %s-----" % label, "not a %s" % label
    return base64.b64decode("".join(lines[1:-1]), validate=True)


def private_pem(seed):
    return pem("PRIVATE KEY", PKCS8_PREFIX + seed)


def public_pem(pub):
    return pem("PUBLIC KEY", SPKI_PREFIX + pub)


def seed_of(text):
    der = unpem(text, "PRIVATE KEY")
    assert len(der) == 48 and der[:16] == PKCS8_PREFIX, "not an Ed25519 private key"
    return der[16:]


def pre_sign(ts_ms, method, path_qs):
    """Kalshi's pre-sign text: the timestamp in milliseconds, the method and the path without its query - the full
    path, /trade-api/v2 included (its api_keys page). Pure."""
    return ("%s%s%s" % (ts_ms, method, path_qs.split("?", 1)[0])).encode("ascii")

# ---- the network: IPv4 alone, every request with this TZ's agent ----------------------------------------------------


def resolve4(host):
    infos = socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)
    addrs = [i[4][0] for i in infos if i[0] == socket.AF_INET]
    assert addrs, "no IPv4 address for %s" % host
    RESOLVED.update(addrs)
    return addrs[0]


class Conn4(http.client.HTTPSConnection):
    """An HTTPS connection over a socket of AF_INET this process opens itself to an address it resolved."""

    source = None

    def connect(self):
        addr = resolve4(self.host)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        try:
            sock.connect((addr, self.port))
            self.source = sock.getsockname()[0]
            self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
        except BaseException:
            sock.close()
            raise


def https(method, host, path_qs, headers, body=None, timeout=TIMEOUT_S):
    """One request over a new IPv4 connection: (status, headers, body, the connection's source address, ms)."""
    COUNTS["requests"] += 1
    conn = Conn4(host, 443, timeout=timeout, context=ssl.create_default_context())
    t0 = time.perf_counter_ns()
    try:
        conn.request(method, path_qs, body=body, headers=dict(headers))
        resp = conn.getresponse()
        data = resp.read(READ_MAX + 1)
        assert len(data) <= READ_MAX, "a reply above %d bytes" % READ_MAX
        hdrs = {k.lower(): v for k, v in resp.getheaders()}
        if hdrs.get("content-encoding") == "gzip":
            data = gzip.decompress(data)
            assert len(data) <= BODY_MAX, "a reply above %d bytes uncompressed" % BODY_MAX
        return resp.status, hdrs, data, conn.source, (time.perf_counter_ns() - t0) // 1000000
    finally:
        conn.close()


def err_of(exc):
    e = getattr(exc, "errno", None)
    return "%s errno %s: %s" % (type(exc).__name__, e, os.strerror(e) if isinstance(e, int) else str(exc)[:200])


def json_of(data):
    try:
        return json.loads(data.decode("utf-8")) if data else None
    except (UnicodeDecodeError, ValueError):
        return None


class Reply:
    def __init__(self, status, headers, doc, ms, err=None):
        self.status, self.headers, self.doc, self.ms, self.err = status, headers, doc, ms, err


class Kalshi:
    """Kalshi's Trade API through `transport`: requests paced at least GAP_S apart and the balance BALANCE_GAP_S
    apart, signed with the Ed25519 key where `signed`, a refusal of 429 retried, never a write's unknown outcome."""

    def __init__(self, transport, key_id=None, seed=None, clock=time.time, sleep=time.sleep, mono=time.monotonic):
        self.transport, self.key_id, self.seed = transport, key_id, seed
        self.clock, self.sleep, self.mono = clock, sleep, mono
        self.last, self.last_balance, self.n = None, None, 0

    def _pace(self, path):
        now = self.mono()
        if self.last is not None and now - self.last < GAP_S:
            self.sleep(GAP_S - (now - self.last))
        if path == "/portfolio/balance":
            now = self.mono()
            if self.last_balance is not None and now - self.last_balance < BALANCE_GAP_S:
                self.sleep(BALANCE_GAP_S - (now - self.last_balance))
            self.last_balance = self.mono()
        self.last = self.mono()

    def call(self, method, path, query=None, body=None, signed=True):
        full = K_PREFIX + path
        qs = full + ("?" + urllib.parse.urlencode(query) if query else "")
        raw = None if body is None else json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        for k in range(1, RETRY_429 + 2):
            self._pace(path)
            hdrs = [("User-Agent", UA), ("Accept", "application/json"), ("Accept-Encoding", "gzip")]
            if raw is not None:
                hdrs.append(("Content-Type", "application/json"))
            if signed:
                assert self.key_id and self.seed, "a signed call without a key"
                ts = str(int(self.clock() * 1000))
                sig = base64.b64encode(ed_sign(self.seed, pre_sign(ts, method, qs))).decode("ascii")
                hdrs += [("KALSHI-ACCESS-KEY", self.key_id), ("KALSHI-ACCESS-TIMESTAMP", ts),
                         ("KALSHI-ACCESS-SIGNATURE", sig)]
            self.n += 1
            try:
                status, h, data, _src, ms = self.transport(method, K_HOST, qs, hdrs, raw)
            except (OSError, http.client.HTTPException, ssl.SSLError) as exc:
                return Reply(0, {}, None, None, err_of(exc))
            if status != 429 or k > RETRY_429:
                return Reply(status, h, json_of(data), ms)
            self.sleep(RETRY_WAIT_S)
        raise AssertionError("unreachable")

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


def os_release(text):
    found = {}
    for ln in text.split("\n"):
        if "=" in ln and not ln.startswith("#"):
            k, v = ln.split("=", 1)
            found[k.strip()] = v.strip().strip('"')
    return found


def key_fingerprints(text):
    """(type, SHA256 fingerprint in ssh-keygen's form) of every key line of an authorized_keys or *.pub text. Pure."""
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


def kh_gate(label, osrel, pyver, capture_paths, keys, pinned):
    """KH1 to KH5: the Kalshi host by what a read of it prints. Pure."""
    checks = {"KH1 Ubuntu 24.04": osrel.get("ID") == "ubuntu" and osrel.get("VERSION_ID") == "24.04",
              "KH2 Python 3.12": pyver.startswith("3.12."),
              "KH3 not the capture host": not any(capture_paths),
              "KH4 not the live host in Sofia": label != LIVE_HOSTNAME and LIVE_HOST_KEY not in keys,
              "KH5 the key pinned under %s is this host's own" % ALIAS: ("ssh-ed25519", pinned) in keys}
    return all(checks.values()), checks


def spec_reading(mem_total, disk_total):
    checks = {"memory at least %d" % SPEC_MEM_MIN: mem_total >= SPEC_MEM_MIN,
              "root file system at least %d" % SPEC_DISK_MIN: disk_total >= SPEC_DISK_MIN}
    return all(checks.values()), checks


def geo_fields(doc, own):
    """What may be printed of Polymarket's geoblock reply: blocked, country, region, its keys' names and whether the
    address it saw is this connection's own - never the address. Pure."""
    if not isinstance(doc, dict):
        return None
    return {"blocked": doc.get("blocked"), "country": doc.get("country"), "region": doc.get("region"),
            "keys": sorted(str(k) for k in doc), "own address": own is not None and doc.get("ip") == own}


def geo_reading(status, doc, own):
    """G-PLACE's reading of one geoblock read: UNREAD unless a 200 whose blocked is a boolean and whose country is
    two capital letters; OTHER ADDRESS where the venue saw another address than the connection's own; PASS where
    the country is Sweden; ELSEWHERE otherwise. Pure."""
    f = geo_fields(doc, own)
    if status != 200 or f is None or not isinstance(f["blocked"], bool) \
            or not (isinstance(f["country"], str) and re.fullmatch(r"[A-Z]{2}", f["country"])):
        return "UNREAD"
    if not f["own address"]:
        return "OTHER ADDRESS"
    return "PASS" if f["country"] == PLACE_COUNTRY else "ELSEWHERE"


def kalshi_public_reading(status_reply, markets_reply):
    """G-KALSHI: the exchange's status and one page of its markets, each a 200 of the shape Kalshi's OpenAPI gives.
    Pure."""
    s, m = status_reply, markets_reply
    checks = {"exchange status 200, exchange_active and trading_active booleans":
                  s.status == 200 and isinstance(s.doc, dict) and isinstance(s.doc.get("exchange_active"), bool)
                  and isinstance(s.doc.get("trading_active"), bool),
              "markets 200, a list of markets": m.status == 200 and isinstance(m.doc, dict)
                  and isinstance(m.doc.get("markets"), list)}
    return all(checks.values()), checks


def date_skew(date_header, t_recv):
    """The host's clock less the venue's Date header at receipt, in seconds; None where the header is unreadable.
    The header has a resolution of one second. Pure."""
    try:
        dt = email.utils.parsedate_to_datetime(date_header)
    except (TypeError, ValueError, IndexError):
        return None
    if dt is None or dt.tzinfo is None:
        return None
    return t_recv - dt.timestamp()


def clock_reading(ntp_sync, skews):
    checks = {"NTPSynchronized yes": ntp_sync == "yes",
              "every skew read, each at most %d s" % CLOCK_SKEW_MAX_S:
                  bool(skews) and all(s is not None and abs(s) <= CLOCK_SKEW_MAX_S for s in skews)}
    return all(checks.values()), checks


def sshd_effective(text):
    found = {}
    for ln in text.split("\n"):
        f = ln.strip().split(None, 1)
        if len(f) == 2:
            found[f[0].lower()] = f[1].strip()
    return found


def ssh_reading(dropin, effective):
    """G-SSH's K1 to K5 on the Kalshi host: `dropin` the drop-in's (SHA-256, mode) or None. Pure."""
    checks = {"K1 the sshd drop-in": dropin == (SSHD_SHA256, 0o644)}
    for i, (k, v) in enumerate(SSHD_IN_FORCE, 2):
        checks["K%d %s %s" % (i, k, v)] = effective.get(k) == v
    return all(checks.values()), checks


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text)))


def proc_swaps(text):
    rows = []
    for ln in text.split("\n")[1:]:
        f = ln.split()
        if len(f) >= 5 and f[2].isdigit() and f[3].isdigit():
            rows.append((f[0], f[1], int(f[2]), int(f[3])))
    return rows


def fstab_active(text):
    return [tuple(ln.split()) for ln in text.split("\n") if ln.strip() and not ln.lstrip().startswith("#")]


def swap_reading(swaps, stats, fstab_rows, swap_total, swappiness, sysctl):
    """G-SWAP's six checks on the swap the host carries, adopted or made: `stats` each swap file's stat_of. Pure."""
    files = [s for s in swaps if s[1] == "file"]
    checks = {"S1 at least one active swap": len(swaps) >= 1,
              "S2 every swap file regular, 0600, root's": all(
                  stats.get(s[0]) is not None and stats[s[0]][0] and stats[s[0]][2:] == (0o600, 0) for s in files),
              "S3 every swap file one fstab line of swap": all(
                  len([r for r in fstab_rows if r[:1] == (s[0],) and r[2:3] == ("swap",)]) == 1 for s in files),
              "S4 SwapTotal their sum": swap_total == sum(s[2] for s in swaps) * 1024,
              "S5 vm.swappiness %d" % SWAPPINESS: swappiness == SWAPPINESS,
              "S6 the sysctl file": sysctl == (SYSCTL_SHA256, 0o644)}
    return all(checks.values()), checks


def journal_usage(text, pid):
    found = None
    for ln in text.split("\n"):
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        if isinstance(e, dict) and e.get("MESSAGE_ID") == USAGE_ID and e.get("JOURNAL_NAME") == "System Journal" \
                and e.get("_PID") == str(pid):
            try:
                found = {"realtime_us": int(e["__REALTIME_TIMESTAMP"]), "max_use": int(e["MAX_USE"]),
                         "keep_free": int(e["DISK_KEEP_FREE"]), "message": e.get("MESSAGE")}
            except (KeyError, TypeError, ValueError):
                continue
    return found


def settings(text):
    return [tuple(m.groups()) for m in (SETTING_RE.fullmatch(ln.strip()) for ln in text.split("\n")) if m]


def effective_config(text):
    found, current = {}, None
    for ln in text.split("\n"):
        m = HEADER_RE.fullmatch(ln.rstrip())
        if m:
            current = m.group(1)
            continue
        m = SETTING_RE.fullmatch(ln.strip())
        if m:
            found[m.group(1)] = (m.group(2), current)
    return found


def log_reading(dropin, dropin_mtime_us, usage, rsyslog, sock, effective):
    """G-LOG's five checks. Pure."""
    off = (rsyslog.get("LoadState") == "not-found" or (
        rsyslog.get("ActiveState") == "inactive" and rsyslog.get("UnitFileState") in ("disabled", "masked"))) \
        and (sock.get("LoadState") == "not-found" or sock.get("ActiveState") == "inactive")
    checks = {"G1 the journald file": dropin == (JOURNALD_SHA256, 0o644),
              "G2 the running journald started after it": usage is not None and dropin_mtime_us is not None
                  and usage["realtime_us"] >= dropin_mtime_us,
              "G3 journald's own MAX_USE %d and DISK_KEEP_FREE %d" % (JOURNAL_MAX_USE, JOURNAL_KEEP_FREE):
                  usage is not None and usage["max_use"] == JOURNAL_MAX_USE and usage["keep_free"] == JOURNAL_KEEP_FREE,
              "G4 rsyslog and its socket off": off,
              "G5 every key of the journald file in force from it": all(
                  effective.get(k) == (v, JOURNALD_DROPIN) for k, v in settings(JOURNALD_TEXT))}
    return all(checks.values()), checks


def v6_state(if_inet6, routes):
    """IPv6's state from the kernel's own tables, never an address: global addresses by count, default routes by
    count and those usable. Pure."""
    glob = [f for f in (ln.split() for ln in if_inet6.split("\n")) if len(f) >= 6 and f[3] == "00"]
    dflt = [f for f in (ln.split() for ln in routes.split("\n"))
            if len(f) >= 10 and f[0] == "0" * 32 and f[1] == "00" and re.fullmatch(r"[0-9a-fA-F]{8}", f[8])]
    usable = [f for f in dflt if int(f[8], 16) & RTF_UP and not int(f[8], 16) & RTF_REJECT]
    return {"global addresses": len(glob), "default routes": len(dflt), "usable": len(usable)}


def addr_class(a):
    """The class of a listening address as `ss` prints it: any, loopback or other - never the address. Pure."""
    a = a.strip("[]")
    if a in ("*", "0.0.0.0", "::"):
        return "any"
    if a.startswith("127.") or a == "::1" or a.startswith("::ffff:127."):
        return "loopback"
    return "other"


def listening(text):
    """`ss -H -ltnup`: (proto, class, port, process) of every listening socket. Pure."""
    rows = []
    for ln in text.split("\n"):
        f = ln.split()
        if len(f) < 5 or ":" not in f[4]:
            continue
        a, port = f[4].rsplit(":", 1)
        a = a.split("%", 1)[0]
        proc = re.search(r'users:\(\("([^"]+)"', ln)
        rows.append((f[0], addr_class(a), port, proc.group(1) if proc else "-"))
    return sorted(set(rows))


def fr(x):
    """A fixed-point dollar or count string as a Fraction; None where it is not one. Pure."""
    if not isinstance(x, str) or not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", x):
        return None
    return Fr(x)


def iso_epoch(s):
    try:
        return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except (AttributeError, ValueError):
        return None


def admits(ranges, price):
    """Whether a market's price_ranges hold `price` on their tick grid. Pure."""
    for r in ranges or ():
        a, b, step = fr(r.get("start")), fr(r.get("end")), fr(r.get("step"))
        if None not in (a, b, step) and step > 0 and a <= price <= b and (price - a) % step == 0:
            return True
    return False


def market_ok(m, now):
    """A market an order of this TZ may rest on: binary, active, on exchange index 0, 0.01 on its tick grid, its best
    bid at least 0.10 under a higher best ask, and closing at least two hours from now. Pure."""
    bid, ask, close = fr(m.get("yes_bid_dollars")), fr(m.get("yes_ask_dollars")), iso_epoch(m.get("close_time"))
    return (m.get("market_type") == "binary" and m.get("status") == "active" and m.get("exchange_index") == 0
            and admits(m.get("price_ranges"), Fr(ORDER_PRICE)) and bid is not None and ask is not None
            and bid >= BID_MIN and ask > bid and close is not None and close >= now + CLOSE_MIN_S
            and isinstance(m.get("event_ticker"), str) and isinstance(m.get("ticker"), str))


def series_class(s):
    """W: a series of weather, economics or finance with no maker fee - no location attestation, exchange index 0;
    S: a sports series with no maker fee; None otherwise. Pure."""
    if not isinstance(s, dict) or s.get("fee_type") != FEE_TYPE:
        return None
    if s.get("category") in W_CATEGORIES:
        return "W"
    return "S" if s.get("category") == S_CATEGORY else None


def ranked_w(series, category):
    """The series of class W whose primary category is `category`, by the volume traded in them as a number, largest
    first, then by ticker. Pure."""
    keep = [s for s in series or () if isinstance(s, dict) and s.get("category") == category
            and series_class(s) == "W" and isinstance(s.get("ticker"), str)]
    return sorted(keep, key=lambda s: (-(fr(s.get("volume_fp")) or 0), s["ticker"]))


def select_w(series_of_category, markets_of, now):
    """The first market of class W: category by category in W_CATEGORIES' order, series by series as ranked_w ranks
    them, market by market in Kalshi's order of a series' open markets; the markets of at most W_SERIES_MAX series
    read. Pure but for its two arguments."""
    counts = {"categories": 0, "series": 0, "read": 0, "markets": 0}
    for category in W_CATEGORIES:
        counts["categories"] += 1
        ranked = ranked_w(series_of_category(category), category)
        counts["series"] += len(ranked)
        for s in ranked:
            if counts["read"] >= W_SERIES_MAX:
                return None, counts
            counts["read"] += 1
            for m in markets_of(s["ticker"]):
                counts["markets"] += 1
                if market_ok(m, now):
                    return (m, s), counts
    return None, counts


def select_s(pages, series_of, now):
    """The first market of class S in the listing's order: `pages` yields the listing's pages, at most LIST_PAGES_MAX;
    `series_of` reads a series, at most SERIES_MAX of them. Pure but for its two arguments."""
    seen, counts = {}, {"pages": 0, "markets": 0, "candidates": 0, "series": 0}
    for page in pages:
        counts["pages"] += 1
        assert counts["pages"] <= LIST_PAGES_MAX, "select_s: past %d pages" % LIST_PAGES_MAX
        for m in page:
            counts["markets"] += 1
            if not market_ok(m, now):
                continue
            counts["candidates"] += 1
            s = m["event_ticker"].split("-", 1)[0]
            if s not in seen:
                if len(seen) >= SERIES_MAX:
                    return None, counts
                seen[s] = series_of(s)
                counts["series"] = len(seen)
            if series_class(seen[s]) == "S":
                return (m, seen[s]), counts
    return None, counts


def listed_ok(o, ticker, coid):
    """The order as Kalshi's open orders list it: resting, this market, a bid of 0.01 for one contract. Pure."""
    return (isinstance(o, dict) and o.get("status") == "resting" and o.get("ticker") == ticker
            and o.get("client_order_id") == coid and o.get("book_side", "bid") == "bid"
            and fr(o.get("yes_price_dollars")) == Fr(ORDER_PRICE) and fr(o.get("remaining_count_fp")) == 1)


def leg_reading(rec, how):
    """One leg's checks: placed with nothing filled, read back resting, cancelled - by its id, or with every resting
    order of the account - and read gone. Pure."""
    cancel = ("C cancelled by its id: 200, reduced by 1" if how == "one" else "C cancelled with every order: 204")
    cancelled = (rec.get("cancel_status") == 200 and rec.get("reduced") == 1) if how == "one" \
        else rec.get("cancel_status") == 204
    checks = {"P placed: 201, filled 0, remaining 1": rec.get("create_status") == 201 and rec.get("fill") == 0
                  and rec.get("remaining") == 1,
              "L read back resting within %d reads" % READS: rec.get("listed_after") is not None
                  and rec.get("listed_ok") is True,
              cancel: cancelled,
              "G read gone within %d reads" % READS: rec.get("gone_after") is not None}
    return all(checks.values()), checks


def rt_reading(leg_ok, before, after, fills, positions):
    """G-RT: the leg's four checks and the account as it was - its balance back to the value before, no fill and no
    position on the markets ordered. Pure."""
    checks = {"the leg's four checks": leg_ok,
              "B the balance back to %s" % before: before is not None and after == before,
              "F no fill": fills == 0,
              "Q no position": positions == 0}
    return all(checks.values()), checks


def sport_reading(rec):
    """G-SPORT, recorded: ACCEPTED where the sports leg's four checks hold; REFUSED where Kalshi refused the order with
    a 4xx; SKIPPED where no market of class S was found; OTHER otherwise. Pure."""
    if rec is None:
        return "SKIPPED"
    if leg_reading(rec, "one")[0]:
        return "ACCEPTED"
    s = rec.get("create_status")
    return "REFUSED" if isinstance(s, int) and 400 <= s < 500 else "OTHER"

# ---- the capture host's modes ---------------------------------------------------------------------------------------


def mode_fingerprint():
    assert is_capture_host(), "BLOCKED: fingerprint runs on the capture host"
    with open(os.path.join(PRIMARY, "SYSTEM-MAP.md"), "rb") as fh:
        raw = fh.read()
    txt = raw.decode("utf-8")
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", txt, re.M)
    assert rev == [MAP_REVISION], "BLOCKED: map revision %r, required %s" % (rev, MAP_REVISION)
    found = dict(ANCHOR_ROW.findall(txt))
    assert found == ANCHORS, "BLOCKED: anchors %r" % found
    for k, rel in sorted(ANCHOR_FILES.items()):
        h = sha256_file(os.path.join(PRIMARY, rel))[0][:12]
        assert h == ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, ANCHORS[k])
        out("re-derived %s %s sha256[:12] %s equal" % (k, rel, h))
    rows = ROW.findall(txt)
    states = {k: sum(1 for r in rows if r[3] == k) for k in MAP_ROWS}
    assert states == MAP_ROWS and len(rows) == sum(MAP_ROWS.values()), "BLOCKED: rows %r" % states
    for path, lines, nbytes, state, sha in rows:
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
    out("METHODS %s B-SSH: the methods the Kalshi host's sshd offers root, from outside: %s; ssh exit %s" % (
        label, found, "none, past 60 s" if rc is None else rc))
    record("methods-" + label, {"exit": rc, "methods": found})
    if label == "before":
        return 0
    ok = found == METHODS_ONLY
    out("G-SSH K6 %s alone, from outside: %s" % (",".join(METHODS_ONLY), "PASS" if ok else "FAIL"))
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
    if tree == WORK:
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


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked; an earlier session's directory checked reclaimable and not live."""
    assert is_capture_host(), "BLOCKED: reclaim runs on the capture host"
    assert trees and all(reclaimable(t) for t in trees), "reclaim: %r" % (trees,)
    procs = proc_start_times()
    for t in trees:
        if t != WORK:
            b = birth(t)
            owner = [p for p, s, _a in procs if s - 1 <= b <= s + LIVE_S]
            assert not owner, "reclaim: %s belongs to the running process %s" % (t, owner)
    before = tree_count(FORENSICS)
    considered = copied = held = 0
    for tree in trees:
        if tree != WORK:
            out("reclaim: %s, an earlier session's directory of %d files: nothing of it is kept" % (
                tree, tree_count(tree)))
            continue
        if os.path.isdir(WT):
            pristine(WT)
        for dirpath, dirnames, filenames in os.walk(tree):
            dirnames[:] = sorted(d for d in dirnames if os.path.join(dirpath, d) not in (WT, TMP))
            for name in sorted(filenames):
                path = os.path.join(dirpath, name)
                if os.path.islink(path) or not os.path.isfile(path):
                    continue
                considered += 1
                rel = os.path.relpath(path, tree)
                h = sha256_file(path)[0]
                dest = os.path.join(FORENSICS, os.path.basename(tree) + "--" + rel.replace("/", "--"))
                if os.path.exists(dest):
                    assert sha256_file(dest)[0] == h, "reclaim: %s exists with another sha256" % dest
                    held += 1
                    out("R held   %s %s" % (h, dest))
                    continue
                size, avail = os.path.getsize(path), fs_bytes(FORENSICS)[1]
                assert avail - size >= RECLAIM_FLOOR, "BLOCKED: reclaim: %d bytes available, %s is %d" % (
                    avail, path, size)
                with open(path, "rb") as src, open(dest, "xb") as dst:
                    shutil.copyfileobj(src, dst, 1 << 20)
                assert sha256_file(dest)[0] == h, "reclaim: %s did not copy whole" % dest
                copied += 1
                out("R copied %s %s" % (h, dest))
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host's modes ----------------------------------------------------------------------------------------


def host_keys():
    found = []
    for name in sorted(os.listdir(HOST_KEY_DIR) if os.path.isdir(HOST_KEY_DIR) else ()):
        if name.startswith("ssh_host_") and name.endswith("_key.pub"):
            found += key_fingerprints(read_text(os.path.join(HOST_KEY_DIR, name), ""))
    return found


def assert_kalshi_host():
    assert not is_capture_host() and not os.path.isdir(PRIMARY), "BLOCKED: this mode runs on the Kalshi host"
    assert first_label(socket.gethostname()) != LIVE_HOSTNAME and LIVE_HOST_KEY not in host_keys(), \
        "BLOCKED: this is the live host in Sofia"


def unit_states(units):
    for u in units:
        kv = show(u, ("Id", "LoadState", "ActiveState", "UnitFileState", "SubState"))
        out("UNIT %s load %s active %s/%s file %s" % (u, kv.get("LoadState"), kv.get("ActiveState"),
                                                      kv.get("SubState"), kv.get("UnitFileState")))


def mode_host(label, pinned):
    assert label in ("before", "after"), "host takes before or after"
    assert re.fullmatch(r"SHA256:[A-Za-z0-9+/]{43}", pinned or ""), "host takes the pinned key's SHA256 fingerprint"
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    osrel = os_release(read_text("/etc/os-release", ""))
    mem = meminfo(read_text("/proc/meminfo", ""))
    disk_total, disk_avail = fs_bytes("/")
    st = os.statvfs("/")
    keys = host_keys()
    label_ = first_label(socket.gethostname())
    out("HOST %s B-CONFIGURE: name %s (first label); %s; kernel %s %s; processors %d" % (
        label, label_, osrel.get("PRETTY_NAME"), os.uname().release, os.uname().machine, os.cpu_count()))
    for f in ("sys_vendor", "product_name", "chassis_vendor"):
        out("DMI %s %s" % (f, (read_text("/sys/class/dmi/id/" + f, "unreadable") or "").strip()))
    btime = [ln for ln in read_text("/proc/stat", "").split("\n") if ln.startswith("btime ")]
    out("booted %s" % (utc(int(btime[0].split()[1])) if btime else "unread"))
    for k in ("MemTotal", "MemAvailable", "MemFree", "Buffers", "Cached", "SwapTotal", "SwapFree"):
        out("MEM %s %d" % (k, mem.get(k, -1)))
    out("ROOTFS total %d avail %d inodes %d free inodes %d" % (disk_total, disk_avail, st.f_files, st.f_ffree))
    for t, fp in keys:
        out("HOSTKEY %s %s" % (t, fp))
    for t, fp in key_fingerprints(read_text("/root/.ssh/authorized_keys", "")):
        out("AUTHORIZED %s %s" % (t, fp))
    rc, so, se = try_run(["sshd", "-T"])
    eff = sshd_effective(so)
    for k in ("port", "permitrootlogin", "passwordauthentication", "kbdinteractiveauthentication",
              "pubkeyauthentication"):
        out("SSHD %s %s" % (k, eff.get(k, "unread, sshd -T exit %s" % rc)))
    out(("SSHD_CONFIG_D %s" % sorted(os.listdir("/etc/ssh/sshd_config.d")))
        if os.path.isdir("/etc/ssh/sshd_config.d") else "SSHD_CONFIG_D absent")
    for i, ln in enumerate(read_text("/etc/ssh/sshd_config", "").split("\n"), 1):
        if re.match(r"\s*(Include|PermitRootLogin|PasswordAuthentication|KbdInteractiveAuthentication)\s", ln):
            out("SSHD_CONFIG line %d: %s" % (i, ln.strip()))
    swaps = proc_swaps(read_text("/proc/swaps", ""))
    for s in swaps:
        out("SWAP %s type %s size %d KiB used %d KiB; file %s" % (s[0], s[1], s[2], s[3], stat_of(s[0])))
    for r in fstab_active(read_text("/etc/fstab", "")):
        if r[2:3] == ("swap",):
            out("FSTAB swap %s" % " ".join(r))
    out("vm.swappiness %s" % (read_text("/proc/sys/vm/swappiness", "") or "").strip())
    rc, so, _se = try_run(["systemd-analyze", "cat-config", "systemd/journald.conf"])
    eff = effective_config(so)
    for k in ("Storage", "SystemMaxUse", "SystemKeepFree", "SystemMaxFileSize", "RuntimeMaxUse", "ForwardToSyslog"):
        out("JOURNALD %s %s" % (k, eff.get(k, ("default", None))))
    unit_states(("systemd-journald.service", "rsyslog.service", "syslog.socket", "systemd-timesyncd.service",
                 "chrony.service", "ssh.service", "ssh.socket", "unattended-upgrades.service", "ufw.service"))
    rc, so, _se = try_run(["timedatectl", "show"])
    td = dict(ln.split("=", 1) for ln in so.split("\n") if "=" in ln)
    out("CLOCK NTP %s NTPSynchronized %s Timezone %s" % (td.get("NTP"), td.get("NTPSynchronized"), td.get("Timezone")))
    rc, so, _se = try_run(["apt-config", "dump", "Unattended-Upgrade::Automatic-Reboot"])
    out("APT %s" % (so.strip() or "Unattended-Upgrade::Automatic-Reboot unset"))
    rc, so, _se = try_run(["ss", "-H", "-ltnup"])
    for row in listening(so):
        out("LISTEN %s %s port %s %s" % row)
    if os.path.exists("/usr/sbin/ufw"):
        rc, so, _se = run(["ufw", "status"])
        lines = [ln for ln in so.split("\n") if ln.strip()]
        out("UFW %s; %d lines" % (lines[0] if lines else "unread", len(lines)))
    else:
        out("UFW not installed")
    out("IPV6 %s" % v6_state(read_text("/proc/net/if_inet6", ""), read_text("/proc/net/ipv6_route", "")))
    out("BTMP %s" % (os.path.getsize("/var/log/btmp") if os.path.exists("/var/log/btmp") else "absent"))
    ok, checks = kh_gate(label_, osrel, sys.version.split()[0],
                         [os.path.exists(CAPTURE_MARK), os.path.exists(PRIMARY)], keys, pinned)
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    assert ok, "BLOCKED: the Kalshi host's gate, %d of 5" % sum(checks.values())
    out("KH PASS: 5 of 5")
    sok, schecks = spec_reading(mem.get("MemTotal", 0), disk_total)
    for k, v in schecks.items():
        out("G-SPEC %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SPEC %s: %d of 2" % ("PASS" if sok else "FAIL", sum(schecks.values())))
    record("host-" + label, {"label": label_, "mem_total": mem.get("MemTotal"), "disk_total": disk_total,
                             "keys": keys, "swaps": swaps})
    return 0 if sok else 4


def geo_read(sleep=time.sleep):
    """G-PLACE: Polymarket's geoblock from this address, at most TRIES reads TRY_GAP_S apart while UNREAD."""
    last, skew = "UNREAD", None
    for k in range(1, TRIES + 1):
        try:
            status, h, data, src, ms = https("GET", GEO_HOST, GEO_PATH, (("User-Agent", UA),
                                                                         ("Accept", "application/json")))
            doc = json_of(data)
            last = geo_reading(status, doc, src)
            skew = date_skew(h.get("date"), time.time())
            out("GEO read %d: status %d, %s, %d ms, the reading %s" % (k, status, geo_fields(doc, src), ms, last))
        except (OSError, http.client.HTTPException, ssl.SSLError) as exc:
            out("GEO read %d: %s" % (k, err_of(exc)))
        if last != "UNREAD":
            break
        if k < TRIES:
            sleep(TRY_GAP_S)
    return last, skew


def mode_venues(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    out("IPV6 %s" % v6_state(read_text("/proc/net/if_inet6", ""), read_text("/proc/net/ipv6_route", "")))
    geo, gskew = geo_read(sleep)
    out("G-PLACE %s: the country Polymarket reads this address in, against %s, decided for K's bot" % (
        "PASS" if geo == "PASS" else "FAIL - " + geo, PLACE_COUNTRY))
    k = Kalshi(https)
    kok, skews = False, [gskew]
    for t in range(1, TRIES + 1):
        s = k.call("GET", "/exchange/status", signed=False)
        s_skew = date_skew(s.headers.get("date"), time.time()) if s.headers else None
        m = k.call("GET", "/markets", query={"limit": 1, "status": "open"}, signed=False)
        m_skew = date_skew(m.headers.get("date"), time.time()) if m.headers else None
        kok, checks = kalshi_public_reading(s, m)
        out("KALSHI read %d: exchange/status %s %s ms %s; markets %s %s ms, %s market(s); %s" % (
            t, s.status, s.ms, s.doc if s.status == 200 else (said(s.doc) if s.doc else s.err), m.status, m.ms,
            len(m.doc.get("markets", [])) if isinstance(m.doc, dict) else "-",
            {c: ("PASS" if v else "FAIL") for c, v in checks.items()}))
        if kok:
            skews += [s_skew, m_skew]
            break
        if t < TRIES:
            sleep(TRY_GAP_S)
    out("G-KALSHI %s: Kalshi's public API answers this address" % ("PASS" if kok else "FAIL"))
    rc, so, _se = run(["timedatectl", "show", "-p", "NTPSynchronized", "--value"])
    ntp = so.strip()
    cok, cchecks = clock_reading(ntp, skews)
    out("CLOCK NTPSynchronized %s; skews against the venues' Date headers %s s" % (
        ntp, ["%.3f" % s if s is not None else None for s in skews]))
    out("G-CLOCK %s: %s" % ("PASS" if cok else "FAIL", {c: ("PASS" if v else "FAIL") for c, v in cchecks.items()}))
    record("venues", {"place": geo, "kalshi": kok, "clock": cok, "ntp": ntp})
    assert geo == "PASS" and kok and cok, "BLOCKED: G-PLACE %s, G-KALSHI %s, G-CLOCK %s" % (geo, kok, cok)
    out("VENUES PASS: 3 of 3")
    return 0


def mode_files():
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    os.makedirs(FILES, exist_ok=True)
    for name, text, sha in (("sshd.conf", SSHD_TEXT, SSHD_SHA256), ("journald.conf", JOURNALD_TEXT, JOURNALD_SHA256),
                            ("sysctl.conf", SYSCTL_TEXT, SYSCTL_SHA256), ("b-ssh.sh", BSSH_TEXT, BSSH_SHA256),
                            ("b-configure.sh", BCONF_TEXT, BCONF_SHA256)):
        data = text.encode("utf-8")
        assert sha256_bytes(data) == sha, "files: %s's constant is not its SHA-256" % name
        path = os.path.join(FILES, name)
        write_excl(path, data, 0o644)
        got = sha256_file(path)
        assert got == (sha, len(data)), "files: %s did not write whole" % name
        out("FILE %s %d lines %d bytes sha256 %s" % (path, data.count(b"\n"), len(data), sha))
    return 0


def mode_sshd():
    assert_kalshi_host()
    st = stat_of(SSHD_DROPIN)
    dropin = (sha256_file(SSHD_DROPIN)[0], st[2]) if st else None
    rc, so, se = run(["sshd", "-T"])
    assert rc == 0, "sshd -T: %s" % se.strip()[:300]
    ok, checks = ssh_reading(dropin, sshd_effective(so))
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH on the Kalshi host %s: %d of 5" % ("PASS" if ok else "FAIL", sum(checks.values())))
    return 0 if ok else 4


def mode_verify():
    assert_kalshi_host()
    swaps = proc_swaps(read_text("/proc/swaps", ""))
    stats = {s[0]: stat_of(s[0]) for s in swaps if s[1] == "file"}
    sysst = stat_of(SYSCTL_DROPIN)
    sysctl = (sha256_file(SYSCTL_DROPIN)[0], sysst[2]) if sysst else None
    swappiness = int((read_text("/proc/sys/vm/swappiness", "-1") or "-1").strip())
    sok, schecks = swap_reading(swaps, stats, fstab_active(read_text("/etc/fstab", "")),
                                meminfo(read_text("/proc/meminfo", "")).get("SwapTotal"), swappiness, sysctl)
    for s in swaps:
        out("SWAP %s type %s size %d KiB; file %s" % (s[0], s[1], s[2], stats.get(s[0])))
    for k, v in schecks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-SWAP %s: %d of 6" % ("PASS" if sok else "FAIL", sum(schecks.values())))
    jst = stat_of(JOURNALD_DROPIN)
    dropin = (sha256_file(JOURNALD_DROPIN)[0], jst[2]) if jst else None
    mtime_us = os.stat(JOURNALD_DROPIN).st_mtime_ns // 1000 if jst else None
    pid = show("systemd-journald.service", ("MainPID",)).get("MainPID")
    rc, so, _se = run(["journalctl", "-o", "json", "--no-pager", "-b", "MESSAGE_ID=" + USAGE_ID, "_PID=%s" % pid])
    usage = journal_usage(so, pid)
    out("JOURNALD usage of pid %s: %s" % (pid, {k: v for k, v in (usage or {}).items() if k != "message"}))
    rsys = show("rsyslog.service", ("LoadState", "ActiveState", "UnitFileState"))
    sock = show("syslog.socket", ("LoadState", "ActiveState", "UnitFileState"))
    rc, so, _se = run(["systemd-analyze", "cat-config", "systemd/journald.conf"])
    lok, lchecks = log_reading(dropin, mtime_us, usage, rsys, sock, effective_config(so))
    for k, v in lchecks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-LOG %s: %d of 5" % ("PASS" if lok else "FAIL", sum(lchecks.values())))
    return 0 if sok and lok else 4


def openssl_reading(pub_pem_text, seed):
    """G-KEYGEN's b and c: OpenSSL derives the same public key from the private file, and verifies this file's
    signature of a fixed message under the public file."""
    rc, so, se = run(["openssl", "pkey", "-in", KEYFILE, "-pubout"])
    b = rc == 0 and so == pub_pem_text
    msg = b"btc-5m-twap TZ-58 keygen: OpenSSL verifies this signature"
    sig = ed_sign(seed, msg)
    mpath, spath = os.path.join(WORK, "keygen-msg.bin"), os.path.join(WORK, "keygen-sig.bin")
    for p, d in ((mpath, msg), (spath, sig)):
        if os.path.exists(p):
            os.remove(p)
        write_excl(p, d, 0o644)
    rc2, so2, se2 = run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", PUBFILE, "-rawin", "-in", mpath,
                         "-sigfile", spath])
    c = rc2 == 0 and "Signature Verified Successfully" in so2
    return b, c, (rc, se.strip()[:200], rc2, (so2 + se2).strip()[:200]), msg, sig


def mode_keygen():
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    assert not os.path.exists(KEYDIR), "BLOCKED: %s exists: no key is ever made over another" % KEYDIR
    os.mkdir(KEYDIR, 0o700)
    os.chmod(KEYDIR, 0o700)
    seed = os.urandom(32)
    pub = ed_public(seed)
    pub_text = public_pem(pub)
    write_excl(KEYFILE, private_pem(seed).encode("ascii"), 0o600)
    write_excl(PUBFILE, pub_text.encode("ascii"), 0o600)
    d = os.stat(KEYDIR)
    a = (d.st_mode & 0o7777, d.st_uid) == (0o700, 0) and stat_of(KEYFILE)[2:] == (0o600, 0) \
        and stat_of(PUBFILE)[2:] == (0o600, 0)
    b, c, detail, msg, sig = openssl_reading(pub_text, seed)
    flipped = bytes([sig[0] ^ 1]) + sig[1:]
    dd = ed_verify(pub, msg, sig) and not ed_verify(pub, msg, flipped)
    checks = {"a the directory 0700 and both files 0600, root's": a,
              "b OpenSSL derives the same public key from the private file": b,
              "c OpenSSL verifies this file's signature under the public file": c,
              "d this file verifies its own signature and refuses one bit changed": dd}
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("OPENSSL %s" % (detail,))
    out("PUBLIC KEY, to register in the Boss's Kalshi account - its private half stays in %s:" % KEYFILE)
    for ln in pub_text.rstrip("\n").split("\n"):
        out("  " + ln)
    out("the public key's SHA-256, of its DER: %s" % sha256_bytes(SPKI_PREFIX + pub))
    ok = all(checks.values())
    out("G-KEYGEN %s: %d of 4" % ("PASS" if ok else "FAIL", sum(checks.values())))
    assert ok, "BLOCKED: G-KEYGEN %d of 4" % sum(checks.values())
    return 0


def mode_keyid(kid):
    assert_kalshi_host()
    assert UUID_ANY.fullmatch(kid or ""), "keyid takes the Key ID Kalshi showed, a UUID"
    assert os.path.isfile(KEYFILE) and os.path.isfile(PUBFILE), "BLOCKED: no key in %s" % KEYDIR
    assert not os.path.exists(IDFILE), "BLOCKED: %s exists" % IDFILE
    write_excl(IDFILE, (kid + "\n").encode("ascii"), 0o600)
    out("KEY-ID %s written to %s, %s" % (mask(kid), IDFILE, oct(stat_of(IDFILE)[2])))
    return 0


def load_key():
    kid = read_text(IDFILE, "").strip()
    assert UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % IDFILE
    with open(KEYFILE, encoding="ascii") as fh:
        seed = seed_of(fh.read())
    assert public_pem(ed_public(seed)) == read_text(PUBFILE), "BLOCKED: the key's two halves differ"
    return kid, seed


def wait_trading(k, sleep):
    """The exchange's status read until trading_active, at most TRADING_READS reads TRADING_WAIT_S apart."""
    for t in range(1, TRADING_READS + 1):
        r = k.call("GET", "/exchange/status", signed=False)
        ok = r.status == 200 and isinstance(r.doc, dict) and r.doc.get("trading_active") is True
        out("EXCHANGE read %d: %s %s" % (t, r.status, r.doc if r.status == 200 else (said(r.doc) or r.err)))
        if ok:
            return True
        if t < TRADING_READS:
            sleep(TRADING_WAIT_S)
    return False


def auth_flow(k, sleep):
    """G-AUTH's reads. Returns (ok, checks, facts)."""
    facts = {}
    trading = wait_trading(k, sleep)
    keys = k.call("GET", "/api_keys")
    mine = [x for x in (keys.doc or {}).get("api_keys", []) if isinstance(x, dict)
            and x.get("api_key_id") == k.key_id] if keys.status == 200 and isinstance(keys.doc, dict) else []
    if keys.status == 200 and isinstance(keys.doc, dict):
        exp = keys.doc.get("api_key_region_expiration_ts")
        facts["attestation"] = ("absent" if exp is None else ("%s, %s" % (utc(exp), "past" if exp < time.time()
                                                                          else "future")))
        facts["keys"] = len(keys.doc.get("api_keys", []))
    facts["this key"] = [{"name": x.get("name"), "key_type": x.get("key_type"), "scopes": x.get("scopes"),
                          "subaccount": x.get("subaccount")} for x in mine]
    out("API_KEYS %s: %s key(s); this key %s; location attestation %s" % (
        keys.status, facts.get("keys"), facts["this key"], facts.get("attestation")) if keys.status == 200
        else "API_KEYS %s %s" % (keys.status, said(keys.doc) if keys.doc else keys.err))
    lim = k.call("GET", "/account/limits")
    out("LIMITS %s %s" % (lim.status, {x: lim.doc.get(x) for x in ("usage_tier", "read", "write")}
                          if lim.status == 200 and isinstance(lim.doc, dict) else (said(lim.doc) or lim.err)))
    bal = k.call("GET", "/portfolio/balance")
    shard0 = None
    if bal.status == 200 and isinstance(bal.doc, dict):
        bd = {x.get("exchange_index"): x.get("balance") for x in bal.doc.get("balance_breakdown") or []
              if isinstance(x, dict)}
        shard0 = fr(bd.get(0)) if bd else (Fr(bal.doc.get("balance", 0), 100) if isinstance(
            bal.doc.get("balance"), int) else None)
        facts["balance"] = {"balance": bal.doc.get("balance"), "balance_dollars": bal.doc.get("balance_dollars"),
                            "portfolio_value": bal.doc.get("portfolio_value"), "breakdown": bd}
        out("BALANCE %s %s" % (bal.status, facts["balance"]))
    else:
        out("BALANCE %s %s" % (bal.status, said(bal.doc) if bal.doc else bal.err))
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
    n_rest = len(rest.doc.get("orders", [])) if rest.status == 200 and isinstance(rest.doc, dict) else None
    out("RESTING %s %s order(s)" % (rest.status, n_rest))
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 100})
    n_pos = len(pos.doc.get("market_positions", [])) if pos.status == 200 and isinstance(pos.doc, dict) else None
    out("POSITIONS %s %s market position(s)" % (pos.status, n_pos))
    checks = {"A1 the exchange trading": trading,
              "A2 the API keys read, this key listed once, Ed25519": keys.status == 200 and len(mine) == 1
                  and mine[0].get("key_type") in ("ed25519", None),
              "A3 the balance read, at least 0.01 on exchange index 0": shard0 is not None and shard0 >= Fr(1, 100),
              "A4 no resting order of the account's own": n_rest == 0}
    return all(checks.values()), checks, facts


def mode_auth(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    kid, seed = load_key()
    out("KEY %s, Ed25519, its public half's SHA-256 %s" % (mask(kid), sha256_bytes(SPKI_PREFIX + ed_public(seed))))
    k = Kalshi(https, kid, seed)
    ok, checks, facts = auth_flow(k, sleep)
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    out("G-AUTH %s: %d of 4" % ("PASS" if ok else "FAIL", sum(checks.values())))
    record("auth", facts)
    assert ok, "BLOCKED: G-AUTH %d of 4" % sum(checks.values())
    return 0


def order_body(ticker, coid, now):
    return {"ticker": ticker, "client_order_id": coid, "side": "bid", "count": ORDER_COUNT, "price": ORDER_PRICE,
            "time_in_force": "good_till_canceled", "expiration_time": int(now) + ORDER_TTL_S, "post_only": True,
            "self_trade_prevention_type": "taker_at_cross", "cancel_order_on_pause": True}


def find_resting(k, ticker, oid, coid):
    r = k.call("GET", "/portfolio/orders", query={"ticker": ticker, "status": "resting", "limit": 100})
    if r.status != 200 or not isinstance(r.doc, dict):
        return r.status, None
    for o in r.doc.get("orders", []):
        if isinstance(o, dict) and (o.get("order_id") == oid if oid else o.get("client_order_id") == coid):
            return 200, o
    return 200, None


def wait_listed(k, ticker, oid, coid, present, sleep):
    """The open orders read until the order is there (present) or gone: (reads taken, the order) or (None, last)."""
    last = None
    for n in range(1, READS + 1):
        status, o = find_resting(k, ticker, oid, coid)
        last = o
        if status == 200 and (o is not None) == present:
            return n, o
        if n < READS:
            sleep(READ_GAP_S)
    return None, last


def leg(k, market, how, sleep, clock, placed):
    """One order's round trip on `market`: placed, read back, cancelled by its id or with every order, read gone."""
    t = market["ticker"]
    coid = "tz58-" + os.urandom(8).hex()
    rec = {"ticker": t, "how": how, "client_order_id": coid}
    r = k.call("POST", "/portfolio/events/orders", body=order_body(t, coid, clock()))
    rec["create_status"], rec["create_ms"] = r.status, r.ms
    oid = None
    if r.status == 201 and isinstance(r.doc, dict):
        oid = r.doc.get("order_id")
        rec["fill"], rec["remaining"] = fr(r.doc.get("fill_count")), fr(r.doc.get("remaining_count"))
    elif r.status == 0 or r.status == 408 or r.status >= 500:
        rec["unknown"] = said(r.doc) if r.doc else r.err
        n, o = wait_listed(k, t, None, coid, True, sleep)
        oid = o.get("order_id") if o else None
        rec["found_by_client_id"] = n
    else:
        rec["said"] = said(r.doc)
    out("ORDER %s %s: create %s in %s ms, %s" % (how, t, r.status, r.ms, rec.get("said") or {
        "order_id": mask(oid), "fill": str(rec.get("fill")), "remaining": str(rec.get("remaining"))}))
    if oid is None:
        return rec
    placed.append((oid, t))
    rec["order_id"] = mask(oid)
    n, o = wait_listed(k, t, oid, coid, True, sleep)
    rec["listed_after"], rec["listed_ok"] = n, listed_ok(o, t, coid)
    out("LISTED after %s read(s): %s" % (n, {x: (o or {}).get(x) for x in (
        "status", "book_side", "outcome_side", "yes_price_dollars", "remaining_count_fp", "fill_count_fp")}))
    return rec


def cancel(k, rec, how, sleep, t, oid, coid):
    if how == "one":
        r = k.call("DELETE", "/portfolio/events/orders/" + oid, query={"market_ticker": t})
        rec["reduced"] = fr(r.doc.get("reduced_by")) if r.status == 200 and isinstance(r.doc, dict) else None
    else:
        r = k.call("DELETE", "/portfolio/events/orders")
    rec["cancel_status"], rec["cancel_ms"] = r.status, r.ms
    if r.status not in (200, 204):
        rec["cancel_said"] = said(r.doc) if r.doc else r.err
    n, _o = wait_listed(k, t, oid, coid, False, sleep)
    rec["gone_after"] = n
    out("CANCEL %s %s: %s in %s ms, reduced %s; gone after %s read(s)" % (
        how, t, r.status, r.ms, rec.get("reduced"), n))
    return n is not None


def listing(k, now):
    """Kalshi's markets closing from CLOSE_MIN_S to CLOSE_MAX_S after `now`, by close time, latest first, one page
    of LIST_LIMIT at a time, at most LIST_PAGES_MAX pages; any status, combos excluded (its GetMarkets). A page that
    does not read ends the listing, printed: class S alone reads it, and G-SPORT decides nothing."""
    cursor = ""
    for page in range(1, LIST_PAGES_MAX + 1):
        q = {"min_close_ts": now + CLOSE_MIN_S, "max_close_ts": now + CLOSE_MAX_S, "mve_filter": "exclude",
             "limit": LIST_LIMIT}
        if cursor:
            q["cursor"] = cursor
        r = k.call("GET", "/markets", query=q, signed=False)
        if r.status != 200 or not isinstance(r.doc, dict):
            out("LISTING page %d did not read: %s %s" % (page, r.status, said(r.doc) if r.doc else r.err))
            return
        yield r.doc.get("markets") or []
        cursor = r.doc.get("cursor") or ""
        if not cursor:
            return


def series_reader(k):
    def series_of(s):
        r = k.call("GET", "/series/" + urllib.parse.quote(s, safe=""), signed=False)
        return r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
    return series_of


def series_lister(k):
    """A category's series with the volume traded in each (its GetSeriesList); BLOCKED where it does not read."""
    def series_of_category(category):
        r = k.call("GET", "/series", query={"category": category, "include_volume": "true"}, signed=False)
        assert r.status == 200 and isinstance(r.doc, dict), "BLOCKED: the series of %s did not read: %s %s" % (
            category, r.status, said(r.doc) if r.doc else r.err)
        return r.doc.get("series") or []
    return series_of_category


def markets_reader(k):
    """A series' open markets, combos excluded, one page of LIST_LIMIT (its GetMarkets); none where it does not read."""
    def markets_of(series_ticker):
        r = k.call("GET", "/markets", query={"series_ticker": series_ticker, "status": "open",
                                             "mve_filter": "exclude", "limit": LIST_LIMIT}, signed=False)
        return (r.doc.get("markets") or []) if r.status == 200 and isinstance(r.doc, dict) else []
    return markets_of


def balance_of(k):
    r = k.call("GET", "/portfolio/balance")
    return r.doc.get("balance") if r.status == 200 and isinstance(r.doc, dict) else None


def roundtrip_flow(k, sleep=time.sleep, clock=time.time, write=None):
    """G-RT, G-SPORT and G-STOP, in that order, with every order of this run cancelled in a finally where it was not
    read gone. Returns the record."""
    rec = {"start": int(clock())}
    assert wait_trading(k, sleep), "BLOCKED: the exchange did not trade within %d reads" % TRADING_READS
    r0 = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
    assert r0.status == 200 and isinstance(r0.doc, dict) and r0.doc.get("orders") == [], \
        "BLOCKED: the account holds a resting order of its own, or its orders did not read"

    now = int(clock())
    w_found, w_counts = select_w(series_lister(k), markets_reader(k), now)
    out("SELECT W %s" % w_counts)
    s_found, s_counts = select_s(listing(k, now), series_reader(k), now)
    out("SELECT S %s" % s_counts)
    found = {c: x for c, x in (("W", w_found), ("S", s_found)) if x is not None}
    rec["select_W"], rec["select_S"] = w_counts, s_counts
    for c in ("W", "S"):
        if c in found:
            m, s = found[c]
            facts = {"ticker": m["ticker"], "series": s.get("ticker"), "category": s.get("category"),
                     "fee_type": s.get("fee_type"), "exchange_index": m.get("exchange_index"),
                     "yes_bid": m.get("yes_bid_dollars"), "yes_ask": m.get("yes_ask_dollars"),
                     "close_time": m.get("close_time"), "price_ranges": m.get("price_ranges")}
            rec["market_" + c] = facts
            out("MARKET %s %s" % (c, facts))
        else:
            out("MARKET %s none within the bounds" % c)
    assert "W" in found, "BLOCKED: G-RT UNREAD - no market of class W within %d series" % W_SERIES_MAX
    placed, gone = [], set()
    try:
        before = balance_of(k)
        rec["balance_before"] = before
        w = leg(k, found["W"][0], "one", sleep, clock, placed)
        if w.get("listed_after") is not None:
            rec["balance_resting"] = balance_of(k)
        if placed and placed[-1][1] == w["ticker"] and w.get("order_id"):
            if cancel(k, w, "one", sleep, w["ticker"], placed[-1][0], w["client_order_id"]):
                gone.add(placed[-1][0])
        rec["rt"] = w
        s = None
        if "S" in found:
            n_before = len(placed)
            s = leg(k, found["S"][0], "one", sleep, clock, placed)
            if len(placed) > n_before:
                if cancel(k, s, "one", sleep, s["ticker"], placed[-1][0], s["client_order_id"]):
                    gone.add(placed[-1][0])
        rec["sport"] = s
        n_before = len(placed)
        st = leg(k, found["W"][0], "all", sleep, clock, placed)
        if len(placed) > n_before:
            if cancel(k, st, "all", sleep, st["ticker"], placed[-1][0], st["client_order_id"]):
                gone.add(placed[-1][0])
        rec["stop"] = st
        after, reads = None, 0
        for reads in range(1, READS + 1):
            after = balance_of(k)
            if after == before:
                break
            sleep(READ_GAP_S)
        rec["balance_after"], rec["balance_reads"] = after, reads
        tickers = sorted({w["ticker"]} | ({s["ticker"]} if s else set()))
        f = k.call("GET", "/portfolio/fills", query={"ticker": ",".join(tickers), "min_ts": rec["start"] - 60,
                                                     "limit": 100})
        rec["fills"] = len(f.doc.get("fills", [])) if f.status == 200 and isinstance(f.doc, dict) else None
        p = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 100})
        rec["positions"] = len([x for x in (p.doc or {}).get("market_positions", []) if isinstance(x, dict)
                                and x.get("ticker") in tickers]) if p.status == 200 and isinstance(p.doc, dict) \
            else None
        out("ACCOUNT balance before %s, while resting %s, after %s (%d read(s)); fills %s; positions %s" % (
            before, rec.get("balance_resting"), after, reads, rec["fills"], rec["positions"]))
    finally:
        left = [(oid, t) for oid, t in placed if oid not in gone]
        rec["left"] = []
        for oid, t in left:
            r = k.call("DELETE", "/portfolio/events/orders/" + oid, query={"market_ticker": t})
            rec["left"].append({"order_id": mask(oid), "ticker": t, "cancel": r.status})
            out("FINALLY cancel %s on %s: %s %s" % (mask(oid), t, r.status, said(r.doc) if r.doc else r.err))
        if write:
            write(rec)
    return rec


def readings_of(rec):
    """G-RT, G-SPORT and G-STOP from a round trip's record. Pure."""
    w_ok, w_checks = leg_reading(rec["rt"], "one")
    rt_ok, rt_checks = rt_reading(w_ok, rec.get("balance_before"), rec.get("balance_after"), rec.get("fills"),
                                  rec.get("positions"))
    stop_ok, stop_checks = leg_reading(rec["stop"], "all")
    return {"G-RT": (rt_ok, dict(w_checks, **rt_checks)), "G-SPORT": sport_reading(rec.get("sport")),
            "G-STOP": (stop_ok, stop_checks)}


def mode_roundtrip(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    kid, seed = load_key()
    k = Kalshi(https, kid, seed)
    os.makedirs(RT_DIR, exist_ok=True)
    path = os.path.join(RT_DIR, "record.json")

    def write(rec):
        data = json.dumps(rec, sort_keys=True, indent=1, default=str).encode("utf-8")
        write_excl(path, data, 0o600)
        out("RECORD FILE %s %d bytes sha256 %s" % (path, len(data), sha256_bytes(data)))

    rec = roundtrip_flow(k, sleep, time.time, write)
    rd = readings_of(rec)
    for g in ("G-RT", "G-STOP"):
        ok, checks = rd[g]
        for c, v in checks.items():
            out("%s %s %s" % (g, c, "PASS" if v else "FAIL"))
        out("%s %s: %d of %d" % (g, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    sp = rec.get("sport")
    out("G-SPORT %s%s" % (rd["G-SPORT"], (": create %s %s" % (sp.get("create_status"), sp.get("said") or ""))
                         if sp else ""))
    record("roundtrip", {g: (rd[g] if isinstance(rd[g], str) else rd[g][0]) for g in rd})
    return 0 if rd["G-RT"][0] and rd["G-STOP"][0] else 4

# ---- the self-test: literals, temporary trees under the work tree and an in-process stand-in of Kalshi -------------


class FakeKalshi:
    """Kalshi's Trade API as its OpenAPI 3.38.0 gives it, in this process: every signed request verified against the
    registered public key; orders listed `lag_in` reads after they are placed and gone `lag_out` reads after they
    are cancelled; a market in `refuse` answered 403; `fill_on_create` fills an order at once; `fail_create` answers
    a create with 500 after placing it; the legacy write endpoints 410."""

    def __init__(self, pub, kid, markets, series, lag_in=2, lag_out=2, refuse=(), fill_on_create=False,
                 fail_create=False, never_list=False, balance=550):
        self.pub, self.kid, self.markets, self.series = pub, kid, markets, series
        self.lag_in, self.lag_out, self.refuse = lag_in, lag_out, set(refuse)
        self.fill_on_create, self.fail_create, self.never_list = fill_on_create, fail_create, never_list
        self.balance, self.orders, self.n, self.bad_sig, self.v1 = balance, {}, 0, 0, 0

    def __call__(self, method, host, path_qs, headers, body):
        self.n += 1
        h = dict(headers)
        assert host == K_HOST and h.get("User-Agent") == UA
        path, _, q = path_qs.partition("?")
        query = dict(urllib.parse.parse_qsl(q))
        assert path.startswith(K_PREFIX)
        p = path[len(K_PREFIX):]
        public = p in ("/exchange/status", "/markets", "/series") or p.startswith("/series/")
        if not public:
            ok = h.get("KALSHI-ACCESS-KEY") == self.kid and ed_verify(
                self.pub, pre_sign(h.get("KALSHI-ACCESS-TIMESTAMP"), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", "")))
            if not ok:
                self.bad_sig += 1
                return self.reply(401, {"code": "unauthorized", "message": "bad signature"})
        for o in self.orders.values():
            if o["state"] == "placed":
                o["seen"] += 1
                if o["seen"] > self.lag_in and not self.never_list:
                    o["state"] = "resting"
            elif o["state"] == "cancelling":
                o["seen"] += 1
                if o["seen"] > self.lag_out:
                    o["state"] = "canceled"
        if method == "POST" and p == "/portfolio/orders":
            self.v1 += 1
            return self.reply(410, {"code": "deprecated_v1_order_endpoint", "message": "gone"})
        if method == "GET" and p == "/exchange/status":
            return self.reply(200, {"exchange_active": True, "trading_active": True})
        if method == "GET" and p == "/series":
            assert query.get("include_volume") == "true"
            return self.reply(200, {"series": [s for s in self.series.values()
                                               if s.get("category") == query.get("category")]})
        if method == "GET" and p == "/markets" and "series_ticker" in query:
            assert query.get("status") == "open" and query.get("mve_filter") == "exclude"
            return self.reply(200, {"markets": [m for page in self.markets for m in page
                                                if m["event_ticker"].split("-", 1)[0] == query["series_ticker"]],
                                    "cursor": ""})
        if method == "GET" and p == "/markets":
            if "cursor" in query:
                return self.reply(200, {"markets": self.markets[1], "cursor": ""})
            return self.reply(200, {"markets": self.markets[0], "cursor": "c1"})
        if method == "GET" and p.startswith("/series/"):
            s = self.series.get(urllib.parse.unquote(p.split("/", 2)[2]))
            return self.reply(200, {"series": s}) if s else self.reply(404, {"code": "not_found", "message": "-"})
        if method == "GET" and p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "name": KEY_NAME, "key_type": "ed25519",
                                                  "scopes": ["read", "write"]}],
                                    "api_key_region_expiration_ts": 1796000000})
        if method == "GET" and p == "/account/limits":
            return self.reply(200, {"usage_tier": "basic", "read": {}, "write": {}, "grants": []})
        if method == "GET" and p == "/portfolio/balance":
            held = sum(1 for o in self.orders.values() if o["state"] in ("placed", "resting", "cancelling"))
            b = self.balance - held
            return self.reply(200, {"balance": b, "balance_dollars": "%.4f" % (b / 100), "portfolio_value": 0,
                                    "updated_ts": 0, "balance_breakdown": [{"exchange_index": 0,
                                                                            "balance": "%.4f" % (b / 100)}]})
        if method == "GET" and p == "/portfolio/orders":
            rows = [dict(o["doc"], status="resting") for o in self.orders.values()
                    if (o["state"] == "resting" or (o["state"] == "cancelling" and o.get("was_resting")))
                    and query.get("ticker") in (None, o["doc"]["ticker"])]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "POST" and p == "/portfolio/events/orders":
            b = json.loads(body)
            if b["ticker"] in self.refuse:
                return self.reply(403, {"code": "Trading_is_restricted_in_your_location", "message":
                                        "order 0123456789abcdef0123 refused"})
            oid = "%08x-0000-4000-8000-%012x" % (self.n, self.n)
            fill = "1.00" if self.fill_on_create else "0.00"
            self.orders[oid] = {"state": "placed", "seen": 0, "doc": {
                "order_id": oid, "user_id": "u-0000", "client_order_id": b["client_order_id"], "ticker": b["ticker"],
                "outcome_side": "yes", "book_side": "bid", "type": "limit", "yes_price_dollars": "0.0100",
                "no_price_dollars": "0.9900", "fill_count_fp": fill, "remaining_count_fp": "1.00",
                "initial_count_fp": "1.00"}}
            if self.fill_on_create:
                self.orders[oid]["state"] = "filled"
            if self.fail_create:
                return self.reply(500, {"code": "internal_server_error", "message": "timeout"})
            return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": fill,
                                    "remaining_count": "0.00" if self.fill_on_create else "1.00", "ts_ms": 1})
        if method == "DELETE" and p.startswith("/portfolio/events/orders/"):
            oid = p.rsplit("/", 1)[1]
            o = self.orders.get(oid)
            if o is None or o["state"] not in ("placed", "resting") or query.get("market_ticker") != o["doc"]["ticker"]:
                return self.reply(404, {"code": "not_found", "message": "no such open order"})
            o["was_resting"] = o["state"] == "resting"
            o["state"], o["seen"] = "cancelling", 0
            return self.reply(200, {"order_id": oid, "client_order_id": o["doc"]["client_order_id"],
                                    "reduced_by": "1.00", "ts_ms": 2})
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders.values():
                if o["state"] in ("placed", "resting"):
                    o["was_resting"] = o["state"] == "resting"
                    o["state"], o["seen"] = "cancelling", 0
            return self.reply(204, None)
        if method == "GET" and p == "/portfolio/fills":
            f = [{"order_id": oid} for oid, o in self.orders.items() if o["state"] == "filled"]
            return self.reply(200, {"fills": f, "cursor": ""})
        if method == "GET" and p == "/portfolio/positions":
            mp = [{"ticker": o["doc"]["ticker"], "position_fp": "1.00"} for o in self.orders.values()
                  if o["state"] == "filled"]
            return self.reply(200, {"market_positions": mp, "event_positions": [], "cursor": ""})
        return self.reply(404, {"code": "not_found", "message": "-"})

    @staticmethod
    def reply(status, doc):
        if status >= 400:
            doc = {"error": doc}
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(usegmt=True)}, data, "127.0.0.1", 1


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if cond:
            n[1] += 1
        out("%s %s" % ("ok  " if cond else "FAIL", what))

    if os.path.exists(TMP):
        shutil.rmtree(TMP)
    os.makedirs(TMP)
    # Ed25519: RFC 8032 section 7.1, tests 1 to 3
    for sk, pk, m, sg in (
            ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60",
             "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "",
             "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5"
             "f0595bbe24655141438e7a100b"),
            ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb",
             "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72",
             "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eae"
             "b4302aeeb00d291612bb0c00"),
            ("c5aa8df43f9f837bedb7442f31dcb7b166d38535076f094b85ce3a2e0b4458f7",
             "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025", "af82",
             "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac18ff9b538d16f290ae67f760984dc6594a7c15e9"
             "716ed28dc027beceea1ec40a")):
        seed = bytes.fromhex(sk)
        ok(ed_public(seed).hex() == pk, "RFC 8032 public key %s..." % pk[:8])
        ok(ed_sign(seed, bytes.fromhex(m)).hex() == sg, "RFC 8032 signature %s..." % sg[:8])
    seed = hashlib.sha256(b"btc-5m-twap TZ-58 selftest").digest()
    pub = ed_public(seed)
    msg = pre_sign("1796000000123", "GET", "/trade-api/v2/portfolio/balance?subaccount=0")
    ok(msg == b"1796000000123GET/trade-api/v2/portfolio/balance", "the pre-sign text drops the query")
    sig = ed_sign(seed, msg)
    ok(sig.hex() == "d3941947012dd2f47fb127359f5ae73de6c2ec2b40e9148693d436fe922a1af7"
                     "1b644dca5fb7ba3f37267e8234009772edd238e6af8b91f54736bf73052ae00b",
       "the signature of a pre-sign text, OpenSSL's by cryptography")
    ok(ed_verify(pub, msg, sig) and not ed_verify(pub, msg, bytes([sig[0] ^ 1]) + sig[1:])
       and not ed_verify(pub, msg + b"x", sig), "verify accepts its own signature and refuses a change")
    ok(private_pem(seed) == ("-----BEGIN PRIVATE KEY-----\n"
                          "MC4CAQAwBQYDK2VwBCIEIJ2X6FiKL8817S2Nofbx1qviTr7Z7z2jF9DvF/0j1ZXB\n"
                          "-----END PRIVATE KEY-----\n"),
       "the PKCS#8 PEM of the private key, cryptography's")
    ok(public_pem(pub) == ("-----BEGIN PUBLIC KEY-----\n"
                         "MCowBQYDK2VwAyEAwjNrLcC1efnnZZ9W25PRNUSavVKpcLwO3MhGCALFIv8=\n"
                         "-----END PUBLIC KEY-----\n"),
       "the SubjectPublicKeyInfo PEM of the public key, cryptography's")
    ok(seed_of(private_pem(seed)) == seed, "the seed read back from its PEM")
    kp, pp = os.path.join(TMP, "k.pem"), os.path.join(TMP, "p.pem")
    write_excl(kp, private_pem(seed).encode(), 0o600)
    write_excl(pp, public_pem(pub).encode(), 0o600)
    mp, spth = os.path.join(TMP, "m.bin"), os.path.join(TMP, "s.bin")
    write_excl(mp, msg, 0o600)
    write_excl(spth, sig, 0o600)
    rc, so, _se = run(["openssl", "pkey", "-in", kp, "-pubout"])
    ok(rc == 0 and so == public_pem(pub), "OpenSSL derives the same public key from this file's PEM")
    rc, so, _se = run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", pp, "-rawin", "-in", mp, "-sigfile", spth])
    ok(rc == 0 and "Signature Verified Successfully" in so, "OpenSSL verifies this file's signature")
    # readings
    gh = "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl\n"
    ok(key_fingerprints(gh) == [("ssh-ed25519", "SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU")],
       "an SSH key's fingerprint, GitHub's published one")
    keys = [("ssh-ed25519", "SHA256:" + "A" * 43)]
    good = kh_gate("kalshi", {"ID": "ubuntu", "VERSION_ID": "24.04"}, "3.12.3", [False, False], keys,
                   "SHA256:" + "A" * 43)
    ok(good[0], "KH: 5 of 5 on a host that is what it should be")
    bad = kh_gate(LIVE_HOSTNAME, {"ID": "ubuntu", "VERSION_ID": "24.04"}, "3.12.3", [False, False],
                  keys + [LIVE_HOST_KEY], "SHA256:" + "B" * 43)
    ok(not bad[0] and not bad[1]["KH4 not the live host in Sofia"]
       and not bad[1]["KH5 the key pinned under %s is this host's own" % ALIAS], "KH: the live host and a key not "
       "pinned each fail")
    ok(spec_reading(950000000, 25000000000)[0] and not spec_reading(899999999, 25000000000)[0], "G-SPEC")
    own = "203.0.113.7"
    ok(geo_reading(200, {"blocked": False, "country": "SE", "region": "AB", "ip": own}, own) == "PASS"
       and geo_reading(200, {"blocked": False, "country": "DE", "ip": own}, own) == "ELSEWHERE"
       and geo_reading(200, {"blocked": False, "country": "SE", "ip": "198.51.100.1"}, own) == "OTHER ADDRESS"
       and geo_reading(403, None, own) == "UNREAD" and geo_reading(200, {"blocked": "no", "country": "SE"},
                                                                   own) == "UNREAD", "G-PLACE's readings")
    ok(own not in json.dumps(geo_fields({"blocked": False, "country": "SE", "ip": own}, own)),
       "geo_fields prints no address")
    ok(kalshi_public_reading(Reply(200, {}, {"exchange_active": True, "trading_active": True}, 1),
                             Reply(200, {}, {"markets": []}, 1))[0]
       and not kalshi_public_reading(Reply(403, {}, None, 1), Reply(200, {}, {"markets": []}, 1))[0], "G-KALSHI")
    t = 1796000000.4
    ok(abs(date_skew(email.utils.formatdate(1796000000, usegmt=True), t) - 0.4) < 1e-6
       and date_skew("nonsense", t) is None, "the skew against a Date header")
    ok(clock_reading("yes", [0.4, -1.2])[0] and not clock_reading("no", [0.1])[0]
       and not clock_reading("yes", [3.5])[0] and not clock_reading("yes", [None])[0], "G-CLOCK")
    ok(ssh_reading((SSHD_SHA256, 0o644), sshd_effective(
        "port 22\npermitrootlogin without-password\npasswordauthentication no\nkbdinteractiveauthentication no\n"
        "pubkeyauthentication yes\n"))[0] and not ssh_reading((SSHD_SHA256, 0o644), sshd_effective(
            "passwordauthentication yes\n"))[0], "G-SSH's K1 to K5")
    ok(methods_of("debug1: Authentications that can continue: publickey,password\nfoo 203.0.113.7\n")
       == ["publickey,password"], "the methods, and nothing else of ssh's text")
    swaps = proc_swaps("Filename Type Size Used Priority\n/swapfile file 1048572 0 -2\n")
    stats = {"/swapfile": (True, 1073741824, 0o600, 0)}
    fst = fstab_active("# c\nUUID=x / ext4 defaults 0 1\n/swapfile none swap sw 0 0\n")
    ok(swap_reading(swaps, stats, fst, 1048572 * 1024, 10, (SYSCTL_SHA256, 0o644))[0], "G-SWAP on a swap file made")
    ok(not swap_reading(swaps, {"/swapfile": (True, 1073741824, 0o644, 0)}, fst, 1048572 * 1024, 10,
                        (SYSCTL_SHA256, 0o644))[0] and not swap_reading([], {}, fst, 0, 10, (SYSCTL_SHA256, 0o644))[0],
       "G-SWAP fails a swap file others can read, and no swap")
    usage = journal_usage(json.dumps({"MESSAGE_ID": USAGE_ID, "JOURNAL_NAME": "System Journal", "_PID": "42",
                                      "__REALTIME_TIMESTAMP": "2000", "MAX_USE": str(JOURNAL_MAX_USE),
                                      "DISK_KEEP_FREE": str(JOURNAL_KEEP_FREE)}), 42)
    eff = effective_config("# /usr/lib/systemd/journald.conf.d/syslog.conf\nForwardToSyslog=yes\n# %s\n%s" % (
        JOURNALD_DROPIN, JOURNALD_TEXT))
    off = {"LoadState": "not-found"}
    ok(log_reading((JOURNALD_SHA256, 0o644), 1000, usage, off, off, eff)[0], "G-LOG on literals")
    ok(not log_reading((JOURNALD_SHA256, 0o644), 3000, usage, off, off, eff)[0]
       and not log_reading((JOURNALD_SHA256, 0o644), 1000, usage, {"LoadState": "loaded", "ActiveState": "active",
                                                                   "UnitFileState": "enabled"}, off, eff)[0],
       "G-LOG fails a journald that did not restart, and rsyslog running")
    ok(listening("tcp LISTEN 0 4096 0.0.0.0:22 0.0.0.0:* users:((\"sshd\",pid=1,fd=3))\n"
                 "udp UNCONN 0 0 127.0.0.53%lo:53 0.0.0.0:* users:((\"systemd-resolve\",pid=2,fd=13))\n")
       == [("tcp", "any", "22", "sshd"), ("udp", "loopback", "53", "systemd-resolve")], "listening, by class")
    ok(v6_state("", "") == {"global addresses": 0, "default routes": 0, "usable": 0}, "IPv6's state")
    ok(mask("a952bcbe-ec3b-4b5b-b8f9-11dae589608c") == "a952bcbe..." and "11dae589608c" not in said(
        {"code": "x", "message": "key a952bcbe-ec3b-4b5b-b8f9-11dae589608c and 0x0123456789abcdef01"})
       and "0123456789abcdef01" not in said({"message": "0x0123456789abcdef01"})
       and said({"error": {"code": "authentication_error", "details": "NOT_FOUND"}})
       == '{"code": "authentication_error", "details": "NOT_FOUND"}', "masks, and Kalshi's error envelope")
    ok(number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoTZ/TZ-57-k0-poly-second-look.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoTZ/TZ-58-other.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoReports/TZ-58-kalshi-host-report.md"],
                              OWN_TZ)[0], "NUMBER")
    ok(refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-58-kalshi-host\n")[1], "refs: this TZ's branch")
    ok(2 * -(-PEAK_BOUND * 1199 // 1000) == MEM_FLOOR and KH_FLOOR == 3321225472 and CAPTURE_FLOOR == 7795535636,
       "the floors' identities")
    ok(admits([{"start": "0.0000", "end": "1.0000", "step": "0.0100"}], Fr(1, 100))
       and admits([{"start": "0.0000", "end": "0.1000", "step": "0.0010"}], Fr(1, 100))
       and not admits([{"start": "0.0500", "end": "0.9500", "step": "0.0100"}], Fr(1, 100)), "admits")
    # the stand-in: G-RT, G-SPORT and G-STOP
    now = 1796000000.0
    lin = [{"start": "0.0000", "end": "1.0000", "step": "0.0100"}]

    def mk(t, ev, bid="0.2000", ask="0.2500", idx=0, close=now + 86400):
        return {"ticker": t, "event_ticker": ev, "market_type": "binary", "status": "active", "exchange_index": idx,
                "price_ranges": lin, "yes_bid_dollars": bid, "yes_ask_dollars": ask, "close_time": utc(close)}

    markets = ([mk("KXCRYPTO-A-1", "KXCRYPTO-A", idx=2), mk("KXMAKER-A-1", "KXMAKER-A"),
                mk("KXHIGHT-A-1", "KXHIGHT-A", bid="0.0500"), mk("KXHIGHZ-A-1", "KXHIGHZ-A", ask="0.2000"),
                mk("KXSOON-A-1", "KXSOON-A", close=now + 600)],
               [mk("KXHIGHT-B-1", "KXHIGHT-B"), mk("KXPOL-A-1", "KXPOL-A"), mk("KXSOCCER-A-1", "KXSOCCER-A")])

    def ser(t, category, volume="0.00", fee="quadratic"):
        return {"ticker": t, "category": category, "fee_type": fee, "volume_fp": volume}

    series = {"KXSOCCER": ser("KXSOCCER", "Sports"), "KXCRYPTO": ser("KXCRYPTO", "Crypto"),
              "KXHIGHT": ser("KXHIGHT", "Climate and Weather", "500.00"),
              "KXHIGHZ": ser("KXHIGHZ", "Climate and Weather", "900.00"),
              "KXSOON": ser("KXSOON", "Climate and Weather", "1000.00"),
              "KXMAKER": ser("KXMAKER", "Climate and Weather", "9999.00", "quadratic_with_maker_fees"),
              "KXPOL": ser("KXPOL", "Politics")}
    w, wc = select_w(lambda c: [x for x in series.values() if x["category"] == c],
                     lambda t: [m for page in markets for m in page if m["event_ticker"].split("-", 1)[0] == t], now)
    s, sc = select_s(iter(markets), lambda t: series.get(t), now)
    ok(w[0]["ticker"] == "KXHIGHT-B-1" and wc == {"categories": 1, "series": 3, "read": 3, "markets": 4}
       and s[0]["ticker"] == "KXSOCCER-A-1" and sc == {"pages": 2, "markets": 8, "candidates": 4, "series": 4},
       "select: class W by the volume traded as a number, a maker fee excluded; class S in the listing's order")
    ok(select_w(lambda c: [], lambda t: [], now) == (None, {"categories": 3, "series": 0, "read": 0, "markets": 0})
       and select_s(iter([[mk("KXPOL-B-1", "KXPOL-B")]]), lambda t: series.get(t), now)[0] is None,
       "select: none of a class within the bounds")
    kid = "a952bcbe-ec3b-4b5b-b8f9-11dae589608c"
    clock = [now]

    def sleep(s):
        clock[0] += s

    def run_case(**kw):
        fake = FakeKalshi(pub, kid, markets, series, **kw)
        k = Kalshi(fake, kid, seed, clock=lambda: clock[0], sleep=sleep, mono=lambda: clock[0])
        rec = roundtrip_flow(k, sleep, lambda: clock[0])
        return fake, rec, readings_of(rec)

    fake, rec, rd = run_case(refuse=("KXSOCCER-A-1",))
    ok(rd["G-RT"][0] and rd["G-STOP"][0] and rd["G-SPORT"] == "REFUSED" and fake.bad_sig == 0 and fake.v1 == 0
       and rec["rt"]["listed_after"] == 3 and rec["rt"]["gone_after"] == 3 and rec["left"] == []
       and rec["balance_resting"] == rec["balance_before"] - 1, "the round trip: G-RT and G-STOP PASS, the sports "
       "probe REFUSED, every request's signature verified, the lags read")
    ok("0123456789abcdef0123" not in json.dumps(rec, default=str) and kid not in json.dumps(rec, default=str),
       "the record carries no id whole")
    fake, rec, rd = run_case()
    ok(rd["G-SPORT"] == "ACCEPTED" and rd["G-RT"][0] and rd["G-STOP"][0], "the sports probe ACCEPTED")
    fake, rec, rd = run_case(never_list=True)
    ok(not rd["G-RT"][0] and not rd["G-STOP"][0] and rec["rt"]["listed_after"] is None
       and rec["stop"]["listed_after"] is None and rec["left"] == [], "an order never read back: G-RT and G-STOP "
       "FAIL, every order cancelled")
    fake, rec, rd = run_case(fill_on_create=True)
    ok(not rd["G-RT"][0] and rec["fills"] >= 1 and rec["positions"] >= 1, "an order filled: G-RT FAIL")
    fake, rec, rd = run_case(fail_create=True, lag_in=0)
    ok(rec["rt"].get("found_by_client_id") == 1 and rd["G-RT"][0] is False
       and rec["rt"]["create_status"] == 500 and rec["left"] == [], "a create's unknown outcome found by its "
       "client order id, cancelled, and G-RT FAIL")
    k = Kalshi(FakeKalshi(pub, kid, markets, series), kid, seed, clock=lambda: clock[0], sleep=sleep,
               mono=lambda: clock[0])
    ok(k.call("POST", "/portfolio/orders", body={}).status == 410, "the legacy write endpoint answers 410")
    # the hook
    for what, fn in (("an AF_INET6 socket", lambda: socket.socket(socket.AF_INET6, socket.SOCK_STREAM)),
                     ("a lookup in any family", lambda: socket.getaddrinfo(K_HOST, 443)),
                     ("a lookup of Kalshi's host in this mode", lambda: socket.getaddrinfo(K_HOST, 443,
                                                                                           socket.AF_INET)),
                     ("a write outside the work tree", lambda: open("/etc/tz58-selftest", "w")),
                     ("a listing under a capture's store", lambda: os.listdir(CAPTURE_MARK)),
                     ("the private key read in this mode", lambda: MODE.__setitem__(0, "host") or open(KEYFILE))):
        try:
            fn()
            ok(False, "the hook refuses %s" % what)
        except GuardError:
            ok(True, "the hook refuses %s" % what)
        finally:
            MODE[0] = "selftest"
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "host": (2, mode_host), "venues": (0, mode_venues), "files": (0, mode_files), "sshd": (0, mode_sshd),
         "verify": (0, mode_verify), "keygen": (0, mode_keygen), "keyid": (1, mode_keyid), "auth": (0, mode_auth),
         "roundtrip": (0, mode_roundtrip), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-58 %s %s, %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        out("PEAK %d bytes; refused by the hook %d; lookups %d; requests %d; exit %s" % (
            peak, len(REFUSED), COUNTS["lookups"], COUNTS["requests"], rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
