#!/usr/bin/env python3
"""TZ-84 - the live units' records, published once a day: what GF1, TE1, WX2 and KM1 wrote on the Kalshi host and
what WX1's recorder wrote here, each day's in the month's Release, live-records-YYYY-MM, so that the Architect audits
the robots from public bytes. A timer starts it on the capture host. On the Kalshi host nothing is installed, written or
asked of a venue: this file goes there through ssh's standard input, reads, and answers with one tar stream.

    run              the service's one mode: each source whose last whole UTC day is not published yet - its records
                     fetched, proved, uploaded and downloaded again with no credential, then a line in the ledger
    export S A U O   on the Kalshi host, from standard input: source S's records of the days after A to U, its orders
                     from O on; every token, chat id, key id, address and private key's form masked, every UUID and
                     hash cut
    host             the same way: the host's room and memory and its units' states, and no record
    probe            each request of a run once, before the timer exists: the ssh stream, the repository's credential,
                     an anonymous download
    installed        the service's files and its two units, byte for byte the branch's
    first SINCE      G-FIRST: the run the timer fired after SINCE, from its own ledger, its assets downloaded once more;
                     exit 3 NOT YET
    selftest         every rule of this file, on trees and a GitHub of its own; selftest-live, the exporter's own, from
                     standard input on the Kalshi host; selftest-k0, TZ-56a's checks
    fingerprint, number, scratch OWN, reclaim TREE...   TZ-56a's modes, under this TZ's names

Written for CryptoTZ/TZ-84-live-records.md, TE1 added for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
Standard library alone.
"""

import collections
import datetime
import fcntl
import gzip
import hashlib
import io
import json
import os
import re
import resource
import shlex
import subprocess
import sys
import tarfile
import tempfile
import time
import types
import zlib

if not __debug__:
    sys.stderr.write("tz84: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(globals().get("__file__") or "/nowhere/x"))     # none on the Kalshi host
PYFILE = "tz84-live-records.py"
TZ27 = ("tz27-pairbook-archive.py", "2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673")
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")

# ---- the terms: TZ-84 section 1 ---------------------------------------------------------------------------------------

LIVE = {"gf1": {"var": "/var/lib/gf1-bot", "etc": "/etc/kalshi-bot", "after": "2026-12-20", "orders": "0",
                "secrets": ("telegram-token", "chat-id", "key-id")},
        "te1": {"var": "/var/lib/te1-bot", "etc": "/etc/kalshi-bot/km1", "after": "2026-12-23", "orders": "0",
                "secrets": ("telegram-token", "chat-id", "key-id")},      # KM1's key, bot and chat (TZ-89)
        "wx2": {"var": "/var/lib/wx2-bot", "etc": "/etc/wx2-bot", "after": "2026-12-21", "orders": "0",
                "secrets": ("telegram-token", "chat-id")},
        "km1": {"var": "/var/lib/km1-bot", "etc": "/etc/kalshi-bot/km1", "after": "2026-12-19", "orders": "L500866",
                "secrets": ("telegram-token", "chat-id", "key-id")}}      # its orders to there are TZ-77's Release's
WX1_VAR, WX1_AFTER = "/var/lib/wx1-paper", "2026-12-20"
ORDER = ("gf1", "te1", "wx2", "km1", "wx1")
UNITS = ("gf1-bot.service", "te1-bot.service", "wx2-bot.service", "km1-bot.service", "k2-bot.service",
         "kalshi-attest.timer")
SHOWN = ("ActiveState", "SubState", "MainPID", "NRestarts", "ExecMainStartTimestamp", "MemoryCurrent", "MemoryPeak")
SMALL = re.compile(r"state\.json|stop\.json|service\.log|prove-[0-9]+\.json|stops/[0-9]+-[A-Za-z0-9-]+\.json")
SMALL_MAX = 2000000                        # bytes: a small file above it is named and left
PART = 4000000                             # bytes of a file read, masked and sent at once: the exporter's memory
SETTLE_S = 1800                            # a UTC day is whole this long after its end
SVC, VAR = "/root/live-records-svc", "/var/lib/live-records"
SERVICE, TIMER = "live-records.service", "live-records.timer"
SYSTEMD = "/etc/systemd/system"
MEM_FLOOR, DISK_FLOOR = 121940000, 4361691000
SSH = ("ssh", "-T", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o", "ServerAliveInterval=30", "-o",
       "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no", "-o", "LogLevel=ERROR", "kalshi-host")
PULL_S = 1800
GH_NAMES = ("api.github.com", "uploads.github.com", "github.com", "release-assets.githubusercontent.com",
            "objects.githubusercontent.com")
KNOWN = ("tz-83a-eq0-inputs", "tz83-rehearsal-answers.jsonl.gz", 853,        # a public file, for the probe
         "b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca")

FORMS = (("a bot token", re.compile(rb"[0-9]{8,10}:[A-Za-z0-9_-]{35}")),
         ("a private key", re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY")),
         ("an IPv4 address", re.compile(rb"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")))
CUTS = (("a UUID", re.compile(rb"([0-9a-fA-F]{8})-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")),
        ("an address or a hash", re.compile(rb"(0x[0-9a-fA-F]{8})[0-9a-fA-F]{32,}")),
        ("a bare hash", re.compile(rb"(?<![0-9a-zA-Z])(?=[0-9]*[a-fA-F])([0-9a-fA-F]{8})[0-9a-fA-F]{32,}")))
MODE = [None]


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def span(after, until):
    """Every date after `after` to `until`, both ends ISO dates."""
    a, u = datetime.date.fromisoformat(after), datetime.date.fromisoformat(until)
    return [(a + datetime.timedelta(i)).isoformat() for i in range(1, (u - a).days + 1)]


def last_day(now):
    """The last UTC date that ended SETTLE_S ago or more."""
    return (datetime.datetime.fromtimestamp(now - SETTLE_S, datetime.timezone.utc).date()
            - datetime.timedelta(1)).isoformat()


def clean(text):
    """A message of another program's, no address and no secret's form in it."""
    data = text.encode("utf-8", "replace")
    for label, pat in FORMS:
        data = pat.sub(b"<" + label.encode() + b">", data)
    for _label, pat in CUTS:
        data = pat.sub(rb"\1...", data)
    return " ".join(data.decode("utf-8", "replace").split())[-400:]

# ---- on the Kalshi host: read, mask, send -----------------------------------------------------------------------------


class Mask:
    """Bytes with this source's own secrets and every secret's form masked, and every UUID and hash cut, counted."""

    def __init__(self, secrets):
        assert all(len(v) >= 6 for _n, v in secrets), "a secret of the unit's is empty"
        self.exact = [(n, re.compile((rb"(?<![0-9])%s(?![0-9])" if v.isdigit() else rb"%s") % re.escape(v)))
                      for n, v in secrets]
        self.counts = collections.Counter()

    def __call__(self, data):
        for label, pat in self.exact:
            data, n = pat.subn(b"<" + label.encode() + b">", data)
            self.counts[label] += n
        for label, pat in CUTS:
            data, n = pat.subn(rb"\1...", data)
            self.counts[label + " cut"] += n
        for label, pat in FORMS:
            data, n = pat.subn(b"<" + label.encode() + b">", data)
            self.counts[label] += n
        return data


class Parts:
    """A gzipped tar stream: each file in parts of whole lines, and MANIFEST.json, the last member, names every file."""

    def __init__(self, raw):
        self.gz = gzip.GzipFile(filename="", fileobj=raw, mode="wb", compresslevel=6, mtime=0)
        self.tar, self.files = tarfile.open(fileobj=self.gz, mode="w|"), []

    def member(self, name, data):
        ti = tarfile.TarInfo(name)
        ti.size, ti.mode, ti.mtime = len(data), 0o644, 0
        self.tar.addfile(ti, io.BytesIO(data))

    def file(self, name, blocks):
        h, lines, size, n = hashlib.sha256(), 0, 0, 0
        for b in blocks:
            self.member("%s.%03d" % (name, n), b)
            h.update(b)
            lines, size, n = lines + b.count(b"\n"), size + len(b), n + 1
        self.files.append({"name": name, "parts": n, "lines": lines, "bytes": size, "sha256": h.hexdigest()})

    def close(self, doc):
        self.member("MANIFEST.json", json.dumps(dict(doc, files=self.files), sort_keys=True).encode("utf-8"))
        self.tar.close()
        self.gz.close()


def blocks(path, start, stop, mask):
    """[start, stop) of a file in parts of whole lines, masked: a mask never sees half a token."""
    with open(path, "rb") as fh:
        fh.seek(start)
        left, rest = stop - start, b""
        while left > 0:
            b = fh.read(min(PART, left))
            if not b:
                break
            left, b, rest = left - len(b), rest + b, b""
            if left > 0:
                i = b.rfind(b"\n") + 1
                b, rest = b[:i], b[i:]
            if b:
                yield mask(b)
        if rest:
            yield mask(rest)


def whole_end(path):
    """The byte after the file's last whole line."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        back = min(size, 1 << 20)
        fh.seek(size - back)
        i = fh.read(back).rfind(b"\n")
    return size - back + i + 1 if i >= 0 else 0


def offset_of(path, spec):
    """(where the unsent orders begin, whether the file is not the one sent before): `L<n>` skips n lines, a number is
    a byte. A file shorter than that, or whose byte before it ends no line, began again: it is sent whole."""
    if spec.startswith("L"):
        want, at = int(spec[1:]), 0
        with open(path, "rb") as fh:
            while want:
                b = fh.read(1 << 22)
                if not b:
                    return 0, True
                k = b.count(b"\n")
                if k < want:
                    want, at = want - k, at + len(b)
                    continue
                i = -1
                for _ in range(want):
                    i = b.index(b"\n", i + 1)
                return at + i + 1, False
        return 0, False
    at = int(spec)
    if at == 0:
        return 0, False
    with open(path, "rb") as fh:                    # past the file's end it reads nothing
        fh.seek(at - 1)
        return (at, False) if fh.read(1) == b"\n" else (0, True)


def show_unit(unit):
    cp = subprocess.run(["systemctl", "show", unit] + ["-p" + p for p in SHOWN], capture_output=True, text=True,
                        timeout=30, env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C", "TZ": "UTC"})
    doc = dict(ln.split("=", 1) for ln in cp.stdout.splitlines() if "=" in ln)
    assert cp.returncode == 0 and doc, "systemctl show %s: exit %d" % (unit, cp.returncode)
    return doc


def host_facts(show=show_unit):
    """The room of /, the memory and the units' states; a fact the host does not yield is named unreadable."""
    def mem():
        with open("/proc/meminfo", encoding="ascii") as fh:
            return [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]

    def up():
        with open("/proc/uptime", encoding="ascii") as fh:
            return float(fh.read().split()[0])

    def room():
        v = os.statvfs("/")
        return v.f_bavail * v.f_frsize
    doc = {}
    for name, fn in [("free", room), ("mem", mem), ("up", up)] + [(u, lambda u=u: show(u)) for u in UNITS]:
        try:
            doc[name] = fn()
        except Exception as exc:                   # one fact, and never the stream
            doc[name] = "unreadable: %s" % type(exc).__name__
    return doc


def export(source, after, until, orders, raw, root="", show=show_unit, clock=time.time):
    """One source's records as one stream: the days' journals whole, the orders' lines not sent before, the small files
    as they stand. What else lies in the unit's directory is named and left."""
    s, now = LIVE[source], clock()
    days, var = span(after, until), root + s["var"]
    assert days and until <= last_day(now), "%s to %s is no span of whole days at %s" % (after, until, utc(now))
    secrets = []
    for name in s["secrets"]:
        with open("%s%s/%s" % (root, s["etc"], name), "rb") as fh:
            secrets.append((name, fh.read().strip()))
    mask, st, missing, left = Mask(secrets), Parts(raw), [], []
    for d in days:
        path = "%s/journal/%s.jsonl" % (var, d)
        if os.path.exists(path):
            st.file("%s/journal/%s.jsonl" % (source, d), blocks(path, 0, os.path.getsize(path), mask))
        else:
            missing.append(d)
    path, sent = var + "/orders.jsonl", None
    if os.path.exists(path):
        (a, again), b = offset_of(path, orders), whole_end(path)
        st.file(source + "/orders.jsonl", blocks(path, a, max(a, b), mask))
        sent = {"from": a, "to": max(a, b), "again": again}
    for d, sub, names in os.walk(var):
        sub.sort()
        for n in sorted(names):
            path, rel = os.path.join(d, n), os.path.relpath(os.path.join(d, n), var)
            if rel == "orders.jsonl" or rel.startswith("journal/"):
                continue
            try:
                size = os.path.getsize(path)
            except FileNotFoundError:                # a unit's own temporary file, renamed since it was listed
                continue
            if SMALL.fullmatch(rel) and size <= SMALL_MAX and not os.path.islink(path):
                with open(path, "rb") as fh:         # whole as it stands: the unit replaces it, and never writes into it
                    st.file("%s/%s" % (source, rel), [mask(x) for x in (fh.read(),) if x])
            elif "/" in rel:                         # a directory of the unit's own: its count, not its names
                if [rel.split("/")[0]] not in [x[:1] for x in left]:
                    left.append([rel.split("/")[0], "a directory"])
            else:
                left.append([rel, size])
    st.close({"v": 1, "source": source, "after": after, "until": until, "at": int(now), "orders": sent,
              "missing": missing, "left": left, "masked": dict(sorted(mask.counts.items())),
              "host": host_facts(show)})


def export_policy(event, args, root=""):
    """None where TZ-84 section 2 lets the exporter do it on the Kalshi host; otherwise the reason. Pure."""
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        return None if os.path.basename(str(exe)) == "systemctl" else "a process %s" % exe
    if event.startswith("socket.") or event in ("os.system", "os.exec", "os.posix_spawn", "os.fork"):
        return "%s on the Kalshi host" % event
    if event in ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown", "os.link",
                 "os.symlink", "os.utime"):
        return "a change of the Kalshi host"
    if event == "open" and args and isinstance(args[0], (str, bytes)):
        p = os.path.abspath(os.fsdecode(args[0]))
        wm, fl = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else 0)
        writes = bool(set(wm) & set("wax+")) if isinstance(wm, str) else bool(
            (fl or 0) & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC))
        if writes and p != os.devnull:
            return "a write on the Kalshi host"
        allowed = {"%s%s/%s" % (root, s["etc"], n) for s in LIVE.values() for n in s["secrets"]}
        if any(p.startswith(root + d + "/") for d in ("/etc/kalshi-bot", "/etc/wx2-bot")) and p not in allowed:
            return "a key's file"
        if p.startswith(root + LIVE["wx2"]["var"] + "/account"):
            return "the account's record"
    return None


def on_the_kalshi_host(root=""):
    def hook(event, args):
        why = export_policy(event, args, root)
        if why is not None:
            raise RuntimeError("refused: " + why)
    sys.addaudithook(hook)

# ---- on the capture host: fetch, prove, publish -----------------------------------------------------------------------


def load(name, sha, as_name):
    """A committed file executed as a module from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(as_name)
    mod.__file__ = path
    sys.modules[as_name] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


def github(work):
    """TZ-27's client of the Releases, proved on this host by both archives, writing under `work` alone."""
    t = load(*TZ27, "tz27")
    t.WORK[0], t.MODE[0], t.UA = work, "records", "btc-5m-twap-tz84"
    sys.addaudithook(capture_hook)
    return t


def capture_policy(event, args, mode=None):
    """None where section 2 allows it on the capture host, beside TZ-27's own hook; otherwise the reason. Pure."""
    if event == "subprocess.Popen":
        exe = os.path.basename(str(args[0] if args and args[0] else args[1][0]))
        return None if exe in ("ssh", "git", "gh") or (exe, mode) == ("python3", "selftest-in") else "a process %s" % exe
    if event == "socket.getaddrinfo":
        return None if args[0] in GH_NAMES else "a request to %s" % (args[0],)
    return None


def capture_hook(event, args):
    why = capture_policy(event, args, MODE[0])
    if why is not None:
        raise RuntimeError("refused: " + why)


def named(source):
    """The name of a member of a source's stream. Its last part is the part's number."""
    return re.compile(r"%s/(journal/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl|orders\.jsonl|%s)\.[0-9]{3}" % (
        source, SMALL.pattern))


def check(path, source, after, until):
    """The stream whole - the manifest its last member, every file's parts together at its lines, bytes and SHA-256 -
    and no secret's form, address, whole UUID or hash in any of it. The manifest."""
    got, man, name_re = {}, None, named(source)
    with tarfile.open(path, "r|gz") as tar:
        for ti in tar:
            assert man is None, "a member after the manifest: %s" % ti.name
            data = tar.extractfile(ti).read() if ti.isreg() else None
            assert data is not None and (ti.name == "MANIFEST.json" or name_re.fullmatch(ti.name)), \
                "a member that is no record: %s" % ti.name
            for label, pat in FORMS + CUTS:
                assert pat.search(data) is None or (ti.name == "MANIFEST.json" and label == "a bare hash"), \
                    "%s holds %s" % (ti.name, label)
            if ti.name == "MANIFEST.json":
                man = json.loads(data)
                continue
            name, part = ti.name.rsplit(".", 1)
            f = got.setdefault(name, [hashlib.sha256(), 0, 0, 0])
            assert int(part) == f[1], "%s: a part is out of its place" % ti.name
            f[0].update(data)
            f[1], f[2], f[3] = f[1] + 1, f[2] + data.count(b"\n"), f[3] + len(data)
    assert man is not None, "the stream ended before its manifest"
    want = {f["name"]: (f["sha256"], f["parts"], f["lines"], f["bytes"]) for f in man["files"] if f["parts"]}
    assert want == {n: (f[0].hexdigest(), f[1], f[2], f[3]) for n, f in got.items()}, "a file is not as it was sent"
    assert (man["source"], man["after"], man["until"]) == (source, after, until), "another span's records"
    return man


def pack_wx1(after, until, path, root=""):
    """WX1's own files of those days, as its recorder packed them, in one tar with a manifest: the record holds no key,
    and a file in which a token's or a private key's form stands stops it."""
    days, var, files, seen = {d.replace("-", "") for d in span(after, until)}, root + WX1_VAR, [], set()
    rels = [("rec", n) for n in sorted(os.listdir(var + "/rec")) if re.fullmatch(
        r"[0-9]{8}-[0-9]{2}\.jsonl(\.gz)?", n) and n[:8] in days]
    rels += [("raw", n) for n in sorted(os.listdir(var + "/raw")) if re.fullmatch(r"[0-9]{8}\.jsonl\.gz", n)
             and n[:8] in days]
    with open(path, "xb") as dst, tarfile.open(fileobj=dst, mode="w|") as tar:
        for d, n in rels + [("", "state.json")]:
            src, h, lines = os.path.join(var, d, n), hashlib.sha256(), 0
            if not os.path.exists(src):
                continue
            with (gzip.open(src, "rb") if n.endswith(".gz") else open(src, "rb")) as fh:
                for ln in fh:
                    lines += 1
                    for label, pat in FORMS[:2]:
                        assert pat.search(ln) is None, "WX1's %s holds %s" % (n, label)
            ti = tarfile.TarInfo(os.path.join("wx1", d, n))
            with open(src, "rb") as fh:
                ti.size, ti.mode, ti.mtime = os.fstat(fh.fileno()).st_size, 0o644, 0
                tar.addfile(ti, fh)
                fh.seek(0)
                for b in iter(lambda: fh.read(1 << 20), b""):
                    h.update(b)
            files.append({"name": ti.name, "lines": lines, "bytes": ti.size, "sha256": h.hexdigest()})
            if d == "rec":
                seen.add(n[:11])
        man = {"v": 1, "source": "wx1", "after": after, "until": until, "at": int(time.time()), "files": files,
               "missing": sorted("%s-%02d" % (d, k) for d in days for k in range(24) if "%s-%02d" % (d, k) not in seen)}
        data = json.dumps(man, sort_keys=True).encode("utf-8")
        ti = tarfile.TarInfo("MANIFEST.json")
        ti.size, ti.mode, ti.mtime = len(data), 0o644, 0
        tar.addfile(ti, io.BytesIO(data))
    return man


class Env:
    """The capture host as a run finds it; the self-test puts its own in its place."""

    def __init__(self, work=VAR, root=""):
        self.work, self.root, self.gap_s = work, root, 20
        self.t = github(work)
        self.trigger, self.invocation = os.environ.get("TRIGGER_UNIT"), os.environ.get("INVOCATION_ID")
        self._gh, self.rels = None, {}

    def now(self):
        return time.time()

    def pull(self, words, path):
        """This file run on the Kalshi host with `words`, its answer in `path`: (exit, the end of its messages)."""
        cmd = "exec nice -n 19 /usr/bin/python3 -I -B - " + " ".join(shlex.quote(w) for w in words)
        with open(os.path.join(HERE, PYFILE), "rb") as src, open(path, "xb") as dst:
            cp = subprocess.run(SSH + (cmd,), stdin=src, stdout=dst, stderr=subprocess.PIPE, timeout=PULL_S)
        return cp.returncode, clean(cp.stderr.decode("utf-8", "replace"))

    def gh(self):
        if self._gh is None:
            self._gh = self.t.GitHub(self.t.credential()[0])
        return self._gh

    def download(self, tag, name):
        """An anonymous download: (status, bytes, SHA-256)."""
        gh = self.t.GitHub()
        return self.t.download_checked(gh, gh.download_url(tag, name))

    def room(self):
        return self.t.free_bytes(), self.t.mem_available()

    # the ledger: one JSON line a fact, appended and synced

    def ledger(self):
        path = self.work + "/ledger.jsonl"
        if not os.path.exists(path):
            return []
        with open(path, encoding="utf-8") as fh:
            return [json.loads(ln) for ln in fh]

    def note(self, **doc):
        doc = dict(doc, t=round(self.now(), 1))
        fd = os.open(self.work + "/ledger.jsonl", os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(doc, sort_keys=True) + "\n")
            fh.flush()
            os.fsync(fh.fileno())


NOTES = """What the live units wrote, a day at a time, made by `live-records.timer` on the capture host \
(CryptoTZ/TZ-84-live-records.md, research/tz84-live-records.py): GF1's, TE1's and KM1's journals, orders and states, WX2's, \
and WX1's record of the stations' reports, the odds, the books and the forecasts. `<source>--<date>.tar.gz` (WX1's \
`.tar`) holds everything since the asset before it, up to the end of that UTC date, its last member MANIFEST.json; \
`ledger--<date>.jsonl` names every asset by its SHA-256. Tokens, chat and key ids, addresses and private keys' forms are \
masked, UUIDs and hashes cut."""


def publish(env, name, path, rows):
    """One asset into its month's Release, proved by an anonymous download at its own bytes and SHA-256. An asset of the
    name that no line of the ledger holds is an upload that broke: it is put again. (tag, bytes, SHA-256)."""
    (sha, size), tag = env.t.sha256_file(path), "live-records-" + name.split("--")[1][:7]
    gh = env.gh()
    rel = env.rels.get(tag) or gh.release_by_tag(tag)
    if rel is None:
        rel = gh.create_release(tag, "The live units' records, %s" % tag[-7:], NOTES)
    env.rels[tag] = rel                             # kept: a Release just made may not be served at once
    found = {a["name"]: a for a in gh.assets(int(rel["id"]))}.get(name)
    if found is not None and (found.get("digest"), found.get("state")) != ("sha256:" + sha, "uploaded"):
        assert name.startswith("ledger--") or not any(r.get("asset") == name for r in rows), \
            "%s stands in the Release under another SHA-256 and in the ledger" % name
        gh.delete_asset(int(found["id"]))
        found = None
    if found is None:
        status, _doc, _hdr, h, n = gh.upload(int(rel["id"]), name, path, size)
        assert status == 201 and (h, n) == (sha, size), "the upload of %s: status %s, %d of %d bytes" % (
            name, status, n, size)
    got = None
    for k in range(9):
        got = env.download(tag, name)
        if got == (200, size, sha):
            return tag, size, sha
        time.sleep(env.gap_s)
    raise AssertionError("%s does not download as it was sent: %s" % (name, got))


def fetch(env, source, after, until, offset, path):
    """A source's records of those days in `path`, proved. Its manifest."""
    if source == "wx1":
        return pack_wx1(after, until, path, env.root)
    code, said = env.pull(("export", source, after, until, offset), path)
    assert code == 0, "the stream ended with exit %d: %s" % (code, said)
    return check(path, source, after, until)


def state_of(rows, source):
    """(the last date published, where the orders go on) of a source, from the ledger; its start where it has none."""
    for r in reversed(rows):
        if r["k"] == "asset" and r["source"] == source:
            return r["until"], str((r.get("orders") or {}).get("to", 0))
    return (WX1_AFTER, "0") if source == "wx1" else (LIVE[source]["after"], LIVE[source]["orders"])


FAULTS = (AssertionError, OSError, EOFError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError,
          tarfile.TarError, zlib.error)


def run(env):
    """Every source whose last whole day is not published yet; one that fails is named and tried at the next run."""
    t0, rows = env.now(), env.ledger()
    until = last_day(t0)
    due = [s for s in ORDER if state_of(rows, s)[0] < until]
    if not due:
        out("NOTHING DUE: every source is published to %s" % until)
        return 0
    os.makedirs(env.work + "/out", exist_ok=True)
    done, (free, mem) = 0, env.room()
    out("DUE to %s: %s; %d bytes free, MemAvailable %d" % (until, " ".join(due), free, mem))
    for source in due:
        after, offset = state_of(rows, source)
        name = "%s--%s.tar%s" % (source, until, "" if source == "wx1" else ".gz")
        path = os.path.join(env.work, "out", name)
        try:
            assert free >= DISK_FLOOR and mem >= MEM_FLOOR, "no room: %d bytes free, MemAvailable %d" % (free, mem)
            if os.path.exists(path):
                os.remove(path)
            man = fetch(env, source, after, until, offset, path)
            tag, size, sha = publish(env, name, path, rows)
            files = man["files"] if source != "wx1" else [{"name": "wx1", "parts": len(man["files"]), "lines": sum(
                f["lines"] for f in man["files"]), "bytes": sum(f["bytes"] for f in man["files"])}]
            env.note(k="asset", source=source, after=after, until=until, asset=name, tag=tag, bytes=size, sha256=sha,
                     files=files, **{x: man[x] for x in ("orders", "missing", "left", "masked", "host") if x in man})
            done += 1
            out("PUBLISHED %s %d bytes sha256 %s: %d files, %d lines" % (name, size, sha, len(man["files"]), sum(
                f["lines"] for f in man["files"])))
        except Exception as exc:                    # whatever one source meets, the next is taken
            why = clean("%s: %s" % (type(exc).__name__, exc))
            env.note(k="fail", source=source, until=until, why=why)
            out("FAILED %s: %s" % (source, why))
        finally:
            if os.path.exists(path):
                os.remove(path)
    env.note(k="run", began=round(t0, 1), until=until, due=len(due), done=done, trigger=env.trigger,
             invocation=(env.invocation or "")[:8], peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024)
    name, whole = "ledger--%s.jsonl" % until, done == len(due)
    try:                                            # the copy sent ends with the run's line; its own is written after it
        _tag, size, sha = publish(env, name, env.work + "/ledger.jsonl", rows)
        env.note(k="ledger", asset=name, until=until, bytes=size, sha256=sha)
        out("PUBLISHED %s %d bytes sha256 %s" % (name, size, sha))
    except Exception as exc:
        whole, why = False, clean("%s: %s" % (type(exc).__name__, exc))
        env.note(k="fail", source="ledger", until=until, why=why)
        out("FAILED the ledger: %s" % why)
    out("RUN END: %d of %d due" % (done, len(due)))
    return 0 if whole else 1


def mode_run():
    env = Env()
    with open(VAR + "/lock", "w", encoding="ascii") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            out("another run holds the lock")
            return 0
        return run(env)

# ---- the Executor's modes ---------------------------------------------------------------------------------------------


def probe(env):
    """Each kind of request a run makes, once."""
    path = env.work + "/probe.tar.gz"
    if os.path.exists(path):
        os.remove(path)
    code, said = env.pull(("host",), path)
    assert code == 0, "P-SSH FAIL: exit %d: %s" % (code, said)
    man = check(path, "host", "", "")
    os.remove(path)
    out("P-SSH PASS: %s" % json.dumps(man["host"], sort_keys=True))
    status, doc, _h = env.gh()._json("GET", "%s/repos/%s" % (env.gh().api, env.t.REPO))
    assert status == 200 and (doc.get("permissions") or {}).get("push") is True, "P-TOKEN FAIL: status %s" % status
    out("P-TOKEN PASS: the repository answers, push allowed")
    got = env.download(*KNOWN[:2])
    assert got == (200, KNOWN[2], KNOWN[3]), "P-DOWNLOAD FAIL: %s" % (got,)
    out("P-DOWNLOAD PASS: %s at its bytes and SHA-256, no credential" % KNOWN[1])
    return 0


def mode_installed(wt=None, svc=SVC, systemd=SYSTEMD):
    wt = wt or os.path.dirname(HERE)
    pairs = [("research/" + n, "%s/%s" % (svc, n)) for n in (PYFILE, TZ27[0])]
    pairs += [("deploy/systemd/" + n, "%s/%s" % (systemd, n)) for n in (SERVICE, TIMER)]
    good = 0
    for rel, path in pairs:
        shas = []
        for p in (os.path.join(wt, rel), path):
            try:
                with open(p, "rb") as fh:
                    shas.append(hashlib.sha256(fh.read()).hexdigest())
            except OSError as exc:
                shas.append(type(exc).__name__)
        good += shas[0] == shas[1]
        out("%s %s %s" % ("equal" if shas[0] == shas[1] else "DIFFERS", shas[1], path))
    beside = sorted(set(os.listdir(svc)) - {PYFILE, TZ27[0]}) if os.path.isdir(svc) else ["no directory"]
    out("G-INSTALL %s: %d of %d; beside them %s" % (
        "PASS" if good == len(pairs) and not beside else "FAIL", good, len(pairs), beside or "nothing"))
    return 0 if good == len(pairs) and not beside else 1


def first(env, since):
    """G-FIRST from the run's own ledger: fired by the timer after `since`, every source published, each asset
    downloaded once more with no credential. 3 while it has not ended."""
    rows = env.ledger()
    runs = [r for r in rows if r["k"] == "run" and r["began"] >= since]
    sent = [r for r in rows[rows.index(runs[-1]):] if "ledger" in (r["k"], r.get("source"))] if runs else []
    if not sent:
        out("NOT YET: no run began since %s and ended with its ledger sent" % utc(since))
        return 3
    r, bad = runs[0], []
    if r["trigger"] != TIMER:
        bad.append("its trigger is %s" % r["trigger"])
    held = {x["source"] for x in rows if x["k"] == "asset"}
    if held != set(ORDER):
        bad.append("not published: %s" % " ".join(sorted(set(ORDER) - held)))
    for x in rows:
        if x["k"] == "fail":
            out("FAILED at %s, %s: %s" % (utc(x["t"]), x["source"], x["why"]))
        if x["k"] != "asset":
            continue
        got = env.download(x["tag"], x["asset"])
        if got != (200, x["bytes"], x["sha256"]):
            bad.append("%s downloads as %s" % (x["asset"], got))
        out("ASSET %s %s %d bytes sha256 %s; %d files; missing %s; left %s; masked %s; orders %s" % (
            x["tag"], x["asset"], x["bytes"], x["sha256"], len(x["files"]), x.get("missing"), x.get("left"),
            x.get("masked"), x.get("orders")))
        for f in x["files"]:
            out("FILE %s: %d lines, %d bytes" % (f["name"], f["lines"], f["bytes"]))
        if "host" in x:
            out("HOST %s: %s" % (x["source"], json.dumps(x["host"], sort_keys=True)))
    got = env.download("live-records-" + r["until"][:7], "ledger--%s.jsonl" % runs[-1]["until"])
    if got != (200, sent[0].get("bytes"), sent[0].get("sha256")):
        bad.append("the ledger's asset answers %s; %s" % (got, sent[0].get("why")))
    for x in runs:
        out("RUN began %s, ended %s, trigger %s, %d of %d done, peak %d bytes" % (
            utc(x["began"]), utc(x["t"]), x["trigger"], x["done"], x["due"], x["peak"]))
    out("G-FIRST %s" % ("PASS: %d of %d sources" % (len(held), len(ORDER)) if not bad else "FAIL: " + "; ".join(bad)))
    return 1 if bad else 0


WORK = "/root/tz84-work"
K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RUN": WORK + "/run", "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json",
          "BRANCH": "tz-84-live-records", "TAG": "live-records-2026-12", "UA": "btc-5m-twap-tz84",
          "HEADERS": {"User-Agent": "btc-5m-twap-tz84", "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-23-d", "MAP_ROWS": {"frozen": 113, "tracked": 2, "reported": 1}, "NUMBER": "TZ-84-",
          "OWN_TZ": "CryptoTZ/TZ-84-live-records.md", "ST_ROOT": WORK + "/selftest-k0", "MEM_FLOOR": MEM_FLOOR,
          "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": 5661691000, "NET_MODES": ()}


def shared(mode, words):
    """TZ-56a's instrument, its paths and names this TZ's, in the mode asked."""
    k0 = load(*K0, "tz56")
    names = ("NET_MODES", "MEM_FLOOR", "DISK_FLOOR", "DISK_GATE")             # its self-test's own
    for name, value in K0_SET.items():
        if mode != "selftest-k0" or name not in names:
            setattr(k0, name, value)
    k0.MODE[0] = "selftest" if mode == "selftest-k0" else mode
    {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
     "reclaim": lambda *t: k0.mode_reclaim(list(t)), "selftest-k0": k0.mode_selftest}[mode](*words)
    return 0

# ---- the self-test ----------------------------------------------------------------------------------------------------


TOKEN, CHAT, KEYID = "8123456789:AAH-abcdefghijklmnopqrstuvwxyz012345", "712345678", "0a1b2c3d-1111-4222-8333-444455556666"
UID, HEX, POS = "deadbeef-0000-4000-8000-00000000abcd", "0x" + "ab12" * 10, "71" * 38
DIRTY = [{"id": UID, "p": "0.55"}, {"tx": "0x" + "cd34" * 16, "sha": "ef56" * 16}, {"tg": "bot%s/x" % TOKEN},
         {"chat": int(CHAT), "n": int(CHAT + "9")}, {"key": KEYID}, {"ip": "203.0.113.7", "wallet": HEX},
         {"pos": POS, "v": "0.24.0"}]


def plant(root, days, km1_lines=40):
    """A Kalshi host and a WX1 record under `root`: every unit's files over `days`, each secret and form in them."""
    def put(path, text):
        os.makedirs(os.path.dirname(root + path), exist_ok=True)
        with open(root + path, "w", encoding="utf-8") as fh:
            fh.write(text)

    def lines(k, n):
        return "".join(json.dumps(dict(DIRTY[i % len(DIRTY)], t=i, of=k)) + "\n" for i in range(n))
    for s, v in LIVE.items():
        for n, x in (("telegram-token", TOKEN), ("chat-id", CHAT), ("key-id", KEYID)):
            if n in v["secrets"]:
                put("%s/%s" % (v["etc"], n), x + "\n")
        put("%s/%s" % (v["etc"], "session-key" if s == "wx2" else "ed25519.key"), "never opened")
        for d in days[1:] if s == "wx2" else days:
            put("%s/journal/%s.jsonl" % (v["var"], d), lines(s + d, 30))
        put(v["var"] + "/orders.jsonl", lines(s, km1_lines if s == "km1" else 11) + '{"half": "a li')
        put(v["var"] + "/state.json", '{"v": 1}\n')
        put(v["var"] + "/stops/1-drill.json", '{"why": "drill"}')
        put(v["var"] + "/prove-1.json", '{"ok": true}\n')
        put(v["var"] + "/series.json", "[]\n")
    put("/var/lib/wx2-bot/account.json", json.dumps({"wallet": HEX}))
    put("/var/lib/wx2-bot/eyes/rec/a.jsonl", "x\n")
    os.symlink(root + "/nowhere", root + "/var/lib/km1-bot/state.json.tmp")      # a file gone since it was listed
    os.makedirs(root + WX1_VAR + "/rec", exist_ok=True)
    os.makedirs(root + WX1_VAR + "/raw", exist_ok=True)
    for d in days:
        for h in range(24):
            if (d, h) != (days[0], 5):
                with gzip.open("%s%s/rec/%s-%02d.jsonl.gz" % (root, WX1_VAR, d.replace("-", ""), h), "wt") as fh:
                    fh.write('{"h": %d}\n' % h)
        with gzip.open("%s%s/raw/%s.jsonl.gz" % (root, WX1_VAR, d.replace("-", "")), "wt") as fh:
            fh.write('{"url": "x"}\n')
    put(WX1_VAR + "/state.json", "{}\n")


def text_of(path, name):
    """A file of a stream, its parts together."""
    with tarfile.open(path, "r:gz") as tar:
        return b"".join(tar.extractfile(ti).read() for ti in tar if ti.name.rsplit(".", 1)[0] == name)


def counter():
    n = [0]

    def ok(cond, what):
        assert cond, "selftest: " + what
        n[0] += 1

    def fails(fn, has):
        try:
            fn()
        except FAULTS as exc:
            ok(has in str(exc), "%s, not %s" % (has, exc))
            return
        raise AssertionError("selftest: no refusal: " + has)
    return n, ok, fails


def exporter_checks(base, ok, fails):
    """What the exporter does, on a Kalshi host of its own under `base`: run on both hosts before it is used there."""
    global PART
    now = time.time()
    until = last_day(now)
    days = [(datetime.date.fromisoformat(until) - datetime.timedelta(i)).isoformat() for i in (2, 1, 0)]
    after = (datetime.date.fromisoformat(until) - datetime.timedelta(3)).isoformat()
    root = base + "/host"
    plant(root, days)

    def show(_unit):
        return {"ActiveState": "active"}
    ok(span("2026-12-30", "2027-01-02") == ["2026-12-31", "2027-01-01", "2027-01-02"] and span("2026-12-30", "2026-12-30")
       == [], "the dates after one to another")
    ok([last_day(x) for x in (1798072880, 1798070400 + 1799, 1798070400 + 1800)] == [
        "2026-12-23", "2026-12-22", "2026-12-23"], "a day is whole half an hour after its end")
    orders = root + LIVE["km1"]["var"] + "/orders.jsonl"
    with open(orders, "rb") as fh:
        raw = fh.read()
    ends = [i + 1 for i, c in enumerate(raw) if c == 10]
    ok(whole_end(orders) == ends[-1] and len(raw) > ends[-1], "a line still being written is not sent")
    ok([offset_of(orders, x) for x in ("L0", "0", "L1", "L25", str(ends[7]))] == [
        (0, False), (0, False), (ends[0], False), (ends[24], False), (ends[7], False)], "where the unsent orders begin")
    ok([offset_of(orders, x) for x in ("L41", str(len(raw) + 1), str(ends[7] - 1))] == [(0, True)] * 3,
       "orders that began again are sent whole")
    was = PART
    try:
        for PART in (37, 200, 4000000):
            m = Mask([("chat-id", CHAT.encode()), ("telegram-token", TOKEN.encode())])
            got = list(blocks(orders, ends[4], ends[-1], m))
            ok(all(b.endswith(b"\n") for b in got) and b"".join(got) == Mask([
                ("chat-id", CHAT.encode()), ("telegram-token", TOKEN.encode())])(raw[ends[4]:ends[-1]]),
               "parts of whole lines, %d bytes read at once" % PART)
    finally:
        PART = was
    path = base + "/km1.tar.gz"
    with open(path, "wb") as fh:
        export("km1", after, until, "L25", fh, root, show)
    man = check(path, "km1", after, until)
    text = text_of(path, "km1/orders.jsonl").decode()
    ok(text.count("\n") == 15 and man["orders"] == {"from": ends[24], "to": ends[-1], "again": False}, "the orders not sent")
    whole = text + text_of(path, "km1/journal/%s.jsonl" % days[0]).decode()
    ok(not any(x in whole for x in (TOKEN, KEYID, UID, HEX, "203.0.113", '"chat": %s,' % CHAT)), "no secret leaves")
    ok(all(x in whole for x in ('"deadbeef..."', '"0xcd34cd34..."', '"ef56ef56..."', "bot<telegram-token>/x", "<chat-id>",
                                CHAT + "9", '"<key-id>"', '"<an IPv4 address>"', '"0xab12ab12..."', POS, '"0.24.0"')),
       "each cut or named in its place, and nothing else touched")
    ok(man["masked"]["chat-id"] == man["masked"]["telegram-token"] == 3 * 4 + 2, "every mask counted: %s" % man["masked"])
    names = {f["name"][4:] for f in man["files"]}
    ok(names == {"journal/%s.jsonl" % d for d in days} | {"orders.jsonl", "state.json", "stops/1-drill.json", "prove-1.json"}
       and man["left"] == [["series.json", 3]] and man["missing"] == [], "the files sent and the one named and left")
    ok(set(man["host"]) == {"free", "mem", "up"} | set(UNITS) and man["host"]["free"] > 0 and all(
        man["host"][u] == {"ActiveState": "active"} for u in UNITS), "the host's facts")
    with open(path, "wb") as fh:
        export("wx2", after, until, "0", fh, root, lambda u: 1 / 0)
    man = check(path, "wx2", after, until)
    ok(man["missing"] == days[:1] and ["account.json", len(json.dumps({"wallet": HEX}))] in man["left"] and
       ["eyes", "a directory"] in man["left"] and man["host"][UNITS[0]] == "unreadable: ZeroDivisionError",
       "a day without a journal, the account's record and the unit's own eyes named; an unreadable fact ends nothing")
    fails(lambda: export("gf1", after, "2099-01-01", "0", io.BytesIO(), root, show), "no span of whole days")
    os.rename(root + "/etc/kalshi-bot/chat-id", root + "/etc/kalshi-bot/x")
    fails(lambda: export("gf1", after, until, "0", io.BytesIO(), root, show), "chat-id")
    os.rename(root + "/etc/kalshi-bot/x", root + "/etc/kalshi-bot/chat-id")
    p = export_policy
    ok([p("open", (root + x, "rb", 0), root) for x in ("/etc/kalshi-bot/chat-id", "/etc/kalshi-bot/km1/key-id",
       "/var/lib/gf1-bot/state.json", "/etc/wx2-bot/telegram-token")] == [None] * 4 and None not in [
        p("open", (root + x, "rb", 0), root) for x in ("/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/km1/ed25519.key",
                                                       "/etc/wx2-bot/session-key", "/var/lib/wx2-bot/account.json")],
       "three small files of a unit's are opened, and never a key or the account's record")
    ok(None not in [p("open", ("/tmp/x", "w", 0)), p("open", ("/tmp/x", None, os.O_WRONLY | os.O_CREAT)), p(
        "os.remove", ("/tmp/x",)), p("os.rename", ("a", "b")), p("socket.connect", (1, 2)), p("subprocess.Popen", ("ssh", []))]
       and p("subprocess.Popen", ("systemctl", [])) is None and p("open", (os.devnull, "wb", 0)) is None,
       "no write, no change, no request and no other process there")
    return root, days, after, until


def mode_selftest_live():
    """The exporter's own checks where it will run, from standard input; then the same under its hook, in a child."""
    n, ok, fails = counter()
    with tempfile.TemporaryDirectory(prefix="tz84-") as base:
        root, _days, after, until = exporter_checks(base, ok, fails)
        pid = os.fork()
        if pid == 0:
            code = 1
            try:
                on_the_kalshi_host(root)
                buf = io.BytesIO()
                export("gf1", after, until, "0", buf, root)
                code = 0 if len(buf.getvalue()) > 500 else 3
            finally:
                os._exit(code)
        ok(os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]) == 0, "the exporter whole under its own hook")
    out("SELFTEST PASS: %d checks of the exporter" % n[0])
    return 0


class Hub:
    """A GitHub of the self-test's own: Releases and their assets in memory, and what may go wrong with them."""
    api = "x"

    def __init__(self):
        self.rels, self.data, self.break_next, self.slow, self.lost, self.calls = {}, {}, 0, 0, None, 0

    def release_by_tag(self, tag):                  # one made a moment ago is not served yet
        self.calls += 1
        return None

    def create_release(self, tag, name, body):
        assert "MANIFEST.json" in body and tag[-7:] in name and tag not in self.rels, "already_exists"
        self.rels[tag] = {"id": len(self.rels) + 1, "tag_name": tag}
        return self.rels[tag]

    def assets(self, rid):
        self.calls += 1
        return [{"id": k, "name": v[1], "digest": "sha256:" + hashlib.sha256(v[2]).hexdigest(), "state": v[3]}
                for k, v in self.data.items() if v[0] == rid]

    def delete_asset(self, aid):
        del self.data[aid]

    def upload(self, rid, name, path, size):
        with open(path, "rb") as fh:
            raw = fh.read()
        self.calls += 1                             # the asset's id too
        assert len(raw) == size and name not in [v[1] for v in self.data.values() if v[0] == rid], "an asset twice"
        if self.break_next:
            self.break_next -= 1
            self.data[self.calls] = (rid, name, raw[:9], "starter")
            return None, None, {}, hashlib.sha256(raw).hexdigest(), size
        self.data[self.calls] = (rid, name, raw, "uploaded")
        return 201, {}, {}, hashlib.sha256(raw).hexdigest(), size

    def _json(self, _method, _url):
        return 200, {"permissions": {"push": True}}, {}

    def get(self, tag, name):
        if (tag, name) == KNOWN[:2]:
            return 200, KNOWN[2], KNOWN[3]
        if self.slow:
            self.slow -= 1
            return 404, 0, None
        for rid, n, raw, _state in self.data.values():
            if n == name and rid == (self.rels.get(tag) or {}).get("id") and name != self.lost:
                return 200, len(raw), hashlib.sha256(raw).hexdigest()
        return 404, 0, None


class TestEnv(Env):
    def __init__(self, work, root, hub):
        super().__init__(work, root)
        self.gap_s, self._gh, self.t0, self.free, self.down = 0, hub, time.time(), 10 ** 11, 0
        self.trigger = TIMER

    def now(self):
        return self.t0

    def pull(self, words, path):
        if self.down:
            self.down -= 1
            return 255, clean("ssh: connect to host 203.0.113.7 port 22: Connection timed out")
        return super().pull(tuple(words) + ((self.root,) if words[0] == "export" else ()), path)

    def download(self, tag, name):
        return self._gh.get(tag, name)

    def room(self):
        return self.free, 10 ** 9


def quiet(fn, *args):
    """(what it returned, what it printed)."""
    was, sys.stdout = sys.stdout, io.StringIO()
    try:
        return fn(*args), sys.stdout.getvalue()
    finally:
        sys.stdout = was


def mode_selftest_in(base):
    """Everything of this file on trees of its own under `base`; ssh is a script that runs its command here."""
    n, ok, fails = counter()
    root, days, after, until = exporter_checks(base, ok, fails)
    for v in LIVE.values():
        v["after"] = after
    LIVE["km1"]["orders"] = "L25"
    globals()["WX1_AFTER"] = after
    work, wt = base + "/var", base + "/wt"
    for d in (work, base + "/bin", base + "/svc", base + "/systemd", wt + "/research", wt + "/deploy/systemd"):
        os.makedirs(d)
    with open(base + "/bin/ssh", "w", encoding="ascii") as fh:
        fh.write('#!/bin/bash\n[ "${*:1:$#-1}" = "-T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o '
                 'StrictHostKeyChecking=yes -o UpdateHostKeys=no -o LogLevel=ERROR kalshi-host" ] || exit 9\n'
                 'exec /bin/bash -c "${@: -1}"\n')
    os.chmod(base + "/bin/ssh", 0o755)
    os.environ["PATH"] = base + "/bin:" + os.environ["PATH"]
    for d, names in ((base + "/svc", (PYFILE, TZ27[0])), (base + "/systemd", (SERVICE, TIMER))):
        for x in names:
            for dest in (d, wt + ("/research" if d.endswith("svc") else "/deploy/systemd")):
                with open(os.path.join(dest, x), "w", encoding="ascii") as fh:
                    fh.write(x)
    ok(quiet(mode_installed, wt, base + "/svc", base + "/systemd")[0] == 0, "G-INSTALL PASS")
    with open(base + "/svc/other", "w", encoding="ascii") as fh:
        fh.write("x")
    ok("beside them ['other']" in quiet(mode_installed, wt, base + "/svc", base + "/systemd")[1], "a file beside the service's")
    with open(base + "/systemd/" + TIMER, "w", encoding="ascii") as fh:
        fh.write("x")
    ok("3 of 4" in quiet(mode_installed, wt, base + "/svc", base + "/systemd")[1], "a unit that is not the branch's")
    path = base + "/gf1.tar.gz"
    with open(path, "wb") as fh:
        export("gf1", after, until, "0", fh, root)
    with open(path, "rb") as fh:
        good = fh.read()

    def bad(change, has):
        """The stream with one member changed, dropped or added, refused by `check`."""
        with tarfile.open(path, "r:gz") as tar:
            rows = [(ti.name, tar.extractfile(ti).read()) for ti in tar]
        with tarfile.open(base + "/bad.tar.gz", "w:gz") as tar:
            for name, data in change(rows):
                ti = tarfile.TarInfo(name)
                ti.size = len(data)
                tar.addfile(ti, io.BytesIO(data))
        fails(lambda: check(base + "/bad.tar.gz", "gf1", after, until), has)
    with open(base + "/cut.tar.gz", "wb") as fh:
        fh.write(good[:len(good) // 2])
    try:
        check(base + "/cut.tar.gz", "gf1", after, until)
        ok(False, "half a stream passes")
    except FAULTS:
        ok(True, "half a stream is refused")
    ok(check(path, "gf1", after, until)["source"] == "gf1", "a whole one is not")
    bad(lambda r: r[:-1], "before its manifest")
    bad(lambda r: r[1:], "not as it was sent")
    bad(lambda r: [(r[0][0], r[0][1].replace(b"0.55", b"0.56"))] + r[1:], "not as it was sent")
    bad(lambda r: [(r[0][0], r[0][1] + TOKEN.encode())] + r[1:], "holds a bot token")
    bad(lambda r: [(r[0][0], r[0][1] + b"10.1.2.3")] + r[1:], "holds an IPv4 address")
    bad(lambda r: [(r[0][0], r[0][1] + UID.encode())] + r[1:], "holds a UUID")
    bad(lambda r: [(r[0][0], r[0][1] + HEX.encode())] + r[1:], "holds an address or a hash")
    bad(lambda r: [("gf1/account.json.000", b"{}")] + r, "no record")
    bad(lambda r: r + [("gf1/state.json.001", b"{}")], "after the manifest")
    bad(lambda r: [(r[0][0][:-1] + "1", r[0][1])] + r[1:], "out of its place")
    fails(lambda: check(path, "gf1", after, days[0]), "another span")
    fails(lambda: check(path, "km1", after, until), "no record")

    hub = Hub()
    env = TestEnv(work, root, hub)                 # from here TZ-27's hook and this file's hold every step
    c = capture_policy
    ok(c("subprocess.Popen", ("curl", [])) and c("socket.getaddrinfo", ("api.telegram.org", 443)) and not c(
        "socket.getaddrinfo", ("uploads.github.com", 443)) and not c("subprocess.Popen", ("ssh", [])) and c(
        "subprocess.Popen", ("python3", [])),
       "no other process and no other host than GitHub's from here")
    try:
        with open(base + "/outside", "wb"):
            ok(False, "a write outside the work tree")
    except RuntimeError:
        ok(True, "a write outside the work tree is refused")
    code, said = quiet(probe, env)
    ok(code == 0 and all(x in said for x in ("P-SSH PASS", "P-TOKEN PASS", "P-DOWNLOAD PASS")), "the probe: " + said)
    env.free = 1
    code, said = quiet(run, env)
    ok(code == 1 and said.count("no room") == len(ORDER) and not hub.data.keys() - {k for k, v in hub.data.items() if
       v[1].startswith("ledger--")}, "without room nothing is fetched")
    env.free, env.down, hub.slow = 10 ** 11, 1, 2
    code, said = quiet(run, env)
    rows = env.ledger()
    fail = [r for r in rows if r["k"] == "fail"][-1]
    ok(code == 1 and fail["source"] == "gf1" and "exit 255" in fail["why"] and "203.0" not in fail["why"] and
       [r["source"] for r in rows if r["k"] == "asset"] == ["te1", "wx2", "km1", "wx1"],
       "a source that fails, fails alone: " + said)
    ok("G-FIRST FAIL: not published: gf1" in quiet(first, env, 0)[1], "G-FIRST names the source not published")
    hub.break_next = 1
    code, said = quiet(run, env)
    ok(code == 1 and "status None" in [r for r in env.ledger() if r["k"] == "fail"][-1]["why"], "an upload that broke is a failure")
    code, said = quiet(run, env)
    ok(code == 0 and "1 of 1 due" in said and hub.data and all(v[3] == "uploaded" for v in hub.data.values()),
       "and is put again at the next run: " + said)
    rows = env.ledger()
    ok({r["source"]: (r["after"], r["until"]) for r in rows if r["k"] == "asset"} == {s: (after, until) for s in ORDER}
       and not os.listdir(work + "/out"), "each source once, nothing left on the disk")
    calls = hub.calls
    ok(quiet(run, env)[0] == 0 and hub.calls == calls and len(env.ledger()) == len(rows), "nothing due, nothing asked")
    code, said = quiet(first, env, int(env.t0) - 1)
    ok(code == 0 and "G-FIRST PASS: 5 of 5" in said and "HOST km1" in said and "FAILED at" in said, "G-FIRST: " + said)
    ok(quiet(first, env, int(env.t0) + 60)[0] == 3, "NOT YET before a run has ended")
    for hub.lost in ("km1--%s.tar.gz" % until, "ledger--%s.jsonl" % until):
        ok(quiet(first, env, 0)[0] == 1, "an asset that does not download fails it: " + hub.lost)
    hub.lost = None
    with open(work + "/ledger.jsonl", "rb") as fh:
        kept = fh.read()
    with open(work + "/ledger.jsonl", "wb") as fh:
        fh.write(b"".join(kept.splitlines(True)[:-1]))
    ok(quiet(first, env, 0)[0] == 3, "NOT YET while the ledger is still on its way")
    with open(work + "/ledger.jsonl", "wb") as fh:
        fh.write(kept)
    env.trigger = None
    # the next day: a later journal, the orders grown by two lines, one source's file begun again
    day = (datetime.date.fromisoformat(until) + datetime.timedelta(1)).isoformat()
    sent = {r["source"]: r["orders"]["to"] for r in rows if r["k"] == "asset" and r["source"] != "wx1"}
    code = subprocess.run(["python3", "-c", """if 1:
        import gzip, sys
        root, day = sys.argv[1:]
        for s in ("gf1", "te1", "km1", "wx2"):
            open("%s/var/lib/%s-bot/journal/%s.jsonl" % (root, s, day), "w").write('{"new": 1}\\n')
        open(root + "/var/lib/km1-bot/orders.jsonl", "a").write('ne"}\\n{"next": 2}\\n{"ha')
        open(root + "/var/lib/gf1-bot/orders.jsonl", "w").write('{"again": 1}\\n')
        gzip.open("%s/var/lib/wx1-paper/rec/%s-00.jsonl.gz" % (root, day.replace("-", "")), "wt").write("{}\\n")
        """, root, day]).returncode
    ok(code == 0, "the next day written")
    env.t0 += 86400
    real, Env.pull = Env.pull, lambda self, words, path: (0, "") if not tomorrow(words, path, root) else (1, "x")
    try:
        code, said = quiet(run, env)
    finally:
        Env.pull = real
    rows = {r["source"]: r for r in env.ledger() if r["k"] == "asset"}
    ok(code == 0 and all(r["after"] == until and r["until"] == day for r in rows.values()), "the next day's: " + said)
    ok(rows["km1"]["orders"]["from"] == sent["km1"] and [f["lines"] for f in rows["km1"]["files"] if f["name"]
       == "km1/orders.jsonl"] == [2], "the orders go on where they ended")
    ok(rows["gf1"]["orders"] == {"from": 0, "to": 13, "again": True} and rows["wx1"]["missing"] == [
        "%s-%02d" % (day.replace("-", ""), h) for h in range(1, 24)], "orders begun again, and the hours WX1 lacks")
    code, said = quiet(first, env, int(env.t0) - 1)
    ok(code == 1 and "its trigger is None" in said and "ledger's" not in said, "a run no timer fired: " + said[-300:])
    ok(sorted(t for t in hub.rels) == sorted({"live-records-" + until[:7], "live-records-" + day[:7]}), "a Release a month")
    hub.slow = 99
    fails(lambda: publish(env, "ledger--%s.jsonl" % day, work + "/ledger.jsonl", []), "does not download as it was sent")
    hub.slow, name = 0, "gf1--%s.tar.gz" % day
    with open(work + "/x", "wb") as fh:
        fh.write(b"other bytes")
    fails(lambda: publish(env, name, work + "/x", env.ledger()), "another SHA-256 and in the ledger")
    fails(lambda: pack_wx1(after, until, work + "/y.tar", base + "/dirty"), "holds a bot token")
    out("SELFTEST PASS: %d checks" % n[0])
    return 0


def tomorrow(words, path, root):
    """The exporter a day on, in this process: its clock is the run's, the child's would not be."""
    _w, source, after, until, orders = words[:5]
    with open(path, "xb") as fh:
        export(source, after, until, orders, fh, root, lambda u: {}, lambda: time.time() + 86400)
    return 0


def mode_selftest():
    """The checks in a child, whose hooks end with it, on a tree this process removes."""
    with tempfile.TemporaryDirectory(prefix="tz84-") as base:
        os.makedirs(base + "/dirty" + WX1_VAR + "/rec")
        os.makedirs(base + "/dirty" + WX1_VAR + "/raw")
        with open("%s/dirty%s/rec/%s-00.jsonl" % (base, WX1_VAR, last_day(time.time()).replace("-", "")), "w") as fh:
            fh.write(json.dumps(DIRTY[2]) + "\n")
        return subprocess.run([sys.executable, "-B", os.path.join(HERE, PYFILE), "selftest-in", base]).returncode

# ---- main -------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    MODE[0] = mode
    if mode == "export":                           # on the Kalshi host; a fifth word is a root, the self-test's
        source, after, until, orders = rest[:4]
        root = rest[4] if len(rest) == 5 else ""
        assert source in LIVE and len(rest) in (4, 5) and re.fullmatch(r"L?[0-9]{1,15}", orders)
        on_the_kalshi_host(root)
        export(source, after, until, orders, sys.stdout.buffer, root)
        sys.stdout.buffer.flush()
        return 0
    if mode == "host":
        on_the_kalshi_host()
        Parts(sys.stdout.buffer).close({"v": 1, "source": "host", "after": "", "until": "", "host": host_facts()})
        sys.stdout.buffer.flush()
        return 0
    table = {"run": mode_run, "selftest": mode_selftest, "selftest-live": mode_selftest_live, "installed": mode_installed,
             "selftest-in": mode_selftest_in, "probe": lambda: probe(Env(WORK)),
             "first": lambda since: first(Env(), int(since))}
    if mode in table:
        return table[mode](*rest)
    assert mode in ("fingerprint", "number", "scratch", "reclaim", "selftest-k0"), "modes: %s" % " ".join(table)
    return shared(mode, rest)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except FAULTS as failed:
        sys.stderr.write("ASSERT %s\n" % clean("%s: %s" % (type(failed).__name__, failed)))
        sys.exit(1)
