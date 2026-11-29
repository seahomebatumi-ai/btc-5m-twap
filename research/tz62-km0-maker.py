#!/usr/bin/env python3
"""TZ-62 - KM0, the maker's side of the favourite on Kalshi. K0 read Kalshi EARN for the taker who buys the favourite at
a traded price in [0.80, 0.95) within the day before a market closes and holds it to settlement, after the taker's fee
(TZ-56a). This file asks the same of each such trade's other side: the maker whose resting bid for the favourite a
longshot's taker filled at a price in [0.80, 0.95), held to settlement - who pays no fee on a quadratic series - on
Kalshi's binary markets closing 2026-11-22 to 2026-11-28, five thousand members drawn by K0's own rule under a new salt
and read once by K0's two betting tests. Every rule but one - the frame, the draw, the hold, the band, a market's fee
terms, the money, the bets and the reading - is TZ-56a's, run from TZ-56a's committed instrument,
research/tz56-k0-favourite.py, loaded by its SHA-256 from this file's directory. This file's one rule is the side a
trade is counted on - the maker's, the side the taker did not acquire, at that side's price - and its one exclusion a
series whose makers pay a fee; the maker pays nothing, so a member's money is its gross.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-62 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Kalshi endpoint the run reads, through TZ-56a's request function (G-PROBE)
    fetch56       TZ-56a's Kalshi inputs from its Release tz-56a-k0-inputs, each asserted by its SHA-256
    rehearse      G-REHEARSAL: TZ-56a's Kalshi reading rebuilt from them, then the maker's rule over the same draws
    frame         Kalshi's frame over the seven days, every reply kept (G-FRAME)
    draw          its draws to 5,000 members under the maker's rule, every reply kept (G-SET)
    redraw        the frame and the draws again from the kept replies alone, byte for byte (DETERMINISM)
    score         KM0's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-62 section 9 (TZ-56a's code)

Its requests: api.elections.kalshi.com, anonymously, in probe, frame and draw alone; github.com and its download hosts
in fetch56, and api.github.com, github.com and its download hosts in verify, both anonymously; git against origin. Two
audit hooks - TZ-56a's, installed when its file is loaded, and this file's - each refuse every open, listing, request
and process TZ-62 section 2 does not give the running mode. It writes under /root/tz62-work/ and, in reclaim, new files
in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its
message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-62-km0-maker.md. The TZ is the specification.
"""

import collections
import contextlib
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
    sys.stderr.write("tz62: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz62-km0-maker.py"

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

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

MAP_REVISION = "2026-11-29-g"
MAP_ROWS = {"frozen": 77, "tracked": 2, "reported": 1}
NUMBER = "TZ-62-"
OWN_TZ = "CryptoTZ/TZ-62-km0-maker.md"
VENUE = "kalshi"
DAY = k0.DAY
V0 = 1795305600              # 2026-11-22 00:00:00 UTC, KM0's first day
DAYS = tuple(V0 + i * DAY for i in range(7))    # 2026-11-22 ... 2026-11-28; 2026-11-29 00:00:00 UTC ends them
NOT_BEFORE = 1795953600      # 2026-11-29 12:00:00 UTC: frame and draw wait for it, 12 h after the last day ends
SALT = "TZ-62-KM0"
NEED = 5000                  # members
DRAWS_MAX = k0.DRAWS_MAX[VENUE]     # 20,000: draws considered at most before G-SET is BLOCKED, TZ-56a's for Kalshi
MAKER_FEE_FREE = "quadratic"        # the one fee type under which Kalshi charges a maker nothing (its fee schedule)

# TZ-56a's Kalshi set, rebuilt by rehearse from its Release (TZ-56a's report), and the maker's rule over its draws
DAYS56 = k0.DAYS
CLOSED_BY56 = k0.CLOSED_BY
SALT56 = k0.SALT
NEED56 = k0.NEED
DRAWS_MAX56 = k0.DRAWS_MAX[VENUE]
TAG56 = "tz-56a-k0-inputs"
FETCH56 = (("tz56a-raw-frame-kalshi.jsonl.gz", "raw-frame-kalshi.jsonl.gz", 41042366,
            "bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389"),
           ("tz56a-raw-draw-kalshi.jsonl.gz", "raw-draw-kalshi.jsonl.gz", 108392880,
            "ae5317f2fd44a59731afa17fe90d33abfef35885378d344e2414b02a26871560"),
           ("tz56a-score.json", "tz56a-score.json", 4329,
            "ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e"))
REH_WANT = {"rows": 181682, "keys": 3909,
            "reasons": {"outside": 17313, "result": 3261, "status": 108, "volume": 438385},
            "draws": 7935, "members": 5000,
            "digest": "2b4647446004f68b223ab9533f00afbfc3f1e8efe9b9c22f66d6b6a99f97136a",
            "frame_sha256": "c2e97ad87b0c88434145d4c74d34259c8da209a2185b4d03c565dc19f7a200c8",
            "draws_sha256": "96943fd7ec919a01d2b3babe91f84e1ab8f08807d273c257908cdbeba3eb3812"}
REH_FIGURES = ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256", "score")
# the maker's rule over TZ-56a's 7,935 Kalshi draws - the very requests TZ-56a kept - by the Architect's own reference
MAKER_WANT = {"draws": 7935, "members": 4100, "reasons": {"None": 4100, "maker_fee": 150, "no_trade": 3685},
              "digest": "5edfe234ddec434f0cd90a9352cef3d977cf30f5a7720da9b11dae99eeef462b",
              "gross": ("12722793042923784011862228908001471069203623142879347271443125700776725914846437425744333022"
                        "27527617078226829650906831584794127263205283529605655892351290356209071561511787820714908101"
                        "55781224028938340063936779571004097686437119510142952749263852678929287075305124945232091665"
                        "855072426445165023141/8027815145738434003297962896256382404065877025042727810135475986637426"
                        "84171291231471229703140033801988439309812296391196033049994770032442227996780771850615930919"
                        "88381878998128303297382382195511299864950516429724138498558227686235605519961862545530239525"
                        "3264141987330280727548873627783480000000"),
              "capitals": ("38.233901", "-55.260979")}
MAKER_FIGURES = ("draws", "members", "reasons", "digest", "gross", "capitals")

UA = "btc-5m-twap-tz62"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
KALSHI = k0.KALSHI
VENUE_HOSTS = ("api.elections.kalshi.com",)
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
DL_URL = "https://github.com/" + REPO + "/releases/download/%s/%s"
TAG = "tz-62-km0-inputs"

WORK = "/root/tz62-work"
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
BRANCH = "tz-62-km0-maker"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = k0.DISK_FLOOR   # 7,400,000,000: the reward book's STREAM_FLOOR and one slot of its streams more
DISK_GATE = 8200000000       # free bytes at a mode's start: DISK_FLOOR and this run's bound, 800,000,000 (TZ-62 0.4)
K0_DISK_GATE = k0.DISK_GATE  # 8,700,000,000: TZ-56a's own, under which its self-test runs

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", REDRAW), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0"), ("DISK_GATE", DISK_GATE)):
    setattr(k0, _name, _value)


@contextlib.contextmanager
def k0_floors():
    """TZ-56a's own disk gate, for its self-test alone, whose arithmetic asserts it; this TZ's again after."""
    k0.DISK_GATE = K0_DISK_GATE
    try:
        yield
    finally:
        k0.DISK_GATE = DISK_GATE


# ---- this file's audit hook: TZ-62 section 2's reads, writes, requests and processes --------------------------------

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
    """None where TZ-62 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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


floor_check = k0.floor_check


# ---- the maker's rule: the one rule this file adds to TZ-56a's (TZ-62 section 1) ----------------------------------

K0_TRADE = k0.kalshi_trade
K0_MARKET = k0.kalshi_market


def maker_trade(t, ticker, close_us):
    """(side is yes, price, slow) where a Kalshi trade's maker acquired the favourite inside the hold; else None. The
    maker acquires the side the taker did not, at that side's price: TZ-56a's kalshi_trade - its block trades, hold,
    band and asserts - run on the trade with its taker's side turned over. The trade itself is not changed. Pure."""
    side = t["taker_outcome_side"]
    assert side in ("yes", "no"), "taker_outcome_side %r" % (side,)
    return K0_TRADE(dict(t, taker_outcome_side="no" if side == "yes" else "yes"), ticker, close_us)


def km_market(row, src, ctx):
    """A drawn Kalshi market under the maker's rule: TZ-56a's kalshi_market - its series' fee terms, its fee changes,
    its event's overrides and every trade inside the hold, read by the same requests - its sums counting the makers'
    acquisitions; a member of a series whose makers pay a fee is `maker_fee`. The maker's fee coefficient, 0, is the
    one returned: the maker pays nothing on a quadratic series."""
    reason, a, _kappa, pages, fetched, cat = K0_MARKET(row, src, ctx)
    if reason is None and ctx.series[row["key"]][0] != MAKER_FEE_FREE:
        reason = "maker_fee"
    return reason, a, Fr(0), pages, fetched, cat


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `maker` - its kalshi_trade and kalshi_market this file's, which its run_draws and
    kalshi_market call by name - or `taker`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("maker", "taker"), name
    k0.kalshi_trade, k0.kalshi_market = (maker_trade, km_market) if name == "maker" else (K0_TRADE, K0_MARKET)
    try:
        yield
    finally:
        k0.kalshi_trade, k0.kalshi_market = K0_TRADE, K0_MARKET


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


# ---- the members' figures (TZ-62 section 1) --------------------------------------------------------------------------


def c6(lk):
    return k0.dec(Fr(lk), 6)


def gross_sum(frame_path, draws_path):
    """The members' money before any fee, summed exactly over a draws file in draw order - TZ-56a's gross on each
    member's sums and its frame's label; a market drawn twice counted twice."""
    mem = []
    with open(draws_path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r)
    labels = k0.frame_labels(frame_path, {r["id"] for r in mem})
    return sum((k0.gross(k0.agg_of(r["agg"]), labels[r["id"]] == "yes") for r in mem), Fr(0)), len(mem)


def compare(got, want, names, who):
    """(figures equal, the lines to print): each named figure beside its expectation. Pure."""
    lines, eq = [], 0
    for k in names:
        same = got[k] == want[k]
        eq += same
        lines.append("G-REHEARSAL %-6s %-12s %s, %s %s: %s" % (who[0], k, got[k], who[1], want[k],
                                                                "equal" if same else "DIFFERENT"))
    return eq, lines


# ---- modes -----------------------------------------------------------------------------------------------------------

PROBES = (("kalshi cutoff", KALSHI + "/historical/cutoff", ("market_settled_ts", "trades_created_ts")),
          ("kalshi markets", None, ("markets", "cursor")),
          ("kalshi trades", KALSHI + "/markets/trades?" + urllib.parse.urlencode(
              [("ticker", "KXZEC15M-26NOV121900-00"), ("limit", 5)]), ("trades", "cursor")),
          ("kalshi series", KALSHI + "/series/KXBTCD", ("series",)),
          ("kalshi series fees", KALSHI + "/series/fee_changes?show_historical=true", ("series_fee_change_arr",)),
          ("kalshi event fees", KALSHI + "/events/fee_changes?limit=1000", ("event_fee_changes", "cursor")))


def mode_probe():
    """G-PROBE: one live request per Kalshi endpoint the run reads, of 2026-11-12, read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed; the cutoff printed."""
    floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, k0.R0, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-18s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
        if name == "kalshi cutoff":
            out("kalshi historical cutoff: %s" % json.dumps({k: doc.get(k) for k in sorted(doc)}, sort_keys=True))
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def mode_fetch56():
    """TZ-56a's Kalshi inputs from its Release, each by its size and SHA-256, its kept replies indexed for TZ-56a's
    Sink; nothing is fetched twice."""
    floor_check()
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
    """Under rehearsal/, from TZ-56a's kept replies alone, no request: TZ-56a's Kalshi frame, draws and reading
    rebuilt by its own rule; then the maker's rule over the same frame and the same draws, k = 0 to 7,934, which ask
    the very requests TZ-56a kept, every one of them consumed. Returns the figures G-REHEARSAL compares."""
    st = load_state()
    for _a, name, _n, sha in FETCH56:
        assert sha256_file(os.path.join(REH, name)) == sha == st["fetch56"]["files"][name], \
            "BLOCKED: %s is not as fetch56 recorded it" % name
    fpath, dpath = os.path.join(REH, "frame-kalshi.jsonl"), os.path.join(REH, "draws-kalshi.jsonl")
    mpath, raw = os.path.join(REH, "draws-maker.jsonl"), os.path.join(REH, "raw-draw-kalshi.jsonl.gz")
    with rule("taker"):
        sm = k0.venue_phase(VENUE, DAYS56, REH, SALT56, NEED56, DRAWS_MAX56, False, "rehearsal", CLOSED_BY56)
    with open(os.path.join(REH, "tz56a-score.json"), "rb") as fh:
        published = json.loads(fh.read())[VENUE]
    doc = json.loads(json.dumps(k0.score_venue(VENUE, fpath, dpath), sort_keys=True))
    got = {k: sm[k] for k in ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256")}
    got["score"] = doc == published
    want = dict(REH_WANT, score=True)
    src = k0.Source(k0.Sink(raw))
    t0 = time.monotonic()
    with rule("maker"):
        mk = k0.run_draws(VENUE, fpath, DAYS56, src, SALT56, REH_WANT["draws"] + 1, REH_WANT["draws"], mpath)
    out("rehearsal maker draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, "
        "%.0f s" % (mk["draws"], mk["members"], mk["markets"], mk["reasons"], src.i, src.kept, time.monotonic() - t0))
    assert src.i == src.kept, "BLOCKED: the maker's draws asked %d requests of TZ-56a's %d" % (src.i, src.kept)
    mdoc = k0.score_venue(VENUE, fpath, mpath)
    g, n = gross_sum(fpath, mpath)
    assert n == mk["members"] == mdoc["members"], "the maker's members %d %d %d" % (n, mk["members"], mdoc["members"])
    mgot = {"draws": mk["draws"], "members": mk["members"], "reasons": mk["reasons"], "digest": mk["digest"],
            "gross": k0.fr_text(g), "capitals": (c6(k0.D(mdoc["log_capital_earn"])),
                                                c6(k0.D(mdoc["log_capital_no_earn"])))}
    files = {os.path.basename(f): sha256_file(f) for f in (fpath, dpath, mpath)}
    return got, want, mgot, (doc, published, mdoc), files


def mode_rehearse():
    """G-REHEARSAL: TZ-56a's published Kalshi reading rebuilt from its own kept replies by its own code under this
    file's paths, every figure equal to TZ-56a's; and the maker's rule over the same draws, every figure equal to the
    Architect's own reference on the same bytes. The rebuilt files are removed once both hold: their bytes are
    TZ-56a's, kept in its Release and the forensic store, and this rehearsal's, rebuilt from the Release by anyone."""
    floor_check()
    st = load_state()
    got, want, mgot, (doc, published, mdoc), files = rehearsal_figures()
    eq_a, lines_a = compare(got, want, REH_FIGURES, ("K0", "TZ-56a's"))
    eq_b, lines_b = compare(mgot, MAKER_WANT, MAKER_FIGURES, ("maker", "the reference's"))
    for ln in lines_a + lines_b:
        out(ln)
    out("TZ-56a's Kalshi capitals at its 5,000th member: EARN %s, NO EARN %s (its score.json: %s, %s)" % (
        c6(k0.D(doc["log_capital_earn"])), c6(k0.D(doc["log_capital_no_earn"])),
        published["log_capital_earn"][:12], published["log_capital_no_earn"][:12]))
    total = len(REH_FIGURES) + len(MAKER_FIGURES)
    assert eq_a + eq_b == total, "BLOCKED: G-REHEARSAL %d of %d" % (eq_a + eq_b, total)
    for name in sorted(files):
        os.remove(os.path.join(REH, name))
        out("removed %s, its sha256 %s recorded" % (os.path.join(REH, name), files[name]))
    st["rehearse"] = {"files": files, "maker_capitals": list(mgot["capitals"]), "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures - %d equal to TZ-56a's published Kalshi reading, %d to the reference's "
        "maker figures over the same draws" % (eq_a + eq_b, total, eq_a, eq_b))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: Kalshi's frame over the seven days, every reply kept; resumes from its kept replies."""
    clock_gate()
    floor_check()
    st = load_state()
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, "frame-kalshi.jsonl")
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-kalshi.jsonl.gz")), net)
    t0 = time.monotonic()
    rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, NOT_BEFORE)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("kalshi frame: %d rows in %d groups; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("kalshi rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the seven days holds rows")


def mode_draw():
    """G-SET: the draws to NEED members under the maker's rule, every reply kept; resumes from its kept replies."""
    clock_gate()
    floor_check()
    st = load_state()
    fpath = os.path.join(RUN, "frame-kalshi.jsonl")
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-kalshi.jsonl.gz")), net)
    t0 = time.monotonic()
    with rule("maker"):
        sm = k0.run_draws(VENUE, fpath, DAYS, src, SALT, NEED, DRAWS_MAX, os.path.join(RUN, "draws-kalshi.jsonl"))
    out("kalshi draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, %d new, "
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
    fb, db = os.path.join(REDRAW, "frame-kalshi.jsonl"), os.path.join(REDRAW, "draws-kalshi.jsonl")
    k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-kalshi.jsonl.gz"))), fb, NOT_BEFORE)
    with rule("maker"):
        k0.run_draws(VENUE, fb, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-kalshi.jsonl.gz"))), SALT, NEED,
                     DRAWS_MAX, db)
    ok = 0
    for a, b, want in ((os.path.join(RUN, "frame-kalshi.jsonl"), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-kalshi.jsonl"), db, st["draw"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte")


def label_gate(st):
    """No label of the set is read before its frame and draws are on disk under their recorded SHA-256, the
    rehearsal has passed, and this file's commit is on origin (TZ-62 section 2 item 8)."""
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    for path, want in ((os.path.join(RUN, "frame-kalshi.jsonl"), st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-kalshi.jsonl"), st["draw"]["sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frame and draws as recorded; G-REHEARSAL passed; HEAD %s on origin; this file %s, committed" % (
        head, mine))


def mode_score():
    """KM0's reading: TZ-56a's score_venue over the maker's members - their money after the maker's fee, 0, the two
    capitals and the reading, and its barred figures; written once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = k0.score_venue(VENUE, os.path.join(RUN, "frame-kalshi.jsonl"), os.path.join(RUN, "draws-kalshi.jsonl"))
    assert doc["members"] == NEED and doc["mean_fee_12"] == k0.dec(0), "the maker's members and fee"
    out("kalshi maker: %d members of %d draws; %s; mean money a contract %s (the maker's fee %s)" % (
        doc["members"], doc["draws"], doc["reasons"], doc["mean_y_12"], doc["mean_fee_12"]))
    out("log capital EARN %s, NO EARN %s, threshold ln 400 = %s: %s" % (
        c6(k0.D(doc["log_capital_earn"])), c6(k0.D(doc["log_capital_no_earn"])), c6(k0.D(doc["threshold"])),
        doc["reading"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("KM0, the maker's side of the favourite on Kalshi: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the seven days' frame and draws gzipped, their kept replies and the score as
    they are. TZ-56a's inputs are its own Release's. Pure."""
    return [("tz62-frame-kalshi.jsonl.gz", os.path.join(RUN, "frame-kalshi.jsonl"), "gzip"),
            ("tz62-draws-kalshi.jsonl.gz", os.path.join(RUN, "draws-kalshi.jsonl"), "gzip"),
            ("tz62-raw-frame-kalshi.jsonl.gz", os.path.join(RUN, "raw-frame-kalshi.jsonl.gz"), "link"),
            ("tz62-raw-draw-kalshi.jsonl.gz", os.path.join(RUN, "raw-draw-kalshi.jsonl.gz"), "link"),
            ("tz62-score.json", os.path.join(RUN, "score.json"), "link")]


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
    notes = ("TZ-62 KM0, the maker's side of the favourite on Kalshi: the inputs of its reading - the frame of the "
             "markets closing 2026-11-22 to 2026-11-28, the draws and every venue reply they rest on, and the score. "
             "Its rehearsal read TZ-56a's inputs from their own Release, %s. Instrument research/tz62-km0-maker.py at "
             "%s, over research/tz56-k0-favourite.py. Every reply is one gzip member of one JSON line: url, bytes, "
             "sha256, body.\n" % (TAG56, commit))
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


def flipped(world):
    """TZ-56a's synthetic world with every Kalshi trade's taker side turned over: its makers acquire what its takers
    acquired before, at the same prices."""
    w = dict(world)
    for url, body in world.items():
        if url.startswith(KALSHI + "/markets/trades?"):
            doc = json.loads(body)
            for t in doc["trades"]:
                t["taker_outcome_side"] = "no" if t["taker_outcome_side"] == "yes" else "yes"
            w[url] = json.dumps(doc).encode("utf-8")
    return w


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
    # TZ-56a's own checks, under this file's work tree and TZ-56a's own floors: its pass line read from its own print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        with rule("taker"), k0_floors():
            k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       k0.DISK_GATE == DISK_GATE, "TZ-56a's 67 checks on this host, its tree removed, this TZ's gate again")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, REDRAW, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz62" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 80, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       DISK_GATE - DISK_FLOOR == 800000000 and DISK_FLOOR == 7400000000 and K0_DISK_GATE == 8700000000,
       "the floors: TZ-56a's memory and disk floors, this TZ's disk gate")
    # the instants, the days, the salt
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(DAYS == tuple(e(2026, 11, 22 + i) for i in range(7)) and NOT_BEFORE == e(2026, 11, 29, 12),
       "the days and the instant")
    ok(DAYS56 == tuple(e(2026, 11, 16 + i) for i in range(6)) and SALT56 == "TZ-56-K0" and NEED56 == 5000 and
       DRAWS_MAX56 == 20000 == DRAWS_MAX and NEED == 5000, "TZ-56a's Kalshi set, and this TZ's counts")
    ok(not set(DAYS) & set(DAYS56) and DAYS[0] == DAYS56[-1] + DAY, "KM0's days follow TZ-56a's")
    for k, stage, n in ((0, 1, 3900), (17, 2, 33), (4999, 1, 977)):
        h = int.from_bytes(hashlib.sha256(("TZ-62-KM0|kalshi|%d|%d" % (k, stage)).encode()).digest(), "big")
        ok(k0.uidx(SALT, VENUE, k, stage, n) == h % n, "the draw's index under this salt, k %d" % k)
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(policy("frame", "urllib.Request", (KALSHI + "/markets",)) is None and
       policy("draw", "urllib.Request", (KALSHI + "/markets/trades",)) is None and
       policy("frame", "urllib.Request", (k0.GAMMA + "/markets/keyset",)) is not None and
       policy("draw", "urllib.Request", (k0.DATA + "/v2/trades",)) is not None and
       policy("score", "urllib.Request", (KALSHI + "/markets",)) is not None and
       policy("rehearse", "urllib.Request", (KALSHI + "/markets",)) is not None and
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
       k0.policy("score", "urllib.Request", (KALSHI + "/x",), WORK) is not None, "TZ-56a's policy refuses the rest")
    # the maker's rule: the taker's side turned over, at the other side's price, through TZ-56a's own checks
    c = k0.S0 * k0.US
    t = lambda side, yes, at, block=False: {"ticker": "T", "is_block_trade": block, "created_time":
                                            time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(at // k0.US)) +
                                            ".%06dZ" % (at % k0.US), "taker_outcome_side": side,
                                            "yes_price_dollars": yes,
                                            "no_price_dollars": format(k0.D(1) - k0.D(yes), "f")}
    ok(maker_trade(t("yes", "0.1500", c - 1), "T", c) == (False, Fr(17, 20), False) and
       maker_trade(t("no", "0.9000", c - 1), "T", c) == (True, Fr(9, 10), False) and
       maker_trade(t("yes", "0.2000", c - DAY * k0.US), "T", c) == (False, Fr(4, 5), True), "the maker's favourite")
    ok(maker_trade(t("yes", "0.8500", c - 1), "T", c) is None and maker_trade(t("yes", "0.0500", c - 1), "T", c)
       is None and maker_trade(t("no", "0.9499", c - 1), "T", c) == (True, Fr(9499, 10000), False) and
       maker_trade(t("no", "0.9500", c - 1), "T", c) is None, "the maker's band, 0.95 out")
    ok(maker_trade(t("yes", "0.1500", c - 1, True), "T", c) is None and
       maker_trade(t("yes", "0.1500", c), "T", c) is None and
       maker_trade(t("yes", "0.1500", c - DAY * k0.US - 1), "T", c) is None, "block trades and the hold, TZ-56a's")
    one = t("yes", "0.1500", c - 1)
    ok(maker_trade(one, "T", c) is not None and one["taker_outcome_side"] == "yes" and
       K0_TRADE(one, "T", c) is None, "the trade itself unchanged; the taker's rule does not count it")
    try:
        maker_trade(dict(one, taker_outcome_side="maybe"), "T", c)
        ok(False, "a side that is neither")
    except AssertionError:
        ok(True, "a side that is neither refused")
    # the rule's switch: TZ-56a's names this file's under `maker` alone, TZ-56a's own after any exit
    with rule("maker"):
        inside = (k0.kalshi_trade is maker_trade and k0.kalshi_market is km_market)
    try:
        with rule("maker"):
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.kalshi_trade is K0_TRADE and k0.kalshi_market is K0_MARKET, "the rule's switch and its restore")
    # the maker's rule on TZ-56a's synthetic world turned over: TZ-56a's taker sums, member for member; maker_fee
    k0.MODE[0] = "selftest"
    world, days = k0.synthetic_world(), k0.ST_DAYS
    res = {}
    for name, w, rl in (("taker", world, "taker"), ("maker", flipped(world), "maker")):
        root = os.path.join(ST_ROOT, name)
        os.makedirs(root)
        fpath, dpath = os.path.join(root, "frame-kalshi.jsonl"), os.path.join(root, "draws-kalshi.jsonl")
        with rule(rl):
            k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(w)), fpath,
                           k0.ST_CLOSED_BY)
            sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(w)),
                              "TZ-62-ST", 3, 60, dpath)
        res[name] = (sm, k0.read_draws(dpath), k0.score_venue(VENUE, fpath, dpath), fpath, dpath)
    (ts, tr, tdoc, tf, td), (ms, mr, mdoc, mf, md) = res["taker"], res["maker"]
    ok(ms["members"] == ts["members"] == 3 and [(r["k"], r["id"], r["reason"], r["agg"]) for r in mr] ==
       [(r["k"], r["id"], r["reason"], r["agg"]) for r in tr] and ms["digest"] == ts["digest"],
       "the maker's sums on the world turned over are the taker's on the world, draw for draw")
    ok(all(r["kappa"] == "0/1" for r in mr) and mdoc["mean_fee_12"] == k0.dec(0) and
       mdoc["mean_y"] == k0.fr_text(gross_sum(mf, md)[0] / 3) == k0.fr_text(gross_sum(tf, td)[0] / 3) and
       mdoc["mean_y"] != tdoc["mean_y"], "the maker's money is its gross: no fee")
    ok(k0.fr_text(gross_sum(tf, td)[0]) != "0/1" and gross_sum(mf, md)[1] == 3, "gross_sum over the members")
    w2 = flipped(world)
    w2[KALSHI + "/series/KXA"] = json.dumps({"series": {"ticker": "KXA", "fee_type": "quadratic_with_maker_fees",
                                                        "fee_multiplier": 1, "category": "Synthetic"}}).encode()
    root = os.path.join(ST_ROOT, "maker-fee")
    os.makedirs(root)
    fpath, dpath = os.path.join(root, "frame-kalshi.jsonl"), os.path.join(root, "draws-kalshi.jsonl")
    with rule("maker"):
        k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(w2)), fpath,
                       k0.ST_CLOSED_BY)
        sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(w2)),
                          "TZ-62-ST", 3, 60, dpath)
    got = k0.read_draws(dpath)
    ok(sm["members"] == 0 and sorted({r["reason"] for r in got if r["id"].startswith("KXA-26OCT28")}) ==
       ["maker_fee"] and all(r["agg"]["n"] > 0 for r in got if r["reason"] == "maker_fee"),
       "a series whose makers pay a fee: maker_fee, its sums kept")
    # the rehearsal's comparison, the kept replies' index, the assets, the number
    ok(compare({"a": 1, "b": 2}, {"a": 1, "b": 2}, ("a", "b"), ("x", "y"))[0] == 2 and
       compare({"a": 1, "b": 3}, {"a": 1, "b": 2}, ("a", "b"), ("x", "y"))[0] == 1,
       "the comparison finds a figure apart")
    sk = k0.Sink(os.path.join(ST_ROOT, "s.jsonl.gz"))
    for i in range(7):
        sk.append(i, KALSHI + "/%d" % i, json.dumps({"i": i, "pad": "x" * (i * 9000)}).encode())
    ok(member_ends(sk.path, chunk=4096) == sk.lengths() == member_ends(sk.path), "member_ends equals Sink's index")
    os.remove(sk.index)
    ok(write_index(sk.path) == 7 and sk.lengths() == member_ends(sk.path), "write_index")
    src = k0.Source(k0.Sink(sk.path))
    ok(all(src.json(KALSHI + "/%d" % i)["i"] == i for i in range(7)), "replayed by its index")
    with open(sk.path, "rb") as fh:
        whole = fh.read()
    with open(os.path.join(ST_ROOT, "cut.gz"), "wb") as fh:
        fh.write(whole[:-5])
    try:
        member_ends(os.path.join(ST_ROOT, "cut.gz"))
        ok(False, "a member cut short accepted")
    except AssertionError:
        ok(True, "a member cut short refused")
    held = released_by(os.path.join(ST_ROOT, "no-verify.json"))
    ok(k0.released_by is released_by and len(held) == 3 and
       held["bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389"] ==
       "tz-56a-k0-inputs/tz56a-raw-frame-kalshi.jsonl.gz", "TZ-56a's three assets are left to its Release")
    plan = release_plan()
    ok(len(plan) == 5 and len({p[0] for p in plan}) == 5 and all(p[0].startswith("tz62-") for p in plan) and
       all(k0._under(p[1], RUN) for p in plan), "the Release's five assets")
    ok(k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoTZ/TZ-56a-k0-favourite.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoTZ/TZ-62-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoReports/TZ-62-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 9 and len(MAKER_FIGURES) == 6 and len(FETCH56) == 3 and len(PROBES) == 6 and
       sorted(MAKER_WANT) == sorted(MAKER_FIGURES) and set(REH_WANT) < set(REH_FIGURES),
       "the rehearsal's figures, its inputs and the probes")
    shutil.rmtree(ST_ROOT)
    ok(not os.path.exists(ST_ROOT), "the self-test's tree removed")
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
        sys.stderr.write("tz62: %s\n" % exc)
        sys.exit(1)
