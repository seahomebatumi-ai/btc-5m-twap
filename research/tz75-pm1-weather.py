#!/usr/bin/env python3
"""TZ-75 - PM1's gate: on Polymarket's weather markets, does a post-only bid for the favourite one tick above the best
bid - first in its queue - earn, held to settlement, by days, on fifty-five past days no one has read? PM0 read the
makers' side of the favourite EARN by days on 2026-12-01 to 2026-12-16 (TZ-74), its money mostly weather's; explored on
those days, a queue ahead of a bid took the edge, and a bid one tick above the best bid stands first in its queue (map
section 7 items 257 and 259). This file measures PM1's rule as item 259 fixed it before any of its days was read: on
the weather markets - feeType weather_fees - ending 2026-09-02 to 2026-10-26 and created on or after 2026-09-02, each
member's money is the first taker order in its window [endDate - 86,400 s, endDate) that gave a maker the favourite at
a traded price p in [0.80, 0.95), counted at p plus one tick, held to settlement, no fee. Every such market is read - a
census, no draw - and each day with at least ten members is one unit, its members' mean weighed by their series-days'
shares; the units are read once by a one-sided t at 1/400 an answer. The frame, the maker's side, the window and the
t-test are TZ-74's committed instrument, research/tz74-pm0-maker.py, loaded by its SHA-256 from this file's directory,
over TZ-56a's, which it loads the same way; this file writes the weather class, the created and tick tests, the
census of each member's band fills, the first fill and its tick, the units and the reading.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-75 specification or report on origin/main
    selftest      TZ-74's 46 checks on this host, TZ-56a's 67 among them, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Polymarket endpoint the run reads, through TZ-56a's request function (G-PROBE)
    rehearse      2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its
                  figures for agree
    agree         G-REHEARSAL: rehearse's figures against the reference's, Appendix B's, on the same kept replies
    frame         the frame over the fifty-five days, every reply kept (G-FRAME)
    census        every row's band fills, every reply kept (G-CENSUS)
    recensus      the frame and the census again from the kept replies alone, byte for byte (DETERMINISM)
    score         the reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-75 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, rehearse, frame and census
alone; api.github.com, github.com and its download hosts in verify, anonymously; git against origin. Three audit hooks
- TZ-56a's and TZ-74's, installed when their files are loaded, and this file's - each refuse every open, listing,
request and process TZ-75 section 2 does not give the running mode. It writes under /root/tz75-work/ and, in reclaim,
new files in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert
failed, and its message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-75-pm1-weather.md. The TZ is the specification.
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
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz75: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz75-pm1-weather.py"

# ---- TZ-74's instrument, by its SHA-256 (map section 0: a frozen row), and TZ-56a's through it -----------------------

T74_NAME = "tz74-pm0-maker.py"
T74_SHA256 = "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7"


def load_t74(path):
    """TZ-74's instrument, executed from the very bytes whose SHA-256 is asserted; it loads TZ-56a's file beside it
    by that file's SHA-256, and both their audit hooks are installed then and govern this process beside this
    file's."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T74_SHA256, "BLOCKED: %s sha256 %s, required %s" % (path, got, T74_SHA256)
    mod = types.ModuleType("tz74")
    mod.__file__ = path
    sys.modules["tz74"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t74 = load_t74(os.path.join(HERE, T74_NAME))
k0 = t74.k0

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

MAP_REVISION = "2026-12-19-d"
MAP_ROWS = {"frozen": 95, "tracked": 2, "reported": 1}
NUMBER = "TZ-75-"
OWN_TZ = "CryptoTZ/TZ-75-pm1-weather.md"
VENUE = "polymarket"
DAY, US = k0.DAY, k0.US
P0 = 1788307200              # 2026-09-02 00:00:00 UTC, the first day
DAYS = tuple(P0 + i * DAY for i in range(55))      # 2026-09-02 ... 2026-10-26
CLOSED_BY = DAYS[-1] + DAY + 129600     # 2026-10-28 12:00:00 UTC: a market closed after it is late, not a row
CREATED_MIN = P0             # created at or after 2026-09-02 00:00:00 UTC: after the snapshot of 09-01 (map section 5)
WEATHER = "weather_fees"     # the robot's class: this fee type exactly (map section 7 item 259 (a))
TICKS = (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10000))     # the venue's ticks; another tick is `tick`
CENT = Fr(1, 100)            # the venue's default tick: a member with no sub-cent fill in its window is counted at it
HOLD_S = k0.HOLD_S           # 86,400: a member's window, [endDate - 86,400 s, endDate)
DELTA = k0.DELTA             # 1/100: NO EARN rejects a mean of at least a cent
ALPHA = Fr(1, 400)           # one look, one answer
# the one-sided critical t at 1/400, its degrees of freedom the units less one: mpmath 1.4.1 at 50 digits, rounded up
# at the 20th significant digit, so that the tail at the literal is at most 1/400 (TZ-75 section 4.6)
T_CRIT = {29: "3.0380467448491750043", 30: "3.0297982236482426711", 31: "3.0221178343096847085",
          32: "3.0149488883545026125", 33: "3.0082419901232793187", 34: "3.0019539014540749412",
          35: "2.9960466119017922827", 36: "2.9904865723842787081", 37: "2.9852440597161730651",
          38: "2.9802926466868225225", 39: "2.9756087577929874603", 40: "2.9711712949060725542",
          41: "2.9669613203650946564", 42: "2.9629617874787038276", 43: "2.9591573103669319879",
          44: "2.9555339666050705216", 45: "2.9520791273444186200", 46: "2.9487813105498912782",
          47: "2.9456300537673275317", 48: "2.9426158034554674945", 49: "2.9397298184209280525",
          50: "2.9369640853037625462", 51: "2.9343112443954839328", 52: "2.9317645243457107590",
          53: "2.9293176845395944139", 54: "2.9269649641151637905"}
MIN_MEMBERS = 10             # members a day: a day with fewer is not a unit
MIN_UNITS = 30               # units: fewer is BLOCKED
QS = (5, 20, 50)             # barred: the first band fill whose taker order exceeds Q shares
ROWS_MAX = 82500             # the frame's rows at most, 1,500 a day: a larger frame is BLOCKED (TZ-75 section 6)
PROJECT_ROWS, CENSUS_MAX_S = 300, 18000    # census's fail-fast: its time projected after 300 rows, at most 5 h
REH_DAY = 1795824000         # 2026-11-28 00:00:00 UTC: the rehearsal's day, read already (TZ-74, map section 5)
REH_DAYS = (REH_DAY,)
REH_CLOSED_BY = REH_DAY + DAY + 129600      # 2026-11-30 12:00:00 UTC
REH_FIGURES = ("rows", "keys", "reasons", "pages", "requests", "census_reasons", "members", "sub_cent", "digest",
               "weight", "day_mean")
CENSUS_REASONS = ("fee", "no_trade")

UA = "btc-5m-twap-tz75"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_HOSTS = t74.GH_HOSTS
REPO = k0.REPO
TAG = "tz-75-pm1-inputs"

WORK = "/root/tz75-work"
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
BRANCH = "tz-75-pm1-weather"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 4361691000      # free bytes while writing: the host's 2,000,000,000 and a day of the consumer's drain
DISK_GATE = 6361691000       # free bytes at a mode's start: the floor and this run's bound, 2,000,000,000

FRAME, CENSUS = "frame-polymarket.jsonl", "census-polymarket.jsonl"
RAW_FRAME, RAW_CENSUS = "raw-frame-polymarket.jsonl.gz", "raw-census-polymarket.jsonl.gz"

# ---- TZ-56a's and TZ-74's code pointed at this TZ: its paths, its identity, its floors ------------------------------

K0_SET = {"WORK": WORK, "WT": WT, "STATE": STATE, "LEDGER": LEDGER, "RUN": RUN, "REHEARSAL": REH,
          "REDRAW": RECENSUS, "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
          "VERIFY_FILE": VERIFY_FILE, "BRANCH": BRANCH, "TAG": TAG, "UA": UA, "HEADERS": HEADERS,
          "MAP_REVISION": MAP_REVISION, "MAP_ROWS": MAP_ROWS, "NUMBER": NUMBER, "OWN_TZ": OWN_TZ,
          "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE}
T74_SET = {"WORK": WORK, "WT": WT, "STATE": STATE, "LEDGER": LEDGER, "RUN": RUN, "REH": REH, "RECENSUS": RECENSUS,
           "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
           "VERIFY_FILE": VERIFY_FILE, "INSTRUMENT_FIGURES": INSTRUMENT_FIGURES,
           "REFERENCE_FIGURES": REFERENCE_FIGURES, "ST_ROOT": WORK + "/selftest-tz74"}
# TZ-74's own identity, which its self-test asserts of TZ-56a's code: set there for that self-test alone
T74_IDENTITY = ("UA", "HEADERS", "MAP_REVISION", "MAP_ROWS", "NUMBER", "OWN_TZ", "DISK_FLOOR", "DISK_GATE", "TAG",
                "BRANCH")
for _name, _value in K0_SET.items():
    setattr(k0, _name, _value)
for _name, _value in T74_SET.items():
    setattr(t74, _name, _value)

# ---- this file's audit hook: TZ-75 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
MODES = ("fingerprint", "number", "selftest", "still", "scratch", "probe", "rehearse", "agree", "frame", "census",
         "recensus", "score", "pack", "verify", "reclaim")
NET = {"probe": VENUE_HOSTS, "rehearse": VENUE_HOSTS, "frame": VENUE_HOSTS, "census": VENUE_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-75 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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
load_state, save_state = k0.load_state, k0.save_state
fr_text, fr_of, dec = k0.fr_text, k0.fr_of, k0.dec


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the frame's rule: TZ-74's, then the weather class, the creation and the tick (TZ-75 section 1) -----------------

FRAME_REASONS = t74.FRAME_REASONS + ("weather", "created", "tick")


def tick_of(v):
    """A document's orderPriceMinTickSize as an exact fraction where it is one of the venue's ticks; else None.
    Pure."""
    if isinstance(v, bool) or not isinstance(v, (int, k0.D, str)):
        return None
    try:
        t = Fr(v)
    except (ValueError, ZeroDivisionError):
        return None
    return t if t in TICKS else None


def pm1_class(m, days, closed_by):
    """A listed market under PM1's frame: TZ-74's pm0_class - TZ-56a's rule, v2 read as v1, the pilot and the named
    markets out, the domain - then a fee type other than weather_fees counted `weather`, a market created before
    CREATED_MIN or with no creation counted `created`, and one whose document gives no tick of the venue's counted
    `tick`; a row kept carries its creation's instant and its document's tick. Pure."""
    row, why = t74.pm0_class(m, days, closed_by)
    if row is None:
        return None, why
    if row["fee"] != WEATHER:
        return None, "weather"
    c = m.get("createdAt")
    c_us = k0.us_of(c) if isinstance(c, str) and c else None
    if c_us is None or c_us < CREATED_MIN * US:
        return None, "created"
    t = tick_of(m.get("orderPriceMinTickSize"))
    if t is None:
        return None, "tick"
    return dict(row, created_us=c_us, tick=fr_text(t)), None


# ---- the census: every row's band fills, in reply order, and whether its window traded below a cent ------------------


class Recorder:
    """One row's fills as TZ-56a's poly_market reads them, newest first: every fill that gave a maker the favourite in
    the window and the band - TZ-74's maker_trade - kept in reply order as [timestamp, the maker's side, its price,
    the taker's size], and whether any fill of the window, whatever its price, traded at a price that is not a whole
    cent. The fill is not changed."""

    def __init__(self, end_us):
        self.end_us, self.fills, self.sub_cent = end_us, [], False

    def trade(self, x, cid, end_us, tokens):
        assert end_us == self.end_us, "a fill of another row"
        hit = t74.maker_trade(x, cid, end_us, tokens)
        if end_us - HOLD_S * US <= int(x["timestamp"]) * US < end_us and (Fr(x["price"]) * 100).denominator != 1:
            self.sub_cent = True
        if hit is not None:
            side_a, p, _slow = hit
            size = Fr(x["size"])
            assert size > 0, "a fill of size %s" % size
            self.fills.append([int(x["timestamp"]), "A" if side_a else "B", fr_text(p), fr_text(size)])
        return hit


REC = [None]


def pm1_trade(x, cid, end_us, tokens):
    return REC[0].trade(x, cid, end_us, tokens)


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `pm1` - its poly_class and poly_trade this file's, which its build_frame and
    poly_market call by name - or `k0`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("pm1", "k0"), name
    k0.poly_class, k0.poly_trade = (pm1_class, pm1_trade) if name == "pm1" else (t74.K0_POLY_CLASS,
                                                                                  t74.K0_POLY_TRADE)
    try:
        yield
    finally:
        k0.poly_class, k0.poly_trade = t74.K0_POLY_CLASS, t74.K0_POLY_TRADE
        REC[0] = None


def census_line(r):
    """A census record's line of the label-free text census's digest hashes, in TZ-75 section 4.1's format. Pure."""
    fills = ",".join("%d:%s:%s:%s" % tuple(f) for f in r["fills"])
    return ("%d|%s|%s|%s|%d|%d|%d|%s\n" % (r["day"], r["key"], r["id"], r["reason"] or "member", r["group_rows"],
                                           1 if r["sub_cent"] else 0, len(r["fills"]), fills)).encode("utf-8")


def census(frame_path, src, out_path, clock=None, after=PROJECT_ROWS):
    """Every row of the frame in file order, each read by TZ-56a's poly_market under PM1's rule with its window ending
    at its endDate: one line a row - its day, key, id, its series-day's rows, its reason or none, its band fills in
    reply order, whether its window traded below a cent, pages and fills read - written as it is made; a first run
    writes the file, a later run must write the same bytes. After `after` rows its time for all of them is projected
    and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    clock = clock or time.monotonic
    fx = k0.FrameIndex(frame_path)
    t0 = clock()
    try:
        why, dig, n, members, per_day, sub = collections.Counter(), hashlib.sha256(), 0, 0, collections.Counter(), 0
        with rule("pm1"), open(out_path + ".tmp", "wb") as fd:
            for gi in range(len(fx)):
                day, key, start, count = fx.group(gi)
                for ri in range(start, start + count):
                    row = fx.row(ri)
                    assert (row["day"], row["key"]) == (day, key) and "end_us" in row, "a row outside its group"
                    REC[0] = Recorder(row["end_us"])
                    reason, a, _kappa, pages, fetched, fee = k0.poly_market(dict(row, close_us=row["end_us"]), src,
                                                                           None)
                    rec_, REC[0] = REC[0], None
                    assert reason in (None,) + CENSUS_REASONS, "a census reason %r" % (reason,)
                    assert len(rec_.fills) == a["n"], "the recorder holds %d fills, the sums %d" % (len(rec_.fills),
                                                                                                  a["n"])
                    rec = {"day": day, "key": key, "id": row["id"], "group_rows": count, "reason": reason,
                           "fills": rec_.fills, "sub_cent": rec_.sub_cent, "pages": pages, "fetched": fetched,
                           "fee": fee}
                    fd.write(k0.jline(rec))
                    dig.update(census_line(rec))
                    why[str(reason)] += 1
                    members += reason is None
                    per_day[day] += reason is None
                    sub += reason is None and rec_.sub_cent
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
                "digest": dig.hexdigest(), "sha256": sha, "sub_cent": sub,
                "per_day": {iso(d): per_day[d] for d in sorted(per_day)}}
    finally:
        fx.close()


# ---- a member's money, the units and the reading (TZ-75 section 1 and 4.6) -----------------------------------------


def first_fill(fills, q=0):
    """The first band fill whose taker size exceeds q: the earliest timestamp, and among fills of that second the
    last in reply order - the reply is newest first. None where no fill qualifies. Pure."""
    best = None
    for i, f in enumerate(fills):
        if fr_of(f[3]) > q and (best is None or f[0] <= fills[best][0]):
            best = i
    return None if best is None else fills[best]


def member_tick(tick, sub_cent):
    """The tick a member is counted at: its document's where its window traded below a cent, else at least a cent.
    Pure."""
    t = fr_of(tick) if isinstance(tick, str) else Fr(tick)
    return t if sub_cent else max(t, CENT)


def member_y(fill, label, tick):
    """The money a share of a bid one tick above the price p the first fill paid, held to settlement, no fee:
    1{its side won} - (p + tick). Pure."""
    return (1 if fill[1] == label else 0) - (fr_of(fill[2]) + tick)


def frame_fields(path, ids):
    """The label and the tick of the rows whose ids are in `ids`, read from the frame file: score and rehearse alone
    call it."""
    found = {}
    with open(path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["id"] in ids:
                found[r["id"]] = (r["label"], r["tick"])
    assert set(found) == set(ids), "labels missing for %d ids" % (len(set(ids) - set(found)))
    return found


def variants():
    """The money's variants: the rule's, and barred - with no tick, and behind Q shares. Pure."""
    return [("rule", 0, True)] + [("no_tick", 0, False)] + [("q%d" % q, q, True) for q in QS]


def day_units(frame_path, census_path, days):
    """Each day's figures from the census and the frame's labels and ticks, by variant: its members, its series-days
    with a member, the sum of its members' weights - each the inverse of its series-day's rows - and its mean money
    a share, sum(w y) / sum(w); a member of a variant is a row with a band fill that variant counts. Exact. Returns
    ({variant: {day: (members, groups, weight, mean)}}, the rule's members' y and sub-cent, in census order)."""
    recs = []
    with open(census_path, "rb") as fh:     # a line at a time: the members alone are kept
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                recs.append({k: r[k] for k in ("day", "key", "id", "group_rows", "fills", "sub_cent")})
    fields = frame_fields(frame_path, {r["id"] for r in recs})
    acc = {v: {d: [0, set(), Fr(0), Fr(0)] for d in days} for v, _q, _t in variants()}
    ys = []
    for r in recs:
        assert r["day"] in days, "a member outside the days"
        label, tick = fields[r["id"]]
        mt = member_tick(tick, r["sub_cent"])
        w = Fr(1, r["group_rows"])
        for v, q, ticked in variants():
            f = first_fill(r["fills"], q)
            if f is None:
                assert v != "rule", "a member with no band fill"
                continue
            y = member_y(f, label, mt if ticked else Fr(0))
            a = acc[v][r["day"]]
            a[0] += 1
            a[1].add(r["key"])
            a[2] += w
            a[3] += w * y
            if v == "rule":
                ys.append((y, r["sub_cent"]))
    units = {v: {d: (a[0], len(a[1]), a[2], (a[3] / a[2]) if a[0] else None) for d, a in by.items()}
             for v, by in acc.items()}
    return units, ys


def unit_days(by_day, days):
    """The days that are units: at least MIN_MEMBERS members. Pure."""
    return [d for d in days if by_day[d][0] >= MIN_MEMBERS]


def reading_of(by_day, days):
    """The reading over the units' means: BLOCKED below MIN_UNITS units; else TZ-74's look_reading at T_CRIT of the
    units less one. Returns (reading, units, mean, s^2, df)."""
    ud = unit_days(by_day, days)
    assert len(ud) >= MIN_UNITS, "BLOCKED: %d units, below %d" % (len(ud), MIN_UNITS)
    df = len(ud) - 1
    assert df in T_CRIT, "BLOCKED: %d degrees of freedom outside the table" % df
    reading, m, s2 = t74.look_reading([by_day[d][3] for d in ud], T_CRIT[df], DELTA)
    return reading, ud, m, s2, df


# ---- the rehearsal: a day read already, under this file's rules, against the reference (TZ-75 section 4.1) ---------


def phase(days, root, closed_by, live, label):
    """The frame and the census of `days` under `root`: the kept replies replayed and, where live, the network beside
    them. Returns their summaries."""
    os.makedirs(root, exist_ok=True)
    net = k0.Net() if live else None
    fpath, cpath = os.path.join(root, FRAME), os.path.join(root, CENSUS)
    t0 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_FRAME)), net)
    with rule("pm1"):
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
            "census_reasons": sm["reasons"], "members": sm["members"], "sub_cent": sm["sub_cent"],
            "digest": sm["digest"], "frame_sha256": sha256_file(fpath), "census_sha256": sm["sha256"],
            "per_day": sm["per_day"]}


def mode_rehearse():
    """2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its figures -
    the frame's rows, series-days, other markets by reason and pages, the census's requests, reasons, members, members
    whose window traded below a cent and label-free SHA-256, and the day's members' weight and mean money under the
    rule - written with the kept-reply files' SHA-256 to rehearsal/instrument.json, which agree compares with the
    reference's."""
    k0.floor_check()
    s = phase(REH_DAYS, REH, REH_CLOSED_BY, True, "rehearsal")
    units, _ys = day_units(os.path.join(REH, FRAME), os.path.join(REH, CENSUS), REH_DAYS)
    n, g, w, mean = units["rule"][REH_DAY]
    assert n > 0, "BLOCKED: the rehearsal's day has no member"
    doc = {"figures": {"rows": s["rows"], "keys": s["keys"], "reasons": s["reasons"], "pages": s["pages"],
                       "requests": s["requests"], "census_reasons": s["census_reasons"], "members": s["members"],
                       "sub_cent": s["sub_cent"], "digest": s["digest"], "weight": fr_text(w),
                       "day_mean": fr_text(mean)},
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


def clock_gate():
    now = time.time()
    assert now >= CLOSED_BY, "BLOCKED: %s is before %s" % (utc(now), utc(CLOSED_BY))
    out("now %s, after %s" % (utc(now), utc(CLOSED_BY)))


def mode_frame():
    """G-FRAME: the frame over the fifty-five days under this file's rule, every reply kept; resumes from its kept
    replies. At most ROWS_MAX rows, and at least MIN_UNITS days with MIN_MEMBERS rows - else no census could reach
    MIN_UNITS units."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, FRAME)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME)), net)
    t0 = time.monotonic()
    with rule("pm1"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert rows <= ROWS_MAX, "BLOCKED: G-FRAME: %d rows, above %d" % (rows, ROWS_MAX)
    big = sum(1 for d in DAYS if per_day[d] >= MIN_MEMBERS)
    assert big >= MIN_UNITS, "BLOCKED: G-FRAME: %d days with at least %d rows, below %d" % (big, MIN_MEMBERS,
                                                                                         MIN_UNITS)
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: %d rows, at most %d; %d of the %d days with at least %d rows" % (rows, ROWS_MAX, big, len(DAYS),
                                                                                      MIN_MEMBERS))


def mode_census():
    """G-CENSUS: every row's band fills, every reply kept; resumes from its kept replies. At least MIN_UNITS days hold
    at least MIN_MEMBERS members."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    fpath = os.path.join(RUN, FRAME)
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS)), net)
    t0 = time.monotonic()
    sm = census(fpath, src, os.path.join(RUN, CENSUS))
    out("polymarket census: %d rows, %d members, %d of them below a cent; %s; %d requests, %d replayed, %d new, %.0f s; "
        "retries %s" % (sm["rows"], sm["members"], sm["sub_cent"], sm["reasons"], src.i, src.kept, src.live,
                        time.monotonic() - t0, dict(net.retries)))
    out("polymarket members by day: %s" % {iso(d): sm["per_day"].get(iso(d), 0) for d in DAYS})
    units = sum(1 for d in DAYS if sm["per_day"].get(iso(d), 0) >= MIN_MEMBERS)
    assert units >= MIN_UNITS, "BLOCKED: G-CENSUS: %d days with at least %d members, below %d" % (units, MIN_MEMBERS,
                                                                                               MIN_UNITS)
    st["census"] = {"rows": sm["rows"], "members": sm["members"], "reasons": sm["reasons"], "sha256": sm["sha256"],
                    "digest": sm["digest"], "requests": src.i, "units": units, "at": utc(time.time())}
    save_state(st)
    out("G-CENSUS PASS: %d rows read; %d of the %d days with at least %d members" % (sm["rows"], units, len(DAYS),
                                                                                  MIN_MEMBERS))


def mode_recensus():
    """DETERMINISM: the frame and the census built again from the kept replies alone, no request, each file byte for
    byte the one frame and census wrote."""
    st = load_state()
    os.makedirs(RECENSUS, exist_ok=True)
    fb, cb = os.path.join(RECENSUS, FRAME), os.path.join(RECENSUS, CENSUS)
    with rule("pm1"):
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
    rehearsal and the rebuild have passed, and this file's commit is on origin (TZ-75 section 2 item 8)."""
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


def variant_line(by_day, days):
    """A barred variant's figures over its own units: units, the mean of their means, the t against 0. Pure."""
    ud = unit_days(by_day, days)
    if len(ud) < 2:
        return {"units": len(ud)}
    means = [by_day[d][3] for d in ud]
    m = sum(means, Fr(0)) / len(means)
    s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
    return {"units": len(ud), "mean_12": dec(m), "t": t74.t_text(m, s2, len(ud)),
            "units_positive": sum(1 for x in means if x > 0)}


def score_doc(frame_path, census_path, days):
    """The reading's document: each day's figures under the rule and whether it is a unit, the t over the units'
    means against 0 and against DELTA, the critical t and the reading; barred, deciding nothing - the variants with no
    tick and behind 5, 20 and 50 shares over their own units, the members' mean unweighted, and the members whose
    window traded below a cent."""
    units, ys = day_units(frame_path, census_path, days)
    rule_u = units["rule"]
    reading, ud, m, s2, df = reading_of(rule_u, days)
    means = [rule_u[d][3] for d in ud]
    return {"days": len(days), "units": len(ud), "df": df, "t_crit": T_CRIT[df], "alpha": fr_text(ALPHA),
            "by_day": {iso(d): {"members": rule_u[d][0], "series_days": rule_u[d][1], "weight": fr_text(rule_u[d][2]),
                                "mean": None if rule_u[d][3] is None else fr_text(rule_u[d][3]),
                                "mean_12": None if rule_u[d][3] is None else dec(rule_u[d][3]),
                                "unit": d in ud} for d in days},
            "mean": fr_text(m), "mean_12": dec(m), "var": fr_text(s2), "var_12": dec(s2),
            "t_earn": t74.t_text(m, s2, len(ud)), "t_no_earn": t74.t_text(m - DELTA, s2, len(ud)),
            "units_positive": sum(1 for x in means if x > 0), "reading": reading,
            "barred": {"members": len(ys), "members_mean_12": dec(sum((y for y, _s in ys), Fr(0)) / len(ys)),
                       "members_below_a_cent": sum(1 for _y, s in ys if s),
                       "variants": {v: variant_line(units[v], days) for v, _q, _t in variants() if v != "rule"}}}


def mode_score():
    """PM1's gate: the day units, the two t's against the critical t and the reading, and the barred figures; written
    once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = score_doc(os.path.join(RUN, FRAME), os.path.join(RUN, CENSUS), DAYS)
    for d, u in doc["by_day"].items():
        out("day %s: %d members in %d series-days, weight %s, mean money a share %s%s" % (
            d, u["members"], u["series_days"], dec(fr_of(u["weight"]), 6), u["mean_12"],
            "" if u["unit"] else " - not a unit"))
    out("over %d units of %d days: mean of the unit means %s a share, variance %s; t against 0 %s, against %s %s; "
        "critical t %s at %s, %d degrees of freedom; units above 0: %d" % (
            doc["units"], doc["days"], doc["mean_12"], doc["var_12"], doc["t_earn"], dec(DELTA, 2), doc["t_no_earn"],
            doc["t_crit"], doc["alpha"], doc["df"], doc["units_positive"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: "
        "%s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the frame and the census gzipped, every kept reply - the run's and the
    rehearsal's - and the score as they are, and the rehearsal's two figure files. Pure."""
    return [("tz75-frame-polymarket.jsonl.gz", os.path.join(RUN, FRAME), "gzip"),
            ("tz75-census-polymarket.jsonl.gz", os.path.join(RUN, CENSUS), "gzip"),
            ("tz75-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, RAW_FRAME), "link"),
            ("tz75-raw-census-polymarket.jsonl.gz", os.path.join(RUN, RAW_CENSUS), "link"),
            ("tz75-rehearsal-raw-frame-polymarket.jsonl.gz", os.path.join(REH, RAW_FRAME), "link"),
            ("tz75-rehearsal-raw-census-polymarket.jsonl.gz", os.path.join(REH, RAW_CENSUS), "link"),
            ("tz75-rehearsal-instrument.json", INSTRUMENT_FIGURES, "link"),
            ("tz75-rehearsal-reference.json", REFERENCE_FIGURES, "link"),
            ("tz75-score.json", os.path.join(RUN, "score.json"), "link")]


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
    notes = ("TZ-75 PM1's gate: a bid one tick above the best bid for the favourite on Polymarket's weather markets, by "
             "days - the frame of the weather markets ending 2026-09-02 to 2026-10-26 created on or after 2026-09-02, "
             "the census of their band fills and every venue reply they rest on, the score, and the rehearsal of "
             "2026-11-28 with both its figure files. Instrument research/tz75-pm1-weather.py at %s, over "
             "research/tz74-pm0-maker.py and research/tz56-k0-favourite.py. Every reply is one gzip member of one "
             "JSON line: url, bytes, sha256, body.\n" % commit)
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


# ---- the self-test: TZ-74's on this host, then this file's on literals and temporary trees -------------------------

ST_ROOT = WORK + "/selftest"
S0 = k0.S0                   # 2026-10-28 00:00:00 UTC: the synthetic world's first day; two days


@contextlib.contextmanager
def t74_identity():
    """TZ-56a's code under TZ-74's own identity - its headers, map, number, floors, tag and branch - for TZ-74's
    self-test alone, which asserts them; this TZ's again after, whatever the exit. The paths stay this TZ's."""
    saved = {k: getattr(k0, k) for k in T74_IDENTITY}
    for k in T74_IDENTITY:
        setattr(k0, k, getattr(t74, k))
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(k0, k, v)


def _pm(cid, end, closed, prices, tokens, key, fee="weather_fees", version="v1", slug=None, exponent=1,
        created="2026-10-27T09:00:00.25Z", tick=0.001):
    d = {"conditionId": cid, "endDate": iso(end), "closedTime": closed, "version": version, "slug": slug or "m",
         "outcomePrices": json.dumps(prices), "clobTokenIds": json.dumps(tokens),
         "outcomes": json.dumps(["Yes", "No"]), "events": [{"slug": "ev-" + key, "series": [{"slug": key}]}],
         "feesEnabled": True, "feeSchedule": {"exponent": exponent, "rate": 0.05, "takerOnly": True},
         "feeType": fee, "orderPriceMinTickSize": tick}
    if created is not None:
        d["createdAt"] = created
    return d


def _pt(cid, tok, oi, side, price, ts, size):
    return {"condition_id": cid, "token_id": tok, "outcome_index": oi, "side": side, "price": price,
            "timestamp": ts, "outcome": "x", "size": size}


def synthetic_world():
    """PM1's synthetic replies over two days: every reason of the frame and the census met at least once, a tie of
    timestamps, sizes on both sides of every Q, and a window traded below a cent beside one that is not."""
    P = {}
    b = lambda o: json.dumps(o).encode("utf-8")
    p_list = lambda d, cur: k0.listing_url(VENUE, d, cur)
    c = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    ok_closed = "2026-10-28 14:00:00+00"
    P[p_list(S0, None)] = b({"markets": [
        _pm(c(1), e1, ok_closed, ["1", "0"], ["11", "12"], "wx"),
        _pm(c(2), e1, ok_closed, ["0", "1"], ["13", "14"], "wx", version="v2"),
        _pm(c(3), e1, ok_closed, ["1", "0"], ["15", "16"], "cr", fee="crypto_fees_v2"),
        _pm(c(4), e1, ok_closed, ["1", "0"], ["17", "18"], "cu", fee="culture_fees"),
        _pm(c(5), e1, ok_closed, ["1", "0"], ["19", "20"], "wx", created="2026-08-20T10:00:00Z"),
        _pm(c(6), e1, ok_closed, ["1", "0"], ["21", "22"], "wx", tick=None),
        _pm(c(7), e1, ok_closed, ["1", "0"], ["23", "24"], "polyv2-soak", version="v2")],
        "next_cursor": "q2"})
    P[p_list(S0, "q2")] = b({"markets": [
        _pm(c(8), e1, "2026-11-05 00:00:00+00", ["1", "0"], ["25", "26"], "wx"),
        _pm(c(9), e1, ok_closed, ["1", "0"], ["27", "28"], "wy", exponent=2),
        _pm(c(10), e1, ok_closed, ["0", "1"], ["29", "30"], "wx"),
        _pm(c(11), e1, ok_closed, ["0.5", "0.5"], ["31", "32"], "wx"),
        _pm(c(1), e1, ok_closed, ["1", "0"], ["11", "12"], "wx")]})
    P[p_list(S0 + DAY, None)] = b({"markets": [
        _pm(c(12), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["33", "34"], "wx", tick=0.01),
        _pm(c(13), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["35", "36"], "wx", created=None)]})
    t = lambda cid, cur: DATA + "/v2/trades?condition=%s&taker_only=true&limit=1000%s" % (
        cid, "&cursor=" + cur if cur else "")
    # c(1), A won, tick 0.001: f1 after the end, a sub-cent price that counts nothing; f2 a buy of B at 0.12 - the
    # maker's A at 0.88, 3 shares; f3 a sale of A at 0.873 - the maker's A at 0.873, 30 shares, below a cent; f4 a buy
    # of A at 0.85 - the maker's B at 0.15, out of the band; page 2: f5 and f6 of one second, the maker's A at 0.90 (25
    # shares) and 0.89 (4 shares); f7 before the window. The first fill: f6, the last of its second in reply order; the
    # first above 5 and 20 shares: f5; none above 50.
    P[t(c(1), None)] = b({"data": [_pt(c(1), "11", 0, "BUY", 0.105, e1 + 100, 10),
                                   _pt(c(1), "12", 1, "BUY", 0.12, e1 - 100, 3),
                                   _pt(c(1), "11", 0, "SELL", 0.873, e1 - 200, 30),
                                   _pt(c(1), "11", 0, "BUY", 0.85, e1 - 300, 10)],
                          "pagination": {"next_cursor": "r2"}})
    P[t(c(1), "r2")] = b({"data": [_pt(c(1), "12", 1, "BUY", 0.10, e1 - 400, 25),
                                   _pt(c(1), "12", 1, "BUY", 0.11, e1 - 400, 4),
                                   _pt(c(1), "12", 1, "BUY", 0.15, e1 - DAY - 1, 50)],
                          "pagination": {"next_cursor": "r3"}})
    # c(2), a v2 document, B won, tick 0.001 but no fill of the window below a cent: g1 a buy of A at 0.05 - the
    # maker's B at 0.95, out; g2 a sale of B at 0.85 - the maker's B at 0.85, 7 shares; g3 a buy of A at 0.12 - the
    # maker's B at 0.88, 100 shares, the first; counted at a cent
    P[t(c(2), None)] = b({"data": [_pt(c(2), "13", 0, "BUY", 0.05, e1 - 10, 10),
                                   _pt(c(2), "14", 1, "SELL", 0.85, e1 - 20, 7),
                                   _pt(c(2), "13", 0, "BUY", 0.12, e1 - 30, 100)],
                          "pagination": {"next_cursor": None}})
    # c(9): its fee schedule is not the venue's - fee, unread. c(10), B won: one fill at 0.505, below a cent, out of the
    # band - no_trade
    P[t(c(10), None)] = b({"data": [_pt(c(10), "29", 0, "BUY", 0.505, e1 - 50, 10)],
                           "pagination": {"next_cursor": None}})
    # c(12), B won, tick 0.01: a buy of A at 0.18 - the maker's B at 0.82, 5 shares
    P[t(c(12), None)] = b({"data": [_pt(c(12), "33", 0, "BUY", 0.18, e2 - 3600, 5)],
                           "pagination": {"next_cursor": ""}})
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
    # TZ-74's own checks, TZ-56a's 67 among them, under this TZ's work tree and TZ-74's own identity: its pass line
    # read from its print
    said, t74_out = [], t74.out
    t74.out = lambda msg: (said.append(msg), t74_out(msg))
    try:
        with t74_identity():
            t74.mode_selftest()
    finally:
        t74.out = t74_out
    ok(said[-1:] == ["SELFTEST PASS: 46 of 46 checks"] and not os.path.exists(t74.ST_ROOT) and
       not os.path.exists(k0.ST_ROOT) and k0.poly_class is t74.K0_POLY_CLASS and k0.poly_trade is t74.K0_POLY_TRADE,
       "TZ-74's 46 checks on this host, under its own identity, its trees removed")
    ok(all(getattr(k0, k) == v for k, v in K0_SET.items()) and all(getattr(t74, k) == v for k, v in T74_SET.items()),
       "this TZ's identity and paths restored in TZ-56a's and TZ-74's code")
    # the files this one loads, and where it points them
    with open(os.path.join(HERE, T74_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == T74_SHA256 ==
           "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7", "TZ-74's file by its SHA-256")
    with open(os.path.join(HERE, t74.K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == t74.K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH,
        t74.WORK, t74.RUN, t74.REH) ==
       (WORK, WT, STATE, RUN, REH, RECENSUS, RELEASE_SET, VERIFY_FILE, TAG, BRANCH, WORK, RUN, REH),
       "TZ-56a's and TZ-74's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz75" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 98, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       k0.DISK_FLOOR == DISK_FLOOR == 2000000000 + 2361691000 and k0.DISK_GATE == DISK_GATE == 6361691000 and
       DISK_GATE - DISK_FLOOR == 2000000000, "the floors: the host's and a day of the consumer's, and the bound")
    # the instants and the days
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(P0 == e(2026, 9, 2) == CREATED_MIN and len(DAYS) == 55 and DAYS[0] == P0 and DAYS[-1] == e(2026, 10, 26) and
       all(b - a == DAY for a, b in zip(DAYS, DAYS[1:])) and CLOSED_BY == e(2026, 10, 28, 12),
       "the fifty-five days, the creation's bound and the closing instant")
    ok(REH_DAY == e(2026, 11, 28) and REH_CLOSED_BY == e(2026, 11, 30, 12) and REH_DAY not in DAYS and
       REH_DAY > CLOSED_BY, "the rehearsal's day, read already, after the set")
    # the critical t's: one for each count of units from 30 to 55, each tail 1/400 by TZ-74's t_tail
    ok(sorted(T_CRIT) == list(range(MIN_UNITS - 1, len(DAYS))) and ALPHA == Fr(1, 400) and DELTA == Fr(1, 100) and
       all(Fr(T_CRIT[a]) > Fr(T_CRIT[a + 1]) for a in range(29, 54)),
       "the critical t's: 29 to 54 degrees of freedom, falling as the units grow")
    ok(all(abs(t74.t_tail(float(Fr(T_CRIT[nu])), nu) * 400 - 1) < 1e-9 for nu in T_CRIT),
       "each critical t's tail is 1/400 by TZ-74's t_tail")
    # the policy: this file's, and TZ-74's and TZ-56a's under this file's modes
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
       policy("frame", "open", ("/root/tz74-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(MODES) == sorted(t74.K0_MODE) and
       all(t74.policy(m, "urllib.Request", ("https://" + h + "/x",)) is None and
           k0.policy(t74.K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts) and
       t74.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       t74.policy("frame", "open", ("/root/tz74-work/x", "wb", 0)) is not None,
       "TZ-74's and TZ-56a's policies give each mode its requests and this TZ's tree alone")
    # the frame's rule on literal documents
    d0 = (S0, S0 + DAY)
    cid = "0x" + "a" * 64
    doc = lambda **kw: k0.jloads(json.dumps(dict(_pm(cid, S0 + 50000, "2026-10-28 14:00:00+00", ["1", "0"],
                                                     ["1", "2"], "wx"), **kw)).encode("utf-8"))
    row, why = pm1_class(doc(), d0, S0 + 4 * DAY)
    ok(why is None and row["end_us"] == (S0 + 50000) * US and row["day"] == S0 and row["key"] == "series:wx" and
       row["label"] == "A" and row["fee"] == "weather_fees" and row["tick"] == "1/1000" and
       row["created_us"] == k0.us_of("2026-10-27T09:00:00.25Z") == (e(2026, 10, 27, 9) * US + 250000),
       "a weather row, its end, its creation and its tick kept")
    ok(pm1_class(doc(version="v2"), d0, S0 + 4 * DAY) == (row, None) and
       pm1_class(doc(version="v3"), d0, S0 + 4 * DAY) == (None, "version") and
       pm1_class(doc(slug="polyv2-x"), d0, S0 + 4 * DAY) == (None, "pilot") and
       pm1_class(doc(endDate=iso(S0 - 10)), d0, S0 + 4 * DAY) == (None, "outside") and
       pm1_class(doc(closedTime="2026-11-05 00:00:00+00"), d0, S0 + 4 * DAY) == (None, "late"),
       "TZ-74's reasons first")
    ok([pm1_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in ("crypto_fees_v2", "sports_fees_v3",
                                                                  "finance_prices_fees")] == ["domain"] * 3 and
       [pm1_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in (None, "culture_fees", "weather_fees_v2",
                                                                  "economics_fees")] == ["weather"] * 4,
       "the domain, then weather_fees alone")
    ok(pm1_class(doc(createdAt="2026-09-01T23:59:59.999999Z"), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt="2026-09-02T00:00:00Z"), d0, S0 + 4 * DAY)[1] is None and
       pm1_class(doc(createdAt=None), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt=""), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt="2026-08-01T00:00:00Z", feeType="culture_fees"), d0, S0 + 4 * DAY) == (None, "weather"),
       "created on or after 2026-09-02 alone, after the class")
    ok([pm1_class(doc(orderPriceMinTickSize=t), d0, S0 + 4 * DAY)[1] for t in (None, 0.002, 0, True, "x", 1)] ==
       ["tick"] * 6 and pm1_class(doc(orderPriceMinTickSize=0.01), d0, S0 + 4 * DAY)[0]["tick"] == "1/100" and
       tick_of(k0.D("0.0001")) == Fr(1, 10000) and tick_of("0.1") == Fr(1, 10), "the venue's ticks alone")
    # the recorder: the maker's side through TZ-74's maker_trade, the window's cent, the fill unchanged
    end = (S0 + 50000) * US
    f = lambda oi, side, price, at, size=10: k0.jloads(json.dumps(_pt(cid, ("1", "2")[oi], oi, side, price,
                                                                      (end // US) - at, size)).encode("utf-8"))
    rec = Recorder(end)
    one = f(1, "BUY", 0.12, 100, 3)
    hits = [rec.trade(one, cid, end, ["1", "2"]), rec.trade(f(0, "SELL", 0.9, 200, 7.5), cid, end, ["1", "2"]),
            rec.trade(f(0, "BUY", 0.85, 300), cid, end, ["1", "2"])]
    ok(hits == [(True, Fr(22, 25), False), (True, Fr(9, 10), False), None] and
       rec.fills == [[S0 + 49900, "A", "22/25", "3/1"], [S0 + 49800, "A", "9/10", "15/2"]] and not rec.sub_cent and
       one["side"] == "BUY" and one["price"] == k0.D("0.12"), "the band fills kept in reply order, the fill unchanged")
    rec.trade(f(0, "BUY", 0.505, -5), cid, end, ["1", "2"])
    rec.trade(f(0, "BUY", 0.505, DAY + 1), cid, end, ["1", "2"])
    ok(not rec.sub_cent and len(rec.fills) == 2, "a fill below a cent outside the window counts nothing")
    rec.trade(f(0, "BUY", 0.505, DAY), cid, end, ["1", "2"])
    ok(rec.sub_cent and len(rec.fills) == 2, "a fill below a cent in the window, out of the band, marks it")
    try:
        rec.trade(f(0, "BUY", 0.12, 100, 0), cid, end, ["1", "2"])
        ok(False, "a fill of size 0")
    except AssertionError:
        ok(True, "a band fill of size 0 refused")
    try:
        Recorder(end).trade(one, cid, end + 1, ["1", "2"])
        ok(False, "a fill of another row")
    except AssertionError:
        ok(True, "a fill of another row refused")
    # the first fill, the member's tick and its money
    fl = [[10, "A", "22/25", "3/1"], [8, "A", "873/1000", "30/1"], [6, "A", "9/10", "25/1"], [6, "A", "89/100", "4/1"]]
    ok(first_fill(fl) == fl[3] and first_fill(fl, 5) == fl[2] and first_fill(fl, 25) == fl[1] and
       first_fill(fl, 30) is None and first_fill([]) is None, "the first fill: the earliest, the last of its second")
    ok(member_tick("1/1000", True) == Fr(1, 1000) and member_tick("1/1000", False) == Fr(1, 100) and
       member_tick("1/100", True) == Fr(1, 100) and member_tick("1/10", False) == Fr(1, 10),
       "the member's tick: its document's below a cent, else at least a cent")
    ok(member_y(fl[3], "A", Fr(1, 1000)) == Fr(109, 1000) and member_y(fl[3], "B", Fr(1, 1000)) == Fr(-891, 1000) and
       member_y(fl[3], "A", Fr(0)) == Fr(11, 100), "the money: the side won less the price and a tick")
    ok([v for v, _q, _t in variants()] == ["rule", "no_tick", "q5", "q20", "q50"], "the variants")
    # the rule's switch
    with rule("pm1"):
        inside = (k0.poly_class is pm1_class and k0.poly_trade is pm1_trade)
    try:
        with rule("pm1"):
            REC[0] = Recorder(end)
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.poly_class is t74.K0_POLY_CLASS and k0.poly_trade is t74.K0_POLY_TRADE and REC[0] is None,
       "the rule's switch, restored with its recorder")
    # the frame and the census on the synthetic world; the units
    k0.MODE[0] = "selftest"
    t74.MODE[0] = "selftest"
    world = synthetic_world()
    root = os.path.join(ST_ROOT, "world")
    fake = k0.FakeNet(world)
    with rule("pm1"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, d0, k0.Source(k0.Sink(os.path.join(root + "-rf.gz")),
                                                                         fake), root + "-frame.jsonl", S0 + 4 * DAY)
    ok((rows, keys, pages) == (5, 3, 3) and reasons == {"created": 2, "domain": 1, "late": 1, "pilot": 1,
                                                        "result": 1, "tick": 1, "weather": 1},
       "the world's frame: five rows in three series-days, every other market by reason")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    with open(root + "-census.jsonl", "rb") as fh:
        recs = [json.loads(line) for line in fh]
    cid_of = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    got = [(r["day"], r["key"], r["id"], r["group_rows"], r["reason"], r["sub_cent"], r["fills"]) for r in recs]
    ok(got == [(S0, "series:wx", cid_of(1), 3, None, True,
                [[e1 - 100, "A", "22/25", "3/1"], [e1 - 200, "A", "873/1000", "30/1"],
                 [e1 - 400, "A", "9/10", "25/1"], [e1 - 400, "A", "89/100", "4/1"]]),
               (S0, "series:wx", cid_of(2), 3, None, False,
                [[e1 - 20, "B", "17/20", "7/1"], [e1 - 30, "B", "22/25", "100/1"]]),
               (S0, "series:wx", cid_of(10), 3, "no_trade", True, []),
               (S0, "series:wy", cid_of(9), 1, "fee", False, []),
               (S0 + DAY, "series:wx", cid_of(12), 1, None, False, [[e2 - 3600, "B", "41/50", "5/1"]])],
       "the census, row by row: each member's band fills in reply order and its window's cent; fee unread; "
       "no_trade")
    ok((sm["rows"], sm["keys"], sm["members"], sm["sub_cent"], sm["reasons"]) ==
       (5, 3, 3, 1, {"None": 3, "fee": 1, "no_trade": 1}) and
       sm["per_day"] == {iso(S0): 2, iso(S0 + DAY): 1} and recs[0]["pages"] == 2 and recs[0]["fetched"] == 7,
       "the census's summary; c(1) read over two pages, its third not asked")
    ok(len(fake.asked) == 8 and len(set(fake.asked)) == 8 and
       sum(1 for u in fake.asked if u.startswith(DATA)) == 5, "eight requests, each once: three listings, five fills")
    ok(sm["digest"] == hashlib.sha256(b"".join(census_line(r) for r in recs)).hexdigest(), "the census's digest")
    tick = iter(range(0, 10 ** 9, 7200))
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                   clock=lambda: next(tick), after=2)
    tick = iter(range(0, 10 ** 9, 7201))
    try:
        census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census2.jsonl",
               clock=lambda: next(tick), after=2)
        ok(False, "a census projected past its bound")
    except AssertionError as exc:
        ok("projected at" in str(exc) and again["digest"] == sm["digest"] and ROWS_MAX == 1500 * 55 and
           (PROJECT_ROWS, CENSUS_MAX_S) == (300, 18000), "the fail-fast: 18,000 s for five rows from two passes, "
           "18,002.5 s refused; the same bytes replayed from the kept replies")
    # c(1), A won, tick 0.001, below a cent: its first fill the maker's A at 0.89 - y 1 - 0.891; behind 5 and 20
    # shares A at 0.90 - y 1 - 0.901; no fill above 50; with no tick 1 - 0.89. c(2), B won, no fill below a cent: B at
    # 0.88 at a cent - y 1 - 0.89, at every Q; with no tick 1 - 0.88. c(12), B won, tick 0.01: B at 0.82, 5 shares - y
    # 1 - 0.83 under the rule and 1 - 0.82 with no tick; above 5 shares, none.
    units, ys = day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    y1, y2, y12 = Fr(109, 1000), Fr(11, 100), Fr(17, 100)
    ok(units["rule"][S0] == (2, 1, Fr(2, 3), (y1 + y2) / 2) and units["rule"][S0 + DAY] == (1, 1, Fr(1), y12) and
       [y for y, _s in ys] == [y1, y2, y12] and [s for _y, s in ys] == [True, False, False],
       "the units under the rule: series-day weights, exact means")
    ok(units["no_tick"][S0] == (2, 1, Fr(2, 3), (Fr(11, 100) + Fr(12, 100)) / 2) and
       units["no_tick"][S0 + DAY][3] == Fr(18, 100) and
       units["q5"][S0] == (2, 1, Fr(2, 3), (Fr(99, 1000) + y2) / 2) and units["q5"][S0 + DAY][0] == 0 and
       units["q20"][S0][3] == (Fr(99, 1000) + y2) / 2 and units["q50"][S0] == (1, 1, Fr(1, 3), y2),
       "the barred variants: no tick, behind 5, 20 and 50 shares")
    seen = []
    ff = frame_fields
    globals()["frame_fields"] = lambda path, ids: (seen.append(set(ids)), ff(path, ids))[1]
    try:
        day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    finally:
        globals()["frame_fields"] = ff
    ok(seen == [{cid_of(1), cid_of(2), cid_of(12)}], "labels and ticks read for the members alone, once")
    # the units and the reading
    by = {d: (10 if i % 2 else 9, 1, Fr(1), Fr(3, 100) + Fr(i, 1000)) for i, d in enumerate(DAYS)}
    ok(unit_days(by, DAYS) == [d for i, d in enumerate(DAYS) if i % 2] and len(unit_days(by, DAYS)) == 27,
       "a day of nine members is not a unit, of ten is")
    try:
        reading_of(by, DAYS)
        ok(False, "27 units read")
    except AssertionError as exc:
        ok("27 units, below 30" in str(exc), "fewer than 30 units BLOCKED")
    by30 = {d: (10 if i < 30 else 3, 1, Fr(1), Fr(3, 100) + Fr(i, 1000)) for i, d in enumerate(DAYS)}
    r, ud, mm, s2, df = reading_of(by30, DAYS)
    ok(r == "EARN" and len(ud) == 30 and df == 29 and mm == Fr(3, 100) + Fr(29, 2000) and
       t74.t_text(mm, s2, 30) == "27.686610", "thirty units, 29 degrees of freedom, EARN")
    by55 = {d: (12, 1, Fr(1), Fr((-1) ** i * 5, 100)) for i, d in enumerate(DAYS)}
    ok(reading_of(by55, DAYS)[0] == "UNDECIDABLE" and reading_of(by55, DAYS)[4] == 54 and
       reading_of({d: (12, 1, Fr(1), Fr(-3, 100) + Fr(i, 10000)) for i, d in enumerate(DAYS)}, DAYS)[0] == "NO EARN",
       "fifty-five units, 54 degrees of freedom; UNDECIDABLE and NO EARN")
    near = {d: (12, 1, Fr(1), Fr(45, 10000) if i % 2 == 0 else Fr(-35, 10000)) for i, d in enumerate(DAYS)}
    ok(reading_of(near, DAYS)[0] == "NO EARN" and reading_of(near, DAYS)[2] == Fr(63, 110000) and
       t74.look_reading([near[d][3] for d in DAYS], T_CRIT[54], Fr(0))[0] == "UNDECIDABLE",
       "NO EARN rejects a mean of a cent or more, not of 0: a mean above 0 below a cent")
    ok(census_line({"day": 1, "key": "k", "id": "i", "reason": None, "group_rows": 3, "sub_cent": True,
                    "fills": [[7, "A", "22/25", "3/1"], [6, "B", "9/10", "5/2"]]}) ==
       b"1|k|i|member|3|1|2|7:A:22/25:3/1,6:B:9/10:5/2\n" and
       census_line({"day": 1, "key": "k", "id": "i", "reason": "no_trade", "group_rows": 3, "sub_cent": False,
                    "fills": []}) == b"1|k|i|no_trade|3|0|0|\n", "the census digest's line, field by field")
    ok(agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}})[0] == len(REH_FIGURES) and
       agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": dict({k: 1 for k in REH_FIGURES}, sub_cent=2)})[0] ==
       len(REH_FIGURES) - 1, "the agreement finds a figure apart")
    plan = release_plan()
    ok(len(plan) == 9 and len({p[0] for p in plan}) == 9 and all(p[0].startswith("tz75-") for p in plan) and
       all(k0._under(p[1], WORK) for p in plan), "the Release's nine assets")
    ok(k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoTZ/TZ-74-pm0-maker.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoTZ/TZ-75-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoReports/TZ-75-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 11 and FRAME_REASONS[-4:] == ("domain", "weather", "created", "tick") and
       CENSUS_REASONS == ("fee", "no_trade") and QS == (5, 20, 50), "the rehearsal's figures and the reasons")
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
    assert mode in MODES, "unknown mode %r" % (argv,)
    MODE[0] = mode
    t74.MODE[0] = mode
    k0.MODE[0] = t74.K0_MODE[mode]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "selftest": mode_selftest,
             "still": k0.mode_still, "probe": t74.mode_probe, "rehearse": mode_rehearse, "agree": mode_agree,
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
        out("opens, requests and processes refused: %d" % (len(REFUSED) + len(t74.REFUSED) + len(k0.REFUSED)))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (GuardError, t74.GuardError, k0.GuardError) as exc:
        sys.stderr.write("tz75: %s\n" % exc)
        sys.exit(1)
