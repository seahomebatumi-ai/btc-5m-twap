#!/usr/bin/env python3
"""TZ-83 - EQ0's gate: on Kalshi's daily markets of the biggest earthquake, KXBIGGESTQUAKE, on the 86 dates from
2026-09-02 to 2026-11-26 whose prices no one has read, did the takers who bought YES pay enough over the odds of the
public catalogues for a seller a cent under them to keep money, by days?

The odds are a frozen model of a public fact (section "the odds"): the shocks a day still has to bring, given those
before it, and each threshold's chance calibrated on 2012 to 2026-08; what was public of each shock at each second
stands in research/tz83-shocks.txt, frozen, loaded by its SHA-256. The kept replies, the fingerprint, the Release's
proof and the reclaim are TZ-56a's committed instrument, loaded the same way, and its audit hook governs this process.

    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-83
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks, then this file's own on a world of its own; no request
    probe           one live request of each kind, of a date read already
    rehearse        2026-11-27 to 2026-12-21, read already, through every step, against the Architect's own figures
    read            the 86 dates: their markets, their results, every trade of their days, every reply kept
    reread          the same three files again from the kept replies alone, byte for byte
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com, anonymously, in probe, rehearse and read; GitHub's in verify; git against origin.
It writes under /root/tz83-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode
held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-83-eq0-quakes.md; the TZ is the specification.
"""

import bisect
import calendar
import collections
import contextlib
import hashlib
import json
import math
import os
import re
import resource
import shutil
import subprocess
import sys
import time
import types
import urllib.parse
from datetime import date, timedelta
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz83: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz83-eq0-quakes.py"
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
SHOCKS = ("tz83-shocks.txt", "02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5")
WORK = "/root/tz83-work"
WT, RUN, REH, REREAD = WORK + "/wt", WORK + "/run", WORK + "/rehearsal", WORK + "/reread"
TAG, BRANCH = "tz-83-eq0-inputs", "tz-83-eq0-quakes"
UA = "btc-5m-twap-tz83"
NET_MODES = ("probe", "rehearse", "read")
MEM_FLOOR, DISK_FLOOR, DISK_GATE = 121940000, 4361691000, 5661691000       # TZ-83 section 0.4
K0_SET = {"WORK": WORK, "WT": WT, "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl", "RUN": RUN,
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": BRANCH,
          "TAG": TAG, "UA": UA, "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-23-a", "MAP_ROWS": {"frozen": 107, "tracked": 2, "reported": 1}, "NUMBER": "TZ-83-",
          "OWN_TZ": "CryptoTZ/TZ-83-eq0-quakes.md", "ST_ROOT": WORK + "/selftest-k0", "MEM_FLOOR": MEM_FLOOR,
          "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE, "VENUE_HOSTS": ("api.elections.kalshi.com",),
          "NET_MODES": NET_MODES, "GAP_S": {"api.elections.kalshi.com": 0.7}}
K0_OWN = ("MEM_FLOOR", "DISK_FLOOR", "DISK_GATE", "VENUE_HOSTS", "NET_MODES", "GAP_S")    # its self-test's own


def frozen(name, sha):
    """A committed file's bytes, asserted at their SHA-256."""
    path = os.path.join(HERE, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    return raw, path


def load_file(name, sha):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    raw, path = frozen(name, sha)
    mod = types.ModuleType(name.split("-")[0])
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


k0 = load_file(*K0)
K0_WAS = {name: getattr(k0, name) for name in K0_OWN}
for _name, _value in K0_SET.items():
    assert hasattr(k0, _name), _name
    setattr(k0, _name, _value)
k0.CAPTURE_ROOTS += ("/var/lib/wx1-paper", "/root/wx1-paper-svc")          # the paper run's own: not this run's to open
out, dec = k0.out, k0.dec
KALSHI = k0.KALSHI

# ---- the dates and the terms, fixed before any of their prices was read (TZ-83 section 1) ----------------------------

SERIES = "KXBIGGESTQUAKE"
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
TICKER = re.compile(r"KXBIGGESTQUAKE-(\d\d)([A-Z]{3})(\d\d)-(\d\.\d)")
STRIKES = tuple(52 + 2 * i for i in range(10))      # tenths of a magnitude: 5.2 to 7.0
DAY = 86400


def dates(a, b):
    """The dates from a to b. Pure."""
    a, b = date.fromisoformat(a), date.fromisoformat(b)
    return tuple(a + timedelta(i) for i in range((b - a).days + 1))


UNREAD = dates("2026-09-02", "2026-11-26")
REHEARSAL = dates("2026-11-27", "2026-12-21")       # read by the Architect on 2026-12-22 (map section 7 item 281)
MICRO = 1000000                          # odds and prices are compared in millionths of a dollar
EDGE, FAR = 50000, 200000                # the offer stands so far over the odds, or more, and under so far: a price
#                                          higher than that knows a shock no catalogue has published yet
UNDER = 10000                            # and a cent under the price the taker paid
LEAST = 50000                            # at five cents or more
SIZE = Fr(10)                            # contracts sold of a strike on a date, at most
UNIT_LEAST = Fr(10)                      # contracts a date's unit holds, at least
UNITS_MIN = 20                           # units: fewer is UNDECIDABLE, the tests not made
CENT = 0.01                              # CLOSED rejects a mean, by the chance, of a cent a contract
ALPHA_INV, DOUBT_INV = 400, 20           # the answers' one-sided test; the doubt that keeps an OPEN back
# the critical values of a one-sided t with n - 1 degrees of freedom, by n, at 1/400 and at 1/20
CRIT = {ALPHA_INV: dict(zip(range(20, 87), map(float, """
3.173724531 3.153400533 3.135206246 3.118824207 3.103996964 3.090513549 3.078199461 3.066909117 3.056520109
3.046928776 3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573
2.985244060 2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128
2.948781311 2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965
2.924701037 2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217
2.907612561 2.906015287 2.904467941 2.902968218 2.901513953 2.900103111 2.898733775 2.897404142 2.896112508
2.894857270 2.893636909 2.892449993 2.891295165 2.890171142 2.889076707 2.888010708 2.886972051 2.885959697
2.884972661 2.884010003 2.883070831 2.882154298
""".split()))), DOUBT_INV: dict(zip(range(20, 87), map(float, """
1.729132812 1.724718243 1.720742903 1.717144375 1.713871528 1.710882080 1.708140762 1.705617920 1.703288446
1.701130935 1.699127027 1.697260887 1.695518783 1.693888749 1.692360310 1.690924256 1.689572458 1.688297715
1.687093620 1.685954461 1.684875122 1.683851014 1.682878003 1.681952358 1.681070704 1.680229977 1.679427393
1.678660414 1.677926722 1.677224197 1.676550893 1.675905026 1.675284951 1.674689154 1.674116237 1.673564907
1.673033966 1.672522304 1.672028889 1.671552763 1.671093033 1.670648865 1.670219484 1.669804163 1.669402222
1.669013026 1.668635976 1.668270515 1.667916115 1.667572281 1.667238549 1.666914480 1.666599659 1.666293697
1.665996224 1.665706893 1.665425374 1.665151354 1.664884538 1.664624645 1.664371410 1.664124579 1.663883913
1.663649185 1.663420175 1.663196680 1.662978500
""".split())))}

# ---- the odds: the frozen model of a public fact ---------------------------------------------------------------------
#
# The shocks of 5.0 and over come at a rate a day of MU and, after each one of size m at t, of K 10^(A (m - 5)) /
# (days since it + C)^P for WINDOW_S: an epidemic-type aftershock sequence, fitted on the Survey's catalogue of
# 2012-01-01 to 2026-08-31. The chance that the rest of a UTC day brings one of M or more is 1 - exp(-kappa E^gamma), E
# the count it expects, kappa and gamma of each M calibrated on the same days.

MU, K, A, C, P1 = (math.exp(x) for x in (0.7773069694402118, -3.6130488457364924, -0.4487517368064053,
                                         -4.940541316102003, -7.464123671681305))        # P1 is P - 1
WINDOW_S = 60 * DAY
CHANCE = {52: (-0.4933014376461171, 1.0163459369912737),
          54: (-0.9719107584869455, 0.9972086043329909),
          56: (-1.445330759958689, 0.9982050314276422),
          58: (-1.8965620414191435, 0.9849492013755483),
          60: (-2.3560056672702423, 0.9901699223268224),
          62: (-2.8185659867706843, 0.9601160475127473),
          64: (-3.245715074386686, 0.9505808447853615),
          66: (-3.6723865234680906, 0.9832632864407969),
          68: (-4.0723551229739785, 0.998568616356033),
          70: (-4.575940178568472, 1.002105501390929)}
GEOFON_LAG, SURVEY_LAG = 90, 60          # seconds after a record's own stamp that a reader is taken to hold it
BLIND_S = 360                            # the last seconds before now, of which no catalogue yet speaks
NEAR = 4                                 # tenths: a shock GEOFON alone has recorded holds the strikes up to so much over it
CUTOFF_S = 5 * 3600                      # midnight in New York: the size the Survey shows by then settles a day


def shocks_of(raw):
    """The frozen file's shocks, in time: (second, last size, GEOFON's (stamp, size) or None, the Survey's versions
    [(stamp, size, reviewed)]), sizes in tenths; a dash where nothing was kept or published. Pure."""
    got = []
    for ln in raw.decode("ascii").splitlines():
        t, m, geo, own = ln.split()
        versions = [] if own == "-" else [(int(v.split(":")[0]), tenths(v.split(":")[1][:-1]), v[-1] == "r")
                                          for v in own.split(",")]
        got.append((int(t), tenths(m), None if geo == "-" else (int(geo.split(":")[0]), tenths(geo.split(":")[1])),
                    versions))
    assert got == sorted(got, key=lambda q: q[0]), "the shocks out of order"
    return got


def tenths(text):
    """A size as the catalogues print it, in tenths. Pure."""
    whole, _dot, part = text.partition(".")
    assert re.fullmatch(r"\d", whole) and re.fullmatch(r"\d", part or "0"), "a size %r" % text
    return 10 * int(whole) + int(part or 0)


def public(q, u):
    """What was public of a shock at second u: (its size in force, the biggest reviewed size so far, whether GEOFON
    alone gave it); None where nothing was. A shock kept without its versions is one of an earlier month. Pure."""
    t, last, geo, versions = q
    if geo is None and not versions:
        return (last, last, False) if t < u else None
    seen = [v for v in versions if v[0] + SURVEY_LAG <= u]
    if seen:
        return seen[-1][1], max((v[1] for v in seen if v[2]), default=0), False
    return (geo[1], 0, True) if geo and geo[0] + GEOFON_LAG <= u else None


def expected(history, a, b):
    """The shocks of 5.0 and over to come in [a, b), given [(second, tenths)] of those before it. Pure."""
    n = MU * (b - a) / DAY
    for t, m in history:
        if a - WINDOW_S < t <= a and m >= 50:
            n += K * 10 ** (A * (m - 50) / 10) * (((a - t) / DAY + C) ** -P1 - ((b - t) / DAY + C) ** -P1) / P1
    return n


def chance(m, n):
    """The chance of a shock of m tenths or more where n of 5.0 and over are expected, in millionths. Pure."""
    kappa, gamma = CHANCE[m]
    return round(MICRO * (1 - math.exp(-math.exp(kappa) * max(n, 1e-9) ** gamma)))


class Odds:
    """One date's odds: from what was public at a second, and from what had come by it."""

    def __init__(self, shocks, day):
        self.a = calendar.timegm(day.timetuple())
        self.b = self.a + DAY
        lo = bisect.bisect_left(shocks, (self.a - WINDOW_S - DAY,))
        self.shocks = shocks[lo:bisect.bisect_left(shocks, (self.b,))]
        self.memo, self.past = {}, {}

    def known(self, u):
        """(the biggest reviewed size of the date, the sizes GEOFON alone gave, the shocks expected) at second u."""
        if u not in self.memo:
            top, alone, history = 0, [], []
            for q in self.shocks:
                if q[0] > u:
                    break
                p = public(q, u)
                if p is not None:
                    history.append((q[0], p[0]))
                    if q[0] >= self.a:
                        top = max(top, p[1])
                        if p[2]:
                            alone.append(p[0])
            start = min(max(u - BLIND_S, self.a), self.b - 1)
            self.memo[u] = top, alone, expected(history, start, self.b)
        return self.memo[u]

    def yes(self, m, u):
        """The odds of `m tenths or more` at second u in millionths, and whether the strike is held: a shock near it
        or over it is known by GEOFON's record alone."""
        top, alone, n = self.known(u)
        return (MICRO, False) if top >= m else (chance(m, n), any(x >= m - NEAR for x in alone))

    def came(self, m, u):
        """The same odds once every shock that had come by u is counted, known or not, at its size by the cutoff."""
        if u not in self.past:
            top, history = 0, []
            for q in self.shocks:
                if q[0] > u:
                    break
                by = [v for v in q[3] if v[0] <= self.b + CUTOFF_S]
                history.append((q[0], by[-1][1] if by else q[2][1] if q[2] else 0 if q[3] else q[1]))
                if q[0] >= self.a:
                    top = max([top] + [v[1] for v in by if v[2]])
            self.past[u] = top, expected(history, max(u, self.a), self.b)
        top, n = self.past[u]
        return MICRO if top >= m else chance(m, n)


# ---- the markets and their trades ------------------------------------------------------------------------------------


def listing_url(old, cursor):
    q = [("series_ticker", SERIES), ("limit", 1000)] + ([("cursor", cursor)] if cursor else [])
    return KALSHI + ("/historical" if old else "") + "/markets?" + urllib.parse.urlencode(q)


def trades_url(old, ticker, cursor):
    q = [("ticker", ticker), ("limit", 1000)] + ([("cursor", cursor)] if cursor else [])
    return KALSHI + ("/historical/trades?" if old else "/markets/trades?") + urllib.parse.urlencode(q)


def pages(src, url_of, key):
    """Every row of a listing, page by page on its cursor."""
    rows, cursor = [], None
    while True:
        doc = src.json(url_of(cursor))
        assert isinstance(doc.get(key), list), "a reply without %s" % key
        rows += doc[key]
        cursor = doc.get("cursor") or None
        if not cursor or not doc[key]:
            return rows


def stamp_us(text):
    """An instant of Kalshi's, in microseconds. Pure."""
    m = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,6}))?Z", text)
    assert m, "an instant %r" % text
    return calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S")) * MICRO + int((m.group(2) or "").ljust(6, "0"))


def market_of(m, days):
    """A listed market of the dates: ([ticker, date, tenths, contracts traded, opened, closed], its result), or the
    reason it is none. Pure."""
    got = TICKER.fullmatch(m["ticker"])
    if not got:
        return "ticker"
    day = date(2000 + int(got.group(3)), MONTHS.index(got.group(2)) + 1, int(got.group(1)))
    if day not in days:
        return "date"
    size = tenths(got.group(4))
    if size not in STRIKES or m.get("market_type") != "binary" or m.get("strike_type") != "greater_or_equal" or \
            Fr(str(m.get("floor_strike"))) * 10 != size:
        return "shape"
    if m.get("status") != "finalized" or m.get("result") not in ("yes", "no"):
        return "result"
    return [m["ticker"], day.isoformat(), size, str(m["volume_fp"]), stamp_us(m["open_time"]),
            stamp_us(m["close_time"])], m["result"]


def trade_of(x, ticker):
    """A trade: [instant in microseconds, id, the taker's side, contracts, the price of YES in millionths]; None of a
    block. Pure."""
    assert x.get("ticker") == ticker and x.get("taker_side") in ("yes", "no"), "a trade that is not %s's" % ticker
    yes, no, n = (Fr(str(x[k])) for k in ("yes_price_dollars", "no_price_dollars", "count_fp"))
    assert yes + no == 1 and 0 < yes < 1 and n > 0 and (yes * MICRO).denominator == 1, "a trade's price or count"
    return None if x.get("is_block_trade") else [stamp_us(x["created_time"]), x["trade_id"], x["taker_side"], str(n),
                                                 int(yes * MICRO)]


FILES = ("markets.jsonl", "answers.jsonl", "trades.jsonl")
RAW = "raw.jsonl.gz"


class Writer:
    """A file written a line at a time and named once whole; a later run must write the same bytes."""

    def __init__(self, root, name):
        self.path = os.path.join(root, name)
        self.fh = open(self.path + ".tmp", "wb")

    def line(self, doc):
        self.fh.write(k0.jline(doc))

    def done(self):
        self.fh.flush()
        os.fsync(self.fh.fileno())
        self.fh.close()
        return k0.finish_once(self.path + ".tmp", self.path)


def read_days(days, src, root):
    """Every settled market of the dates, from the venue's two listings; then each one's trades of its date, from the
    tape that holds them - the older before the venue's own cutoff, the newer after it, both where a market spans it.
    Writes FILES, a market a line: what it is, its result alone, its trades in time. Returns the counts."""
    os.makedirs(root, exist_ok=True)
    w = [Writer(root, name) for name in FILES]
    sums, why, t0 = collections.Counter(), collections.Counter(), time.monotonic()
    edge = stamp_us(src.json(KALSHI + "/historical/cutoff")["trades_created_ts"])
    found = {}
    for old in (True, False):
        for m in pages(src, lambda c, old=old: listing_url(old, c), "markets"):
            got = market_of(m, days)
            if isinstance(got, str):
                why[got] += 1
                continue
            was = found.setdefault(got[0][0], got)
            assert was[1] == got[1] and was[0][:3] == got[0][:3], "%s listed twice and not alike" % got[0][0]
    for (ticker, day, size, volume, opened, closed), result in (found[k] for k in sorted(
            found, key=lambda k: (found[k][0][1], found[k][0][2]))):
        rows = {}
        for old, asked in ((True, opened < edge), (False, closed >= edge)):
            if asked and Fr(volume) > 0:
                for x in pages(src, lambda c, old=old: trades_url(old, ticker, c), "trades"):
                    row = trade_of(x, ticker)
                    if row is None:
                        sums["blocks"] += 1
                        continue
                    assert rows.setdefault(row[1], row) == row, "a trade listed twice and not alike"
        a = calendar.timegm(date.fromisoformat(day).timetuple()) * MICRO
        inside = sorted(r for r in rows.values() if a <= r[0] < a + DAY * MICRO)
        w[0].line({"ticker": ticker, "day": day, "m": size, "volume": volume, "trades": len(rows), "inside": len(inside)})
        w[1].line({"ticker": ticker, "result": result})
        w[2].line({"ticker": ticker, "t": [[r[0], r[2], r[3], r[4]] for r in inside]})
        sums.update(markets=1, trades=len(rows), inside=len(inside), silent=not rows)
        if size == STRIKES[-1]:
            out("%s: read; %d markets, %d trades, %.0f s" % (day, sums["markets"], sums["trades"], time.monotonic() - t0))
    per = collections.Counter(found[k][0][1] for k in found)
    return dict(sums, dates=len(per), whole=sum(n == len(STRIKES) for n in per.values()), reasons=dict(sorted(why.items())),
                sha256={x: y.done() for x, y in zip(FILES, w)})


def jsonl(root, name):
    with open(os.path.join(root, name), "rb") as fh:
        for ln in fh:
            yield json.loads(ln)


# ---- the seller, the units and the reading ---------------------------------------------------------------------------


def orders_of(trades, side):
    """The takers' orders that bought a side: its trades of one instant, summed - [(instant, contracts, the best price of
    that side they paid)], in time. Pure."""
    got = {}
    for us, taker, n, yes in trades:
        if taker == side:
            p, was = yes if side == "yes" else MICRO - yes, got.get(us, (Fr(0), MICRO))
            got[us] = was[0] + Fr(n), min(was[1], p)
    return [(us, *got[us]) for us in sorted(got)]


def sold(m, trades, odds, side="yes", edge=EDGE, far=FAR, under=UNDER, size=SIZE, hours=(0, 24)):
    """What a seller sold of one side of a market to the takers who bought it: [contracts, price in millionths, the
    chance of that side, in millionths, once what had come by then is counted] an order, `size` contracts at most on the
    date. The offer stands a cent under the best price the order paid, where that is `edge` or more over the odds of
    what was public at its second and less than `far`, LEAST or more, and no shock near the strike is known by GEOFON
    alone. Pure."""
    left, got = size, []
    for us, n, paid in orders_of(trades, side):
        u = us // MICRO
        if not left or not hours[0] <= (u - odds.a) / 3600 < hours[1]:
            continue
        p, held = odds.yes(m, u)
        ask = paid - under
        if held or ask < LEAST or not edge <= ask - (p if side == "yes" else MICRO - p) < far:
            continue
        k = min(left, n)
        left -= k
        came = odds.came(m, u)
        got.append([k, ask, came if side == "yes" else MICRO - came])
    return got


def book_of(root, odds, sides=("yes",), strikes=STRIKES, **terms):
    """{date: [orders, contracts, dollars, dollars by the chance, dollars laid out]} of the seller over a run's files and
    its dates' odds, {date: Odds}: a contract sold keeps its price and pays a dollar where its side won."""
    answers = {r["ticker"]: r["result"] for r in jsonl(root, FILES[1])}
    book = {}
    for mk, tr in zip(jsonl(root, FILES[0]), jsonl(root, FILES[2])):
        assert mk["ticker"] == tr["ticker"] in answers, "the files differ"
        day = date.fromisoformat(mk["day"])
        if day not in odds or mk["m"] not in strikes:
            continue
        for side in sides:
            for k, ask, came in sold(mk["m"], tr["t"], odds[day], side, **terms):
                b = book.setdefault(day, [0, Fr(0), Fr(0), Fr(0), Fr(0)])
                b[0] += 1
                b[1] += k
                b[2] += k * (Fr(ask, MICRO) - (answers[mk["ticker"]] == side))
                b[3] += k * Fr(ask - came, MICRO)
                b[4] += k * (1 - Fr(ask, MICRO))
    return book


def units_of(book):
    """[(date, orders, contracts, dollars, by the chance, laid out)] of the dates that hold UNIT_LEAST contracts."""
    return [(d, *book[d]) for d in sorted(book) if book[d][1] >= UNIT_LEAST]


def t_of(xs, against=0.0):
    """The one-sample t of figures against a mean. Pure."""
    n, xs = len(xs), [float(x) for x in xs]
    mean = math.fsum(xs) / n
    var = math.fsum((x - mean) ** 2 for x in xs) / (n - 1)
    return (mean - against) / math.sqrt(var / n)


def reading_of(units):
    """(reading, its figures), section 1.4's: over the units' cents a contract - by the chance against 0 and against a
    cent, and the money less the chance's, its luck - OPEN, CLOSED or UNDECIDABLE."""
    n = len(units)
    if n < UNITS_MIN:
        return "UNDECIDABLE", {"n": n}
    money, by = [u[3] / u[2] for u in units], [u[4] / u[2] for u in units]
    luck = [x - y for x, y in zip(money, by)]
    f = {"n": n, "mean": float(sum(money) / n), "chance": float(sum(by) / n), "t": t_of(money), "t_chance": t_of(by),
         "t_cent": t_of(by, CENT), "t_luck": t_of(luck), "crit": CRIT[ALPHA_INV][n], "doubt": CRIT[DOUBT_INV][n]}
    if f["t_cent"] <= -f["crit"] or f["t_luck"] <= -f["crit"]:
        return "CLOSED", f
    ok = f["t_chance"] >= f["crit"] and f["mean"] > 0 and f["t_luck"] > -f["doubt"]
    return "OPEN" if ok else "UNDECIDABLE", f


DECISIONS = {"OPEN": "EQ1'S TZ, A LIVE UNIT AT THE LEAST SIZE", "CLOSED": "THE ROUTE CLOSES",
             "UNDECIDABLE": "THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK"}
BARRED = (("three cents over the odds or more", {"edge": 30000}), ("eight or more", {"edge": 80000}),
          ("twelve at most", {"far": 120000}), ("no bound above", {"far": MICRO}), ("twenty or more", {
              "edge": FAR, "far": MICRO}), ("two cents under the price paid", {"under": 20000}), ("at the price paid", {"under": 0}),
          ("30 contracts a strike", {"size": Fr(30)}), ("100 contracts a strike", {"size": Fr(100)}),
          ("from 00:00 to 08:00", {"hours": (0, 8)}), ("from 08:00 to 16:00", {"hours": (8, 16)}),
          ("from 16:00", {"hours": (16, 24)}), ("the sellers of NO", {"sides": ("no",)}))


def line_of(book, dates_n):
    """A book said in one line: its orders, contracts, money, and its units' figures."""
    units = units_of(book)
    if not book:
        return "nothing sold"
    n, k, y, c, laid = (sum((b[i] for b in book.values()), Fr(0)) for i in range(5))
    tail = "" if len(units) < 2 else "; a contract by dates %+.4f, t %.4f; by the chance %+.4f, t %.4f" % (
        float(sum(u[3] / u[2] for u in units) / len(units)), t_of([u[3] / u[2] for u in units]),
        float(sum(u[4] / u[2] for u in units) / len(units)), t_of([u[4] / u[2] for u in units]))
    return "%d orders, %s contracts, %s USD, %s by the chance, %s laid out a date; %d units%s" % (
        n, dec(k, 2), dec(y, 4), dec(c, 4), dec(laid / dates_n, 2), len(units), tail)


def score_doc(root, days, shocks):
    """The reading's document, and the lines that say it."""
    odds = {d: Odds(shocks, d) for d in days}
    book = book_of(root, odds)
    units = units_of(book)
    reading, f = reading_of(units)
    say = ["UNIT %d %s: %d orders, %s contracts, %s USD, %s by the chance, %s laid out" % (
        i, u[0], u[1], dec(u[2], 2), dec(u[3], 4), dec(u[4], 4), dec(u[5], 2)) for i, u in enumerate(units, 1)]
    say.append("RULE %s" % line_of(book, len(days)))
    half = len(days) // 2
    for name, part in (("the first %d dates" % half, days[:half]), ("the last %d" % (len(days) - half), days[half:])):
        say.append("BARRED %s: %s" % (name, line_of({d: b for d, b in book.items() if d in part}, len(part))))
    for m in STRIKES:
        say.append("BARRED %.1f or more: %s" % (m / 10, line_of(book_of(root, odds, strikes=(m,)), len(days))))
    for name, terms in BARRED:
        say.append("BARRED %s: %s" % (name, line_of(book_of(root, odds, **terms), len(days))))
    say.append("over %d units: %s" % (f["n"], ", ".join("%s %.6f" % (k, f[k]) for k in (
        "mean", "t", "chance", "t_chance", "t_cent", "t_luck", "crit", "doubt") if k in f)))
    say.append("READING %s; %s" % (reading, DECISIONS[reading]))
    return {"reading": reading, "decision": DECISIONS[reading], "figures": f, "say": say, "units": [
        [u[0].isoformat(), u[1]] + [k0.fr_text(x) for x in u[2:]] for u in units]}, say


# ---- modes -----------------------------------------------------------------------------------------------------------


def the_shocks():
    return shocks_of(frozen(*SHOCKS)[0])


def mode_probe():
    """G-PROBE: the cutoff, both listings' first page, and one market's trades from each tape, of dates read already;
    counts alone are printed."""
    k0.floor_check()
    net = k0.Net()
    edge = k0.jloads(net.get(KALSHI + "/historical/cutoff"))["trades_created_ts"]
    lists = [k0.jloads(net.get(listing_url(old, None)))["markets"] for old in (True, False)]
    mine = [sum(not isinstance(market_of(m, UNREAD + REHEARSAL), str) for m in x) for x in lists]
    new = [m for m in lists[1] if not isinstance(market_of(m, REHEARSAL[-3:]), str)]
    assert mine[0] and mine[1] and new, "BLOCKED: G-PROBE: the listings"
    n = [len(k0.jloads(net.get(trades_url(old, new[0]["ticker"], None)))["trades"]) for old in (False, True)]
    out("PROBE cutoff %s; the older listing %d markets, %d of the dates; the newer %d, %d; one market of %s: %d trades on "
        "the newer tape, %d on the older" % (edge, len(lists[0]), mine[0], len(lists[1]), mine[1], new[0]["ticker"][:23],
                                             n[0], n[1]))
    assert n[0], "BLOCKED: G-PROBE: no trade"
    st = k0.load_state()
    st["probe"] = edge
    k0.save_state(st)
    out("G-PROBE PASS: both listings and both tapes answer")


# the seller of the twenty-five dates read already, by the Architect's other implementation: date, orders, contracts,
# dollars, dollars by the chance
EXPECTED = """
2026-11-27 17 82.07 36.4045 6.2015
2026-11-28 14 90.00 -41.5548 6.6231
2026-11-29 14 77.09 24.5201 5.7250
2026-11-30 14 93.87 -59.0915 1.8917
2026-12-01 21 97.25 38.0659 7.0104
2026-12-02 20 95.85 21.8873 5.8757
2026-12-03 15 55.72 15.5133 4.3894
2026-12-04 14 74.36 -35.3442 1.9738
2026-12-05 18 77.70 -6.9728 4.1488
2026-12-06 16 86.92 10.2081 5.9661
2026-12-07 18 86.20 38.5726 5.3366
2026-12-08 15 90.00 19.3713 6.8342
2026-12-09 23 90.00 -3.5662 5.4055
2026-12-10 17 80.00 36.4009 5.9534
2026-12-11 16 70.00 26.8502 6.0380
2026-12-12 20 78.61 13.2297 6.2471
2026-12-13 13 71.66 3.9923 4.8923
2026-12-14 16 43.71 0.8686 2.9258
2026-12-15 15 53.92 23.9261 3.6170
2026-12-16 8 57.28 13.1538 2.6138
2026-12-17 15 51.21 23.4566 3.9600
2026-12-18 17 54.06 -30.9259 2.2603
2026-12-19 13 60.00 -7.1197 -0.1565
2026-12-20 17 53.93 0.8977 -4.5348
2026-12-21 11 69.10 14.1348 1.9365
"""
REH_EQUAL = 23                           # of 25 dates equal at least


def compare(book, expected):
    """(dates equal, lines): each date's orders, contracts and money against the Architect's."""
    equal, lines = 0, []
    for day, n, k, y, c in (ln.split() for ln in expected.strip().splitlines()):
        b = book.get(date.fromisoformat(day), [0, Fr(0), Fr(0), Fr(0)])
        same = b[0] == int(n) and all(abs(x - Fr(z)) <= Fr(1, 200) for x, z in zip(b[1:4], (k, y, c)))
        equal += same
        lines.append("REHEARSAL %s: %d orders, %s contracts, %s USD, %s by the chance; the Architect's %s, %s, %s, %s: %s" % (
            day, b[0], dec(b[1], 2), dec(b[2], 4), dec(b[3], 4), n, k, y, c, "equal" if same else "DIFFERENT"))
    return equal, lines


def mode_rehearse():
    """G-REHEARSAL: the twenty-five dates, read already, through every step of `read`; the seller's day against the
    Architect's other implementation's."""
    k0.floor_check()
    st = k0.load_state()
    assert st.get("probe"), "BLOCKED: no G-PROBE PASS recorded"
    os.makedirs(REH, exist_ok=True)
    src = k0.Source(k0.Sink(os.path.join(REH, RAW)), k0.Net())
    got = read_days(REHEARSAL, src, REH)
    out("rehearsal: %s; %d requests, %d replayed" % (json.dumps(got, sort_keys=True), src.i, src.kept))
    shocks = the_shocks()
    book = book_of(REH, {d: Odds(shocks, d) for d in REHEARSAL})
    equal, lines = compare(book, EXPECTED)
    for ln in lines + ["REHEARSAL RULE %s" % line_of(book, len(REHEARSAL))]:
        out(ln)
    ok = got["dates"] == len(REHEARSAL) and equal >= REH_EQUAL
    out("G-REHEARSAL %s: %d of %d dates, %d equal" % ("PASS" if ok else "FAIL", got["dates"], len(REHEARSAL), equal))
    assert ok, "BLOCKED: G-REHEARSAL"
    st["rehearse"] = {"at": k0.utc(time.time()), "equal": equal}
    k0.save_state(st)


def mode_read():
    """G-READ: the 86 dates, every reply kept before it is used; a run ended early is run again and goes on."""
    k0.floor_check()
    st = k0.load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW)), net)
    got = read_days(UNREAD, src, RUN)
    out("read: %s" % json.dumps(got, sort_keys=True))
    out("requests %s, retries %s; %d replies replayed" % (dict(net.count), dict(net.retries), src.kept))
    ok = got["dates"] == len(UNREAD) and got["whole"] >= len(UNREAD) - 4 and got["silent"] <= got["markets"] // 50
    out("G-READ %s: %d of %d dates, %d of them with all ten strikes; %d markets, %d without a trade; %d trades, %d in "
        "their date" % ("PASS" if ok else "FAIL", got["dates"], len(UNREAD), got["whole"], got["markets"], got["silent"],
                        got["trades"], got["inside"]))
    assert ok, "BLOCKED: G-READ"
    st["read"] = dict(got, at=k0.utc(time.time()))
    k0.save_state(st)


def mode_reread():
    """DETERMINISM: the three files again from the kept replies alone."""
    st = k0.load_state()
    got = read_days(UNREAD, k0.Source(k0.Sink(os.path.join(RUN, RAW))), REREAD)
    same = sum(got["sha256"][x] == st["read"]["sha256"][x] == k0.sha256_file(os.path.join(RUN, x)) for x in FILES)
    assert same == len(FILES), "DETERMINISM FAIL: %d of %d" % (same, len(FILES))
    st["reread"] = k0.utc(time.time())
    k0.save_state(st)
    out("DETERMINISM PASS: %d of %d files from the kept replies, byte for byte" % (same, len(FILES)))


def answer_gate(st):
    """No result of the 86 dates is set beside a price before their files are on disk under their recorded SHA-256, the
    rehearsal and the second reading have passed, and this file's commit is on origin."""
    assert st.get("rehearse") and st.get("read") and st.get("reread"), "BLOCKED: a PASS before the score is missing"
    for name in FILES:
        assert k0.sha256_file(os.path.join(RUN, name)) == st["read"]["sha256"][name], "BLOCKED: %s is another" % name
    head = k0.git("rev-parse", "HEAD", tree=WT)
    remote = k0.git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=k0.PRIMARY).split("\t")[0]
    committed = subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE], capture_output=True,
                               check=True).stdout
    assert remote == head and k0.sha256_bytes(committed) == k0.sha256_file(os.path.join(HERE, PYFILE)), \
        "BLOCKED: this file's commit is not on origin"
    out("answer gate: the files as recorded, both passes, HEAD %s on origin" % head)
    return head


def mode_score():
    answer_gate(k0.load_state())
    doc, say = score_doc(RUN, UNREAD, the_shocks())
    for ln in say:
        out(ln)
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")


def mode_pack():
    st = k0.load_state()
    head = answer_gate(st)
    os.makedirs(k0.RELEASE_DIR, exist_ok=True)
    assets = []
    for root, tail in ((RUN, ""), (REH, "rehearsal-")):
        for name in FILES + (RAW,) + (("score.json",) if root == RUN else ()):
            asset = "tz83-%s%s%s" % (tail, name, "" if name.endswith((".gz", ".json")) else ".gz")
            path, dest = os.path.join(root, name), os.path.join(k0.RELEASE_DIR, asset)
            if asset.endswith(".jsonl.gz") and name != RAW:
                k0.gz_file_once(path, dest)
            elif not os.path.exists(dest):
                os.link(path, dest)
            assets.append({"asset": asset, "bytes": os.path.getsize(dest), "sha256": k0.sha256_file(dest)})
            out("asset %-32s %11d bytes sha256 %s" % (asset, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": TAG, "commit": head, "repo": k0.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(k0.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(k0.RELEASE_NOTES, (
        "TZ-83: EQ0's gate - Kalshi's daily markets of the biggest earthquake dated 2026-09-02 to 2026-11-26, their "
        "results, the trades of their dates, the score, every reply they rest on, and the same of the rehearsal, "
        "2026-11-27 to 2026-12-21. Instrument research/%s at %s; the shocks, research/%s. A reply is one gzip member of "
        "one JSON line: url, bytes, sha256, body.\n" % (PYFILE, head, SHOCKS[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": k0.sha256_file(k0.RELEASE_SET), "commit": head}
    k0.save_state(st)
    out("PACK: %d assets, %d bytes" % (len(assets), doc["bytes_total"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------

ST_ROOT = WORK + "/selftest"
ST_DAYS = (date(2026, 9, 2), date(2026, 9, 3))
ST_A = 1788307200                        # 2026-09-02 00:00:00 UTC
ST_SHOCKS = b"""1788220000 6.0 - -
1788310800 5.3 1788311000:5.6 1788311700:5.5r,1788320000:5.3r
1788340000 6.1 1788340300:6.2 1788341000:5.9a,1788342000:6.1r
1788360000 5.1 1788360200:5.4 -
1788400000 5.7 - 1788400900:5.7r
"""


def st_market(tag, size, result, volume="50.00", **over):
    day = date(2000 + int(tag[5:]), MONTHS.index(tag[2:5]) + 1, int(tag[:2]))
    return dict({"ticker": "%s-%s-%s" % (SERIES, tag, size), "market_type": "binary", "strike_type": "greater_or_equal",
                 "floor_strike": float(size), "status": "finalized", "result": result, "volume_fp": volume,
                 "open_time": (day - timedelta(1)).isoformat() + "T20:00:00Z",
                 "close_time": day.isoformat() + "T23:59:59Z"}, **over)


def st_trade(ticker, i, u, side, yes, n="4.00", block=False):
    return {"ticker": ticker, "trade_id": "t%d" % i, "taker_side": side, "count_fp": n, "is_block_trade": block,
            "yes_price_dollars": "%.4f" % yes, "no_price_dollars": "%.4f" % (1 - yes),
            "created_time": time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(u)) + ".250000Z"}


class StNet:
    """The self-test's venue: two rows a page, the older markets and trades on their own tapes, a trade of the cutoff's
    second on both."""

    def __init__(self, markets, trades, edge):
        self.markets, self.trades, self.edge, self.asked = markets, trades, edge, []

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        q, old = {k: v[0] for k, v in urllib.parse.parse_qs(parts.query).items()}, "/historical/" in parts.path
        if parts.path.endswith("/cutoff"):
            return json.dumps({"trades_created_ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.edge))}).encode()
        if parts.path.endswith("/markets"):
            key, rows = "markets", [m for i, m in enumerate(self.markets) if (i % 3 != 2 if old else i % 3 != 0)]
        else:
            key, rows = "trades", [x for x in self.trades if x["ticker"] == q["ticker"] and (
                stamp_us(x["created_time"]) <= self.edge * MICRO + 250000 if old else
                stamp_us(x["created_time"]) >= self.edge * MICRO)]
        at = int(q.get("cursor") or 0)
        return json.dumps({key: rows[at:at + 2], "cursor": str(at + 2) if at + 2 < len(rows) else ""},
                          default=float).encode()


def mode_selftest():
    with k0_own():
        k0.mode_selftest()
    n = [0]
    if os.path.exists(ST_ROOT):
        shutil.rmtree(ST_ROOT)

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args):
        try:
            fn(*args)
        except (AssertionError, k0.GuardError) as exc:
            return str(exc) or "refused"
        return ""
    ok("BLOCKED" in says(frozen, SHOCKS[0], "0" * 64) and (k0.NUMBER, k0.WORK, k0.TAG) == ("TZ-83-", WORK, TAG),
       "a committed file at another hash refused; TZ-56a's instrument is this TZ's")
    ok((len(UNREAD), len(REHEARSAL)) == (86, 25) and not set(UNREAD) & set(REHEARSAL) and
       UNREAD[-1] + timedelta(1) == REHEARSAL[0] and (str(UNREAD[0]), str(REHEARSAL[-1])) == ("2026-09-02", "2026-12-21"),
       "the dates no one has read, then those read already")
    ok(all(0 <= CRIT[a][k] - v < 2e-9 for a, k, v in ((400, 30, 3.0380467448491750), (400, 46, 2.9520791273444186), (
        400, 55, 2.9269649641151638))) and all(abs(CRIT[20][k] - v) < 6e-7 for k, v in (
            (30, 1.699127), (41, 1.683851), (61, 1.670649))) and all(
                [c[k] for k in sorted(c)] == sorted(c.values(), reverse=True) and sorted(c) == list(range(20, 87))
                for c in CRIT.values()), "the critical values, three of them TZ-75's, three a textbook's")
    # what is public of a shock, and when
    q = shocks_of(ST_SHOCKS)
    ok(q[0] == (1788220000, 60, None, []) and q[1] == (1788310800, 53, (1788311000, 56), [
        (1788311700, 55, True), (1788320000, 53, True)]) and "out of order" in says(shocks_of, b"2 5.0 - -\n1 5.0 - -\n") and
       "a size" in says(tenths, "55.1") and tenths("7.0") == 70, "the frozen file's shocks")
    ok([public(q[1], u) for u in (1788311089, 1788311090, 1788311759, 1788311760, 1788320060)] == [
        None, (56, 0, True), (56, 0, True), (55, 55, False), (53, 55, False)],
       "GEOFON's record ninety seconds on, the Survey's sixty, its biggest reviewed size kept")
    ok([public(q[2], u) for u in (1788341060, 1788342060)] == [(59, 0, False), (61, 61, False)] and
       public(q[0], 1788220000) is None and public(q[0], 1788220001) == (60, 60, False) and
       public(q[3], 1788360000 + 9 * DAY) == (54, 0, True), "an automatic size settles nothing; a shock the Survey never listed")
    # the odds
    a, b = ST_A + 3600, ST_A + DAY
    quad = sum(K * 10 ** A * ((t + 0.5) / 1000 + C) ** -(1 + P1) / 1000 for t in range(500, 1400))
    ok(abs(expected([], a, b) - MU * 23 / 24) < 1e-12 and
       abs(expected([(ST_A, 60)], ST_A + DAY // 2, ST_A + 7 * DAY // 5) - MU * 0.9 - quad) < 1e-6 and
       expected([(a - WINDOW_S, 60), (a + 1, 70), (a, 49)], a, b) == expected([], a, b),
       "the shocks expected, by another arithmetic; none after its window, none to come, none under 5.0")
    ok([chance(m, 2.0) for m in (52, 60, 70)] == [round(1e6 * (1 - math.exp(-math.exp(x) * 2.0 ** y))) for x, y in (
        CHANCE[52], CHANCE[60], CHANCE[70])] and chance(52, 3.0) > chance(52, 2.0) > chance(54, 2.0) and
       sorted(CHANCE) == list(STRIKES), "a chance by its constants, higher for more shocks and a lower strike")
    o = Odds(q, ST_DAYS[0])
    ok(o.shocks == q[:4] and o.a == ST_A, "a date's shocks: sixty-one days back and to its end")
    before, after = o.yes(60, 1788310000), o.yes(60, 1788311090)
    ok(before == (chance(60, expected([(1788220000, 60)], 1788310000 - BLIND_S, b)), False) and after == (chance(
        60, expected([(1788220000, 60), (1788310800, 56)], 1788311090 - BLIND_S, b)), True) and
       o.yes(62, 1788311090)[1] is False and o.yes(60, 1788311760)[1] is False,
       "the odds of what is public, the last six minutes to come; held while GEOFON alone knows of 5.6")
    ok([o.yes(m, u)[0] == MICRO for m, u in ((54, 1788311759), (54, 1788311760), (54, 1788330000), (56, 1788311760), (
        60, 1788342059), (60, 1788342060), (62, 1788350000))] == [False, True, True, False, False, True, False],
       "certain once a reviewed size reaches the strike, and never less after")
    ok([o.came(m, u) == MICRO for m, u in ((54, 1788310799), (54, 1788310800), (60, 1788340000), (62, 1788340000), (
        52, 1788306000))] == [False, True, True, False, False] and
       o.came(62, 1788360100) == chance(62, expected([(1788220000, 60), (1788310800, 53), (1788340000, 61), (
           1788360000, 54)], 1788360100, b)), "what had come, known or not, at its size by the cutoff")
    late = shocks_of(b"1788310800 6.0 - 1788310900:5.5r,1788500000:6.0r\n1788310900 6.0 - 1788500000:6.0r\n")
    ok([Odds(late, ST_DAYS[0]).came(m, 1788320000) == MICRO for m in (54, 56, 60)] == [True, False, False],
       "a size or a shock published after the cutoff settles nothing")
    # the listing and the tapes
    m = st_market("02SEP26", "5.4", "yes")
    ok(market_of(m, ST_DAYS) == ([m["ticker"], "2026-09-02", 54, "50.00", (ST_A - 4 * 3600) * MICRO, (b - 1) * MICRO], "yes"),
       "a market, and its result apart")
    ok([market_of(x, ST_DAYS) for x in (dict(m, ticker="KXBIGGESTQUAKE-25-8.0"), st_market("04SEP26", "5.4", "no"), dict(
        m, ticker=m["ticker"][:-3] + "5.5", floor_strike=5.5), dict(m, floor_strike=5.6), dict(m, strike_type="between"), dict(
            m, status="closed"), dict(m, result=""))] == ["ticker", "date", "shape", "shape", "shape", "result", "result"],
       "what is no market of the dates")
    x = st_trade(m["ticker"], 1, ST_A, "yes", 0.37)
    ok(trade_of(x, m["ticker"]) == [ST_A * MICRO + 250000, "t1", "yes", "4", 370000] and
       trade_of(dict(x, is_block_trade=True), m["ticker"]) is None and "not" in says(trade_of, x, "other") and
       "price" in says(trade_of, dict(x, no_price_dollars="0.6200"), m["ticker"]) and
       stamp_us("1970-01-01T00:00:01Z") == MICRO and "an instant" in says(stamp_us, "1970-01-01T00:00:01+00:00"),
       "a trade, a block, and what is refused")
    marks = [st_market(tag, "%d.%d" % divmod(s, 10), "yes" if s <= top else "no") for tag, top in (
        ("02SEP26", 60), ("03SEP26", 56)) for s in STRIKES if (tag, s) != ("03SEP26", 70)]
    marks += [st_market("04SEP26", "5.4", "no"), st_market("02SEP26", "5.4", "yes")]
    tick = [k["ticker"] for k in marks]
    u0 = 1788310000
    said = [(0, u0, "yes", 0.80, "4.00"), (0, ST_A - 5, "yes", 0.99, "4.00"), (4, u0, "yes", 0.32, "4.00"),
            (4, u0 + 1, "yes", 0.32, "9.00"), (4, u0 + 2, "yes", 0.32, "9.00"), (4, u0 + 3, "no", 0.32, "9.00"),
            (4, 1788311100, "yes", 0.90, "9.00"), (5, 1788342100, "yes", 0.20, "2.50"), (14, 1788394000, "yes", 0.35, "5.00")]
    trades = [st_trade(tick[i], k, u, side, yes, z) for k, (i, u, side, yes, z) in enumerate(said)]
    trades.append(st_trade(tick[4], 99, u0, "yes", 0.60, "4.00", block=True))
    net = StNet(marks, trades, u0 + 2)
    src = k0.Source(k0.Sink(ST_ROOT + "/raw"), net)
    first = read_days(ST_DAYS, src, ST_ROOT + "/one")
    again = read_days(ST_DAYS, k0.Source(k0.Sink(ST_ROOT + "/raw")), ST_ROOT + "/two")
    ok(first == again and len(net.asked) == src.live and [first[k] for k in ("markets", "dates", "whole", "trades", "inside",
                                                                            "blocks", "silent")] == [19, 2, 1, 9, 8, 1, 15] and
       first["reasons"] == {"date": 2}, "read from both listings and both tapes, and again from the kept replies")
    ok(sum("/historical/trades" in u for u in net.asked) >= 10 and not any(
        "/historical/trades" in u and "03SEP26" in u for u in net.asked) and
       [len(r["t"]) for r in jsonl(ST_ROOT + "/one", FILES[2])][:6] == [1, 0, 0, 0, 5, 1],
       "each market asked of the tapes that hold it, a trade of both kept once, none of another date")
    # the seller
    o = Odds(q, ST_DAYS[0])
    p60, _held = o.yes(60, u0)

    def deal(over, z="4", u=u0, side="yes"):
        return [u * MICRO, side, z, p60 + EDGE + UNDER + over]
    ok([len(sold(60, [deal(x)], o)) for x in (0, -1, FAR - EDGE - 1, FAR - EDGE)] == [1, 0, 1, 0],
       "five cents over the odds and under twenty, to the millionth")
    ok(sold(60, [deal(9000, "4"), deal(9500, "9", u0 + 1), deal(9500, "9", u0 + 2)], o) == [
        [Fr(4), p60 + EDGE + 9000, o.came(60, u0)], [Fr(6), p60 + EDGE + 9500, o.came(60, u0 + 1)]],
       "ten contracts of a strike, a cent under the price paid")
    ok(orders_of([[5, "yes", "2", 400000], [5, "yes", "3", 380000], [5, "no", "7", 300000], [4, "yes", "1", 500000], [
        5, "no", "1", 350000]], "yes") == [(4, Fr(1), 500000), (5, Fr(5), 380000)] and orders_of([[
            5, "no", "7", 300000], [5, "no", "1", 350000]], "no") == [(5, Fr(8), 650000)],
       "an order that swept two prices met at the better, either side's")
    known, unsure = (o.yes(60, u)[0] + EDGE + UNDER for u in (1788311800, 1788311100))
    ok(not sold(60, [[1788311100 * MICRO, "yes", "4", unsure], deal(0, side="no")], o) and
       sold(60, [[1788311800 * MICRO, "yes", "4", known]], o) and
       not sold(70, [[u0 * MICRO, "yes", "4", 59999]], o, edge=-MICRO) and
       len(sold(70, [[u0 * MICRO, "yes", "4", 60000]], o, edge=-MICRO)) == 1,
       "nothing while a shock is known by GEOFON alone, to a buyer of NO, or under five cents")
    ok([len(sold(60, [deal(0)], o, hours=x)) for x in ((0, 1), (1, 24))] == [1, 0] and
       len(sold(60, [deal(-1)], o, under=UNDER - 1)) == 1 and
       sold(52, [[u0 * MICRO, "no", "3", 300000]], o, side="no", far=MICRO) == [
           [Fr(3), 690000, MICRO - o.came(52, u0)]], "the barred terms, and a seller of NO")
    book = book_of(ST_ROOT + "/one", {d: Odds(q, d) for d in ST_DAYS})
    by = Fr(4 * (310000 - o.came(60, u0)) + 6 * (310000 - o.came(60, u0 + 1)) + Fr(5, 2) * (
        190000 - o.came(62, 1788342100)), MICRO)
    ok(790000 - o.yes(52, u0)[0] < EDGE and sorted(book) == list(ST_DAYS) and book[ST_DAYS[0]] == [
        3, Fr("12.5"), Fr("-6.90") + Fr("0.475"), by, Fr("6.90") + Fr("2.025")],
       "a date's book: ten sold at 0.31 and lost, two and a half at 0.19 and kept")
    ok([u[0] for u in units_of(book)] == [ST_DAYS[0]] and book[ST_DAYS[1]][1] == 5, "a unit holds ten contracts")
    # the reading
    ok(abs(t_of([1, 2, 3, 4]) - 2.5 / math.sqrt(5 / 12)) < 1e-12 and abs(t_of([1, 2, 3, 4], 2.0) - 0.5 / math.sqrt(
        5 / 12)) < 1e-12, "a t by hand")

    def made(money, wave, by, wave2=0.01, days_n=40):
        return [(None, 3, Fr(10), Fr(10 * round(MICRO * (money + (-1) ** i * wave)), MICRO), Fr(10 * round(
            MICRO * (by + (-1) ** (i // 2) * wave2)), MICRO), Fr(5)) for i in range(days_n)]
    ok([reading_of(x)[0] for x in (made(0.05, 0.3, 0.05), made(-0.01, 0.3, 0.05), made(0.05, 0.3, 0.02, 0.1), made(
        0.05, 0.3, -0.02), made(-0.2, 0.3, 0.05), made(0.001, 0.12, 0.05), made(0.05, 0.3, 0.05, days_n=19))] == [
            "OPEN", "UNDECIDABLE", "UNDECIDABLE", "CLOSED", "CLOSED", "UNDECIDABLE", "UNDECIDABLE"],
       "open; money lost; the chance's mean undecided; under a cent; the odds refuted; doubted; too few units")
    f = reading_of(made(0.05, 0.3, 0.05))[1]
    ok(f["crit"] == CRIT[400][40] and f["doubt"] == CRIT[20][40] and abs(f["mean"] - 0.05) < 1e-9 and sorted(DECISIONS) == [
        "CLOSED", "OPEN", "UNDECIDABLE"], "its figures and its decisions")
    doc, say = score_doc(ST_ROOT + "/one", ST_DAYS, q)
    ok(doc["reading"] == "UNDECIDABLE" and len(doc["units"]) == 1 and say[0].startswith(
        "UNIT 1 2026-09-02: 3 orders, 12.50 contracts, -6.4250 USD") and say[1].startswith("RULE 4 orders, 17.50") and
       sum(s.startswith("BARRED") for s in say) == 2 + len(STRIKES) + len(BARRED) and
       say[-1] == "READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK", "the score's lines")
    text = "2026-09-02 3 12.50 -6.4250 %.4f\n2026-09-03 1 5.00 0.0000 0.0000" % book[ST_DAYS[0]][3]
    ok(compare(book, text)[0] == 1 and "DIFFERENT" in compare(book, text)[1][1], "a date equal and a date not")
    # what the hook and the gate let through
    asked = (("read", KALSHI), ("probe", KALSHI), ("rehearse", KALSHI), ("score", KALSHI), ("reread", KALSHI),
             ("read", "https://gamma-api.polymarket.com"), ("verify", KALSHI))
    ok([k0.policy(mode, "urllib.Request", (url,)) is None for mode, url in asked] == [True] * 3 + [False] * 4,
       "a request's host and mode")
    ok(k0.policy("read", "open", (WORK + "/run/x", "w", 0)) is None and k0.policy("read", "open", ("/root/x", "w", 0)) and
       k0.policy("read", "open", ("/var/lib/wx1-paper/state.json", "r", 0)),
       "no write outside the work tree, no read of the paper run's record")
    ok("a PASS before the score" in says(answer_gate, {"rehearse": 1, "read": {"sha256": {}}}),
       "no reading before its passes")
    out("SELFTEST PASS: %d checks" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


@contextlib.contextmanager
def k0_own():
    """TZ-56a's own floors, hosts and modes, for its self-test alone, which asserts them; this TZ's again after."""
    for name, val in K0_WAS.items():
        setattr(k0, name, val)
    try:
        yield
    finally:
        for name in K0_WAS:
            setattr(k0, name, K0_SET[name])


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
             "selftest": mode_selftest, "probe": mode_probe, "rehearse": mode_rehearse, "read": mode_read,
             "reread": mode_reread, "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify,
             "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0.MODE[0], rc = mode, 1
    try:
        if mode in ("rehearse", "read", "reread", "score", "pack"):
            rec = {"mode": mode, "at": k0.utc(time.time()), "file": k0.sha256_file(os.path.join(HERE, PYFILE))}
            with open(k0.LEDGER, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
