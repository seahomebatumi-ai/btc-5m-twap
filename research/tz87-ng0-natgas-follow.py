#!/usr/bin/env python3
"""TZ-87 - NG0's gate: in Kalshi's daily natural gas market, KXNATGASD, does buying the side an informed order bought - here
a taker's order of fifty contracts or more - at a displayed ask no higher than the price that order paid, held to
settlement, earn after the taker's fee, by days? One look over 132 events of 2026-03-29 to 2026-12-22 whose trades, quotes
and results no one had read when this file was committed. The orders, the signals, the window, the band, the fee and the
reading are GF0's, whose committed instrument, research/tz78-gf0-gas-follow.py, is loaded by its SHA-256 and executed as it
stands; this file adds the market and its dates, the venue's archive, the terms of the reading and its decisions.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-87
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-78's, then this file's own; no request
    rehearse        two events read already, one of the archive and one of the live pages, against the figures of the
                    Architect's own program (G-REHEARSAL)
    frame census    the set's markets, then each one's trades, quotes and purchases, every reply kept (G-FRAME, G-CENSUS)
    recensus        both again from the kept replies alone, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com, anonymously, in rehearse, frame and census; GitHub's in verify; git against origin. It
writes under /root/tz87-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held.
Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-87-ng0-natgas-follow.md; the TZ is the specification.
"""

import calendar
import collections
import contextlib
import hashlib
import json
import os
import re
import resource
import shutil
import sys
import time
import types
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz87: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz87-ng0-natgas-follow.py"
GF0 = ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c")
WORK = "/root/tz87-work"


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

ANCHOR = "NG0's gate waits for TZ-87"      # the words of the map in force that say this TZ has not run
SERIES = "KXNATGASD"
# the 132 dates, every event the venue lists from the series' first to 2026-12-22 but those read before this file was
# written; an event's prices close at 17:00 in New York, and at 18:00 on the two dates marked +
DATES = ("MAR 29+ 30 31 APR 1 2 5+ 6 7 8 15 16 20 21 22 23 27 29 30 MAY 4 5 6 7 11 12 13 14 18 19 20 21 26 27 28 "
         "JUN 1 2 3 4 8 9 10 11 15 16 17 18 22 23 24 25 29 30 JUL 1 2 6 7 8 9 13 14 15 16 20 21 22 23 27 28 29 30 "
         "AUG 3 4 5 6 10 11 12 13 17 18 19 20 24 25 26 27 31 SEP 1 2 3 8 9 10 14 15 16 17 21 22 23 24 28 29 30 "
         "OCT 1 5 6 7 8 13 14 15 19 20 21 22 26 27 28 29 NOV 2 3 4 5 9 10 30 DEC 2 8 10 14 16 22")
AUTUMN = 1790812800          # 2026-10-01 00:00:00 UTC: the units a live unit's opening hangs on begin here
PYTH = 1788134400            # 2026-08-31 00:00:00 UTC: from it the market settles on Pyth's index, before it on the future
MIN_ORDER, LEAST = 50, 10    # contracts a signal holds at least: the rule's, and the smallest variant's
LONGEST = 3600               # seconds a variant waits after a signal at most
VARIANTS = (("the rule", {"min_order": 50}),             # over the same dates; the others decide nothing
            ("from 10 contracts, GF0's rule", {"min_order": 10}),
            ("from 25 contracts", {"min_order": 25}),
            ("from 100 contracts", {"min_order": 100}),
            ("ten minutes", {"min_order": 50, "wait_s": 600}),
            ("an hour", {"min_order": 50, "wait_s": 3600}),
            ("asks under 0.80", {"min_order": 50, "a_hi": Fr(799, 1000)}))
MIN_UNITS = 30               # units: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/400 for 30 to 132 units, their degrees of freedom one less: mpmath at 40 digits, rounded up
# at the ninth decimal, so that each tail is at most 1/400
T_CRIT = dict(enumerate((
    "3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573 2.985244060 "
    "2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128 2.948781311 "
    "2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965 2.924701037 "
    "2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217 2.907612561 "
    "2.906015287 2.904467941 2.902968218 2.901513953 2.900103111 2.898733775 2.897404142 2.896112508 2.894857270 "
    "2.893636909 2.892449993 2.891295165 2.890171142 2.889076707 2.888010708 2.886972051 2.885959697 2.884972661 "
    "2.884010003 2.883070831 2.882154298 2.881259594 2.880385949 2.879532627 2.878698929 2.877884184 2.877087754 "
    "2.876309028 2.875547423 2.874802380 2.874073364 2.873359864 2.872661391 2.871977473 2.871307662 2.870651524 "
    "2.870008647 2.869378631 2.868761094 2.868155670 2.867562006 2.866979762 2.866408612 2.865848242 2.865298349 "
    "2.864758643 2.864228843 2.863708678 2.863197890 2.862696225 2.862203442 2.861719307 2.861243594 2.860776086 "
    "2.860316572 2.859864849 2.859420721 2.858983996 2.858554493 2.858132033 2.857716444 2.857307560 2.856905220 "
    "2.856509269 2.856119555 2.855735932 2.855358259"
).split(), 30))
SPAN_S = 279960              # seconds of one-minute candles a request spans at most: 4,666, under the venue's 5,000
PROJECT_DAYS = 10
CENSUS_MAX_S = 14400         # census's fail-fast: its time projected after its first ten dates
EMPTY_MAX = 3                # dates that may list no market
SHORT = Fr(1, 1000)          # of the set's contracts, that its markets' trades may fall short of their volume
# two events read already (map section 5): one of the archive, Texas's peak demand of 2026-10-11, and one of the live pages
REH = {1791763200: "KXTXERCOTPEAKD-26OCT12", 1797984000: "KXNATGASD-26DEC2317"}
# their figures by the Architect's own program, minute by minute, none of this file's functions in it (TZ-87 section 1.5)
FIGURES = ("rows", "trades", "orders", "signals", "purchases", "won", "money")
EXPECTED = {"KXTXERCOTPEAKD-26OCT12": (19, 164, 97, 19, 4, 3, "21581/1000000"),
            "KXNATGASD-26DEC2317": (58, 1392, 1138, 285, 38, 30, "4249139/1000000")}
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "LATE": "NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS",
             "NO EARN": "THE ROUTE CLOSES", "UNDECIDABLE": "NO UNIT ON THIS READING"}


def events_of(text):
    """{a date's midnight, UTC: its event's ticker}, in order, from DATES' text. Pure."""
    got, month = {}, None
    for w in text.split():
        if w in g.MONTHS:
            month = g.MONTHS.index(w) + 1
            continue
        d = calendar.timegm((2026, month, int(w.rstrip("+")), 0, 0, 0))
        got[d] = "%s-%s%s" % (SERIES, g.day_tag(d), "18" if w.endswith("+") else "17")
    return got


SET = events_of(DATES)
EVENTS = {**SET, **REH}


# ---- the venue: its live pages, its archive, and the pace of the requests (TZ-87 section 1.3) -------------------------


class Paced(k0.Net):
    """TZ-56a's requests at the pace their cost allows: the venue refills an address by 200 tokens a second; a page of the
    archive's trades costs 10, one of the live trades or of candles 50."""

    def get(self, url):
        k0.GAP_S["api.elections.kalshi.com"] = 0.06 if "/historical/trades?" in url else 0.27
        return super().get(url)


def page_url(path, **q):
    return g.KALSHI + path + "?" + urllib.parse.urlencode([(k, v) for k, v in q.items() if v is not None])


def pages(src, path, key, **q):
    """A listing's items, page by page on the cursor until it ends: ([item], pages)."""
    got, cursor, n = [], None, 0
    while True:
        doc = src.json(page_url(path, cursor=cursor, **q))
        n += 1
        items = doc.get(key)
        assert isinstance(items, list), "a reply of %s without its %s" % (path, key)
        got += items
        cursor = doc.get("cursor") or None
        if not cursor or not items:
            return got, n


def listed(event, old, src):
    """An event's markets: from the archive where `old`, from the live pages where not, and where the one asked first
    lists none, from the other. Returns ([market], whether the archive holds them, pages)."""
    asked = 0
    for half in (old, not old):
        ms, n = pages(src, "/historical/markets" if half else "/markets", "markets", event_ticker=event, limit=1000)
        asked += n
        if ms:
            return ms, half, asked
    return [], old, asked


def contracts(trades):
    """The contracts of some trades, exact. Pure."""
    return sum((g.dec_text(x["count_fp"]) for x in trades), Fr(0))


def trades_of(row, src):
    """Every trade of a market, once by its id: from the half of the venue that lists the market, and where what was read
    does not add up to the volume the venue states, its block trades counted or not - trades on either side of the archive's
    cutoff, about which both halves hold some - from the other too. Returns (trades, contracts short, pages)."""
    got, asked, volume = {}, 0, g.dec_text(row["volume"])
    for half in (row["old"], not row["old"]):
        ts, n = pages(src, "/historical/trades" if half else "/markets/trades", "trades", ticker=row["ticker"], limit=1000)
        asked += n
        for x in ts:
            side = x.get("taker_outcome_side") or x.get("taker_side")
            assert x.get("taker_side") in (None, "", side), "a trade's two sides differ: %s" % x["trade_id"]
            got.setdefault(x["trade_id"], dict(x, taker_side=side))
        every, blocks = contracts(got.values()), contracts(x for x in got.values() if x.get("is_block_trade"))
        short = min(abs(volume - every), abs(volume - every + blocks))
        if not short:
            break
    return list(got.values()), short, asked


def close_text(side):
    """A minute's closing quote as the venue writes it: `close_dollars` on the live pages, `close` in the archive. Pure."""
    v = (side or {}).get("close_dollars", (side or {}).get("close"))
    return None if v is None else g.dec_text(v)


def quotes_of(row, until, src):
    """A market's quotes from its opening to second `until`: ([(the minute's end, yes bid, yes ask)], requests). A candle
    two spans share must agree."""
    path = ("/historical/markets/%s/candlesticks" % row["ticker"] if row["old"] else
            "/series/%s/markets/%s/candlesticks" % (row["ticker"].split("-")[0], row["ticker"]))
    got, a, asked = {}, row["open_us"] // US, 0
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
    return [(e, v[0], v[1]) for e, v in sorted(got.items())], asked


# ---- the frame and the census, in the places of TZ-78's (TZ-87 section 1.3) --------------------------------------------


def class_of(m, event, day, old):
    """A listed market of `event`: (row, None), or (None, the first reason it is no row). Pure."""
    t = m.get("ticker")
    if not isinstance(t, str) or not t.startswith(event + "-") or m.get("event_ticker") != event:
        return None, "shape"
    if m.get("market_type") != "binary":
        return None, "type"
    if m.get("status") != "finalized":
        return None, "status"
    if m.get("result") not in ("yes", "no"):
        return None, "result"
    if not g.dec_text(m.get("volume_fp")) > 0:
        return None, "volume"
    return {"day": day, "ticker": t, "event": event, "old": old, "open_us": k0.us_of(m["open_time"]),
            "close_us": k0.us_of(m["close_time"]), "label": m["result"], "volume": m["volume_fp"]}, None


def build_frame(days, _lo, _hi, src, path):
    """Every market of the days' events, resolved yes or no and traded, sorted by day and ticker; the others counted by
    reason. The archive's cutoff, read first, says which half of the venue is asked first. Returns (rows, reasons, pages,
    the markets listed for each day)."""
    cut = k0.us_of(src.json(g.KALSHI + "/historical/cutoff")["market_settled_ts"]) // US
    rows, reasons, asked, per_day = [], collections.Counter(), 1, {}
    for d in days:
        ms, old, n = listed(EVENTS[d], d < cut, src)
        asked += n
        assert len({m.get("ticker") for m in ms}) == len(ms), "BLOCKED: a market of %s listed twice" % EVENTS[d]
        per_day[g.iso(d)] = len(ms)
        for m in ms:
            row, why = class_of(m, EVENTS[d], d, old)
            if row is None:
                reasons[why] += 1
            else:
                rows.append(row)
    rows.sort(key=lambda r: (r["day"], r["ticker"]))
    k0.write_once(path, b"".join(k0.jline(r) for r in rows))
    return len(rows), dict(sorted(reasons.items())), asked, per_day


def measure(row, src):
    """A row's record, free of its result: its trades and taker orders counted, the rule's signals, and each variant's
    purchases by TZ-78's follow. Its quotes are asked for only where a signal of a variant's stands at 0.50 or over - no
    ask of the band is at or under a lower price - and to the end of the last such signal's longest wait."""
    trades, short, asked = trades_of(row, src)
    orders, n, blocks = g.orders_of(trades, row["ticker"])
    could = [o[0] for o in g.signals_of(orders, LEAST) if o[3] >= g.A_LO]
    quotes, more = quotes_of(row, -(-min(row["close_us"], could[-1] + LONGEST * US) // US), src) if could else ([], 0)
    buys = {}
    for name, terms in VARIANTS:
        got = g.follow(orders, quotes, row["close_us"], **terms)
        buys[name] = {s: [v[0], k0.fr_text(v[1]), v[2], k0.fr_text(v[3])] for s, v in got.items() if v is not None}
    return {"day": row["day"], "ticker": row["ticker"], "trades": n, "blocks": blocks, "orders": len(orders),
            "short": k0.fr_text(short), "candles": len(quotes), "asked": asked + more, "buys": buys,
            "signals": [[o[0], o[1], k0.fr_text(o[2]), k0.fr_text(o[3])] for o in g.signals_of(orders, MIN_ORDER)]}


def census(frame_path, src, out_path, clock=time.monotonic):
    """Every row of the frame in its order: its record, one line, written as it is made; a first run writes the file, a
    later one must write the same bytes. After PROJECT_DAYS dates its time for all of them is projected and BLOCKED above
    CENSUS_MAX_S; at its end the contracts its markets' trades fall short of their volume are at most SHORT of it. Returns
    its summary, with the names TZ-78's modes print."""
    rows = g.read_rows(frame_path)
    days_n, per_day, sm, t0 = len({r["day"] for r in rows}), {}, collections.Counter(), clock()
    short = Fr(0)
    with open(out_path + ".tmp", "wb") as fd:
        for r in rows:
            d = g.iso(r["day"])
            if d not in per_day and len(per_day) == PROJECT_DAYS:
                spent = clock() - t0
                out("census: %d dates of %d in %.0f s; %.0f s projected for all" % (
                    PROJECT_DAYS, days_n, spent, spent * days_n / PROJECT_DAYS))
                assert spent * days_n <= CENSUS_MAX_S * PROJECT_DAYS, "BLOCKED: the census projected above %d s" % CENSUS_MAX_S
            rec = measure(r, src)
            fd.write(k0.jline(rec))
            made = len(rec["buys"][VARIANTS[0][0]])
            per_day[d] = per_day.get(d, 0) + made
            sm.update(rows=1, trades=rec["trades"], blocks=rec["blocks"], orders=rec["orders"], signals=len(rec["signals"]),
                      fills=made, requests=rec["asked"], candles=rec["candles"], uneven=rec["short"] != "0/1")
            short += k0.fr_of(rec["short"])
        fd.flush()
        os.fsync(fd.fileno())
    volume = sum((g.dec_text(r["volume"]) for r in rows), Fr(0))
    out("census: %d candles; the trades of %d markets do not add up to their volume, %s contracts of %s" % (
        sm["candles"], sm["uneven"], k0.dec(short, 2), k0.dec(volume, 2)))
    assert short <= SHORT * volume, "BLOCKED: more than %s of the set's contracts are in no trade read" % SHORT
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "trades", "blocks", "orders", "signals", "fills", "requests")} | {
        "digest": sha, "sha256": sha, "per_day": per_day, "days": len(per_day)}


# ---- TZ-78's instrument pointed at this TZ ---------------------------------------------------------------------------


def moved(value):
    """A path of TZ-78's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


NAMES = ("UA", "HEADERS", "NUMBER", "OWN_TZ", "BRANCH", "TAG", "MAP_REVISION", "MAP_ROWS")      # TZ-56a's file's too
OWN = ("PYFILE", "build_frame", "census", "DAYS", "NOT_BEFORE")                                 # TZ-78's file's alone
THEIRS = dict({name: getattr(g, name) for name in NAMES + OWN}, Net=k0.Net)
OURS = {"UA": "btc-5m-twap-tz87", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz87"}), "NUMBER": "TZ-87-",
        "OWN_TZ": "CryptoTZ/TZ-87-ng0-natgas-follow.md", "BRANCH": "tz-87-ng0-natgas-follow", "TAG": "tz-87-ng0-inputs",
        "MAP_REVISION": "2026-12-24-d", "MAP_ROWS": THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "build_frame": build_frame,
        "census": census, "DAYS": tuple(SET), "NOT_BEFORE": max(SET) + DAY, "Net": Paced}


def settle(names):
    """TZ-78's instrument, TZ-56a's under it and TZ-78's own table of TZ-56a's names, at `names`."""
    k0.Net = names["Net"]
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
        k0.GAP_S.update(gaps)


# ---- the units and the reading (TZ-87 section 1.4) -------------------------------------------------------------------


def records(path):
    """A file's records, one at a time."""
    with open(path, "rb") as fh:
        for line in fh:
            yield json.loads(line)


def books(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(ticker, side, minute,
    ask, money)]}}. Exact."""
    labels = {r["ticker"]: r["label"] for r in records(frame_path)}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for r in records(census_path):
        for name, got in r["buys"].items():
            for side, (m, a, _t, _p) in sorted(got.items()):
                ask = k0.fr_of(a)
                made[name][r["day"]].append((r["ticker"], side, m, ask, g.money(side, labels[r["ticker"]], ask)))
    return made


def reading_of(by_day, days):
    """The one look: the units - the dates with MIN_FILLS purchases or more - and TZ-78's look_reading of their means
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
    """The figures of some purchases over some dates. Pure."""
    ud, means = g.unit_means(by_day, days)
    rows = [f for d in days for f in by_day[d]]
    doc = {"dates": len(days), "purchases": len(rows), "won": sum(f[4] > 0 for f in rows), "units": len(ud),
           "money": g.dec(sum((f[4] for f in rows), Fr(0)), 2)}
    if rows:
        doc["a_contract"] = g.dec(sum((f[4] for f in rows), Fr(0)) / len(rows), 4)
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update(mean=g.dec(m, 4), t=g.t_text(m, s2, len(ud), 2), above_0=sum(x > 0 for x in means),
                   worst=g.dec(min(sum((f[4] for f in by_day[d]), Fr(0)) for d in ud), 2))
    return doc


def eras(days):
    """The barred parts of the set: by what the market settles on, and by month. Pure."""
    parts = [("settled on the future, to 2026-08-30", [d for d in days if d < PYTH]),
             ("settled on Pyth's index, from 2026-08-31", [d for d in days if d >= PYTH]),
             ("from 2026-10-01", [d for d in days if d >= AUTUMN])]
    for m in range(3, 13):
        parts.append(("2026-%02d" % m, [d for d in days if time.gmtime(d).tm_mon == m]))
    return [(name, ds) for name, ds in parts if ds]


def score_doc(frame_path, census_path, days):
    """The reading's document: each date's purchases, their money and whether it is a unit; the look and the decision; and,
    deciding nothing, the rule by parts of the set and the variants over all of it."""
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
                                   "list": [[f[0], f[1], f[2], k0.fr_text(f[3]), k0.fr_text(f[4])] for f in mine[d]]}
                        for d in days},
            "parts": {name: line_of(mine, ds) for name, ds in eras(days)},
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


def figures_of(root):
    """The rehearsal's figures by event, in FIGURES' order."""
    fpath, cpath, got = os.path.join(root, g.FRAME), os.path.join(root, g.CENSUS), {}
    made, recs = books(fpath, cpath, tuple(REH))[VARIANTS[0][0]], g.read_rows(cpath)
    for d, event in REH.items():
        mine = [r for r in recs if r["day"] == d]
        got[event] = (len(mine), sum(r["trades"] for r in mine), sum(r["orders"] for r in mine),
                      sum(len(r["signals"]) for r in mine), len(made[d]), sum(f[4] > 0 for f in made[d]),
                      sum((f[4] for f in made[d]), Fr(0)))
    return got


def mode_rehearse():
    """G-REHEARSAL: two events read already, by this file from the venue's pages, against EXPECTED; and that one of them is
    the archive's and the other the live pages'."""
    g.floor_check()
    g.phase(tuple(REH), 0, 0, g.REH, True, "rehearsal")
    halves = {r["event"]: r["old"] for r in g.read_rows(os.path.join(g.REH, g.FRAME))}
    equal = 0
    for event, got in figures_of(g.REH).items():
        for name, a, b in zip(FIGURES, got, EXPECTED[event]):
            same = a == (Fr(b) if name == "money" else b)
            equal += same
            out("G-REHEARSAL %s %-9s %s, the Architect's %s: %s" % (event, name, a, b, "equal" if same else "DIFFERENT"))
    out("G-REHEARSAL the halves of the venue: %s" % json.dumps(halves, sort_keys=True))
    want = len(FIGURES) * len(REH)
    assert equal == want and halves[REH[min(REH)]] is True, "BLOCKED: G-REHEARSAL %d of %d" % (equal, want)
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": equal}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (equal, want))


def mode_frame():
    """G-FRAME: the 132 events' markets, every reply kept; resumes from its kept replies."""
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    os.makedirs(g.RUN, exist_ok=True)
    fpath, net = os.path.join(g.RUN, g.FRAME), k0.Net()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(g.DAYS, 0, 0, src, fpath)
    empty = [d for d, n in per_day.items() if not n]
    old = sum(r["old"] for r in g.read_rows(fpath))
    out("frame: %d rows, %d of them the archive's; others %s; %d requests, %d replayed; retries %s" % (
        rows, old, reasons, asked, src.kept, dict(net.retries)))
    out("frame: markets listed by date %s" % json.dumps({d[5:10]: n for d, n in per_day.items()}))
    assert len(empty) <= EMPTY_MAX, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d rows over %d dates; dates with no market %d" % (rows, len(per_day) - len(empty), len(empty)))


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
    return [("tz87-frame.jsonl.gz", os.path.join(run, g.FRAME), True),
            ("tz87-census.jsonl.gz", os.path.join(run, g.CENSUS), True),
            ("tz87-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz87-raw-census.jsonl.gz", os.path.join(run, g.RAW_CENSUS), False),
            ("tz87-score.json", os.path.join(run, "score.json"), False),
            ("tz87-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), False),
            ("tz87-rehearsal-raw-census.jsonl.gz", os.path.join(reh, g.RAW_CENSUS), False)]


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
        "TZ-87, NG0's gate on Kalshi's daily natural gas market, 132 events of KXNATGASD dated 2026-03-29 to 2026-12-22: the "
        "frame, the census of their orders and of the rule's purchases, every reply of the venue they rest on, the score, "
        "and the rehearsal's replies. Instrument research/%s at %s, over research/%s. Every reply is one gzip member of one "
        "JSON line.\n" % (PYFILE, commit, GF0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (
        len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _j(obj):
    return json.dumps(obj).encode("utf-8")


def _m(event, strike, volume, result="yes", mtype="binary", status="finalized", hours=36, whose=None):
    d = [k for k, v in EVENTS.items() if v == event][0]
    close = d + 22 * 3600
    return {"ticker": "%s-%s" % (event, strike), "event_ticker": whose or event, "market_type": mtype, "status": status,
            "result": result, "volume_fp": volume, "open_time": g.iso(close - hours * 3600), "close_time": g.iso(close)}


def _t(i, ticker, at_us, side, price, count, block=False, old=False):
    """A trade as the venue writes it; the archive's without the side it calls deprecated."""
    no = format(k0.D(1) - k0.D(price), "f")
    x = {"trade_id": "t%d" % i, "ticker": ticker, "taker_outcome_side": side, "count_fp": count, "is_block_trade": block,
         "yes_price_dollars": price if side == "yes" else no, "no_price_dollars": no if side == "yes" else price,
         "created_time": "%s.%06dZ" % (g.iso(at_us // US)[:-1], at_us % US)}
    return x if old else dict(x, taker_side=side)


def _c(end, bid, ask, old):
    k = "close" if old else "close_dollars"
    return {"end_period_ts": end, "yes_bid": {k: bid}, "yes_ask": {k: ask}}


class Pages:
    """A venue of the self-test's: markets by event, trades by ticker and candles by ticker on either half, served as the
    requests ask for them, `size` items a page; a request it does not know is a failed assert."""

    def __init__(self, cut, markets, trades, candles, size=1000):
        self.cut, self.markets, self.trades, self.candles, self.size, self.asked = cut, markets, trades, candles, size, []
        self.retries, self.count = {}, {}

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        path, q = parts.path[len("/trade-api/v2"):], dict(urllib.parse.parse_qsl(parts.query))
        if path == "/historical/cutoff":
            return _j({"market_settled_ts": g.iso(self.cut), "trades_created_ts": g.iso(self.cut)})
        old = path.startswith("/historical/")
        if path.endswith("/candlesticks"):
            t = path.split("/")[-2]
            assert (old, t) in self.candles and q["period_interval"] == "1", "selftest: no candles for %s" % url
            a, b = int(q["start_ts"]), int(q["end_ts"])
            assert 0 < b - a <= 300000, "a span the venue refuses"
            return _j({"ticker": t, "candlesticks": [c for c in self.candles[old, t] if a <= c["end_period_ts"] <= b]})
        key, name, book = ("trades", "ticker", self.trades) if path.endswith("/trades") else (
            "markets", "event_ticker", self.markets)
        assert path in ("/markets", "/historical/markets", "/markets/trades", "/historical/trades") and q["limit"] == "1000"
        got, i = book.get((old, q[name]), []), int(q.get("cursor", 0))
        return _j({key: got[i:i + self.size], "cursor": str(i + self.size) if i + self.size < len(got) else ""})


def drawn(seed):
    """A market drawn from a seed: (row, trades, candles), busy enough that every branch of the rule is met."""
    import random
    r, d = random.Random(seed), min(SET)
    old = r.random() < .5
    m = _m(SET[d], "T%d" % seed, "0", r.choice(("yes", "no")), hours=r.choice((3, 5, 90)))
    a, b = k0.us_of(m["open_time"]) // US, k0.us_of(m["close_time"]) // US
    at = sorted(r.randrange(max(a, b - 5 * 3600) * US, b * US) for _ in range(r.randrange(0, 16)))
    trades = [_t(i, m["ticker"], t, r.choice(("yes", "no")), "0.%02d" % r.randrange(2, 99), str(r.choice(
        (1, 9, 10, 25, 49, 50, 100, 400))), r.random() < .05, old) for i, t in enumerate(at)]
    candles, bid, e = [], r.randrange(5, 90), a + 60
    while e <= b:
        bid = min(94, max(1, bid + r.randrange(-6, 7)))
        candles.append(_c(e, "0.%02d" % bid, "0.%02d" % min(99, bid + r.randrange(1, 9)), old))
        e += 60 * r.choice((1, 1, 2, 7, 30) if b - e < 6 * 3600 else (60, 240, 300))
    m["volume_fp"] = str(sum(int(t["count_fp"]) for t in trades))
    return old, m, trades, candles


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
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-78's nowhere
    left = [(m.__name__, name) for m in (g, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"]) == (
        "TZ-87-", "CryptoTZ/TZ-87-ng0-natgas-follow.md", "tz-87-ng0-inputs", "tz-87-ng0-natgas-follow", "btc-5m-twap-tz87",
        "btc-5m-twap-tz87") and (g.PYFILE, g.TAG, g.BRANCH, g.WORK, k0.WORK, k0.STATE) == (
        PYFILE, "tz-87-ng0-inputs", "tz-87-ng0-natgas-follow", WORK, WORK, WORK + "/state.json") and
       (g.build_frame, g.census, k0.Net) == (build_frame, census, Paced), "a name of TZ-78's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7],
       "a path of the tree moved, and no other")
    # the dates
    e = lambda *a: calendar.timegm(a + (0,) * (6 - len(a)))
    ds = list(SET)
    read = [e(2026, 11, d) for d in range(12, 29)] + [e(2026, 12, d) for d in (1, 3, 7, 9, 15, 17, 21, 23, 24)]
    ok(len(SET) == 132 == len(set(SET.values())) and ds == sorted(ds) and (ds[0], ds[-1]) == (e(2026, 3, 29), e(2026, 12, 22))
       and not set(ds) & set(read) and not set(ds) & set(REH) and (AUTUMN, PYTH) == (e(2026, 10, 1), e(2026, 8, 31)) and
       sum(d >= AUTUMN for d in ds) == 29 and sum(d >= PYTH for d in ds) == 47 and
       (SET[ds[0]], SET[e(2026, 4, 5)], SET[e(2026, 11, 10)]) == ("KXNATGASD-26MAR2918", "KXNATGASD-26APR0518",
                                                                  "KXNATGASD-26NOV1017") and
       sum(v.endswith("18") for v in SET.values()) == 2 and
       {time.gmtime(d).tm_wday for d in ds if not SET[d].endswith("18")} == {0, 1, 2, 3} and g.DAYS == tuple(SET),
       "132 dates in order, Mondays to Thursdays but two Sundays, none of them read before, 29 of them since October")
    # the reading: its critical t's, and its answers on drawn units
    ok(sorted(T_CRIT) == list(range(30, 133)) and all(
        -1e-10 < 1 - g.t_tail(float(c), u - 1) * 400 < 1e-7 for u, c in T_CRIT.items()) and MIN_UNITS == 30 and
       g.ALPHA == Fr(1, 400), "a critical t for every number of units from 30 to 132, its tail 1/400 and never above")
    cents = lambda days, f, k=5: {d: [("t", "yes", 0, Fr(1, 2), Fr(f(i), 100))] * (k if d in days else 0) for i, d in enumerate(ds)}
    wave = lambda m: lambda i: m + (3 if i % 2 else -3)
    said = lambda by: (lambda r: (r["reading"], r["decision"], len(r["units"]), r["late_n"]))(reading_of(by, ds))
    ok(said(cents(ds, wave(4))) == ("EARN", "THE LIVE UNIT'S TZ COMES NEXT", 132, 29) and
       said(cents(ds, wave(0))) == ("NO EARN", "THE ROUTE CLOSES", 132, 29) and
       said(cents(ds, lambda i: 1 + (40 if i % 2 else -40))) == ("UNDECIDABLE", "NO UNIT ON THIS READING", 132, 29),
       "four cents a contract by days earn; none closes the route; a cent under a deviation of forty decides nothing")
    ok(said(cents(ds, lambda i: wave(6 if ds[i] < AUTUMN else 0)(i)))[:2] == ("EARN", DECISIONS["LATE"]) and
       said(cents([d for d in ds if d < AUTUMN], wave(6)))[1:] == (DECISIONS["LATE"], 103, 0) and
       said(cents([d for d in ds if d < AUTUMN], wave(6), 4)) == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 0, 0),
       "an EARN whose units since October mean a cent or less, or are none, opens no unit; four purchases are no unit")
    ok(said(cents(ds[:29], wave(9)))[:3] == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 29) and
       said(cents(ds[:30], wave(9)))[0] == "EARN" and [reading_of(cents(ds[:u], wave(9)), ds)["crit"] for u in (30, 80, 132)]
       == ["3.038046745", "2.888010708", "2.855358259"], "twenty-nine units are not read; thirty are, each number at its own "
       "critical t")
    # the frame: two halves of the venue, two pages, every reason; and the census: a market on both sides of the cutoff
    k0.MODE[0] = "selftest"
    d1, d2, d3 = e(2026, 4, 1), e(2026, 11, 10), e(2026, 12, 22)
    e1, e2, e3 = EVENTS[d1], EVENTS[d2], EVENTS[d3]
    m1 = [_m(e1, "T1", "119"), _m(e1, "T2", "30", "no"), _m(e1, "T3", "5", mtype="scalar"), _m(e1, "T4", "5", ""),
          _m(e1, "T5", "0.00"), _m(e1, "T6", "5", status="determined"), _m(e1, "T7", "5", whose=e2)]
    m2, m3 = [_m(e2, "T1", "170", "no")], [_m(e3, "T1", "60", hours=84), _m(e3, "T2", "7")]
    t1, t2, t3 = d1 + 6 * 3600, d2 + 6 * 3600, d3 - 62 * 3600 + SPAN_S
    a1, b1, c1, c3, c4 = (x + s for x, s in ((e1, "-T1"), (e1, "-T2"), (e2, "-T1"), (e3, "-T1"), (e3, "-T2")))
    trades = {(True, a1): [_t(1, a1, t1 * US + 250000, "yes", "0.59", "40", old=True), _t(2, a1, t1 * US + 250000, "yes",
                                                                                         "0.62", "20", old=True),
                           _t(3, a1, (t1 + 100) * US, "no", "0.30", "9", old=True),
                           _t(4, a1, (t1 + 200) * US, "yes", "0.61", "50", True, True)],
              (True, b1): [_t(5, b1, t1 * US, "no", "0.55", "30", old=True),       # its volume leaves its block out
                           _t(10, b1, (t1 + 50) * US, "yes", "0.45", "40", True, True)],
              (True, c1): [_t(6, c1, t2 * US, "no", "0.70", "100", old=True)],      # either side of the cutoff, one on both
              (False, c1): [_t(6, c1, t2 * US, "no", "0.70", "100"), _t(7, c1, (t2 + 600) * US, "no", "0.80", "70")],
              (False, c3): [_t(8, c3, (t3 + 3600) * US, "yes", "0.70", "60")], (False, c4): [_t(9, c4, t3 * US, "yes", "0.50", "7")]}
    candles = {(True, a1): [_c(t1 + 120, "0.55", "0.65", True), _c(t1 + 300, "0.55", "0.59", True)],
               (True, b1): [_c(t1 + 180, "0.45", "0.60", True)],
               (True, c1): [_c(t2 + 60, "0.19", "0.30", True), _c(t2 + 780, "0.22", "0.24", True)],
               # opened 84 hours before its close: its quotes take two requests, the one that stands is on their border
               (False, c3): [_c(t3, "0.60", "0.68", False)]}
    world = Pages(e(2026, 11, 8), {(True, e1): m1, (True, e2): m2, (False, e3): m3}, trades, candles, size=4)
    root = os.path.join(g.ST_ROOT, "world")
    os.makedirs(g.ST_ROOT)
    days = (d1, d2, d3)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, k0.Source(k0.Sink(root + "-rf.gz"), world), root + "-frame.jsonl")
    kept = g.read_rows(root + "-frame.jsonl")
    ok((rows, asked) == (5, 6) and per_day == {g.iso(d1): 7, g.iso(d2): 1, g.iso(d3): 2} and
       reasons == {"result": 1, "shape": 1, "status": 1, "type": 1, "volume": 1} and
       [(r["ticker"], r["old"], r["label"]) for r in kept] == [(a1, True, "yes"), (b1, True, "no"), (c1, True, "no"),
                                                              (c3, False, "yes"), (c4, False, "yes")] and
       [urllib.parse.urlsplit(u).path[13:] for u in world.asked] == ["/historical/cutoff", "/historical/markets",
                                                                      "/historical/markets", "/markets", "/historical/markets",
                                                                      "/markets"],
       "the archive asked first for a date before its cutoff, the live pages for one after it, and the other where the first "
       "lists none; two pages; every reason met")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), world), root + "-census.jsonl")
    recs = {r["ticker"]: r for r in g.read_rows(root + "-census.jsonl")}
    rule = {t: r["buys"]["the rule"] for t, r in recs.items()}
    ok(rule == {a1: {"yes": [t1 + 300, "59/100", t1 * US + 250000, "3/5"]}, b1: {},
                c1: {"no": [t2 + 780, "39/50", (t2 + 600) * US, "4/5"]},
                c3: {"yes": [t3 + 3720, "17/25", (t3 + 3600) * US, "7/10"]}, c4: {}} and
       recs[b1]["buys"]["from 10 contracts, GF0's rule"] == {"no": [t1 + 180, "11/20", t1 * US, "11/20"]} and
       recs[b1]["buys"]["from 25 contracts"] != {} == recs[b1]["buys"]["from 100 contracts"] and
       recs[c1]["buys"]["from 100 contracts"] == {} and
       (recs[a1]["trades"], recs[a1]["blocks"], recs[a1]["orders"]) == (4, 1, 2),
       "the purchases by hand: an order of two trades, sixty at 0.60, met at 0.59 five minutes on; thirty contracts a "
       "variant's signal alone; a signal of the live pages after one of the archive's; an ask of the request before")
    ok((sm["rows"], sm["trades"], sm["blocks"], sm["orders"], sm["signals"], sm["fills"]) == (5, 10, 2, 7, 4, 3) and
       sm["per_day"] == {g.iso(d1): 1, g.iso(d2): 1, g.iso(d3): 1} and sm["requests"] == 11 and
       [recs[t]["asked"] for t in (a1, b1, c1, c3, c4)] == [2, 2, 3, 3, 1] and all(r["short"] == "0/1" for r in recs.values()),
       "the census's sums; no quote asked for where no order could buy")
    # the same bytes from the kept replies alone; a market whose trades fall short; the clock
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl")
    lame = Pages(world.cut, world.markets, {k: v for k, v in trades.items() if k != (False, c1)}, candles, size=4)
    ok(again["sha256"] == sm["sha256"] and "are in no trade read" in says(
        census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rl.gz"), lame), root + "-lame.jsonl"),
       "a second census writes the same bytes; trades that do not add up to the volume are BLOCKED")
    tick, old_days = iter(range(0, 10 ** 9, 200)), PROJECT_DAYS
    try:
        globals()["PROJECT_DAYS"] = 1
        slow = says(census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-slow.jsonl",
                    clock=lambda: next(tick) * 30)
        fine = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                      clock=lambda: next(tick) * 20)
    finally:
        globals()["PROJECT_DAYS"] = old_days
    ok("projected above 14400" in slow and fine["sha256"] == sm["sha256"] and PROJECT_DAYS == 10,
       "the fail-fast: 6,000 s a date for three dates refused, 4,000 let through")
    # the purchases of drawn markets, asked for as the census asks, are TZ-78's own over every quote of the market
    same = met = asked_n = unasked = 0
    for seed in range(300):
        old, m, ts, cs = drawn(seed)
        row, why = class_of(m, m["event_ticker"], min(SET), old)
        if row is None:
            same += why == "volume"
            continue
        src = k0.Source(k0.Sink(root + "-d%d.gz" % seed), Pages(0, {}, {(old, row["ticker"]): ts}, {(old, row["ticker"]): cs}))
        rec = measure(row, src)
        whole = [(c["end_period_ts"], close_text(c["yes_bid"]), close_text(c["yes_ask"])) for c in cs]
        orders = g.orders_of([dict(t, taker_side=t["taker_outcome_side"]) for t in ts], row["ticker"])[0]
        want = {name: {s: [v[0], k0.fr_text(v[1]), v[2], k0.fr_text(v[3])] for s, v in g.follow(
            orders, whole, row["close_us"], **terms).items() if v is not None} for name, terms in VARIANTS}
        same += rec["buys"] == want and all(k0.fr_of(x[1]) < Fr(4, 5) for x in want["asks under 0.80"].values())
        met += bool(want["the rule"])
        asked_n += rec["candles"] > 0
        unasked += rec["candles"] == 0
    ok(same == 300 and met > 60 and asked_n > 150 and unasked > 20, "300 drawn markets: the census's purchases are follow's "
       "over every quote: %d, %d with a purchase, %d with quotes, %d without" % (same, met, asked_n, unasked))
    # the books and the document
    made = books(root + "-frame.jsonl", root + "-census.jsonl", days)
    mine = made["the rule"]
    ok(mine[d1] == [(a1, "yes", t1 + 300, Fr(59, 100), 1 - Fr(59, 100) - Fr(7, 100) * Fr(59, 100) * Fr(41, 100))] and
       [f[4] > 0 for d in days for f in mine[d]] == [True, True, True] and mine[d2][0][1] == "no" and
       made["from 10 contracts, GF0's rule"][d1][1][4] == g.money("no", "no", Fr(11, 20)), "each purchase joined to its result")
    doc = score_doc(root + "-frame.jsonl", root + "-census.jsonl", days)
    ok(doc["reading"] == "UNDECIDABLE" and doc["look"] is None and doc["units"] == [] and list(doc["variants"]) == [
        v[0] for v in VARIANTS] and doc["variants"]["the rule"]["purchases"] == 3 and
       [x for x in doc["parts"] if not x.startswith("2026")] == ["settled on the future, to 2026-08-30",
                                                                 "settled on Pyth's index, from 2026-08-31", "from 2026-10-01"]
       and sum(x["purchases"] for k, x in doc["parts"].items() if k.startswith("2026-")) == 3 and
       sum(doc["parts"][k]["dates"] for k in list(doc["parts"])[:2]) == 3, "the document of three dates; its parts add up")
    ok(len(eras(ds)) == 13 and sum(len(x) for _n, x in eras(ds)[3:]) == 132 and VARIANTS[0] == ("the rule", {"min_order": 50})
       and (MIN_ORDER, LEAST, LONGEST) == (50, min(v[1]["min_order"] for v in VARIANTS), max(
           v[1].get("wait_s", 0) for v in VARIANTS)) and [tuple(v[1].values()) for v in VARIANTS] == [
        (50,), (10,), (25,), (100,), (50, 600), (50, 3600), (50, Fr(799, 1000))],
       "the parts of the set; the rule's terms, the variants', and what they ask for at most")
    # the map in force
    row = "| `a.py` | 1 | 2 | %s | `" + "0" * 64 + "` |"
    text = "**Revision string:** `%s`\n" + "\n".join("| `%s` — x | `%s` |" % kv for kv in k0.ANCHORS.items()) + "\n" + \
        "\n".join(row % s for s in ("frozen", "frozen", "tracked", "reported")) + \
        "\n**This revision's table holds %d rows — 2 `frozen`, 1 `tracked`, 1 `reported`.**\n" + ANCHOR
    least = OURS["MAP_REVISION"]
    ok([len(k0.ROW.findall(text)), len(k0.ANCHOR_ROW.findall(text % (least, 4)))] == [4, 6] and
       [map_reading(text % x)[1] for x in ((least, 4), ("2026-12-28-b", 4), ("2027-01-01-a", 4), ("2026-12-24-c", 4),
                                          ("2026-12-28-b", 5))] == [True, True, True, False, False] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(ANCHOR, ""))[1] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(k0.ANCHORS["A1"], "0" * 12))[1],
       "a later map serves where it says this TZ waits, holds the anchors and counts its rows")
    # the requests, their pace, the opens, the order of the passes
    venue = (g.KALSHI + "/historical/trades?ticker=x",)
    ok(all(g.policy(m, "urllib.Request", venue) is None and k0.policy(g.K0_MODE[m], "urllib.Request", venue, WORK) is None
           for m in ("rehearse", "frame", "census")) and
       all(g.policy(m, "urllib.Request", venue) for m in ("score", "pack", "recensus", "fingerprint", "selftest")) and
       g.policy("frame", "open", ("/var/lib/live-records/ledger.jsonl", "w", 0)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None,
       "the venue asked by three modes; this TZ's tree written and no other")
    waits, clock = [], [0.0]
    real = k0.time.monotonic

    class Answer:
        status, headers = 200, {}
        __enter__ = lambda self: self
        __exit__ = lambda self, *a: None
        read = lambda self: b"{}"
    try:
        k0.time.monotonic = lambda: clock[0]
        net = k0.Net(sleep=lambda s: (waits.append(round(s, 2)), clock.__setitem__(0, clock[0] + s)), opener=lambda *a, **k: Answer())
        for path in ("/markets/trades?a", "/historical/trades?a", "/historical/trades?b", "/historical/markets/x/candlesticks?a",
                     "/markets?a"):
            net.get(g.KALSHI + path)
    finally:
        k0.time.monotonic = real
    ok(waits == [0.06, 0.06, 0.27, 0.27], "sixteen pages of the archive's trades a second, under four of anything else: %r" % waits)
    was_state, was_floor = g.load_state, g.floor_check
    try:
        g.load_state, g.floor_check = lambda: {}, lambda: None
        gate = [says(mode_score), says(mode_pack), says(mode_frame)]
    finally:
        g.load_state, g.floor_check = was_state, was_floor
    ok(["no G-REHEARSAL or DETERMINISM PASS" in x for x in gate[:2]] == [True, True] and "no pass of rehearse" in gate[2],
       "no result is read before the passes, no market of the set before the rehearsal")
    # the rehearsal's figures against EXPECTED's shape
    ok([len(v) for v in EXPECTED.values()] == [len(FIGURES)] * 2 and set(EXPECTED) == set(REH.values()) and
       all(Fr(v[-1]) for v in EXPECTED.values()) and [g.day_tag(d) for d in REH] == ["26OCT12", "26DEC23"], "two events, seven figures each")
    # the modes themselves, each under its own hooks' policy, over the same world: a rehearsal of two of its events against
    # figures made by hand, the passes in their order, each writing the same bytes twice, and the pack that verify reads
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate",
             "git", "floor_check", "DAYS")
    before, st, ours = {name: getattr(g, name) for name in names}, {}, (REH, EXPECTED, EMPTY_MAX)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40,
            "floor_check": lambda: None, "DAYS": days}
    by_hand = {e1: (2, 6, 3, 1, 1, 1, k0.fr_text(g.money("yes", "yes", Fr(59, 100)))),
               e3: (2, 2, 2, 1, 1, 1, k0.fr_text(g.money("yes", "yes", Fr(68, 100))))}
    done = []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = lambda: world
        globals().update(REH={d1: e1, d3: e3}, EXPECTED=by_hand, EMPTY_MAX=0)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", g.mode_census), ("recensus", g.mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            doc = json.load(fh)
        ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET) and doc["assets_n"] == len(doc["assets"]) == 7 and
           all(g.sha256_file(os.path.join(g.RELEASE_DIR, a["asset"])) == a["sha256"] for a in doc["assets"]) and
           st["census"]["fills"] == 3 and st["rehearse"]["equal"] == 14, "every pass under its own policy, the pack as verify reads it")
        globals().update(EXPECTED=dict(by_hand, **{e1: (2, 6, 3, 1, 1, 0) + by_hand[e1][-1:]}))
        g.REH, g.RUN, g.DAYS = root + "-reh2", root + "-run2", (d1, e(2026, 4, 2))
        wrong = says(mode_rehearse), says(mode_frame)
        ok("13 of 14" in wrong[0] and "no market listed for ['2026-04-02" in wrong[1], "one figure off, or one date more without "
           "a market than the run allows, is BLOCKED")
    finally:
        k0.Net = Paced
        globals().update(REH=ours[0], EXPECTED=ours[1], EMPTY_MAX=ours[2])
        for name, value in before.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(len(release_plan()) == 7 and all(x[0].startswith("tz87-") and k0._under(x[1], WORK) for x in release_plan()),
       "the Release's seven assets, each of this TZ's tree")
    shutil.rmtree(g.ST_ROOT)
    out("SELFTEST PASS: %d checks of TZ-87's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "selftest": mode_selftest,
             "rehearse": mode_rehearse, "frame": mode_frame, "census": g.mode_census, "recensus": g.mode_recensus,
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
