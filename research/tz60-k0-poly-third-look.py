#!/usr/bin/env python3
"""TZ-60 - K0's third look on Polymarket, Protocol V2's markets included: TZ-56a and TZ-57 read Polymarket's favourite
UNDECIDABLE over one sequence of 10,000 members, its EARN capital short of 400. This file continues that capital and
its NO EARN twin over 5,000 more members, drawn by TZ-56a's own rule from Polymarket's markets ending 2026-11-27 to
2026-11-30 and closed by 12:00 UTC on 2026-12-02 - every market whose document reads v1 or v2, the Protocol V2 pilot's
counted out by name - and reads the whole sequence of 15,000 once, at its end. It first stops the reward book, after
one last run of its archive. Every other rule - the frame's other tests, the draw, a member's trades, the money, the
bets and the reading - is TZ-56a's, run from TZ-56a's committed instrument, research/tz56-k0-favourite.py, loaded by
its SHA-256 from this file's directory; this file writes one rule of its own, the protocols a frame admits.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-60 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    band          whether B-STOP-RB may begin now: exit 0 inside its band, 3 outside it
    due           sleeps until the reward book's last slot is due to its archive, then marks the archive's service
    rbwait        the archive's run B-STOP-RB started: exit 0 complete, 75 deferred, 1 any other end
    rbstop        G-RBSTOP: the reward book and its archive's timer, each inactive and disabled
    probe         one live request per endpoint the run reads, through TZ-56a's request function (G-PROBE)
    fetch         TZ-56a's and TZ-57's published inputs, each asserted by its size and SHA-256
    rehearse      G-REHEARSAL: the sequence of 10,000 and both frame rules rebuilt from them, no request
    frame         Polymarket's frame over the four days under this file's rule, every reply kept (G-FRAME)
    draw          its draws to 5,000 members, every reply kept (G-SET)
    redraw        the frame and the draws again from the kept replies alone, byte for byte (DETERMINISM)
    score         the third look's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-60 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, frame and draw alone;
github.com and its download hosts in fetch, and api.github.com, github.com and its download hosts in verify, both
anonymously; git against origin; systemctl show and nothing else of systemd. Two audit hooks - TZ-56a's, installed
when its file is loaded, and this file's - each refuse every open, listing, request and process TZ-60 section 2 does
not give the running mode. It writes under /root/tz60-work/ and, in reclaim, new files in /root/btc-forensics/ by
exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its message names it. Exit 3:
band, outside the band. Exit 75: rbwait, the archive's run deferred. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-60-k0-poly-third-look.md. The TZ is the specification.
"""

import collections
import contextlib
import gzip
import hashlib
import json
import os
import resource
import subprocess
import sys
import time
import types
import urllib.parse
import urllib.request
import zlib
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz60: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz60-k0-poly-third-look.py"

# ---- TZ-56a's instrument, by its SHA-256 (map section 0: a frozen row) -----------------------------------------------

K0_NAME = "tz56-k0-favourite.py"
K0_SHA256 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"


def load_k0(path):
    """TZ-56a's instrument, executed from the very bytes whose SHA-256 is asserted; its own audit hook is installed
    then, and governs this process beside this file's."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == K0_SHA256, "BLOCKED: %s sha256 %s, required %s" % (path, got, K0_SHA256)
    mod = types.ModuleType("tz56")
    mod.__file__ = path
    sys.modules["tz56"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


k0 = load_k0(os.path.join(HERE, K0_NAME))

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------

MAP_REVISION = "2026-12-07-f"
MAP_ROWS = {"frozen": 90, "tracked": 2, "reported": 1}
NUMBER = "TZ-60-"
OWN_TZ = "CryptoTZ/TZ-60-k0-poly-third-look.md"
VENUE = "polymarket"
DAY = k0.DAY
V0 = 1795737600              # 2026-11-27 00:00:00 UTC, the third look's first day
DAYS = tuple(V0 + i * DAY for i in range(4))    # 2026-11-27 ... 2026-11-30; 2026-12-01 00:00:00 UTC ends them
NOT_BEFORE = 1796212800      # 2026-12-02 12:00:00 UTC: 36 h after the last day ends, TZ-56a's rule
CLOSED_BY = NOT_BEFORE       # a market of the set closed after this instant is late, not a row
SALT = "TZ-60-K0-POLY"
NEED = 5000                  # new members
DRAWS_MAX = 40000            # draws considered at most before G-SET is BLOCKED: TZ-56a's for Polymarket
PILOT_PREFIX = "polyv2"      # the Protocol V2 pilot's slugs: its markets', its events' and its soak series' (map 7 203)

# The two looks this one continues, from their Releases: (tag, asset, its bytes, its SHA-256)
TAG56, TAG57 = "tz-56a-k0-inputs", "tz-57-k0-poly-inputs"
FETCH = ((TAG56, "tz56a-frame-polymarket.jsonl.gz", 18614941,
          "2fdd7b013c48edd8e9e65861d247b57ab451bffbc02589b455a68b01865e7156"),
         (TAG56, "tz56a-draws-polymarket.jsonl.gz", 1082741,
          "887369e65879854698b8b1de1cd055f85bb447cfd66a5f457fd1fb7873bddb35"),
         (TAG56, "tz56a-score.json", 4329, "ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e"),
         (TAG56, "tz56a-rehearsal-raw-frame-polymarket.jsonl.gz", 14471928,
          "95d407f189e455ee8eca16ef3050e71c9707820f362c2a5ffce1f1bc2362acc1"),
         (TAG57, "tz57-frame-polymarket.jsonl.gz", 16453204,
          "12bee3c18b315866250e2c63585b90105007fc32c6bf7947aa63ef141084a221"),
         (TAG57, "tz57-draws-polymarket.jsonl.gz", 1046605,
          "84abc3ab686c67e5a51b53323833963c17e003f27e892fab12f5206c427122c9"),
         (TAG57, "tz57-score.json", 2968, "6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d"),
         (TAG57, "tz57-raw-frame-polymarket.jsonl.gz", 73922482,
          "7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96"))
# (look, its frame asset, its draws asset, the decompressed frame's and draws' SHA-256 - its report's)
SEGMENTS = (("TZ-56a", "tz56a-frame-polymarket.jsonl.gz", "tz56a-draws-polymarket.jsonl.gz",
             "158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320",
             "6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8"),
            ("TZ-57", "tz57-frame-polymarket.jsonl.gz", "tz57-draws-polymarket.jsonl.gz",
             "ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e",
             "df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3"))
NEED_SEG = 5000              # members of each look before this one
DAYS57 = tuple(1795305600 + i * DAY for i in range(5))  # TZ-57's days, 2026-11-22 ... 2026-11-26
CLOSED_BY57 = 1795867200     # TZ-57's instant, 2026-11-28 12:00:00 UTC
# Two listings read and published, each framed by both rules: (name, its kept replies, its days, its instant)
LISTINGS = (("TZ-57's listing", "tz57-raw-frame-polymarket.jsonl.gz", DAYS57, CLOSED_BY57),
            ("2026-11-12's listing", "tz56a-rehearsal-raw-frame-polymarket.jsonl.gz", (k0.R0,), k0.REH_CLOSED_BY))
# Their figures: K0's rule's from TZ-57's and TZ-56a's reports; this file's rule's from the Architect's reference,
# written apart from TZ-56a's code, on the same Release bytes (TZ-60 section 4.2)
CLASS_WANT = {
    ("TZ-57's listing", "k0"): {"listed": 133494, "rows": 124042, "keys": 1452,
                                "reasons": {"outside": 2034, "result": 669, "version": 6749},
                                "by_version": {"v1": 124042}},
    ("TZ-57's listing", "tz60"): {"listed": 133494, "rows": 130701, "keys": 1488,
                                  "reasons": {"outside": 2124, "result": 669},
                                  "by_version": {"v1": 124042, "v2": 6659}},
    ("2026-11-12's listing", "k0"): {"listed": 28777, "rows": 22811, "keys": 302,
                                     "reasons": {"late": 1, "outside": 3116, "result": 317, "version": 2532},
                                     "by_version": {"v1": 22811}},
    ("2026-11-12's listing", "tz60"): {"listed": 28777, "rows": 22811, "keys": 302,
                                       "reasons": {"late": 1, "outside": 3116, "pilot": 2532, "result": 317},
                                       "by_version": {"v1": 22811}}}
V1_LISTED = {"TZ-57's listing": 126745, "2026-11-12's listing": 26245}
REH_FIGURES = ("56a_frame", "56a_draws", "56a_members", "56a_capitals", "57_frame", "57_draws", "57_members",
               "57_capitals", "57_means", "class_57_k0", "class_57_tz60", "class_12_k0", "class_12_tz60",
               "v1_alike")

UA = "btc-5m-twap-tz60"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
DL_URL = "https://github.com/" + REPO + "/releases/download/%s/%s"
TAG = "tz-60-k0-poly-inputs"

WORK = "/root/tz60-work"
WT = WORK + "/wt"
STATE = WORK + "/state.json"
LEDGER = WORK + "/read-ledger.jsonl"
RUN = WORK + "/run"
REH = WORK + "/rehearsal"
REDRAW = WORK + "/redraw"
LOGS = WORK + "/logs"
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
STOPPED_AT = LOGS + "/34-rb-stopped-at"     # B-STOP-RB: the instant its stop of the reward book returned
RB_MARK = LOGS + "/34-rb-mark.json"         # the archive's service as due and rbwait last read it
PRIMARY = k0.PRIMARY
FORENSICS = k0.FORENSICS
BRANCH = "tz-60-k0-poly-third-look"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
RECORDER_FLOOR = 2000000000  # free bytes below which the recorder stops itself (map section 6, disk floors)
CONSUMER_DAY = 2361691000    # the fastest drain map section 6 records on the host, one day of the consumer's
DISK_FLOOR = RECORDER_FLOOR + CONSUMER_DAY   # 4,361,691,000 free while writing, once the reward book is stopped
DISK_GATE = DISK_FLOOR + 1300000000          # 5,661,691,000 free at a mode's start: the floor and this run's bound

# The reward book's stop (TZ-60 section 3.4)
RB_UNIT, RB_ARCHIVE, RB_TIMER = ("btc-rewardbook.service", "btc-rewardbook-archive.service",
                                 "btc-rewardbook-archive.timer")
BAND = (3600, 75600)         # 01:00:00 to 21:00:00 UTC: the archive's run ends inside the reward book's last day
PKG = (20700, 24600)         # 05:45:00 to 06:50:00 UTC, the package manager's morning: never
SLOT_S = 900                 # the reward book's slot; its stream opens 5 s before the slot
SLOT_SEC = (10, 120)         # B-STOP-RB stops it in seconds 10 to 120 of a slot, so that one slot is the last
DUE_AFTER = 1000             # the archive takes slot S once S + 910 + 60 has passed: 30 s more
START_WAIT_S, END_WAIT_S, POLL_S = 120, 3600, 10
ARCHIVE_PROPS = ("ActiveState", "SubState", "Result", "ExecMainStatus", "ExecMainStartTimestampMonotonic",
                 "ExecMainExitTimestampMonotonic", "InvocationID")
RUNNING = ("activating", "active", "deactivating", "reloading")

# The probes: (name, URL or None for gamma's keyset page of 2026-11-12, keys, the tokens a V2 market's fills carry)
V2_PROBE_CID = "0x01c3c0f9e4a02e50a09237576d84139573000000000000000000000000000000"   # btc-updown-5m-1795543200
V2_PROBE_TOKENS = ("798179898617452349377818383492013402217559367369383810129520465787159052288",
                   "798179898617452349377818383492013402217559367369383810129520465787159052289")
PROBES = (("gamma keyset", None, ("markets",), None),
          ("data trades", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", "0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf"),
               ("taker_only", "true"), ("limit", 5)]), ("data", "pagination"), None),
          ("data trades v2", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", V2_PROBE_CID), ("taker_only", "true"), ("limit", 5)]), ("data", "pagination"),
           V2_PROBE_TOKENS))

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", REDRAW), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0"), ("DISK_FLOOR", DISK_FLOOR),
                      ("DISK_GATE", DISK_GATE)):
    setattr(k0, _name, _value)

# ---- this file's one rule: the protocols a frame admits (TZ-60 section 1) ----------------------------------------

K0_POLY_CLASS = k0.poly_class


def pilot(m):
    """Whether a listed market is the Protocol V2 pilot's: its own slug, its first event's or that event's first
    series' beginning with PILOT_PREFIX. Pure."""
    names = [m.get("slug")]
    ev = m.get("events") or []
    if ev and isinstance(ev[0], dict):
        names.append(ev[0].get("slug"))
        ser = ev[0].get("series") or []
        if ser and isinstance(ser[0], dict):
            names.append(ser[0].get("slug"))
    return any(isinstance(n, str) and n.startswith(PILOT_PREFIX) for n in names)


def poly_class60(m, days, closed_by):
    """TZ-56a's poly_class with Protocol V2 admitted: a document whose `version` is "v2" is read by every other test
    of TZ-56a's, unchanged - its row the one TZ-56a's code builds from it - and a market of the V2 pilot is counted
    out by name, `pilot`, after `late` and `version` and before every other reason. Pure."""
    row, why = K0_POLY_CLASS(m, days, closed_by)
    if why == "version" and m.get("version") == "v2":
        row, why = K0_POLY_CLASS(dict(m, version="v1"), days, closed_by)
    if why not in ("late", "version") and pilot(m):
        return None, "pilot"
    return row, why


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one frame rule: `tz60` - its poly_class this file's, which its build_frame calls by name -
    or `k0`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("tz60", "k0"), name
    k0.poly_class = poly_class60 if name == "tz60" else K0_POLY_CLASS
    try:
        yield
    finally:
        k0.poly_class = K0_POLY_CLASS


# ---- this file's audit hook: TZ-60 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
K0_MODE = {"fingerprint": "fingerprint", "number": "number", "selftest": "selftest", "still": "still",
           "scratch": "scratch", "band": "still", "due": "still", "rbwait": "still", "rbstop": "still",
           "probe": "probe", "fetch": "verify", "rehearse": "redraw", "frame": "frame", "draw": "draw",
           "redraw": "redraw", "score": "score", "pack": "pack", "verify": "verify", "reclaim": "reclaim"}
NET = {"probe": VENUE_HOSTS, "frame": VENUE_HOSTS, "draw": VENUE_HOSTS, "fetch": GH_DOWNLOAD_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-60 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event == "urllib.Request":
        host = urllib.parse.urlsplit(args[0]).hostname if args and isinstance(args[0], str) else None
        return None if host in NET.get(mode, ()) else "a request to %s in mode %s" % (host, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in PROCESSES else "a process %s" % exe
    p = k0._path(args[0]) if args else None
    if p is None:
        return None
    if any(k0._under(p, r) for r in k0.CAPTURE_ROOTS):
        return "an open or listing under a capture's or a unit's own tree"
    if event in ("os.listdir", "os.scandir"):
        return None
    wm, fl = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
    if k0._under(p, FORENSICS):
        if k0._writing(wm, fl):
            return None if mode == "reclaim" and k0._exclusive(wm, fl) else "a write into the forensic store"
        return None
    if k0._writing(wm, fl) and not k0._under(p, WORK):
        return "a write outside the work tree"
    return None


def _audit(event, args):
    if event not in ("open", "os.listdir", "os.scandir", "urllib.Request", "subprocess.Popen"):
        return
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0]) if args else ""))
        raise GuardError("%s refused in mode %s, %s: %r" % (event, MODE[0], why, args[0] if args else None))


sys.addaudithook(_audit)

_k0_released_by = k0.released_by


def released_by(path=None):
    """SHA-256 -> asset for every asset a public Release holds by that hash: this TZ's, as verify proved them, and
    the eight of TZ-56a's and TZ-57's that fetch read by their SHA-256 - each left to its Release by reclaim (CANON
    hard rule 15)."""
    got = _k0_released_by(path)
    got.update({sha: "%s/%s" % (tag, asset) for tag, asset, _n, sha in FETCH})
    return got


k0.released_by = released_by

out, utc, iso = k0.out, k0.utc, k0.iso
sha256_file, sha256_bytes = k0.sha256_file, k0.sha256_bytes
write_once, load_state, save_state = k0.write_once, k0.load_state, k0.save_state


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the kept replies TZ-57 and TZ-56a published: their gzip members, indexed for TZ-56a's Sink ----------------


def member_ends(path, chunk=1 << 20):
    """The byte length of a multi-member gzip file after each complete member - the index TZ-56a's Sink keeps beside
    the file it writes - read once, `chunk` bytes at a time; a member cut short is an assert."""
    ends, fed, d = [], 0, zlib.decompressobj(31)
    with open(path, "rb") as fh:
        pending = b""
        while True:
            data = pending or fh.read(chunk)
            if not pending:
                fed += len(data)
            pending = b""
            if not data:
                break
            d.decompress(data)
            if d.eof:
                rest = d.unused_data
                ends.append(fed - len(rest))
                d, pending = zlib.decompressobj(31), rest
    assert ends and ends[-1] == os.path.getsize(path), "%s: a gzip member cut short" % path
    return ends


def write_index(path):
    """TZ-56a's index of `path`'s members, written beside it: one decimal length a line."""
    ends = member_ends(path)
    k0.write_atomic(path + ".idx", "".join("%d\n" % e for e in ends).encode("ascii"))
    return len(ends)


def download(tag, asset, dest, nbytes, sha):
    """One asset of a Release, anonymously, a megabyte at a time, asserted by its size and SHA-256."""
    url = DL_URL % (tag, asset)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/octet-stream"})
    h, n = hashlib.sha256(), 0
    with urllib.request.urlopen(req, timeout=300) as r, open(dest + ".tmp", "wb") as fo:
        for chunk in iter(lambda: r.read(1 << 20), b""):
            h.update(chunk)
            fo.write(chunk)
            n += len(chunk)
        fo.flush()
        os.fsync(fo.fileno())
    assert n == nbytes and h.hexdigest() == sha, "BLOCKED: %s: %d bytes sha256 %s, required %d %s" % (
        asset, n, h.hexdigest(), nbytes, sha)
    os.replace(dest + ".tmp", dest)


# ---- the members' money in draw order, by TZ-56a's money (TZ-60 section 1) -----------------------------------------


def _lines(path):
    return gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")


def member_ys(frame_path, draws_path):
    """Every member's money after the fee, in draw order - TZ-56a's `money` on a draws file and the labels of its
    frame, each file read a line at a time, gzipped or not - and the SHA-256 of each file's lines, as written before
    any gzip; a market drawn twice counts twice. The loop of TZ-56a's `score_venue`, which the self-test asserts."""
    mem, hf, hd = [], hashlib.sha256(), hashlib.sha256()
    with _lines(draws_path) as fh:
        for line in fh:
            hd.update(line)
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r)
    ids, labels = {r["id"] for r in mem}, {}
    with _lines(frame_path) as fh:
        for line in fh:
            hf.update(line)
            r = json.loads(line)
            if r["id"] in ids:
                labels[r["id"]] = r["label"]
    assert set(labels) == ids, "labels missing for %d ids" % len(ids - set(labels))
    ys = [k0.money(k0.agg_of(r["agg"]), labels[r["id"]] == "A", k0.fr_of(r["kappa"])) for r in mem]
    return ys, hf.hexdigest(), hd.hexdigest()


def capitals(xs):
    """The two log capitals over a sequence, TZ-56a's bets and constants: (EARN, NO EARN)."""
    return (k0.bet_log(xs, k0.M0, k0.D_E, k0.CAP_E, True), k0.bet_log(xs, k0.M1, k0.D_N, k0.CAP_N, False))


def mean_text(ys):
    return k0.fr_text(sum(ys, Fr(0)) / len(ys))


def c6(lk):
    return k0.dec(Fr(lk), 6)


# ---- the two frame rules on a kept listing (TZ-60 section 4.2) -----------------------------------------------------


def class_counts(path, days, closed_by):
    """Every market of a kept listing at its first listing, classified by TZ-56a's rule and by this file's: each
    rule's markets listed, rows, series-days, other markets by reason and rows by version, and how many v1 documents
    the two rules classify alike, of how many. No label is printed; the rows are counted."""
    seen, v1, alike = set(), 0, 0
    acc = {r: {"rows": 0, "keys": set(), "reasons": collections.Counter(), "by_version": collections.Counter()}
           for r in ("k0", "tz60")}
    for _url, body in k0.Sink(path).records():
        for m in k0.jloads(body)["markets"]:
            mid = m["conditionId"]
            key = bytes.fromhex(mid[2:]) if len(mid) == 66 and mid.startswith("0x") else mid    # its 32 bytes kept
            if key in seen:
                continue
            seen.add(key)
            got = {"k0": K0_POLY_CLASS(m, days, closed_by), "tz60": poly_class60(m, days, closed_by)}
            for r, (row, why) in got.items():
                a = acc[r]
                if row is None:
                    a["reasons"][why] += 1
                else:
                    a["rows"] += 1
                    a["keys"].add((row["day"], row["key"]))
                    a["by_version"][str(m.get("version"))] += 1
            if m.get("version") == "v1":
                v1 += 1
                alike += got["k0"] == got["tz60"]
    figs = {r: {"listed": len(seen), "rows": a["rows"], "keys": len(a["keys"]),
                "reasons": dict(sorted(a["reasons"].items())), "by_version": dict(sorted(a["by_version"].items()))}
            for r, a in acc.items()}
    return figs, v1, alike


# ---- the reward book's stop: pure readings, and the modes that read systemd (TZ-60 section 3.4) ---------------------


def band_reading(now, archive_state):
    """(open, why): B-STOP-RB begins between 01:00 and 21:00 UTC and outside 05:45 to 06:50, in seconds 10 to 120 of
    a slot of the reward book, while its archive's service runs no run. Pure."""
    sod, sec = int(now) % DAY, int(now) % SLOT_S
    if not BAND[0] <= sod < BAND[1]:
        return False, "%s is outside 01:00 to 21:00 UTC" % utc(now)
    if PKG[0] <= sod < PKG[1]:
        return False, "%s is inside 05:45 to 06:50 UTC" % utc(now)
    if not SLOT_SEC[0] <= sec <= SLOT_SEC[1]:
        return False, "second %d of the slot, outside %d to %d" % (sec, SLOT_SEC[0], SLOT_SEC[1])
    if archive_state in RUNNING:
        return False, "the archive's service is %s" % archive_state
    return True, "open at %s, second %d of the slot" % (utc(now), sec)


def due_of(stopped_at):
    """The instant the reward book's last slot is due to its archive: that slot is the last whose stream had opened by
    `stopped_at` - S at or before stopped_at + 5 - and the archive takes it once S + 970 has passed; 30 s more. Pure."""
    s = (int(stopped_at) + 5) // SLOT_S * SLOT_S
    return s + DUE_AFTER


def run_outcome(before, now):
    """The archive's run started after `before` was read: None while no run has started since or the run goes on;
    else its exit - 0 complete or empty, 75 deferred, 1 any other end. Pure."""
    started = now.get("ExecMainStartTimestampMonotonic") not in (None, "", "0") and \
        now.get("ExecMainStartTimestampMonotonic") != before.get("ExecMainStartTimestampMonotonic")
    if not started or now.get("ActiveState") in RUNNING:
        return None
    if now.get("ExecMainStatus") == "0" and now.get("Result") == "success":
        return 0
    return 75 if now.get("ExecMainStatus") == "75" else 1


def stop_reading(unit, timer):
    """G-RBSTOP: (passes, the failing parts) - the reward book and its archive's timer each inactive or failed and
    disabled. Pure."""
    bad = ["%s %s/%s" % (n, kv.get("ActiveState"), kv.get("UnitFileState")) for n, kv in ((RB_UNIT, unit),
                                                                                         (RB_TIMER, timer))
           if kv.get("ActiveState") not in ("inactive", "failed") or kv.get("UnitFileState") != "disabled"]
    return not bad, bad


def mode_band():
    now = time.time()
    st = k0.show(RB_ARCHIVE, ["ActiveState"]).get("ActiveState")
    is_open, why = band_reading(now, st)
    out("band: %s; the archive's service %s" % (why, st))
    return 0 if is_open else 3


def mode_due():
    """Until the reward book's last slot is due to its archive, from the instant B-STOP-RB recorded after its stop;
    then the archive's service as it stands, the mark rbwait reads a new run against."""
    with open(STOPPED_AT, encoding="ascii") as fh:
        stopped = int(fh.read().split()[0])
    due = due_of(stopped)
    out("the reward book stopped by %s; its last slot %s; due to its archive at %s" % (
        utc(stopped), utc((stopped + 5) // SLOT_S * SLOT_S), utc(due)))
    assert stopped <= time.time() + 5, "a stop instant after now: not B-STOP-RB's"
    while time.time() < due:
        time.sleep(min(30.0, max(0.0, due - time.time())))
    mark = k0.show(RB_ARCHIVE, list(ARCHIVE_PROPS))
    k0.write_atomic(RB_MARK, json.dumps(mark, sort_keys=True).encode("utf-8") + b"\n")
    out("due at %s; the archive's service before the run: %s" % (utc(time.time()), json.dumps(mark, sort_keys=True)))


def mode_rbwait():
    """The archive's run started after the mark: at most START_WAIT_S for its start, then at most END_WAIT_S for its
    end; exit 0, 75 or 1 as run_outcome. A deferral leaves the service as it stands for the next run's mark."""
    with open(RB_MARK, encoding="utf-8") as fh:
        before = json.load(fh)
    t0, last, started = time.time(), None, False
    while True:
        now = k0.show(RB_ARCHIVE, list(ARCHIVE_PROPS))
        line = {k: now.get(k) for k in ("ActiveState", "SubState", "Result", "ExecMainStatus")}
        if line != last:
            out("the archive's service: %s" % json.dumps(line, sort_keys=True))
            last = line
        started = started or now.get("ExecMainStartTimestampMonotonic") != before.get(
            "ExecMainStartTimestampMonotonic") or now.get("ActiveState") in RUNNING
        rc = run_outcome(before, now)
        if rc is not None:
            if rc == 75:
                k0.write_atomic(RB_MARK, json.dumps(now, sort_keys=True).encode("utf-8") + b"\n")
            out("RBWAIT: the run ended, %s, exit status %s: %d" % (now.get("Result"), now.get("ExecMainStatus"), rc))
            return rc
        waited = time.time() - t0
        if not started and waited > START_WAIT_S:
            out("RBWAIT: no run started in %d s" % START_WAIT_S)
            return 1
        if waited > START_WAIT_S + END_WAIT_S:
            out("RBWAIT: the run did not end in %d s" % (START_WAIT_S + END_WAIT_S))
            return 1
        time.sleep(POLL_S)


def mode_rbstop():
    st = load_state()
    unit = k0.show(RB_UNIT, ["ActiveState", "UnitFileState", "MainPID"])
    timer = k0.show(RB_TIMER, ["ActiveState", "UnitFileState"])
    arch = k0.show(RB_ARCHIVE, ["ActiveState", "Result", "ExecMainStatus"])
    ok, bad = stop_reading(unit, timer)
    out("%s %s; %s %s; %s %s" % (RB_UNIT, json.dumps(unit, sort_keys=True), RB_TIMER, json.dumps(timer, sort_keys=True),
                                 RB_ARCHIVE, json.dumps(arch, sort_keys=True)))
    st["rbstop"] = {"unit": unit, "timer": timer, "archive": arch, "pass": ok, "at": utc(time.time())}
    save_state(st)
    if not ok:
        out("G-RBSTOP FAIL: %s" % bad)
        return 1
    out("G-RBSTOP PASS: the reward book and its archive's timer inactive and disabled; the archive's last run %s, "
        "exit status %s" % (arch.get("Result"), arch.get("ExecMainStatus")))
    return 0


# ---- modes -----------------------------------------------------------------------------------------------------


def mode_probe():
    """G-PROBE: one live request per Polymarket endpoint the run reads, of markets read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed; a V2 market's fills carry its own tokens."""
    k0.floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys, tokens in PROBES:
        url = url or k0.listing_url(VENUE, k0.R0, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        extra = ""
        if tokens is not None:
            rows = doc.get("data") or []
            good = sum(1 for x in rows if x.get("condition_id") == V2_PROBE_CID and x.get("outcome_index") in (0, 1)
                       and str(x.get("token_id")) == tokens[x["outcome_index"]])
            extra = "; fills %d, each its outcome's token %d" % (len(rows), good)
            missing += [] if rows and good == len(rows) else ["the V2 market's tokens"]
        out("%-14s GET %s -> 200, %d bytes, sha256 %s, keys %s%s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8], extra,
            " MISSING %s" % missing if missing else ""))
        ok += not missing
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def mode_fetch():
    """TZ-56a's and TZ-57's published inputs from their Releases, each by its size and SHA-256, the two kept listings
    indexed for TZ-56a's Sink; nothing is fetched twice."""
    k0.floor_check()
    st = load_state()
    stopped_first(st)
    os.makedirs(REH, exist_ok=True)
    rec = {}
    for tag, asset, nbytes, sha in FETCH:
        dest = os.path.join(REH, asset)
        if os.path.exists(dest) and sha256_file(dest) == sha:
            out("held %s %d bytes sha256 %s" % (dest, nbytes, sha))
        else:
            download(tag, asset, dest, nbytes, sha)
            out("fetched %s of %s to %s: %d bytes sha256 %s" % (asset, tag, dest, nbytes, sha))
        if "-raw-frame-" in asset:
            out("indexed %s: %d kept replies" % (dest, write_index(dest)))
        rec[asset] = sha
    st["fetch"] = {"files": rec, "at": utc(time.time())}
    save_state(st)
    out("FETCH PASS: %d of %d assets of %s and %s by size and SHA-256" % (len(rec), len(FETCH), TAG56, TAG57))


def stopped_first(st):
    """No large write before G-RBSTOP passed: this run's floors are derived on the reward book stopped (TZ-60 0.4)."""
    assert st.get("rbstop", {}).get("pass") is True, "BLOCKED: G-RBSTOP has not passed"


def fetched_as_recorded(st):
    for _tag, asset, _n, sha in FETCH:
        assert sha256_file(os.path.join(REH, asset)) == sha == st["fetch"]["files"][asset], \
            "BLOCKED: %s is not as fetch recorded it" % asset


def segment_ys():
    """The two looks' members' money, each from its published frame and draws: (ys, frame SHA-256, draws SHA-256)
    by look, in TZ-56a's then TZ-57's order."""
    return [member_ys(os.path.join(REH, f), os.path.join(REH, d)) for _n, f, d, _hf, _hd in SEGMENTS]


def rehearsal_figures():
    """The fourteen figures G-REHEARSAL compares, no request: the sequence of 10,000 from the two looks' published
    frames and draws against their published scores, and both frame rules on the two published listings against
    TZ-57's and TZ-56a's reports and the Architect's reference."""
    st = load_state()
    fetched_as_recorded(st)
    got, want, alike = {}, {}, []
    for name, asset, days, cb in LISTINGS:
        figs, v1, same = class_counts(os.path.join(REH, asset), days, cb)
        tag = "57" if name.startswith("TZ-57") else "12"
        for r in ("k0", "tz60"):
            got["class_%s_%s" % (tag, r)] = figs[r]
            want["class_%s_%s" % (tag, r)] = CLASS_WANT[(name, r)]
        alike.append((name, v1, same))
    got["v1_alike"] = [[n, v1, same] for n, v1, same in alike]
    want["v1_alike"] = [[n, V1_LISTED[n], V1_LISTED[n]] for n, _v, _s in alike]
    (y56, f56, d56), (y57, f57, d57) = segment_ys()
    with open(os.path.join(REH, "tz56a-score.json"), "rb") as fh:
        pub56 = json.loads(fh.read())[VENUE]
    with open(os.path.join(REH, "tz57-score.json"), "rb") as fh:
        pub57 = json.loads(fh.read())
    x56 = [k0.x_of(y) for y in y56]
    x57 = [k0.x_of(y) for y in y57]
    s56, s57 = capitals(x56), capitals(x56 + x57)
    t56 = (format(s56[0], "f"), format(s56[1], "f"))
    t57 = (format(s57[0], "f"), format(s57[1], "f"))
    got.update({"56a_frame": f56, "56a_draws": d56, "56a_members": len(y56),
                "56a_capitals": t56 == (pub56["log_capital_earn"], pub56["log_capital_no_earn"]) ==
                tuple(pub57["start"]),
                "57_frame": f57, "57_draws": d57, "57_members": len(y57),
                "57_capitals": t57 == (pub57["log_capital_earn"], pub57["log_capital_no_earn"]) and
                pub57["members"] == [NEED_SEG, NEED_SEG],
                "57_means": (mean_text(y56 + y57), mean_text(y57)) == (pub57["mean_y_all"], pub57["mean_y_new"])})
    want.update({"56a_frame": SEGMENTS[0][3], "56a_draws": SEGMENTS[0][4], "56a_members": NEED_SEG,
                 "56a_capitals": True, "57_frame": SEGMENTS[1][3], "57_draws": SEGMENTS[1][4], "57_members": NEED_SEG,
                 "57_capitals": True, "57_means": True})
    return got, want, t57, t56


def mode_rehearse():
    """G-REHEARSAL: the two looks' published reading, rebuilt member for member from their published frames and
    draws, and both frame rules on their published listings; the start of the third look's capitals with them."""
    k0.floor_check()
    st = load_state()
    got, want, t57, t56 = rehearsal_figures()
    equal = 0
    for k in REH_FIGURES:
        same = got[k] == want[k]
        equal += same
        out("G-REHEARSAL %-14s %s, required %s: %s" % (k, got[k], want[k], "equal" if same else "DIFFERENT"))
    out("the capitals at TZ-56a's 5,000th member: EARN %s, NO EARN %s; at the 10,000th, TZ-57's last: EARN %s, "
        "NO EARN %s" % (c6(k0.D(t56[0])), c6(k0.D(t56[1])), c6(k0.D(t57[0])), c6(k0.D(t57[1]))))
    assert equal == len(REH_FIGURES), "BLOCKED: G-REHEARSAL %d of %d" % (equal, len(REH_FIGURES))
    st["rehearse"] = {"start": list(t57), "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal to the published readings, reports and reference" % (
        equal, len(REH_FIGURES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: Polymarket's frame over the four days under this file's rule, every reply kept; resumes from its kept
    replies."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    stopped_first(st)
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, "frame-polymarket.jsonl")
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz")), net)
    t0 = time.monotonic()
    with rule("tz60"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d groups; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the four days holds rows")


def mode_draw():
    """G-SET: the draws to NEED members, every reply kept; resumes from its kept replies."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    fpath = os.path.join(RUN, "frame-polymarket.jsonl")
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-polymarket.jsonl.gz")), net)
    t0 = time.monotonic()
    sm = k0.run_draws(VENUE, fpath, DAYS, src, SALT, NEED, DRAWS_MAX, os.path.join(RUN, "draws-polymarket.jsonl"))
    out("polymarket draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, %d new, "
        "%.0f s; retries %s" % (sm["draws"], sm["members"], sm["markets"], sm["reasons"], src.i, src.kept, src.live,
                                time.monotonic() - t0, dict(net.retries)))
    assert sm["members"] == NEED, "BLOCKED: G-SET: %d members in %d draws, %d needed" % (sm["members"], sm["draws"],
                                                                                         NEED)
    st["draw"] = {"draws": sm["draws"], "members": sm["members"], "sha256": sm["sha256"], "digest": sm["digest"],
                  "at": utc(time.time())}
    save_state(st)
    out("G-SET PASS: %d members" % NEED)


def mode_redraw():
    """DETERMINISM: the frame and the draws again from the kept replies alone, no request, each byte for byte; each
    rebuilt file removed once equal to the one frame and draw wrote, which stays."""
    st = load_state()
    os.makedirs(REDRAW, exist_ok=True)
    fb, db = os.path.join(REDRAW, "frame-polymarket.jsonl"), os.path.join(REDRAW, "draws-polymarket.jsonl")
    with rule("tz60"):
        k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"))), fb,
                       CLOSED_BY)
    k0.run_draws(VENUE, fb, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"))), SALT, NEED,
                 DRAWS_MAX, db)
    ok = 0
    for a, b, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), db, st["draw"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    for b in (fb, db):
        os.remove(b)
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte; the rebuilt copies removed")


def label_gate(st):
    """No label of the set is read before its frame and draws are on disk under their recorded SHA-256, the two looks'
    inputs under theirs, and this file's commit is on origin (TZ-60 section 2 item 8)."""
    for path, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), st["draw"]["sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    fetched_as_recorded(st)
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frame and draws as recorded, the two looks' inputs as fetched; HEAD %s on origin; this file %s, "
        "committed" % (head, mine))


def member_versions(raw_frame_path, ids):
    """The `version` of each id's document at its first listing in a kept listing; the ids alone are kept."""
    found = {}
    for _url, body in k0.Sink(raw_frame_path).records():
        for m in k0.jloads(body)["markets"]:
            mid = m["conditionId"]
            if mid in ids and mid not in found:
                found[mid] = str(m.get("version"))
    assert set(found) == set(ids), "versions missing for %d ids" % len(set(ids) - set(found))
    return found


def by_version(draws_path, ys, versions):
    """Barred: the new members' count and mean money after the fee by their document's version. Pure but for the
    draws file."""
    mem = []
    with open(draws_path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r["id"])
    assert len(mem) == len(ys), "members %d and money %d" % (len(mem), len(ys))
    cells = collections.defaultdict(list)
    for mid, y in zip(mem, ys):
        cells[versions[mid]].append(y)
    return {v: [len(c), k0.dec(sum(c, Fr(0)) / len(c))] for v, c in sorted(cells.items())}


def score_doc():
    """The third look: TZ-56a's 5,000 members' x, TZ-57's 5,000 and the new 5,000, in draw order, one sequence; both
    capitals over it and the reading at its end. Beside it, barred: the new members' own figures by TZ-56a's
    score_venue, and by the version of their documents."""
    (y56, _f, _d), (y57, _f2, _d2) = segment_ys()
    fpath, dpath = os.path.join(RUN, "frame-polymarket.jsonl"), os.path.join(RUN, "draws-polymarket.jsonl")
    y60, _f3, _d3 = member_ys(fpath, dpath)
    assert (len(y56), len(y57), len(y60)) == (NEED_SEG, NEED_SEG, NEED), "members %d, %d and %d" % (
        len(y56), len(y57), len(y60))
    xs = [k0.x_of(y) for y in y56 + y57 + y60]
    s10 = capitals(xs[:2 * NEED_SEG])
    lk_e, lk_n = capitals(xs)
    new = k0.score_venue(VENUE, fpath, dpath)
    mem_ids = set()
    with open(dpath, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem_ids.add(r["id"])
    vers = member_versions(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"), mem_ids)
    return {"members": [len(y56), len(y57), len(y60)],
            "start": [format(s10[0], "f"), format(s10[1], "f")],
            "log_capital_earn": format(lk_e, "f"), "log_capital_no_earn": format(lk_n, "f"),
            "threshold": format(k0.threshold(), "f"), "reading": k0.reading(lk_e, lk_n),
            "mean_y_new": mean_text(y60), "mean_y_all": mean_text(y56 + y57 + y60),
            "new_alone_barred": new, "by_version_barred": by_version(dpath, y60, vers)}


def mode_score():
    st = load_state()
    label_gate(st)
    doc = score_doc()
    assert doc["start"] == st["rehearse"]["start"], "BLOCKED: the start is not rehearse's"
    new = doc["new_alone_barred"]
    out("the third look's %d new members of %d draws: mean money a share after the fee %s (before it %s, the fee %s)"
        % (doc["members"][2], new["draws"], new["mean_y_12"], new["mean_gross_12"], new["mean_fee_12"]))
    out("the capitals at the 10,000th member, TZ-57's last: EARN %s, NO EARN %s" % (c6(k0.D(doc["start"][0])),
                                                                                c6(k0.D(doc["start"][1]))))
    out("the sequence of %d members: mean money a share after the fee %s; log capital EARN %s, NO EARN %s, threshold "
        "ln 400 = %s: %s" % (sum(doc["members"]), k0.dec(k0.fr_of(doc["mean_y_all"])),
                             c6(k0.D(doc["log_capital_earn"])), c6(k0.D(doc["log_capital_no_earn"])),
                             c6(k0.D(doc["threshold"])), doc["reading"]))
    out("barred, the new members alone: log capital EARN %s, NO EARN %s, %s; %s" % (
        c6(k0.D(new["log_capital_earn"])), c6(k0.D(new["log_capital_no_earn"])), new["reading"],
        json.dumps(new["barred"], sort_keys=True)))
    out("barred, the new members by their document's version: %s" % json.dumps(doc["by_version_barred"],
                                                                              sort_keys=True))
    write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("K0, the third look on Polymarket: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the four days' frame and draws gzipped, their kept replies and the score as
    they are. The two looks' inputs are their own Releases'. Pure."""
    return [("tz60-frame-polymarket.jsonl.gz", os.path.join(RUN, "frame-polymarket.jsonl"), "gzip"),
            ("tz60-draws-polymarket.jsonl.gz", os.path.join(RUN, "draws-polymarket.jsonl"), "gzip"),
            ("tz60-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"), "link"),
            ("tz60-raw-draw-polymarket.jsonl.gz", os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"), "link"),
            ("tz60-score.json", os.path.join(RUN, "score.json"), "link")]


def mode_pack():
    st = load_state()
    label_gate(st)
    commit = git("rev-parse", "HEAD")
    os.makedirs(RELEASE_DIR, exist_ok=True)
    assets = []
    for name, src, how in release_plan():
        dest = os.path.join(RELEASE_DIR, name)
        if how == "gzip":
            k0.gz_file_once(src, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assert os.path.samefile(dest, src) if how == "link" else True, "%s is not %s" % (dest, src)
        size, sha = os.path.getsize(dest), sha256_file(dest)
        assert size < 2147483648, "%s is over 2 GiB" % name
        assets.append({"asset": name, "bytes": size, "sha256": sha})
        out("asset %-40s %11d bytes sha256 %s" % (name, size, sha))
    doc = {"tag": TAG, "commit": commit, "repo": REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    notes = ("TZ-60 K0's third look on Polymarket, Protocol V2's markets included: the inputs of its reading - the "
             "frame of the markets ending 2026-11-27 to 2026-11-30, the draws and every venue reply they rest on, and "
             "the score, which continues the capitals of TZ-56a and TZ-57 (Releases %s and %s). Instrument "
             "research/tz60-k0-poly-third-look.py at %s, over research/tz56-k0-favourite.py. Every reply is one gzip "
             "member of one JSON line: url, bytes, sha256, body.\n" % (TAG56, TAG57, commit))
    write_once(RELEASE_NOTES, notes.encode("utf-8"))
    st["pack"] = {"set_sha256": sha256_file(RELEASE_SET), "commit": commit, "assets_n": len(assets),
                  "bytes_total": doc["bytes_total"]}
    save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit,
                                                                    st["pack"]["set_sha256"]))


def read_ledger(mode):
    """One line a mode that reads the venue or a label: this file's SHA-256 and the work tree's HEAD."""
    mine = sha256_file(os.path.join(HERE, PYFILE))
    head = git("rev-parse", "HEAD") if os.path.isdir(WT) else None
    rec = {"mode": mode, "at": utc(time.time()), "at_ns": time.time_ns(), "file_sha256": mine, "head": head}
    with open(LEDGER, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")
    out("read ledger: %s" % json.dumps(rec, sort_keys=True))


# ---- the self-test: TZ-56a's on this host, then this file's on literals and temporary trees -------------------------

ST_ROOT = WORK + "/selftest"


def _doc(cid, end, closed, prices, version="v1", slug=None, event="ev", series=None, tokens=("1", "2")):
    return {"conditionId": cid, "endDate": iso(end), "closedTime": closed, "version": version, "slug": slug,
            "outcomePrices": json.dumps(prices), "clobTokenIds": json.dumps(list(tokens)),
            "outcomes": json.dumps(["Up", "Down"]), "feesEnabled": True,
            "feeSchedule": {"exponent": 1, "rate": k0.D("0.01"), "takerOnly": True}, "feeType": "synthetic",
            "events": [{"slug": event, "series": [{"slug": series}] if series else []}]}


def mode_selftest():
    checks = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: %s" % what
        checks[0] += 1

    import datetime
    import shutil
    if os.path.exists(ST_ROOT):
        shutil.rmtree(ST_ROOT)
    os.makedirs(ST_ROOT)
    # TZ-56a's own checks, under this file's work tree and TZ-56a's own frame rule: its pass line read from its print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       k0.poly_class is K0_POLY_CLASS, "TZ-56a's 67 checks on this host, under its own frame rule, its tree removed")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, REDRAW, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz60" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 93, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       k0.DISK_FLOOR == DISK_FLOOR == 4361691000 and k0.DISK_GATE == DISK_GATE == 5661691000 and
       DISK_GATE - DISK_FLOOR == 1300000000, "the floors: the recorder's and a day of the consumer's, and the bound")
    # the instants, the days, the salt
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(DAYS == tuple(e(2026, 11, 27 + i) for i in range(4)) and DAYS[-1] + DAY == e(2026, 12, 1) and
       NOT_BEFORE == e(2026, 12, 2, 12) == CLOSED_BY, "the days and the instant")
    ok(DAYS57 == tuple(e(2026, 11, 22 + i) for i in range(5)) and CLOSED_BY57 == e(2026, 11, 28, 12) and
       DAYS[0] == DAYS57[-1] + DAY and k0.R0 == e(2026, 11, 12) and k0.REH_CLOSED_BY == e(2026, 11, 27),
       "the third look's days follow TZ-57's; the listings' days")
    for k, stage, n in ((0, 1, 1500), (17, 2, 33), (4999, 1, 977)):
        h = int.from_bytes(hashlib.sha256(("TZ-60-K0-POLY|polymarket|%d|%d" % (k, stage)).encode()).digest(), "big")
        ok(k0.uidx(SALT, VENUE, k, stage, n) == h % n, "the draw's index under this salt, k %d" % k)
    # the frame rule: the pilot by its names; v2 read by TZ-56a's other tests; the order of the reasons
    d0 = DAYS[0]
    in_day, closed = d0 + 3600, "2026-11-27 01:05:00+00"
    v1 = _doc("0x" + "a" * 64, in_day, closed, ["1", "0"], series="sol-up-or-down-5m")
    v2 = dict(v1, conditionId="0x" + "b" * 64, version="v2")
    ok(pilot({"slug": "polyv2zec-updown-5m-1"}) and pilot({"events": [{"slug": "polyv2sol-x"}]}) and
       pilot({"events": [{"slug": "e", "series": [{"slug": "polyv2-soak-bnb-up-or-down-5m"}]}]}) and
       pilot(dict(v1, slug="polyv2zec-updown-5m-1", events=[{"slug": "polyv2zec-updown-5m-1",
                                                              "series": [{"slug": "zec-up-or-down-5m"}]}])) and
       not pilot(v1) and not pilot({"slug": "zec-polyv2"}) and not pilot({}) and not pilot({"events": "x"}),
       "the pilot by its market's, event's or series' slug alone, ZEC's real series name beside its polyv2 slugs")
    r1, r2 = poly_class60(v1, DAYS, CLOSED_BY), poly_class60(v2, DAYS, CLOSED_BY)
    ok(r1 == K0_POLY_CLASS(v1, DAYS, CLOSED_BY) and r1[1] is None and r2[1] is None and
       r2[0] == dict(r1[0], id=v2["conditionId"]) and K0_POLY_CLASS(v2, DAYS, CLOSED_BY) == (None, "version"),
       "a v2 document becomes the row TZ-56a's code builds; a v1 document's class is TZ-56a's")
    ok(poly_class60(dict(v1, version="v3"), DAYS, CLOSED_BY) == (None, "version") and
       poly_class60({k: v for k, v in v1.items() if k != "version"}, DAYS, CLOSED_BY) == (None, "version"),
       "any other version is counted out as TZ-56a counts it")
    pv2 = dict(v2, slug="polyv2sol-updown-5m-1")
    late = dict(pv2, closedTime="2026-12-02 12:00:01+00")
    out_pilot = dict(pv2, endDate=iso(d0 - DAY))
    ok(poly_class60(pv2, DAYS, CLOSED_BY) == (None, "pilot") and poly_class60(late, DAYS, CLOSED_BY) == (None, "late")
       and poly_class60(out_pilot, DAYS, CLOSED_BY) == (None, "pilot") and
       poly_class60(dict(v1, slug="polyv2x"), DAYS, CLOSED_BY) == (None, "pilot") and
       poly_class60(dict(v2, endDate=iso(d0 - DAY)), DAYS, CLOSED_BY) == (None, "outside") and
       poly_class60(dict(v2, outcomePrices='["0.5", "0.5"]'), DAYS, CLOSED_BY) == (None, "result"),
       "the order: late, version, pilot, then TZ-56a's outside, shape, result, close and event")
    # the switch: inside it TZ-56a's build_frame calls this file's rule, after it TZ-56a's own, whatever the exit
    with rule("tz60"):
        ok(k0.poly_class is poly_class60, "rule tz60 switches TZ-56a's poly_class")
    ok(k0.poly_class is K0_POLY_CLASS, "TZ-56a's own after the switch")
    try:
        with rule("tz60"):
            raise KeyError("x")
    except KeyError:
        pass
    ok(k0.poly_class is K0_POLY_CLASS, "TZ-56a's own after an exception inside the switch")
    # TZ-56a's build_frame on its synthetic world under each rule: its one v2 document a row under this file's
    k0.MODE[0] = "selftest"
    world = k0.synthetic_world()
    frames = {}
    for name in ("k0", "tz60"):
        root = os.path.join(ST_ROOT, "frame-" + name)
        os.makedirs(root)
        fp = os.path.join(root, "frame-polymarket.jsonl")
        with rule(name):
            frames[name] = k0.build_frame(VENUE, k0.ST_DAYS, k0.Source(k0.Sink(os.path.join(root, "rf.gz")),
                                                                      k0.FakeNet(world)), fp, k0.ST_CLOSED_BY)
    (rk, kk, why_k), (rt, kt, why_t) = frames["k0"][:3], frames["tz60"][:3]
    ok(why_k.get("version") == 1 and "version" not in why_t and rt == rk + 1 and
       {k: v for k, v in why_t.items()} == {k: v for k, v in why_k.items() if k != "version"},
       "TZ-56a's synthetic world: its one v2 document counted out by TZ-56a's rule, a row by this file's")
    # the reward book's stop: the band, the due instant, the run's outcome, G-RBSTOP
    s = e(2026, 12, 8, 10, 15)
    ok(band_reading(s + 10, "inactive")[0] and band_reading(s + 120, "failed")[0] and
       not band_reading(s + 9, "inactive")[0] and not band_reading(s + 121, "inactive")[0] and
       not band_reading(s + 30, "activating")[0] and not band_reading(e(2026, 12, 8, 0, 45) + 30, "inactive")[0] and
       not band_reading(e(2026, 12, 8, 21, 0) + 30, "inactive")[0] and
       not band_reading(e(2026, 12, 8, 6, 0) + 30, "inactive")[0] and
       band_reading(e(2026, 12, 8, 1, 0) + 30, "inactive")[0] and
       band_reading(e(2026, 12, 8, 20, 45) + 30, "inactive")[0], "the band")
    ok(due_of(s + 10) == s + 1000 and due_of(s + 210) == s + 1000 and due_of(s - 5) == s + 1000 and
       due_of(s - 6) == s - 900 + 1000, "the due instant: the last slot whose stream had opened, and 1,000 s")
    b = {"ExecMainStartTimestampMonotonic": "100", "ActiveState": "inactive"}
    ok(run_outcome(b, dict(b)) is None and
       run_outcome(b, {"ExecMainStartTimestampMonotonic": "200", "ActiveState": "activating"}) is None and
       run_outcome(b, {"ExecMainStartTimestampMonotonic": "200", "ActiveState": "inactive", "Result": "success",
                       "ExecMainStatus": "0"}) == 0 and
       run_outcome(b, {"ExecMainStartTimestampMonotonic": "200", "ActiveState": "failed", "Result": "exit-code",
                       "ExecMainStatus": "75"}) == 75 and
       run_outcome(b, {"ExecMainStartTimestampMonotonic": "200", "ActiveState": "failed", "Result": "exit-code",
                       "ExecMainStatus": "1"}) == 1 and
       run_outcome({"ExecMainStartTimestampMonotonic": "0"}, {"ExecMainStartTimestampMonotonic": "0",
                                                            "ActiveState": "inactive"}) is None,
       "the archive's run: not started, running, complete, deferred, halted")
    ok(stop_reading({"ActiveState": "inactive", "UnitFileState": "disabled"},
                    {"ActiveState": "inactive", "UnitFileState": "disabled"}) == (True, []) and
       stop_reading({"ActiveState": "failed", "UnitFileState": "disabled"},
                    {"ActiveState": "inactive", "UnitFileState": "disabled"})[0] and
       not stop_reading({"ActiveState": "active", "UnitFileState": "disabled"},
                        {"ActiveState": "inactive", "UnitFileState": "disabled"})[0] and
       not stop_reading({"ActiveState": "inactive", "UnitFileState": "enabled"},
                        {"ActiveState": "inactive", "UnitFileState": "disabled"})[0] and
       not stop_reading({"ActiveState": "inactive", "UnitFileState": "disabled"},
                        {"ActiveState": "active", "UnitFileState": "enabled"})[0], "G-RBSTOP")
    refused = []
    for st_ in ({}, {"rbstop": {"pass": False}}):
        try:
            stopped_first(st_)
        except AssertionError:
            refused.append(st_)
    ok(len(refused) == 2 and stopped_first({"rbstop": {"pass": True}}) is None,
       "no large write before G-RBSTOP passed")
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(policy("frame", "urllib.Request", (GAMMA + "/markets/keyset",)) is None and
       policy("draw", "urllib.Request", (DATA + "/v2/trades",)) is None and
       policy("frame", "urllib.Request", (k0.KALSHI + "/markets",)) is not None and
       policy("probe", "urllib.Request", (k0.KALSHI + "/exchange/status",)) is not None and
       policy("score", "urllib.Request", (GAMMA + "/markets",)) is not None and
       policy("rehearse", "urllib.Request", ("https://github.com/x",)) is not None and
       policy("fetch", "urllib.Request", ("https://github.com/x",)) is None and
       policy("fetch", "urllib.Request", ("https://api.github.com/x",)) is not None and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       all(policy(m, "urllib.Request", (DATA + "/x",)) is not None for m in ("band", "due", "rbwait", "rbstop")),
       "requests by mode")
    ok(policy("frame", "open", ("/var/lib/btc-rewardbook/runtime.jsonl", "r", 0)) is not None and
       policy("rbstop", "os.listdir", ("/var/lib/btc-rewardbook-archive",)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz57-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("due", "open", (RB_MARK, "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("rbstop", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None and
       policy("band", "subprocess.Popen", ("ssh", ["ssh"])) is not None, "processes")
    ok(sorted(K0_MODE) == sorted(["fingerprint", "number", "selftest", "still", "scratch", "band", "due", "rbwait",
                                  "rbstop", "probe", "fetch", "rehearse", "frame", "draw", "redraw", "score", "pack",
                                  "verify", "reclaim"]) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts), "TZ-56a's policy gives each mode its requests")
    ok(k0.policy("redraw", "urllib.Request", ("https://github.com/x",), WORK) is not None and
       k0.policy("still", "urllib.Request", (DATA + "/x",), WORK) is not None and
       k0.policy("score", "urllib.Request", (GAMMA + "/x",), WORK) is not None, "TZ-56a's policy refuses the rest")
    # the kept replies' index: equal to the one TZ-56a's Sink writes
    sk = k0.Sink(os.path.join(ST_ROOT, "s.jsonl.gz"))
    for i in range(7):
        sk.append(i, "https://gamma-api.polymarket.com/%d" % i, json.dumps({"i": i, "pad": "x" * (i * 9000)}).encode())
    ok(member_ends(sk.path, chunk=4096) == sk.lengths() == member_ends(sk.path), "member_ends equals Sink's index")
    os.remove(sk.index)
    ok(write_index(sk.path) == 7 and sk.lengths() == member_ends(sk.path), "write_index")
    src = k0.Source(k0.Sink(sk.path))
    ok(all(src.json("https://gamma-api.polymarket.com/%d" % i)["i"] == i for i in range(7)), "replayed by its index")
    with open(sk.path, "rb") as fh:
        whole = fh.read()
    with open(os.path.join(ST_ROOT, "cut.gz"), "wb") as fh:
        fh.write(whole[:-5])
    try:
        member_ends(os.path.join(ST_ROOT, "cut.gz"))
        ok(False, "a member cut short accepted")
    except AssertionError:
        ok(True, "a member cut short refused")
    # member_ys equals TZ-56a's score_venue on its synthetic world, gzipped or not; one sequence, in its order
    root = os.path.join(ST_ROOT, "world")
    os.makedirs(root)
    fpath, dpath = os.path.join(root, "frame-polymarket.jsonl"), os.path.join(root, "draws-polymarket.jsonl")
    k0.build_frame(VENUE, k0.ST_DAYS, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(world)), fpath,
                   k0.ST_CLOSED_BY)
    sm = k0.run_draws(VENUE, fpath, k0.ST_DAYS, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(world)),
                      "TZ-60-ST", 6, 400, dpath)
    ok(sm["members"] == 6, "six synthetic members")
    doc = k0.score_venue(VENUE, fpath, dpath)
    ys, hf, hd = member_ys(fpath, dpath)
    lk = capitals([k0.x_of(y) for y in ys])
    ok(len(ys) == 6 and (format(lk[0], "f"), format(lk[1], "f")) == (doc["log_capital_earn"],
                                                                    doc["log_capital_no_earn"]) and
       mean_text(ys) == doc["mean_y"] and hf == sha256_file(fpath) and hd == sha256_file(dpath),
       "member_ys's money, capitals and hashes are score_venue's and the files'")
    for p in (fpath, dpath):
        k0.gz_file_once(p, p + ".gz")
    ok(member_ys(fpath + ".gz", dpath + ".gz") == (ys, hf, hd), "member_ys on the gzipped files: the same")
    xs = [k0.x_of(y) for y in ys]
    ok(capitals(xs[:4] + xs[4:]) == lk and capitals(xs[4:] + xs[:4]) != lk, "one sequence, in its order")
    vers = member_versions(os.path.join(root, "rf.gz"), {r["id"] for r in k0.read_draws(dpath) if r["reason"] is None})
    bv = by_version(dpath, ys, vers)
    ok(sum(c[0] for c in bv.values()) == 6 and set(bv) <= {"v1", "v2"}, "the members by their documents' version")
    # the two frame rules on a kept listing: the counts class_counts gives against build_frame's under each rule
    figs, v1n, same = class_counts(os.path.join(ST_ROOT, "frame-k0", "rf.gz"), k0.ST_DAYS, k0.ST_CLOSED_BY)
    ok(figs["k0"]["rows"] == rk and figs["k0"]["keys"] == kk and figs["k0"]["reasons"] == why_k and
       figs["tz60"]["rows"] == rt and figs["tz60"]["keys"] == kt and figs["tz60"]["reasons"] == why_t and
       figs["tz60"]["by_version"] == {"v1": rk, "v2": 1} and v1n == same > 0,
       "class_counts equals build_frame under each rule; every v1 document classified alike")
    # the Releases' assets this run reads, left to them by reclaim; the pack's plan; the figures; the number
    held = released_by(os.path.join(ST_ROOT, "no-verify.json"))
    ok(k0.released_by is released_by and len(held) == 8 and
       held["7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96"] ==
       "tz-57-k0-poly-inputs/tz57-raw-frame-polymarket.jsonl.gz" and
       held["2fdd7b013c48edd8e9e65861d247b57ab451bffbc02589b455a68b01865e7156"] ==
       "tz-56a-k0-inputs/tz56a-frame-polymarket.jsonl.gz", "the two looks' eight assets are left to their Releases")
    plan = release_plan()
    ok(len(plan) == 5 and len({p[0] for p in plan}) == 5 and all(p[0].startswith("tz60-") for p in plan) and
       all(k0._under(p[1], RUN) for p in plan), "the Release's five assets")
    ok(k0.number_reading(["CryptoTZ/TZ-60-k0-poly-third-look.md", "CryptoTZ/TZ-57-k0-poly-second-look.md"], OWN_TZ)[0]
       and not k0.number_reading(["CryptoTZ/TZ-60-k0-poly-third-look.md", "CryptoTZ/TZ-60-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-60-k0-poly-third-look.md", "CryptoReports/TZ-60-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 14 == len(set(REH_FIGURES)) and len(FETCH) == 8 and len(SEGMENTS) == 2 and
       len(LISTINGS) == 2 and len(CLASS_WANT) == 4 and len(PROBES) == 3 and
       all(CLASS_WANT[(n, r)]["listed"] == CLASS_WANT[(n, "k0")]["listed"] for n, _a, _d, _c in LISTINGS
           for r in ("k0", "tz60")) and
       all(CLASS_WANT[(n, "k0")]["rows"] + sum(CLASS_WANT[(n, "k0")]["reasons"].values()) ==
           CLASS_WANT[(n, "k0")]["listed"] == CLASS_WANT[(n, "tz60")]["rows"] +
           sum(CLASS_WANT[(n, "tz60")]["reasons"].values()) for n, _a, _d, _c in LISTINGS),
       "the rehearsal's figures, inputs, listings and probes; each listing's rows and reasons sum to its markets")
    shutil.rmtree(ST_ROOT)
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))


# ---- main ---------------------------------------------------------------------------------------------------------


def main(argv):
    if not argv:
        sys.exit("usage: %s MODE [ARG...]" % PYFILE)
    mode, rest = argv[0], argv[1:]
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode in K0_MODE, "unknown mode %r" % (argv,)
    MODE[0] = mode
    k0.MODE[0] = K0_MODE[mode]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "selftest": mode_selftest,
             "still": k0.mode_still, "band": mode_band, "due": mode_due, "rbwait": mode_rbwait,
             "rbstop": mode_rbstop, "probe": mode_probe, "fetch": mode_fetch, "rehearse": mode_rehearse,
             "frame": mode_frame, "draw": mode_draw, "redraw": mode_redraw, "score": mode_score, "pack": mode_pack,
             "verify": k0.mode_verify}
    rc = 0
    try:
        if mode in ("rehearse", "frame", "draw", "redraw", "score", "pack"):
            read_ledger(mode)
        if mode == "reclaim":
            k0.mode_reclaim(rest)
        elif mode == "scratch":
            assert len(rest) == 1, "scratch OWN"
            k0.mode_scratch(rest[0])
        else:
            assert not rest, "unknown mode %r" % (argv,)
            rc = table[mode]() or 0
    finally:    # printed on every exit, a BLOCK's and a failed assert's included
        out("malloc tuned: %s" % k0.MALLOC_TUNED)
        out("peak memory of this run: %d bytes" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024))
        out("opens, requests and processes refused: %d" % (len(REFUSED) + len(k0.REFUSED)))
    return rc


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (GuardError, k0.GuardError) as exc:
        sys.stderr.write("tz60: %s\n" % exc)
        sys.exit(1)
