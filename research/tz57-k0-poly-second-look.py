#!/usr/bin/env python3
"""TZ-57 - K0's second look on Polymarket: TZ-56a read Polymarket's favourite UNDECIDABLE, its EARN capital short of
400 at its 5,000th member. This file continues that capital and its NO EARN twin over 5,000 more members, drawn by
TZ-56a's own rule from Polymarket's CTF markets ending 2026-11-22 to 2026-11-26 and closed by 12:00 UTC on 2026-11-28,
and reads the whole sequence of 10,000 once, at its end. Every rule - the frame, the draw, a member's trades, the
money, the bets and the reading - is TZ-56a's, run from TZ-56a's committed instrument, research/tz56-k0-favourite.py,
loaded by its SHA-256 from this file's directory; this file writes none of them again.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-57 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per endpoint the run reads, through TZ-56a's request function (G-PROBE)
    fetch56       TZ-56a's Polymarket inputs from its Release tz-56a-k0-inputs, each asserted by its SHA-256
    rehearse      G-REHEARSAL: TZ-56a's Polymarket frame, draws and reading rebuilt from them, no request
    frame         Polymarket's frame over the five days, every reply kept (G-FRAME)
    draw          its draws to 5,000 members, every reply kept (G-SET)
    redraw        the frame and the draws again from the kept replies alone, byte for byte (DETERMINISM)
    score         the second look's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-57 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, frame and draw alone;
github.com and its download hosts in fetch56, and api.github.com, github.com and its download hosts in verify, both
anonymously; git against origin. Two audit hooks - TZ-56a's, installed when its file is loaded, and this file's - each
refuse every open, listing, request and process TZ-57 section 2 does not give the running mode. It writes under
/root/tz57-work/ and, in reclaim, new files in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the
mode held. Exit 1: an assert failed, and its message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-57-k0-poly-second-look.md. The TZ is the specification.
"""

import collections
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
    sys.stderr.write("tz57: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz57-k0-poly-second-look.py"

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

# ---- this TZ's constants: none of them is measured by this run --------------------------------------------------------

MAP_REVISION = "2026-11-28-b"
MAP_ROWS = {"frozen": 72, "tracked": 2, "reported": 1}
NUMBER = "TZ-57-"
OWN_TZ = "CryptoTZ/TZ-57-k0-poly-second-look.md"
VENUE = "polymarket"
DAY = k0.DAY
V0 = 1795305600              # 2026-11-22 00:00:00 UTC, the second look's first day
DAYS = tuple(V0 + i * DAY for i in range(5))    # 2026-11-22 ... 2026-11-26; 2026-11-27 00:00:00 UTC ends them
NOT_BEFORE = 1795867200      # 2026-11-28 12:00:00 UTC: 36 h after the last day ends, as TZ-56a's instant
CLOSED_BY = NOT_BEFORE       # a market of the set closed after this instant is late, not a row
SALT = "TZ-57-K0-POLY"
NEED = 5000                  # new members
DRAWS_MAX = 40000            # draws considered at most before G-SET is BLOCKED: TZ-56a's for Polymarket

# TZ-56a's Polymarket set, rebuilt by rehearse from its Release and continued by score (TZ-56a's report)
DAYS56 = k0.DAYS
CLOSED_BY56 = k0.CLOSED_BY
SALT56 = k0.SALT
NEED56 = k0.NEED
DRAWS_MAX56 = k0.DRAWS_MAX[VENUE]
TAG56 = "tz-56a-k0-inputs"
FETCH56 = (("tz56a-raw-frame-polymarket.jsonl.gz", "raw-frame-polymarket.jsonl.gz", 91082077,
            "ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602"),
           ("tz56a-raw-draw-polymarket.jsonl.gz", "raw-draw-polymarket.jsonl.gz", 57035038,
            "b005ddd4c30682d6ef46a85392202c37c76bcf8ac5a00e4551c8fef9dd33a04c"),
           ("tz56a-score.json", "tz56a-score.json", 4329,
            "ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e"))
REH_WANT = {"rows": 140287, "keys": 1972, "reasons": {"late": 458, "outside": 6633, "result": 485, "version": 11894},
            "draws": 14707, "members": 5000,
            "digest": "da78edc99b5bfbbe6ca84491fccdde38f79b83f9174977528ee3805ea66d6596",
            "frame_sha256": "158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320",
            "draws_sha256": "6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8"}
REH_FIGURES = ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256", "score",
               "start")

UA = "btc-5m-twap-tz57"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
DL_URL = "https://github.com/" + REPO + "/releases/download/%s/%s"
TAG = "tz-57-k0-poly-inputs"

WORK = "/root/tz57-work"
WT = WORK + "/wt"
STATE = WORK + "/state.json"
LEDGER = WORK + "/read-ledger.jsonl"
RUN = WORK + "/run"
REH = WORK + "/rehearsal"
REDRAW = WORK + "/redraw"
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
PRIMARY = k0.PRIMARY
FORENSICS = k0.FORENSICS
BRANCH = "tz-57-k0-poly-second-look"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = k0.DISK_FLOOR   # 7,400,000,000: the reward book's STREAM_FLOOR and one slot of its streams more
DISK_GATE = k0.DISK_GATE     # 8,700,000,000 free bytes at a mode's start: TZ-56a's gate, above this run's bound

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", REDRAW), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0")):
    setattr(k0, _name, _value)

# ---- this file's audit hook: TZ-57 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
K0_MODE = {"fingerprint": "fingerprint", "number": "number", "selftest": "selftest", "still": "still",
           "scratch": "scratch", "probe": "probe", "fetch56": "verify", "rehearse": "redraw", "frame": "frame",
           "draw": "draw", "redraw": "redraw", "score": "score", "pack": "pack", "verify": "verify",
           "reclaim": "reclaim"}
NET = {"probe": VENUE_HOSTS, "frame": VENUE_HOSTS, "draw": VENUE_HOSTS, "fetch56": GH_DOWNLOAD_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-57 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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
    the three of TZ-56a's that fetch56 read by their SHA-256 - each left to its Release by reclaim (CANON hard
    rule 15)."""
    got = _k0_released_by(path)
    got.update({sha: "%s/%s" % (TAG56, asset) for asset, _name, _n, sha in FETCH56})
    return got


k0.released_by = released_by

out, utc, iso = k0.out, k0.utc, k0.iso
sha256_file, sha256_bytes = k0.sha256_file, k0.sha256_bytes
write_once, load_state, save_state = k0.write_once, k0.load_state, k0.save_state


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the kept replies TZ-56a published: their gzip members, indexed for TZ-56a's Sink ------------------------------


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


def download(asset, dest, nbytes, sha, tag=TAG56):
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


# ---- the members' x in draw order, by TZ-56a's money (TZ-57 section 1) --------------------------------------------


def member_xs(frame_path, draws_path):
    """Every member's x = (y + 1) / (6/5) in draw order, y its money after the fee - TZ-56a's `money` and `x_of` on
    TZ-56a's draws file and the labels of its frame; a market drawn twice counts twice. The same loop as TZ-56a's
    `score_venue`, which the self-test asserts."""
    mem = []
    with open(draws_path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r)
    labels = k0.frame_labels(frame_path, {r["id"] for r in mem})
    xs = []
    for r in mem:
        a, kappa = k0.agg_of(r["agg"]), k0.fr_of(r["kappa"])
        xs.append(k0.x_of(k0.money(a, labels[r["id"]] == "A", kappa)))
    return xs


def capitals(xs):
    """The two log capitals over a sequence, TZ-56a's bets and constants: (EARN, NO EARN)."""
    return (k0.bet_log(xs, k0.M0, k0.D_E, k0.CAP_E, True), k0.bet_log(xs, k0.M1, k0.D_N, k0.CAP_N, False))


def c6(lk):
    return k0.dec(Fr(lk), 6)


# ---- modes ------------------------------------------------------------------------------------------------------------

PROBES = (("gamma keyset", None, ("markets",)),
          ("data trades", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", "0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf"),
               ("taker_only", "true"), ("limit", 5)]), ("data", "pagination")))


def mode_probe():
    """G-PROBE: one live request per Polymarket endpoint the run reads, of 2026-11-12, read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed."""
    k0.floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, k0.R0, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-12s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def mode_fetch56():
    """TZ-56a's Polymarket inputs from its Release, each by its size and SHA-256, its kept replies indexed for
    TZ-56a's Sink; nothing is fetched twice."""
    k0.floor_check()
    st = load_state()
    os.makedirs(REH, exist_ok=True)
    rec = {}
    for asset, name, nbytes, sha in FETCH56:
        dest = os.path.join(REH, name)
        if os.path.exists(dest) and sha256_file(dest) == sha:
            out("held %s %d bytes sha256 %s" % (dest, nbytes, sha))
        else:
            download(asset, dest, nbytes, sha)
            out("fetched %s of %s to %s: %d bytes sha256 %s" % (asset, TAG56, dest, nbytes, sha))
        if name.endswith(".jsonl.gz"):
            n = write_index(dest)
            out("indexed %s: %d kept replies" % (dest, n))
        rec[name] = sha
    st["fetch56"] = {"files": rec, "at": utc(time.time())}
    save_state(st)
    out("FETCH56 PASS: %d of %d assets of %s by size and SHA-256" % (len(rec), len(FETCH56), TAG56))


def rehearsal_figures():
    """TZ-56a's Polymarket frame, draws and reading rebuilt under rehearsal/ from its kept replies, no request; the
    ten figures G-REHEARSAL compares."""
    st = load_state()
    for _a, name, _n, sha in FETCH56:
        assert sha256_file(os.path.join(REH, name)) == sha == st["fetch56"]["files"][name], \
            "BLOCKED: %s is not as fetch56 recorded it" % name
    sm = k0.venue_phase(VENUE, DAYS56, REH, SALT56, NEED56, DRAWS_MAX56, False, "rehearsal", CLOSED_BY56)
    fpath, dpath = os.path.join(REH, "frame-polymarket.jsonl"), os.path.join(REH, "draws-polymarket.jsonl")
    with open(os.path.join(REH, "tz56a-score.json"), "rb") as fh:
        published = json.loads(fh.read())[VENUE]
    doc = json.loads(json.dumps(k0.score_venue(VENUE, fpath, dpath), sort_keys=True))
    lk_e, lk_n = capitals(member_xs(fpath, dpath))
    got = {k: sm[k] for k in ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256",
                              "draws_sha256")}
    got["score"] = doc == published
    got["start"] = (format(lk_e, "f"), format(lk_n, "f")) == (published["log_capital_earn"],
                                                            published["log_capital_no_earn"])
    want = dict(REH_WANT, score=True, start=True)
    return got, want, (lk_e, lk_n), published


def mode_rehearse():
    """G-REHEARSAL: TZ-56a's published Polymarket reading, rebuilt from its own kept replies by its own code under
    this file's paths - every figure equal to TZ-56a's, and the start of the second look's capitals with them."""
    k0.floor_check()
    st = load_state()
    got, want, (lk_e, lk_n), published = rehearsal_figures()
    equal = 0
    for k in REH_FIGURES:
        same = got[k] == want[k]
        equal += same
        out("G-REHEARSAL %-12s %s, TZ-56a's %s: %s" % (k, got[k], want[k], "equal" if same else "DIFFERENT"))
    out("TZ-56a's Polymarket capitals at its 5,000th member: EARN %s, NO EARN %s (its score.json: %s, %s)" % (
        c6(lk_e), c6(lk_n), published["log_capital_earn"][:12], published["log_capital_no_earn"][:12]))
    assert equal == len(REH_FIGURES), "BLOCKED: G-REHEARSAL %d of %d" % (equal, len(REH_FIGURES))
    st["rehearse"] = {"frame_sha256": got["frame_sha256"], "draws_sha256": got["draws_sha256"],
                      "start": [format(lk_e, "f"), format(lk_n, "f")], "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal to TZ-56a's published Polymarket reading" % (equal,
                                                                                            len(REH_FIGURES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: Polymarket's frame over the five days, every reply kept; resumes from its kept replies."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, "frame-polymarket.jsonl")
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz")), net)
    t0 = time.monotonic()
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
    out("G-FRAME PASS: every one of the five days holds rows")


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
    """DETERMINISM: the frame and the draws again from the kept replies alone, no request, each byte for byte."""
    st = load_state()
    os.makedirs(REDRAW, exist_ok=True)
    fb, db = os.path.join(REDRAW, "frame-polymarket.jsonl"), os.path.join(REDRAW, "draws-polymarket.jsonl")
    k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"))), fb, CLOSED_BY)
    k0.run_draws(VENUE, fb, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"))), SALT, NEED,
                 DRAWS_MAX, db)
    ok = 0
    for a, b, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), db, st["draw"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte")


def label_gate(st):
    """No label of the set is read before its frame and draws are on disk under their recorded SHA-256, TZ-56a's
    rebuilt files under theirs, and this file's commit is on origin (TZ-57 section 2 item 8)."""
    for path, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), st["draw"]["sha256"]),
                       (os.path.join(REH, "frame-polymarket.jsonl"), REH_WANT["frame_sha256"]),
                       (os.path.join(REH, "draws-polymarket.jsonl"), REH_WANT["draws_sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frames and draws as recorded; HEAD %s on origin; this file %s, committed" % (head, mine))


def score_doc():
    """The second look: TZ-56a's 5,000 members' x, then the new 5,000's, in draw order, one sequence; both capitals
    over it and the reading at its end. Beside it, barred: the new members' own figures by TZ-56a's score_venue."""
    xs56 = member_xs(os.path.join(REH, "frame-polymarket.jsonl"), os.path.join(REH, "draws-polymarket.jsonl"))
    xs57 = member_xs(os.path.join(RUN, "frame-polymarket.jsonl"), os.path.join(RUN, "draws-polymarket.jsonl"))
    assert len(xs56) == NEED56 and len(xs57) == NEED, "members %d and %d" % (len(xs56), len(xs57))
    s56 = capitals(xs56)
    lk_e, lk_n = capitals(xs56 + xs57)
    new = k0.score_venue(VENUE, os.path.join(RUN, "frame-polymarket.jsonl"), os.path.join(RUN, "draws-polymarket.jsonl"))
    y = lambda x: x * Fr(6, 5) - 1
    return {"members": [len(xs56), len(xs57)],
            "start": [format(s56[0], "f"), format(s56[1], "f")],
            "log_capital_earn": format(lk_e, "f"), "log_capital_no_earn": format(lk_n, "f"),
            "threshold": format(k0.threshold(), "f"), "reading": k0.reading(lk_e, lk_n),
            "mean_y_new": k0.fr_text(sum((y(x) for x in xs57), Fr(0)) / len(xs57)),
            "mean_y_all": k0.fr_text(sum((y(x) for x in xs56 + xs57), Fr(0)) / (len(xs56) + len(xs57))),
            "new_alone_barred": new}


def mode_score():
    st = load_state()
    label_gate(st)
    doc = score_doc()
    assert doc["start"] == st["rehearse"]["start"], "BLOCKED: the start is not rehearse's"
    new = doc["new_alone_barred"]
    out("the second look's %d new members of %d draws: mean money a share after the fee %s (before it %s, the fee %s)"
        % (doc["members"][1], new["draws"], new["mean_y_12"], new["mean_gross_12"], new["mean_fee_12"]))
    out("TZ-56a's capitals at its 5,000th member: EARN %s, NO EARN %s" % (c6(k0.D(doc["start"][0])),
                                                                          c6(k0.D(doc["start"][1]))))
    out("the sequence of %d members: mean money a share after the fee %s; log capital EARN %s, NO EARN %s, threshold "
        "ln 400 = %s: %s" % (sum(doc["members"]), k0.dec(k0.fr_of(doc["mean_y_all"])), c6(k0.D(doc["log_capital_earn"])),
                             c6(k0.D(doc["log_capital_no_earn"])), c6(k0.D(doc["threshold"])), doc["reading"]))
    out("barred, the new members alone: log capital EARN %s, NO EARN %s, %s; %s" % (
        c6(k0.D(new["log_capital_earn"])), c6(k0.D(new["log_capital_no_earn"])), new["reading"],
        json.dumps(new["barred"], sort_keys=True)))
    write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("K0, the second look on Polymarket: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the five days' frame and draws gzipped, their kept replies and the score as
    they are. TZ-56a's inputs are its own Release's. Pure."""
    return [("tz57-frame-polymarket.jsonl.gz", os.path.join(RUN, "frame-polymarket.jsonl"), "gzip"),
            ("tz57-draws-polymarket.jsonl.gz", os.path.join(RUN, "draws-polymarket.jsonl"), "gzip"),
            ("tz57-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"), "link"),
            ("tz57-raw-draw-polymarket.jsonl.gz", os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"), "link"),
            ("tz57-score.json", os.path.join(RUN, "score.json"), "link")]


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
    notes = ("TZ-57 K0's second look on Polymarket: the inputs of its reading - the frame of the markets ending "
             "2026-11-22 to 2026-11-26, the draws and every venue reply they rest on, and the score, which continues "
             "TZ-56a's Polymarket capitals (Release %s). Instrument research/tz57-k0-poly-second-look.py at %s, over "
             "research/tz56-k0-favourite.py. Every reply is one gzip member of one JSON line: url, bytes, sha256, "
             "body.\n" % (TAG56, commit))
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
    # TZ-56a's own checks, under this file's work tree: its pass line read from its own print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT),
       "TZ-56a's 67 checks on this host, its tree removed")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, REDRAW, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz57" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 75, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       DISK_GATE == 8700000000 and DISK_FLOOR == 7400000000, "the floors: TZ-56a's")
    # the instants, the days, the salt
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(DAYS == tuple(e(2026, 11, 22 + i) for i in range(5)) and NOT_BEFORE == e(2026, 11, 28, 12) == CLOSED_BY,
       "the days and the instant")
    ok(DAYS56 == tuple(e(2026, 11, 16 + i) for i in range(6)) and CLOSED_BY56 == e(2026, 11, 23, 12) and
       SALT56 == "TZ-56-K0" and NEED56 == 5000 and DRAWS_MAX56 == 40000, "TZ-56a's set")
    ok(not set(DAYS) & set(DAYS56) and DAYS[0] == DAYS56[-1] + DAY, "the second look's days follow TZ-56a's")
    for k, stage, n in ((0, 1, 1500), (17, 2, 33), (4999, 1, 977)):
        h = int.from_bytes(hashlib.sha256(("TZ-57-K0-POLY|polymarket|%d|%d" % (k, stage)).encode()).digest(), "big")
        ok(k0.uidx(SALT, VENUE, k, stage, n) == h % n, "the draw's index under this salt, k %d" % k)
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(policy("frame", "urllib.Request", (GAMMA + "/markets/keyset",)) is None and
       policy("draw", "urllib.Request", (DATA + "/v2/trades",)) is None and
       policy("frame", "urllib.Request", (k0.KALSHI + "/markets",)) is not None and
       policy("probe", "urllib.Request", (k0.KALSHI + "/exchange/status",)) is not None and
       policy("score", "urllib.Request", (GAMMA + "/markets",)) is not None and
       policy("fetch56", "urllib.Request", ("https://github.com/x",)) is None and
       policy("fetch56", "urllib.Request", ("https://api.github.com/x",)) is not None and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       policy("rehearse", "urllib.Request", ("https://github.com/x",)) is not None, "requests by mode")
    ok(policy("frame", "open", ("/var/lib/btc-rewardbook/x", "r", 0)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz56a-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(K0_MODE) == sorted(["fingerprint", "number", "selftest", "still", "scratch", "probe", "fetch56",
                                  "rehearse", "frame", "draw", "redraw", "score", "pack", "verify", "reclaim"]) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts), "TZ-56a's policy gives each mode its requests")
    ok(k0.policy("redraw", "urllib.Request", ("https://github.com/x",), WORK) is not None and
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
    # member_xs equals TZ-56a's score_venue on a synthetic world, and the continuation is one sequence
    k0.MODE[0] = "selftest"
    root = os.path.join(ST_ROOT, "world")
    os.makedirs(root)
    world = k0.synthetic_world()
    days = k0.ST_DAYS
    fpath, dpath = os.path.join(root, "frame-polymarket.jsonl"), os.path.join(root, "draws-polymarket.jsonl")
    k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(world)), fpath,
                   k0.ST_CLOSED_BY)
    sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(world)),
                      "TZ-57-ST", 6, 400, dpath)
    ok(sm["members"] == 6, "six synthetic members")
    doc = k0.score_venue(VENUE, fpath, dpath)
    xs = member_xs(fpath, dpath)
    lk = capitals(xs)
    ok(len(xs) == 6 and (format(lk[0], "f"), format(lk[1], "f")) == (doc["log_capital_earn"],
                                                                    doc["log_capital_no_earn"]),
       "member_xs's capitals are score_venue's")
    ok(k0.fr_text(sum((x * Fr(6, 5) - 1 for x in xs), Fr(0)) / 6) == doc["mean_y"], "member_xs's money is score_venue's")
    ok(capitals(xs[:4] + xs[4:]) == lk and capitals(xs[4:] + xs[:4]) != lk, "one sequence, in its order")
    held = released_by(os.path.join(ST_ROOT, "no-verify.json"))
    ok(k0.released_by is released_by and len(held) == 3 and
       held["ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602"] ==
       "tz-56a-k0-inputs/tz56a-raw-frame-polymarket.jsonl.gz", "TZ-56a's three assets are left to its Release")
    # the pack's plan and the number
    plan = release_plan()
    ok(len(plan) == 5 and len({p[0] for p in plan}) == 5 and all(p[0].startswith("tz57-") for p in plan) and
       all(k0._under(p[1], RUN) for p in plan), "the Release's five assets")
    ok(k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoTZ/TZ-56a-k0-favourite.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoTZ/TZ-57-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoReports/TZ-57-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(REH_FIGURES == ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256",
                       "score", "start") and len(FETCH56) == 3, "the rehearsal's figures and inputs")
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
             "still": k0.mode_still, "probe": mode_probe, "fetch56": mode_fetch56, "rehearse": mode_rehearse,
             "frame": mode_frame, "draw": mode_draw, "redraw": mode_redraw, "score": mode_score, "pack": mode_pack,
             "verify": k0.mode_verify}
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
            table[mode]()
    finally:    # printed on every exit, a BLOCK's and a failed assert's included
        out("malloc tuned: %s" % k0.MALLOC_TUNED)
        out("peak memory of this run: %d bytes" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024))
        out("opens, requests and processes refused: %d" % (len(REFUSED) + len(k0.REFUSED)))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (GuardError, k0.GuardError) as exc:
        sys.stderr.write("tz57: %s\n" % exc)
        sys.exit(1)
