#!/usr/bin/env python3
"""TZ-92 - SE2's gate: in Polymarket's daily "up or down" markets on single stocks, does buying the side whose displayed ask
stands seven cents or more under the chance that the stock's own public price gives it, held to settlement, earn after the
taker's fee? One look over the thirty-eight sessions of 2026-08-24 to 2026-10-15, whose quotes, trades and results no one had
read when this file was committed. The quotes are PMData's record of every change of every book, read under the Boss's own key
and its personal licence, and never published; the stock's price is Binance's index of it, in dollars, minute by minute.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-92
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    library         DuckDB's wheel by its SHA-256, unpacked in the work tree: the archive's files are Parquet
    selftest        this file's checks; no request
    rehearse        a date read already: TZ-90b's own books against the Architect's figures, then PMData's against them
    frame census    the set's markets; then their books and the rule's purchases, free of results (G-FRAME, G-CENSUS)
    recensus        both again from what the run kept, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set, no book of the archive's in it; and the books as one file, for this host alone
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: files.pythonhosted.org in library; gamma-api.polymarket.com, data.binance.vision, api.pmdata.dev - the one asked with
the key, six hundred files at most - and TZ-90b's Release at GitHub in rehearse, frame and census; GitHub's in verify; git
against origin. It writes under /root/tz92-work/ and, in reclaim, new files in /root/btc-forensics/. The key is read from
/root/pmdata.key, sent to its own host alone and written nowhere. Exit 0: every assert of the mode held. Exit 1: one failed.

The rule, the chance, the census, the reading and the modes are the committed research/tz90b-se0-stocks.py's, loaded by its
SHA-256 and executed as they stand. Written for CryptoTZ/TZ-92-se2-stocks-past.md; the TZ is the specification.
"""

import collections
import gzip
import hashlib
import http.client
import io
import json
import os
import re
import resource
import shutil
import sys
import tarfile
import time
import types
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz92: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz92-se2-stocks.py"
SE0 = ("tz90b-se0-stocks.py", "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6")
WORK = "/root/tz92-work"


def load():
    """TZ-90b's committed instrument, executed from the very bytes whose SHA-256 is asserted; it loads the three under it so."""
    path = os.path.join(HERE, SE0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == SE0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, SE0[1])
    mod = types.ModuleType("tz90b")
    mod.__file__ = path
    sys.modules["tz90b"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


s = load()
t, g, k0, out, was, DAY = s.t, s.g, s.k0, s.out, s.WORK, s.DAY

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

t.ANCHOR = "SE2's gate waits for TZ-92"      # the words of the map in force that say this TZ has not run
_day = lambda x: t.dates_of(x)[0]
_shut = t.dates_of("MAY 25 SEP 7")           # the exchange's holidays inside the two spans
SESSIONS = tuple(d for a, b in (("MAY 11", "JUN 2"), ("AUG 3", "OCT 15")) for d in range(_day(a), _day(b) + DAY, DAY)
                 if time.gmtime(d).tm_wday < 5 and d not in _shut)
SET = tuple(d for d in SESSIONS if d >= _day("AUG 24"))       # the latest thirty-eight sessions no one has read
REH = (_day("JUN 2"),)                       # read already (map section 5): the PMXT archive recorded it whole
SERIES = tuple(x for x in s.SERIES if "strikes" not in x[1]) + (("11979", "spcx-daily-up-or-down", "SPCX"),)
STOCKS = tuple(sorted(y for _n, _s, y in SERIES))
MONTHS = ("05", "06", "08", "09", "10")
HOURS = (0,)                                 # a date's states stand in one file: a market's day is one file of the archive's
PMDATA, KEY = "api.pmdata.dev", "/root/pmdata.key"
QUOTA = 600                                  # files the archive sends a free account at its start, a second asking charged too
REFUSALS = {401: "the key is not one of the archive's", 403: "the account may not ask for this file",
            429: "the account's downloads are used up"}
BREAK_MS = 30000                             # with no change of any of a date's fifteen books for so long the archive broke off
HELD_MIN, DATE_MIN = 541, 12                 # books of the set's 570, and of each date's 15, that the census asks for
MIN_DATES = 20                               # dates with a purchase: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/80 for 20 to 38 dates, their degrees of freedom one less; the tails at most 1/80
T_CRIT = dict(enumerate("2.433440212 2.423116540 2.413845017 2.405472747 2.397875065 2.390949316 2.384610201 2.378786267 "
                        "2.373417201 2.368451750 2.363846074 2.359562459 2.355568283 2.351835181 2.348338378 2.345056135 "
                        "2.341969300 2.339060933 2.336315997".split(), 20))
# the rehearsal: TZ-90b's Release, the PMXT archive's books of the date; the figures by the Architect's own program over it
OLD = "https://github.com/seahomebatumi-ai/btc-5m-twap/releases/download/tz-90b-se0-inputs/"
OLD_FRAME = ("tz90b-frame.jsonl.gz", 216166, "c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb")
OLD_STATES = ("tz90b-states.jsonl.gz", 13939622, "d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e")
OLD_BREAK_MS = s.BREAK_MS
FIGURES = ("markets", "looks", "purchases", "won", "money")
EXPECTED = (14, 8322, 4, 4, "6848699/5000000")
AGREE = Fr(9, 10)                            # of the old looks, those PMData has an ask at too; of those, the asks equal
L2, SPENT, OLD_ROOT = WORK + "/l2", WORK + "/spent.jsonl", WORK + "/old"

# ---- TZ-90b's instrument and the three under it, pointed at this TZ ---------------------------------------------------


def moved(value):
    """A path of TZ-90b's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


SOURCES = (s.GAMMA, s.BINANCE, PMDATA) + g.GH_HOSTS
OURS = dict(s.OURS, UA="btc-5m-twap-tz92", HEADERS=dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz92"}), NUMBER="TZ-92-",
            OWN_TZ="CryptoTZ/TZ-92-se2-stocks-past.md", BRANCH="tz-92-se2-stocks-past", TAG="tz-92-se2-inputs",
            MAP_REVISION="2026-12-26-c", PYFILE=PYFILE, DAYS=SET, HOSTS=SOURCES + (s.PYPI,),
            NET={**s.OURS["NET"], "rehearse": SOURCES, "frame": SOURCES, "census": SOURCES})
for _module in (g, k0, s):
    for _name, _value in list(vars(_module).items()):
        if moved(_value) != _value:
            setattr(_module, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
t.settle(OURS)
t.OURS = s.OURS = OURS
_terms = {"SET": SET, "REH": REH, "SESSIONS": SESSIONS, "SERIES": SERIES, "STOCKS": STOCKS, "MONTHS": MONTHS, "HOURS": HOURS,
          "BREAK_MS": BREAK_MS, "MIN_DATES": MIN_DATES, "T_CRIT": T_CRIT}
vars(s).update(_terms)
OPEN_M, MINUTES, FIRST, LAST = s.OPEN_M, s.MINUTES, s.FIRST, s.LAST


# ---- the stock's own price, in dollars (TZ-92 section 1.2) ------------------------------------------------------------


def price_url(what, month):
    kind = "spot/monthly/klines" if what == "USDC" else "futures/um/monthly/indexPriceKlines"
    return "https://%s/data/%s/%sUSDT/1m/%sUSDT-1m-2026-%s.zip" % (s.BINANCE, kind, what, what, month)


def usdc_of(path):
    """A month's file of USDC's price in USDT: {the minute: its close}. Its instants are microseconds, the index's milliseconds."""
    with zipfile.ZipFile(path) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        rows = [x.split(b",") for x in z.read(z.namelist()[0]).splitlines()]
    return {int(f[0]) // 60000000: float(f[4]) for f in rows if f[0].isdigit()}


def in_dollars(rows, usdc):
    """Sessions of the index's closes, which are in USDT, over USDC's close of the same minute, a minute with none at the last
    before it: the stock's price in dollars, to a millionth. Pure."""
    got = []
    for r in rows:
        first = r["day"] // 60 + OPEN_M
        rate, c = next(usdc[m] for m in range(first, first - 1440, -1) if m in usdc), []
        for k, v in enumerate(r["c"]):
            rate = usdc.get(first + k, rate)
            c.append(round(v / rate, 6))
        got.append(dict(r, c=c))
    return got


def closes(live=True):
    """Every stock's sessions in dollars, read once from Binance's archive and kept with the address, bytes and SHA-256 of each
    file they came from: {(stock, day): [390 closes]}."""
    if not os.path.exists(s.CLOSES):
        assert live, "BLOCKED: %s is not kept" % s.CLOSES
        lines, zpath, usdc = [], WORK + "/month.zip", None
        for m in MONTHS:
            for y in ("USDC",) + STOCKS:
                got = s.grab(price_url(y, m), zpath)
                lines.append({"url": price_url(y, m), "bytes": got and got[0], "sha256": got and got[1]})
                assert got or y != "USDC", "BLOCKED: no file of USDC's price in 2026-%s" % m
                if y == "USDC":
                    usdc = usdc_of(zpath)
                elif got:
                    lines += in_dollars(s.closes_of(zpath, y), usdc)
                if got:
                    os.remove(zpath)
        s.write_gz(s.CLOSES, lines)
    lines = s.read_gz(s.CLOSES)
    files = [x for x in lines if "url" in x]
    out("closes: %d files of Binance's minutes, %d absent; %d sessions of %d stocks; sha256 %s" % (
        len(files), sum(x["sha256"] is None for x in files), len(lines) - len(files), len(STOCKS), g.sha256_file(s.CLOSES)))
    return {(x["stock"], x["day"]): x["c"] for x in lines if "url" not in x}


# ---- the archive's books (TZ-92 section 1.3) --------------------------------------------------------------------------


def the_key():
    """The archive's key, from the file the Boss typed it into: his alone to read, and named in no message."""
    assert os.path.exists(KEY), "BLOCKED: %s does not stand" % KEY
    assert not os.stat(KEY).st_mode & 0o077, "BLOCKED: %s may be read by others" % KEY
    with open(KEY, encoding="ascii") as fh:
        key = fh.read().strip()
    assert re.fullmatch(r"[!-~]{8,512}", key), "BLOCKED: %s holds no key" % KEY
    return key


def l2_url(d, slug):
    return "https://%s/v1/polymarket/l2/%s/%s.parquet" % (PMDATA, time.strftime("%Y/%m/%d", time.gmtime(d)), slug)


def spent():
    """Files the archive has sent this run, every one of them charged."""
    if not os.path.exists(SPENT):
        return 0
    with open(SPENT, "rb") as fh:
        return sum(1 for _ in fh)


def fetch(d, slug, dest, tries=5, sleep=time.sleep):
    """One market's book of one day, whole, onto the disk: (its bytes, its SHA-256), or None where the archive has none. A file
    sent is written down as spent before its body is read; a refusal that asking again cannot mend is BLOCKED at once."""
    url, why = l2_url(d, slug), None
    for n in range(1, tries + 1):
        assert spent() < QUOTA, "BLOCKED: %d files sent, all that the free account is given" % spent()
        assert k0.free_bytes() >= k0.DISK_FLOOR + (1 << 28), "BLOCKED: %d bytes free" % k0.free_bytes()
        try:
            asked = urllib.request.Request(url, headers={"User-Agent": OURS["UA"], "api_key": the_key()})
            with urllib.request.urlopen(asked, timeout=120) as r:
                with open(SPENT, "a", encoding="ascii") as fh:
                    fh.write(json.dumps({"at": g.utc(time.time()), "url": url}) + "\n")
                want, body = r.headers.get("Content-Length"), r.read()
            if want in (None, str(len(body))) and len(body) > 8 and body[:4] == body[-4:] == b"PAR1":
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                k0.write_atomic(dest, body)
                return len(body), g.sha256_bytes(body)
            why = "%d bytes of %s, no whole file" % (len(body), want)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            assert e.code not in REFUSALS, "BLOCKED: %s answers HTTP %d: %s" % (PMDATA, e.code, REFUSALS[e.code])
            why = "HTTP %d" % e.code
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, ConnectionError, OSError) as e:
            why = type(e).__name__
        out("%s: %s, try %d of %d" % (slug, why, n, tries))
        sleep(min(60, 5 * 2 ** n))
    raise AssertionError("BLOCKED: %s of %s: not whole in %d tries" % (slug, g.iso(d)[:10], tries))


# the changes of one book in the archive's own order, which it says is the order to replay them in; never a market's result
ROWS_SQL = """
select file_row_number, epoch_ms(timestamp), epoch_ms(local_timestamp) - epoch_ms(timestamp), event_type = 'book', best_ask::double, best_bid::double,
       pc_price::double, pc_size::double, pc_side = 'SELL', ask_prices, ask_sizes, bid_prices, bid_sizes
from read_parquet(?, file_row_number = true) where event_type in ('book', 'price_change')"""


def in_order(cursor):
    """A query's rows as they come, each asserted to stand later in the file than the one before, and its number taken off: no
    sort holds a day's book in memory at once."""
    last = -1
    for x in iter(cursor.fetchone, None):
        assert x[0] > last, "BLOCKED: a book's rows came out of the file's order"
        last = x[0]
        yield x[1:]


def replay(rows, i, d, seconds):
    """A market's book replayed: its two sides' states at the end of each minute of the session, laid as TZ-90b's are. The file
    is the first side's book; the second's asks are its bids seen from the other end, one less the price at the same size. The
    best prices are the venue's own after each change, the size at them the kept book's; a side with no order asks one dollar.
    `seconds` gathers the first and the last change of each second, over the date's markets. Pure but for it."""
    lo, hi = (d + (OPEN_M - 10) * 60) * 1000, (d + (OPEN_M + MINUTES + 10) * 60) * 1000
    price = lambda v: None if v is None or v != v else round(v * 10000)
    asks, bids, by_u = {}, {}, {}
    for at, lag, whole, a, b, p, z, sell, *levels in rows:
        if whole:
            asks, bids = ({price(x): round(y * 1000000) for x, y in zip(levels[k] or (), levels[k + 1] or ()) if y} for k in (0, 2))
            a, b = min(asks, default=None), max(bids, default=None)
        else:
            side, p, z, a, b = asks if sell else bids, price(p), round((z or 0) * 1000000), price(a), price(b)
            if z:
                side[p] = z
            else:
                side.pop(p, None)
        if not lo < at <= hi:
            continue
        a, b = a or 10000, b or 0
        x = by_u.setdefault((at + 59999) // 60000 - d // 60, [None] * 7 + [0, 0])
        x[:5] = a, b, at, asks.get(a), bids.get(b)
        if (at + 59999) % 60000 < s.STAND_MS:
            x[5], x[6] = max(x[5] or 0, a), min(b if x[6] is None else x[6], b)
        x[7], x[8] = max(x[7], lag), x[8] + 1
        k = at // 1000
        seconds[k] = (min(at, seconds[k][0]), max(at, seconds[k][1])) if k in seconds else (at, at)
    got = []
    for o in (0, 1):
        for u, (a, b, at, za, zb, xa, xb, lag, n) in sorted(by_u.items()):
            a, b, z, x = (a, b, za, xa) if o == 0 else (10000 - b, 10000 - a, zb, None if xb is None else 10000 - xb)
            got.append([i, o, u, a, b, at, z, None if z is None else a, None if z is None else at, x, lag, n])
    return got


def read_market(path, i, d, seconds):
    """replay of a file, read under each of TZ-90b's memories in turn; another error of the reader's named, its digits struck out."""
    for megabytes in s.MEMORY:
        con, mine = s.database(megabytes), dict(seconds)
        try:
            con.execute("set preserve_insertion_order = true")
            got = replay(in_order(con.execute(ROWS_SQL, [path])), i, d, mine)
            seconds.update(mine)
            return got
        except sys.modules["duckdb"].OutOfMemoryException as e:
            out("%s: %d MB were not enough: %s" % (os.path.basename(path), megabytes, str(e).split("\n")[0]))
        except sys.modules["duckdb"].Error as e:
            raise AssertionError("BLOCKED: a book of %s was not read: %s: %s" % (
                g.iso(d)[:10], type(e).__name__, re.sub(r"\d", "#", str(e).split("\n")[0]))) from None
        finally:
            con.close()
    raise AssertionError("BLOCKED: %s asks DuckDB for more than %d MB" % (path, s.MEMORY[-1]))


def gather(days, rows_by_day, root, clock=time.monotonic):
    """The books of the days' markets, each asked for once and kept, and each date's states as one file: at its head the files
    it was read from and the stretches they record. A date kept before is not read again, nor a book asked for twice."""
    todo = [d for d in days if rows_by_day.get(d) and not os.path.exists(s.state_path(root, d, HOURS[0]))]
    os.makedirs(os.path.join(root, "states"), exist_ok=True)
    for n, d in enumerate(todo, 1):
        files, lines, seconds, t0, new = [], [], {}, clock(), spent()
        for i, r in enumerate(rows_by_day[d]):
            path = os.path.join(L2, g.iso(d)[:10], r["slug"] + ".parquet")
            got = (os.path.getsize(path), g.sha256_file(path)) if os.path.exists(path) else fetch(d, r["slug"], path)
            files.append([r["slug"]] + list(got or (None, None)))
            if got:
                lines += read_market(path, i, d, seconds)
        sizes = [f[1] for f in files if f[1]]
        s.write_gz(s.state_path(root, d, HOURS[0]), [
            {"url": "https://%s/v1/polymarket/l2/" % PMDATA, "bytes": sum(sizes), "files": files,
             "sha256": g.sha256_bytes(json.dumps(files).encode("ascii")), "seen": s.stretches(sorted(seconds.values()))}] + lines)
        out("books %s: %d of %d markets, %d bytes, %d asked for, %d states, %.1f s; %d of %d; %d of %d files spent" % (
            g.iso(d)[:10], len(sizes), len(files), sum(sizes), spent() - new, len(lines), clock() - t0, n, len(todo), spent(), QUOTA))
    return len(todo)


def books_and_census(days, root, fpath, label):
    """TZ-90b's hours_and_census, over this archive's books: every book the rule needs, or as many as the TZ asks."""
    closes()
    gather(days, s.by_day_of(fpath, days), root)
    s.ROOT[0] = root
    held = {d: sum(f[1] is not None for f in s.read_head(s.state_path(root, d, HOURS[0]))["files"]) for d in days}
    out("%s books: %d held; by date %s" % (label, sum(held.values()), json.dumps({g.iso(d)[5:10]: k for d, k in held.items()})))
    if days == s.SET:
        assert sum(held.values()) >= HELD_MIN and min(held.values()) >= DATE_MIN, "BLOCKED: G-CENSUS: %d books of the set, %d of " \
            "its poorest date" % (sum(held.values()), min(held.values()))
    sm = s.census(fpath, None, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d of them without a chance; %d states, %d looks, %d purchases" % (
        label, sm["rows"], sm["blind"], sm["states"], sm["looks"], sm["fills"]))
    for d, x in sm["per_day"].items():
        out("%s census: %s, label-free: %s" % (label, d[:10], json.dumps(x, sort_keys=True)))
    return sm


# ---- the rehearsal (TZ-92 section 1.5) --------------------------------------------------------------------------------


def old_books(d, rows, root):
    """The date's states of these markets by the PMXT archive, out of TZ-90b's own Release, laid as one date of this file's."""
    os.makedirs(root + "/states", exist_ok=True)
    for name, size, sha in (OLD_FRAME, OLD_STATES):
        path = os.path.join(root, name)
        got = (os.path.getsize(path), g.sha256_file(path)) if os.path.exists(path) else s.grab(OLD + name, path)
        assert got == (size, sha), "BLOCKED: %s is %s" % (name, got)
    then = [r["slug"] for r in s.read_gz(os.path.join(root, OLD_FRAME[0])) if r["day"] == d]
    place = {then.index(r["slug"]): i for i, r in enumerate(rows)}
    seen, lines, here = [], [], False
    with gzip.open(os.path.join(root, OLD_STATES[0]), "rt", encoding="ascii") as fh:
        for x in fh:
            if x[0] == "{":
                x = json.loads(x)
                here = "_%sT" % g.iso(d)[:10] in x["url"]
                seen += x["seen"] if here else []
            elif here:
                x = json.loads(x)
                if x[0] in place:
                    lines.append([place[x[0]]] + x[1:])
    s.write_gz(s.state_path(root, d, HOURS[0]), [{"url": OLD, "bytes": size, "sha256": sha, "seen": sorted(seen)}] +
               sorted(lines, key=lambda x: x[:3]))


def asks_by_look(root, d, break_ms):
    """{(market, side): [(the ask, the size there)] at the rule's looks}, under breaks of so many milliseconds."""
    s.BREAK_MS = break_ms
    try:
        ends = [b for _a, b in s.stretches(sorted(s.read_head(s.state_path(root, d, HOURS[0]))["seen"]))]
    finally:
        s.BREAK_MS = BREAK_MS
    return {side: [x[:2] for x in s.asks_of(by_u, d, ends)[FIRST:LAST + 1]] for side, by_u in s.sides_of(root, d)}


def agreement(new, old):
    """(Looks the old archive has an ask at, those the new has one at too, of these the asks equal, the asks within a cent, and
    of the equal ones that both know the size at, all and the equal sizes.) Pure."""
    n = collections.Counter()
    for side, theirs in old.items():
        for (a, z), (b, y) in zip(theirs, new.get(side) or [(None, None)] * len(theirs)):
            n["old"] += a is not None
            if a is not None and b is not None:
                n["both"] += 1
                n["equal"] += a == b
                n["near"] += abs(a - b) <= 100
                n["sized"] += a == b and None not in (z, y)
                n["same"] += a == b and None not in (z, y) and z == y
    return tuple(n[k] for k in ("old", "both", "equal", "near", "sized", "same"))


def figures(fpath, cpath, sm, days):
    fs = [f for x in s.books_money(fpath, cpath, days)[s.VARIANTS[0][0]].values() for f in x]
    return sm["rows"], sm["looks"], len(fs), sum(f[5] > 0 for f in fs), k0.fr_text(sum((f[5] for f in fs), Fr(0)))


def mode_rehearse():
    """G-REHEARSAL: a date read already. The rule over the PMXT archive's books, out of TZ-90b's Release, against the figures of
    the Architect's own program; then PMData's books of the same markets against those, look by look."""
    g.floor_check()
    the_key()
    _rows, _why, fpath, _n = s.frame_and_hours(REH, g.REH, "rehearsal")
    closes()
    d, rows = REH[0], s.by_day_of(fpath, REH)[REH[0]]
    old_books(d, rows, OLD_ROOT)
    s.ROOT[0], s.BREAK_MS = OLD_ROOT, OLD_BREAK_MS
    try:
        sm = s.census(fpath, None, os.path.join(OLD_ROOT, g.CENSUS))
    finally:
        s.BREAK_MS = BREAK_MS
    mine = figures(fpath, os.path.join(OLD_ROOT, g.CENSUS), sm, REH)
    for name, a, b in zip(FIGURES, mine, EXPECTED):
        out("G-REHEARSAL %-9s %s, the Architect's %s: %s" % (name, a, b, "equal" if a == b else "DIFFERENT"))
    assert mine == EXPECTED, "BLOCKED: G-REHEARSAL %d of %d" % (sum(a == b for a, b in zip(mine, EXPECTED)), len(FIGURES))
    sm = books_and_census(REH, g.REH, fpath, "rehearsal")
    ours = figures(fpath, os.path.join(g.REH, g.CENSUS), sm, REH)
    got = agreement(asks_by_look(g.REH, d, BREAK_MS), asks_by_look(OLD_ROOT, d, OLD_BREAK_MS))
    out("G-REHEARSAL the two archives: %d looks with an ask in the PMXT's, %d of them in PMData's too, %d of these asks equal, %d "
        "within a cent; of %d sizes both know %d equal; the rule buys %d there and %d here" % (got + (mine[2], ours[2])))
    assert got[1] >= AGREE * got[0] and got[2] >= AGREE * got[1] > 0, "BLOCKED: G-REHEARSAL: the two archives do not agree"
    k0.write_once(os.path.join(g.REH, "rehearsal.json"), json.dumps(
        {"date": g.iso(d)[:10], "old": dict(zip(FIGURES, mine)), "new": dict(zip(FIGURES, ours)),
         "looks": dict(zip(("old", "both", "equal", "near", "sized", "same"), got))}, sort_keys=True, indent=1).encode("ascii") + b"\n")
    for name, _size, _sha in (OLD_FRAME, OLD_STATES):
        os.remove(os.path.join(OLD_ROOT, name))      # their own Release holds them
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": len(FIGURES)}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal; the two archives agree" % (len(FIGURES), len(FIGURES)))


# ---- the reading and the Release (TZ-92 sections 1.4 and 3.4) ---------------------------------------------------------


def parts_of(mine):
    """The rule's purchases by parts, which decide nothing. Pure."""
    close = (OPEN_M + MINUTES) * 60
    cuts = [("2026-%02d" % m, lambda d, f, m=m: time.gmtime(d).tm_mon == m) for m in (8, 9, 10)]
    cuts += [("Fridays", lambda d, f: time.gmtime(d).tm_wday == 4), ("other days", lambda d, f: time.gmtime(d).tm_wday != 4)]
    cuts += [("three hours or more before the close", lambda d, f: close + d - f[2] >= 10800),
             ("less than three", lambda d, f: close + d - f[2] < 10800)]
    cuts += [("asks under 0.50", lambda d, f: f[3] < 5000), ("asks from 0.50", lambda d, f: f[3] >= 5000),
             ("up", lambda d, f: f[1] == 0), ("down", lambda d, f: f[1] == 1),
             ("fifty shares or more at the ask", lambda d, f: f[4] >= 50000000)]
    return {name: s.line_of({d: [f for f in fs if keep(d, f)] for d, fs in mine.items()}) for name, keep in cuts}


_score_doc = s.score_doc


def score_doc(frame_path, census_path, days):
    """TZ-90b's, its list of purchases cut to what this rule did - the market, the side, the price paid, the money, the chance: when
    it stood and how much of it are the archive's own figures, kept in the census and published nowhere."""
    doc = _score_doc(frame_path, census_path, days)
    for x in doc["by_date"].values():
        x["list"] = [[f[0], f[1], f[3], f[5], f[6]] for f in x["list"]]
    return doc


def release_plan():
    """(asset name, its source, whether it is gzipped here). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz92-frame.jsonl.gz", os.path.join(run, g.FRAME), True), ("tz92-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz92-closes.jsonl.gz", s.CLOSES, False), ("tz92-files.jsonl.gz", os.path.join(run, "files.jsonl"), True),
            ("tz92-score.json", os.path.join(run, "score.json"), False), ("tz92-rehearsal.json", os.path.join(reh, "rehearsal.json"), False)]


def keep_books(dest):
    """Every book the archive sent, as one file of fixed bytes: (its files, its bytes, its SHA-256). It leaves this host nowhere."""
    n = 0
    with tarfile.open(dest + ".tmp", "w", format=tarfile.USTAR_FORMAT) as tar:
        for day in sorted(os.listdir(L2)):
            for name in sorted(os.listdir(os.path.join(L2, day))):
                path = os.path.join(L2, day, name)
                info = tarfile.TarInfo("%s/%s" % (day, name))
                info.size, info.mode = os.path.getsize(path), 0o600
                with open(path, "rb") as fh:
                    tar.addfile(info, fh)
                n += 1
    sha = k0.finish_once(dest + ".tmp", dest)
    return n, os.path.getsize(dest), sha


def mode_pack():
    """The Release's set - results, prices and names, none of the archive's books - and the books for the forensic store."""
    st = g.load_state()
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    heads = [(g.iso(d)[:10], f) for r, days in ((g.REH, REH), (g.RUN, s.SET)) for d in days
             for f in s.read_head(s.state_path(r, d, HOURS[0]))["files"]]
    k0.write_once(os.path.join(g.RUN, "files.jsonl"), b"".join(
        k0.jline({"date": day, "slug": f[0], "bytes": f[1], "sha256": f[2]}) for day, f in heads))
    out("KEPT: %d books, %d bytes, sha256 %s: tz92-books.tar, for this host alone" % keep_books(os.path.join(WORK, "tz92-books.tar")))
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, packed in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if packed:
            k0.gz_file_once(src, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-26s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("ascii") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-92, SE2's gate on Polymarket's daily up-or-down markets of fifteen stocks, %d sessions of 2026-08-24 to 2026-10-15: the "
        "markets and their results from Gamma, the stocks' prices in dollars by minute from Binance's public archive, the score, the "
        "rehearsal's figures, and the names, bytes and SHA-256 of the order books the gate was read from. The books are PMData's "
        "(pmdata.dev), read under a personal licence that forbids their redistribution, and are not here. Instrument "
        "research/%s at %s, over research/%s.\n" % (len(SET), PYFILE, commit, SE0[0])).encode("ascii"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


_ours = {"closes": closes, "gather": gather, "hours_and_census": books_and_census, "parts_of": parts_of, "score_doc": score_doc}
vars(s).update(_ours)                        # in the places of TZ-90b's, whose modes call them by these names


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _parquet(con, path, rows):
    """A file as the archive writes it: (the venue's millisecond, the lag, the type, best ask, best bid, price, size, side[, asks'
    prices and sizes, bids' prices and sizes[, the winner]])."""
    con.execute("create or replace temp table ev (n bigint, market_slug varchar, timestamp timestamp, local_timestamp timestamp, "
                "event_type varchar, ask_prices double[], ask_sizes double[], bid_prices double[], bid_sizes double[], best_ask double, "
                "best_bid double, pc_price double, pc_size double, pc_side varchar, new_tick_size varchar, winning_outcome varchar)")
    for n, x in enumerate(rows):
        x = tuple(x) + (None,) * (13 - len(x))
        con.execute("insert into ev values (?, 's', make_timestamp(? * 1000), make_timestamp(? * 1000), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, "
                    "null, ?)", [n, x[0], x[0] + x[1], x[2]] + list(x[8:12]) + list(x[3:8]) + [x[12]])
    con.execute("copy (select * exclude (n) from ev order by n) to '%s' (format parquet)" % path)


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

    # this TZ's names stand everywhere, and TZ-90b's nowhere; the set and the constants
    ok(k0.WORK == g.WORK == s.WORK == WORK and not [x for m in (g, k0, s) for x in vars(m).values() if isinstance(x, str) and
                                                    (x + "/").startswith(was + "/")] and
       (k0.NUMBER, k0.OWN_TZ, k0.BRANCH, k0.TAG, g.PYFILE, k0.UA) == tuple(OURS[x] for x in ("NUMBER", "OWN_TZ", "BRANCH", "TAG",
                                                                                           "PYFILE", "UA")), "the names and paths")
    named = [g.iso(d)[5:10] for d in SESSIONS]
    ok(len(SET) == 38 and (named[-38], named[-1]) == ("08-24", "10-15") and SESSIONS.index(SET[0]) == SESSIONS.index(_day("AUG 3")) + 15
       and SESSIONS.index(REH[0]) == 15 and "09-07" not in named and "05-25" not in named and named[:2] == ["05-11", "05-12"] and
       max(s.t.dates_of("JUN 16")) < SET[0] and all(time.gmtime(d).tm_wday < 5 for d in SESSIONS), "thirty-eight sessions, ten before each")
    ok(len(SERIES) == 15 == len(set(STOCKS)) == len({x[0] for x in SERIES}) and "SPCX" in STOCKS and all("strikes" not in x[1] for x in SERIES)
       and HELD_MIN >= 0.949 * len(SET) * len(SERIES) and len(SET) * len(SERIES) + 14 + 16 == QUOTA, "the series, the files and the quota")
    ok(sorted(T_CRIT) == list(range(20, 39)) and all(0 <= 1 / 80 - g.t_tail(c, k - 1) < 1e-9 for k, c in (
        (k, float(c)) for k, c in T_CRIT.items())) and all(vars(s)[k] is v for k, v in {**_terms, **_ours}.items()),
       "the critical t's tails at 1/80 and never above; these terms and functions in the places of TZ-90b's")

    # the price in dollars
    d1, d2 = SET[20], SET[21]
    first = lambda d: d // 60 + OPEN_M
    with zipfile.ZipFile(root + "/a.zip", "w") as z:
        z.writestr("m.csv", "open_time,open\n" + "".join("%d,1,1,1,%r,5\n" % (m * 60000000, c) for m, c in (
            (first(d1) - 3, 1.001), (first(d1) + 1, 1.002), (first(d1) + 2, 0.999))))
    usdc = usdc_of(root + "/a.zip")
    got = in_dollars([{"stock": "TSLA", "day": d1, "c": [100.0] * 390}], usdc)[0]["c"]
    ok(usdc == {first(d1) - 3: 1.001, first(d1) + 1: 1.002, first(d1) + 2: 0.999} and got[:4] == [99.9001, 99.800399, 100.1001, 100.1001] and
       len(got) == 390 and "StopIteration" in repr(_raises(in_dollars, [{"day": d2, "c": [1.0]}], {})) and
       price_url("USDC", "09") == "https://data.binance.vision/data/spot/monthly/klines/USDCUSDT/1m/USDCUSDT-1m-2026-09.zip" and
       "/um/monthly/indexPriceKlines/EWYUSDT/1m/EWYUSDT-1m-2026-10.zip" in price_url("EWY", "10"), "the index over USDC's close: %r" % got[:4])

    # the key and the archive's answers: whole, cut, absent, refused, hung; each file sent is counted once it is sent
    held = {name: globals()[name] for name in ("KEY", "SPENT", "QUOTA", "L2", "OLD_ROOT", "EXPECTED", "OLD_FRAME", "OLD_STATES", "SET", "REH",
                                               "HELD_MIN", "DATE_MIN")}
    globals().update(KEY=root + "/key", SPENT=root + "/spent.jsonl", QUOTA=9)
    blocked = [says(the_key)]
    with open(KEY, "w", encoding="ascii") as fh:
        fh.write("k3y-0f-the-b0ss\n")
    os.chmod(KEY, 0o644)
    blocked.append(says(the_key))
    os.chmod(KEY, 0o600)
    ok("does not stand" in blocked[0] and "read by others" in blocked[1] and the_key() == "k3y-0f-the-b0ss", "a key his alone to read")
    sent, printed, body = [], [], b"PAR1" + b"x" * 40 + b"PAR1"

    class Answer(io.BytesIO):
        def __init__(self, data, said):
            super().__init__(data)
            self.headers = {} if said is None else {"Content-Length": said}

    def answers(*given):
        given, waits = list(given), []

        def opener(asked, timeout=None):
            sent.append(asked)
            x = given.pop(0)
            if isinstance(x, int):
                raise urllib.error.HTTPError(asked.full_url, x, "no", None, None)
            if x is None:
                raise TimeoutError("slow")
            return Answer(*x)
        real, urllib.request.urlopen = urllib.request.urlopen, opener
        kept, globals()["out"] = globals()["out"], printed.append
        try:
            return fetch(d1, "tsla-1", root + "/b/f", sleep=waits.append), waits
        finally:
            urllib.request.urlopen, globals()["out"] = real, kept

    whole = (48, hashlib.sha256(body).hexdigest())
    ok(answers((body, "48")) == (whole, []) and spent() == 1 and answers((body[:20], "48"), 503, None, (body, None)) == (whole, [10, 20, 40]) and
       spent() == 3 and answers(404) == (None, []) and spent() == 3 and sent[0].full_url ==
       "https://api.pmdata.dev/v1/polymarket/l2/%s/tsla-1.parquet" % g.iso(d1)[:10].replace("-", "/"), "a book whole, cut, late, absent")
    refused = [says(answers, x) for x in (401, 403, 429)] + [says(answers, (b"<html>", "6"), 500, 500, 500, 500), says(answers, *[(b"", "0")] * 5),
                                                             says(answers, (body, "48"))]
    ok(all("BLOCKED" in x for x in refused) and "is not one of" in refused[0] and "may not ask" in refused[1] and "used up" in refused[2] and
       "not whole in 5 tries" in refused[3] and "not whole in 5 tries" in refused[4] and spent() == QUOTA and "9 files sent" in refused[5],
       "a refusal is BLOCKED at once, a page that is no book is not a book, and the tenth file of nine is not asked for: %r" % refused)
    ok(all(x.get_header("Api_key") == "k3y-0f-the-b0ss" for x in sent) and not any("b0ss" in x for x in printed + refused + blocked),
       "the key sent with each asking, and in no word printed")

    # one book replayed: both sides, a snapshot, a level gone, ties in the file's order, the look's dearest, no order at all
    con, m0 = s.database(), (d1 + 15 * 3600) * 1000
    rows = [(m0 - 3600000 * 9, 5, "book", None, None, None, None, None, [0.60, 0.61], [7, 8.5], [0.55, 0.50], [3, 4]),
            (m0 + 60000, 9, "price_change", 0.60, 0.56, 0.56, 12.345678, "BUY"),       # the last millisecond of 15:01's minute
            (m0 + 60000, 0, "price_change", 0.59, 0.56, 0.59, 31.5, "SELL"),           # the same one, later in the file
            (m0 + 61000, 0, "price_change", 0.61, 0.54, 0.54, 6, "BUY"),               # after it: 0.60 and 0.59 still kept
            (m0 + 63000, 0, "price_change", 0.59, 0.55, 0.56, 0, "BUY"),               # the look's last millisecond
            (m0 + 63001, 0, "price_change", 0.99, 0.01, 0.01, 1, "BUY"),               # past it
            (m0 + 90000, 2, "book", None, None, None, None, None, [0.7], [1000000.25], [], []),
            (m0 + 90000, 0, "tick_size_change"), (m0 + 95000, 0, "market_resolved", None, None, None, None, None, None, None, None, None, "yes"),
            (m0 + 130000, 0, "price_change", float("nan"), 0.0, 0.7, 0, "SELL"),
            (m0 + 190000, 0, "price_change", 0.9, 0.2, 0.2, 4, "BUY"),
            (m0 + 200000, 0, "price_change", 0.9, 0.2, 0.2, 0, "BUY")]                 # the best price still named, its level gone
    _parquet(con, root + "/m.parquet", rows)
    seconds = {5: (5000, 5999)}
    got = read_market(root + "/m.parquet", 3, d1, seconds)
    A, B = m0 + 60000, m0 + 90000
    ok(got == [[3, 0, 901, 5900, 5600, A, 31500000, 5900, A, None, 9, 2], [3, 0, 902, 7000, 0, B, 1000000250000, 7000, B, 6100, 2, 4],
               [3, 0, 903, 10000, 0, m0 + 130000, None, None, None, None, 0, 1], [3, 0, 904, 9000, 2000, m0 + 200000, None, None, None, None, 0, 2],
               [3, 1, 901, 4400, 4100, A, 12345678, 4400, A, None, 9, 2], [3, 1, 902, 10000, 3000, B, None, None, None, 4600, 2, 4],
               [3, 1, 903, 10000, 0, m0 + 130000, None, None, None, None, 0, 1], [3, 1, 904, 8000, 1000, m0 + 200000, None, None, None, None, 0, 2]],
       "the states of a book: %r" % (got,))
    ok(seconds == {5: (5000, 5999), A // 1000: (A, A), A // 1000 + 1: (A + 1000, A + 1000), A // 1000 + 3: (A + 3000, A + 3001),
                   B // 1000: (B, B), **{B // 1000 + k: (B + k * 1000, B + k * 1000) for k in (40, 100, 110)}}, "the seconds with a change: %r" % (seconds,))
    rows = iter([(4, "a", 1), (9, "b", 2), (9, "c", 3), None])
    taken = in_order(types.SimpleNamespace(fetchone=lambda: next(rows)))
    ok([next(taken), next(taken)] == [("a", 1), ("b", 2)] and "out of the file's order" in says(next, taken), "a book's rows in the file's order alone")
    s.MEMORY = (1, 64)
    ok(read_market(root + "/m.parquet", 3, d1, {}) == got, "a book that asks for more memory is read under more")
    s.MEMORY = (64, 96, 128)
    con.execute("copy (select * replace ('12x34' as pc_size) from read_parquet('%s/m.parquet')) to '%s/bad.parquet' (format parquet)" % (root, root))
    with open(root + "/junk.parquet", "wb") as fh:
        fh.write(body)
    broken = [says(read_market, "%s/%s.parquet" % (root, x), 3, d1, {}) for x in ("junk", "bad")]
    ok(all(("BLOCKED: a book of %s was not read" % g.iso(d1)[:10]) in x and not re.search(r"\d", x.split(": ", 3)[3]) for x in broken) and
       "##x##" in broken[1], "a file that is no book, or holds another kind of figure, is named, and no figure of it: %r" % (broken,))

    # the two archives, side by side
    old = {(0, 0): [(6000, 5), (6100, 5), (None, None), (6200, None)], (0, 1): [(4000, 5)] * 4}
    new = {(0, 0): [(6000, 5), (6000, 5), (6000, 5), (6200, 7)], (0, 1): [(4000, 6), (4000, 5), (4300, 5), (None, None)]}
    ok(agreement(new, old) == (7, 6, 4, 5, 3, 2) and agreement({}, old) == (7, 0, 0, 0, 0, 0), "looks, asks and sizes of two archives compared")

    # the modes themselves, each under its own hooks' policy, over a world of two dates and one read before: Gamma's pages, Binance's
    # months, the archive's books and TZ-90b's Release, made here
    dr = REH[0]
    price = {d: 50.0 for d in SESSIONS}
    price.update({d1: 50.5, d2: 50.0, dr: 50.5})        # up a hundredth on the first date, down as much on the second
    month = lambda stock: {first(d) + k: p * (4 if stock == "NVDA" else 1) * 1.001 for d, p in price.items() for k in range(-3, 390)}
    up1, up2, nv1, nv2, upr = (s._market(d, slug, c, [c * 3, c * 4], "up or down", pays) for d, slug, c, pays in (
        (d1, "tsla-1", "1", ["1", "0"]), (d2, "tsla-2", "2", ["1", "0"]), (d1, "nvda-1", "3", ["1", "0"]), (d2, "nvda-2", "4", ["0", "1"]),
        (dr, "tsla-r", "5", ["1", "0"])))
    listed = {"10375": [{"markets": [up1]}, {"markets": [up2]}, {"markets": [upr]}], "10374": [{"markets": [nv1]}, {"markets": [nv2]}]}
    at = lambda d, h, m, sec=0.0: int((d + h * 3600 + m * 60 + sec) * 1000)

    def tape(d, steps, stop=(0, 0)):
        """A book from 14:20 to 20:02, stated anew every ten seconds: (from this second, best ask, its size, best bid, its size); none
        between the two instants of `stop`."""
        got, k = [], 0
        for ms in range(at(d, 14, 20), at(d, 20, 2), 10000):
            while k + 1 < len(steps) and steps[k + 1][0] <= ms:
                k += 1
            _from, a, z, b, y = steps[k]
            if not stop[0] < ms < stop[1]:
                got.append((ms, 4, "book", None, None, None, None, None, [a, 0.99], [z, 5], [b, 0.01], [y, 5]))
        return got

    books = {"tsla-1": tape(d1, [(0, 0.60, 100, 0.55, 100)]),                                    # up at sixty cents all day: bought at 14:31
             "nvda-1": tape(d1, [(0, 0.97, 100, 0.90, 100), (at(d1, 16, 0), 0.80, 7, 0.75, 9), (at(d1, 16, 30), 0.97, 9, 0.9, 9)]),
             "tsla-2": tape(d2, [(0, 0.45, 100, 0.04, 100), (at(d2, 15, 0), 0.45, 100, 0.30, 50), (at(d2, 15, 4), 0.45, 100, 0.04, 9),
                                 (at(d2, 17, 0), 0.45, 9, 0.20, 60)], (at(d2, 15, 0, 5), at(d2, 15, 6)))}      # down at 0.70 while all is still
    books["tsla-r"] = [(x[0] + dr * 1000 - d1 * 1000,) + x[1:] for x in books["tsla-1"]]
    asked = []

    def fake_grab(url, dest, **_kw):
        asked.append(url)
        name = url.rsplit("/", 1)[1]
        if url.startswith(OLD):
            shutil.copyfile(root + "/" + name, dest)
        elif name.startswith("USDC"):
            with zipfile.ZipFile(dest, "w") as z:
                z.writestr("m.csv", "".join("%d,1,1,1,1.001,5\n" % (m * 60000000) for m in month("TSLA")))
        elif name.split("USDT")[0] in ("TSLA", "NVDA"):
            s._zip(dest, {m: p for m, p in month(name.split("USDT")[0]).items() if time.strftime("%m", time.gmtime(m * 60)) == name[-6:-4]})
        else:
            return None
        return os.path.getsize(dest), g.sha256_file(dest)

    def fake_open(request, timeout=None):
        asked.append(request.full_url)
        slug = request.full_url.rsplit("/", 1)[1][:-8]
        if slug not in books:
            raise urllib.error.HTTPError(request.full_url, 404, "none", None, None)
        _parquet(con, root + "/sent.parquet", books[slug])
        with open(root + "/sent.parquet", "rb") as fh:
            data = fh.read()
        return Answer(data, str(len(data)))

    class World:
        retries = {}

        def get(self, url):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
            a = int(q["offset"])
            return json.dumps(listed.get(q["series_id"], [])[a:a + int(q["limit"])]).encode("ascii")

    # TZ-90b's Release of the date read before: two markets, the second this run's; the same book in two hours' files, the second
    # ten seconds blind from two seconds past 18:00, a break by the five that archive is held to
    s.write_gz(root + "/old-frame", [{"day": dr, "slug": "aapl-above"}, {"day": dr, "slug": "tsla-r"}, {"day": d1, "slug": "x"}])
    lines = [[1] + x[1:] for x in replay([(x[0], 0, True, None, None, None, None, None) + x[8:] for x in books["tsla-r"]], 1, dr, {})]
    cut = [x for x in lines if x[2] <= 1000], [x for x in lines if x[2] > 1000]
    s.write_gz(root + "/old-states", [{"url": "a_%sT14.parquet" % g.iso(dr)[:10], "seen": [[at(dr, 14, 20), at(dr, 16, 40)]]}] + cut[0] +
               [{"url": "a_%sT15.parquet" % g.iso(dr)[:10], "seen": [[at(dr, 16, 40), at(dr, 18, 0, 2)], [at(dr, 18, 0, 12), at(dr, 20, 2)]]}, [0, 0, 1100, 1, 1, 1, 1, 1, 1, 1, 1, 1]] + cut[1] +
               [{"url": "a_%sT14.parquet" % g.iso(d1)[:10], "seen": [[0, 1]]}, [1, 0, 900, 1, 1, 1, 1, 1, 1, 1, 1, 1]])
    sized = lambda name: (name, os.path.getsize(root + "/" + name), g.sha256_file(root + "/" + name))
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate", "git",
             "floor_check", "DAYS")
    held_g, st, days = {name: getattr(g, name) for name in names}, {}, (d1, d2)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda x: None, "label_gate": lambda x: None, "git": lambda *a, **kw: "c" * 40, "floor_check": lambda: None,
            "DAYS": days}
    by_hand = [["nvda-1", 0, at(d1, 16, 1) // 1000, 8000], ["tsla-1", 0, at(d1, 14, 31) // 1000, 6000], ["tsla-2", 1, at(d2, 17, 1) // 1000, 8000]]
    total = s.money(True, 8000) + s.money(True, 6000) + s.money(False, 8000)
    theirs, done, real = {x: vars(s)[x] for x in ("SET", "REH", "CLOSES", "grab", "MIN_DATES")}, [], urllib.request.urlopen
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net, urllib.request.urlopen = World, fake_open
        vars(s).update(SET=days, REH=REH, CLOSES=root + "/closes.jsonl.gz", grab=fake_grab)
        os.remove(SPENT)
        globals().update(SET=days, L2=root + "/l2", OLD_ROOT=root + "/old", QUOTA=5, HELD_MIN=3, DATE_MIN=1, OLD_FRAME=sized("old-frame"),
                         OLD_STATES=sized("old-states"), EXPECTED=(1, 640, 1, 1, k0.fr_text(s.money(True, 6000))))
        for mode, fn in (("rehearse", mode_rehearse), ("frame", s.mode_frame), ("census", s.mode_census), ("recensus", s.mode_recensus),
                         ("score", s.mode_score), ("score", s.mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(here["RUN"] + "/score.json", encoding="utf-8") as fh:
            doc = json.load(fh)
        made = [list(f[:4]) for x in s.books_money(here["RUN"] + "/" + g.FRAME, here["RUN"] + "/" + g.CENSUS, days)["the rule"].values() for f in x]
        ok(made == by_hand and doc["purchases"] == 3 and Fr(doc["a_share"]) == total / 3 and st["census"]["rows"] == 4 and
           doc["reading"] == "UNDECIDABLE", "the world's three purchases, by hand: %r" % (made,))
        told = [f for x in doc["by_date"].values() for f in x["list"]]
        ok([f[:3] + [Fr(f[3]) > 0, f[4] > 0.99] for f in told] == [[*x, won, True] for x, won in zip(
            ([b[0], b[1], b[3]] for b in by_hand), (True, True, False))] and all(len(f) == 5 for f in told), "and told with neither time nor size")
        with open(here["REH"] + "/rehearsal.json", encoding="ascii") as fh:
            told = json.load(fh)
        ok(told["looks"] == dict.fromkeys(("old", "both", "equal", "near", "sized", "same"), 640) and
           dict(told["old"], looks=642) == told["new"] and
           spent() == 4 and sum(PMDATA in x for x in asked) == 5, "the rehearsal's two archives, one book in each; four books sent, one absent")
        broke = [(x["breaks"], x["unrecorded_s"]) for x in s.census(here["RUN"] + "/" + g.FRAME, None, here["RUN"] + "/" + g.CENSUS)["per_day"].values()]
        ok(broke == [(0, 0), (1, 360)], "the world's one break, from 15:00:00 to 15:06:00: %r" % (broke,))
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            packed = json.load(fh)
        with tarfile.open(WORK + "/tz92-books.tar") as tar:
            inside = tar.getnames()
        files = s.read_gz(g.RELEASE_DIR + "/tz92-files.jsonl.gz")
        ok(packed["assets_n"] == 6 and all(g.sha256_file(os.path.join(g.RELEASE_DIR, x["asset"])) == x["sha256"] for x in packed["assets"]) and
           not any("states" in x["asset"] or "census" in x["asset"] or "books" in x["asset"] for x in packed["assets"]) and
           inside == ["%s/%s.parquet" % (g.iso(d)[:10], x) for d, x in ((dr, "tsla-r"), (d1, "nvda-1"), (d1, "tsla-1"), (d2, "tsla-2"))] and
           [(x["slug"], x["sha256"] is None) for x in files] == [("tsla-r", False), ("nvda-1", False), ("tsla-1", False), ("nvda-2", True),
                                                                 ("tsla-2", False)], "six assets, no book among them, and the books kept as one file")
        before, kept = len(asked), g.sha256_file(here["RUN"] + "/" + g.CENSUS)
        for d in days:
            os.remove(s.state_path(here["RUN"], d, 0))
        os.remove(root + "/l2/%s/tsla-2.parquet" % g.iso(d2)[:10])
        s.mode_census()
        ok(sorted(x.rsplit("/", 1)[1] for x in asked[before:]) == ["nvda-2.parquet", "tsla-2.parquet"] and spent() == 5 and
           st["census"]["sha256"] == kept, "a run cut short asks for the books it lacks alone")
        up2["outcomePrices"] = '["0","1"]'
        g.RUN = root + "-again"
        shutil.rmtree(g.RUN)
        shutil.copytree(here["RUN"] + "/states", g.RUN + "/states")
        s.mode_frame()
        s.mode_census()
        ok(st["census"]["sha256"] == kept and st["frame"]["sha256"] != g.sha256_file(here["RUN"] + "/" + g.FRAME),
           "the census is the same whatever the results")
        globals().update(HELD_MIN=4)
        poor = says(s.mode_census)
        globals().update(HELD_MIN=3, EXPECTED=(1, 640, 1, 1, "1"))
        ok("3 books of the set" in poor and "G-REHEARSAL 4 of 5" in says(mode_rehearse), "too few books, or one figure off, is BLOCKED")
        globals().update(EXPECTED=(1, 640, 1, 1, k0.fr_text(s.money(True, 6000))))
        shutil.rmtree(root + "-reh")
        os.remove(root + "/l2/%s/tsla-r.parquet" % g.iso(dr)[:10])
        books["tsla-r"] = [x[:8] + ([x[8][0] + 0.01, 0.99],) + x[9:] for x in books["tsla-r"]]
        os.remove(SPENT)
        ok("do not agree" in says(mode_rehearse), "an archive of other asks is BLOCKED before the set is asked for")
        st.clear()
        ok("no pass of rehearse" in says(s.mode_frame), "no market of the set before the rehearsal")
    finally:
        k0.Net, urllib.request.urlopen = OURS["Net"], real
        globals().update(held)
        vars(s).update(theirs)
        for name, value in held_g.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"], "every mode under its own policy")
    g.load_state, kept = lambda: {}, g.load_state
    try:
        gate = [says(s.mode_score), says(mode_pack)]
    finally:
        g.load_state = kept
    ok(all("no G-REHEARSAL or DETERMINISM PASS" in x for x in gate), "no result is read before the passes")

    # the reading at this gate's own dates and critical values
    clusters = lambda *sums: {i: [("s", 0, 0, 5000, 6000000, Fr(x, 100 * k), 0.5, "up or down")] * k for i, (x, k) in enumerate(sums)}
    even = [((-1) ** i * 50 + 14, 4) for i in range(38)]
    read = [s.reading_of(clusters(*x)) for x in ([(60 + 9 * (i % 4), 4 + i % 3) for i in range(20)], [(-60 - 9 * (i % 4), 4) for i in range(38)],
                                                 even[:20], even[:19], [((-1) ** i * 50 + 6, 4) for i in range(20)])]
    ok([(x["reading"], x["decision"], x["crit"]) for x in read] == [
        ("EARN", s.DECISIONS["EARN"], T_CRIT[20]), ("NO EARN", s.DECISIONS["NO EARN"], T_CRIT[38]), ("UNDECIDABLE", s.DECISIONS["PAPER"], T_CRIT[20]),
        ("UNDECIDABLE", s.DECISIONS["PAPER"], None), ("UNDECIDABLE", s.DECISIONS["UNDECIDABLE"], T_CRIT[20])], "the readings and their decisions")

    # the guards: hosts by mode, writes in the tree alone; the map in force
    three, modes = ("rehearse", "frame", "census"), ("library", "rehearse", "frame", "census", "recensus", "score", "pack", "fingerprint",
                                                     "selftest", "number")
    ok(all((g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None) == (m in allowed) for h, allowed in (
        (s.GAMMA, three), (s.BINANCE, three), (PMDATA, three), (s.PYPI, ("library",)), (s.ARCHIVE, ())) for m in modes) and
       all(k0.policy(g.K0_MODE[m], "urllib.Request", ("https://%s/x" % PMDATA,), WORK) is None for m in three) and
       g.policy("census", "urllib.Request", ("https://clob.polymarket.com/x",)) and g.policy("frame", "open", (was + "/run/x", "wb", 0)) and
       g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and g.policy("census", "open", (KEY, "r", 0)) is None and
       g.policy("census", "open", (KEY, "w", 0)) and g.policy("frame", "open", ("/var/lib/wx1-paper/x", "wb", 0)), "requests and writes by mode")
    text = ("**Revision string:** `%s`\n" + t.ANCHOR + "\n" + "".join("| `%s` — x | `%s` |\n" % x for x in sorted(k0.ANCHORS.items())) +
            "**This revision's table holds 1 rows — 1 `frozen`, 0 `tracked`, 0 `reported`**\n| `a.py` | 1 | 2 | frozen | `" + "0" * 64 + "` |\n")
    ok([t.map_reading(text % x)[1] for x in ("2026-12-26-c", "2026-12-27-a", "2026-12-26-b")] == [True, True, False] and
       not t.map_reading((text % "2026-12-26-c").replace(t.ANCHOR, ""))[1] and t.ANCHOR == "SE2's gate waits " + "for TZ-92", "the map in force: its revision and the words this TZ waits by")
    ok(len(EXPECTED) == len(FIGURES) == 5 and Fr(EXPECTED[-1]) != 0 and all(len(x[2]) == 64 for x in (OLD_FRAME, OLD_STATES)) and
       all(x[0].startswith("tz92-") and k0._under(x[1], WORK) for x in release_plan()), "the rehearsal's figures; the Release's assets")
    con.close()
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in (root + "-set.json", root + "-notes.md", WORK + "/tz92-books.tar"):
        os.remove(name)
    out("SELFTEST PASS: %d checks" % n[0])


def _raises(fn, *args):
    """What `fn` raises, or None. For the self-test."""
    try:
        fn(*args)
    except Exception as exc:
        return exc
    return None


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": t.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "library": s.mode_library,
             "selftest": mode_selftest, "rehearse": mode_rehearse, "frame": s.mode_frame, "census": s.mode_census,
             "recensus": s.mode_recensus, "score": s.mode_score, "pack": mode_pack, "verify": k0.mode_verify,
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
