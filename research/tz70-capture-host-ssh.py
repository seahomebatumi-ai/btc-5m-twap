#!/usr/bin/env python3
"""TZ-70 - the capture host's SSH by key alone, and the recorder retired: the recorder's unit disabled and stopped,
its store kept as data; root's login on the capture host read - sshd's configuration in force, every login account's
keys and password state, the logins the journal accepted - and, where root takes a password, the Boss's own key from
Termius added and proved by his login, then root by key alone by a drop-in sorted first, under a guard that restores
the last state unless his next login by that key confirms it.

On the capture host, from /root/tz70-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-70, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store
    recorder LABEL    the recorder's unit, process, unit file and feed - counts alone; LABEL after: G-RECORDER
    ssh LABEL         sshd's configuration in force for root and every login account, the drop-ins, root's and every
                      login account's keys by fingerprint and password state by class, the logins the journal
                      accepted by account and method, the methods sshd offers; LABEL before: G-PRE; after: G-SSH
    boss              B-SSH, in the Boss's own terminal: his public key added and proved by his login, then root by
                      key alone under a guard, confirmed by his next login - or every change undone
    selftest          every rule of this file on literals and temporary trees; each mode on a tree of its own, under
                      that mode's own audit policy, the host's processes stood in by scripts on PATH

No mode prints an address, a password hash, a private key, a key's comment or a token; the host's address is printed
nowhere. Of the recorder's store it opens the manifests alone, which carry no price, size or outcome.

Written for CryptoTZ/TZ-70-capture-host-ssh.md, its capture-host modes TZ-73's instrument's under TZ-70's names. The
TZ is the specification.
"""

import base64
import datetime
import hashlib
import io
import json
import os
import pty
import re
import resource
import select
import shutil
import socket
import struct
import subprocess
import sys
import termios
import time

if not __debug__:
    sys.stderr.write("tz70: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz70-capture-host-ssh.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-14-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 93, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-70-"
OWN_TZ = "CryptoTZ/TZ-70-capture-host-ssh.md"
BRANCH = "tz-70-capture-host-ssh"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz70-work"
W = [WORK]                                # the work tree every mode writes under: WORK on the host, its own in a test
EARLIER = ()                              # no earlier TZ's tree stands: TZ-73's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"    # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/root/btc-recorder-svc", "/root/.ssh/kalshi-host",
             "/root/.ssh/kalshi-host.pub")
DISK_FLOOR = 4361691000                   # the capture host, while reclaim copies: the recorder's floor, 2,000,000,000
#                                           free, and one day of the consumer's drain, 2,361,691,000 (map section 6)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": "", "SYSTEMD_LESS": ""}
ROOT = [""]                               # the root every host path is read and written under: "" on the host
SLEEP = [time.sleep]                      # the probe's pause between its tries: the self-test's own in its run

# the recorder (map section 2.3; section 3, the units)
RECORDER = CAPTURE_MARK
RECORDER_5M = RECORDER + "/btc-updown-5m"
STREAMS = ("twap60", "twap30", "chainlink", "binance")
FEED_FROM = 1795996800                    # 2026-11-30 00:00:00 UTC: the venue asks a Chainlink key from it (item 188)
RECORDER_UNIT = "btc-recorder.service"
RECORDER_UNIT_FILE = "/etc/systemd/system/" + RECORDER_UNIT
RECORDER_UNIT_SHA = "3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1"   # map section 0's row
RECORDER_ARGV = ("/root/tz04a-env/venv/bin/python", "-B", "-u", "recorder.py")       # its ExecStart, whole

# sshd on the capture host (map section 7 items 183, 212 and 235; TZ-58's B-SSH)
SSHD_CONFIG = "/etc/ssh/sshd_config"
SSHD_D = "/etc/ssh/sshd_config.d"
INCLUDE_GLOB = SSHD_D + "/*.conf"
DROPIN = SSHD_D + "/00-btc-5m-twap.conf"
TMP_SUFFIX = ".tz70"
SSHD_TEXT = ("# btc-5m-twap, TZ-70: root by key alone on the capture host. Installed byte for byte as\n"
             "# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz70-capture-host-ssh.py; named to sort\n"
             "# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n"
             "PasswordAuthentication no\n"
             "KbdInteractiveAuthentication no\n"
             "PermitRootLogin prohibit-password\n")
SSHD_SHA256 = "f3ad5696e2155fb053b6a6556fcb995892114e4daa939bab2317790e06fbca4b"
SSHD_IN_FORCE = (("passwordauthentication", "no"), ("kbdinteractiveauthentication", "no"),
                 ("permitrootlogin", "without-password"), ("pubkeyauthentication", "yes"))
#   sshd -T prints prohibit-password as without-password: the first name OpenSSH 9.6's table holds for the value
NO_ROOT_PASSWORD = ("without-password", "prohibit-password", "no", "forced-commands-only")
AUTH_KEYWORDS = ("passwordauthentication", "kbdinteractiveauthentication", "challengeresponseauthentication",
                 "permitrootlogin", "pubkeyauthentication", "authenticationmethods", "usepam",
                 "permitemptypasswords", "match")
SHOWN = ("port", "permitrootlogin", "pubkeyauthentication", "passwordauthentication", "kbdinteractiveauthentication",
         "authenticationmethods", "usepam", "permitemptypasswords", "authorizedkeysfile", "maxauthtries")
METHODS_ONLY = ["publickey"]
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_/-]+)")
PROBE_HOST = "tz70.invalid"               # sshd -T's connection: a name no resolver answers
PROBE_ADDR = "192.0.2.70"                 # and an address of TEST-NET-1 (RFC 5737), never printed
AUTH_KEYS = "/root/.ssh/authorized_keys"
SSH_DIR = "/root/.ssh"
KEY_COMMENT = "boss-termius-tz70"
KEY_TYPES = ("ssh-ed25519", "ecdsa-sha2-nistp256", "ecdsa-sha2-nistp384", "ecdsa-sha2-nistp521", "ssh-rsa")
RSA_MIN_BITS = 3072
NOLOGIN = ("/usr/sbin/nologin", "/sbin/nologin", "/bin/false", "/usr/bin/false", "/bin/sync")
GUARD = "tz70-ssh-revert"
GUARD_S = 600                             # the guard: 600 s after it is armed the drop-in is removed and sshd reloaded
FIRST_WAIT_S = 900                        # the Boss's first login by his key, after it is added
SECOND_WAIT_S = 540                       # his next login, after root by key alone - inside the guard's 600 s
POLL_S = 3
ASK_TRIES = 3
ACCEPT_RE = re.compile(r"^Accepted (\S+) for (\S+) from (\S+) port ([0-9]+)")
FP_RE = re.compile(r"(SHA256:[A-Za-z0-9+/]{43})(?![A-Za-z0-9+/])")
FINAL_RE = re.compile(r"B-SSH (CONFIRMED|NOKEY|RESTORED|FAILED|ABORTED|REFUSED) exit=([0-9]+)$")
BOSS_EXIT = {"CONFIRMED": 0, "NOKEY": 4, "RESTORED": 5, "FAILED": 6, "ABORTED": 7, "REFUSED": 8}

# ---- the audit hook: TZ-70 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
SELF_TMP = [None]                         # the self-test's own tree, set by selftest alone
REFUSED = []
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim", "recorder", "ssh", "boss")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"),
         "recorder": ("systemctl",), "ssh": ("sshd", "ssh", "systemctl", "journalctl", "ip"),
         "boss": ("sshd", "ssh", "systemctl", "journalctl", "ip", "systemd-run"), "selftest": ()}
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


def _manifest(p, root):
    """Whether `p` is an interval's manifest of the recorder's store: the one file of it a mode opens. Pure."""
    base = root + RECORDER_5M + "/"
    if not p.startswith(base):
        return False
    parts = p[len(base):].split("/")
    return len(parts) == 2 and parts[0].isdigit() and parts[1] == "manifest.json"


def _keys_file(p, root):
    """Whether `p` is an account's authorized keys file - <home>/.ssh/authorized_keys or authorized_keys2. Pure."""
    return os.path.basename(p) in ("authorized_keys", "authorized_keys2") and \
        os.path.basename(os.path.dirname(p)) == ".ssh"


def _host_private_key(p, root):
    d, b = os.path.dirname(p), os.path.basename(p)
    return d == root + "/etc/ssh" and b.startswith("ssh_host_") and b.endswith("_key")


def _change_ok(mode, event, p, root):
    """Where a mode may remove, rename, make or chmod: the self-test its own tree; a capture mode its work tree; boss
    the drop-in and root's authorized keys by their temporary names, and root's SSH directory where it is absent. Pure."""
    if mode == "selftest":
        return SELF_TMP[0] is not None and _under(p, SELF_TMP[0])
    if mode == "boss":
        if _under(p, W[0]):
            return True
        if event == "os.rename":
            return p in (root + DROPIN + TMP_SUFFIX, root + DROPIN, root + AUTH_KEYS + TMP_SUFFIX, root + AUTH_KEYS)
        if event == "os.remove":
            return p in (root + DROPIN, root + DROPIN + TMP_SUFFIX, root + AUTH_KEYS + TMP_SUFFIX)
        if event == "os.chmod":
            return p in (root + DROPIN + TMP_SUFFIX, root + AUTH_KEYS + TMP_SUFFIX, root + SSH_DIR)
        if event == "os.mkdir":
            return p == root + SSH_DIR
        return False
    if mode in CAPTURE_MODES:
        return _under(p, W[0])
    return False


def policy(mode, event, args, root=""):
    """None where TZ-70 section 2 allows the event in this mode; otherwise the reason it is refused. Every host path is
    taken under `root` - "" on the host, a self-test's tree in its run. Pure."""
    if event == "socket.__new__":
        return "a socket of family %r in mode %s: no mode of this file makes a request" % (
            args[1] if len(args) > 1 else None, mode)
    if event == "socket.getaddrinfo":
        return "a lookup in mode %s" % mode
    if event == "socket.connect":
        return "a connection in mode %s" % mode
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p and mode == "selftest" and SELF_TMP[0] is not None and _under(p, SELF_TMP[0]):
            return None
        if p and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or another unit's own tree"
        if p and _under(p, root + RECORDER):
            return None if (mode == "recorder" and p == root + RECORDER_5M) else \
                "a listing of the recorder's store in mode %s" % mode
        if p and _under(p, root + SSH_DIR):
            return "a listing of root's SSH files"
        if p and _under(p, root + SSHD_D) and mode not in ("ssh", "boss", "selftest"):
            return "a listing of sshd's drop-ins in mode %s" % mode
        return None
    if event in CHANGE_EVENTS:
        n = 1 if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                           "shutil.rmtree") else 2
        raw = [os.fsdecode(a) for a in args[:n] if isinstance(a, (str, bytes))]
        for a in raw:
            if not a.startswith("/"):
                return "%s of a relative path, %r: every change names an absolute path" % (event, a)
        for p in (os.path.normpath(a) for a in raw):
            if any(_under(p, r) for r in PROTECTED) or _under(p, root + RECORDER):
                return "%s of %s: a capture's or another unit's own tree" % (event, p)
            if not _change_ok(mode, event, p, root):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        writing = _writing(wmode, flags)
        if mode == "selftest" and SELF_TMP[0] is not None and _under(p, SELF_TMP[0]):
            return None                  # the self-test's own tree: its fixtures read and written by the self-test
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or another unit's own tree"
        if _under(p, root + RECORDER):
            if mode == "recorder" and _manifest(p, root) and not writing:
                return None
            return "an open of %s in mode %s: the recorder's manifests alone, read by recorder alone" % (p, mode)
        if _host_private_key(p, root):
            return "an open of a host's private key"
        if p == root + "/etc/shadow":
            return None if (mode == "ssh" and not writing) else "an open of /etc/shadow in mode %s" % mode
        if _under(p, root + SSH_DIR):
            if p == root + AUTH_KEYS and not writing and mode in ("ssh", "boss"):
                return None
            if p == root + AUTH_KEYS + "2" and not writing and mode == "ssh":
                return None
            if p == root + AUTH_KEYS + TMP_SUFFIX and mode == "boss" and _exclusive(wmode, flags):
                return None
            return "an open of %s in mode %s: root's authorized keys alone" % (p, mode)
        if _keys_file(p, root) and not writing and mode == "ssh":
            return None
        if _under(p, root + "/etc/ssh"):
            if writing:
                return None if (mode == "boss" and p == root + DROPIN + TMP_SUFFIX and _exclusive(wmode, flags)) \
                    else "a write to %s in mode %s" % (p, mode)
            return None if mode in ("ssh", "boss", "selftest") else "an open of sshd's files in mode %s" % mode
        if writing:
            if mode == "selftest":
                return None if SELF_TMP[0] is not None and _under(p, SELF_TMP[0]) else "a write to %s" % p
            if mode in CAPTURE_MODES and _under(p, W[0]):
                return None
            if mode == "reclaim" and _under(p, FORENSICS) and _exclusive(wmode, flags):
                return None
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


def run(argv, timeout=20, stdin=None):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=stdin,
                        env=dict(os.environ, **SHOW_ENV), errors="replace")
    return cp.returncode, cp.stdout, cp.stderr


def run_read(argv, timeout=20):
    """`run`, guarded: a command the host does not run, or that outlasts its bound, is a fact unreadable -
    (None, '', why) - never the end of the read (map section 7 item 240). A refusal by the hook is not caught."""
    try:
        return run(argv, timeout=timeout, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "", "unreadable: past %d s" % timeout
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


def mask(text):
    """A host's text as this file prints it: every IPv4 address masked. Pure."""
    return IPV4.sub("<ipv4>", str(text))


def remove_tree(top):
    """A tree removed bottom-up by absolute paths, a link never followed - never shutil.rmtree, whose removals name a
    path relative to a directory's descriptor, which the hook cannot read."""
    for dirpath, dirnames, filenames in os.walk(top, topdown=False):
        for name in filenames + [d for d in dirnames if os.path.islink(os.path.join(dirpath, d))]:
            os.remove(os.path.join(dirpath, name))
        for name in dirnames:
            p = os.path.join(dirpath, name)
            if not os.path.islink(p):
                os.rmdir(p)
    os.rmdir(top)


def write_json(path, doc):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(doc, sort_keys=True, indent=1) + "\n")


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


def literal_reading(sha_by):
    """This file's one literal of a committed artifact against map section 0's frozen row it quotes. Pure."""
    return {"RECORDER_UNIT_SHA deploy/systemd/btc-recorder.service":
            sha_by.get("deploy/systemd/btc-recorder.service") == RECORDER_UNIT_SHA,
            "SSHD_SHA256 SSHD_TEXT": sha256_bytes(SSHD_TEXT.encode("utf-8")) == SSHD_SHA256}


def _ssh_string(blob, off):
    assert off + 4 <= len(blob), "the key's blob ends inside a length"
    n = struct.unpack(">I", blob[off:off + 4])[0]
    assert off + 4 + n <= len(blob), "the key's blob ends inside a field"
    return blob[off + 4:off + 4 + n], off + 4 + n


def fingerprint(blob):
    """OpenSSH's SHA256 fingerprint of a key's blob. Pure."""
    return "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode("ascii").rstrip("=")


def key_of(ktype, b64):
    """(type, blob, fingerprint, bits) of a key given as its type and base64, or ValueError. Pure."""
    if ktype not in KEY_TYPES:
        raise ValueError("a key of type %r: ED25519, ECDSA or RSA of %d bits or more alone" % (ktype[:40],
                                                                                              RSA_MIN_BITS))
    try:
        blob = base64.b64decode(b64, validate=True)
        inner, off = _ssh_string(blob, 0)
        assert inner.decode("ascii") == ktype, "the blob names another type"
        if ktype == "ssh-ed25519":
            pk, off = _ssh_string(blob, off)
            assert len(pk) == 32, "an ED25519 key of %d bytes" % len(pk)
            bits = 256
        elif ktype.startswith("ecdsa-"):
            curve, off = _ssh_string(blob, off)
            assert curve.decode("ascii") == ktype.rsplit("-", 1)[1], "the curve differs"
            pt, off = _ssh_string(blob, off)
            bits = {"nistp256": 256, "nistp384": 384, "nistp521": 521}[curve.decode("ascii")]
        else:
            e, off = _ssh_string(blob, off)
            n, off = _ssh_string(blob, off)
            bits = int.from_bytes(n, "big").bit_length()
            assert bits >= RSA_MIN_BITS, "an RSA key of %d bits: %d or more" % (bits, RSA_MIN_BITS)
        assert off == len(blob), "bytes after the key"
    except (ValueError, AssertionError, UnicodeDecodeError, KeyError, struct.error) as exc:
        raise ValueError(str(exc) or type(exc).__name__)
    return ktype, blob, fingerprint(blob), bits


def pubkey_line(line):
    """The Boss's one public key line, read strictly: one line, no private key, no options, a known type whose blob
    names it - (type, blob, fingerprint, bits) or ValueError with the reason. Pure."""
    if not isinstance(line, str):
        raise ValueError("no line")
    s = line.strip()
    if "PRIVATE KEY" in s.upper() or s.startswith("-----"):
        raise ValueError("a private key: the PUBLIC line alone")
    if not s or "\n" in s or "\r" in s:
        raise ValueError("one line alone")
    f = s.split()
    if len(f) < 2:
        raise ValueError("a type and the key")
    return key_of(f[0], f[1])


def keys_lines(text):
    """Each key line of an authorized_keys text: its type, bits and fingerprint, whether it carries options and a
    comment - never the comment or the options themselves. Pure."""
    rows = []
    for ln in (text or "").split("\n"):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        f = s.split()
        i = next((k for k, w in enumerate(f) if w in KEY_TYPES or w.startswith("sk-") or w.startswith("ssh-")
                  or w.startswith("ecdsa-")), None)
        if i is None or i + 1 >= len(f):
            rows.append({"parsed": False})
            continue
        try:
            t, _blob, fp, bits = key_of(f[i], f[i + 1])
        except ValueError:
            try:
                blob = base64.b64decode(f[i + 1], validate=True)
                t, fp, bits = f[i], fingerprint(blob), None
            except ValueError:
                rows.append({"parsed": False})
                continue
        rows.append({"parsed": True, "type": t, "bits": bits, "fp": fp, "options": i > 0, "comment": len(f) > i + 2})
    return rows


def effective_of(text):
    """sshd -T's text as keyword -> its first value, and keyword -> its count. Pure."""
    first, count = {}, {}
    for ln in (text or "").split("\n"):
        f = ln.strip().split(None, 1)
        if not f:
            continue
        k = f[0].lower()
        count[k] = count.get(k, 0) + 1
        first.setdefault(k, f[1].strip() if len(f) > 1 else "")
    return first, count


def config_lines(text):
    """Of sshd_config's text: the line numbers of its Include of the drop-ins, every line that sets an authentication
    keyword - (number, keyword, value) - and the count of its Match lines. Pure."""
    includes, setters, matches = [], [], 0
    for i, ln in enumerate((text or "").split("\n"), 1):
        f = ln.strip().split(None, 1)
        if not f or f[0].startswith("#"):
            continue
        k = f[0].lower()
        v = f[1].strip() if len(f) > 1 else ""
        if k == "include":
            includes.append((i, v))
        elif k == "match":
            matches += 1
        if k in AUTH_KEYWORDS and k != "match":
            setters.append((i, k, v))
    return includes, setters, matches


def include_first(includes, setters):
    """Whether one Include of the drop-ins' glob stands before every line of sshd_config that sets one of the three
    keywords the drop-in sets: else a line before it would win, sshd keeping the first value it reads. Pure."""
    own = [n for n, v in includes if INCLUDE_GLOB in v.split()]
    three = [n for n, k, _v in setters if k in ("passwordauthentication", "kbdinteractiveauthentication",
                                                "permitrootlogin", "challengeresponseauthentication")]
    return bool(own) and all(min(own) < n for n in three)


def shadow_class(field):
    """A password field's class, never the field: P a usable hash, L locked, NP empty. Pure."""
    if field is None:
        return "?"
    if field == "":
        return "NP"
    if field.startswith("!") or field.startswith("*"):
        return "L"
    if field.startswith("$"):
        return "P"
    return "?"


def accounts_of(passwd_text, shadow_text):
    """Every account with a login shell: name, uid, shell, home and its password's class. Pure."""
    cls = {}
    for ln in (shadow_text or "").split("\n"):
        f = ln.split(":")
        if len(f) >= 2 and f[0]:
            cls[f[0]] = shadow_class(f[1])
    rows = []
    for ln in (passwd_text or "").split("\n"):
        f = ln.split(":")
        if len(f) >= 7 and f[0] and f[6] not in NOLOGIN and f[6]:
            rows.append({"name": f[0], "uid": int(f[2]) if f[2].isdigit() else None, "shell": f[6], "home": f[5],
                         "password": cls.get(f[0], "?")})
    return rows


def accepted_of(text):
    """Every acceptance in journalctl's JSON lines: (realtime in microseconds, method, user, address, fingerprint or
    None). The address is kept for counting and never printed. Pure."""
    rows = []
    for ln in (text or "").split("\n"):
        if not ln.strip():
            continue
        try:
            doc = json.loads(ln)
        except ValueError:
            continue
        msg = doc.get("MESSAGE")
        if isinstance(msg, list):
            msg = bytes(x & 255 for x in msg if isinstance(x, int)).decode("utf-8", "replace")
        if not isinstance(msg, str):
            continue
        m = ACCEPT_RE.match(msg)
        if not m:
            continue
        try:
            t = int(doc.get("__REALTIME_TIMESTAMP"))
        except (TypeError, ValueError):
            continue
        fp = FP_RE.search(msg)
        rows.append((t, m.group(1), m.group(2), m.group(3), fp.group(1) if fp else None))
    return rows


def accept_summary(rows):
    """By account and method: the count, the distinct addresses' count, the first and the last; and by key, of the
    acceptances by key. No address. Pure."""
    by, keys = {}, {}
    for t, method, user, addr, fp in rows:
        s = by.setdefault((user, method), {"count": 0, "addrs": set(), "first": t, "last": t})
        s["count"] += 1
        s["addrs"].add(addr)
        s["first"], s["last"] = min(s["first"], t), max(s["last"], t)
        if fp:
            k = keys.setdefault((user, fp), {"count": 0, "first": t, "last": t})
            k["count"] += 1
            k["first"], k["last"] = min(k["first"], t), max(k["last"], t)
    for s in by.values():
        s["addrs"] = len(s["addrs"])
    return by, keys


def password_users(by):
    """The accounts that logged in by a password or by keyboard-interactive. Pure."""
    return sorted({u for (u, m) in by if m == "password" or m.startswith("keyboard-interactive")})


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text or "")))


def keyonly(eff_root, eff_others, methods):
    """Whether root and every login account are refused a password already. Pure."""
    def no_pw(e):
        return e.get("passwordauthentication") == "no" and e.get("kbdinteractiveauthentication") == "no"
    return (no_pw(eff_root) and eff_root.get("permitrootlogin") in NO_ROOT_PASSWORD
            and all(no_pw(e) for e in eff_others.values())
            and bool(methods) and all(not ({"password", "keyboard-interactive"} & set(m.split(","))) for m in methods))


def pre_verdict(f):
    """G-PRE over the facts `ssh before` read: KEYONLY - nothing to change; OPEN - B-SSH may run; HOLD - it may not,
    with every reason. Pure."""
    if f.get("sshd_t") == 0 and keyonly(f.get("eff_root") or {}, f.get("eff_others") or {}, f.get("methods")):
        return "KEYONLY", []
    why = []
    if f.get("sshd_t") != 0:
        why.append("sshd -t does not pass on the configuration standing")
    if not f.get("eff_root"):
        why.append("sshd -T unreadable")
    if not f.get("include_first"):
        why.append("no Include of %s before every line of sshd_config that sets a password keyword" % INCLUDE_GLOB)
    if f.get("matches", 1) != 0:
        why.append("a Match block in sshd's files: the drop-in's settings would not bind every connection")
    if f.get("dropin") != "absent":
        why.append("the drop-in %s stands already" % DROPIN)
    if f.get("guard") != "inactive":
        why.append("the guard %s.timer is not inactive" % GUARD)
    if not f.get("journal_ok"):
        why.append("the journal's acceptances unreadable")
    if f.get("others_by_password"):
        why.append("an account other than root logs in by password: %s" % ",".join(f["others_by_password"]))
    if not f.get("methods"):
        why.append("the methods sshd offers unreadable")
    if f.get("sshd_d_listing") is None:
        why.append("sshd's drop-ins unreadable")
    return ("HOLD", why) if why else ("OPEN", [])


def ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, boss_fp, root_fps, boss_seen):
    """G-SSH's K1 to K6 after B-SSH: `dropin` the drop-in's (SHA-256, mode, uid) or None. Pure."""
    checks = {"K1 the drop-in at its SHA-256, 0644, root's": dropin == (SSHD_SHA256, 0o644, 0)}
    checks["K2 root, from an address outside: " + ", ".join("%s %s" % kv for kv in SSHD_IN_FORCE)] = all(
        eff_root.get(k) == v for k, v in SSHD_IN_FORCE)
    checks["K3 every login account refused a password"] = bool(eff_others) and all(
        e.get("passwordauthentication") == "no" and e.get("kbdinteractiveauthentication") == "no"
        for e in eff_others.values())
    checks["K4 %s alone offered" % ",".join(METHODS_ONLY)] = methods == METHODS_ONLY
    checks["K5 the guard inactive and sshd -t passing"] = guard == "inactive" and sshd_t == 0
    checks["K6 the Boss's key among root's, and his login by it after the reload"] = bool(boss_fp) and \
        boss_fp in root_fps and bool(boss_seen)
    return all(checks.values()), checks


def recorder_reading(props, procs, unit_sha, want=RECORDER_UNIT_SHA):
    """G-RECORDER's five checks after B-RECORDER. Pure."""
    checks = {"R1 ActiveState inactive": props.get("ActiveState") == "inactive",
              "R2 UnitFileState disabled": props.get("UnitFileState") == "disabled",
              "R3 MainPID 0": props.get("MainPID") == "0",
              "R4 no process runs the recorder's command line": procs == [],
              "R5 its unit file kept, byte for byte": unit_sha == want}
    return all(checks.values()), checks


def feed_counts(rows):
    """Of (T0, {stream: messages}) rows: the intervals, those holding any message, by stream, and the last that holds
    one. Pure."""
    by = {s: sum(1 for _t, m in rows if m.get(s, 0) > 0) for s in STREAMS}
    anyrow = [t for t, m in rows if any(m.get(s, 0) > 0 for s in STREAMS)]
    return {"intervals": len(rows), "with_any": len(anyrow), "by_stream": by, "last_with_any": max(anyrow)
            if anyrow else None}


def final_reading(text):
    """Every final line of B-SSH's log, in order: (verdict, exit). Pure."""
    return [(m.group(1), int(m.group(2))) for m in (FINAL_RE.search(ln) for ln in (text or "").split("\n")) if m]

# ---- the capture host's modes, TZ-73's under TZ-70's names -----------------------------------------------------------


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
    lit = literal_reading({r[0]: r[4] for r in rows if r[3] == "frozen"})
    for k, v in sorted(lit.items()):
        out("LITERAL %s: %s" % (k, "equal" if v else "DIFFERS"))
    assert all(lit.values()), "BLOCKED: a literal of this file differs from what it quotes"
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

# ---- the recorder: read, and G-RECORDER after B-RECORDER --------------------------------------------------------------


def unit_props(unit, extra=()):
    rc, so, se = run_read(["systemctl", "show", unit, "-p", "Id", "-p", "LoadState", "-p", "MainPID", "-p",
                           "NRestarts", "-p", "ActiveState", "-p", "SubState", "-p", "UnitFileState", "-p",
                           "ActiveEnterTimestamp", "-p", "InactiveEnterTimestamp", "-p", "Result"] + list(extra))
    return props_of(so) if rc == 0 else {"unreadable": mask(se.strip()[:200])}


def recorder_procs(root=None):
    """The processes whose command line is the recorder's ExecStart, whole: their pids."""
    root = ROOT[0] if root is None else root
    found = []
    for pid in sorted((p for p in (names_in(root + "/proc") or []) if p.isdigit()), key=int):
        try:
            with open("%s/proc/%s/cmdline" % (root, pid), "rb") as fh:
                argv = tuple(a.decode("utf-8", "replace") for a in fh.read().split(b"\0") if a)
        except OSError:
            continue
        if argv == RECORDER_ARGV:
            found.append(int(pid))
    return found


def feed_rows(root=None):
    """(T0, {stream: messages}) of every interval of the recorder's store opening at FEED_FROM or later that holds a
    manifest - read from the manifests alone; and the count of intervals opening then or later."""
    root = ROOT[0] if root is None else root
    names = names_in(root + RECORDER_5M)
    if names is None:
        return None, None
    t0s = sorted(int(n) for n in names if n.isdigit() and int(n) >= FEED_FROM)
    rows = []
    for t in t0s:
        p = "%s/%d/manifest.json" % (root + RECORDER_5M, t)
        if not os.path.isfile(p):
            continue
        try:
            with open(p, encoding="utf-8") as fh:
                s = json.load(fh).get("streams") or {}
        except (OSError, ValueError):
            continue
        rows.append((t, {k: int((s.get(k) or {}).get("messages") or 0) for k in STREAMS}))
    return rows, len(t0s)


def mode_recorder(label, want=RECORDER_UNIT_SHA):
    assert label in ("before", "after"), "recorder takes before or after"
    root = ROOT[0]
    props = unit_props(RECORDER_UNIT)
    for k in sorted(props):
        out("RECORDER %s %s=%s" % (label, k, props[k]))
    procs = recorder_procs()
    unit_sha = sha_of(root + RECORDER_UNIT_FILE)
    out("RECORDER %s processes on its command line: %d; its unit file %s, %s" % (
        label, len(procs), file_state(root + RECORDER_UNIT_FILE),
        "at map section 0's SHA-256" if unit_sha == want else "OTHER: %s" % unit_sha))
    rows, n = feed_rows()
    if rows is None:
        out("RECORDER %s the store's intervals: unreadable" % label)
        fc = None
    else:
        fc = feed_counts(rows)
        out("RECORDER %s intervals opening from %s: %d, with a manifest %d, holding any message %d; by stream %s; "
            "the last holding one %s" % (label, utc(FEED_FROM), n, fc["intervals"], fc["with_any"],
                                         " ".join("%s %d" % (s, fc["by_stream"][s]) for s in STREAMS),
                                         utc(fc["last_with_any"]) if fc["last_with_any"] else "none"))
    write_json(os.path.join(W[0], "state", "recorder-%s.json" % label),
               {"props": props, "procs": len(procs), "unit_sha": unit_sha, "feed": fc, "intervals_from": n})
    if label == "before":
        return 0
    good, checks = recorder_reading(props, procs, unit_sha, want)
    for k, v in checks.items():
        out("G-RECORDER %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-RECORDER %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- sshd: read, G-PRE before B-SSH and G-SSH after it --------------------------------------------------------------


def sshd_t():
    rc, _so, se = run_read(["sshd", "-t"])
    return rc, mask(se.strip()[:300])


def sshd_effective(user):
    rc, so, se = run_read(["sshd", "-T", "-C", "user=%s,host=%s,addr=%s" % (user, PROBE_HOST, PROBE_ADDR)])
    return effective_of(so)[0] if rc == 0 else {}


def guard_state():
    rc, so, _se = run_read(["systemctl", "is-active", GUARD + ".timer"])
    if rc is None:
        return "unreadable"
    return "active" if rc == 0 and so.strip() == "active" else "inactive"


def global_ipv4():
    rc, so, _se = run_read(["ip", "-4", "-o", "addr", "show", "scope", "global"])
    return re.findall(r"\binet ([0-9.]+)/", so) if rc == 0 else []


def probe_methods(port, tries=5, sleep=None):
    """The methods sshd offers root, read by connections from this host that offer no key and answer no prompt -
    to loopback first, then to each global address of the host - and which address answered, never the address."""
    sleep = sleep or SLEEP[0]
    targets = [("loopback", "127.0.0.1")] + [("a global address of the host, #%d" % (i + 1), a)
                                              for i, a in enumerate(global_ipv4())]
    for k in range(tries):
        for name, addr in targets:
            rc, so, se = run_read(["ssh", "-F", "/dev/null", "-T", "-v", "-p", str(port), "-o", "BatchMode=yes",
                                   "-o", "ConnectTimeout=10", "-o", "PubkeyAuthentication=no", "-o",
                                   "PreferredAuthentications=password,keyboard-interactive", "-o",
                                   "NumberOfPasswordPrompts=0", "-o", "StrictHostKeyChecking=no", "-o",
                                   "UserKnownHostsFile=/dev/null", "-o", "GlobalKnownHostsFile=/dev/null",
                                   "root@" + addr, "true"], timeout=40)
            found = methods_of(so + "\n" + se)
            if found:
                return found, name
        if k + 1 < tries:
            sleep(1)
    return [], "none answered"


def journal_accepts(since=None, timeout=1800):
    argv = ["journalctl", "-o", "json", "--no-pager", "-g", "^Accepted ", "SYSLOG_IDENTIFIER=sshd",
            "SYSLOG_IDENTIFIER=sshd-session"]
    if since is not None:
        argv[4:4] = ["--since", "@%d" % (int(since) - 1)]
    rc, so, se = run_read(argv, timeout=timeout)
    if rc is None:
        return None, mask(se)
    if rc != 0 and not so.strip():
        return ([] if "No entries" in se or not se.strip() else None), mask(se.strip()[:200])
    return accepted_of(so), ""


def journal_head():
    rc, so, _se = run_read(["journalctl", "--list-boots", "--no-pager"], timeout=120)
    if rc != 0:
        return None
    m = re.search(r"([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2})", so)
    return m.group(1) if m else None


def btmp_records(root):
    rows = []
    for p in ("/var/log/btmp", "/var/log/btmp.1"):
        try:
            rows.append((p, os.path.getsize(root + p) // 384))
        except OSError:
            rows.append((p, None))
    return rows


def ssh_facts(with_journal=True):
    """Every fact `ssh` reads, each guarded: a fact the host does not yield is None or empty and fails its condition,
    never ending the read."""
    root = ROOT[0]
    f = {}
    f["sshd_t"], f["sshd_t_err"] = sshd_t()
    accts = accounts_of(read_text(root + "/etc/passwd", ""), read_text(root + "/etc/shadow", ""))
    f["accounts"] = accts
    f["eff_root"] = sshd_effective("root")
    f["eff_others"] = {a["name"]: sshd_effective(a["name"]) for a in accts if a["name"] != "root"}
    main_text = read_text(root + SSHD_CONFIG)
    includes, setters, matches = config_lines(main_text)
    listing = names_in(root + SSHD_D)
    f["sshd_d_listing"] = listing
    drops = []
    for name in listing or []:
        p = os.path.join(root + SSHD_D, name)
        _inc, st, mt = config_lines(read_text(p, "") if name.endswith(".conf") else "")
        matches += mt
        drops.append({"name": name, "state": file_state(p), "sha": sha_of(p),
                      "sets": [(k, v) for _n, k, v in st], "included": name.endswith(".conf")})
    f["main"] = {"present": main_text is not None, "includes": includes, "setters": setters}
    f["dropins"] = drops
    f["matches"] = matches if main_text is not None else None
    f["include_first"] = include_first(includes, setters)
    f["dropin"] = file_state(root + DROPIN)
    f["guard"] = guard_state()
    f["ssh_service"] = {k: unit_props("ssh.service").get(k) for k in ("ActiveState", "UnitFileState", "MainPID")}
    f["ssh_socket"] = {k: unit_props("ssh.socket").get(k) for k in ("ActiveState", "UnitFileState")}
    port = (f["eff_root"].get("port") or "22").split()[0]
    f["methods"], f["methods_from"] = probe_methods(port)
    keys = {}
    for a in accts:
        home = a["home"] if a["name"] != "root" else "/root"
        keys[a["name"]] = {fn: keys_lines(read_text(root + home + "/.ssh/" + fn)) if os.path.isfile(
            root + home + "/.ssh/" + fn) else None for fn in ("authorized_keys", "authorized_keys2")}
    f["keys"] = keys
    f["btmp"] = btmp_records(root)
    if with_journal:
        t = time.monotonic()
        rows, err = journal_accepts()
        f["journal_s"] = round(time.monotonic() - t, 1)
        f["journal_ok"] = rows is not None
        f["journal_err"] = err
        f["journal_head"] = journal_head()
        by, kbs = accept_summary(rows or [])
        f["accepts"] = [{"user": u, "method": m, "count": s["count"], "addresses": s["addrs"], "first": s["first"],
                         "last": s["last"]} for (u, m), s in sorted(by.items())]
        f["accepts_by_key"] = [{"user": u, "fp": fp, "count": s["count"], "first": s["first"], "last": s["last"]}
                               for (u, fp), s in sorted(kbs.items())]
        f["others_by_password"] = [u for u in password_users(by) if u != "root"]
    return f


def print_facts(label, f):
    out("SSH %s sshd -t exit %s%s" % (label, f["sshd_t"], (": " + f["sshd_t_err"]) if f["sshd_t_err"] else ""))
    for k in SHOWN:
        out("SSH %s in force for root, from an address outside: %s %s" % (label, k, f["eff_root"].get(k, "-")))
    for name, e in sorted(f["eff_others"].items()):
        out("SSH %s in force for %s: passwordauthentication %s, kbdinteractiveauthentication %s" % (
            label, name, e.get("passwordauthentication", "-"), e.get("kbdinteractiveauthentication", "-")))
    out("SSH %s sshd_config: %s; Include lines %s; lines setting an authentication keyword %s; Match lines in "
        "sshd's files %s" % (label, "present" if f["main"]["present"] else "ABSENT", f["main"]["includes"],
                             f["main"]["setters"], f["matches"]))
    out("SSH %s the drop-ins' directory: %s" % (label, f["sshd_d_listing"]))
    for d in f["dropins"]:
        out("SSH %s drop-in %s: %s sha256 %s, read by sshd %s, sets %s" % (label, d["name"], d["state"], d["sha"],
                                                                         d["included"], d["sets"]))
    out("SSH %s Include of the drop-ins before every password keyword of sshd_config: %s" % (label,
                                                                                        f["include_first"]))
    out("SSH %s %s: %s; guard %s.timer: %s" % (label, DROPIN, f["dropin"], GUARD, f["guard"]))
    out("SSH %s ssh.service %s; ssh.socket %s" % (label, f["ssh_service"], f["ssh_socket"]))
    out("SSH %s methods sshd offers root: %s (read from %s)" % (label, f["methods"], f["methods_from"]))
    for a in f["accounts"]:
        out("SSH %s account %s uid %s shell %s password %s" % (label, a["name"], a["uid"], a["shell"],
                                                              a["password"]))
    for name in sorted(f["keys"]):
        for fn, rows in sorted(f["keys"][name].items()):
            if rows is None:
                out("SSH %s %s's %s: absent" % (label, name, fn))
                continue
            out("SSH %s %s's %s: %d key lines" % (label, name, fn, len(rows)))
            for i, r in enumerate(rows, 1):
                out("SSH %s %s's %s #%d: %s" % (label, name, fn, i, ("%s %s bits %s, options %s, comment %s" % (
                    r["type"], r["bits"], r["fp"], "yes" if r["options"] else "no",
                    "yes" if r["comment"] else "no")) if r["parsed"] else "a line this read does not parse"))
    for p, n in f["btmp"]:
        out("SSH %s %s: %s failed login records" % (label, p, "absent" if n is None else n))
    if "journal_ok" in f:
        out("SSH %s the journal from %s, read in %s s: %s" % (label, f["journal_head"], f["journal_s"],
                                                             "read" if f["journal_ok"] else "UNREADABLE " +
                                                             f["journal_err"]))
        for a in f["accepts"]:
            out("SSH %s accepted %s by %s: %d logins from %d addresses, the first %s, the last %s" % (
                label, a["user"], a["method"], a["count"], a["addresses"], utc(a["first"] / 1e6),
                utc(a["last"] / 1e6)))
        for k in f["accepts_by_key"]:
            out("SSH %s accepted %s by the key %s: %d logins, the first %s, the last %s" % (
                label, k["user"], k["fp"], k["count"], utc(k["first"] / 1e6), utc(k["last"] / 1e6)))
        out("SSH %s accounts other than root that logged in by password: %s" % (label, f["others_by_password"]))


def root_fps(f):
    return [r["fp"] for rows in (f["keys"].get("root") or {}).values() if rows for r in rows if r.get("parsed")]


def mode_ssh(label):
    assert label in ("before", "after"), "ssh takes before or after"
    f = ssh_facts(with_journal=label == "before")
    print_facts(label, f)
    write_json(os.path.join(W[0], "state", "ssh-%s.json" % label), f)
    if label == "before":
        verdict, why = pre_verdict(f)
        for w in why:
            out("G-PRE reason: %s" % w)
        out("G-PRE %s" % verdict)
        return 4 if verdict == "HOLD" else 0
    bdoc0 = read_text(os.path.join(W[0], "state", "ssh-before.json"))
    if bdoc0 and pre_verdict(json.loads(bdoc0))[0] == "KEYONLY":
        good = f["sshd_t"] == 0 and keyonly(f["eff_root"], f["eff_others"], f["methods"])
        out("G-SSH KEYONLY %s: root and every login account refused a password, as before B-SSH" % (
            "PASS" if good else "FAIL"))
        return 0 if good else 4
    boss = read_text(os.path.join(W[0], "state", "ssh-boss.json"))
    bdoc = json.loads(boss) if boss else {}
    seen = []
    if bdoc.get("fp") and bdoc.get("reload_at"):
        rows, _err = journal_accepts(since=bdoc["reload_at"], timeout=120)
        seen = [r for r in rows or [] if r[1] == "publickey" and r[2] == "root" and r[4] == bdoc["fp"]
                and r[0] >= int(bdoc["reload_at"] * 1e6)]
    try:
        st = os.lstat(ROOT[0] + DROPIN)
        dstate = (sha_of(ROOT[0] + DROPIN), st.st_mode & 0o7777, st.st_uid)
    except OSError:
        dstate = None
    good, checks = ssh_reading(dstate, f["eff_root"], f["eff_others"] or {"(none but root)": f["eff_root"]},
                               f["methods"], f["guard"], f["sshd_t"], bdoc.get("fp"), root_fps(f), seen)
    for k, v in checks.items():
        out("G-SSH %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- B-SSH: the Boss's own terminal ---------------------------------------------------------------------------------

RU = {
    "intro": "ТЗ-70: вход на сервер в Варшаве — только по ключу.\n"
             "Вставьте ПУБЛИЧНЫЙ ключ из Termius (Keychain → ваш ключ → Copy public key) и нажмите Enter:",
    "again": "Это не публичный ключ (%s). В Termius: Keychain → ключ → Copy public key. Ещё раз:",
    "added": "Ключ добавлен: %s.\nТеперь в Termius откройте НОВОЕ подключение к серверу в Варшаве — оно войдёт по ключу. "
             "Это окно не закрывайте; если оно закроется — вставьте ту же строку снова. Жду до 15 минут.",
    "present": "Этот ключ уже стоит на сервере: %s.\nОткройте в Termius НОВОЕ подключение к серверу в Варшаве. Жду до "
               "15 минут.",
    "password": "Вход был по паролю, а не по ключу. В Termius у сервера в Варшаве: Edit → Key → выберите этот ключ, "
                "затем снова откройте новое подключение.",
    "proved": "Вход по ключу виден. Выключаю вход по паролю…",
    "keyonly": "Готово: вход по паролю выключен. Откройте ЕЩЁ ОДНО новое подключение к серверу в Варшаве — ключом. "
               "Если его не будет 9 минут, сервер сам вернёт вход по паролю — ничего не потеряется.",
    "confirmed": "Подтверждено: на сервер в Варшаве теперь входят только по ключу. Консоль Vultr с паролем root "
                 "работает как прежде.",
    "nokey": "За 15 минут входа по ключу не было — ничего не изменено, пароль работает как раньше.",
    "restored": "Второго входа по ключу не было — вход по паролю возвращён, ничего не изменено.",
    "failed": "Ошибка на сервере — всё возвращено как было, пароль работает.",
    "aborted": "Прервано — всё возвращено как было, пароль работает.",
    "refused": "Сейчас этот шаг выполнить нельзя: %s. Ничего не изменено.",
}


def blog(msg):
    with open(os.path.join(W[0], "logs", "35-B-SSH.log"), "a", encoding="utf-8") as fh:
        fh.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))


def add_key(line_type, blob, root=None):
    """The Boss's key appended to root's authorized keys - the file replaced by exclusive create, fsync and rename at
    0600, every line it held kept - unless its blob is there already. Returns 'added' or 'present'."""
    root = ROOT[0] if root is None else root
    d, path, tmp = root + SSH_DIR, root + AUTH_KEYS, root + AUTH_KEYS + TMP_SUFFIX
    if not os.path.isdir(d):
        os.mkdir(d, 0o700)
        os.chmod(d, 0o700)
    old = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors="surrogateescape") as fh:
            old = fh.read()
    want = base64.b64encode(blob).decode("ascii")
    for ln in old.split("\n"):
        f = ln.split()
        if want in f:
            return "present"
    text = old + ("" if not old or old.endswith("\n") else "\n") + "%s %s %s\n" % (line_type, want, KEY_COMMENT)
    if os.path.lexists(tmp):
        os.remove(tmp)
    with open(tmp, "x", encoding="utf-8", errors="surrogateescape") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, 0o600)
    os.rename(tmp, path)
    return "added"


def wait_login(fp, since, deadline, now, sleep, say, said=None, after=None):
    """The Boss's login as root by the key `fp`, read in the journal from `since` - and strictly after the login
    `after`, where one is given - until `deadline`: its realtime, or None. A login by password in the meantime is
    told him once."""
    said = said if said is not None else set()
    floor = max(int(since * 1e6), int(after * 1e6) + 1 if after is not None else 0)
    while True:
        rows, _err = journal_accepts(since=since, timeout=60)
        for t, method, user, _addr, kfp in rows or []:
            if t < floor or user != "root":
                continue
            if method == "publickey" and kfp == fp:
                return t / 1e6
            if method == "password" and "password" not in said:
                said.add("password")
                blog("a login of root by password after %s: told the Boss to choose the key" % utc(since))
                say(RU["password"])
        if now() >= deadline:
            return None
        sleep(POLL_S)


def reload_sshd():
    """sshd's configuration read again where ssh.service runs; under socket activation a service not running reads
    it at its next start. Returns the reload's exit, 0 where nothing was to reload."""
    rc, so, _se = run_read(["systemctl", "is-active", "ssh.service"])
    if rc == 0 and so.strip() == "active":
        rc2, _so, se2 = run_read(["systemctl", "reload", "ssh.service"], timeout=60)
        blog("systemctl reload ssh.service exit %s %s" % (rc2, mask(se2.strip()[:200])))
        return rc2
    blog("ssh.service %s: nothing to reload" % (so.strip() or "unreadable"))
    return 0


def undo(why):
    """Every change of B-SSH's second step undone: the drop-in removed, sshd reloaded, the guard stopped. The key
    added stays - a public key of the Boss's."""
    root = ROOT[0]
    for p in (root + DROPIN, root + DROPIN + TMP_SUFFIX):
        if os.path.lexists(p):
            os.remove(p)
    rel = reload_sshd()
    rc, _so, se = run_read(["systemctl", "stop", GUARD + ".timer"])
    blog("UNDO (%s): the drop-in %s, sshd reloaded exit %s, the guard stopped exit %s %s" % (
        why, file_state(root + DROPIN), rel, rc, mask(se.strip()[:120])))


def preconditions():
    """What B-SSH's own run reads before it changes anything: G-PRE's OPEN from `ssh before`, and the facts it read
    that may have moved since - each a reason to refuse."""
    root = ROOT[0]
    why = []
    doc = read_text(os.path.join(W[0], "state", "ssh-before.json"))
    if not doc:
        why.append("ssh before has not run")
    else:
        before = json.loads(doc)
        verdict, reasons = pre_verdict(before)
        if verdict != "OPEN":
            why.append("G-PRE %s %s" % (verdict, reasons))
    rc, err = sshd_t()
    if rc != 0:
        why.append("sshd -t exit %s %s" % (rc, err))
    if file_state(root + DROPIN) != "absent" or os.path.lexists(root + DROPIN + TMP_SUFFIX):
        why.append("the drop-in or its temporary file stands")
    if guard_state() != "inactive":
        why.append("the guard is not inactive")
    includes, setters, matches = config_lines(read_text(root + SSHD_CONFIG))
    for name in names_in(root + SSHD_D) or []:
        if name.endswith(".conf"):
            matches += config_lines(read_text(os.path.join(root + SSHD_D, name), ""))[2]
    if not include_first(includes, setters) or matches:
        why.append("sshd's files moved: an Include or a Match")
    return why


def mode_boss(ask=None, say=None, now=None, sleep=None):
    """B-SSH. Its last log line is `B-SSH <VERDICT> exit=<n>`, the verdict CONFIRMED, NOKEY, RESTORED, FAILED,
    ABORTED or REFUSED; nothing but CONFIRMED leaves a change but the Boss's public key added."""
    ask = ask or (lambda p: input(p + "\n> "))
    say = say or (lambda m: (sys.stdout.write(m + "\n"), sys.stdout.flush()))
    now, sleep = now or time.time, sleep or time.sleep
    root = ROOT[0]
    state_path = os.path.join(W[0], "state", "ssh-boss.json")
    doc = {"started": now()}
    blog("B-SSH started")

    def final(verdict, msg):
        doc["verdict"] = verdict
        write_json(state_path, doc)
        say(msg)
        blog("B-SSH %s exit=%d" % (verdict, BOSS_EXIT[verdict]))
        return BOSS_EXIT[verdict]

    why = preconditions()
    if why:
        for w in why:
            blog("refused: %s" % w)
        return final("REFUSED", RU["refused"] % "; ".join(why))
    armed = False
    try:
        say(RU["intro"])
        parsed = None
        for k in range(ASK_TRIES):
            try:
                line = ask("")
            except EOFError:
                line = None
            if line is None:
                return final("ABORTED", RU["aborted"])
            try:
                parsed = pubkey_line(line)
                break
            except ValueError as exc:
                blog("a line refused: %s" % exc)
                if k + 1 < ASK_TRIES:
                    say(RU["again"] % exc)
                flush_input()
        if parsed is None:
            return final("ABORTED", RU["aborted"])
        ktype, blob, fp, bits = parsed
        doc.update({"fp": fp, "type": ktype, "bits": bits})
        before_sha = sha_of(root + AUTH_KEYS)
        added = add_key(ktype, blob)
        doc["key"] = added
        t_add = now()
        doc["added_at"] = t_add
        write_json(state_path, doc)
        blog("the Boss's key %s %s bits %s: %s; root's authorized keys %s -> %s" % (
            ktype, bits, fp, added, before_sha, sha_of(root + AUTH_KEYS)))
        say((RU["added"] if added == "added" else RU["present"]) % fp)
        said = set()
        t1 = wait_login(fp, t_add, t_add + FIRST_WAIT_S, now, sleep, say, said)
        if t1 is None:
            blog("no login of root by the key %s within %d s" % (fp, FIRST_WAIT_S))
            return final("NOKEY", RU["nokey"])
        doc["first_login"] = t1
        blog("the Boss's login by his key at %s: proved" % utc(t1))
        say(RU["proved"])
        tmp = root + DROPIN + TMP_SUFFIX
        with open(tmp, "x", encoding="utf-8") as fh:
            fh.write(SSHD_TEXT)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        assert sha_of(tmp) == SSHD_SHA256, "the drop-in's text is not its SHA-256"
        revert = "rm -f %s; systemctl is-active --quiet ssh.service && systemctl reload ssh.service; true" % (
            root + DROPIN)
        rc, _so, se = run_read(["systemd-run", "--quiet", "--collect", "--unit=" + GUARD,
                                "--on-active=%d" % GUARD_S, "--timer-property=AccuracySec=1s", "/bin/sh", "-c",
                                revert])
        if rc != 0 or guard_state() != "active":
            os.remove(tmp)
            blog("the guard not armed: systemd-run exit %s %s" % (rc, mask(se.strip()[:200])))
            return final("FAILED", RU["failed"])
        armed = True
        doc["guard_at"] = now()
        blog("guard armed: %d s from now the drop-in is removed and sshd reloaded, unless the Boss's next login by "
             "his key stops it" % GUARD_S)
        os.rename(tmp, root + DROPIN)
        rc, err = sshd_t()
        blog("the drop-in installed, %s; sshd -t exit %s %s" % (file_state(root + DROPIN), rc, err))
        if rc != 0:
            undo("sshd -t")
            armed = False
            return final("FAILED", RU["failed"])
        if reload_sshd() != 0:
            undo("the reload")
            armed = False
            return final("FAILED", RU["failed"])
        t_reload = now()
        doc["reload_at"] = t_reload
        eff = sshd_effective("root")
        bad = [k for k, v in SSHD_IN_FORCE if eff.get(k) != v]
        port = (eff.get("port") or "22").split()[0]
        methods, frm = probe_methods(port, sleep=sleep)
        blog("in force for root from an address outside: %s; methods offered %s (from %s)" % (
            ", ".join("%s %s" % (k, eff.get(k)) for k, _v in SSHD_IN_FORCE), methods, frm))
        if bad or methods != METHODS_ONLY:
            undo("the configuration in force: %s, methods %s" % (bad, methods))
            armed = False
            return final("FAILED", RU["failed"])
        write_json(state_path, doc)
        say(RU["keyonly"])
        t2 = wait_login(fp, t_reload, min(t_reload + SECOND_WAIT_S, doc["guard_at"] + GUARD_S - 30), now, sleep,
                        say, said, after=t1)
        if t2 is None:
            blog("no login of root by the key %s within %d s of the reload" % (fp, SECOND_WAIT_S))
            undo("no second login")
            armed = False
            return final("RESTORED", RU["restored"])
        doc["second_login"] = t2
        rc, _so, se = run_read(["systemctl", "stop", GUARD + ".timer"])
        g = guard_state()
        for _k in range(5):
            if g == "inactive":
                break
            sleep(1)
            g = guard_state()
        blog("the Boss's next login by his key at %s; the guard stopped exit %s %s, now %s; the drop-in %s" % (
            utc(t2), rc, mask(se.strip()[:120]), g, file_state(root + DROPIN)))
        if g != "inactive" or sha_of(root + DROPIN) != SSHD_SHA256:
            undo("the guard or the drop-in after the confirmation")
            armed = False
            return final("FAILED", RU["failed"])
        armed = False
        return final("CONFIRMED", RU["confirmed"])
    except (KeyboardInterrupt, Exception) as exc:
        if isinstance(exc, GuardError):
            raise
        blog("interrupted: %s %s" % (type(exc).__name__, mask(str(exc)[:200])))
        if armed:
            undo("an interruption")
        return final("ABORTED", RU["aborted"])


def flush_input():
    """What a paste left unread on the terminal discarded: a private key's other lines never reach the next ask."""
    try:
        if sys.stdin.isatty():
            termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)
    except (OSError, ValueError):
        pass

# ---- the self-test --------------------------------------------------------------------------------------------------

ST_ED = ("ssh-ed25519", "AAAAC3NzaC1lZDI1NTE5AAAAINnRSp5lxeKESLqDBPP4bIFdWQWssuM7NAhOXjBTUGYR",
         "SHA256:0H0efIOreWdYDuoPbzOwDgvsCV1r6J/uV7ox9bUzDDw", 256)
ST_EC = ("ecdsa-sha2-nistp256", "AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBD46JN2GITLQrqU/Hd6+ycUPNsYXLtp3"
         "VOMat+UHnPrDmLM/oeumh0LXXDZZE7qToG3pH82tfrLjTcSFcbr3hT0=",
         "SHA256:xwtLyqrpIT1I+d2g3JMj397dnZDTB+PpqdUkBnb+AoE", 256)
ST_RSA2048 = ("ssh-rsa", "AAAAB3NzaC1yc2EAAAADAQABAAABAQCipgBClPP8MSbM2MX2QKeZB/t0FkyfaQJ2OVML1st6ko9A0iiaEKpjsFK8hC0o/"
              "8VXQzy/XVQ2AXsM1TPu4X8dXvSVuaQvHTdrW7MThhnKMdwaVPmDhs53eQNQowHsSXtCudZeJwSiTQJSJXGMCRRYWVVp9qflRoI9KZ"
              "kWPHE48hMDbSoyaR+2mAzdXFuzzxhzE5U4MErU/fG4cmnMgeEpBQakbGsGZcDh95kEBXIZYj9VbH9pxF7sP1g3ZQA5/DbWYPvbTJ5"
              "awQe+WUyh3vo9mrcC32QBFJ8ZnyGISEoxQEGH89xqgLnixpxyrI3uQhUTNC0FjMr14TkyiEJxE9eH",
              "SHA256:I8YUAuuEJIHM1zXQUxrbhpHH3DkXLraMPYXzrEcLNpM", 2048)
ST_RSA3072 = ("ssh-rsa", "AAAAB3NzaC1yc2EAAAADAQABAAABgQDE083ccb5rrBboHeJ2sSeaqod7VbX8/FP90Axs4E2hDE4YfNgKu3cA11gMagIm"
              "FaP2c3at9phXccWhApjnjcc4pedIC+QeR6AN38x1MBLjY2mYA3God8XlI8UxD1d99hPvaaQPykejlSUhlFm4kGViaYi6FV0Fh5ezJ"
              "X3L9Jgvn+EtxpJGCWtBvmB6X4rApC2EBxol1vLgjPShhEldsWB4Ax/fXcTWlLBun7qi1fYAysAZlOzWtwEadkzLeub3w6PbebbJhY"
              "LlJ4I0rsVz2aeKzp9efGPD8WGhH0cuUTQ1z9XGi31f+wIg3minBh0+NWG6TRvWf31+VgBPmt0X/TpahrlE5vLAerk3PoimMpEt0LY"
              "jPOXSoxNoBV/wWhC154h4Dji/XKU2o1aCpTy8rQYxf7rcQHzMGwj5NvGYuLD2BRhq26onASJe9dwNCzNR18a8Z9yfejI0ZD4Rpu+l"
              "PxEAnLdx795/3ImvTlkKDC+Z3N6NOEJuqSLpVT6ff0rBVOU=",
              "SHA256:e/1QMfTqiHGkX0uzo0SfR5XmUrE3+Pytnsmee1svVVo", 3072)
#   the four fingerprints are ssh-keygen -lf's of the keys the Architect made for this file, 2026-12-14

STANDIN = r'''#!/usr/bin/env python3
# The capture host's processes in TZ-70's self-test: sshd, ssh, systemctl, journalctl, systemd-run and ip, by name.
import glob, json, os, re, sys
R = os.environ["TZ70_ST_ROOT"]
S = os.path.join(R, "standin.json")
def load():
    with open(S) as fh:
        return json.load(fh)
def save(st):
    with open(S + ".new", "w") as fh:
        json.dump(st, fh)
    os.replace(S + ".new", S)
def lines(path):
    out = []
    with open(path) as fh:
        for ln in fh.read().split("\n"):
            f = ln.strip().split(None, 1)
            if f and not f[0].startswith("#"):
                out.append((f[0].lower(), f[1].strip() if len(f) > 1 else ""))
    return out
def effective():
    eff, seen = {}, []
    def walk(path):
        for k, v in lines(path):
            if k == "include":
                for p in sorted(glob.glob(R + v)):
                    walk(p)
            elif k not in eff:
                eff[k] = v
    walk(R + "/etc/ssh/sshd_config")
    d = {"port": "22", "permitrootlogin": "prohibit-password", "pubkeyauthentication": "yes",
         "passwordauthentication": "yes", "kbdinteractiveauthentication": "yes", "authenticationmethods": "any",
         "usepam": "yes", "permitemptypasswords": "no", "authorizedkeysfile": ".ssh/authorized_keys .ssh/authorized_keys2",
         "maxauthtries": "6"}
    d.update({k: v for k, v in eff.items() if k in d})
    if d["permitrootlogin"] == "prohibit-password":
        d["permitrootlogin"] = "without-password"
    return d
name, a = os.path.basename(sys.argv[0]), sys.argv[1:]
st = load()
st.setdefault("calls", []).append([name] + a[:3])
save(st)
if name == "sshd":
    if a[:1] == ["-t"]:
        if st.get("sshd_t_fail"):
            sys.stderr.write("line 1: Bad configuration option\n")
            sys.exit(255)
        sys.exit(0)
    if a[:1] == ["-T"]:
        for k, v in effective().items():
            print("%s %s" % (k, v))
        sys.exit(0)
    sys.exit(1)
if name == "ssh":
    if not st.get("listen", True) or a[-2].split("@")[-1] in st.get("refuse", []):
        sys.stderr.write("ssh: connect to host port 22: Connection refused\n")
        sys.exit(255)
    e = effective()
    m = ["publickey"] + (["password"] if e["passwordauthentication"] == "yes" else []) + (
        ["keyboard-interactive"] if e["kbdinteractiveauthentication"] == "yes" else [])
    sys.stderr.write("debug1: Authentications that can continue: %s\n" % ",".join(m))
    sys.stderr.write("root@127.0.0.1: Permission denied (%s).\n" % ",".join(m))
    sys.exit(255)
if name == "systemctl":
    units = st.setdefault("units", {})
    if a[:1] == ["show"]:
        u = units.get(a[1], {"Id": a[1], "LoadState": "not-found", "ActiveState": "inactive", "MainPID": "0"})
        for k in [a[i + 1] for i in range(len(a) - 1) if a[i] == "-p"]:
            print("%s=%s" % (k, u.get(k, "")))
        sys.exit(0)
    if a[:1] == ["is-active"]:
        u = units.get(a[-1], {})
        s = u.get("ActiveState", "inactive")
        if u.get("lag"):
            u["lag"] -= 1
            save(st)
            s = "active"
        if "--quiet" not in a:
            print(s)
        sys.exit(0 if s == "active" else 3)
    if a[:2] == ["disable", "--now"]:
        u = units.setdefault(a[2], {})
        u.update({"ActiveState": "inactive", "SubState": "dead", "UnitFileState": "disabled", "MainPID": "0"})
        for pid in u.pop("pids", []):
            p = os.path.join(R, "proc", str(pid))
            for f in glob.glob(p + "/*"):
                os.remove(f)
            os.rmdir(p)
        save(st)
        sys.exit(0)
    if a[:1] == ["reload"] or a[:1] == ["try-reload-or-restart"]:
        st["reloads"] = st.get("reloads", 0) + 1
        save(st)
        sys.exit(st.get("reload_exit", 0))
    if a[:1] == ["stop"]:
        units.setdefault(a[1], {})["ActiveState"] = "inactive"
        units[a[1]]["lag"] = st.get("stop_lag", 0)
        save(st)
        sys.exit(0)
    sys.exit(1)
if name == "systemd-run":
    unit = [x.split("=", 1)[1] for x in a if x.startswith("--unit=")][0]
    if st.get("run_exit", 0):
        sys.exit(st["run_exit"])
    st.setdefault("units", {})[unit + ".timer"] = {"ActiveState": "active"}
    st["guard_cmd"] = a[-1]
    save(st)
    sys.exit(0)
if name == "journalctl":
    if "--list-boots" in a:
        print(" 0 0123456789abcdef0123456789abcdef Sun 2026-08-02 07:24:34 UTC Mon 2026-12-14 21:00:00 UTC")
        sys.exit(0)
    since = None
    if "--since" in a:
        since = int(a[a.index("--since") + 1].lstrip("@")) * 1000000
    rows = []
    p = os.path.join(R, "journal.jsonl")
    if os.path.exists(p):
        with open(p) as fh:
            for ln in fh:
                d = json.loads(ln)
                if since is not None and int(d["__REALTIME_TIMESTAMP"]) < since:
                    continue
                m = d.get("MESSAGE")
                if isinstance(m, str) and not m.startswith("Accepted "):
                    continue
                rows.append(ln.rstrip("\n"))
    if not rows:
        sys.stderr.write("-- No entries --\n")
        sys.exit(1)
    print("\n".join(rows))
    sys.exit(0)
if name == "ip":
    print("2: enp1s0    inet 198.51.100.7/23 metric 100 brd 198.51.101.255 scope global dynamic enp1s0")
    sys.exit(0)
sys.exit(1)
'''

VULTR_SSHD = ("# This is the sshd server system-wide configuration file.\n#\n" + "#\n" * 9 +
              "Include /etc/ssh/sshd_config.d/*.conf\n" + "#\n" * 58 + "KbdInteractiveAuthentication no\n" +
              "#\n" * 22 + "UsePAM yes\n" + "#\n" * 37 + "PermitRootLogin yes\n")


def st_tree(tmp, case):
    """A capture host of the self-test's own under `tmp`: sshd's files as Vultr's image ships them, root and one
    other login account, the recorder's store and its unit file, the stand-ins' state - per `case`."""
    for d in ("etc/ssh/sshd_config.d", "etc/systemd/system", "root/.ssh", "home/linuxuser/.ssh", "proc/4242",
              "var/log", "work/state", "work/logs", "bin"):
        os.makedirs(os.path.join(tmp, d), exist_ok=True)
    with open(os.path.join(tmp, "etc/ssh/sshd_config"), "w") as fh:
        fh.write(VULTR_SSHD.replace("Include", "Match User nobody\nInclude") if case == "match" else VULTR_SSHD)
    if case != "keyonly-file":
        with open(os.path.join(tmp, "etc/ssh/sshd_config.d/50-cloud-init.conf"), "w") as fh:
            fh.write("PasswordAuthentication yes\n")
    else:
        with open(os.path.join(tmp, "etc/ssh/sshd_config.d/10-hardening.conf"), "w") as fh:
            fh.write("PasswordAuthentication no\nPermitRootLogin prohibit-password\n")
    with open(os.path.join(tmp, "etc/passwd"), "w") as fh:
        fh.write("root:x:0:0:root:/root:/bin/bash\ndaemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin\n"
                 "linuxuser:x:1000:1000::/home/linuxuser:/bin/bash\n")
    with open(os.path.join(tmp, "etc/shadow"), "w") as fh:
        fh.write("root:$y$j9T$abcdefghijklmnop$qrstuvwxyz0123456789ABCDEFGHIJKLM:20000:0:99999:7:::\n"
                 "daemon:*:20000:0:99999:7:::\nlinuxuser:!:20000:0:99999:7:::\n")
    with open(os.path.join(tmp, "root/.ssh/authorized_keys"), "w") as fh:
        fh.write("%s %s vultr-panel\n" % ST_EC[:2])
    with open(os.path.join(tmp, "etc/systemd/system", RECORDER_UNIT), "w") as fh:
        fh.write("unit file of the self-test\n")
    with open(os.path.join(tmp, "proc/4242/cmdline"), "wb") as fh:
        fh.write(b"\0".join(a.encode() for a in RECORDER_ARGV) + b"\0")
    with open(os.path.join(tmp, "var/log/btmp"), "wb") as fh:
        fh.write(b"\0" * 384 * 7)
    for i, t in enumerate((1795996800, 1795997100, 1796100000, 1797206400)):
        d = os.path.join(tmp, "var/lib/btc-recorder/btc-updown-5m", str(t))
        os.makedirs(d)
        with open(os.path.join(d, "manifest.json"), "w") as fh:
            json.dump({"streams": {s: {"messages": (415 if i < 2 else 0)} for s in STREAMS}}, fh)
        with open(os.path.join(d, "quotes.jsonl.gz"), "wb") as fh:
            fh.write(b"not to be opened")
    rows = [(1790000000, "password", "root", "203.0.113.5"), (1797000000, "password", "root", "203.0.113.9")]
    if case == "other-password":
        rows.append((1796000000, "password", "linuxuser", "203.0.113.7"))
    with open(os.path.join(tmp, "journal.jsonl"), "w") as fh:
        for t, m, u, a in rows:
            fh.write(json.dumps({"__REALTIME_TIMESTAMP": str(t * 1000000),
                                 "MESSAGE": "Accepted %s for %s from %s port 51000 ssh2" % (m, u, a)}) + "\n")
        fh.write(json.dumps({"__REALTIME_TIMESTAMP": "1797000001000000",
                             "MESSAGE": [ord(c) for c in "Accepted publickey for root from 203.0.113.9 port 2 ssh2: "
                                                         "ECDSA " + ST_EC[2]]}) + "\n")
    st = {"units": {RECORDER_UNIT: {"Id": RECORDER_UNIT, "LoadState": "loaded", "ActiveState": "active",
                                    "SubState": "running", "UnitFileState": "enabled", "MainPID": "4242",
                                    "NRestarts": "0", "pids": [4242]},
                    "ssh.service": {"Id": "ssh.service", "ActiveState": "active", "UnitFileState": "disabled",
                                    "MainPID": "900"},
                    "ssh.socket": {"Id": "ssh.socket", "ActiveState": "active", "UnitFileState": "enabled"}}}
    if case == "sshd-t-fail":
        st["sshd_t_fail"] = True
    if case == "no-listen":
        st["listen"] = False
    with open(os.path.join(tmp, "standin.json"), "w") as fh:
        json.dump(st, fh)
    with open(os.path.join(tmp, "bin", "standin.py"), "w") as fh:
        fh.write(STANDIN)
    os.chmod(os.path.join(tmp, "bin", "standin.py"), 0o755)
    for name in ("sshd", "ssh", "systemctl", "journalctl", "systemd-run", "ip"):
        os.symlink(os.path.join(tmp, "bin", "standin.py"), os.path.join(tmp, "bin", name))


def st_state(tmp):
    with open(os.path.join(tmp, "standin.json")) as fh:
        return json.load(fh)


def st_set(tmp, **kw):
    st = st_state(tmp)
    st.update(kw)
    with open(os.path.join(tmp, "standin.json"), "w") as fh:
        json.dump(st, fh)


def st_login(tmp, t, method, fp=None):
    msg = "Accepted %s for root from 203.0.113.44 port 40000 ssh2" % method + (": ED25519 %s" % fp if fp else "")
    with open(os.path.join(tmp, "journal.jsonl"), "a") as fh:
        fh.write(json.dumps({"__REALTIME_TIMESTAMP": str(int(t * 1000000)), "MESSAGE": msg}) + "\n")


class Clock:
    """The self-test's clock: `sleep` advances it and runs the scenario's step at the instants it names."""

    def __init__(self, t0, steps):
        self.t, self.steps = t0, sorted(steps, key=lambda s: s[0])

    def now(self):
        return self.t

    def sleep(self, s):
        self.t += s
        while self.steps and self.steps[0][0] <= self.t:
            prev, MODE[0] = MODE[0], "selftest"
            try:
                self.steps.pop(0)[1](self.t)
            finally:
                MODE[0] = prev


LAST_OUT = [""]


def pty_case(tmp, key_line, budget=90):
    """B-SSH at a real pseudo-terminal (map section 7 item 189): `boss` in a child whose controlling terminal is a new
    pseudo-terminal, under its own policy and the stand-ins, real time and its own defaults - input() and the screen;
    this parent types the key once the screen asks for it, and makes the Boss's two logins once the screen tells him
    to. Returns (the child's exit, the screen's text)."""
    sys.stdout.flush()
    pid, fd = pty.fork()
    if pid == 0:
        MODE[0] = "boss"
        rc = 1
        try:
            rc = mode_boss()
        finally:
            os._exit(rc if isinstance(rc, int) else 1)
    screen, end = b"", time.time() + budget
    steps = [("ПУБЛИЧНЫЙ ключ", lambda: os.write(fd, key_line.encode("utf-8") + b"\n")),
             ("НОВОЕ подключение", lambda: st_login(tmp, time.time(), "publickey", ST_ED[2])),
             ("ЕЩЁ ОДНО", lambda: (time.sleep(1.1), st_login(tmp, time.time(), "publickey", ST_ED[2])))]
    while time.time() < end:
        r, _w, _x = select.select([fd], [], [], 0.5)
        if r:
            try:
                chunk = os.read(fd, 4096)
            except OSError:
                break
            if not chunk:
                break
            screen += chunk
        if steps and steps[0][0] in screen.decode("utf-8", "replace"):
            steps.pop(0)[1]()
    _pid, status = os.waitpid(pid, 0)
    os.close(fd)
    return (os.WEXITSTATUS(status) if os.WIFEXITED(status) else -1), screen.decode("utf-8", "replace")


def in_mode(mode, fn, *a, **kw):
    """fn run under `mode`'s own audit policy, its printed lines kept aside for a failing check to show: its exit, or
    BLOCKED where it stops on an assert. A refusal by the hook is not caught."""
    prev, prev_out, buf = MODE[0], sys.stdout, io.StringIO()
    MODE[0], sys.stdout = mode, buf
    try:
        return fn(*a, **kw)
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        return "BLOCKED"
    finally:
        MODE[0], sys.stdout = prev, prev_out
        LAST_OUT[0] = buf.getvalue()


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if not cond:
            sys.stderr.write(LAST_OUT[0][-4000:])
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    base = W[0] + "/selftest-tmp" if is_capture_host() else "/tmp/tz70-selftest"
    assert not os.path.lexists(base), "BLOCKED: %s stands" % base
    SELF_TMP[0] = base
    os.mkdir(base)
    saved = (ROOT[0], W[0], os.environ.get("PATH", ""), os.environ.get("TZ70_ST_ROOT"), SLEEP[0])
    SLEEP[0] = lambda s: None
    # ---- the capture host's readings, TZ-73's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-73-sofia-retire.md", "CryptoReports/TZ-73-sofia-retire-report.md"],
                      OWN_TZ)[0] and not number_reading([OWN_TZ, "CryptoTZ/TZ-70-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-70-capture-host-ssh-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-73-sofia-retire.md"], OWN_TZ)[0], "NUMBER")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-70-capture-host-ssh\nd\trefs/pull/70/head\n"
                             "e\trefs/tags/rewardbook-streams-1796692600\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-73-sofia-retire\nd\trefs/heads/tz-70a-capture-host-ssh\n")[1],
       "refs: TZ-73's branch and a TZ-70a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    lit = literal_reading({"deploy/systemd/btc-recorder.service": RECORDER_UNIT_SHA})
    ok(all(lit.values()) and len(lit) == 2, "the literals equal")
    ok(not all(literal_reading({"deploy/systemd/btc-recorder.service": "0" * 64}).values()), "a literal differing")
    # ---- the Boss's key line
    for t, b64, fp, bits in (ST_ED, ST_EC, ST_RSA3072):
        got = pubkey_line("%s %s some comment\n" % (t, b64))
        ok(got[0] == t and got[2] == fp and got[3] == bits, "a %s key read, its fingerprint ssh-keygen's" % t)
    for bad, what in (("%s %s" % ST_RSA2048[:2], "RSA of 2048 bits"), ("-----BEGIN OPENSSH PRIVATE KEY-----", "a "
                      "private key's first line"), ("%s %s\n%s %s" % (ST_ED[:2] + ST_EC[:2]), "two lines"),
                      ('command="x" %s %s' % ST_ED[:2], "options before the key"), ("ssh-ed25519 AAAA====", "garbage"),
                      ("ssh-ed25519 " + ST_EC[1], "a blob of another type"), ("", "nothing"),
                      ("ssh-dss AAAAB3NzaC1kc3M=", "a DSA key"), ("%s %s" % (ST_ED[0], ST_ED[1][:-4]), "a cut blob")):
        try:
            pubkey_line(bad)
            refused = False
        except ValueError:
            refused = True
        ok(refused, "the key line refused: %s" % what)
    rows = keys_lines('%s %s\n# c\ncommand="true" %s %s boss\n%s %s\n\nnot a key\n' % (ST_ED[:2] + ST_EC[:2] +
                                                                                         ST_RSA2048[:2]))
    ok([r.get("fp") for r in rows] == [ST_ED[2], ST_EC[2], ST_RSA2048[2], None]
       and [r.get("options") for r in rows] == [False, True, False, None]
       and [r.get("comment") for r in rows] == [False, True, False, None] and rows[2]["bits"] is None,
       "authorized keys by fingerprint, options and comment, an RSA of 2048 bits listed and not judged")
    # ---- sshd's files and what is in force
    inc, setters, mt = config_lines(VULTR_SSHD)
    ok(inc == [(12, INCLUDE_GLOB)] and setters == [(71, "kbdinteractiveauthentication", "no"), (94, "usepam", "yes"),
                                                   (132, "permitrootlogin", "yes")] and mt == 0,
       "Vultr's sshd_config: Include at 12, PermitRootLogin yes at 132")
    ok(include_first(inc, setters), "the Include first")
    ok(not include_first(*config_lines("PermitRootLogin yes\nInclude %s\n" % INCLUDE_GLOB)[:2]),
       "a PermitRootLogin before the Include")
    ok(not include_first(*config_lines("Include /etc/ssh/other/*.conf\n")[:2]), "no Include of the drop-ins")
    ok(config_lines("Match User x\n  PasswordAuthentication yes\n")[2] == 1, "a Match counted")
    eff, cnt = effective_of("port 22\nport 2222\nPermitRootLogin without-password\n")
    ok(eff == {"port": "22", "permitrootlogin": "without-password"} and cnt["port"] == 2, "sshd -T read")
    ok(methods_of("debug1: Authentications that can continue: publickey,password\nx\n"
                  "debug1: Authentications that can continue: publickey,password\n") == ["publickey,password"]
       and methods_of("nothing") == [], "the methods offered")
    ok(shadow_class("$y$x") == "P" and shadow_class("!") == "L" and shadow_class("*") == "L"
       and shadow_class("!$6$x") == "L" and shadow_class("") == "NP" and shadow_class(None) == "?", "shadow's class")
    acc = accounts_of("root:x:0:0:root:/root:/bin/bash\nd:x:1:1::/:/usr/sbin/nologin\nu:x:1000:1000::/home/u:/bin/sh\n",
                      "root:$y$a:1::\nd:*:1::\n")
    ok([(a["name"], a["password"]) for a in acc] == [("root", "P"), ("u", "?")], "the login accounts")
    jl = "\n".join([json.dumps({"__REALTIME_TIMESTAMP": "1000000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.1 port 5 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "3000000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.2 port 5 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "3500000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.2 port 9 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "2000000", "MESSAGE": [ord(c) for c in "Accepted publickey "
                                "for root from 198.51.100.1 port 6 ssh2: ED25519 " + ST_ED[2]]}),
                    json.dumps({"__REALTIME_TIMESTAMP": "4000000", "MESSAGE": "Failed password for root from "
                                "198.51.100.3 port 7 ssh2"}),
                    "not json",
                    json.dumps({"__REALTIME_TIMESTAMP": "5000000", "MESSAGE": "Accepted keyboard-interactive/pam "
                                "for linuxuser from 198.51.100.4 port 8 ssh2"})])
    ar = accepted_of(jl)
    ok(len(ar) == 5 and ar[3][4] == ST_ED[2] and ar[0][4] is None, "the acceptances, a byte message among them")
    by, kbs = accept_summary(ar)
    ok(by[("root", "password")] == {"count": 3, "addrs": 2, "first": 1000000, "last": 3500000}
       and kbs[("root", ST_ED[2])]["count"] == 1, "the acceptances counted, the addresses by count alone")
    ok(password_users(by) == ["linuxuser", "root"], "keyboard-interactive is a password")
    good_f = {"sshd_t": 0, "eff_root": {"passwordauthentication": "yes"}, "include_first": True, "matches": 0,
              "dropin": "absent", "guard": "inactive", "journal_ok": True, "others_by_password": [],
              "methods": ["publickey,password"], "sshd_d_listing": ["50-cloud-init.conf"], "eff_others": {}}
    ok(pre_verdict(good_f) == ("OPEN", []), "G-PRE OPEN")
    for k, v in (("sshd_t", 255), ("include_first", False), ("matches", 1), ("dropin", "file mode 0644 uid 0 bytes 9"),
                 ("guard", "active"), ("journal_ok", False), ("others_by_password", ["linuxuser"]), ("methods", []),
                 ("sshd_d_listing", None), ("eff_root", {})):
        ok(pre_verdict(dict(good_f, **{k: v}))[0] == "HOLD", "G-PRE HOLD on %s" % k)
    ko = dict(good_f, eff_root={"passwordauthentication": "no", "kbdinteractiveauthentication": "no",
                                "permitrootlogin": "without-password"}, methods=["publickey"])
    ok(pre_verdict(ko)[0] == "KEYONLY", "G-PRE KEYONLY")
    ok(pre_verdict(dict(ko, eff_others={"u": {"passwordauthentication": "yes"}}))[0] == "OPEN",
       "another account taking a password is not KEYONLY")
    ok(pre_verdict(dict(ko, methods=["publickey,keyboard-interactive"]))[0] == "OPEN",
       "keyboard-interactive offered is not KEYONLY")
    ok(final_reading("[t] x\n[t] B-SSH NOKEY exit=4\n[t] B-SSH CONFIRMED exit=0\n") == [("NOKEY", 4), ("CONFIRMED", 0)],
       "B-SSH's final lines")
    rr = recorder_reading({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [],
                          RECORDER_UNIT_SHA)
    ok(rr[0] and len(rr[1]) == 5, "G-RECORDER 5 of 5")
    for props, procs, sha in (({"ActiveState": "active", "UnitFileState": "disabled", "MainPID": "0"}, [], None),
                              ({"ActiveState": "inactive", "UnitFileState": "enabled", "MainPID": "0"}, [], None),
                              ({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [7], None),
                              ({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [], "0")):
        ok(not recorder_reading(props, procs, sha or RECORDER_UNIT_SHA)[0], "G-RECORDER FAIL on one condition")
    fc = feed_counts([(1, {"twap60": 3}), (2, {}), (3, {"binance": 1})])
    ok(fc == {"intervals": 3, "with_any": 2, "by_stream": {"twap60": 1, "twap30": 0, "chainlink": 0, "binance": 1},
              "last_with_any": 3}, "the feed counted")
    eff_ok = dict(SSHD_IN_FORCE)
    sr = ssh_reading((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2],
                     [ST_ED[2]], [1])
    ok(sr[0] and len(sr[1]) == 6, "G-SSH 6 of 6")
    for args in (((SSHD_SHA256, 0o600, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_ED[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), dict(eff_ok, permitrootlogin="yes"), {"u": eff_ok}, ["publickey"],
                  "inactive", 0, ST_ED[2], [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": {"passwordauthentication": "yes"}}, ["publickey"],
                  "inactive", 0, ST_ED[2], [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey,password"], "inactive", 0, ST_ED[2],
                  [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "active", 0, ST_ED[2], [ST_ED[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_EC[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_ED[2]],
                  [])):
        ok(not ssh_reading(*args)[0], "G-SSH FAIL on one condition")
    ok(sha256_bytes(SSHD_TEXT.encode()) == SSHD_SHA256 and SSHD_TEXT.count("\n") == 6, "the drop-in's text")
    ok(mask("from 203.0.113.5 port 22, 10.0.0.1") == "from <ipv4> port 22, <ipv4>", "an address masked")
    # ---- the hook, as a pure function
    r = ""
    pol = [("ssh", "open", ("/etc/shadow", "r", 0), True), ("recorder", "open", ("/etc/shadow", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/kalshi-host", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/config", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/authorized_keys", "r", 0), True),
           ("ssh", "open", ("/root/.ssh/authorized_keys", "w", 0), False),
           ("boss", "open", ("/root/.ssh/authorized_keys.tz70", "x", 0), True),
           ("boss", "open", ("/root/.ssh/authorized_keys", "a", 0), False),
           ("boss", "open", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf.tz70", "x", 0), True),
           ("boss", "open", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf", "w", 0), False),
           ("boss", "open", ("/etc/ssh/sshd_config", "w", 0), False),
           ("ssh", "open", ("/etc/ssh/ssh_host_ed25519_key", "r", 0), False),
           ("ssh", "open", ("/etc/ssh/ssh_host_ed25519_key.pub", "r", 0), True),
           ("recorder", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/manifest.json", "r", 0), True),
           ("recorder", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/quotes.jsonl.gz", "rb", 0), False),
           ("ssh", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/manifest.json", "r", 0), False),
           ("recorder", "open", ("/var/lib/btc-recorder/runtime.jsonl", "r", 0), False),
           ("recorder", "os.listdir", ("/var/lib/btc-recorder/btc-updown-5m",), True),
           ("recorder", "os.listdir", ("/var/lib/btc-recorder",), False),
           ("ssh", "os.listdir", ("/root/.ssh",), False),
           ("ssh", "os.listdir", ("/etc/ssh/sshd_config.d",), True),
           ("recorder", "os.listdir", ("/etc/ssh/sshd_config.d",), False),
           ("ssh", "open", ("/var/lib/liq-guard/state.json", "r", 0), False),
           ("ssh", "open", ("/home/linuxuser/.ssh/authorized_keys", "r", 0), True),
           ("boss", "os.rename", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf.tz70",
                                  "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"), True),
           ("boss", "os.remove", ("/etc/ssh/sshd_config.d/50-cloud-init.conf",), False),
           ("boss", "os.rename", ("/root/.ssh/authorized_keys.tz70", "/root/.ssh/authorized_keys"), True),
           ("boss", "os.remove", ("/root/.ssh/authorized_keys",), False),
           ("ssh", "os.remove", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf",), False),
           ("boss", "os.remove", ("relative/x",), False),
           ("recorder", "os.remove", ("/var/lib/btc-recorder/btc-updown-5m/1/manifest.json",), False),
           ("ssh", "subprocess.Popen", ("sshd", ["sshd", "-t"]), True),
           ("ssh", "subprocess.Popen", ("systemd-run", ["systemd-run"]), False),
           ("boss", "subprocess.Popen", ("systemd-run", ["systemd-run"]), True),
           ("recorder", "subprocess.Popen", ("ssh", ["ssh"]), False),
           ("ssh", "subprocess.Popen", ("bash", ["bash"]), False),
           ("ssh", "socket.__new__", (None, socket.AF_INET, 1), False),
           ("reclaim", "open", ("/root/btc-forensics/x", "xb", 0), True),
           ("reclaim", "open", ("/root/btc-forensics/x", "wb", 0), False),
           ("ssh", "open", (WORK + "/state/ssh-before.json", "w", 0), True),
           ("ssh", "open", ("/root/elsewhere", "w", 0), False)]
    for mode, event, args, allowed in pol:
        why = policy(mode, event, args, r)
        ok((why is None) == allowed, "the hook: %s %s %s %s" % (mode, event, args[0], "allowed" if allowed else
                                                                 "refused"))
    # ---- the modes, each on a tree of its own under its own policy, the host's processes stood in on PATH
    try:
        def tree(case):
            tmp = os.path.join(base, case)
            os.makedirs(tmp)
            st_tree(tmp, case)
            ROOT[0], W[0] = tmp, os.path.join(tmp, "work")
            os.environ["TZ70_ST_ROOT"] = tmp
            os.environ["PATH"] = os.path.join(tmp, "bin") + os.pathsep + saved[2]
            return tmp

        tmp = tree("vultr")
        ok(in_mode("recorder", mode_recorder, "before") == 0, "recorder before")
        with open(os.path.join(W[0], "state", "recorder-before.json")) as fh:
            rb = json.load(fh)
        ok(rb["procs"] == 1 and rb["feed"]["intervals"] == 4 and rb["feed"]["with_any"] == 2
           and rb["feed"]["last_with_any"] == 1795997100, "recorder before: one process, the feed counted")
        ok(in_mode("recorder", mode_recorder, "after") == 4, "recorder after, before B-RECORDER: FAIL")
        rc, _so, _se = in_mode("recorder", run, ["systemctl", "disable", "--now", RECORDER_UNIT])
        ok(rc == 0 and in_mode("recorder", mode_recorder, "after") == 4, "the unit file not the map's: FAIL")
        with open(os.path.join(tmp, "etc/systemd/system", RECORDER_UNIT), "w") as fh:
            fh.write("other bytes\n")
        ok(in_mode("recorder", mode_recorder, "after", want=sha256_bytes(b"other bytes\n")) == 0,
           "G-RECORDER PASS after B-RECORDER, its unit file at the SHA-256 wanted")
        try:
            in_mode("ssh", feed_rows)
            refused = False
        except GuardError:
            refused = True
        ok(refused and REFUSED.pop()[0] == "os.listdir", "the store listed in mode ssh: refused by the hook")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before on Vultr's files: OPEN")
        with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
            sb = json.load(fh)
        ok(sb["methods"] == ["publickey,password"] and sb["eff_root"]["permitrootlogin"] == "yes"
           and sb["others_by_password"] == [] and root_fps(sb) == [ST_EC[2]]
           and [a["count"] for a in sb["accepts"]] == [2, 1] and sb["journal_head"] == "2026-08-02 07:24:34",
           "ssh before: what it read")

        def boss_case(steps, lines, t0=1797300000.0):
            clock = Clock(t0, steps)
            told = []
            it = iter(lines)

            def ask(_p):
                try:
                    v = next(it)
                except StopIteration:
                    raise EOFError
                return v
            rc = in_mode("boss", mode_boss, ask=ask, say=told.append, now=clock.now, sleep=clock.sleep)
            return rc, told, clock

        key_line = "%s %s my-phone" % ST_ED[:2]
        rc, told, clock = boss_case([(1797300010, lambda t: st_login(tmp, t, "password")),
                                     (1797300030, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300060, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))],
                                    ["-----BEGIN OPENSSH PRIVATE KEY-----", key_line])
        st = st_state(tmp)
        akeys = read_text(os.path.join(tmp, "root/.ssh/authorized_keys"))
        ok(rc == 0 and sha_of(tmp + DROPIN) == SSHD_SHA256 and st["units"][GUARD + ".timer"]["ActiveState"] ==
           "inactive" and st["reloads"] == 1 and akeys.count("\n") == 2 and ST_ED[1] in akeys
           and "my-phone" not in akeys and KEY_COMMENT in akeys and ST_EC[1] in akeys,
           "B-SSH CONFIRMED: the drop-in in place, the guard stopped, one reload, the key added, the panel's kept")
        ok(any(m == RU["password"] for m in told) and any(m == RU["again"] % "a private key: the PUBLIC line alone"
                                                          for m in told),
           "the Boss told of a private key's line and of a login by password")
        logt = read_text(os.path.join(W[0], "logs", "35-B-SSH.log"))
        ok(final_reading(logt) == [("CONFIRMED", 0)] and "BEGIN OPENSSH" not in logt and IPV4.search(logt) is None
           and ST_ED[1] not in logt, "B-SSH's log: its final line, no key's text and no address")
        ok(st["guard_cmd"].startswith("rm -f %s;" % (tmp + DROPIN)), "the guard removes the drop-in")
        ok(in_mode("ssh", mode_ssh, "after") == 0, "G-SSH PASS after CONFIRMED")
        ok(boss_case([], [key_line], t0=1797400000.0)[0] == BOSS_EXIT["REFUSED"],
           "B-SSH refused once the drop-in stands")
        # NOKEY: no login by the key
        tmp = tree("nokey")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, told, clock = boss_case([(1797300040, lambda t: st_login(tmp, t, "publickey", ST_EC[2]))], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["NOKEY"] and file_state(tmp + DROPIN) == "absent" and GUARD + ".timer" not in st["units"]
           and clock.t >= 1797300000 + FIRST_WAIT_S and ST_ED[1] in read_text(tmp + AUTH_KEYS),
           "B-SSH NOKEY, a login by another key not his: nothing changed but the key, after %d s" % FIRST_WAIT_S)
        ok(in_mode("ssh", mode_ssh, "after") == 4, "G-SSH FAIL after NOKEY")
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line],
                                    t0=1797300000.0)
        ok(rc == BOSS_EXIT["RESTORED"] and file_state(tmp + DROPIN) == "absent"
           and st_state(tmp)["units"][GUARD + ".timer"]["ActiveState"] == "inactive"
           and st_state(tmp)["reloads"] == 2
           and read_text(tmp + AUTH_KEYS).count(ST_ED[1]) == 1,
           "B-SSH again, the key present once: RESTORED, the drop-in removed, the guard stopped")
        ok([v for v, _e in final_reading(read_text(os.path.join(W[0], "logs", "35-B-SSH.log")))] == ["NOKEY",
                                                                                                    "RESTORED"],
           "B-SSH's log: two runs")
        # CONFIRMED where the guard reads active for a moment after its stop
        tmp = tree("lag")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        st_set(tmp, stop_lag=2)
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300050, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line])
        ok(rc == 0 and sha_of(tmp + DROPIN) == SSHD_SHA256, "B-SSH CONFIRMED, the guard read inactive on its third read "
                                                             "after its stop")
        # FAILED: sshd -t refuses the drop-in
        tmp = tree("sshd-late")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, told, clock = boss_case([(1797300020, lambda t: (st_login(tmp, t, "publickey", ST_ED[2]),
                                                             st_set(tmp, sshd_t_fail=True)))], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["FAILED"] and file_state(tmp + DROPIN) == "absent"
           and st["units"][GUARD + ".timer"]["ActiveState"] == "inactive", "B-SSH FAILED on sshd -t: undone")
        # FAILED: the guard not armed
        tmp = tree("norun")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        st_set(tmp, run_exit=1)
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line])
        ok(rc == BOSS_EXIT["FAILED"] and file_state(tmp + DROPIN) == "absent"
           and not os.path.lexists(tmp + DROPIN + TMP_SUFFIX) and st_state(tmp).get("reloads", 0) == 0,
           "B-SSH FAILED, the guard not armed: no drop-in, no reload")
        # ABORTED: an interruption after the guard is armed
        tmp = tree("interrupt")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")

        def boom(t):
            raise KeyboardInterrupt
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300030, boom)], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["ABORTED"] and file_state(tmp + DROPIN) == "absent"
           and st["units"][GUARD + ".timer"]["ActiveState"] == "inactive", "B-SSH ABORTED after arming: undone")
        rc, told, clock = boss_case([], ["not a key", "nor this", "nor that"])
        ok(rc == BOSS_EXIT["ABORTED"] and len([m for m in told if "не публичный" in m]) == 2, "three lines refused")
        # HOLD, KEYONLY
        for case, want in (("match", 4), ("other-password", 4), ("sshd-t-fail", 4), ("no-listen", 4),
                           ("keyonly-file", 0)):
            tmp = tree(case)
            got = in_mode("ssh", mode_ssh, "before")
            with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
                v = pre_verdict(json.load(fh))[0]
            ok(got == want and v == ("KEYONLY" if want == 0 else "HOLD"), "ssh before on %s: %s" % (case, v))
            if want == 0:
                ok(in_mode("ssh", mode_ssh, "after") == 0 and "G-SSH KEYONLY PASS" in LAST_OUT[0],
                   "ssh after on %s: G-SSH KEYONLY PASS" % case)
            if want == 4:
                ok(boss_case([], [key_line])[0] == BOSS_EXIT["REFUSED"] and file_state(tmp + DROPIN) == "absent",
                   "B-SSH refused on %s" % case)
        tmp = tree("pty")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, screen = pty_case(tmp, key_line)
        logt = read_text(os.path.join(W[0], "logs", "35-B-SSH.log"))
        ok(rc == 0 and final_reading(logt) == [("CONFIRMED", 0)] and sha_of(tmp + DROPIN) == SSHD_SHA256
           and RU["confirmed"] in screen and ST_ED[1] not in logt and IPV4.search(logt) is None,
           "B-SSH at a real pseudo-terminal: the key typed once asked, CONFIRMED, its log without the key's text")
        tmp = tree("loopback-closed")
        st_set(tmp, refuse=["127.0.0.1"])
        got = in_mode("ssh", mode_ssh, "before")
        with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
            sb = json.load(fh)
        ok(got == 0 and sb["methods"] == ["publickey,password"] and sb["methods_from"] ==
           "a global address of the host, #1" and IPV4.search(LAST_OUT[0]) is None,
           "loopback closed: the methods read from the host's global address, the address never printed")
    finally:
        ROOT[0], W[0], SLEEP[0] = saved[0], saved[1], saved[4]
        os.environ["PATH"] = saved[2]
        if saved[3] is None:
            os.environ.pop("TZ70_ST_ROOT", None)
        else:
            os.environ["TZ70_ST_ROOT"] = saved[3]
    MODE[0] = "selftest"
    remove_tree(base)
    SELF_TMP[0] = None
    assert not os.path.lexists(base), "the self-test's tree stands"
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] and not REFUSED else 1

# ---- main ------------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "recorder": (1, mode_recorder),
         "ssh": (1, mode_ssh), "boss": (0, mode_boss), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    assert mode == "selftest" or is_capture_host(), "BLOCKED: %s runs on the capture host" % mode
    assert mode == "selftest" or os.getcwd() == WORK, "run from %s" % WORK
    assert mode in ("selftest", "fingerprint", "number", "refs") or os.geteuid() == 0, "run as root"
    MODE[0] = mode
    out("TZ-70 %s %s %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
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
