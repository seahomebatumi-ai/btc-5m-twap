#!/usr/bin/env python3
"""TZ-88 - TE0's gate: in Kalshi's daily market of Truflation's electric-vehicle index, KXTRUEV, does buying the side
whose displayed ask stands eight cents or more under the chance that three metals' public prices give it, held to
settlement, earn after the taker's fee, by days? One look over seventy dates of 2026-04-17 to 2026-12-23 whose quotes no
one had read when this file was committed. The index is a basket of metals, copper most of it, read at the close of New
York's session; its last published value moved by copper's, platinum's and palladium's prices since says where today's will
stand. The band's arithmetic, the fee, the reading and the kept replies are GF0's, whose committed instrument,
research/tz78-gf0-gas-follow.py, is loaded by its SHA-256 and executed as it stands; this file adds the market and its
dates, the metals' prices, the forecast, the rule and the terms of the reading.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-88
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-78's, then this file's own; no request
    rehearse        two dates read already, one of the archive and one of the live pages, against the figures of the
                    Architect's own program (G-REHEARSAL)
    frame census    the set's markets and every value published before them; then the metals' minutes, each market's
                    quotes and its purchases, every reply kept (G-FRAME, G-CENSUS)
    recensus        both again from the kept replies alone, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com and data.binance.vision, anonymously, in rehearse, frame and census; GitHub's in verify;
git against origin. It writes under /root/tz88-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every
assert of the mode held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-88-te0-truev-past.md; the TZ is the specification.
"""

import array
import base64
import calendar
import collections
import contextlib
import hashlib
import io
import json
import math
import os
import re
import resource
import shutil
import sys
import time
import types
import urllib.parse
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz88: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz88-te0-truev.py"
GF0 = ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c")
WORK = "/root/tz88-work"


def load():
    """TZ-78's committed instrument, executed from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, GF0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == GF0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, GF0[1])
    mod = types.ModuleType("tz78")
    mod.__file__ = path
    sys.modules["tz78"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


g = load()
k0, out, was, DAY, US = g.k0, g.out, g.WORK, g.DAY, g.US

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

ANCHOR = "TE0's gate waits for TZ-88"      # the words of the map in force that say this TZ has not run
SERIES = "KXTRUEV"
# every event the venue lists to 2026-12-23, by the date it is named for
CALENDAR = ("APR 15 16 17 18 19 20 21 22 23 24 27 28 29 30 MAY 1 4 6 7 8 11 12 13 14 15 18 19 20 21 22 25 26 27 28 29 "
            "JUN 1 2 3 4 5 8 9 10 11 12 JUL 23 27 28 29 30 31 AUG 3 4 5 6 7 10 11 12 13 14 17 18 19 20 21 24 25 26 27 28 31 "
            "SEP 1 2 3 4 7 8 9 10 11 14 15 16 17 18 21 22 23 24 25 28 29 30 OCT 1 2 5 6 7 8 9 12 13 14 15 16 19 20 21 22 23 26 "
            "27 28 29 30 NOV 2 3 4 5 6 9 10 11 12 13 16 17 18 19 20 23 24 25 26 27 30 DEC 1 2 3 4 7 8 9 10 11 14 15 16 17 18 21 "
            "22 23")
# the set is its odd dates, but the first event, which none precedes, and those whose markets closed from 2026-11-12 to
# 2026-11-28, which TZ-56a's and TZ-62's frames read; the even dates were read to find the rule
LEFT_OUT = "APR 15 NOV 11 13 17 19 23 25 27"
AUTUMN = 1790812800          # 2026-10-01 00:00:00 UTC: the units a live unit's opening hangs on begin here
NOVEMBER = 1793491200        # 2026-11-01 00:00:00 UTC: New York leaves summer time
METALS = "data.binance.vision"
SYMBOLS = ("COPPERUSDT", "XPTUSDT", "XPDUSDT")      # copper, platinum and palladium, Binance's perpetuals
WEIGHTS = (0.65, 0.05, 0.05)       # the index's move for a move of one in each: the even dates' own, rounded to 0.05
READ_H = (21, 22)            # the hour, UTC, the index's prices are read at: 17:00 in New York, summer and winter
SD_DAY = 0.0033              # the forecast's deviation, a share of the index: what the three metals leave out, a trading day,
SD_COPPER, COPPER_S = 0.0115, 82800          # and copper's own in the 23 hours before the reading, by the root of time
PUBLIC_S = 60                # seconds after a value's settlement from which it is used
BASES = 3                    # events back a published value is looked for at most
EDGE, LOW, HIGH = 0.08, 0.05, 0.95           # the ask under its chance, after the fee; and the band of asks bought
VARIANTS = (("the rule", {}),                          # over the same dates; the others decide nothing
            ("an edge of 0.05", {"edge": 0.05}),
            ("an edge of 0.12", {"edge": 0.12}),
            ("asks under 0.80", {"high": 0.799}),
            ("ten minutes late", {"late": 10}),
            ("copper alone", {"weights": (0.70, 0.0, 0.0)}))
MIN_BUYS = 3                 # purchases a date holds at least to be a unit
MIN_UNITS = 30               # units: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/400 for 30 to 70 units, their degrees of freedom one less: TZ-87's table, whose tails are at
# most 1/400
T_CRIT = dict(enumerate((
    "3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573 2.985244060 "
    "2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128 2.948781311 "
    "2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965 2.924701037 "
    "2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217 2.907612561 "
    "2.906015287 2.904467941 2.902968218 2.901513953 2.900103111"
).split(), 30))
SPAN_S = 279960              # seconds of one-minute candles a request spans at most: 4,666, under the venue's 5,000
PROJECT_DAYS = 10
CENSUS_MAX_S = 7200          # census's fail-fast: its time projected after its first ten dates
EMPTY_MAX = 3                # dates that may list no market
# two dates read already (map section 5): one of the archive, one of the live pages
REHEARSED = "SEP 16 DEC 22"
# their figures by the Architect's own program, none of this file's functions in it (TZ-88 section 1.5)
FIGURES = ("markets", "candles", "purchases", "won", "money")
EXPECTED = {"KXTRUEV-26SEP16": (15, 6568, 5, 2, "87973/1000000"),
            "KXTRUEV-26DEC22": (15, 707, 4, 2, "192301/500000")}
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "LATE": "NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS",
             "NO EARN": "THE ROUTE CLOSES", "UNDECIDABLE": "NO UNIT ON THIS READING"}


def dates_of(text):
    """The dates' midnights, UTC, in order, of a calendar's text. Pure."""
    got, month = [], None
    for w in text.split():
        if w in g.MONTHS:
            month = g.MONTHS.index(w) + 1
        else:
            got.append(calendar.timegm((2026, month, int(w), 0, 0, 0)))
    return got


ORDER = dates_of(CALENDAR)
EVENTS = {d: "%s-%s" % (SERIES, g.day_tag(d)) for d in ORDER}
SET = tuple(d for d in ORDER if time.gmtime(d).tm_mday % 2 and d not in dates_of(LEFT_OUT))
REH = tuple(dates_of(REHEARSED))


def read_at(d):
    """The second the index of date `d` reads its prices at: 17:00 in New York. Pure."""
    return d + READ_H[d >= NOVEMBER] * 3600


def before(d):
    """The BASES events before date `d`, the latest first. Pure."""
    i = ORDER.index(d)
    return ORDER[max(0, i - BASES):i][::-1]


# ---- the two sources, and the pace of the requests (TZ-88 section 1.3) -------------------------------------------------


class Paced(k0.Net):
    """TZ-56a's requests at the pace their cost allows: Kalshi refills an address by 200 tokens a second and a page here
    costs 50. A file of the metals' archive is kept as the text of its base64, since a kept reply is text."""

    def get(self, url):
        k0.GAP_S.update({"api.elections.kalshi.com": 0.27, METALS: 0.1})
        body = super().get(url)
        return base64.b64encode(body) if urllib.parse.urlsplit(url).hostname == METALS else body


def page_url(path, **q):
    return g.KALSHI + path + "?" + urllib.parse.urlencode([(k, v) for k, v in q.items() if v is not None])


def listed(event, old, src):
    """An event's markets: from the archive where `old`, from the live pages where not, and where the one asked first
    lists none, from the other. Returns ([market], whether the archive holds them, requests)."""
    asked = 0
    for half in (old, not old):
        doc = src.json(page_url("/historical/markets" if half else "/markets", event_ticker=event, limit=1000))
        asked += 1
        ms = doc.get("markets")
        assert isinstance(ms, list) and not (ms and doc.get("cursor")), "a listing of %s without its markets, or cut" % event
        if ms:
            return ms, half, asked
    return [], old, asked


def close_text(side):
    """A minute's closing quote as the venue writes it: `close_dollars` on the live pages, `close` in the archive. Pure."""
    v = (side or {}).get("close_dollars", (side or {}).get("close"))
    return None if v is None else g.dec_text(v)


def quotes_of(row, src):
    """A market's quotes from its opening to its close: ([(the minute's end, yes bid, yes ask)], requests). A candle two
    spans share must agree."""
    path = ("/historical/markets/%s/candlesticks" % row["ticker"] if row["old"] else
            "/series/%s/markets/%s/candlesticks" % (SERIES, row["ticker"]))
    got, a, until, asked = {}, row["open_us"] // US, -(-row["close_us"] // US), 0
    while a < until:
        b = min(a + SPAN_S, until)
        cs = src.json(page_url(path, start_ts=a, end_ts=b, period_interval=1)).get("candlesticks")
        asked += 1
        assert isinstance(cs, list), "a candlestick reply without candles: %s" % row["ticker"]
        for c in cs:
            v = (close_text(c.get("yes_bid")), close_text(c.get("yes_ask")))
            e = int(c["end_period_ts"])
            assert got.setdefault(e, v) == v, "BLOCKED: %s's candle at %d differs between two spans" % (row["ticker"], e)
        a = b
    return g.quote_index((e, v[0], v[1]) for e, v in got.items()), asked


def metal_url(symbol, d):
    return "https://%s/data/futures/um/daily/klines/%s/1m/%s-1m-%s.zip" % (METALS, symbol, symbol, g.iso(d)[:10])


def closes_of(raw, d):
    """A day's file of one-minute candles: the closing price of each of its 1,440 minutes, NaN where it holds none. Pure."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        text = z.read(z.namelist()[0]).decode("ascii")
    got = array.array("d", [math.nan]) * 1440
    for line in text.split("\n"):
        f = line.split(",")
        if f[0].isdigit():
            i, rest = divmod(int(f[0]) - d * 1000, 60000)
            assert 0 <= i < 1440 and not rest and float(f[4]) > 0, "a candle of another day, or no price: %s" % line[:60]
            got[i] = float(f[4])
    return got


class Metals:
    """The three metals' minutes, by day; a price is asked for by the second it is wanted at."""

    def __init__(self):
        self.closes = {}

    def read(self, days, src):
        for d in sorted(days):
            for s in SYMBOLS:
                self.closes[s, d] = closes_of(base64.b64decode(src.get(metal_url(s, d))), d)
        return len(days) * len(SYMBOLS)

    def price(self, symbol, u):
        """The last price at or before second `u`: the close of the minute that ended then, or of the last of that day that
        holds one."""
        d = (u - 60) // DAY * DAY
        day, i = self.closes[symbol, d], (u - 60 - d) // 60
        while i >= 0 and math.isnan(day[i]):
            i -= 1
        assert i >= 0, "BLOCKED: no price of %s at %s" % (symbol, g.utc(u))
        return day[i]


# ---- the forecast and the rule (TZ-88 section 1.2) ---------------------------------------------------------------------


def student5(x):
    """P(T <= x) for Student's t with five degrees of freedom, in closed form. Pure."""
    r, q = x / math.sqrt(5.0), 1.0 / (1.0 + x * x / 5.0)
    return 0.5 + (math.atan(r) + r * q * (1.0 + 2.0 * q / 3.0)) / math.pi


def minutes_of(row):
    """The whole minutes a market is looked at: after its opening, before its close. Pure."""
    return range(row["open_us"] // US // 60 * 60 + 60, -(-row["close_us"] // US), 60)


def forecast(d, minutes, values, metals, weights):
    """At each minute, from what was public by then alone: (the index's logarithm expected, its deviation), or None where no
    value was. `values`: {date: (value, the instant it was settled at)}."""
    got, level, end, held = [], {}, read_at(d), [(b,) + values[b] for b in before(d) if b in values]
    for u in minutes:
        base = next(((b, v) for b, v, at in held if at + PUBLIC_S * US <= u * US), None)
        if base is None:
            got.append(None)
            continue
        b, v = base
        if b not in level:
            level[b] = math.log(v) - sum(w * math.log(metals.price(s, read_at(b))) for s, w in zip(SYMBOLS, weights) if w)
        now = min(u, end)
        mean = level[b] + sum(w * math.log(metals.price(s, now)) for s, w in zip(SYMBOLS, weights) if w)
        days = ORDER.index(d) - ORDER.index(b)
        got.append((mean, math.sqrt(days * SD_DAY ** 2 + SD_COPPER ** 2 * max(0, end - u) / COPPER_S)))
    return got


def edges(minutes, quotes, path, strike):
    """For each side, at each minute: (its ask, exact; the chance it wins; the chance less the ask and the taker's fee), or
    None where no quote or no forecast stands or the ask is out of the band. Pure."""
    got, j, q, k = {"yes": [], "no": []}, 0, None, math.log(strike)
    for u, f in zip(minutes, path):
        while j < len(quotes) and quotes[j][0] <= u:
            q = quotes[j]
            j += 1
        up = None
        for side in ("yes", "no"):
            ask = None if q is None or f is None else g.ask_of(q, side)
            if ask is None or not LOW <= float(ask) <= HIGH:
                got[side].append(None)
                continue
            if up is None:
                up = student5((f[0] - k) / f[1])
            p, a = up if side == "yes" else 1.0 - up, float(ask)
            got[side].append((ask, p, p - a - float(g.FEE) * a * (1.0 - a)))
    return got


def purchase(looks, edge=EDGE, high=HIGH, late=0):
    """One side's purchase: at the first minute whose look, and the look a minute before it, both hold the edge at an ask of
    the band - or, `late` minutes after such a minute, where the ask then is no dearer. Returns (the look's index, the ask,
    the chance) or None. Pure."""
    good = [x is not None and x[2] >= edge and float(x[0]) <= high for x in looks]
    for n in range(1, len(looks)):
        if good[n] and good[n - 1]:
            m = n + late
            if m < len(looks) and looks[m] is not None and looks[m][0] <= looks[n][0]:
                return m, looks[m][0], looks[n][1]
    return None


# ---- the frame and the census, in the places of TZ-78's (TZ-88 section 1.3) --------------------------------------------


def class_of(m, d, old):
    """A listed market of date `d`'s event: (row, None), or (None, the first reason it is no row). Traded or not, for an ask
    stands without a trade. Pure."""
    t = m.get("ticker")
    if not isinstance(t, str) or not t.startswith(EVENTS[d] + "-") or m.get("event_ticker") != EVENTS[d]:
        return None, "shape"
    if m.get("market_type") != "binary" or m.get("strike_type") != "greater" or not (m.get("floor_strike") or 0) > 0:
        return None, "type"
    if m.get("status") != "finalized":
        return None, "status"
    if m.get("result") not in ("yes", "no"):
        return None, "result"
    return {"kind": "market", "day": d, "ticker": t, "old": old, "open_us": k0.us_of(m["open_time"]),
            "close_us": k0.us_of(m["close_time"]), "strike": float(m["floor_strike"]), "label": m["result"]}, None


def value_of(ms, d):
    """The value an event settled on and the instant it did, one for all its markets; None where they hold none. Pure."""
    got = {(m.get("expiration_value"), m.get("settlement_ts")) for m in ms}
    if len(got) != 1 or not all(next(iter(got))):
        return None
    v, at = got.pop()
    return {"kind": "value", "day": d, "value": float(v.replace(",", "")), "settled_us": k0.us_of(at)}


def build_frame(days, _lo, _hi, src, path):
    """The markets of the days' events, resolved yes or no, and the value of every event before them that a forecast may
    start from; sorted by day, kind and ticker; the others counted by reason. The archive's cutoff, read first, says which
    half of the venue is asked first. Returns (markets, reasons, requests, the markets listed for each day)."""
    cut = k0.us_of(src.json(g.KALSHI + "/historical/cutoff")["market_settled_ts"]) // US
    lines, reasons, asked, per_day = [], collections.Counter(), 1, {}
    for d in sorted(set(days).union(*map(before, days))):
        ms, old, n = listed(EVENTS[d], d < cut, src)
        asked += n
        assert len({m.get("ticker") for m in ms}) == len(ms), "BLOCKED: a market of %s listed twice" % EVENTS[d]
        v = value_of(ms, d) if ms else None
        if v is None:
            reasons["no value"] += 1
        else:
            lines.append(v)
        if d in days:
            per_day[g.iso(d)] = len(ms)
            for m in ms:
                row, why = class_of(m, d, old)
                if row is None:
                    reasons[why] += 1
                else:
                    lines.append(row)
    lines.sort(key=lambda r: (r["day"], r["kind"], r.get("ticker", "")))
    k0.write_once(path, b"".join(k0.jline(r) for r in lines))
    return sum(r["kind"] == "market" for r in lines), dict(sorted(reasons.items())), asked, per_day


def split(frame_path):
    """A frame's markets, and its values: {date: (value, the instant it was settled at)}."""
    lines = g.read_rows(frame_path)
    return [r for r in lines if r["kind"] == "market"], {r["day"]: (r["value"], r["settled_us"]) for r in lines
                                                        if r["kind"] == "value"}


def days_priced(rows, values):
    """The days whose metals a forecast asks for: each market's own from its opening to the reading, and the reading of
    every event it may start from. Pure."""
    got = set()
    for d, a, b in {(r["day"], r["open_us"] // US, r["close_us"] // US) for r in rows}:
        got.update(range(a // DAY * DAY, min(b, read_at(d)) + 1, DAY))
        got.update(x for x in before(d) if x in values)
    return got


def census(frame_path, src, out_path, clock=time.monotonic):
    """The metals' days, then every market of the frame in its order: its quotes, and each variant's purchases, free of its
    result; one line, written as it is made; a first run writes the file, a later one must write the same bytes. After
    PROJECT_DAYS dates its time for all of them is projected and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    rows, values = split(frame_path)
    metals, days_n, per_day, sm, paths = Metals(), len({r["day"] for r in rows}), {}, collections.Counter(), {}
    priced = days_priced(rows, values)
    sm["files"] = metals.read(priced, src)
    out("census: %d files of the metals' minutes, %d days" % (sm["files"], len(priced)))
    t0 = clock()
    with open(out_path + ".tmp", "wb") as fd:
        for r in rows:
            d, mins = r["day"], minutes_of(r)
            if g.iso(d) not in per_day and len(per_day) == PROJECT_DAYS:
                spent = clock() - t0
                out("census: %d dates of %d in %.0f s; %.0f s projected for all" % (
                    PROJECT_DAYS, days_n, spent, spent * days_n / PROJECT_DAYS))
                assert spent * days_n <= CENSUS_MAX_S * PROJECT_DAYS, "BLOCKED: the census projected above %d s" % CENSUS_MAX_S
            quotes, asked = quotes_of(r, src)
            looks, buys = {}, {}
            for name, terms in VARIANTS:
                terms = dict(terms)
                w = terms.pop("weights", WEIGHTS)
                if (d, mins, w) not in paths:
                    paths = {k: v for k, v in paths.items() if k[0] == d}
                    paths[d, mins, w] = forecast(d, mins, values, metals, w)
                if w not in looks:
                    looks[w] = edges(mins, quotes, paths[d, mins, w], r["strike"])
                got = {s: purchase(looks[w][s], **terms) for s in ("yes", "no")}
                buys[name] = {s: [mins[v[0]], k0.fr_text(v[1]), round(v[2], 6)] for s, v in got.items() if v}
            fd.write(k0.jline({"day": d, "ticker": r["ticker"], "candles": len(quotes), "asked": asked, "buys": buys}))
            made = len(buys[VARIANTS[0][0]])
            per_day[g.iso(d)] = per_day.get(g.iso(d), 0) + made
            sm.update(rows=1, fills=made, candles=len(quotes), requests=asked, blind=sum(x is None for x in paths[d, mins, WEIGHTS]))
        fd.flush()
        os.fsync(fd.fileno())
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "fills", "candles", "requests", "files", "blind")} | {
        "sha256": sha, "per_day": per_day, "days": len(per_day)}


# ---- TZ-78's instrument pointed at this TZ ---------------------------------------------------------------------------


def moved(value):
    """A path of TZ-78's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


NAMES = ("UA", "HEADERS", "NUMBER", "OWN_TZ", "BRANCH", "TAG", "MAP_REVISION", "MAP_ROWS")      # TZ-56a's file's too
OWN = ("PYFILE", "build_frame", "census", "DAYS", "NOT_BEFORE", "MIN_FILLS", "NET")            # TZ-78's file's alone
THEIRS = dict({name: getattr(g, name) for name in NAMES + OWN}, Net=k0.Net, HOSTS=k0.VENUE_HOSTS)
HOSTS = ("api.elections.kalshi.com", METALS)
OURS = {"UA": "btc-5m-twap-tz88", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz88"}), "NUMBER": "TZ-88-",
        "OWN_TZ": "CryptoTZ/TZ-88-te0-truev-past.md", "BRANCH": "tz-88-te0-truev-past", "TAG": "tz-88-te0-inputs",
        "MAP_REVISION": "2026-12-25-a", "MAP_ROWS": THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "build_frame": build_frame,
        "census": census, "DAYS": SET, "NOT_BEFORE": max(SET) + DAY + 15 * 3600, "MIN_FILLS": MIN_BUYS,
        "NET": {**g.NET, "rehearse": HOSTS, "frame": HOSTS, "census": HOSTS}, "Net": Paced, "HOSTS": HOSTS}


def settle(names):
    """TZ-78's instrument, TZ-56a's under it and TZ-78's own table of TZ-56a's names, at `names`."""
    k0.Net, k0.VENUE_HOSTS = names["Net"], names["HOSTS"]
    for name in OWN:
        setattr(g, name, names[name])
    for name in NAMES:
        setattr(g, name, names[name])
        setattr(k0, name, names[name])
        g.K0_SET[name] = names[name]


for _name, _value in list(vars(g).items()):
    if isinstance(_value, str) and moved(_value) != _value:
        setattr(g, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
    setattr(k0, _name, moved(_value))
settle(OURS)


@contextlib.contextmanager
def as_tz78():
    """TZ-78's own number, names, functions and pace, for its self-test alone, which asserts them; this TZ's after it."""
    gaps = dict(k0.GAP_S)
    settle(THEIRS)
    try:
        yield
    finally:
        settle(OURS)
        k0.GAP_S.clear()
        k0.GAP_S.update(gaps)


# ---- the units and the reading (TZ-88 section 1.4) -------------------------------------------------------------------


def books(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(ticker, side, minute,
    ask, money, chance)]}}. The money exact."""
    labels = {r["ticker"]: r["label"] for r in split(frame_path)[0]}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for r in g.read_rows(census_path):
        for name, got in r["buys"].items():
            for side, (m, a, p) in sorted(got.items()):
                ask = k0.fr_of(a)
                made[name][r["day"]].append((r["ticker"], side, m, ask, g.money(side, labels[r["ticker"]], ask), p))
    return made


def reading_of(by_day, days):
    """The one look: the units - the dates with MIN_BUYS purchases or more - and TZ-78's look_reading of their means
    against 0 and against one cent, at the critical t of their number; fewer than MIN_UNITS, no test. Then the mean of the
    units from AUTUMN on, and the decision. Returns a dict, exact. Pure."""
    ud, means = g.unit_means(by_day, days)
    late = [x for d, x in zip(ud, means) if d >= AUTUMN]
    doc = {"reading": "UNDECIDABLE", "units": ud, "means": means, "late": sum(late, Fr(0)) / len(late) if late else None,
           "late_n": len(late), "crit": None}
    if len(ud) >= MIN_UNITS:
        doc["crit"] = T_CRIT[len(ud)]
        doc["reading"], doc["mean"], doc["var"] = g.look_reading(means, doc["crit"])
    said = doc["reading"]
    doc["decision"] = DECISIONS["LATE" if said == "EARN" and not (late and doc["late"] > g.DELTA) else said]
    return doc


def line_of(by_day, days):
    """The figures of some purchases over some dates: beside the units' mean, the money of a date at one contract a
    purchase, over every date, a date without a purchase counted at nothing. Pure."""
    ud, means = g.unit_means(by_day, days)
    rows = [f for d in days for f in by_day[d]]
    doc = {"dates": len(days), "purchases": len(rows), "won": sum(f[4] > 0 for f in rows), "units": len(ud),
           "money": g.dec(sum((f[4] for f in rows), Fr(0)), 2)}
    if rows:
        doc.update(a_contract=g.dec(sum((f[4] for f in rows), Fr(0)) / len(rows), 4), paid=g.dec(sum(
            (f[3] for f in rows), Fr(0)) / len(rows), 3), chance="%.3f" % (sum(f[5] for f in rows) / len(rows)),
            worst=g.dec(min(sum((f[4] for f in by_day[d]), Fr(0)) for d in days), 2))
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update(mean=g.dec(m, 4), t=g.t_text(m, s2, len(ud), 2), above_0=sum(x > 0 for x in means))
    return doc


def parts_of(mine, days):
    """The barred parts of the rule's purchases: by season, by month, and by the hours from a purchase to the index's
    reading. Pure."""
    parts = [("from 2026-10-01", [d for d in days if d >= AUTUMN], None), ("from 2026-11-01", [d for d in days if d >= NOVEMBER], None)]
    parts += [("2026-%02d" % m, [d for d in days if time.gmtime(d).tm_mon == m], None) for m in range(4, 13)]
    for name, a, b in (("twelve hours or more before the reading", 12, 99), ("the twelve hours before it", 0, 12),
                       ("after it", -99, 0)):
        parts.append((name, days, lambda d, f, a=a, b=b: a * 3600 <= read_at(d) - f[2] < b * 3600))
    return {name: line_of({d: [f for f in mine[d] if keep is None or keep(d, f)] for d in ds}, ds) for name, ds, keep in parts if ds}


def score_doc(frame_path, census_path, days):
    """The reading's document: each date's purchases, their money and whether it is a unit; the look and the decision; and,
    deciding nothing, the rule by parts and the variants over every date."""
    made = books(frame_path, census_path, days)
    mine = made[VARIANTS[0][0]]
    r = reading_of(mine, days)
    look = None if r["crit"] is None else {
        "mean": k0.fr_text(r["mean"]), "mean_12": g.dec(r["mean"]), "t": g.t_text(r["mean"], r["var"], len(r["units"])),
        "t_cent": g.t_text(r["mean"] - g.DELTA, r["var"], len(r["units"])), "t_crit": r["crit"],
        "above_0": sum(x > 0 for x in r["means"])}
    return {"dates": len(days), "units": [g.iso(d) for d in r["units"]], "reading": r["reading"], "decision": r["decision"],
            "look": look, "late_units": r["late_n"], "late_mean_12": None if r["late"] is None else g.dec(r["late"]),
            "by_date": {g.iso(d): {"event": EVENTS[d], "purchases": len(mine[d]), "won": sum(f[4] > 0 for f in mine[d]),
                                   "money": k0.fr_text(sum((f[4] for f in mine[d]), Fr(0))), "unit": d in r["units"],
                                   "list": [[f[0], f[1], f[2], k0.fr_text(f[3]), k0.fr_text(f[4]), f[5]] for f in mine[d]]}
                        for d in days},
            "parts": parts_of(mine, days),
            "variants": {name: line_of(made[name], days) for name, _terms in VARIANTS}}


# ---- modes -----------------------------------------------------------------------------------------------------------


def map_reading(text):
    """The map in force: (its revision; whether it is MAP_REVISION or later, says this TZ waits, holds the anchors, and
    counts its own rows as its words do; its rows). Pure."""
    rev = re.findall(r"^\*\*Revision string:\*\* `(\d{4}-\d\d-\d\d-[a-z])`$", text, re.M)
    rows = k0.ROW.findall(text)
    said = re.findall(r"^\*\*This revision's table holds (\d+) rows — (\d+) `frozen`, (\d+) `tracked`, (\d+) `reported`",
                      text, re.M)
    n = [sum(r[3] == s for r in rows) for s in ("frozen", "tracked", "reported")]
    good = len(rev) == 1 and rev[0] >= OURS["MAP_REVISION"] and ANCHOR in text and \
        dict(k0.ANCHOR_ROW.findall(text)) == k0.ANCHORS and said == [tuple(map(str, [len(rows)] + n))]
    return rev, good, rows


def mode_fingerprint():
    path = os.path.join(k0.PRIMARY, "SYSTEM-MAP.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    rev, good, rows = map_reading(text)
    out("SYSTEM-MAP.md %d lines sha256 %s, revision %s; the least this TZ asks %s" % (
        text.count("\n"), g.sha256_file(path), rev, OURS["MAP_REVISION"]))
    assert good, "BLOCKED: the map in force is not one this TZ can run against"
    for k, rel in sorted(k0.ANCHOR_FILES.items()):
        h = g.sha256_file(os.path.join(k0.PRIMARY, rel))[:12]
        assert h == k0.ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, k0.ANCHORS[k])
    frozen = 0
    for rel, lines, size, state, sha in rows:
        with open(os.path.join(k0.PRIMARY, rel), "rb") as fh:
            blob = fh.read()
        got = (blob.count(b"\n"), len(blob), g.sha256_bytes(blob))
        if state == "frozen":
            want = (int(lines.replace(",", "")), int(size.replace(",", "")), sha)
            assert got == want, "BLOCKED: frozen row %s: %r, the map %r" % (rel, got, want)
            frozen += 1
        out("%-48s %6d lines %8d bytes %s %s%s" % (rel, got[0], got[1], got[2], state, " equal" * (state == "frozen")))
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, %d re-derived; %d rows, frozen %d of %d equal" % (
        rev[0], len(k0.ANCHOR_FILES), len(rows), frozen, frozen))


def walk(days, root, live, label):
    """The frame and the census of `days` under `root`, resumed from its kept replies. Returns (markets, the markets listed
    for each day, the census's summary)."""
    os.makedirs(root, exist_ok=True)
    net, fpath = k0.Net() if live else None, os.path.join(root, g.FRAME)
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, src, fpath)
    out("%s frame: %d markets; left out %s; %d requests, %d replayed" % (label, rows, reasons, asked, src.kept))
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_CENSUS)), net)
    sm = census(fpath, src, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d candles, %d purchases; %d requests, %d replayed; retries %s" % (
        label, sm["rows"], sm["candles"], sm["fills"], src.i, src.kept, dict(net.retries) if net else {}))
    assert sm["rows"] == rows, "the census is not the frame's"
    return rows, per_day, sm


def figures_of(root):
    """The rehearsal's figures by event, in FIGURES' order."""
    fpath, cpath, got = os.path.join(root, g.FRAME), os.path.join(root, g.CENSUS), {}
    made, recs = books(fpath, cpath, REH)[VARIANTS[0][0]], g.read_rows(cpath)
    for d in REH:
        mine = [r for r in recs if r["day"] == d]
        got[EVENTS[d]] = (len(mine), sum(r["candles"] for r in mine), len(made[d]), sum(f[4] > 0 for f in made[d]),
                          sum((f[4] for f in made[d]), Fr(0)))
    return got


def mode_rehearse():
    """G-REHEARSAL: two dates read already, by this file from the venue's pages and the metals' archive, against EXPECTED;
    and that one of them is the archive's and the other the live pages'."""
    g.floor_check()
    walk(REH, g.REH, True, "rehearsal")
    halves = {EVENTS[r["day"]]: r["old"] for r in split(os.path.join(g.REH, g.FRAME))[0]}
    equal = 0
    for event, got in figures_of(g.REH).items():
        for name, a, b in zip(FIGURES, got, EXPECTED[event]):
            same = a == (Fr(b) if name == "money" else b)
            equal += same
            out("G-REHEARSAL %s %-9s %s, the Architect's %s: %s" % (event, name, a, b, "equal" if same else "DIFFERENT"))
    out("G-REHEARSAL the halves of the venue: %s" % json.dumps(halves, sort_keys=True))
    want = len(FIGURES) * len(REH)
    assert equal == want and halves == {EVENTS[REH[0]]: True, EVENTS[REH[1]]: False}, "BLOCKED: G-REHEARSAL %d of %d, %s" % (
        equal, want, halves)
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": equal}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (equal, want))


def mode_frame():
    """G-FRAME: the set's markets and the values before them, every reply kept; resumes from its kept replies."""
    g.clock_gate()
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    os.makedirs(g.RUN, exist_ok=True)
    fpath, net = os.path.join(g.RUN, g.FRAME), k0.Net()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(g.DAYS, 0, 0, src, fpath)
    empty, (kept, values) = [d for d, n in per_day.items() if not n], split(fpath)
    out("frame: %d markets, %d of them the archive's; %d values; left out %s; %d requests, %d replayed; retries %s" % (
        rows, sum(r["old"] for r in kept), len(values), reasons, asked, src.kept, dict(net.retries)))
    out("frame: markets listed by date %s" % json.dumps({d[5:10]: n for d, n in per_day.items()}))
    assert len(empty) <= EMPTY_MAX, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d markets over %d dates; dates with no market %d" % (rows, len(per_day) - len(empty), len(empty)))


def mode_census():
    """G-CENSUS: the metals' minutes, every market's quotes and the rule's purchases, every reply kept; resumes from its
    kept replies."""
    g.clock_gate()
    g.floor_check()
    st, fpath = g.load_state(), os.path.join(g.RUN, g.FRAME)
    assert g.sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net, t0 = k0.Net(), time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_CENSUS)), net)
    sm = census(fpath, src, os.path.join(g.RUN, g.CENSUS))
    out("census: %d markets, %d candles, %d purchases, %d minutes of a market with no value to start from; %d requests, %d "
        "replayed, %d new, %.0f s; retries %s" % (sm["rows"], sm["candles"], sm["fills"], sm["blind"], src.i, src.kept, src.live,
                                                 time.monotonic() - t0, dict(net.retries)))
    out("census: purchases by date, label-free: %s" % json.dumps({d[5:10]: n for d, n in sm["per_day"].items()}))
    assert sm["rows"] == st["frame"]["rows"], "BLOCKED: G-CENSUS: %d markets of %d" % (sm["rows"], st["frame"]["rows"])
    st["census"] = {k: sm[k] for k in ("rows", "fills", "candles", "sha256", "files")} | {"at": g.utc(time.time())}
    g.save_state(st)
    out("G-CENSUS PASS: %d markets read over %d dates" % (sm["rows"], sm["days"]))


def mode_score():
    """The look, its decision, the parts and the variants; written once, a second run asserting the same bytes."""
    st = g.load_state()
    g.label_gate(st)
    doc = score_doc(os.path.join(g.RUN, g.FRAME), os.path.join(g.RUN, g.CENSUS), g.DAYS)
    for d, u in doc["by_date"].items():
        out("date %s: %d purchases, %d won, money %s at one contract each%s" % (
            d[:10], u["purchases"], u["won"], g.dec(g.fr_of(u["money"]), 4), "" if u["unit"] else " - not a unit"))
    for kind in ("parts", "variants"):
        for name, x in doc[kind].items():
            out("barred, %s: %s: %s" % (kind, name, json.dumps(x, sort_keys=True)))
    if doc["look"]:
        out("LOOK at %d units of %d dates: mean %s a contract, t %s against 0, %s against one cent, critical %s; %d units "
            "above 0" % (len(doc["units"]), doc["dates"], doc["look"]["mean_12"], doc["look"]["t"], doc["look"]["t_cent"],
                         doc["look"]["t_crit"], doc["look"]["above_0"]))
    out("SINCE 2026-10-01: %d units, mean %s" % (doc["late_units"], doc["late_mean_12"]))
    k0.write_once(os.path.join(g.RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("READING %s over %d units; %s" % (doc["reading"], len(doc["units"]), doc["decision"]))


def release_plan():
    """(asset name, source path, whether it is gzipped here). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz88-frame.jsonl.gz", os.path.join(run, g.FRAME), True),
            ("tz88-census.jsonl.gz", os.path.join(run, g.CENSUS), True),
            ("tz88-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz88-raw-census.jsonl.gz", os.path.join(run, g.RAW_CENSUS), False),
            ("tz88-score.json", os.path.join(run, "score.json"), False),
            ("tz88-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), False),
            ("tz88-rehearsal-raw-census.jsonl.gz", os.path.join(reh, g.RAW_CENSUS), False)]


def mode_pack():
    st = g.load_state()
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, zipped in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if zipped:
            k0.gz_file_once(src, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-40s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-88, TE0's gate on Kalshi's daily market of Truflation's electric-vehicle index, %d dates of KXTRUEV from 2026-04-17 "
        "to 2026-12-23: the frame, the census of the rule's purchases, every reply they rest on - the venue's, and the files "
        "of data.binance.vision as the text of their base64 - the score, and the rehearsal's replies. Instrument research/%s "
        "at %s, over research/%s. Every reply is one gzip member of one JSON line.\n" % (
            len(SET), PYFILE, commit, GF0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (
        len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _j(obj):
    return json.dumps(obj).encode("utf-8")


def _m(d, strike, result="yes", mtype="binary", status="finalized", whose=None, value="1000", settled=None, stype="greater",
       opened=600, closed=100740):
    """A market as the venue writes it, opened and closed so many seconds after its date's midnight."""
    return {"ticker": "%s-T%s" % (EVENTS[d], strike), "event_ticker": whose or EVENTS[d], "market_type": mtype,
            "strike_type": stype, "floor_strike": strike, "status": status, "result": result, "expiration_value": value,
            "settlement_ts": settled or g.iso(d + DAY + 51600), "volume_fp": "0.00", "open_time": g.iso(d + opened),
            "close_time": g.iso(d + closed)}


def _c(end, bid, ask, old):
    k = "close" if old else "close_dollars"
    return {"end_period_ts": end, "yes_bid": {k: bid}, "yes_ask": {k: ask}}


def _zip(d, price, head=True, holes=()):
    """A day's file as the archive holds it: `price(minute)` at the close of each minute but the holes'."""
    lines = ["open_time,open,high,low,close,volume,close_time,quote_volume,count,x,y,ignore"] * head + [
        "%d,9,9,9,%s,1,%d,1,1,1,1,0" % (d * 1000 + i * 60000, price(i), d * 1000 + i * 60000 + 59999)
        for i in range(1440) if i not in holes]
    fh = io.BytesIO()
    with zipfile.ZipFile(fh, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("x.csv", "\n".join(lines) + "\n")
    return fh.getvalue()


class World:
    """The self-test's two sources: markets by event and candles by ticker on either half of the venue, and the metals'
    files; a request it does not know is a failed assert."""

    def __init__(self, cut, markets, candles, metals):
        self.cut, self.markets, self.candles, self.metals = cut, markets, candles, metals
        self.asked, self.retries, self.count = [], {}, {}

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        if parts.hostname == METALS:
            got = re.fullmatch(r"/data/futures/um/daily/klines/(\w+)/1m/\1-1m-(\d{4})-(\d\d)-(\d\d)\.zip", parts.path)
            return base64.b64encode(self.metals(got.group(1), calendar.timegm(tuple(map(int, got.groups()[1:])) + (0, 0, 0))))
        path, q = parts.path[len("/trade-api/v2"):], dict(urllib.parse.parse_qsl(parts.query))
        if path == "/historical/cutoff":
            return _j({"market_settled_ts": g.iso(self.cut)})
        old = path.startswith("/historical/")
        if path.endswith("/candlesticks"):
            t = path.split("/")[-2]
            assert (old, t) in self.candles and q["period_interval"] == "1", "selftest: no candles for %s" % url
            a, b = int(q["start_ts"]), int(q["end_ts"])
            assert 0 < b - a <= 300000, "a span the venue refuses"
            return _j({"ticker": t, "candlesticks": [c for c in self.candles[old, t] if a <= c["end_period_ts"] <= b]})
        assert path in ("/markets", "/historical/markets") and q["limit"] == "1000", "selftest: %s" % url
        return _j({"markets": self.markets.get((old, q["event_ticker"]), []), "cursor": ""})


def _flat(symbol, d):
    return _zip(d, lambda i: {"COPPERUSDT": "5.0000", "XPTUSDT": "1400.0", "XPDUSDT": "900.0"}[symbol])


def by_words(row, quotes, values, price, terms):
    """The rule as its words have it, a minute at a time, no function of the census's in it: {side: (minute, ask)}. `price`:
    the last price of a metal at a second."""
    d, a, b = row["day"], row["open_us"] // US, row["close_us"] // US
    w = terms.get("weights", (0.65, 0.05, 0.05))
    noon = d + (22 if time.gmtime(d).tm_mon > 10 else 21) * 3600
    held, buys = {}, {}

    def chance(u):
        past = [x for x in values if x < d and values[x][1] <= (u - 60) * US and ORDER.index(d) - ORDER.index(x) <= 3]
        if not past:
            return None
        x = max(past)
        then = x + (22 if time.gmtime(x).tm_mon > 10 else 21) * 3600
        level = values[x][0]
        for s, share in zip(SYMBOLS, w):
            level *= (price(s, min(u, noon)) / price(s, then)) ** share
        far = ((ORDER.index(d) - ORDER.index(x)) * 0.0033 ** 2 + 0.0115 ** 2 * max(0, noon - u) / 82800) ** 0.5
        z = math.log(level / row["strike"]) / far
        return 1 - g.t_tail(z, 5) if z > 1.5 else g.t_tail(-z, 5) if z < -1.5 else student5(z)

    def look(u, side):
        if (u, side) not in held:
            q = [x for x in quotes if x[0] <= u]
            p = chance(u) if q and u > a and u < b else None
            held[u, side] = None
            if p is not None:
                ask = q[-1][2] if side == "yes" else 1 - q[-1][1]
                p = p if side == "yes" else 1 - p
                if Fr(5, 100) <= ask <= Fr(95, 100):
                    held[u, side] = ask, p - float(ask + Fr(7, 100) * ask * (1 - ask))
        return held[u, side]
    for side in ("yes", "no"):
        for u in range(a - a % 60 + 120, b, 60):
            two = look(u - 60, side), look(u, side)
            if all(x and x[1] >= terms.get("edge", 0.08) and x[0] <= Fr(str(terms.get("high", 0.95))) for x in two):
                then = look(u + 60 * terms.get("late", 0), side)
                if then and then[0] <= two[1][0]:
                    buys[side] = (u + 60 * terms.get("late", 0), then[0])
                    break
    return buys


def drawn(seed):
    """A market drawn from a seed with the metals and the values before it: (row, quotes, values, metals)."""
    import random
    r = random.Random(seed)
    d = r.choice([x for x in SET if x > ORDER[4]])
    row = {"day": d, "ticker": "x", "old": True, "open_us": (d + r.choice((600, 4200, 75600))) * US,
           "close_us": (d + r.choice((86340, 97200, 104340))) * US, "strike": 1000.0 + r.randrange(-30, 31), "label": "yes"}
    metals = Metals()
    for s, p, v in zip(SYMBOLS, (5.0, 1400.0, 900.0), (0.0006, 0.0008, 0.001)):
        x = p
        for day in sorted(set(before(d)) | {d, d + DAY}):
            got = array.array("d")
            for _i in range(1440):
                x *= math.exp(r.gauss(0, v))
                got.append(round(x, 4) if r.random() > 0.01 else math.nan)
            got[0] = x
            metals.closes[s, day] = got
    values = {b: (round(1000 * math.exp(r.gauss(0, 0.012)), 2), (b + DAY + r.randrange(0, 60000)) * US + r.randrange(US))
              for b in before(d) if r.random() < 0.9}
    quotes, e, bid = [], row["open_us"] // US + 60, r.randrange(5, 90)
    while e <= row["close_us"] // US:
        bid = min(96, max(0, bid + r.randrange(-4, 5)))
        quotes.append((e, Fr(bid, 100), Fr(min(100, bid + r.randrange(1, 12)), 100)))
        e += 60 * r.choice((1, 1, 3, 20, 90))
    return row, quotes, values, metals


def mode_selftest():
    for tree in (g.ST_ROOT, k0.ST_ROOT):      # what an earlier run of it left
        shutil.rmtree(tree, ignore_errors=True)
    with as_tz78():
        g.mode_selftest()
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args, **kw):
        try:
            fn(*args, **kw)
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError, IndexError, zipfile.BadZipFile) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-78's nowhere
    left = [(m.__name__, name) for m in (g, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"]) == (
        "TZ-88-", "CryptoTZ/TZ-88-te0-truev-past.md", "tz-88-te0-inputs", "tz-88-te0-truev-past", "btc-5m-twap-tz88",
        "btc-5m-twap-tz88") and (g.PYFILE, g.TAG, g.BRANCH, g.WORK, k0.WORK, k0.STATE, g.MIN_FILLS) == (
        PYFILE, "tz-88-te0-inputs", "tz-88-te0-truev-past", WORK, WORK, WORK + "/state.json", 3) and
       (g.build_frame, g.census, k0.Net) == (build_frame, census, Paced), "a name of TZ-78's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7],
       "a path of the tree moved, and no other")
    # the dates
    e = lambda *a: calendar.timegm(a + (0,) * (6 - len(a)))
    ok(len(ORDER) == 153 == len(set(ORDER)) and ORDER == sorted(ORDER) and (ORDER[0], ORDER[-1]) == (
        e(2026, 4, 15), e(2026, 12, 23)) and len(SET) == 70 and (SET[0], SET[-1]) == (e(2026, 4, 17), e(2026, 12, 23)) and
       all(time.gmtime(d).tm_mday % 2 for d in SET) and not set(SET) & set(REH) and
       not [d for d in SET if e(2026, 11, 11) <= d <= e(2026, 11, 27)] and sum(d >= AUTUMN for d in SET) == 23 and
       (AUTUMN, NOVEMBER) == (e(2026, 10, 1), e(2026, 11, 1)) and g.DAYS == SET and
       [d for d in ORDER if time.gmtime(d).tm_mday % 2 and d not in SET] == [
           e(2026, 4, 15)] + [e(2026, 11, x) for x in (11, 13, 17, 19, 23, 25, 27)] and
       (EVENTS[SET[0]], EVENTS[SET[-1]]) == ("KXTRUEV-26APR17", "KXTRUEV-26DEC23") and
       sum(time.gmtime(d).tm_wday > 4 for d in ORDER) == 2 and REH == (e(2026, 9, 16), e(2026, 12, 22)),
       "153 dates in order, seventy odd ones of them the set, none read before, 23 of them since October")
    ok((before(e(2026, 11, 9)), before(ORDER[1]), before(ORDER[0]), read_at(e(2026, 10, 30)), read_at(e(2026, 11, 2))) == (
        [e(2026, 11, 6), e(2026, 11, 5), e(2026, 11, 4)], [ORDER[0]], [], e(2026, 10, 30, 21), e(2026, 11, 2, 22)),
       "the three events before a date, the latest first; 17:00 in New York, in summer and in winter")
    # the chance, the prices
    ok(abs(student5(0) - 0.5) < 1e-15 and all(abs(1 - student5(x) - g.t_tail(x, 5)) < 1e-12 and abs(
        student5(-x) + student5(x) - 1) < 1e-15 for x in (1.6, 2.0, 2.5706, 3.3649, 4.0321, 6.0, 20.0)) and
       abs(student5(0.7266868) - 0.75) < 1e-7, "Student's t with five degrees of freedom, against its tail by another way and its quartile")
    d = e(2026, 9, 1)
    day = closes_of(_zip(d, lambda i: "%.4f" % (5 + i / 1000), holes=(0, 1, 700, 701)), d)
    m = Metals()
    m.closes["COPPERUSDT", d] = day
    ok(m.price("COPPERUSDT", d + 180) == 5.002 and m.price("COPPERUSDT", d + 700 * 60) == 5.699 and
       m.price("COPPERUSDT", d + 701 * 60) == 5.699 and m.price("COPPERUSDT", d + 702 * 60) == 5.699 and
       m.price("COPPERUSDT", d + 703 * 60) == 5.702 and m.price("COPPERUSDT", d + DAY) == 6.439 and
       "no price of COPPERUSDT" in says(m.price, "COPPERUSDT", d + 120) and says(m.price, "COPPERUSDT", d + DAY + 60) and
       closes_of(_zip(d, lambda i: "7", head=False), d)[1439] == 7.0,
       "a price is the close of the minute that ended by then, or of the last that day before it")
    ok(all("another day" in says(closes_of, _zip(x, lambda i, p=p: p), d) for x, p in ((d + DAY, "7"), (d - DAY, "7"), (d, "0"))) and says(closes_of, b"PK", d) and metal_url("XPTUSDT", d) ==
       "https://data.binance.vision/data/futures/um/daily/klines/XPTUSDT/1m/XPTUSDT-1m-2026-09-01.zip",
       "a file of another day, one without a price and one cut short are refused")
    # the forecast: the base before and after the day before's value is out, the reading, the deviation
    d, b1, b2, b3 = e(2026, 9, 1), e(2026, 8, 31), e(2026, 8, 28), e(2026, 8, 27)
    m = Metals()
    steps = {b1: "4.8", b2: "5.0", b3: "9.9"}
    for x in (d, b1, b2, b3):
        for s in SYMBOLS:
            m.closes[s, x] = closes_of(_zip(x, lambda i, s=s, x=x: (steps.get(x) or ("5.1" if i < 1300 else "6.0")) if
                                            s == "COPPERUSDT" else "10" if x == d else "8"), x)
    out_at = (d + 51600) * US + 1
    values = {b1: (1010.0, out_at), b2: (1000.0, (b1 + 51600) * US), b3: (5.0, b2 * US)}
    mins = [d + 660, d + 51660, d + 51720, d + 75600, d + 75660, d + 90000]
    f = forecast(d, mins, values, m, WEIGHTS)
    near = lambda a, b: abs(a - b) < 1e-12
    want = [(math.log(1000 * (5.1 / 5) ** .65 * 1.25 ** .1), (2 * .0033 ** 2 + .0115 ** 2 * (75600 - 660) / 82800) ** .5),
            (math.log(1000 * (5.1 / 5) ** .65 * 1.25 ** .1), (2 * .0033 ** 2 + .0115 ** 2 * (75600 - 51660) / 82800) ** .5),
            (math.log(1010 * (5.1 / 4.8) ** .65 * 1.25 ** .1), (.0033 ** 2 + .0115 ** 2 * (75600 - 51720) / 82800) ** .5)] + [
        (math.log(1010 * (5.1 / 4.8) ** .65 * 1.25 ** .1), .0033)] * 3
    ok(all(near(a[0], b[0]) and near(a[1], b[1]) for a, b in zip(f, want)) and len(f) == 6 and
       forecast(d, mins[:1], {b1: values[b1]}, m, WEIGHTS) == [None] and near(
           forecast(d, mins[:1], values, m, (0.7, 0.0, 0.0))[0][0], math.log(1000 * (5.1 / 5) ** .7)),
       "the forecast by hand: from the value two events back until a minute after the day before's is out, by the price of the "
       "reading once it has come, its deviation by the events between and the hours left")
    ok([list(minutes_of({"open_us": (d + a) * US + b, "close_us": (d + 900) * US + b})) for a, b in ((600, 0), (605, 9), (659, 0))] ==
       [[d + 660, d + 720, d + 780, d + 840], [d + 660, d + 720, d + 780, d + 840, d + 900], [d + 660, d + 720, d + 780, d + 840]],
       "the whole minutes after an opening and before a close")
    # the edge and the purchase, by hand
    qs = [(d + 660, Fr(20, 100), Fr(30, 100)), (d + 780, Fr(20, 100), Fr(41, 100)), (d + 840, Fr(66, 100), Fr(70, 100))]
    mins = range(d + 600, d + 960, 60)
    look = edges(mins, qs, [None] + [(math.log(1000.0), 0.01)] * 5, 1000.0)
    ok([None if x is None else (x[0], round(x[1], 6), round(x[2], 6)) for x in look["yes"]] == [
        None, (Fr(3, 10), .5, round(.2 - .07 * .21, 6)), (Fr(3, 10), .5, round(.2 - .07 * .21, 6)),
        (Fr(41, 100), .5, round(.09 - .07 * .41 * .59, 6)), (Fr(7, 10), .5, round(-.2 - .07 * .21, 6)),
        (Fr(7, 10), .5, round(-.2 - .07 * .21, 6))] and [x and x[0] for x in look["no"]] == [
        None, Fr(4, 5), Fr(4, 5), Fr(4, 5), Fr(34, 100), Fr(34, 100)] and
       purchase(look["yes"]) == (2, Fr(3, 10), .5) and purchase(look["no"]) == (5, Fr(34, 100), .5) and
       purchase(look["yes"], edge=.19) is None and purchase(look["yes"], high=.29) is None and
       purchase(look["yes"], late=1) is None and purchase(look["no"], late=1) is None and
       purchase([look["yes"][1], None, look["yes"][1], look["yes"][1], look["yes"][1]]) == (3, Fr(3, 10), .5) and
       purchase([look["yes"][1]] * 4, late=2) == (3, Fr(3, 10), .5) and purchase([]) is None,
       "the two sides' asks, their chances and what is left after the fee; two looks running, and no purchase on one")
    ok([edges([d], [(d, Fr(b, 100), Fr(a, 100))], [(9.0, .01)], 1000.0)[s][0] is None for b, a, s in (
        (5, 96, "yes"), (5, 95, "yes"), (5, 95, "no"), (4, 95, "no"), (1, 4, "yes"), (1, 5, "yes"))] == [
        True, False, False, True, True, False], "asks from five cents to ninety-five, on either side")
    # the rule as its words have it, on drawn markets; and nothing later than a purchase's minute in it
    same = met = stands = moves = 0
    for seed in range(160):
        row, quotes, values, metals = drawn(seed)
        mins = minutes_of(row)
        for name, terms in VARIANTS[seed % 6:seed % 6 + 1]:
            t = {k: v for k, v in terms.items() if k != "weights"}
            path = forecast(row["day"], mins, values, metals, terms.get("weights", WEIGHTS))
            look = edges(mins, quotes, path, row["strike"])
            got = {s: purchase(look[s], **t) for s in ("yes", "no")}
            got = {s: (mins[v[0]], v[1]) for s, v in got.items() if v}
            same += got == by_words(row, quotes, values, metals.price, terms)
            met += bool(got)
            for s, (u, _ask) in got.items():
                if t.get("late"):
                    continue
                late = Metals()
                late.closes = {k: array.array("d", [x if k[1] + 60 * (i + 1) <= u else x * 1.07 for i, x in enumerate(v)])
                               for k, v in metals.closes.items()}
                q2 = [q if q[0] <= u else (q[0], Fr(1, 100), Fr(2, 100)) for q in quotes]
                v2 = {k: v if v[1] + 60 * US <= u * US else (v[0] * 2, v[1]) for k, v in values.items()}
                p2 = forecast(row["day"], mins, v2, late, terms.get("weights", WEIGHTS))
                again = purchase(edges(mins, q2, p2, row["strike"])[s], **t)
                stands += (mins[again[0]], again[1]) == (u, _ask)
                q3 = [q for q in quotes if q[0] <= u]
                q3 = quotes[:len(q3) - 1] + [(q3[-1][0], Fr(0), Fr(1))] + quotes[len(q3):]
                again = purchase(edges(mins, q3, path, row["strike"])[s], **t)
                moves += again is None or (mins[again[0]], again[1]) != (u, _ask)
    ok(same == 160 and met > 90 and stands == moves > 80, "160 drawn markets: the census's purchases are the rule's by its "
       "words in %d, %d with a purchase; every later quote, price and value changed, %d purchases stand; their own quote "
       "changed, %d go" % (same, met, stands, moves))
    # the frame: two halves of the venue, every reason, the values; the census over it
    k0.MODE[0] = "selftest"
    d1, d2 = e(2026, 9, 1), e(2026, 11, 9)
    m1 = [_m(d1, 1000), _m(d1, 1010, "no"), _m(d1, 1020, mtype="scalar"), _m(d1, 1030, ""), _m(d1, 1040, status="determined"),
          _m(d1, 1050, whose=EVENTS[d2]), _m(d1, 1060, stype="less")]
    m2 = [_m(d2, 1000, "no", opened=4200, closed=104340), _m(d2, 990, "no", opened=4200, closed=104340)]
    markets = {(True, EVENTS[d1]): m1, (False, EVENTS[d2]): m2}
    for d in (d1, d2):
        for i, b in enumerate(before(d)):
            markets[True, EVENTS[b]] = [_m(b, 1, value="1,0%d0.00" % i, settled=g.iso(b + DAY + 51600)), _m(
                b, 2, value="1,0%d0.00" % i, settled=g.iso(b + DAY + 51600))]
    markets[True, EVENTS[before(d2)[1]]][1]["expiration_value"] = "7"      # two values in one event: none
    markets[True, EVENTS[before(d2)[2]]] = []
    a1, b1, a2, b2 = (x["ticker"] for x in (m1[0], m1[1], m2[0], m2[1]))
    candles = {(True, a1): [_c(d1 + 660, "0.40", "0.50", True), _c(d1 + 720, "0.40", "0.45", True), _c(d1 + 1200, "0.40", "0.99", True)],
               (True, b1): [_c(d1 + 660, "0.97", "0.99", True)],
               (False, a2): [_c(d2 + 4260, None, "0.55", False), _c(d2 + 4320, "0.60", "0.70", False)],
               (False, b2): [_c(d2 + 4260, "0.10", "0.20", False)]}
    world = World(e(2026, 11, 8), markets, candles, _flat)
    root = os.path.join(g.ST_ROOT, "world")
    os.makedirs(g.ST_ROOT)
    days = (d1, d2)
    got = build_frame(days, 0, 0, k0.Source(k0.Sink(root + "-rf.gz"), world), root + "-frame.jsonl")
    rows, values = split(root + "-frame.jsonl")
    ok(got == (4, {"no value": 2, "result": 1, "shape": 1, "status": 1, "type": 2}, 10, {g.iso(d1): 7, g.iso(d2): 2}) and
       [(r["ticker"], r["old"], r["label"], r["strike"]) for r in rows] == [
           (a1, True, "yes", 1000.0), (b1, True, "no", 1010.0), (a2, False, "no", 1000.0), (b2, False, "no", 990.0)] and
       values == {before(d1)[0]: (1000.0, (d1 + 51600) * US), before(d1)[1]: (1010.0, (before(d1)[1] + DAY + 51600) * US),
                  before(d1)[2]: (1020.0, (before(d1)[2] + DAY + 51600) * US), before(d2)[0]: (1000.0, (
                      before(d2)[0] + DAY + 51600) * US)} | {d: (1000.0, (d + DAY + 51600) * US) for d in days} and
       sum("/historical/markets?" in u for u in world.asked) == 7 and sum("v2/markets?" in u for u in world.asked) == 2,
       "the frame: the archive asked for a date before its cutoff; every reason met; a value only where an event's markets agree on one")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), world), root + "-census.jsonl")
    recs = {r["ticker"]: r["buys"] for r in g.read_rows(root + "-census.jsonl")}
    ok(recs[a1]["the rule"] == {"yes": [d1 + 720, "9/20", round(student5(math.log(1010 / 1000) / math.sqrt(
        2 * .0033 ** 2 + .0115 ** 2 * (75600 - 720) / 82800)), 6)]} and recs[b1]["the rule"] == {} and
       recs[a2]["the rule"] == {"no": [d2 + 4380, "2/5", .5]} and
       recs[b2]["the rule"] == {"yes": [d2 + 4320, "1/5", round(student5(math.log(1000 / 990) / math.sqrt(
           .0033 ** 2 + .0115 ** 2 * (79200 - 4320) / 82800)), 6)]},
       "the purchases by hand, each at the second look: one from the value two events back, two from the day before's; and a "
       "market whose asks are out of the band")
    ok((sm["rows"], sm["fills"], sm["files"], sm["requests"], sm["days"], sm["blind"]) == (4, 3, 18, 4, 2, 0) and
       sm["per_day"] == {g.iso(d1): 1, g.iso(d2): 2} and
       sorted({u.rsplit("1m-", 1)[1][:10] for u in world.asked if METALS in u}) == [
           "2026-08-27", "2026-08-28", "2026-08-31", "2026-09-01", "2026-11-06", "2026-11-09"],
       "the census's sums, and the metals' days it asked for")
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl")
    ok(again["sha256"] == sm["sha256"], "a second census writes the same bytes")
    rich = World(world.cut, markets, candles, lambda s, d: _flat(s, d) if d != d2 or s == SYMBOLS[0] else _zip(
        d, lambda i: {"XPTUSDT": "1680.0", "XPDUSDT": "1080.0"}[s]))
    census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rr.gz"), rich), root + "-rich.jsonl")
    two = {r["ticker"]: r["buys"] for r in g.read_rows(root + "-rich.jsonl")}[a2]
    ok({k: {s: v[:2] for s, v in two[k].items()} for k in ("the rule", "copper alone")} == {
        "the rule": {"yes": [d2 + 4380, "7/10"]}, "copper alone": {"no": [d2 + 4380, "2/5"]}},
       "each variant by its own weights: platinum and palladium a fifth up are a purchase of yes, copper alone one of no")
    tick, old_days = iter(range(0, 10 ** 9, 200)), PROJECT_DAYS
    try:
        globals()["PROJECT_DAYS"] = 1
        slow = says(census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-slow.jsonl",
                    clock=lambda: next(tick) * 19)
        fine = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                      clock=lambda: next(tick) * 18)
    finally:
        globals()["PROJECT_DAYS"] = old_days
    ok("projected above 7200" in slow and fine["sha256"] == sm["sha256"] and PROJECT_DAYS == 10,
       "the fail-fast: 3,800 s a date for two dates refused, 3,600 let through")
    # the reading: its critical t's, and its answers on drawn units
    ds = list(SET)
    ok(sorted(T_CRIT) == list(range(30, 71)) and all(
        -1e-10 < 1 - g.t_tail(float(c), u - 1) * 400 < 1e-7 for u, c in T_CRIT.items()) and MIN_UNITS == 30 and
       g.ALPHA == Fr(1, 400), "a critical t for every number of units from 30 to 70, its tail 1/400 and never above")
    cents = lambda days, f, k=3: {d: [("t", "yes", read_at(d) - 7200, Fr(1, 2), Fr(f(i), 100), .6)] * (k if d in days else 0)
                                  for i, d in enumerate(ds)}
    wave = lambda m: lambda i: m + (3 if i % 2 else -3)
    said = lambda by: (lambda r: (r["reading"], r["decision"], len(r["units"]), r["late_n"]))(reading_of(by, ds))
    ok(said(cents(ds, wave(4))) == ("EARN", "THE LIVE UNIT'S TZ COMES NEXT", 70, 23) and
       said(cents(ds, wave(-1))) == ("NO EARN", "THE ROUTE CLOSES", 70, 23) and
       said(cents(ds, lambda i: 1 + (40 if i % 2 else -40))) == ("UNDECIDABLE", "NO UNIT ON THIS READING", 70, 23),
       "four cents a contract by days earn; a loss closes the route; a cent under a deviation of forty decides nothing")
    ok(said(cents(ds, lambda i: wave(6 if ds[i] < AUTUMN else 0)(i)))[:2] == ("EARN", DECISIONS["LATE"]) and
       said(cents([d for d in ds if d < AUTUMN], wave(6)))[1:] == (DECISIONS["LATE"], 47, 0) and
       said(cents([d for d in ds if d < AUTUMN], wave(6), 2)) == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 0, 0) and
       said(cents(ds[:29], wave(9)))[:3] == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 29) and
       said(cents(ds[:30], wave(9)))[0] == "EARN" and [reading_of(cents(ds[:u], wave(9)), ds)["crit"] for u in (30, 58, 70)]
       == ["3.038046745", "2.920420192", "2.900103111"], "an EARN whose units since October mean a cent or less, or are none, "
       "opens no unit; two purchases are no unit; twenty-nine units are not read")
    # the books and the document
    made = books(root + "-frame.jsonl", root + "-census.jsonl", days)
    mine = made["the rule"]
    ok(sorted(f[:5] for f in mine[d2]) == [(a2, "no", d2 + 4380, Fr(2, 5), 1 - Fr(2, 5) - Fr(7, 100) * Fr(2, 5) * Fr(3, 5)), (
        b2, "yes", d2 + 4320, Fr(1, 5), -Fr(1, 5) - Fr(7, 100) * Fr(1, 5) * Fr(4, 5))] and [
        f[:2] + f[3:4] for f in mine[d1]] == [(a1, "yes", Fr(9, 20))] and mine[d1][0][4] == g.money("yes", "yes", Fr(9, 20)),
       "each purchase joined to its result")
    doc = score_doc(root + "-frame.jsonl", root + "-census.jsonl", days)
    p = doc["parts"]
    ok(doc["reading"] == "UNDECIDABLE" and doc["look"] is None and doc["units"] == [] and list(doc["variants"]) == [
        v[0] for v in VARIANTS] and doc["variants"]["the rule"]["purchases"] == 3 and sum(
            x["purchases"] for k, x in p.items() if k.startswith("2026-")) == 3 and
       [p[k]["purchases"] for k in ("twelve hours or more before the reading", "the twelve hours before it", "after it")] ==
       [3, 0, 0] and (p["from 2026-10-01"]["dates"], p["from 2026-11-01"]["won"]) == (1, 1), "the document of two dates; its parts add up")
    three = {d: [("t", "yes", read_at(d) + x, Fr(1, 2), Fr(1, 9), .5) for x in (-43200, -43199, 0, 1, 9999)] for d in ds}
    p = parts_of(three, ds)
    ok([p[k]["purchases"] for k in ("twelve hours or more before the reading", "the twelve hours before it", "after it")] ==
       [70, 140, 140] and len(p) == 14 and sum(p["2026-%02d" % x]["dates"] for x in range(4, 13) if "2026-%02d" % x in p) == 70 and
       line_of(cents(ds, wave(4)), ds)["worst"] == "0.03" and [dict(v[1]) for v in VARIANTS] == [
           {}, {"edge": .05}, {"edge": .12}, {"high": .799}, {"late": 10}, {"weights": (.7, 0., 0.)}], "the parts of the set; the variants' terms")
    # the map in force
    row = "| `a.py` | 1 | 2 | %s | `" + "0" * 64 + "` |"
    text = "**Revision string:** `%s`\n" + "\n".join("| `%s` — x | `%s` |" % kv for kv in k0.ANCHORS.items()) + "\n" + \
        "\n".join(row % s for s in ("frozen", "frozen", "tracked", "reported")) + \
        "\n**This revision's table holds %d rows — 2 `frozen`, 1 `tracked`, 1 `reported`.**\n" + ANCHOR
    least = OURS["MAP_REVISION"]
    ok([len(k0.ROW.findall(text)), len(k0.ANCHOR_ROW.findall(text % (least, 4)))] == [4, 6] and
       [map_reading(text % x)[1] for x in ((least, 4), ("2026-12-28-b", 4), ("2027-01-01-a", 4), ("2026-12-24-d", 4),
                                          ("2026-12-28-b", 5))] == [True, True, True, False, False] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(ANCHOR, ""))[1] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(k0.ANCHORS["A1"], "0" * 12))[1],
       "a later map serves where it says this TZ waits, holds the anchors and counts its rows")
    # the requests, their pace, the opens, the order of the passes
    asks = [(g.KALSHI + "/markets?event_ticker=x",), (metal_url("XPDUSDT", d1),)]
    ok(all(g.policy(m, "urllib.Request", a) is None and k0.policy(g.K0_MODE[m], "urllib.Request", a, WORK) is None
           for m in ("rehearse", "frame", "census") for a in asks) and
       all(g.policy(m, "urllib.Request", a) for m in ("score", "pack", "recensus", "fingerprint", "selftest") for a in asks) and
       g.policy("census", "urllib.Request", ("https://fapi.binance.com/fapi/v1/klines",)) and
       g.policy("frame", "open", ("/var/lib/live-records/ledger.jsonl", "w", 0)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None,
       "the two sources asked by three modes; this TZ's tree written and no other")
    waits, clock, real = [], [0.0], k0.time.monotonic

    class Answer:
        status, headers = 200, {}
        __enter__ = lambda self: self
        __exit__ = lambda self, *a: None
        read = lambda self: b"\xff\x00"
    try:
        k0.time.monotonic = lambda: clock[0]
        net = k0.Net(sleep=lambda s: (waits.append(round(s, 2)), clock.__setitem__(0, clock[0] + s)), opener=lambda *a, **k: Answer())
        bodies = [net.get(u) for u in (asks[0][0], asks[0][0], asks[1][0], asks[1][0])]
    finally:
        k0.time.monotonic = real
    ok(waits == [0.27, 0.1] and bodies == [b"\xff\x00"] * 2 + [b"/wA="] * 2,
       "under four pages of the venue a second, ten of the metals' files, each kept as its base64: %r" % waits)
    was_state, was_floor = g.load_state, g.floor_check
    try:
        g.load_state, g.floor_check = lambda: {}, lambda: None
        gate = [says(mode_score), says(mode_pack), says(mode_frame)]
    finally:
        g.load_state, g.floor_check = was_state, was_floor
    ok(["no G-REHEARSAL or DETERMINISM PASS" in x for x in gate[:2]] == [True, True] and "no pass of rehearse" in gate[2] and
       g.NOT_BEFORE == e(2026, 12, 24, 15), "no result is read before the passes, no market of the set before the rehearsal")
    ok([len(v) for v in EXPECTED.values()] == [len(FIGURES)] * 2 and list(EXPECTED) == [EVENTS[d] for d in REH] and
       all(Fr(v[-1]) and v[0] == 15 for v in EXPECTED.values()), "two dates, five figures each")
    # the modes themselves, each under its own hooks' policy, over the same world: a rehearsal of its two events against
    # figures made by hand, the passes in their order, each writing the same bytes twice, and the pack that verify reads
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate",
             "git", "floor_check", "clock_gate", "DAYS")
    held, st, ours = {name: getattr(g, name) for name in names}, {}, (REH, EXPECTED, EMPTY_MAX)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40,
            "floor_check": lambda: None, "clock_gate": lambda: None, "DAYS": days}
    by_hand = {EVENTS[d1]: (2, 4, 1, 1, k0.fr_text(mine[d1][0][4])), EVENTS[d2]: (2, 2, 2, 1, k0.fr_text(sum(f[4] for f in mine[d2])))}
    done = []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = lambda: world
        globals().update(REH=days, EXPECTED=by_hand, EMPTY_MAX=0)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", mode_census), ("recensus", g.mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            doc = json.load(fh)
        ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET) and doc["assets_n"] == len(doc["assets"]) == 7 and
           all(g.sha256_file(os.path.join(g.RELEASE_DIR, a["asset"])) == a["sha256"] for a in doc["assets"]) and
           st["census"]["fills"] == 3 and st["rehearse"]["equal"] == 10, "every pass under its own policy, the pack as verify reads it")
        globals().update(EXPECTED=dict(by_hand, **{EVENTS[d2]: (2, 2, 2, 2) + by_hand[EVENTS[d2]][-1:]}))
        world.markets[True, EVENTS[e(2026, 9, 3)]] = []
        g.REH, g.RUN, g.DAYS = root + "-reh2", root + "-run2", (d1, e(2026, 9, 3))
        wrong = says(mode_rehearse), says(mode_frame)
        globals().update(REH=days[::-1], EXPECTED=by_hand)
        g.REH = root + "-reh3"
        ok("9 of 10" in wrong[0] and "no market listed for ['2026-09-03" in wrong[1] and "10 of 10, {" in says(mode_rehearse),
           "one figure off, the two dates of the wrong halves, or one date more without a market than the run allows, is BLOCKED")
    finally:
        k0.Net = Paced
        globals().update(REH=ours[0], EXPECTED=ours[1], EMPTY_MAX=ours[2])
        for name, value in held.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(len(release_plan()) == 7 and all(x[0].startswith("tz88-") and k0._under(x[1], WORK) for x in release_plan()),
       "the Release's seven assets, each of this TZ's tree")
    shutil.rmtree(g.ST_ROOT)
    out("SELFTEST PASS: %d checks of TZ-88's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "selftest": mode_selftest,
             "rehearse": mode_rehearse, "frame": mode_frame, "census": mode_census, "recensus": g.mode_recensus,
             "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify, "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    g.MODE[0], k0.MODE[0], rc = mode, g.K0_MODE[mode], 1
    try:
        if mode in ("rehearse", "frame", "census", "recensus", "score", "pack"):
            g.read_ledger(mode)
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hooks %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(g.REFUSED) + len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
