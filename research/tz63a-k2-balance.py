#!/usr/bin/env python3
"""TZ-63a - K2 on its own subaccount's cash: the capture host's instrument of this run. K2's own code does the run's
work on the Kalshi host; this file reads the capture host and the repository, and reads the Kalshi host's sshd from
outside.

On the capture host, from /root/tz63a-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-63a, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files, and TZ-63's tree where its run left it, into the forensic store; an
                      earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz63a-work, under /usr/bin/python3:
    records           K2's records - its state, orders, series, prove and stop records, journal and service log -
                      copied into /root/tz63a-work/records, every UUID cut to its first eight characters; the copies
                      kept only where no copy holds the bot's token, its chat's id, K2's or KM1's Key ID, nor a bot
                      token's, a private key's, an IPv4 address's or a whole UUID's form (G-RECORDS); exit 4 on FAIL
    selftest          as on the capture host

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; methods runs
ssh, which offers no key and answers no prompt, and prints nothing of its text but the methods; records reads the
token, the chat's id and the two Key IDs to count them in its copies, and prints none of them.

Written for CryptoTZ/TZ-63a-k2-balance.md, from TZ-63's instrument less its Kalshi-host modes, with records. The TZ
is the specification.
"""

import datetime
import hashlib
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time

if not __debug__:
    sys.stderr.write("tz63a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz63a-k2-balance.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-30-c"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 78, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-63a-"
OWN_TZ = "CryptoTZ/TZ-63a-k2-balance.md"
BRANCH = "tz-63a-k2-balance"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz63a-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ("/root/tz63-work",)             # TZ-63's tree on the capture host, where its run left it (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot")
K2_VAR = "/var/lib/k2-bot"                 # K2's record on the Kalshi host: records reads it, and no other mode
K2_ETC = "/etc/kalshi-bot"
SECRETS = ("telegram-token", "chat-id", "key-id", "km1/key-id")   # read by records to be counted, never printed
RECORDS = WORK + "/records"
RECORD_NAMES = re.compile(r"state\.json|orders\.jsonl|series\.json|stop\.json|service\.log|prove-[0-9]+\.json|"
                          r"stops/[0-9]+-[A-Za-z0-9-]+\.json|journal/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl")
RECORDS_NEED = ("orders.jsonl", "state.json")
MANIFEST = "k2-records-manifest.txt"
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
FORMS = (("a bot token's form", re.compile(r"[0-9]{8,10}:[A-Za-z0-9_-]{35}")),
         ("a private key's form", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY")),
         ("an IPv4 address", re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")),   # G-PRINT's grep -E -o, the same
         ("a whole UUID", UUID_ANY_RE))
IPV4_NONE = ("0.0.0.0", "127.0.0.1")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- the audit hook: TZ-63a section 2 as a pure function, and the hook that applies it ----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "records": (), "selftest": ()}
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
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; records, its copies
    alone. Pure."""
    if mode == "records":
        return _under(p, RECORDS)
    if mode == "selftest":
        return _under(p, WORK) or "/tz63a-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-63a section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and mode == "records" and _under(p, K2_VAR):
            return None                  # records lists K2's record, and no other mode does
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
            if mode == "records" and not _writing(wmode, flags) and (
                    _under(p, K2_VAR) or p in [os.path.join(K2_ETC, x) for x in SECRETS]):
                return None              # records reads K2's record and the four values it counts, never a key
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


def record_files(var):
    """K2's record files under its tree by their paths from it, sorted - the names RECORD_NAMES admits - and every
    other entry, left."""
    keep, left = [], []
    for dirpath, dirnames, filenames in os.walk(var):
        dirnames.sort()
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, var)
            if not os.path.islink(path) and os.path.isfile(path) and RECORD_NAMES.fullmatch(rel):
                keep.append(rel)
            else:
                left.append(rel)
    return sorted(keep), sorted(left)


def asset_name(rel):
    """A record's name as its copy and its Release asset carry it, flat. Pure."""
    return "k2--" + rel.replace("/", "--")


def secret_counts(texts, secrets):
    """The occurrences, in the texts that would leave the host, of each secret's value - the chat's id as a whole
    number - and of each form a secret takes: a dict of counts alone; no value is returned. Pure."""
    counts = {}
    for label, value in sorted(secrets.items()):
        assert value, "a secret is empty"
        if label == "chat-id":
            pat = re.compile(r"(?<![0-9])%s(?![0-9])" % re.escape(value))
            counts[label] = sum(len(pat.findall(t)) for t in texts)
        else:
            counts[label] = sum(t.count(value) for t in texts)
    for label, pat in FORMS:
        found = [m for t in texts for m in pat.findall(t)]
        counts[label] = len([m for m in found if m not in IPV4_NONE])
    return counts


def records_notes(t, rows, counts):
    """The Release's notes: the instant, the files and the counts - names and numbers alone. Pure."""
    lines = ["K2's records on the Kalshi host, read at %s by TZ-63a after its restart on its own subaccount's cash: "
             "its state, orders, series, prove and stop records, journal and service log, %d files. Read while the "
             "unit runs: a file's last line may be partial." % (utc(t), len(rows)), "",
             "Every UUID is cut to its first eight characters. No file holds the bot's token, its chat's id, K2's or "
             "KM1's Key ID, nor a bot token's, a private key's, an IPv4 address's or a whole UUID's form: TZ-63a's "
             "G-RECORDS counted each, %d in all." % sum(counts.values()), "",
             "Each file's SHA-256 is in %s. Specification: CryptoTZ/TZ-63a-k2-balance.md; the unit: "
             "engine/k2-bot.py." % MANIFEST, ""]
    lines += ["- `%s`, from `%s`: %d lines, %d bytes" % (r[0], r[1], r[4], r[5]) for r in rows]
    return "\n".join(lines) + "\n"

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
    create and its SHA-256 checked - and TZ-63's the same way, where left; an earlier session's directory checked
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

# ---- the Kalshi host's mode -----------------------------------------------------------------------------------------


def records_flow(var, etc, dest, clock=time.time):
    """K2's records copied into `dest`, every UUID cut; kept, with their manifest and the Release's notes, only where
    the four secrets read and none of them, and none of the forms, is in any copy; otherwise `dest` removed. Returns
    (ok, rows, counts, left, unread)."""
    keep, left = record_files(var)
    secrets, unread = {}, []
    for rel in SECRETS:
        v = (read_text(os.path.join(etc, rel), "") or "").strip()
        if v:
            secrets[rel] = v
        else:
            unread.append(rel)
    os.mkdir(dest)
    texts, rows = [], []
    for rel in keep:
        with open(os.path.join(var, rel), "rb") as fh:
            raw = fh.read()
        text = masked(raw.decode("utf-8", "replace"))
        data = text.encode("utf-8")
        name = asset_name(rel)
        with open(os.path.join(dest, name), "xb") as fh:
            fh.write(data)
        texts.append(text)
        rows.append((name, rel, raw.count(b"\n"), len(raw), data.count(b"\n"), len(data), sha256_bytes(data)))
    counts = secret_counts(texts, secrets)
    ok = not unread and set(RECORDS_NEED) <= set(keep) and all(v == 0 for v in counts.values())
    if ok:
        with open(os.path.join(dest, MANIFEST), "x", encoding="utf-8") as fh:
            fh.write("".join("%s  %s\n" % (r[6], r[0]) for r in rows))
        with open(os.path.join(dest, "notes.md"), "x", encoding="utf-8") as fh:
            fh.write(records_notes(clock(), rows, counts))
    else:
        shutil.rmtree(dest)
    return ok, rows, counts, left, unread


def mode_records():
    """G-RECORDS: K2's records copied for their Release, on the Kalshi host alone."""
    assert not is_capture_host() and os.path.isdir(K2_ETC) and os.path.isdir(K2_VAR), \
        "BLOCKED: records runs on the Kalshi host"
    ok, rows, counts, left, unread = records_flow(K2_VAR, K2_ETC, RECORDS)
    for name, rel, l0, b0, l1, b1, h in rows:
        out("RECORD %s from %s: %d lines %d bytes; the copy %d lines %d bytes sha256 %s" % (name, rel, l0, b0, l1, b1,
                                                                                           h))
    for rel in left:
        out("LEFT %s: not a record of K2's" % rel)
    for rel in unread:
        out("UNREAD %s/%s: no value to count" % (K2_ETC, rel))
    for label in sorted(counts):
        out("COUNT %s in the copies: %d" % (label, counts[label]))
    out("G-RECORDS %s: %d files%s" % ("PASS" if ok else "FAIL", len(rows), ", every count 0, %s kept" % RECORDS
                                      if ok else "; the copies removed"))
    return 0 if ok else 4

# ---- the self-test: literals and temporary trees -------------------------------------------------------------------


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-63-km1-account.md", "CryptoReports/TZ-63-km1-account-report.md"],
                      OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-63a-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-63a-k2-balance-report.md"], OWN_TZ)[0],
       "NUMBER: TZ-63's files are another number's")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-63a-k2-balance\nd\trefs/pull/60/head\n"
                             "e\trefs/tags/rewardbook-streams-2026-11-30T00\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-63-km1-account\n")[1], "refs: TZ-63's branch is not this TZ's")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and all(reclaimable(t) for t in EARLIER) and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree and TZ-63's")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("methods", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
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
    # records: K2's record copied, every UUID cut, and kept only where no secret and no form is in a copy
    oid = "a6d6010d-6d5f-40a1-a7e7-5501386bb621"
    token, chat, kid, kid1 = "123456789:" + "A" * 35, "777001", "9238c066-1111-4111-8111-111111111111", \
        "cad5ba43-2222-4222-8222-222222222222"
    var, etc = TMP + "/var", TMP + "/etc"
    for rel, data in (("state.json", '{"b0": "51", "tg_offset": 17770012}\n'),
                      ("orders.jsonl", '{"coid": "k2-0011223344556677", "oid": "%s", "price": "0.9100"}\n' % oid),
                      ("journal/2026-11-30.jsonl", '{"e": "scan", "pages": 3}\n'),
                      ("stops/1-UNRECONCILED.json", '{"reason": "UNRECONCILED"}\n'), ("prove-1.json", "{}\n"),
                      ("notes.txt", "x\n"), ("series.json.tmp", "{}\n")):
        os.makedirs(os.path.dirname(os.path.join(var, rel)), exist_ok=True)
        with open(os.path.join(var, rel), "x", encoding="utf-8") as fh:
            fh.write(data)
    os.makedirs(etc + "/km1")
    for rel, v in (("telegram-token", token), ("chat-id", chat), ("key-id", kid), ("km1/key-id", kid1)):
        with open(os.path.join(etc, rel), "x", encoding="utf-8") as fh:
            fh.write(v + "\n")
    keep, left = record_files(var)
    ok(keep == ["journal/2026-11-30.jsonl", "orders.jsonl", "prove-1.json", "state.json",
                "stops/1-UNRECONCILED.json"] and left == ["notes.txt", "series.json.tmp"],
       "records: K2's record files by name, every other file left")
    good, rows, counts, _l, unread = records_flow(var, etc, TMP + "/rec1", clock=lambda: 1795996800)
    copy = read_text(TMP + "/rec1/k2--orders.jsonl", "")
    man = read_text(TMP + "/rec1/" + MANIFEST, "")
    ok(good and not unread and sorted(os.listdir(TMP + "/rec1")) == sorted(
        [asset_name(r) for r in keep] + [MANIFEST, "notes.md"]) and "a6d6010d..." in copy and oid not in copy and
       all(v == 0 for v in counts.values()) and man.count("\n") == 5 and
       all(sha256_file(TMP + "/rec1/" + r[0])[0] in man for r in rows),
       "records: PASS, each UUID cut, the counts 0, the manifest by SHA-256: %s" % counts)
    ok(counts.get("chat-id") == 0 and "17770012" in read_text(TMP + "/rec1/k2--state.json", ""),
       "records: the chat's id counted as a whole number alone")
    with open(var + "/journal/2026-11-30.jsonl", "a", encoding="utf-8") as fh:
        fh.write('{"e": "tg", "error": "%s"}\n' % token)
    bad = records_flow(var, etc, TMP + "/rec2")
    ok(not bad[0] and bad[2]["telegram-token"] == 1 and bad[2]["a bot token's form"] == 1 and
       not os.path.exists(TMP + "/rec2"), "records: the token in a copy - FAIL, the copies removed")
    os.remove(var + "/journal/2026-11-30.jsonl")
    with open(var + "/journal/2026-11-30.jsonl", "x", encoding="utf-8") as fh:
        fh.write('{"e": "command", "chat": %s}\n' % chat)
    bad = records_flow(var, etc, TMP + "/rec3")
    ok(not bad[0] and bad[2]["chat-id"] == 1 and not os.path.exists(TMP + "/rec3"), "records: the chat's id - FAIL")
    os.remove(var + "/journal/2026-11-30.jsonl")
    os.remove(etc + "/km1/key-id")
    bad = records_flow(var, etc, TMP + "/rec4")
    ok(not bad[0] and bad[4] == ["km1/key-id"] and not os.path.exists(TMP + "/rec4"),
       "records: a secret unread - FAIL")
    with open(etc + "/km1/key-id", "x", encoding="utf-8") as fh:
        fh.write(kid1 + "\n")
    os.remove(var + "/orders.jsonl")
    ok(not records_flow(var, etc, TMP + "/rec5")[0] and not os.path.exists(TMP + "/rec5"),
       "records: no orders - FAIL")
    ok(secret_counts(["at 0.0.0.0 and 127.0.0.1, 10.1.2.3; -----BEGIN PRIVATE KEY; version 3.12.3"], {}) == {
        "a bot token's form": 0, "a private key's form": 1, "an IPv4 address": 1, "a whole UUID": 0},
       "records: the forms; 0.0.0.0 and 127.0.0.1 are no address")
    ok(policy("records", "open", (K2_VAR + "/orders.jsonl", "rb", None)) is None and
       all(policy("records", "open", (os.path.join(K2_ETC, x), "r", None)) is None for x in SECRETS) and
       policy("records", "os.scandir", (K2_VAR,)) is None and
       policy("records", "open", (RECORDS + "/k2--state.json", "xb", None)) is None,
       "the hook allows records K2's record, the four values and its copies")
    ok(all(policy("records", *a) is not None for a in (
        ("open", (K2_ETC + "/ed25519.key", "rb", None)), ("open", (K2_ETC + "/km1/ed25519.key", "rb", None)),
        ("open", (K2_VAR + "/state.json", "w", None)), ("open", (WORK + "/logs/x", "a", None)),
        ("subprocess.Popen", ("ssh", ["ssh"])), ("socket.__new__", (None, socket.AF_INET)))) and
       policy("fingerprint", "open", (K2_VAR + "/orders.jsonl", "rb", None)) is not None and
       policy("number", "open", (K2_ETC + "/telegram-token", "r", None)) is not None and
       policy("refs", "os.scandir", (K2_VAR,)) is not None,
       "the hook refuses records a key, a write beside its copies, a process and a socket; every other mode K2's")
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "records": (0, mode_records), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-63a %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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
