#!/usr/bin/env python3
"""TZ-64 - KM1's unit, resting bids for the favourite on Kalshi from subaccount 1: the capture host's instrument of
this run. KM1's own code does the run's work on the Kalshi host; this file reads the capture host and the repository,
and reads the Kalshi host's sshd from outside.

On the capture host, from /root/tz64-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-64, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz64-work, under its own /usr/bin/python3 -I:
    studio            G-STUDIO: map section 7 item 233's conditions read wherever the studio is installed; exit 4
                      on any breach
    k2-records        G-K2REC: K2's records copied for their Release by TZ-63a's records_flow, loaded from its
                      frozen file by its SHA-256; exit 4 where a secret or one of its forms is in a copy

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; methods runs
ssh, which offers no key and answers no prompt, and prints nothing of its text but the methods; studio runs systemctl
and docker, which read; k2-records reads K2's record and the four values it counts, never a key.

Written for CryptoTZ/TZ-64-km1-unit.md, from TZ-63a's instrument, its records loaded from TZ-63a's own file. The TZ is
the specification.
"""

import datetime
import gzip
import hashlib
import importlib.util
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time

if not __debug__:
    sys.stderr.write("tz64: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz64-km1-unit.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-06-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 82, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-64-"
OWN_TZ = "CryptoTZ/TZ-64-km1-unit.md"
BRANCH = "tz-64-km1-unit"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz64-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-69's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot", "/var/lib/km1-bot", "/root/km1-bot-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the Kalshi host's modes: K2's records (map section 9 O2) and the studio's conditions (map section 7 item 233)
K2_VAR = "/var/lib/k2-bot"
K2_ETC = "/etc/kalshi-bot"
K2_SECRETS = ("telegram-token", "chat-id", "key-id", "km1/key-id")   # TZ-63a's SECRETS: counted, never printed
TZ63A = WORK + "/research/tz63a-k2-balance.py"
TZ63A_SHA256 = "6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3"   # map section 0, its row
K2REC = WORK + "/k2-records"
STUDIO_SLICE = "studio-app.slice"
STUDIO_LIMITS = (("MemoryHigh", "576716800"), ("MemoryMax", "629145600"), ("MemorySwapMax", "1610612736"),
                 ("CPUWeight", "20"), ("IOWeight", "20"))     # 550M, 600M and 1.5G in systemd's units of 1,024 bytes
STUDIO_ROOTS = ("/srv/studio", "/etc/studio", "/var/lib/studio", "/usr/local/libexec/studio")
STUDIO_DATA = ("/var/lib/studio",)        # (2): the studio's data, beside Docker's root, off the root file system
ROOT_FREE_MIN = 6000000000                # (2): / keeps at least 6 GB, of 10^9 bytes, whatever the studio writes
LISTEN_OK = (22, 80, 443)                 # (4): sshd, and Caddy alone on 80 and 443
NOLOGIN = ("/usr/sbin/nologin", "/sbin/nologin", "/bin/false", "/usr/bin/false")
OURS = (("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf",
         "2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9"),           # TZ-58's SSHD_SHA256
        ("/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf",
         "ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97"),           # TZ-58's JOURNALD_SHA256
        ("/etc/sysctl.d/zz-btc-5m-twap-swap.conf",
         "fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37"),           # TZ-58's SYSCTL_SHA256
        ("/etc/systemd/system/k2-bot.service",
         "d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222"))           # map section 0, its row
SWAP_FILE, SWAP_BYTES, SWAPPINESS = "/swapfile", 2516582400, "10"   # map section 6, the Kalshi host
APT_SINCE = "2026-11-28"                  # TZ-58 prepared the host from 23:41 UTC that day

# ---- the audit hook: TZ-64 section 2 as a pure function, and the hook that applies it ----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
KALSHI_MODES = ("studio", "k2-records")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "selftest": (), "studio": ("systemctl", "docker"), "k2-records": ()}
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


def _exclusive(wmode, flags):
    if isinstance(wmode, str):
        return "x" in wmode
    return isinstance(flags, int) and bool(flags & os.O_EXCL)


def _write_ok(mode, p, excl):
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; k2-records, its copies
    alone; studio, nothing. Pure."""
    if mode == "k2-records":
        return _under(p, K2REC)
    if mode == "selftest":
        return _under(p, WORK) or "/tz64-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-64 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and mode == "k2-records" and _under(p, K2_VAR):
            return None                  # k2-records lists K2's record, and no other mode does
        return "a listing under a capture's or a unit's own tree" if p and any(_under(p, r) for r in PROTECTED) \
            else None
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
            if mode == "k2-records" and not _writing(wmode, flags) and (
                    _under(p, K2_VAR) or p in [os.path.join(K2_ETC, x) for x in K2_SECRETS]):
                return None              # k2-records reads K2's record and the four values it counts, never a key
            return "an open under a capture's or a unit's own tree"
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


def stat_of(path):
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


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


def released(tree):
    """Whether G-DOWNLOAD proved that the Release tz-64-k2-records holds every copy of K2's records: each k2-* file of
    k2-records/ equal, by SHA-256, to its anonymous download in dl/ (map section 7 item 167)."""
    rec, dl = tree + "/k2-records", tree + "/dl"
    names = sorted(n for n in os.listdir(rec) if n.startswith("k2-")) if os.path.isdir(rec) else []
    return bool(names) and all(os.path.isfile(os.path.join(dl, n)) and
                               sha256_file(os.path.join(rec, n)) == sha256_file(os.path.join(dl, n)) for n in names)


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked - K2's records' copies and their download left to the Release that holds them where
    their download proved it (map section 7 item 167); an earlier session's directory checked reclaimable and not
    live."""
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
        rel = released(tree)
        out("reclaim: K2's records' copies %s" % ("held by the Release tz-64-k2-records, proved by their download - "
                                                 "left to it" if rel else "not proved held by a Release - copied"))
        skip = (wt, tmp) + ((tree + "/k2-records", tree + "/dl") if rel else ())
        c, k, h = copy_tree(tree, FORENSICS, skip, RECLAIM_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host: the studio's conditions (map section 7 item 233) ------------------------------------------


def listeners(text, v6=False):
    """The TCP sockets in LISTEN of /proc/net/tcp or tcp6: (port, loopback) each, sorted. Pure."""
    found = set()
    for line in text.splitlines()[1:]:
        cols = line.split()
        if len(cols) < 4 or cols[3] != "0A":
            continue
        addr, port = cols[1].split(":")
        if v6:
            lo = addr in ("00000000000000000000000001000000", "0000000000000000FFFF00000100007F")
        else:
            lo = addr[6:8] == "7F"       # the first octet, the last byte of the little-endian word: 127.0.0.0/8
        found.add((int(port, 16), lo))
    return sorted(found)


def apt_lines(text, since=APT_SINCE):
    """The `Commandline:` lines of apt's history whose `Start-Date:` is on or after `since`. Pure."""
    found, day = [], ""
    for line in text.splitlines():
        if line.startswith("Start-Date: "):
            day = line[12:22]
        elif line.startswith("Commandline: ") and day >= since:
            found.append(line[13:].strip())
    return found


UPGRADE_RE = re.compile(r"(?:^|/)apt(?:-get)?\s(?:.*\s)?(?:upgrade|full-upgrade|dist-upgrade)(?:\s|$)")
REBOOT_RE = re.compile(r'^\s*Unattended-Upgrade::Automatic-Reboot\s+"(?:true|1|yes)"', re.I | re.M)


def nnp(opts):
    """Whether a container's SecurityOpt holds no-new-privileges, set true. Pure."""
    return any(re.fullmatch(r"no-new-privileges(?:[:=]true)?", o or "") for o in opts or [])


def studio_judge(f):
    """Each of map section 7 item 233's conditions the host's state can show, judged: [(name, holds, detail)]; none
    where the studio is not installed. Pure."""
    if not f.get("installed"):
        return []
    rows = []
    sl = f.get("slice") or {}
    rows.append(("(1) studio-app.slice's limits", all(sl.get(k) == v for k, v in STUDIO_LIMITS),
                 " ".join("%s=%s" % (k, sl.get(k)) for k, _v in STUDIO_LIMITS)))
    sv = f.get("slices") or {}
    rows.append(("(1) Docker and containerd in it", sorted(sv) == ["containerd.service", "docker.service"] and
                 all(v == STUDIO_SLICE for v in sv.values()), " ".join("%s=%s" % kv for kv in sorted(sv.items()))))
    devs, dr = f.get("devs") or {}, f.get("docker_root")
    rows.append(("(2) Docker's root and the studio's data off /", bool(dr) and dr in devs and
                 all(d != f.get("dev_root") for d in devs.values()), " ".join(sorted(devs)) or "none read"))
    free = f.get("root_free", 0)
    rows.append(("(2) / keeps 6 GB", free >= ROOT_FREE_MIN, "%d bytes available" % free))
    users = f.get("users") or []
    grp = f.get("groups") or {}
    rows.append(("(4) no studio-* user in docker", not [u for u in grp.get("docker", []) if u.startswith("studio-")],
                 "docker: %s" % ",".join(grp.get("docker", [])) or "docker: none"))
    rows.append(("(4) Docker's socket root:docker 0660", not f.get("docker") or f.get("sock") == [0o660, 0, "docker"],
                 str(f.get("sock"))))
    bad, pub = [], {}
    roots = STUDIO_ROOTS + ((dr,) if dr else ())
    for c in f.get("containers") or []:
        n = c.get("name", "?")
        bad += [n + " privileged"] if c.get("privileged") else []
        bad += [] if nnp(c.get("secopt")) else [n + " without no-new-privileges"]
        bad += [n + " in the host's network"] if c.get("net") == "host" else []
        bad += [n + " in the host's PID namespace"] if c.get("pid") == "host" else []
        bad += [n + " mounts " + src for typ, src in c.get("mounts") or [] if typ == "bind" and
                not any(_under(src, r) for r in roots)]
        for binds in (c.get("ports") or {}).values():
            for b in binds or []:
                if b.get("HostIp") not in ("127.0.0.1", "::1"):
                    pub.setdefault(n, set()).add(int(b.get("HostPort") or 0))
    many = len(f.get("containers") or [])
    rows.append(("(4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount "
                 "outside the studio's paths", not bad, "; ".join(bad) or "%d containers" % many))
    rows.append(("(4) one container published, on 80 and 443 alone", len(pub) <= 1 and
                 all(ps <= {80, 443} for ps in pub.values()), " ".join("%s:%s" % (k, sorted(v)) for k, v in
                                                                      sorted(pub.items())) or "none"))
    wide = sorted({p for p, lo in f.get("listen") or [] if not lo})
    rows.append(("(4) listening beyond loopback: 22, 80 and 443 alone", all(p in LISTEN_OK for p in wide),
                 "ports %s" % wide))
    priv = set(grp.get("sudo", []) + grp.get("admin", []) + grp.get("wheel", []))
    ubad = [u["name"] for u in users if u.get("uid", 0) >= 1000 or u.get("shell") not in NOLOGIN or u.get("keys") or
            u["name"] in priv]
    rows.append(("(5) studio-* users: system, nologin, no SSH key, no sudo", not ubad and not f.get("sudoers"),
                 "users %d; breaching %s; sudoers naming them %s" % (len(users), ubad, f.get("sudoers"))))
    ups = [c for c in f.get("apt") or [] if UPGRADE_RE.search(c)]
    rows.append(("(6) no apt upgrade since " + APT_SINCE, not ups,
                 "%d commands, upgrades %s" % (len(f.get("apt") or []), ups)))
    py = f.get("pyuser") or []
    rows.append(("(6) nothing pip-installed into the system Python", not py, "%d entries %s" % (len(py), py[:3])))
    ours = f.get("ours") or {}
    rows.append(("(7) our drop-ins and K2's unit file byte for byte", all(ours.get(p) == h for p, h in OURS),
                 " ".join("%s %s" % (os.path.basename(p), "equal" if ours.get(p) == h else "CHANGED")
                          for p, h in OURS)))
    rows.append(("(7) the swap and vm.swappiness", f.get("swap") == [SWAP_FILE, SWAP_BYTES, True] and
                 f.get("swappiness") == SWAPPINESS, "%s swappiness %s" % (f.get("swap"), f.get("swappiness"))))
    rows.append(("(7) time synchronized, the automatic reboot unset", bool(f.get("ntp")) and not f.get("autoreboot"),
                 "synchronized %s, automatic reboot %s" % (f.get("ntp"), f.get("autoreboot"))))
    return rows


def show(unit, props):
    """systemctl show of one unit's properties: a dict."""
    rc, so, _se = run(["systemctl", "show", unit] + [x for p in props for x in ("-p", p)])
    return dict(line.split("=", 1) for line in so.splitlines() if "=" in line) if rc == 0 else {}


def studio_facts():
    """The host as map section 7 item 233's conditions read it: plain values alone. Reads files and /proc; runs
    systemctl and docker, which read."""
    f = {}
    pw = [x.split(":") for x in (read_text("/etc/passwd", "") or "").splitlines() if x.count(":") >= 6]
    f["users"] = [{"name": x[0], "uid": int(x[2]), "shell": x[6],
                   "keys": os.path.exists(os.path.join(x[5], ".ssh", "authorized_keys"))}
                  for x in pw if x[0].startswith("studio-")]
    gr = [x.split(":") for x in (read_text("/etc/group", "") or "").splitlines() if x.count(":") >= 3]
    f["groups"] = {x[0]: [m for m in x[3].split(",") if m] for x in gr if x[0] in ("docker", "sudo", "admin", "wheel")}
    sud = ["/etc/sudoers"] + (sorted(os.path.join("/etc/sudoers.d", n) for n in os.listdir("/etc/sudoers.d"))
                              if os.path.isdir("/etc/sudoers.d") else [])
    f["sudoers"] = [p for p in sud if "studio" in (read_text(p, "") or "")]
    f["units"] = sorted(n for n in os.listdir("/etc/systemd/system") if n.startswith("studio-"))
    f["roots"] = [r for r in STUDIO_ROOTS if os.path.exists(r)]
    f["docker"] = os.path.exists("/usr/bin/docker") or os.path.exists("/usr/bin/dockerd")
    f["installed"] = bool(f["users"] or f["units"] or f["roots"] or f["docker"])
    if not f["installed"]:
        return f
    f["slice"] = show(STUDIO_SLICE, [k for k, _v in STUDIO_LIMITS] + ["LoadState"])
    f["slices"] = {u: show(u, ["Slice"]).get("Slice") for u in ("docker.service", "containerd.service")}
    f["dev_root"] = os.stat("/").st_dev
    rc, so, _se = run(["docker", "info", "--format", "{{.DockerRootDir}}"]) if f["docker"] else (1, "", "")
    f["docker_root"] = so.strip() if rc == 0 and so.strip() else None
    f["devs"] = {p: os.stat(p).st_dev for p in ((f["docker_root"],) if f["docker_root"] else ()) + STUDIO_DATA
                 if os.path.exists(p)}
    f["root_free"] = fs_bytes("/")[1]
    st = None
    for sock in ("/run/docker.sock", "/var/run/docker.sock"):
        if os.path.exists(sock):
            x = os.stat(sock)
            names = {int(g[2]): g[0] for g in gr}
            st = [x.st_mode & 0o7777, x.st_uid, names.get(x.st_gid, str(x.st_gid))]
            break
    f["sock"] = st
    f["containers"] = []
    rc, so, _se = run(["docker", "ps", "-aq", "--no-trunc"]) if f["docker"] else (1, "", "")
    ids = so.split() if rc == 0 else []
    if ids:
        rc, so, _se = run(["docker", "inspect"] + ids, timeout=60)
        for c in (json.loads(so) if rc == 0 else []):
            hc = c.get("HostConfig") or {}
            f["containers"].append({"name": (c.get("Name") or "?").lstrip("/"),
                                    "privileged": bool(hc.get("Privileged")),
                                    "secopt": hc.get("SecurityOpt") or [], "net": hc.get("NetworkMode"),
                                    "pid": hc.get("PidMode"),
                                    "mounts": [[m.get("Type"), m.get("Source") or ""] for m in c.get("Mounts") or []],
                                    "ports": hc.get("PortBindings") or {}})
    f["listen"] = listeners(read_text("/proc/net/tcp", "") or "") + listeners(read_text("/proc/net/tcp6", "") or "",
                                                                              True)
    hist = []
    for n in sorted(os.listdir("/var/log/apt")) if os.path.isdir("/var/log/apt") else []:
        p = os.path.join("/var/log/apt", n)
        if n == "history.log":
            hist.append(read_text(p, "") or "")
        elif re.fullmatch(r"history\.log\.[0-9]+\.gz", n):
            with gzip.open(p, "rt", encoding="utf-8", errors="replace") as fh:
                hist.append(fh.read())
    f["apt"] = [c for t in hist for c in apt_lines(t)]
    py = []
    for base in ("/usr/local/lib",):
        for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for sub in ("dist-packages", "site-packages"):
                q = os.path.join(base, d, sub)
                if d.startswith("python3") and os.path.isdir(q):
                    py += [os.path.join(q, e) for e in sorted(os.listdir(q))]
    f["pyuser"] = py
    f["ours"] = {p: (sha256_file(p)[0] if os.path.isfile(p) else None) for p, _h in OURS}
    swaps = [x.split()[0] for x in (read_text("/proc/swaps", "") or "").splitlines()[1:] if x.split()]
    f["swap"] = [SWAP_FILE, os.stat(SWAP_FILE).st_size if os.path.exists(SWAP_FILE) else None, SWAP_FILE in swaps]
    f["swappiness"] = (read_text("/proc/sys/vm/swappiness", "") or "").strip()
    f["ntp"] = os.path.exists("/run/systemd/timesync/synchronized")
    conf = ["/etc/apt/apt.conf"] + (sorted(os.path.join("/etc/apt/apt.conf.d", n) for n in
                                           os.listdir("/etc/apt/apt.conf.d")) if os.path.isdir("/etc/apt/apt.conf.d")
                                    else [])
    f["autoreboot"] = [p for p in conf if REBOOT_RE.search(read_text(p, "") or "")]
    btime = [x for x in (read_text("/proc/stat", "") or "").splitlines() if x.startswith("btime ")]
    f["boot"] = utc(int(btime[0].split()[1])) if btime else None
    lib = "/usr/local/libexec/studio"
    f["uninstall"] = sorted(n for n in os.listdir(lib) if "uninstall" in n) if os.path.isdir(lib) else []
    return f


def mode_studio():
    """G-STUDIO: map section 7 item 233's conditions read on the Kalshi host wherever the studio is installed, before
    anything of KM1's is installed; exit 4 on any breach."""
    assert not is_capture_host() and os.path.isdir(K2_ETC), "BLOCKED: studio runs on the Kalshi host"
    f = studio_facts()
    out("STUDIO installed %s: studio-* users %d; units %s; trees %s; Docker %s" % (
        f["installed"], len(f["users"]), f["units"], f["roots"], f["docker"]))
    if not f["installed"]:
        out("G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker")
        return 0
    rows = studio_judge(f)
    for name, good, detail in rows:
        out("STUDIO %s %s: %s" % ("PASS" if good else "FAIL", name, detail))
    out("STUDIO read, not judged: boot %s; uninstall %s; the studio's units %s" % (f["boot"], f["uninstall"],
                                                                                  f["units"]))
    bad = [r for r in rows if not r[1]]
    out("G-STUDIO %s: %d of %d conditions hold" % ("PASS" if not bad else "FAIL", len(rows) - len(bad), len(rows)))
    return 0 if not bad else 4

# ---- the Kalshi host: K2's records, published (CANON hard rule 16; map section 9 O2) ------------------------------


def load_tz63a(path=TZ63A):
    """TZ-63a's instrument from its frozen file, by its SHA-256 (map section 0): its records_flow is the one copier of
    K2's records."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == TZ63A_SHA256, "BLOCKED: %s is not TZ-63a's frozen file" % path
    sys.dont_write_bytecode = True       # no cache written beside a frozen file
    spec = importlib.util.spec_from_file_location("tz63a_k2_balance", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def k2_notes(t, rows, counts, stop, reading):
    """The Release's notes, this TZ's: the instant, K2's stop and reading as its own record holds them, the files and
    the counts - names and numbers alone. Pure."""
    said = ("its stop record %s at %s" % (masked(stop.get("reason")), utc(stop["t"])) if stop and stop.get("t")
            else "no stop record")
    rd = reading or {}
    lines = ["K2's records on the Kalshi host, read at %s by TZ-64: %s; its reading %s at %s units. Its state, "
             "orders, series, prove and stop records, journal and service log, %d files." % (
                 utc(t), said, rd.get("verdict", "none"), rd.get("n", 0), len(rows)), "",
             "Every UUID is cut to its first eight characters. No file holds the bot's token, its chat's id, K2's or "
             "KM1's Key ID, nor a bot token's, a private key's, an IPv4 address's or a whole UUID's form: TZ-63a's "
             "records_flow counted each, %d in all." % sum(counts.values()), "",
             "Each file's SHA-256 is in k2-records-manifest.txt. Specification: CryptoTZ/TZ-64-km1-unit.md; the "
             "copier: research/tz63a-k2-balance.py; the unit: engine/k2-bot.py.", ""]
    lines += ["- `%s`, from `%s`: %d lines, %d bytes" % (r[0], r[1], r[4], r[5]) for r in rows]
    return "\n".join(lines) + "\n"


def mode_k2_records():
    """G-K2REC: K2's records copied for their Release by TZ-63a's records_flow, on the Kalshi host alone."""
    assert not is_capture_host() and os.path.isdir(K2_ETC) and os.path.isdir(K2_VAR), \
        "BLOCKED: k2-records runs on the Kalshi host"
    assert not os.path.exists(K2REC), "BLOCKED: %s exists" % K2REC
    m = load_tz63a()
    ok, rows, counts, left, unread = m.records_flow(K2_VAR, K2_ETC, K2REC)
    stop = json.loads(read_text(os.path.join(K2_VAR, "stop.json"), "null") or "null")
    reading = (json.loads(read_text(os.path.join(K2_VAR, "state.json"), "{}") or "{}") or {}).get("reading")
    if ok:
        os.remove(os.path.join(K2REC, "notes.md"))
        with open(os.path.join(K2REC, "notes.md"), "x", encoding="utf-8") as fh:
            fh.write(k2_notes(time.time(), rows, counts, stop, reading))
    for name, rel, l0, b0, l1, b1, h in rows:
        out("RECORD %s from %s: %d lines %d bytes; the copy %d lines %d bytes sha256 %s" % (name, rel, l0, b0, l1, b1,
                                                                                           h))
    for rel in left:
        out("LEFT %s: not a record of K2's" % rel)
    for rel in unread:
        out("UNREAD %s/%s: no value to count" % (K2_ETC, rel))
    for label in sorted(counts):
        out("COUNT %s in the copies: %d" % (label, counts[label]))
    out("K2 STOP %s; READING %s" % (masked(json.dumps(stop, sort_keys=True)) if stop else "none",
                                    json.dumps(reading, sort_keys=True)))
    out("G-K2REC %s: %d files%s" % ("PASS" if ok else "FAIL", len(rows), ", every count 0, %s kept" % K2REC
                                    if ok else "; the copies removed"))
    return 0 if ok else 4


# ---- the self-test: literals and temporary trees -------------------------------------------------------------------


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63a's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-63-km1-account.md", "CryptoReports/TZ-63a-k2-balance-report.md",
                       "CryptoTZ/TZ-69-liq-guard-v3-panel.md", "CryptoTZ/TZ-64a-km1-unit.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-64-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-64-km1-unit-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-63a-k2-balance.md"], OWN_TZ)[0],
       "NUMBER: TZ-63's, TZ-63a's, TZ-64a's and TZ-69's files are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-64-km1-unit\nd\trefs/pull/64/head\n"
                             "e\trefs/tags/rewardbook-streams-1796531420\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-63a-k2-balance\n")[1], "refs: TZ-63a's branch is not this TZ's")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz63a-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("methods", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/root/km1-bot-svc/km1-bot.py", "r", None)), "KM1's code tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("number", "open", ("/etc/kalshi-bot/x", "w", None)), "a write outside the work tree"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("methods", "subprocess.Popen", ("ssh", ["ssh"])) is None and
       policy("number", "subprocess.Popen", ("git", ["git"])) is None and
       policy("scratch", "open", (WORK + "/logs/x", "a", None)) is None, "the hook allows each mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR)) is None for m in CAPTURE_MODES + ("selftest",)) and
       policy("number", "open", ("/dev/sda", None, os.O_RDWR)) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the Kalshi host's modes: the hook
    ok(policy("studio", "subprocess.Popen", ("docker", ["docker"])) is None and
       policy("studio", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("studio", "subprocess.Popen", ("git", ["git"])) is not None and
       policy("studio", "open", (WORK + "/x", "w", None)) is not None and
       policy("studio", "open", (K2_ETC + "/chat-id", "r", None)) is not None,
       "studio runs systemctl and docker, writes nothing and reads no secret")
    ok(policy("k2-records", "open", (K2_VAR + "/state.json", "r", None)) is None and
       policy("k2-records", "open", (K2_ETC + "/chat-id", "r", None)) is None and
       policy("k2-records", "os.listdir", (K2_VAR + "/journal",)) is None and
       policy("k2-records", "open", (K2REC + "/k2--state.json", "xb", None)) is None and
       policy("k2-records", "open", (K2_ETC + "/ed25519.key", "rb", None)) is not None and
       policy("k2-records", "open", (K2_ETC + "/km1/ed25519.key", "rb", None)) is not None and
       policy("k2-records", "open", (K2_VAR + "/state.json", "w", None)) is not None and
       policy("k2-records", "open", (WORK + "/logs/x", "a", None)) is not None and
       policy("number", "os.listdir", (K2_VAR,)) is not None,
       "k2-records reads K2's record and the four values it counts, never a key, and writes its copies alone")
    # G-STUDIO's readings and its judge
    tcp = ("  sl  local_address rem_address   st\n   0: 00000000:0016 00000000:0000 0A 0\n"
           "   1: 3500007F:0035 00000000:0000 0A 0\n   2: 00000000:1538 00000000:0000 01 0\n")
    tcp6 = ("  sl  local_address rem_address st\n   0: 00000000000000000000000000000000:01BB 0:0 0A 0\n"
            "   1: 00000000000000000000000001000000:1F90 0:0 0A 0\n")
    ok(listeners(tcp) == [(22, False), (53, True)] and listeners(tcp6, True) == [(443, False), (8080, True)],
       "the listeners: their ports and loopback, those in LISTEN alone")
    hist = ("Start-Date: 2026-11-20  10:00:00\nCommandline: apt-get -y upgrade\n\n"
            "Start-Date: 2026-12-05  10:00:00\nCommandline: apt-get install -y docker-ce\n"
            "Start-Date: 2026-12-05  11:00:00\nCommandline: /usr/bin/unattended-upgrade\n")
    al = apt_lines(hist)
    ok(al == ["apt-get install -y docker-ce", "/usr/bin/unattended-upgrade"] and
       not [c for c in al if UPGRADE_RE.search(c)] and UPGRADE_RE.search("apt full-upgrade -y") and
       UPGRADE_RE.search("/usr/bin/apt-get -y dist-upgrade") and REBOOT_RE.search(
           'Unattended-Upgrade::Automatic-Reboot "true";') and not REBOOT_RE.search(
           '//Unattended-Upgrade::Automatic-Reboot "true";'), "apt's history since TZ-58 and the automatic reboot")
    good = {"installed": True, "slice": dict(STUDIO_LIMITS), "docker": True, "sock": [0o660, 0, "docker"],
            "slices": {"docker.service": STUDIO_SLICE, "containerd.service": STUDIO_SLICE}, "dev_root": 1,
            "docker_root": "/srv/studio-data/docker", "devs": {"/srv/studio-data/docker": 2, "/var/lib/studio": 2},
            "root_free": ROOT_FREE_MIN, "groups": {"docker": [], "sudo": ["ubuntu"]}, "sudoers": [],
            "users": [{"name": "studio-app", "uid": 998, "shell": "/usr/sbin/nologin", "keys": False}],
            "containers": [{"name": "caddy", "privileged": False, "secopt": ["no-new-privileges:true"], "net": "s",
                            "pid": "", "mounts": [["bind", "/etc/studio/Caddyfile"], ["volume", "/x/volumes/y"]],
                            "ports": {"80/tcp": [{"HostIp": "", "HostPort": "80"}],
                                      "443/udp": [{"HostIp": "0.0.0.0", "HostPort": "443"}]}},
                           {"name": "db", "privileged": False, "secopt": ["no-new-privileges"], "net": "s", "pid": "",
                            "mounts": [], "ports": {"5432/tcp": [{"HostIp": "127.0.0.1", "HostPort": "5432"}]}}],
            "listen": [(22, False), (80, False), (443, False), (5432, True), (53, True)], "pyuser": [],
            "apt": ["apt-get install -y docker-ce"], "ours": dict(OURS), "swap": [SWAP_FILE, SWAP_BYTES, True],
            "swappiness": "10", "ntp": True, "autoreboot": []}
    ok(studio_judge({"installed": False}) == [] and len(studio_judge(good)) == 15 and
       all(r[1] for r in studio_judge(good)), "G-STUDIO: none judged where the studio is not installed; 15 hold")

    def breach(i, edit):
        f = json.loads(json.dumps(good))
        f["listen"] = [tuple(x) for x in f["listen"]]
        edit(f)
        return [k for k, r in enumerate(studio_judge(f)) if not r[1]] == [i]

    edits = ((0, lambda f: f["slice"].update(MemoryMax="infinity")),
             (1, lambda f: f["slices"].update({"docker.service": "system.slice"})),
             (2, lambda f: f["devs"].update({"/var/lib/studio": 1})), (3, lambda f: f.update(root_free=5999999999)),
             (4, lambda f: f["groups"].update(docker=["studio-app"])),
             (5, lambda f: f.update(sock=[0o666, 0, "docker"])),
             (6, lambda f: f["containers"][0].update(privileged=True)),
             (6, lambda f: f["containers"][1].update(pid="host")),
             (6, lambda f: f["containers"][1].update(mounts=[["bind", "/root"]])),
             (7, lambda f: f["containers"][1]["ports"]["5432/tcp"][0].update(HostIp="")),
             (8, lambda f: f.update(listen=f["listen"] + [(5432, False)])),
             (9, lambda f: f["users"][0].update(shell="/bin/bash")), (10, lambda f: f.update(apt=["apt -y upgrade"])),
             (11, lambda f: f.update(pyuser=["/usr/local/lib/python3.12/dist-packages/x"])),
             (12, lambda f: f["ours"].update({OURS[3][0]: "0" * 64})), (13, lambda f: f.update(swappiness="60")),
             (14, lambda f: f.update(autoreboot=["/etc/apt/apt.conf.d/50unattended-upgrades"])))
    ok([i for i, e in edits if not breach(i, e)] == [], "G-STUDIO: each breach fails its own condition alone")
    # K2's records: the notes, and TZ-63a's frozen file loaded by its SHA-256 alone
    notes = k2_notes(1795996800, [("k2--state.json", "state.json", 1, 2, 1, 2, "0" * 64)], {"a": 0},
                     {"reason": "UNRECONCILED", "t": 1795996800}, {"verdict": "UNDECIDABLE", "n": 100})
    ok("by TZ-64: its stop record UNRECONCILED at 2026-11-30T00:00:00Z; its reading UNDECIDABLE at 100 units" in notes
       and "1 files" in notes and "- `k2--state.json`, from `state.json`: 1 lines, 2 bytes" in notes,
       "the Release's notes: the stop, the reading and each file")
    m = load_tz63a(os.path.join(PRIMARY, "research/tz63a-k2-balance.py"))
    ok(m.SECRETS == K2_SECRETS and m.MANIFEST == "k2-records-manifest.txt" and callable(m.records_flow) and
       m.K2_VAR == K2_VAR and m.K2_ETC == K2_ETC, "TZ-63a's records_flow loaded from its frozen file")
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
    os.makedirs(TMP + "/rt/k2-records")
    os.makedirs(TMP + "/rt/dl")
    for d in ("k2-records", "dl"):
        for nm in ("k2--state.json", "k2-records-manifest.txt"):
            with open(os.path.join(TMP, "rt", d, nm), "xb") as fh:
                fh.write(nm.encode())
    with open(TMP + "/rt/k2-records/notes.md", "xb") as fh:
        fh.write(b"notes\n")
    proved = released(TMP + "/rt")
    os.remove(TMP + "/rt/dl/k2--state.json")
    ok(proved and not released(TMP + "/rt") and not released(TMP + "/none"),
       "K2's records left to the Release only where every copy's download is equal")
    with open(TMP + "/other.py", "xb") as fh:
        fh.write(b"pass\n")
    try:
        load_tz63a(TMP + "/other.py")
        ok(False, "another file refused")
    except AssertionError:
        ok(True, "another file refused")
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "selftest": (0, mode_selftest), "studio": (0, mode_studio), "k2-records": (0, mode_k2_records)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-64 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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
