#!/usr/bin/env python3
"""TZ-72 - KM1's third version on the Kalshi host: the capture host's instrument of this run, and G-STUDIO on the
Kalshi host. KM1's own code does the run's work there; this file reads the capture host, the repository and the
studio's install.

On the capture host, from /root/tz72-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-72, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz72-work, under its own /usr/bin/python3 -I:
    studio            G-STUDIO: map section 7 item 233's conditions read wherever the studio is installed and
                      reported, each condition judged; exit 0 where all hold, 4 where any fails - a report, not a
                      gate of the run (map section 7 item 233, revised); a fact the host does not yield is named
                      unreadable and its condition fails, and the read never ends on it; (1)'s limits judged at or
                      under item 233's, as TZ-71a's audit accepted them (map section 7 item 242)

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; studio runs
systemctl and docker, which read.

Written for CryptoTZ/TZ-71-km1-v2.md, from TZ-64's instrument; for CryptoTZ/TZ-71a-km1-v2.md, TZ-71's with gzip
imported - TZ-71 BLOCKED on its NameError - studio's facts read under a root and through a runner so that its
self-test reads a host of its own, each fact guarded, and studio a report; for CryptoTZ/TZ-72-km1-v3.md, TZ-71a's under
TZ-72's names, (1)'s limits judged at or under item 233's. The TZ is the specification.
"""

import datetime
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

if not __debug__:
    sys.stderr.write("tz72: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz72-km1-v3.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-07-d"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 89, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-72-"
OWN_TZ = "CryptoTZ/TZ-72-km1-v3.md"
BRANCH = "tz-72-km1-v3"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz72-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-71a's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot", "/var/lib/km1-bot", "/root/km1-bot-svc", "/var/lib/kalshi-attest",
             "/root/kalshi-attest-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the Kalshi host's mode: the studio's conditions (map section 7 item 233), TZ-64's judge but (1)'s limits
K2_VAR = "/var/lib/k2-bot"
K2_ETC = "/etc/kalshi-bot"
STUDIO_SLICE = "studio-app.slice"
STUDIO_LIMITS = (("MemoryHigh", "576716800"), ("MemoryMax", "629145600"), ("MemorySwapMax", "1610612736"),
                 ("CPUWeight", "20"), ("IOWeight", "20"))     # 550M, 600M and 1.5G in systemd's units of 1,024 bytes:
                                                               # each a ceiling, the studio held at or under it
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

# ---- the audit hook: TZ-72 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim")
KALSHI_MODES = ("studio",)
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "selftest": (),
         "studio": ("systemctl", "docker")}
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
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; studio, nothing.
    Pure."""
    if mode == "selftest":
        return _under(p, WORK) or "/tz72-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-72 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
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
            if p is not None and not _write_ok(mode, p, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if any(_under(p, r) for r in PROTECTED):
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
        skip = (wt, tmp)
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


def apt_dated(text, since=APT_SINCE):
    """apt_lines' commands with their Start-Date's day: [(day, command)], since on or after `since`. Pure."""
    found, day = [], ""
    for line in text.splitlines():
        if line.startswith("Start-Date: "):
            day = line[12:22]
        elif line.startswith("Commandline: ") and day >= since:
            found.append((day, line[13:].strip()))
    return found


UPGRADE_RE = re.compile(r"(?:^|/)apt(?:-get)?\s(?:.*\s)?(?:upgrade|full-upgrade|dist-upgrade)(?:\s|$)")
REBOOT_RE = re.compile(r'^\s*Unattended-Upgrade::Automatic-Reboot\s+"(?:true|1|yes)"', re.I | re.M)


ROW_FACTS = (("slice",), ("slices",), ("docker_root", "devs", "dev_root"), ("root_free",), ("groups",),
             ("docker", "sock"), ("containers", "docker_root"), ("containers",), ("listen",),
             ("users", "groups", "sudoers"), ("apt",), ("pyuser",), ("ours",), ("swap", "swappiness"),
             ("ntp", "autoreboot"))    # each of studio_judge's 15 rows, in its order: the facts it rests on


def nnp(opts):
    """Whether a container's SecurityOpt holds no-new-privileges, set true. Pure."""
    return any(re.fullmatch(r"no-new-privileges(?:[:=]true)?", o or "") for o in opts or [])


def limits_hold(sl):
    """(1)'s five limits of studio-app.slice as TZ-71a's audit accepted them: each a number at or under item 233's -
    the studio held to less than agreed is the safer side for our units (map section 7 item 242). Pure."""
    return all(re.fullmatch(r"[0-9]+", str(sl.get(k) or "")) is not None and int(sl.get(k)) <= int(v)
               for k, v in STUDIO_LIMITS)


def studio_judge(f):
    """Each of map section 7 item 233's conditions the host's state can show, judged: [(name, holds, detail)]; none
    where the studio is not installed. Pure."""
    if not f.get("installed"):
        return []
    rows = []
    sl = f.get("slice") or {}
    rows.append(("(1) studio-app.slice's limits, each at or under item 233's", limits_hold(sl),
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
    dated = [list(x) for x in f.get("apt_dated") or [] if UPGRADE_RE.search(x[1])]
    rows.append(("(6) no apt upgrade since " + APT_SINCE, not ups,
                 "%d commands, upgrades %s" % (len(f.get("apt") or []), dated or ups)))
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
    gone = f.get("unreadable") or {}
    for i, facts in enumerate(ROW_FACTS):
        lost = [x for x in facts if x in gone]
        if lost:
            rows[i] = (rows[i][0], False, "unreadable: " + "; ".join("%s %s" % (x, gone[x]) for x in lost))
    return rows


def studio_facts(root="/", runner=None):
    """The host as map section 7 item 233's conditions read it: plain values alone. Reads files and /proc under root;
    runs systemctl and docker through runner, which read. A fact the host does not yield is named in
    f["unreadable"] with its error and takes its default; the read goes on and never ends on it (TZ-71a section 1.9)."""
    rn = runner or run
    f = {"unreadable": {}}

    def P(p):
        return os.path.join(root, p.lstrip("/"))

    def grab(name, fn, default):
        try:
            return fn()
        except Exception as exc:          # a fact unread is named, and its condition fails; never the read's end
            f["unreadable"][name] = "%s: %s" % (type(exc).__name__, str(exc)[:160])
            return default

    def sshow(unit, props):
        rc, so, _se = rn(["systemctl", "show", unit] + [x for p_ in props for x in ("-p", p_)])
        return dict(line.split("=", 1) for line in so.splitlines() if "=" in line) if rc == 0 else {}

    pw = grab("users", lambda: [x.split(":") for x in (read_text(P("/etc/passwd"), "") or "").splitlines()
                                if x.count(":") >= 6], [])
    f["users"] = grab("users", lambda: [{"name": x[0], "uid": int(x[2]), "shell": x[6],
                                         "keys": os.path.exists(os.path.join(P(x[5]), ".ssh", "authorized_keys"))}
                                        for x in pw if x[0].startswith("studio-")], [])
    gr = grab("groups", lambda: [x.split(":") for x in (read_text(P("/etc/group"), "") or "").splitlines()
                                 if x.count(":") >= 3], [])
    f["groups"] = grab("groups", lambda: {x[0]: [m for m in x[3].split(",") if m] for x in gr
                                          if x[0] in ("docker", "sudo", "admin", "wheel")}, {})

    def sudoers():
        sud = [P("/etc/sudoers")] + (sorted(os.path.join(P("/etc/sudoers.d"), n) for n in
                                            os.listdir(P("/etc/sudoers.d"))) if os.path.isdir(P("/etc/sudoers.d"))
                                     else [])
        return ["/" + os.path.relpath(q, root) for q in sud if "studio" in (read_text(q, "") or "")]
    f["sudoers"] = grab("sudoers", sudoers, [])
    f["units"] = grab("units", lambda: sorted(n for n in os.listdir(P("/etc/systemd/system"))
                                              if n.startswith("studio-")), [])
    f["roots"] = grab("roots", lambda: [r for r in STUDIO_ROOTS if os.path.exists(P(r))], [])
    f["docker"] = grab("docker", lambda: os.path.exists(P("/usr/bin/docker")) or os.path.exists(P("/usr/bin/dockerd")),
                       False)
    f["installed"] = bool(f["users"] or f["units"] or f["roots"] or f["docker"]) or bool(
        set(f["unreadable"]) & {"users", "units", "roots", "docker"})
    if not f["installed"]:
        return f
    f["slice"] = grab("slice", lambda: sshow(STUDIO_SLICE, [k for k, _v in STUDIO_LIMITS] + ["LoadState"]), {})
    f["slices"] = grab("slices", lambda: {u: sshow(u, ["Slice"]).get("Slice")
                                          for u in ("docker.service", "containerd.service")}, {})
    f["dev_root"] = grab("dev_root", lambda: os.stat(P("/")).st_dev, None)

    def docker_root():
        rc, so, _se = rn(["docker", "info", "--format", "{{.DockerRootDir}}"]) if f["docker"] else (1, "", "")
        return so.strip() if rc == 0 and so.strip() else None
    f["docker_root"] = grab("docker_root", docker_root, None)
    f["devs"] = grab("devs", lambda: {p: os.stat(P(p)).st_dev for p in
                                      ((f["docker_root"],) if f["docker_root"] else ()) + STUDIO_DATA
                                      if os.path.exists(P(p))}, {})
    f["root_free"] = grab("root_free", lambda: fs_bytes(P("/"))[1], 0)

    def sock():
        names = {int(g[2]): g[0] for g in gr if len(g) > 2 and g[2].isdigit()}
        for q in ("/run/docker.sock", "/var/run/docker.sock"):
            if os.path.exists(P(q)):
                x = os.stat(P(q))
                return [x.st_mode & 0o7777, x.st_uid, names.get(x.st_gid, str(x.st_gid))]
        return None
    f["sock"] = grab("sock", sock, None)

    def containers():
        found = []
        rc, so, _se = rn(["docker", "ps", "-aq", "--no-trunc"]) if f["docker"] else (1, "", "")
        assert rc == 0 or not f["docker"], "docker ps exit %s" % rc
        ids = so.split() if rc == 0 else []
        if ids:
            rc, so, _se = rn(["docker", "inspect"] + ids, timeout=60)
            assert rc == 0, "docker inspect exit %s" % rc
            for c in json.loads(so):
                hc = c.get("HostConfig") or {}
                found.append({"name": (c.get("Name") or "?").lstrip("/"), "privileged": bool(hc.get("Privileged")),
                              "secopt": hc.get("SecurityOpt") or [], "net": hc.get("NetworkMode"),
                              "pid": hc.get("PidMode"),
                              "mounts": [[m.get("Type"), m.get("Source") or ""] for m in c.get("Mounts") or []],
                              "ports": hc.get("PortBindings") or {}})
        return found
    f["containers"] = grab("containers", containers, [])
    f["listen"] = grab("listen", lambda: listeners(read_text(P("/proc/net/tcp"), "") or "") + listeners(
        read_text(P("/proc/net/tcp6"), "") or "", True), [])

    def apt():
        hist = []
        d = P("/var/log/apt")
        for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            q = os.path.join(d, n)
            if n == "history.log":
                hist.append(read_text(q, "") or "")
            elif re.fullmatch(r"history\.log\.[0-9]+\.gz", n):
                with gzip.open(q, "rt", encoding="utf-8", errors="replace") as fh:
                    hist.append(fh.read())
        return [c for t in hist for c in apt_lines(t)], [x for t in hist for x in apt_dated(t)]
    f["apt"], f["apt_dated"] = grab("apt", apt, ([], []))

    def pyuser():
        py = []
        base = P("/usr/local/lib")
        for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for sub in ("dist-packages", "site-packages"):
                q = os.path.join(base, d, sub)
                if d.startswith("python3") and os.path.isdir(q):
                    py += ["/" + os.path.relpath(os.path.join(q, e), root) for e in sorted(os.listdir(q))]
        return py
    f["pyuser"] = grab("pyuser", pyuser, [])
    f["ours"] = grab("ours", lambda: {p: (sha256_file(P(p))[0] if os.path.isfile(P(p)) else None) for p, _h in OURS},
                     {})

    def swap():
        swaps = [x.split()[0] for x in (read_text(P("/proc/swaps"), "") or "").splitlines()[1:] if x.split()]
        return [SWAP_FILE, os.stat(P(SWAP_FILE)).st_size if os.path.exists(P(SWAP_FILE)) else None, SWAP_FILE in swaps]
    f["swap"] = grab("swap", swap, [SWAP_FILE, None, False])
    f["swappiness"] = grab("swappiness", lambda: (read_text(P("/proc/sys/vm/swappiness"), "") or "").strip(), "")
    f["ntp"] = grab("ntp", lambda: os.path.exists(P("/run/systemd/timesync/synchronized")), False)

    def autoreboot():
        conf = [P("/etc/apt/apt.conf")] + (sorted(os.path.join(P("/etc/apt/apt.conf.d"), n) for n in
                                                  os.listdir(P("/etc/apt/apt.conf.d")))
                                           if os.path.isdir(P("/etc/apt/apt.conf.d")) else [])
        return ["/" + os.path.relpath(q, root) for q in conf if REBOOT_RE.search(read_text(q, "") or "")]
    f["autoreboot"] = grab("autoreboot", autoreboot, [])

    def boot():
        btime = [x for x in (read_text(P("/proc/stat"), "") or "").splitlines() if x.startswith("btime ")]
        return utc(int(btime[0].split()[1])) if btime else None
    f["boot"] = grab("boot", boot, None)
    lib = P("/usr/local/libexec/studio")
    f["uninstall"] = grab("uninstall", lambda: sorted(n for n in os.listdir(lib) if "uninstall" in n)
                          if os.path.isdir(lib) else [], [])
    return f


def studio_report(f):
    """G-STUDIO's lines and its exit from the host's facts: 0 where the studio is not installed or every condition
    holds, 4 where any fails - a report, which the run goes on past (map section 7 item 233, revised). Pure."""
    lines = ["STUDIO installed %s: studio-* users %d; units %s; trees %s; Docker %s" % (
        f["installed"], len(f.get("users") or []), f.get("units"), f.get("roots"), f.get("docker"))]
    if f.get("unreadable"):
        lines.append("STUDIO unreadable: %s" % "; ".join("%s %s" % kv for kv in sorted(f["unreadable"].items())))
    if not f["installed"]:
        lines.append("G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker")
        return lines, 0
    rows = studio_judge(f)
    for name, good, detail in rows:
        lines.append("STUDIO %s %s: %s" % ("PASS" if good else "FAIL", name, detail))
    lines.append("STUDIO read, not judged: boot %s; uninstall %s; the studio's units %s" % (
        f.get("boot"), f.get("uninstall"), f.get("units")))
    bad = [r for r in rows if not r[1]]
    lines.append("G-STUDIO PASS: %d of %d conditions hold" % (len(rows), len(rows)) if not bad else
                 "G-STUDIO FAIL: %d of %d conditions hold - reported to the Boss, not a gate of this run (TZ-72 "
                 "section 0.6)" % (len(rows) - len(bad), len(rows)))
    return lines, (0 if not bad else 4)


def mode_studio():
    """G-STUDIO: map section 7 item 233's conditions read on the Kalshi host wherever the studio is installed, before
    anything of KM1's is replaced, and reported; exit 4 where any fails - a report the run goes on past (TZ-72
    section 0.6)."""
    assert not is_capture_host() and os.path.isdir(K2_ETC), "BLOCKED: studio runs on the Kalshi host"
    lines, rc = studio_report(studio_facts())
    for ln in lines:
        out(ln)
    return rc

def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63a's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-71a-km1-v2.md", "CryptoReports/TZ-71a-km1-v2-report.md",
                       "CryptoTZ/TZ-71-km1-v2.md", "CryptoReports/TZ-71-km1-v2-report.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-72-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-72-km1-v3-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-71a-km1-v2.md"], OWN_TZ)[0],
       "NUMBER: TZ-71's and TZ-71a's files and reports are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-72-km1-v3\nd\trefs/pull/67/head\n"
                             "e\trefs/tags/rewardbook-streams-1796531420\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-71a-km1-v2\nd\trefs/heads/tz-72a-km1-v3\n")[1],
       "refs: TZ-71a's branch and a TZ-72a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz71a-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("refs", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/root/km1-bot-svc/km1-bot.py", "r", None)), "KM1's code tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("number", "open", ("/etc/kalshi-bot/x", "w", None)), "a write outside the work tree"),
                   (policy("selftest", "open", ("/var/lib/kalshi-attest/attest.json", "r", None)), "the reader's tree"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("refs", "subprocess.Popen", ("ssh", ["ssh"])) is not None and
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
    ok(limits_hold(dict(STUDIO_LIMITS, MemoryHigh="419430400", MemoryMax="471859200")) and
       not limits_hold(dict(STUDIO_LIMITS, MemoryMax="629145601")) and
       not limits_hold(dict(STUDIO_LIMITS, MemorySwapMax="infinity")) and not limits_hold(dict(STUDIO_LIMITS, CPUWeight=""))
       and breach(0, lambda f: f["slice"].update(MemoryHigh="576716801")) and
       not breach(0, lambda f: f["slice"].update(MemoryHigh="419430400", MemoryMax="471859200")),
       "(1) as TZ-71a's audit accepted it: the slice at 400M and 450M holds; above 550M or 600M, infinity or unread "
       "fails")
    # G-STUDIO's facts, read from hosts of the self-test's own under TMP through a runner of its own (TZ-71a): the
    # rotated apt history TZ-71 ended on, an unreadable one, and a host without the studio
    host = TMP + "/host"
    files = {"etc/passwd": "root:x:0:0:root:/root:/bin/bash\nstudio-app:x:998:998::/srv/studio:/usr/sbin/nologin\n",
             "etc/group": "sudo:x:27:ubuntu\ndocker:x:999:\nstudio-app:x:998:\n",
             "etc/sudoers": "root ALL=(ALL:ALL) ALL\n", "etc/sudoers.d/README": "#\n",
             "etc/systemd/system/studio-deploy.timer": "[Timer]\n", "srv/studio/.keep": "", "usr/bin/docker": "",
             "var/lib/studio/.keep": "", "usr/local/libexec/studio/uninstall": "#!/bin/sh\n",
             "proc/net/tcp": tcp.replace(":0035", ":0050").replace("3500007F", "00000000"),
             "proc/net/tcp6": tcp6.replace(":1F90", ":1538"),
             "var/log/apt/history.log": "Start-Date: 2026-12-06  12:03:59\nCommandline: apt-get install -y "
                                        "docker-ce containerd.io\nEnd-Date: 2026-12-06  12:04:13\n",
             "proc/swaps": "Filename Type Size Used Priority\n/swapfile file 2457596 0 -2\n",
             "proc/sys/vm/swappiness": "10\n", "run/systemd/timesync/synchronized": "",
             "etc/apt/apt.conf.d/50unattended-upgrades": '//Unattended-Upgrade::Automatic-Reboot "false";\n',
             "proc/stat": "cpu 1 2 3\nbtime 1796000000\n"}
    for rel, data in files.items():
        os.makedirs(os.path.dirname(os.path.join(host, rel)), exist_ok=True)
        with open(os.path.join(host, rel), "x", encoding="utf-8") as fh:
            fh.write(data)
    os.makedirs(host + "/usr/local/lib/python3.12/dist-packages")
    with open(host + "/swapfile", "xb") as fh:
        fh.write(b"\0" * 4096)               # its size read, not the host's: a 4,096-byte file, never a sparse one
    with gzip.open(host + "/var/log/apt/history.log.1.gz", "wt", encoding="utf-8") as fh:
        fh.write("Start-Date: 2026-11-20  10:00:00\nCommandline: apt-get -y upgrade\n\n"
                 "Start-Date: 2026-11-30  06:02:58\nCommandline: /usr/bin/unattended-upgrade\n")
    docs = [{"Name": "/caddy", "HostConfig": {"Privileged": False, "SecurityOpt": ["no-new-privileges:true"],
                                              "NetworkMode": "studio", "PidMode": "",
                                              "PortBindings": {"80/tcp": [{"HostIp": "", "HostPort": "80"}],
                                                               "443/tcp": [{"HostIp": "", "HostPort": "443"}]}},
             "Mounts": [{"Type": "bind", "Source": "/etc/studio/Caddyfile"}]},
            {"Name": "/db", "HostConfig": {"Privileged": False, "SecurityOpt": ["no-new-privileges"],
                                           "NetworkMode": "studio", "PidMode": "",
                                           "PortBindings": {"5432/tcp": [{"HostIp": "127.0.0.1", "HostPort": "5432"}]}},
             "Mounts": [{"Type": "volume", "Source": "/srv/studio-data/docker/volumes/db"}]}]
    calls = []

    def runner(argv, timeout=20):
        calls.append(" ".join(argv[:3]))
        if argv[:3] == ["systemctl", "show", STUDIO_SLICE]:
            return 0, "".join("%s=%s\n" % kv for kv in STUDIO_LIMITS) + "LoadState=loaded\n", ""
        if argv[:2] == ["systemctl", "show"]:
            return 0, "Slice=%s\n" % STUDIO_SLICE, ""
        if argv[:2] == ["docker", "info"]:
            return 0, "/srv/studio-data/docker\n", ""
        if argv[:2] == ["docker", "ps"]:
            return 0, "c1\nc2\n", ""
        if argv[:2] == ["docker", "inspect"]:
            return 0, json.dumps(docs), ""
        return 1, "", "unexpected"

    fa = studio_facts(host, runner)
    rows = studio_judge(fa)
    held = {r[0][:24]: r[1] for r in rows}
    ok(fa["installed"] and not fa["unreadable"] and len(fa["users"]) == 1 and fa["units"] == ["studio-deploy.timer"]
       and fa["roots"] == ["/srv/studio", "/var/lib/studio", "/usr/local/libexec/studio"] and fa["docker"] and
       len(calls) == 6, "G-STUDIO's facts read from the host of the test, through its runner, nothing unreadable")
    ok(sorted(fa["apt"]) == ["/usr/bin/unattended-upgrade", "apt-get install -y docker-ce containerd.io"] and
       sorted(fa["apt_dated"]) == [("2026-11-30", "/usr/bin/unattended-upgrade"),
                                   ("2026-12-06", "apt-get install -y docker-ce containerd.io")],
       "apt's history read from history.log and from its rotated history.log.1.gz, since " + APT_SINCE)
    room = fs_bytes(host)[1] >= ROOT_FREE_MIN       # / of the test tree is this host's own: as it stands
    want = [True, True, False, room, True, False, True, True, True, True, True, True, False, False, True]
    ok(len(rows) == 15 and [r[1] for r in rows] == want and
       fa["listen"] == [(22, False), (80, False), (443, False), (5432, True)] and fa["pyuser"] == [] and
       fa["swap"] == [SWAP_FILE, 4096, True] and fa["boot"] == utc(1796000000) and
       fa["uninstall"] == ["uninstall"],
       "G-STUDIO's 15 conditions judged on the host of the test: Docker's root absent from it, no socket, our "
       "files absent and its 4,096-byte swap fail; the rest hold, / as this host's own")
    lines, rc = studio_report(fa)
    ok(rc == 4 and lines[-1].startswith("G-STUDIO FAIL: %d of 15 conditions hold - reported to the Boss, not a "
                                        "gate" % sum(want)) and held,
       "G-STUDIO's report: its exit 4 where a condition fails, a report the run goes on past")
    with open(host + "/var/log/apt/history.log.2.gz", "xb") as fh:
        fh.write(b"not gzip")
    fb = studio_facts(host, runner)
    rb = studio_judge(fb)
    lines, rc = studio_report(fb)
    ok(list(fb["unreadable"]) == ["apt"] and not rb[10][1] and rb[10][2].startswith("unreadable: apt ") and
       rc == 4 and any(x.startswith("STUDIO unreadable: apt ") for x in lines),
       "an unreadable rotated history: apt named unreadable, its condition failed, the read not ended")
    bare = TMP + "/bare"
    os.makedirs(bare + "/etc/systemd/system")
    with open(bare + "/etc/passwd", "x", encoding="utf-8") as fh:
        fh.write("root:x:0:0:root:/root:/bin/bash\n")
    fc = studio_facts(bare, runner)
    lines, rc = studio_report(fc)
    ok(not fc["installed"] and rc == 0 and lines[-1].startswith("G-STUDIO PASS: the studio is not installed"),
       "a host without the studio: not installed, PASS, nothing judged")
    gone = {"installed": True, "unreadable": {"users": "OSError: x"}, "users": [], "units": [], "roots": [],
            "docker": False}
    ok(studio_facts.__defaults__ == ("/", None) and studio_report(gone)[1] == 4,
       "studio reads / through run on the host; facts it could not read never pass")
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
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "selftest": (0, mode_selftest),
         "studio": (0, mode_studio)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-72 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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
