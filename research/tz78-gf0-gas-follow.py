#!/usr/bin/env python3
"""TZ-78 - GF0's gate: on Kalshi's fifty state gas price markets, does buying the side an informed order bought, at the
displayed ask no higher than the price that order paid, earn after the taker's fee, held to settlement, by days, on
seven days no one has read? A naive maker quotes those markets; informed takers took about 1,200 USD a day from him in
December, and explored on 2026-11-15 to 2026-12-13 a follower who waited for the ask to come back to the informed price
kept about 9 cents a contract after the fee, 23 of 24 days above 0 (map section 7 item 267). This file measures that
rule as item 267 fixed it before any of the seven days was read: on the markets of series KXAAAGASCD<state> whose
events are dated 2026-12-14 to 2026-12-20, every taker order of at least 10 contracts at an average price p in
[0.03, 0.97] is a signal; from the first whole minute 120 s after it to 1,800 s after it - or the side's next signal,
or the market's close, whichever comes first - the quote standing at each whole minute's end is read, and the first
whose ask on that side lies in [0.50, 0.95] and at most p is the side's one fill; its money is 1{the side won} - ask -
0.07 ask (1 - ask). Every market is read - a census, no draw - and each day with at least five fills is one unit, its
fills' mean money; the units are read once by a one-sided t at 1/400 an answer. The kept replies, the frame, the
fees and the reading's arithmetic are TZ-56a's committed instrument, research/tz56-k0-favourite.py, loaded by its
SHA-256 from this file's directory; this file writes the gas frame, the census of each market's orders and quotes, the
rule, the units and the reading.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-78 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Kalshi endpoint the run reads, of 2026-12-13, read already (G-PROBE)
    rehearse      2026-12-13, read already: its frame and census under this file's rules, every reply kept, and its
                  figures for agree
    agree         G-REHEARSAL: rehearse's figures against the reference's, Appendix B's, on the same kept replies
    frame         the frame over the seven days, every reply kept (G-FRAME)
    census        every row's orders and quotes and the rule's fills, every reply kept (G-CENSUS)
    recensus      the frame and the census again from the kept replies alone, byte for byte (DETERMINISM)
    score         the reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-78 section 9 (TZ-56a's code)

Its requests: api.elections.kalshi.com, anonymously, in probe, rehearse, frame and census alone; api.github.com,
github.com and its download hosts in verify, anonymously; git against origin. Two audit hooks - TZ-56a's, installed
when its file is loaded, and this file's - each refuse every open, listing, request and process TZ-78 section 2 does
not give the running mode. It writes under /root/tz78-work/ and, in reclaim, new files in /root/btc-forensics/ by
exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its message names it. Run it
with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-78-gf0-gas-follow.md. The TZ is the specification.
"""

import bisect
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
    sys.stderr.write("tz78: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz78-gf0-gas-follow.py"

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

MAP_REVISION = "2026-12-21-a"
MAP_ROWS = {"frozen": 98, "tracked": 2, "reported": 1}
NUMBER = "TZ-78-"
OWN_TZ = "CryptoTZ/TZ-78-gf0-gas-follow.md"
DAY, US = k0.DAY, k0.US
STATES = ("AK", "AL", "AR", "AZ", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA",
          "MA", "MD", "ME", "MI", "MN", "MO", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK",
          "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VT", "WA", "WI", "WV", "WY")
PREFIX = "KXAAAGASCD"
SERIES = tuple(PREFIX + s for s in STATES)
BINS = ("LD", "SD", "MC", "SI", "LI")    # the five markets of a state's day: large and small decrease, minimal change,
#                                          small and large increase of AAA's average, in cents a gallon
G0 = 1797206400              # 2026-12-14 00:00:00 UTC, the first day
DAYS = tuple(G0 + i * DAY for i in range(7))    # 2026-12-14 ... 2026-12-20, the days the events are dated
LIST_MIN, LIST_MAX = G0, G0 + 8 * DAY           # the listing: markets closed in [2026-12-14, 2026-12-22) UTC
NOT_BEFORE = G0 + 7 * DAY    # 2026-12-21 00:00:00 UTC: frame and census wait for it
MARKETS_A_DAY = len(STATES) * len(BINS)         # 250: a day's markets, every one settled, or none listed
MIN_ORDER = Fr(10)           # contracts: a taker order of at least this many is a signal
P_LO, P_HI = Fr(3, 100), Fr(97, 100)            # a signal's average price, on its side
A_LO, A_HI = Fr(1, 2), Fr(19, 20)               # the ask a fill takes, on the signal's side
DELAY_S, WAIT_S = 120, 1800  # the first minute checked is the first whole minute at least DELAY_S after the order;
#                              the last, WAIT_S after it, or the side's next signal, or the close, whichever is first
FEE = Fr(7, 100)             # Kalshi's taker fee on a quadratic series: 0.07 C P (1 - P) (its fee schedule)
MIN_FILLS = 5                # fills a day: a day with fewer is not a unit
MIN_UNITS = 5                # units: fewer is UNDECIDABLE, the test not made
ALPHA = Fr(1, 400)           # one look, one answer
DELTA = k0.DELTA             # 1/100: NO EARN rejects a mean of at least a cent a contract
# the one-sided critical t at 1/400, its degrees of freedom the units less one: mpmath 1.4.1 at 50 digits, rounded up
# at the 20th significant digit, so that the tail at the literal is at most 1/400 (TZ-78 section 4.6)
T_CRIT = {4: "5.5975683670754589883", 5: "4.7733406048555220518", 6: "4.3168271036333728997"}
GROUP = 100                  # markets a candlestick request names at most
SPAN_S = 5940                # seconds a candlestick request spans at most: 100 markets x 99 minutes, below 10,000
CENSUS_MAX_S = 7200          # census's fail-fast: its time projected after its first day, at most 2 h
PROJECT_DAYS = 1
VARIANTS = (("rule", MIN_ORDER, A_LO, A_HI, WAIT_S),          # barred: each over its own units, deciding nothing
            ("wait_600", MIN_ORDER, A_LO, A_HI, 600),
            ("wait_3600", MIN_ORDER, A_LO, A_HI, 3600),
            ("orders_25", Fr(25), A_LO, A_HI, WAIT_S),
            ("ask_005_095", MIN_ORDER, Fr(1, 20), A_HI, WAIT_S),
            ("ask_050_090", MIN_ORDER, A_LO, Fr(9, 10), WAIT_S))
REH_DAY = G0 - DAY           # 2026-12-13 00:00:00 UTC: the rehearsal's day, read already (map section 5)
REH_DAYS = (REH_DAY,)
REH_LIST = (REH_DAY, REH_DAY + DAY)
REH_FIGURES = ("rows", "reasons", "requests", "trades", "blocks", "orders", "signals", "fills", "won", "digest",
               "day_mean")

UA = "btc-5m-twap-tz78"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
KALSHI = k0.KALSHI
VENUE_HOSTS = ("api.elections.kalshi.com",)
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
TAG = "tz-78-gf0-inputs"

WORK = "/root/tz78-work"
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
BRANCH = "tz-78-gf0-gas-follow"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 4361691000      # free bytes while writing: the host's 2,000,000,000 and a day of the consumer's drain
DISK_GATE = 5661691000       # free bytes at a mode's start: the floor and this run's bound, 1,300,000,000
K0_FLOORS = (k0.DISK_FLOOR, k0.DISK_GATE)       # TZ-56a's own, under which its self-test runs

FRAME, CENSUS = "frame-kalshi.jsonl", "census-kalshi.jsonl"
RAW_FRAME, RAW_CENSUS = "raw-frame-kalshi.jsonl.gz", "raw-census-kalshi.jsonl.gz"

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

K0_SET = {"WORK": WORK, "WT": WT, "STATE": STATE, "LEDGER": LEDGER, "RUN": RUN, "REHEARSAL": REH,
          "REDRAW": RECENSUS, "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
          "VERIFY_FILE": VERIFY_FILE, "BRANCH": BRANCH, "TAG": TAG, "UA": UA, "HEADERS": HEADERS,
          "MAP_REVISION": MAP_REVISION, "MAP_ROWS": MAP_ROWS, "NUMBER": NUMBER, "OWN_TZ": OWN_TZ,
          "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE}
for _name, _value in K0_SET.items():
    setattr(k0, _name, _value)


@contextlib.contextmanager
def k0_floors():
    """TZ-56a's own disk floor and gate, for its self-test alone, whose arithmetic asserts them; this TZ's again
    after, whatever the exit."""
    k0.DISK_FLOOR, k0.DISK_GATE = K0_FLOORS
    try:
        yield
    finally:
        k0.DISK_FLOOR, k0.DISK_GATE = DISK_FLOOR, DISK_GATE


# ---- this file's audit hook: TZ-78 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
MODES = ("fingerprint", "number", "selftest", "still", "scratch", "probe", "rehearse", "agree", "frame", "census",
         "recensus", "score", "pack", "verify", "reclaim")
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
    """None where TZ-78 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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
floor_check, jline, jloads = k0.floor_check, k0.jline, k0.jloads


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")


def day_tag(d):
    """A day's tag as Kalshi writes it in an event's ticker: 2026-12-14 is 26DEC14. Pure."""
    t = time.gmtime(d)
    return "%02d%s%02d" % (t.tm_year % 100, MONTHS[t.tm_mon - 1], t.tm_mday)


def dec_text(v):
    """A venue's decimal string as an exact fraction. Pure."""
    assert isinstance(v, str) and v, "a decimal %r" % (v,)
    return Fr(k0.D(v))


# ---- the frame: every market of the fifty series closed in the listing's window (TZ-78 section 1) -------------------

FRAME_REASONS = ("outside", "shape", "type", "status", "result", "volume")


def series_url(series, lo, hi, cursor):
    """A series' settled markets closed in [lo, hi]: Kalshi's GET /markets, a thousand a page. Pure."""
    q = [("series_ticker", series), ("status", "settled"), ("min_close_ts", lo), ("max_close_ts", hi),
         ("limit", 1000)]
    if cursor:
        q.append(("cursor", cursor))
    return KALSHI + "/markets?" + urllib.parse.urlencode(q)


def gas_class(m, series, days):
    """A listed market: (row, None) where its ticker is the series', its event dated one of `days`, its bin one of the
    five; binary, finalized, resolved yes or no and traded; otherwise (None, the first reason it fails, in
    FRAME_REASONS' order) - and the day its ticker names, or None. Pure."""
    t = m.get("ticker")
    parts = t.split("-") if isinstance(t, str) else []
    tags = {day_tag(d): d for d in days}
    if len(parts) != 3 or parts[0] != series or parts[1] not in tags:
        return None, "outside", None
    d = tags[parts[1]]
    if parts[2] not in BINS or m.get("event_ticker") != parts[0] + "-" + parts[1]:
        return None, "shape", d
    if m.get("market_type") != "binary":
        return None, "type", d
    if m.get("status") != "finalized":
        return None, "status", d
    if m.get("result") not in ("yes", "no"):
        return None, "result", d
    if not dec_text(m.get("volume_fp")) > 0:
        return None, "volume", d
    return {"day": d, "ticker": t, "event": m["event_ticker"], "state": series[len(PREFIX):], "bin": parts[2],
            "open_us": k0.us_of(m["open_time"]), "close_us": k0.us_of(m["close_time"]), "label": m["result"],
            "volume": m["volume_fp"]}, None, d


def build_frame(days, lo, hi, src, path):
    """Every market of the fifty series in the listing's window, series by series and page by page: a row where
    gas_class keeps it, else counted by reason. Each day holds its 250 markets or none (Kalshi lists a day's markets
    once they are settled, every one of a day then); a day of another count, or a ticker listed twice, is BLOCKED.
    The rows are written sorted by day and ticker; the first run writes the file, a later run must write the same
    bytes. Returns (rows, reasons, pages, the markets of each day)."""
    rows, seen, reasons, pages, per_day = [], set(), collections.Counter(), 0, collections.Counter()
    for s in SERIES:
        cursor = None
        while True:
            doc = src.json(series_url(s, lo, hi, cursor))
            pages += 1
            ms = doc.get("markets")
            assert isinstance(ms, list), "a listing without markets: %s" % s
            for m in ms:
                assert m.get("ticker") not in seen, "BLOCKED: %s listed twice" % m.get("ticker")
                seen.add(m.get("ticker"))
                c = k0.us_of(m["close_time"])
                assert lo * US <= c <= hi * US, "BLOCKED: %s closed outside the window asked" % m.get("ticker")
                row, why, d = gas_class(m, s, days)
                if d is not None:
                    per_day[d] += 1
                if row is None:
                    reasons[why] += 1
                else:
                    rows.append(row)
            cursor = doc.get("cursor") or None
            if not cursor or not ms:
                break
    for d in days:
        assert per_day[d] in (0, MARKETS_A_DAY), "BLOCKED: %s holds %d markets, not %d or none: a day not settled " \
            "whole" % (iso(d), per_day[d], MARKETS_A_DAY)
    rows.sort(key=lambda r: (r["day"], r["ticker"]))
    k0.write_once(path, b"".join(jline(r) for r in rows))
    return len(rows), dict(sorted(reasons.items())), pages, {iso(d): per_day[d] for d in days}


def read_rows(path):
    with open(path, "rb") as fh:
        return [json.loads(line) for line in fh]


# ---- the census: each row's taker orders and the quotes standing, and the rule's fills (TZ-78 section 1) ----------


def trades_url(ticker, cursor):
    q = [("ticker", ticker), ("limit", 1000)]
    if cursor:
        q.append(("cursor", cursor))
    return KALSHI + "/markets/trades?" + urllib.parse.urlencode(q)


def candles_url(tickers, a, b):
    q = [("market_tickers", ",".join(tickers)), ("start_ts", a), ("end_ts", b), ("period_interval", 1),
         ("include_latest_before_start", "true")]
    return KALSHI + "/markets/candlesticks?" + urllib.parse.urlencode(q)


def market_trades(ticker, src):
    """Every trade of a market, page by page on the cursor until it ends: ([trade], pages)."""
    out_, cursor, pages = [], None, 0
    while True:
        doc = src.json(trades_url(ticker, cursor))
        pages += 1
        ts = doc.get("trades")
        assert isinstance(ts, list), "a trades reply without trades: %s" % ticker
        out_ += ts
        cursor = doc.get("cursor") or None
        if not cursor or not ts:
            return out_, pages


def orders_of(trades, ticker):
    """A market's taker orders: its trades of one instant and one taker side, block trades out, summed - each as
    [instant in microseconds, side, contracts, average price on that side], exact, sorted by instant and side - and
    the trades and block trades counted. A trade of another market, a trade listed twice, a side other than yes or no,
    or prices that do not sum to a dollar is a failed assert. Pure."""
    acc, ids, blocks = {}, set(), 0
    for x in trades:
        assert x.get("ticker") == ticker, "a trade of %r in %s's reply" % (x.get("ticker"), ticker)
        assert x["trade_id"] not in ids, "trade %s listed twice" % x["trade_id"]
        ids.add(x["trade_id"])
        side = x.get("taker_side")
        assert side in ("yes", "no"), "a taker side %r" % (side,)
        yes, no = dec_text(x["yes_price_dollars"]), dec_text(x["no_price_dollars"])
        assert yes + no == 1 and 0 < yes < 1, "prices %s and %s" % (yes, no)
        n = dec_text(x["count_fp"])
        assert n > 0, "a trade of %s contracts" % n
        if x.get("is_block_trade"):
            blocks += 1
            continue
        o = acc.setdefault((k0.us_of(x["created_time"]), side), [Fr(0), Fr(0)])
        o[0] += n
        o[1] += n * (yes if side == "yes" else no)
    orders = [[t, s, n, c / n] for (t, s), (n, c) in sorted(acc.items())]
    return orders, len(ids), blocks


def signals_of(orders, min_order=MIN_ORDER):
    """The orders that are signals: at least min_order contracts at an average price in [P_LO, P_HI]. Pure."""
    return [o for o in orders if o[2] >= min_order and P_LO <= o[3] <= P_HI]


def quote_index(candles):
    """A market's quotes as [(minute's end in seconds, yes bid, yes ask)] sorted, from its candles; a candle with no
    bid or no ask is no quote. Pure."""
    return sorted((e, b, a) for e, b, a in candles if b is not None and a is not None)


def standing(qs, keys, m):
    """The quote standing at second m: the last whose minute ended at or before m, or None. Pure."""
    i = bisect.bisect_right(keys, m) - 1
    return qs[i] if i >= 0 else None


def ask_of(q, side):
    """The ask a taker of `side` meets in a quote (end, yes bid, yes ask). Pure."""
    return q[2] if side == "yes" else 1 - q[1]


def follow(orders, quotes, close_us, min_order=MIN_ORDER, a_lo=A_LO, a_hi=A_HI, wait_s=WAIT_S):
    """The rule's fills of one market, a side at most once: for each side, its signals in time order; for each, the
    whole minutes from the first at least DELAY_S after it to the earliest of wait_s after it, the side's next signal
    and the close; at each, the quote standing; the first whose ask on that side is in [a_lo, a_hi] and at most the
    signal's price fills the side at that ask. Returns {side: [minute in seconds, ask, the signal's instant, its
    price] or None}. Pure."""
    qs = quote_index(quotes)
    keys = [q[0] for q in qs]
    fills = {}
    for side in ("yes", "no"):
        sig = [o for o in signals_of(orders, min_order) if o[1] == side]
        fills[side] = None
        for i, (t, _s, _n, p) in enumerate(sig):
            end = min(t + wait_s * US, close_us)
            if i + 1 < len(sig):
                end = min(end, sig[i + 1][0])
            m = -(-(t + DELAY_S * US) // (60 * US)) * 60
            while m * US <= end:
                q = standing(qs, keys, m)
                if q is not None:
                    a = ask_of(q, side)
                    if a_lo <= a <= a_hi and a <= p:
                        fills[side] = [m, a, t, p]
                        break
                m += 60
            if fills[side] is not None:
                break
    return fills


def money(side, label, a):
    """A fill's money a contract: 1{its side won} - its ask - the taker's fee, 0.07 a (1 - a). Pure."""
    return (1 if side == label else 0) - a - FEE * a * (1 - a)


def day_quotes(rows, src):
    """The quotes of one day's rows: candlestick requests of at most GROUP markets, sorted, each spanning at most
    SPAN_S seconds from the day's first opening to its last close. Returns ({ticker: [(end, bid, ask)]}, requests).
    A candle repeated across two spans must agree."""
    tickers = sorted(r["ticker"] for r in rows)
    a0 = min(r["open_us"] for r in rows) // US
    b0 = -(-max(r["close_us"] for r in rows) // US)
    got, n = {t: {} for t in tickers}, 0
    for i in range(0, len(tickers), GROUP):
        group = tickers[i:i + GROUP]
        a = a0
        while a < b0:
            b = min(a + SPAN_S, b0)
            doc = src.json(candles_url(group, a, b))
            n += 1
            ms = doc.get("markets")
            assert isinstance(ms, list), "a candlestick reply without markets"
            for m in ms:
                t = m.get("market_ticker")
                assert t in got and t in group, "a candle of %r, not asked" % (t,)
                for c in m.get("candlesticks") or []:
                    e = int(c["end_period_ts"])
                    bid = (c.get("yes_bid") or {}).get("close_dollars")
                    ask = (c.get("yes_ask") or {}).get("close_dollars")
                    v = (None if bid is None else dec_text(bid), None if ask is None else dec_text(ask))
                    assert got[t].get(e, v) == v, "BLOCKED: %s's candle at %d differs between two spans" % (t, e)
                    got[t][e] = v
            a = b
    return {t: [(e, v[0], v[1]) for e, v in sorted(d.items())] for t, d in got.items()}, n


def census_line(r):
    """A census record's line of the label-free text census's digest hashes, in TZ-78 section 4.1's format. Pure."""
    sig = ",".join("%d:%s:%s:%s" % (o[0], o[1], o[2], o[3]) for o in r["signals"])
    fl = ",".join("%s:%s" % (s, "-" if r["fills"][s] is None else "%d:%s" % (r["fills"][s][0], r["fills"][s][1]))
                  for s in ("yes", "no"))
    return ("%d|%s|%d|%d|%d|%d|%d|%s|%s\n" % (r["day"], r["ticker"], r["trades"], r["blocks"], r["orders"],
                                              len(r["quotes"]), r["pages"], sig, fl)).encode("utf-8")


def census(frame_path, src, out_path, clock=None, after=PROJECT_DAYS, days_n=None):
    """Every row of the frame, day by day in file order: each row's trades read page by page and summed into taker
    orders; the day's quotes read; then one line a row - its day, ticker, trades, block trades, orders, signals, its
    quotes, the rule's fills and pages - written as it is made; a first run writes the file, a later run must write
    the same bytes. After `after` days its time for all of them is projected and BLOCKED above CENSUS_MAX_S. Returns
    its summary."""
    clock = clock or time.monotonic
    rows = read_rows(frame_path)
    by_day = collections.OrderedDict()
    for r in rows:
        by_day.setdefault(r["day"], []).append(r)
    days_n = days_n or len(by_day)
    t0 = clock()
    dig, sm = hashlib.sha256(), collections.Counter()
    per_day = {}
    with open(out_path + ".tmp", "wb") as fd:
        for k, (d, dr) in enumerate(by_day.items(), 1):
            recs = []
            for r in dr:
                trades, pages = market_trades(r["ticker"], src)
                orders, n_trades, blocks = orders_of(trades, r["ticker"])
                recs.append((r, orders, n_trades, blocks, pages))
                sm["requests"] += pages
            quotes, n = day_quotes(dr, src)
            sm["requests"] += n
            f_day = 0
            for r, orders, n_trades, blocks, pages in recs:
                fills = follow(orders, quotes[r["ticker"]], r["close_us"])
                sig = signals_of(orders)
                rec = {"day": d, "ticker": r["ticker"], "trades": n_trades, "blocks": blocks, "orders": len(orders),
                       "signals": [[o[0], o[1], fr_text(o[2]), fr_text(o[3])] for o in sig],
                       "all_orders": [[o[0], o[1], fr_text(o[2]), fr_text(o[3])] for o in orders],
                       "quotes": [[e, None if b is None else fr_text(b), None if a is None else fr_text(a)]
                                  for e, b, a in quotes[r["ticker"]]],
                       "fills": {s: None if v is None else [v[0], fr_text(v[1]), v[2], fr_text(v[3])]
                                 for s, v in fills.items()},
                       "pages": pages}
                fd.write(jline(rec))
                dig.update(census_line(rec))
                sm["rows"] += 1
                sm["trades"] += n_trades
                sm["blocks"] += blocks
                sm["orders"] += len(orders)
                sm["signals"] += len(sig)
                f_day += sum(1 for v in fills.values() if v is not None)
            per_day[iso(d)] = f_day
            sm["fills"] += f_day
            if k == after and days_n > after:
                spent = clock() - t0
                proj = spent * days_n / after
                out("census: %d day(s) of %d in %.0f s; %.0f s projected for all" % (k, days_n, spent, proj))
                assert proj <= CENSUS_MAX_S, "BLOCKED: the census projected at %.0f s, above %d" % (proj, CENSUS_MAX_S)
        fd.flush()
        os.fsync(fd.fileno())
    sha = k0.finish_once(out_path + ".tmp", out_path)
    assert sm["rows"] == len(rows), "the census holds %d rows of the frame's %d" % (sm["rows"], len(rows))
    return dict(sm, digest=dig.hexdigest(), sha256=sha, per_day=per_day, days=len(by_day))


def read_census(path):
    """The census's records, each with its orders and quotes as exact fractions again."""
    recs = []
    with open(path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            r["all_orders"] = [[o[0], o[1], fr_of(o[2]), fr_of(o[3])] for o in r["all_orders"]]
            r["quotes"] = [(e, None if b is None else fr_of(b), None if a is None else fr_of(a))
                           for e, b, a in r["quotes"]]
            recs.append(r)
    return recs


# ---- the units and the reading (TZ-78 sections 1 and 4.6) ----------------------------------------------------------
# look_reading, t_tail and t_text are TZ-74's, research/tz74-pm0-maker.py's, character for character: TZ-74's file,
# loaded, would refuse Kalshi's host, so they are written again here, and the self-test asserts each equal to that
# file's own text in the primary checkout.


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


def t_text(m, s2, n, places=6):
    """A t for print, at `places` decimals, from an exact mean and variance: m sqrt(n / s^2). Every comparison is
    made exactly by look_reading. Pure."""
    if s2 == 0:
        return "inf" if m > 0 else "-inf" if m < 0 else "nan"
    c = k0.C60
    v = c.divide(k0.D(n * s2.denominator), k0.D(s2.numerator)).sqrt(c)
    t = c.multiply(k0.dec60(m), v)
    return format(t.quantize(k0.D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN, context=c), "f")


def source_of(text, name):
    """A top-level function's text in a file's text: from its def to the blank lines that end it. Pure."""
    i = text.index("\ndef %s(" % name) + 1
    return text[i:text.index("\n\n\n", i)]


def labels_of(frame_path):
    return {r["ticker"]: r["label"] for r in read_rows(frame_path)}


def day_fills(frame_path, census_path, days, variant=VARIANTS[0]):
    """Each day's fills under a variant - the rule's by default - with their money, from the census's orders and
    quotes and the frame's labels: {day: [(ticker, side, minute, ask, y)]}. Exact."""
    _name, min_order, a_lo, a_hi, wait_s = variant
    labels = labels_of(frame_path)
    out_ = {d: [] for d in days}
    for r in read_census(census_path):
        assert r["day"] in out_, "a row outside the days"
        fills = follow(r["all_orders"], r["quotes"], close_of(frame_path, r["ticker"]),
                       min_order, a_lo, a_hi, wait_s)
        for s in ("yes", "no"):
            v = fills[s]
            if v is not None:
                out_[r["day"]].append((r["ticker"], s, v[0], v[1], money(s, labels[r["ticker"]], v[1])))
    return out_


CLOSES = {}


def close_of(frame_path, ticker):
    """A row's close, read once from the frame file."""
    if frame_path not in CLOSES:
        CLOSES[frame_path] = {r["ticker"]: r["close_us"] for r in read_rows(frame_path)}
    return CLOSES[frame_path][ticker]


def unit_means(by_day, days):
    """The units - the days with at least MIN_FILLS fills - and their means. Pure."""
    ud = [d for d in days if len(by_day[d]) >= MIN_FILLS]
    return ud, [sum((f[4] for f in by_day[d]), Fr(0)) / len(by_day[d]) for d in ud]


def reading_of(by_day, days):
    """The reading over the unit means: UNDECIDABLE, the test not made, below MIN_UNITS units; else look_reading at
    T_CRIT of the units less one. Returns (reading, units, mean, s^2, df) - mean, s^2 and df None where no test."""
    ud, means = unit_means(by_day, days)
    if len(ud) < MIN_UNITS:
        return "UNDECIDABLE", ud, None, None, None
    df = len(ud) - 1
    assert df in T_CRIT, "BLOCKED: %d degrees of freedom outside the table" % df
    reading, m, s2 = look_reading(means, T_CRIT[df], DELTA)
    return reading, ud, m, s2, df


def variant_line(by_day, days):
    """A barred variant's figures: fills, units, the mean of the unit means and its t against 0, the pooled mean a
    fill, and its money a day at one contract a fill. Pure."""
    ud, means = unit_means(by_day, days)
    allf = [f for d in days for f in by_day[d]]
    doc = {"fills": len(allf), "units": len(ud), "won": sum(1 for f in allf if f[4] > 0)}
    if allf:
        doc["pooled_12"] = dec(sum((f[4] for f in allf), Fr(0)) / len(allf))
        doc["money_a_day_12"] = dec(sum((f[4] for f in allf), Fr(0)) / len(days))
        doc["cost_a_day_12"] = dec(sum((f[3] for f in allf), Fr(0)) / len(days))
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update({"mean_12": dec(m), "t": t_text(m, s2, len(ud)), "units_positive": sum(1 for x in means if x > 0)})
    return doc


def score_doc(frame_path, census_path, days):
    """The reading's document: each day's fills, money and whether it is a unit; the t over the unit means against 0
    and against DELTA, the critical t and the reading; barred, deciding nothing - the variants over their own units."""
    by_day = day_fills(frame_path, census_path, days)
    reading, ud, m, s2, df = reading_of(by_day, days)
    doc = {"days": len(days), "units": len(ud), "alpha": fr_text(ALPHA), "reading": reading,
           "by_day": {iso(d): {"fills": len(by_day[d]), "won": sum(1 for f in by_day[d] if f[4] > 0),
                               "money": fr_text(sum((f[4] for f in by_day[d]), Fr(0))),
                               "mean_12": dec(sum((f[4] for f in by_day[d]), Fr(0)) / len(by_day[d]))
                               if by_day[d] else None, "unit": d in ud,
                               "fills_list": [[f[0], f[1], f[2], fr_text(f[3]), fr_text(f[4])] for f in by_day[d]]}
                      for d in days}}
    if df is not None:
        means = [sum((f[4] for f in by_day[d]), Fr(0)) / len(by_day[d]) for d in ud]
        doc.update({"df": df, "t_crit": T_CRIT[df], "mean": fr_text(m), "mean_12": dec(m), "var": fr_text(s2),
                    "var_12": dec(s2), "t_earn": t_text(m, s2, len(ud)), "t_no_earn": t_text(m - DELTA, s2, len(ud)),
                    "units_positive": sum(1 for x in means if x > 0)})
    doc["barred"] = {v[0]: variant_line(day_fills(frame_path, census_path, days, v), days) for v in VARIANTS}
    return doc


# ---- the rehearsal: a day read already, under this file's rules, against the reference (TZ-78 section 4.1) ---------


def phase(days, lo, hi, root, live, label):
    """The frame and the census of `days` under `root`: the kept replies replayed and, where live, the network beside
    them. Returns their summaries."""
    os.makedirs(root, exist_ok=True)
    net = k0.Net() if live else None
    fpath, cpath = os.path.join(root, FRAME), os.path.join(root, CENSUS)
    t0 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_FRAME)), net)
    rows, reasons, pages, per_day = build_frame(days, lo, hi, src, fpath)
    out("%s frame: %d rows; others %s; %d pages, %d replayed, %d new, %.0f s; markets by day %s" % (
        label, rows, reasons, pages, src.kept, src.live, time.monotonic() - t0, per_day))
    t1 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_CENSUS)), net)
    sm = census(fpath, src, cpath)
    assert sm["rows"] == rows, "the census is not the frame's"
    out("%s census: %d rows, %d trades, %d block trades, %d orders, %d signals, %d fills; %d requests, %d replayed, "
        "%d new, %.0f s" % (label, sm["rows"], sm["trades"], sm["blocks"], sm["orders"], sm["signals"], sm["fills"],
                            src.i, src.kept, src.live, time.monotonic() - t1))
    if net is not None:
        out("%s retries %s, requests %s" % (label, dict(net.retries), dict(net.count)))
    return {"rows": rows, "reasons": reasons, "pages": pages, "requests": pages + src.i, "trades": sm["trades"],
            "blocks": sm["blocks"], "orders": sm["orders"], "signals": sm["signals"], "fills": sm["fills"],
            "digest": sm["digest"], "frame_sha256": sha256_file(fpath), "census_sha256": sm["sha256"],
            "per_day": sm["per_day"]}


def mode_rehearse():
    """2026-12-13, read already: its frame and census under this file's rules, every reply kept, and its figures - the
    frame's rows and other markets by reason, the requests, the census's trades, block trades, orders, signals and
    fills, the fills won, its label-free SHA-256 and the day's mean money a fill - written with the kept-reply files'
    SHA-256 to rehearsal/instrument.json, which agree compares with the reference's."""
    k0.floor_check()
    s = phase(REH_DAYS, REH_LIST[0], REH_LIST[1], REH, True, "rehearsal")
    by_day = day_fills(os.path.join(REH, FRAME), os.path.join(REH, CENSUS), REH_DAYS)
    f = by_day[REH_DAY]
    assert f, "BLOCKED: the rehearsal's day has no fill"
    mean = sum((x[4] for x in f), Fr(0)) / len(f)
    doc = {"figures": {"rows": s["rows"], "reasons": s["reasons"], "requests": s["requests"], "trades": s["trades"],
                       "blocks": s["blocks"], "orders": s["orders"], "signals": s["signals"], "fills": s["fills"],
                       "won": sum(1 for x in f if x[4] > 0), "digest": s["digest"], "day_mean": fr_text(mean)},
           "files": {name: sha256_file(os.path.join(REH, name))
                     for name in (RAW_FRAME, RAW_FRAME + ".idx", RAW_CENSUS, RAW_CENSUS + ".idx")}}
    for k in REH_FIGURES:
        out("rehearsal %-10s %s" % (k, doc["figures"][k]))
    out("rehearsal: the day's mean money a fill %s over %d fills (recorded)" % (dec(mean), len(f)))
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
        lines.append("G-REHEARSAL %-10s %s, the reference's %s: %s" % (k, a, b, "equal" if a == b else "DIFFERENT"))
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


PROBE_TICKER = "KXAAAGASCDLA-26DEC13-SD"
PROBES = (
    ("kalshi cutoff", KALSHI + "/historical/cutoff", ("market_settled_ts", "trades_created_ts")),
    ("kalshi series", series_url("KXAAAGASCDLA", REH_LIST[0], REH_LIST[1], None), ("markets", "cursor")),
    ("kalshi trades", trades_url(PROBE_TICKER, None), ("trades", "cursor")),
    ("kalshi candles", candles_url([PROBE_TICKER], REH_DAY, REH_DAY + 3600), ("markets",)),
)


def mode_probe():
    """G-PROBE: one live request per Kalshi endpoint the run reads, of 2026-12-13, read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed; the cutoff printed."""
    floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        body = net.get(url)
        doc = jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-14s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
        if name == "kalshi cutoff":
            out("kalshi historical cutoff: %s" % json.dumps({k: doc.get(k) for k in sorted(doc)}, sort_keys=True))
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: the frame over the seven days, every reply kept; resumes from its kept replies. Each day holds its 250
    markets or none, and at least MIN_UNITS days hold them."""
    clock_gate()
    floor_check()
    st = load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, FRAME)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME)), net)
    t0 = time.monotonic()
    rows, reasons, pages, per_day = build_frame(DAYS, LIST_MIN, LIST_MAX, src, fpath)
    out("kalshi frame: %d rows; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("kalshi markets by day: %s" % per_day)
    whole = sum(1 for v in per_day.values() if v == MARKETS_A_DAY)
    assert whole >= MIN_UNITS, "BLOCKED: G-FRAME: %d days hold their %d markets, below %d" % (whole, MARKETS_A_DAY,
                                                                                           MIN_UNITS)
    st["frame"] = {"rows": rows, "reasons": reasons, "pages": pages, "per_day": per_day,
                   "sha256": sha256_file(fpath), "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: %d rows; %d of the %d days hold their %d markets" % (rows, whole, len(DAYS), MARKETS_A_DAY))


def mode_census():
    """G-CENSUS: every row's orders and quotes and the rule's fills, every reply kept; resumes from its kept
    replies."""
    clock_gate()
    floor_check()
    st = load_state()
    fpath = os.path.join(RUN, FRAME)
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS)), net)
    t0 = time.monotonic()
    sm = census(fpath, src, os.path.join(RUN, CENSUS))
    out("kalshi census: %d rows, %d trades, %d block trades, %d orders, %d signals, %d fills; %d requests, %d "
        "replayed, %d new, %.0f s; retries %s" % (sm["rows"], sm["trades"], sm["blocks"], sm["orders"],
                                                 sm["signals"], sm["fills"], src.i, src.kept, src.live,
                                                 time.monotonic() - t0, dict(net.retries)))
    out("kalshi fills by day, label-free: %s" % sm["per_day"])
    st["census"] = {"rows": sm["rows"], "trades": sm["trades"], "orders": sm["orders"], "signals": sm["signals"],
                    "fills": sm["fills"], "sha256": sm["sha256"], "digest": sm["digest"], "requests": src.i,
                    "per_day": sm["per_day"], "at": utc(time.time())}
    save_state(st)
    out("G-CENSUS PASS: %d rows read over %d days" % (sm["rows"], sm["days"]))


def mode_recensus():
    """DETERMINISM: the frame and the census built again from the kept replies alone, no request, each file byte for
    byte the one frame and census wrote."""
    st = load_state()
    os.makedirs(RECENSUS, exist_ok=True)
    fb, cb = os.path.join(RECENSUS, FRAME), os.path.join(RECENSUS, CENSUS)
    build_frame(DAYS, LIST_MIN, LIST_MAX, k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME))), fb)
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
    rehearsal and the rebuild have passed, and this file's commit is on origin (TZ-78 section 2 item 8)."""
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


def mode_score():
    """GF0's gate: the day units, the two t's against the critical t and the reading, and the barred figures; written
    once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = score_doc(os.path.join(RUN, FRAME), os.path.join(RUN, CENSUS), DAYS)
    for d, u in doc["by_day"].items():
        out("day %s: %d fills, %d won, money %s at one contract a fill, mean %s%s" % (
            d, u["fills"], u["won"], dec(fr_of(u["money"]), 6), u["mean_12"], "" if u["unit"] else " - not a unit"))
    if doc.get("df") is not None:
        out("over %d units of %d days: mean of the unit means %s a contract, variance %s; t against 0 %s, against %s "
            "%s; critical t %s at %s, %d degrees of freedom; units above 0: %d" % (
                doc["units"], doc["days"], doc["mean_12"], doc["var_12"], doc["t_earn"], dec(DELTA, 2),
                doc["t_no_earn"], doc["t_crit"], doc["alpha"], doc["df"], doc["units_positive"]))
    else:
        out("%d units of %d days, below %d: the test is not made" % (doc["units"], doc["days"], MIN_UNITS))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("GF0, one look, following the informed orders in Kalshi's state gas markets by days: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the frame and the census gzipped, every kept reply - the run's and the
    rehearsal's - and the score as they are, and the rehearsal's two figure files. Pure."""
    return [("tz78-frame-kalshi.jsonl.gz", os.path.join(RUN, FRAME), "gzip"),
            ("tz78-census-kalshi.jsonl.gz", os.path.join(RUN, CENSUS), "gzip"),
            ("tz78-raw-frame-kalshi.jsonl.gz", os.path.join(RUN, RAW_FRAME), "link"),
            ("tz78-raw-census-kalshi.jsonl.gz", os.path.join(RUN, RAW_CENSUS), "link"),
            ("tz78-rehearsal-raw-frame-kalshi.jsonl.gz", os.path.join(REH, RAW_FRAME), "link"),
            ("tz78-rehearsal-raw-census-kalshi.jsonl.gz", os.path.join(REH, RAW_CENSUS), "link"),
            ("tz78-rehearsal-instrument.json", INSTRUMENT_FIGURES, "link"),
            ("tz78-rehearsal-reference.json", REFERENCE_FIGURES, "link"),
            ("tz78-score.json", os.path.join(RUN, "score.json"), "link")]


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
        out("asset %-44s %11d bytes sha256 %s" % (name, size, sha))
    doc = {"tag": TAG, "commit": commit, "repo": REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    notes = ("TZ-78 GF0's gate: following the informed orders in Kalshi's state gas markets, by days - the frame of "
             "the fifty KXAAAGASCD series' markets of the events dated 2026-12-14 to 2026-12-20, the census of their "
             "orders, quotes and the rule's fills and every venue reply they rest on, the score, and the rehearsal of "
             "2026-12-13 with both its figure files. Instrument research/tz78-gf0-gas-follow.py at %s, over "
             "research/tz56-k0-favourite.py. Every reply is one gzip member of one JSON line: url, bytes, sha256, "
             "body.\n" % commit)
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
W0 = G0 - 7 * DAY            # the synthetic world's day, 2026-12-07: two series, one day; never asked of the venue


def _m(series, tag, b, result="no", vol="30.00", status="finalized", mtype="binary", close=None, opened=None):
    t = "%s-%s-%s" % (series, tag, b)
    return {"ticker": t, "event_ticker": "%s-%s" % (series, tag), "market_type": mtype, "status": status,
            "result": result, "volume_fp": vol, "open_time": iso(opened if opened is not None else W0 - 11 * 3600),
            "close_time": iso(close if close is not None else W0 + 8 * 3600 + 600)}


def _t(i, ticker, at_us, side, yes, count="1.00", block=False):
    """A trade at instant at_us, in microseconds; its yes price as Kalshi writes it."""
    return {"trade_id": "t%d" % i, "ticker": ticker, "taker_side": side, "yes_price_dollars": yes,
            "no_price_dollars": format(k0.D(1) - k0.D(yes), "f"), "count_fp": count, "is_block_trade": block,
            "created_time": "%s.%06dZ" % (time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(at_us // US)),
                                          at_us % US)}


def _c(e, bid, ask):
    return {"end_period_ts": e, "yes_bid": {"close_dollars": bid}, "yes_ask": {"close_dollars": ask}}


def synthetic_world():
    """GF0's synthetic replies over one day and two series: every reason of the frame met, the day's 250 markets,
    every branch of the rule met - an order too small, one priced out of its band, a block trade, an ask above the
    signal's price then below it, asks out of their band, a quote missing its ask, the next signal cutting a window and
    opening its own, a window cut by the close - and two pages of trades, two of a listing and twelve spans of
    quotes. Returns (replies, days, the listing's window)."""
    P = {}
    b = lambda o: json.dumps(o).encode("utf-8")
    tag = day_tag(W0)
    days = (W0,)
    s1, s2 = SERIES[0], SERIES[1]
    lo, hi = W0, W0 + DAY
    first = [_m(s1, tag, "LD", "yes"), _m(s1, tag, "SD"), _m(s1, tag, "MC", vol="0.00"),
             _m(s1, tag, "SI", "no", vol="0.00"), _m(s1, tag, "LI", vol="0.00"),
             _m(s1, day_tag(W0 - DAY), "LD")]
    P[series_url(s1, lo, hi, None)] = b({"markets": first[:3], "cursor": "c2"})
    P[series_url(s1, lo, hi, "c2")] = b({"markets": first[3:], "cursor": ""})
    P[series_url(s2, lo, hi, None)] = b({"markets": [_m(s2, tag, "LD", "no", status="determined"),
                                                     _m(s2, tag, "SD", "no"), _m(s2, tag, "MC", mtype="scalar"),
                                                     _m(s2, tag, "SI", result="void"), _m(s2, tag, "LI")],
                                        "cursor": None})
    for s in SERIES[2:]:
        P[series_url(s, lo, hi, None)] = b({"markets": [_m(s, tag, x, vol="0.00") for x in BINS], "cursor": ""})
    t0 = W0 - 6 * 3600       # 18:00 UTC the day before
    cl = W0 + 8 * 3600 + 600
    tl, ts, tS, tL = ("%s-%s-%s" % x for x in ((s1, tag, "LD"), (s1, tag, "SD"), (s2, tag, "SD"), (s2, tag, "LI")))
    # s1 LD, yes won: one order of 12 yes - 5 at 0.59 and 7 at 0.607 of one instant, 0.2500 s past t0, average
    # 7199/12000 - its signal; asks of yes 0.65 at +2 min and 0.59 at +5 min - the fill at 0.59, below the average.
    # An order of 9 no at 0.30 is no signal; a block trade of 50 is out. Its trades end on an empty second page.
    P[trades_url(tl, None)] = b({"trades": [_t(1, tl, t0 * US + 250000, "yes", "0.5900", "5.00"),
                                            _t(2, tl, t0 * US + 250000, "yes", "0.6070", "7.00"),
                                            _t(3, tl, (t0 + 100) * US, "no", "0.7000", "9.00"),
                                            _t(4, tl, (t0 + 200) * US, "yes", "0.6100", "50.00", block=True)],
                                 "cursor": "p2"})
    P[trades_url(tl, "p2")] = b({"trades": [], "cursor": ""})
    # s1 SD, no won: a signal of 25 no at 0.97; asks of no 0.98 and 0.97 - above A_HI - no fill in its window, which
    # ends at +30 min; a second signal of 10 no at 0.55 at +40 min; asks of no 0.60, then a quote with no ask, then
    # 0.55 at +51 min - its fill
    P[trades_url(ts, None)] = b({"trades": [_t(5, ts, t0 * US, "no", "0.0300", "25.00"),
                                            _t(6, ts, (t0 + 2400) * US, "no", "0.4500", "10.00")], "cursor": ""})
    # s2 SD, no won: a yes signal of 10 at 0.80 at t0 meets an ask of 0.82 until the next yes signal, 30 at 0.85 at
    # +10 min, cuts its window; the ask 0.84 at +12 min fills the second - and loses
    P[trades_url(tS, None)] = b({"trades": [_t(7, tS, t0 * US, "yes", "0.8000", "10.00"),
                                            _t(8, tS, (t0 + 600) * US, "yes", "0.8500", "30.00")], "cursor": ""})
    # s2 LI, no won: a yes signal of 40 at 0.70 100 s before the close - its first minute past the close, no fill; a
    # no order of 20 at 0.02 - out of its band
    P[trades_url(tL, None)] = b({"trades": [_t(9, tL, (cl - 100) * US, "yes", "0.7000", "40.00"),
                                            _t(10, tL, t0 * US, "no", "0.9800", "20.00")], "cursor": ""})
    tickers = sorted([tl, ts, tS, tL])
    cand = {tl: [_c(t0 + 120, "0.5500", "0.6500"), _c(t0 + 300, "0.5500", "0.5900")],
            ts: [_c(t0 + 180, "0.0200", "0.0400"), _c(t0 + 240, "0.0300", "0.0400"), _c(t0 + 2700, "0.4000", "0.5000"),
                 _c(t0 + 3000, "0.4500", None), _c(t0 + 3060, "0.4500", "0.5000")],
            tS: [_c(t0 + 60, "0.7800", "0.8200"), _c(t0 + 720, "0.8000", "0.8400")],
            tL: [_c(cl - 120, "0.6000", "0.6500")]}
    a = W0 - 11 * 3600
    while a < cl:
        bb = min(a + SPAN_S, cl)
        got = []
        for t in tickers:
            before = [c for c in cand[t] if c["end_period_ts"] <= a]
            got.append({"market_ticker": t, "candlesticks": before[-1:] + [c for c in cand[t]
                                                                          if a < c["end_period_ts"] <= bb]})
        P[candles_url(tickers, a, bb)] = b({"markets": got})
        a = bb
    return P, days, lo, hi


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
        with k0_floors():
            k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       (k0.DISK_FLOOR, k0.DISK_GATE) == (DISK_FLOOR, DISK_GATE),
       "TZ-56a's 67 checks on this host, its tree removed, this TZ's floors again")
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok(all(getattr(k0, k) == v for k, v in K0_SET.items()) and
       (k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG,
        k0.BRANCH) == (WORK, WT, STATE, RUN, REH, RECENSUS, RELEASE_SET, VERIFY_FILE, TAG, BRANCH),
       "TZ-56a's paths and identity are this TZ's")
    ok(k0.HEADERS == HEADERS and HEADERS["User-Agent"] == "btc-5m-twap-tz78" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 101, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       DISK_FLOOR == 2000000000 + 2361691000 and DISK_GATE - DISK_FLOOR == 1300000000 ==
       K0_FLOORS[1] - K0_FLOORS[0], "the floors: the host's and a day of the consumer's, and the bound")
    # the instants, the days, the series
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(G0 == e(2026, 12, 14) and len(DAYS) == 7 and DAYS[-1] == e(2026, 12, 20) and
       all(y - x == DAY for x, y in zip(DAYS, DAYS[1:])) and (LIST_MIN, LIST_MAX) == (G0, e(2026, 12, 22)) and
       NOT_BEFORE == e(2026, 12, 21), "the seven days, the listing's window and the waiting instant")
    ok([day_tag(d) for d in DAYS] == ["26DEC%d" % i for i in range(14, 21)] and day_tag(e(2027, 1, 5)) == "27JAN05" and
       REH_DAY == e(2026, 12, 13) and day_tag(REH_DAY) == "26DEC13" and REH_DAY not in DAYS and
       REH_LIST == (REH_DAY, G0), "the tags as Kalshi writes them, the rehearsal's day before the set")
    ok(len(STATES) == 50 == len(set(STATES)) and SERIES[0] == "KXAAAGASCDAK" and SERIES[-1] == "KXAAAGASCDWY" and
       list(STATES) == sorted(STATES) and MARKETS_A_DAY == 250 and BINS == ("LD", "SD", "MC", "SI", "LI"),
       "fifty states, five bins, 250 markets a day")
    # the rule's constants and the critical t's
    ok((MIN_ORDER, P_LO, P_HI, A_LO, A_HI, DELAY_S, WAIT_S, FEE) ==
       (Fr(10), Fr(3, 100), Fr(97, 100), Fr(1, 2), Fr(95, 100), 120, 1800, Fr(7, 100)), "the rule's constants")
    ok(sorted(T_CRIT) == [MIN_UNITS - 1, MIN_UNITS, len(DAYS) - 1] and ALPHA == Fr(1, 400) and DELTA == Fr(1, 100) and
       Fr(T_CRIT[4]) > Fr(T_CRIT[5]) > Fr(T_CRIT[6]) and (MIN_FILLS, MIN_UNITS) == (5, 5),
       "the critical t's for 5 to 7 units, falling as the units grow")
    ok(all(abs(t_tail(float(Fr(T_CRIT[nu])), nu) * 400 - 1) < 1e-9 for nu in T_CRIT),
       "each critical t's tail is 1/400 by the incomplete beta")
    # the policy
    ok(all(policy(m, "urllib.Request", (KALSHI + "/markets",)) is None for m in ("probe", "rehearse", "frame",
                                                                                  "census")) and
       all(policy(m, "urllib.Request", (KALSHI + "/markets",)) is not None for m in ("agree", "recensus", "score",
                                                                                      "pack", "selftest", "verify")) and
       policy("frame", "urllib.Request", ("https://gamma-api.polymarket.com/x",)) is not None and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       policy("census", "urllib.Request", ("https://github.com/x",)) is not None, "requests by mode")
    ok(policy("census", "open", ("/var/lib/btc-rewardbook/x", "r", 0)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz75-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(MODES) == sorted(K0_MODE) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts) and
       k0.policy("frame", "open", (WORK + "/run/x", "wb", 0), WORK) is None,
       "TZ-56a's policy gives each mode its requests and this TZ's tree")
    # the frame's rule on literal documents
    tag = day_tag(W0)
    s = SERIES[0]
    g = lambda **kw: gas_class(k0.jloads(json.dumps(dict(_m(s, tag, "SD"), **kw)).encode("utf-8")), s, (W0,))
    row, why, d = g()
    ok(why is None and d == W0 and row["ticker"] == "%s-%s-SD" % (s, tag) and row["state"] == "AK" and
       row["bin"] == "SD" and row["label"] == "no" and row["close_us"] == (W0 + 8 * 3600 + 600) * US and
       row["open_us"] == (W0 - 11 * 3600) * US, "a row: its day, state, bin, label, opening and close")
    ok(g(ticker="%s-%s-SD" % (SERIES[1], tag))[1:] == ("outside", None) and
       g(ticker="%s-%s-SD" % (s, day_tag(W0 + DAY)))[1:] == ("outside", None) and
       g(ticker="%s-%s-XX" % (s, tag))[1:] == ("shape", W0) and g(event_ticker="x")[1:] == ("shape", W0) and
       g(market_type="scalar")[1:] == ("type", W0) and g(status="determined")[1:] == ("status", W0) and
       g(result="")[1:] == ("result", W0) and g(volume_fp="0.00")[1:] == ("volume", W0),
       "every reason, in order, the day where the ticker names one")
    # the orders, the signals, the quotes, the rule
    tk = "%s-%s-SD" % (s, tag)
    tr = [_t(1, tk, W0 * US + 250000, "yes", "0.5900", "5.00"), _t(9, tk, W0 * US + 250000, "yes", "0.6070", "7.00"),
          _t(2, tk, W0 * US, "no", "0.7000", "9.00"), _t(3, tk, (W0 + 5) * US, "yes", "0.6100", "50.00", block=True)]
    orders, n, blocks = orders_of(tr, tk)
    ok(n == 4 and blocks == 1 and orders == [[W0 * US, "no", Fr(9), Fr(3, 10)],
                                             [W0 * US + 250000, "yes", Fr(12), Fr(7199, 12000)]],
       "orders: one instant and side summed, its price on its side, exact; a block trade counted out")
    ok(signals_of([[1, "yes", Fr(10), Fr(3, 100)], [2, "no", Fr(10), Fr(97, 100)], [3, "yes", Fr(999, 100), Fr(1, 2)],
                   [4, "no", Fr(10), Fr(2, 100)], [5, "yes", Fr(10), Fr(98, 100)]]) ==
       [[1, "yes", Fr(10), Fr(3, 100)], [2, "no", Fr(10), Fr(97, 100)]], "signals: 10 or more, priced 0.03 to 0.97")
    bad = [dict(tr[0], ticker="x"), dict(tr[0], taker_side="buy"), dict(tr[0], no_price_dollars="0.5000"),
           dict(tr[0], count_fp="0.00")]
    refused = 0
    for x in bad:
        try:
            orders_of([x], tk)
        except AssertionError:
            refused += 1
    try:
        orders_of([tr[0], tr[0]], tk)
    except AssertionError:
        refused += 1
    ok(refused == 5, "another market's trade, a side, prices off a dollar, no contracts and a trade twice refused")
    q = [(W0 + 60, Fr(55, 100), Fr(65, 100)), (W0 + 300, None, Fr(6, 10)), (W0 + 360, Fr(1, 2), Fr(6, 10))]
    qs = quote_index(q)
    keys = [x[0] for x in qs]
    ok(qs == [q[0], q[2]] and standing(qs, keys, W0 + 59) is None and standing(qs, keys, W0 + 60) == q[0] and
       standing(qs, keys, W0 + 359) == q[0] and standing(qs, keys, W0 + 360) == q[2] and
       ask_of(q[2], "yes") == Fr(6, 10) and ask_of(q[2], "no") == Fr(1, 2), "the quote standing, a side's ask")
    sig = [[W0 * US + 1, "yes", Fr(12), Fr(6, 10)]]
    ok(follow(sig, [(W0 + 120, Fr(5, 10), Fr(61, 100)), (W0 + 240, Fr(5, 10), Fr(6, 10))], (W0 + 3600) * US) ==
       {"yes": [W0 + 240, Fr(6, 10), W0 * US + 1, Fr(6, 10)], "no": None} and
       follow(sig, [(W0 + 60, Fr(5, 10), Fr(6, 10))], (W0 + 3600) * US)["yes"][0] == W0 + 180,
       "the first minute 120 s after the order: an instant past W0 starts at W0 + 180; the ask at the price fills")
    ok(follow(sig, [(W0 + 120, Fr(4, 10), Fr(6, 10))], (W0 + 179) * US)["yes"] is None and
       follow(sig, [(W0 + 120, Fr(4, 10), Fr(6, 10))], (W0 + 180) * US)["yes"] is not None and
       follow(sig, [(W0 + 120, Fr(4, 10), Fr(6, 10))], (W0 + 3600) * US, wait_s=178)["yes"] is None and
       follow(sig, [(W0 + 1860, Fr(4, 10), Fr(6, 10))], (W0 + 3600) * US)["yes"] is None and
       follow(sig, [(W0 + 1800, Fr(4, 10), Fr(6, 10))], (W0 + 3600) * US)["yes"] == [W0 + 1800, Fr(6, 10),
                                                                                    W0 * US + 1, Fr(6, 10)],
       "the window: closed by the close, by wait_s; its last minute 1,800 s after the order, inclusive")
    ok(follow([[W0 * US, "no", Fr(10), Fr(96, 100)]], [(W0 + 120, Fr(4, 100), Fr(6, 100))], (W0 + 3600) * US)["no"]
       is None and follow([[W0 * US, "no", Fr(10), Fr(96, 100)]], [(W0 + 120, Fr(5, 100), Fr(6, 100))],
                          (W0 + 3600) * US)["no"] == [W0 + 120, Fr(95, 100), W0 * US, Fr(96, 100)] and
       follow([[W0 * US, "yes", Fr(10), Fr(1, 2)]], [(W0 + 120, Fr(4, 10), Fr(49, 100))], (W0 + 3600) * US)["yes"]
       is None, "the ask's band, [0.50, 0.95] on the side's own ask")
    two = [[W0 * US, "yes", Fr(10), Fr(8, 10)], [(W0 + 600) * US, "yes", Fr(30), Fr(85, 100)]]
    ok(follow(two, [(W0 + 60, Fr(78, 100), Fr(82, 100)), (W0 + 720, Fr(8, 10), Fr(84, 100))], (W0 + 9000) * US)["yes"]
       == [W0 + 720, Fr(84, 100), (W0 + 600) * US, Fr(85, 100)] and
       follow(two[:1], [(W0 + 60, Fr(78, 100), Fr(82, 100)), (W0 + 300, Fr(78, 100), Fr(80, 100))],
              (W0 + 9000) * US)["yes"][0] == W0 + 300, "the next signal ends a window and opens its own")
    ok(money("yes", "yes", Fr(6, 10)) == Fr(4, 10) - Fr(7, 100) * Fr(6, 10) * Fr(4, 10) and
       money("no", "yes", Fr(9, 10)) == -Fr(9, 10) - Fr(7, 100) * Fr(9, 10) * Fr(1, 10), "the money and the fee")
    # the reading on literals, and its three functions TZ-74's own, character for character
    lits = [([Fr(i, 100) for i in (12, 15, 9, 11, 14)], T_CRIT[4]),
            ([Fr(i, 100) for i in (5, -3, 4, 6, -2, 8)], T_CRIT[5]),
            ([Fr(i, 1000) for i in (-30, -28, -35, -31, -29, -33, -30)], T_CRIT[6]),
            ([Fr(i, 1000) for i in (5, 4, 6, 5, 3, 7, 5)], T_CRIT[6])]
    ok([look_reading(m, c)[0] for m, c in lits] == ["EARN", "UNDECIDABLE", "NO EARN", "EARN"] and
       look_reading(lits[0][0], T_CRIT[4])[1:] == (Fr(61, 500), Fr(57, 100000)) and
       look_reading(lits[3][0], T_CRIT[6], Fr(0))[0] == "EARN",
       "the reading on literals: EARN, UNDECIDABLE, NO EARN, and EARN first where both tails hold")
    with open(os.path.join(HERE, PYFILE), encoding="utf-8") as fh:
        mine = fh.read()
    with open(os.path.join(PRIMARY, "research", "tz74-pm0-maker.py"), "rb") as fh:
        raw74 = fh.read()
    t74 = raw74.decode("utf-8")
    ok(hashlib.sha256(raw74).hexdigest() == "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7" and
       all(source_of(mine, f) == source_of(t74, f) for f in ("look_reading", "t_tail", "t_text")),
       "look_reading, t_tail and t_text equal to TZ-74's file's, character for character, at its SHA-256")
    # the frame and the census on the synthetic world; the units
    k0.MODE[0] = "selftest"
    world, days, lo, hi = synthetic_world()
    root = os.path.join(ST_ROOT, "world")
    fake = k0.FakeNet(world)
    rows, reasons, pages, per_day = build_frame(days, lo, hi, k0.Source(k0.Sink(root + "-rf.gz"), fake),
                                                root + "-frame.jsonl")
    ok((rows, pages) == (4, 51) and reasons == {"outside": 1, "result": 1, "status": 1, "type": 1, "volume": 243} and
       per_day == {iso(W0): 250}, "the world's frame: four rows, every other market by reason, the day's 250")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    recs = read_census(root + "-census.jsonl")
    tl, ts, tS, tL = ["%s-%s-%s" % x for x in ((SERIES[0], tag, "LD"), (SERIES[0], tag, "SD"), (SERIES[1], tag, "SD"),
                                                (SERIES[1], tag, "LI"))]
    f = {r["ticker"]: r["fills"] for r in recs}
    t0 = W0 - 6 * 3600
    ok([r["ticker"] for r in recs] == sorted([tl, ts, tS, tL]) and
       f[tl] == {"yes": [t0 + 300, "59/100", t0 * US + 250000, "7199/12000"], "no": None} and
       f[ts] == {"yes": None, "no": [t0 + 3060, "11/20", (t0 + 2400) * US, "11/20"]} and
       f[tS] == {"yes": [t0 + 720, "21/25", (t0 + 600) * US, "17/20"], "no": None} and
       f[tL] == {"yes": None, "no": None},
       "the census's fills: below the signal's price; a band refused, a quote with no ask, then a second signal; a "
       "window cut by the next signal; a window cut by the close; an order out of its band")
    ok((sm["rows"], sm["trades"], sm["blocks"], sm["orders"], sm["signals"], sm["fills"]) == (4, 10, 1, 8, 6, 3) and
       sm["per_day"] == {iso(W0): 3} and sm["requests"] == 5 + len([u for u in world if "candlesticks" in u]),
       "the census's summary: trades, block trades, orders, signals, fills and requests")
    ok(sm["digest"] == hashlib.sha256(b"".join(census_line(r) for r in
                                               (json.loads(x) for x in open(root + "-census.jsonl", "rb")))).hexdigest(),
       "the census's digest")
    tick = iter(range(0, 10 ** 9, 3600))
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                   clock=lambda: next(tick), days_n=2)
    tick = iter(range(0, 10 ** 9, 3601))
    try:
        census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census2.jsonl",
               clock=lambda: next(tick), days_n=2)
        ok(False, "a census projected past its bound")
    except AssertionError as exc:
        ok("projected at" in str(exc) and again["digest"] == sm["digest"] and CENSUS_MAX_S == 7200,
           "the fail-fast: 7,200 s for two days from one, 7,202 s refused; the same bytes replayed from the kept "
           "replies")
    by_day = day_fills(root + "-frame.jsonl", root + "-census.jsonl", days)
    ys = sorted((x[0], x[1], x[4]) for x in by_day[W0])
    ok(ys == sorted([(tl, "yes", money("yes", "yes", Fr(59, 100))), (ts, "no", money("no", "no", Fr(11, 20))),
                     (tS, "yes", money("yes", "no", Fr(21, 25)))]) and sum(1 for y in ys if y[2] > 0) == 2,
       "the fills' money with the frame's labels: two won, one lost")
    ok(unit_means(by_day, days)[0] == [] and reading_of(by_day, days)[:3] == ("UNDECIDABLE", [], None),
       "three fills are no unit; no unit, no test")
    many = {d: [("t", "yes", 0, Fr(1, 2), Fr(10 + i, 100))] * 5 for i, d in enumerate(DAYS)}
    r, ud, m, s2, df = reading_of(many, DAYS)
    ok(r == "EARN" and len(ud) == 7 and df == 6 and m == Fr(13, 100), "seven units of five fills, EARN")
    few = dict(many)
    for d in DAYS[:3]:
        few[d] = few[d][:4]
    ok(reading_of(few, DAYS)[0] == "UNDECIDABLE" and len(reading_of(few, DAYS)[1]) == 4,
       "four units: UNDECIDABLE, the test not made")
    ok(census_line({"day": 1, "ticker": "k", "trades": 3, "blocks": 1, "orders": 2, "quotes": [1, 2], "pages": 1,
                    "signals": [[7, "yes", "12/1", "3/5"]], "fills": {"yes": [60, "3/5", 7, "3/5"], "no": None}}) ==
       b"1|k|3|1|2|2|1|7:yes:12/1:3/5|yes:60:3/5,no:-\n", "the census digest's line, field by field")
    ok(agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}})[0] == len(REH_FIGURES) and
       agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": dict({k: 1 for k in REH_FIGURES}, fills=2)})[0] ==
       len(REH_FIGURES) - 1, "the agreement finds a figure apart")
    plan = release_plan()
    ok(len(plan) == 9 and len({p[0] for p in plan}) == 9 and all(p[0].startswith("tz78-") for p in plan) and
       all(k0._under(p[1], WORK) for p in plan), "the Release's nine assets")
    ok(k0.number_reading(["CryptoTZ/TZ-78-gf0-gas-follow.md", "CryptoTZ/TZ-77-km1-v4.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-78-gf0-gas-follow.md", "CryptoTZ/TZ-78-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-78-gf0-gas-follow.md", "CryptoReports/TZ-78-x-report.md"], OWN_TZ)[0],
       "the number")
    ok([v[0] for v in VARIANTS] == ["rule", "wait_600", "wait_3600", "orders_25", "ask_005_095", "ask_050_090"] and
       VARIANTS[0] == ("rule", MIN_ORDER, A_LO, A_HI, WAIT_S) and len(REH_FIGURES) == 11, "the variants and figures")
    shutil.rmtree(ST_ROOT)
    for p in (root + "-rf.gz", root + "-rc.gz"):
        ok(not os.path.exists(p), "the self-test's tree removed: %s" % p)
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))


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


# ---- main ---------------------------------------------------------------------------------------------------------


def main(argv):
    if not argv:
        sys.exit("usage: %s MODE [ARG...]" % PYFILE)
    mode, rest = argv[0], argv[1:]
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode in MODES, "unknown mode %r" % (argv,)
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
        sys.stderr.write("tz78: %s\n" % exc)
        sys.exit(1)
