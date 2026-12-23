#!/usr/bin/env python3
"""WX2's unit - Polymarket's lowest-temperature markets bought live, ten shares a purchase, by the odds the stations'
own reports give, and held to settlement, from the bot's Deposit Wallet, on the Kalshi host in Stockholm (CANON PART II,
the WX track; TZ-82).

The rule is WX0's and WX1's, and WX1's own code decides every purchase: from 16:00 to 24:00 of a station's local day a
side whose best ask is five cents or more, and of which five shares or more stand ten cents or more under the odds of
the last report read, is bought once - ten shares, best asks first - at the read that shows it. This file reads the
books once a second, sends what the rule answers as one fill-and-kill order in dollars, and keeps the money.

    serve          the unit, as systemd runs it: the reports, the odds and the listing by WX1's unit; the books of the
                   events in their window; an order where the rule buys; every LEDGER_S its positions on chain, its
                   markets' answers, the wallet's cash, its loss limit and its reading by days; its reports and the one
                   command that acts, «Стоп», in the Boss's pinned chat. A state that ends by itself holds it: no
                   order until it ends. It stops - a stop record that holds across restarts and boots, exit 3 - on
                   «Стоп», on its settled loss at LOSS_LIMIT, on its reading NO EARN, on a geoblock read of blocked
                   and on a fill that is not what its order asked. What it bought is held to settlement.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    env            G-ENV: the venue's client installed at its pins, every file at its RECORD's hash; exit 4 on FAIL
    key            G-KEY: the session key made once on this host, never printed
    owner          the Boss, at his terminal: the bot's token, the owner's Relayer API key and address, his chat
                   pinned, and his one signature in MetaMask that authorizes the key; exit 4 on FAIL. The relayer key
                   is removed once that signature is confirmed
    revoke         the Boss, at his terminal: his Relayer API key and its address, and the same signature, revoking
                   the key - the last stop of every order path
    ready          G-READY: the host's address, the account, the markets and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts: a post-only order's round trip on a
                   negative-risk market of Protocol V2; an order that meets nothing left nowhere; one real purchase of
                   about a dollar, its shares and its fee read on chain; the Boss's «Стоп». Its record is
                   prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way the
                   unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it
    live SINCE     G-LIVE: the unit since that epoch second, from its own records; exit 4 on FAIL
    selftest       this file's checks: literals, temporary trees, WX1's own world of London and New York and a
                   loopback stand-in of the venue behind the venue's own client, each flow under its mode's policy

The session key signs the CLOB's orders for the wallet and cannot withdraw; the owner's key is in the Boss's MetaMask
and never on this host. A purchase is known by the shares on chain, never by the answer alone. Nothing of the model,
the rule, the venue's client, its order path, Telegram or the owner's signature is written again: each is taken by name
from its frozen file beside this one, by its SHA-256, and nothing else of any of them runs (load_frozen). IPv4 alone.
No mode prints a key, a token, an address, a transaction's hash or the chat's id, or more of an order's id than its
first eight characters; what the Boss checks before he signs goes to his terminal alone.

Written for CryptoTZ/TZ-82-wx2-unit.md. The TZ is the specification.
"""

import ast
import asyncio
import base64
import bisect
import builtins
import calendar
import collections
import datetime
import decimal
import getpass
import gzip
import hashlib
import http.client
import json
import lzma
import math
import os
import re
import signal
import socket
import ssl
import struct
import subprocess
import sys
import time
import traceback
import types
from decimal import Decimal as D
from fractions import Fraction as Fr
from zoneinfo import ZoneInfo

if not __debug__:
    sys.stderr.write("wx2-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- where it lives --------------------------------------------------------------------------------------------------

ETC = "/etc/wx2-bot"                     # the session key, the bot's token, its pinned chat; a relayer key while it signs
VAR = "/var/lib/wx2-bot"                 # the account, the unit's state, orders, journal, reports, prove records, stop
ENV = "/root/wx2-env"                    # the venue's client at its pins
KALSHI_ETC = "/etc/kalshi-bot"           # present on the Kalshi host alone: its identity, never opened
UNIT = "wx2-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/adv3-bot", "/etc/adv3-bot", "/var/lib/liq-guard", "/etc/liq-guard",
             "/var/lib/wx1-paper", KALSHI_ETC, "/var/lib/k2-bot", "/root/k2-bot-svc", "/var/lib/km1-bot",
             "/root/km1-bot-svc", "/var/lib/gf1-bot", "/root/gf1-bot-svc", "/var/lib/kalshi-attest",
             "/root/kalshi-attest-svc", "/root/.ssh")
FROZEN = {"wx1": ("wx1-paper.py", "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578"),
          "l1": ("l1-bot.py", "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214"),
          "acc": ("tz53-l1-account.py", "e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
          "km1": ("km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
          "tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07")}
WX1_NAMES = ["ALTIMETER", "CAP", "CLOUD", "DELTA", "EDGE", "FORECAST_S", "H0", "HISTORY_H", "HOSTS", "KEEP_P",
             "LEAST", "LEVELS", "LIST_S", "LOOKS", "MODEL", "MONTHS", "Model", "NAN", "NEXT_S", "OKTAS", "ONE", "P_MIN",
             "QNH", "RANGE", "Refused", "Rule", "SETTLE_S", "SLUG", "SOURCE", "STALE_S", "STATIONS", "Station", "Store",
             "TAF_S", "TICK_S", "T_BODY", "T_GROUP", "Unit", "WIND", "Web", "World", "at_most", "bounds", "degree",
             "event_of", "file_sha", "ladder", "micro", "odds_of", "parse", "range_of", "read_record", "reading_of",
             "settled", "sun", "t_of", "undercut", "utc", "whole"]
L1_NAMES = ["CHAIN_ID", "CLOB_HOST", "CTF", "Chain", "D", "EXCHANGES", "GAMMA_HOST", "GEO_HOST", "GEO_PATH", "MAX_READ",
            "Net", "ORIGINS", "POSITIONS", "PUSD", "RELAYER_HOST", "RPC_HOST", "SDK_DIST", "SEL", "TG_HOST", "TIMEOUT_S",
            "UNITS", "V2_RESERVED", "Venue", "WS_HOST", "_GAI", "_word", "client", "file_state", "gai4", "geo_read",
            "geo_reading", "json_of", "load_session_key", "price_text", "private_file_ok", "prove_order", "read_text",
            "round_trip", "said", "scrub", "seen_reading", "size_text", "wait_seen"]
ACC_NAMES = ["ADDRESS", "ALLOWANCE_OF", "APPROVE_SEL", "CHAIN_ID", "CLOB_HOST", "DEADLINE_S", "EXCHANGES", "GAMMA_HOST",
             "LIFETIME_S", "LINKS", "PAGES_HOST", "PAGE_PATH", "PAGE_URL", "PIP_WHEEL", "PUSD", "READY_GAP_S",
             "READY_TRIES", "RELAYER_HOST", "RELAYER_KEY_RE", "RPC_HOST", "SCOPES", "SDK_DIST", "SELECTORS",
             "SIGNATURE_TRIES", "TOKEN_RE", "Tty", "V2_RESERVED", "WHEEL_SET", "ZERO_ADDRESS", "ask_signature", "ask_until",
             "authorize_kept", "client", "first_items", "installed_reading", "owner_flow", "private_starts",
             "record_claims", "record_reading", "registered", "relayer_key_ok", "resolve_wallet", "said", "sign_link",
             "token_ok", "utc", "valid_address", "wheel_name"]
KM1_NAMES = ["IPV4", "WRITE_FLAGS", "CHANGE_EVENTS", "HOOKED", "_under", "_path", "_writing", "policy", "tg_command",
             "KEYBOARD", "DIGEST_HOURS", "BATUMI_S", "NIGHT_H", "EVENING_H", "slot_of", "asleep", "clock_text", "Stop",
             "Wait", "Term"]
K2_NAMES = ["CAPTURE_MARK", "Conn4", "HOST_KEY_DIR", "Journal", "KALSHI_HOST_KEY", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "Link",
            "PRIMARY", "Tg", "TgError", "append_order", "chat_commands", "day_text", "disk_available", "ensure_dir",
            "file_state", "first_label", "floors", "fx", "host_keys", "kh_checks", "load_json", "mem_available", "meminfo",
            "peak_line", "print_checks", "private_file_ok", "prove_paths", "proved", "read_chat", "read_text", "read_token",
            "resolve4", "stop_record", "usd", "usd_signed", "utc", "write_atomic", "write_private", "write_stop"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR):
        self.etc, self.var = etc, var
        self.key, self.relayer = etc + "/session-key", etc + "/relayer-key"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.account, self.state, self.orders = var + "/account.json", var + "/state.json", var + "/orders.jsonl"
        self.stop, self.stops, self.journal = var + "/stop.json", var + "/stops", var + "/journal"
        self.eyes = var + "/eyes"        # WX1's own record: the reports, the odds, the books of the window


P = Paths()

# ---- the terms: TZ-82 section 1; the rule's own are WX1's file's -----------------------------------------------------

UA = "btc-5m-twap-wx2 (github.com/seahomebatumi-ai/btc-5m-twap)"
SDK_VERSION = "0.24.0"
SDK_WHEEL = ("polymarket_client-0.24.0-py3-none-any.whl", 433554,
             "b0cccf68c91b278f14c1b915e478a8691af8883bd094c3fbef918bcacd64df0d",
             "/packages/7f/9a/f672e72a302be618f705732d91c3ffdc28236ea61c6a4c91e7cce1fcac64/polymarket_client-0.24.0-py3-none-"
             "any.whl")
AUTO_REDEEMER = "0xa1200000d0002264C9a1698e001292D00E1b00af"      # the venue's own, which pays a won position by itself
BALANCE_OF = "00fdd58e"                  # balanceOf(address,uint256) of the V2 positions' contract
DOLLAR = 1000000                         # a marketable buy of less is refused by the venue
CENT = 10000                             # an order's dollars are whole cents
RATE_MAX = Fr(1, 100)                    # the taker's fee the rule was measured under: a market above it is not traded
LOSS_LIMIT = Fr(20)                      # pUSD: the settled loss that stops it
READY_CASH = Fr(20)                      # pUSD on the wallet at a first start, at least
KEY_DAYS_MIN = 30                        # the key's authorization at a start; under KEY_WARN days the Boss is reminded
KEY_WARN = 14
EVENTS_MIN = 10                          # events it can trade in the listing at a first start, at least
UNIT_BUYS = 5                            # purchases a unit of its reading holds at least

BOOK_S = 1.0                             # the books of the events in their window, one read a second
NEAR = 50000                             # its record keeps a side's asks while the best stands this far under its odds
EYES_S = 5.0                             # the reports and the listing, WX1's own pace; of the reports a read of the
CENTRE_S, GATEWAY_S = 10, 15             # weather centre each 10 s, and of a station's own file, where one is due, 15
LEDGER_S, TG_POLL_S, SLOW_S = 60, 5, 1800
BLIND_S = 300                            # no reading of the weather centre this long: nothing is bought
MISS_WAIT_S = (0, 2, 5, 15, 60)          # a side whose order met nothing, before the next one
MARKET_REFUSED_S = 900                   # a market that refused an order, before the next one there
REFUSED_N, REFUSED_S = 3, 900            # orders refused in this many markets running hold it this long
READ_MAX_S = 600                         # the books in a window, or the account, unread this long: a hold
LOST_S = 600                             # an order whose answer was lost and whose shares are not on chain by then met nothing
LAG_MAX_S = 3600                         # a purchase whose shares are not on chain this long holds it
CLOCK_SKEW_S = 5
DUST = 1000                              # millionths of a share the chain may differ by
UNPAID_S = 86400                         # a won position not paid this long: the Boss is reminded, with a sound
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
READS, READ_GAP_S = 60, 2.0              # the prove's reads of a purchase's shares and money on chain
ROOM_OVER = 500000000                    # bytes over DISK_FLOOR that end a hold for the room
DISK_FLOOR = 2147483648 + 100000000      # KM1's and GF1's: journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 150000000                   # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = math.ceil(PEAK_BOUND * 1.199)     # 179,850,000: the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60
TRADES_DONE, TRADES_OPEN = 12, 12        # «Сделки»: the last settled and the last bought it names
DONE = ("sent", "lost")                  # an order of no known end: its side is taken, its money counted at its most

CITY = {"CYYZ": "Торонто", "EDDM": "Мюнхен", "EFHK": "Хельсинки", "EGLC": "Лондон", "EHAM": "Амстердам", "EPWA": "Варшава",
        "FACT": "Кейптаун", "KATL": "Атланта", "KAUS": "Остин", "KBKF": "Денвер", "KDAL": "Даллас", "KDEN": "Денвер",
        "KHOU": "Хьюстон", "KLAX": "Лос-Анджелес", "KLGA": "Нью-Йорк", "KMIA": "Майами", "KORD": "Чикаго",
        "KSEA": "Сиэтл", "KSFO": "Сан-Франциско", "LEMD": "Мадрид", "LFPB": "Париж", "LIMC": "Милан", "LLBG": "Тель-Авив",
        "LTAC": "Анкара", "LTFM": "Стамбул", "MMMX": "Мехико", "MPMG": "Панама", "NZWN": "Веллингтон", "OEJN": "Джидда",
        "OPKC": "Карачи", "RCSS": "Тайбэй", "RJTT": "Токио", "RKPK": "Пусан", "RKSI": "Сеул", "RPLL": "Манила",
        "SAEZ": "Буэнос-Айрес", "SBGR": "Сан-Паулу", "UUWW": "Москва", "VILK": "Лакхнау", "WMKK": "Куала-Лумпур",
        "WSSS": "Сингапур", "ZBAA": "Пекин", "ZGGG": "Гуанчжоу", "ZGSZ": "Шэньчжэнь", "ZHHH": "Ухань", "ZSPD": "Шанхай",
        "ZSQD": "Циндао", "ZUCK": "Чунцин", "ZUUU": "Чэнду"}
HELD = {"AUTH": "Polymarket не принимает ключ бота", "VENUE": "Polymarket на обслуживании и не принимает заявки",
        "REFUSED": "Polymarket отказывает в заявках", "READ": "Polymarket или сеть Polygon не отвечает",
        "CLOCK": "часы сервера расходятся с часами Polymarket", "DISK": "на диске сервера бота мало места",
        "CLOSED": "Polymarket разрешает счёту только закрывать позиции",
        "UNCONFIRMED": "купленные акции час не видны в сети Polygon"}
ENDS = {"Стоп": "кнопка «Стоп»", "LOSS": "предел убытка — рассчитанные сделки потеряли 20 $",
        "NO EARN": "проверка по дням — правило не зарабатывает",
        "GEO": "Polymarket считает адрес сервера запрещённым",
        "FAULT": "Polymarket исполнил заявку не так, как просил бот — Архитектор разберёт",
        "drill": "проверка кнопки «Стоп» пройдена, бота запустят снова на хосте",
        "prove": "проверка на хосте не пройдена — Архитектор разберёт"}

# ---- the audit hook: TZ-82 section 2, by KM1's own pure policy over this unit's hosts, paths and modes ---------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
VENUE_HOSTS = ("polymarket.com", "clob.polymarket.com", "gamma-api.polymarket.com", "relayer-v2.polymarket.com",
               "polygon.drpc.org", "aviationweather.gov", "tgftp.nws.noaa.gov", "api.telegram.org")
NET = {"serve": VENUE_HOSTS, "ready": VENUE_HOSTS, "prove": VENUE_HOSTS, "clear-stop": ("api.telegram.org",),
       "owner": ("relayer-v2.polymarket.com", "clob.polymarket.com", "api.telegram.org"),
       "revoke": ("relayer-v2.polymarket.com", "clob.polymarket.com"), "selftest": ("127.0.0.1",)}
EXECS = {m: ("file",) for m in ("serve", "ready", "prove", "owner", "revoke", "env", "key", "selftest")}
#                                          pycryptodome's import runs platform.architecture(), which runs `file`
EXECS.update({"unit": ("systemctl",), "live": ("systemctl",)})
SIGNING = ("serve", "ready", "prove", "owner", "revoke", "key")
WRITERS = ("serve", "ready", "prove", "clear-stop", "owner", "revoke")


class GuardError(RuntimeError):
    pass


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def others(p):
    """Whether a path is another unit's - its record, its code or its credentials. Pure."""
    return any(p == r or p.startswith(r + "/") for r in PROTECTED)


def write_ok(mode, p, paths):
    """Whether a mode may write a path: the unit's own record in its writing modes; its credentials where they are
    made or typed; in the self-test its own trees. Pure."""
    if mode == "selftest":
        return "/wx2-selftest-" in p
    return mode in WRITERS and (p == paths.var or p.startswith(paths.var + "/")) or \
        mode in ("key", "owner", "revoke") and (p == paths.etc or p.startswith(paths.etc + "/")) or \
        mode in ("owner", "revoke") and p == "/dev/tty"


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()

# ---- the frozen files, each by its SHA-256, nothing of any of them run but the names taken ---------------------------


def _bound(tree):
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            names.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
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
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        return [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
    return []


def load_frozen(key, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at its SHA-256; every name they read is one of them, a builtin or `env`'s, and a name of `env`
    stands in place of the file's own in a statement that gives several. Nothing else of the file runs."""
    path, sha = os.path.join(HERE, FROZEN[key][0]), FROZEN[key][1]
    with open(path, "rb") as fh:
        data = fh.read()
    assert hashlib.sha256(data).hexdigest() == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    keep = [n for n in ast.parse(data, filename=path).body if set(_targets(n)) & set(names)]
    found = {t for n in keep for t in _targets(n)} - set(env)
    assert found == set(names), "BLOCKED: %s gives %s" % (path, sorted(set(names) ^ found))
    mod = ast.Module(body=keep, type_ignores=[])
    used = {n.id for n in ast.walk(mod) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    free = used - _bound(mod) - set(dir(builtins)) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    for n in keep:
        exec(compile(ast.Module(body=[n], type_ignores=[]), path, "exec"), ns)
        ns.update({t: env[t] for t in _targets(n) if t in env})
    return types.SimpleNamespace(**{n: ns[n] for n in names}, _ns=ns)


def load_rules():
    """WX1's model, rule and unit; L1's order path and client; TZ-53's flow of the owner's signature; KM1's and K2's
    control: each run with this unit's own agent, floors, counters, paths and pinned client."""
    std = {"asyncio": asyncio, "base64": base64, "bisect": bisect, "calendar": calendar, "collections": collections,
           "datetime": datetime, "decimal": decimal, "getpass": getpass, "gzip": gzip, "hashlib": hashlib, "http": http,
           "json": json, "lzma": lzma, "math": math, "os": os, "re": re, "socket": socket, "ssl": ssl, "struct": struct,
           "sys": sys, "time": time, "types": types, "D": D, "Fr": Fr, "UA": UA, "out": out, "RESOLVED": RESOLVED,
           "COUNTS": COUNTS, "GuardError": GuardError}
    w = load_frozen("wx1", WX1_NAMES, dict(
        std, datetime=datetime.datetime, date=datetime.date, timedelta=datetime.timedelta, Fraction=Fr, ZoneInfo=ZoneInfo,
        __file__=os.path.join(HERE, FROZEN["wx1"][0]), DISK_FLOOR=0, BOOK_H0=16, AWC_S=CENTRE_S, TG_S=GATEWAY_S,
        WAIT_S={"clob": 3, "tg": 2, "awc": 4, "gamma": 5}))
    lx = load_frozen("l1", L1_NAMES, dict({k: v for k, v in std.items() if k != "D"}, SDK_VERSION=SDK_VERSION, P=P))
    a = load_frozen("acc", ACC_NAMES, dict(
        std, SDK_VERSION=SDK_VERSION, gai4=lx.gai4, SESSION_KEY_FILE=P.key, RELAYER_FILE=P.relayer, ACCOUNT_FILE=P.account,
        json_of=lx.json_of))
    k = load_frozen("tz58", ["os_release", "key_fingerprints", "mask"], std)
    m = load_frozen("km1", KM1_NAMES, dict(std, P=P, EXECS=EXECS, NET=NET, SIGNING=SIGNING, _k2s=others, _write_ok=write_ok))
    r = load_frozen("k2", K2_NAMES, dict(
        std, P=P, TG_HOST=lx.TG_HOST, TIMEOUT_S=15, ETC=KALSHI_ETC, MEM_FLOOR=MEM_FLOOR, DISK_FLOOR=DISK_FLOOR,
        MEM_READS=MEM_READS, MEM_WAIT_S=MEM_WAIT_S, REFUSED=REFUSED, frozen=lambda: (k, None), KEYBOARD=m.KEYBOARD,
        tg_command=m.tg_command))
    return w, lx, a, k, m, r


W, L, A, K, M, R = load_rules()
socket.getaddrinfo = L.gai4              # every lookup of this process in AF_INET, by L1's own
Stop, Wait, Term = M.Stop, M.Wait, M.Term
ONE = W.ONE                              # odds, prices, shares and dollars are integers, in millionths
HOOK_PATHS = [P]


def _audit(event, args):
    if event not in M.HOOKED or MODE[0] is None:
        return
    if event == "open" and args and args[0] == "/dev/tty" and MODE[0] in ("owner", "revoke", "selftest"):
        return
    why = M.policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)


def code_sha():
    return W.file_sha(os.path.abspath(__file__))

# ---- the markets, the order's dollars and the purchase - pure --------------------------------------------------------


def is_v2(tok):
    """Whether a token is a Protocol V2 position's id: its reserved bits all zero (L1's V2_RESERVED). Pure."""
    return tok.isdigit() and int(tok) & L.V2_RESERVED == 0


def tradable(e):
    """Whether an event is of the kind the prove proves - Protocol V2's - at the taker's fee the rule was measured
    under, or a lower one. Pure."""
    return Fr(e["rate"]) <= RATE_MAX and all(is_v2(t) for m in e["m"] for t in m[2:4])


def dec(v):
    """Millionths as the client's decimal text. Pure."""
    return format(D(v) / ONE, "f")


def decide(e, key, t, ob, odds, asks, left):
    """What WX1's own rule buys of one side at one read, at once: its purchase - the limit, the asks taken, their cost
    and what stood - or None. `left` is what the side may still take, in millionths of a share. Pure."""
    rule = W.Rule("live", size=Fr(left, ONE), wait=0)
    rule.side(e, key, t, ob, odds, [(W.micro(p), W.micro(z)) for p, z in asks])
    return rule.bought.get(key)


def order_of(cost, limit, best, cash, rate, tick):
    """An order's dollars, whole cents, and its price, both in millionths: the shares' cost at the asks read, a dollar
    at least, the venue's least, and no more than the wallet holds with the fee on top; the rule's limit, or, where
    five shares at it - the venue's other least - would cost more than those dollars, the highest price at which they
    do not. None where the wallet does not hold that much. Pure."""
    most = int(Fr(cash) / (1 + rate)) // CENT * CENT
    usd = min(max(-int(-cost * ONE // CENT) * CENT, DOLLAR), most)
    step = W.micro(tick)
    px = min(limit, usd // W.LEAST // step * step)
    return (usd, px) if usd >= DOLLAR and px >= best else None


def fee_of(o):
    """The taker's fee of a purchase, on its mean price: the most its fills can be charged. Pure."""
    m = Fr(o["cost"], o["fill"])
    return Fr(o["rate"]) * o["fill"] * m * (1 - m)


def paid_for(o):
    """What an order took from the wallet: its cost and fee, or, where its end is not known, its dollars and the most
    their fee can be. Pure."""
    return o["cost"] + fee_of(o) if o.get("fill") else o["usd"] * (1 + Fr(o["rate"]))


def back_of(o):
    """What a settled purchase pays back. Pure."""
    return o["fill"] * Fr(o["value"])


def replay(lines):
    """The unit's orders from its order lines, an order's later line replacing its fields. Pure."""
    orders = {}
    for ln in lines:
        if ln.strip():
            r = json.loads(ln)
            orders.setdefault(r["coid"], {}).update(r)
    return orders


ZONES = sorted({z[0] for z in W.STATIONS.values()})


def day_over(day, known={}):
    """The second a date is over at every station of the table. Pure."""
    if day not in known:
        known[day] = max(W.bounds(z, datetime.date.fromisoformat(day))[1] for z in ZONES)
    return known[day]


def name_of(o):
    """A purchase as the Boss reads it: the city, the day, the range it is about and the side bought. Pure."""
    unit = "°F" if o["f"] else "°C"
    lo, hi = (None if x is None else str(x).replace("-", "−") for x in (o["lo"], o["hi"]))
    what = "%s%s или ниже" % (hi, unit) if lo is None else "%s%s или выше" % (lo, unit) if hi is None else \
        "%s%s" % (lo, unit) if lo == hi else "%s…%s%s" % (lo, hi, unit)
    return "%s %s.%s, минимум %s — «%s»" % (CITY[o["s"]], o["day"][8:], o["day"][5:7], what, ("да", "нет")[o["o"]])


def usd(v, places=2):
    return R.usd(Fr(v) / ONE, places)


def signed(v):
    return R.usd_signed(Fr(v) / ONE)

# ---- the eyes: WX1's unit, its reports, its odds, its listing and its answers ----------------------------------------


class Eyes(W.Unit):
    """WX1's unit as this one's eyes, its record kept in its own form under the unit's: the reports, the odds, the listing
    and the markets' answers by its own code; the books of the events in their window alone and, of those, of the sides
    whose odds let the rule buy at its least price; a side's asks written down where they change while the best stands
    NEAR or more under its odds, and once as it no longer does."""

    def __init__(self, root, web, clock=time.time, sleep=time.sleep, model=None):
        super().__init__(root, web, clock, sleep, model)
        self.answers, self.read_t = {}, clock()

    def note(self, **doc):
        if "st" in doc:
            self.answers[doc["e"]] = doc["y"]
        super().note(**doc)

    def metars(self, names, hours):
        super().metars(names, hours)
        if not self.stations:
            self.odds.clear()             # more was missed than the reply holds: no odds until the histories are read

    def window(self, t):
        return [e for e in self.events.values() if e["a"] + W.H0 * 3600 <= t < e["b"]]

    def blind(self, t):
        """Whether the weather centre has not been read for BLIND_S: the market may know a report this unit does not."""
        return self.fresh is None or t - self.fresh > BLIND_S

    def books(self):
        """One read of the books: [(event, range, side, its odds, the report's second, its asks, tick, condition)]."""
        t, ask = self.clock(), {}
        for e in self.window(t):
            if e["id"] not in self.odds:
                self.price(e)
            q = self.odds.get(e["id"])
            if q is None or t - q[0] > W.STALE_S or not tradable(e):
                continue
            for i, m in enumerate(e["m"]):
                yes = W.odds_of(q[1], q[2], m[0], m[1])
                ask.update({m[2 + o]: (e, i, o, p, q[0]) for o, p in ((0, yes), (1, ONE - yes)) if p >= W.P_MIN + W.EDGE})
        ids, got, rows = list(ask), {}, []
        for k in range(0, len(ids), 400):
            for b in json.loads(self.web.ask("clob", "/books", json.dumps([{"token_id": x} for x in ids[k:k + 400]]))):
                if b.get("asset_id") in ask:
                    got[b["asset_id"]] = b
        now = round(self.clock(), 1)
        for x in ids:
            if x in got:
                e, i, o, p, ob = ask[x]
                asks = W.ladder(got[x])
                was, near = self.last.get((e["id"], i, o)), bool(asks) and p - W.micro(asks[0][0]) >= NEAR
                if (near or was and was[0]) and was != (near, asks):
                    self.note(b=now, e=e["id"], i=i, o=o, a=asks)
                    self.last[e["id"], i, o] = (near, asks)
                rows.append((e, i, o, p, ob, asks, str(got[x].get("tick_size")), str(got[x].get("market"))))
        self.read_t = now
        if ids:
            lost = {ask[x][0]["id"] for x in ids if x not in got}
            self.note(r=now, d=round(now - t, 1), n=len(got), k=sorted({ask[x][0]["id"] for x in ids} - lost))
        return rows

    def slow(self):
        """One answer of an event that is over, or one page of the listing, where either is due."""
        t = self.clock()
        for e in sorted(self.events.values(), key=lambda e: self.due.get("settle %d" % e["id"], 0)):
            if t > e["b"] + 600 and t >= self.due.get("settle %d" % e["id"], 0):
                self.attempt("settle %d" % e["id"], W.SETTLE_S, self.settle, e)
                return
        if t >= self.due.get("listing", 0) and self.attempt("listing", W.LIST_S, self.listing) is False:
            self.due["listing"] = t

    def turn(self):
        self.readings()
        self.slow()
        if self.attempt("prune", 3600, lambda: True):
            self.prune()

# ---- the wallet on chain and the venue's client ----------------------------------------------------------------------


class Chain(L.Chain):
    """L1's reads of the wallet on chain, and a position's shares and the redeemer's approval beside them."""

    async def position(self, tok):
        """The shares of a Protocol V2 position the wallet holds, in millionths; None where not read."""
        return await self.call(L.POSITIONS, "0x" + BALANCE_OF + L._word(self.wallet) + "%064x" % int(tok))


NOTHING = ("fak_not_filled", "unmatched", "canceled")


class Venue(L.Venue):
    """L1's session client, and one order more: the fill-and-kill buy."""

    async def buy(self, tok, cid, toks, tick, usd_, limit, perf=time.perf_counter_ns):
        """`usd_` dollars at most at `limit` or better, both in millionths, filled at once or not at all and never left
        resting. The market's tick is the one the book just read names, put where the client looks for it, so that
        nothing is asked between the read and the order. What came of it: filled, none, cash, venue, auth, refused, or
        unknown where the order may have been taken and no answer says so."""
        meta = self.c._ctx.order_metadata
        meta._conditions.set(tok, cid)
        meta._markets.set(cid, self.k.MarketInfo(fee_info=self.k.PlatformFeeInfo(rate=D(0), exponent=D(1)), neg_risk=True,
                                                 tick_size=D(tick).normalize(), token_ids=frozenset(toks)))
        t0 = perf()

        def what(kind, why=None, **more):
            return dict(more, kind=kind, why=why, ms=int((perf() - t0) // 1000000))
        try:
            signed_ = await self.c.create_market_order(asset_id=tok, side="BUY", amount=dec(usd_), max_price=dec(limit),
                                                       order_type="FAK")
        except (self.k.E.PolymarketError, ValueError, ArithmeticError) as exc:
            return what("refused", "not sent: %s: %s" % (type(exc).__name__, L.said(exc)))
        try:
            r = await self.c.post_order(signed_)
        except self.k.E.RateLimitError as exc:
            return what("venue", "429 %s" % L.said(exc))
        except self.k.E.RequestRejectedError as exc:
            words = "%d %s" % (exc.status, L.said(exc))
            if exc.restriction:
                return what("venue", words)
            if "no orders found to match" in str(exc):
                return what("none", words)
            if "not enough balance" in str(exc):
                return what("cash", words)
            return what("auth" if exc.status in (401, 403) else "refused" if exc.status < 500 else "unknown", words)
        except (self.k.E.PolymarketError, ValueError) as exc:
            return what("unknown", "%s: %s" % (type(exc).__name__, L.said(exc)))
        if r.ok:
            if r.status == "matched" and r.taking_amount > 0:
                return what("filled", oid=r.order_id, fill=int(r.taking_amount * ONE), cost=int(r.making_amount * ONE))
            return what("unknown", "accepted %s" % r.status, oid=r.order_id)
        kind = "none" if r.code in NOTHING else "cash" if r.code == "not_enough_balance" else \
            "venue" if r.code in ("post_only_mode", "market_not_ready") else "refused"
        return what(kind, "%s: %s" % (r.code, L.said(r.message)))

    async def refresh(self):
        """The venue's own view of the wallet's cash read again from chain, as its client asks for it; a venue without
        that path answers 404."""
        path, params = self.k.build_update_balance_allowance_request(
            asset_type="COLLATERAL", signature_type=self.k.signature_type_for(self.c._ctx.wallet_type))
        try:
            await self.c._ctx.secure_clob.get_bytes(path, params=params)
        except self.k.E.RequestRejectedError as exc:
            if exc.status != 404:
                raise
        return True

    async def bought_of(self, cid, after_s, oid):
        """What the wallet's own trades of a market since `after_s` say an order took, by its id: (shares that stand,
        shares whose trade failed), in millionths."""
        good = bad = 0
        async for t in self.c.list_account_trades(market=cid, after=str(int(after_s))).iter_items():
            if t.taker_order_id == oid:
                if t.status == "FAILED":
                    bad += int(t.size * ONE)
                else:
                    good += int(t.size * ONE)
        return good, bad


def client():
    """The venue's client by L1's own function at this file's pin, the terms of a market it caches and its read of the
    wallet's cash."""
    k = L.client()
    from polymarket._internal.actions.account import build_update_balance_allowance_request
    from polymarket._internal.actions.orders.market_data import MarketInfo, PlatformFeeInfo
    from polymarket._internal.wallet import signature_type_for
    k.MarketInfo, k.PlatformFeeInfo, k.signature_type_for = MarketInfo, PlatformFeeInfo, signature_type_for
    k.build_update_balance_allowance_request = build_update_balance_allowance_request
    return k

# ---- the unit --------------------------------------------------------------------------------------------------------


class Unit:
    """WX2 live: its orders in orders.jsonl, each carried to its end - sent, filled, its shares seen on chain, its market
    answered, its winnings paid - and nothing read again for one that ended."""

    def __init__(self, paths, eyes, venue, chain, net, tg, do, clock=time.time, sleep=time.sleep, dry=False):
        self.paths, self.eyes, self.v, self.chain, self.net, self.tg, self.do = paths, eyes, venue, chain, net, tg, do
        self.clock, self.sleep, self.dry = clock, sleep, dry
        self.j = R.Journal(paths, clock)
        self.st = R.load_json(paths.state) or {}
        self.orders = replay((R.read_text(paths.orders, "") or "").split("\n"))
        self.wait, self.miss, self.due = {}, collections.Counter(), collections.defaultdict(float)
        self.hour, self.strikes, self.refused = collections.Counter(), collections.Counter(), []
        self.cash, self.read_t, self.stop_reason, self.skew, self.closed = None, clock(), None, 0, False
        for o in self.orders.values():       # an event answered before its purchase was closed is asked again
            if o.get("fill") and "value" not in o and str(o["e"]) in self.st.get("held", {}):
                eyes.events.setdefault(o["e"], self.st["held"][str(o["e"])])

    # -- its records ---------------------------------------------------------------------------------------------------

    def save(self):
        R.write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def note(self, coid, **fields):
        rec = dict(fields, coid=coid)
        R.append_order(self.paths, rec)
        self.orders.setdefault(coid, {}).update(rec)

    def ask(self, what, coro):
        """A read of the venue or the chain: its answer, or None with the failure counted and journalled."""
        try:
            return self.do(coro)
        except (self.v.k.E.PolymarketError, ValueError, OSError) as exc:
            self.hour["unread:" + what] += 1
            self.j.write("unread", what=what, why="%s: %s" % (type(exc).__name__, L.said(exc)))
            if getattr(exc, "status", None) in (401, 403):
                self.strikes["auth"] += 1
            return None

    def bought(self, kind="rule"):
        """Its purchases, the rule's or the prove's, in the order they were made."""
        return [o for o in self.orders.values() if o.get("fill") and o.get("kind") == kind]

    def left_of(self, key):
        """What a side may still take: ten shares less what the rule bought of it while under five, else nothing."""
        mine = [o for o in self.orders.values() if (o["e"], o["i"], o["o"]) == key and o.get("kind") == "rule"]
        have = sum(o.get("fill", 0) for o in mine)
        return 0 if have >= W.LEAST * ONE or any(o["status"] in DONE for o in mine) else W.CAP * ONE - have

    def money(self):
        """Its money from its own orders alone, in millionths: `lost`, the settled purchases' cost less what they pay;
        `open`, the cost of those not settled with every order of no known end at its most; `unpaid`, winnings settled
        and not seen paid."""
        lost = open_ = unpaid = Fr(0)
        for o in self.orders.values():
            if o.get("fill") and "value" in o:
                lost += paid_for(o) - back_of(o)
                unpaid += 0 if o.get("paid") else back_of(o)
            elif o.get("fill") or o["status"] in DONE:
                open_ += paid_for(o)
        return {"lost": lost, "open": open_, "unpaid": unpaid}

    def units(self):
        """The units of its reading: dates taken in order until they hold UNIT_BUYS purchases by the rule - (the last
        date, the purchases' money a share) - up to the first date not over everywhere or with a purchase not settled,
        so that a look's first units are the first dates. A market answered half to each side counts nowhere."""
        days, found, cur = collections.defaultdict(list), [], []
        for o in self.orders.values():
            if o.get("kind") == "rule" and (o.get("fill") or o["status"] in DONE):
                days[o["day"]].append(o)
        for d in sorted(days):
            if self.clock() < day_over(d) or any("value" not in o for o in days[d]):
                break
            cur += [o for o in days[d] if o["value"] != "1/2"]
            if len({(o["e"], o["i"], o["o"]) for o in cur}) >= UNIT_BUYS:
                found.append((d, sum((back_of(o) - paid_for(o) for o in cur), Fr(0)) / sum(o["fill"] for o in cur)))
                cur = []
        return found

    # -- the rule at one read of the books -----------------------------------------------------------------------------

    def look(self):
        """One read of the books of the events in their window; where WX1's rule buys, an order at once."""
        t = self.clock()
        if not self.eyes.window(t):
            self.eyes.read_t = t
            return
        rows = self.eyes.attempt("books", 0, self.eyes.books)
        if rows is None:
            if t - self.eyes.read_t > READ_MAX_S and not self.st.get("hold"):
                raise Wait("READ", "the books unread for %d s" % (t - self.eyes.read_t))
            return
        self.hour["reads"] += 1
        why = "hold" if self.st.get("hold") else "blind" if self.eyes.blind(t) else "wallet" if self.cash is None else None
        if why:
            self.hour[why] += 1
            return
        for e, i, o, odds, ob, asks, tick, cid in rows:
            key = (e["id"], i, o)
            if self.wait.get(key, 0) > t or self.wait.get(cid, 0) > t:
                continue
            left = self.left_of(key) if asks else 0
            b = decide(e, key, t, ob, odds, asks, left) if left else None
            if b is not None:
                self.term_check()
                self.buy(e, i, o, b, asks, tick, cid)

    def buy(self, e, i, o, b, asks, tick, cid, kind="rule"):
        """One order, under the wallet's cash; its line written before it is sent and its answer before anything else.
        Returns what became of it."""
        key, m, now = (e["id"], i, o), e["m"][i], self.clock()
        got = order_of(b["cost"], b["limit"], W.micro(asks[0][0]), self.cash or 0, Fr(e["rate"]), tick)
        why = "dry" if self.dry and kind == "rule" else "cash" if got is None else None
        if why:
            self.wait[key] = now + 60
            self.hour["not:" + why] += 1
            self.j.write("not", e=e["slug"], i=i, o=o, limit=b["limit"], why=why)
            if why == "cash":
                self.daily("cash")
            return why
        coid = "wx2-" + os.urandom(6).hex()
        self.st.setdefault("held", {})[str(e["id"])] = e
        self.save()
        self.note(coid, kind=kind, e=e["id"], slug=e["slug"], day=e["day"], s=e["s"], f=e["f"], lo=m[0], hi=m[1], i=i, o=o,
                  tok=m[2 + o], cid=cid, rate=e["rate"], limit=b["limit"], usd=got[0], px=got[1], there=int(b["there"] * ONE),
                  want=int(b["shares"] * ONE), offer=asks, odds=b["odds"], ob=b["ob"], t=now, status="sent")
        return self.answer(coid, self.do(self.v.buy(m[2 + o], cid, m[2:4], tick, *got)))

    def answer(self, coid, r):
        """An order's answer, written down; what it leaves of its side, its market or the unit."""
        o, now, kind = self.orders[coid], self.clock(), r["kind"]
        key = (o["e"], o["i"], o["o"])
        got = {k: r[k] for k in ("oid", "fill", "cost", "why", "ms") if r.get(k) is not None}
        self.note(coid, status={"filled": "filled", "unknown": "lost"}.get(kind, "none"), what=kind, **got)
        self.hour[kind] += 1
        self.j.write("result", coid=coid, e=o["slug"], i=o["i"], o=o["o"], px=o["px"], usd=o["usd"], what=kind,
                     s=round(now - o["t"], 2), oid=K.mask(o.get("oid")), **{k: v for k, v in got.items() if k != "oid"})
        if kind != "venue" and kind != "auth":
            self.strikes["auth"] = 0
        if kind != "refused":
            self.refused = []
        if kind == "filled":
            if o["cost"] > o["usd"] + CENT or o["cost"] * ONE > o["fill"] * (o["px"] + 100):
                raise Stop("FAULT", "%s: %s shares for %s where %s at %s was asked" % (
                    K.mask(o.get("oid")), dec(o["fill"]), dec(o["cost"]), dec(o["usd"]), dec(o["px"])))
            self.cash -= int(paid_for(o))
        elif kind == "none":
            self.miss[key] += 1
            self.wait[key] = now + MISS_WAIT_S[min(self.miss[key], len(MISS_WAIT_S)) - 1]
        elif kind == "cash":              # short, or the venue's own view of the wallet behind the chain
            self.wait[key], self.due["ledger"] = now + 60, 0
            self.ask("refresh", self.v.refresh())
            self.daily("cash")
        elif kind == "refused":
            self.wait[o["cid"]] = now + MARKET_REFUSED_S
            self.refused = [c for c in self.refused if c != o["cid"]] + [o["cid"]]
            if len(self.refused) >= REFUSED_N:
                raise Wait("REFUSED", r.get("why") or "")
        elif kind == "venue":
            raise Wait("VENUE", r.get("why") or "")
        elif kind == "auth":
            self.strikes["auth"] += 1
            if self.strikes["auth"] >= REFUSED_N:
                raise Wait("AUTH", r.get("why") or "")
        return kind

    # -- the ledger: its orders carried to their ends ------------------------------------------------------------------

    def confirm(self, now):
        """Its purchases read on chain, by the shares of their token: seen whole, confirmed; an order whose answer was
        lost given the shares over the known ones, or, LOST_S on with none, nothing; a purchase short of its shares
        asked of the wallet's trades, a failed trade's taken off it."""
        by = collections.defaultdict(list)
        for c, o in self.orders.items():
            if o["status"] in DONE or o.get("fill"):
                by[o["tok"]].append(c)
        for tok, cs in by.items():
            open_ = [c for c in cs if not self.orders[c].get("confirmed")]
            if not open_:
                continue
            pos = self.ask("position", self.chain.position(tok))
            if pos is None:
                continue
            known = sum(self.orders[c].get("fill", 0) for c in cs)
            lost = [c for c in open_ if self.orders[c]["status"] in DONE]
            if lost and pos > known + DUST:
                o = self.orders[lost[0]]
                n = min(pos - known, o["usd"] * ONE // W.P_MIN)
                self.note(lost[0], status="filled", fill=n, cost=min(o["usd"], n * o["px"] // ONE), found=True)
                self.j.write("found", coid=lost[0], fill=n)
                known += n
                lost = lost[1:]
            for c in lost:
                if now - self.orders[c]["t"] > LOST_S:
                    self.note(c, status="none", why="no shares on chain")
            for c in open_:
                o = self.orders[c]
                if not o.get("fill"):
                    continue
                if pos >= known - DUST or "value" in o:
                    self.note(c, confirmed=True)
                    self.j.write("fill", coid=c, fill=o["fill"], cost=o["cost"], pos=pos)
                elif o.get("oid") and now - o["t"] > LOST_S:
                    got = self.ask("trades", self.v.bought_of(o["cid"], o["t"] - 60, o["oid"]))
                    if got and got[1] and got[0] + got[1] >= o["fill"] - DUST:
                        self.j.write("failed", coid=c, fill=o["fill"], good=got[0], bad=got[1])
                        self.note(c, fill=got[0], cost=o["cost"] * got[0] // o["fill"], **(
                            {} if got[0] else {"status": "none", "why": "its trade failed"}))

    def late(self, now):
        """The purchases whose shares are not on chain LAG_MAX_S after their order."""
        return [o for o in self.orders.values() if o.get("fill") and not o.get("confirmed") and now - o["t"] > LAG_MAX_S]

    def ledger_cycle(self):
        """Purchases confirmed on chain, markets answered, winnings seen paid, the cash read; then the loss limit, the
        reading, and a hold begun or ended."""
        now = self.clock()
        self.due["ledger"] = now + LEDGER_S
        self.confirm(now)
        for c, o in list(self.orders.items()):
            if o.get("fill") and "value" not in o and o["e"] in self.eyes.answers:
                y = self.eyes.answers[o["e"]]
                value = "1/2" if y is None else "1" if (y == o["i"]) == (o["o"] == 0) else "0"
                self.note(c, value=value, settled=now, **({} if value != "0" else {"paid": True}))
                self.hour["settled"] += 1
                self.j.write("settle", coid=c, value=value, money=str(back_of(o) - paid_for(o)))
                self.st.get("held", {}).pop(str(o["e"]), None)
        for c, o in list(self.orders.items()):
            if "value" in o and not o.get("paid") and o.get("fill") and now >= self.due["paid " + c]:
                self.due["paid " + c] = now + min(1800, 60 + (now - o["settled"]) / 10)
                if self.ask("position", self.chain.position(o["tok"])) == 0:
                    self.note(c, paid=True, paid_t=now)
        cash = self.ask("cash", self.chain.cash())
        if cash is not None:
            self.read_t, self.cash = now, cash
        elif now - self.read_t > READ_MAX_S and not self.st.get("hold"):
            raise Wait("READ", "the wallet unread for %d s" % (now - self.read_t))
        lost = self.money()["lost"]
        if lost >= LOSS_LIMIT * ONE:
            raise Stop("LOSS", "the settled loss %s pUSD at its limit %s" % (usd(lost), R.usd(LOSS_LIMIT)))
        self.check()
        old = self.late(now)
        if old and not self.st.get("hold"):
            raise Wait("UNCONFIRMED", K.mask(old[0].get("oid")) or "")
        if self.st.get("hold") and not self.holds(self.st["hold"], now):
            self.unhold()
        self.save()

    def slow(self):
        """Every SLOW_S: the host's address as the venue sees it, the account's closed-only mode, the host's clock
        against the venue's, the key's days and the room."""
        now = self.clock()
        self.due["slow"] = now + SLOW_S
        geo, country, _s = self.do(L.geo_read(self.net))
        if geo == "BLOCKED":
            raise Stop("GEO", "the venue reads this host's address blocked, %s" % country)
        self.closed = self.ask("closed", self.v.closed_only())
        t0 = self.clock()
        status, body, _r = self.do(self.net.call("GET", "clob", "/time"))
        t1 = self.clock()
        if status == 200 and body.strip().isdigit():
            self.skew = (t0 + t1) / 2 - int(body) - 0.5
        self.j.write("slow", geo=geo, closed=self.closed, skew=round(self.skew, 1))
        if self.key_days(now) < KEY_WARN:
            self.daily("key")
        if self.st.get("hold"):
            return
        if self.strikes["auth"] >= REFUSED_N:
            raise Wait("AUTH", "the key refused %d times running" % self.strikes["auth"])
        if abs(self.skew) > CLOCK_SKEW_S:
            raise Wait("CLOCK", "%d s" % round(self.skew))
        if self.closed:
            raise Wait("CLOSED")
        if not self.room():
            raise Wait("DISK", "%d bytes available on /" % R.disk_available())

    def key_days(self, now):
        until = (R.load_json(self.paths.account) or {}).get("valid_until")
        return (until - now) / 86400 if until else 999

    def check(self):
        """The reading at each of WX1's LOOKS, once, over its first units, by WX1's own reading_of: EARN is told and ends
        the reading; NO EARN stops the unit."""
        us, rd = self.units(), self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        means, looks = W.reading_of([{"money": y, "shares": 1, "unit": True} for _d, y in us])
        for n, up, down, verdict in looks:
            if n <= rd["n"]:
                continue
            rd.update({"n": n, "verdict": verdict, "mean": float(sum(means[:n]) / n), "t": up, "t_cent": down,
                       "days": [d for d, _y in us[:n]], "at": self.clock()})
            self.j.write("reading", **rd)
            self.save()
            if verdict == "NO EARN":
                raise Stop("NO EARN", "WX2 read NO EARN at %d units" % n)
            self.report("WX2 · проверка после %d дней: %s. В среднем %s ¢ на акцию, t %s при пороге %s. %s" % (
                n, "EARN — бот зарабатывает на своих сделках (ошибка не больше 1 из 400)" if verdict == "EARN" else
                "решения пока нет", R.usd_signed(sum(means[:n], Fr(0)) / n * 100), ("%.2f" % up).replace(".", ","),
                ("%.2f" % W.LOOKS[n]).replace(".", ","), "Следующий шаг — увеличение размера, за Архитектором."
                if verdict == "EARN" else "Бот продолжает." if n < max(W.LOOKS) else
                "Проверок больше нет; бот продолжает, решение за Архитектором."))

    # -- the holds, the room and the reports ---------------------------------------------------------------------------

    def room(self):
        over = ROOM_OVER if (self.st.get("hold") or {}).get("reason") == "DISK" else 0
        return R.disk_available() >= DISK_FLOOR + over

    def holds(self, h, now):
        """Whether a hold's ground still stands."""
        r = h["reason"]
        if r in ("VENUE", "REFUSED"):
            return now - h["t"] < REFUSED_S
        if r in ("AUTH", "CLOSED", "CLOCK") and now >= self.due["again"]:
            self.due["again"], self.due["slow"] = now + REFUSED_S, 0
            self.strikes["auth"] = 0
            self.slow()
            return self.closed is not False or abs(self.skew) > CLOCK_SKEW_S
        return {"READ": now - self.read_t > READ_MAX_S or now - self.eyes.read_t > READ_MAX_S, "DISK": not self.room(),
                "UNCONFIRMED": bool(self.late(now))}.get(r, True)

    def hold(self, reason, detail=""):
        """No order from now until its ground is gone: recorded, the Boss told once, without a sound."""
        if self.st.get("hold"):
            return
        now = self.clock()
        self.st["hold"], self.due["again"] = {"t": now, "reason": reason, "detail": detail}, now + REFUSED_S
        self.j.write("hold", reason=reason, detail=detail)
        self.save()
        self.report("WX2 · пауза: %s. Новых покупок нет, купленное держится до расчёта. Бот продолжит сам — от вас ничего "
                    "не нужно.%s" % (HELD[reason], " Ответ Polymarket: %s" % detail if reason in ("REFUSED", "VENUE", "AUTH")
                                     else ""), silent=True)

    def unhold(self):
        h = self.st.pop("hold")
        self.refused, self.strikes["auth"] = [], 0
        self.j.write("unhold", reason=h["reason"], s=round(self.clock() - h["t"], 1))
        self.save()
        self.report("WX2 · пауза снята через %d мин. Бот снова покупает по правилу." % math.ceil(
            (self.clock() - h["t"]) / 60), silent=True)

    def daily(self, why):
        """What the Boss should know once a UTC day; where only he can end it, with a sound and never in his night."""
        day, told = int(self.clock() // 86400), self.st.setdefault("told", {})
        if told.get(why) != day and (why == "cash" or not M.asleep(self.clock())):
            told[why] = day
            self.report("WX2 · " + {
                "cash": "на кошельке бота не хватает денег на следующую покупку — бот её пропустил; деньги вернутся с "
                        "расчётом купленного.",
                "key": "разрешение ключа бота кончается через %d дн. Скажите Архитектору — нужна новая подпись." % max(
                    0, int(self.key_days(self.clock()))),
                "unpaid": "выигрыш %s $ больше суток не зачислен. Откройте polymarket.com аккаунтом бота: Settings → Trading "
                          "→ «Auto redeem», а сейчас — Portfolio → Claim." % usd(self.money()["unpaid"])}[why],
                silent=why == "cash")

    def report(self, text, silent=False):
        """One message to the pinned chat, no sound where `silent` or in the Boss's night; a refusal journalled."""
        try:
            self.tg.send(text, silent=silent or M.asleep(self.clock()))
            return True
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            return False

    def tally(self):
        """The rule's purchases: settled - their count, won, shares and result - and open - their count and cost."""
        done, wait = [o for o in self.bought() if "value" in o], [o for o in self.bought() if "value" not in o]
        return {"n": len(done), "won": sum(1 for o in done if back_of(o) > paid_for(o)),
                "shares": sum(o["fill"] for o in done), "result": sum((back_of(o) - paid_for(o) for o in done), Fr(0)),
                "open_n": len(wait), "open": sum((paid_for(o) for o in wait), Fr(0)),
                "back": sum(o["fill"] for o in wait)}

    def lines(self, x):
        """What every report says: the cash, the open purchases, the loss against its limit, the reading."""
        rd, n, m = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"}), len(self.units()), self.money()
        nxt = [k for k in W.LOOKS if k > rd["n"]]
        read = "EARN после %d — заработок доказан" % rd["n"] if rd["verdict"] == "EARN" else \
            "NO EARN после %d" % rd["n"] if rd["verdict"] == "NO EARN" else \
            "решения нет; готово дней: %d, %s" % (n, "следующая — после %d" % nxt[0] if nxt else "проверок больше нет")
        got = ["Деньги на кошельке бота: %s" % ("%s $" % usd(self.cash) if self.cash is not None else "ещё не прочитаны")]
        got.append("Ждут расчёта: %d, куплены за %s $; если выиграют все, вернётся %s $" % (
            x["open_n"], usd(x["open"]), usd(x["back"])) if x["open_n"] else "Ждут расчёта: 0")
        if m["unpaid"]:
            got.append("Выиграно и ещё не зачислено: %s $" % usd(m["unpaid"]))
        got += ["Бот остановится сам, когда рассчитанные сделки потеряют %s $; сейчас их итог %s $" % (
            R.usd(LOSS_LIMIT, 0), signed(-m["lost"])), "Проверка по дням: " + read]
        h = self.st.get("hold")
        if h:
            got.append("Пауза с %s: %s" % (M.clock_text(h["t"], self.clock()), HELD[h["reason"]]))
        return got

    def digest_text(self, slot):
        """The results digest: the settled since the last one and since the start, then what every report says."""
        x, m, now = self.tally(), self.st.get("digest_mark") or {}, self.clock()
        dn, dw, dr = x["n"] - m.get("n", 0), x["won"] - m.get("won", 0), x["result"] - Fr(m.get("result", 0))
        return "\n".join([
            "WX2 · сводка на %s" % M.clock_text(slot, now),
            "С прошлой сводки рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (dn, dw, dn - dw, signed(dr))
            if dn else "С прошлой сводки расчётов не было",
            "С запуска рассчитано %d: выиграли %d, проиграли %d, итог %s $%s" % (
                x["n"], x["won"], x["n"] - x["won"], signed(x["result"]),
                " · %s ¢ на акцию" % R.usd_signed(x["result"] / x["shares"] * 100) if x["shares"] else "")] + self.lines(x))

    def status_text(self):
        """«Статус»: the rule in one line, the results and what every report says. No request."""
        x, start, now = self.tally(), self.st.get("start_ts", 0), self.clock()
        act = self.eyes.window(now)
        got = ["WX2 · Polymarket, самая низкая температура дня · покупает то, что на 10 ¢ и больше дешевле, чем говорят "
               "сводки метеостанций, — до 10 акций",
               "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
               R.utc(start)[:16].replace("T", " "),
               "Рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (x["n"], x["won"], x["n"] - x["won"],
                                                                        signed(x["result"]))] + self.lines(x)
        got.append("Сейчас следит за городами: %s" % (", ".join(sorted(CITY[e["s"]] for e in act)) if act else
                                                       "ни одного — рынки открываются для бота в 16:00 местного времени"))
        if act and self.eyes.blind(now):
            got.append("Сводки метеостанций сейчас не читаются: покупок нет, пока они не вернутся")
        return "\n".join(got)

    def trades_text(self):
        """«Сделки»: the last settled and the last bought, newest first. No request."""
        now, mine = self.clock(), sorted(self.bought(), key=lambda o: -o["t"])
        done = sorted((o for o in mine if "value" in o), key=lambda o: (-o["settled"], -o["t"]))
        wait = [o for o in mine if "value" not in o]
        day = [back_of(o) - paid_for(o) for o in done if o["settled"] > now - 86400]

        def line(o, tail=""):
            return "%s: %s шт. по %s $%s" % (name_of(o), usd(o["fill"], 1).replace(",0", ""), R.usd(
                Fr(o["cost"], o["fill"])), tail)
        won = sum(1 for y in day if y > 0)
        return "\n".join(
            ["WX2 · сделки", "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                len(day), won, len(day) - won, signed(sum(day, Fr(0)))), "",
             "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))] +
            [line(o, " → %s $" % signed(back_of(o) - paid_for(o))) for o in done[:TRADES_DONE]] +
            ["", "Ждут расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))] +
            [line(o) for o in wait[:TRADES_OPEN]])

    def mark(self, t):
        x = self.tally()
        return {"t": t, "n": x["n"], "won": x["won"], "result": str(x["result"])}

    def digests(self):
        """The hour's counts into the journal; the results digest at KM1's hours, without a sound, the next counting
        from the last Telegram took; winnings a day unpaid."""
        now = self.clock()
        h, slot = int(now // 3600), M.slot_of(now)
        if h > self.st.setdefault("hour", h):
            self.j.write("hour", t0=self.st["hour"] * 3600, **dict(self.hour))
            self.hour, self.st["hour"] = collections.Counter(), h
            if any(o.get("fill") and "value" in o and not o.get("paid") and now - o["settled"] > UNPAID_S
                   for o in self.orders.values()):
                self.daily("unpaid")
        if slot > self.st.setdefault("digest_slot", slot):
            if self.report(self.digest_text(slot), silent=True):
                self.st["digest_mark"] = self.mark(slot)
            self.st["digest_slot"] = slot

    def poll(self, wait=0):
        """The pinned chat's commands: «Стоп» sets the stop; «Статус», /start and «Сделки» answer."""
        self.due["tg"] = self.clock() + TG_POLL_S
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            self.due["tg"] = self.clock() + 6 * TG_POLL_S
            return
        if not ups:
            return
        self.st["tg_offset"] = max(u.get("update_id", 0) for u in ups if isinstance(u, dict)) + 1
        for _uid, cmd in R.chat_commands(ups, self.tg.chat):
            self.j.write("command", cmd=cmd)
            if cmd == "stop":
                self.stop_reason = "Стоп"
            elif cmd in ("status", "start"):
                self.report(self.status_text())
            elif cmd == "trades":
                self.report(self.trades_text())
        self.save()

    # -- the run -------------------------------------------------------------------------------------------------------

    def term_check(self):
        if TERM[0]:
            raise Term()

    def turn(self):
        """One turn: the books first; then whichever is due of the reports, the ledger, the half-hour's reads and the
        chat; then what is left of the second."""
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        t0 = self.clock()
        if not self.st.get("hold") or self.st["hold"]["reason"] != "DISK":
            self.look()
            if t0 >= self.due["eyes"]:
                self.due["eyes"] = t0 + EYES_S
                self.eyes.turn()
        if t0 >= self.due["ledger"]:
            self.ledger_cycle()
        elif t0 >= self.due["slow"]:
            self.slow()
        elif t0 >= self.due["tg"]:
            self.poll()
        self.digests()
        self.sleep(max(t0 + BOOK_S - self.clock(), 0.01))

    def step(self):
        """One turn; a state met in it that ends by itself holds the unit, its reads and the Boss's commands going on."""
        try:
            self.turn()
        except Wait as w:
            self.hold(w.reason, w.detail)
            self.sleep(BOOK_S)

    def run(self, until=None):
        """The loop until a stop. Returns 3 after a stop, 0 on systemd's."""
        try:
            self.st["digest_slot"], self.st["served"] = M.slot_of(self.clock()), True
            self.st.setdefault("digest_mark", self.mark(self.clock()))
            self.eyes.note(start=round(self.clock(), 1), code=code_sha(), model=W.MODEL[1], open=len(self.eyes.events))
            self.j.write("start", orders=len(self.orders), bought=len(self.bought()), code_sha256=code_sha())
            out("SERVE start: %d orders, %d bought" % (len(self.orders), len(self.bought())))
            self.report("WX2 запущен: покупает на Polymarket исходы рынков «самая низкая температура дня», когда они на "
                        "10 ¢ и больше дешевле, чем говорят сводки метеостанций, — до 10 акций — и держит до расчёта на "
                        "следующий день. Кнопки: «Стоп», «Статус», «Сделки».")
            while until is None or self.clock() < until:
                self.step()
            return 0
        except Term:
            self.j.write("term")
            self.save()
            self.report("WX2 выключен на хосте: новых покупок нет, купленное держится до расчёта.")
            return 0
        except Stop as s:
            return self.stop(s.reason, s.detail)

    def none_resting(self):
        """The key's open orders - none, its orders being fill-and-kill - every one found cancelled: how many were
        left, or None where not read."""
        left = self.ask("orders", self.v.open_orders())
        if left:
            self.ask("cancel", self.v.cancel_all())
            left = self.ask("orders", self.v.open_orders())
        return None if left is None else len(left)

    def stop(self, reason, detail=""):
        """The stop record written, nothing of the key's left resting, the Boss told: exit 3, not restarted."""
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "resting": self.none_resting(),
               "code_sha256": code_sha()}
        R.write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = ENDS.get(reason, reason)
        self.save()
        self.report("WX2 остановлен: %s. Новых покупок нет; купленное держится до расчёта. Запуск снова — только на "
                    "хосте.\n\n%s" % (self.stop_reason, self.status_text()))
        return 3

# ---- the modes -------------------------------------------------------------------------------------------------------


def kalshi_host():
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)],
                         R.host_keys(), os.path.isdir(KALSHI_ETC))
    return all(checks.values()), checks


def mode_host():
    ok, checks = kalshi_host()
    R.print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def at_home():
    ok, checks = kalshi_host()
    assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
    R.floors()


def wheel_set():
    """TZ-50's pinned wheels, each by its size and SHA-256, the venue's client's at this file's version. Pure."""
    return tuple(SDK_WHEEL if w[0].startswith("polymarket_client-") else w for w in A.WHEEL_SET)


def requirements():
    """The hash-pinned requirements of the client's distributions, pip's own left out. Pure."""
    return "".join(sorted("%s==%s --hash=sha256:%s\n" % (*A.wheel_name(w[0]), w[2]) for w in wheel_set() if
                          w[0] != A.PIP_WHEEL))


def mode_wheels():
    """The wheels' addresses and hashes as curl's and sha256sum's own lists: `b-env.sh` reads them."""
    for name, size, sha, path in wheel_set():
        sys.stdout.write("%s %d %s https://files.pythonhosted.org%s\n" % (name, size, sha, path))
    return 0


def mode_requirements():
    sys.stdout.write(requirements())
    return 0


def mode_env():
    """G-ENV: this interpreter's distributions the pins, none missing, extra or at another version; every file their
    RECORDs name at its hash; the client's terms this file's."""
    import importlib.metadata as md
    found = {re.sub(r"[-_.]+", "-", d.metadata["Name"]).lower(): d.version for d in md.distributions()}
    want = dict(A.wheel_name(w[0]) for w in wheel_set() if w[0] != A.PIP_WHEEL)
    ok, missing, extra, wrong = A.installed_reading(found, want)
    files, entries, paths, _multi, absent, other = A.record_reading(*A.record_claims(md))
    client()
    A.client()
    checks = {"E1 the interpreter of %s" % ENV: os.path.realpath(sys.prefix) == ENV,
              "E2 %d distributions at their pins: missing %s, extra %s, another version %s" % (
                  len(want), missing, extra, wrong): ok,
              "E3 %d files at their RECORDs' hashes: absent %d, another hash %d" % (paths, len(absent), len(other)):
                  files and entries > 0,
              "E4 the client %s, its contracts, hosts and terms this file's" % SDK_VERSION: True}
    return 0 if R.print_checks("G-ENV", checks) else 4


def mode_key(paths=P):
    """G-KEY: a fresh key of eth_account's from os.urandom, once, into its own file by exclusive create, 0600, root's;
    read back, its address re-derived. A key in place is kept. Nothing of it is printed."""
    from eth_account import Account
    R.ensure_dir(paths.etc)
    if not os.path.exists(paths.key):
        made = Account.create()
        R.write_private(paths.key, ("0x%s\n" % made.key.hex().removeprefix("0x")).encode())
        assert Account.from_key(L.load_session_key(paths)).address == made.address, "the key read back is another"
        out("G-KEY PASS: made; %s" % R.file_state(paths.key))
        return 0
    Account.from_key(L.load_session_key(paths))
    out("G-KEY PASS: kept; %s" % R.file_state(paths.key))
    return 0


def account_of(paths):
    a = R.load_json(paths.account) or {}
    assert A.valid_address(a.get("wallet")) and a.get("session_key") and a.get("authorized_at") and not a.get("revoked_at"), \
        "BLOCKED: %s names no authorized session key" % paths.account
    return a


def relayer_of(paths):
    assert R.private_file_ok(paths.relayer), "BLOCKED: %s: %s" % (paths.relayer, R.file_state(paths.relayer))
    d = R.load_json(paths.relayer) or {}
    assert A.relayer_key_ok(d.get("key")) and A.valid_address(d.get("address")), "BLOCKED: no relayer key in its file"
    return d["key"], d["address"]


def owner_signs(op, paths, k, env, tty, page_url, gap=None):
    """The owner's one signature by TZ-53's own flow, and the key read acting for the wallet, or refused after a
    revocation, the relayer key then forgotten; a relayer that accepted and whose transaction was not seen confirmed in
    time is read by the key; one that finds the signature too near its deadline is given another, twice; one that
    refuses the typed key, or knows no wallet of the typed address, has them forgotten, to be typed again, and so has
    another owner's address than the account's."""
    key_hex, (relayer_key, owner) = L.load_session_key(paths), relayer_of(paths)
    acct = R.load_json(paths.account) or {"owner": owner}
    if acct["owner"] != owner:
        out("OWNER %s: the typed address is not the account's owner; the relayer key and its address forgotten" % op)
        tty.say("Это адрес другого аккаунта. Введите ключ и адрес ещё раз.")
        os.remove(paths.relayer)
        return False
    session, until = k.Account.from_key(key_hex).address, int(time.time()) + A.LIFETIME_S

    async def flow(left=2):
        try:
            got = await A.owner_flow(k, op, env, tty, key_hex, relayer_key, owner, page_url)
            return got and (got[0], got[2])
        except TimedOut:
            out("OWNER %s: accepted by the relayer, its transaction not seen confirmed in time" % op)
            rt = k.AsyncTransport(base_url=env._config.relayer_url, header_resolver=k.make_relayer_header_resolver(
                k.RelayerApiKey(key=relayer_key, address=k.to_checksum_address(owner))))
            try:
                return (await A.resolve_wallet(k, k.to_checksum_address(owner), rt, env._config))[0], until
            finally:
                await rt.close()
        except (k.RequestRejectedError, AssertionError) as exc:
            if "deadline" in str(exc) and left:
                out("OWNER %s: refused: %s; another link" % (op, A.said(exc)))
                tty.say("Подпись пришла слишком поздно: на неё есть полторы минуты. Вот новая ссылка.")
                return await flow(left - 1)
            if getattr(exc, "status", 401) not in (401, 403):
                raise
            out("OWNER %s: refused: %s; the relayer key and its address forgotten" % (op, A.said(exc)))
            tty.say("Polymarket не принял ключ релеера или не знает кошелька этого адреса. Введите их ещё раз.")
            os.remove(paths.relayer)
    from polymarket.errors import TimeoutError as TimedOut
    got = asyncio.run(flow())
    if got is None:
        out("G-AUTH %s FAIL: no signature of the owner's" % op)
        return False
    acts = asyncio.run(A.registered(k, env, key_hex, got[0], session, want=op == "authorize", **(
        {} if gap is None else {"gap": gap})))
    good = acts is (op == "authorize")
    acct.update({"wallet": got[0].lower(), "session_key": session.lower(), "scopes": list(A.SCOPES)})
    if good:
        acct.update({"valid_until": got[1], "authorized_at": int(time.time()), "revoked_at": None} if op == "authorize" else
                    {"revoked_at": int(time.time())})
    R.write_atomic(paths.account, (json.dumps(acct, sort_keys=True, indent=1) + "\n").encode())
    if good:
        os.remove(paths.relayer)
    out("G-AUTH %s %s: the key %s for the wallet; the relayer key %s" % (
        op, "PASS" if good else "FAIL", "acts" if acts else "does not act", R.file_state(paths.relayer)))
    return good


def ask_relayer(paths, tty):
    """The owner's Relayer API key and its address, asked where none stands; they stand until his signature is confirmed
    and no longer. Whether they are in place."""
    if not os.path.exists(paths.relayer):
        key = A.ask_until(tty, "2/3. Ключ API релеера (polymarket.com, вкладка «API-ключи», ввод скрыт): ",
                          A.relayer_key_ok, hidden=True, refusal="Это не похоже на ключ. Ещё раз.")
        owner = key and A.ask_until(tty, "     Адрес подписанта того же ключа, 0x…: ", A.valid_address,
                                    refusal="Нужен адрес вида 0x и 40 знаков. Ещё раз.")
        if not owner:
            return False
        R.write_private(paths.relayer, (json.dumps({"key": key, "address": A.valid_address(owner)}) + "\n").encode())
    return True


def ask_token(paths, tty, tg_of):
    """The bot's token, asked until it is of its form and answers as a bot, three times at most, written once and kept.
    Whether it is in place."""
    if not os.path.exists(paths.token):
        for _n in range(3):
            v = A.ask_until(tty, "1/3. Токен Telegram-бота от BotFather (ввод скрыт): ", A.token_ok, hidden=True,
                            refusal="Это не токен бота (вида 123456789:AA…). Ещё раз.")
            try:
                name = tg_of(v).call("getMe").get("username") if v else None
            except R.TgError:
                name = None
            if name:
                R.write_private(paths.token, (v + "\n").encode())
                tty.say("Бот найден: @%s" % name)
                break
            tty.say("Telegram не узнаёт этот токен. Ещё раз.")
        else:
            return False
    return True


def pin_chat(paths, tty, tg_of, wait_s=1200, clock=time.time, sleep=time.sleep):
    """The one private chat that sends the bot /start, pinned by exclusive create."""
    if os.path.exists(paths.chat):
        return True
    tty.say("3/3. Откройте этого бота в Telegram и отправьте ему /start — жду.")
    tg, end = tg_of(R.read_token(paths)), clock() + wait_s
    while clock() < end:
        try:
            chats = A.private_starts(tg.call("getUpdates", allowed_updates=["message"]))
        except R.TgError:
            chats = []
        if len(chats) > 1:
            tty.say("Боту написали %d разных чата — остановка, скажите исполнителю." % len(chats))
            return False
        if chats:
            R.write_private(paths.chat, ("%d\n" % chats[0]).encode())
            tty.say("Чат закреплён: бот будет писать только вам.")
            return True
        sleep(3)
    return False


def mode_owner(paths=P, tty=None, tg_of=None, k=None, env=None, page_url=None, gap=None):
    """The Boss's part, at his terminal, each step kept once done: his bot, his chat, his signature. Where an earlier run's
    authorization stands and the key acts for the wallet, no relayer key is asked for and nothing is signed."""
    if tty is None:
        at_home()
        k, tty = A.client(), A.Tty()
    env = env or k.PRODUCTION
    tg_of = tg_of or (lambda token: R.Tg(R.Link(L.TG_HOST), token, None))
    R.ensure_dir(paths.etc)
    R.ensure_dir(paths.var)
    tty.say("WX2 · ТЗ-82: доступ бота погоды. Введённое не показывается и не попадает в журнал.")
    ok = asyncio.run(A.authorize_kept(k, env, L.load_session_key(paths), R.load_json(paths.account) or {}))
    for _n in range(3):
        if not (ask_token(paths, tty, tg_of) and (ok or ask_relayer(paths, tty))):
            out("OWNER FAIL: an entry not given")
            return 4
        if not pin_chat(paths, tty, tg_of):
            out("OWNER FAIL: no one chat to pin")
            return 4
        out("OWNER the token and the chat in place: %s; %s" % (R.file_state(paths.token), R.file_state(paths.chat)))
        if ok:
            out("G-AUTH authorize PASS: kept - the key acts for the wallet; nothing signed")
            break
        tty.ask("Осталась одна подпись. Откройте в телефоне MetaMask на аккаунте бота, затем вернитесь сюда и "
                "нажмите Enter — появится ссылка. Подпишите её за полторы минуты: ")
        ok = owner_signs("authorize", paths, k, env, tty, page_url or A.PAGE_URL, gap)
        if ok or os.path.exists(paths.relayer):
            break
    tty.say("Готово: бот получил право торговать. Вывести деньги этим ключом нельзя." if ok else
            "Не получилось — исполнитель увидит причину в журнале.")
    return 0 if ok else 4


def mode_revoke(paths=P, tty=None, k=None, env=None, page_url=None, gap=None):
    """The last stop of every order path: his Relayer API key and its address typed, his one signature."""
    if tty is None:
        at_home()
        k, tty = A.client(), A.Tty()
    ok = False
    for _n in range(3):
        ok = ask_relayer(paths, tty) and owner_signs("revoke", paths, k, env or k.PRODUCTION, tty, page_url or A.PAGE_URL, gap)
        if ok or os.path.exists(paths.relayer):
            break
    tty.say("Готово: ключ бота отозван." if ok else "Не получилось — исполнитель увидит причину в журнале.")
    return 0 if ok else 4


class Reach:
    """What the unit's modes open: the venue's client on one event loop, the chain, WX1's eyes over the web, Telegram -
    or the self-test's stand-ins of each."""

    def __init__(self, paths, clock=time.time, sleep=time.sleep):
        self.loop = asyncio.new_event_loop()
        self.do = self.loop.run_until_complete
        k, acct = client(), account_of(paths)
        self.net = L.Net()
        self.venue = self.do(Venue.open(k, k.PRODUCTION, L.load_session_key(paths), acct))
        self.chain = Chain(self.net, acct["wallet"])
        self.eyes = Eyes(paths.eyes, W.Web(lambda host, timeout: R.Conn4(host, timeout=timeout)), clock, sleep,
                         W.Model(os.path.join(HERE, W.MODEL[0]), W.MODEL[1]))
        self.tg = R.Tg(R.Link(L.TG_HOST), R.read_token(paths), R.read_chat(paths))

    def unit(self, paths, clock=time.time, sleep=time.sleep, dry=False):
        return Unit(paths, self.eyes, self.venue, self.chain, self.net, self.tg, self.do, clock, sleep, dry)

    def close(self):
        self.do(self.venue.close())
        self.do(self.net.close())
        self.loop.close()


def listed(u):
    """Every page of the open events, each asked again twice; how many are followed and tradable."""
    for _n in range(60):
        last = u.eyes.attempt("listing", 0, u.eyes.listing)
        if last:
            break
        u.sleep(max(0.2, u.eyes.due.get("listing", 0) - u.clock()))
    return sum(1 for e in u.eyes.events.values() if tradable(e))


def ready_flow(u, paths):
    """G-READY's reads: (checks, facts)."""
    f, ask = {}, u.ask
    geo, f["country"], _s = u.do(L.geo_read(u.net))
    f["session"], f["closed_only"] = u.v.is_session(), ask("closed", u.v.closed_only())
    f["cash"], f["resting"] = ask("cash", u.chain.cash()), u.none_resting()
    f["allowance"] = ask("allowance", u.chain.allowance(L.EXCHANGES["v"]))
    f["redeemer"] = ask("redeemer", u.chain.approved(L.POSITIONS, AUTO_REDEEMER))
    f["days"], f["events"] = round(u.key_days(u.clock())), listed(u)
    try:
        f["bot"] = bool(u.tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    f["allowance"] = "max" if isinstance(f["allowance"], int) and f["allowance"] >= L.MAX_READ else f["allowance"]
    return {"R1 the venue reads this host's address not blocked: %s" % f["country"]: geo == "PASS",
            "R2 a Deposit Wallet signed for by the session key, outside closed-only mode": f["session"] and
            f["closed_only"] is False,
            "R3 the key authorized %d days ahead at least: %d" % (KEY_DAYS_MIN, f["days"]): f["days"] >= KEY_DAYS_MIN,
            "R4 the wallet's pUSD on chain at least %s: %s" % (R.usd(READY_CASH, 0), usd(f["cash"] or 0)): bool(f["cash"]) and
            f["cash"] >= READY_CASH * ONE,
            "R5 the V2 exchange's pUSD allowance the maximum": f["allowance"] == "max",
            "R6 nothing of the key's resting": f["resting"] == 0,
            "R7 at least %d events tradable: %d" % (EVENTS_MIN, f["events"]): f["events"] >= EVENTS_MIN,
            "R8 the bot answers, its chat pinned": f["bot"]}, f


def mode_ready(paths=P, world=None):
    if world is None:
        at_home()
        R.ensure_dir(paths.var)
        world = Reach(paths)
    u = world.unit(paths, dry=True)
    checks, f = ready_flow(u, paths)
    out("ACCOUNT %s" % f)
    out("AUTO-REDEEM %s" % ("on: the venue pays a won position by itself" if f["redeemer"] else
                            "OFF: a won position waits for the Boss's own Claim - Settings, Trading, Auto redeem"))
    ok = R.print_checks("G-READY", checks)
    world.close()
    return 0 if ok else 4


def quotes(u):
    """The whole books of every event it can trade with half an hour or more to go: [(event, range, side, best bid, best
    ask, shares at it, tick, condition)], a side without an ask left out."""
    now, rows = u.clock(), []
    ask = {m[2 + o]: (e, i, o) for e in u.eyes.events.values() if tradable(e) and now < e["b"] - 1800
           for i, m in enumerate(e["m"]) for o in (0, 1)}
    ids = list(ask)
    for k in range(0, len(ids), 400):
        for b in json.loads(u.eyes.web.ask("clob", "/books", json.dumps([{"token_id": x} for x in ids[k:k + 400]]))):
            if b.get("asset_id") in ask and b.get("asks"):
                p, z = min((W.micro(x["price"]), W.micro(x["size"])) for x in b["asks"])
                bid = max((W.micro(x["price"]) for x in b.get("bids") or []), default=0)
                rows.append(ask[b["asset_id"]] + (bid, p, z, str(b["tick_size"]), str(b["market"])))
    return rows


def prove_orders(u, rec):
    """G-TRIP, L1's own round trip of a post-only order on a V2 negative-risk market; G-NONE, a dollar bid at the lowest
    price, which meets nothing and rests nowhere; G-BUY and G-FEE, one purchase of five shares, a dollar at least, by the
    unit's own path in the market that settles first, its shares and its money read on chain."""
    rows = quotes(u)
    far = sorted((x for x in rows if x[4] >= 50000), key=lambda x: -x[4])
    e, i, o, _bid, _ask, _z, tick, cid = far[0]
    m, step = e["m"][i], round(float(tick) * 1000)
    rt = u.do(L.round_trip(types.SimpleNamespace(
        v=u.v, chain=u.chain, clock=u.clock, counts=collections.Counter(), c=types.SimpleNamespace(
            seen_reads=10, seen_gap_s=1.0)), types.SimpleNamespace(
                min_order=500, book=types.SimpleNamespace(tick=step), toks=[m[2 + o], m[3 - o]], slug=e["slug"], kind="v",
                cid=cid)))
    rec["trip"], rec["G-TRIP"] = {x: rt[x] for x in ("market", "placements", "seen_reads", "cancel", "gone_reads",
                                                     "balance", "checks") if x in rt}, rt["pass"]
    r = u.do(u.v.buy(m[2 + o], cid, m[2:4], tick, DOLLAR, step * 1000))
    rec["none"], rec["G-NONE"] = r, r["kind"] == "none" and u.none_resting() == 0
    near = sorted((x for x in rows if 100000 <= x[4] <= 600000 and x[5] >= 10 * ONE and x[4] - x[3] <= 50000),
                  key=lambda x: (x[0]["b"], x[4] - x[3], x[4]))
    rec["near"], bought = len(near), None
    for e, i, o, _bid, a, z, tick, cid in near[:5]:
        cash0 = u.cash = u.ask("cash", u.chain.cash())
        b = {"limit": a, "cost": Fr(W.LEAST * a, ONE), "shares": Fr(W.LEAST), "there": Fr(z, ONE), "odds": 0, "ob": 0}
        if cash0 is not None and u.buy(e, i, o, b, [[dec(a), dec(z)]], tick, cid, "prove") == "filled":
            bought = u.bought("prove")[-1]
            break
    if bought is None:
        return
    for _n in range(READS):
        u.confirm(u.clock())
        cash1 = u.ask("cash", u.chain.cash())
        if bought.get("confirmed") and cash1 is not None and cash1 <= cash0 - bought["cost"]:
            break
        u.sleep(READ_GAP_S)
    fee = None if cash1 is None else cash0 - cash1 - bought["cost"]
    rec["buy"] = {x: bought.get(x) for x in ("slug", "limit", "usd", "fill", "cost", "ms", "confirmed")}
    rec["buy"].update(fee=fee, fee_most=float(fee_of(bought)))
    rec["G-BUY"] = bool(bought.get("confirmed")) and bought["fill"] >= W.LEAST * ONE - DUST
    rec["G-FEE"] = fee is not None and 0 <= fee <= fee_of(bought) + 100


GATES = ("G-TRIP", "G-NONE", "G-BUY", "G-FEE", "G-EYES", "G-STOP")


def prove_flow(paths, world, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE over the unit's own code: G-READY; its state begun; prove_orders'; then the unit's own loop, buying
    nothing by the rule, until the Boss's «Стоп» - G-STOP - its reports and odds in force as it ends - G-EYES."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    assert not (R.load_json(paths.state) or {}).get("served"), "BLOCKED: the unit has served: its state is its own"
    u = world.unit(paths, clock, sleep, dry=True)
    checks, f = ready_flow(u, paths)
    rec["ready"], rec["facts"] = checks, f
    if not R.print_checks("G-READY", checks):
        rec["pass"] = False
        return rec
    u.st = {"v": 1, "start_ts": int(clock()), "b0": f["cash"], "code_sha256": code_sha(), "held": u.st.get("held", {}),
            "reading": {"n": 0, "verdict": "UNDECIDABLE"}}
    ups = u.tg.updates(None, 0)          # a command the chat still holds from before this run is not this run's
    u.st["tg_offset"] = max(x["update_id"] for x in ups) + 1 if ups else None
    u.tg.send("WX2 · проверка связи: робот погоды пишет в этот чат. Идёт проверка, несколько минут; он купит один раз "
              "на 1–3 $.")
    u.save()
    try:
        prove_orders(u, rec)
        if all(rec.get(g) for g in GATES[:4]):
            ask = ("WX2 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят "
                   "снова — уже работать.")
            out("ASK the Boss in Telegram: %s" % ask)
            u.tg.send(ask)
            t0 = clock()
            while clock() - t0 < drill_wait and (not u.stop_reason or clock() - t0 < 180):
                pressed, u.stop_reason = u.stop_reason, None      # three minutes at least: the reports are read meanwhile
                u.step()
                u.stop_reason = u.stop_reason or pressed
            act, now = u.eyes.window(clock()), clock()
            fresh = [e for e in act if e["id"] in u.eyes.odds and now - u.eyes.odds[e["id"]][0] <= W.STALE_S]
            rec["eyes"] = {"window": len(act), "odds": len(fresh), "reads": u.hour["reads"], "blind": u.eyes.blind(now)}
            rec["G-EYES"] = bool(act) and len(fresh) * 10 >= len(act) * 8 and not rec["eyes"]["blind"]
            rec["drill_s"], ok = round(clock() - t0, 1), u.stop_reason == "Стоп"
            u.stop("drill" if ok else "prove", "" if ok else "no «Стоп» within the drill's wait")
            sr = R.stop_record(paths) or {}
            rec["G-STOP"] = sr.get("reason") == "drill" and sr.get("resting") == 0
        else:
            u.stop("prove", "a check before the drill failed")
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.stop(s.reason, s.detail)
    rec["pass"] = all(rec.get(g) for g in GATES)
    return rec


def mode_prove(paths=P, world=None, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    if world is None:
        at_home()
        R.ensure_dir(paths.var)
        if R.proved(paths, code_sha()):
            out("G-PROVE read PASS for this code already: not run again")
            return 0
        world = Reach(paths)
    rec = prove_flow(paths, world, clock, sleep, drill_wait)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    for g in GATES:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: the round trip %s" % (n, L.scrub(json.dumps(rec.get("trip"), default=str))))
    out("PROVE a dollar bid nothing meets: %s; markets near a dollar %s; bought %s; the eyes %s; drill %s s; stop %s" % (
        rec.get("none"), rec.get("near"), rec.get("buy"), rec.get("eyes"), rec.get("drill_s"), rec.get("stop")))
    out("G-PROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    world.close()
    return 0 if rec["pass"] else 4


def clear_stop(paths=P, tg=None):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    rec = R.stop_record(paths)
    assert rec is not None, "no stop record stands"
    tg = tg or R.Tg(R.Link(L.TG_HOST), R.read_token(paths), R.read_chat(paths))
    ups, st = tg.updates(None, 0), R.load_json(paths.state) or {}      # first: with Telegram silent the stop stands
    if ups:
        st["tg_offset"] = max(u["update_id"] for u in ups) + 1
        tg.updates(st["tg_offset"], 0)
    R.write_atomic(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    R.ensure_dir(paths.stops)
    n = len([x for x in os.listdir(paths.stops) if x.endswith(".json")]) + 1
    dest = os.path.join(paths.stops, "%d-%s.json" % (n, {"Стоп": "stop"}.get(rec["reason"], rec["reason"]).replace(
        " ", "-")))
    os.rename(paths.stop, dest)
    out("CLEARED the stop record %s into %s; the chat read past %d update(s)" % (rec["reason"], dest, len(ups or [])))
    return 0


def mode_status(paths=P):
    st = R.load_json(paths.state) or {}
    orders = replay((R.read_text(paths.orders, "") or "").split("\n")).values()
    c = collections.Counter("%s/%s" % (o.get("kind"), o.get("what", o.get("status"))) for o in orders)
    done = [o for o in orders if o.get("fill") and "value" in o and o.get("kind") == "rule"]
    out("STATUS started %s; orders %s; settled %d, money %s pUSD; reading %s; hold %s; stop %s" % (
        R.utc(st["start_ts"]) if st.get("start_ts") else "never", dict(sorted(c.items())), len(done),
        signed(sum((back_of(o) - paid_for(o) for o in done), Fr(0))), st.get("reading"), st.get("hold"),
        (R.stop_record(paths) or {}).get("reason")))
    return 0


def unit_props():
    cp = subprocess.run(["systemctl", "show", UNIT, "-p", "LoadState", "-p", "ActiveState", "-p", "SubState", "-p",
                         "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p", "UnitFileState", "-p",
                         "MemoryPeak", "-p", "ActiveEnterTimestamp"], capture_output=True, text=True, timeout=60,
                        env=dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER=""))
    return dict(ln.split("=", 1) for ln in cp.stdout.split("\n") if "=" in ln)


def mode_unit(label):
    out("UNIT %s %s" % (label, " ".join("%s=%s" % kv for kv in unit_props().items())))
    out("UNIT FILE %s byte for byte the service's copy: %s" % (UNIT_FILE, os.path.exists(UNIT_FILE) and R.read_text(
        UNIT_FILE) == R.read_text(os.path.join(HERE, UNIT))))
    return 0


def live_checks(props, stop, events, facts, span):
    """G-LIVE over the unit's journal and its eyes' record of the last `span` seconds: (checks, counts). Pure."""
    c, reads = collections.Counter(e["k"] for e in events), [f for f in facts if "r" in f]
    late = sorted(f["d"] for f in reads)
    return {"L1 the unit active and running": props.get("ActiveState") == "active" and props.get("SubState") == "running",
            "L2 no stop record": stop is None,
            "L3 one start, this code's; no error, no stop: starts %d, errors %d" % (c["start"], c["error"]):
                [e.get("code_sha256") for e in events if e["k"] == "start"] == [code_sha()] and not c["error"] + c["stop"],
            "L4 at least %d reads of the books, half of them within a second: %d, %s s at the median" % (
                span // 4, len(reads), late[len(late) // 2] if late else None): len(reads) >= span // 4 and
                late[len(late) // 2] <= 1,
            "L5 no hold: %d" % c["hold"]: c["hold"] == 0}, c


def mode_live(since, paths=P, clock=time.time):
    since, events = int(since), []
    for n in sorted(os.listdir(paths.journal)):
        if n[:10] >= R.day_text(since):
            events += [e for e in map(json.loads, (R.read_text(os.path.join(paths.journal, n)) or "").splitlines())
                       if e.get("t", 0) >= since]
    facts = [f for f in W.read_record(paths.eyes) if f.get("r", f.get("err", 0)) >= since]
    checks, c = live_checks(unit_props(), R.stop_record(paths), events, facts, int(clock()) - since)
    out("LIVE events since %s: %s" % (R.utc(since), " ".join("%s:%d" % kv for kv in sorted(c.items()))))
    for e in events:
        if e["k"] in ("start", "hold", "unhold", "stop", "error", "result", "fill", "settle", "reading", "command", "slow"):
            out("LIVE event %s" % L.scrub(json.dumps(e, sort_keys=True, ensure_ascii=False))[:500])
    out("LIVE failures of its eyes by source: %s" % dict(collections.Counter(f["src"].split()[0] for f in facts if
                                                                             "err" in f)))
    return 0 if R.print_checks("G-LIVE", checks) else 4


def mode_serve(paths=P, world=None, clock=time.time, sleep=time.sleep, until=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if world is None:
        at_home()
        signal.signal(signal.SIGTERM, _term)
        assert R.proved(paths, code_sha()), "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts"), "BLOCKED: no state of the unit's"
    u = (world or Reach(paths)).unit(paths, clock, sleep)
    try:
        rc = u.run(until)
    except Exception:
        u.j.write("error", trace=L.scrub(traceback.format_exc()[-2000:]))
        u.report("WX2: ошибка в работе — systemd запустит его снова через минуту; купленное держится.")
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: WX1's own world, the venue behind it over loopback, the Boss at a real terminal ------------------

T_NAMES = ["APPROVE_METADATA", "APPROVE_UNITS", "FakeTty", "on_terminal", "_Fake", "fake_server", "_relayer",
           "_tx_handler", "test_env"]


class Sky(W.World):
    """WX1's world - London and New York on 2026-12-24, their reports, their documents and a script's asks - and the
    venue behind it: the CLOB as its client meets it over loopback, orders matched against the script's asks and
    seen on chain four seconds later; the geoblock, the chain's reads, the redeemer; Telegram in process. `fate`
    holds what becomes of the next orders: lost, failed, over, delayed, thin - three
    shares left of what the book showed - or a refusal's (status, words)."""

    def __init__(self, t, session, wallet, cash=60 * ONE, chat=777003):
        super().__init__(t)
        self.session, self.wallet, self.chat, self.cash, self.chain_cash = session.lower(), wallet, chat, cash, cash
        self.pos, self.taken, self.later, self.fate = collections.Counter(), collections.Counter(), [], []
        self.orders, self.trades, self.creds, self.bids, self.names = {}, [], {}, {}, {}
        self.posted, self.sent, self.updates, self.on_send = [], [], [], []
        self.blocked = self.closed_only = self.deaf = self.dead_chain = self.tg_down = False
        self.redeems, self.max_, self.skew, self.tick, self.mine_s, self.agents = True, True, 0, "0.01", 4, set()
        self.paths, self.view = collections.Counter(), None      # the CLOB's requests; its view of the cash, where stale

    # the market's side: numeric V2 ids for WX1's names, the script's asks less what was taken

    def tok(self, name):
        city, i, o = name.split("-")
        n = str((2 << 248) | ((1 if city == "london" else 2) << 200) | (int(i) << 120) | int(o))
        self.names[n] = name
        return n

    @staticmethod
    def cid(tok):
        return "0x%062x00" % (int(tok) >> 8)

    def document(self, city):
        d = super().document(city)
        for m in d["markets"]:
            ids = [self.tok(x) for x in json.loads(m["clobTokenIds"])]
            m.update(clobTokenIds=json.dumps(ids), positionIds=ids, version="v2", conditionId=self.cid(ids[0]), negRisk=True)
        return d

    def asks_of(self, tok):
        rows = [("0.95", "100")]
        for who, t0, t1, a in self.script:
            if who == self.names.get(tok) and t0 <= self.t < t1:
                rows = list(map(tuple, a)) + rows
        left = [(W.micro(p), W.micro(z) - self.taken[tok, W.micro(p)]) for p, z in rows]
        return sorted((p, z) for p, z in left if z > 0)

    def ask(self, host, path, body=None):
        if host != "clob" or any(h == host and a <= self.t < b for h, a, b, _w in self.down):
            return super().ask(host, path, body)
        self.asked.append((self.t, host, path))
        self.mine()
        rows = []
        for x in json.loads(body):
            tok = x["token_id"]
            rows.append({"asset_id": tok, "market": self.cid(tok), "tick_size": self.tick, "min_order_size": "5",
                         "neg_risk": True, "hash": "", "bids": [{"price": p, "size": "50"} for p in
                                                                self.bids.get(self.names.get(tok), [])],
                         "asks": [{"price": dec(p), "size": dec(z)} for p, z in self.asks_of(tok)[::-1]]})
        return json.dumps(rows).encode()

    # the chain

    def mine(self):
        """What was matched mine_s ago reaches the chain; a market closed half an hour pays what it owes."""
        for item in [x for x in self.later if x[0] <= self.t]:
            self.later.remove(item)
            self.pos[item[1]] += item[2]
            self.chain_cash -= item[3]
        if self.redeems:
            for tok in [x for x, n in self.pos.items() if n > 0]:
                city, i, o = self.names[tok].split("-")
                over = utc_of("2026-12-25 00:00:00") if city == "london" else utc_of("2026-12-25 05:00:00")
                if self.t >= over + 5400:
                    won = (int(i) == (3 if city == "london" else 0)) == (o == "0")
                    self.cash += self.pos[tok] * won
                    self.chain_cash += self.pos[tok] * won
                    self.pos[tok] = 0

    def h_rpc(self, _st, _method, _path, _q, body, _h):
        self.mine()
        d, sel = body["params"][0]["data"], body["params"][0]["data"][2:10]
        if self.dead_chain:
            return 200, {"jsonrpc": "2.0", "id": 1, "error": {"code": -32000, "message": "no"}}
        v = {L.SEL["balanceOf"]: self.chain_cash, L.SEL["allowance"]: 2 ** 256 - 1 if self.max_ else 5 * ONE,
             L.SEL["isApprovedForAll"]: int(self.redeems)}.get(sel)
        if sel == BALANCE_OF:
            v = self.pos[str(int(d[74:138], 16))]
        return 200, {"jsonrpc": "2.0", "id": 1, "result": "0x%064x" % v}

    def h_geo(self, *_a):
        return 200, {"blocked": self.blocked, "country": "PL" if self.blocked else "SE", "ip": "203.0.113.9", "region": "AB"}

    def h_relayer(self, _st, _method, _path, q, _body, _h):
        return 200, {"deployed": q.get("address", "").lower() == self.wallet.lower()}

    # the CLOB

    def h_clob(self, st, method, path, q, body, h):
        self.mine()
        self.agents.add(h.get("User-Agent"))
        self.paths[path.split("/")[1]] += 1
        if path == "/time":
            return 200, int(self.t + self.skew)
        if path in ("/auth/api-key", "/auth/derive-api-key"):
            addr = (h.get("POLY_ADDRESS") or "").lower()
            self.creds.setdefault(addr, {"apiKey": "k-%d" % len(self.creds), "passphrase": "pp", "secret":
                                         base64.urlsafe_b64encode(os.urandom(32)).decode()})
            return 200, self.creds[addr]
        if path.startswith("/markets-by-token/"):
            return 200, {"condition_id": self.cid(path.rsplit("/", 1)[1])}
        if path.startswith("/clob-markets/"):
            tok = int(path.rsplit("/", 1)[1][2:64], 16) << 8
            return 200, {"nr": True, "mts": self.tick, "fd": {"r": 0.01, "e": 1}, "t": [{"t": str(tok)}, {"t": str(tok + 1)}]}
        cred = self.creds.get((h.get("POLY_ADDRESS") or "").lower())
        if self.deaf or not cred or h.get("POLY_API_KEY") != cred["apiKey"] or h["POLY_ADDRESS"].lower() != self.session:
            return 401, {"error": "Unauthorized/Invalid api key"}
        if path == "/auth/api-keys":
            return 200, {"apiKeys": [cred["apiKey"]]}
        if path == "/balance-allowance/update":
            self.view = None
            return 200, b""
        if path == "/auth/ban-status/closed-only":
            return 200, {"closed_only": self.closed_only}
        if path == "/order" and method == "POST":
            return self.order(body, cred)
        if method == "DELETE":
            mine = [x for x, o in self.orders.items() if o["status"] == "LIVE"]
            done = mine if path == "/cancel-all" else [x for x in [body["orderID"]] if x in mine]
            for x in done:
                self.orders[x]["status"] = "CANCELED"
            return 200, {"canceled": done, "not_canceled": {}}
        if path == "/data/wallet-open-orders":
            return 200, {"data": [{"id": x, "market": self.cid(o["tok"]), "asset_id": o["tok"], "owner": cred["apiKey"],
                                   "maker_address": self.wallet, "signer_address": self.session, "side": "BUY",
                                   "price": o["price"], "original_size": o["size"], "size_matched": "0", "outcome": "Yes",
                                   "order_type": "GTC", "status": "LIVE", "created_at": int(self.t), "expiration": "0"}
                                  for x, o in self.orders.items() if o["status"] == "LIVE"], "next_cursor": ""}
        if path == "/data/trades":
            return 200, {"data": [t for t in self.trades if t["market"] == q.get("market") and t["match_time"] >= int(
                q.get("after") or 0)], "next_cursor": "LTE="}
        return 404, {"error": "no such path %s %s" % (method, path)}

    def order(self, body, cred):
        """An order as the venue takes it: its form, its minima, the wallet's money, then the book of its instant."""
        o, tok = body["order"], body["order"]["tokenId"]
        assert body["owner"] == cred["apiKey"] and o["maker"] == self.wallet == o["signer"] and o["signatureType"] == 3 and \
            o["side"] == "BUY" and tok in self.names and len(o["signature"]) > 132, o
        ma, ta, oid = int(o["makerAmount"]), int(o["takerAmount"]), "0x%064x" % (len(self.orders) + 1)
        self.posted.append((self.t, self.names[tok], body["orderType"], ma, ta))
        if body["orderType"] == "GTC":
            assert body.get("postOnly") is True
            if self.asks_of(tok) and ma * ONE // ta >= self.asks_of(tok)[0][0]:
                return 400, {"error": "invalid post-only order: order crosses book"}
            self.orders[oid] = {"tok": tok, "price": dec(ma * ONE // ta), "size": dec(ta), "status": "LIVE"}
            return 200, {"success": True, "errorMsg": "", "orderID": oid, "status": "live", "makingAmount": "",
                         "takingAmount": "", "tradeIDs": [], "transactionsHashes": []}
        fate = self.fate.pop(0) if self.fate else None
        if isinstance(fate, tuple):
            return fate[0], fate[1]
        if ma < DOLLAR:
            return 400, {"error": "invalid amount for a marketable BUY order ($%s), min size: $1" % dec(ma)}
        if ma % CENT or ta % 10:
            return 400, {"error": "invalid amounts, the market buy orders maker amount supports a max accuracy of 2 decimals"}
        if ta < 5 * ONE:
            return 400, {"error": "order is invalid. Size (%s) lower than the minimum: 5" % dec(ta)}
        if ma > (self.cash if self.view is None else self.view):
            return 400, {"error": "not enough balance / allowance: the balance is not enough"}
        spent = got = 0
        for p, z in [(p, min(z, 3 * ONE)) for p, z in self.asks_of(tok)[:1]] if fate == "thin" else self.asks_of(tok):
            n = min(z, (ma - spent) * ONE // p)
            if p * ta > ma * ONE + ta or n <= 0:      # dearer than the order's own price
                break
            self.taken[tok, p] += n
            spent, got = spent + n * p // ONE, got + n
        if not got:
            return 400, {"error": "no orders found to match with FAK order. FAK orders are partially filled or killed if no "
                                  "match is found."}
        m = Fr(spent, got)
        fee = int(Fr(str(self.fee)) * got * m * (1 - m))
        self.orders[oid] = {"tok": tok, "status": "MATCHED"}
        self.trades.append({"id": "t%d" % len(self.trades), "market": self.cid(tok), "asset_id": tok, "owner": cred["apiKey"],
                            "maker_address": self.wallet, "taker_order_id": oid, "side": "BUY", "trader_side": "TAKER",
                            "price": dec(int(m)), "size": dec(got), "outcome": "Yes", "status": "FAILED" if fate == "failed"
                            else "MATCHED", "fee_rate_bps": "0", "bucket_index": 0, "transaction_hash": "0x" + "7" * 64,
                            "maker_orders": [], "match_time": int(self.t), "last_update": int(self.t)})
        if fate != "failed":
            self.cash -= spent + fee
            self.later.append((self.t + self.mine_s, tok, got, spent + fee))
        if fate == "lost":
            return 500, {"error": "could not run the execution"}
        return 200, {"success": True, "errorMsg": "", "orderID": oid, "status": "delayed" if fate == "delayed" else "matched",
                     "makingAmount": "" if fate == "delayed" else dec(spent * 2 if fate == "over" else spent),
                     "takingAmount": "" if fate == "delayed" else dec(got), "tradeIDs": ["t"], "transactionsHashes": []}

    # Telegram

    def telegram(self, _method, _host, path, _headers, body, timeout=None):
        q, name = json.loads(body), path.rsplit("/", 1)[1]
        if self.tg_down:
            raise OSError("down")
        got = True
        if name == "getMe":
            got = {"id": 7, "is_bot": True, "username": "wx2_test_bot"}
        elif name == "sendMessage":
            assert q["chat_id"] == self.chat and q["reply_markup"] == M.KEYBOARD and 0 < len(q["text"]) <= 4000
            self.sent.append((self.t, q["text"], q["disable_notification"]))
            for rule in [x for x in self.on_send if x[0] in q["text"]]:
                self.on_send.remove(rule)
                self.press(rule[1])
        else:
            got = [u for u in self.updates if u["update_id"] >= (q.get("offset") or 0)]
        return 200, {}, json.dumps({"ok": True, "result": got}).encode(), None, 1

    def press(self, text, chat=None):
        self.updates.append({"update_id": 100 + len(self.updates), "message": {"chat": {
            "id": chat or self.chat, "type": "private"}, "text": text}})


utc_of = W.utc


class Stage(Reach):
    """The modes' reach over a stand-in: the venue's own client on loopback, WX1's eyes and Telegram in process."""

    def __init__(self, paths, sky, k, key_hex, acct, base, model):
        self.loop = asyncio.new_event_loop()
        self.do = self.loop.run_until_complete
        cfg = k.dataclasses.replace(k.PRODUCTION._config, clob_url=base + "/clob", relayer_url=base + "/relayer",
                                    rpc_url=base + "/rpc")
        env = k._create_environment(name="wx2-selftest", config=cfg)
        self.net = L.Net({x: base + "/" + x for x in ("geo", "clob", "rpc")})
        self.venue = self.do(Venue.open(k, env, key_hex, acct))
        self.chain = Chain(self.net, acct["wallet"])
        self.eyes = Eyes(paths.eyes, sky, sky.clock, sky.sleep, model)
        self.tg = R.Tg(sky.telegram, "123456789:" + "A" * 35, sky.chat)
        self.again = lambda p: Stage(p, sky, k, key_hex, acct, base, model)


def test_paths(root):
    p = Paths(root + "/etc", root + "/var")
    for d in (root, p.etc, p.var):
        os.makedirs(d, mode=0o700, exist_ok=True)
    return p


def at(text):
    return utc_of("2026-12-" + text)


def script_of(rows):
    return [(n, at(a), at(b), x) for n, a, b, x in rows]


SCRIPT = [                               # WX1's own script of asks, each one's fate known
    ("london-9-1", "24 15:00:00", "24 16:30:00", [("0.6", "10")]),         # stands as the window opens
    ("london-3-0", "24 17:00:02", "24 17:03:02", [("0.7", "4"), ("0.72", "20"), ("0.9", "50")]),
    ("london-7-1", "24 17:10:00", "24 17:20:00", [("0.5", "4.9")]),        # under five shares
    ("london-8-1", "24 17:30:00", "24 17:40:00", [("0.02", "30"), ("0.5", "30")]),     # under the least price
    ("london-1-0", "24 17:50:00", "24 17:55:00", [("0.5", "10")]),         # over its odds
    ("london-5-1", "24 18:00:02", "24 18:00:07", [("0.4", "50")]),         # gone a read later
    ("london-4-1", "24 19:00:02", "24 19:30:00", [("0.55", "10")]),        # the books refused then
    ("london-6-1", "24 20:59:00", "24 21:02:00", [("0.6", "10")]),
    ("london-2-1", "24 23:59:52", "25 00:10:00", [("0.3", "10")]),         # the day all but over
    ("nyc-3-0", "24 23:30:02", "24 23:40:00", [("0.8", "10")]),            # lost to the last reading
    ("nyc-0-0", "24 23:00:00", "25 05:00:00", [("0.09", "50")])]           # bought on it, a dollar's worth


def test_day(build, ok):
    """The unit's own loop from 14:50 UTC on 2026-12-24 to 12:02 the next day, a start in the middle, over asks whose fate
    is known, the venue's own client on loopback: what it buys, what it writes, what it says and what it earns."""
    paths, sky, stage = build("day", "24 14:50:00")
    sky.script = script_of(SCRIPT)
    sky.down = [("clob", at("24 19:00:07"), at("24 19:00:40"), "HTTP 429"),
                ("awc", at("24 20:00:00"), at("24 20:20:00"), "HTTP 502"),
                ("awc", at("25 01:00:00"), at("25 04:00:00"), "HTTP 502"),
                ("tg", at("25 01:00:00"), at("25 04:00:00"), "HTTP 503")]
    ok(mode_serve(paths, stage, sky.clock, sky.sleep, until=at("24 21:00:00")) == 0, "a run ended by its clock")
    sky.t += 30
    stage.eyes = Eyes(paths.eyes, sky, sky.clock, sky.sleep, stage.eyes.model)
    sky.press("Статус")
    sky.press("Стоп", chat=5)                          # another chat's
    u = stage.unit(paths, sky.clock, sky.sleep)
    ok(len(u.orders) == 5 and sorted(u.eyes.events) == [11, 12], "a start takes up its orders and its events")
    rc = u.run(until=at("25 12:02:00"))
    got = {"%s-%d-%d" % ("london" if o["s"] == "EGLC" else "nyc", o["i"], o["o"]): o for o in u.bought()}
    ok(rc == 0 and sorted(got) == ["london-2-1", "london-3-0", "london-4-1", "london-5-1", "london-6-1", "london-9-1",
                                   "nyc-0-0", "nyc-3-0"], "what it buys: the rule's, each at the read that shows it")
    ok([got[x]["t"] for x in ("london-9-1", "london-3-0", "london-5-1", "london-4-1", "london-6-1", "nyc-3-0",
                              "london-2-1")] == [at(x) for x in ("24 16:00:00", "24 17:00:05", "24 18:00:05",
                                                                 "24 19:00:05", "24 20:59:00", "24 23:30:05",
                                                                 "24 23:59:55")], "and when")
    x = got["london-3-0"]
    ok((x["limit"], x["usd"], x["fill"], x["cost"], x["there"], x["what"]) == (
        720000, 7120000, 10 * ONE, 7120000, 24 * ONE, "filled") and x["offer"] == [["0.7", "4"], ["0.72", "20"], ["0.9", "50"]],
       "ten shares through two asks at their cost, what stood written beside it")
    x = got["nyc-0-0"]
    ok((x["usd"], x["cost"]) == (1000000, 999999) and x["fill"] == 11111111 and x["t"] >= at("25 04:51:00") + 260,
       "a dollar's worth where ten shares cost less, on the reading that made it")
    ok(all(o.get("confirmed") and "value" in o and o.get("paid") for o in u.bought()) and
       [got[k]["value"] for k in sorted(got)] == ["1", "1", "1", "1", "1", "1", "1", "0"],
       "each seen on chain, answered and paid")
    earned = sum(back_of(o) - paid_for(o) for o in u.bought())
    ok(abs(sky.chain_cash - 60 * ONE - earned) < 20 and u.cash == sky.chain_cash and u.money()["open"] == 0,
       "its own books are the wallet's, to a hundred-thousandth: %s" % signed(earned))
    texts = [x for _t, x, _s in sky.sent]
    ok(sum(x.startswith("WX2 запущен") for x in texts) == 2 and sum("сводка на" in x for x in texts) == 3 and
       all(s for _t, x, s in sky.sent if "сводка на" in x), "a start told, three digests a day without a sound")
    ok(any("Сейчас следит за городами: Лондон, Нью-Йорк" in x for x in texts) and not u.stop_reason,
       "«Статус» answered, a stranger's «Стоп» not")
    ok("Лондон 24.12, минимум 3°C — «да»: 10 шт. по 0,71 $ → +2,86 $" in u.trades_text() and
       "рассчитано 8: выиграли 7, проиграли 1" in u.trades_text(), "«Сделки» names a purchase as he reads it")
    st = u.status_text()
    ok("Рассчитано 8: выиграли 7, проиграли 1, итог %s $" % signed(earned) in st and "Ждут расчёта: 0" in st and
       "готово дней: 1, следующая — после 14" in st, "«Статус»: the money, the open and the reading")
    facts = list(W.read_record(paths.eyes))
    ok(sum("r" in f for f in facts) > 1000 and {f["src"].split()[0] for f in facts if "err" in f} == {
        "books", "awc", "tg", "history"}, "its eyes' record in WX1's own form, every failure in it")
    ok(sky.agents == {UA} and not {"markets-by-token", "clob-markets", "tick-size", "neg-risk", "fee-rate"} & set(
        sky.paths), "every request of the client under this unit's agent; none between the books and the order")
    ok(mode_status(paths) == 0, "its record told in counts")
    ok(all((R.load_json(paths.state) or {}).get(x) is not None for x in ("start_ts", "tg_offset", "digest_slot", "reading"))
       and not (R.load_json(paths.state) or {}).get("held"), "its state: nothing held once all is answered")


ASK = "london-3-0"                       # one ask that stands from 17:00:02 to 18:30, ten times under its odds


def test_orders(build, ok):
    """An order's every answer, one a scene, a read a second: what becomes of the side, the market and the unit."""
    def scene(name, fate, to, rows=((ASK, "0.5", "50"),), t="24 16:58:00", **kw):
        paths, sky, stage = build("o-" + name, t, **kw)
        sky.script, sky.fate = [(n, at("24 17:00:02"), at("24 20:30:00"), [(p, z)]) for n, p, z in rows], list(fate)
        u = stage.unit(paths, sky.clock, sky.sleep)
        return u, sky, u.run(until=at(to)), [o for o in u.orders.values()]

    def whats(orders):
        return [(o.get("what"), o["status"], o.get("fill", 0) // ONE) for o in orders]
    u, sky, rc, os_ = scene("lost", ["lost"], "24 17:05:00")
    ok(whats(os_) == [("unknown", "filled", 10)] and os_[0]["cost"] == 5 * ONE and os_[0]["confirmed"] and len(sky.posted) == 1,
       "an answer lost and the order taken: its shares found on chain, the side never bought again")
    u, sky, rc, os_ = scene("gone", [(500, {"error": "x"})], "24 17:20:00")
    ok(whats(os_) == [("unknown", "none", 0), ("filled", "filled", 10)] and os_[1]["t"] - os_[0]["t"] > LOST_S,
       "an answer lost and the order not taken: nothing on chain, and the side bought once that is known")
    u, sky, rc, os_ = scene("late", ["delayed"], "24 17:05:00")
    ok(whats(os_) == [("unknown", "filled", 10)] and len(sky.posted) == 1, "a delayed answer read by the shares on chain")
    u, sky, rc, os_ = scene("failed", ["failed"], "24 17:20:00")
    ok(whats(os_) == [("filled", "none", 0), ("filled", "filled", 10)] and u.money()["open"] == paid_for(os_[1]),
       "a purchase whose trade failed taken off its books, the side bought after")
    u, sky, rc, os_ = scene("thin", ["thin"], "24 17:05:00")
    ok([o["fill"] for o in os_] == [3 * ONE, 7 * ONE] and [o["want"] for o in os_] == [10 * ONE, 7 * ONE],
       "three shares where ten were asked: the seven others at the next read, ten a side in all")
    paths, sky, stage = build("o-once", "24 16:58:00")
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "6")]), (ASK, at("24 17:02:00"), at("24 20:30:00"),
                                                                             [("0.6", "50")])]
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 17:05:00"))
    ok([o["fill"] for o in u.bought()] == [6 * ONE] and not u.hour["not:cash"],
       "a side of which five shares or more are bought is not bought again")
    u, sky, rc, os_ = scene("none", [(400, {"error": "no orders found to match with FAK order. FAK orders are partially "
                                            "filled or killed if no match is found."})] * 3, "24 17:05:00")
    ok([o["what"] for o in os_] == ["none"] * 3 + ["filled"] and [round(b["t"] - a["t"]) for a, b in zip(os_, os_[1:])] ==
       [1, 2, 5], "an order that met nothing sent again at the next read, then after 2 and 5 s")
    u, sky, rc, os_ = scene("venue", [(425, {"error": "service restarting"}), (503, {"error": "x", "code": "post_only_mode"})],
                            "24 17:40:00")
    holds = [x for _t, x, _s in sky.sent if "пауза" in x]
    ok([o["what"] for o in os_] == ["venue", "venue", "filled"] and len(holds) == 4 and all(
        REFUSED_S <= b["t"] - a["t"] <= REFUSED_S + LEDGER_S + 5 for a, b in zip(os_, os_[1:])) and all(
        s for _t, x, s in sky.sent if "пауза" in x) and HELD["VENUE"] in holds[0] and "снята" in holds[1],
       "the venue restarting or for resting orders alone: a hold of fifteen minutes each, told without a sound")
    four = [("london-%d-1" % i, "0.5", "50") for i in (4, 5, 6, 7)]
    u, sky, rc, os_ = scene("refused", [(400, {"error": "a new rule"})] * 3, "24 17:30:00", four)
    ok([o["what"] for o in os_] == ["refused"] * 3 + ["filled"] * 4 and os_[3]["t"] - os_[2]["t"] >= REFUSED_S and any(
        "a new rule" in x and HELD["REFUSED"] in x for _t, x, _s in sky.sent),
       "refused in three markets running: a hold of fifteen minutes, its words told, then all four bought")
    u, sky, rc, os_ = scene("market", [(400, {"error": "a new rule"})], "24 17:16:00", four[:1])
    ok([o["what"] for o in os_] == ["refused", "filled"] and os_[1]["t"] - os_[0]["t"] >= MARKET_REFUSED_S and not any(
        "пауза" in x for _t, x, _s in sky.sent), "refused in one market: that market waits, the unit does not")
    u, sky, rc, os_ = scene("auth", [(401, {"error": "Unauthorized/Invalid api key"})] * 3, "24 17:20:00")
    ok([o["what"] for o in os_] == ["auth"] * 3 + ["filled"] and any(HELD["AUTH"] in x for _t, x, _s in sky.sent) and
       os_[3]["t"] - os_[2]["t"] >= REFUSED_S, "the key refused three times running: a hold, ended by a read it answers")
    u, sky, rc, os_ = scene("over", ["over"], "24 17:20:00")
    ok(rc == 3 and u.stop_reason == ENDS["FAULT"] and len(sky.posted) == 1 and R.stop_record(u.paths)["reason"] == "FAULT",
       "a fill dearer than its order's own terms: a stop")
    u, sky, rc, os_ = scene("cash", [], "24 17:10:00", four, cash=int(8.1 * ONE))
    ok([(o["usd"], o["fill"]) for o in os_] == [(5 * ONE, 10 * ONE), (3040000, 6080000)] and u.hour["not:cash"] > 5 and
       sum("не хватает денег" in x for _t, x, _s in sky.sent) == 1 and not u.st.get("hold"),
       "a wallet of 8.10: ten shares, then what the rest buys with its fee, then nothing, told once a day")
    paths, sky, stage = build("o-view", "24 16:58:00")
    sky.script, sky.view = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])], ONE
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 17:05:00"))
    ok([(o["what"], round(o["t"] - at("24 17:00:02"))) for o in u.orders.values()] == [("cash", 0), ("filled", 60)],
       "the venue's view of the cash behind the chain: read again, and the side bought a minute on")
    u, sky, rc, os_ = scene("cents", [], "24 17:10:00", [(ASK, "0.06", "5"), ("london-4-1", "0.07", "400")])
    ok([(o["usd"], o["fill"] // 1000) for o in os_] == [(ONE, 5000), (ONE, 14285)] and os_[0]["cost"] == 300000 and
       rc == 0, "a dollar asked where ten shares cost less: five shares that stand, or a dollar's worth")
    paths, sky, stage = build("o-crash", "24 16:58:00")
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])]
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 16:59:00"))
    say, u.answer = u.answer, lambda *_a: 1 / 0
    try:
        u.run(until=at("24 17:01:00"))
    except ZeroDivisionError:
        pass
    u = stage.unit(paths, sky.clock, sky.sleep)
    ok([o["status"] for o in u.orders.values()] == ["sent"], "ended between an order and its answer: the order is on file")
    u.run(until=at("24 17:05:00"))
    ok([(o["status"], o["fill"]) for o in u.orders.values()] == [("filled", 10 * ONE)] and len(sky.posted) == 1 and say,
       "and the next start finds its shares, and buys no more")


def test_states(build, ok):
    """Each state that ends by itself begun and ended, each stop, and the two readings, over a purchase that waits."""
    def scene(name, t="24 16:58:00", ask=True, **kw):
        paths, sky, stage = build("s-" + name, t, **kw)
        sky.script = [(ASK, at("24 18:00:02"), at("24 20:30:00"), [("0.5", "50")])] if ask else []
        return paths, sky, stage.unit(paths, sky.clock, sky.sleep), stage

    def texts(sky, x):
        return [v for _t, v, _s in sky.sent if x in v]

    def held(u, sky, reason, end, buys=1):
        """The hold told once and lifted once; nothing bought in it."""
        ok(len(texts(sky, "пауза: " + HELD[reason])) == 1 and len(texts(sky, "пауза снята")) == 1 and not u.st.get("hold") and
           len(u.bought()) == buys and all(o["t"] >= at(end) for o in u.bought()), "a hold begun and ended: " + reason)
    p, sky, u, _s = scene("closed")
    sky.closed_only = True
    u.run(until=at("24 18:10:00"))
    ok(u.st["hold"]["reason"] == "CLOSED" and not u.bought(), "closed-only: held through its ask")
    sky.closed_only = False
    u.run(until=at("24 18:40:00"))
    held(u, sky, "CLOSED", "24 18:10:00")
    p, sky, u, _s = scene("clock")
    sky.skew = 30
    u.run(until=at("24 18:10:00"))
    sky.skew = 0
    u.run(until=at("24 18:40:00"))
    held(u, sky, "CLOCK", "24 18:10:00")
    p, sky, u, _s = scene("chain")
    u.run(until=at("24 17:00:00"))
    sky.dead_chain = True
    u.run(until=at("24 18:10:00"))
    sky.dead_chain = False
    u.run(until=at("24 18:20:00"))
    held(u, sky, "READ", "24 18:10:00")
    p, sky, u, _s = scene("unread")
    sky.dead_chain = True
    u.run(until=at("24 17:05:00"))
    sky.dead_chain = False
    sky.script = [(ASK, at("24 16:58:00"), at("24 20:30:00"), [("0.5", "50")])]
    st = _s.again(p)
    sky.dead_chain, u = True, st.unit(p, sky.clock, sky.sleep)
    u.run(until=at("24 17:09:00"))
    ok(not sky.posted and u.hour["wallet"] > 100 and not texts(sky, "не хватает денег"),
       "a wallet not read since the start: nothing bought, and not told as a wallet without money")
    p, sky, u, _s = scene("books")
    sky.down = [("clob", at("24 17:00:00"), at("24 18:10:00"), "HTTP 429")]
    u.run(until=at("24 17:30:00"))
    sky.press("Статус")
    u.run(until=at("24 18:05:00"))
    ok(len(texts(sky, "Пауза с ")) >= 1 and sky.t - u.read_t <= LEDGER_S + 1 and sky.t - u.eyes.fresh <= CENTRE_S + EYES_S,
       "held, it goes on reading the wallet, the reports and his commands")
    u.run(until=at("24 18:20:00"))
    held(u, sky, "READ", "24 18:10:00")
    ok(sum(x[1] == "clob" for x in sky.asked) < 900, "the venue's refusals waited out, a minute at most: %d requests" %
       sum(x[1] == "clob" for x in sky.asked))
    p, sky, u, _s = scene("disk")
    was, globals()["DISK_FLOOR"] = DISK_FLOOR, 1 << 60
    u.run(until=at("24 18:10:00"))
    n = len(sky.asked)
    globals()["DISK_FLOOR"] = was
    u.run(until=at("24 18:20:00"))
    held(u, sky, "DISK", "24 18:10:00")
    ok(n < 40, "without room it reads and writes nothing of the markets")
    p, sky, u, _s = scene("blind")
    sky.down = [(h, at("24 17:30:00"), at("24 18:20:00"), "HTTP 502") for h in ("awc", "tg")]
    u.run(until=at("24 18:30:00"))
    ok([o["t"] >= at("24 18:20:00") for o in u.bought()] == [True] and not texts(sky, "пауза"),
       "the weather centre silent: nothing bought until it is read again, and no hold")
    p, sky, u, _s = scene("gap")
    sky.down = [(h, at("24 17:00:00"), at("24 18:41:00"), "HTTP 502") for h in ("awc", "tg")]
    u.run(until=at("24 18:45:00"))
    ok([(o["ob"], o["t"] <= at("24 18:42:30")) for o in u.bought()] == [(at("24 18:20:00"), True)],
       "after a gap longer than a reply holds, nothing on the odds of before it: the histories first")
    p, sky, u, _s = scene("lag")
    sky.mine_s = 4500
    u.run(until=at("24 19:05:00"))
    ok(u.st["hold"]["reason"] == "UNCONFIRMED" and len(u.bought()) == 1 and not u.bought()[0].get("confirmed"),
       "shares not on chain an hour after: held")
    u.run(until=at("24 19:20:00"))
    ok(not u.st.get("hold") and u.bought()[0].get("confirmed") and len(sky.posted) == 1, "and lifted once they are")
    p, sky, u, st = scene("geo")
    sky.blocked = True
    ok(u.run(until=at("24 18:10:00")) == 3 and R.stop_record(p)["reason"] == "GEO" and texts(sky, ENDS["GEO"]) and
       not sky.posted, "a geoblock read of blocked: a stop before any order")
    ok(mode_serve(p, st, sky.clock, sky.sleep) == 3, "and the next start refused at once")
    p, sky, u, st = scene("button")
    u.run(until=at("24 18:05:00"))
    sky.press("Стоп")
    rc = u.run(until=at("24 18:10:00"))
    rec = R.stop_record(p)
    ok(rc == 3 and (rec["reason"], rec["resting"]) == ("Стоп", 0) and sky.t < at("24 18:05:30") and texts(sky, "остановлен") and
       "Ждут расчёта: 1" in texts(sky, "остановлен")[0], "«Стоп»: within the poll's seconds, what waits named")
    sky.press("Стоп")                    # pressed twice
    n = len(sky.sent)
    ok(mode_serve(p, st, sky.clock, sky.sleep) == 3 and len(sky.sent) == n, "a start under its record: exit 3, not a word")
    ok(clear_stop(p, u.tg) == 0 and R.stop_record(p) is None and os.listdir(p.stops) == ["1-stop.json"], "the stop cleared")
    u = st.unit(p, sky.clock, sky.sleep)
    ok(u.run(until=at("25 12:10:00")) == 0 and [o["value"] for o in u.bought()] == ["1"] and not u.stop_reason,
       "and the button that made it is not read again; the purchase held to its end")
    p, sky, u, _s = scene("term")
    u.run(until=at("24 17:00:00"))
    TERM[0] = True
    ok(u.run(until=at("24 18:10:00")) == 0 and texts(sky, "выключен на хосте"), "systemd's stop: told, exit 0")
    TERM[0] = False
    p, sky, u, _s = scene("mute")
    sky.tg_down = True
    ok(u.run(until=at("24 18:10:00")) == 0 and len(u.bought()) == 1 and not sky.sent, "Telegram silent: it trades on")
    p, sky, u, _s = scene("spin")
    n = [0]

    def raising():
        n[0] += 1
        assert n[0] < 99, "SELFTEST FAIL: a state met at every turn spins the loop"
        raise Wait("READ")
    u.turn = raising
    u.run(until=sky.t + 10)
    ok(n[0] == 10, "a state met at every turn: a turn a second all the same")
    p, sky, u, _s = scene("fee")
    sky.fee = 0.05
    ok(u.run(until=at("24 18:10:00")) == 0 and not sky.posted, "a market above the fee the rule was measured under: none")
    p, sky, u, _s = scene("unpaid")
    sky.redeems, globals()["BOOK_S"] = False, 5.0
    u.run(until=at("27 05:00:00"))
    globals()["BOOK_S"] = 1.0
    told = [(R.utc(t)[:13], s) for t, x, s in sky.sent if "Auto redeem" in x]
    ok(told == [("2026-12-26T04", False), ("2026-12-27T04", False)] and u.money()["unpaid"] == 10 * ONE and
       "ещё не зачислено: 10,00 $" in u.status_text(), "a won position unpaid a day: a reminder a morning, with a sound")
    p, sky, u, _s = scene("key")
    R.write_atomic(p.account, json.dumps(dict(R.load_json(p.account), valid_until=int(sky.t) + 9 * 86400 + 3600)).encode())
    u.run(until=at("24 18:10:00"))
    ok(len(texts(sky, "кончается через 9 дн")) == 1, "the key's last days told once a day")


def past(n, price, value, day0=datetime.date(2026, 12, 1), buys=5, size=10, odd=0, name="p"):
    """A record of n dates, `buys` settled purchases each, bought at `price`, the last `odd` of a date's at the other
    value: the lines of orders.jsonl."""
    rows = []
    for k in range(n):
        d = day0 + datetime.timedelta(k)
        for j in range(buys):
            v = value if j < buys - odd else {"1": "0", "0": "1"}[value]
            rows.append({"coid": "%s%d-%d" % (name, k, j), "kind": "rule", "e": 100 + k, "i": j, "o": 0, "s": "EGLC", "f": False,
                         "lo": j, "hi": j, "day": d.isoformat(), "slug": "x", "tok": "1", "cid": "c", "rate": "0.01",
                         "limit": price, "px": price, "usd": price * size, "fill": size * ONE, "cost": price * size, "t": 1.0, "what":
                         "filled", "status": "filled", "confirmed": True, "value": v, "settled": 2.0, "paid": True})
    return rows


def test_reading(build, ok):
    """The loss limit and the reading by days, over records whose arithmetic is done by hand."""
    def scene(name, rows, t="24 16:58:00"):
        paths, sky, stage = build("r-" + name, t)
        with open(paths.orders, "w", encoding="utf-8") as fh:
            fh.write("".join(json.dumps(x) + "\n" for x in rows))
        return paths, sky, stage.unit(paths, sky.clock, sky.sleep)
    #   ten shares at 0.40 that lose cost 4.024 with the fee: five of them 20.12, four and one that wins 10.12
    p, sky, u = scene("loss", past(1, 400000, "0"))
    ok(u.run(until=at("24 17:10:00")) == 3 and R.stop_record(p)["reason"] == "LOSS" and u.money()["lost"] == Fr(20120000) and
       "предел убытка" in sky.sent[-1][1], "the settled loss of 20.12 at the limit of 20: a stop")
    p, sky, u = scene("near", past(1, 400000, "0", odd=1))
    ok(u.run(until=at("24 17:10:00")) == 0 and u.money()["lost"] == Fr(10120000), "10.12 is not")
    rows = past(14, 600000, "1") + past(1, 600000, "1", datetime.date(2026, 12, 15), buys=4, name="q")
    for k in range(14):                  # the dates' means apart, or their t is not defined
        rows[5 * k].update(cost=6000000 + 10000 * k)
    p, sky, u = scene("earn", rows)
    us = u.units()
    ok(len(us) == 14 and us[0][1] == (Fr(50) - 30 - Fr(5 * 24, 1000)) / 50, "a unit's mean, by hand: 0.3976 a share")
    ok(u.run(until=at("24 17:10:00")) == 0 and u.st["reading"]["verdict"] == "EARN" and u.st["reading"]["n"] == 14 and
       sum("проверка после 14 дней: EARN" in x for _t, x, _s in sky.sent) == 1, "fourteen dates earning: told once")
    u.orders.update((x["coid"], x) for x in past(8, 600000, "0", datetime.date(2026, 12, 15), name="z"))
    u.check()
    ok(sum("проверка после" in x for _t, x, _s in sky.sent) == 1 and u.st["reading"]["n"] == 14,
       "and a reading that answered is final, whatever the next dates bring")
    rows = [dict(x, cost=x["cost"] + 1000 * (x["e"] - 100)) for x in past(14, 100000, "0", buys=5, size=2)]
    p, sky, u = scene("noearn", rows)
    ok(u.money()["lost"] < 20 * ONE and u.run(until=at("24 17:10:00")) == 3 and R.stop_record(p)["reason"] == "NO EARN",
       "fourteen dates losing under the loss limit: NO EARN, a stop")
    rows = past(14, 500000, "1", odd=2)
    for k in range(14):
        rows[5 * k].update(value="01"[k % 2])
    p, sky, u = scene("open", rows)
    ok(u.run(until=at("24 17:10:00")) == 0 and u.st["reading"]["verdict"] == "UNDECIDABLE" and u.st["reading"]["n"] == 14 and
       any("решения пока нет" in x for _t, x, _s in sky.sent), "fourteen dates apart: no answer, told, and it goes on")
    rows = past(3, 600000, "1", buys=3)
    p, sky, u = scene("pool", rows)
    ok([d for d, _y in u.units()] == ["2026-12-02"], "dates pooled until they hold five purchases, a rest left waiting")
    u.orders["p0-0"].update(kind="prove", value="0")
    ok(u.units() == [("2026-12-02", Fr(3976, 10000))], "a prove's purchase in no unit")
    u.orders["p0-0"].update(kind="rule", value="1")
    u.orders["p1-0"].pop("value")
    ok(u.units() == [], "and none counted past a purchase not settled")
    u.orders["p1-0"]["value"] = "1/2"
    ok(u.units() == [("2026-12-02", Fr(3976, 10000))] and back_of(u.orders["p1-0"]) == 5 * ONE,
       "a market answered half to each side: five shares back of ten, counted in no unit")
    p, sky, u = scene("days", past(2, 600000, "1", datetime.date(2026, 12, 23)), "24 07:59:59")
    ok(u.units() == [] and day_over("2026-12-23") == at("24 08:00:00"), "a date is not over while its last station's is not")
    sky.t += 1
    ok([d for d, _y in u.units()] == ["2026-12-23"], "and is with it: Los Angeles's midnight")


def test_prove(build, ok):
    """G-PROVE with the Boss's button and without; G-READY's refusals; what a prove leaves to the unit."""
    def scene(name, t="24 16:30:00", **kw):
        paths, sky, stage = build("p-" + name, t, **kw)
        sky.script = [("london-4-1", at("24 15:00:00"), at("24 20:30:00"), [("0.45", "50")])]
        sky.bids = {"london-4-1": ["0.43"]}
        return paths, sky, stage
    p, sky, stage = scene("ready")
    ok(mode_ready(p, stage) == 4 and not sky.posted, "two events where ten are asked: G-READY FAIL")
    globals()["EVENTS_MIN"] = 2          # the stand-in's world has two
    p, sky, stage = scene("good")
    os.remove(p.state)
    sky.press("Стоп")                    # one from before this run
    sky.on_send = [("проверка кнопки", "Стоп")]
    n = mode_prove(p, stage, sky.clock, sky.sleep, drill_wait=600)
    rec = R.load_json(p.var + "/prove-1.json")
    ok(n == 0 and all(rec[g] for g in GATES) and rec["pass"], "G-PROVE PASS: %s" % {g: rec.get(g) for g in GATES})
    ok([x[2] for x in sky.posted] == ["GTC", "FAK", "FAK"] and sky.posted[1][3:] == (ONE, 100 * ONE) and
       (rec["buy"]["usd"], rec["buy"]["fill"]) == (2250000, 5 * ONE), "a post-only round trip, a dollar at one cent, five "
       "shares at 0.45")
    ok(rec["buy"]["fee"] == 12375 and rec["eyes"]["odds"] == rec["eyes"]["window"] == 1 and rec["drill_s"] >= 180,
       "its fee on chain, the reports in force as the drill ends")
    st, stop = R.load_json(p.state), R.stop_record(p)
    ok(stop["reason"] == "drill" and st["b0"] == 60 * ONE and R.proved(p, code_sha()) and not R.proved(p, "another"),
       "its record, its stop and this code alone proved")
    stage.tg = R.Tg(sky.telegram, "123456789:" + "A" * 35, sky.chat)
    clear_stop(p, stage.tg)
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])]
    stage = stage.again(p)
    u = stage.unit(p, sky.clock, sky.sleep)
    ok(u.run(until=at("25 12:10:00")) == 0 and len(u.bought()) == 1 and len(u.bought("prove")) == 1 and
       u.tally()["n"] == 1 and u.units() == [] and u.money()["lost"] == sum(
           paid_for(o) - back_of(o) for o in u.orders.values() if o.get("fill")),
       "the unit after it: the prove's purchase settled, in the loss limit's money and in no unit of the reading")
    p, sky, stage = scene("mute")
    os.remove(p.state)
    sky.press("Стоп")
    n = mode_prove(p, stage, sky.clock, sky.sleep, drill_wait=400)
    rec = R.load_json(p.var + "/prove-1.json")
    ok(n == 4 and rec["G-EYES"] and not rec.get("G-STOP") and R.stop_record(p)["reason"] == "prove" and
       not R.proved(p, code_sha()), "no button: G-STOP FAIL, a stop record, nothing proved")
    p, sky, stage = scene("poor", cash=19 * ONE)
    sky.redeems, sky.max_ = False, False
    ok(mode_ready(p, stage) == 4 and not sky.posted, "19 on the wallet and an allowance not the maximum: G-READY FAIL")


def test_owner(root, k, a, ok):
    """The Boss's part at a real terminal - his entries hidden, his chat, his one signature - run again, kept; then the
    revocation. The child runs under `owner`'s own policy but for its loopback hosts."""
    owner = a.Account.create()
    paths = test_paths(root + "/owner")
    HOOK_PATHS[0] = paths
    mode_key(paths)
    key_hex = L.load_session_key(paths)
    session = a.Account.from_key(key_hex).address
    wallet = a.W.derive_beacon_deposit_wallet_address(owner.address, a.PRODUCTION._config.wallet_derivation)
    token, rkey, other = "123456789:" + "B" * 35, "rk-0123456789abcdef", "0x" + "34" * 20
    page = "https://x.test/l1-sign.html"

    def sign(text):
        f = dict(p.split("=", 1) for p in re.findall(r"https://x\.test/l1-sign\.html#(\S+)", text)[-1].split("&"))
        call = a.C.authorize_session_signer_call(wallet_address=f["w"], session_signer=f["k"], valid_until=int(f["u"])) if \
            f["op"] == "authorize" else a.C.revoke_session_signer_call(wallet_address=f["w"], session_signer=f["k"])
        td = a.build_deposit_wallet_typed_data(wallet=f["w"], calls=[call], nonce=f["n"], deadline=f["d"], chain_id=L.CHAIN_ID)
        return "0x" + owner.sign_message(a.encode_typed_data(full_message=td)).signature.hex().removeprefix("0x")

    class Bot:
        def __init__(self, tok):
            self.ok = tok == token

        def call(self, method, **_kw):
            if not self.ok:
                raise R.TgError("401")
            return {"username": "wx2_test_bot"} if method == "getMe" else [
                {"message": {"text": "/start", "chat": {"type": "private", "id": 777003}}}]

    def stand(authorized):
        srv = T.fake_server({"relayer": T._relayer(a), "clob": None})
        sky = Sky(0, session, wallet)
        srv.st.update(owner=owner.address, wallet=wallet, relayer_key=rkey, nonce=7, authorized=set(authorized), polls={},
                      batches=[], allowances={})

        def clob(*args):
            sky.deaf = session.lower() not in srv.st["authorized"]
            return sky.h_clob(*args)
        srv.st["handlers"]["clob"] = clob
        relay, late = srv.st["handlers"]["relayer"], [not authorized]

        def relayer(st, method, path, q, body, h):
            if h.get("RELAYER_API_KEY") not in (None, rkey):
                return 401, {"error": "invalid api key"}
            if method == "POST" and late[0]:
                late[0] = False
                return 400, {"error": "deadline too soon"}
            return relay(st, method, path, q, body, h)
        srv.st["handlers"]["relayer"] = relayer
        return srv, T.test_env(a, "http://127.0.0.1:%d" % srv.server_address[1])

    def child():
        tty = A.Tty()
        _srv, env = stand(())
        rc1 = mode_owner(paths, tty, Bot, a, env, page, gap=0)
        rc2 = mode_owner(paths, tty, Bot, a, env, page, gap=0)
        out("CHILD %d %d" % (rc1, rc2))
        return rc1 or rc2
    rc, screen, log, left = T.on_terminal(child, [
        ("1/3", "not a token"), ("1/3", token), ("2/3", "another-relayer-key-1"), ("Адрес подписанта", owner.address),
        ("нажмите Enter", ""), ("2/3", rkey), ("Адрес подписанта", other), ("нажмите Enter", ""), ("2/3", rkey),
        ("Адрес подписанта", owner.address), ("нажмите Enter", ""), ("Подпись из MetaMask", sign), ("Подпись из MetaMask", sign)],
        timeout=120)
    sys.stdout.write(log)
    ok(rc == 0 and not left and "CHILD 0 0" in log and "PASS: kept" in log and screen.count("l1-sign.html#") == 2,
       "the Boss's part at a real terminal: a wrong token, another relayer key and another address refused and asked again, a "
       "signature too late given another link, a second run asks nothing")
    ok(not any(x in log or x in screen for x in (token, rkey, key_hex)) and not re.search(r"0x[0-9a-fA-F]{40}", log) and
       "777003" not in log + screen, "nothing typed hidden shown; no address, key or chat in the log")
    acct = R.load_json(paths.account)
    ok(acct["wallet"] == wallet.lower() and acct["authorized_at"] and all(R.private_file_ok(x) for x in (
        paths.key, paths.token, paths.chat)) and not os.path.exists(paths.relayer),
       "the account's record; each credential 0600, root's, the relayer key kept no longer than his signature")
    _srv, env = stand((session.lower(),))
    ok(mode_revoke(paths, T.FakeTty([rkey, other, rkey, owner.address, lambda said: sign("\n".join(said))]), a, env, page,
                   gap=0) == 0 and R.load_json(paths.account)["revoked_at"] and not os.path.exists(paths.relayer),
       "the revocation: another owner's address asked again, one signature, the key read refused, the relayer key gone")
    try:
        account_of(paths)
        ok(False, "a revoked account")
    except AssertionError as exc:
        ok("BLOCKED" in str(exc), "and no mode opens the account after it")


def test_pure(ok):
    """The dollars, the names, the guards and the gates, by hand."""
    ok([order_of(Fr(c), p, a, n * ONE, Fr(1, 100), tick) for c, p, a, n, tick in (
        ("7.12", 720000, 700000, 60, "0.01"), ("0.5", 90000, 50000, 60, "0.01"), ("9.5", 950000, 950000, 6, "0.01"),
        ("3", 300000, 300000, 1, "0.01"), ("2.755", 551000, 551000, 60, "0.001"), ("4.5", 900000, 900000, 4, "0.01"),
        ("2", 540000, 200000, 60, "0.01"), ("0.3", 700000, 60000, 60, "0.01"))] == [
            (7120000, 720000), (ONE, 90000), (5940000, 950000), None, (2760000, 551000), None, (2 * ONE, 400000), (ONE, 200000)],
       "an order's dollars and price: the cost, a dollar, the wallet, whole cents, five shares at the price")
    o = {"cost": 7120000, "fill": 10 * ONE, "usd": 7120000, "rate": "0.01", "value": "1/2"}
    ok(fee_of(o) == Fr(712, 1000) * Fr(288, 1000) * 100000 and paid_for({"usd": 5 * ONE, "rate": "0.01", "status": "lost"}) ==
       5050000 and back_of(o) == 5 * ONE, "a fee, an order of no known end at its most, a half")
    ok([name_of({"s": "KLGA", "day": "2026-12-24", "f": f, "lo": a, "hi": b, "o": o}) for f, a, b, o in (
        (True, 34, 35, 0), (False, None, -5, 1), (True, 44, None, 0))] == [
            "Нью-Йорк 24.12, минимум 34…35°F — «да»", "Нью-Йорк 24.12, минимум −5°C или ниже — «нет»",
            "Нью-Йорк 24.12, минимум 44°F или выше — «да»"], "a purchase's name")
    ok(set(CITY) == set(W.STATIONS), "a city's name for each of WX1's stations")
    ok(is_v2(str(2 << 248 | 1)) and not is_v2(str((2 << 248) + (1 << 60))) and not is_v2("x"), "a Protocol V2 id")
    p = Paths("/tmp/wx2-selftest-x/etc", "/tmp/wx2-selftest-x/var")

    def no(mode, event, *args):
        return M.policy(mode, event, args, p) is not None
    look, six = "socket.getaddrinfo", socket.AF_INET6
    ok([no(*x) for x in (
        ("serve", look, "clob.polymarket.com", 443, socket.AF_INET), ("serve", look, "example.com", 443, socket.AF_INET),
        ("serve", look, "clob.polymarket.com", 443, six), ("clear-stop", look, "clob.polymarket.com", 443, socket.AF_INET),
        ("status", look, "api.telegram.org", 443, socket.AF_INET), ("env", "socket.__new__", None, six),
        ("serve", "subprocess.Popen", "/usr/bin/file"), ("serve", "subprocess.Popen", "/bin/sh"),
        ("live", "subprocess.Popen", "systemctl"), ("serve", "open", p.key, "r", 0), ("status", "open", p.key, "r", 0),
        ("live", "open", p.key, "r", 0), ("serve", "open", p.orders, "a", 0), ("status", "open", p.orders, "w", 0),
        ("serve", "open", p.key, "w", 0), ("key", "open", p.key, "w", 0), ("serve", "open", "/etc/passwd", "w", 0),
        ("serve", "open", "/etc/kalshi-bot/ed25519.key", "r", 0), ("serve", "open", "/var/lib/wx1-paper/state.json", "r", 0),
        ("serve", "os.listdir", "/var/lib/gf1-bot"), ("serve", "os.remove", "/root/x"), ("serve", "open", os.devnull, "w", 0),
        ("serve", "socket.connect", None, ("203.0.113.1", 443)))] == [
            False, True, True, True, True, True, False, True, False, False, True, True, False, True, True, False, True, True, True,
            True, True, False, True], "the hook's yes and no")
    was = FROZEN["k2"]
    FROZEN["k2"] = (was[0], "0" * 64)
    try:
        load_frozen("k2", ["day_text"], {})
        ok(False, "another file")
    except AssertionError as exc:
        ok("BLOCKED" in str(exc), "a frozen file at another hash: BLOCKED")
    finally:
        FROZEN["k2"] = was
    ev = [{"k": "start", "code_sha256": code_sha()}, {"k": "result"}]
    facts = [{"r": 1.0 * n, "d": 0.4} for n in range(300)]
    good = live_checks({"ActiveState": "active", "SubState": "running"}, None, ev, facts, 600)[0]
    bad = [live_checks(*x)[0] for x in (
        ({"ActiveState": "failed"}, None, ev, facts, 600), ({"ActiveState": "active", "SubState": "running"}, {}, ev, facts, 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev * 2, facts, 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev, facts[:100], 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev + [{"k": "hold"}], facts, 600))]
    ok(all(good.values()) and [sum(b.values()) for b in bad] == [4] * 5, "G-LIVE and each of its five refused")
    ok(len(wheel_set()) == 35 and requirements().count("\n") == 34 and "polymarket-client==0.24.0" in requirements(),
       "35 wheels, 34 requirements")


def main_test():
    """What `selftest` runs; the count of its checks."""
    global T
    import http.server
    import threading
    import urllib.parse
    T = load_frozen("acc", ACC_NAMES + T_NAMES, {
        "asyncio": asyncio, "base64": base64, "datetime": datetime, "decimal": decimal, "getpass": getpass, "hashlib": hashlib,
        "json": json, "os": os, "re": re, "socket": socket, "ssl": ssl, "sys": sys, "time": time, "types": types, "D": D,
        "SDK_VERSION": SDK_VERSION, "UA": UA, "out": out, "gai4": L.gai4, "GuardError": GuardError, "RESOLVED": RESOLVED,
        "COUNTS": COUNTS, "json_of": L.json_of, "threading": threading, "urllib": urllib, "http": http, "SESSION_KEY_FILE": "",
        "RELAYER_FILE": "", "ACCOUNT_FILE": ""})
    T._Fake.disable_nagle_algorithm = True
    n, slow = [0], os.environ.get("WX2_TESTS", "")

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1
    keep = {x: globals()[x] for x in ("BOOK_S", "DISK_FLOOR", "EVENTS_MIN")}
    root = "%s/wx2-selftest-%d" % (os.environ.get("TMPDIR", "/tmp"), os.getpid())
    os.makedirs(root)
    globals()["DISK_FLOOR"] = 0

    def under(mode, fn):
        """A mode's function under that mode's own policy (CANON PART VI, its seventh rule)."""
        def call(*args, **kw):
            was, MODE[0] = MODE[0], mode
            try:
                return fn(*args, **kw)
            finally:
                MODE[0] = was
        return call
    own = {"mode_serve": "serve", "mode_ready": "ready", "mode_prove": "prove", "clear_stop": "clear-stop", "mode_owner":
           "owner", "mode_revoke": "revoke", "mode_key": "key", "mode_status": "status"}
    keep.update({x: globals()[x] for x in own})
    globals().update({x: under(m, globals()[x]) for x, m in own.items()})
    run, Unit.run = Unit.run, under("serve", Unit.run)
    try:
        a = A.client()
        RESOLVED.add("127.0.0.1")        # a literal, which no lookup names
        test_owner(root, None, a, ok)
        k, model = client(), W.Model(os.path.join(HERE, W.MODEL[0]), W.MODEL[1])
        key_hex, wallet = "0x" + "4f" * 32, a.to_checksum_address("0x" + "ab" * 20)
        session, opened = k.Account.from_key(key_hex).address, []

        def build(name, t, **kw):
            while opened:                # a scene ends as the next begins: its server, its client, its loop
                srv, stage = opened.pop()
                srv.shutdown()
                srv.server_close()
                if not stage.loop.is_closed():
                    stage.close()
            paths, sky = test_paths(root + "/" + name), Sky(at(t), session, wallet, **kw)
            srv = T.fake_server({x: lambda *v, x=x: getattr(sky, "h_" + x)(*v) for x in ("clob", "relayer", "rpc", "geo")})
            acct = {"owner": "0x" + "12" * 20, "wallet": wallet, "session_key": session.lower(), "authorized_at": 1,
                    "valid_until": int(sky.t) + 180 * 86400}
            R.write_atomic(paths.account, json.dumps(acct).encode())
            R.write_atomic(paths.state, json.dumps({"v": 1, "start_ts": int(sky.t)}).encode())
            HOOK_PATHS[0] = paths
            opened.append((srv, Stage(paths, sky, k, key_hex, acct, "http://127.0.0.1:%d" % srv.server_address[1], model)))
            return paths, sky, opened[-1][1]
        test_pure(ok)
        for name, fn in (("day", test_day), ("orders", test_orders), ("states", test_states), ("reading", test_reading),
                         ("prove", test_prove)):
            if not slow or name in slow:
                globals()["BOOK_S"] = 5.0 if name == "day" else 1.0
                t0 = time.time()
                fn(build, ok)
                out("SELFTEST %s: %d checks so far, %.1f s" % (name, n[0], time.time() - t0))
    finally:
        globals().update(keep)
        Unit.run = run
        MODE[0] = None                   # the tree is this run's own: no hook over its removal
        __import__("shutil").rmtree(root, ignore_errors=True)
    return n[0]


def mode_selftest():
    n = main_test()
    out("SELFTEST PASS: %d checks; %s" % (n, R.peak_line()))
    return 0


MODES = {"serve": mode_serve, "host": mode_host, "wheels": mode_wheels, "requirements": mode_requirements, "env": mode_env,
         "key": lambda: at_home() or mode_key(), "owner": mode_owner, "revoke": mode_revoke, "ready": mode_ready,
         "prove": mode_prove, "clear-stop": lambda: at_home() or clear_stop(), "status": mode_status, "unit": mode_unit,
         "live": mode_live, "selftest": mode_selftest}
WITH_ONE = ("unit", "live")               # the modes that take a word


def main(argv):
    if not argv or argv[0] not in MODES or len(argv) != 1 + (argv[0] in WITH_ONE):
        sys.stderr.write("usage: wx2-bot.py %s\n" % " | ".join(m + (" WORD" if m in WITH_ONE else "") for m in MODES))
        return 2
    os.umask(0o077)
    MODE[0] = argv[0]
    return MODES[argv[0]](*argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
