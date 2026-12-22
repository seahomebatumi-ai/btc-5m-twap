#!/usr/bin/env python3
"""WX1 - the paper run of the weather rule on Polymarket's lowest-temperature markets (CANON PART II, the information
route; TZ-80). No money, no key, no order: it reads public pages, writes its own record and sends nothing to anyone.

A market settles on the lowest temperature a named station's routine METARs report on a local day. After each new
reading the model below gives the chance that the rest of the day goes lower, and with it the odds of every range; the
unit writes down the readings, the odds and the asks standing in the order books, second by second. The rule - an ask
at least ten cents under the odds is bought, where it still stands one read later, once a market and side, and held to
settlement - is run over that record afterwards by `score`, whose terms TZ-80 section 1 fixed before the first day.

    serve           the unit, under systemd (deploy/systemd/wx1-paper.service)
    probe           one live request of each kind through the unit's own request path, before its start
    live SINCE      what the unit's own record holds from the second SINCE on
    score [DIR]     the rule over the record: every purchase, every day, the reading
    selftest        this file's own checks, on a clock and a venue of their own

Standard library alone. The model is wx1-model.txt beside this file, loaded by its SHA-256.
"""

import base64
import bisect
import calendar
import collections
import contextlib
import gzip
import hashlib
import http.client
import io
import json
import lzma
import math
import os
import re
import resource
import shutil
import signal
import struct
import subprocess
import sys
import time
from datetime import date, datetime, timedelta
from fractions import Fraction
from zoneinfo import ZoneInfo

if not __debug__:
    sys.stderr.write("wx1: refuses to run with asserts disabled (-O); its checks are asserts\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
VAR = "/var/lib/wx1-paper"
MODEL = ("wx1-model.txt", "73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e")
UA = "btc-5m-twap-tz80 (github.com/seahomebatumi-ai/btc-5m-twap)"

# the rule and its gate, fixed in TZ-80 section 1 before the first day was read
FIRST_DAY = date(2026, 12, 23)            # the first date a unit may have
H0 = 16                                   # the rule's window: from 16:00 local to the day's end
EDGE = 100000                             # an ask at least this far under the odds, in millionths of a dollar
P_MIN = 50000                             # the best ask's least price, in millionths
CAP = 10                                  # shares a purchase, at most
LEAST = 5                                 # and at least: the venue's own minimum order
NEXT_S = 15                               # the read a purchase is made on comes this soon after the signal's, or none
STALE_S = 7200                            # odds of an older reading are not in force
WHOLE = 0.90                              # an event counts where this share of its window's minutes was read whole
EVENTS_MIN, BUYS_MIN = 10, 5              # a day is a unit with this many whole events and this many purchases
DELTA = Fraction(1, 100)                  # NO EARN is read against one cent a share
LOOKS = {14: 4.1013404820893139696, 21: 3.7538822509973952966, 28: 3.6036779515531635381, 42: 3.4667910673433068797}

# the unit's own pace and bounds
TICK_S = 5                                # one read of the books every five seconds
BOOK_H0 = 8                               # books are read from 08:00 local on
KEEP_P = 900000                           # asks above it, in millionths, never stand ten cents under any odds
LEVELS = 10                               # asks kept a side, best first
AWC_S, TG_S, LIST_S, SETTLE_S, FORECAST_S, TAF_S = 30, 30, 1800, 900, 10800, 3600
DISK_FLOOR = 4361691000                   # free bytes under which it writes nothing: map section 6
HISTORY_H = 132                           # hours of readings behind the first: five days and a half
WAIT_S = {"tg": 5}                        # seconds a server may hang, ten where none is named
HOSTS = {"gamma": "gamma-api.polymarket.com", "clob": "clob.polymarket.com", "awc": "aviationweather.gov",
         "tg": "tgftp.nws.noaa.gov", "met": "api.met.no"}

# station: zone, latitude, longitude, metres - aviationweather.gov's own, read 2026-12-21; the model was fitted on them
STATIONS = {
    "CYYZ": ("America/Toronto", 43.679, -79.629, 171), "EDDM": ("Europe/Berlin", 48.348, 11.813, 445),
    "EFHK": ("Europe/Helsinki", 60.327, 24.957, 56), "EGLC": ("Europe/London", 51.505, 0.055, 10),
    "EHAM": ("Europe/Amsterdam", 52.315, 4.79, -2), "EPWA": ("Europe/Warsaw", 52.163, 20.961, 107),
    "FACT": ("Africa/Johannesburg", -33.965, 18.602, 48), "KATL": ("America/New_York", 33.62972, -84.44223, 309),
    "KAUS": ("America/Chicago", 30.1831, -97.68063, 148), "KBKF": ("America/Denver", 39.713, -104.758, 1703),
    "KDAL": ("America/Chicago", 32.83836, -96.83584, 148), "KDEN": ("America/Denver", 39.84657, -104.65623, 1656),
    "KHOU": ("America/Chicago", 29.64582, -95.28214, 13), "KLAX": ("America/Los_Angeles", 33.93817, -118.3866, 30),
    "KLGA": ("America/New_York", 40.77945, -73.88027, 9), "KMIA": ("America/New_York", 25.78806, -80.31692, 1),
    "KORD": ("America/Chicago", 41.96017, -87.93161, 202), "KSEA": ("America/Los_Angeles", 47.44467, -122.31442, 115),
    "KSFO": ("America/Los_Angeles", 37.61961, -122.36561, 2), "LEMD": ("Europe/Madrid", 40.466, -3.555, 589),
    "LFPB": ("Europe/Paris", 48.967, 2.428, 50), "LIMC": ("Europe/Rome", 45.631, 8.728, 221),
    "LLBG": ("Asia/Jerusalem", 32.011, 34.887, 35), "LTAC": ("Europe/Istanbul", 40.128, 32.995, 952),
    "LTFM": ("Europe/Istanbul", 41.262, 28.74, 99), "MMMX": ("America/Mexico_City", 19.436, -99.072, 2224),
    "MPMG": ("America/Panama", 8.967, -79.555, 6), "NZWN": ("Pacific/Auckland", -41.331, 174.806, 12),
    "OEJN": ("Asia/Riyadh", 21.685, 39.166, 8), "OPKC": ("Asia/Karachi", 24.902, 67.139, 20),
    "RCSS": ("Asia/Taipei", 25.069, 121.552, 8), "RJTT": ("Asia/Tokyo", 35.553, 139.781, 5),
    "RKPK": ("Asia/Seoul", 35.179, 128.938, 3), "RKSI": ("Asia/Seoul", 37.469, 126.451, 7),
    "RPLL": ("Asia/Manila", 14.507, 121.004, 15), "SAEZ": ("America/Argentina/Buenos_Aires", -34.822, -58.536, 16),
    "SBGR": ("America/Sao_Paulo", -23.432, -46.469, 745), "UUWW": ("Europe/Moscow", 55.592, 37.261, 195),
    "VILK": ("Asia/Kolkata", 26.761, 80.889, 121), "WMKK": ("Asia/Kuala_Lumpur", 2.747, 101.714, 21),
    "WSSS": ("Asia/Singapore", 1.368, 103.982, 17), "ZBAA": ("Asia/Shanghai", 40.082, 116.603, 31),
    "ZGGG": ("Asia/Shanghai", 23.392, 113.307, 11), "ZGSZ": ("Asia/Shanghai", 22.639, 113.803, 18),
    "ZHHH": ("Asia/Shanghai", 30.783, 114.205, 33), "ZSPD": ("Asia/Shanghai", 31.146, 121.8, 4),
    "ZSQD": ("Asia/Shanghai", 36.362, 120.087, 2), "ZUCK": ("Asia/Shanghai", 29.718, 106.639, 416),
    "ZUUU": ("Asia/Shanghai", 30.576, 103.95, 494)}
NAN = float("nan")
ONE = 1000000                             # odds, prices and sizes are integers, in millionths


# -- a report, a station's days and the state the model reads ----------------------------------------------------------

T_GROUP = re.compile(r"(?:^| )T([01])(\d{3})([01])(\d{3})(?= |$|=)")
T_BODY = re.compile(r" (M?\d\d)/(M?\d\d|//)?(?= |$|=)")
WIND = re.compile(r" (\d{3}|VRB|///)(\d{2,3})(?:G\d{2,3})?(KT|MPS)")
CLOUD = re.compile(r" (FEW|SCT|BKN|OVC|VV)(\d{3}|///)")
QNH = re.compile(r" Q(\d{4})(?= |$|=)")
ALTIMETER = re.compile(r" A(\d{4})(?= |$|=)")
OKTAS = {"FEW": 2, "SCT": 4, "BKN": 6, "OVC": 8, "VV": 8}


def whole(s):
    return -int(s[1:]) if s[0] == "M" else int(s)


def parse(raw):
    """A report's (temperature, dew point) in tenths of a degree Celsius, wind direction and knots, oktas, the lowest
    ceiling in hundreds of feet and pressure in tenths of a hectopascal. The remark's T group governs where a report
    carries it, else the body's whole degrees - the venue's own rule; None where neither reports a temperature."""
    body, _, remark = raw.strip().partition(" RMK")
    t = d = None
    g = T_GROUP.search(remark)
    if g:
        t = int(g.group(2)) * (-1 if g.group(1) == "1" else 1)
        d = int(g.group(4)) * (-1 if g.group(3) == "1" else 1)
    else:
        g = T_BODY.search(body)
        if g:
            t = whole(g.group(1)) * 10
            d = whole(g.group(2)) * 10 if g.group(2) and g.group(2) != "//" else None
    w = WIND.search(body)
    direction = int(w.group(1)) if w and w.group(1).isdigit() else None
    knots = int(w.group(2)) * (1.94384 if w.group(3) == "MPS" else 1.0) if w else 0.0
    oktas, ceiling = 0, 300
    for cover, base in CLOUD.findall(body):
        oktas = max(oktas, OKTAS[cover])
        if OKTAS[cover] >= 6 and base.isdigit():
            ceiling = min(ceiling, int(base))
    g, a = QNH.search(body), ALTIMETER.search(body)
    pressure = int(g.group(1)) * 10 if g else round(int(a.group(1)) * 3.38639) if a else None
    return t, d, direction, knots, oktas, ceiling, pressure


def degree(tenths, fahrenheit):
    """The whole degree the venue counts: half up, of Celsius or of C * 9/5 + 32, in integers."""
    return (tenths * 9 + 1625) // 50 if fahrenheit else (tenths + 5) // 10


def bounds(zone, day):
    """A local date's first second and the next date's, UTC."""
    z, n = ZoneInfo(zone), day + timedelta(days=1)
    return (int(datetime(day.year, day.month, day.day, tzinfo=z).timestamp()),
            int(datetime(n.year, n.month, n.day, tzinfo=z).timestamp()))


def sun(lat, lon, ts):
    """The sine of the sun's elevation, hours since sunset (negative before it) and the day's length in hours."""
    d = (ts - 946728000) / 86400.0
    g = math.radians((357.529 + 0.98560028 * d) % 360)
    q = (280.459 + 0.98564736 * d) % 360
    along = math.radians((q + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360)
    e = math.radians(23.439 - 0.00000036 * d)
    ascension = math.degrees(math.atan2(math.cos(e) * math.sin(along), math.cos(along)))
    dec = math.asin(math.sin(e) * math.sin(along))
    hour = ((18.697374558 + 24.06570982441908 * d) % 24 * 15 + lon - ascension + 180) % 360 - 180
    la = math.radians(lat)
    height = math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(math.radians(hour))
    c = (math.sin(math.radians(-0.833)) - math.sin(la) * math.sin(dec)) / (math.cos(la) * math.cos(dec))
    half = math.degrees(math.acos(max(-1.0, min(1.0, c))))
    return height, (hour - half) / 15.0, 2 * half / 15.0


class Station:
    """One station's routine readings in time order, each a parsed report with a temperature."""

    def __init__(self, name):
        self.zone, self.lat, self.lon, self.elev = STATIONS[name]
        self.ts, self.at = [], {}

    def add(self, ts, raw):
        """True where the reading is new or says something else than before."""
        p = parse(raw)
        if p[0] is None or self.at.get(ts) == p:
            return False
        if ts not in self.at:
            bisect.insort(self.ts, ts)
        self.at[ts] = p
        return True

    def drop(self, ts):
        """True where a reading stood at that second, now taken out."""
        if ts not in self.at:
            return False
        del self.ts[bisect.bisect_left(self.ts, ts)], self.at[ts]
        return True

    def before(self, t):
        """The last reading at or before t, not older than an hour and a half."""
        i = bisect.bisect_right(self.ts, t) - 1
        return self.at[self.ts[i]] if i >= 0 and t - self.ts[i] <= 5400 else None

    def low(self, a, b):
        i, j = bisect.bisect_left(self.ts, a), bisect.bisect_left(self.ts, b)
        return min((self.at[x][0] for x in self.ts[i:j]), default=None)

    def state(self, t, a, b):
        """The model's inputs at the reading of second t, inside the local day [a, b); the gap to a range goes first."""
        x = self.at[t]
        temp, dew, direction = x[0], x[1], x[2]

        def change(h):
            p = self.before(t - 3600 * h)
            return (temp - p[0]) / 10.0 if p else NAN
        p3, y = self.before(t - 10800), self.before(t - 86400)
        falls = []                        # how far each of the five days before went on falling from this hour
        for k in range(1, 6):
            p, m = self.before(t - 86400 * k), self.low(t - 86400 * k, b - 86400 * k)
            if p is not None and m is not None:
                falls.append((min(m, p[0]) - p[0]) / 10.0)
        night = self.low(a - 86400, a)
        height, since, length = sun(self.lat, self.lon, t)
        return [(b - t) / 3600.0, temp / 10.0, (temp - self.low(a, t + 1)) / 10.0, change(1), change(3), change(6),
                (temp - dew) / 10.0 if dew is not None else NAN,
                (dew - p3[1]) / 10.0 if dew is not None and p3 and p3[1] is not None else NAN, x[3],
                x[3] * math.sin(math.radians(direction)) if direction is not None else 0.0,
                x[3] * math.cos(math.radians(direction)) if direction is not None else 0.0, x[4], x[5],
                (x[6] - p3[6]) / 10.0 if x[6] is not None and p3 and p3[6] is not None else NAN,
                sum(falls) / len(falls) if falls else NAN, min(falls, default=NAN),
                (temp - y[0]) / 10.0 if y else NAN, (night - temp) / 10.0 if night is not None else NAN,
                height, since, length, self.lat, self.lon, self.elev]


# -- the model: the chance that the rest of the local day reads k degrees or more under its low so far -----------------

class Model:
    """A sum of trees, LightGBM's, fitted once on 2023-01 to 2026-03 and frozen as bytes. wx1-model.txt is base85 of
    an xz of: the count of trees; a tree's count of leaves; a split's feature, its missing-value side, its threshold
    and its two children, 128 and over a leaf; the leaves' values."""

    def __init__(self, path, sha):
        with open(path, "rb") as fh:
            text = fh.read()
        got = hashlib.sha256(text).hexdigest()
        assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
        raw = lzma.decompress(base64.b85decode(b"".join(text.split())))
        n, at, self.trees = struct.unpack_from("<H", raw)[0], 2, []
        for _ in range(n):
            leaves, at = raw[at], at + 1
            splits = [struct.unpack_from("<BBfBB", raw, at + 8 * i) for i in range(leaves - 1)]
            at += 8 * (leaves - 1)
            self.trees.append((splits, struct.unpack_from("<%df" % leaves, raw, at)))
            at += 4 * leaves
        assert at == len(raw), "the model's bytes end elsewhere"

    def chance(self, x):
        s = 0.0
        for splits, leaves in self.trees:
            i = 0
            while i < 128:
                feature, missing, threshold, left, right = splits[i]
                v = x[feature]
                i = (left if missing else right) if v != v else left if v <= threshold else right
            s += leaves[i - 128]
        return 1.0 / (1.0 + math.exp(-s))


def undercut(station, model, t, a, b, fahrenheit):
    """The low so far in the venue's degrees, and the chances, in millionths, that the rest of the day reads 1, 2, ...
    degrees under it or lower: ten steps of a Celsius market, eighteen of a Fahrenheit one, never rising with the
    step."""
    x = station.state(t, a, b)
    low, now = degree(station.low(a, t + 1), fahrenheit), degree(station.at[t][0], fahrenheit)
    out, p = [], ONE
    for k in range(1, 19 if fahrenheit else 11):
        gap = (now - (low - k)) * (5 / 9 if fahrenheit else 1.0)
        p = min(p, round(ONE * model.chance([gap] + x)))
        out.append(p)
    return low, out


def at_most(low, chances, d):
    """The chance that the day's low is d or lower; under the last step the last step's own chance."""
    if d is None or d >= low:
        return ONE
    return chances[min(low - d, len(chances)) - 1]


def odds_of(low, chances, lo, hi):
    """The chance, in millionths, that the day's low falls in [lo, hi]; None is an open end."""
    return at_most(low, chances, hi) - (at_most(low, chances, lo - 1) if lo is not None else 0)


# -- the venue's documents ---------------------------------------------------------------------------------------------

MONTHS = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november "
                                         "december".split())}
SLUG = re.compile(r"lowest-temperature-in-[a-z0-9-]+?-on-([a-z]+)-(\d{1,2})-(\d{4})")
SOURCE = re.compile(r"https://aviationweather\.gov/api/data/metar\?ids=([A-Z]{4})&")
RANGE = re.compile(r"(-?\d+)(?:°([CF]))?(?: or (below|lower|higher|above)|(?:-| to )(-?\d+)°([CF]))?")


def micro(text):
    """A price or a size as the venue prints it, in millionths; it must be a whole number of them."""
    units, _, rest = text.partition(".")
    assert units.isdigit() and not rest[6:].strip("0") and (rest or "0").isdigit(), "finer than a millionth: %s" % text
    return int(units) * ONE + int((rest + "000000")[:6])


def range_of(title):
    """(lowest, highest, unit) of a market's title - 7°C, 48°F to 49°F, 32-33°F, 31°F or below, 5°C or higher - an open
    end None; None where it reads otherwise."""
    m = RANGE.fullmatch((title or "").replace("º", "°").replace("–", "-").replace("−", "-").strip())
    if not m or not (m.group(2) or m.group(5)) or (m.group(5) and m.group(2) and m.group(2) != m.group(5)):
        return None
    a, unit = int(m.group(1)), m.group(5) or m.group(2)
    if m.group(3):
        return (None, a, unit) if m.group(3) in ("below", "lower") else (a, None, unit)
    return (a, int(m.group(4)) if m.group(4) else a, unit)


def event_of(doc):
    """The event this unit follows, or the word that says why it does not."""
    g = SLUG.fullmatch(doc.get("slug") or "")
    if not g or g.group(1) not in MONTHS:
        return "slug"
    src = SOURCE.match(doc.get("resolutionSource") or "")
    if not src or src.group(1) not in STATIONS:
        return "station"
    rows, units, rates = [], set(), set()
    for m in doc.get("markets") or []:
        r, names, tokens = range_of(m.get("groupItemTitle")), json.loads(m["outcomes"]), json.loads(m["clobTokenIds"])
        fee = m.get("feeSchedule") or {}
        if r is None or sorted(names) != ["No", "Yes"] or len(tokens) != 2:
            return "market"
        if not m.get("feesEnabled"):
            rates.add("0")
        elif fee.get("exponent") == 1 and fee.get("takerOnly") is True:
            rates.add(str(fee["rate"]))
        else:
            return "fee"
        units.add(r[2])
        rows.append([r[0], r[1], str(tokens[names.index("Yes")]), str(tokens[names.index("No")])])
    rows.sort(key=lambda r: -10 ** 6 if r[0] is None else r[0])
    if len(units) != 1 or len(rates) != 1 or len(rows) < 2 or rows[0][0] is not None or rows[-1][1] is not None or \
            any(p[1] is None or q[0] is None or p[1] + 1 != q[0] for p, q in zip(rows, rows[1:])):
        return "ranges"
    day = date(int(g.group(3)), MONTHS[g.group(1)], int(g.group(2)))
    a, b = bounds(STATIONS[src.group(1)][0], day)
    return {"id": int(doc["id"]), "slug": doc["slug"], "day": day.isoformat(), "s": src.group(1), "f": units == {"F"},
            "a": a, "b": b, "rate": rates.pop(), "m": rows}


def settled(doc):
    """The index, in event_of's order, of the one market that resolved Yes, every other No; None while not all have."""
    e = event_of(doc)
    if isinstance(e, str) or not all(m.get("closed") for m in doc["markets"]):
        return None
    won = {}
    for m in doc["markets"]:
        p = dict(zip(json.loads(m["outcomes"]), json.loads(m["outcomePrices"])))
        if sorted(p.values()) != ["0", "1"]:
            return None
        won[range_of(m["groupItemTitle"])[0]] = p["Yes"] == "1"
    y = [i for i, r in enumerate(e["m"]) if won[r[0]]]
    return y[0] if len(y) == 1 else None


def ladder(book):
    """The asks of one side at or under KEEP_P, best first, LEVELS at most, each as the venue prints it."""
    asks = [[x["price"], x["size"]] for x in book.get("asks") or [] if micro(x["price"]) <= KEEP_P]
    return sorted(asks, key=lambda x: micro(x[0]))[:LEVELS]


# -- requests and the record -------------------------------------------------------------------------------------------

class Refused(Exception):
    """A reply that is not the page asked for."""


class Web:
    """One kept connection a host. Every request is a read, so one that a closed connection lost is asked once more;
    one that a server left hanging is not."""

    def __init__(self, connect=http.client.HTTPSConnection):
        self.connect, self.kept = connect, {}

    def ask(self, host, path, body=None):
        head = {"User-Agent": UA, "Accept": "application/json, text/plain, */*", "Accept-Encoding": "gzip"}
        if body is not None:
            head["Content-Type"] = "application/json"
        while True:
            fresh = host not in self.kept
            c = self.kept[host] = self.kept.get(host) or self.connect(HOSTS[host], timeout=WAIT_S.get(host, 10))
            try:
                c.request("GET" if body is None else "POST", path, body, head)
                r = c.getresponse()
                data = r.read()
                break
            except (OSError, http.client.HTTPException) as exc:
                self.kept.pop(host).close()
                if fresh or isinstance(exc, TimeoutError):
                    raise                 # a server that hangs is not asked twice in one cycle
        if r.getheader("Content-Encoding") == "gzip":
            data = gzip.decompress(data)
        if r.status != 200:
            raise Refused("HTTP %d" % r.status)
        return data


class Store:
    """rec/: the record, a JSON line a fact, a file a UTC hour, gzipped once its hour has passed. raw/: replies kept
    whole, a gzip member each, a file a day. state.json: the events not settled yet."""

    def __init__(self, root, clock):
        self.root, self.clock, self.hour, self.fh = root, clock, None, None
        os.makedirs(root + "/rec", mode=0o700, exist_ok=True)
        os.makedirs(root + "/raw", mode=0o700, exist_ok=True)

    def line(self, doc):
        hour = time.strftime("%Y%m%d-%H", time.gmtime(self.clock()))
        if hour != self.hour:
            if self.fh:
                self.fh.close()
            for name in sorted(os.listdir(self.root + "/rec")):
                if name.endswith(".jsonl") and name[:11] < hour:
                    self.pack("%s/rec/%s" % (self.root, name))
            self.hour, self.fh = hour, open("%s/rec/%s.jsonl" % (self.root, hour), "a", buffering=1, encoding="utf-8")
        self.fh.write(json.dumps(doc, separators=(",", ":")) + "\n")

    @staticmethod
    def pack(path):
        with open(path, "rb") as fh:
            data = gzip.compress(fh.read(), 6, mtime=0)
        with open(path + ".gz.part", "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(path + ".gz.part", path + ".gz")
        os.remove(path)

    def keep(self, url, data):
        t = self.clock()
        doc = {"at": round(t, 1), "url": url, "sha256": hashlib.sha256(data).hexdigest(), "body": data.decode("utf-8")}
        with open("%s/raw/%s.jsonl.gz" % (self.root, time.strftime("%Y%m%d", time.gmtime(t))), "ab") as fh:
            fh.write(gzip.compress((json.dumps(doc) + "\n").encode("utf-8"), 9, mtime=0))

    def state(self, doc=None):
        path = self.root + "/state.json"
        if doc is not None:
            with open(path + ".part", "w", encoding="utf-8") as fh:
                json.dump(doc, fh)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(path + ".part", path)
        elif os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                doc = json.load(fh)
        return doc


def read_record(root):
    """Every fact of the record in the order it was written, with the name of its file."""
    names = sorted(n for n in os.listdir(root + "/rec") if re.fullmatch(r"\d{8}-\d\d\.jsonl(\.gz)?", n))
    for name in names:
        if name.endswith(".jsonl") and name + ".gz" in names:
            continue                      # packed, and stopped before its plain copy was removed
        with (gzip.open if name.endswith(".gz") else open)("%s/rec/%s" % (root, name), "rt", encoding="utf-8") as fh:
            for ln in fh:
                if ln.endswith("\n"):     # a line cut by a power loss is the file's last, and no fact
                    yield json.loads(ln)


# -- the unit ----------------------------------------------------------------------------------------------------------

class Unit:
    """One cycle every TICK_S: new readings and the odds they make, the order books of every event of its local day
    from 08:00, then at most one slow read - a settlement, a page of the listing, a forecast. A read that fails is
    written down and tried again; nothing ends the unit but its own stop."""

    def __init__(self, root, web, clock=time.time, sleep=time.sleep, model=None):
        self.web, self.clock, self.sleep, self.model = web, clock, sleep, model
        self.store = Store(root, clock)
        self.events = {int(k): v for k, v in ((self.store.state() or {}).get("open") or {}).items()}
        self.stations, self.minutes, self.texts = {}, {}, {}
        self.odds, self.last, self.due, self.bad, self.refused, self.special = {}, {}, {}, {}, set(), set()
        self.page, self.turns, self.fresh, self.held, self.running = 0, 0, None, False, True

    def note(self, **doc):
        self.store.line(doc)

    def attempt(self, what, every, fn, *args):
        """fn, where `what` is due; a failure is written down and waited out, longer each time, a minute at most."""
        t = self.clock()
        if t < self.due.get(what, 0):
            return None
        try:
            got = fn(*args)
            self.bad.pop(what, None)
            self.due[what] = t + every
            return got
        except Exception as exc:          # a reply of any other shape is written down too, and ends nothing
            n = self.bad[what] = self.bad.get(what, 0) + 1
            self.due[what] = self.clock() + min(60, 5 * 2 ** min(n - 1, 4))
            self.note(err=round(self.clock(), 1), src=what, why=("%s: %s" % (type(exc).__name__, exc))[:160])
            return None

    # the listing and the settlements

    def listing(self):
        """One page of the open events of the venue's tag; True on the last."""
        page = json.loads(self.web.ask("gamma", "/events?tag_slug=lowest-temperature&closed=false&order=id&"
                                       "ascending=true&limit=10&offset=%d" % self.page))
        assert isinstance(page, list), "no list"
        t, new = self.clock(), 0
        for doc in page:
            e = event_of(doc)
            if isinstance(e, str):
                if doc.get("slug") not in self.refused:
                    self.refused.add(doc.get("slug"))
                    self.note(no=doc.get("slug"), why=e, t=round(t, 1))
            elif e["b"] > t and self.events.get(e["id"]) != e:
                self.events[e["id"]] = e  # a new event, or one whose document the venue has changed
                self.note(ev=e, t=round(t, 1))
                new += 1
        if new:
            self.store.state({"open": self.events})
        self.page = 0 if len(page) < 10 else self.page + 10
        return self.page == 0

    def settle(self, e):
        doc = json.loads(self.web.ask("gamma", "/events?slug=" + e["slug"]))[0]
        y = settled(doc)
        if y is None and self.clock() < e["b"] + 10 * 86400:
            return
        self.note(st=round(self.clock(), 1), e=e["id"], y=y)
        for bag in (self.events, self.odds):
            bag.pop(e["id"], None)
        self.last = {k: v for k, v in self.last.items() if k[0] != e["id"]}
        self.store.state({"open": self.events})

    # the readings

    def report(self, name, obs, src, raw, routine, received=None):
        """One report as one source gives it: written down where its text is new, read where it is routine; one the
        gateway's file held without its label is taken out once the centre calls it special."""
        if self.texts.get((name, obs, src)) == raw:
            return
        self.texts[name, obs, src] = raw
        t = self.clock()
        self.note(w=round(t, 1), s=name, ob=obs, src=src, rc=received, raw=raw)
        st = self.stations[name]
        if st.add(obs, raw) if routine else src == "awc" and st.drop(obs):
            for e in self.events.values():
                if e["s"] == name and e["a"] <= obs < e["b"] and t >= e["a"] + 6 * 3600:
                    self.price(e)

    def price(self, e):
        """The odds of the last reading of the event's day, written down where they are another reading's or changed."""
        st = self.stations.get(e["s"])
        i = bisect.bisect_left(st.ts, e["b"]) - 1 if st else -1
        if i < 0 or st.ts[i] < e["a"]:
            return
        low, chances = undercut(st, self.model, st.ts[i], e["a"], e["b"], e["f"])
        if self.odds.get(e["id"]) != (st.ts[i], low, chances):
            self.odds[e["id"]] = (st.ts[i], low, chances)
            self.note(q=round(self.clock(), 1), e=e["id"], ob=st.ts[i], m=low, p=chances)

    @staticmethod
    def sound(rows):
        """The centre's rows in time order, one it serves without a station, an instant or a text left out."""
        return sorted((r for r in rows if r.get("icaoId") and isinstance(r.get("obsTime"), int) and r.get("rawOb")),
                      key=lambda r: r["obsTime"])

    @staticmethod
    def is_routine(r):
        return r.get("metarType") != "SPECI" and not r["rawOb"].startswith("SPECI")

    def metars(self, names, hours):
        rows = json.loads(self.web.ask("awc", "/api/data/metar?ids=%s&format=json&hours=%d" % (",".join(names), hours)))
        t, before = self.clock(), self.fresh
        self.fresh = t
        if before and t - before > 5400:
            self.stations, self.minutes = {}, {}   # more was missed than this reply holds: every history is read again
            return
        for r in self.sound(rows):
            if r["icaoId"] in self.stations:
                routine = self.is_routine(r)
                if not routine:
                    self.special.add((r["icaoId"], r["obsTime"]))
                elif (r["icaoId"], r["obsTime"], "awc") not in self.texts:
                    self.minutes[r["icaoId"]][r["obsTime"] % 3600] += 1
                self.report(r["icaoId"], r["obsTime"], "awc", r["rawOb"], routine, r.get("receiptTime"))

    def history(self, name):
        """The five days and a half behind a station's first odds, in two requests, each under the server's bound."""
        self.stations[name], self.minutes[name], kept = Station(name), collections.Counter(), {}
        try:
            for back in (HISTORY_H // 2, 0):
                when = time.strftime("&date=%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.clock() - 3600 * back))
                rows = json.loads(self.web.ask("awc", "/api/data/metar?ids=%s&format=json&hours=%d%s" % (
                    name, HISTORY_H // 2 + 1, when if back else "")))
                for r in self.sound(rows):
                    if self.is_routine(r):
                        self.stations[name].add(r["obsTime"], r["rawOb"])
                        self.minutes[name][r["obsTime"] % 3600] += 1
                        self.texts[name, r["obsTime"], "awc"] = kept[r["obsTime"]] = r["rawOb"]
        except BaseException:
            del self.stations[name], self.minutes[name]
            raise
        self.note(h=round(self.clock(), 1), s=name, obs=sorted(kept.items()))
        for e in self.events.values():
            if e["s"] == name:
                self.price(e)

    def regular(self, name):
        """The seconds past the hour a station's routine reports carry: each of a tenth or more of those read."""
        n = sum(self.minutes[name].values())
        return sorted(m for m, k in self.minutes[name].items() if 10 * k >= n)

    def expected(self, name):
        """The instant of the next routine report after the last one read."""
        ts, marks = self.stations[name].ts, self.regular(name)
        if not ts or not marks:
            return None
        return min(h * 3600 + m for h in (ts[-1] // 3600, ts[-1] // 3600 + 1) for m in marks if h * 3600 + m > ts[-1])

    def gateway(self, name):
        """The weather service's own file of a station's last report, which carries no METAR or SPECI label: read as
        routine where it is stamped at one of the station's regular minutes and the centre has not called it special."""
        head, _, text = self.web.ask("tg", "/data/observations/metar/stations/%s.TXT" % name).decode(
            "ascii", "replace").partition("\n")
        obs = calendar.timegm(time.strptime(head.strip(), "%Y/%m/%d %H:%M"))
        raw = re.sub(r"^(?:(?:METAR|SPECI|COR) )+", "", " ".join(text.split()))
        assert raw.startswith(name + " "), "another station's file"
        self.report(name, obs, "tg", raw, obs % 3600 in self.regular(name) and (name, obs) not in self.special)

    def readings(self):
        t = self.clock()
        need = sorted({e["s"] for e in self.events.values() if e["a"] + (BOOK_H0 - 1) * 3600 <= t < e["b"]})
        for name in set(self.stations) - set(need):
            del self.stations[name], self.minutes[name]   # its day is over: the next one's night is read with its history
        for name in [n for n in need if n not in self.stations and t >= self.due.get("history " + n, 0)][:3]:
            self.attempt("history " + name, 0, self.history, name)
            if name not in self.stations:
                break                     # a source that hangs holds a cycle up once, not once a station
        ready = [n for n in need if n in self.stations]
        if ready:
            self.attempt("awc", AWC_S, self.metars, ready, 2)
        waiting = [n for n in ready if n in self.stations and (self.expected(n) or t) + 20 <= t]
        for name in sorted(waiting, key=lambda n: self.due.get("tg " + n, 0))[:6]:
            self.attempt("tg " + name, TG_S if t < (self.expected(name) or t) + 1500 else 60, self.gateway, name)
            if "tg " + name in self.bad:
                break

    # the books

    def books(self):
        t = self.clock()
        act = [e for e in self.events.values() if e["a"] + BOOK_H0 * 3600 <= t < e["b"]]
        if not act:
            return
        for e in act:
            if e["id"] not in self.odds:
                self.price(e)
        ask = {m[2 + o]: (e["id"], i, o) for e in act for i, m in enumerate(e["m"]) for o in (0, 1)}
        ids, got = list(ask), {}
        for k in range(0, len(ids), 400):
            body = json.dumps([{"token_id": x} for x in ids[k:k + 400]])
            for b in json.loads(self.web.ask("clob", "/books", body)):
                if b.get("asset_id") in ask:
                    got[ask[b["asset_id"]]] = ladder(b)
        now = round(self.clock(), 1)
        for key in sorted(got):
            if self.last.get(key) != got[key]:
                self.last[key] = got[key]
                self.note(b=now, e=key[0], i=key[1], o=key[2], a=got[key])
        read = [e["id"] for e in act if all((e["id"], i, o) in got for i in range(len(e["m"])) for o in (0, 1))]
        self.note(r=now, d=round(now - t, 1), n=len(got), k=read)

    # the slow reads

    def forecast(self):
        """One station's forecast every few minutes, each every three hours, in turn, and every station's terminal
        forecast each hour, both kept as they came: for the highest-temperature markets, which the rule leaves out."""
        name = sorted(STATIONS)[self.turns % len(STATIONS)]
        self.turns += 1
        path = "/weatherapi/locationforecast/2.0/compact?lat=%.3f&lon=%.3f" % STATIONS[name][1:3]
        self.store.keep("%s#%s" % (HOSTS["met"] + path, name), self.web.ask("met", path))

    def terminal(self):
        path = "/api/data/taf?ids=%s&format=raw" % ",".join(sorted(STATIONS))
        self.store.keep(HOSTS["awc"] + path, self.web.ask("awc", path))

    def slow(self):
        t = self.clock()
        for e in sorted(self.events.values(), key=lambda e: self.due.get("settle %d" % e["id"], 0)):
            if t > e["b"] + 600 and t >= self.due.get("settle %d" % e["id"], 0):
                return self.attempt("settle %d" % e["id"], SETTLE_S, self.settle, e)
        if t >= self.due.get("listing", 0):
            last = self.attempt("listing", LIST_S, self.listing)
            if last is False:
                self.due["listing"] = t
            return None
        if t >= self.due.get("forecast", 0):
            return self.attempt("forecast", FORECAST_S / len(STATIONS), self.forecast)
        return self.attempt("terminal", TAF_S, self.terminal)

    # the cycle

    def room(self):
        """False, and nothing read or written, while the disk is under its floor: a hold, told once at each end."""
        v = os.statvfs(self.store.root)
        low = v.f_bavail * v.f_frsize < DISK_FLOOR
        if low != self.held:
            self.held = low
            self.note(hold="DISK" if low else None, t=round(self.clock(), 1))
        return not low

    def prune(self):
        """Readings older than a week and texts older than two days are let go; the record holds them."""
        t = self.clock()
        for st in self.stations.values():
            while st.ts and st.ts[0] < t - 7 * 86400:
                del st.at[st.ts.pop(0)]
        self.texts = {k: v for k, v in self.texts.items() if k[1] > t - 2 * 86400}
        self.special = {k for k in self.special if k[1] > t - 2 * 86400}

    def cycle(self):
        if not self.room():
            return
        self.readings()
        self.attempt("books", 0, self.books)
        self.slow()
        if self.attempt("prune", 3600, lambda: True):
            self.prune()

    def serve(self, until=None):
        self.note(start=round(self.clock(), 1), code=file_sha(__file__), model=MODEL[1], open=len(self.events))
        while self.running and (until is None or self.clock() < until):
            try:
                self.cycle()
            except Exception as exc:
                self.note(err=round(self.clock(), 1), src="cycle", why=("%s: %s" % (type(exc).__name__, exc))[:160])
                raise
            t = self.clock()
            self.sleep(max(0.2, (t // TICK_S + 1) * TICK_S - t))
        self.note(stop=round(self.clock(), 1))


def file_sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


# -- the rule over the record ------------------------------------------------------------------------------------------

class Rule:
    """The rule under one set of terms, fed the record's facts in their order. A signal is a read of the books at which
    a side's best ask is P_MIN or more and LEAST shares or more stand at asks `edge` or more under its odds; its limit
    is the dearest of them. The purchase is what stands at or under that limit, best first, `size` shares at most, at
    the first read `wait` seconds or more after the signal's, that read no more than NEXT_S after it was due, and only
    where LEAST shares or more still stand; a side is bought once."""

    def __init__(self, name, h0=H0, h1=24, edge=EDGE, size=CAP, wait=1):
        self.name, self.h0, self.h1, self.edge, self.size, self.wait = name, h0, h1, edge, size, wait
        self.signal, self.bought = {}, {}

    def side(self, e, key, t, reading, odds, asks):
        sig = self.signal.get(key)
        if sig is not None:
            if t < sig["t"] + self.wait:
                return
            del self.signal[key]
            take, left, cost, fee, there = [], self.size * ONE, Fraction(0), Fraction(0), 0
            for p, z in asks:
                if p <= sig["limit"]:
                    there += z
                    n = min(left, z)
                    if n > 0:
                        left -= n
                        take.append([p, n])
                        cost += Fraction(p * n, ONE * ONE)
                        fee += Fraction(e["rate"]) * Fraction(n * p * (ONE - p), ONE ** 3)
            if t <= sig["t"] + self.wait + NEXT_S and there >= LEAST * ONE:
                self.bought[key] = dict(sig, fill=t, take=take, shares=Fraction(sum(n for _p, n in take), ONE), cost=cost,
                                        fee=fee, there=Fraction(there, ONE), gone=None)
                return
        if not e["a"] + self.h0 * 3600 <= t < min(e["b"], e["a"] + self.h1 * 3600) or not asks or asks[0][0] < P_MIN:
            return
        good = [(p, z) for p, z in asks if odds - p >= self.edge]
        if sum(z for _p, z in good) >= LEAST * ONE:
            self.signal[key] = {"t": t, "limit": good[-1][0], "odds": odds, "ob": reading,
                                "asked": Fraction(sum(z for _p, z in good), ONE)}
            if self.wait == 0:
                self.side(e, key, t, reading, odds, asks)

    def stands(self, key, t, asks):
        """How long the asks a purchase was made on still stood: to the first read with fewer than LEAST shares."""
        b = self.bought.get(key)
        if b and b["gone"] is None and sum(z for p, z in asks if p <= b["limit"]) < LEAST * ONE:
            b["gone"] = t


def replay(facts, rules):
    """Every rule over the record; the events, their answers and, a bit each, the minutes of the rule's window read
    whole. At a read a side is looked at where its asks or its odds have changed since the last, a rule's window has
    just opened, or a signal on it waits."""
    events, answers, minutes, odds, asks, look, opened = {}, {}, {}, {}, {}, {}, {}
    for f in facts:
        if "b" in f:
            asks[f["e"], f["i"], f["o"]] = [(micro(p), micro(z)) for p, z in f["a"]]
            look.setdefault(f["e"], set()).add((f["i"], f["o"]))
        elif "r" in f:
            t = f["r"]
            for i in f["k"]:
                e, q = events.get(i), odds.get(i)
                if e is None or q is None or t - q[0] > STALE_S:
                    continue
                if e["a"] + H0 * 3600 <= t < e["b"]:
                    minutes[i] = minutes.get(i, 0) | 1 << int((t - e["a"]) // 60)
                hours = sum(t >= e["a"] + h * 3600 for h in sorted({r.h0 for r in rules}))
                if opened.get(i) != hours:
                    opened[i], look[i] = hours, {(m, o) for m in range(len(e["m"])) for o in (0, 1)}
                for m, o in sorted(look.get(i) or ()):
                    key, now = (i, m, o), asks.get((i, m, o), [])
                    yes = odds_of(q[1], q[2], *e["m"][m][:2])
                    for r in rules:
                        r.stands(key, t, now)
                        if key not in r.bought:
                            r.side(e, key, t, q[0], yes if o == 0 else ONE - yes, now)
                    if not any(key in r.signal for r in rules):
                        look[i].discard((m, o))
        elif "q" in f:
            odds[f["e"]] = (f["ob"], f["m"], f["p"])
            if f["e"] in events:
                look[f["e"]] = {(m, o) for m in range(len(events[f["e"]]["m"])) for o in (0, 1)}
        elif "ev" in f:
            events[f["ev"]["id"]] = f["ev"]
            opened.pop(f["ev"]["id"], None)   # a changed document: every side is looked at anew
        elif "st" in f:
            answers[f["e"]] = f["y"]
    return events, answers, minutes


def money(b, won):
    return b["shares"] * won - b["cost"] - b["fee"]


def days_of(events, answers, minutes, rule):
    """Every date from FIRST_DAY in order: its events, those read whole, its purchases on them and, where every whole
    event is settled, their money a share - a unit where the day holds EVENTS_MIN whole events and BUYS_MIN
    purchases."""
    out = []
    for day in sorted({e["day"] for e in events.values() if e["day"] >= FIRST_DAY.isoformat()}):
        mine = [e for e in events.values() if e["day"] == day]
        full = [e for e in mine if minutes.get(e["id"], 0).bit_count() >= WHOLE * (e["b"] - e["a"] - H0 * 3600) / 60]
        ids = {e["id"] for e in full}
        buys = [(k, b) for k, b in sorted(rule.bought.items()) if k[0] in ids]
        open_ = [e["slug"] for e in full if e["id"] not in answers]
        void = {e["id"] for e in full if answers.get(e["id"], 0) is None}
        buys = [(k, b) for k, b in buys if k[0] not in void]
        shares = sum((b["shares"] for _k, b in buys), Fraction(0))
        got = None if open_ else sum((money(b, (answers[k[0]] == k[1]) == (k[2] == 0)) for k, b in buys), Fraction(0))
        out.append({"day": day, "events": len(mine), "whole": len(full), "buys": len(buys), "shares": shares,
                    "money": got, "open": len(open_), "unit": got is not None and len(full) - len(void) >= EVENTS_MIN and
                    len(buys) >= BUYS_MIN})
    return out


def t_of(means, over=Fraction(0)):
    n, m = len(means), sum(means, Fraction(0)) / len(means)
    v = sum(((x - m) ** 2 for x in means), Fraction(0)) / (n - 1)
    return float(m - over) / math.sqrt(v / n) if v else math.copysign(math.inf, m - over) if m != over else 0.0


def reading_of(days):
    """The units in the order of their days, up to the first day not settled yet, and what each look reads, once:
    EARN, NO EARN or UNDECIDABLE. The first look that answers is the reading."""
    means, looks = [], []
    for d in days:
        if d["money"] is None:
            break
        if d["unit"]:
            means.append(d["money"] / d["shares"])
    for n, crit in LOOKS.items():
        if len(means) >= n:
            up, down = t_of(means[:n]), t_of(means[:n], DELTA)
            looks.append((n, up, down, "EARN" if up >= crit else "NO EARN" if down <= -crit else "UNDECIDABLE"))
            if looks[-1][3] != "UNDECIDABLE":
                break
    return means, looks


RULES = (("the rule", {}), ("at once", {"wait": 0}), ("a minute later", {"wait": 60}), ("5 cents", {"edge": 50000}),
         ("15 cents", {"edge": 150000}), ("20 cents", {"edge": 200000}), ("from 08:00 to 16:00", {"h0": 8, "h1": 16}),
         ("from 20:00", {"h0": 20}), ("25 shares", {"size": 25}), ("100 shares", {"size": 100}))


def score(facts, say):
    """The rule's every purchase and day and its reading; beside it nine other sets of terms, which decide nothing."""
    rules = [Rule(name, **terms) for name, terms in RULES]
    events, answers, minutes = replay(facts, rules)
    for (i, m, o), b in sorted(rules[0].bought.items(), key=lambda x: x[1]["t"]):
        e = events[i]
        y = answers.get(i, "open")
        say("BUY %s %s %s of %s at %s: %s shares of %s, cost %.4f, fee %.4f, odds %.4f, reading %d s old, asks stood %s, "
            "%s" % (
            e["slug"], e["m"][m][:2], ("Yes", "No")[o], e["s"],
            time.strftime("%m-%dT%H:%M:%SZ", time.gmtime(b["t"])), float(b["shares"]), float(b["there"]), b["cost"], b["fee"],
            b["odds"] / ONE, b["t"] - b["ob"], "to the end" if b["gone"] is None else "%d s" % (b["gone"] - b["t"]),
            "open" if y == "open" else "void" if y is None else "won" if (y == m) == (o == 0) else "lost"))
    for r in rules:
        days = days_of(events, answers, minutes, r)
        means, looks = reading_of(days)
        for d in days if r is rules[0] else ():
            say("DAY %s: %d events, %d whole, %d purchases, %.2f shares, %s%s" % (
                d["day"], d["events"], d["whole"], d["buys"], d["shares"],
                "%d open" % d["open"] if d["money"] is None else "money %+.4f" % d["money"],
                ", a unit, %+.4f a share" % (d["money"] / d["shares"]) if d["unit"] else ""))
        n = len(means)
        say("%s %s: %d purchases, %d units%s" % (
            "RULE" if r is rules[0] else "BARRED", r.name, sum(d["buys"] for d in days), n,
            "" if n < 2 else ", mean %+.4f a share, t %.4f, %d above 0, %.2f USD a day" % (
                sum(means) / n, t_of(means), sum(x > 0 for x in means),
                sum(d["money"] for d in days if d["unit"]) / sum(d["unit"] for d in days))))
        for look in looks if r is rules[0] else ():
            say("LOOK at %d units: t %.6f against 0, %.6f against one cent, critical %.6f: %s" % (
                look[0], look[1], look[2], LOOKS[look[0]], look[3]))
    return rules, events, answers, minutes


# -- the modes ---------------------------------------------------------------------------------------------------------

POLICY = {"root": VAR, "spawn": False}


def guard(event, args):
    """The audit hook: writes under the unit's own record alone, requests to its five hosts alone, a process of its
    own only where `live` reads systemd."""
    if event == "open":
        path, mode, flags = args
        writes = (flags or 0) & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
        paths = [path] if writes and not isinstance(path, int) and path != os.devnull else []
    elif event in ("os.remove", "os.rmdir", "os.mkdir", "os.chmod"):
        paths = [args[0]] if args[-1] == -1 else []   # inside a directory held open: shutil.rmtree's, asked for below
    elif event == "shutil.rmtree":
        paths = [args[0]]
    elif event == "os.rename":
        paths = list(args[:2])
    elif event == "socket.getaddrinfo":
        assert args[0] in HOSTS.values(), "REFUSED: a request to %s" % args[0]
        return
    elif event in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn"):
        assert POLICY["spawn"], "REFUSED: a process"
        return
    else:
        return
    for x in paths:
        full = os.path.abspath(os.fsdecode(x))
        assert (full + "/").startswith(POLICY["root"] + "/"), "REFUSED: a write to %s" % full


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def the_model():
    return Model(os.path.join(HERE, MODEL[0]), MODEL[1])


def mode_serve():
    unit = Unit(VAR, Web(), model=the_model())

    def stop(_signal, _frame):
        unit.running = False
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    out("serve: the paper run, code %s" % file_sha(__file__)[:16])
    unit.serve()
    out("serve: stopped")
    return 0


def probe(unit, closed):
    """Each kind of request once, through the unit's own methods; it prints counts, never a price or an answer."""
    done = []

    def step(name, needed, fn):
        for again in (True, True, False):     # a server's passing error is asked past, as the unit asks past it
            try:
                done.append((name, needed, True, fn()))
                break
            except Exception as exc:
                if again:
                    unit.sleep(10)
                    continue
                done.append((name, needed, False, "%s: %s" % (type(exc).__name__, str(exc)[:120])))
        out("PROBE %s: %s, %s" % (name, "ok" if done[-1][2] else "REFUSED", done[-1][3]))

    def listing():
        for _ in range(40):
            if unit.listing():
                break
        assert len(unit.events) >= EVENTS_MIN, "%d events" % len(unit.events)
        return "%d events followed, %d not" % (len(unit.events), len(unit.refused))

    def history():
        now = unit.clock()
        e = min(unit.events.values(), key=lambda e: abs(e["a"] + 16 * 3600 - now))
        unit.history(e["s"])
        n = len(unit.stations[e["s"]].ts)
        assert n >= 100 and unit.regular(e["s"]), "%d readings of %s" % (n, e["s"])
        return "%d readings of %s, regular at %s s past the hour" % (n, e["s"], unit.regular(e["s"]))

    def readings():
        name = next(iter(unit.stations))
        for n in {e["s"] for e in unit.events.values()} - set(unit.stations):
            unit.stations[n], unit.minutes[n] = Station(n), collections.Counter()
        unit.metars(sorted(unit.stations), 2)
        got = sum(bool(st.ts) for st in unit.stations.values())
        unit.stations = {name: unit.stations[name]}
        assert got >= EVENTS_MIN, "%d stations" % got
        return "%d stations' last two hours" % got

    def books():
        seen = []
        unit.store.line = seen.append
        unit.books()
        r = [f for f in seen if "r" in f]
        assert r and len(r[-1]["k"]) >= 2, "no whole read of two events"
        return "%d books of %d events read whole in %.1f s" % (r[-1]["n"], len(r[-1]["k"]), r[-1]["d"])

    def answer():
        doc = json.loads(unit.web.ask("gamma", "/events?slug=" + closed))[0]
        assert settled(doc) is not None, "no answer read"
        return "a settled event's one Yes read"
    step("listing", True, listing)
    step("history", True, history)
    step("readings", True, readings)
    step("books", True, books)
    step("settlement", True, answer)
    step("gateway", False, lambda: unit.gateway(next(iter(unit.stations))) or "read")
    step("forecast", False, lambda: unit.forecast() or "kept")
    step("terminal", False, lambda: unit.terminal() or "kept")
    must = [d for d in done if d[1]]
    ok = all(d[2] for d in must)
    out("PROBE %s: %d of %d the rule needs, %d of %d beside it" % (
        "PASS" if ok else "FAIL", sum(d[2] for d in must), len(must), sum(d[2] for d in done if not d[1]),
        len(done) - len(must)))
    return 0 if ok else 1


def mode_probe():
    root = "%s/probe-%d" % (VAR, os.getpid())
    try:
        return probe(Unit(root, Web(), model=the_model()), "lowest-temperature-in-london-on-december-16-2026")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def live_checks(facts, since, now, props, code):
    """Six conditions over the unit's own record from the second `since`, and systemd's word on it."""
    facts = [f for f in facts if max((v for k, v in f.items() if k in ("t", "w", "q", "b", "r", "h", "st", "err", "start",
                                      "stop") and isinstance(v, (int, float))), default=0) >= since]
    starts, reads = [f for f in facts if "start" in f], [f for f in facts if "r" in f]
    errs = collections.Counter(f["src"] for f in facts if "err" in f)
    late = sorted(f["w"] - f["ob"] for f in facts if "w" in f and f["src"] == "awc" and f["w"] - since > 300)
    events, odds, whole, asked = {f["ev"]["id"]: f["ev"] for f in facts if "ev" in f}, {}, 0, 0
    for f in facts:
        if "q" in f:
            odds[f["e"]] = f
        elif "r" in f:
            act = [e for e in events.values() if e["a"] + BOOK_H0 * 3600 <= f["r"] - f["d"] and f["r"] < e["b"]]
            whole, asked = whole + len(f["k"]), asked + max(len(act), len(f["k"]))
    last = reads[-1] if reads else {"r": 0, "k": []}
    priced = [i for i in last["k"] if i in odds and last["r"] - odds[i]["ob"] <= STALE_S]
    checks = [
        ("L1", props.get("ActiveState") == "active" and props.get("UnitFileState") == "enabled" and
         props.get("NRestarts") == "0", "systemd: %s" % " ".join("%s=%s" % x for x in sorted(props.items()))),
        ("L2", len(starts) == 1 and starts[0]["code"] == code and starts[0]["model"] == MODEL[1] and
         not any("stop" in f for f in facts) and not errs["cycle"], "%d start of this code, no stop, no error of its own"
         % len(starts)),
        ("L3", len(reads) >= 0.8 * (now - since) / TICK_S, "%d reads of the books in %d s" % (len(reads), now - since)),
        ("L4", asked > 0 and whole >= 0.95 * asked, "%d of %d event reads whole" % (whole, asked)),
        ("L5", bool(last["k"]) and len(priced) >= 0.9 * len(last["k"]), "%d of %d events of the last read with odds in force"
         % (len(priced), len(last["k"]))),
        ("L6", not any(f.get("hold") for f in facts), "no hold")]
    for name, ok, what in checks:
        out("%s %s: %s" % (name, "PASS" if ok else "FAIL", what))
    out("beside them: %d events, %d readings written, the weather centre's own %s s after their hour at the median; "
        "failures by source %s" % (len(events), sum("w" in f for f in facts), "%d" % late[len(late) // 2] if late else "-",
                                   dict(errs)))
    good = sum(ok for _n, ok, _w in checks)
    out("G-LIVE %s: %d of %d" % ("PASS" if good == len(checks) else "FAIL", good, len(checks)))
    return 0 if good == len(checks) else 1


def mode_live(since):
    POLICY["spawn"] = True
    cp = subprocess.run(["systemctl", "show", "wx1-paper.service", "-p", "ActiveState", "-p", "UnitFileState", "-p",
                         "NRestarts", "-p", "MainPID", "-p", "MemoryPeak"], capture_output=True, text=True, timeout=30)
    props = dict(x.split("=", 1) for x in cp.stdout.split() if "=" in x)
    return live_checks(read_record(VAR), float(since), time.time(), props, file_sha(__file__))


# -- the self-test: a clock, a sky and a venue of its own --------------------------------------------------------------

GOLDEN = (                                # LightGBM's own answers for the frozen trees, TZ-80's fit, 2026-12-21
    ([3.0, 3.1667, 9.0, 2.0, -2.0, -4.0, -4.0, 5.0, 0.0, 3.0, 1.0261, 2.8191, 0.0, 300.0, 1.0, -1.4, -2.0, -2.0, 0.0,
      -0.0189, 0.0292, 15.3031, 48.348, 11.813, 445.0], 0.500513),
    ([1.1111, 1.15, 13.9, 0.6, -0.5, -1.7, -3.9, 10.0, 4.5, 7.0, -1.2155, -6.8937, 6.0, 250.0, 2.7, -0.76, -2.2, -6.1,
      1.1, -0.4271, 2.85, 14.268, 40.7794, -73.8803, 9.0], 0.2500946),
    ([2.0, 14.5, 6.0, 0.0, 0.0, 0.0, -1.0, 15.0, -4.0, 22.0, -7.5244, 20.6732, 6.0, 60.0, 3.0, -1.0, -3.0, 0.0, -4.0,
      0.4593, -7.6423, 10.4692, 35.553, 139.781, 5.0], 0.8005857),
    ([6.0, 9.5, 23.0, 3.0, NAN, 2.0, 2.0, 2.0, 0.0, 5.8315, -3.7484, 4.4672, 2.0, 300.0, -1.0, -7.6, NAN, -1.0, -1.0,
      0.8288, -5.1257, 14.583, 40.082, 116.603, 31.0], 0.0386919),
    ([1.6667, 6.1167, -1.1, 0.0, -2.2, -4.4, -5.5, 8.3, -3.8, 11.0, 7.0707, 8.4265, 6.0, 100.0, 5.0, -3.52, -6.6, -9.4,
      0.0, -0.0778, 0.3257, 10.6903, 39.8466, -104.6562, 1656.0], 0.9510119))


def utc(text):
    return calendar.timegm(time.strptime(text, "%Y-%m-%d %H:%M:%S"))


class World:
    """London and New York on 2026-12-24: the readings each source shows once they are published - New York's day read
    1.1 at 20:51, while nothing answers, and -1.1 at its last hour - the documents, and order books empty but for a
    script's asks. `down` holds the sources refused between two instants."""
    LONDON, YORK = (None, 1, 2, 3, 4, 5, 6, 7, 8, 9), (None, 32, 34, 36, 38, 40, 42, 44)

    def __init__(self, t):
        self.t, self.asked, self.script, self.down, self.whole, self.over, self.fee = t, [], [], [], True, False, 0.01

    def clock(self):
        return self.t

    def sleep(self, s):
        self.t += s

    def report(self, name, obs):
        """What the station's routine report of that second says; none at any other second."""
        if name == "EGLC" and obs % 3600 in (1200, 3000):
            h = obs % 86400 / 3600
            temp = round(3 + 6 * max(0.0, min((h - 6) / 8, (32 - h) / 18)))   # 3 to 06:00, 9 at 14:00, 6 by midnight
            temp = 1 if obs == utc("2026-12-25 02:20:00") else temp                 # the next night's low
            if obs == utc("2026-12-24 19:20:00") and self.t >= obs + 1200:
                temp = 8                  # the correction, twenty minutes on
                return "METAR COR EGLC 241920Z AUTO 24010KT 9999 SCT030 08/05 Q1012"
            return "METAR EGLC %s AUTO 24010KT 9999 SCT030 %02d/02 Q1012" % (time.strftime("%d%H%MZ", time.gmtime(obs)), temp)
        if name == "KLGA" and obs % 3600 == 3060:
            h = (obs - 5 * 3600) % 86400 / 3600
            tenths = round(28 + 50 * max(0.0, min((h - 7) / 7, (30 - h) / 16)))   # 2.8 at 07:00, 7.8 at 14:00
            tenths = {utc("2026-12-25 01:51:00"): 11, utc("2026-12-25 04:51:00"): -11}.get(obs, tenths)
            t, d = "%s%03d" % ("1" if tenths < 0 else "0", abs(tenths)), "1050"
            body = "M%02d" % round(-tenths / 10) if tenths < 0 else "%02d" % round(tenths / 10)
            return "METAR KLGA %s 31012G20KT 10SM FEW250 %s/M05 A3010 RMK AO2 SLP195 T%s%s" % (
                time.strftime("%d%H%MZ", time.gmtime(obs)), body, t, d)
        return None

    def known(self, name, late, hours, end=None):
        end = self.t if end is None else end
        for obs in range(int(end - hours * 3600) // 60 * 60, int(end) + 1, 60):
            raw = self.report(name, obs)
            if obs == utc("2026-12-24 22:20:00") and name == "EGLC":
                raw = "SPECI EGLC 242220Z AUTO 24010KT 9999 SCT030 M05/M06 Q1012"   # at a minute its routine ones keep
            if raw and obs + late <= self.t:
                yield obs, raw
        if name == "EGLC" and end - hours * 3600 <= utc("2026-12-24 18:05:00") <= self.t - late:
            yield utc("2026-12-24 18:05:00"), "SPECI EGLC 241805Z AUTO 24010KT 9999 SCT030 M05/M06 Q1012"

    def document(self, city):
        lows = self.LONDON if city == "london" else self.YORK
        name, unit, step = ("EGLC", "C", 1) if city == "london" else ("KLGA", "F", 2)
        won = 3 if city == "london" else 0
        end = utc("2026-12-25 00:00:00") if city == "london" else utc("2026-12-25 05:00:00")
        markets = []
        for i, lo in enumerate(lows):
            title = "%d°%s or below" % (lows[1] - 1, unit) if lo is None else "%d°%s or higher" % (lo, unit) \
                if i == len(lows) - 1 else "%d°C" % lo if step == 1 else "%d°F to %d°F" % (lo, lo + 1)
            markets.append({"groupItemTitle": title, "outcomes": '["Yes", "No"]', "clobTokenIds": json.dumps(
                ["%s-%d-0" % (city, i), "%s-%d-1" % (city, i)]), "feesEnabled": True, "closed": self.over or
                self.t >= end + 3600,
                "feeSchedule": {"exponent": 1, "rate": self.fee, "takerOnly": True, "rebateRate": 0.25},
                "outcomePrices": '["1", "0"]' if i == won else '["0", "1"]'})
        return {"id": "11" if city == "london" else "12", "slug": "lowest-temperature-in-%s-on-december-24-2026" % city,
                "markets": markets[::-1],
                "resolutionSource": "https://aviationweather.gov/api/data/metar?ids=%s&format=raw&hours=30" % name}

    def ask(self, host, path, body=None):
        self.asked.append((self.t, host, path))
        for h, t0, t1, why in self.down:
            if h == host and t0 <= self.t < t1:
                if why.startswith(("[", "{")):
                    return why.encode()   # a reply of another shape
                raise Refused(why)
        if host == "gamma" and "slug=" in path and "tag_slug" not in path:
            return json.dumps([self.document("london" if "london" in path else "nyc")]).encode()
        if host == "gamma":
            docs = [self.document("london"), self.document("nyc"), dict(self.document("london"), id="13",
                    slug="lowest-temperature-in-hong-kong-on-december-24-2026", resolutionSource="")]
            return json.dumps(docs if path.endswith("offset=0") else []).encode()
        if host == "awc" and "/taf" in path:
            return b"TAF EGLC 241100Z 2412/2512 24010KT 9999 SCT030"
        if host == "awc":
            names = re.search(r"ids=([A-Z,]+)", path).group(1).split(",")
            end = re.search(r"date=([0-9T:-]+)Z", path)
            end = calendar.timegm(time.strptime(end.group(1), "%Y-%m-%dT%H:%M:%S")) if end else None
            hours = int(re.search(r"hours=(\d+)", path).group(1))
            rows = [{"icaoId": n, "obsTime": obs, "metarType": raw[:5], "rawOb": raw, "receiptTime": "r"}
                    for n in names for obs, raw in self.known(n, 320, hours, end)]
            return json.dumps([{"icaoId": names[0], "obsTime": None, "rawOb": None}] + rows[::-1]).encode()
        if host == "tg":
            name = path[-8:-4]
            obs, raw = max(self.known(name, 260, 3))
            return ("%s\n%s\n" % (time.strftime("%Y/%m/%d %H:%M", time.gmtime(obs)), raw.replace("METAR ", "").replace(
                "SPECI ", ""))).encode()
        if host == "clob":
            rows = []
            for x in json.loads(body):
                asks = [["0.95", "100"]]
                for who, t0, t1, a in self.script:
                    if who == x["token_id"] and t0 <= self.t < t1:
                        asks = a + asks
                rows.append({"asset_id": x["token_id"], "bids": [], "asks": [{"price": p, "size": z} for p, z in asks[::-1]]})
            return json.dumps(rows if self.whole else rows[1:]).encode()
        return b'{"type":"Feature"}'


def days_of_the_world(root, model, ok):
    """The unit's own loop from 14:50 UTC on 2026-12-24 to 07:00 the next day, a start in the middle, over asks whose
    fate is known; then its record, the rule over it, `live` and `probe`."""
    day, night = "2026-12-24 ", "2026-12-25 "
    w = World(utc(day + "14:50:00"))
    w.script = [
        ("london-9-1", utc(day + "15:00:00"), utc(day + "16:30:00"), [["0.6", "10"]]),        # stands as the window opens
        ("london-3-0", utc(day + "17:00:02"), utc(day + "17:03:02"), [["0.7", "4"], ["0.72", "20"],
                                                                                          ["0.9", "50"]]),
        ("london-7-1", utc(day + "17:10:00"), utc(day + "17:20:00"), [["0.5", "4.9"]]),       # under five shares
        ("london-8-1", utc(day + "17:30:00"), utc(day + "17:40:00"), [["0.02", "30"], ["0.5", "30"]]),
        ("london-1-0", utc(day + "17:50:00"), utc(day + "17:55:00"), [["0.5", "10"]]),        # over its odds
        ("london-5-1", utc(day + "18:00:02"), utc(day + "18:00:07"), [["0.4", "50"]]),        # gone a read later
        ("london-4-1", utc(day + "19:00:02"), utc(day + "19:30:00"), [["0.55", "10"]]),       # the books refused then
        ("london-6-1", utc(day + "20:59:00"), utc(day + "21:02:00"), [["0.6", "10"]]),        # across a start
        ("london-2-1", utc(day + "23:59:52"), utc(night + "00:10:00"), [["0.3", "10"]]),      # the day over
        ("nyc-3-0", utc(day + "23:30:02"), utc(day + "23:40:00"), [["0.8", "10"]]),           # lost to the last reading
        ("nyc-0-0", utc(day + "23:00:00"), utc(night + "05:00:00"), [["0.3", "10"]])]         # bought on it
    w.down = [("clob", utc(day + "19:00:07"), utc(day + "19:00:40"), "HTTP 429"),
              ("awc", utc(day + "20:00:00"), utc(day + "20:20:00"), "HTTP 502"),
              ("awc", utc(night + "01:00:00"), utc(night + "04:00:00"), "HTTP 502"),
              ("tg", utc(night + "01:00:00"), utc(night + "04:00:00"), "HTTP 503")]
    first = Unit(root, w, w.clock, w.sleep, model)
    first.serve(utc(day + "21:00:00"))
    w.t += 30
    second = Unit(root, w, w.clock, w.sleep, model)
    kept = sorted(second.events)
    second.serve(utc(night + "07:00:00"))
    facts = list(read_record(root))
    names = sorted(os.listdir(root + "/rec"))
    ok(kept == [11, 12] and not second.events and len(names) == 17 and [n for n in names if not n.endswith(".gz")] ==
       ["20261225-07.jsonl"], "an hour a file, packed once it is over; the open events carried through a start")
    ok([f["why"] for f in facts if "no" in f] == ["station"] * 2 and sum("start" in f for f in facts) == 2 and
       sum("stop" in f for f in facts) == 2, "an event it does not follow named once a start")
    rows = [f for f in facts if "w" in f and f["s"] == "EGLC" and f["ob"] == utc(day + "19:20:00")]
    ok([f["src"] for f in rows] == ["tg", "awc", "awc", "tg"] and 260 <= rows[0]["w"] - rows[0]["ob"] <= 295 and
       ["08/05" in f["raw"] for f in rows] == [False, False, True, True],
       "a report first from the gateway, then from the centre, then its correction from either")
    odds = [f for f in facts if "q" in f and f["e"] == 11]
    at = [f["m"] for f in odds].index(-5)
    ok(not any(f["ob"] == utc(day + "18:05:00") for f in odds) and [f["m"] for f in odds if f["m"] != 3] == [-5] and
       sum(f["ob"] == utc(day + "19:20:00") for f in odds) == 2 and all(
           f["p"][0] < 50000 for f in odds if f["q"] > utc(day + "16:00:00") and f["m"] == 3),
       "a special report outside the odds, a correction inside them")
    ok(odds[at]["ob"] == utc(day + "22:20:00") and odds[at + 1]["ob"] == utc(day + "21:50:00") and
       odds[at + 1]["q"] - odds[at]["q"] <= 95, "a special the gateway held without its label, taken out by the centre's")
    cold = [f["m"] for f in facts if "q" in f and f["e"] == 12]
    ok(cold[0] == 37 and [m for m, n in zip(cold, cold[1:] + [None]) if m != n] == [37, 34, 30],
       "a low read while nothing answered, found again in the history after it")
    ok({(f["src"], f["why"]) for f in facts if "err" in f} == {
        ("books", "Refused: HTTP 429"), ("awc", "Refused: HTTP 502"), ("terminal", "Refused: HTTP 502"),
        ("tg KLGA", "Refused: HTTP 503")}, "every failure written down, none fatal")
    asked = [t for t, h, p in w.asked if h == "awc" and "/metar" in p and utc(day + "22:00:00") <= t < utc(day + "23:00:00")]
    ok(110 <= len(asked) <= 121 and max(collections.Counter(int(t // 60) for t, _h, _p in w.asked).values()) <= 60,
       "its pace: the centre's readings every half minute, sixty requests a minute at most in all")
    os.makedirs(root + "/cut/rec")
    with open(root + "/cut/rec/20261224-00.jsonl", "w", encoding="utf-8") as fh:
        fh.write('{"start":1}\n{"r":2')
    ok(list(read_record(root + "/cut")) == [{"start": 1}], "a line cut by a power loss is no fact")
    said = []
    rules, events, answers, minutes = score(facts, said.append)
    got = {("london", "nyc")[k[0] - 11] + "-%d-%d" % k[1:]: b for k, b in rules[0].bought.items()}
    ok(sorted(got) == ["london-3-0", "london-4-1", "london-6-1", "london-9-1", "nyc-0-0", "nyc-3-0"], "what the rule buys")
    x = got["london-3-0"]
    ok((x["t"], x["fill"], x["limit"], x["take"], x["cost"], x["fee"], x["there"], x["gone"]) == (
        utc(day + "17:00:05"), utc(day + "17:00:10"), 720000, [[700000, 4 * ONE], [720000, 6 * ONE]], Fraction("7.12"),
        Fraction("0.020496"), 24, utc(day + "17:03:05")), "a purchase walks the asks to its limit, ten shares, one read on")
    ok([got[k]["t"] for k in ("london-9-1", "london-4-1", "london-6-1", "nyc-3-0")] == [
        utc(day + "16:00:00"), utc(day + "19:00:45"), utc(day + "20:59:00"), utc(day + "23:30:05")] and
       got["london-6-1"]["gone"] == utc(day + "21:02:00"), "the window's opening, a read lost, a start in a purchase's stand")
    late = got["nyc-0-0"]
    ok(late["ob"] == utc(night + "04:51:00") and 260 <= late["t"] - late["ob"] <= 295 and late["odds"] > 900000,
       "a side bought on the reading that made it")
    ok(answers == {11: 3, 12: 0} and minutes[11].bit_count() == 480 and 380 < minutes[12].bit_count() < 432,
       "both answers read; a window with old odds for an hour and more is not whole")
    d = days_of(events, answers, minutes, rules[0])
    ok(len(d) == 1 and (d[0]["events"], d[0]["whole"], d[0]["buys"], d[0]["shares"], d[0]["money"], d[0]["unit"]) == (
        2, 1, 4, 40, Fraction("15.286754"), False), "a day's money, exact, its broken event left out, too thin for a unit")
    ok(money(got["nyc-3-0"], 0) == Fraction("-8.016") and money(late, 1) == Fraction("6.979"), "a loss and a gain")
    other = {r.name: sorted(r.bought) for r in rules}
    ok(set(other["at once"]) - set(other["the rule"]) == {(11, 5, 1), (11, 2, 1)} and rules[1].bought[11, 4, 1]["fill"] ==
       utc(day + "19:00:05") and other["a minute later"] == other["the rule"] and (11, 9, 1) in other[
           "from 08:00 to 16:00"] and len(other["from 08:00 to 16:00"]) == 1, "the other terms beside it")
    ok(rules[9].bought[11, 3, 0]["shares"] == 24 and sum(s.startswith("BUY") for s in said) == 6 and
       sum(s.startswith("BARRED") for s in said) == 9 and any(s.startswith("RULE the rule: 4 purchases, 0 units") for s in said),
       "what `score` says")
    quiet = io.StringIO()
    since, good = next(f["start"] for f in facts if f.get("open")), {"ActiveState": "active", "UnitFileState": "enabled",
                                                                     "NRestarts": "0"}
    part = [f for f in facts if f.get("r", 0) < utc(day + "23:00:00") and f.get("b", 0) < utc(day + "23:00:00") and
            f.get("q", 0) < utc(day + "23:00:00") and "stop" not in f and "err" not in f]
    with contextlib.redirect_stdout(quiet):
        good = (live_checks(part, since, utc(day + "23:00:00"), good, file_sha(__file__)),
                live_checks(part, since, utc(day + "23:00:00"), dict(good, NRestarts="1"), file_sha(__file__)),
                live_checks(part, since, utc(night + "03:00:00"), good, file_sha(__file__)))
    ok(good == (0, 1, 1) and "G-LIVE PASS: 6 of 6" in quiet.getvalue(), "`live` over the unit's own record")
    keep = globals()["EVENTS_MIN"], globals()["DISK_FLOOR"]
    try:
        globals()["EVENTS_MIN"] = 2
        w.t, w.over, w.down = utc(day + "20:30:00"), True, []
        with contextlib.redirect_stdout(quiet):
            rc = probe(Unit(root + "/probe", w, w.clock, w.sleep, model), "lowest-temperature-in-london-on-december-24-2026")
            w.down = [("clob", 0, 1 << 60, "HTTP 403"), ("met", 0, 1 << 60, "HTTP 403")]
            again = probe(Unit(root + "/probe2", w, w.clock, w.sleep, model),
                          "lowest-temperature-in-london-on-december-24-2026")
        ok(rc == 0 and again == 1 and "PROBE PASS: 5 of 5" in quiet.getvalue() and "PROBE FAIL: 4 of 5 the rule needs, 2 of 3"
           in quiet.getvalue() and len(os.listdir(root + "/probe/raw")) == 1, "`probe`, and a venue that refuses it")
        w.down, w.whole = [], False
        u = Unit(root + "/part", w, w.clock, w.sleep, model)
        u.events = {12: event_of(w.document("nyc")), 11: event_of(w.document("london"))}
        u.cycle()
        globals()["DISK_FLOOR"] = 1 << 62
        n = len(w.asked)
        u.cycle()
        u.cycle()
        globals()["DISK_FLOOR"] = 0
        same = len(w.asked) == n
        u.cycle()
        tail = list(read_record(root + "/part"))
        reads, w.fee = [f["k"] for f in tail if "r" in f], 0.02
        u.listing()
        u.listing()
        new = [f["ev"]["rate"] for f in read_record(root + "/part") if "ev" in f][-2:]
        ok(new == ["0.02", "0.02"] and u.events[11]["rate"] == "0.02" and sum("ev" in f for f in read_record(root + "/part"))
           == 2 + sum("ev" in f for f in tail), "a document the venue changes is taken again, once")
        ok(same and [f["hold"] for f in tail if "hold" in f] == ["DISK", None] and reads == [[11]] * 2,
           "a book the venue left out breaks its event's read alone; under the disk's floor nothing is read")
        d = w.document("london")
        u = Unit(root + "/two", w, w.clock, w.sleep, model)
        u.events = {11: event_of(d), 15: event_of(dict(d, id="15", slug=d["slug"].replace("24", "25"))),
                    12: dict(event_of(w.document("nyc")), b=utc(night + "12:00:00"))}
        w.t, u.due["listing"] = utc(day + "18:12:00"), 1 << 60
        st = u.stations["EGLC"] = Station("EGLC")
        u.minutes["EGLC"] = collections.Counter({1200: 99, 3000: 99})
        st.add(utc(day + "18:05:00"), "METAR EGLC 241805Z 08/02")
        u.gateway("EGLC")
        ok(st.drop(utc(day + "18:05:00")), "the gateway's file takes no reading of the centre's away")
        u.texts = {}
        u.gateway("EGLC")
        w.t = utc(day + "22:30:00")
        u.metars(["EGLC"], 2)
        u.gateway("EGLC")
        ok(not {utc(day + "18:05:00"), utc(day + "22:20:00")} & set(st.ts) and st.ts[-1] == utc(day + "21:50:00"),
           "the gateway's file at no regular minute, or of a special the centre named first, left out")
        w.t = utc(day + "23:00:00")
        while w.t <= utc(night + "07:30:00"):
            u.cycle()
            w.t += 1800
        ok(u.odds[15][:2] == (utc(night + "07:20:00"), 1) and u.minutes["KLGA"] == {3060: 142},
           "the next date's low read from its own midnight on, a report counted once")
        u = Unit(root + "/part", w, w.clock, w.sleep, model)
        names, asked, full, before = sorted(STATIONS)[:5], [], u.history, int(w.t) - 7200
        u.events = {i: dict(event_of(d), id=i, s=n, a=w.t - 40000, b=w.t + 9000) for i, n in enumerate(names)}
        u.stations = {}
        u.minutes = {n: collections.Counter({before % 3600: 9}) for n in names}

        def quick(n):
            asked.append(n)
            u.stations[n] = Station(n)
            u.stations[n].add(before, "METAR X 01/01")

        def dead(n):
            asked.append(n)
            raise Refused("HTTP 502")
        w.down = [("tg", 0, 1 << 60, "HTTP 503"), ("awc", 0, 1 << 60, "HTTP 503")]
        n, u.history = len(w.asked), quick
        u.readings()
        u.history = dead
        u.readings()
        ok(asked == names[:3] + names[3:4] and [h for _t, h, _p in w.asked[n:]] == ["awc", "tg", "tg"],
           "three histories a cycle, none after one that failed; a gateway that fails asked once a cycle")
        u.history, seen = full, len(list(read_record(root + "/part")))
        u.events = {12: event_of(w.document("nyc")), 11: event_of(w.document("london"))}
        u.stations = {}
        w.t, w.down = utc(night + "08:30:00"), [("gamma", 0, 1 << 60, "[]"), ("met", 0, 1 << 60, "{}"),
                                                ("clob", 0, 1 << 60, '{"error":"x"}'), ("awc", 0, 1 << 60, '{"error":"x"}')]
        u.events[14] = dict(u.events[11], id=14, b=w.t + 9000, a=w.t - 60000)
        u.cycle()
        u.cycle()
        ok({f["src"] for f in list(read_record(root + "/part"))[seen:] if "err" in f} == {
            "books", "history EGLC", "settle 11", "settle 12"}, "a reply of another shape written down, and the unit goes on")
    finally:
        globals()["EVENTS_MIN"], globals()["DISK_FLOOR"] = keep


def mode_selftest():
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def refused(fn, *args):
        try:
            fn(*args)
        except (AssertionError, Refused, OSError) as exc:
            return str(exc) or type(exc).__name__
        return ""
    # reports and degrees, the venue's own examples among them
    ok([degree(x, True) for x in (183, 178, 190, -225)] == [65, 64, 66, -8] and
       [degree(x, False) for x in (139, 174, 165, -17, -85)] == [14, 17, 17, -2, -8], "half up, in both units")
    ok(parse("METAR KLGA 010551Z 29018G28KT 10SM FEW020 BKN250 06/M02 A3012 RMK AO2 PK WND 30029/0536 SLP205 T00561017 "
             "10061 20056 53014 $") == (56, -17, 290, 18.0, 6, 250, 10200) and
       parse("METAR UUWW 190000Z 19003MPS 9999 BKN007 OVC033 M04/M05 Q1005 R24/290050 NOSIG") ==
       (-40, -50, 190, 3 * 1.94384, 8, 7, 10050), "the remark's tenths, else the body's degrees")
    ok(parse("METAR EDDM 271420Z AUTO 34005KT CAVOK ///// Q//// NOSIG")[0] is None and
       parse("EGLC 211850Z AUTO VRB03KT 190V350 9999 -RA SCT008/// BKN015/// //////TCU 09/// Q0995")[:3] == (90, None, None)
       and parse("METAR LTAC 211850Z 00000KT 4900 R03L/1200 BR NSC M00/M01 Q1025")[0] == 0, "what a report leaves out")
    ok([range_of(x) for x in ("-9°C or below", "7°C", "48°F to 49°F", "32-33°F", "-5--4°F", "5°C or higher")] ==
       [(None, -9, "C"), (7, 7, "C"), (48, 49, "F"), (32, 33, "F"), (-5, -4, "F"), (5, None, "C")] and
       range_of("7 degrees") is None and range_of("48°F to 49°C") is None and range_of(None) is None, "a market's title")
    ok(len({bounds(v[0], date(2026, 12, 24)) for v in STATIONS.values()}) == 14, "every station's zone, read on this host")
    ok(bounds("Europe/London", date(2026, 10, 25)) == (utc("2026-10-24 23:00:00"), utc("2026-10-26 00:00:00")) and
       bounds("America/New_York", date(2026, 12, 24))[0] == utc("2026-12-24 05:00:00"), "a local day, a clock's change in it")
    up, since, length = sun(51.505, 0.055, utc("2026-12-21 15:53:00"))
    ok(abs(since) < 0.1 and abs(length - 7.83) < 0.06 and abs(up - math.sin(math.radians(-0.83))) < 0.004,
       "the sun over London at the solstice's sunset")
    model = the_model()
    ok(max(abs(model.chance(x) - y) for x, y in GOLDEN) < 5e-7, "the frozen trees, a missing input among them")
    ok("BLOCKED" in refused(Model, os.path.join(HERE, MODEL[0]), "0" * 64), "a model at another hash refused")
    # the odds: causal, whole, exact
    w = World(utc("2026-12-24 21:00:00"))
    st = Station("EGLC")
    for obs, raw in w.known("EGLC", 0, 140):
        if raw.startswith("METAR"):
            st.add(obs, raw)
    a, b = bounds("Europe/London", date(2026, 12, 24))
    t = utc("2026-12-24 19:50:00")
    base = undercut(st, model, t, a, b, False)
    for x in list(st.ts):
        if x > t:
            st.add(x, "METAR EGLC 010101Z 00000KT M40/M41 Q0900")
    ok(undercut(st, model, t, a, b, False) == base, "no reading after the last one read moves the odds")
    ok(st.before(t) == st.at[t] and st.before(t - 1) == st.at[t - 1800] and st.before(st.ts[0] - 1) is None and
       st.before(st.ts[-1] + 5400) == st.at[st.ts[-1]] and st.before(st.ts[-1] + 5401) is None, "the reading at an instant")

    class Rising:
        def __init__(self):
            self.n = 0

        def chance(self, _x):
            self.n += 1
            return self.n / 20
    ok(undercut(st, Rising(), t, a, b, False)[1] == [50000] * 10, "a chance never rises with the step")
    st.add(t, "METAR EGLC 241950Z 00000KT 02/02 Q1012")
    ok(undercut(st, model, t, a, b, False) != base, "the last one read does")
    low, ch = 3, [400000, 100000, 100000, 0, 0, 0, 0, 0, 0, 0]
    rows = [(None, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, None)]
    ok([odds_of(low, ch, lo, hi) for lo, hi in rows] == [100000, 0, 300000, 600000, 0, 0] and
       at_most(low, ch, -20) == 0 and odds_of(low, [ONE] * 10, None, -20) == ONE, "the ranges share out every chance")
    e = event_of(w.document("nyc"))
    ok(e["s"] == "KLGA" and e["f"] and e["rate"] == "0.01" and [r[:2] for r in e["m"]] == [
        [None, 31], [32, 33], [34, 35], [36, 37], [38, 39], [40, 41], [42, 43], [44, None]] and e["m"][1][2:] == [
        "nyc-1-0", "nyc-1-1"] and (e["a"], e["b"]) == bounds("America/New_York", date(2026, 12, 24)), "an event's document")
    d = w.document("london")
    ok(event_of(dict(d, resolutionSource="https://www.weather.gov.hk/")) == "station" and event_of(dict(
        d, slug="highest-temperature-in-london-on-december-24-2026")) == "slug" and event_of(dict(
            d, markets=d["markets"][:4] + d["markets"][5:])) == "ranges" and event_of(dict(d, markets=[dict(
                m, feeSchedule={"exponent": 2, "rate": 0.01, "takerOnly": True}) for m in d["markets"]])) == "fee" and
       event_of(dict(d, markets=[dict(m, groupItemTitle="mild") for m in d["markets"]])) == "market", "an event refused, and why")
    ok(settled(d) is None and settled(dict(d, markets=[dict(m, closed=True) for m in d["markets"]])) == 3 and
       settled(dict(d, markets=[dict(m, closed=True, outcomePrices='["0.5", "0.5"]') for m in d["markets"][:1]] +
                    [dict(m, closed=True) for m in d["markets"][1:]])) is None, "the one market that won, or none yet")
    ok(ladder({"asks": [{"price": "0.95", "size": "9"}, {"price": "0.4", "size": "5"}, {"price": "0.38", "size": "1.25"}]}) ==
       [["0.38", "1.25"], ["0.4", "5"]] and [micro(x) for x in ("0.001", "12", "3.1234560", "0")] ==
       [1000, 12 * ONE, 3123456, 0] and all("finer" in refused(micro, x) for x in ("0.1234567", "-1", "1e3", "")),
       "the asks, best first, in whole millionths")
    # one connection a host, asked again once where it was closed

    class Wire:
        made, plan = 0, []

        def __init__(self, _host, timeout):
            Wire.made += 1

        def request(self, *_args):
            self.next = Wire.plan.pop(0)
            if self.next is None:
                raise ConnectionResetError("closed")
            if self.next == "hang":
                raise TimeoutError("hung")

        def getresponse(self):
            return self

        def read(self):
            return self.next[1]

        def getheader(self, _name):
            return self.next[2] if len(self.next) > 2 else None

        def close(self):
            pass

        @property
        def status(self):
            return self.next[0]
    web = Web(Wire)
    Wire.plan = [(200, b"one"), None, (200, gzip.compress(b"two"), "gzip"), (429, b""), None, "hang", (200, b"late")]
    ok(web.ask("awc", "/") == b"one" and web.ask("awc", "/") == b"two" and Wire.made == 2, "a closed connection made again")
    ok(refused(web.ask, "awc", "/") == "HTTP 429" and refused(web.ask, "tg", "/") == "closed", "a refusal, and a dead host")
    ok(refused(web.ask, "awc", "/") == "hung" and len(Wire.plan) == 1, "a host that hangs, asked once")
    # the hook
    POLICY["root"] = VAR
    ok("REFUSED" in refused(guard, "open", ("/etc/x", "w", os.O_WRONLY | os.O_CREAT)) and "REFUSED" in refused(
        guard, "socket.getaddrinfo", ("example.com", 443, 0, 0, 0)) and "REFUSED" in refused(guard, "subprocess.Popen", ("x",))
       and "REFUSED" in refused(guard, "os.rename", (VAR + "/a", "/root/b")) and not refused(guard, "open", (
           VAR + "/rec/a", "a", os.O_WRONLY)) and not refused(guard, "open", ("/etc/x", "r", os.O_RDONLY)) and not refused(
               guard, "socket.getaddrinfo", ("clob.polymarket.com", 443, 0, 0, 0)), "the hook's yes and no")
    root = "%s/wx1-selftest-%d" % (os.environ.get("TMPDIR", "/tmp"), os.getpid())
    POLICY["root"] = root
    os.makedirs(root)
    try:
        days_of_the_world(root, model, ok)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    ev = {"id": 1, "slug": "x", "day": "2026-12-24", "s": "EGLC", "f": False, "a": a, "b": b, "rate": "0.01",
          "m": [[None, 0, "p", "q"], [1, 1, "r", "s"], [2, None, "u", "v"]]}
    q, at = {"q": 1, "e": 1, "ob": a + 61200, "m": 3, "p": [0] * 10}, a + 61205.0
    rule, facts = Rule("x"), [{"ev": ev}, q, {"r": at - 5, "k": [1]}, {"b": 1, "e": 1, "i": 2, "o": 0, "a": [["0.6", "9"]]},
                              {"ev": dict(ev, m=[[None, 1, "p", "q"], [2, None, "r", "s"]])},
                              {"b": 1, "e": 1, "i": 1, "o": 0, "a": [["0.6", "9"]]}, {"r": at, "k": [1]}, {"r": at + 5, "k": [1]}]
    replay(facts, [rule])
    ok(list(rule.bought) == [(1, 1, 0)] and rule.bought[1, 1, 0]["shares"] == 9, "an event whose ranges the venue redrew")
    # the reading

    def days(means, open_at=None, thin=()):
        return [{"day": str(i), "money": None if i == open_at else Fraction(m) * 40, "shares": Fraction(40),
                 "unit": i != open_at and i not in thin} for i, m in enumerate(means)]
    good = [Fraction(15, 100) if i % 2 else Fraction(5, 100) for i in range(60)]
    means, looks = reading_of(days(good))
    ok(len(looks) == 1 and looks[0][0] == 14 and looks[0][3] == "EARN" and abs(looks[0][1] - 2 * math.sqrt(13)) < 1e-12,
       "EARN at the first look, and no look after it")
    flat = [x - Fraction(1, 10) for x in good]
    ok([x[3] for x in reading_of(days(flat))[1]] == ["UNDECIDABLE"] * 4 and len(reading_of(days(flat[:27]))[1]) == 2 and
       reading_of(days([-x for x in good]))[1][0][3] == "NO EARN", "the other two readings, four looks and no fifth")
    ok(len(reading_of(days(good, open_at=20, thin=(3, 5)))[0]) == 18, "units in the order of their days, to one not settled")
    out("SELFTEST PASS: %d checks" % n[0])
    return 0


def main(argv):
    modes = {"serve": (0, 0), "probe": (0, 0), "live": (1, 1), "score": (0, 1), "selftest": (0, 0)}
    mode, rest = (argv or [""])[0], argv[1:]
    assert mode in modes and modes[mode][0] <= len(rest) <= modes[mode][1], "modes: %s" % " ".join(modes)
    sys.addaudithook(guard)
    if mode == "serve":
        return mode_serve()
    rc = 1
    try:
        if mode == "probe":
            rc = mode_probe()
        elif mode == "live":
            rc = mode_live(rest[0])
        elif mode == "score":
            score(read_record(rest[0] if rest else VAR), out)
            rc = 0
        else:
            rc = mode_selftest()
        return rc
    finally:
        out("PEAK %d bytes; exit %s" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except AssertionError as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
