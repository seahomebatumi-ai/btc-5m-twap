#!/usr/bin/env python3
"""TZ-74 - PM0, its first look: the maker's side of the favourite on Polymarket, by days. K0 read Polymarket's
favourite EARN over three looks with each member a unit; with days as units it reads UNDECIDABLE, a day's markets
moving together (map section 7 item 256). This file measures the rule fixed before any of its markets was read: on
Polymarket's binary markets, CTF v1 and Protocol V2 v2, whose fee type begins with neither crypto, sports nor finance,
the side a trade's maker acquired at a traded price in [0.80, 0.95) within the 86,400 s before the market's endDate,
held to settlement, with no fee and no rebate. Every such market ending 2026-12-01 to 2026-12-16 is read - a census,
no draw - and each day is one unit: its members' mean money, each member weighed by its series-day's share. The look
reads a one-sided t-test over the 16 day means at 1/1200 an answer, the first of three looks fixed in map section 7
item 256. Every other rule - the listing, a market's other tests, its fills and their checks, the money - is TZ-56a's,
run from TZ-56a's committed instrument, research/tz56-k0-favourite.py, loaded by its SHA-256 from this file's
directory; this file writes the frame's domain and end instant, the maker's side, the census, the day units and the
reading.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-74 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Polymarket endpoint the run reads, through TZ-56a's request function (G-PROBE)
    rehearse      2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its
                  figures for agree
    agree         G-REHEARSAL: rehearse's figures against the reference's, Appendix B's, on the same kept replies
    frame         the frame over the sixteen days, every reply kept (G-FRAME)
    census        every row's maker sums, every reply kept (G-CENSUS)
    recensus      the frame and the census again from the kept replies alone, byte for byte (DETERMINISM)
    score         the first look's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-74 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, rehearse, frame and census
alone; api.github.com, github.com and its download hosts in verify, anonymously; git against origin. Two audit hooks -
TZ-56a's, installed when its file is loaded, and this file's - each refuse every open, listing, request and process TZ-74
section 2 does not give the running mode. It writes under /root/tz74-work/ and, in reclaim, new files in
/root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its
message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-74-pm0-maker.md. The TZ is the specification.
"""

import collections
import contextlib
import decimal
import hashlib
import json
import math
import os
import resource
import subprocess
import sys
import time
import types
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz74: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz74-pm0-maker.py"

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

MAP_REVISION = "2026-12-17-a"
MAP_ROWS = {"frozen": 94, "tracked": 2, "reported": 1}
NUMBER = "TZ-74-"
OWN_TZ = "CryptoTZ/TZ-74-pm0-maker.md"
VENUE = "polymarket"
DAY, US = k0.DAY, k0.US
P0 = 1796083200              # 2026-12-01 00:00:00 UTC, PM0's first day
LOOK = 1                     # this TZ's look of the three fixed in map section 7 item 256
LOOK_DAYS = (16, 31, 45)     # the days each look reads, all from P0: to 2026-12-16, 2026-12-31 and 2027-01-14
DAYS = tuple(P0 + i * DAY for i in range(LOOK_DAYS[LOOK - 1]))     # 2026-12-01 ... 2026-12-16
NOT_BEFORE = DAYS[-1] + DAY + 129600     # 2026-12-18 12:00:00 UTC: 36 h after the last day ends
CLOSED_BY = NOT_BEFORE       # a market of the set closed after this instant is late, not a row
EXCLUDED = ("crypto", "sports", "finance")      # a fee type beginning with one of these is outside the domain
PILOT_PREFIX = "polyv2"      # the Protocol V2 pilot's slugs, counted out by name as TZ-60 counted them
NAMED = ("kim-jong-un-visits-china-by-december-31-2026", "p-vs-bqp-proven-equal-by-end-of-2027",
         "will-bitcoin-dip-to-40k-in-december-2026",
         "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026")    # read: map section 5
HOLD_S = k0.HOLD_S           # 86,400: a member's window, [endDate - 86,400 s, endDate)
DELTA = k0.DELTA             # 1/100: NO EARN rejects a mean of at least a cent
ALPHA_LOOK = Fr(1, 1200)     # each answer at each look; three looks, 1/400 an answer over the sequence
# the one-sided critical t at 1/1200, its degrees of freedom the look's days less one: mpmath 1.4.1 at 50 digits,
# rounded up at the 20th significant digit, so that the tail at the literal is at most 1/1200 (TZ-74 section 4.6)
T_CRIT = {15: "3.8219733888635387812", 30: "3.4543552515852460325", 44: "3.3498947550697297469"}
MIN_MEMBERS = 10             # members a day: a day with fewer is BLOCKED, never dropped
ROWS_MAX = 40000             # the frame's rows at most, 2,500 a day: a larger frame is BLOCKED (TZ-74 section 6)
PROJECT_ROWS, CENSUS_MAX_S = 300, 10800    # census's fail-fast: its time projected after 300 rows, at most 3 h
REH_DAY = 1795824000         # 2026-11-28 00:00:00 UTC: the rehearsal's day, read already (TZ-60, map section 5)
REH_DAYS = (REH_DAY,)
REH_CLOSED_BY = REH_DAY + DAY + 129600      # 2026-11-30 12:00:00 UTC
REH_FIGURES = ("rows", "keys", "reasons", "pages", "requests", "census_reasons", "members", "digest", "weight",
               "day_mean")
CENSUS_REASONS = ("fee", "no_trade")

UA = "btc-5m-twap-tz74"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
TAG = "tz-74-pm0-inputs"

WORK = "/root/tz74-work"
WT = WORK + "/wt"
STATE = WORK + "/state.json"
LEDGER = WORK + "/read-ledger.jsonl"
RUN = WORK + "/run"
REH = WORK + "/rehearsal"
RECENSUS = WORK + "/recensus"
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
INSTRUMENT_FIGURES = REH + "/instrument.json"
REFERENCE_FIGURES = REH + "/reference.json"
PRIMARY = k0.PRIMARY
FORENSICS = k0.FORENSICS
BRANCH = "tz-74-pm0-maker"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 4361691000      # free bytes while writing: the host's 2,000,000,000 and a day of the consumer's drain
DISK_GATE = 5661691000       # free bytes at a mode's start: the floor and this run's bound, 1,300,000,000

FRAME, CENSUS = "frame-polymarket.jsonl", "census-polymarket.jsonl"
RAW_FRAME, RAW_CENSUS = "raw-frame-polymarket.jsonl.gz", "raw-census-polymarket.jsonl.gz"

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", RECENSUS), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0"), ("DISK_FLOOR", DISK_FLOOR),
                      ("DISK_GATE", DISK_GATE)):
    setattr(k0, _name, _value)

# ---- this file's audit hook: TZ-74 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
K0_MODE = {"fingerprint": "fingerprint", "number": "number", "selftest": "selftest", "still": "still",
           "scratch": "scratch", "probe": "probe", "rehearse": "rehearse", "agree": "redraw", "frame": "frame",
           "census": "draw", "recensus": "redraw", "score": "score", "pack": "pack", "verify": "verify",
           "reclaim": "reclaim"}
NET = {"probe": VENUE_HOSTS, "rehearse": VENUE_HOSTS, "frame": VENUE_HOSTS, "census": VENUE_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-74 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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

out, utc, iso = k0.out, k0.utc, k0.iso
sha256_file, sha256_bytes = k0.sha256_file, k0.sha256_bytes
write_once, load_state, save_state = k0.write_once, k0.load_state, k0.save_state
fr_text, fr_of, dec = k0.fr_text, k0.fr_of, k0.dec
floor_check = k0.floor_check


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the frame's rule: TZ-56a's, the protocols TZ-60 admitted, the domain and the end instant (TZ-74 section 1) ------

K0_POLY_CLASS = k0.poly_class
K0_POLY_TRADE = k0.poly_trade
FRAME_REASONS = ("late", "version", "pilot", "named", "outside", "shape", "result", "close", "event", "domain")


def pilot(m):
    """Whether a listed market is the Protocol V2 pilot's: its own slug, its first event's or that event's first
    series' beginning with PILOT_PREFIX - TZ-60's test. Pure."""
    names = [m.get("slug")]
    ev = m.get("events") or []
    if ev and isinstance(ev[0], dict):
        names.append(ev[0].get("slug"))
        ser = ev[0].get("series") or []
        if ser and isinstance(ser[0], dict):
            names.append(ser[0].get("slug"))
    return any(isinstance(n, str) and n.startswith(PILOT_PREFIX) for n in names)


def in_domain(fee):
    """Whether a market's fee type is PM0's: none, or one beginning with neither crypto, sports nor finance. Pure."""
    assert fee is None or isinstance(fee, str), "a fee type %r" % (fee,)
    return fee is None or not fee.startswith(EXCLUDED)


def pm0_class(m, days, closed_by):
    """A listed market under PM0's frame: TZ-56a's poly_class, a document whose version is "v2" read by its every
    other test as "v1" and the V2 pilot counted out by name after `late` and `version` - TZ-60's rule - then a market
    map section 5 names read counted `named`, then a row outside the domain counted `domain`; a row kept carries its
    endDate's instant, `end_us`. Pure."""
    row, why = K0_POLY_CLASS(m, days, closed_by)
    if why == "version" and m.get("version") == "v2":
        row, why = K0_POLY_CLASS(dict(m, version="v1"), days, closed_by)
    if why not in ("late", "version") and pilot(m):
        return None, "pilot"
    if why not in ("late", "version") and m.get("slug") in NAMED:
        return None, "named"
    if row is None:
        return None, why
    if not in_domain(row["fee"]):
        return None, "domain"
    end = k0.us_of(m["endDate"])
    assert k0.day_of(end, days) == row["day"], "a row's end outside its day"
    return dict(row, end_us=end), None


# ---- the maker's side: the one counting rule this file adds (TZ-74 section 1) --------------------------------------

FLIP = {"BUY": "SELL", "SELL": "BUY"}


def maker_trade(x, cid, end_us, tokens):
    """(side is A, price, slow) where a taker's fill gave its maker the favourite inside [end - 86,400 s, end); else
    None. The maker acquires the side the taker did not, at that side's price: TZ-56a's poly_trade - its window,
    band, token and price checks - run on the fill with its taker's side turned over. The fill is not changed.
    Pure."""
    side = x.get("side")
    assert side in FLIP, "a fill's side %r" % (side,)
    return K0_POLY_TRADE(dict(x, side=FLIP[side]), cid, end_us, tokens)


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `pm0` - its poly_class and poly_trade this file's, which its build_frame and
    poly_market call by name - or `k0`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("pm0", "k0"), name
    k0.poly_class, k0.poly_trade = (pm0_class, maker_trade) if name == "pm0" else (K0_POLY_CLASS, K0_POLY_TRADE)
    try:
        yield
    finally:
        k0.poly_class, k0.poly_trade = K0_POLY_CLASS, K0_POLY_TRADE


# ---- the census: every row of the frame, its maker sums (TZ-74 section 1) -----------------------------------------


def census_line(r):
    """A census record's line of the label-free text census's digest hashes, in TZ-74 section 4.1's format. Pure."""
    a = r["agg"]
    return ("%d|%s|%s|%s|%d|%d|%d|%d|%s|%s|%s\n" % (
        r["day"], r["key"], r["id"], r["reason"] or "member", r["group_rows"], a["n"], a["na"], a["nb"], a["sa"],
        a["sb"], a["q"])).encode("utf-8")


def census(frame_path, src, out_path, clock=None, after=PROJECT_ROWS):
    """Every row of the frame in file order, each read by TZ-56a's poly_market under the maker's rule with its window
    ending at its endDate: one line a row - its day, key, id, its series-day's rows, its reason or none, its maker
    sums, pages and fills read - written as it is made; a first run writes the file, a later run must write the same
    bytes. A row's fee coefficient is the taker's and is not kept: the maker pays none. After `after` rows its time
    for all of them is projected and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    clock = clock or time.monotonic
    fx = k0.FrameIndex(frame_path)
    t0 = clock()
    try:
        empty = k0.agg_text(k0.agg_new())
        why, dig, n, members, per_day = collections.Counter(), hashlib.sha256(), 0, 0, collections.Counter()
        with rule("pm0"), open(out_path + ".tmp", "wb") as fd:
            for gi in range(len(fx)):
                day, key, start, count = fx.group(gi)
                for ri in range(start, start + count):
                    row = fx.row(ri)
                    assert (row["day"], row["key"]) == (day, key) and "end_us" in row, "a row outside its group"
                    reason, a, _kappa, pages, fetched, fee = k0.poly_market(dict(row, close_us=row["end_us"]), src,
                                                                           None)
                    assert reason in (None,) + CENSUS_REASONS, "a census reason %r" % (reason,)
                    rec = {"day": day, "key": key, "id": row["id"], "group_rows": count, "reason": reason,
                           "agg": k0.agg_text(a) if a["n"] else empty, "pages": pages, "fetched": fetched,
                           "fee": fee}
                    fd.write(k0.jline(rec))
                    dig.update(census_line(rec))
                    why[str(reason)] += 1
                    members += reason is None
                    per_day[day] += reason is None
                    n += 1
                    if n == after and fx.rows > after:
                        spent = clock() - t0
                        proj = spent * fx.rows / after
                        out("census: %d rows of %d in %.0f s; %.0f s projected for all" % (n, fx.rows, spent, proj))
                        assert proj <= CENSUS_MAX_S, "BLOCKED: the census projected at %.0f s, above %d" % (
                            proj, CENSUS_MAX_S)
            fd.flush()
            os.fsync(fd.fileno())
        sha = k0.finish_once(out_path + ".tmp", out_path)
        assert n == fx.rows, "the census holds %d rows of the frame's %d" % (n, fx.rows)
        return {"rows": n, "keys": len(fx), "members": members, "reasons": dict(sorted(why.items())),
                "digest": dig.hexdigest(), "sha256": sha, "per_day": {iso(d): per_day[d] for d in sorted(per_day)}}
    finally:
        fx.close()


def read_census(path):
    with open(path, "rb") as fh:
        return [json.loads(line) for line in fh]


# ---- the units and the reading (TZ-74 section 1 and 4.6) -----------------------------------------------------------


def day_units(frame_path, census_path, days):
    """Each day's unit from the census and the frame's labels: its members, its series-days with a member, the sum of
    its members' weights - each the inverse of its series-day's rows - and its mean money a share, sum(w y) / sum(w),
    y a member's TZ-56a money with no fee. Exact. Returns ({day: (members, groups, weight, mean)}, members' y and
    fee type, in census order)."""
    recs = []
    with open(census_path, "rb") as fh:     # a line at a time: the members alone are kept
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                recs.append({k: r[k] for k in ("day", "key", "id", "group_rows", "agg", "fee")})
    labels = k0.frame_labels(frame_path, {r["id"] for r in recs})
    acc = {d: [0, set(), Fr(0), Fr(0)] for d in days}
    ys = []
    for r in recs:
        assert r["day"] in acc, "a member outside the days"
        y = k0.money(k0.agg_of(r["agg"]), labels[r["id"]] == "A", Fr(0))
        w = Fr(1, r["group_rows"])
        a = acc[r["day"]]
        a[0] += 1
        a[1].add(r["key"])
        a[2] += w
        a[3] += w * y
        ys.append((y, r["fee"]))
    units = {}
    for d in days:
        n, g, w, wy = acc[d]
        units[d] = (n, len(g), w, (wy / w) if n else None)
    return units, ys


def look_reading(means, t_crit, delta=DELTA):
    """The look's reading over its day means: EARN where the one-sided t of their mean against 0 is at least t_crit,
    NO EARN where not and the one-sided t of their mean against delta is at most -t_crit, UNDECIDABLE otherwise - EARN
    first where both. Every comparison exact: t >= c is m > 0 and m^2 N >= c^2 s^2. Pure. Returns (reading, mean,
    s^2)."""
    n = len(means)
    assert n >= 2 and all(isinstance(m, Fr) for m in means), "the day means %r" % (means,)
    c = Fr(t_crit)
    assert c > 0, "a critical t %r" % (t_crit,)
    m = sum(means, Fr(0)) / n
    s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (n - 1)
    earn = m > 0 and m * m * n >= c * c * s2
    low = m - delta
    no_earn = low < 0 and low * low * n >= c * c * s2
    return ("EARN" if earn else "NO EARN" if no_earn else "UNDECIDABLE"), m, s2


def t_tail(t, nu):
    """P(T > t) for Student's t with nu degrees of freedom, t > 0, in floating point: half the regularized incomplete
    beta I_x(nu/2, 1/2), x = nu / (nu + t^2), by its continued fraction (Lentz). The self-test's check of T_CRIT
    alone: no reading uses it. Pure."""
    assert t > 0 and nu >= 1
    a, b, x = nu / 2.0, 0.5, nu / (nu + t * t)
    if x > (a + 1) / (a + b + 2):
        raise AssertionError("t_tail: x %r outside the fraction's fast side" % x)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    tiny, f, c, d = 1e-300, 1.0, 1.0, 0.0
    for i in range(400):
        k = i // 2
        if i == 0:
            num = 1.0
        elif i % 2 == 0:
            num = k * (b - k) * x / ((a + 2 * k - 1) * (a + 2 * k))
        else:
            num = -(a + k) * (a + b + k) * x / ((a + 2 * k) * (a + 2 * k + 1))
        d = 1.0 + num * d
        d = 1.0 / (tiny if abs(d) < tiny else d)
        c = 1.0 + num / c
        c = tiny if abs(c) < tiny else c
        f *= c * d
        if abs(1.0 - c * d) < 1e-16:
            break
    return 0.5 * front * (f - 1.0) / a


def t_text(m, s2, n, places=6):
    """A t for print, at `places` decimals, from an exact mean and variance: m sqrt(n / s^2). Every comparison is
    made exactly by look_reading. Pure."""
    if s2 == 0:
        return "inf" if m > 0 else "-inf" if m < 0 else "nan"
    c = k0.C60
    v = c.divide(k0.D(n * s2.denominator), k0.D(s2.numerator)).sqrt(c)
    t = c.multiply(k0.dec60(m), v)
    return format(t.quantize(k0.D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN, context=c), "f")


# ---- the rehearsal: a day read already, under this file's rules, against the reference (TZ-74 section 4.1) ---------


def phase(days, root, closed_by, live, label):
    """The frame and the census of `days` under `root`: the kept replies replayed and, where live, the network beside
    them. Returns their summaries."""
    os.makedirs(root, exist_ok=True)
    net = k0.Net() if live else None
    fpath, cpath = os.path.join(root, FRAME), os.path.join(root, CENSUS)
    t0 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_FRAME)), net)
    with rule("pm0"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, days, src, fpath, closed_by)
    out("%s frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s" % (
        label, rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0))
    t1 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_CENSUS)), net)
    sm = census(fpath, src, cpath)
    assert (sm["rows"], sm["keys"]) == (rows, keys), "the census is not the frame's"
    out("%s census: %d rows, %d members; %s; %d requests, %d replayed, %d new, %.0f s" % (
        label, sm["rows"], sm["members"], sm["reasons"], src.i, src.kept, src.live, time.monotonic() - t1))
    if net is not None:
        out("%s retries %s, requests %s" % (label, dict(net.retries), dict(net.count)))
    return {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "requests": src.i,
            "census_reasons": sm["reasons"], "members": sm["members"], "digest": sm["digest"],
            "frame_sha256": sha256_file(fpath), "census_sha256": sm["sha256"], "per_day": sm["per_day"]}


def mode_rehearse():
    """2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its figures -
    the frame's rows, series-days, other markets by reason and pages, the census's requests, reasons, members and
    label-free SHA-256, and the day's unit - written with the kept-reply files' SHA-256 to rehearsal/instrument.json,
    which agree compares with the reference's."""
    floor_check()
    s = phase(REH_DAYS, REH, REH_CLOSED_BY, True, "rehearsal")
    units, _ys = day_units(os.path.join(REH, FRAME), os.path.join(REH, CENSUS), REH_DAYS)
    n, g, w, mean = units[REH_DAY]
    assert n > 0, "BLOCKED: the rehearsal's day has no member"
    doc = {"figures": {"rows": s["rows"], "keys": s["keys"], "reasons": s["reasons"], "pages": s["pages"],
                       "requests": s["requests"], "census_reasons": s["census_reasons"], "members": s["members"],
                       "digest": s["digest"], "weight": fr_text(w), "day_mean": fr_text(mean)},
           "files": {name: sha256_file(os.path.join(REH, name))
                     for name in (RAW_FRAME, RAW_FRAME + ".idx", RAW_CENSUS, RAW_CENSUS + ".idx")}}
    for k in REH_FIGURES:
        out("rehearsal %-15s %s" % (k, doc["figures"][k]))
    out("rehearsal: the day's mean money a share %s over %d members in %d series-days (recorded)" % (dec(mean), n, g))
    k0.write_once(INSTRUMENT_FIGURES, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("rehearsal: %d figures and %d kept-reply files written for agree" % (len(REH_FIGURES), len(doc["files"])))


def agreement(mine, ref):
    """G-REHEARSAL: (figures equal, figures compared, the lines to print) - the instrument's figures against the
    reference's, both read from kept-reply files at the same SHA-256. Pure."""
    assert mine["files"] == ref["files"], "BLOCKED: the reference read other kept replies: %r and %r" % (
        mine["files"], ref["files"])
    lines, eq = [], 0
    for k in REH_FIGURES:
        a, b = mine["figures"][k], ref["figures"][k]
        lines.append("G-REHEARSAL %-15s %s, the reference's %s: %s" % (k, a, b, "equal" if a == b else "DIFFERENT"))
        eq += a == b
    return eq, len(REH_FIGURES), lines


def mode_agree():
    """G-REHEARSAL: rehearse's figures against the reference's, on the kept-reply files both record, each still at
    that SHA-256; the PASS recorded in state.json."""
    mine, ref = k0.load_json(INSTRUMENT_FIGURES), k0.load_json(REFERENCE_FIGURES)
    for name, h in sorted(mine["files"].items()):
        assert sha256_file(os.path.join(REH, name)) == h, "BLOCKED: %s is not the file rehearse kept" % name
        out("kept %s sha256 %s" % (name, h))
    eq, total, lines = agreement(mine, ref)
    for ln in lines:
        out(ln)
    assert eq == total, "BLOCKED: G-REHEARSAL %d of %d" % (eq, total)
    st = load_state()
    st["rehearse"] = {"figures": sha256_file(INSTRUMENT_FIGURES), "reference": sha256_file(REFERENCE_FIGURES),
                      "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal to the reference's on the same kept replies" % (eq, total))


# ---- modes -----------------------------------------------------------------------------------------------------------

PROBES = (("gamma keyset", None, ("markets",)),
          ("data trades", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", "0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf"),
               ("taker_only", "true"), ("limit", 5)]), ("data", "pagination")))


def mode_probe():
    """G-PROBE: one live request per Polymarket endpoint the run reads, of the rehearsal's day, read already, through
    TZ-56a's Net.get with this TZ's headers, each asserted served and parsed."""
    floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, REH_DAY, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-14s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: the frame over the look's days under this file's rule, every reply kept; resumes from its kept
    replies. Every day holds rows."""
    clock_gate()
    floor_check()
    st = load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, FRAME)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME)), net)
    t0 = time.monotonic()
    with rule("pm0"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    assert rows <= ROWS_MAX, "BLOCKED: G-FRAME: %d rows, above %d" % (rows, ROWS_MAX)
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the %d days holds rows" % len(DAYS))


def mode_census():
    """G-CENSUS: every row's maker sums, every reply kept; resumes from its kept replies. Every day holds at least
    MIN_MEMBERS members."""
    clock_gate()
    floor_check()
    st = load_state()
    fpath = os.path.join(RUN, FRAME)
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS)), net)
    t0 = time.monotonic()
    sm = census(fpath, src, os.path.join(RUN, CENSUS))
    out("polymarket census: %d rows, %d members; %s; %d requests, %d replayed, %d new, %.0f s; retries %s" % (
        sm["rows"], sm["members"], sm["reasons"], src.i, src.kept, src.live, time.monotonic() - t0,
        dict(net.retries)))
    out("polymarket members by day: %s" % sm["per_day"])
    short = [d for d in DAYS if sm["per_day"].get(iso(d), 0) < MIN_MEMBERS]
    assert not short, "BLOCKED: G-CENSUS: days under %d members: %s" % (MIN_MEMBERS, [iso(d) for d in short])
    st["census"] = {"rows": sm["rows"], "members": sm["members"], "reasons": sm["reasons"], "sha256": sm["sha256"],
                    "digest": sm["digest"], "requests": src.i, "at": utc(time.time())}
    save_state(st)
    out("G-CENSUS PASS: %d rows read, every one of the %d days with at least %d members" % (sm["rows"], len(DAYS),
                                                                                         MIN_MEMBERS))


def mode_recensus():
    """DETERMINISM: the frame and the census built again from the kept replies alone, no request, each file byte for
    byte the one frame and census wrote."""
    st = load_state()
    os.makedirs(RECENSUS, exist_ok=True)
    fb, cb = os.path.join(RECENSUS, FRAME), os.path.join(RECENSUS, CENSUS)
    with rule("pm0"):
        k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME))), fb, CLOSED_BY)
    census(fb, k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS))), cb)
    ok = 0
    for a, b, want in ((os.path.join(RUN, FRAME), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, CENSUS), cb, st["census"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    st["recensus"] = {"at": utc(time.time())}
    save_state(st)
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte")


def label_gate(st):
    """No label of the set is read before its frame and census are on disk under their recorded SHA-256, the
    rehearsal and the rebuild have passed, and this file's commit is on origin (TZ-74 section 2 item 8)."""
    assert "rehearse" in st and "recensus" in st, "BLOCKED: no G-REHEARSAL or DETERMINISM PASS recorded"
    for path, want in ((os.path.join(RUN, FRAME), st["frame"]["sha256"]),
                       (os.path.join(RUN, CENSUS), st["census"]["sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD %s on origin; this file "
        "%s, committed" % (head, mine))


def score_doc(frame_path, census_path, days):
    """The look's document: each day's unit, the t over the day means against 0 and against DELTA, the critical t
    and the reading; barred, deciding nothing - the members' mean money unweighted, and by fee type of at least 30
    members."""
    units, ys = day_units(frame_path, census_path, days)
    short = [d for d in days if units[d][0] < MIN_MEMBERS]
    assert not short, "BLOCKED: days under %d members: %s" % (MIN_MEMBERS, [iso(d) for d in short])
    means = [units[d][3] for d in days]
    df = len(days) - 1
    reading, m, s2 = look_reading(means, T_CRIT[df])
    by_fee = collections.defaultdict(list)
    for y, fee in ys:
        by_fee[str(fee)].append(y)
    mean = lambda v: sum(v, Fr(0)) / len(v)
    return {"look": LOOK, "days": len(days), "df": df, "t_crit": T_CRIT[df], "alpha": fr_text(ALPHA_LOOK),
            "units": {iso(d): {"members": units[d][0], "series_days": units[d][1], "weight": fr_text(units[d][2]),
                               "mean": fr_text(units[d][3]), "mean_12": dec(units[d][3])} for d in days},
            "mean": fr_text(m), "mean_12": dec(m), "var": fr_text(s2), "var_12": dec(s2),
            "t_earn": t_text(m, s2, len(days)), "t_no_earn": t_text(m - DELTA, s2, len(days)),
            "days_positive": sum(1 for x in means if x > 0), "reading": reading,
            "barred": {"members": len(ys), "members_mean_12": dec(mean([y for y, _f in ys])),
                       "by_fee": {k: [len(v), dec(mean(v))] for k, v in sorted(by_fee.items()) if len(v) >= 30}}}


def mode_score():
    """PM0's first look: the day units, the two t's against the critical t and the reading, and the barred figures;
    written once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = score_doc(os.path.join(RUN, FRAME), os.path.join(RUN, CENSUS), DAYS)
    for d, u in doc["units"].items():
        out("day %s: %d members in %d series-days, weight %s, mean money a share %s" % (
            d, u["members"], u["series_days"], dec(fr_of(u["weight"]), 6), u["mean_12"]))
    out("over %d days: mean of the day means %s a share, variance %s; t against 0 %s, against %s %s; critical t %s at "
        "%s, %d degrees of freedom; days above 0: %d" % (
            doc["days"], doc["mean_12"], doc["var_12"], doc["t_earn"], dec(DELTA, 2), doc["t_no_earn"],
            doc["t_crit"], doc["alpha"], doc["df"], doc["days_positive"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("PM0, look %d of 3, the maker's side of the favourite on Polymarket by days: %s" % (LOOK, doc["reading"]))


def release_plan():
    """(asset name, source path, how): the frame and the census gzipped, every kept reply - the look's and the
    rehearsal's - and the score as they are, and the rehearsal's two figure files. Pure."""
    return [("tz74-frame-polymarket.jsonl.gz", os.path.join(RUN, FRAME), "gzip"),
            ("tz74-census-polymarket.jsonl.gz", os.path.join(RUN, CENSUS), "gzip"),
            ("tz74-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, RAW_FRAME), "link"),
            ("tz74-raw-census-polymarket.jsonl.gz", os.path.join(RUN, RAW_CENSUS), "link"),
            ("tz74-rehearsal-raw-frame-polymarket.jsonl.gz", os.path.join(REH, RAW_FRAME), "link"),
            ("tz74-rehearsal-raw-census-polymarket.jsonl.gz", os.path.join(REH, RAW_CENSUS), "link"),
            ("tz74-rehearsal-instrument.json", INSTRUMENT_FIGURES, "link"),
            ("tz74-rehearsal-reference.json", REFERENCE_FIGURES, "link"),
            ("tz74-score.json", os.path.join(RUN, "score.json"), "link")]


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
        out("asset %-46s %11d bytes sha256 %s" % (name, size, sha))
    doc = {"tag": TAG, "commit": commit, "repo": REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    notes = ("TZ-74 PM0, look 1 of 3: the maker's side of the favourite on Polymarket, by days - the frame of the "
             "markets ending 2026-12-01 to 2026-12-16 outside crypto, sports and finance, the census of their maker "
             "sums and every venue reply they rest on, the score, and the rehearsal of 2026-11-28 with both its "
             "figure files. Instrument research/tz74-pm0-maker.py at %s, over research/tz56-k0-favourite.py. Every "
             "reply is one gzip member of one JSON line: url, bytes, sha256, body.\n" % commit)
    k0.write_once(RELEASE_NOTES, notes.encode("utf-8"))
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
S0 = k0.S0                   # 2026-10-28 00:00:00 UTC: the synthetic world's first day; two days


def _pm(cid, end, closed, prices, tokens, key, fee, version="v1", slug=None, exponent=1):
    return {"conditionId": cid, "endDate": iso(end), "closedTime": closed, "version": version, "slug": slug or "m",
            "outcomePrices": json.dumps(prices), "clobTokenIds": json.dumps(tokens),
            "outcomes": json.dumps(["Yes", "No"]), "events": [{"slug": "ev-" + key, "series": [{"slug": key}]}],
            "feesEnabled": True, "feeSchedule": {"exponent": exponent, "rate": 0.05, "takerOnly": True},
            "feeType": fee}


def _pt(cid, tok, oi, side, price, ts):
    return {"condition_id": cid, "token_id": tok, "outcome_index": oi, "side": side, "price": float(price),
            "timestamp": ts, "outcome": "x", "size": 10.0}


def synthetic_world():
    """PM0's synthetic replies over two days: every reason of the frame and the census met at least once."""
    P = {}
    b = lambda o: json.dumps(o).encode("utf-8")
    p_list = lambda d, cur: k0.listing_url(VENUE, d, cur)
    c = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    P[p_list(S0, None)] = b({"markets": [
        _pm(c(1), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["11", "12"], "wx", "weather_fees"),
        _pm(c(2), e1, "2026-10-28 14:00:00+00", ["0", "1"], ["13", "14"], "wx", "weather_fees", version="v2"),
        _pm(c(3), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["15", "16"], "cr", "crypto_fees_v2"),
        _pm(c(4), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["17", "18"], "sp", "sports_fees_v3"),
        _pm(c(5), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["19", "20"], "fi", "finance_prices_fees"),
        _pm(c(6), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["21", "22"], "polyv2-soak", "weather_fees",
            version="v2"),
        _pm(c(7), e1, "2026-10-28 14:00:00+00", ["0.5", "0.5"], ["23", "24"], "wx", "weather_fees"),
        _pm(c(8), e1, "2026-11-05 00:00:00+00", ["1", "0"], ["25", "26"], "wx", "weather_fees"),
        _pm(c(9), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["27", "28"], "cu", None),
        _pm(c(10), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["29", "30"], "cu", "culture_fees", version="v3")],
        "next_cursor": "q2"})
    P[p_list(S0, "q2")] = b({"markets": [
        _pm(c(11), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["31", "32"], "cu", "culture_fees", exponent=2),
        _pm(c(1), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["11", "12"], "wx", "weather_fees"),
        _pm(c(12), S0 - 1800, "2026-10-27 23:40:00+00", ["1", "0"], ["33", "34"], "wx", "weather_fees")]})
    P[p_list(S0 + DAY, None)] = b({"markets": [
        _pm(c(13), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["35", "36"], "po", "politics_fees")]})
    t = lambda cid, cur: DATA + "/v2/trades?condition=%s&taker_only=true&limit=1000%s" % (
        cid, "&cursor=" + cur if cur else "")
    # c(1), A won: a taker buying B at 0.12 gives its maker A at 0.88; a taker selling A at 0.90 gives its maker A at
    # 0.90; a taker buying A at 0.90 gives its maker B at 0.10, out of the band; one fill after the end, one before
    # the window
    P[t(c(1), None)] = b({"data": [_pt(c(1), "11", 0, "BUY", "0.10", e1 + 100),
                                   _pt(c(1), "12", 1, "BUY", "0.12", e1 - 100),
                                   _pt(c(1), "11", 0, "SELL", "0.90", e1 - 200),
                                   _pt(c(1), "11", 0, "BUY", "0.90", e1 - 300)], "pagination": {"next_cursor": "r2"}})
    P[t(c(1), "r2")] = b({"data": [_pt(c(1), "12", 1, "BUY", "0.20", e1 - DAY),
                                   _pt(c(1), "12", 1, "BUY", "0.15", e1 - DAY - 1)], "pagination": {"next_cursor": "r3"}})
    # c(2), a v2 document, B won: a taker buying A at 0.05 gives its maker B at 0.95, out of the band; a taker selling
    # B at 0.85 gives its maker B at 0.85
    P[t(c(2), None)] = b({"data": [_pt(c(2), "13", 0, "BUY", "0.05", e1 - 10),
                                   _pt(c(2), "14", 1, "SELL", "0.85", e1 - 20)], "pagination": {"next_cursor": None}})
    # c(9), no fee type, A won: no fill in the band - no_trade
    P[t(c(9), None)] = b({"data": [_pt(c(9), "27", 0, "BUY", "0.50", e1 - 30)], "pagination": {"next_cursor": None}})
    # c(13), B won: a taker buying A at 0.18 gives its maker B at 0.82
    P[t(c(13), None)] = b({"data": [_pt(c(13), "35", 0, "BUY", "0.18", e2 - 3600)], "pagination": {"next_cursor": ""}})
    return P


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
    # TZ-56a's own checks, under this file's work tree and TZ-56a's own rules: its pass line read from its print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        with rule("k0"):
            k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       k0.poly_class is K0_POLY_CLASS and k0.poly_trade is K0_POLY_TRADE,
       "TZ-56a's 67 checks on this host, under its own rules, its tree removed")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, RECENSUS, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz74" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 97, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       k0.DISK_FLOOR == DISK_FLOOR == 2000000000 + 2361691000 and k0.DISK_GATE == DISK_GATE == 5661691000 and
       DISK_GATE - DISK_FLOOR == 1300000000, "the floors: the host's and a day of the consumer's, and the bound")
    # the instants, the days, the looks
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(P0 == e(2026, 12, 1) and DAYS == tuple(e(2026, 12, 1 + i) for i in range(16)) and LOOK == 1 and
       NOT_BEFORE == e(2026, 12, 18, 12) == CLOSED_BY, "the first look's days and its instant")
    ok(tuple(P0 + (n - 1) * DAY for n in LOOK_DAYS) == (e(2026, 12, 16), e(2026, 12, 31), e(2027, 1, 14)) and
       REH_DAY == e(2026, 11, 28) and REH_CLOSED_BY == e(2026, 11, 30, 12) and REH_DAY + DAY < P0,
       "the three looks' last days; the rehearsal's day, before the first")
    ok(sorted(T_CRIT) == [n - 1 for n in LOOK_DAYS] and ALPHA_LOOK * 3 == Fr(1, 400) and DELTA == Fr(1, 100) and
       all(Fr(T_CRIT[a]) > Fr(T_CRIT[b]) for a, b in ((15, 30), (30, 44))),
       "the critical t's: one a look, falling as the days grow; three looks at 1/1200, 1/400 an answer")
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(all(policy(m, "urllib.Request", (GAMMA + "/markets/keyset",)) is None and
           policy(m, "urllib.Request", (DATA + "/v2/trades",)) is None for m in ("probe", "rehearse", "frame",
                                                                                  "census")) and
       policy("frame", "urllib.Request", (k0.KALSHI + "/markets",)) is not None and
       all(policy(m, "urllib.Request", (DATA + "/v2/trades",)) is not None for m in ("agree", "recensus", "score",
                                                                                      "pack", "selftest")) and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       policy("census", "urllib.Request", ("https://github.com/x",)) is not None, "requests by mode")
    ok(policy("census", "open", ("/var/lib/btc-rewardbook/x", "r", 0)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz60-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(K0_MODE) == sorted(["fingerprint", "number", "selftest", "still", "scratch", "probe", "rehearse",
                                  "agree", "frame", "census", "recensus", "score", "pack", "verify", "reclaim"]) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts), "TZ-56a's policy gives each mode its requests")
    ok(k0.policy(K0_MODE["recensus"], "urllib.Request", (DATA + "/x",), WORK) is not None and
       k0.policy(K0_MODE["score"], "urllib.Request", (GAMMA + "/x",), WORK) is not None and
       k0.policy(K0_MODE["agree"], "urllib.Request", (GAMMA + "/x",), WORK) is not None,
       "TZ-56a's policy refuses the rest")
    # the frame's rule on literal documents
    d0 = (S0, S0 + DAY)
    cid = "0x" + "a" * 64
    doc = lambda **kw: k0.jloads(json.dumps(dict(_pm(cid, S0 + 50000, "2026-10-28 14:00:00+00", ["1", "0"],
                                                     ["1", "2"], "wx", "weather_fees"), **kw)).encode("utf-8"))
    row, why = pm0_class(doc(), d0, S0 + 4 * DAY)
    ok(why is None and row["end_us"] == (S0 + 50000) * US and row["day"] == S0 and row["key"] == "series:wx" and
       row["label"] == "A" and row["kappa"] == "1/20" and row["fee"] == "weather_fees" and
       row["close_us"] == k0.us_of("2026-10-28 14:00:00+00"), "a row in the domain, its end instant kept")
    ok(pm0_class(doc(version="v2"), d0, S0 + 4 * DAY) == (row, None) and
       pm0_class(doc(version="v3"), d0, S0 + 4 * DAY) == (None, "version"), "a v2 document read as v1; v3 not")
    ok([pm0_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in ("crypto_fees_v2", "crypto_btc_5m_15m_fees",
                                                                  "sports_fees_v3", "finance_prices_fees")] ==
       ["domain"] * 4 and pm0_class(doc(feeType=None), d0, S0 + 4 * DAY)[1] is None and
       pm0_class(doc(feeType="culture_fees"), d0, S0 + 4 * DAY)[1] is None and
       pm0_class(doc(feeType="economics_fees"), d0, S0 + 4 * DAY)[1] is None, "the domain by fee type")
    ok(pm0_class(doc(slug=NAMED[3]), d0, S0 + 4 * DAY) == (None, "named") and
       pm0_class(doc(slug=NAMED[3], version="v3"), d0, S0 + 4 * DAY) == (None, "version") and
       pm0_class(doc(slug=NAMED[0], feeType="sports_fees_v3"), d0, S0 + 4 * DAY) == (None, "named") and
       len(NAMED) == 4, "the markets map section 5 names read, counted out after late and version")
    ok(pm0_class(doc(slug="polyv2-x"), d0, S0 + 4 * DAY) == (None, "pilot") and
       pm0_class(doc(slug="polyv2-x", closedTime="2026-11-05 00:00:00+00"), d0, S0 + 4 * DAY) == (None, "late") and
       pm0_class(doc(outcomePrices=json.dumps(["0.5", "0.5"])), d0, S0 + 4 * DAY) == (None, "result") and
       pm0_class(doc(endDate=iso(S0 - 10)), d0, S0 + 4 * DAY) == (None, "outside") and
       pm0_class(doc(feeType="crypto_fees_v2", outcomePrices=json.dumps(["0.5", "0.5"])), d0, S0 + 4 * DAY) ==
       (None, "result"), "the pilot after late; TZ-56a's reasons before the domain")
    ok(in_domain(None) and in_domain("weather_fees") and not in_domain("sports_fees_nfl_cfb_oct26") and
       not in_domain("crypto") and in_domain("zero_fees"), "in_domain by prefix")
    # the maker's side: the taker's turned over, at the other side's price, through TZ-56a's own checks
    end = (S0 + 50000) * US
    f = lambda oi, side, price, at: k0.jloads(json.dumps(_pt(cid, ("1", "2")[oi], oi, side, price,
                                                              (end // US) - at)).encode("utf-8"))
    ok(maker_trade(f(1, "BUY", "0.12", 100), cid, end, ["1", "2"]) == (True, Fr(22, 25), False) and
       maker_trade(f(0, "SELL", "0.90", 100), cid, end, ["1", "2"]) == (True, Fr(9, 10), False) and
       maker_trade(f(0, "BUY", "0.15", 400), cid, end, ["1", "2"]) == (False, Fr(17, 20), True) and
       maker_trade(f(1, "SELL", "0.80", 100), cid, end, ["1", "2"]) == (False, Fr(4, 5), False),
       "the maker's favourite on both sides, by a buy and a sell")
    ok(maker_trade(f(0, "BUY", "0.90", 100), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.05", 100), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.0501", 100), cid, end, ["1", "2"]) == (False, Fr(9499, 10000), False) and
       maker_trade(f(0, "BUY", "0.2001", 100), cid, end, ["1", "2"]) is None, "the maker's band, 0.95 out")
    ok(maker_trade(f(0, "BUY", "0.10", 0), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.10", -1), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.10", DAY), cid, end, ["1", "2"]) == (False, Fr(9, 10), True) and
       maker_trade(f(0, "BUY", "0.10", DAY + 1), cid, end, ["1", "2"]) is None, "the window ends at the end")
    one = f(1, "BUY", "0.12", 100)
    ok(maker_trade(one, cid, end, ["1", "2"]) is not None and one["side"] == "BUY" and
       K0_POLY_TRADE(one, cid, end, ["1", "2"]) is None, "the fill unchanged; the taker's rule does not count it")
    try:
        maker_trade(dict(one, side="HOLD"), cid, end, ["1", "2"])
        ok(False, "a side that is neither")
    except AssertionError:
        ok(True, "a side that is neither refused")
    with rule("pm0"):
        inside = (k0.poly_class is pm0_class and k0.poly_trade is maker_trade)
    try:
        with rule("pm0"):
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.poly_class is K0_POLY_CLASS and k0.poly_trade is K0_POLY_TRADE, "the rule's switch, restored")
    # the frame and the census on the synthetic world; the units and the reading
    k0.MODE[0] = "selftest"
    world = synthetic_world()
    root = os.path.join(ST_ROOT, "world")
    fake = k0.FakeNet(world)
    with rule("pm0"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, d0, k0.Source(k0.Sink(os.path.join(root + "-rf.gz")),
                                                                         fake), root + "-frame.jsonl", S0 + 4 * DAY)
    ok((rows, keys, pages) == (5, 3, 3) and reasons == {"domain": 3, "late": 1, "outside": 1, "pilot": 1,
                                                        "result": 1, "version": 1},
       "the world's frame: five rows in three series-days, every other market by reason")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    recs = read_census(root + "-census.jsonl")
    cid_of = lambda i: "0x" + ("%064x" % i)
    got = [(r["day"], r["key"], r["id"], r["group_rows"], r["reason"], r["agg"]["n"], r["agg"]["na"], r["agg"]["nb"],
            r["agg"]["sa"], r["agg"]["sb"]) for r in recs]
    ok(got == [(S0, "series:cu", cid_of(9), 2, "no_trade", 0, 0, 0, "0/1", "0/1"),
               (S0, "series:cu", cid_of(11), 2, "fee", 0, 0, 0, "0/1", "0/1"),
               (S0, "series:wx", cid_of(1), 2, None, 3, 3, 0, "129/50", "0/1"),
               (S0, "series:wx", cid_of(2), 2, None, 1, 0, 1, "0/1", "17/20"),
               (S0 + DAY, "series:po", cid_of(13), 1, None, 1, 0, 1, "0/1", "41/50")],
       "the census, row by row: the maker's acquisitions in the window and the band, a fee schedule TZ-56a reads "
       "not as the venue's counted fee, a market with no such fill no_trade")
    ok((sm["rows"], sm["keys"], sm["members"], sm["reasons"]) == (5, 3, 3, {"None": 3, "fee": 1, "no_trade": 1}) and
       sm["per_day"] == {iso(S0): 2, iso(S0 + DAY): 1} and recs[2]["pages"] == 2 and recs[2]["fetched"] == 6 and
       recs[2]["agg"]["q"] == "889/2500", "the census's summary; c(1) read over two pages, its third not asked")
    ok(len(fake.asked) == 8 and len(set(fake.asked)) == 8 and
       sum(1 for u in fake.asked if u.startswith(DATA)) == 5, "eight requests, each once: three listings, five fills")
    ok(sm["digest"] == hashlib.sha256(b"".join(census_line(r) for r in recs)).hexdigest(), "the census's digest")
    tick = iter(range(0, 10 ** 9, 4320))
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                   clock=lambda: next(tick), after=2)
    tick = iter(range(0, 10 ** 9, 4321))
    try:
        census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census2.jsonl",
               clock=lambda: next(tick), after=2)
        ok(False, "a census projected past its bound")
    except AssertionError as exc:
        ok("projected at" in str(exc) and again["digest"] == sm["digest"] and ROWS_MAX == 2500 * 16 and
           (PROJECT_ROWS, CENSUS_MAX_S) == (300, 10800), "the fail-fast: 10,800 s for five rows from two passes, "
           "10,802.5 s refused; the same bytes replayed from the kept replies")
    # c(1), A won: the maker's A at 0.88, 0.90 and 0.80; c(2), B won: B at 0.85; c(13), B won: B at 0.82
    units, ys = day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    y1, y2, y13 = (Fr(3) - Fr(129, 50)) / 3, Fr(1) - Fr(17, 20), Fr(1) - Fr(41, 50)
    ok(units[S0] == (2, 1, Fr(1), y1 / 2 + y2 / 2) and units[S0 + DAY] == (1, 1, Fr(1), y13) and
       y1 == Fr(7, 50) and [y for y, _f in ys] == [y1, y2, y13] and [f for _y, f in ys] ==
       ["weather_fees", "weather_fees", "politics_fees"], "the units: series-day weights, exact means")
    labels_seen = []
    k0_labels = k0.frame_labels
    k0.frame_labels = lambda path, ids: (labels_seen.append(set(ids)), k0_labels(path, ids))[1]
    try:
        day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    finally:
        k0.frame_labels = k0_labels
    ok(labels_seen == [{cid_of(1), cid_of(2), cid_of(13)}], "labels read for the members alone, once")
    ok(look_reading([Fr(3, 100), Fr(3, 100)], "3.8")[0] == "EARN" and
       look_reading([Fr(-3, 100), Fr(-3, 100)], "3.8")[0] == "NO EARN" and
       look_reading([Fr(1, 100), Fr(3, 100)], "3.8")[0] == "UNDECIDABLE", "the reading's three answers")
    ok(look_reading([Fr(0), Fr(2, 1000)], "2")[0] == "NO EARN" and
       look_reading([Fr(0), Fr(2, 1000)], "2", Fr(0))[0] == "UNDECIDABLE",
       "NO EARN rejects a mean of a cent or more, not of 0: a mean above 0 below a cent")
    # at the boundary: m^2 N = c^2 s^2 exactly - EARN at it, UNDECIDABLE a hair below
    ok(look_reading([Fr(0), Fr(2)], "1")[0] == "EARN" and look_reading([Fr(0), Fr(2)], "1.0000001")[0] ==
       "UNDECIDABLE" and look_reading([Fr(2), Fr(-2)], "0.1")[0] == "UNDECIDABLE", "the boundary, exact")
    m = [Fr(3, 100) + Fr(k, 1000) for k in range(16)]
    r, mm, s2 = look_reading(m, T_CRIT[15])
    ok(r == "EARN" and mm == Fr(3, 80) and s2 == Fr(340, 15 * 10 ** 6) and t_text(mm, s2, 16) == "31.506302" and
       t_text(Fr(0), Fr(0), 16) == "nan" and t_text(-mm, s2, 16) == "-31.506302",
       "a look of 16 days, its t at six decimals")
    ok(all(abs(t_tail(float(Fr(T_CRIT[nu])), nu) * 1200 - 1) < 1e-9 for nu in T_CRIT) and
       abs(t_tail(2.131449545559323, 15) - 0.025) < 1e-12, "each critical t's tail is 1/1200 by this file's t_tail")
    ok(census_line({"day": 1, "key": "k", "id": "i", "reason": None, "group_rows": 3,
                    "agg": {"n": 3, "na": 2, "nb": 1, "sa": "17/10", "sb": "4/5", "q": "13/50"}}) ==
       b"1|k|i|member|3|3|2|1|17/10|4/5|13/50\n" and
       census_line({"day": 1, "key": "k", "id": "i", "reason": "no_trade", "group_rows": 3,
                    "agg": {"n": 0, "na": 0, "nb": 0, "sa": "0/1", "sb": "0/1", "q": "0/1"}}) ==
       b"1|k|i|no_trade|3|0|0|0|0/1|0/1|0/1\n", "the census digest's line, field by field")
    ok(agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}})[0] == len(REH_FIGURES) and
       agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": dict({k: 1 for k in REH_FIGURES}, digest=2)})[0] ==
       len(REH_FIGURES) - 1, "the agreement finds a figure apart")
    plan = release_plan()
    ok(len(plan) == 9 and len({p[0] for p in plan}) == 9 and all(p[0].startswith("tz74-") for p in plan) and
       all(k0._under(p[1], WORK) for p in plan), "the Release's nine assets")
    ok(k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoTZ/TZ-74-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoReports/TZ-74-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 10 and len(PROBES) == 2 and FRAME_REASONS[:4] == ("late", "version", "pilot", "named")
       and FRAME_REASONS[-1] == "domain", "the rehearsal's figures, the probes and the reasons")
    shutil.rmtree(ST_ROOT)
    for p in (root + "-rf.gz", root + "-rc.gz"):
        ok(not os.path.exists(p), "the self-test's tree removed: %s" % p)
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
             "still": k0.mode_still, "probe": mode_probe, "rehearse": mode_rehearse, "agree": mode_agree,
             "frame": mode_frame, "census": mode_census, "recensus": mode_recensus, "score": mode_score,
             "pack": mode_pack, "verify": k0.mode_verify}
    try:
        if mode in ("rehearse", "agree", "frame", "census", "recensus", "score", "pack"):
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
        sys.stderr.write("tz74: %s\n" % exc)
        sys.exit(1)
