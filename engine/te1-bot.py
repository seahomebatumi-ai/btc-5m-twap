#!/usr/bin/env python3
"""TE1's unit - Kalshi's daily market of Truflation's electric-vehicle index, KXTRUEV, bought live by the public prices of
the metals the index is made of, up to ten contracts a purchase, held to settlement, from subaccount 1, on the Kalshi host
in Stockholm (TE0, TZ-88; TZ-89).

The rule is TE0's, and TZ-88's own code decides every purchase: the index's last published value, moved by what copper's,
platinum's and palladium's perpetuals did since it was read, gives each strike its chance; a side whose ask, in
[0.05, 0.95], stands eight cents or more under its chance after Kalshi's fee at two whole minutes running is bought at the
second's ask, once a market and side. This file gives `forecast`, `edges` and `purchase` what they ask for - the events
and their values from Kalshi's listing, the three prices from Binance, the books of the open markets - at every whole
minute, sends what they answer as one immediate-or-cancel order, and keeps the money.

    serve          the unit, as systemd runs it. Every FEED_S the series' listing: its events, their markets, every value
                   published. At every whole minute the metals' last closed candles and the open markets' books, the
                   forecast, both sides of every strike looked at, and an order where the rule buys: as many whole
                   contracts as stand at the ask, SIZE at most, and no more than the money left pays for. A minute read
                   later than MINUTE_LATE_S is passed over. Every LEDGER_S its fills by their orders' ids, its markets'
                   results, the subaccount's cash; its loss limit; its reading by dates at LOOKS; its reports and the
                   one command that acts, «Стоп», in the Boss's pinned chat. Without the metals' prices it buys nothing;
                   what else ends by itself - Kalshi's refusal of the key or of its orders, its reads unserved, the
                   host's clock, the room on `/` - holds it until it ends. It stops - a stop record that holds across
                   restarts and boots, exit 3 - on «Стоп», on its settled loss at LOSS_LIMIT, on its settled result
                   FALL_LIMIT under the highest it has stood, on its reading NO EARN and on a fill that is not what its
                   order asked. What it bought is held to settlement whatever stops it.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    ready          G-READY: the exchange, the key and its one subaccount, the series, an event open, Binance's prices, the
                   forecast made of them, the bot; it writes nothing and may be read while KM1 runs; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts: no order of another's resting on the
                   subaccount; the books; PROVE_SIZE contract bought at an ask and its fill, price and fee confirmed; an
                   order that meets nothing left nowhere; two whole minutes looked at by the unit's own loop, buying
                   nothing. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way the
                   unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it
    live SINCE     G-LIVE: the unit since that epoch second, from its own journal; exit 4 on FAIL
    selftest       this file's checks on literals, temporary trees and an in-process stand-in of Kalshi, Binance and
                   Telegram, every flow under its own mode's audit policy

It trades by KM1's key, which Kalshi restricts to subaccount 1, and speaks in KM1's chat: KM1 has ended (TZ-89 section
3.2), and what KM1 bought there is held to settlement beside it. The unit knows its own orders by their ids: no other
order, fill or position is its own, and none stops it.

Nothing of the rule, of the order path, of the ledger, of the stop or of Telegram is written again: TZ-88's rule, GF1's
unit and its connections, TZ-78's reading, TZ-58's Ed25519 and client, TZ-56a's instants, K2's and KM1's rules are taken by
name from their frozen files beside this one, each by its SHA-256, and nothing else of any of them runs (load_frozen).
IPv4 alone. No mode prints the private key, the bot's token, an address, the chat's id, or more of the Key ID or an order's
id than its first eight characters.

Written for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
"""

import ast
import base64
import bisect
import builtins
import calendar
import collections
import datetime
import decimal
import email.utils
import gc
import hashlib
import http.client
import json
import math
import os
import re
import signal
import socket
import ssl
import subprocess
import sys
import time
import traceback
import types
import urllib.parse
from decimal import Decimal as D
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("te1-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "te1-bot.py"
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- where it lives -------------------------------------------------------------------------------------------------

SVC = "/root/te1-bot-svc"                # this file and the seven frozen files it takes rules from
ETC = "/etc/kalshi-bot/km1"              # KM1's key, restricted to subaccount 1, its Key ID, its bot's token and chat
VAR = "/var/lib/te1-bot"                 # the unit's state, orders, journal, prove records and stop
UNIT = "te1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
GF1_ETC = "/etc/kalshi-bot"
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/var/lib/km1-bot",
             "/root/km1-bot-svc", "/var/lib/gf1-bot", "/root/gf1-bot-svc", "/var/lib/wx2-bot", "/root/wx2-bot-svc",
             "/etc/wx2-bot", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc", "/root/.ssh") + tuple(
                 GF1_ETC + "/" + n for n in ("ed25519.key", "ed25519.pub", "key-id", "telegram-token", "chat-id"))
FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "tz78": ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c"),
          "tz88": ("tz88-te0-truev.py", "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
          "km1": ("km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
          "gf1": ("gf1-bot.py", "8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask", "said",
              "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["DELTA", "C60", "dec60", "us_of"]
TZ78_NAMES = ["DAY", "US", "FEE", "DELTA", "MONTHS", "day_tag", "dec_text", "ask_of", "look_reading", "t_text", "t_tail"]
TZ88_NAMES = ["SERIES", "SYMBOLS", "WEIGHTS", "SD_DAY", "SD_COPPER", "COPPER_S", "PUBLIC_S", "BASES", "EDGE", "LOW", "HIGH",
              "MIN_BUYS", "before", "student5", "forecast", "edges", "purchase", "value_of"]
KM1_NAMES = ["IPV4", "WRITE_FLAGS", "CHANGE_EVENTS", "HOOKED", "_under", "_path", "_writing", "policy", "num",
             "tg_command", "KEYBOARD", "DIGEST_HOURS", "BATUMI_S", "NIGHT_H", "EVENING_H", "slot_of", "asleep",
             "clock_text", "book_of", "decimal_text", "err_parts", "create_kind", "Stop", "Wait", "Term"]
K2_NAMES = ["CAPTURE_MARK", "CENTICENT", "Conn4", "HOST_KEY_DIR", "Journal", "KALSHI_HOST_KEY", "LIVE_HOSTNAME",
            "LIVE_HOST_KEY", "Link", "PRIMARY", "TAKER", "Tg", "TgError", "append_order", "chat_commands", "day_text",
            "disk_available", "ensure_dir", "fee_model", "file_state", "fill_row", "first_label", "floors", "fr", "fx",
            "host_keys", "iso_epoch", "kh_checks", "load_json", "load_key", "mem_available", "meminfo", "peak_line",
            "print_checks", "private_file_ok", "prove_paths", "proved", "read_chat", "read_text", "read_token",
            "resolve4", "stop_record", "sub_cash", "usd", "usd_signed", "utc", "write_atomic", "write_private",
            "write_stop"]
GF1_NAMES = ["day_of", "facts_of", "quote_of", "offered", "cap_of", "replay", "back_of", "Unit", "Line", "Hosts",
             "prove_order", "clear_stop", "mode_status", "unit_props", "mode_unit", "live_checks", "mode_live"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR):
        self.etc, self.var = etc, var
        self.key, self.pub, self.keyid = etc + "/ed25519.key", etc + "/ed25519.pub", etc + "/key-id"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.state, self.orders = var + "/state.json", var + "/orders.jsonl"
        self.stop, self.stops, self.journal = var + "/stop.json", var + "/stops", var + "/journal"


P = Paths()

# ---- the venues -----------------------------------------------------------------------------------------------------

UA = "btc-5m-twap-te1"
K_HOST = "external-api.kalshi.com"       # Kalshi's trading host: every POST and every DELETE
K_READ = "external-api-read.kalshi.com"  # its read host: every GET
K_PREFIX = "/trade-api/v2"
F_HOST = "fapi.binance.com"              # Binance's public market data of its perpetuals: no key, no account
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second to Kalshi, GF1's 10 beside them, of the tier's 30
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- TE1's terms: TZ-89 section 1; the rule's own are TZ-88's file's -------------------------------------------------

SIZE = Fr(10)                            # contracts a purchase at most, and never more than stand at the ask
PROVE_SIZE = Fr(1, 100)                  # contracts the prove buys once: Kalshi's smallest
LIMIT = Fr(50)                           # USD: the money out and not back, its settled loss with it, never passes it
LOSS_LIMIT = Fr(25)                      # USD: the settled loss that stops it
FALL_LIMIT = Fr(40)                      # USD: its settled result this far under its highest stops it too
READY_CASH = Fr(20)                      # USD on the subaccount at a first start
SUB, SHARD = 1, 0                        # KM1's subaccount and the shard its cash and this market are on
FEE_TYPE = "quadratic"                   # the series on another fee is not traded
LOOKS = {10: "4.6224474005126164877", 20: "3.7856672364941185137", 30: "3.5752857116594305788",
         40: "3.4799244033207615844"}    # the reading's looks, in units - dates of MIN_BUYS purchases or more, every one
#                                          settled - each with its one-sided critical t at 1/1600, so that the four
#                                          together read a wrong answer in at most 1 of 400: mpmath 1.4.1 at 50 digits,
#                                          rounded up at the 20th significant digit (TZ-89 section 1.5)
FAR = 0.10                               # the forecast this far from the middle strike, in logarithms, is not believed:
#                                          0.052 at most on the 145 dates read
CANDLES = 15                             # one-minute candles asked of each metal: one without a trade in all of them
#                                          has stopped; copper's longest silence since May is 11 minutes
OLD_CANDLE_S = 180                       # a metal's last candle ended longer than this before the minute is no price of it
KEEP_S = 12 * 86400                      # the listing holds the events that closed this long ago or less
MARKETS_MIN = 10                         # markets of an open event at a start, of its fifteen
DONE = ("sent", "filled", "lost")        # an order whose side of its market is taken
ENDED = ("closed", "determined", "disputed", "amended", "finalized")     # a market that trades no more

FEED_S, LEDGER_S, TG_POLL_S, HEALTH_S, EVENT_S = 30, 60, 5, 3600, 300
MINUTE_LATE_S = 10                       # a minute's books read later than this after it are not that minute's quote
GUARD_S = 3                              # nothing long begun this close to the next whole minute
FRESH_S, DIAL_S = 20, 2                  # GF1's: a connection serves again this long after its last use; the wait each step
#                                          of its opening may take, GUARD_S before a minute
LIST_MAX, BOOK_BATCH = 250, 100          # tickers a listing's read, and a read of books, name at most
TAPE_GAP_S = 0.25                        # GF1's, of the tapes this unit does not read
READS, READ_GAP_S = 30, 1.0              # the reads of an order whose create was not answered
PENDING_MAX_S, LAG_MAX_S = 600, 86400    # reads unserved this long hold the unit; a fill Kalshi has not listed this long
REFUSED_N, REFUSED_S = 3, 3600           # orders refused in this many markets running hold it this long
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
ROOM_OVER = 500000000                    # bytes over DISK_FLOOR that end a hold for the room
PROVE_TRIES = 5                          # the prove's purchases at most, until one fills
PROVE_LOOK_S = 240                       # the prove's two whole minutes, waited for this long at most
DISK_FLOOR = 2147483648 + 100000000      # KM1's and GF1's: journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 84000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 201,432,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60
TRADES_DONE, TRADES_OPEN = 15, 12        # «Сделки»: the last settled and the last bought it names

# ---- the audit hook: TZ-89 section 2, by KM1's own pure policy over this unit's hosts, paths and modes ---------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
VENUES = (K_HOST, K_READ, F_HOST, TG_HOST)
NET = {"serve": VENUES, "ready": VENUES, "prove": VENUES, "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",), "live": ("systemctl",)}
SIGNING = ("serve", "ready", "prove")
WRITERS = ("serve", "prove", "clear-stop")


class GuardError(RuntimeError):
    pass


class Unread(RuntimeError):
    """A price the metals' venue did not give: the minute that asks for it is not looked at."""


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def others(p):
    """Whether a path is another unit's - its record, its code or its credentials. Pure."""
    return any(p == r or p.startswith(r + "/") for r in PROTECTED)


def write_ok(mode, p, paths):
    """Whether a mode may write a path: the unit's own record in its writing modes; in the self-test its own trees."""
    if mode == "selftest":
        return "/te1-selftest-" in p
    return mode in WRITERS and (p == paths.var or p.startswith(paths.var + "/"))


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

# ---- the calendar the rule counts by, and what the Boss reads --------------------------------------------------------


EVENTS = []                              # the events' dates, epoch seconds, in order: TZ-88's ORDER, kept by the listing


def read_at(d):
    """The second the index of date `d` reads its prices at: 17:00 in New York, which is on summer time from the second
    Sunday of March to the first of November. Pure."""
    y = time.gmtime(d).tm_year

    def sunday(month, n):
        first = calendar.timegm((y, month, 1, 0, 0, 0))
        return first + ((6 - time.gmtime(first).tm_wday) % 7 + 7 * (n - 1)) * 86400
    return d + (21 if sunday(3, 2) <= d < sunday(11, 1) else 22) * 3600


def name_of(ticker):
    """A market as the Boss reads it: the day and the level its index is asked about. Pure."""
    _s, tag, k = ticker.split("-")
    return "%s, индекс выше %s" % (time.strftime("%d.%m", time.gmtime(B.day_of(ticker))), k[1:].replace(".", ","))


HELD = {"AUTH": "Kalshi не принимает ключ бота", "CLOCK": "часы сервера расходятся с часами Kalshi",
        "READ": "Kalshi не отвечает на чтение", "DISK": "на диске сервера бота мало места",
        "REFUSED": "Kalshi отказывает в заявках", "UNCONFIRMED": "Kalshi сутки не показывает исполнение заявки"}
ENDS = {"Стоп": "кнопка «Стоп»", "LOSS": "предел убытка — рассчитанные сделки потеряли 25 $",
        "FALL": "итог рассчитанных сделок упал на 40 $ от своего лучшего",
        "NO EARN": "проверка по дням — правило не зарабатывает",
        "FAULT": "Kalshi исполнила заявку не так, как просил бот — Архитектор разберёт",
        "prove": "проверка на хосте не пройдена — Архитектор разберёт"}
STARTED = ("TE1 запущен: покупает на Kalshi ставки на индекс металлов для электромобилей там, где цена отстала от самих "
           "металлов, — до 10 контрактов за раз — и держит до расчёта, обычно к 18–19 часам по Батуми следующего дня. "
           "Кнопки: «Стоп», «Статус», «Сделки».")

# ---- the frozen files, each by its SHA-256, nothing of any of them run but the names taken ---------------------------


def _bound(tree):
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            names.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            names.add(n.name)
        elif isinstance(n, ast.arg):
            names.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            names.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            names.update((a.asname or a.name).split(".")[0] for a in n.names)
    return names


def _targets(node):
    """The names a top-level statement gives: a function's or a class's, or an assignment's, a tuple's among them."""
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        return [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
    return []


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at `sha`; every name they read is one of them, a builtin or `env`'s. Nothing else of the file
    runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert hashlib.sha256(data).hexdigest() == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    keep = [n for n in ast.parse(data, filename=path).body if set(_targets(n)) & set(names)]
    found = [t for n in keep for t in _targets(n)]
    assert sorted(found) == sorted(names), "BLOCKED: %s gives %s" % (path, sorted(set(names) ^ set(found)))
    mod = ast.Module(body=keep, type_ignores=[])
    used = {n.id for n in ast.walk(mod) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    free = used - _bound(mod) - set(dir(builtins)) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in names})


def load_rules(here):
    """(TZ-58's signing and client, K2's rules, KM1's, TZ-78's reading, TZ-88's rule over this unit's calendar, GF1's
    unit): each run with this unit's own agent, hosts, terms, counters and paths - the names its own file leaves to its
    environment."""
    def frozen(key, names, env):
        return load_frozen(os.path.join(here, FROZEN[key][0]), FROZEN[key][1], names, env)

    k = frozen("tz58", TZ58_NAMES, {
        "base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os, "re": re, "ssl": ssl, "time": time,
        "urllib": urllib, "UA": UA, "K_HOST": K_HOST, "K_PREFIX": K_PREFIX, "GAP_S": GAP_S,
        "BALANCE_GAP_S": BALANCE_GAP_S, "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
    k0 = frozen("tz56", TZ56_NAMES, {"D": D, "Fr": Fr, "calendar": calendar, "decimal": decimal, "re": re, "time": time,
                                     "US": 10 ** 6})
    k0.D, k0.DAY, k0.US = D, 86400, 10 ** 6
    g = frozen("tz78", TZ78_NAMES, {"k0": k0, "Fr": Fr, "math": math, "time": time, "decimal": decimal})
    t = frozen("tz88", TZ88_NAMES, {"k0": k0, "g": g, "US": g.US, "math": math, "ORDER": EVENTS, "read_at": read_at})
    m = frozen("km1", KM1_NAMES, {
        "os": os, "re": re, "socket": socket, "datetime": datetime, "decimal": decimal, "D": D, "Fr": Fr, "P": P,
        "EXECS": EXECS, "NET": NET, "RESOLVED": RESOLVED, "SIGNING": SIGNING, "_k2s": others, "_write_ok": write_ok,
        "k2": lambda: r})
    r = frozen("k2", K2_NAMES, {
        "collections": collections, "datetime": datetime, "decimal": decimal, "http": http, "json": json, "math": math,
        "os": os, "re": re, "socket": socket, "ssl": ssl, "time": time, "D": D, "Fr": Fr, "UA": UA, "TG_HOST": TG_HOST,
        "TIMEOUT_S": TIMEOUT_S, "COUNTS": COUNTS, "RESOLVED": RESOLVED, "ETC": ETC, "MEM_FLOOR": MEM_FLOOR,
        "DISK_FLOOR": DISK_FLOOR, "MEM_READS": MEM_READS, "MEM_WAIT_S": MEM_WAIT_S, "REFUSED": REFUSED, "out": out,
        "frozen": lambda: (k, None), "KEYBOARD": m.KEYBOARD, "tg_command": m.tg_command})
    g.us_of, g.MIN_FILLS = k0.us_of, t.MIN_BUYS
    b = frozen("gf1", GF1_NAMES, dict(
        {n: globals()[n] for n in (
            "AUTH_STRIKES", "BOOK_BATCH", "CLOCK_SKEW_S", "CLOCK_STRIKES", "DIAL_S", "DISK_FLOOR", "DONE", "ENDED", "ENDS",
            "EVENT_S", "FEED_S", "FEE_TYPE", "FRESH_S", "GUARD_S", "HEALTH_S", "HELD", "HERE", "K_HOST", "K_READ",
            "LAG_MAX_S", "LEDGER_S", "LIST_MAX", "LOOKS", "LOSS_LIMIT", "MINUTE_LATE_S", "P", "PENDING_MAX_S",
            "PROVE_SIZE", "PROVE_TRIES", "READS", "READ_GAP_S", "REFUSED_N", "REFUSED_S", "ROOM_OVER", "SHARD", "SIZE",
            "SUB", "TAPE_GAP_S", "TERM", "TG_HOST", "TG_POLL_S", "TRADES_DONE", "TRADES_OPEN", "UNIT", "UNIT_FILE",
            "code_sha", "name_of", "out")},
        calendar=calendar, collections=collections, decimal=decimal, email=email, http=http, json=json, math=math, os=os,
        subprocess=subprocess, time=time, urllib=urllib, Fr=Fr, K=k, R=r, M=m, G=g, US=g.US, Stop=m.Stop, Wait=m.Wait,
        Term=m.Term, day_tickers=None, order_body=None))      # GF1's own market and body: this unit's `feed` and `buy`
    return k, r, m, g, t, b


K, R, M, G, T, B = load_rules(HERE)
Stop, Wait, Term = M.Stop, M.Wait, M.Term
US = G.US


def _audit(event, args):
    if event not in M.HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = M.policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


HOOK_PATHS = [P]
sys.addaudithook(_audit)

# ---- the market, its ask, the order and a metal's candle - pure ------------------------------------------------------


def facts(m):
    """GF1's facts of a listed market and the strike its index is asked to pass; None where it is no market of the kind
    the rule was measured on. Pure."""
    t = m.get("ticker") if isinstance(m, dict) else None
    ok = isinstance(t, str) and re.fullmatch(r"%s-[0-9]{2}(%s)[0-9]{2}-T[0-9.]+" % (T.SERIES, "|".join(G.MONTHS)), t)
    f, k = B.facts_of(m) if ok else None, m.get("floor_strike") if ok else None
    if f is None or m.get("strike_type") != "greater" or isinstance(k, bool) or not isinstance(k, (int, float)) or k <= 0:
        return None
    return dict(f, strike=float(k))


def ask_in(book, side):
    """What a taker of a side meets: (the lowest price at which a whole contract stands, what is better than it counted
    with it; the contracts at that price or better), or (1, 0) where less than one stands in all. Pure."""
    bids, n = book[1] if side == "yes" else book[0], Fr(0)
    for p in sorted(bids, reverse=True):
        n += bids[p]
        if n >= 1:
            return 1 - p, n
    return Fr(1), Fr(0)


def deep(book, side, chance):
    """The contracts offered on a side at every price at which the rule's edge still holds: what a scale-up will be sized
    from. Pure."""
    bids = book[1] if side == "yes" else book[0]
    return sum((n for p, n in bids.items() if chance - float(1 - p) - float(G.FEE) * float(p * (1 - p)) >= T.EDGE), Fr(0))


def order_body(ticker, coid, side, a, count):
    """The order: `count` contracts of `side` at its ask `a` or better, immediate or cancel, on subaccount SUB - Yes bought
    at `a`, or No by selling Yes at one less. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": M.decimal_text(count, 2), "price": M.decimal_text(a if side == "yes" else 1 - a, 4),
            "time_in_force": "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross", "subaccount": SUB}


def candle_of(data, u):
    """The close of the last minute that ended at or before second `u`, from Binance's candles - rows of the opening in
    milliseconds, open, high, low, close, volume, the closing, the turnover, the trades and three more. A reply that does
    not read, a last candle too old, or none with a trade raises Unread. Pure."""
    try:
        rows = [(int(r[0]), float(r[4]), int(r[8])) for r in json.loads(data)]
    except (ValueError, TypeError, IndexError, KeyError) as exc:
        raise Unread("candles that do not read: %s" % type(exc).__name__)
    ended = [(t // 1000 + 60, c) for t, c, _n in rows if t % 60000 == 0 and t // 1000 + 60 <= u]
    if not ended or u - max(ended)[0] > OLD_CANDLE_S:
        raise Unread("no candle of the last %d s" % OLD_CANDLE_S)
    if not any(n > 0 for _t, _c, n in rows):
        raise Unread("no trade in %d minutes" % len(rows))
    close = max(ended)[1]
    if not (math.isfinite(close) and close > 0):
        raise Unread("a price of %r" % close)
    return close

# ---- the venues' connections and the metals --------------------------------------------------------------------------


class Venues(B.Hosts):
    """GF1's transport - every read to Kalshi's read host, every order to its trading host, each on a connection never
    stale - and a third connection of the same kind, to Binance."""

    def __init__(self):
        super().__init__()
        self.metals = B.Line(F_HOST)

    def warm(self):
        """Every connection open, just before a whole minute that looks at a market: its prices, its books, its order."""
        return [x.warm() for x in (self.metals, self.read, self.trade)] == [True, True, True]


class Metals:
    """The three perpetuals as TZ-88's `Metals` gives them to `forecast`: the price of a metal at a second is the close of
    the minute that ended there, asked of Binance once and kept."""

    def __init__(self, line):
        self.line, self.at = line, {}

    def price(self, symbol, u):
        if (symbol, u) not in self.at:
            self.at[symbol, u] = self.ask(symbol, u)
        return self.at[symbol, u]

    def ask(self, symbol, u):
        q = urllib.parse.urlencode({"symbol": symbol, "interval": "1m", "startTime": (u - 60 * CANDLES) * 1000,
                                    "endTime": u * 1000 - 1, "limit": CANDLES})
        try:
            status, _h, data, _none, _ms = self.line("GET", F_HOST, "/fapi/v1/klines?" + q,
                                                     [("User-Agent", UA), ("Accept", "application/json")])
        except (OSError, http.client.HTTPException) as exc:
            raise Unread("%s: %s" % (symbol, type(exc).__name__))
        if status != 200:
            doc = K.json_of(data)
            said = str(doc.get("msg")) if isinstance(doc, dict) else ""      # a refusal of Binance's may name the address
            raise Unread("%s: %d %s" % (symbol, status, re.sub(r"[0-9]{1,3}(\.[0-9]{1,3}){3}", "<address>", said)[:120]))
        try:
            return candle_of(data, u)
        except Unread as exc:
            raise Unread("%s: %s" % (symbol, exc))

    def prune(self, now):
        """What a forecast may ask for again kept - the prices at the index's readings - and an hour of the minutes'."""
        self.at = {(s, u): p for (s, u), p in self.at.items() if u > now - (KEEP_S + 5 * 86400 if u % 3600 == 0 else 3600)}

# ---- the unit --------------------------------------------------------------------------------------------------------


class Unit(B.Unit):
    """TE1 live: GF1's unit - its records, its money, its orders carried to their ends, its holds, its stops and its loop -
    with TZ-88's rule at every whole minute in the place of the informed orders."""

    def __init__(self, paths, k, tg, clock=time.time, sleep=time.sleep, dry=False):
        super().__init__(paths, k, tg, clock=clock, sleep=sleep, dry=dry)
        self.metals, self.metals_t = Metals(k.transport.metals), clock()
        self.values, self.looks, self.shown, self.fed = {}, {}, {}, False
        self.now_at, self.said_not = None, {}      # the index by the metals, for «Статус»; why a side was last not bought

    # -- the listing: the events, their markets, the values published --------------------------------------------------

    def feed(self):
        """The series' listing, whole, every FEED_S: every market of the events that trade or closed in KEEP_S, with
        those it still holds. From it the calendar the rule counts trading days by, and every value published."""
        now = self.clock()
        self.due["feed"] = now + FEED_S
        docs = self.pages("/markets", {"series_ticker": T.SERIES, "min_close_ts": int(now) - KEEP_S, "limit": 1000},
                          "markets")
        if docs is None:
            self.hour["feed_errors"] += 1
            if now - self.feed_t > PENDING_MAX_S:
                raise Wait("READ", "the listing unread for %d s" % (now - self.feed_t))
            return
        self.feed_t, frame, days = now, {}, collections.defaultdict(list)
        for m in docs:
            f = facts(m)
            if f is not None:
                frame[m["ticker"]] = f
                days[B.day_of(m["ticker"])].append(m)
        held = {o["ticker"] for o in self.orders.values() if o.get("status") in DONE and "value" not in o} - set(frame)
        if held:
            frame.update(self.listing(sorted(held)) or {})
        self.frame, EVENTS[:] = frame, sorted(days)
        for d in days:
            try:
                v = T.value_of(days[d], d)
            except (AssertionError, ValueError, AttributeError) as exc:
                v = None
                self.j.write("value", day=G.day_tag(d), error=str(exc)[:120])
            if v is not None and self.values.get(d) != (v["value"], v["settled_us"]):
                self.values[d] = v["value"], v["settled_us"]
                self.j.write("value", day=G.day_tag(d), value=v["value"], settled=v["settled_us"] / US)
        self.values = {d: v for d, v in self.values.items() if d in days}
        self.metals.prune(now)
        self.fed = True

    # -- the rule at a whole minute ------------------------------------------------------------------------------------

    def watched(self, m):
        """The markets a whole minute looks at: TZ-88's minutes of each - after its opening, before its close."""
        return sorted(t for t, f in self.frame.items() if f["status"] == "active" and f.get("strike") and
                      f["open"] // 60 * 60 + 60 <= m and m * US < f["close_us"])

    def forecasts(self, m, act):
        """TZ-88's `forecast` at minute m for each date with a market looked at: {date: (the mean of the index's
        logarithm, its deviation)}, a date with no value public yet absent, and one whose mean stands FAR from the middle
        strike, which is told. None where a metal's price is not given."""
        got = {}
        for d in sorted({B.day_of(t) for t in act}):
            try:
                f = T.forecast(d, [m], self.values, self.metals, T.WEIGHTS)[0]
            except Unread as exc:
                self.hour["metals_errors"] += 1
                self.j.write("metals", m=m, error=str(exc)[:200])
                if m - self.metals_t > PENDING_MAX_S:
                    self.daily("metals")
                return None
            strikes = sorted(x["strike"] for t, x in self.frame.items() if x.get("strike") and B.day_of(t) == d)
            if f is None:
                continue
            if abs(f[0] - math.log(strikes[len(strikes) // 2])) > FAR:
                self.hour["far"] += 1
                self.j.write("far", m=m, day=G.day_tag(d), mean=round(f[0], 6))
                self.daily("far")
                continue
            got[d] = f
        self.metals_t = m
        return got

    def minute(self, m):
        """One whole minute: the forecast by the metals' last closed candles, the open markets' books in one read, both
        sides of each looked at by TZ-88's `edges`, and an order for each side whose look and the look a minute before it
        both hold the edge, by TZ-88's `purchase` - the most the edge makes of a dollar first."""
        self.hour["minutes"] += 1
        act = self.watched(m)
        why = "hold" if self.st.get("hold") is not None else "loading" if not self.fed or self.cash is None else None
        path = self.forecasts(m, act) if act and not why else {}
        if path is None:
            path, why = {}, "metals"
        if not act:
            self.metals_t = m
        bk = self.books(act) if path else {}
        s = round(self.clock() - m, 2)
        if why or s > MINUTE_LATE_S:
            self.hour["missed"] += 1
            self.j.write("minute", m=m, s=s, n=len(act), missed=why or "late")
            return
        picks, seen, quotes = [], {}, {}
        for t in sorted(bk):
            asks = {side: ask_in(bk[t], side) for side in ("yes", "no")}
            q = (m, 1 - asks["no"][0], asks["yes"][0])
            quotes[t] = [str(q[1]), str(q[2]), str(asks["no"][1]), str(asks["yes"][1])]
            looks = T.edges([m], [q], [path.get(B.day_of(t))], self.frame[t]["strike"])
            for side, (_a, n) in asks.items():
                look, was = looks[side][0], self.looks.get((t, side))
                seen[t, side] = m, look
                if was is not None and was[0] == m - 60 and T.purchase([was[1], look]) and not self.taken(t, side):
                    picks.append((-look[2] / float(look[0]), t, side, look, min(SIZE, Fr(int(n)))))
        self.looks = seen
        self.told(m, s, act, bk, path, quotes)
        for _v, t, side, look, n in sorted(picks, key=lambda x: x[:3]):
            self.term_check()
            self.buy(t, side, m, look[0], 0, look[1], bk[t], n)

    def told(self, m, s, act, bk, path, quotes):
        """The minute's line of the journal, from which each of its looks is made again: the metals' prices, each date's
        base, mean and deviation, and the quotes that changed since the line before it - all of them once an hour."""
        if m % 3600 == 0 or self.shown.get("m") != m - 60:
            self.shown = {}
        new = {t: q for t, q in quotes.items() if self.shown.get(t) != q}
        f = {}
        for d, (mean, sd) in path.items():
            base = next(b for b in T.before(d) if b in self.values and self.values[b][1] + T.PUBLIC_S * US <= m * US)
            f[G.day_tag(d)] = [G.day_tag(base), round(mean, 8), round(sd, 8)]
            self.now_at = d, math.exp(mean), base
        self.shown.update(new, m=m)
        self.j.write("minute", m=m, s=s, n=len(act), unread=len(act) - len(bk) if path else 0, f=f, q=new, p={
            x: self.metals.at.get((x, m)) for x in T.SYMBOLS} if path else {})

    def held(self):
        """{market: [the Yes, the No contracts it bought there]}, of the markets not paid yet. Kalshi closes a Yes against a
        No of one market at once and pays the pair's dollar, whatever the market answers."""
        got = collections.defaultdict(lambda: [Fr(0), Fr(0)])
        for o in self.orders.values():
            if o.get("status") == "filled" and "value" not in o:
                got[o["ticker"]][o["side"] == "no"] += R.fx(o["fill"])
        return got

    def money(self):
        """GF1's, the dollar of every pair held taken off what stands open and at risk: it is paid already."""
        x, pairs = super().money(), sum((min(h) for h in self.held().values()), Fr(0))
        return dict(x, open=x["open"] - pairs, risk=x["risk"] - pairs)

    def tally(self):
        """GF1's, what stands open told apart: the contracts closed by the other side of their market - `shut`, the markets,
        and `known`, what they made, which no answer changes - and the rest, their count, cost and worth."""
        x, both = super().tally(), {t: h for t, h in self.held().items() if min(h)}
        x.update(shut=len(both), known=Fr(0))
        for t, h in both.items():
            n, f = min(h), self.frame.get(t, {})
            cost = sum((self.cost(o) * n / h[o["side"] == "no"] for o in self.orders.values() if o["ticker"] == t and
                        o.get("status") == "filled" and "value" not in o), Fr(0))
            x["known"] += n - cost
            x["open"] -= cost
            x["open_n"] -= sum(1 for o in self.bought() if o["ticker"] == t and "value" not in o and h[
                o["side"] == "no"] == n)
            x["last"] -= n if f.get("last") is not None else 0
            x["bid"] -= n * ((f.get("yb") or 0) + (0 if f.get("ya") is None else 1 - f["ya"]))
        return x

    def buy(self, t, side, m, a, sig_us, p, book, count=SIZE, kind="rule"):
        """One order at the ask `a`, for a side whose chance is `p`: `count` contracts, by the rule as many whole ones of
        them as the ceiling and the cash pay for, each that closes one of the other side bringing its pair's dollar; its
        line written before it is sent and its answer before anything else. Returns what became of it."""
        room = {"ceiling": R.fx(self.st["ceil"]) - self.money()["risk"], "cash": self.cash or Fr(0)}
        tight, h = min(room, key=room.get), self.held()[t]
        free = max(h[side == "yes"] - h[side == "no"], Fr(0))

        def takes(n):
            return B.cap_of(a, n) - min(n, free)
        n = next((x for x in range(int(count), 0, -1) if takes(Fr(x)) <= room[tight]), 0) if kind == "rule" else \
            count if takes(count) <= room[tight] else 0
        why = "dry" if self.dry and kind == "rule" else "series" if not self.series_ok(T.SERIES) else \
            "refused before" if any(self.orders[c].get("status") == "refused" for c in self.by_t.get(t, ())) else \
            None if n else tight
        if why is not None:
            self.hour["not:" + why] += 1
            if self.said_not.get((t, side)) != why:       # the same side for the same ground every minute: one line
                self.said_not[t, side] = why
                self.j.write("not", ticker=t, side=side, m=m, ask=str(a), chance=round(float(p), 6), why=why)
            if why in ("cash", "ceiling", "series"):
                self.daily(why)
            return why
        coid, cap, chance = "te1-" + os.urandom(8).hex(), B.cap_of(a, Fr(n)), float(p)
        self.note(coid, kind=kind, ticker=t, side=side, m=m, price=str(a), count=str(Fr(n)), cap=str(cap), t=self.clock(),
                  chance=round(chance, 6), at_ask=str(B.offered(book, side, a, a)[1]), deep=str(deep(book, side, chance)),
                  status="sent")
        r = self.call("POST", "/portfolio/events/orders", body=order_body(t, coid, side, a, Fr(n)))
        got = self.answer(coid, r)
        if got in DONE:
            self.cash -= takes(Fr(n))    # until the ledger reads the account again
        return got

    def own_resting(self):
        """The unit's own orders among the subaccount's resting ones - none, its orders being immediate or cancel: each
        found is cancelled by its id. How many, or None where the list did not read."""
        rows = self.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        mine = [o for o in rows or () if str(o.get("client_order_id") or "").startswith("te1-")]
        for o in mine:
            self.k.call("DELETE", "/portfolio/events/orders/" + urllib.parse.quote(o["order_id"], safe=""),
                        query={"market_ticker": o["ticker"], "subaccount": SUB})
        return None if rows is None else len(mine)

    def check(self):
        """The highest its settled result has stood, kept with its state, and the stop where that result has fallen
        FALL_LIMIT from there; then GF1's reading by dates."""
        made, high = -self.money()["lost"], R.fx(self.st.get("high", "0"))
        if made > high:
            self.st["high"] = str(made)
        elif high - made >= FALL_LIMIT:
            raise Stop("FALL", "the settled result %s USD, %s at its highest" % (R.usd_signed(made), R.usd_signed(high)))
        super().check()

    # -- what the Boss reads -------------------------------------------------------------------------------------------

    def report(self, text, silent=False):
        """GF1's messages in this unit's name, that of its start its own."""
        return super().report(STARTED if text.startswith("GF1 запущен") else text.replace("GF1", "TE1"), silent)

    def daily(self, why):
        """What keeps a purchase from being made, told the Boss once a UTC day."""
        day, told = int(self.clock() // G.DAY), self.st.setdefault("told", {})
        if told.get(why) != day:
            told[why] = day
            self.report("TE1 · " + {
                "cash": "на субсчёте Kalshi не хватает денег на покупку — бот её пропустил.",
                "ceiling": "бот дошёл до своего предела %s $ — покупки сверх него пропускает." % R.usd(R.fx(self.st["ceil"]), 0),
                "series": "Kalshi изменила комиссию на этом рынке — бот не покупает до решения Архитектора.",
                "metals": "Binance больше десяти минут не отдаёт цены металлов — бот не покупает, пока они не вернутся. "
                          "От вас ничего не нужно.",
                "far": "прогноз индекса слишком далеко от ставок Kalshi — бот на них не покупает, Архитектор разберёт."}[why],
                silent=True)

    def lines(self, x):
        """What every report says: the cash, the open purchases, the loss against its limit, the reading."""
        rd, n = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"}), len(self.units())
        nxt = [k for k in LOOKS if k > rd["n"]]
        read = "EARN после %d дней — заработок доказан" % rd["n"] if rd["verdict"] == "EARN" else \
            "NO EARN после %d дней" % rd["n"] if rd["verdict"] == "NO EARN" else \
            "решения нет; готово дней: %d, %s" % (n, "следующая — после %d" % nxt[0] if nxt else "проверок больше нет")
        got = ["Свободные деньги бота на Kalshi: %s" % (R.usd(self.cash) + " $" if self.cash is not None else
                                                        "ещё не прочитаны")]
        if x["open_n"]:
            got.append("Ждут расчёта: %d, куплены за %s $; сейчас по последним сделкам %s $, по лучшей цене покупки %s $ — "
                       "это не убыток, бот держит до расчёта" % (x["open_n"], R.usd(x["open"]), R.usd(x["last"]),
                                                                 R.usd(x["bid"])))
        else:
            got.append("Ждут расчёта: 0")
        if x["shut"]:
            got.append("Закрыты встречной ставкой: %d, их итог %s $ уже известен, в общий войдёт с расчётом дня" % (
                x["shut"], R.usd_signed(x["known"])))
        got += ["Бот остановится сам, если рассчитанные сделки потеряют %s $ или их итог упадёт на %s $ от лучшего; сейчас "
                "итог %s $, лучший %s $" % (R.usd(LOSS_LIMIT, 0), R.usd(FALL_LIMIT, 0), R.usd_signed(
                    -self.money()["lost"]), R.usd_signed(R.fx(self.st.get("high", "0")))), "Проверка по дням: " + read]
        h = self.st.get("hold")
        if h is not None:
            got.append("Пауза с %s: %s" % (M.clock_text(h["t"], self.clock()), HELD[h["reason"]]))
        elif self.clock() - self.metals_t > PENDING_MAX_S:
            got.append("Цены металлов не читаются с %s — покупок нет" % M.clock_text(self.metals_t, self.clock()))
        return got

    def status_text(self):
        """«Статус»: the rule in one line, the results, what every report says and the index by the metals. No request."""
        x, start = self.tally(), self.st.get("start_ts", 0)
        got = ["TE1 · Kalshi, индекс металлов для электромобилей · покупает там, где цена отстала от металлов, до %s "
               "контрактов за раз" % R.usd(SIZE, 0),
               "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
               R.utc(start)[:16].replace("T", " "),
               "Рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (x["n"], x["won"], x["n"] - x["won"],
                                                                        R.usd_signed(x["result"]))] + self.lines(x)
        if self.now_at is not None and self.now_at[2] in self.values:
            d, level, base = self.now_at
            got.append("Индекс %s по металлам сейчас около %s; последний опубликованный — %s за %s" % (
                time.strftime("за %d.%m", time.gmtime(d)), R.usd(Fr(level), 1), R.usd(Fr(self.values[base][0]), 2),
                time.strftime("%d.%m", time.gmtime(base))))
        return "\n".join(got)

    def trades_text(self):
        """«Сделки»: the last settled and the last bought, newest first. No request."""
        now, mine = self.clock(), sorted(self.bought(), key=lambda o: -o["t"])
        done = sorted((o for o in mine if "value" in o), key=lambda o: (-o["settled"], -o["t"]))
        wait = [o for o in mine if "value" not in o]
        day = [B.back_of(o) - self.cost(o) for o in done if o["settled"] > now - 86400]

        def line(o, tail=""):
            n = R.fx(o["fill"])
            return "%s — «%s», %s по %s $%s" % (name_of(o["ticker"]), {"yes": "да", "no": "нет"}[o["side"]],
                                                R.usd(n, 0 if n.denominator == 1 else 2), R.usd(R.fx(o["price"])), tail)
        won = sum(1 for y in day if y > 0)
        return "\n".join(
            ["TE1 · сделки", "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                len(day), won, len(day) - won, R.usd_signed(sum(day, Fr(0)))), "",
             "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))] +
            [line(o, " → %s $" % R.usd_signed(B.back_of(o) - self.cost(o))) for o in done[:TRADES_DONE]] +
            ["", "Ждут расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))] +
            [line(o) for o in wait[:TRADES_OPEN]])

# ---- the modes -------------------------------------------------------------------------------------------------------


def assert_kalshi_host():
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)],
                         R.host_keys(), os.path.isdir(ETC))
    return all(checks.values()), checks


def mode_host():
    ok, checks = assert_kalshi_host()
    R.print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def open_venue(paths, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    """Kalshi's client over the three venues' connections, and Telegram's; over a stand-in the client's pace too is on its
    clock, never on the host's."""
    kid, seed = R.load_key(paths)
    k = K.Kalshi(transport or Venues(), kid, seed, clock=clock, sleep=sleep, mono=clock if transport else time.monotonic)
    return k, R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))


def ready_flow(u):
    """G-READY's reads and checks over a unit's own reads: (checks, facts)."""
    f, k = {}, u.k
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    rows = u.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances")
    f["subaccounts"] = sorted({x.get("subaccount_number") for x in rows}) if rows is not None else None
    f["cash"] = R.sub_cash(rows, SUB, SHARD)
    f["own_resting"] = u.own_resting()
    f["series"] = u.series_ok(T.SERIES)
    u.feed()
    m = int(u.clock() // 60) * 60
    act = u.watched(m)
    f["open"], f["values"] = len(act), len(u.values)
    path = u.forecasts(m, act) if act else {}
    f["forecast"] = {G.day_tag(d): [round(math.exp(x[0]), 2), "%.2f%%" % (100 * x[1])] for d, x in (path or {}).items()}
    try:
        f["metals"] = {s: u.metals.price(s, m) for s in T.SYMBOLS}
    except Unread as exc:
        f["metals"] = str(exc)
    try:
        f["bot"] = bool(u.tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    return {"R1 the exchange trading": f["trading"],
            "R2 this key's one subaccount %d: Kalshi's listing of balances holds its rows alone" % SUB:
                f["subaccounts"] == [SUB],
            "R3 its cash on shard 0 at least %s USD" % R.usd(READY_CASH, 0): f["cash"] is not None and f["cash"] >=
                READY_CASH,
            "R4 none of the unit's own orders resting": f["own_resting"] == 0,
            "R5 the series at the fee type %s" % FEE_TYPE: f["series"],
            "R6 an event open, at least %d markets" % MARKETS_MIN: f["open"] >= MARKETS_MIN,
            "R7 Binance's prices of the three metals": isinstance(f["metals"], dict),
            "R8 a forecast made for every event open": bool(path) and set(path) == {B.day_of(t) for t in act},
            "R9 the bot answers, its chat pinned": f["bot"]}, f


def fact_text(f):
    return {x: str(v) if isinstance(v, Fr) else v for x, v in f.items()}


def mode_ready(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        R.floors()
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)

    class Dry(Unit):                     # it reads: no journal, no order's line, no state, no message
        def note(self, coid, **fields):
            raise GuardError("a write in ready")

        def report(self, text, silent=False):
            return True

    u = Dry(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    u.j = types.SimpleNamespace(write=lambda kind, **kw: out("READ %s %s" % (kind, kw)) if "error" in kw else None)
    checks, f = ready_flow(u)
    out("ACCOUNT %s" % fact_text(f))
    return 0 if R.print_checks("G-READY", checks) else 4


GATES = ("G-ALONE", "G-BOOKS", "G-BUY", "G-FEE", "G-NONE", "G-LOOK")


def first_updates(tg, sleep):
    """The chat's pending updates, asked again for half a minute: Telegram answers `409 Conflict` while it still holds the
    last poll of the bot that spoke here before."""
    for n in range(6):
        try:
            return tg.updates(None, 0)
        except R.TgError as exc:
            if n == 5:
                raise
            out("TELEGRAM %s; asked again in 5 s" % str(exc)[:120])
            sleep(5)


def prove_flow(paths, k, tg, clock=time.time, sleep=time.sleep):
    """G-PROVE over the unit's own code: G-READY; its state begun, its ceiling LIMIT; G-ALONE - no order of anyone's resting
    on the subaccount, which KM1's stop left empty; GF1's prove_order - G-BOOKS, G-BUY, G-FEE, G-NONE; then the unit's own
    loop, buying nothing, until two whole minutes running have been looked at - G-LOOK. Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    assert not (R.load_json(paths.state) or {}).get("served"), "BLOCKED: the unit has served: its state is its own"
    u = Unit(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    checks, f = ready_flow(u)
    rec["ready"], rec["facts"] = checks, fact_text(f)
    if not R.print_checks("G-READY", checks):
        rec["pass"] = False
        return rec
    u.cash = f["cash"]
    u.st = {"v": 1, "start_ts": int(clock()), "b0": str(f["cash"]), "ceil": str(LIMIT), "code_sha256": code_sha(),
            "reading": {"n": 0, "verdict": "UNDECIDABLE"}}
    ups = first_updates(tg, sleep)       # a command the chat still holds from before this run is not this run's
    u.st["tg_offset"] = max(x["update_id"] for x in ups) + 1 if ups else None
    tg.send("TE1 · KM1 завершён, теперь в этот чат пишет новый бот — TE1. Идёт проверка, около пяти минут; нажимать ничего "
            "не нужно.", silent=M.asleep(clock()))
    u.save()
    try:
        rest = u.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        rec["rest"], rec["G-ALONE"] = None if rest is None else len(rest), rest == []
        if rec["G-ALONE"]:
            B.prove_order(u, rec)
        t0, looked = clock(), []
        while all(rec.get(g) for g in GATES[:-1]) and not rec.get("G-LOOK") and clock() - t0 < PROVE_LOOK_S:
            was = u.hour["minutes"], u.hour["missed"]
            u.step()
            if u.hour["minutes"] > was[0]:
                looked = looked + [u.last_m] if u.hour["missed"] == was[1] and u.looks else []
            rec["G-LOOK"] = len(looked) >= 2
        rec["look"] = {"minutes": looked, "sides": len(u.looks), "edge": round(max(
            (x[1][2] for x in u.looks.values() if x[1]), default=0), 4), "not": u.hour["not:dry"]}
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
    u.st.pop("hold", None)
    u.save()
    rec["counts"], rec["pass"] = dict(u.hour), all(rec.get(g) for g in GATES)
    return rec


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        ok, _checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host"
        R.floors()
    R.ensure_dir(paths.var)
    if R.proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    rec = prove_flow(paths, k, tg, clock, sleep)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    out("ACCOUNT %s" % rec["facts"])
    for g in GATES:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: resting %s; books %s; bought %s, on a connection opened before it %s; a bid nothing "
        "meets: %s; looked at %s; stop %s" % (n, rec.get("rest"), rec.get("books"), rec.get("buy"), rec.get("warm"),
                                              rec.get("none"), rec.get("look"), rec.get("stop")))
    out("G-PROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    return 0 if rec["pass"] else 4


def mode_serve(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, max_loops=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if transport is None:
        ok, checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
        R.floors()
        signal.signal(signal.SIGTERM, _term)
        assert R.proved(paths, code_sha()), "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts") and st.get("ceil"), "BLOCKED: no state of the unit's"
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    u = Unit(paths, k, tg, clock=clock, sleep=sleep)
    try:
        rc = u.run(max_loops)
    except Exception:
        u.j.write("error", trace=traceback.format_exc()[-2000:])
        u.report("TE1: ошибка в работе — systemd запустит его снова через минуту; купленное держится.")
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi, Binance and Telegram -------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += max(s, 0)


class World:
    """Events of KXTRUEV's kind and the metals they are read from, by a generator of its own, the same on every run: three
    prices walking minute by minute; an index that follows them by the rule's weights and a rest of its own, read at 17:00
    in New York and published the day after; fifteen strikes, their maker quoting by the prices of two hours and a half
    before, a few cents wide, moving his quotes between whole minutes."""

    def __init__(self, first, days, seed=5):
        self.x, self.t0, n = seed, first - 4 * 86400, (days + 6) * 1440
        self.closes = {}
        for s, level, sd in zip(T.SYMBOLS, (6.0, 1600.0, 1500.0), (0.0006, 0.0006, 0.0008)):
            p, got = math.log(level), []
            for _i in range(n):
                p += sd * self.bell()
                got.append(math.exp(p))
            self.closes[s] = got
        self.quiet = set()               # (symbol, minute) of candles without a trade
        self.events, self.value = {}, {}
        dates = [d for d in (first + 86400 * i for i in range(-3, days)) if time.gmtime(d).tm_wday < 5]
        level = 1000.0
        for i, d in enumerate(dates):
            if i:
                b = dates[i - 1]
                level *= math.exp(self.lead(read_at(b), read_at(d)) + 0.0022 * self.bell())
            self.value[d] = round(level, 2)
        for i, d in enumerate(dates):
            strikes = [round(self.value[dates[max(i - 2, 0)]] + 10 * j, 2) for j in range(-7, 8)]
            w = {"open": d + 4200, "close": d + 86400 + 17940, "paid": d + 86400 + 50700 + self.rnd(3600), "value":
                 "%.2f" % self.value[d], "markets": {}}
            for k in strikes:
                w["markets"]["%s-%s-T%.2f" % (T.SERIES, G.day_tag(d), k)] = {
                    "strike": k, "quotes": self.maker(d, dates[max(i - 1, 0)], k, w) if i else [],
                    "result": "yes" if self.value[d] > k else "no"}
            self.events[d] = w

    def rnd(self, k):
        self.x = (self.x * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        return (self.x >> 33) % k

    def bell(self):
        """A draw near the normal, of deviation 1: twelve uniform ones."""
        return sum(self.rnd(10000) for _i in range(12)) / 10000 - 6.0

    def price(self, symbol, u):
        """The close of the minute that ended at `u`: what TZ-88's `Metals` reads of the publisher's archive."""
        return self.closes[symbol][(u - 60 - self.t0) // 60]

    def lead(self, a, b):
        return sum(w * math.log(self.price(s, b) / self.price(s, a)) for s, w in zip(T.SYMBOLS, T.WEIGHTS))

    def maker(self, d, b, k, w):
        quotes, end = [], read_at(d)
        for i in range(1, (w["close"] - w["open"]) // 60):
            if i > 1 and self.rnd(11):
                continue
            t = min(w["open"] + 60 * i, end)
            mean = math.log(self.value[b]) + self.lead(read_at(b), max(t - 9000, read_at(b)))
            p = T.student5((mean - math.log(k)) / math.sqrt(0.0045 ** 2 + 0.0115 ** 2 * max(0, end - t) / 82800))
            mid, half = round(100 * p) + self.rnd(9) - 4, 1 + self.rnd(3)
            yb, ya = min(max(mid - half, 0), 99), min(max(mid + half, 1), 100)
            quotes.append((w["open"] + 60 * i - 30 + self.rnd(20), Fr(yb, 100), Fr(ya, 100)))
        return quotes


class Fake:
    """Kalshi's Trade API as KM1's key meets it, Binance's candles and Telegram's Bot API, in process, over a World served
    as of the clock. The listing is a copy up to fifteen seconds old, as Kalshi caches it; a request takes `lat` seconds
    beside the client's own pause; an order meets the book of its instant, a level of it `depth` contracts; its record is
    listed after `olag` reads and its fill after `flag`. Beside them what KM1 left on the subaccount, which the unit must
    leave alone."""
    signed = 40                          # the first requests whose Ed25519 signature is verified

    def __init__(self, clock, pub, kid, world, cash=Fr(49), chat=777003):
        self.clock, self.pub, self.kid, self.world, self.cash, self.chat = clock, pub, kid, world, cash, chat
        self.orders, self.fills, self.paid, self.log, self.left = [], [], set(), [], {}
        self.net = collections.Counter()         # each market's contracts, Yes above zero: Kalshi holds one side alone
        self.left_orders, self.edit, self.better = [], {}, {}      # edit: a market's fields changed; better: a small quote
        self.lat, self.depth, self.olag, self.flag, self.skew, self.reads = 0.05, Fr(100), 1, 1, 0, collections.Counter()
        self.down, self.answers, self.gone, self.boom, self.fee = {}, {}, 0, False, {}       # down: a path, until when
        self.updates, self.sent, self.uid, self.tg_down, self.busy, self.on_poll = [], [], 100, False, 0, []
        self.market_of = {t: (d, x) for d, w in world.events.items() for t, x in w["markets"].items()}
        self.at = {t: [q[0] for q in x["quotes"]] for t, (_d, x) in self.market_of.items()}

    def reply(self, status, doc):
        return status, {"date": email.utils.formatdate(self.clock() + self.skew, usegmt=True)}, \
            json.dumps(doc).encode("utf-8"), None, 5

    def err(self, status, code, details=""):
        return self.reply(status, {"error": {"code": code, "message": code, "details": details}})

    def quote(self, t, at):
        i = bisect.bisect_right(self.at[t], at)
        return self.market_of[t][1]["quotes"][i - 1][1:] if i else (Fr(0), Fr(1))

    def book(self, t):
        yb, ya = self.quote(t, self.clock())
        yes, no = ({yb: self.depth} if yb > 0 else {}), ({1 - ya: self.depth} if ya < 1 else {})
        if t in self.better:             # fewer contracts than one, a cent better on both sides
            (yes.update({yb + Fr(1, 100): self.better[t]}), no.update({1 - ya + Fr(1, 100): self.better[t]}))
        return yes, no

    def market(self, t, at):
        d, x = self.market_of[t]
        w = self.world.events[d]
        st = "active" if w["open"] <= at < w["close"] else "initialized" if at < w["open"] else \
            "finalized" if at >= w["paid"] else "closed"
        yb, ya = self.quote(t, at) if st == "active" else (Fr(0), Fr(1))
        m = {"ticker": t, "event_ticker": t.rsplit("-", 1)[0], "market_type": "binary", "exchange_index": 0, "status": st,
             "open_time": iso(w["open"]), "close_time": iso(w["close"]), "strike_type": "greater", "floor_strike": x["strike"],
             "yes_bid_dollars": "%.4f" % yb, "yes_ask_dollars": "%.4f" % ya, "volume_fp": "0.00",
             "last_price_dollars": "%.4f" % ((yb + ya) / 2), "result": "", "expiration_value": ""}
        if st == "finalized":
            m.update(result=x["result"], settlement_value_dollars="1.0000" if x["result"] == "yes" else "0.0000",
                     settlement_ts=iso(w["paid"]), expiration_value=w["value"])
        m.update(self.edit.get(t, {}))
        return m

    def pay(self):
        """What the account holds of a market paid since is credited, as Kalshi does, before anything lists it."""
        for t in [t for t in self.net if t not in self.paid]:
            d, x = self.market_of[t]
            if self.clock() >= self.world.events[d]["paid"]:
                self.paid.add(t)
                self.cash += max(self.net[t] if x["result"] == "yes" else -self.net[t], 0)

    def kalshi(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        q, p = urllib.parse.parse_qs(qs), path[len(K_PREFIX):]
        one = {k: v[-1] for k, v in q.items()}
        self.clock.sleep(self.lat)
        self.log.append((method, p, one, body, self.clock()))
        self.reads["all"] += 1
        self.pay()
        if h.get("KALSHI-ACCESS-KEY") != self.kid or self.reads["all"] <= self.signed and not K.ed_verify(
                self.pub, K.pre_sign(h.get("KALSHI-ACCESS-TIMESTAMP", ""), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", ""))):
            return self.err(401, "authentication_error")
        if self.clock() < self.down.get(p, 0):
            return self.err(503, "service_unavailable")
        if p.startswith("/portfolio/") and method == "GET" and p != "/portfolio/subaccounts/balances":
            assert one.get("subaccount") == "1", "a read of the account naming no subaccount: %s" % p
        if p == "/exchange/status":
            return self.reply(200, {"trading_active": True})
        if p == "/portfolio/subaccounts/balances":
            return self.reply(200, {"subaccount_balances": [
                {"subaccount_number": 1, "exchange_index": 0, "balance": "%.6f" % self.cash}]})
        if p == "/series/" + T.SERIES:
            return self.reply(200, {"series": dict({"ticker": T.SERIES, "fee_type": "quadratic", "fee_multiplier": 1},
                                                   **self.fee)})
        if p == "/markets":
            at = self.clock() - self.clock() % 15
            ts = one["tickers"].split(",") if "tickers" in one else [
                t for d, w in self.world.events.items() if at >= w["open"] - 600 and w["close"] >= int(one["min_close_ts"])
                for t in w["markets"]] if one.get("series_ticker") == T.SERIES else []
            return self.reply(200, {"cursor": "", "markets": [self.market(t, at) for t in ts if t in self.market_of]})
        if p == "/markets/orderbooks":
            return self.reply(200, {"orderbooks": [{"ticker": t, "orderbook_fp": {
                k: [["%.4f" % x, "%.2f" % s] for x, s in sorted(side.items())] for k, side in zip(
                    ("yes_dollars", "no_dollars"), self.book(t))}} for t in q["tickers"]]})
        if p == "/portfolio/positions":
            net = collections.Counter(self.left)
            for t, n in self.net.items():
                net[t] += n if t not in self.paid else 0
            return self.reply(200, {"cursor": "", "market_positions": [
                {"ticker": t, "position_fp": "%.2f" % n} for t, n in sorted(net.items()) if n]})
        if p == "/portfolio/fills":
            self.reads["fills"] += 1
            return self.reply(200, {"cursor": "", "fills": [
                {k: v for k, v in f.items() if k != "_seen"} for f in self.fills if f["_seen"] <=
                self.reads["fills"] and one.get("order_id") in (None, f["order_id"])]})
        if p == "/portfolio/orders" and method == "GET":
            self.reads["orders"] += 1
            return self.reply(200, {"cursor": "", "orders": [
                {k: v for k, v in o.items() if k != "_seen"} for o in self.orders + self.left_orders if o["_seen"] <=
                self.reads["orders"] and one.get("ticker") in (None, o["ticker"]) and one.get("status") in (
                    None, o["status"])]})
        if p == "/portfolio/events/orders" and method == "POST":
            return self.order(json.loads(body.decode("utf-8")))
        raise AssertionError("a request the unit never makes: %s %s" % (method, p))

    def order(self, b):
        assert set(b) == {"ticker", "client_order_id", "side", "count", "price", "time_in_force",
                          "self_trade_prevention_type", "subaccount"} and b["subaccount"] == 1 and b[
                              "time_in_force"] == "immediate_or_cancel" and b["client_order_id"].startswith("te1-"), b
        if self.boom:
            raise IndexError("a fault of the stand-in's, which no code of the unit's catches")
        w = self.answers.get(b["ticker"], self.answers.get("*"))
        if w and w[0] != "lose":
            return self.err(*w)
        if self.market(b["ticker"], self.clock())["status"] != "active":
            return self.err(409, "market_inactive")
        yes, no = self.book(b["ticker"]) if not self.gone else ({}, {})
        self.gone = max(self.gone - 1, 0)
        side, y, count, got, paid, fee, met = b["side"], Fr(b["price"]), Fr(b["count"]), Fr(0), Fr(0), Fr(0), []
        n, held = len(self.orders) + 1, self.net[b["ticker"]]
        oid = "%08x-0000-4000-8000-%012x" % (0x7e100000 + n, n)
        for p in sorted(yes if side == "ask" else no, reverse=True):     # the best bid of the other side first
            at = p if side == "ask" else 1 - p
            take = min(count - got, (yes if side == "ask" else no)[p])
            if take <= 0 or (at < y if side == "ask" else at > y):
                break
            px = at if side == "bid" else 1 - at
            cut = Fr(math.ceil(Fr(7, 100) * take * px * (1 - px) * 10000), 10000)
            got, paid, fee = got + take, paid + take * px, fee + cut
            met.append({"fill_id": "f-%d-%s" % (n, p), "trade_id": "f-%d-%s" % (n, p), "order_id": oid, "ticker":
                               b["ticker"], "outcome_side": "yes" if side == "bid" else "no", "count_fp": "%.2f" % take,
                               "yes_price_dollars": "%.4f" % at, "no_price_dollars": "%.4f" % (1 - at), "fee_cost":
                               "%.6f" % cut, "is_taker": True, "created_time": iso(self.clock()), "_seen":
                               self.reads["fills"] + self.flag})
        pairs = min(got, max(-held if side == "bid" else held, 0))       # what it closes of the other side, paid at once
        if paid + fee - pairs > self.cash:
            return self.err(400, "insufficient_balance")
        self.cash -= paid + fee - pairs
        self.net[b["ticker"]] += got if side == "bid" else -got
        self.fills += met
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": b["ticker"],
                            "status": "executed" if got == count else "canceled", "fill_count_fp": "%.2f" % got,
                            "_seen": self.reads["orders"] + self.olag})
        if w and w[0] == "lose":
            raise OSError(104, "connection reset")
        return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": "%.2f" % got,
                                "remaining_count": "0.00", "ts_ms": 1})

    def binance(self, method, host, path_qs, headers, body=None, timeout=None):
        """Binance's `GET /fapi/v1/klines`: the candles that opened from startTime to endTime, `limit` at most, the one
        still running among them where it is asked for."""
        path, _q, qs = path_qs.partition("?")
        one = {k: v[-1] for k, v in urllib.parse.parse_qs(qs).items()}
        self.clock.sleep(3 * self.lat)
        self.reads["binance"] += 1
        assert method == "GET" and path == "/fapi/v1/klines" and one["interval"] == "1m" and not body and set(
            dict(headers)) == {"User-Agent", "Accept"}, path_qs
        s = one["symbol"]
        if self.clock() < self.down.get(s, 0) or self.clock() < self.down.get("binance", 0):
            raise OSError(110, "timed out")
        if s in self.answers:
            return self.answers[s][0], {}, json.dumps(self.answers[s][1]).encode(), None, 1
        rows, t = [], -(-int(one["startTime"]) // 60000) * 60
        while t * 1000 <= min(int(one["endTime"]), self.clock() * 1000) and len(rows) < int(one["limit"]):
            c = repr(self.world.price(s, t + 60))
            quiet = (s, t) in self.world.quiet or (s, "all") in self.world.quiet
            rows.append([t * 1000, c, c, c, c, "0" if quiet else "5.1", t * 1000 + 59999, "30", 0 if quiet else 7, "2", "12",
                         "0"])
            t += 60
        return 200, {}, json.dumps(rows).encode(), None, 1

    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name, params = path_qs.rsplit("/", 1)[1], json.loads(body.decode("utf-8")) if body else {}

        def ok(result):
            return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1
        if self.tg_down or name == "getUpdates" and self.busy > 0:
            self.busy -= 1
            return 200, {}, b'{"ok": false, "error_code": 409, "description": "Conflict"}', None, 1
        if name == "getMe":
            return ok({"id": 2, "is_bot": True})
        if name == "getUpdates":
            if params.get("timeout") and self.on_poll:
                self.on_poll.pop(0)()
            rows = [u for u in self.updates if u["update_id"] >= (params.get("offset") or 0)]
            if not rows:
                self.clock.sleep(params.get("timeout") or 0)
            return ok(rows)
        assert name == "sendMessage" and params["chat_id"] == self.chat, name
        self.sent.append((params["text"], params["disable_notification"]))
        return ok({"message_id": len(self.sent)})

    def push(self, text, chat=None):
        self.uid += 1
        self.updates.append({"update_id": self.uid, "message": {"text": text, "chat": {
            "id": self.chat if chat is None else chat, "type": "private"}}})


class Wire:
    """A connection of K2's Link to one of the venues before the stand-in, in Conn4's place. Kalshi's read host serves a
    GET and nothing else, its trading host everything but a GET; opening one takes a quarter of a second; the host closes
    one idle for IDLE_S, and a request sent on it has no answer."""
    IDLE_S = 60
    host = None                          # the stand-in's host of its own: its Fake, its clock and these counts

    def __init__(self, name, _port, timeout=None, context=None):
        self.name, self.timeout, self.sock = name, timeout, None

    def connect(self):
        n = Wire.host.wires
        if self.name in Wire.host.cut:
            raise OSError(113, "No route to host")
        self.sock, n[self.name, "opened"] = types.SimpleNamespace(settimeout=lambda _s: None), n[self.name, "opened"] + 1
        Wire.host.clk.sleep(0.25)
        self.at = Wire.host.clk()

    def close(self):
        self.sock = None

    def request(self, method, path_qs, body=None, headers=None):
        COUNTS["requests"] -= 1          # Link counted a request of the network's
        if self.sock is None:
            Wire.host.wires[self.name, "cold"] += 1
            self.connect()
        self.sent = method, path_qs, list((headers or {}).items()), body

    def getresponse(self):
        h, (method, path_qs, headers, body) = Wire.host, self.sent
        if h.clk() - self.at > self.IDLE_S:
            h.wires[self.name, "dropped"] += 1
            raise http.client.RemoteDisconnected("Remote end closed connection without response")
        if self.name == F_HOST:
            status, hdrs, data, _src, _ms = h.fk.binance(method, F_HOST, path_qs, headers, body)
        elif (method == "GET") != (self.name == K_READ):
            h.wires[self.name, "refused"] += 1
            status, hdrs, data = 403, {}, b"<html><head><title>403 Forbidden</title></head></html>"
        else:
            status, hdrs, data, _src, _ms = h.fk.kalshi(method, K_HOST, path_qs, headers, body)
        self.at = h.clk()
        return types.SimpleNamespace(status=status, will_close=False, read=lambda: data, getheaders=lambda: list(
            hdrs.items()))


def replayed(world, t0, t1):
    """The purchases TE0's census makes of a world between two instants: TZ-88's `forecast`, `edges` and `purchase` over
    every whole minute of every market at once, each value from the instant it was settled at."""
    keep, EVENTS[:] = list(EVENTS), sorted(world.events)
    values = {d: (float(w["value"]), int(w["paid"]) * US) for d, w in world.events.items()}
    found = {}
    for d, w in sorted(world.events.items()):
        mins = [u for u in range(w["open"] // 60 * 60 + 60, w["close"], 60) if t0 <= u <= t1]
        if d == min(world.events) or not mins:
            continue
        path = T.forecast(d, mins, values, world, T.WEIGHTS)
        for t, x in w["markets"].items():
            for side, looks in T.edges(mins, x["quotes"], path, x["strike"]).items():
                got = T.purchase(looks)
                if got is not None:
                    found[t, side] = mins[got[0]], got[1]
    EVENTS[:] = keep
    return found


def mode_selftest():
    passed = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        passed[0] += 1

    def fails(fn, exc=AssertionError):
        try:
            fn()
        except exc:
            return True
        return False

    class under:
        """A flow under its own mode's audit policy, as its host runs it (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    # the frozen files: Ed25519 against RFC 8032's first vector, the loader, and the rule as TZ-88 gated it
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a" and
       K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1")
    f88 = (os.path.join(HERE, FROZEN["tz88"][0]), FROZEN["tz88"][1])
    ok(fails(lambda: load_frozen(f88[0], "0" * 64, ["WEIGHTS"], {})) and fails(lambda: load_frozen(*f88, ["LOW"], {})) and
       fails(lambda: load_frozen(*f88, ["forecast"], {})) and load_frozen(*f88, ["WEIGHTS"], {}).WEIGHTS == T.WEIGHTS,
       "a frozen file at another hash, a part of a statement, or a rule whose names its environment lacks refused")
    ok((T.SERIES, T.SYMBOLS, T.WEIGHTS, T.SD_DAY, T.SD_COPPER, T.COPPER_S, T.PUBLIC_S, T.BASES, T.EDGE, T.LOW, T.HIGH,
        T.MIN_BUYS, G.MIN_FILLS, G.FEE, G.DELTA) == ("KXTRUEV", ("COPPERUSDT", "XPTUSDT", "XPDUSDT"), (0.65, 0.05, 0.05),
                                                     0.0033, 0.0115, 82800, 60, 3, 0.08, 0.05, 0.95, 3, 3, Fr(7, 100),
                                                     Fr(1, 100)), "the rule's terms, TZ-88's own")
    ok(list(LOOKS) == [10, 20, 30, 40] and all(abs(1 - G.t_tail(float(c), n - 1) * 1600) < 1e-9 for n, c in LOOKS.items()),
       "each look's tail 1/1600, four in all")
    ok((SIZE, LIMIT, LOSS_LIMIT, FALL_LIMIT, SUB, FEE_TYPE, MEM_FLOOR, DISK_FLOOR) == (
        10, 50, 25, 40, 1, "quadratic", 201432000, 2247483648),
       "the size, the ceiling, the two limits, the subaccount and the floors")
    # the calendar, the market, its ask, the order, a candle
    day = calendar.timegm
    ok([(read_at(day(d + (0, 0, 0))) - day(d + (0, 0, 0))) // 3600 for d in (
        (2026, 3, 6), (2026, 3, 9), (2026, 7, 23), (2026, 10, 30), (2026, 11, 2), (2026, 12, 23), (2027, 3, 12),
        (2027, 3, 15), (2027, 11, 5), (2027, 11, 8), (2028, 3, 10), (2028, 3, 13))] == [
            22, 21, 21, 21, 22, 22, 22, 21, 21, 22, 22, 21], "17:00 in New York, summer and winter")
    first = day((2026, 12, 7, 0, 0, 0))  # a Monday
    world = World(first, 3)
    t = sorted(world.events[first]["markets"])[9]
    k_ = world.events[first]["markets"][t]["strike"]
    fk = Fake(Clock(first + 40000), b"", "", world)
    f, g = facts(fk.market(t, first + 40000)), facts(fk.market(t, first + 200000))
    ok((f["status"], f["strike"], f["value"], f["open"], f["close_us"]) == ("active", k_, None, first + 4200, (
        first + 104340) * US) and (g["status"], g["value"], g["paid"]) == ("finalized", Fr(int(world.value[first] > k_)),
                                                                          world.events[first]["paid"]), "a market, open and paid")
    doc = fk.market(t, first + 40000)
    ok([facts(dict(doc, **x)) for x in ({"strike_type": "less"}, {"floor_strike": None}, {"floor_strike": 0}, {
        "exchange_index": 2}, {"ticker": "KXTRUEVX-26DEC07-T1"}, {"ticker": "KXTRUEV-26DEZ07-T1"})] + [facts("x")] ==
       [None] * 7, "a market of another kind, or a document that does not read")
    ok(name_of("KXTRUEV-26DEC07-T1028.85") == "07.12, индекс выше 1028,85", "a market as the Boss reads it")
    bk = ({Fr(60, 100): Fr(3, 10), Fr(59, 100): Fr(1, 2), Fr(55, 100): Fr(40)}, {Fr(33, 100): Fr(134), Fr(20, 100): Fr(7)})
    ok(ask_in(bk, "yes") == (Fr(67, 100), 134) and ask_in(bk, "no") == (Fr(45, 100), Fr(408, 10)) and ask_in(({}, {}), "yes")
       == (1, 0) and ask_in(({Fr(1, 2): Fr(9, 10)}, {}), "no") == (1, 0), "the price at which a whole contract stands")
    ok(deep(bk, "yes", 0.79) == 134 and deep(bk, "yes", 0.90) == 141 and deep(bk, "yes", 0.70) == 0,
       "the contracts at every price that keeps the edge")
    ok(order_body(t, "te1-x", "yes", Fr(67, 100), Fr(10)) == {
        "ticker": t, "client_order_id": "te1-x", "side": "bid", "count": "10.00", "price": "0.6700", "time_in_force":
        "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross", "subaccount": 1} and [order_body(
            t, "te1-y", "no", Fr(45, 100), PROVE_SIZE)[x] for x in ("side", "count", "price")] == ["ask", "0.01", "0.5500"],
       "Yes bought at its ask, No by selling Yes at one less, on subaccount 1")
    u0 = first + 3600

    def rows(*r):
        return json.dumps([[1000 * o, "1", "1", "1", str(c), "1", 0, "1", n, "1", "1", "0"] for o, c, n in r]).encode()
    ok(candle_of(rows((u0 - 180, 5.1, 3), (u0 - 120, 5.2, 0), (u0 - 60, 5.3, 0), (u0, 9.9, 4)), u0) == 5.3 and candle_of(
        rows((u0 - 240, 5.1, 3)), u0) == 5.1, "the last minute that ended, the running one left out")
    ok(all(fails(lambda x=x: candle_of(x, u0), Unread) for x in (
        rows((u0 - 300, 5.1, 3)), rows((u0 - 120, 5.2, 0), (u0 - 60, 5.3, 0)), rows((u0 - 60, 0, 3)), rows(
            (u0 - 60, float("nan"), 3)), b"[]", b"{}", b"<html>", b'[["x"]]')), "no price where none may be read")
    # the hook: KM1's policy over this unit's hosts, trees and modes
    modes = ("serve", "host", "ready", "prove", "clear-stop", "status", "unit", "live")
    ok((SIGNING, WRITERS, sorted(NET), EXECS) == (("serve", "ready", "prove"), ("serve", "prove", "clear-stop"), [
        "clear-stop", "prove", "ready", "serve"], {"unit": ("systemctl",), "live": ("systemctl",)}), "what each mode may do")
    tp = Paths("/tmp/te1-selftest-e", "/tmp/te1-selftest-v")
    look, op = "socket.getaddrinfo", "open"
    ok([[m for m in modes if M.policy(m, look, (h, 443, socket.AF_INET), tp) is None] for h in (
        K_HOST, K_READ, F_HOST, TG_HOST, "api.binance.com")] == [["serve", "ready", "prove"]] * 3 + [[
            "serve", "ready", "prove", "clear-stop"], []] and M.policy("serve", look, (K_HOST, 443, socket.AF_INET6), tp),
       "IPv4 alone, and the hosts by mode")
    ok(all(M.policy(m, op, (tp.var + "/state.json", "w", None), tp) is None for m in WRITERS) and all(M.policy(
        m, op, (tp.var + "/state.json", "w", None), tp) for m in modes if m not in WRITERS) and M.policy(
            "serve", op, (tp.token, "w", None), tp) and M.policy("prove", op, ("/etc/passwd", "a", None), tp),
       "its own record written by its writing modes alone, and nothing else")
    ok(all(M.policy(m, op, (tp.key, "r", None), tp) for m in modes if m not in SIGNING) and all(M.policy(m, op, (
        r if r.startswith(GF1_ETC) else r + "/x", "r", None), tp) for m in modes for r in PROTECTED) and all(M.policy(
            m, op, (os.devnull, "w", None), tp) is None for m in modes) and M.policy("serve", op, (
                ETC + "/ed25519.key", "r", None), P) is None, "the key in signing modes, no other unit's file in any")
    ok(all(M.policy(m, op, (x, "r", None), P) for m in modes for x in (
        "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/key-id", "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id",
        "/var/lib/gf1-bot/orders.jsonl", "/root/gf1-bot-svc/gf1-bot.py", "/var/lib/km1-bot/state.json",
        "/root/km1-bot-svc/km1-bot.py", "/var/lib/k2-bot/state.json", "/etc/wx2-bot/telegram-token", "/root/.ssh/id")),
       "GF1's key, its bot and its record, and every other unit's, by their names on the host")
    ok(M.policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) and not M.policy(
        "live", "subprocess.Popen", ("systemctl", ["systemctl"]), tp), "systemctl where a mode reads the unit")

    # the flows, on trees of their own and the stand-in, each under its own mode's policy
    base, trees, wires = "/tmp/te1-selftest-%d" % os.getpid(), [0], []
    kid, kseed = "cad5ba43-0000-4000-8000-000000000089", hashlib.sha256(b"btc-5m-twap TZ-89 selftest").digest()

    class Host:
        """A host of its own: its tree, its clock and its stand-in; `served` its state as a prove leaves it."""

        def __init__(self, world, at, served=True, **kw):
            gc.collect()                 # what the hosts before it held is let go first: the self-test's peak
            trees[0] += 1
            root = "%s/%d" % (base, trees[0])
            os.makedirs(root + "/etc", 0o700)
            os.makedirs(root + "/var", 0o700)
            self.p, self.clk = Paths(root + "/etc", root + "/var"), Clock(at)
            HOOK_PATHS[0] = self.p
            self.fk, self.wires, self.cut = Fake(self.clk, K.ed_public(kseed), kid, world, **kw), collections.Counter(), set()
            self.net = Venues()
            self.net.read.clock = self.net.trade.clock = self.net.metals.clock = self.clk
            Wire.host = self
            wires.append(self.wires)
            for path, data in ((self.p.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed)), (self.p.pub, K.public_pem(
                    K.ed_public(kseed))), (self.p.keyid, kid + "\n"), (self.p.token, "987654321:" + "B" * 35 + "\n"), (
                        self.p.chat, "777003\n")):
                R.write_private(path, data.encode())
            if served:
                self.put({})

        def put(self, st, orders=()):
            R.write_atomic(self.p.state, json.dumps(dict({"v": 1, "start_ts": int(self.clk()), "ceil": "50"}, **st)).encode())
            for o in orders:
                R.append_order(self.p, o)

        def serve(self, until=None, loops=None):
            """The unit served until an instant, or for some turns."""
            HOOK_PATHS[0], unit = self.p, []

            class Kept(Unit):
                def step(u):
                    unit[:] = [u]
                    if until is not None and self.clk() >= until:
                        raise Term()
                    super().step()
            keep, globals()["Unit"] = Unit, Kept
            try:
                with under("serve"):
                    rc = mode_serve(self.p, self.net, self.fk.telegram, self.clk, self.clk.sleep, loops)
            finally:
                globals()["Unit"] = keep
            return (rc, unit[0]) if unit else (rc, None)

        def events(self, *kinds):
            names = sorted(os.listdir(self.p.journal))
            return [e for n in names for e in map(json.loads, R.read_text(self.p.journal + "/" + n).splitlines())
                    if e["k"] in kinds]

        def said(self, text):
            return [x for x in self.fk.sent if text in x[0]]

        def reason(self):
            return (R.stop_record(self.p) or {}).get("reason")

    def bought(u):
        return {(o["ticker"], o["side"]): (o["m"], R.fx(o["price"])) for o in u.bought()}

    def one(yb, ya, strike=None, seed_=11):
        """A world of one market that stands at one quote from its opening on, its chance far over the ask, beside others
        no one quotes."""
        w = World(first, 2, seed_)
        for d, e in w.events.items():
            for t_, x in e["markets"].items():
                x["quotes"] = []
        ts = sorted(w.events[first]["markets"], key=lambda t_: w.events[first]["markets"][t_]["strike"])
        t_ = ts[strike if strike is not None else 5]
        w.events[first]["markets"][t_]["quotes"] = [(first + 4201, Fr(yb, 100), Fr(ya, 100))]
        return w, t_
    link = R.Link.__call__.__globals__["Conn4"]
    R.Link.__call__.__globals__["Conn4"] = R.Conn4 = Wire
    try:
        # the unit's purchases are TE0's census's: three dates, by market, side, minute and ask; a stop and a start in the
        # middle of a day change none but those of the minutes it stood
        opening = first + 4200
        want = replayed(world, opening, first + 3 * 86400)
        h = Host(world, opening - 600, cash=Fr(2000))
        h.put({"ceil": "2000"})
        cut = opening + 7 * 3600 + 1234
        rc, u = h.serve(cut)
        ok(rc == 0 and h.reason() is None and h.said("TE1 выключен на хосте") and h.said(STARTED) and len(want) >= 20,
           "systemd's stop: exit 0; the census's purchases: %d" % len(want))
        K.Kalshi.call.__globals__["ed_sign"], Fake.signed = lambda *a: b"x" * 64, 0     # proved above and by those reads
        rc, u = h.serve(first + 3 * 86400)
        near = {x: v for x, v in want.items() if not cut - 60 <= v[0] <= cut + 240}
        ok({x: v for x, v in bought(u).items() if x in near} == near and set(bought(u)) == set(want) and
           len({x[0] for x in want}) < len(want), "the unit's purchases are the census's, by market, side, minute and ask")
        ok(all(o["count"] == o["fill"] == "10" and o.get("confirmed") and R.fx(o["fee"]) == Fr(math.ceil(
            7000 * R.fx(o["price"]) * (1 - R.fx(o["price"]))), 10000) for o in u.bought()), "ten contracts each, their fees")
        done = [o for o in u.bought() if "value" in o]
        res = sum((B.back_of(o) - u.cost(o) for o in done), Fr(0))
        ok(len(done) >= 15 and h.fk.cash == 2000 - u.money()["risk"] == u.cash and u.money()["lost"] == -res,
           "its money the account's, each pair's dollar among it: %s" % float(res))
        n_ = sum(e["n"] > 0 for e in h.events("minute"))
        ok(n_ < h.fk.reads["binance"] <= 3 * n_ + 30 and h.wires[F_HOST, "cold"] == h.wires[K_HOST, "cold"] == 0,
           "each price asked once, on a connection opened before its minute: %d in %d" % (h.fk.reads["binance"], n_))
        at, top = Fr(0), Fr(0)
        for t_ in sorted({o["settled"] for o in done}):
            at += sum((B.back_of(o) - u.cost(o) for o in done if o["settled"] == t_), Fr(0))
            top = max(top, at)
        ok(R.fx(u.st["high"]) == top > 0, "the highest its settled result has stood: %s" % float(top))
        per = collections.defaultdict(list)
        for o in done:
            per[B.day_of(o["ticker"])].append((B.back_of(o) - u.cost(o)) / 10)
        ok(u.units() == [(d, sum(y, Fr(0)) / len(y)) for d, y in sorted(per.items()) if len(y) >= 3] and len(u.units()) == 2,
           "each date paid a unit, its purchases' mean a contract")
        dg = [s for s, quiet in h.fk.sent if s.startswith("TE1 · сводка на") and quiet]
        ok(len(dg) == 9 and "¢ на контракт" in dg[-1] and "Свободные деньги бота" in dg[-1] and not h.said("GF1"),
           "the digest at 06:00, 12:00 and 18:00 UTC without a sound, in its own name")
        vs = {e["day"]: e["value"] for e in h.events("value")}
        ok(vs == {G.day_tag(d): float(w["value"]) for d, w in world.events.items() if w["paid"] <= first + 3 * 86400 - 60},
           "every value published, once")
        # a third program makes the looks again from the journal alone: every purchase's minute holds the edge, and the
        # minute before it
        shown, held, looks_ = {}, {}, set()
        for e in h.events("start", "minute"):
            if e["k"] == "start" or "missed" in e:
                continue
            shown = dict({} if e["m"] % 3600 == 0 or e["m"] != held.get("m", 0) + 60 else shown, **e["q"])
            held["m"] = e["m"]
            for t_, q in shown.items():
                fc = e["f"].get(t_.split("-")[1])
                if fc is None or t_ not in fk.market_of:
                    continue
                up = T.student5((fc[1] - math.log(float(t_.split("-T")[1]))) / fc[2])
                for side, a, p in (("yes", float(Fr(q[1])), up), ("no", 1 - float(Fr(q[0])), 1 - up)):
                    if 0.05 <= a <= 0.95 and p - a - 0.07 * a * (1 - a) >= 0.08:
                        looks_.add((t_, side, e["m"]))
        ok(looks_ >= {(o["ticker"], o["side"], o["m"] - x) for o in u.bought() for x in (0, 60)},
           "the journal alone makes each purchase again")
        del looks_
        # «Статус», «Сделки», another chat's «Стоп»; the connections
        h.fk.push("Сделки")
        h.fk.push("статус")
        h.fk.push("Стоп", chat=5)
        rc, u = h.serve(first + 3 * 86400 + 300)
        st = h.said("индекс металлов для электромобилей · покупает")
        ok(rc == 0 and h.said("TE1 · сделки") and "», 10 по 0," in h.said("TE1 · сделки")[0][0] and st and
           "Проверка по дням: решения нет; готово дней: 2, следующая — после 10" in st[0][0] and h.reason() is None,
           "«Сделки» and «Статус» answered, another chat's «Стоп» ignored")
        ok("по металлам сейчас около" in st[0][0] or "Индекс" not in st[0][0], "the index by the metals")
        h = u = None
        # the size: what stands at the ask, whole contracts, never more than ten, never past the money
        w1, t = one(60, 67)
        need = first + 4200 + 120
        ok(replayed(w1, opening, opening + 3600) == {(t, "yes"): (need, Fr(67, 100))}, "the one market's purchase, by TE0's "
           "census: at the second whole minute")
        for depth, cash, ceil, count, why in ((Fr(100), 49, "50", 10, None), (Fr(73, 10), 49, "50", 7, None), (
                Fr(1), 49, "50", 1, None), (Fr(100), 3, "50", 4, None), (Fr(100), 49, "2", 2, None), (
                    Fr(9, 10), 49, "50", 0, "look"), (Fr(100), Fr(1, 2), "50", 0, "cash"), (Fr(100), 49, "1/2", 0, "ceiling")):
            h = Host(w1, opening - 60, cash=Fr(cash))
            h.fk.depth = depth
            h.put({"ceil": ceil})
            rc, u = h.serve(opening + 400)
            ok([R.fx(o["fill"]) for o in u.bought()] == [count] * bool(count) and (why in (None, "look") or {
                e["why"] for e in h.events("not")} == {why} and len(h.said("TE1 · ")) == 1) and u.money()["risk"] <= R.fx(
                    ceil) and h.fk.cash >= 0, "depth %s, cash %s, ceiling %s: %d bought" % (depth, cash, ceil, count))
        h = Host(w1, opening - 60)
        h.fk.better[t] = Fr(3, 10)
        rc, u = h.serve(opening + 400)
        o = u.bought()[0]
        ok((o["price"], o["fill"], o["cost"], o["at_ask"]) == ("67/100", "10", str(Fr(66 * 3 + 67 * 97, 1000)), "1003/10"),
           "three tenths of a contract a cent better: the ask is where a whole one stands, and they are bought first")
        # both sides of one market: Kalshi pays the pair's dollar at once, so the second needs no money of its own
        w5, t5 = one(30, 35, 8)
        w5.events[first]["markets"][t5]["quotes"].append((opening + 600, Fr(65, 100), Fr(70, 100)))
        h = Host(w5, opening - 60, cash=Fr(375, 100))
        rc, u = h.serve(opening + 1200)
        spent = sum((u.cost(o) for o in u.bought()), Fr(0))
        x = u.tally()
        ok(replayed(w5, opening, opening + 1200) == bought(u) == {(t5, "yes"): (need, Fr(35, 100)), (t5, "no"): (
            opening + 660, Fr(35, 100))} and [o["fill"] for o in u.bought()] == ["10", "10"] and h.fk.cash == Fr(
                375, 100) - spent + 10 == u.cash and u.money()["risk"] == spent - 10 and (x["shut"], x["known"], x["open_n"],
                                                                                         x["open"], x["last"]) == (
                    1, 10 - spent, 0, 0, 0) and "Закрыты встречной ставкой: 1, их итог +" in u.status_text(),
           "a side bought against the other on the last ten cents, its pair's dollar the account's")
        # an uneven pair: four of one side held, the other at sixty cents - the dollars of four pairs, and no more
        w6, t6 = one(5, 10, 9)
        w6.events[first]["markets"][t6]["quotes"].append((opening + 600, Fr(40, 100), Fr(45, 100)))
        h = Host(w6, opening - 60, cash=Fr(63, 100))
        h.fk.depth = Fr(4)

        def deeper():
            if h.clk() < opening + 500:
                h.fk.on_poll.append(deeper)
            else:
                h.fk.depth = Fr(100)
        h.fk.on_poll.append(deeper)
        rc, u = h.serve(opening + 1200)
        ok([(o["side"], o["fill"], o["status"]) for o in u.orders.values()] == [("yes", "4", "filled"), ("no", "6", "filled")]
           and h.fk.cash >= 0 and u.tally()["open_n"] == 1, "four pairs closed, and the money of two contracts more")
        many = World(first, 2, 11)
        h = Host(many, opening - 60, cash=Fr(10))
        rc, u = h.serve(opening + 1000)
        firsts = [o for o in u.bought() if o["m"] == min(x["m"] for x in u.bought())]
        rank = [(-(o["chance"] - float(R.fx(o["price"])) - 0.07 * float(R.fx(o["price"]) * (1 - R.fx(o["price"])))) / float(
            R.fx(o["price"]))) for o in firsts]
        ok([o["fill"] for o in firsts] == ["10", "10", "8"] and rank == sorted(rank) and h.fk.cash >= 0 and {
            o["status"] for o in u.orders.values()} == {"filled"},
           "short of money, the most a dollar earns first, and no order the cash does not cover")
        # an order that meets nothing, and is tried at the next minute; the listing unread
        h = Host(w1, opening - 60)
        h.fk.gone = 1
        rc, u = h.serve(opening + 400)
        ok([o["status"] for o in u.orders.values()] == ["none", "filled"] and bought(u) == {(t, "yes"): (need + 60, Fr(
            67, 100))} and u.own_resting() == 0, "a quote gone before the order: none, and the next minute buys")
        h = Host(w1, opening - 60)
        h.fk.down["/markets"] = opening + 200
        rc, u = h.serve(opening + 500)
        ok(set(bought(u)) == {(t, "yes")} and need < bought(u)[t, "yes"][0] <= need + 180, "a listing unread is asked again")
        h = Host(w1, opening - 60)
        h.fk.down["/portfolio/subaccounts/balances"] = opening + 200
        rc, u = h.serve(opening + 600)
        ok(set(bought(u)) == {(t, "yes")} and not h.said("не хватает денег") and {e.get("missed") for e in h.events("minute")} ==
           {"loading", None}, "the account unread at a start: no minute decided before its cash is read")
        u.frame = {t: {"status": "active", "strike": 1.0, "open": opening + 35, "close_us": (opening + 9000) * US}}
        ok([u.watched(opening + x) for x in (0, 60, 8940, 9000)] == [[], [t], [t], []], "a market looked at from the first "
           "whole minute after its opening's to the last before its close")
        # the metals: one unread breaks the two minutes running; ten minutes of it are told once; a price gone stale
        h = Host(w1, opening - 60)

        def cut_off():
            if h.clk() < opening + 70:
                h.fk.on_poll.append(cut_off)
            else:
                h.fk.down["XPDUSDT"] = opening + 130
        h.fk.on_poll.append(cut_off)
        rc, u = h.serve(opening + 500)
        ok(bought(u) == {(t, "yes"): (need + 120, Fr(67, 100))} and [e["m"] for e in h.events("minute") if e.get("missed") ==
           "metals"] == [opening + 120], "a minute missed between two looks: the two running begin again")
        h = Host(w1, opening - 60)
        h.fk.down["XPDUSDT"] = need + 30
        rc, u = h.serve(opening + 500)
        ok(bought(u) == {(t, "yes"): (need + 120, Fr(67, 100))} and [e["missed"] for e in h.events("minute") if "missed" in e
           and e["missed"] != "loading"] == ["metals"] * 2, "a metal unread for two minutes: two whole minutes from its return")
        for how, said in (({"binance": first * 2}, "COPPERUSDT: TimeoutError"), ({}, "451 Service unavailable from <address>")):
            h = Host(w1, opening - 60)
            h.fk.down.update(how)
            if not how:
                h.fk.answers["COPPERUSDT"] = (451, {"code": 0, "msg": "Service unavailable from 203.0.113.7"})
            rc, u = h.serve(opening + 1500)
            ok(not h.fk.orders and rc == 0 and not u.st.get("hold") and h.events("metals")[0]["error"].endswith(said) and len(
                h.said("Binance больше десяти минут")) == 1 and h.said("Binance больше десяти минут")[0][1] and
               "Цены металлов не читаются с" in u.status_text(), "Binance silent: nothing bought, told once: %s" % said)
            h.fk.down.clear()
            h.fk.answers.clear()
            rc, u = h.serve(opening + 1900)
            ok(set(bought(u)) == {(t, "yes")} and "не читаются" not in u.status_text(), "and it goes on once it answers")
        w2, t2 = one(60, 67)
        w2.quiet = {("COPPERUSDT", "all")}
        h = Host(w2, opening - 60)
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and "COPPERUSDT: no trade in 15 minutes" in h.events("metals")[0]["error"], "a metal that has "
           "stopped trading is no price")
        # the values: a forecast far from the strikes is not believed; a value moves the base from a minute after it
        w3, t3 = one(60, 67)
        prior = min(w3.events)
        w3.events[prior]["value"] = "102.31"
        h = Host(w3, opening - 60)
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and len(h.said("слишком далеко от ставок Kalshi")) == 1, "a value ten times too small: nothing "
           "bought, told once")
        h = Host(world, first + 86400 + 4200 - 60, cash=Fr(2000))
        h.put({"ceil": "2000"})
        rc, u = h.serve(world.events[first]["paid"] + 400)
        tag = G.day_tag(first + 86400)
        bases = [(e["m"], e["f"][tag][0]) for e in h.events("minute") if tag in e.get("f", {})]
        turn = [m_ for (m_, a_), (_m, b_) in zip(bases[1:], bases) if a_ != b_]
        paid = world.events[first]["paid"]
        ok({x[1] for x in bases} == {G.day_tag(first - 3 * 86400), G.day_tag(first)} and turn == [
            -(-(paid + 60) // 60) * 60], "the last value public a minute before is the base, two trading days back till then")
        # answers: lost and found, lost and unlisted, refused, short of cash
        h = Host(w1, opening - 60)
        h.fk.answers[t] = ("lose",)
        rc, u = h.serve(opening + 500)
        ok([o["status"] for o in u.orders.values()] == ["filled"] and u.bought()[0]["found"] and len(h.fk.orders) == 1 and
           u.bought()[0]["confirmed"], "an answer lost: the order found by its client id, not sent again")
        h = Host(w1, opening - 60)
        h.fk.answers[t], h.fk.olag = ("lose",), 60
        rc, u = h.serve(opening + 900)
        ok([o["status"] for o in u.orders.values()] == ["lost"] and u.taken(t, "yes") and u.money()["risk"] == B.cap_of(Fr(
            67, 100), SIZE) and len(h.fk.orders) == 1, "not listed: its side taken, its money at its most")
        h = Host(w1, opening - 60)
        h.fk.answers[t] = (400, "insufficient_balance")
        rc, u = h.serve(opening + 500)
        ok({o["status"] for o in u.orders.values()} == {"none"} and len(h.said("не хватает денег")) == 1 and not u.st.get(
            "hold"), "short of cash: no hold, told once a day")
        h = Host(w1, opening - 60)
        h.fk.fee = {"fee_type": "quadratic_with_maker_fees"}
        rc, u = h.serve(opening + 500)
        ok(not h.fk.orders and len(h.said("изменила комиссию")) == 1, "nothing on a series of another fee")
        wide, w4 = [], World(first, 2, 11)
        h = Host(w4, opening - 60, cash=Fr(400))
        h.put({"ceil": "400"})
        h.fk.answers["*"] = (403, "region_not_allowed")
        rc, u = h.serve(opening + 7200)
        wide = [o["ticker"] for o in u.orders.values()]
        ok({o["status"] for o in u.orders.values()} == {"refused"} and len(set(wide)) == len(wide) >= 3 and len(h.said(
            "пауза: Kalshi отказывает в заявках")) >= 1, "orders refused in three markets running: a hold; a market that "
           "refused is not asked again")
        # what ends by itself holds and never stops: the key, the clock, the reads, the room
        for reason, on, off in (
                ("AUTH", lambda h_: setattr(h_.fk, "kid", "x"), lambda h_: setattr(h_.fk, "kid", kid)),
                ("CLOCK", lambda h_: setattr(h_.fk, "skew", 60), lambda h_: setattr(h_.fk, "skew", 0)),
                ("READ", lambda h_: h_.fk.down.update({"/markets": first * 2}), lambda h_: h_.fk.down.clear()),
                ("READ", lambda h_: h_.fk.down.update({"/portfolio/positions": first * 2}), lambda h_: h_.fk.down.clear())):
            h = Host(w1, opening - 60)
            h.serve(opening + 30)
            on(h)
            rc, u = h.serve(opening + 1500)
            held = u.st.get("hold")
            off(h)
            rc, u = h.serve(opening + 2400)
            ok(rc == 0 and held and held["reason"] == reason and not u.st.get("hold") and h.reason() is None and len(
                h.said("TE1 · пауза: ")) == 1 and h.said("TE1 · пауза: ")[0][1] and set(bought(u)) <= {(t, "yes")},
               "a hold for %s, ended by itself: %s" % (reason, held))
        h = Host(w1, opening - 60)
        keep, R.disk_available = R.disk_available, lambda *a: DISK_FLOOR - 1
        try:
            rc, u = h.serve(opening + 600)
            held = u.st.get("hold")
            R.disk_available = lambda *a: DISK_FLOOR + ROOM_OVER
            rc, u = h.serve(opening + 1200)
        finally:
            R.disk_available = keep
        ok(held["reason"] == "DISK" and {e.get("missed") for e in h.events("minute")} >= {"hold"} and not u.st.get("hold")
           and bought(u) == {(t, "yes"): (h.events("unhold")[0]["t"] // 60 * 60 + 120, Fr(67, 100))},
           "no order in a hold; the rule goes on two whole minutes after it")
        h = Host(w1, opening - 60)
        h.serve(opening + 30)
        h.fk.lat = 4
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and {e["missed"] for e in h.events("minute") if "missed" in e and e["m"] > opening + 60} <= {
            "late", "passed", "loading"}, "a minute read 11 s after it: passed over")
        # what KM1 left on the subaccount: none counted, none cancelled, none stops it
        h = Host(w1, opening - 60)
        h.fk.left[t] = Fr(-1, 10)
        h.fk.left_orders.append({"order_id": "b0550001-0", "client_order_id": "km1-1", "ticker": t, "status": "resting",
                                 "_seen": 0})
        rc, u = h.serve(opening + 500)
        ok(rc == 0 and [o["fill"] for o in u.bought()] == ["10"] and u.apart == [t] and u.own_resting() == 0 and not [
            x for x in h.fk.log if x[0] == "DELETE"], "KM1's position and order left alone")
        # the stops: «Стоп», the settled loss, NO EARN, a fill not asked for - each its record, exit 3, held after a start
        h.fk.push("Стоп")
        rc, u = h.serve(opening + 900)
        n_log = len(h.fk.log)
        ok(rc == 3 and h.reason() == "Стоп" and h.said("TE1 остановлен: кнопка «Стоп». Новых покупок нет") and
           h.serve(opening + 990) == (3, None) and len(h.fk.log) == n_log, "«Стоп», and no request while its record stands")
        with under("clear-stop"):
            h.fk.tg_down = True
            ok(fails(lambda: B.clear_stop(h.p, h.fk.telegram), R.TgError) and h.reason() == "Стоп",
               "with Telegram silent the stop stands")
            h.fk.tg_down = False
            B.clear_stop(h.p, h.fk.telegram)
        ok(h.reason() is None and os.listdir(h.p.stops) == ["1-stop.json"] and h.serve(opening + 1000)[0] == 0,
           "cleared on the host, it starts again")

        def past(wins, n_=3, price=Fr(3, 4), size=10):
            """Purchases of past dates, `n_` a date at `price`, `wins[i]` of them won, as orders.jsonl holds them."""
            got = []
            for i, w_ in enumerate(wins):
                tag_ = G.day_tag(first - (len(wins) - i + 9) * 86400)
                for j in range(n_):
                    got.append({"coid": "te1-%d-%d" % (i, j), "kind": "rule", "ticker": "KXTRUEV-%s-T%d.00" % (tag_, 900 + j),
                                "side": "yes", "m": first - 9 * 86400, "price": str(price), "count": str(size), "cap": "8", "t":
                                first - 9 * 86400, "status": "filled", "oid": "o", "fill": str(size), "confirmed": True,
                                "cost": str(price * size), "fee": str(Fr(1313 * size, 100000)), "at_ask": "100", "deep":
                                "100", "chance": 0.9, "value": "1" if j < w_ else "0", "settled": first - 86400})
            return got
        h = Host(w1, opening - 60)
        h.put({}, past([2, 0]))
        ok(h.serve(opening + 600)[0] == 3 and h.reason() == "LOSS" and h.said("TE1 остановлен: предел убытка"),
           "a settled loss of 25 USD")
        h = Host(w1, opening - 60)
        h.put({}, past([2, 1]) + past([2], size=5))
        ok(h.serve(opening + 600)[0] == 0 and h.reason() is None, "under it, it goes on")
        for high, code, why in (("47.2", 3, "FALL"), ("47.1", 0, None)):       # what is settled made 7.1061
            h = Host(w1, opening - 60)
            h.put({"high": high}, past([3]))
            ok((h.serve(opening + 600)[0], h.reason()) == (code, why) and len(h.said(
                "TE1 остановлен: итог рассчитанных сделок упал на 40 $")) == (code == 3),
               "a settled result forty dollars under its highest, %s: %s" % (high, why))
        for wins, verdict in (([3, 3, 3, 2, 3, 3, 3, 3, 3, 3], "EARN"), ([3, 2, 3, 2, 3, 2, 3, 2, 2, 3], "UNDECIDABLE"), (
                [1, 1, 2, 1, 1, 1, 1, 1, 1, 1], "NO EARN")):
            h = Host(w1, opening - 60)
            rows_ = past(wins, size=1)
            h.put({}, rows_ + [dict(rows_[0], coid="te1-p", kind="prove", value="0")])
            rc, u = h.serve(opening + 300)
            ys = [Fr(x, 3) - Fr(3, 4) - Fr(1313, 100000) for x in wins]
            ok(u.st["reading"]["verdict"] == verdict == G.look_reading(ys, LOOKS[10])[0] and u.st["reading"]["n"] == 10 and
               Fr(u.st["reading"]["mean"]) == sum(ys) / 10 and rc == (3 if verdict == "NO EARN" else 0) and (
                   verdict == "NO EARN" and h.reason() == "NO EARN" or len(h.said("проверка после 10 дней")) == 1),
               "ten dates: %s, by TZ-78's look_reading" % verdict)
        h = Host(w1, opening - 60)
        rows_ = past([3] * 6)
        for r in rows_[9:12]:
            r.pop("value")
        h.put({}, rows_)
        ok(len(Unit(h.p, h.fk and types.SimpleNamespace(transport=h.net), None, clock=h.clk).units()) == 3,
           "the units are the first dates: none past a date not settled")
        h = Host(w1, opening - 60)
        real = h.fk.order
        h.fk.order = lambda b: (real(b), h.fk.fills[-1].update(yes_price_dollars="0.8000"))[0]
        ok(h.serve(opening + 600)[0] == 3 and h.reason() == "FAULT", "a fill above the price its order asked")
        # an unexpected error is raised for systemd; Telegram's silence and the Boss's night
        h = Host(w1, opening - 60)
        h.fk.boom = True
        ok(fails(lambda: h.serve(opening + 600), IndexError) and h.events("error") and h.said("ошибка в работе"),
           "an unexpected error told and raised")
        h.fk.boom = False
        rc, u = h.serve(opening + 900)
        ok([o["status"] for o in u.orders.values()] == ["sent"] and u.taken(t, "yes") and u.money()["risk"] > 0,
           "its order's line stands: its side taken, looked up after the restart, not sent again")
        h = Host(w1, opening - 60)
        h.fk.tg_down = True
        ok(h.serve(opening + 600)[0] == 0 and len(h.events("tg")) > 5, "Telegram down: it goes on")
        ok(h.said("TE1") == [] and M.asleep(first + 20 * 3600) and not M.asleep(first + 8 * 3600), "no sound in his night")
        # ready and prove: the whole request path, a purchase, two minutes looked at; then its state served
        mid = opening + 2 * 3600
        h = Host(world, mid, served=False)
        with under("ready"):
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and not os.listdir(h.p.var) and not h.fk.sent
               and {x[0] for x in h.fk.log} == {"GET"}, "G-READY, 9 of 9, writing and saying nothing")
            keep, read = R.print_checks, []
            R.print_checks = lambda name, checks: (read.append([c[:2] for c, v in checks.items() if not v]), keep(
                name, checks))[1]
            for spoil, back, what in ((lambda: setattr(h.fk, "cash", Fr(19)), lambda: setattr(h.fk, "cash", Fr(49)), ["R3"]), (
                    lambda: h.fk.down.update(binance=first * 2), h.fk.down.clear, ["R7", "R8"]), (
                        lambda: h.fk.fee.update(fee_multiplier=2), h.fk.fee.clear, ["R5"])):
                spoil()
                ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4 and read[-1] == what,
                   "short of cash, of the metals, or on another fee: FAIL, and by its name")
                back()
        shut = Host(world, world.events[max(world.events)]["close"] + 60, served=False)
        with under("ready"):
            ok(mode_ready(shut.p, shut.net, shut.fk.telegram, shut.clk, shut.clk.sleep) == 4 and read[-1] == ["R6", "R8"],
               "no event open: FAIL")
        R.print_checks = keep
        HOOK_PATHS[0], Wire.host = h.p, h
        h.fk.push("Стоп")
        h.fk.busy = 3
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0, "G-PROVE")
        rec = R.load_json(h.p.var + "/prove-1.json")
        o, none = ([x for x in B.replay(R.read_text(h.p.orders).split("\n")).values() if x["kind"] == k__][0] for k__ in (
            "prove", "none"))
        ok((none["count"], none["price"], none["fill"]) == ("10", "1/100", "0"), "the unit's own size, met by nothing")
        ok(all(rec[g_] for g_ in GATES) and h.reason() is None and o["fill"] == "1/100" and o["confirmed"] and len(
            rec["look"]["minutes"]) == 2 and rec["look"]["sides"] == 30 and rec["warm"] and len(h.fk.orders) == 2 and
           h.fk.kid not in json.dumps(rec) and h.said("KM1 завершён"),
           "its record: a hundredth of a contract bought, two minutes looked at, nothing bought by the rule")
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and len(R.prove_paths(h.p)) == 1,
               "proved once for its code")
        t0 = h.clk()
        rc, u = h.serve(t0 + 1300)
        ok(rc == 0 and [x["kind"] for x in u.orders.values()][:2] == ["prove", "none"] and u.st["served"] and u.st["ceil"] ==
           "50" and h.reason() is None, "served from the state its prove began, the «Стоп» of before it not read")
        bindir = base + "/bin"
        os.makedirs(bindir, 0o700)
        R.write_private(bindir + "/systemctl", b"#!/bin/sh\nprintf 'ActiveState=active\\nSubState=running\\n'\necho x >&2\n")
        os.chmod(bindir + "/systemctl", 0o700)
        saved, os.environ["PATH"] = os.environ.get("PATH", ""), bindir + ":" + os.environ.get("PATH", "/usr/bin:/bin")
        try:
            with under("live"):
                ok(B.mode_live(int(t0), h.p, h.clk) == 0, "G-LIVE, 6 of 6, over the unit's own journal")
                ok(B.mode_live(int(t0) - 4000, h.p, h.clk) == 4, "and FAIL over a span with too few minutes")
            with under("unit"):
                ok(B.mode_unit("selftest") == 0, "systemd's read of the unit")
        finally:
            os.environ["PATH"] = saved
        with under("status"):
            ok(B.mode_status(h.p) == 0, "its status")
        h = Host(w1, opening + 600, served=False)
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and len(h.fk.orders) == 2 and R.load_json(
                h.p.var + "/prove-1.json")["look"]["not"] == 1, "a purchase of the rule's met while it proves is not made")
        h = Host(world, mid, served=False)
        h.fk.left_orders.append({"order_id": "b0550001-0", "client_order_id": "km1-1", "ticker": t, "status": "resting",
                                 "_seen": 0})
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4 and not h.fk.orders and not R.load_json(
                h.p.var + "/prove-1.json").get("G-ALONE"), "another's order resting there: FAIL, nothing bought")
        ok(max(e["s"] for e in h.events("minute") if "missed" not in e) < 2 if h.events("minute") else True, "in time")
        ok(len(wires) > 40 and not [x for w_ in wires for x in w_ if x[1] in ("refused", "dropped") or x == (
            K_HOST, "cold")], "every flow: no read asked of the trading host, no order of the read host, none on a "
           "connection its host had closed, each order on one opened before it")
        with under("host"):
            ok(len(assert_kalshi_host()[1]) == 5, "KH read under its own policy")
    finally:
        HOOK_PATHS[0] = P
        R.Link.__call__.__globals__["Conn4"] = link
        for d, _sub, files in os.walk(base, topdown=False):
            for x in files:
                os.remove(os.path.join(d, x))
            os.rmdir(d)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], R.peak_line()))
    return 0

# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("TE1 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    run = {"serve": mode_serve, "host": mode_host, "ready": mode_ready, "prove": mode_prove, "clear-stop": B.clear_stop,
           "status": B.mode_status, "selftest": mode_selftest, "unit": B.mode_unit, "live": B.mode_live}.get(mode)
    try:
        if run is None or len(argv) != (3 if mode in ("unit", "live") else 2):
            out("usage: te1-bot.py serve|host|ready|prove|clear-stop|status|unit LABEL|live SINCE|selftest")
            return 2
        return run(*argv[2:])
    finally:
        out("END %s; %s" % (mode, R.peak_line()))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
