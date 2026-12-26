#!/usr/bin/env python3
"""TZ-90b - SE0's gate: in Polymarket's daily markets on single stocks, does buying the side whose displayed ask stands
seven cents or more under the chance that the stock's own public price gives it, held to settlement, earn after the taker's
fee? One look over twenty-three dates of 2026-04-14 to 2026-06-16 whose quotes no one had read when this file was
committed. The quotes are a public archive's record of every change of every book, placed by the venue's own time, and an
ask is none where the archive broke off after it; the stock's price is Binance's perpetual's, minute by minute.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-90b
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    library         DuckDB's wheel by its SHA-256, unpacked in the work tree: the archive's files are Parquet
    selftest        this file's checks; no request
    rehearse        two dates read already, from the sources, against the figures of the Architect's own program (G-REHEARSAL)
    frame census    the set's markets; then the archive's hours and the rule's purchases, free of results (G-FRAME, G-CENSUS)
    recensus        both again from what the run kept, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests, anonymously: files.pythonhosted.org in library; gamma-api.polymarket.com, data.binance.vision and
dl.pendulumflow.com in rehearse, frame and census; GitHub's in verify; git against origin. It writes under /root/tz90b-work/
and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held. Exit 1: one failed, and its
message names it.

Its fingerprint, number, scratch, verify and reclaim modes, its kept replies and its guards are those of the committed
research/tz88-te0-truev.py and the two files under it, loaded by SHA-256 and executed as they stand.
Written for CryptoTZ/TZ-90b-se0-stocks-past.md, which corrects TZ-90 and TZ-90a; the TZ is the specification.
"""

import bisect
import collections
import gzip
import hashlib
import heapq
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
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz90b: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz90b-se0-stocks.py"
TE0 = ("tz88-te0-truev.py", "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0")
WORK = "/root/tz90b-work"


def load():
    """TZ-88's committed instrument, executed from the very bytes whose SHA-256 is asserted; it loads TZ-78's the same way."""
    path = os.path.join(HERE, TE0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == TE0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, TE0[1])
    mod = types.ModuleType("tz88")
    mod.__file__ = path
    sys.modules["tz88"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t = load()
g, k0, out, was, DAY = t.g, t.k0, t.out, t.WORK, t.DAY

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

t.ANCHOR = "SE0's gate waits for TZ-90b"     # the words of the map in force that say this TZ has not run
# the set: the exchange's sessions on even dates while the archive holds the stocks' markets; the odd ones found the rule
SET = tuple(t.dates_of("APR 14 16 20 22 24 28 30 MAY 4 6 8 12 14 18 20 22 26 28 JUN 2 4 8 10 12 16"))
REH = tuple(t.dates_of("APR 27 JUN 5"))      # read already (map section 5): a whole day of the archive's, and its most broken
_shut = t.dates_of("APR 3 MAY 25")           # the exchange's holidays between the first session read and the last
SESSIONS = tuple(d for d in range(t.dates_of("MAR 16")[0], max(SET) + 1, DAY)
                 if time.gmtime(d).tm_wday < 5 and d not in _shut)
HELD = 300                   # candles a session holds at least; a minute with none takes the close before it
OPEN_M, MINUTES = 13 * 60 + 30, 390          # 09:30 in New York in summer time, UTC, in minutes of the day; a session's
HOURS = tuple(range(14, 20))                 # the archive's hours a date is read from, UTC: the rule's first look is 14:30
MONTHS = ("03", "04", "05", "06")
# the series: Gamma's id, its slug, the stock; the "up or down" ones first, then the "close above" ones
SERIES = tuple((n, s, y) for n, s, y in (x.split(":") for x in (
    "10375:tsla-daily-up-down:TSLA 10374:nvda-daily-up-down:NVDA 10380:aapl-daily-up-down:AAPL 10379:msft-daily-up-down:MSFT "
    "10377:googl-daily-up-down:GOOGL 10376:meta-daily-up-down:META 10378:amzn-daily-up-down:AMZN "
    "10944:hood-daily-up-or-down:HOOD 10943:coin-daily-up-or-down:COIN 10391:pltr-daily-up-or-down:PLTR "
    "11304:ewy-daily-up-or-down:EWY 11812:mu-daily-up-or-down:MU 10393:rklb-daily-up-or-down:RKLB "
    "10390:nflx-daily-up-or-down:NFLX 10946:aapl-multi-strikes-weekly:AAPL 10948:amzn-multi-strikes-weekly:AMZN "
    "10949:googl-multi-strikes-weekly:GOOGL 10497:meta-multi-strikes-weekly:META 10947:msft-multi-strikes-weekly:MSFT "
    "10953:nvda-multi-strikes-weekly:NVDA 10952:tsla-multi-strikes-weekly:TSLA 10495:amazon-multi-strikes-weekly:AMZN "
    "10493:apple-multi-strikes-weekly:AAPL 10496:google-multi-strikes-weekly:GOOGL 11809:micron-multi-strikes-weekly:MU "
    "10494:microsoft-multi-strikes-weekly:MSFT 10500:netflix-multi-strikes-weekly:NFLX "
    "10499:nvidia-multi-strikes-weekly:NVDA 10501:palantir-multi-strikes-weekly:PLTR "
    "10498:tesla-multi-strikes-weekly:TSLA").split()))
STOCKS = tuple(sorted({y for _n, _s, y in SERIES}))
GAMMA, BINANCE, ARCHIVE, PYPI = ("gamma-api.polymarket.com", "data.binance.vision", "dl.pendulumflow.com",
                                 "files.pythonhosted.org")
WHEEL = ("https://%s/packages/0d/3e/da0560077b09e964a42c9e4ec735610aaf24e8f010aa46d33c3ef62760e1/duckdb-2.0.1-cp312-abi3-"
         "manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl" % PYPI, 24944619,
         "39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647", "2.0.1")
PAGE = 25                    # events a page of Gamma's
# the chance of the close, fitted on Binance's minutes of the sessions before 2026-04-14 and on no price of the venue:
SEASON = (3.938, 1.826, 1.346, 0.977, 0.759, 0.66, 0.614, 0.505, 0.496, 0.444, 0.384, 0.508, 0.544)   # a half hour's share
W_PAST, W_TODAY, W_NOW = 0.53, 0.29, 0.14    # of the variance to come: the last ten sessions', today's, the last half hour's
SCALE, CAP, FLOOR2 = 0.8, 0.00018, 0.0008 ** 2       # Student's t's scale; a minute's variance at most; the least that is left
PAST, PAST_MIN = 10, 3
BASIS = 1.0005               # a strike in the perpetual's own terms
# the rule: prices in ten-thousandths, sizes in millionths of a share, minutes of the session from 0
EDGE, LOW, HIGH = 0.07, 500, 9500
FEE = Fr(1, 20)              # the taker's coefficient of the venue's finance markets
FIRST, LAST = 59, 379        # the minutes looked at: an hour after the open to ten minutes before the close
MIN_SIZE = 5000000
STALE_M, STAND_MS = 5, 3000
BREAK_MS = 5000              # with no change of any of a date's markets for so long the archive had broken off
MEMORY = (64, 96, 128)       # megabytes DuckDB may hold, the next where a file needs it
VARIANTS = (("the rule", {}),                          # over the same dates; the others decide nothing
            ("an edge of 0.05", {"edge": 0.05}),
            ("an edge of 0.09", {"edge": 0.09}),
            ("a minute late", {"late": 1}),
            ("whether or not the ask stands", {"still": False}),
            ("from 09:45 to 15:55", {"first": 15, "last": 384}))
MIN_DATES = 12               # dates with a purchase: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/80 for 12 to 23 dates, their degrees of freedom one less; the tails at most 1/80
T_CRIT = dict(enumerate("2.593092683 2.560032960 2.532637815 2.509569412 2.489879704 2.472878323 2.458050721 2.445005617 "
                        "2.433440212 2.423116540 2.413845017 2.405472747".split(), 12))
CENT, PAPER = Fr(1, 100), Fr(2, 100)
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "NO EARN": "THE ROUTE CLOSES",
             "PAPER": "A PAPER RUN ON TODAY'S BOOKS COMES NEXT", "UNDECIDABLE": "THE ROUTE CLOSES"}
PROJECT_FILES, CENSUS_MAX_S = 12, 14400      # census's fail-fast: its time for all the hours, projected after its first dozen
# the rehearsal's figures by the Architect's own program, none of this file's functions in it (TZ-90b section 1.5)
FIGURES = ("markets", "states", "looks", "purchases", "won", "money")
EXPECTED = (227, 112756, 87644, 26, 24, "26306281/5000000")
LIB, CLOSES, TMP = WORK + "/lib", WORK + "/closes.jsonl.gz", WORK + "/hour.parquet"

# ---- TZ-88's instrument and the two under it, pointed at this TZ -----------------------------------------------------


def moved(value):
    """A path of TZ-88's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


SOURCES = (GAMMA, BINANCE, ARCHIVE)
OURS = {"UA": "btc-5m-twap-tz90b", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz90b"}), "NUMBER": "TZ-90b-",
        "OWN_TZ": "CryptoTZ/TZ-90b-se0-stocks-past.md", "BRANCH": "tz-90b-se0-stocks-past", "TAG": "tz-90b-se0-inputs",
        "MAP_REVISION": "2026-12-26-b", "MAP_ROWS": t.THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "DAYS": SET, "NOT_BEFORE": 0,
        "MIN_FILLS": 1, "NET": {**g.NET, "library": (PYPI,), "rehearse": SOURCES, "frame": SOURCES, "census": SOURCES},
        "Net": t.THEIRS["Net"], "HOSTS": SOURCES + (PYPI,)}


# ---- the sources ------------------------------------------------------------------------------------------------------


def grab(url, dest, tries=6, sleep=time.sleep):
    """A file of a public archive, whole, onto the disk: (its bytes, its SHA-256), or None where the archive says 404."""
    for n in range(1, tries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": OURS["UA"]}), timeout=120) as r:
                want, h, got = r.headers.get("Content-Length"), hashlib.sha256(), 0
                assert want is not None and k0.free_bytes() - int(want) >= k0.DISK_FLOOR, \
                    "BLOCKED: %s bytes to write at %s, %d free, the floor %d" % (want, url, k0.free_bytes(), k0.DISK_FLOOR)
                with open(dest, "wb") as fh:
                    for chunk in iter(lambda: r.read(1 << 20), b""):
                        fh.write(chunk)
                        h.update(chunk)
                        got += len(chunk)
            if got == int(want):
                return got, h.hexdigest()
            why = "%d bytes of %s" % (got, want)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            why = "HTTP %d" % e.code
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            why = "%s %s" % (type(e).__name__, e)
        out("%s: %s, try %d of %d" % (url, why, n, tries))
        sleep(min(120, 5 * 2 ** n))
    raise AssertionError("BLOCKED: %s: not whole in %d tries" % (url, tries))


def write_gz(path, lines):
    """JSON lines as one gzip member of fixed bytes, onto the disk whole or not at all."""
    k0.write_atomic(path, k0.gz(b"".join(k0.jline(x) for x in lines)))


def read_gz(path):
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return [json.loads(x) for x in fh]


def binance_url(stock, month):
    return "https://%s/data/futures/um/monthly/klines/%sUSDT/1m/%sUSDT-1m-2026-%s.zip" % (BINANCE, stock, stock, month)


def closes_of(path, stock):
    """A month's file of one-minute candles: a line a session it holds: the closes of its 390 minutes, a minute with no
    candle at the close before it. A session no candle of the hour before stands ahead of is a listing's first, and none."""
    rows = {}
    with zipfile.ZipFile(path) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        with z.open(z.namelist()[0]) as fh:
            for raw in fh:
                f = raw.decode("ascii").split(",")
                if f[0].isdigit():
                    m = int(f[0]) // 60000
                    if OPEN_M - 60 <= m % 1440 < OPEN_M + MINUTES:
                        rows[m] = float(f[4])
                        assert rows[m] > 0, "no price: %s" % raw[:60]
    got = []
    for d in SESSIONS:
        first = d // 60 + OPEN_M
        ahead = [rows[m] for m in range(first - 60, first) if m in rows]
        if not ahead or sum(m in rows for m in range(first, first + MINUTES)) < HELD:
            continue
        c = ahead[-1:]
        for m in range(first, first + MINUTES):
            c.append(rows.get(m, c[-1]))
        got.append({"stock": stock, "day": d, "c": c[1:]})
    return got


def closes(live=True):
    """Every stock's sessions, read once from Binance's archive and kept with the address, bytes and SHA-256 of each file
    they came from: {(stock, day): [390 closes]}."""
    if not os.path.exists(CLOSES):
        assert live, "BLOCKED: %s is not kept" % CLOSES
        lines, zpath = [], WORK + "/month.zip"
        for y in STOCKS:
            for m in MONTHS:
                url = binance_url(y, m)
                got = grab(url, zpath)
                lines.append({"url": url, "bytes": got and got[0], "sha256": got and got[1]})
                if got:
                    lines += closes_of(zpath, y)
                    os.remove(zpath)
        write_gz(CLOSES, lines)
    lines = read_gz(CLOSES)
    files = [x for x in lines if "url" in x]
    out("closes: %d files of Binance's minutes, %d absent; %d sessions of %d stocks; sha256 %s" % (
        len(files), sum(x["sha256"] is None for x in files), len(lines) - len(files), len(STOCKS), g.sha256_file(CLOSES)))
    return {(x["stock"], x["day"]): x["c"] for x in lines if "url" not in x}


# ---- the chance of the close (TZ-90b section 1.2) -----------------------------------------------------------------------


def variances(c):
    """Each minute's share of the variance: the square of the last five minutes' move over five; the first five minutes take
    the next five's mean; none above CAP. Pure."""
    x = [math.log(v) for v in c]
    x = [0.0] * 5 + [(x[k] - x[k - 5]) ** 2 / 5 for k in range(5, MINUTES)]
    x[:5] = [math.fsum(x[5:10]) / 5] * 5
    return [min(v, CAP) for v in x]


class Odds:
    """The chance that a stock's session closes above a level, at each of its minutes, from the closes public by then."""

    def __init__(self, held):
        self.held, self.means, self.paths = held, {}, {}

    def mean(self, stock, d):
        if (stock, d) not in self.means:
            c = self.held.get((stock, d))
            self.means[stock, d] = None if c is None else math.fsum(variances(c)) / MINUTES
        return self.means[stock, d]

    def previous(self, stock, d):
        """The close the session starts from: the last minute's of the session before; None where it is not held."""
        c = self.held.get((stock, SESSIONS[SESSIONS.index(d) - 1]))
        return None if c is None else c[-1]

    def path(self, stock, d):
        """[(the price, the variance still to come)] at the end of each minute; None where a session is not held, or fewer
        than PAST_MIN of the ten before it are."""
        if (stock, d) not in self.paths:
            i = SESSIONS.index(d)
            past = [v for v in (self.mean(stock, b) for b in SESSIONS[max(0, i - PAST):i]) if v is not None]
            c = self.held.get((stock, d))
            self.paths[stock, d] = None if c is None or len(past) < PAST_MIN else self.walk(c, math.fsum(past) / len(past))
        return self.paths[stock, d]

    @staticmethod
    def walk(c, past):
        season = [s for s in SEASON for _ in range(MINUTES // len(SEASON))]
        left, got, sums = math.fsum(season), [], [0.0]
        for k, v in enumerate(variances(c)):
            sums.append(sums[-1] + v / season[k])
            left -= season[k]
            today = sums[k + 1] / (k + 1)
            now = (sums[k + 1] - sums[k - 29]) / 30 if k >= 29 else today
            got.append((c[k], (W_PAST * past + W_TODAY * today + W_NOW * now) * max(0.0, left) + FLOOR2))
        return got

    def above(self, stock, d, strike):
        """The chance at each minute that the close is above `strike`, or, where None, above the session's before; or None."""
        path = self.path(stock, d)
        level = self.previous(stock, d) if strike is None else float(strike) * BASIS
        if path is None or level is None:
            return None
        return [t.student5(math.log(p / level) / math.sqrt(v) / SCALE) for p, v in path]


# ---- the archive's books (TZ-90b section 1.3) ---------------------------------------------------------------------------


def database(megabytes=MEMORY[0]):
    """DuckDB, unpacked by library: one thread, nothing fetched by itself, and a row group read as it is asked for and
    never whole ahead of it, which is what a file of few rows a market has no room for."""
    if LIB not in sys.path:
        sys.path.insert(0, LIB)
    import duckdb
    assert duckdb.__version__ == WHEEL[3], "DuckDB %s" % duckdb.__version__
    con = duckdb.connect(config={"threads": 1, "memory_limit": "%dMB" % megabytes, "preserve_insertion_order": "false",
                                 "temp_directory": WORK + "/spill", "autoinstall_known_extensions": "false",
                                 "autoload_known_extensions": "false"})
    con.execute("set disable_parquet_prefetching = true")
    return con


# a book's state at the end of each minute, from every change of a price level: the best ask and bid after the last change,
# the size last set at the best ask and its price, and the dearest best ask of the first STAND_MS after the minute before
HOUR_SQL = """
with e as (
  select tk.i, tk.o, epoch_ms(timestamp) t, epoch_ms(timestamp_received) - epoch_ms(timestamp) lag,
         (best_ask * 10000)::integer a, (best_bid * 10000)::integer b, (price * 10000)::integer p,
         (size::decimal(38, 6) * 1000000)::bigint z, side, epoch_ms(timestamp)::hugeint * 1000000000 + file_row_number k
  from read_parquet(?, file_row_number = true) join tk using (asset_id)
  where event_type = 'price_change' and market in (select m from w))
select i, o, (t + 59999) // 60000 - ? u, arg_max(a, k) a, arg_max(b, k) b, max(t) t,
       arg_max(z, k) filter (where side = 'SELL' and p = a) z, arg_max(p, k) filter (where side = 'SELL' and p = a) p,
       max(t) filter (where side = 'SELL' and p = a) tz, max(a) filter (where (t + 59999) % 60000 < ?) x,
       max(lag) lag, count(*) n
from e group by 1, 2, 3 order by 1, 2, 3"""
I, O, U, A, B, T, Z, P, TZ, X, LAG, N = range(12)      # a state's figures, in the order of HOUR_SQL's columns
# the first and the last change of any of the date's markets in each second that holds one, by the venue's own time
SEEN_SQL = """
select min(epoch_ms(timestamp)) a, max(epoch_ms(timestamp)) b from read_parquet(?)
where event_type = 'price_change' and market in (select m from w) group by epoch_ms(timestamp) // 1000 order by 1"""


def stretches(spans):
    """Spans of time, sorted, as the stretches the archive recorded: joined where less than BREAK_MS parts them. Pure."""
    got = []
    for a, b in spans:
        if got and a - got[-1][1] < BREAK_MS:
            got[-1][1] = max(b, got[-1][1])
        else:
            got.append([a, b])
    return got


def states_of(con, path, rows, d):
    """One hour's file: the stretches it records the date's markets in; and their states, minutes of the day `d` counted
    from its midnight."""
    con.execute("create or replace temp table tk (asset_id varchar, i integer, o integer)")
    con.execute("create or replace temp table w (m blob)")
    con.executemany("insert into tk values (?, ?, ?)", [(x, i, o) for i, r in enumerate(rows) for o, x in enumerate(r["tokens"])])
    con.executemany("insert into w values (?::varchar::blob)", [(r["condition"],) for r in rows])
    seen = stretches(con.execute(SEEN_SQL, [path]).fetchall())
    return seen, [list(x) for x in con.execute(HOUR_SQL, [path, d // 60, STAND_MS]).fetchall()]


def read_hour(path, rows, d):
    """states_of under each of MEMORY in turn, a new database each, so that no hour's memory outlives it. What a file asks for
    hangs on how its rows are grouped; what is read from it hangs on nothing of the kind. Any other error of the reader's is
    named with its digits struck out, because its message may quote a figure of a book."""
    for megabytes in MEMORY:
        con = database(megabytes)
        try:
            return states_of(con, path, rows, d)
        except sys.modules["duckdb"].OutOfMemoryException as e:
            out("%s: %d MB were not enough: %s" % (os.path.basename(path), megabytes, str(e).split("\n")[0]))
        except sys.modules["duckdb"].Error as e:
            raise AssertionError("BLOCKED: an hour of %s was not read: %s: %s" % (
                g.iso(d)[:10], type(e).__name__, re.sub(r"\d", "#", str(e).split("\n")[0]))) from None
        finally:
            con.close()
    raise AssertionError("BLOCKED: %s asks DuckDB for more than %d MB" % (path, MEMORY[-1]))


def hour_name(d, h):
    return "%sT%02d" % (g.iso(d)[:10], h)


def gather(days, rows_by_day, root, clock=time.monotonic):
    """The archive's hours of the days, each downloaded, read and removed; its states kept as one gzip member of JSON
    lines, the file's address, bytes and SHA-256 and the stretches it records first. An hour kept before is not asked for
    again."""
    todo = [(d, h) for d in days for h in HOURS if rows_by_day.get(d) and not os.path.exists(state_path(root, d, h))]
    os.makedirs(os.path.join(root, "states"), exist_ok=True)
    t0 = clock()
    for n, (d, h) in enumerate(todo, 1):
        url = "https://%s/pmxt/v2/polymarket_orderbook_%s.parquet" % (ARCHIVE, hour_name(d, h))
        a = clock()
        got = grab(url, TMP)
        b = clock()
        seen, lines = ([], []) if got is None else read_hour(TMP, rows_by_day[d], d)
        write_gz(state_path(root, d, h), [{"url": url, "bytes": got and got[0], "sha256": got and got[1], "seen": seen}] + lines)
        if got:
            os.remove(TMP)
        out("hour %s: %s bytes in %.1f s, %d states read in %.1f s; %d of %d" % (
            hour_name(d, h), got and got[0], b - a, len(lines), clock() - b, n, len(todo)))
        if n == PROJECT_FILES < len(todo):
            whole = (clock() - t0) * len(todo) / n
            out("census: %.0f s projected for %d hours" % (whole, len(todo)))
            assert whole <= CENSUS_MAX_S, "BLOCKED: the archive's hours projected above %d s" % CENSUS_MAX_S
    return len(todo)


def state_path(root, d, h):
    return os.path.join(root, "states", hour_name(d, h) + ".jsonl.gz")


def read_head(path):
    """A kept hour's first line: its file's address, bytes and SHA-256, and the stretches it records."""
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return json.loads(next(fh))


def lines_of(path):
    """A kept hour's lines but its first, one at a time."""
    with gzip.open(path, "rt", encoding="ascii") as fh:
        next(fh)
        for x in fh:
            yield json.loads(x)


def merged(old, new):
    """Two hours' files' states of one minute: of each figure the later change, and the dearest of the look after it. Pure."""
    a, b = (old, new) if new[T] >= old[T] else (new, old)
    size = max((a, b), key=lambda v: -1 if v[TZ] is None else v[TZ])
    late = [v[X] for v in (a, b) if v[X] is not None]
    return b[:Z] + size[Z:TZ + 1] + [max(late) if late else None, max(a[LAG], b[LAG]), a[N] + b[N]]


def sides_of(root, d):
    """A date's states, side by side in order, one side in memory at a time: ((market, side), {minute of the day: state})."""
    side, by_u = None, {}
    for x in heapq.merge(*(lines_of(state_path(root, d, h)) for h in HOURS), key=lambda x: x[:3]):
        if side != (x[I], x[O]):
            if by_u:
                yield side, by_u
            side, by_u = (x[I], x[O]), {}
        by_u[x[U]] = merged(by_u[x[U]], x) if x[U] in by_u else x
    if by_u:
        yield side, by_u


def asks_of(by_u, d, ends):
    """A side's session, minute by minute: (the ask at its end, the size there, whether no dearer ask came in the three
    seconds after). A size last set at another price is none. An ask is none where no change of its book is recorded in the
    STALE_M minutes before the look, or none in the STALE_M after it; and so are an ask and a size where the archive broke off
    between their last change and the end of those seconds: `ends`, the ends of the date's stretches, in order. Pure."""
    got, ask, size = [], None, None
    for u in range(min(min(by_u, default=OPEN_M + 1), OPEN_M + 1), OPEN_M + MINUTES + 1):
        s = by_u.get(u)
        if s is not None:
            if s[A] is not None:
                ask = (s[A], u, s[T])
            if s[Z] is not None:
                size = (s[Z], s[P], s[TZ])
        if u > OPEN_M:
            after = by_u.get(u + 1)
            x = None if after is None else after[X]
            broke = bisect.bisect_left(ends, (d + u * 60) * 1000 + STAND_MS)      # the stretches ended before the look is over
            since = lambda at: bisect.bisect_left(ends, at) < broke               # one of them after `at`
            goes_on = any(u + k in by_u for k in range(1, STALE_M + 1))
            here = ask[0] if ask is not None and u - ask[1] <= STALE_M and goes_on and not since(ask[2]) else None
            there = size[0] if size is not None and size[1] == here and not since(size[2]) else None
            got.append((here, there, here is not None and (x is None or x <= here)))
    return got


def unrecorded(seen, d):
    """Seconds of the rule's looks, from the first to three seconds after the last, outside the stretches. Pure."""
    lo, hi = (d + (OPEN_M + FIRST + 1) * 60) * 1000, (d + (OPEN_M + LAST + 1) * 60) * 1000 + STAND_MS
    return (hi - lo - sum(max(0, min(b, hi) - max(a, lo)) for a, b in seen)) // 1000


# ---- the rule (TZ-90b section 1.2) ----------------------------------------------------------------------------------------


def purchase(chance, asks, edge=EDGE, first=FIRST, last=LAST, late=0, still=True):
    """A side's purchase: at the first minute whose ask, and the ask a minute before it, both stand `edge` or more under
    their chances after the fee, inside the band, five shares or more at it and no dearer ask in the three seconds after it;
    `late` minutes after such a minute, where the ask then is no dearer. (The minute, the ask, the size, the chance of the
    decision) or None. Pure."""
    def holds(k):
        a = asks[k][0]
        if a is None or not LOW <= a <= HIGH:
            return False
        v = a / 10000
        return chance[k] - v - 0.05 * v * (1 - v) >= edge

    def there(k):
        return asks[k][0] is not None and (asks[k][1] or 0) >= MIN_SIZE and (asks[k][2] or not still)

    for k in range(first + 1, last + 1):
        if holds(k - 1) and holds(k) and there(k):
            m = k + late
            return (m, asks[m][0], asks[m][1], chance[k]) if m <= last and there(m) and asks[m][0] <= asks[k][0] else None
    return None


def money(won, a):
    """A share's money, exact: 1 where its side won, less its ask, less the taker's fee. Pure."""
    a = Fr(a, 10000)
    return (1 if won else 0) - a - FEE * a * (1 - a)


# ---- the frame and the census, in the places of TZ-78's (TZ-90b section 1.3) --------------------------------------------


def events_url(series, days, offset):
    return "https://%s/events?%s" % (GAMMA, urllib.parse.urlencode([
        ("closed", "true"), ("series_id", series), ("end_date_min", g.iso(min(days))), ("end_date_max", g.iso(max(days) + DAY)),
        ("limit", PAGE), ("offset", offset), ("order", "endDate"), ("ascending", "true")]))


def class_of(m, stock, kind, days):
    """A listed market of a series: (row, None), or (None, the first reason it is no row). Pure."""
    end = m.get("endDate") or ""
    d = k0.us_of(end) // k0.US if end else 0
    if d // DAY * DAY not in days:
        return None, "another date"
    if d % DAY != (OPEN_M + MINUTES) * 60 or not re.fullmatch(r"0x[0-9a-f]{64}", m.get("conditionId") or "") or not m.get("slug"):
        return None, "shape"
    tokens, names, pays = (json.loads(m.get(x) or "[]") for x in ("clobTokenIds", "outcomes", "outcomePrices"))
    if names != (["Up", "Down"] if kind == "up or down" else ["Yes", "No"]) or len(set(tokens)) != 2 or not all(
            x.isdigit() for x in tokens):
        return None, "shape"
    if m.get("closed") is not True or sorted(float(x) for x in pays) != [0.0, 1.0]:
        return None, "result"
    strike = None
    if kind == "close above":
        said = re.search(r"above \$?([\d,.]*\d)", m.get("question") or "")
        strike = re.sub(r"[^0-9.]", "", m.get("groupItemTitle") or "")
        if said is None or not strike or float(said.group(1).replace(",", "")) != float(strike):
            return None, "strike"
    return {"day": d // DAY * DAY, "stock": stock, "kind": kind, "slug": m["slug"], "condition": m["conditionId"],
            "tokens": tokens, "strike": strike, "won": [float(x) for x in pays].index(1.0)}, None


def build_frame(days, _lo, _hi, src, path):
    """The markets of the series' events that end on the days, resolved to one side; sorted by day and slug; the others
    counted by reason. Returns (markets, reasons, requests, the markets of each day)."""
    lines, reasons, asked = [], collections.Counter(), 0
    for series, slug, stock in SERIES:
        kind, offset = "close above" if "strikes" in slug else "up or down", 0
        while True:
            events = src.json(events_url(series, days, offset))
            asked += 1
            assert isinstance(events, list), "a listing of %s that is no list" % slug
            for e in events:
                for m in e.get("markets") or []:
                    row, why = class_of(m, stock, kind, days)
                    if row is None:
                        reasons[why] += 1
                    else:
                        lines.append(row)
            if len(events) < PAGE:
                break
            offset += PAGE
    lines.sort(key=lambda r: (r["day"], r["slug"]))
    assert len({r["condition"] for r in lines}) == len(lines) == len({x for r in lines for x in r["tokens"]}) // 2, \
        "BLOCKED: a market listed twice"
    k0.write_once(path, b"".join(k0.jline(r) for r in lines))
    per_day = collections.Counter(r["day"] for r in lines)
    return len(lines), dict(sorted(reasons.items())), asked, {g.iso(d): per_day[d] for d in days}


def by_day_of(frame_path, days):
    got = {d: [] for d in days}
    for r in g.read_rows(frame_path):
        got[r["day"]].append(r)
    return got


ROOT = [None]                # the tree the census reads the kept hours from: the run's, or the rehearsal's


def census(frame_path, _src, out_path):
    """Every market of the frame, in its order: each variant's purchases, free of its result; one line, written as it is
    made; a first run writes the file, a later one must write the same bytes. Returns its summary."""
    days = sorted({r["day"] for r in g.read_rows(frame_path)})
    rows, odds, sm, per_day = by_day_of(frame_path, days), Odds(closes(live=False)), collections.Counter(), {}
    with open(out_path + ".tmp", "wb") as fd:
        for d in days:
            heads = [read_head(state_path(ROOT[0], d, h)) for h in HOURS]
            files = sum(x["sha256"] is not None for x in heads)
            seen_in = stretches(sorted(x for head in heads for x in head["seen"]))
            ends = [b for _a, b in seen_in]
            sides, made, seen, lag, n = sides_of(ROOT[0], d), 0, 0, 0, 0
            here = next(sides, None)
            for i, r in enumerate(rows[d]):
                up, buys, looks = odds.above(r["stock"], d, r["strike"]), {name: {} for name, _terms in VARIANTS}, 0
                for o in (0, 1):
                    by_u = {}
                    if here is not None and here[0] == (i, o):
                        by_u, here, seen = here[1], next(sides, None), seen + 1
                        lag, n = max(lag, max(s[LAG] for s in by_u.values())), n + len(by_u)
                    asks = asks_of(by_u, d, ends)
                    if up is None:
                        continue
                    chance = up if o == 0 else [1.0 - p for p in up]
                    looks += sum(asks[k][0] is not None for k in range(FIRST, LAST + 1))
                    for name, terms in VARIANTS:
                        v = purchase(chance, asks, **terms)
                        if v is not None:
                            buys[name][str(o)] = [d + (OPEN_M + v[0] + 1) * 60, v[1], v[2], round(v[3], 6)]
                fd.write(k0.jline({"day": d, "slug": r["slug"], "looks": looks, "odds": up is not None, "buys": buys}))
                made += len(buys[VARIANTS[0][0]])
                sm.update(rows=1, looks=looks, blind=up is None)
            assert here is None, "BLOCKED: a state of %s of no market of the frame: %s" % (g.iso(d)[:10], here[0])
            sm.update(fills=made, files=files, states=n)
            per_day[g.iso(d)] = {"markets": len(rows[d]), "sides": seen, "files": files, "lag_s": lag // 1000, "purchases": made,
                                 "breaks": len(seen_in) - 1, "unrecorded_s": unrecorded(seen_in, d)}
        fd.flush()
        os.fsync(fd.fileno())
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "fills", "looks", "blind", "files", "states")} | {
        "sha256": sha, "per_day": per_day, "days": len(per_day)}


OURS.update(build_frame=build_frame, census=census)
for _name, _value in list(vars(g).items()):
    if isinstance(_value, str) and moved(_value) != _value:
        setattr(g, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
    setattr(k0, _name, moved(_value))
t.settle(OURS)
t.OURS = OURS                # its fingerprint reads the least revision from here
g.K0_MODE["library"] = "probe"


# ---- the reading (TZ-90b section 1.4) ----------------------------------------------------------------------------------


def books_money(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(slug, side, the second,
    ask, size, money, chance, kind)]}}. The money exact."""
    rows = {(r["day"], r["slug"]): r for r in g.read_rows(frame_path)}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for c in g.read_rows(census_path):
        r = rows[c["day"], c["slug"]]
        for name, got in c["buys"].items():
            for o, (at, a, z, p) in sorted(got.items()):
                made[name][c["day"]].append((c["slug"], int(o), at, a, z, money(int(o) == r["won"], a), p, r["kind"]))
    return made


def cluster(by_day):
    """The purchases as clusters of a date: (dates with one, the money of a share over all of them, the sum of money, the sum
    of squares of each date's money less its shares at that mean). Exact. Pure."""
    got = [(sum((f[5] for f in fs), Fr(0)), len(fs)) for fs in by_day.values() if fs]
    if not got:
        return 0, None, Fr(0), Fr(0)
    total, shares = sum((x for x, _n in got), Fr(0)), sum(n for _x, n in got)
    each = total / shares
    return len(got), each, total, sum(((x - each * n) ** 2 for x, n in got), Fr(0))


def t_of(n, total, squares, less, shares):
    """The t, for print, of the money a share over date clusters against `less`: every comparison is made exactly by
    reading_of. Pure."""
    return g.t_text(total - less * shares, Fr(n * n, n - 1) * squares, n) if n >= 2 else None


def reading_of(by_day):
    """The one look: the money a share, its deviation from the dates as clusters - a t with their number less one degrees of
    freedom. EARN where the t against 0 is at least the critical one; NO EARN, otherwise, where the t against a cent is at
    most its negative; UNDECIDABLE otherwise, and where fewer than MIN_DATES dates hold a purchase. With T = the sum of money,
    S = the sum of squares: t = T sqrt((n - 1) / (n S)). Exact. Pure."""
    n, each, total, squares = cluster(by_day)
    shares = sum(len(fs) for fs in by_day.values())
    doc = {"reading": "UNDECIDABLE", "dates": n, "shares": shares, "each": each, "crit": None}
    if n >= MIN_DATES:
        doc["crit"], c = T_CRIT[n], Fr(T_CRIT[n])
        low = total - CENT * shares
        if total > 0 and total * total * (n - 1) >= c * c * n * squares:
            doc["reading"] = "EARN"
        elif low < 0 and low * low * (n - 1) >= c * c * n * squares:
            doc["reading"] = "NO EARN"
        doc["t"], doc["t_cent"] = t_of(n, total, squares, Fr(0), shares), t_of(n, total, squares, CENT, shares)
    said = doc["reading"]
    doc["decision"] = DECISIONS["PAPER" if said == "UNDECIDABLE" and each is not None and each >= PAPER else said]
    return doc


def line_of(by_day):
    """The figures of some purchases by date. Pure."""
    fs = [f for x in by_day.values() for f in x]
    n, each, total, squares = cluster(by_day)
    doc = {"purchases": len(fs), "won": sum(f[5] > 0 for f in fs), "dates": n, "money": g.dec(total, 2)}
    if fs:
        sizes = sorted(f[4] for f in fs)
        doc.update(a_share=g.dec(each, 4), paid=g.dec(Fr(sum(f[3] for f in fs), 10000 * len(fs)), 3),
                   chance="%.3f" % (sum(f[6] for f in fs) / len(fs)), size_median=sizes[len(sizes) // 2] // 1000000,
                   dates_above_0=sum(sum((f[5] for f in x), Fr(0)) > 0 for x in by_day.values() if x),
                   worst=g.dec(min(sum((f[5] for f in x), Fr(0)) for x in by_day.values() if x), 2))
        if n >= 2 and squares:
            doc["t"] = t_of(n, total, squares, Fr(0), len(fs))[:-4]
    return doc


def parts_of(mine):
    """The rule's purchases by parts, which decide nothing. Pure."""
    cuts = [(k, lambda d, f, k=k: f[7] == k) for k in ("up or down", "close above")]
    cuts += [("2026-%02d" % m, lambda d, f, m=m: time.gmtime(d).tm_mon == m) for m in (4, 5, 6)]
    cuts += [("Fridays", lambda d, f: time.gmtime(d).tm_wday == 4), ("other days", lambda d, f: time.gmtime(d).tm_wday != 4)]
    cuts += [("three hours or more before the close", lambda d, f: (OPEN_M + MINUTES) * 60 + d - f[2] >= 10800),
             ("less than three", lambda d, f: (OPEN_M + MINUTES) * 60 + d - f[2] < 10800)]
    cuts += [("asks under 0.50", lambda d, f: f[3] < 5000), ("asks from 0.50", lambda d, f: f[3] >= 5000),
             ("fifty shares or more at the ask", lambda d, f: f[4] >= 50000000)]
    return {name: line_of({d: [f for f in fs if keep(d, f)] for d, fs in mine.items()}) for name, keep in cuts}


def score_doc(frame_path, census_path, days):
    made = books_money(frame_path, census_path, days)
    mine = made[VARIANTS[0][0]]
    r = reading_of(mine)
    return {"reading": r["reading"], "decision": r["decision"], "dates": r["dates"], "purchases": r["shares"],
            "a_share": None if r["each"] is None else k0.fr_text(r["each"]), "t": r.get("t"), "t_cent": r.get("t_cent"),
            "t_crit": r["crit"],
            "by_date": {g.iso(d)[:10]: {"purchases": len(fs), "won": sum(f[5] > 0 for f in fs),
                                        "money": k0.fr_text(sum((f[5] for f in fs), Fr(0))),
                                        "list": [[f[0], f[1], f[2], f[3], f[4], k0.fr_text(f[5]), f[6]] for f in fs]}
                        for d, fs in mine.items()},
            "parts": parts_of(mine), "variants": {name: line_of(made[name]) for name, _terms in VARIANTS}}


# ---- modes -----------------------------------------------------------------------------------------------------------


def mode_library():
    """DuckDB's wheel, by its SHA-256, unpacked; its Parquet reader proved present with nothing else fetched."""
    wheel = WORK + "/duckdb.whl"
    assert not os.path.exists(LIB), "%s stands already" % LIB
    got = grab(WHEEL[0], wheel)
    assert got == (WHEEL[1], WHEEL[2]), "BLOCKED: the wheel is %s, required %s" % (got, WHEEL[1:3])
    with zipfile.ZipFile(wheel) as z:
        z.extractall(LIB)
    os.remove(wheel)
    con = database()
    have = con.execute("select installed, loaded from duckdb_extensions() where extension_name = 'parquet'").fetchall()
    assert have == [(True, True)], "DuckDB without its Parquet reader: %s" % have
    out("LIBRARY PASS: DuckDB %s, sha256 %s" % (WHEEL[3], WHEEL[2]))


def frame_and_hours(days, root, label):
    """The days' markets and the archive's hours under `root`, resumed from what it kept, and the census of them."""
    os.makedirs(root, exist_ok=True)
    net, fpath = k0.Net(), os.path.join(root, g.FRAME)
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, src, fpath)
    out("%s frame: %d markets; left out %s; %d requests, %d replayed; retries %s" % (
        label, rows, reasons, asked, src.kept, dict(net.retries)))
    out("%s frame: markets by date %s" % (label, json.dumps({d[5:10]: n for d, n in per_day.items()})))
    return rows, reasons, fpath, per_day


def hours_and_census(days, root, fpath, label):
    closes()
    n = gather(days, by_day_of(fpath, days), root)
    ROOT[0] = root
    sm = census(fpath, None, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d of them without a chance; %d of the archive's hours, %d new; %d states, %d looks, %d "
        "purchases" % (label, sm["rows"], sm["blind"], sm["files"], n, sm["states"], sm["looks"], sm["fills"]))
    for d, x in sm["per_day"].items():
        out("%s census: %s, label-free: %s" % (label, d[:10], json.dumps(x, sort_keys=True)))
    return sm


def mode_rehearse():
    """G-REHEARSAL: two dates read already, by this file from the sources themselves, against EXPECTED."""
    g.floor_check()
    _rows, _why, fpath, _n = frame_and_hours(REH, g.REH, "rehearsal")
    sm = hours_and_census(REH, g.REH, fpath, "rehearsal")
    fs = [f for x in books_money(fpath, os.path.join(g.REH, g.CENSUS), REH)[VARIANTS[0][0]].values() for f in x]
    mine = (sm["rows"], sm["states"], sm["looks"], len(fs), sum(f[5] > 0 for f in fs), k0.fr_text(sum((f[5] for f in fs), Fr(0))))
    for name, a, b in zip(FIGURES, mine, EXPECTED):
        out("G-REHEARSAL %-9s %s, the Architect's %s: %s" % (name, a, b, "equal" if a == b else "DIFFERENT"))
    assert mine == EXPECTED, "BLOCKED: G-REHEARSAL %d of %d" % (sum(a == b for a, b in zip(mine, EXPECTED)), len(FIGURES))
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": len(FIGURES)}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (len(FIGURES), len(FIGURES)))


def mode_frame():
    """G-FRAME: the set's markets; no price, state or result printed."""
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    rows, reasons, fpath, per_day = frame_and_hours(SET, g.RUN, "the set's")
    empty = [d for d, n in per_day.items() if not n]
    assert not empty, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d markets over %d dates" % (rows, len(per_day)))


def mode_census():
    """G-CENSUS: the archive's hours and the rule's purchases, free of results; resumes from the hours it kept."""
    g.floor_check()
    st, fpath = g.load_state(), os.path.join(g.RUN, g.FRAME)
    assert g.sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    sm = hours_and_census(SET, g.RUN, fpath, "the set's")
    assert sm["rows"] == st["frame"]["rows"] and sm["files"] == len(SET) * len(HOURS), "BLOCKED: G-CENSUS: %d markets of %d, %d " \
        "hours of %d" % (sm["rows"], st["frame"]["rows"], sm["files"], len(SET) * len(HOURS))
    st["census"] = {k: sm[k] for k in ("rows", "fills", "looks", "sha256", "files", "states")} | {"at": g.utc(time.time())}
    g.save_state(st)
    out("G-CENSUS PASS: %d markets over %d dates, every hour of the archive read" % (sm["rows"], sm["days"]))


def mode_recensus():
    """DETERMINISM, TZ-78's mode, over the hours the run kept."""
    ROOT[0] = g.RUN
    g.mode_recensus()


def mode_score():
    """The look, its decision, the parts and the variants; written once, a second run asserting the same bytes."""
    g.label_gate(g.load_state())
    doc = score_doc(os.path.join(g.RUN, g.FRAME), os.path.join(g.RUN, g.CENSUS), SET)
    for d, x in doc["by_date"].items():
        out("date %s: %d purchases, %d won, money %s at one share each" % (d, x["purchases"], x["won"], g.dec(k0.fr_of(x["money"]), 4)))
    for kind in ("parts", "variants"):
        for name, x in doc[kind].items():
            out("barred, %s: %s: %s" % (kind, name, json.dumps(x, sort_keys=True)))
    out("LOOK at %d purchases over %d dates: %s a share, t %s against 0, %s against a cent, critical %s" % (
        doc["purchases"], doc["dates"], None if doc["a_share"] is None else g.dec(k0.fr_of(doc["a_share"]), 6), doc["t"],
        doc["t_cent"], doc["t_crit"]))
    k0.write_once(os.path.join(g.RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("READING %s over %d dates; %s" % (doc["reading"], doc["dates"], doc["decision"]))


def joined(root, days, dest):
    """The kept hours of the days as one file: their gzip members one after another, in order; the first run writes it, a
    later one must write the same bytes."""
    with open(dest + ".tmp", "wb") as fo:
        for d in days:
            for h in HOURS:
                with open(state_path(root, d, h), "rb") as fi:
                    shutil.copyfileobj(fi, fo, 1 << 20)
        fo.flush()
        os.fsync(fo.fileno())
    return k0.finish_once(dest + ".tmp", dest)


def release_plan():
    """(asset name, its source, how it is made: gzipped here, linked, or the hours joined). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz90b-frame.jsonl.gz", os.path.join(run, g.FRAME), "gz"), ("tz90b-census.jsonl.gz", os.path.join(run, g.CENSUS), "gz"),
            ("tz90b-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), "link"), ("tz90b-closes.jsonl.gz", CLOSES, "link"),
            ("tz90b-states.jsonl.gz", run, "join"), ("tz90b-score.json", os.path.join(run, "score.json"), "link"),
            ("tz90b-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), "link"),
            ("tz90b-rehearsal-states.jsonl.gz", reh, "join")]


def mode_pack():
    st = g.load_state()
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, how in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if how == "gz":
            k0.gz_file_once(src, dest)
        elif how == "join":
            joined(src, SET if src == g.RUN else REH, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-36s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-90b, SE0's gate on Polymarket's daily markets of single stocks, %d dates of 2026-04-14 to 2026-06-16: the frame, the "
        "census of the rule's purchases, Gamma's replies, the closes of Binance's perpetuals by minute, the states of every book "
        "by minute, the score, and the rehearsal's. The states are derived from the PMXT archive of Polymarket's order books, "
        "version 2, licensed CC BY 4.0 (archive.pmxt.dev; read from dl.pendulumflow.com); each hour's first line names its file, "
        "bytes and SHA-256. Instrument research/%s at %s, over research/%s.\n" % (len(SET), PYFILE, commit, TE0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _zip(path, rows):
    """A month's file as Binance writes it: a head, then a line a minute."""
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("m.csv", "open_time,open,high,low,close,volume\n" + "".join(
            "%d,1,1,1,%r,5\n" % (m * 60000, c) for m, c in sorted(rows.items())))


def _hour(con, path, events, beats=()):
    """An hour of the archive: (the venue's millisecond, the collector's lag, the market, the token, side, price, size, best
    bid, best ask[, the event's type]) in the file's own order; then, for each of `beats`, (from, to, the market, the token, its
    best ask), a change deep in that book every four seconds."""
    con.execute("create or replace temp table ev (n bigint, timestamp_received timestamptz, timestamp timestamptz, market blob, "
                "event_type varchar, asset_id varchar, price decimal(9,4), size decimal(18,6), side varchar, "
                "best_bid decimal(9,4), best_ask decimal(9,4))")
    if events:
        con.executemany("insert into ev values (?, to_timestamp(? / 1000.0), to_timestamp(? / 1000.0), ?::varchar::blob, ?, ?, ?, ?, ?, "
                        "?, ?)", [(n, x[0] + x[1], x[0], x[2], (x + ("price_change",))[9], x[3], x[5], x[6], x[4], x[7], x[8])
                                  for n, x in enumerate(events)])
    for a, b, market, token, ask in beats:
        con.execute("insert into ev select r, to_timestamp((r + 300) / 1000.0), to_timestamp(r / 1000.0), ?::varchar::blob, "
                    "'price_change', ?, 0.01, 5, 'BUY', 0.01, ? from (select ? + unnest(range(0, ? - ?, 4000)) r)",
                    [market, token, ask, a, b, a])
    con.execute("copy (select * exclude (n) from ev order by n) to '%s' (format parquet)" % path)


def _market(d, slug, condition, tokens, kind, pays, **more):
    m = {"conditionId": "0x" + condition * 64, "slug": slug, "clobTokenIds": json.dumps(tokens), "closed": True,
         "endDate": g.iso(d + 72000), "outcomePrices": json.dumps(pays), "outcomes": json.dumps(
             ["Up", "Down"] if kind == "up or down" else ["Yes", "No"])}
    return dict(m, **more)


def mode_selftest():
    root = g.ST_ROOT
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in ("-set.json", "-notes.md"):
        if os.path.exists(root + name):
            os.remove(root + name)
    os.makedirs(root)
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args, **kw):
        try:
            fn(*args, **kw)
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError, IndexError) as exc:
            return str(exc) or "refused"
        return ""

    # this TZ's names stand everywhere, and TZ-88's nowhere; the constants
    ok(k0.WORK == g.WORK == WORK and not [x for m in (g, k0) for x in vars(m).values() if isinstance(x, str) and
                                          (x + "/").startswith(was + "/")] and
       (k0.NUMBER, k0.OWN_TZ, k0.BRANCH, k0.TAG, g.PYFILE, k0.UA) == tuple(OURS[x] for x in ("NUMBER", "OWN_TZ", "BRANCH", "TAG",
                                                                                           "PYFILE", "UA")), "the names and paths")
    ok(len(SET) == 23 and all(d in SESSIONS and time.gmtime(d).tm_mday % 2 == 0 for d in SET) and SET == tuple(sorted(set(SET))) and
       not set(SET) & set(REH) and all(d in SESSIONS for d in REH) and SESSIONS.index(SET[0]) >= PAST and
       {g.iso(d)[5:10] for d in range(SESSIONS[0], SESSIONS[-1], DAY)} - {g.iso(d)[5:10] for d in SESSIONS} >= {"04-03", "05-25"},
       "twenty-three even sessions, ten before the first")
    ok(len(SERIES) == 30 == len({x[0] for x in SERIES}) and len(STOCKS) == 14 and sorted(T_CRIT) == list(range(12, 24)) and
       all(0 <= 1 / 80 - g.t_tail(c, k - 1) < 1e-9 for k, c in ((k, float(c)) for k, c in T_CRIT.items())),
       "the series; the critical t's tails at 1/80 and never above")
    ok(HOURS[0] * 60 <= OPEN_M + FIRST + 1 - STALE_M and OPEN_M + LAST + 1 + STALE_M <= (HOURS[-1] + 1) * 60 and
       len(SEASON) * 30 == MINUTES and abs(sum(SEASON) - 13) < 0.01, "the hours read reach every look; the half hours")

    # the closes: a missing minute, a listing's first session, a session too thin, a holiday
    d1, d2 = SESSIONS[20], SESSIONS[21]
    first = lambda d: d // 60 + OPEN_M
    rows = {first(d1) + k: 100.0 + k for k in range(-5, 390) if k not in (0, 7, 8)}
    rows.update({first(d2) + k: 200.0 for k in range(-1, 299)})
    _zip(root + "/a.zip", rows)
    got = closes_of(root + "/a.zip", "TSLA")
    ok(len(got) == 1 and got[0]["day"] == d1 and got[0]["c"][:3] == [99.0, 101.0, 102.0] and got[0]["c"][6:10] == [106.0] * 3 + [109.0]
       and len(got[0]["c"]) == 390, "a minute with no candle takes the close before it; 299 candles are no session")
    _zip(root + "/a.zip", {first(d1) + k: 100.0 for k in range(390)})
    ok(closes_of(root + "/a.zip", "TSLA") == [], "a session with nothing before its open is a listing's first")

    # a file of an archive: whole or not at all, asked for again after a cut or a refusal, none where the archive has none
    class Answer(io.BytesIO):
        def __init__(self, body, said):
            super().__init__(body)
            self.headers = {"Content-Length": said}

    def answers(*given):
        given, waits = list(given), []

        def opener(_req, timeout=None):
            x = given.pop(0)
            if isinstance(x, int):
                raise urllib.error.HTTPError("u", x, "no", None, None)
            if x is None:
                raise TimeoutError("slow")
            return Answer(*x)
        real, urllib.request.urlopen = urllib.request.urlopen, opener
        try:
            return grab("https://%s/f" % ARCHIVE, root + "/f", sleep=waits.append), waits
        finally:
            urllib.request.urlopen = real

    whole = (5, hashlib.sha256(b"hello").hexdigest())
    ok(answers((b"hello", "5")) == (whole, []) and answers((b"hel", "5"), 503, None, (b"hello", "5")) == (whole, [10, 20, 40]) and
       answers(404) == (None, []) and "not whole in 6 tries" in says(answers, *[(b"hel", "5")] * 6) and
       "to write at" in says(answers, (b"x", str(10 ** 15))), "a file whole, cut, refused, absent, or too large for the disk")

    # the chance: against the formula written out, and causal
    seed, walk = [7], [100.0]
    for _ in range(389):
        seed[0] = seed[0] * 1103515245 % 2147483648 + 12345
        walk.append(walk[-1] * (1 + (seed[0] / 2147483648 - 0.5) * 0.004))
    walk = walk[:150] + [v * 1.05 for v in walk[150:]]        # a jump no minute's variance may carry whole
    path = Odds.walk(walk, 2e-6)

    def by_words(c, past, k):
        x = [min((math.log(c[max(j, 5)] / c[max(j, 5) - 5])) ** 2 / 5, CAP) if j >= 5 else None for j in range(k + 1)]
        head = min(sum(math.log(c[j] / c[j - 5]) ** 2 / 5 for j in range(5, 10)) / 5, CAP)
        x = [head if v is None else v for v in x]
        s = [SEASON[j // 30] for j in range(390)]
        y = [v / s[j] for j, v in enumerate(x)]
        return (0.53 * past + 0.29 * sum(y) / (k + 1) + 0.14 * sum(y[-30:]) / 30) * sum(s[k + 1:]) + 0.0008 ** 2

    ok(all(abs(path[k][1] / by_words(walk, 2e-6, k) - 1) < 1e-9 and path[k][0] == walk[k] for k in (29, 59, 60, 200, 379, 389)),
       "the variance still to come, by the formula written out")
    bent = walk[:200] + [v * 1.02 for v in walk[200:]]
    ok(Odds.walk(bent, 2e-6)[:200] == path[:200] and Odds.walk(bent, 2e-6)[200] != path[200],
       "causality: a price after a minute moves nothing at it, a price at it does")
    held = {("TSLA", d): [50.0] * 390 for d in SESSIONS[8:20]}
    held["TSLA", d1], held["TSLA", d2] = [50.4] + [50.5] * 389, [50.0] * 390
    odds = Odds(held)
    ok(odds.previous("TSLA", d1) == 50.0 and odds.previous("TSLA", d2) == 50.5 and odds.above("TSLA", SESSIONS[10], None) is None and
       odds.above("TSLA", SESSIONS[11], None) is not None and odds.above("NVDA", d1, None) is None and
       odds.above("TSLA", d1, None)[389] > 0.999 and odds.above("TSLA", d2, None)[389] < 0.001 and
       abs(odds.above("TSLA", d1, "%.10f" % (50.5 / BASIS))[100] - 0.5) < 1e-6 and odds.above("TSLA", d1, "49")[60] > 0.99,
       "the level of either kind; no chance before three sessions; the strike in the perpetual's terms")

    # one hour's file: placed by the venue's own time, a minute's end belonging to it, ties in the file's order
    con, m0 = database(), d1 * 1000 + 15 * 3600000
    ok(con.execute("select current_setting('disable_parquet_prefetching'), current_setting('threads'), current_setting('memory_limit')"
                   ).fetchone() == (True, 1, "61.0 MiB"), "a row group is read as it is asked for, by one thread, in 64 MB")
    market = {"condition": "0x" + "a" * 64, "tokens": ["11", "12"]}
    c = market["condition"]
    events = [(m0 + 61000, 200000, c, "11", "SELL", 0.52, 40, 0.50, 0.52),       # the later change, first in the file
              (m0 + 60000, 0, c, "11", "SELL", 0.55, "31004354.99", 0.50, 0.55), # the last millisecond of 15:01's minute
              (m0 + 60000, 0, c, "11", "BUY", 0.50, 70, 0.50, 0.56),             # the same millisecond, later in the file
              (m0 + 63000, 0, c, "11", "SELL", 0.54, 9, 0.50, 0.54),             # the look's last millisecond
              (m0 + 63001, 0, c, "11", "SELL", 0.57, "999999999999.999999", 0.50, 0.57),     # after it, the most its type holds
              (m0 + 90000, 0, c, "12", "SELL", 0.60, 5, 0.40, 0.48),             # not the best ask: no size of it
              (m0 + 95000, 0, c, "12", "SELL", 0.20, 5, 0.40, 0.20, "book"),     # no change of a level
              (m0 + 95000, 0, "0x" + "b" * 64, "11", "SELL", 0.10, 5, 0.40, 0.10)]      # another market's
    _hour(con, root + "/h.parquet", events)
    seen, got = states_of(con, root + "/h.parquet", [market], d1)
    ok(got == [[0, 0, 901, 5600, 5000, m0 + 60000, 31004354990000, 5500, m0 + 60000, None, 0, 2],
               [0, 0, 902, 5700, 5000, m0 + 63001, 999999999999999999, 5700, m0 + 63001, 5400, 200000, 3],
               [0, 1, 902, 4800, 4000, m0 + 90000, None, None, None, None, 0, 1]], "the states of an hour: %r" % (got,))
    ok(seen == [[m0 + 60000, m0 + 63001], [m0 + 90000, m0 + 90000]], "the stretches of an hour, of this market's changes alone")
    ok(stretches([(0, 900), (1000, 1999), (6998, 7000), (12000, 12001)]) == [[0, 7000], [12000, 12001]] and
       stretches(sorted([[14999, 15000], [0, 10000], [2000, 3000], [20000, 20000]])) == [[0, 15000], [20000, 20000]] and
       stretches([]) == [], "a break is five seconds or more; two hours' files' stretches")
    globals().update(MEMORY=(1, 64))
    held_hour = read_hour(root + "/h.parquet", [market], d1)
    globals().update(MEMORY=(1,))
    short = says(read_hour, root + "/h.parquet", [market], d1)
    globals().update(MEMORY=(64, 96, 128))
    ok(held_hour == (seen, got) and "asks DuckDB for more than 1 MB" in short, "a file that asks for more memory is read under more")
    con.execute("copy (select * replace ('12x34' as size) from read_parquet('%s/h.parquet')) to '%s/bad.parquet' (format parquet)" % (root, root))
    broken = says(read_hour, root + "/bad.parquet", [market], d1)
    ok("BLOCKED: an hour of %s was not read: ConversionException" % g.iso(d1)[:10] in broken and "##x##" in broken and "12x34" not in broken,
       "an error of the reader names its kind and no figure of a book: %s" % broken)
    one, two = got[1], [0, 0, 902, 5800, 5000, m0 + 70000, None, None, None, 5600, 9, 1]
    ok(merged(one, two) == merged(two, one) == [0, 0, 902, 5800, 5000, m0 + 70000, 999999999999999999, 5700, m0 + 63001, 5600, 200000, 4],
       "two hours' files' states of one minute")
    side = {OPEN_M + 1: [0, 0, 0, 6000, 0, 0, 7, 6000, 0, None, 0, 1], OPEN_M + 3: [0, 0, 0, 6100, 0, 0, None, None, None, 6001, 0, 1],
            OPEN_M + 4: [0, 0, 0, None, 0, 0, 8, 6100, 0, 6100, 0, 1], OPEN_M + 9: [0, 0, 0, 6100, 0, 0, None, None, None, None, 0, 1],
            OPEN_M + 20: [0, 0, 0, 6200, 0, 0, None, None, None, None, 0, 1]}
    a, none = asks_of(side, d1, []), (None, None, False)
    ok(len(a) == 390 and a[0] == (6000, 7, True) and a[1] == (6000, 7, False) and a[2] == (6100, None, True) and
       a[3] == a[7] == (6100, 8, True) and a[8] == a[13] == a[14] == a[19] == none == asks_of({}, d1, [])[5],
       "a side's asks: none five minutes after a change or before the next, a size of another price none, a dearer ask in the look after")
    end = lambda k: (d1 + (OPEN_M + k + 1) * 60) * 1000              # the instant minute k of the session ends at, and by hand the
    at0, at3, at5 = end(0) - 2000, end(3) - 2000, end(5) - 2000      # asks where the archive breaks off once, at `ends`' first
    side = {OPEN_M + 1: [0, 0, 0, 6000, 0, at0, 7, 6000, at0, None, 0, 1], OPEN_M + 4: [0, 0, 0, 6000, 0, at3, None, None, None, None, 0, 1],
            OPEN_M + 6: [0, 0, 0, 6000, 0, at5, 9, 6000, at5, None, 0, 1], OPEN_M + 8: [0, 0, 0, 6000, 0, end(7) - 2000, None, None, None, None, 0, 1]}
    cut = lambda *ends: [x[:2] for x in asks_of(side, d1, list(ends))[:7]]
    whole, none = [(6000, 7)] * 5 + [(6000, 9)] * 2, (None, None)
    ok(cut() == cut(at0 - 1) == whole and cut(at0) == cut(end(0) + 2999) == [none] * 3 + [(6000, None)] * 2 + [(6000, 9)] * 2 and
       cut(end(0) + 3000) == [(6000, 7)] + [none] * 2 + [(6000, None)] * 2 + [(6000, 9)] * 2 and
       cut(end(6) + 3000) == whole and cut(end(6) + 2999)[5:] == [(6000, 9), none],
       "an ask, and a size, are none from the look the archive broke off before the end of, until a change after it")
    lo, hi = end(FIRST), end(LAST) + STAND_MS
    ok(unrecorded([[lo - 9000, hi + 9000]], d1) == 0 and unrecorded([], d1) == 320 * 60 + 3 and
       unrecorded([[lo - 9000, lo + 10000], [lo + 70000, hi - 5000]], d1) == 65, "the seconds of the looks the archive recorded nothing in")

    # the rule, by hand
    flat = lambda ask, size=9000000, still=True: [(ask, size, still)] * 390
    sure, buy = [0.9] * 390, lambda asks, **kw: (purchase(sure, asks, **kw) or (None,))[:2]
    ok(buy(flat(8000)) == (60, 8000) and buy(flat(8300)) == (None,) and buy(flat(8300), edge=0.05) == (60, 8300) and
       buy(flat(400)) == buy(flat(9600)) == (None,) and buy(flat(500)) == (60, 500) and buy(flat(8000, 4999999)) == (None,) and
       buy(flat(8000, None)) == (None,) and buy(flat(8000, still=False)) == (None,) and
       buy(flat(8000, still=False), still=False) == (60, 8000) and buy(flat(8000), first=15) == (16, 8000),
       "the edge after the fee, the band, five shares, the standing ask")
    some = lambda at, base=9700: [(8000 if k in at else base, 9000000, True) for k in range(390)]
    ok(buy(some({100, 102})) == (None,) and buy(some({100, 101})) == (101, 8000) and buy(some({58, 59, 60})) == (60, 8000) and
       buy(some({378, 379})) == (379, 8000) and buy(some({379, 380})) == (None,) and buy(some({100, 101, 102}), late=1) == (102, 8000) and
       buy(some({100, 101}), late=1) == (None,), "two minutes running, inside the window; a minute late, no dearer")
    ok(money(True, 6000) == Fr(388, 1000) and money(False, 6000) == Fr(-612, 1000), "a share's money")

    # a listed market
    good = _market(d1, "s", "a", ["11", "12"], "close above", ["0", "1"], groupItemTitle="$1,205", question="Will X close above $1,205 on")
    row, why = class_of(good, "TSLA", "close above", (d1,))
    ok(why is None and row == {"day": d1, "stock": "TSLA", "kind": "close above", "slug": "s", "condition": "0x" + "a" * 64,
                               "tokens": ["11", "12"], "strike": "1205", "won": 1}, "a market as a row: %r" % (row,))
    ok([class_of(dict(good, **x), "TSLA", "close above", (d1,))[1] for x in (
        {"endDate": g.iso(d2 + 72000)}, {"endDate": g.iso(d1 + 75600)}, {"conditionId": "0x1"}, {"clobTokenIds": '["11","11"]'},
        {"outcomes": '["Up","Down"]'}, {"closed": False}, {"outcomePrices": '["0.5","0.5"]'}, {"groupItemTitle": "$1,210"},
        {"question": ""})] == ["another date"] + ["shape"] * 4 + ["result"] * 2 + ["strike"] * 2, "the reasons a market is no row")

    # the reading: by exact comparison, against the float formula
    def clusters(*sums):
        return {i: [("s", 0, 0, 5000, 6000000, Fr(x, 100 * k), 0.5, "up or down")] * k for i, (x, k) in enumerate(sums)}

    def t_float(sums, less=0.0):
        T, S, N = sum(x for x, _k in sums) / 100, 0.0, sum(k for _x, k in sums)
        for x, k in sums:
            S += (x / 100 - T / N * k) ** 2
        return (T - less * N) / math.sqrt(S * len(sums) / (len(sums) - 1))

    win = [(60 + 9 * (i % 4), 4 + i % 3) for i in range(12)]
    lose = [(-60 - 9 * (i % 4), 4 + i % 3) for i in range(12)]
    even = [((-1) ** i * 50 + 14, 4) for i in range(12)]
    dull = [((-1) ** i * 50 + 6, 4) for i in range(12)]
    under, over = ([((-1) ** i * 500 + m, 4) for i in range(12)] for m in (384, 392))       # t 2.547 and 2.600, 2.593 asked
    r = {name: reading_of(clusters(*x)) for name, x in (("win", win), ("lose", lose), ("even", even), ("dull", dull), ("few", win[:11]),
                                                        ("under", under), ("over", over))}
    ok([(r[x]["reading"], r[x]["decision"]) for x in ("win", "lose", "even", "dull", "few")] == [
        ("EARN", DECISIONS["EARN"]), ("NO EARN", DECISIONS["NO EARN"]), ("UNDECIDABLE", DECISIONS["PAPER"]),
        ("UNDECIDABLE", DECISIONS["UNDECIDABLE"]), ("UNDECIDABLE", DECISIONS["PAPER"])] and r["few"]["crit"] is None and
       reading_of({1: []})["reading"] == "UNDECIDABLE" and [r[x]["reading"] for x in ("under", "over")] == ["UNDECIDABLE", "EARN"],
       "the readings and their decisions")
    ok(all(abs(float(r[x]["t"]) - t_float(v)) < 1e-5 and abs(float(r[x]["t_cent"]) - t_float(v, 0.01)) < 1e-5
           for x, v in (("win", win), ("lose", lose), ("even", even), ("dull", dull))), "the t of the dates as clusters")

    # the modes themselves, each under its own hooks' policy, over a world of two dates: Gamma's pages, Binance's months and
    # the archive's hours of files made here
    price = {d: 50.0 for d in SESSIONS[8:20]}
    price.update({d1: 50.5, d2: 50.0})         # up a hundredth on the first date, down as much on the second
    month = lambda stock: {first(d) + k: p * (4 if stock == "NVDA" else 1) for d, p in price.items() for k in range(-3, 390)}
    up1, up2, st1, st2 = (_market(d1, "tsla-1", "1", ["101", "102"], "up or down", ["1", "0"]),
                          _market(d2, "tsla-2", "2", ["201", "202"], "up or down", ["1", "0"]),
                          _market(d1, "nvda-1", "3", ["301", "302"], "close above", ["1", "0"], groupItemTitle="$190",
                                  question="close above $190 on"),
                          _market(d1, "pltr-1", "4", ["401", "402"], "close above", ["0", "1"], groupItemTitle="$20",
                                  question="close above $20 on"))
    listed = {"10375": [{"markets": [up1]}, {"markets": [up2]}], "10953": [{"markets": [st1]}], "10501": [{"markets": []}] * PAGE + [{"markets": [st2]}]}
    at = lambda d, h, m, s=0.0: int((d + h * 3600 + m * 60 + s) * 1000)
    tape = [(at(d, 14, 20), 300, "0x" + c * 64, tok, "SELL", a, z, 0.01, a) for d, c, tok, a, z in (
        (d1, "1", "101", 0.60, 100), (d1, "1", "102", 0.45, 100), (d1, "3", "301", 0.90, 7), (d1, "3", "302", 0.45, 100),
        (d1, "4", "401", 0.50, 100), (d2, "2", "201", 0.45, 100), (d2, "2", "202", 0.96, 100))]
    tape += [(at(d2, h, m, s), 300, "0x" + "2" * 64, "202", "SELL", a, z, 0.01, best) for h, m, s, a, z, best in (
        (14, 50, 30, 0.70, 50, 0.70),       # fifty shares, and then this side alone is recorded no more till 15:01
        (15, 5, 30, 0.70, 50, 0.70),        # fifty again, and four seconds later the archive breaks off
        (15, 20, 1, 0.70, 0, 0.96),         # and comes back to find them gone
        (16, 0, 30, 0.70, 3, 0.70),         # three shares
        (16, 10, 30, 0.70, 50, 0.70),       # fifty, gone two seconds
        (16, 11, 2, 0.70, 0, 0.80),         # after the minute's end
        (16, 11, 40, 0.80, 60, 0.80))]
    # beside them a change deep in each side's book every four seconds it is recorded in: the seconds after 14:00
    pulse = [(d1, "1", "101", 0.60, 0, 21600), (d1, "1", "102", 0.45, 0, 21600), (d1, "3", "301", 0.90, 0, 21600),
             (d1, "3", "302", 0.45, 0, 21600), (d1, "4", "401", 0.50, 0, 21600), (d2, "2", "201", 0.45, 0, 3938),
             (d2, "2", "201", 0.45, 4800, 21600), (d2, "2", "202", 0.96, 0, 3030), (d2, "2", "202", 0.96, 3660, 3930),
             (d2, "2", "202", 0.96, 4801, 7230), (d2, "2", "202", 0.70, 7230, 7862), (d2, "2", "202", 0.80, 7862, 21600)]

    def beats(d, h):
        lo = (h - 14) * 3600
        return [(at(d, 14, 0, max(a, lo) + 2), at(d, 14, 0, min(b, lo + 3600)), "0x" + c * 64, tok, ask)
                for day, c, tok, ask, a, b in pulse if day == d and max(a, lo) + 2 < min(b, lo + 3600)]

    asked = []

    def fake_grab(url, dest, **_kw):
        asked.append(url)
        host, name = urllib.parse.urlsplit(url).hostname, url.rsplit("/", 1)[1]
        if host == BINANCE:
            stock = name.split("USDT")[0]
            if stock not in ("TSLA", "NVDA"):
                return None
            _zip(dest, {m: p for m, p in month(stock).items() if time.strftime("%m", time.gmtime(m * 60)) == name[-6:-4]})
        else:
            d, h = [(d, h) for d in (d1, d2) for h in HOURS if hour_name(d, h) in name][0]
            _hour(con, dest, [x for x in tape if (d + h * 3600) * 1000 <= x[0] < (d + h * 3600 + 3600) * 1000], beats(d, h))
        return os.path.getsize(dest), g.sha256_file(dest)

    class World:
        retries = {}

        def get(self, url):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
            a = int(q["offset"])
            return json.dumps(listed.get(q["series_id"], [])[a:a + int(q["limit"])]).encode("ascii")

    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate", "git",
             "floor_check", "DAYS")
    held_g, st, days = {name: getattr(g, name) for name in names}, {}, (d1, d2)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40, "floor_check": lambda: None,
            "DAYS": days}
    by_hand = [["nvda-1", 0, at(d1, 14, 31) // 1000, 9000, 7000000], ["tsla-1", 0, at(d1, 14, 31) // 1000, 6000, 100000000],
               ["tsla-2", 1, at(d2, 16, 12) // 1000, 8000, 60000000]]
    total = money(True, 9000) + money(True, 6000) + money(False, 8000)
    ours, done = {x: globals()[x] for x in ("SET", "REH", "EXPECTED", "CLOSES", "TMP", "grab")}, []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = World
        globals().update(SET=days, REH=days, EXPECTED=(4, 2482, 1885, 3, 2, k0.fr_text(total)), CLOSES=root + "/closes.jsonl.gz",
                         TMP=root + "/hour.parquet", grab=fake_grab)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", mode_census), ("recensus", mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(here["RUN"] + "/score.json", encoding="utf-8") as fh:
            doc = json.load(fh)
        ok([f[:5] for x in doc["by_date"].values() for f in x["list"]] == by_hand and doc["purchases"] == 3 and
           Fr(doc["a_share"]) == total / 3 and st["census"]["rows"] == 4, "the world's three purchases, by hand: %r" % (doc["by_date"],))
        broke = [(x["breaks"], x["unrecorded_s"]) for x in census(here["RUN"] + "/" + g.FRAME, None, here["RUN"] + "/" + g.CENSUS)[
            "per_day"].values()]
        ok(broke == [(0, 0), (1, 867)], "the world's one break, of 867 seconds: %r" % (broke,))
        ok([doc["variants"][name]["purchases"] for name, _t in VARIANTS] == [3, 3, 3, 3, 3, 3] and
           doc["variants"]["whether or not the ask stands"]["paid"] == "0.733" and doc["parts"]["Fridays"]["purchases"] +
           doc["parts"]["other days"]["purchases"] == 3 and doc["parts"]["up or down"]["purchases"] == 2, "the variants and the parts")
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            packed = json.load(fh)
        ok(packed["assets_n"] == 8 and all(g.sha256_file(os.path.join(g.RELEASE_DIR, x["asset"])) == x["sha256"] for x in packed["assets"])
           and len(read_gz(g.RELEASE_DIR + "/tz90b-states.jsonl.gz")) == 12 + st["census"]["states"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET), "the Release's eight assets, the hours joined into one file")
        before, kept = len(asked), g.sha256_file(here["RUN"] + "/" + g.CENSUS)
        os.remove(state_path(here["RUN"], d2, 16))
        mode_census()
        ok(asked[before:] == ["https://%s/pmxt/v2/polymarket_orderbook_%s.parquet" % (ARCHIVE, hour_name(d2, 16))] and
           st["census"]["sha256"] == kept and len([x for x in asked if BINANCE in x]) == 56, "a run cut short asks for what it lacks alone")
        up2["outcomePrices"] = '["0","1"]'
        g.RUN = root + "-again"
        shutil.rmtree(g.RUN)
        shutil.copytree(here["RUN"] + "/states", g.RUN + "/states")
        mode_frame()
        mode_census()
        ok(st["census"]["sha256"] == kept and st["frame"]["sha256"] != g.sha256_file(here["RUN"] + "/" + g.FRAME),
           "the census is the same whatever the results")
        globals().update(EXPECTED=(4, 2482, 1885, 3, 3, k0.fr_text(total)))
        ok("G-REHEARSAL 5 of 6" in says(mode_rehearse), "one figure off is BLOCKED")
        st.clear()
        ok("no pass of rehearse" in says(mode_frame), "no market of the set before the rehearsal")
    finally:
        k0.Net = OURS["Net"]
        globals().update(ours)
        for name, value in held_g.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"], "every mode under its own policy")
    g.load_state, kept = lambda: {}, g.load_state
    try:
        gate = [says(mode_score), says(mode_pack)]
    finally:
        g.load_state = kept
    ok(all("no G-REHEARSAL or DETERMINISM PASS" in x for x in gate), "no result is read before the passes")

    # the guards: hosts by mode, writes in the tree alone; the map in force
    asks = {GAMMA: ("rehearse", "frame", "census"), BINANCE: ("rehearse", "frame", "census"),
            ARCHIVE: ("rehearse", "frame", "census"), PYPI: ("library",)}
    modes = ("library", "rehearse", "frame", "census", "recensus", "score", "pack", "fingerprint", "selftest", "number")
    ok(all((g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None) == (m in allowed) == (
        g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None and k0.policy(g.K0_MODE[m], "urllib.Request", (
        "https://%s/x" % h,), WORK) is None) for h, allowed in asks.items() for m in modes) and
       g.policy("census", "urllib.Request", ("https://clob.polymarket.com/x",)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       g.policy("frame", "open", ("/var/lib/wx1-paper/x", "wb", 0)) and all(
           g.policy(m, "open", (os.devnull, "r", 0)) is None for m in modes), "requests and writes by mode")
    text = ("**Revision string:** `%s`\n" + t.ANCHOR + "\n" + "".join("| `%s` — x | `%s` |\n" % x for x in sorted(k0.ANCHORS.items())) +
            "**This revision's table holds 1 rows — 1 `frozen`, 0 `tracked`, 0 `reported`**\n| `a.py` | 1 | 2 | frozen | `" + "0" * 64 + "` |\n")
    ok([t.map_reading(text % x)[1] for x in ("2026-12-26-b", "2026-12-27-a", "2026-12-26-a")] == [True, True, False] and
       not t.map_reading((text % "2026-12-26-b").replace(t.ANCHOR, ""))[1], "the map in force: its revision and the words this TZ waits by")
    ok(len(EXPECTED) == len(FIGURES) == 6 and Fr(EXPECTED[-1]) > 0 and len(release_plan()) == 8 and all(
        x[0].startswith("tz90b-") and k0._under(x[1], WORK) for x in release_plan()), "the rehearsal's figures; the Release's assets")
    con.close()
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in ("-set.json", "-notes.md"):
        os.remove(root + name)
    out("SELFTEST PASS: %d checks" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": t.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "library": mode_library,
             "selftest": mode_selftest, "rehearse": mode_rehearse, "frame": mode_frame, "census": mode_census,
             "recensus": mode_recensus, "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify,
             "reclaim": lambda *x: k0.mode_reclaim(list(x))}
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
