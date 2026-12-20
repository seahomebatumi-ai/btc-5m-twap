#!/usr/bin/env python3
"""KM1's unit - resting bids for the favourite at its best bid in [0.80, 0.95) within the day before a market's end,
held to settlement, live at 0.10 contract on Kalshi from subaccount 1, from the Kalshi host in Stockholm (CANON PART II,
the K track; KM0, TZ-62; TZ-64).

The key Kalshi reads was born on this host (TZ-63): /etc/kalshi-bot/km1 holds its private half, which no mode prints,
and its Key ID; Kalshi restricts it to subaccount 1, where it reads and trades alone - it cannot transfer, make
subaccounts or manage keys. Subaccount 1 holds what the Boss entrusts to KM1, and this unit never lets its money out
and not back - its fills' cost and fees less its settlements' revenue, the venue's own records - with every order of its
that may yet fill counted at its most, pass the smaller of LIMIT and subaccount 1's cash at its start, so that it cannot
lose more even were every resting bid to fill and every position to lose at once.

    serve          the unit, as systemd runs it: every SCAN_S Kalshi's markets ending within LOOKAHEAD_S, page by
                   page; of each series and day of a market's end - a key - one market in its last day, the first of
                   its candidates by rank whose book holds the favourite's best bid in [LO, HI) with others' orders
                   behind it; there one post-only bid of SIZE contract at that best bid, its expiry the end of the
                   market's window, under the ceiling. Every BOOK_S each resting bid's book is read again: a bid off the
                   best bid of others' orders is cancelled and placed again there, one whose market no longer qualifies
                   is cancelled. Every LEDGER_S the venue's fills, settlements, positions, resting orders and the cash
                   of subaccount 1, each fill known by the venue's record of its order and the subaccount's positions
                   read again until they agree; positions settled, grouped into KM1's units, and KM1's reading at every
                   CHECK_EVERY units; reports and the one command that acts, «Стоп», in the Boss's pinned Telegram
                   chat. A state that ends by itself holds it and never stops it (TZ-77): its money and the venue's
                   cash apart at RECON_STRIKES reads, since the last that reconciled, with neither the venue's records
                   nor the cash moved since the read before; the venue's records apart for PENDING_MAX_S with no lag
                   of Kalshi's to explain them, for LAG_MAX_S with one; its account unread for PENDING_MAX_S; its key
                   refused; the host's clock; the room on `/` under DISK_FLOOR - every resting order of subaccount 1
                   cancelled, none placed, until a whole read of the account agrees, reconciles and finds the clock and
                   the room held. An order gone from the resting orders whose record Kalshi does not list is closed by
                   its fills where they fill it whole, and waits otherwise, its key taking no bid and its money counted
                   at its most: it holds and stops nothing. It stops - every resting order of subaccount 1
                   cancelled and read gone, a stop record that holds across restarts and boots, exit 3 - on «Стоп», on
                   its realized loss reaching its stop, on KM1 reading NO EARN, on a fill, settlement or resting
                   order not its own and on a fill of its that took liquidity. systemd's SIGTERM is read
                   at the next safe point: every resting order of subaccount 1 cancelled and read gone, no stop record,
                   exit 0; an unexpected error cancels them before it is raised. The location attestation's end is
                   this key's read of it, or the attestation's reader's record where Kalshi refuses this key the read
                   (TZ-71). The orders that can matter no more leave its memory; orders.jsonl keeps every line.
                   Its messages (TZ-72): its results three times a day, at DIGEST_HOURS UTC, without sound - the cash
                   of subaccount 1 as its reconciliation last read it, the positions held at their cost, the settled
                   since the last digest and since its start, the sum at risk and the reading; the attestation's
                   reminders a day and three hours before its end - never in the Boss's night in Batumi, but before
                   it - and at the cut-off, and its renewal once read, each with a sound; with a sound as before, its
                   start, its stop and the reading at every CHECK_EVERY units - but no sound in his night, and none at
                   a hold or its end (TZ-77); «Статус» and «Сделки», the trades themselves (TZ-77), on the Boss's ask.
                   No message reads the venue but «Сделки», the markets' names, once.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    find-chat      the bot's chat pinned: the one private chat that sent /start in its last day of updates
    ready          G-READY: the account and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts - the reads, Telegram, one scan placing at
                   most PROVE_ORDERS bids through the unit's own order path, each read resting; a post-only bid priced
                   at the favourite's ask refused by the venue; one bid cancelled by its id and read gone, its record
                   final; then the unit's own loop with the bids resting, and the stop's drill: the Boss's «Стоп»,
                   every resting order of subaccount 1 cancelled, the stop record written; then every order's record
                   final, the fills confirmed and the cash reconciled. Its record is prove-N.json; exit 4 on FAIL
    reprove        G-REPROVE (TZ-71): this code proved over KM1's own state before it serves it - Q1 to Q6 read; one
                   scan placing at most PROVE_ORDERS bids through the unit's own order path, each read resting; a
                   post-only bid at the favourite's ask refused; one bid cancelled by its id and read gone; the unit's
                   own stop, every resting order of subaccount 1 cancelled and read gone, its stop record written;
                   then every order's record final, the fills confirmed and the cash reconciled, at most
                   REPROVE_READS reads. Its record is prove-N.json; exit 4 on FAIL
    clear-stop    the stop record moved into the stop history, the chat's pending commands consumed: the one way
                   the unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it: its file, its state, its exits
    selftest       every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi
                   and Telegram, every flow under its own mode's audit policy

Ed25519 and Kalshi's client are TZ-58's, the test's capital and reading K0's, and K2's rules K2's - a market's end,
window and key, its series and the attestation, the fee, the fills and settlements, the ledger, the reconciliation,
the positions, the units and the reading at every 100th unit, Telegram and the records: each taken by name from its
frozen file beside this one, by that file's SHA-256 - nothing else of any of them runs (load_frozen). IPv4 alone:
every lookup asks AF_INET, every socket is AF_INET, the audit hook refusing any other. Every read of the account and
every cancel names subaccount 1 (map section 7 item 224). No mode prints the private key, the bot's token, an
address, the chat's id, or more of the Key ID or an order's id than its first eight characters.

Written for CryptoTZ/TZ-64-km1-unit.md; its second version for CryptoTZ/TZ-71-km1-v2.md - the reconciliation's lag,
the hold, the scan's memory, the orders' memory, the attestation's reader and the reprove; its third for
CryptoTZ/TZ-72-km1-v3.md - its messages alone, its rule, money, stops, reading and requests unchanged; its fourth for
CryptoTZ/TZ-77-km1-v4.md - a state that ends by itself a hold and never a stop, its rule, size, money and reading
unchanged. The TZ is the specification.
"""

import ast
import base64
import builtins
import collections
import contextlib
import datetime
import decimal
import email.utils
import hashlib
import http.client
import io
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
import tracemalloc
import types
import urllib.parse
from decimal import Decimal as D
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("km1-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "km1-bot.py"

# ---- where it lives -----------------------------------------------------------------------------------------------

SVC = "/root/km1-bot-svc"                # this file and the three frozen files it takes rules from
ETC = "/etc/kalshi-bot/km1"              # KM1's key, its Key ID, its bot's token and the pinned chat
VAR = "/var/lib/km1-bot"                 # the unit's state, orders, journal, prove records and stop
UNIT = "km1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
K2_ETC = ("/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/ed25519.pub", "/etc/kalshi-bot/key-id",
          "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id")   # K2's key and bot: never opened here
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/l1-bot", "/etc/l1-bot",
             "/var/lib/adv3-bot", "/etc/adv3-bot", "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot",
             "/root/k2-bot-svc")
ATTEST_FILE = "/var/lib/kalshi-attest/attest.json"   # the attestation's reader's record, read alone (TZ-71)

FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask",
              "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["C60", "ALPHA_INV", "dec60", "bet_log", "threshold", "reading"]
K2_NAMES = ["ATTESTED", "ATTEST_MARGIN_S", "CAPTURE_MARK", "CENTICENT", "CLOSE_GUARD_S", "Conn4", "HOST_KEY_DIR",
            "Journal", "KALSHI_HOST_KEY", "LATE_S", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "LOOKAHEAD_S",
            "Link", "PRIMARY", "SETTLE_LAG_S", "SHARD", "TAKER", "Tg", "TgError", "WINDOW_S", "append_order",
            "chat_commands", "check_reading", "day_end", "day_text", "disk_available", "ensure_dir", "event_part",
            "fee_model", "file_state", "fill_row", "first_label", "floors", "fr", "fx", "host_keys", "in_window",
            "iso_epoch", "key_of", "kh_checks", "ledger", "load_json", "market_end", "market_ok", "mem_available",
            "meminfo", "peak_line", "positions_of", "private_file_ok", "prove_paths", "proved", "read_chat",
            "read_text", "read_token", "recon_reading", "resolve4", "series_allowed", "series_of", "settle_row",
            "start_chats", "stop_record", "sub_cash", "units_of", "usd", "usd_signed", "utc",
            "write_atomic", "write_private", "write_stop", "x_of"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR, svc=SVC, attest=ATTEST_FILE):
        self.etc, self.var, self.svc, self.attest = etc, var, svc, attest
        self.key, self.pub, self.keyid = etc + "/ed25519.key", etc + "/ed25519.pub", etc + "/key-id"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.state = var + "/state.json"
        self.orders = var + "/orders.jsonl"
        self.series = var + "/series.json"
        self.stop = var + "/stop.json"
        self.stops = var + "/stops"
        self.journal = var + "/journal"


P = Paths()

# ---- the venues -----------------------------------------------------------------------------------------------------

UA = "btc-5m-twap-km1"
K_HOST = "external-api.kalshi.com"       # Kalshi's recommended production host (TZ-58 section 1.6)
K_PREFIX = "/trade-api/v2"
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second, beside K2's 10, of the Advanced tier's 30
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- KM1's terms: TZ-64 section 1 ----------------------------------------------------------------------------------

LO, HI = Fr(4, 5), Fr(19, 20)            # K0's band: a bid at a price p with 0.80 <= p < 0.95
SPREAD_MAX = Fr(1, 20)                   # the favourite's ask - 1 less the other side's best bid - within 0.05
SIZE, SIZE_TEXT = Fr(1, 10), "0.10"      # contracts a key
LIMIT = Fr(50)                           # USD: the ceiling is the smaller of it and subaccount 1's cash at the start
SUB = 1                                  # KM1's subaccount (TZ-63): every read of the account and every cancel name it
FEE_TYPES = ("quadratic",)               # KM0's series: a maker pays no fee on them (TZ-62)
PRE_LO = Fr(7, 10)                       # the listing's quotes choose the books read: a two-sided quote, one side's
                                         # bid at least 0.70 - the book alone prices a bid (map section 6)
MIN_REST_S = 30                          # a bid placed only where its window has this long left
SALT = "TZ-64-KM1"
BOOK_BATCH = 100                         # Kalshi's most tickers in one read of order books
OPEN = ("sent", "live", "gone", "unknown", "lost")   # an order whose final fill is not yet the venue's record
NOT_PLACED = ("crossed", "refused", "none")         # an order the venue did not take

# KM1's reading: Ville's inequality on two betting capitals over its units, K0's bet_log and reading through K2's
# check_reading - K2's constants, the same test
DELTA = Fr(1, 100)                       # NO EARN's null: at least one cent a contract
M_E, M_N = Fr(1, 2), (1 + DELTA) / 2     # x = (y + 1) / 2: EARN's null mean x at most 1/2, NO EARN's at least
D_E, D_N = Fr(1, 100), Fr(1, 100)        # the alternatives: +2 cents (EARN) and -1 cent (NO EARN) a contract
CAP_E, CAP_N = Fr(1, 2) / M_E, Fr(1, 2) / (1 - M_N)   # 1 and 100/99: every factor at least 1/2
CHECK_EVERY = 100                        # the reading is made at every 100th unit
OPEN_SHOWN = 10                          # the positions not yet settled a stop or «Статус» names, at most
TRADES_DONE, TRADES_OPEN, NAME_MAX = 15, 8, 80   # «Сделки» (TZ-77): the last settled and the last bought it names, and
                                         # the letters of a market's name
KEYBOARD = {"keyboard": [[{"text": "Стоп"}, {"text": "Статус"}, {"text": "Сделки"}]], "resize_keyboard": True,
            "is_persistent": True}       # K2's buttons and «Сделки»

# cadences and bounds
SCAN_S, BOOK_S, LEDGER_S, TG_POLL_S = 300, 5, 60, 5
ATTEST_S, HEALTH_S = 3600, 3600
DIGEST_HOURS = (6, 12, 18)               # the results digest at 06:00, 12:00 and 18:00 UTC, without sound (TZ-72)
REMIND_S, REMIND_LAST_S = 86400, 10800   # the attestation's reminders a day and three hours before it ends
BATUMI_S = 14400                         # the Boss's clock, Batumi's, UTC+4 the year round, beside UTC in a message
NIGHT_H, EVENING_H = (23, 8), 21         # a reminder ahead of the end never in Batumi's night, 23:00 to 08:00, but at
                                         # 21:00 in Batumi before it - earlier, never later
CASH_FRESH_S = 600                       # the cash a message shows read longer ago than this carries its instant
READS, READ_GAP_S = 30, 1.0              # the reads of an order, a fill and the cash after a write
LIST_GRACE_S = 30                        # an order younger than this missing from the resting orders is not yet gone
PENDING_MAX_S = 600                      # the venue's records apart this long, no lag of Kalshi's explaining them,
                                         # or its account unread this long, hold the unit (TZ-77)
LAG_MAX_S = 86400                        # apart by Kalshi's own lag - a fill, a settlement or an order's record not yet
                                         # listed - they hold it only after this long
RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
HOLD_MAX_S = 1800                        # a hold still standing after this long: the Boss told once more, no stop
ROOM_OVER, ROOM_WARN = 500000000, 1000000000   # bytes over DISK_FLOOR: a hold for the room ends at the first, and the
                                         # Boss is told once a day under the second
ATTEST_FRESH_S = 7200                    # the attestation's reader's record older than this is not read
PRUNE_LOST_S = 86400                     # a lost order leaves memory this long after its window's end
PRUNE_EMPTY_S = 3600                     # a final, empty one this long: the resting orders may list it late (TZ-77)
REPROVE_READS = 300                      # the reprove's reads of the ledger, BALANCE_GAP_S apart: Kalshi's settlement lag
SCAN_PAGES, PAGE_MARKETS, PAGE_BYTES = 144, 1000, 1947118   # the listing of 2026-11-30 (map section 6): its pages
SCAN_TEST_PAGES = 24                     # the self-test's pass: its candidates' share of memory, measured
SCAN_PEAK_BOUND = 96000000               # bytes: the scan's pass over SCAN_PAGES with every market a candidate
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
PROVE_ORDERS = 3                         # the prove's bids, each on a key of its own
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
DISK_FLOOR = 2147483648 + 100000000      # journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 96000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 230,208,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60

# ---- the audit hook: TZ-64 section 2 as a pure function, and the hook that applies it -----------------------------

IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST),
       "reprove": (K_HOST, TG_HOST), "find-chat": (TG_HOST,), "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove", "reprove")
WRITERS = {"serve": "var", "prove": "var", "reprove": "var", "clear-stop": "var", "find-chat": "chat"}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS


class GuardError(RuntimeError):
    pass


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def _under(p, root):
    return p == root or p.startswith(root + "/")


def _path(p):
    if isinstance(p, bytes):
        p = os.fsdecode(p)
    return os.path.abspath(p) if isinstance(p, str) else None


def _writing(wmode, flags):
    if isinstance(wmode, str):
        return bool(set(wmode) & set("wax+"))
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def _write_ok(mode, p, paths):
    if mode == "selftest":
        return _under(p, paths.var) or _under(p, paths.etc) or "/km1-selftest-" in p
    where = WRITERS.get(mode)
    if where == "var":
        return _under(p, paths.var)
    return where == "chat" and p in (paths.chat, paths.chat + ".new")


def _k2s(p):
    """Whether a path is K2's - its record, its code, or its key's and its bot's files. Pure."""
    return any(_under(p, r) for r in PROTECTED) or p in K2_ETC


def policy(mode, event, args, paths=None):
    """None where TZ-64 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    paths = paths or P
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in EXECS:
            return None
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if isinstance(addr, (str, bytes)) and mode in EXECS:
            return None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        return "a listing under another unit's tree" if p and _k2s(p) else None
    if event in CHANGE_EVENTS:
        paths_ = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths_ = paths_[:1]
        for p in paths_:
            if p is not None and not _write_ok(mode, p, paths):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        if _k2s(p):
            return "an open under another unit's tree or of K2's key"
        if p == paths.key and mode not in SIGNING + ("selftest",):
            return "the private key opened in mode %s" % mode
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if _writing(wmode, flags) and not _write_ok(mode, p, paths):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


HOOK_PATHS = [P]
sys.addaudithook(_audit)

# ---- small helpers -------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return sha256_bytes(fh.read())

# ---- the frozen files: TZ-58's Ed25519 and Kalshi's client, K0's capital and reading, K2's rules -------------------


def _bound_names(tree):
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


def free_names(tree):
    """The names a module's code reads and never binds, builtins aside. Pure."""
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return used - _bound_names(tree) - set(dir(builtins))


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source - its
    own lines, under its own name - after its bytes are asserted at `sha`; every name they read is one of them or of
    `env`. Nothing else of the file runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    tree = ast.parse(data, filename=path)
    keep, found = [], []
    for node in tree.body:
        name = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
        if name in names:
            keep.append(node)
            found.append(name)
    assert sorted(found) == sorted(names), "BLOCKED: %s lacks %s" % (path, sorted(set(names) - set(found)))
    mod = ast.Module(body=keep, type_ignores=[])
    free = free_names(mod) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in names})


RULES = {}


def frozen(svc=None):
    """TZ-58's signing and client, K0's test and K2's rules, loaded once from the files beside this one. K2's rules
    run with this unit's agent, timeouts, counters, resolved addresses, directory, fee types, floors and reading
    constants - the names its own file leaves to its environment."""
    if not RULES:
        here = svc or os.path.dirname(os.path.abspath(__file__))
        RULES["k"] = load_frozen(os.path.join(here, FROZEN["tz58"][0]), FROZEN["tz58"][1], TZ58_NAMES,
                                 {"base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os,
                                  "re": re, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA, "K_HOST": K_HOST,
                                  "K_PREFIX": K_PREFIX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                                  "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
        RULES["t"] = load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], TZ56_NAMES,
                                 {"decimal": decimal, "D": D, "Fr": Fr})
        RULES["r"] = load_frozen(os.path.join(here, FROZEN["k2"][0]), FROZEN["k2"][1], K2_NAMES,
                                 {"collections": collections, "datetime": datetime, "decimal": decimal, "http": http,
                                  "json": json, "math": math, "os": os, "re": re, "socket": socket, "ssl": ssl,
                                  "time": time, "D": D, "Fr": Fr, "UA": UA, "TG_HOST": TG_HOST,
                                  "TIMEOUT_S": TIMEOUT_S, "COUNTS": COUNTS, "RESOLVED": RESOLVED, "ETC": ETC,
                                  "FEE_TYPES": FEE_TYPES, "MEM_FLOOR": MEM_FLOOR, "DISK_FLOOR": DISK_FLOOR,
                                  "MEM_READS": MEM_READS, "MEM_WAIT_S": MEM_WAIT_S, "REFUSED": REFUSED, "out": out,
                                  "frozen": lambda: frozen()[:2], "M_E": M_E, "M_N": M_N, "D_E": D_E, "D_N": D_N,
                                  "CAP_E": CAP_E, "CAP_N": CAP_N, "RECON_TOL": RECON_TOL,
                                  "KEYBOARD": KEYBOARD, "tg_command": tg_command})
    return RULES["k"], RULES["t"], RULES["r"]


def k2():
    """K2's rules, as this unit runs them."""
    return frozen()[2]

# ---- KM1's rule: the book, its bid, the order, the ceiling - pure --------------------------------------------------


def book_of(doc):
    """A market's book from Kalshi's `orderbook_fp`: (Yes bids, No bids), each {price: contracts} of Fractions; None
    where it does not read. Kalshi lists bids alone - a Yes bid at p is a No ask at 1 - p. Pure."""
    if not isinstance(doc, dict):
        return None
    sides = []
    for name in ("yes_dollars", "no_dollars"):
        rows = doc.get(name)
        if not isinstance(rows, list):
            return None
        lv = {}
        for row in rows:
            if not (isinstance(row, list) and len(row) == 2):
                return None
            p, s = k2().fr(row[0]), k2().fr(row[1])
            if p is None or s is None or not (0 < p < 1) or s < 0:
                return None
            lv[p] = lv.get(p, Fr(0)) + s
        sides.append(lv)
    return sides[0], sides[1]


def less_own(levels, price, size):
    """A side's levels less our own resting contracts at their price. Pure."""
    lv = dict(levels)
    if price is not None and size:
        left = lv.get(price, Fr(0)) - size
        if left > 0:
            lv[price] = left
        else:
            lv.pop(price, None)
    return lv


def target(book, own=None):
    """KM1's bid from a market's book of others' orders - our own resting order, (side, price, contracts), taken out:
    the favourite's best bid where it lies in [LO, HI), the other side's best bid standing behind it, the spread - the
    favourite's ask, 1 less that bid, less its best bid - above 0 and at most SPREAD_MAX, and at least SIZE contract of
    others' at the price. (side, price) or None. Never a price of our own making: alone at a level, we leave it. Pure."""
    yes, no = book
    if own is not None:
        side, price, size = own
        if side == "yes":
            yes = less_own(yes, price, size)
        else:
            no = less_own(no, price, size)
    by, bn = (max(yes) if yes else None), (max(no) if no else None)
    if by is None or bn is None:
        return None
    for side, p, q, lv in (("yes", by, bn, yes), ("no", bn, by, no)):
        if LO <= p < HI:
            return (side, p) if 0 < (1 - q) - p <= SPREAD_MAX and lv[p] >= SIZE else None
    return None


def decimal_text(x, places):
    """A Fraction as fixed-point text of `places` decimals, exactly; it must have no more. Pure."""
    q = D(x.numerator) / D(x.denominator)
    t = q.quantize(D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN)
    assert Fr(t) == x, "%s has more than %d decimals" % (x, places)
    return format(t, "f")


def yes_price(side, p):
    """The order's Yes price: the favourite's bid itself for Yes; for No, an ask on Yes at 1 less it. Pure."""
    return p if side == "yes" else 1 - p


def order_body(ticker, coid, side, p, count, wend):
    """KM1's order: `count` contracts resting at the favourite's best bid p - a bid on Yes at p, or for No an ask on
    Yes at 1 - p - post-only, good till its expiry at the end of the market's window, cancelled by the venue on a pause,
    on subaccount SUB. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": decimal_text(count, 2), "price": decimal_text(yes_price(side, p), 4),
            "time_in_force": "good_till_canceled", "expiration_time": int(wend), "post_only": True,
            "cancel_order_on_pause": True, "self_trade_prevention_type": "taker_at_cross", "subaccount": SUB}


def cross_price(side, book):
    """The favourite's ask, as the price of a bid that would cross: for Yes, 1 less the best No bid; for No, the best
    Yes bid on the order's Yes side. None where that side is empty. Pure."""
    yes, no = book
    if side == "yes":
        return (1 - max(no)) if no else None
    return (1 - max(yes)) if yes else None


def cap_of(p, count, mult):
    """The most an order of `count` at p takes from the account: its price, Kalshi's taker fee as a bound on any fee,
    and a centicent of the balance's rounding. Pure but for K2's fee model."""
    return count * p + k2().fee_model(p, count, mult) + k2().CENTICENT


def rank(ticker):
    """A market's place among its key's candidates: SHA-256 of KM1's salt and its ticker. Pure."""
    return hashlib.sha256(("%s|%s" % (SALT, ticker)).encode("utf-8")).hexdigest()


def window_end(m):
    """The end of a market's window: LATE_S past its end, and CLOSE_GUARD_S before its close - K2's in_window's
    bound, and the expiry of every bid of KM1's there. Pure but for K2's rules."""
    R = k2()
    return min(R.market_end(m) + R.LATE_S, R.iso_epoch(m["close_time"]) - R.CLOSE_GUARD_S)


def cand_of(m):
    """What place_pass reads of a candidate market, and all the scan keeps of it until its pass ends: its ticker, its
    event, its series and its window's end - never the market's whole document (TZ-71; map section 7 item 238 (3)).
    Pure but for K2's rules."""
    return (m["ticker"], m["event_ticker"], sys.intern(k2().series_of(m)), window_end(m))


def pre_ok(m):
    """The listing's quote a reason to read the market's book: two-sided, one side's bid at least PRE_LO. Pure."""
    R = k2()
    yb, ya = R.fr(m.get("yes_bid_dollars")), R.fr(m.get("yes_ask_dollars"))
    if yb is None or ya is None:
        return False
    nb = 1 - ya
    return yb > 0 and nb > 0 and max(yb, nb) >= PRE_LO


def err_parts(doc):
    """A refusal's code and details: under `error`, or at the top level of the body. Pure."""
    if not isinstance(doc, dict):
        return "", ""
    e = doc.get("error") if isinstance(doc.get("error"), dict) else doc
    return str(e.get("code") or ""), str(e.get("details") or "")


def create_kind(status, doc):
    """What a create's answer makes of an order: placed; crossed, the venue's refusal of a post-only bid that would
    cross; none, a refusal that leaves the market free; unknown, no answer that says; refused for the market's
    series and day where the venue names the location or a permission, else for the market. Pure."""
    code, details = err_parts(doc)
    if status == 201:
        return "placed"
    if status == 400 and code == "invalid_order" and "post only cross" in details.lower():
        return "crossed"
    if status == 429 or (status == 409 and code in ("market_inactive", "trading_is_paused", "exchange_is_paused")):
        return "none"
    if status in (0, 408) or status >= 500 or code == "order_in_progress":
        return "unknown"                 # the last from 2026-12-24: a create Kalshi holds already, looked up (TZ-77)
    return "refused-series-day" if status == 403 else "refused-market"

# ---- the unit's orders and keys - pure ------------------------------------------------------------------------------


def replay(lines):
    """The unit's orders from its order lines, in order: an order's later line replaces its fields. Pure."""
    orders = {}
    for ln in lines:
        if ln.strip():
            r = json.loads(ln)
            orders.setdefault(r["coid"], {}).update(r)
    return orders


def final_empty(o):
    """Whether an order of ours is final and took nothing: the venue never placed it, or it closed with no fill - no
    later line of the unit's ever changes such an order. Pure but for K2's fx."""
    st = o.get("status")
    return st in NOT_PLACED or (st == "closed" and k2().fx(o.get("fill")) == Fr(0))


def dead(o, now):
    """Whether an order of ours can matter no more: final and empty with its window ended PRUNE_EMPTY_S before now, or
    lost - sent and never found - with its window ended PRUNE_LOST_S before now, when no fill of it can be listed. No
    fill, cancel, key, reserve or reading reads it again. Pure but for K2's fx."""
    w = o.get("wend")
    if not isinstance(w, (int, float)):
        return False
    if final_empty(o):
        return now > w + PRUNE_EMPTY_S
    return o.get("status") == "lost" and now > w + PRUNE_LOST_S


def replay_file(path, now, every=5000):
    """The unit's orders from orders.jsonl, read line by line: an order's later line replaces its fields; every
    `every` lines and at the end the orders that can matter no more (dead) leave memory - a final, empty order once
    seen dead, and every later line of it skipped, since none follows; a lost order only at the end, since a later line
    may find it. Returns (orders, dropped). The memory it takes is the orders kept, not the file (TZ-71)."""
    orders, gone, n = {}, set(), 0
    if not os.path.exists(path):
        return orders, 0
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if not ln.strip():
                continue
            r = json.loads(ln)
            c = r["coid"]
            if c in gone:
                continue
            orders.setdefault(c, {}).update(r)
            n += 1
            if n % every == 0:
                for c2 in [c2 for c2, o in orders.items() if final_empty(o) and dead(o, now)]:
                    gone.add(c2)
                    del orders[c2]
    for c2 in [c2 for c2, o in orders.items() if dead(o, now)]:
        gone.add(c2)
        del orders[c2]
    return orders, len(gone)


def attest_of(doc, now):
    """The location attestation's end from the attestation's reader's record (TZ-71): (end or None, what was read).
    Its record written within ATTEST_FRESH_S, Kalshi's answer 200, its end a number - absent where the account never
    attested. Pure."""
    if not isinstance(doc, dict):
        return None, "reader unread"
    t = doc.get("t")
    if not isinstance(t, (int, float)) or isinstance(t, bool) or not (0 <= now - t <= ATTEST_FRESH_S):
        return None, "reader stale"
    if doc.get("http") != 200:
        return None, "reader refused %s" % doc.get("http")
    exp = doc.get("exp")
    if exp is None:
        return None, "never attested"
    if not isinstance(exp, (int, float)) or isinstance(exp, bool):
        return None, "reader unread"
    return exp, "reader"


def key_state(orders):
    """A key's state from its orders: 'occupied' where one is open; else 'owned' - its market and the contracts its
    closed orders filled, the venue's records - where they filled any; else 'free'. (state, ticker, side, filled).
    Pure."""
    if any(o.get("status") in OPEN for o in orders):
        live = [o for o in orders if o.get("status") in OPEN]
        return "occupied", live[0]["ticker"], live[0]["side"], None
    done = [o for o in orders if o.get("status") == "closed" and k2().fx(o.get("fill")) not in (None, Fr(0))]
    if done:
        filled = sum((k2().fx(o["fill"]) for o in done), Fr(0))
        return "owned", done[0]["ticker"], done[0]["side"], filled
    return "free", None, None, Fr(0)


def reserve(o, cost_in, count_in):
    """What an order of ours may yet take from the account beyond the fills of it the unit has ingested: an open order
    its most less those fills; a closed one its final fill at its most less them, nothing once every contract it
    filled is ingested. Pure but for K2's fee model."""
    st = o.get("status")
    if st in NOT_PLACED or st == "closed" and k2().fx(o.get("fill")) == Fr(0):
        return Fr(0)
    p, mult = k2().fx(o["price"]), k2().fx(o["mult"])
    if st == "closed":
        f = k2().fx(o["fill"])
        return Fr(0) if count_in >= f else max(Fr(0), cap_of(p, f, mult) - cost_in)
    return max(Fr(0), k2().fx(o["cap"]) - cost_in)

# ---- the Boss's messages: the digest's instant and an instant as he reads it - pure (TZ-72) -----------------------


def num(x):
    """Whether a value is a number - an instant or an end - and not a bool. Pure."""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def tg_command(text):
    """A message's command: stop, status, trades, start, or other - K2's commands and «Сделки» (TZ-77). Pure."""
    t = " ".join((text or "").split()).casefold()
    if t.startswith("/start"):
        return "start"
    return {"стоп": "stop", "/stop": "stop", "stop": "stop", "статус": "status", "/status": "status",
            "status": "status", "сделки": "trades", "/trades": "trades", "trades": "trades"}.get(t, "other")


def slot_of(now):
    """The results digest's instant at or before `now`: the last of DIGEST_HOURS UTC passed, today's or the day
    before's, epoch seconds. Pure."""
    day = int(now // 86400) * 86400
    past = [day + 3600 * h for h in DIGEST_HOURS if day + 3600 * h <= now]
    return past[-1] if past else day - 86400 + 3600 * DIGEST_HOURS[-1]


def quiet(t):
    """A reminder's instant kept out of the Boss's night in Batumi, NIGHT_H: an instant in it moved back to EVENING_H
    in Batumi before it - earlier, so that the warning comes while he is awake and with more time, never later. Pure."""
    local = t + BATUMI_S
    h = (local % 86400) / 3600
    if NIGHT_H[1] <= h < NIGHT_H[0]:
        return t
    eve = local - local % 86400 + EVENING_H * 3600 - BATUMI_S
    return eve if eve <= t else eve - 86400


def asleep(t):
    """Whether an instant lies in the Boss's night in Batumi, NIGHT_H, when no message sounds (TZ-77). Pure."""
    return not NIGHT_H[1] <= (t + BATUMI_S) % 86400 / 3600 < NIGHT_H[0]


def clock_text(t, now):
    """An instant as the Boss reads it: HH:MM UTC with Batumi's beside it, each with its date where that is not its
    own today at `now`. Pure."""
    u, n = (datetime.datetime.fromtimestamp(float(x), datetime.timezone.utc) for x in (t, now))
    b, nb = (x + datetime.timedelta(seconds=BATUMI_S) for x in (u, n))
    return "%s%s UTC (%s%s Батуми)" % ("" if u.date() == n.date() else u.strftime("%d.%m "), u.strftime("%H:%M"),
                                       "" if b.date() == nb.date() else b.strftime("%d.%m "), b.strftime("%H:%M"))

# ---- the unit ------------------------------------------------------------------------------------------------------


class Stop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


class Wait(Exception):
    """A state that ends by itself - Kalshi's refusal of the key, its account unread, the host's clock (TZ-77): the
    unit holds, and never stops for it."""

    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


HELD = {"UNRECONCILED": "баланс Kalshi расходится с учётом бота",        # a hold's ground as the Boss reads it
        "UNCONFIRMED": "записи Kalshi не сходятся между собой", "AUTH": "Kalshi не принимает ключ бота",
        "CLOCK": "часы сервера расходятся с часами Kalshi", "READ": "Kalshi не отвечает на чтение счёта",
        "DISK": "на диске сервера бота мало места"}


class Term(Exception):
    """systemd's stop: its SIGTERM read at a safe point - between two requests, never between an order's line and
    its answer."""


def journal_of(paths, clock):
    """K2's journal, its synced events KM1's own beside K2's."""
    R = k2()

    class KJournal(R.Journal):
        SYNC = R.Journal.SYNC + ("cancel", "closed", "term", "cancel_all")

    return KJournal(paths, clock)


class Unit:
    """KM1 live: its own orders from orders.jsonl, the venue's records read again from the venue, its small state in
    state.json."""

    def __init__(self, paths, k, tg, T, clock=time.time, sleep=time.sleep, journal=None, max_orders=None):
        R = k2()
        self.R, self.paths, self.k, self.tg, self.T = R, paths, k, tg, T
        self.clock, self.sleep = clock, sleep
        self.j = journal or journal_of(paths, clock)
        self.max_orders = max_orders
        self.st = R.load_json(paths.state) or {}
        self.orders, self.pruned = replay_file(paths.orders, clock())
        self.idx = collections.defaultdict(dict)         # a key's orders by client id, in order: key_state's (TZ-71)
        for c, o in self.orders.items():
            if o.get("key"):
                self.idx[o["key"]][c] = None
        self.series = R.load_json(paths.series) or {}
        self.fills, self.settles, self.positions, self.resting = {}, {}, {}, {}
        self.balance = None
        self.due = collections.defaultdict(float)
        self.hour = collections.Counter()
        self.placed_now = 0
        self.strikes = collections.Counter()
        self.last_counts, self.last_balance = None, None
        self.mismatch, self.late, self.lag = {}, [], {}
        self.read_t, self.loaded = clock(), False
        self.stop_reason = None
        self.series_dirty = False
        self.last_coid = None
        self._ing, self._led = (None, None), (None, None)

    # -- state -----------------------------------------------------------------------------------------------------

    def save(self):
        self.R.write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def save_series(self):
        self.R.write_atomic(self.paths.series, json.dumps(self.series, sort_keys=True).encode("utf-8"))

    def b0(self):
        return self.R.fx(self.st["b0"])

    def ceil(self):
        return self.R.fx(self.st["ceil"])

    def note(self, coid, **fields):
        rec = {"coid": coid}
        rec.update(fields)
        self.R.append_order(self.paths, rec)
        self.orders.setdefault(coid, {}).update(rec)
        if fields.get("key"):
            self.idx[fields["key"]][coid] = None

    def by_key(self, key):
        return [self.orders[c] for c in self.idx.get(key, ()) if c in self.orders]

    def prune(self):
        """The orders that can matter no more (dead) leave memory - orders.jsonl keeps every line (TZ-71)."""
        now = self.clock()
        gone = [c for c, o in self.orders.items() if dead(o, now)]
        for c in gone:
            o = self.orders.pop(c)
            s = self.idx.get(o.get("key"))
            if s is not None:
                s.pop(c, None)
                if not s:
                    del self.idx[o["key"]]
        if gone:
            self.pruned += len(gone)
            self.j.write("prune", n=len(gone), kept=len(self.orders))

    def ingested(self):
        """The fills ingested, by their order's id: [contracts, cost and fee] - computed again only once the fills,
        which only grow, have grown."""
        if self._ing[0] != len(self.fills):
            by = {}
            for f in self.fills.values():
                v = by.setdefault(f["oid"], [Fr(0), Fr(0)])
                v[0] += f["count"]
                v[1] += f["count"] * f["price"] + f["fee"]
            self._ing = (len(self.fills), by)
        return self._ing[1]

    def held(self):
        """Every key whose market holds a fill of ours, the venue's records ingested: its market and side - the keys
        K2's positions take."""
        ing, found = self.ingested(), {}
        for o in self.orders.values():
            if o.get("oid") in ing:
                found.setdefault(o["key"], {"ticker": o["ticker"], "side": o["side"]})
        return found

    def led(self):
        key = (len(self.fills), len(self.settles))
        if self._led[0] != key:
            self._led = (key, self.R.ledger(self.fills, self.settles))
        return self._led[1]

    def at_risk(self):
        """Money out and not back, the venue's records - plus every order of ours that may yet fill, at its most."""
        ing, extra = self.ingested(), Fr(0)
        for o in self.orders.values():
            st = o.get("status")
            if "cap" not in o or st in NOT_PLACED or st == "closed" and o.get("fill") == "0":
                continue                 # nothing it can take: the venue took it not, or it closed unfilled
            count_in, cost_in = ing.get(o.get("oid"), (Fr(0), Fr(0)))
            extra += reserve(o, cost_in, count_in)
        return self.led()["at_risk"] + extra

    def open_orders(self):
        return [o for o in self.orders.values() if o.get("status") in OPEN]

    def term_check(self):
        if TERM[0]:
            raise Term()

    # -- the venue's reads -------------------------------------------------------------------------------------------

    def call(self, method, path, query=None, body=None):
        r = self.k.call(method, path, query=query, body=body)
        if r.status == 401:
            self.strikes["auth"] += 1
            self.j.write("refused", path=path, status=401, said=self.K.said(r.doc) if r.doc else r.err)
            if self.strikes["auth"] >= AUTH_STRIKES:
                raise Wait("AUTH", "Kalshi refused the key %d times running" % self.strikes["auth"])
        elif r.status in (200, 201, 204):
            self.strikes["auth"] = 0
            self.clock_check(r.headers)
        return r

    def clock_check(self, headers):
        d = (headers or {}).get("date")
        try:
            t = email.utils.parsedate_to_datetime(d).timestamp() if d else None
        except (TypeError, ValueError):
            t = None
        if t is None:
            return
        if abs(self.clock() - t) > CLOCK_SKEW_S + 1:
            self.strikes["clock"] += 1
            if self.strikes["clock"] >= CLOCK_STRIKES:
                raise Wait("CLOCK", "the host's clock %d s from Kalshi's" % round(self.clock() - t))
        else:
            self.strikes["clock"] = 0

    def pages(self, path, query, key, cap=50):
        """Every page of a cursored read, at most `cap`: the items under `key`; None where a page does not read."""
        found, cursor = [], ""
        for _n in range(cap):
            q = dict(query)
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", path, query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                return None
            found += [x for x in r.doc.get(key) or [] if isinstance(x, dict)]
            cursor = r.doc.get("cursor") or ""
            if not cursor:
                return found
        return None

    def read_balance(self):
        """Subaccount SUB's cash on shard 0, its own row of Kalshi's listing of subaccount balances (TZ-63a)."""
        return self.R.sub_cash(self.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances"), SUB,
                               self.R.SHARD)

    def read_fills(self, since):
        rows = self.pages("/portfolio/fills", {"min_ts": int(since), "limit": 1000, "subaccount": SUB}, "fills")
        if rows is None:
            return None
        found = []
        for f in rows:
            row = self.R.fill_row(f)
            if row is None:
                raise Stop("FOREIGN", "a fill the unit cannot read")
            found.append(dict(row, taker=f.get("is_taker")))
        return found

    def read_settles(self, since):
        rows = self.pages("/portfolio/settlements", {"min_ts": int(since), "limit": 1000, "subaccount": SUB},
                          "settlements")
        if rows is None:
            return None
        found = []
        for s in rows:
            row = self.R.settle_row(s)
            if row is None:
                raise Stop("FOREIGN", "a settlement the unit cannot read")
            found.append(row)
        return found

    def read_positions(self):
        rows = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                          "market_positions")
        if rows is None:
            return None
        return {p["ticker"]: self.R.fr(p.get("position_fp")) for p in rows if isinstance(p.get("ticker"), str)}

    def read_resting(self):
        rows = self.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        return None if rows is None else {o["order_id"]: o for o in rows if isinstance(o.get("order_id"), str)}

    def find_order(self, ticker, coid=None, oid=None, reads=READS):
        """An order of ours in its market's orders, by its id or its client id, at most `reads` reads READ_GAP_S
        apart; None where it is not found."""
        for n in range(reads):
            for o in self.pages("/portfolio/orders", {"ticker": ticker, "limit": 100, "subaccount": SUB}, "orders") \
                    or []:
                if (oid and o.get("order_id") == oid) or (coid and o.get("client_order_id") == coid):
                    return o
            if n + 1 < reads:
                self.sleep(READ_GAP_S)
        return None

    def books(self, tickers):
        """The order books of markets, BOOK_BATCH a read: {ticker: (Yes bids, No bids)}; a market not read is
        absent."""
        found, ts = {}, sorted(set(tickers))
        for i in range(0, len(ts), BOOK_BATCH):
            chunk = ts[i:i + BOOK_BATCH]
            r = self.call("GET", "/markets/orderbooks", query=[("tickers", t) for t in chunk])
            if r.status != 200 or not isinstance(r.doc, dict):
                self.hour["book_errors"] += 1
                continue
            for ob in r.doc.get("orderbooks") or []:
                if isinstance(ob, dict) and ob.get("ticker") in chunk:
                    b = book_of(ob.get("orderbook_fp"))
                    if b is not None:
                        found[ob["ticker"]] = b
        return found

    def trading(self):
        r = self.call("GET", "/exchange/status")
        if r.status != 200 or not isinstance(r.doc, dict):
            return False
        shard = [x for x in r.doc.get("exchange_index_statuses") or [] if isinstance(x, dict)
                 and x.get("exchange_index") == self.R.SHARD]
        return r.doc.get("trading_active") is True and (not shard or shard[0].get("trading_active") is True)

    def series_doc(self, s):
        rec = self.series.get(s)
        if rec and self.clock() - rec.get("read", 0) < 86400:
            return rec.get("doc")
        r = self.call("GET", "/series/" + urllib.parse.quote(s, safe=""))
        doc = r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
        if isinstance(doc, dict):
            doc = {k: doc.get(k) for k in ("ticker", "category", "fee_type", "fee_multiplier")}
            self.series[s] = {"read": self.clock(), "doc": doc}
            self.series_dirty = True
        return doc

    # -- the orders: placed, answered, cancelled ---------------------------------------------------------------------

    def place(self, key, ticker, event, series, wend, side, p, count, kind="bid", price=None):
        """One order: its series allowed, its window long enough, the ceiling - then its line written before it is
        sent, and its answer recorded before anything else. Returns what became of it."""
        if self.st.get("hold") is not None:
            return "hold"
        doc = self.series_doc(series)
        ok, why = self.R.series_allowed(doc, self.clock(), self.st.get("attest_exp"))
        if not ok:
            return "series:" + why
        if wend - self.clock() < MIN_REST_S:
            return "late"
        mult = Fr(str(doc.get("fee_multiplier", 1)))
        px = p if price is None else price
        cap = cap_of(px, count, mult)
        if self.at_risk() + cap > self.ceil():
            return "ceiling"
        coid = "km1-" + os.urandom(8).hex()
        self.last_coid = coid
        self.note(coid, key=key, ticker=ticker, event=event, side=side, price=str(px), count=str(count), cap=str(cap),
                  mult=str(mult), t=self.clock(), wend=wend, series=series, category=doc.get("category"), kind=kind,
                  status="sent")
        r = self.call("POST", "/portfolio/events/orders", body=order_body(ticker, coid, side, px, count, wend))
        return self.answer(coid, r)

    def answer(self, coid, r):
        o = self.orders[coid]
        kind = create_kind(r.status, r.doc)
        words = (self.K.said(r.doc) if r.doc else str(r.err))[:300]
        rem = self.R.fr(r.doc.get("remaining_count")) if isinstance(r.doc, dict) else None
        if kind == "placed" and rem is not None and isinstance(r.doc.get("order_id"), str):
            fill = self.R.fr(r.doc.get("fill_count")) or Fr(0)
            status = "live" if rem > 0 else "closed"
            fields = {"oid": r.doc["order_id"], "seen_fill": str(fill), "status": status}
            if status == "closed":
                fields.update(fill=str(fill), closed_t=self.clock())
            self.note(coid, **fields)
            self.j.write("result", coid=coid, ticker=o["ticker"], side=o["side"], price=o["price"], status=status,
                         fill=str(fill), oid=self.K.mask(r.doc["order_id"]), ms=r.ms)
            self.hour["placed"] += 1
            return status
        if kind in ("placed", "unknown"):
            f = self.find_order(o["ticker"], coid=coid)
            if f is None:
                self.note(coid, status="lost", why=(r.err or str(r.status))[:300])
                self.j.write("result", coid=coid, ticker=o["ticker"], status="lost", http=r.status)
                return "lost"
            return self.adopt(coid, f)
        if kind in ("crossed", "none"):
            self.note(coid, status=kind, why="%s %s" % (r.status, words))
            self.j.write("result", coid=coid, ticker=o["ticker"], status=kind, http=r.status, said=words)
            return kind
        scope = "series-day" if kind == "refused-series-day" else "market"
        self.note(coid, status="refused", why="%s %s" % (r.status, words), scope=scope)
        self.j.write("result", coid=coid, ticker=o["ticker"], status="refused", http=r.status, said=words)
        return "refused"

    def adopt(self, coid, f):
        """An order of ours found in the venue's records: live where it rests, else closed with its fill."""
        fill = self.R.fr(f.get("fill_count_fp")) or Fr(0)
        if f.get("status") == "resting":
            self.note(coid, oid=f.get("order_id"), status="live", seen_fill=str(fill), found=True)
        else:
            self.note(coid, oid=f.get("order_id"), status="closed", fill=str(fill), closed_t=self.clock(), found=True)
        self.j.write("result", coid=coid, ticker=self.orders[coid]["ticker"], status=self.orders[coid]["status"],
                     found=True)
        return self.orders[coid]["status"]

    def cancel(self, o, why):
        """One order of ours cancelled by its id, naming its market and subaccount SUB: the contracts the answer
        reduced it by, its final fill the rest; where the venue answers that it rests no more, its record is read
        later. Returns the contracts cancelled, or None."""
        r = self.call("DELETE", "/portfolio/events/orders/" + urllib.parse.quote(o["oid"], safe=""),
                      query={"market_ticker": o["ticker"], "subaccount": SUB})
        red = self.R.fr(r.doc.get("reduced_by")) if r.status == 200 and isinstance(r.doc, dict) else None
        if red is not None:
            fill = self.R.fx(o["count"]) - red
            self.note(o["coid"], status="closed", fill=str(fill), reduced=str(red), why=why, closed_t=self.clock())
            self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, reduced=str(red), fill=str(fill))
            self.hour["cancelled"] += 1
            return red
        if r.status == 404:
            self.note(o["coid"], status="gone", why=why, gone_t=self.clock())
            self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, http=404)
            return None
        self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, http=r.status,
                     said=(self.K.said(r.doc) if r.doc else str(r.err))[:200])
        return None

    # -- the book cycle: every resting bid at the best bid of others' orders, or cancelled ---------------------------

    def book_cycle(self):
        if self.st.get("hold") is not None:
            return                       # a hold places nothing: its bids were cancelled at its start
        live = [o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"]
        if not live:
            return
        bk = self.books([o["ticker"] for o in live])
        for o in live:
            self.term_check()
            now = self.clock()
            if self.orders[o["coid"]].get("status") != "live" or now >= o["wend"]:
                continue                 # its expiry at the window's end ends it
            doc = self.series_doc(o["series"])
            ok, why = self.R.series_allowed(doc, now, self.st.get("attest_exp")) if doc is not None else (True, None)
            if not ok:
                self.cancel(o, "series:" + why)
                continue
            b = bk.get(o["ticker"])
            if b is None:
                continue
            p = self.R.fx(o["price"])
            left = self.R.fx(o["count"]) - (self.R.fx(o.get("seen_fill")) or Fr(0))
            t = target(b, own=(o["side"], p, left))
            if t == (o["side"], p):
                continue
            red = self.cancel(o, "book" if t is None else "side" if t[0] != o["side"] else "price")
            if t is None or t[0] != o["side"] or not red:
                continue
            what = self.place(o["key"], o["ticker"], o["event"], o["series"], o["wend"], t[0], t[1], red)
            self.hour["replaced"] += 1
            self.j.write("replace", key=o["key"], ticker=o["ticker"], old=o["price"], new=str(t[1]), what=what)

    # -- the scan: a pass over the markets ending within LOOKAHEAD_S, then one bid a key ----------------------------

    def scan_pass(self):
        if self.st.get("hold") is not None:
            return                       # a hold places nothing: no listing is read for it (TZ-77)
        if not self.trading():
            self.j.write("scan", trading=False)
            return
        t0 = self.clock()
        n, pages, cursor, complete = collections.Counter(), 0, "", False
        cands = collections.defaultdict(list)
        while pages < 400:
            q = {"min_close_ts": int(t0), "max_close_ts": int(t0) + self.R.LOOKAHEAD_S, "mve_filter": "exclude",
                 "limit": 1000}
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", "/markets", query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                n["page_errors"] += 1
                break
            pages += 1
            for m in r.doc.get("markets") or []:
                n["markets"] += 1
                if not self.R.market_ok(m):
                    continue
                n["active"] += 1
                if not self.R.in_window(m, self.clock()):
                    continue
                n["window"] += 1
                if pre_ok(m):
                    n["pre"] += 1
                    cands[self.R.key_of(m)].append(cand_of(m))
            cursor = r.doc.get("cursor") or ""
            r = m = None                 # the page leaves memory before the next is read (TZ-71)
            self.between()
            if not cursor:
                complete = True
                break
        self.place_pass(cands, n)
        self.j.write("scan", pages=pages, complete=complete, s=round(self.clock() - t0, 1), **dict(n))
        self.st["scans"] = self.st.get("scans", 0) + 1

    def place_pass(self, cands, n):
        """Of every key neither occupied nor done, its first candidate by rank whose book gives KM1's bid: there one
        bid - SIZE for a key free, the rest of SIZE on its own market and side for a key owned."""
        refused = {o["ticker"] for o in self.orders.values() if o.get("status") == "refused" and
                   o.get("scope") == "market"}
        skip = {o["key"] for o in self.orders.values() if o.get("status") == "refused" and
                o.get("scope") == "series-day"}
        plan = []
        for key, cs in cands.items():
            if key in skip:
                continue
            state, ticker, side, filled = key_state(self.by_key(key))
            if state == "occupied" or (state == "owned" and filled >= SIZE):
                n["held"] += 1
                continue
            cs = sorted(((rank(c[0]),) + c for c in cs if c[0] not in refused and
                         (state == "free" or c[0] == ticker)), key=lambda x: x[0])
            if cs:
                plan.append((cs[0][0], key, state, side, filled, cs))
        bk = self.books([c[1] for *_a, cs in plan for c in cs])
        for _r0, key, state, side, filled, cs in sorted(plan, key=lambda x: x[0]):
            self.term_check()
            if state == "free" and self.max_orders is not None and self.placed_now >= self.max_orders:
                break
            for _r, ticker_, event, series, wend in cs:
                t = target(bk[ticker_]) if ticker_ in bk else None
                if t is None or (state == "owned" and t[0] != side):
                    continue
                n["band"] += 1
                what = self.place(key, ticker_, event, series, wend, t[0], t[1],
                                  SIZE if state == "free" else SIZE - filled)
                n["order:" + what.split(":")[0]] += 1
                if state == "free" and what in ("live", "closed", "lost"):
                    self.placed_now += 1
                break

    def between(self):
        """Between two pages: the series read saved, the Boss's commands, the ledger and the books when due."""
        if self.series_dirty:
            self.save_series()
            self.series_dirty = False
        self.poll(0)
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        if self.clock() >= self.due["ledger"]:
            self.due["ledger"] = self.clock() + LEDGER_S
            self.ledger_cycle()
        if self.clock() >= self.due["book"]:
            self.due["book"] = self.clock() + BOOK_S
            self.book_cycle()

    # -- the ledger: fills known, positions agreeing, settlements, the cash reconciled ------------------------------

    def ingest(self, fills, settles):
        """The venue's new fills and settlements: each one of ours or the unit stops; a fill of ours that took
        liquidity stops it. A fill of an order of ours whose create's answer was lost is its own where its market is
        that order's. A settlement of a market where an order of ours stands, listed before the fill of it, waits for
        that fill: it is read again at every cycle (TZ-77)."""
        oids = {o["oid"]: c for c, o in self.orders.items() if o.get("oid")}
        for f in fills or ():
            if f["id"] in self.fills:
                continue
            coid = oids.get(f["oid"])
            if coid is None:
                lost = [c for c, o in self.orders.items() if o.get("ticker") == f["ticker"] and
                        o.get("status") in ("sent", "unknown", "lost") and not o.get("oid")]
                if not lost:
                    raise Stop("FOREIGN", "a fill on %s by an order not the unit's" % f["ticker"])
                coid = lost[0]
                self.note(coid, oid=f["oid"], status="gone", gone_t=self.clock())
                oids[f["oid"]] = coid
            if f.get("taker") is not False:
                raise Stop("TAKER", "a fill of the unit's on %s took liquidity" % f["ticker"])
            self.fills[f["id"]] = f
            self.j.write("fill", ticker=f["ticker"], side=f["side"], count=str(f["count"]), price=str(f["price"]),
                         fee=str(f["fee"]), oid=self.K.mask(f["oid"]))
            self.hour["fills"] += 1
        held = {o["ticker"] for o in self.orders.values() if o.get("oid") in self.ingested()}
        ours = {o.get("ticker") for o in self.orders.values()}
        for s in settles or ():
            if s["ticker"] in self.settles or s["ticker"] in ours and s["ticker"] not in held:
                continue
            if s["ticker"] not in held:
                raise Stop("FOREIGN", "a settlement of %s, not a market the unit holds" % s["ticker"])
            self.settles[s["ticker"]] = s
            self.j.write("settle", ticker=s["ticker"], revenue=str(s["revenue"]), result=s["result"])
            self.hour["settles"] += 1

    def sweep(self, resting):
        """The resting orders of subaccount SUB against the unit's own: each one of the unit's or the unit stops; the
        fills the venue records on each; and an order of ours missing from them, older than LIST_GRACE_S, gone - its
        record to read."""
        now, mine = self.clock(), {o["oid"]: c for c, o in self.orders.items() if o.get("oid")}
        for oid, ro in resting.items():
            c = mine.get(oid)
            if c is None:
                c = ro.get("client_order_id")
                if c not in self.orders or self.orders[c].get("status") not in ("sent", "unknown", "lost"):
                    raise Stop("FOREIGN", "a resting order on %s not the unit's" % ro.get("ticker"))
                self.note(c, oid=oid, status="live", found=True)
            o = self.orders[c]
            if o.get("status") in ("gone", "unknown", "lost"):
                self.note(c, status="live")
            seen = self.R.fr(ro.get("fill_count_fp"))
            if seen is not None and seen != self.R.fx(o.get("seen_fill")):
                self.note(c, seen_fill=str(seen))
        for c, o in list(self.orders.items()):
            if o.get("status") == "live" and o.get("oid") not in resting and now - o.get("t", now) > LIST_GRACE_S:
                self.note(c, status="gone", gone_t=now)

    def whole(self):
        """Every order of ours gone from the resting orders, or not yet seen gone, whose fills fill it whole: closed by
        them. Kalshi may list an order's record long after its fill and the cash - more than ten minutes, 2026-12-19 -
        and an order filled whole has nothing more for its record to say; a closed order whose fills are more than its
        record said is closed by its fills too (TZ-77)."""
        ing = self.ingested()
        for c, o in list(self.orders.items()):
            st = o.get("status")
            if st not in ("live", "gone", "closed") or o.get("oid") not in ing:
                continue
            got = ing[o["oid"]][0]
            if got > (self.R.fx(o.get("fill")) or Fr(0)) if st == "closed" else got >= self.R.fx(o["count"]):
                self.note(c, status="closed", fill=str(got), closed_t=self.clock(), by="fills")
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(got), status="by its fills")

    def resolve(self, reads=1):
        """Every order of ours gone from the resting orders: closed by its fills where they fill it whole (whole); else
        its record read - closed with its fill where it rests no more, live where it rests. One with no record waits:
        its key takes no bid and its money is counted at its most (at_risk), and it holds and stops nothing; its
        window ended PRUNE_LOST_S before, no fill of it can be listed any more, and it is closed with the fills it has
        (TZ-77)."""
        self.whole()
        for c, o in list(self.orders.items()):
            if o.get("status") != "gone" or not o.get("oid"):
                continue
            f = self.find_order(o["ticker"], oid=o["oid"], reads=reads)
            if f is not None and f.get("status") != "resting":
                fill = self.R.fr(f.get("fill_count_fp")) or Fr(0)
                self.note(c, status="closed", fill=str(fill), closed_t=self.clock())
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(fill), status=f.get("status"))
            elif f is not None:
                self.note(c, status="live")
            elif self.clock() > o.get("wend", self.clock()) + PRUNE_LOST_S:
                got = self.ingested().get(o["oid"], (Fr(0), Fr(0)))[0]
                self.note(c, status="closed", fill=str(got), closed_t=self.clock(), by="window")
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(got), status="no record")
            elif self.clock() - o.get("gone_t", self.clock()) > PENDING_MAX_S and "norec" not in o:
                self.note(c, norec=self.clock())
                self.j.write("norecord", coid=c, ticker=o["ticker"], oid=self.K.mask(o["oid"]),
                             s=round(self.clock() - o["gone_t"]))

    def unanswered(self):
        """Every order sent whose answer was lost - its request met a refusal or a restart: looked up by its client id,
        and lost where it is not found."""
        for c, o in list(self.orders.items()):
            if o.get("status") in ("sent", "unknown"):
                f = self.find_order(o["ticker"], coid=c)
                if f is None:
                    self.note(c, status="lost", why="sent, its answer lost, and not found")
                else:
                    self.adopt(c, f)

    def confirm(self, positions):
        """Each order's fill as the venue records it - a live order's in the resting orders, a closed one's final -
        against the fills of it ingested; each market's position against the fills on it. What stands apart, and since
        when, is `mismatch`; `late` what has stood so past PENDING_MAX_S - past LAG_MAX_S where Kalshi's own lag
        explains it: a fill its order's record already counts, a position gone whole with its settlement not yet
        listed, a position on a market where an order of ours is open or its fills not all listed; `lag` the markets
        whose rows Kalshi still owes - these, and every order gone with no record - beside which the cash may stand
        apart, each with the instant its missing rows may be as old as: the order's own (TZ-77)."""
        ing, now, apart, moving, owed = self.ingested(), self.clock(), {}, set(), {}

        def agree(what, ok, lag):
            if not ok:
                apart[what] = (self.mismatch[what][0] if what in self.mismatch else now, lag)

        def owe(o):
            owed[o["ticker"]] = min(owed.get(o["ticker"], now), o.get("t", now))

        for c, o in self.orders.items():
            if o.get("status") in OPEN:
                moving.add(o["ticker"])
            if o.get("status") == "gone":
                owe(o)
            if not o.get("oid") or o.get("status") not in ("live", "closed") or o.get("by"):
                continue
            venue = self.R.fx(o.get("fill") if o["status"] == "closed" else o.get("seen_fill")) or Fr(0)
            got = ing.get(o["oid"], (Fr(0), Fr(0)))[0]
            if got < venue:
                moving.add(o["ticker"])
                owe(o)
            agree("order " + c, got == venue if o["status"] == "closed" else got >= venue, got < venue)
        if positions is None:
            apart.update({w: v for w, v in self.mismatch.items() if w.startswith("position ")})
        else:
            net = collections.defaultdict(lambda: Fr(0))
            for f in self.fills.values():
                net[f["ticker"]] += f["count"] if f["side"] == "yes" else -f["count"]
            for t in set(net) | set(positions):
                if t not in self.settles:
                    p = positions.get(t) or Fr(0)
                    agree("position " + t, p == net.get(t, Fr(0)), p == 0 or t in moving)
        for w, (since, lag) in apart.items():
            if lag and w.startswith("position "):
                owed.setdefault(w[9:], since)
        self.mismatch, self.lag = apart, owed
        self.late = sorted(w for w, (since, lag) in apart.items()
                           if now - since > (LAG_MAX_S if lag else PENDING_MAX_S))

    def reconcile(self):
        """The cash of subaccount SUB against B0 less OUT plus BACK, within the tolerance. A read apart strikes only
        while both the venue's fills and settlements and the cash stand where they stood at the read before and
        Kalshi owes no row that could explain it (lag, SIZE a market at most; TZ-77) - records or cash in motion are
        its lag, which clears itself, as a deposit does not (map section 7 items 226 and 238 (2)). RECON_STRIKES such
        reads since the last that reconciled hold the unit, until a read reconciles (TZ-71), however long (TZ-77).
        Returns whether this read reconciled, or stood apart by no more than those rows: None where the cash was not
        read or an order's answer is unknown."""
        if any(o.get("status") in ("sent", "unknown") for o in self.orders.values()):
            return None
        self.balance = self.read_balance()
        if self.balance is not None:             # the cash as Kalshi reports it, for the Boss's messages (TZ-72)
            self.st["cash"], self.st["cash_t"] = str(self.balance), self.clock()
        ok, diff = self.R.recon_reading(self.balance, self.b0(), self.led(), len(self.fills) + len(self.settles))
        counts = (len(self.fills), len(self.settles))
        if ok is False:
            ok = self.owes(diff)
            still = counts == self.last_counts and self.balance == self.last_balance and not ok
            if still:
                self.strikes["recon"] += 1
            self.j.write("recon", ok=False, diff=str(diff), strikes=self.strikes["recon"], lag=not still)
            if still and self.strikes["recon"] >= RECON_STRIKES:
                self.hold("UNRECONCILED", str(diff), "на %s $" % self.R.usd_signed(diff, 4))
        elif ok:
            self.strikes["recon"] = 0
        self.last_counts, self.last_balance = counts, self.balance
        return ok

    def owes(self, diff):
        """Whether the rows Kalshi still owes (lag) could explain the cash apart by `diff`: SIZE a market at most, over
        the tolerance (TZ-77)."""
        return bool(self.lag) and abs(diff) <= SIZE * len(self.lag) + RECON_TOL + self.R.CENTICENT * (
            len(self.fills) + len(self.settles))

    def hold(self, reason, detail="", said=""):
        """The hold: every resting order of subaccount SUB cancelled, the hold and its ground recorded in the state, the
        Boss told once, without a sound - it asks nothing of him; `said` his words for the detail. No order is placed
        and no listing read while it stands; a ledger read whole ends it (ledger_cycle). One hold at a time: its first
        ground is the one told."""
        if self.st.get("hold") is not None:
            return
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        self.st["hold"] = {"t": self.clock(), "reason": reason, "detail": detail, "cancel_all": r.status}
        self.j.write("hold", reason=reason, detail=detail, cancel_all=r.status)
        self.save()
        self.report("KM1 · пауза: %s%s. %s, новых нет; купленное держится. Бот сверяется каждую минуту и продолжит "
                    "сам — от вас ничего не нужно." % (
                        HELD.get(reason, reason), " " + said if said else "", "Заявки сняты" if r.status == 204 else
                        "Снять заявки пока не удалось, бот повторит"), silent=True)

    def unhold(self):
        h = self.st.pop("hold")
        self.j.write("unhold", reason=h.get("reason"), s=round(self.clock() - h["t"], 1))
        self.due["scan"] = 0                 # its bids are placed again at once
        self.save()
        self.report("KM1 · пауза снята через %d мин: всё сошлось. Бот снова ставит заявки." % math.ceil(
            (self.clock() - h["t"]) / 60), silent=True)

    def room(self):
        """Whether `/` has the room to go on: over DISK_FLOOR, and ROOM_OVER more to end a hold made for it."""
        over = ROOM_OVER if (self.st.get("hold") or {}).get("reason") == "DISK" else 0
        return self.R.disk_available() >= DISK_FLOOR + over

    def queue(self, resting):
        """The queue position of each resting order of ours, read once, at the first ledger read that lists it -
        recorded, deciding nothing."""
        want = [c for c, o in self.orders.items() if o.get("status") == "live" and o.get("oid") in resting and
                "q0" not in o]
        if not want:
            return
        r = self.call("GET", "/portfolio/orders/queue_positions", query={"subaccount": SUB})
        rows = r.doc.get("queue_positions") if r.status == 200 and isinstance(r.doc, dict) else None
        if not isinstance(rows, list):
            self.j.write("queue", http=r.status)
            return
        q = {x.get("order_id"): self.R.fr(x.get("queue_position_fp")) for x in rows if isinstance(x, dict)}
        for c in want:
            if q.get(self.orders[c]["oid"]) is not None:
                self.note(c, q0=str(q[self.orders[c]["oid"]]), q0_t=self.clock())

    def ledger_cycle(self):
        """The venue's records of the account read whole, ingested and confirmed, the cash reconciled. Unread for
        PENDING_MAX_S, or apart too long (late), they hold the unit; read whole with nothing late, the cash
        reconciled, the clock and the room held, they end a hold; while one stands, every bid still on the book is
        cancelled again. The fills are read back to the oldest order whose rows Kalshi still owes (lag; TZ-77)."""
        start = self.st["start_ts"]
        fills = self.read_fills(max(start - 60, min([self.st.get("fills_ts", start), *self.lag.values()]) - 3600))
        settles = self.read_settles(max(start - 60, self.st.get("settles_ts", start) - 86400))
        positions = self.read_positions()
        resting = self.read_resting()
        if fills is None or settles is None or resting is None:
            self.j.write("ledger", read=False)
            if self.clock() - self.read_t > PENDING_MAX_S:
                raise Wait("READ", "")
            return
        self.read_t, was = self.clock(), self.st.get("hold")
        self.unanswered()
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(self.st.get("fills_ts", start), max(f["t"] for f in fills))
        if settles:
            self.st["settles_ts"] = max(self.st.get("settles_ts", start), max(s["t"] for s in settles))
        self.resting = resting
        self.sweep(resting)
        self.resolve()
        self.confirm(positions)
        self.positions = positions if positions is not None else self.positions
        self.queue(resting)
        ok = self.reconcile()
        if self.late:
            self.hold("UNCONFIRMED", self.late[0])
        elif ok is True and self.st.get("hold") is not None and not self.strikes["clock"] and self.room():
            self.unhold()
        if resting and was is not None and self.st.get("hold") is was:       # its cancel not taken before: again
            r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
            self.j.write("cancel_all", http=r.status, resting=len(resting))
        self.prune()
        led = self.led()
        if led["realized"] >= self.ceil() - 1:
            raise Stop("LOSS", "the realized loss %s USD at its stop %s" % (self.R.usd(led["realized"]),
                                                                           self.R.usd(self.ceil() - 1)))
        self.check()
        self.save()

    def positions_held(self):
        return self.R.positions_of(self.held(), self.fills, self.settles)

    def check(self):
        """KM1's reading at every CHECK_EVERY units final an hour before now: EARN reported once, NO EARN stops the
        unit."""
        ys = [u[3] for u in self.R.units_of(self.positions_held(), self.clock())]
        rd = self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        while len(ys) >= rd["n"] + CHECK_EVERY and rd["verdict"] == "UNDECIDABLE":
            n = rd["n"] + CHECK_EVERY
            le, ln, verdict = self.R.check_reading(self.T, ys, n)
            rd.update({"n": n, "earn": format(le, "f"), "no_earn": format(ln, "f"), "verdict": verdict,
                       "at": self.clock()})
            self.j.write("reading", n=n, earn=rd["earn"], no_earn=rd["no_earn"], verdict=verdict)
            self.save()
            if verdict == "EARN":
                self.report("KM1 · проверка после %d единиц: EARN — бот зарабатывает на своих исполнениях (ошибка не "
                            "больше 1 из 400). Бот продолжает; следующий шаг — за Архитектором." % n)
            elif verdict == "NO EARN":
                raise Stop("NO EARN", "KM1 read NO EARN at %d units" % n)

    # -- the attestation, the floor and the reports ----------------------------------------------------------------

    def attest_cycle(self):
        """The location attestation's end - the account's, which every key of it shares (Kalshi's changelog,
        2026-08-16): as this key reads it where Kalshi answers, else as the attestation's reader wrote it within
        ATTEST_FRESH_S (attest_of; TZ-71) - Sports, Elections and Entertainment while it holds ATTEST_MARGIN_S ahead;
        neither read, or an account that never attested, and they are left out. An end later than every end read
        before it is the Boss's renewal, told him once with a sound; the reminders before an end are remind's
        (TZ-72)."""
        prev = self.st.get("attest_last", self.st.get("attest_exp"))
        r = self.call("GET", "/api_keys")
        if r.status == 200 and isinstance(r.doc, dict):
            exp = r.doc.get("api_key_region_expiration_ts")
            self.st["attest_exp"] = exp if isinstance(exp, (int, float)) and not isinstance(exp, bool) else None
            self.st["attest_src"] = "key"
        else:
            self.st["attest_exp"], self.st["attest_src"] = attest_of(self.R.load_json(self.paths.attest), self.clock())
        self.st["attest_read"] = r.status
        exp = self.st.get("attest_exp")
        if num(exp):
            if num(prev) and exp > prev:
                self.report("KM1 · подтверждение местоположения обновлено — действует до %s. Всё в порядке." %
                            clock_text(exp, self.clock()))
            self.st["attest_last"] = max(exp, prev) if num(prev) else exp
        self.j.write("attest", exp=exp, http=r.status, src=self.st.get("attest_src"))

    def remind(self):
        """The location attestation's reminders, each with a sound and once an end (TZ-72): a day and three hours
        before it ends - each moved back out of Batumi's night (quiet) - and at the cut-off, ATTEST_MARGIN_S before
        it, when Sports, Elections and Entertainment are cancelled and skipped; the latest one due alone, those before
        it counted told. And a hold still standing HOLD_MAX_S after it began, told once more, without a sound (TZ-77).
        No request."""
        exp, now, h = self.st.get("attest_exp"), self.clock(), self.st.get("hold")
        if h is not None and not h.get("told") and now - h["t"] >= HOLD_MAX_S:
            h["told"] = True
            self.report("KM1 · пауза длится уже %d мин: %s. Бот ждёт дальше и продолжит сам — от вас ничего не нужно." % (
                (now - h["t"]) // 60, HELD.get(h.get("reason"), HELD["UNRECONCILED"])), silent=True)
        if not num(exp):
            return
        due = [s for s, at in (("day", quiet(exp - REMIND_S)), ("3h", quiet(exp - REMIND_LAST_S)),
                               ("off", exp - self.R.ATTEST_MARGIN_S)) if now >= at]
        rem = self.st.setdefault("reminded", [])
        if not due or "%s/%s" % (exp, due[-1]) in rem:
            return
        rem.extend("%s/%s" % (exp, s) for s in due if "%s/%s" % (exp, s) not in rem)
        end, cut = clock_text(exp, now), clock_text(exp - self.R.ATTEST_MARGIN_S, now)
        if due[-1] == "off":
            self.report("KM1 · подтверждение местоположения в Kalshi %s %s: заявки на спорт, выборы и развлечения "
                        "сняты и не ставятся, пока вы не подтвердите его в приложении Kalshi." % (
                            "истекло" if now >= exp else "истекает", end))
        else:
            self.report("KM1 · через %d ч, %s, истекает подтверждение местоположения в Kalshi. Подтвердите его в "
                        "приложении Kalshi — иначе в %s бот снимет заявки на спорт, выборы и развлечения." % (
                            int((exp - now + 1800) // 3600), end, cut))

    def health(self):
        """The room on `/`: under DISK_FLOOR a hold; under ROOM_WARN over it the Boss told, once a day (TZ-77)."""
        avail, day = self.R.disk_available(), int(self.clock() // 86400)
        if avail < DISK_FLOOR:
            self.hold("DISK", "%d bytes available on /" % avail, "— %s ГБ" % self.R.usd(Fr(avail, 10 ** 9)))
        elif avail < DISK_FLOOR + ROOM_WARN and self.st.get("room_day") != day:
            self.st["room_day"] = day
            self.report("KM1 · на диске сервера бота осталось %s ГБ. Ниже %s ГБ бот встанет на паузу. Попросите "
                        "архитектора студии освободить место." % (self.R.usd(Fr(avail, 10 ** 9)),
                                                                  self.R.usd(Fr(DISK_FLOOR, 10 ** 9))))

    def report(self, text, silent=False):
        """One message to the Boss's pinned chat, without a sound where `silent` or in his night: True where Telegram
        took it; a refusal journalled, never raised."""
        try:
            self.tg.send(text, silent=silent or asleep(self.clock()))
            return True
        except self.R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            return False

    def tally(self):
        """KM1's positions from its own ledger (positions_held), no request: the settled - their count, those won and
        their result, revenue less cost and fee, with their contracts - and the open, their count and their cost
        (TZ-72)."""
        ps = self.positions_held()
        done = [p for p in ps if p["settled"] is not None]
        return {"n": len(done), "won": sum(1 for p in done if p["revenue"] > p["cost"]),
                "result": sum((p["revenue"] - p["cost"] for p in done), Fr(0)),
                "count": sum((p["count"] for p in done), Fr(0)), "open_n": len(ps) - len(done),
                "open": sum((p["cost"] for p in ps if p["settled"] is None), Fr(0))}

    def mark(self, t):
        """A digest's mark, from which the next digest counts: the instant `t` and the settled positions' count,
        those won and their result as they stand (TZ-72)."""
        x = self.tally()
        return {"t": t, "n": x["n"], "won": x["won"], "result": str(x["result"])}

    def cash_parts(self, x):
        """Subaccount SUB's cash as Kalshi reported it at the reconciliation's last read - with that read's instant
        where it is older than CASH_FRESH_S - and its sum with the positions held at their cost, each as text; (None,
        None) before the first read (TZ-72). No request."""
        cash, at, now = self.R.fx(self.st.get("cash")), self.st.get("cash_t"), self.clock()
        if cash is None or not num(at):
            return None, None
        old = "" if now - at <= CASH_FRESH_S else " — прочитан %s" % clock_text(at, now)
        return "%s $%s" % (self.R.usd(cash), old), "%s $" % self.R.usd(cash + x["open"])

    def reading_line(self):
        """KM1's reading in words: the verdict of its last check; or none yet, the units final now and the next
        check, with the last check's capitals where one was made (TZ-72). No request."""
        rd = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        n, v = rd.get("n", 0), rd.get("verdict")
        if v == "EARN":
            return "Проверка: EARN после %d единиц — заработок доказан (ошибка не больше 1 из 400)" % n
        if v == "NO EARN":
            return "Проверка: NO EARN после %d единиц — бот остановлен" % n
        units = len(self.R.units_of(self.positions_held(), self.clock()))
        thr = format(self.T.threshold(), ".2f").replace(".", ",")
        return "Проверка: решения пока нет; единиц готово %d, следующая проверка — на %d%s" % (
            units, n + CHECK_EVERY, " · после %d: EARN %s / NO EARN %s из %s" % (
                n, (rd.get("earn") or "0")[:4].replace(".", ","), (rd.get("no_earn") or "0")[:4].replace(".", ","),
                thr) if n else "")

    def digest_text(self, slot):
        """The results digest (TZ-72): the cash, the positions held at their cost and their sum against the cash at
        the start; the settled since the last digest's mark and since the start - their count, won and lost, and their
        result; the sum at risk against the ceiling; the reading; and, while the attestation leaves them out, that.
        From the unit's own records; no request."""
        R, now, x = self.R, self.clock(), self.tally()
        m = self.st.get("digest_mark") if isinstance(self.st.get("digest_mark"), dict) else {}
        dn, dw, r0 = x["n"] - m.get("n", 0), x["won"] - m.get("won", 0), R.fx(m.get("result")) or Fr(0)
        cash, total = self.cash_parts(x)
        start = self.st.get("start_ts", 0)
        lines = ["KM1 · сводка на %s" % clock_text(slot, now),
                 "Баланс на Kalshi: %s" % (cash or "ещё не прочитан"),
                 "Купленное ждёт расчёта: %d поз. на %s $ по цене покупки" % (x["open_n"], R.usd(x["open"])),
                 "Всего: %s (на старте %s $)" % (total or "—", R.usd(self.b0())),
                 "С %s: рассчитано %d — выиграли %d, проиграли %d; итог %s $" % (
                     clock_text(m.get("t", start), now), dn, dw, dn - dw, R.usd_signed(x["result"] - r0)),
                 "С запуска %s: рассчитано %d — выиграли %d, проиграли %d; итог %s $%s" % (
                     R.utc(start)[8:10] + "." + R.utc(start)[5:7], x["n"], x["won"], x["n"] - x["won"],
                     R.usd_signed(x["result"]), " · на контракт %s ¢" % R.usd_signed(x["result"] / x["count"] * 100)
                     if x["count"] else ""),
                 "Под риском: %s $ из лимита %s $" % (R.usd(self.at_risk()), R.usd(self.ceil(), 0)),
                 self.reading_line()]
        if self.st.get("hold") is not None:
            lines.append("Пауза с %s: %s" % (clock_text(self.st["hold"]["t"], now), HELD.get(
                self.st["hold"].get("reason"), HELD["UNRECONCILED"])))
        exp, src = self.st.get("attest_exp"), self.st.get("attest_src")
        if not (num(exp) and now < exp - R.ATTEST_MARGIN_S):
            lines.append("Спорт, выборы, развлечения пропускаются: %s" % (
                "подтвердите местоположение в приложении Kalshi" if num(exp) or src == "never attested" else
                "срок подтверждения местоположения не прочитан (%s)" % src))
        return "\n".join(lines)

    def status_text(self):
        """«Статус»: the positions not yet settled by their count and their sum, never their list - the Boss's request
        of 2026-12-07 - and the cash line beside them (TZ-72). No request."""
        if not self.loaded:              # a start whose reads Kalshi has not served: no figure to give yet (TZ-77)
            return "KM1 · Kalshi · счёт ещё не прочитан: Kalshi не отвечает. Бот ждёт и начнёт сам."
        R, x = self.R, self.tally()
        exp = self.st.get("attest_exp")
        live = [o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"]
        on_book = sum((R.fx(o["count"]) * R.fx(o["price"]) for o in live), Fr(0))
        cash, total = self.cash_parts(x)
        mean = x["result"] / x["count"] if x["count"] else None
        lines = ["KM1 · Kalshi · заявки на фаворита 0,80–0,95 по лучшей цене покупки, по 0,10 контракта",
                 "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
                 R.utc(self.st.get("start_ts", 0))[:16].replace("T", " "),
                 "Баланс на Kalshi: %s" % ("%s · с купленным %s (на старте %s $)" % (cash, total, R.usd(self.b0()))
                                           if cash else "ещё не прочитан"),
                 "Заявок на книге: %d, в них до %s $" % (len(live), R.usd(on_book)),
                 "Открытых позиций: %d, в них %s $" % (x["open_n"], R.usd(x["open"])),
                 "Рассчитано: %d — выиграли %d, проиграли %d" % (x["n"], x["won"], x["n"] - x["won"]),
                 "Итог рассчитанных: %s $ · на контракт %s ¢ (KM0: +2,72 ¢)" % (
                     R.usd_signed(x["result"]), R.usd_signed(mean * 100) if mean is not None else "—"),
                 "Под риском: %s $ из лимита %s $" % (R.usd(self.at_risk()), R.usd(self.ceil(), 0)),
                 self.reading_line(),
                 "Сверка с балансом: %s" % (
                     "пауза с %s: %s" % (clock_text(self.st["hold"]["t"], self.clock()), HELD.get(
                         self.st["hold"].get("reason"), HELD["UNRECONCILED"]))
                     if self.st.get("hold") is not None else "да" if self.strikes["recon"] == 0 else
                     "расходится, %d чтения" % self.strikes["recon"]),
                 "Спорт, выборы, развлечения: %s" % (
                     "до %s UTC" % R.utc(exp - R.ATTEST_MARGIN_S)[:16].replace("T", " ")
                     if isinstance(exp, (int, float)) and self.clock() < exp - R.ATTEST_MARGIN_S else "пропускаются")]
        return "\n".join(lines)

    def open_lines(self, limit=OPEN_SHOWN):
        """The positions not yet settled, for the Boss to watch at a stop (his decision of 2026-12-06; «Статус» names
        their count and sum alone since TZ-72): the first `limit` by the day of their end and their ticker - market,
        side, contracts, mean price - and the count of the rest; none where nothing is open. From the unit's own
        ledger; no request."""
        ps = sorted((p for p in self.positions_held() if p["settled"] is None), key=lambda p: (p["day"], p["ticker"]))
        if not ps:
            return []
        R = self.R
        found = ["", "Купленное, ещё не рассчитано (%d) — держится до расчёта:" % len(ps)]
        side = {"yes": "да", "no": "нет"}
        found += ["%s · %s · %s контр. по %s $" % (p["ticker"], side.get(p["side"], str(p["side"])), R.usd(p["count"]),
                                                  R.usd(p["price"])) for p in ps[:limit]]
        if len(ps) > limit:
            found.append("… и ещё %d" % (len(ps) - limit))
        return found

    def names(self, tickers):
        """The markets' names as Kalshi's own pages show them, one read, at most NAME_MAX letters each, with the part of
        the event that names the game or the day: {ticker: name}; a market not read is absent."""
        r = self.k.call("GET", "/markets", query={"tickers": ",".join(tickers), "limit": 100})
        found, rows = {}, r.doc.get("markets") if r.status == 200 and isinstance(r.doc, dict) else None
        for m in rows if isinstance(rows, list) else ():
            title, sub = (" ".join(str(m.get(k) or "").replace("**", "").split()) for k in ("title", "yes_sub_title"))
            if title and isinstance(m.get("ticker"), str):
                found[m["ticker"]] = "%s [%s]" % ((title if not sub or sub in title else "%s · %s" % (title, sub))[
                    :NAME_MAX], self.R.event_part(m["ticker"]))
        return found

    def trades_text(self):
        """«Сделки»: the trades themselves, for the Boss, whose app shows no numbered subaccount (TZ-77) - the last
        day's settled, their count, won, lost and sum; the last TRADES_DONE settled and the last TRADES_OPEN bought
        and waiting, newest first: the instant, the market's name, the side and its price, the result. From the
        unit's own ledger, and one read of the names; it changes nothing."""
        if not self.loaded:
            return self.status_text()
        R, now, ps, bought = self.R, self.clock(), self.positions_held(), {}
        for f in self.fills.values():
            bought[f["ticker"]] = max(bought.get(f["ticker"], 0), f["t"])
        done = sorted((p for p in ps if p["settled"] is not None), key=lambda p: -p["settled"])
        wait = sorted((p for p in ps if p["settled"] is None), key=lambda p: -bought[p["ticker"]])
        day = [p["revenue"] - p["cost"] for p in done if p["settled"] > now - 86400]
        shown = [p["ticker"] for p in done[:TRADES_DONE] + wait[:TRADES_OPEN]]
        name = self.names(shown) if shown else {}

        def line(t, p, tail=""):
            u, b = (datetime.datetime.fromtimestamp(float(t) + x, datetime.timezone.utc) for x in (0, BATUMI_S))
            return "%s (%s) %s — «%s» по %s $%s" % (
                u.strftime("%d.%m %H:%M"), b.strftime("%H:%M"), name.get(p["ticker"], p["ticker"]),
                {"yes": "да", "no": "нет"}.get(p["side"], p["side"]), R.usd(p["price"]), tail)

        won = sum(1 for x in day if x > 0)
        lines = ["KM1 · сделки, по 0,10 контракта · время UTC, в скобках Батуми",
                 "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                     len(day), won, len(day) - won, R.usd_signed(sum(day, Fr(0)))), "",
                 "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))]
        lines += [line(p["settled"], p, " → %s %s $" % (
            "выиграла" if p["revenue"] > p["cost"] else "проиграла", R.usd_signed(p["revenue"] - p["cost"], 4)))
            for p in done[:TRADES_DONE]]
        lines += ["", "Куплено, ждёт расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))]
        lines += [line(bought[p["ticker"]], p) for p in wait[:TRADES_OPEN]]
        return "\n".join(lines)

    def digests(self):
        """The hour's counts into the journal, no message - the hourly digest and the day's summary gone; the results
        digest at each of DIGEST_HOURS UTC, without sound, once a slot, the next counting from the last Telegram
        took (TZ-72). No request."""
        now = self.clock()
        h = int(now // 3600)
        if self.st.get("hour") is None:
            self.st["hour"] = h
        if h > self.st["hour"]:
            if self.hour:
                self.j.write("hour", t0=self.st["hour"] * 3600, **dict(self.hour))
            self.hour = collections.Counter()
            self.st["hour"] = h
        slot = slot_of(now)
        if not num(self.st.get("digest_slot")):
            self.st["digest_slot"] = slot
        if slot > self.st["digest_slot"]:
            if self.report(self.digest_text(slot), silent=True):
                self.st["digest_mark"] = self.mark(slot)     # the next counts from the last the Boss received
            self.st["digest_slot"] = slot

    # -- Telegram: the Boss's commands ----------------------------------------------------------------------------

    def poll(self, wait):
        """The pinned chat's commands since the last read: «Стоп» sets the stop, «Статус», /start and «Сделки»
        answer."""
        if wait == 0 and self.clock() < self.due["tg"]:
            return
        self.due["tg"] = self.clock() + TG_POLL_S
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except self.R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            if wait:
                self.sleep(min(wait, 5))
            return
        if not ups:
            return
        self.st["tg_offset"] = max(u.get("update_id", 0) for u in ups if isinstance(u, dict)) + 1
        for _uid, cmd in self.R.chat_commands(ups, self.tg.chat):
            self.j.write("command", cmd=cmd)
            if cmd == "stop":
                self.stop_reason = "Стоп"
            elif cmd in ("status", "start"):
                self.report(self.status_text())
            elif cmd == "trades":
                self.report(self.trades_text())
        self.save()

    # -- the stop --------------------------------------------------------------------------------------------------

    def stop(self, reason, detail=""):
        """Every resting order of subaccount SUB cancelled and read gone, the stop record written, the Boss told.
        Returns 3, the exit systemd does not restart."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = self.resting_gone()
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "cancel_all": r.status, "resting_gone": gone,
               "code_sha256": code_sha()}
        self.R.write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = reason
        self.save()
        label = {"drill": "проверка кнопки «Стоп» пройдена", "Стоп": "кнопка «Стоп»",
                 "reprove": "проверка новой версии кода"}.get(reason, reason)
        self.report("KM1 остановлен: %s%s. Его заявки сняты; купленное держится до расчёта; новых заявок нет. Запуск "
                    "снова — только на хосте.\n\n%s" % (label, (" — " + detail) if detail and reason not in (
                        "drill", "reprove") else "", "\n".join([self.status_text()] + self.open_lines())))
        return 3

    def resting_gone(self):
        """The resting orders of subaccount SUB read until none is listed, at most READS reads READ_GAP_S apart: the
        read that listed none, or None."""
        for n in range(READS):
            q = self.k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
            if q.status == 200 and isinstance(q.doc, dict) and not q.doc.get("orders"):
                return n + 1
            self.sleep(READ_GAP_S)
        return None

    def shutdown(self):
        """systemd's stop: every resting order of subaccount SUB cancelled and read gone, and no stop record - the
        unit starts again where systemd starts it. Returns 0."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = self.resting_gone()
        self.j.write("term", cancel_all=r.status, resting_gone=gone)
        self.save()
        self.report("KM1 выключен на хосте: его заявки %s; купленное держится до расчёта." % (
            "сняты" if gone else "сняты не подтверждённо — Kalshi ещё показывает их"))
        return 0

    # -- the run ---------------------------------------------------------------------------------------------------

    @property
    def K(self):
        return RULES["k"]

    def load_venue(self):
        """The venue's records since the unit's start, read whole: every order sent with no answer looked up by its
        client id, the resting orders swept, the fills and settlements ingested, every order gone resolved."""
        self.unanswered()
        start = self.st["start_ts"]
        resting, fills, settles = self.read_resting(), self.read_fills(start - 60), self.read_settles(start - 60)
        if fills is None or settles is None or resting is None:
            raise Wait("READ", "")
        self.read_t = self.clock()
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(f["t"] for f in fills)
        if settles:
            self.st["settles_ts"] = max(s["t"] for s in settles)
        self.resting = resting
        self.sweep(resting)
        self.resolve()

    def step(self):
        """One turn of the loop; a state met in it that ends by itself holds the unit (Wait), its reports and the
        Boss's commands going on (TZ-77)."""
        try:
            self.turn()
        except Wait as w:
            self.hold(w.reason, w.detail)
            self.idle()

    def idle(self):
        """A turn with nothing read of the venue: the reports, the state, the Boss's commands, a short poll."""
        self.digests()
        self.remind()
        self.save()
        self.due["tg"] = 0
        self.poll(TG_POLL_S)

    def begin(self):
        """The venue's records read at the start (load_venue): while Kalshi does not serve them, refuses the key or the
        clock is off, the unit holds and reads them again every LEDGER_S, the Boss's commands and systemd's stop read
        between (TZ-77)."""
        while True:
            try:
                self.load_venue()
                self.loaded = True
                return
            except Wait as w:
                self.hold(w.reason, w.detail)
            t = self.clock()
            while self.clock() - t < LEDGER_S:
                self.remind()
                self.save()
                self.due["tg"] = 0
                self.poll(TG_POLL_S)
                if self.stop_reason:
                    raise Stop(self.stop_reason)
                self.term_check()

    def turn(self):
        """One turn of the loop: the commands, the ledger, the books, the scan, the attestation, the floor and the
        reports when each is due; then a short poll of the chat until the next is due."""
        now = self.clock()
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        if now >= self.due["ledger"]:
            self.due["ledger"] = now + LEDGER_S
            self.ledger_cycle()
        if self.clock() >= self.due["book"]:
            self.due["book"] = self.clock() + BOOK_S
            self.book_cycle()
        if self.clock() >= self.due["scan"]:
            self.due["scan"] = self.clock() + SCAN_S
            self.scan_pass()
        if self.clock() >= self.due["attest"]:
            self.due["attest"] = self.clock() + ATTEST_S
            self.attest_cycle()
        if self.clock() >= self.due["health"]:
            self.due["health"] = self.clock() + HEALTH_S
            self.health()
        if self.series_dirty:
            self.save_series()
            self.series_dirty = False
        self.digests()
        self.remind()
        self.save()
        wait = min(self.due["ledger"], self.due["book"], self.due["scan"]) - self.clock()
        if wait >= 1:
            self.due["tg"] = 0
            self.poll(int(min(wait, TG_POLL_S)))
        elif wait > 0:
            self.sleep(wait)

    def run(self, max_loops=None):
        """The unit's loop until a stop. Returns 3 after a stop."""
        try:
            self.st["digest_slot"] = slot_of(self.clock())       # no digest of a slot passed while it was down
            self.begin()
            if not isinstance(self.st.get("digest_mark"), dict):
                self.st["digest_mark"] = self.mark(self.clock())
            self.st.pop("cash", None)            # a cash read before this start is not shown beside the positions
            self.st.pop("cash_t", None)          # read now: the reconciliation's first read shows it
            self.j.write("start", b0=self.st["b0"], ceil=self.st["ceil"], orders=len(self.orders),
                         fills=len(self.fills), settles=len(self.settles), code_sha256=code_sha())
            out("SERVE start: %d orders, %d live, %d fills, %d settlements, at risk %s" % (
                len(self.orders), len([o for o in self.orders.values() if o.get("status") == "live"]),
                len(self.fills), len(self.settles), self.R.usd(self.at_risk())))
            self.report("KM1 запущен: ставит заявки на покупку фаворита по его лучшей цене покупки в 0,80–0,95, по "
                        "0,10 контракта, и держит купленное до расчёта. Лимит %s $. Кнопки: «Стоп», «Статус», «Сделки».\n\n%s"
                        % (self.R.usd(self.ceil(), 0), self.status_text()))
            loops = 0
            while max_loops is None or loops < max_loops:
                loops += 1
                self.step()
            return 0
        except Term:
            return self.shutdown()
        except Stop as s:
            return self.stop(s.reason, s.detail)

# ---- the host: its identity, KH - K2's reading of it ---------------------------------------------------------------


def assert_kalshi_host():
    K, _T, R = frozen()
    keys = R.host_keys()
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)], keys,
                         os.path.isdir(ETC))
    return all(checks.values()), checks

# ---- the modes -----------------------------------------------------------------------------------------------------


def run_cmd(argv, timeout=60):
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout,
                        env=dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER=""))
    return cp.returncode, cp.stdout, cp.stderr


def print_checks(name, checks):
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("%s %s: %d of %d" % (name, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return ok


def mode_host():
    ok, checks = assert_kalshi_host()
    print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def load_key(paths):
    K, _T, R = frozen()
    kid = (R.read_text(paths.keyid, "") or "").strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % paths.keyid
    assert R.private_file_ok(paths.key), "BLOCKED: %s: %s" % (paths.key, R.file_state(paths.key))
    with open(paths.key, encoding="ascii") as fh:
        seed = K.seed_of(fh.read())
    assert K.public_pem(K.ed_public(seed)) == R.read_text(paths.pub), "BLOCKED: the key's two halves differ"
    return kid, seed


def open_venue(paths, transport=None, tg_transport=None, need_tg=True):
    K, T, R = frozen(paths.svc if os.path.isdir(paths.svc) else None)
    kid, seed = load_key(paths)
    k = K.Kalshi(transport or R.Link(K_HOST), kid, seed)
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths)) if need_tg else None
    return K, T, k, tg


def ready_flow(paths, k, tg, K):
    """G-READY's reads and checks. Returns (ok, checks, facts)."""
    R, f = k2(), {}
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    keys = k.call("GET", "/api_keys")
    f["api_keys"] = keys.status
    if keys.status == 200 and isinstance(keys.doc, dict):
        mine = [x for x in keys.doc.get("api_keys") or [] if isinstance(x, dict) and x.get("api_key_id") == k.key_id]
        f["key"] = {x: mine[0].get(x) for x in ("name", "scopes", "subaccount")} if mine else None
        exp = keys.doc.get("api_key_region_expiration_ts")
        f["attest_exp"] = exp if isinstance(exp, (int, float)) else None
    else:
        f["key"], f["attest_exp"] = None, None
        f["api_keys_said"] = (K.said(keys.doc) if keys.doc else str(keys.err))[:200]
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    rows = sb.doc.get("subaccount_balances") if sb.status == 200 and isinstance(sb.doc, dict) else None
    f["subaccounts"] = sorted({x.get("subaccount_number") for x in rows if isinstance(x, dict)}) if isinstance(
        rows, list) else None
    f["cash"] = R.sub_cash(rows, SUB, R.SHARD)
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
    f["resting"] = len(rest.doc.get("orders") or []) if rest.status == 200 and isinstance(rest.doc, dict) else None
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 1000, "subaccount": SUB})
    f["positions"] = len(pos.doc.get("market_positions") or []) if pos.status == 200 and isinstance(
        pos.doc, dict) else None
    try:
        f["bot"] = bool(tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    checks = {"R1 the exchange trading": f["trading"],
              "R2 this key restricted to subaccount %d: Kalshi's listing of subaccount balances holds its rows alone"
              % SUB: f["subaccounts"] == [SUB],
              "R3 subaccount %d's cash on shard 0 at least %s USD" % (SUB, R.usd(LIMIT, 0)): f["cash"] is not None
              and f["cash"] >= LIMIT,
              "R4 no resting order of subaccount %d" % SUB: f["resting"] == 0,
              "R5 no open position of subaccount %d" % SUB: f["positions"] == 0,
              "R6 the bot answers, its chat pinned": f["bot"]}
    return all(checks.values()), checks, f


def facts_line(f):
    return {x: (str(v) if isinstance(v, Fr) else v) for x, v in f.items()}


def mode_ready(paths=P, transport=None, tg_transport=None):
    if transport is None:
        k2().floors()
    K, _T, k, tg = open_venue(paths, transport, tg_transport)
    ok, checks, f = ready_flow(paths, k, tg, K)
    out("API KEYS read by this key: status %s%s; the attestation %s" % (
        f["api_keys"], (", this key listed %s" % f["key"]) if f.get("key") else (
            ", %s" % f.get("api_keys_said", "this key not listed")),
        k2().utc(f["attest_exp"]) if f.get("attest_exp") else "unread: Sports, Elections and Entertainment left out"))
    out("ACCOUNT %s" % facts_line(f))
    return 0 if print_checks("G-READY", checks) else 4


def mode_find_chat(paths=P, tg_transport=None, wait_s=1800, sleep=time.sleep, clock=time.time):
    """The one private chat that sent /start among the bot's updates, read every 30 s for at most wait_s: pinned
    into chat-id by exclusive create, and told so."""
    R = k2()
    if os.path.exists(paths.chat):
        out("CHAT pinned already: %s" % R.file_state(paths.chat))
        return 0
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), None)
    me = tg.call("getMe")
    out("BOT is_bot %s" % me.get("is_bot"))
    t_end = clock() + wait_s
    while True:
        chats = R.start_chats(tg.call("getUpdates", allowed_updates=["message"]))
        if len(chats) == 1:
            R.write_private(paths.chat, ("%d\n" % chats[0]).encode())
            tg.chat = chats[0]
            tg.send("KM1 подключён к этому чату. Отсюда — отчёты и кнопки «Стоп» и «Статус».")
            out("CHAT pinned: one private chat sent /start; %s" % R.file_state(paths.chat))
            return 0
        assert len(chats) < 2, "BLOCKED: %d private chats sent /start; none pinned" % len(chats)
        if clock() >= t_end:
            out("CHAT none sent /start within %d s" % wait_s)
            return 4
        sleep(30)


def new_state(b0, clock):
    return {"v": 1, "start_ts": int(clock()), "b0": str(b0), "ceil": str(min(LIMIT, b0)), "limit": str(LIMIT),
            "size": SIZE_TEXT, "code_sha256": code_sha(), "reading": {"n": 0, "verdict": "UNDECIDABLE"}}


def cross_try(u, o, tries=2):
    """G-CROSS: a post-only bid of SIZE at the favourite's ask on the market of a bid of ours, by the unit's own order
    path - the venue must refuse it, and nothing fill. Where it rests instead - the book moved - it is cancelled by its
    id at once and tried again, at most `tries` times. Returns (pass, what each try became)."""
    seen = []
    for _n in range(tries):
        b = u.books([o["ticker"]]).get(o["ticker"])
        px = cross_price(o["side"], b) if b is not None else None
        if px is None or not (0 < px < 1):
            seen.append("no ask")
            continue
        what = u.place(o["key"], o["ticker"], o["event"], o["series"], o["wend"], o["side"], px, SIZE, kind="cross")
        seen.append(what)
        if what == "crossed":
            return True, seen
        if what == "live":
            u.cancel(u.orders[u.last_coid], "prove cross")
            continue
        return False, seen
    return False, seen


def final_reads(u, rec, reads=READS):
    """After the run's own stop: every order of this run's final by its record, the fills and settlements ingested, its
    fills confirmed by the orders' records and the positions, nothing else apart but by Kalshi's own lag (confirm), and
    the cash reconciled, or apart by no more than the rows Kalshi owes (owes; TZ-77) - at most `reads` reads
    BALANCE_GAP_S apart. An order of before this run's whose record Kalshi does not list, or whose answer was lost,
    waits, as the unit lets it."""
    R = u.R
    start, ok_n, diff = u.st["start_ts"], None, None
    mine = {w for c, o in u.orders.items() if o.get("t", 0) >= rec["t"] for w in (
        "order " + c, "position " + o["ticker"])}
    for n in range(1, reads + 1):
        for c, o in list(u.orders.items()):
            if o.get("status") in ("live", "gone") and o.get("oid"):
                f = u.find_order(o["ticker"], oid=o["oid"], reads=1)
                if f is not None and f.get("status") != "resting":
                    u.note(c, status="closed", fill=str(R.fr(f.get("fill_count_fp")) or Fr(0)), closed_t=u.clock())
        fills, settles, positions = u.read_fills(start - 60), u.read_settles(start - 60), u.read_positions()
        u.ingest(fills or [], settles or [])
        u.whole()
        u.confirm(positions)
        agree = None not in (fills, settles, positions) and not [w for w, (_since, lag) in u.mismatch.items()
                                                                 if not lag or w in mine]
        closed = not [o for c, o in u.orders.items() if o.get("status") in OPEN and (
            "order " + c in mine or o["status"] not in ("gone", "lost"))]
        okr, diff = R.recon_reading(u.read_balance(), u.b0(), u.led(), len(u.fills) + len(u.settles))
        if agree and closed and (okr or okr is False and u.owes(diff)):
            ok_n = n
            break
        u.sleep(BALANCE_GAP_S)
    rec["final_reads"], rec["diff"] = ok_n, None if diff is None else str(diff)
    return ok_n is not None


def order_path(u, rec, sleep):
    """The order path, by the unit's own code: one pass of the scan placing at most PROVE_ORDERS bids on free keys -
    G-POST; each read resting - G-REST; a post-only bid at the favourite's ask refused - G-CROSS; one bid cancelled by
    its id and read gone, its record final - G-CANCEL. The prove's and the reprove's, one implementation."""
    R = u.R
    n0 = set(u.orders)
    u.scan_pass()
    bids = [o for c, o in u.orders.items() if c not in n0 and o.get("kind") == "bid" and
            o.get("status") in OPEN + ("closed",)]
    live = [o for o in bids if o["status"] == "live"]
    rec["bids"] = [{x: o.get(x) for x in ("ticker", "side", "price", "count", "status", "series", "category")}
                   for o in bids]
    rec["G-POST"] = bool(live)
    for o in bids:
        out("PROVE bid on %s %s at %s: %s" % (o["ticker"], o["side"], o["price"], o["status"]))
    listed = None
    if live:
        for n in range(1, READS + 1):
            resting = u.read_resting() or {}
            if all(o["oid"] in resting for o in live):
                listed = n
                break
            sleep(READ_GAP_S)
    rec["rest_reads"], rec["G-REST"] = listed, listed is not None
    if rec["G-REST"]:
        rec["G-CROSS"], rec["cross"] = cross_try(u, live[0])
        o = live[0]
        red = u.cancel(o, "prove") if u.orders[o["coid"]]["status"] == "live" else None
        gone = final = None
        if red is not None:
            for n in range(1, READS + 1):
                if o["oid"] not in (u.read_resting() or {o["oid"]: 1}):
                    gone = n
                    break
                sleep(READ_GAP_S)
            for n in range(1, READS + 1):
                fo = u.find_order(o["ticker"], oid=o["oid"], reads=1)
                if fo is not None and fo.get("status") != "resting" and R.fr(fo.get("fill_count_fp")) == \
                        R.fx(o["count"]) - red:
                    final = n
                    break
                sleep(READ_GAP_S)
        rec["cancel"] = {"reduced": None if red is None else str(red), "gone_reads": gone, "final_reads": final}
        rec["G-CANCEL"] = red is not None and gone is not None and final is not None


def prove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE: G-READY; Telegram; the state begun; one scan by the unit's own code placing at most PROVE_ORDERS bids
    - G-POST; each read resting - G-REST; a post-only bid at the favourite's ask refused - G-CROSS; one bid cancelled
    by its id and read gone, its record final - G-CANCEL; the unit's own loop until the Boss's «Стоп» - G-STOP; every
    order's record final, the fills confirmed and the cash reconciled - G-LEDGER; where a bid filled meanwhile, its
    fill confirmed - G-FILL - and its fee at or under Kalshi's taker model - G-FEE. Each ask of the Boss printed
    before it is sent. Returns the record."""
    R = k2()
    rec = {"code_sha256": code_sha(), "t": clock()}
    ok, checks, f = ready_flow(paths, k, tg, K)
    rec["ready"], rec["facts"] = dict(checks), facts_line(f)
    print_checks("G-READY", checks)
    if not ok:
        rec["pass"] = False
        return rec
    tg.send("KM1 · проверка связи: бот на хосте в Стокгольме говорит с этим чатом.")
    assert not os.path.exists(paths.state), "BLOCKED: a state stands already"
    st = new_state(f["cash"], clock)
    st["attest_exp"] = f.get("attest_exp")
    R.write_private(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep, max_orders=PROVE_ORDERS)
    u.st["tg_offset"] = None
    try:
        u.load_venue()
        order_path(u, rec, sleep)
        u.save()
        stop_ok, t_ask, asked = False, clock(), False
        if all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL")):
            asked = True
            ask = ("KM1 · проверка кнопки «Стоп»: нажмите «Стоп» в течение 30 минут. Бот снимет свои заявки, "
                   "остановится и запишет остановку; затем его запустят снова на хосте.")
            out("ASK the Boss in Telegram: %s" % ask)
            tg.send(ask)
            t_ask = clock()
            u.due["scan"] = clock() + SCAN_S
            while clock() - t_ask < drill_wait and not u.stop_reason:
                u.step()
        if u.stop_reason == "Стоп":
            u.stop("drill", "проверка кнопки")
            sr = R.stop_record(paths) or {}
            stop_ok = sr.get("reason") == "drill" and sr.get("cancel_all") == 204 and sr.get(
                "resting_gone") is not None
            rec["drill_s"] = round(sr.get("t", 0) - t_ask, 1)
        else:                            # no bid of the prove's left resting where it fails
            u.stop("prove", "no «Стоп» within the drill's wait" if asked else "a check before the drill failed")
        rec["G-STOP"] = stop_ok
        rec["G-LEDGER"] = stop_ok and final_reads(u, rec)
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.stop(s.reason, s.detail)
        rec["G-STOP"], rec["G-LEDGER"] = False, False
    fs = list(u.fills.values())
    mults = {o["oid"]: R.fx(o["mult"]) for o in u.orders.values() if o.get("oid")}
    rec["fills"] = [{"ticker": x["ticker"], "side": x["side"], "count": str(x["count"]), "price": str(x["price"]),
                     "fee": str(x["fee"]), "model": str(R.fee_model(x["price"], x["count"], mults.get(x["oid"], 1)))}
                    for x in fs]
    rec["G-FILL"] = None if not fs else bool(rec.get("G-LEDGER"))
    rec["G-FEE"] = None if not fs else all(Fr(0) <= x["fee"] <= R.fee_model(x["price"], x["count"],
                                                                           mults.get(x["oid"], 1)) + R.CENTICENT
                                           for x in fs)
    u.save()
    rec["pass"] = all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER")) and \
        rec["G-FILL"] is not False and rec["G-FEE"] is not False
    return rec


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep,
               drill_wait=DRILL_WAIT_S):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    R = k2()
    R.floors() if transport is None else None
    R.ensure_dir(paths.var)
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if R.proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    try:
        rec = prove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep, drill_wait=drill_wait)
    except Exception:                    # no bid of the prove's left resting on an error
        k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        raise
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                               default=str) + "\n").encode())
    for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER", "G-FILL", "G-FEE"):
        v = rec.get(g)
        out("%s %s" % (g, "PASS" if v else "none - no bid filled in the prove" if v is None and g in (
            "G-FILL", "G-FEE") else "FAIL"))
    out("PROVE record prove-%d.json: bids %s; cross %s; cancel %s; fills %s; final reads %s, the cash less the "
        "unit's money %s; drill %s s" % (n, rec.get("bids"), rec.get("cross"), rec.get("cancel"), rec.get("fills"),
                                         rec.get("final_reads"), rec.get("diff"), rec.get("drill_s")))
    out("G-PROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep):
    """G-REPROVE (TZ-71): this code proved over KM1's own state before it serves it, the state, its orders and its
    reading carried on. Q1 to Q6 read; the order path by the unit's own code - G-POST, G-REST, G-CROSS, G-CANCEL
    (order_path); the unit's own stop - every resting order of subaccount SUB cancelled and read gone, its stop record
    written - G-STOP; then every order's record final, the fills confirmed and the cash reconciled, at most
    REPROVE_READS reads BALANCE_GAP_S apart - G-LEDGER. Its stop is the same code «Стоп» runs, which TZ-64's drill
    proved on the Boss's press; its trigger, the chat's poll, this code leaves unchanged. Returns the record."""
    R = k2()
    rec = {"code_sha256": code_sha(), "t": clock(), "kind": "reprove"}
    st = R.load_json(paths.state) or {}
    prior = [r for r in (R.load_json(p_) or {} for p_ in R.prove_paths(paths))
             if r.get("pass") is True and r.get("code_sha256") != rec["code_sha256"]]
    sx = k.call("GET", "/exchange/status")
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    rows = sb.doc.get("subaccount_balances") if sb.status == 200 and isinstance(sb.doc, dict) else None
    subs = sorted({x.get("subaccount_number") for x in rows if isinstance(x, dict)}) if isinstance(rows, list) else None
    try:
        bot = bool(tg.call("getMe").get("is_bot"))
    except R.TgError:
        bot = False
    checks = {"Q1 the exchange trading": sx.status == 200 and isinstance(sx.doc, dict) and
              sx.doc.get("trading_active") is True,
              "Q2 this key restricted to subaccount %d: Kalshi's listing of subaccount balances holds its rows alone"
              % SUB: subs == [SUB],
              "Q3 the unit's state: its start, B0 and ceiling": isinstance(st.get("start_ts"), int) and
              bool(st.get("b0")) and bool(st.get("ceil")),
              "Q4 a prove of an earlier code of KM1's read PASS": bool(prior),
              "Q5 no stop record stands": R.stop_record(paths) is None,
              "Q6 the bot answers, its chat pinned": bot}
    rec["checks"], rec["prior"] = dict(checks), sorted({r.get("code_sha256") for r in prior})
    if not print_checks("G-REPROVE Q", checks):
        rec["pass"] = False
        return rec
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep, max_orders=PROVE_ORDERS)
    try:
        u.load_venue()
        if u.st.get("hold") is not None:     # a hold the code before this one left, ended where a whole read agrees
            u.ledger_cycle()
        order_path(u, rec, sleep)
        u.save()
        u.stop("reprove", "the reprove's own stop")
        sr = R.stop_record(paths) or {}
        rec["G-STOP"] = sr.get("reason") == "reprove" and sr.get("cancel_all") == 204 and sr.get(
            "resting_gone") is not None
        rec["G-LEDGER"] = rec["G-STOP"] and final_reads(u, rec, REPROVE_READS)
    except (Stop, Wait) as s_:
        rec["stop"] = "%s %s" % (s_.reason, s_.detail)
        u.stop(s_.reason, s_.detail)
        rec["G-STOP"], rec["G-LEDGER"] = False, False
    u.save()
    rec["ledger"] = {"orders": len(u.orders), "pruned": u.pruned, "fills": len(u.fills),
                     "settlements": len(u.settles), "at_risk": str(u.at_risk())}
    rec["pass"] = all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER"))
    return rec


def mode_reprove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    R = k2()
    R.floors() if transport is None else None
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if R.proved(paths, code_sha()):
        out("G-REPROVE read PASS for this code already: not run again")
        return 0
    try:
        rec = reprove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep)
    except Exception:                    # no bid of the reprove's left resting on an error
        k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        raise
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                               default=str) + "\n").encode())
    for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER"):
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("REPROVE record prove-%d.json: prior %s; bids %s; cross %s; cancel %s; final reads %s, the cash less the "
        "unit's money %s; ledger %s" % (n, [x[:12] for x in rec.get("prior", [])], rec.get("bids"), rec.get("cross"),
                                        rec.get("cancel"), rec.get("final_reads"), rec.get("diff"),
                                        rec.get("ledger")))
    out("G-REPROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def clear_stop(paths, tg_transport=None):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    R = k2()
    rec = R.stop_record(paths)
    assert rec is not None, "no stop record stands"
    R.ensure_dir(paths.stops)
    n = len([x for x in os.listdir(paths.stops) if x.endswith(".json")]) + 1
    name = {"Стоп": "stop"}.get(rec.get("reason")) or re.sub(r"[^A-Za-z0-9]+", "-", str(rec.get("reason"))).strip("-")
    dest = os.path.join(paths.stops, "%d-%s.json" % (n, name or "stop"))
    os.rename(paths.stop, dest)
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))
    ups = tg.updates(None, 0)
    st = R.load_json(paths.state) or {}
    if ups:
        st["tg_offset"] = max(u["update_id"] for u in ups if isinstance(u, dict)) + 1
        tg.updates(st["tg_offset"], 0)
    R.write_atomic(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    out("CLEARED the stop record %s into %s; the chat read past %s update(s)" % (rec.get("reason"), dest,
                                                                                 len(ups or [])))
    return 0


def order_states(path):
    """Each order's status, key, market, side and fill from orders.jsonl, read line by line - status's counts, every
    order of the unit's record counted, its memory a few fields an order. Pure but for the file read."""
    found = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                if ln.strip():
                    r = json.loads(ln)
                    d = found.setdefault(r["coid"], {})
                    d.update({x: r[x] for x in ("status", "key", "ticker", "side", "fill") if x in r})
    return found


def mode_status(paths=P):
    R = k2()
    st = R.load_json(paths.state) or {}
    orders = order_states(paths.orders)
    status = collections.Counter(o.get("status") for o in orders.values())
    by = collections.defaultdict(list)
    for o in orders.values():
        by[o.get("key")].append(o)
    keys = collections.Counter(key_state(os_)[0] for os_ in by.values())
    out("STATUS started %s; b0 %s; ceiling %s; orders %s; keys %s; scans %s; reading %s; attestation read %s, %s, "
        "ends %s; hold %s; stop %s" % (R.utc(st["start_ts"]) if st.get("start_ts") else "never", st.get("b0"),
                                      st.get("ceil"), dict(status), dict(keys), st.get("scans"), st.get("reading"),
                                      st.get("attest_read"), st.get("attest_src"),
                                      R.utc(st["attest_exp"]) if isinstance(st.get("attest_exp"), (int, float))
                                      else None, st.get("hold"), (R.stop_record(paths) or {}).get("reason")))
    return 0


def mode_unit(label):
    rc, so, se = run_cmd(["systemctl", "show", UNIT, "-p", "LoadState", "-p", "ActiveState", "-p", "SubState",
                          "-p", "Result", "-p", "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p",
                          "UnitFileState", "-p", "MemoryPeak", "-p", "ActiveEnterTimestamp"])
    out("UNIT %s %s" % (label, " ".join(so.split())))
    R = k2()
    same = os.path.exists(UNIT_FILE) and R.read_text(UNIT_FILE) == R.read_text(os.path.join(SVC, UNIT))
    out("UNIT FILE %s byte for byte the service's copy: %s" % (UNIT_FILE, same))
    return 0


def mode_serve(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, max_loops=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    R = k2()
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if transport is None:
        ok, checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
        R.floors()
        signal.signal(signal.SIGTERM, _term)
    assert R.proved(paths, code_sha()) or transport is not None, "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts") and st.get("b0") and st.get("ceil"), \
        "BLOCKED: no state of the unit's"
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep)
    try:
        rc = u.run(max_loops=max_loops)
    except Exception:
        u.j.write("error", trace=traceback.format_exc()[-2000:])
        try:                             # its bids are not left on the book while no code of its reads them
            r = u.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
            cancelled = r.status == 204
            u.j.write("cancel_all", http=r.status)
        except Exception as exc:
            cancelled = False
            u.j.write("cancel_all", error=str(exc)[:200])
        u.report("KM1: ошибка в работе — его заявки %s; systemd перезапустит его через минуту." % (
            "сняты" if cancelled else "снять не удалось, он прочтёт их после перезапуска"))
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi and Telegram --------------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


def two(x):
    return "%.2f" % float(x)


class KFake:
    """Kalshi's Trade API as KM1's restricted key meets it, and Telegram's Bot API, in process: Ed25519 signatures
    verified; the key locked to subaccount 1 - a read naming another refused 403, the listing of subaccount balances
    its rows alone, as TZ-63 measured; the order books others' orders and ours; a post-only bid that would cross
    refused, as Kalshi's order-errors page says; a resting order listed only after `olag` reads of the orders, and one
    cancelled still listed resting for as many, as TZ-58 read; a fill of ours moving the cash at once and listed
    after `lag` reads of the fills; a settlement credited at once and listed after `slag` reads, as map item 226
    measured; and GET /api_keys refused or answered as `keys` says - unmeasured, both served. For TZ-77: the record of
    an order in `norec` listed nowhere once it rests no more, as Kalshi did for more than ten minutes on 2026-12-19;
    the account's reads in `down` answered 503; Kalshi's clock `skew` s from the host's."""

    def __init__(self, clock, K, pub, kid, cash=Fr(50), chat=777002, lag=1, olag=2, slag=2, keys="refused"):
        self.clock, self.K, self.pub, self.kid, self.chat = clock, K, pub, kid, chat
        self.cash, self.markets, self.series, self.books = cash, [], {}, {}
        self.orders, self.fills, self.settles, self.positions = [], [], [], {}
        self.k2_orders = [{"order_id": "k2-rest-0001", "ticker": "K2-E1-M", "status": "resting"}]
        self.lag, self.olag, self.slag, self.keys = lag, olag, slag, keys
        self.attest = int(clock()) + 7 * 86400
        self.trading, self.fail_next, self.refuse = True, None, {}
        self.on_balance, self.listing = [], None    # TZ-71: a credit at a read of the cash; a listing made page by page
        self.reads = collections.Counter()
        self.log, self.on_poll, self.unnamed, self.boom = [], [], [], None
        self.updates, self.sent, self.uid, self.tg_down = [], [], 100, False
        self.norec, self.down, self.skew = set(), set(), 0

    def reply(self, status, doc):
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(self.clock() + self.skew, usegmt=True)}, data, None, 3

    def err(self, status, code, details=""):
        return self.reply(status, {"error": {"code": code, "message": code.replace("_", " "), "details": details}})

    def expire(self):
        for o in self.orders:
            if o["status"] == "resting" and self.clock() >= o["_exp"]:
                o["status"] = "canceled"
                o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))

    def shown(self, o):
        """An order as the orders' listing shows it at this read: absent before `olag` reads, a change seen late."""
        st = None
        if o["order_id"] in self.norec and o["status"] != "resting":
            return None
        for at, s in o["_hist"]:
            if at <= self.reads["orders"]:
                st = s
        if st is None:
            return None
        d = {k: v for k, v in o.items() if not k.startswith("_")}
        d["status"] = st
        d["fill_count_fp"], d["remaining_count_fp"] = two(o["_fill"]), two(o["_rem"] if st == "resting" else 0)
        return d

    def levels(self, ticker):
        """A market's book: others' bids and ours on each side."""
        b = self.books.get(ticker, {"yes": {}, "no": {}})
        yes, no = dict(b["yes"]), dict(b["no"])
        for o in self.orders:
            if o["ticker"] == ticker and o["status"] == "resting":
                side, p = (yes, o["_y"]) if o["side"] == "bid" else (no, 1 - o["_y"])
                side[p] = side.get(p, Fr(0)) + o["_rem"]
        return yes, no

    def kalshi(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        ql = urllib.parse.parse_qs(qs)
        q = {k: v[-1] for k, v in ql.items()}
        p = path[len(K_PREFIX):]
        self.log.append((method, p, qs))
        self.reads["signed"] += 1
        if h.get("KALSHI-ACCESS-KEY") != self.kid:
            return self.err(401, "authentication_error")
        if self.reads["signed"] <= 60 and not self.K.ed_verify(self.pub, self.K.pre_sign(
                h.get("KALSHI-ACCESS-TIMESTAMP", ""), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", ""))):
            return self.err(401, "authentication_error")
        if self.fail_next == (method, p):
            self.fail_next = None
            raise OSError(104, "connection reset")
        if self.boom == (method, p):
            self.boom = None
            raise ValueError("a fault of the stand-in's, which no code of the unit's catches")
        self.expire()
        if method == "GET" and p in self.down:
            return self.err(503, "service_unavailable")
        doc = json.loads(body.decode("utf-8")) if body else {}
        if p.startswith("/portfolio/") and p != "/portfolio/subaccounts/balances" and "subaccount" not in q and \
                "subaccount" not in doc:
            self.unnamed.append((method, p))     # served all the same: a restricted key defaults to its subaccount
        if "subaccount" in q and q["subaccount"] != "1" or "subaccount" in doc and doc["subaccount"] != 1:
            return self.err(403, "subaccount_is_restricted_by_API_key")
        if method == "GET" and p == "/exchange/status":
            return self.reply(200, {"trading_active": self.trading, "exchange_index_statuses": [
                {"exchange_index": 0, "trading_active": self.trading}]})
        if method == "GET" and p == "/api_keys":
            if self.keys == "refused":
                return self.err(403, "permission_denied", "this API key is restricted to a single sub-account")
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "name": "km1-stockholm", "subaccount": 1,
                                                  "scopes": ["read", "write::trade"]}],
                                    "api_key_region_expiration_ts": self.attest})
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            if self.on_balance:
                self.on_balance.pop(0)()
            return self.reply(200, {"subaccount_balances": [{"subaccount_number": 1, "exchange_index": 0,
                                                             "balance": "%.6f" % float(self.cash)}]})
        if method == "GET" and p == "/portfolio/orders":
            self.reads["orders"] += 1
            rows = [d for d in (self.shown(o) for o in self.orders) if d and q.get("ticker") in (None, d["ticker"])
                    and q.get("status") in (None, d["status"])]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/orders/queue_positions":
            return self.reply(200, {"queue_positions": [{"order_id": o["order_id"], "market_ticker": o["ticker"],
                                                         "queue_position_fp": two(o["_q"])}
                                                        for o in self.orders if o["status"] == "resting"]})
        if method == "GET" and p == "/portfolio/positions":
            return self.reply(200, {"market_positions": [{"ticker": t, "position_fp": two(v)} for t, v in
                                                         sorted(self.positions.items()) if v], "cursor": ""})
        if method == "GET" and p == "/portfolio/fills":
            self.reads["fills"] += 1
            rows = [{k: v for k, v in f.items() if not k.startswith("_")} for f in self.fills
                    if f["_seen"] <= self.reads["fills"] and f["ts"] >= int(q.get("min_ts", 0))]
            return self.reply(200, {"fills": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            self.reads["settles"] += 1
            rows = [{k: v for k, v in s.items() if not k.startswith("_")} for s in self.settles
                    if s["_seen"] <= self.reads["settles"]]
            return self.reply(200, {"settlements": rows, "cursor": ""})
        if method == "GET" and p == "/markets" and self.listing is not None:
            pages, make = self.listing
            i = int(q.get("cursor") or 0)
            return self.reply(200, {"markets": make(i), "cursor": str(i + 1) if i + 1 < pages else ""})
        if method == "GET" and p == "/markets":
            if "tickers" in q:           # the markets by name, settled ones among them (TZ-77)
                return self.reply(200, {"cursor": "", "markets": [m for m in self.markets
                                                                  if m["ticker"] in q["tickers"].split(",")]})
            start = int(q.get("cursor") or 0)
            page = self.markets[start:start + int(q.get("limit", 1000))]
            nxt = start + len(page)
            return self.reply(200, {"markets": page, "cursor": str(nxt) if nxt < len(self.markets) else ""})
        if method == "GET" and p == "/markets/orderbooks":
            obs = []
            for t in ql.get("tickers", []):
                yes, no = self.levels(t)
                obs.append({"ticker": t, "orderbook_fp": {
                    "yes_dollars": [["%.4f" % float(x), two(s)] for x, s in sorted(yes.items()) if s > 0],
                    "no_dollars": [["%.4f" % float(x), two(s)] for x, s in sorted(no.items()) if s > 0]}})
            return self.reply(200, {"orderbooks": obs})
        if method == "GET" and p.startswith("/series/"):
            s = urllib.parse.unquote(p[len("/series/"):])
            return self.reply(200, {"series": self.series[s]}) if s in self.series else self.err(404, "not_found")
        if method == "POST" and p == "/portfolio/events/orders":
            return self.order(doc)
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders:
                if o["status"] == "resting":
                    o["status"] = "canceled"
                    o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))
            return self.reply(204, None)
        if method == "DELETE" and p.startswith("/portfolio/events/orders/"):
            oid = urllib.parse.unquote(p.rsplit("/", 1)[1])
            hit = [o for o in self.orders if o["order_id"] == oid and o["status"] == "resting"
                   and q.get("market_ticker") == o["ticker"]]
            if not hit:
                return self.err(404, "not_found")
            o = hit[0]
            o["status"] = "canceled"
            o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))
            return self.reply(200, {"order_id": oid, "client_order_id": o["client_order_id"],
                                    "reduced_by": two(o["_rem"]), "ts_ms": 1})
        return self.err(404, "not_found", p)

    def order(self, b):
        t = b["ticker"]
        if t in self.refuse:
            st, code, det = self.refuse[t]
            return self.err(st, code, det)
        assert b["time_in_force"] == "good_till_canceled" and b["post_only"] is True and b["subaccount"] == 1 and \
            b["cancel_order_on_pause"] is True and isinstance(b["expiration_time"], int) and \
            b["expiration_time"] > self.clock(), b
        if any(o["client_order_id"] == b["client_order_id"] and o["status"] == "resting" for o in self.orders):
            return self.err(409, "order_already_exists")
        yes, no = self.levels(t)
        y, count = Fr(b["price"]), Fr(b["count"])
        if (b["side"] == "bid" and no and y >= 1 - max(no)) or (b["side"] == "ask" and yes and y <= max(yes)):
            return self.err(400, "invalid_order", "post only cross")
        n = len(self.orders) + 1
        oid = "%08x-0000-4000-8000-%012x" % (0xcad5ba00 + n, n)
        side_lv, px = (yes, y) if b["side"] == "bid" else (no, 1 - y)
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": t,
                            "side": b["side"], "book_side": b["side"], "outcome_side": "yes" if b["side"] == "bid"
                            else "no", "yes_price_dollars": "%.4f" % float(y), "status": "resting",
                            "initial_count_fp": two(count), "subaccount_number": 1, "_y": y, "_fill": Fr(0),
                            "_rem": count, "_exp": b["expiration_time"], "_q": side_lv.get(px, Fr(0)),
                            "_hist": [(self.reads["orders"] + self.olag, "resting")]})
        return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": "0.00",
                                "remaining_count": two(count), "ts_ms": 1})

    def hit(self, ticker, count, taker=False):
        """A taker sells the favourite into a resting bid of ours on `ticker`: it fills at its own price, the cash
        moves at once, the fill listed after `lag` reads; no fee on a maker's fill of a quadratic series."""
        o = [x for x in self.orders if x["ticker"] == ticker and x["status"] == "resting"][-1]
        c = min(count, o["_rem"])
        o["_fill"] += c
        o["_rem"] -= c
        if o["_rem"] == 0:
            o["status"] = "executed"
            o["_hist"].append((self.reads["orders"], "executed"))
        side = "yes" if o["side"] == "bid" else "no"
        px = o["_y"] if side == "yes" else 1 - o["_y"]
        self.cash -= c * px
        self.positions[ticker] = self.positions.get(ticker, Fr(0)) + (c if side == "yes" else -c)
        self.fills.append({"fill_id": "f-%d" % (len(self.fills) + 1), "trade_id": "x", "order_id": o["order_id"],
                           "ticker": ticker, "market_ticker": ticker, "outcome_side": side, "book_side": o["side"],
                           "count_fp": two(c), "yes_price_dollars": "%.4f" % float(o["_y"]),
                           "no_price_dollars": "%.4f" % float(1 - o["_y"]), "is_taker": taker,
                           "fee_cost": "0.000000", "created_time": iso(self.clock()), "ts": int(self.clock()),
                           "exchange_index": 0, "subaccount_number": 1, "_seen": self.reads["fills"] + self.lag})
        return c

    def settle(self, ticker, result):
        pos = self.positions.pop(ticker, Fr(0))
        won = (pos > 0 and result == "yes") or (pos < 0 and result == "no")
        rev = int(abs(pos) * 100) if won else 0
        self.cash += Fr(rev, 100)
        self.settles.append({"ticker": ticker, "event_ticker": ticker.rsplit("-", 1)[0], "market_result": result,
                             "revenue": rev, "settled_time": iso(self.clock()), "fee_cost": "0.0000",
                             "exchange_index": 0, "_seen": self.reads["settles"] + self.slag})

    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name = path_qs.rsplit("/", 1)[1]
        params = json.loads(body.decode("utf-8")) if body else {}
        if name == "getMe":
            return self.tg_ok({"id": 2, "is_bot": True, "first_name": "KM1"})
        if name == "getUpdates":
            if params.get("timeout") and self.on_poll:
                self.on_poll.pop(0)()
            off = params.get("offset")
            rows = [u for u in self.updates if off is None or u["update_id"] >= off]
            if off is not None:
                self.updates = [u for u in self.updates if u["update_id"] >= off]
            if not rows and params.get("timeout"):
                self.clock.sleep(params["timeout"])
            return self.tg_ok(rows)
        if name == "sendMessage" and self.tg_down:     # TZ-72: Telegram refusing, as its Bot API answers a 502
            return 200, {}, b'{"ok": false, "error_code": 502, "description": "Bad Gateway"}', None, 1
        if name == "sendMessage":
            assert params["chat_id"] == self.chat
            self.sent.append((params["text"], params.get("disable_notification")))
            return self.tg_ok({"message_id": len(self.sent)})
        return 404, {}, b'{"ok": false, "error_code": 404}', None, 1

    def tg_ok(self, result):
        return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1

    def push(self, text, chat=None, kind="private"):
        self.uid += 1
        self.updates.append({"update_id": self.uid, "message": {"text": text, "chat": {
            "id": self.chat if chat is None else chat, "type": kind}}})


def syn(ticker, now, yb, ya, end_in=7200, close_in=None, early=False, shard=0, status="active"):
    """A listing's market: its quote, its close, and for a game its expected end before its close."""
    m = {"ticker": ticker, "event_ticker": ticker.rsplit("-", 1)[0], "market_type": "binary", "status": status,
         "exchange_index": shard, "close_time": iso(now + (close_in if close_in is not None else end_in)),
         "yes_bid_dollars": yb, "yes_ask_dollars": ya}
    if early:
        m["expected_expiration_time"] = iso(now + end_in)
    return m


def remove_tree(root):
    for d, sub, files in os.walk(root, topdown=False):
        for f in files:
            os.remove(os.path.join(d, f))
        for s in sub:
            os.rmdir(os.path.join(d, s))
    os.rmdir(root)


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
        """A flow under its own mode's audit policy, as its host runs it - never under the selftest's, which writes
        wherever its temporary tree lies (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    here = os.path.dirname(os.path.abspath(__file__))
    K, T, R = frozen(here)
    # the frozen files: TZ-58's Ed25519 against RFC 8032's first vector, the loader, K2's constants
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a" and
       K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1")
    ok(K.pre_sign("1796000000123", "GET", "/trade-api/v2/portfolio/fills?min_ts=1") ==
       b"1796000000123GET/trade-api/v2/portfolio/fills", "the pre-sign text drops the query")
    ok(load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], ["ALPHA_INV"], {}).ALPHA_INV == 400,
       "a frozen constant by name")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["k2"][0]), "0" * 64, ["WINDOW_S"], {})),
       "a frozen file at another hash refused")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["k2"][0]), FROZEN["k2"][1], ["ledger"], {})),
       "a frozen rule whose names its environment lacks refused")
    ok(len(K2_NAMES) == 71 and (R.WINDOW_S, R.LATE_S, R.CLOSE_GUARD_S, R.LOOKAHEAD_S, R.SHARD, R.ATTEST_MARGIN_S,
                                R.SETTLE_LAG_S, R.CENTICENT, R.TAKER) ==
       (86400, 21600, 60, 604800, 0, 3600, 3600, Fr(1, 10000), Fr(7, 100)) and
       R.ATTESTED == ("Sports", "Elections", "Entertainment"), "K2's rules and constants, 71 names")
    # KM1's terms
    ok((LO, HI, SPREAD_MAX, SIZE, LIMIT, SUB, FEE_TYPES, PRE_LO) ==
       (Fr(4, 5), Fr(19, 20), Fr(1, 20), Fr(1, 10), Fr(50), 1, ("quadratic",), Fr(7, 10)), "the terms")
    ok((M_E, M_N, D_E, D_N, CAP_E, CAP_N, CHECK_EVERY) ==
       (Fr(1, 2), Fr(101, 200), Fr(1, 100), Fr(1, 100), Fr(1), Fr(100, 99), 100), "the reading's constants, K2's")
    ok(MEM_FLOOR == 230208000 and DISK_FLOOR == 2247483648 and (SCAN_S, BOOK_S, LEDGER_S, READS) == (300, 5, 60, 30),
       "the floors and the cadences")
    # the book and KM1's bid
    now = 1796100000

    def bk(yes, no):
        return book_of({"yes_dollars": [[a, b] for a, b in yes], "no_dollars": [[a, b] for a, b in no]})
    b1 = bk([("0.8500", "40.00"), ("0.8600", "12.00")], [("0.1100", "30.00"), ("0.1200", "8.00")])
    ok(b1 == ({Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)}, {Fr(11, 100): Fr(30), Fr(12, 100): Fr(8)}), "the book read")
    ok(book_of({"yes_dollars": [["x", "1"]], "no_dollars": []}) is None and book_of({"yes_dollars": []}) is None and
       book_of(None) is None, "an unreadable book")
    ok(target(b1) == ("yes", Fr(86, 100)), "Yes at its best bid")
    ok(target(bk([("0.0700", "20.00")], [("0.9000", "5.00")])) == ("no", Fr(9, 10)), "No at its best bid")
    ok(target(bk([("0.8400", "9.00")], [("0.1000", "9.00")])) is None, "a spread above 0.05")
    ok(target(bk([("0.8500", "9.00")], [("0.1500", "9.00")])) is None and
       target(bk([("0.8600", "9.00")], [("0.1500", "9.00")])) is None, "a locked or crossed book")
    ok(target(bk([("0.8600", "0.05")], [("0.1200", "9.00")])) is None, "under SIZE of others' at the price")
    ok(target(bk([("0.8600", "9.00")], [])) is None, "a one-sided book")
    ok(target(bk([("0.9500", "9.00")], [("0.0400", "9.00")])) is None and
       target(bk([("0.8000", "9.00")], [("0.1800", "9.00")])) == ("yes", Fr(4, 5)), "0.95 is out, 0.80 is in")
    alone = bk([("0.8500", "40.00"), ("0.8600", "0.10")], [("0.1200", "8.00")])
    ok(target(alone, own=("yes", Fr(86, 100), SIZE)) == ("yes", Fr(85, 100)) and
       target(bk([("0.8600", "12.10")], [("0.1200", "8.00")]), own=("yes", Fr(86, 100), SIZE)) == ("yes",
                                                                                                Fr(86, 100)),
       "alone at our level we leave it; beside others we stay")
    ok(target(bk([("0.0700", "9.00")], [("0.8900", "5.00"), ("0.9000", "0.10")]), own=("no", Fr(9, 10), SIZE)) ==
       ("no", Fr(89, 100)), "our No bid taken out of the No side")
    body = order_body("T-1-A", "km1-x", "yes", Fr(86, 100), SIZE, 1796103600.7)
    ok(body == {"ticker": "T-1-A", "client_order_id": "km1-x", "side": "bid", "count": "0.10", "price": "0.8600",
                "time_in_force": "good_till_canceled", "expiration_time": 1796103600, "post_only": True,
                "cancel_order_on_pause": True, "self_trade_prevention_type": "taker_at_cross", "subaccount": 1},
       "a Yes bid: post-only, good till the window's end, cancelled on a pause, subaccount 1")
    ok(order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["side"] == "ask" and
       order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["price"] == "0.1000" and
       order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["count"] == "0.07",
       "a No bid: an ask on Yes at 1 less its price")
    ok(fails(lambda: decimal_text(Fr(1, 3), 4)) and decimal_text(Fr(9, 10), 4) == "0.9000", "prices exactly")
    ok(cross_price("yes", b1) == Fr(88, 100) and cross_price("no", bk([("0.0700", "9")], [("0.9000", "5")])) ==
       Fr(93, 100) and cross_price("yes", bk([("0.8600", "9")], [])) is None, "the favourite's ask")
    ok(cap_of(Fr(86, 100), SIZE, 1) == SIZE * Fr(86, 100) + R.fee_model(Fr(86, 100), SIZE, 1) + Fr(1, 10000),
       "an order's most")
    g = syn("KXNFLGAME-26DEC07DALSEA-SEA", now, "0.8500", "0.8700", end_in=7200, close_in=200000, early=True)
    ok(window_end(g) == now + 7200 + 21600 and R.in_window(g, now) and R.key_of(g) == "KXNFLGAME|%s" % R.day_text(
        now + 7200), "a game's window and key, K2's")
    w = syn("KXHIGHNY-26DEC01-B40", now, "0.8500", "0.8700", end_in=5000)
    ok(window_end(w) == now + 5000 - 60, "a market's window ends its last minute before its close")
    ok(pre_ok(syn("A-B-C", now, "0.7000", "0.7200")) and pre_ok(syn("A-B-C", now, "0.0500", "0.0900")) and
       not pre_ok(syn("A-B-C", now, "0.0000", "0.8000")) and not pre_ok(syn("A-B-C", now, "0.5000", "0.5200")) and
       not pre_ok(syn("A-B-C", now, "0.9000", "1.0000")), "the listing's quote: two-sided, a side's bid at 0.70")
    ok([create_kind(201, {}), create_kind(400, {"error": {"code": "invalid_order", "details": "post only cross"}}),
        create_kind(400, {"error": {"code": "invalid_order_size"}}), create_kind(403, {"error": {"code": "x"}}),
        create_kind(409, {"error": {"code": "trading_is_paused"}}), create_kind(429, {}), create_kind(0, None),
        create_kind(503, {}), create_kind(400, {"code": "bad_request"})] ==
       ["placed", "crossed", "refused-market", "refused-series-day", "none", "none", "unknown", "unknown",
        "refused-market"], "what a create's answer makes of an order")
    ok(create_kind(409, {"error": {"code": "order_in_progress"}}) == "unknown" and
       create_kind(409, {"error": {"code": "x"}}) == "refused-market", "a create Kalshi holds already is looked up")
    ok(key_state([]) == ("free", None, None, Fr(0)) and
       key_state([{"status": "closed", "fill": "0", "ticker": "A"}]) == ("free", None, None, Fr(0)) and
       key_state([{"status": "live", "ticker": "A", "side": "yes"}])[0] == "occupied" and
       key_state([{"status": "closed", "fill": "3/100", "ticker": "A", "side": "yes"},
                  {"status": "crossed", "ticker": "B"}]) == ("owned", "A", "yes", Fr(3, 100)),
       "a key free, occupied or owned")
    o_open = {"status": "live", "price": "43/50", "mult": "1", "cap": str(cap_of(Fr(86, 100), SIZE, 1))}
    o_closed = dict(o_open, status="closed", fill="1/25")
    ok(reserve(o_open, Fr(0), Fr(0)) == cap_of(Fr(86, 100), SIZE, 1) and
       reserve(o_closed, Fr(0), Fr(0)) == cap_of(Fr(86, 100), Fr(1, 25), 1) and
       reserve(o_closed, Fr(1, 25) * Fr(86, 100), Fr(1, 25)) == 0 and
       reserve(dict(o_open, status="crossed"), Fr(0), Fr(0)) == 0, "what an order may yet take")
    sp = {"fee_type": "quadratic", "category": "Sports"}
    ok(R.series_allowed(sp, now, now + 7200) == (True, None) and R.series_allowed(sp, now, None)[0] is False and
       R.series_allowed(sp, now, now + 3000)[0] is False and
       R.series_allowed({"fee_type": "quadratic_with_maker_fees", "category": "Economics"}, now, None) ==
       (False, "fee type quadratic_with_maker_fees"), "KM0's series alone, the attestation gating Sports")
    ys = [Fr(12, 100) if i % 8 else Fr(-88, 100) for i in range(300)]
    le, ln_, verdict = R.check_reading(T, ys, 300)
    xs = [(y + 1) / 2 for y in ys]
    ok((le, ln_) == (T.bet_log(xs, M_E, D_E, CAP_E, True), T.bet_log(xs, M_N, D_N, CAP_N, False)) and
       verdict == T.reading(le, ln_) and R.check_reading(T, [Fr(-88, 100)] * 200, 200)[2] == "NO EARN",
       "K2's reading through K0's bet_log, and a losing run read NO EARN")
    # the Boss's messages (TZ-72), on literals GNU date computed: the digest's instants, and an instant in UTC and in
    # Batumi's clock, each with its date where it is not its own today
    ok([slot_of(t) for t in (1796100000, 1796104799, 1796104800, 1796126401, 1796169599)] ==
       [1796061600, 1796061600, 1796104800, 1796126400, 1796148000] and DIGEST_HOURS == (6, 12, 18),
       "the digest's instants: 06:00, 12:00 and 18:00 UTC, the last passed")
    ok(clock_text(1796104800, 1796104830) == "06:00 UTC (10:00 Батуми)" and
       clock_text(1797194138, 1797109200) == "13.12 20:35 UTC (14.12 00:35 Батуми)" and
       clock_text(1797194138, 1797184800) == "20:35 UTC (14.12 00:35 Батуми)" and
       clock_text(1796592606, 1796623230) == "06.12 21:30 UTC (01:30 Батуми)" and num(5) and num(5.5) and
       not num(True) and not num(None) and not num("5"), "an instant as the Boss reads it, UTC and Batumi's")
    ok(quiet(1797107738) == 1797094800 and quiet(1797183338) == 1797183338 and quiet(1796616000) == 1796616000 and
       quiet(1796615999) == 1796576400 and quiet(1796670000) == 1796662800 and quiet(1796669999) == 1796669999 and
       NIGHT_H == (23, 8) and EVENING_H == 21, "a reminder kept out of Batumi's night: at 21:00 in Batumi before it")
    ok([asleep(t) for t in (1796615999, 1796616000, 1796669999, 1796670000)] == [True, False, False, True],
       "his night: 23:00 to 08:00 in Batumi")
    ok([dead({"status": s_, "fill": f_, "wend": 1000}, 1000 + d_) for s_, f_, d_ in (
        ("closed", "0", 3600), ("closed", "0", 3601), ("refused", None, 3601), ("closed", "1/10", 10 ** 6),
        ("lost", None, 86400), ("lost", None, 86401), ("gone", None, 10 ** 6))] ==
       [False, True, True, False, False, True, False], "an order's memory: empty an hour, lost a day, filled or open kept")
    # the audit hook's policy
    tp = Paths(etc="/tmp/km1-selftest-etc", var="/tmp/km1-selftest-var")
    modes = ("serve", "host", "find-chat", "ready", "prove", "reprove", "clear-stop", "status", "unit", "selftest")
    ok(policy("serve", "socket.__new__", (None, socket.AF_INET6), tp) is not None and
       policy("serve", "socket.__new__", (None, socket.AF_INET), tp) is None, "IPv4 alone")
    ok(policy("serve", "socket.getaddrinfo", ("evil.example", 443, socket.AF_INET), tp) is not None and
       policy("prove", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is None and
       policy("find-chat", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is not None and
       policy("status", "socket.getaddrinfo", (TG_HOST, 443, socket.AF_INET), tp) is not None, "the hosts by mode")
    ok(policy("serve", "open", (tp.var + "/state.json", "w", None), tp) is None and
       policy("serve", "open", ("/etc/passwd", "w", None), tp) is not None and
       policy("status", "open", (tp.var + "/state.json", "w", None), tp) is not None and
       policy("find-chat", "open", (tp.chat, "xb", None), tp) is None, "the writes by mode")
    ok(policy("status", "open", (tp.key, "r", None), tp) is not None and
       policy("clear-stop", "open", (tp.key, "r", None), tp) is not None and
       all(policy(m, "open", (tp.key, "r", None), tp) is None for m in SIGNING), "the key opened in signing modes")
    ok(all(policy(m, "open", (f, "r", None), tp) is not None for m in modes for f in K2_ETC + (
        "/var/lib/k2-bot/state.json", "/root/k2-bot-svc/k2-bot.py", "/var/lib/l1-bot/x")) and
       all(policy(m, "os.listdir", ("/var/lib/k2-bot",), tp) is not None for m in modes),
       "K2's record, code, key and bot, and other units' trees, refused in every mode")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR), tp) is None for m in modes) and
       policy("serve", "open", ("/dev/sda", None, os.O_RDWR), tp) is not None, "the null device in every mode")
    ok(policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is not None and
       policy("unit", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is None, "processes by mode")
    # the flows, on a temporary tree and the stand-in, each under its own mode's policy; TZ-58's pause between two
    # requests, real seconds its own self-test keeps, left out of them
    K.Kalshi._pace = lambda self, path: None
    root = "/tmp/km1-selftest-%d" % os.getpid()
    paths = Paths(etc=root + "/etc", var=root + "/var", svc=here, attest=root + "/attest/attest.json")
    HOOK_PATHS[0] = paths

    def orders():
        return replay((R.read_text(paths.orders, "") or "").split("\n"))

    def live():
        return [o for o in orders().values() if o.get("status") == "live" and o.get("kind") == "bid"]

    def serve(n):
        with under("serve"):
            return mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=n)

    def stop_reason():
        return (R.stop_record(paths) or {}).get("reason")

    def clear(push="x"):
        fk.push(push)
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)

    try:
        os.makedirs(paths.etc, mode=0o700)
        os.makedirs(paths.var, mode=0o700)
        kseed = hashlib.sha256(b"btc-5m-twap TZ-64 selftest").digest()
        R.write_private(paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed).encode())
        R.write_private(paths.pub, K.public_pem(K.ed_public(kseed)).encode())
        kid = "cad5ba43-0000-4000-8000-000000000001"
        R.write_private(paths.keyid, (kid + "\n").encode())
        R.write_private(paths.token, b"987654321:" + b"B" * 35 + b"\n")
        clk = Clock(now)
        fk = KFake(clk, K, K.ed_public(kseed), kid)
        with under("find-chat"):
            ok(mode_find_chat(paths, fk.telegram, wait_s=60, sleep=clk.sleep, clock=clk) == 4, "no /start: exit 4")
            fk.push("/start")
            ok(mode_find_chat(paths, fk.telegram, sleep=clk.sleep, clock=clk) == 0 and R.read_chat(paths) == fk.chat,
               "the chat pinned")
        # the world: eight series of one market each, a series of two markets, one with makers' fees, one of Sports
        cat = {1: "Climate and Weather", 2: "Economics", 3: "Financials", 4: "Economics", 5: "Climate and Weather",
               6: "Economics", 7: "Financials", 8: "Economics", 9: "Economics", 10: "Sports"}
        fk.series = {"S%d" % i: {"ticker": "S%d" % i, "category": cat[i], "fee_multiplier": 1,
                                 "fee_type": "quadratic_with_maker_fees" if i == 9 else "quadratic"}
                     for i in range(1, 11)}

        def add(ticker, yb, ya, end_in, yes, no):
            fk.markets.append(syn(ticker, clk(), yb, ya, end_in=end_in))
            fk.books[ticker] = {"yes": {Fr(a): Fr(b) for a, b in yes}, "no": {Fr(a): Fr(b) for a, b in no}}

        for i in range(1, 11):
            if i != 2:
                add("S%d-E%d-M" % (i, i), "0.8600", "0.8800", 3600 * (i + 10), [("0.85", "40"), ("0.86", "12")],
                    [("0.10", "30"), ("0.12", "8")])
        pair = sorted(("S2-E2-A", "S2-E2-B"), key=rank)
        add(pair[0], "0.8600", "0.8800", 7200, [("0.86", "12")], [("0.06", "8")])      # its spread 0.08: no bid
        add(pair[1], "0.0700", "0.1000", 7200, [("0.07", "20")], [("0.90", "5")])      # No at 0.90
        add("S1-E11-N", "0.4000", "0.4200", 3600, [("0.40", "9")], [("0.58", "9")])    # out of the band
        with under("ready"):
            fk.cash = Fr(550, 100)
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 4, "G-READY FAIL under 50 USD")
            fk.cash = Fr(50)
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 0, "G-READY PASS, the attestation unread by this key")
        # the prove: three bids, each read resting after two reads; the cross refused; one cancelled by its id; a
        # taker fills 0.04 of another while the unit's own loop runs; the Boss's «Стоп»; every record final
        fk.on_poll = [lambda: fk.hit([o for o in fk.orders if o["status"] == "resting"][-1]["ticker"], Fr(4, 100))] + \
            [lambda: None] * 20 + [lambda: fk.push("Стоп")]
        with under("prove"):
            rc = mode_prove(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, drill_wait=600)
        rec = R.load_json(paths.var + "/prove-1.json") or {}
        ok(rc == 0 and rec.get("pass") is True and len(rec["bids"]) == PROVE_ORDERS and rec["rest_reads"] >= 2,
           "G-PROVE PASS: %s" % {g: rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP",
                                                           "G-LEDGER", "G-FILL", "G-FEE")})
        ok(rec["cross"] == ["crossed"] and rec["cancel"]["reduced"] == "1/10" and rec["cancel"]["gone_reads"] >= 2 and
           rec["G-FILL"] is True and rec["G-FEE"] is True and rec["fills"][0]["count"] == "1/25" and
           rec["fills"][0]["fee"] == "0", "the cross refused, the cancel read gone, the fill confirmed, no fee")
        ok(stop_reason() == "drill" and not [o for o in fk.orders if o["status"] == "resting"] and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log, "the drill: every bid of subaccount 1 "
           "cancelled by a cancel naming it")
        ok(not [o for o in orders().values() if o.get("ticker") == pair[0] or o.get("series") in ("S9", "S10")],
           "no bid where the book is wide, the series takes makers' fees, or the attestation is unread")
        ok(any(o.get("ticker") == pair[1] and o.get("side") == "no" and o.get("price") == "9/10"
               for o in orders().values()) or len([o for o in orders().values() if o.get("kind") == "bid"]) == 3,
           "the key's first candidate by rank whose book gives a bid")
        with under("serve"):
            n_log = len(fk.log)
            ok(mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep) == 3 and len(fk.log) == n_log,
               "G-HOLD: exit 3, no request")
        clear("Стоп")
        ok(stop_reason() is None, "the stop cleared")
        # serve: one bid a key at the best bid of others' orders; the key owned by the prove's fill topped up on its
        # own market; a refusal for good; a 429 and a crossed bid leave their keys free
        held = [o for o in orders().values() if o.get("status") == "closed" and o.get("fill") == "1/25"][0]
        fk.refuse["S6-E6-M"] = (400, "invalid_order_size", "")
        fk.refuse["S7-E7-M"] = (429, "too_many_requests", "")
        fk.refuse["S8-E8-M"] = (400, "invalid_order", "post only cross")
        ok(serve(3) == 0, "serve runs")
        lv = live()
        keys = collections.Counter(o["key"] for o in lv)
        ok(len(lv) >= 5 and max(keys.values()) == 1, "one live bid a key: %d" % len(lv))
        top = [o for o in lv if o["key"] == held["key"]]
        ok(len(top) == 1 and top[0]["ticker"] == held["ticker"] and top[0]["count"] == "3/50",
           "the owned key topped up on its own market: %s" % (top[0]["count"] if top else None))
        st_ = {o["ticker"]: o["status"] for o in orders().values() if o.get("ticker") in fk.refuse}
        ok(st_ == {"S6-E6-M": "refused", "S7-E7-M": "none", "S8-E8-M": "crossed"}, "refused, 429, crossed: %s" % st_)
        for t in ("S7-E7-M", "S8-E8-M"):
            del fk.refuse[t]
        clk.sleep(SCAN_S)
        ok(serve(2) == 0 and {o["ticker"] for o in live()} >= {"S7-E7-M", "S8-E8-M"} and
           len([o for o in orders().values() if o.get("ticker") == "S6-E6-M"]) == 1,
           "the 429 and the crossed bid placed at the next pass; the market refused for good never again")
        # the book moves: up - cancelled and placed again there; others leave our level - down to theirs; out of
        # the band - cancelled
        fk.books["S1-E1-M"]["yes"][Fr(87, 100)] = Fr(10)
        fk.books["S3-E3-M"]["yes"].pop(Fr(86, 100))
        fk.books["S4-E4-M"]["yes"] = {Fr(96, 100): Fr(10)}
        fk.books["S4-E4-M"]["no"] = {Fr(3, 100): Fr(10)}
        ok(serve(2) == 0, "serve runs")
        lv = {o["ticker"]: o for o in live()}
        ok(lv["S1-E1-M"]["price"] == "87/100" and lv["S1-E1-M"]["count"] == "1/10" and
           lv["S3-E3-M"]["price"] == "17/20" and "S4-E4-M" not in lv,
           "up to the new best bid, down where we stood alone, cancelled out of the band")
        ok(any(o.get("ticker") == "S1-E1-M" and o.get("status") == "closed" and o.get("why") == "price"
               for o in orders().values()), "the old bid closed by its cancel")
        # a partial fill, then the book moves: the rest placed again; a whole fill: the key done
        fk.hit("S8-E8-M", Fr(3, 100))
        clk.sleep(LEDGER_S)
        ok(serve(3) == 0, "serve runs")
        fk.books["S8-E8-M"]["yes"][Fr(87, 100)] = Fr(10)
        fk.hit("S7-E7-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(4) == 0, "serve runs")
        lv = {o["ticker"]: o for o in live()}
        ok(lv["S8-E8-M"]["count"] == "7/100" and lv["S8-E8-M"]["price"] == "87/100",
           "the rest of a partial fill placed again at the new best bid")
        ok(key_state([o for o in orders().values() if o.get("ticker") == "S7-E7-M"])[0] == "owned" and
           "S7-E7-M" not in lv, "a whole fill: the key owned and done")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and "S7-E7-M" not in {o["ticker"] for o in live()}, "a done key bid no more")
        # settlements, one credited two reads before it is listed: «Статус», a silent digest, no strike
        fk.settle("S7-E7-M", "yes")
        fk.settle(held["ticker"], "no")
        fk.push("Статус")
        clk.sleep(3700)
        ok(serve(40) == 0 and stop_reason() is None, "settlements listed late leave the unit running")
        reply = [t for t, _s in fk.sent if t.startswith("KM1 · Kalshi · ")]
        ok(reply and "Рассчитано: " in reply[-1] and "Открытых позиций: " in reply[-1] and
           "Открытых позиций: 0," not in reply[-1] and "Купленное, ещё не рассчитано" not in reply[-1] and
           re.search(r"^Баланс на Kalshi: [0-9]+,[0-9]{2} \$ · с купленным [0-9]+,[0-9]{2} \$ \(на старте 50,00 \$\)$",
                     reply[-1], re.M) and [s for t, s in fk.sent if t.startswith("KM1 · сводка на ")] == [True],
           "«Статус» with positions open: their count and sum and the cash, never their list; one results digest at "
           "06:00 UTC, without sound (TZ-72)")
        led = R.ledger({f["fill_id"]: dict(R.fill_row(f), taker=False) for f in fk.fills},
                       {s["ticker"]: R.settle_row(s) for s in fk.settles})
        ok(led["back"] == Fr(1, 10) and abs(fk.cash - (Fr(50) - led["out"] + led["back"])) < Fr(1, 10 ** 6),
           "the stand-in's cash is the start's less every fill plus every settlement")
        # map item 226: a settlement listed six reads late while a fill is listed between - a lag, no stop; K2's rule,
        # a strike on every read apart, stops at the third
        fk.slag = 6
        fk.hit("S1-E1-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        fk.settle("S1-E1-M", "yes")
        fk.lag = 3
        fk.hit("S3-E3-M", Fr(1, 100))
        clk.sleep(1)
        ok(serve(80) == 0 and stop_reason() is None, "a settlement six reads late, a fill listed between: no stop")
        fk.slag, fk.lag = 2, 1

        def hold():
            return (R.load_json(paths.state) or {}).get("hold")

        def resting_now():
            return [o for o in fk.orders if o["status"] == "resting"]

        # map item 238 (2), K2's three reads (TZ-71): three settlements, each credited at a read of the cash and listed
        # four reads of the settlements later - the cash in motion while nothing new is listed is a lag, no strike that
        # holds; KM1's first rule, a strike at every read with nothing new listed, holds at the third
        for i in (40, 41):                               # two markets more, each a key of its own
            fk.series["S%d" % i] = dict(fk.series["S1"], ticker="S%d" % i)
            add("S%d-E%d-M" % (i, i), "0.8600", "0.8800", 86000, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and {"S40-E40-M", "S41-E41-M"} <= {o["ticker"] for o in live()}, "serve runs")
        settled = {s_["ticker"] for s_ in fk.settles}    # a market settles once
        fk.hit("S40-E40-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        three = [t for t in sorted(fk.positions) if fk.positions[t] and t not in settled][:3]
        n_settled = len(fk.settles)

        def holds():
            return sum(open(paths.var + "/journal/" + f_, encoding="utf-8").read().count('"k":"hold"')
                       for f_ in os.listdir(paths.var + "/journal"))

        holds0 = holds()
        fk.slag = 4
        fk.on_balance = [lambda t=t: fk.settle(t, "yes" if fk.positions[t] > 0 else "no") for t in three]
        clk.sleep(LEDGER_S)
        rc3 = serve(120) if len(three) == 3 else None
        ok(len(three) == 3 and rc3 == 0 and stop_reason() is None and holds() == holds0 and not fk.on_balance and
           len(fk.settles) == n_settled + 3, "K2's three reads: the cash credited at each, nothing listed - no hold, "
                                             "no stop: %s" % ((three, rc3, stop_reason(), holds() - holds0,
                                                               len(fk.on_balance), len(fk.settles) - n_settled),))
        fk.slag = 2
        fk.hit("S41-E41-M", Fr(1, 10))                   # a position left open, for the stop to name
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        # the cash moved by hand and left: three reads apart with nothing moved - a hold, every bid of subaccount 1
        # cancelled and none placed; the cash put back - the hold lifted, bids placed again (TZ-71); moved again and
        # left past HOLD_MAX_S - the hold stands, told once more, and stops nothing (TZ-77)
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting_now(), "serve runs: %d bids resting" % len(resting_now()))
        fk.cash += 5
        ok(serve(80) == 0 and stop_reason() is None and hold() is not None and not resting_now() and
           any(t.startswith("KM1 · пауза: ") for t, _s in fk.sent), "a hold: every bid of subaccount 1 cancelled")
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is not None and not resting_now() and
           not [o for o in orders().values() if o.get("status") == "live"], "none placed while the hold stands")
        fk.cash -= 5
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is None and resting_now() and
           any(t.startswith("KM1 · пауза снята") for t, _s in fk.sent), "the cash put back: the hold lifted, bids "
                                                                         "placed again")
        fk.cash += 5
        ok(serve(800) == 0 and stop_reason() is None and hold()["reason"] == "UNRECONCILED" and
           len([t for t, _s in fk.sent if t.startswith("KM1 · пауза длится уже ")]) == 1 and not resting_now(),
           "a hold past HOLD_MAX_S stands, told once more, and stops nothing")
        fk.cash -= 5
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is None, "the cash put back: the hold lifted")
        # a resting order of subaccount 1 not the unit's - FOREIGN; a fill of the unit's that took - TAKER
        fk.orders.append({"order_id": "f0f0f0f0-0000-4000-8000-000000000999", "client_order_id": "other",
                          "ticker": "S5-E5-M", "side": "bid", "status": "resting", "_y": Fr(1, 100), "_fill": Fr(0),
                          "_rem": Fr(1), "_exp": int(clk()) + 9999, "_q": Fr(0), "_hist": [(0, "resting")]})
        ok(serve(20) == 3 and stop_reason() == "FOREIGN", "FOREIGN stops it")
        fk.orders.pop()
        clear()
        clk.sleep(SCAN_S)
        ok(serve(3) == 0, "serve runs")
        fk.hit([o["ticker"] for o in live()][0], Fr(1, 100), taker=True)
        clk.sleep(LEDGER_S)
        ok(serve(20) == 3 and stop_reason() == "TAKER", "a fill that took liquidity stops it")
        fk.fills.pop()
        clear()
        # orders sent before a restart with no answer: one the venue took - found by its client id; one it never
        # took - lost, its key held
        for i, coid in ((21, "km1-restart-a"), (22, "km1-restart-b")):
            t = "S%d-E%d-M" % (i, i)
            fk.series["S%d" % i] = dict(fk.series["S1"], ticker="S%d" % i)
            add(t, "0.8600", "0.8800", 7200, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
            with under("serve"):
                R.append_order(paths, {"coid": coid, "key": R.key_of(fk.markets[-1]), "ticker": t,
                                       "event": t.rsplit("-", 1)[0], "side": "yes", "price": "43/50", "count": "1/10",
                                       "cap": str(cap_of(Fr(86, 100), SIZE, 1)), "mult": "1", "t": clk(),
                                       "wend": window_end(fk.markets[-1]), "series": "S%d" % i,
                                       "category": "Climate and Weather", "kind": "bid", "status": "sent"})
        fk.order(order_body("S21-E21-M", "km1-restart-a", "yes", Fr(86, 100), SIZE, window_end(fk.markets[-2])))
        clk.sleep(SCAN_S)
        ok(serve(2) == 0, "serve runs")
        after = orders()
        ok(after["km1-restart-a"]["status"] == "live" and after["km1-restart-b"]["status"] == "lost" and
           not [o for o in after.values() if o.get("ticker") == "S22-E22-M" and o["coid"] != "km1-restart-b"],
           "orders sent before a restart: %s, %s" % (after["km1-restart-a"]["status"],
                                                     after["km1-restart-b"]["status"]))
        # the attestation read by this key: Sports bid while it holds, cancelled an hour before it ends
        fk.keys = "listed"
        clk.sleep(ATTEST_S)
        ok(serve(80) == 0 and any(o["ticker"] == "S10-E10-M" for o in live()), "Sports bid while the attestation "
                                                                                 "holds")
        fk.attest = int(clk()) + ATTEST_S // 2
        clk.sleep(ATTEST_S)
        ok(serve(4) == 0 and not any(o["ticker"] == "S10-E10-M" for o in live()) and
           any("подтверждение местоположения" in t for t, _s in fk.sent), "its bid cancelled an hour before the end")
        # the attestation's reader (TZ-71): this key refused GET /api_keys, the reader's record fresh - the account's
        # end, Sports bid while it holds; the record stale - Sports cancelled and skipped
        fk.series["S30"] = dict(fk.series["S10"], ticker="S30")
        add("S30-E30-M", "0.8600", "0.8800", 86000, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
        fk.keys, fk.attest = "refused", int(clk()) + 7 * 86400
        os.makedirs(os.path.dirname(paths.attest), mode=0o700)
        R.write_atomic(paths.attest, json.dumps({"t": clk(), "http": 200, "exp": fk.attest}).encode())
        clk.sleep(ATTEST_S)
        ok(serve(80) == 0 and any(o["ticker"] == "S30-E30-M" for o in live()) and
           (R.load_json(paths.state) or {}).get("attest_src") == "reader", "Sports bid by the reader's record")
        clk.sleep(ATTEST_FRESH_S)
        ok(serve(4) == 0 and not any(o["ticker"] == "S30-E30-M" for o in live()) and
           (R.load_json(paths.state) or {}).get("attest_src") == "reader stale",
           "the reader's record stale: Sports cancelled and skipped")
        ok(attest_of({"t": clk(), "http": 200, "exp": None}, clk()) == (None, "never attested") and
           attest_of({"t": clk(), "http": 403}, clk()) == (None, "reader refused 403") and
           attest_of(None, clk()) == (None, "reader unread") and
           attest_of({"t": clk() + 60, "http": 200, "exp": 5}, clk()) == (None, "reader stale") and
           attest_of({"t": clk(), "http": 200, "exp": True}, clk()) == (None, "reader unread") and
           attest_of({"t": clk(), "http": 200, "exp": 1796000000}, clk()) == (1796000000, "reader"),
           "the reader's record read")
        # «Стоп»: every bid of subaccount 1 cancelled by a cancel naming it, the report
        fk.push("Стоп")
        ok(serve(4) == 3 and stop_reason() == "Стоп" and not [o for o in fk.orders if o["status"] == "resting"] and
           any("KM1 остановлен" in t for t, _s in fk.sent), "«Стоп» stops it")
        said = [t for t, _s in fk.sent if "KM1 остановлен" in t][-1]
        shown = re.findall(r"^(\S+) · (?:да|нет) · \S+ контр\. по \S+ \$$", said, re.M)
        ok("Купленное, ещё не рассчитано (" in said and shown and set(shown) <= {f["ticker"] for f in fk.fills} and
           "S7-E7-M" not in shown, "the stop names what it holds, not yet settled: %s" % shown)
        with under("status"):
            ok(mode_status(paths) == 0, "status")
        clear()
        # a window's end: the bid's expiry is the venue's; gone, then closed with its record
        exp = {o["client_order_id"]: o["_exp"] for o in fk.orders}
        ok(all(exp[c] == int(o["wend"]) for c, o in orders().items() if c in exp),
           "every bid's expiry the end of its market's window")
        # systemd's stop, SIGTERM, read at a safe point: every bid of subaccount 1 cancelled and read gone, exit 0 and
        # no stop record; an unexpected error cancels them before it is raised, for systemd to start the unit again
        clk.sleep(SCAN_S)

        def resting():
            return [o for o in fk.orders if o["status"] == "resting"]

        ok(serve(3) == 0 and resting(), "serve runs: %d bids resting" % len(resting()))
        n_log = len(fk.log)
        TERM[0] = True
        try:
            rc = serve(3)
        except Exception as exc:         # a defect put back raises here: the check below names it
            rc = "raised %s" % type(exc).__name__
        finally:
            TERM[0] = False
        ok(rc == 0 and stop_reason() is None and not resting() and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log[n_log:] and
           any("KM1 выключен на хосте: его заявки сняты" in t for t, _s in fk.sent),
           "SIGTERM: every bid of subaccount 1 cancelled and read gone, exit 0, no stop record")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting(), "started again: its records read, its bids placed again: %d" %
           len(resting()))
        n_log = len(fk.log)
        fk.boom = ("GET", "/markets/orderbooks")
        clk.sleep(BOOK_S)
        ok(fails(lambda: serve(3), ValueError) and not resting() and stop_reason() is None and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log[n_log:],
           "an unexpected error: every bid of subaccount 1 cancelled, the error raised, no stop record")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting(), "started again after the error")
        # a losing run: every bid filled and lost - the unit stops on its loss or on NO EARN; the ceiling held
        for i in range(1, 600):
            s = "L%d" % i
            fk.series[s] = {"ticker": s, "category": "Economics", "fee_type": "quadratic", "fee_multiplier": 1}
            add("L%d-E%d-M" % (i, i), "0.8900", "0.9100", 7200, [("0.89", "10")], [("0.09", "10")])
        fk.keys, stopped = "refused", None
        for _r in range(40):
            clk.sleep(SCAN_S)
            rc = serve(3)
            for t in sorted({o["ticker"] for o in fk.orders if o["status"] == "resting"}):
                fk.hit(t, Fr(1, 10))
            clk.sleep(LEDGER_S)
            rc = serve(14) if rc == 0 else rc
            for t in list(fk.positions):
                fk.settle(t, "no")
            if rc == 3:
                stopped = stop_reason()
                break
        ok(stopped in ("NO EARN", "LOSS"), "a losing run stops: %s" % stopped)
        with under("serve"):
            K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
            u = Unit(paths, k_, tg_, T_, clock=clk, sleep=clk.sleep)
            u.load_venue()
            ok(u.at_risk() <= u.ceil() == LIMIT, "the ceiling held, every order that might fill counted: %s" %
               u.at_risk())
            clk.sleep(3 * 86400)
            n_units = len(R.units_of(u.positions_held(), clk()))
            u.st["reading"] = {"n": 0, "verdict": "UNDECIDABLE"}
            try:
                u.check()
                reason = None
            except Stop as st_:
                reason = st_.reason
        ok(n_units >= 100 and reason == "NO EARN" and u.st["reading"]["n"] == CHECK_EVERY,
           "the units of a losing run read NO EARN at the first check: %d units, %s" % (n_units, reason))
        pruned = [json.loads(ln) for f_ in sorted(os.listdir(paths.var + "/journal"))
                  for ln in open(paths.var + "/journal/" + f_, encoding="utf-8").read().splitlines()
                  if '"k":"prune"' in ln]
        ok(pruned and sum(x["n"] for x in pruned) > 0, "the running unit's ledger prunes: %d orders in %d passes" % (
            sum(x["n"] for x in pruned), len(pruned)))
        hours = sum(open(paths.var + "/journal/" + f_, encoding="utf-8").read().count('"k":"hour"')
                    for f_ in os.listdir(paths.var + "/journal"))
        ok(hours > 0 and not [t for t, _s in fk.sent if "поставлено заявок" in t or "итог дня" in t],
           "no hourly digest and no day's summary: the hour's counts in the journal alone, %d hours (TZ-72)" % hours)
        ok(fk.log and not fk.unnamed, "every request of the account's but its subaccounts' balances named subaccount "
           "1 (map section 7 item 224): %d of %d named none" % (len(fk.unnamed), len(fk.log)))
        # a prove whose drill sees no «Стоп» within its wait: G-STOP FAIL, every bid of subaccount 1 cancelled and read
        # gone, a stop record - no bid of a failed prove left resting
        p2 = Paths(etc=root + "/etc", var=root + "/var2", svc=here, attest=root + "/attest/attest.json")
        fk2 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 4):
            fk2.series["T%d" % i] = {"ticker": "T%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk2.markets.append(syn("T%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=7200))
            fk2.books["T%d-E%d-M" % (i, i)] = {"yes": {Fr(86, 100): Fr(12)}, "no": {Fr(12, 100): Fr(8)}}
        HOOK_PATHS[0] = p2
        try:
            with under("prove"):
                rc = mode_prove(p2, fk2.kalshi, fk2.telegram, clock=clk, sleep=clk.sleep, drill_wait=60)
        finally:
            HOOK_PATHS[0] = paths
        ok(rc == 4 and (R.stop_record(p2) or {}).get("reason") == "prove" and len(fk2.orders) == PROVE_ORDERS and
           not [o for o in fk2.orders if o["status"] == "resting"] and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk2.log,
           "a prove with no «Стоп» in its wait: G-PROVE FAIL, every bid cancelled and read gone, a stop record")
        # the reprove (TZ-71), in a world of its own: KM1 proved and serving, a fill and a settlement in its records;
        # its prove set aside as an earlier code's; a stop record standing - Q5 FAIL, no order; then G-REPROVE PASS
        # over its own state - the order path, the unit's own stop, the ledger - its state and reading carried on
        p5 = Paths(etc=root + "/etc", var=root + "/var5", svc=here, attest=root + "/attest/attest.json")
        fk5 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 9):
            fk5.series["R%d" % i] = {"ticker": "R%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk5.markets.append(syn("R%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=7200 + 600 * i))
            fk5.books["R%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}
        fk5.on_poll = [lambda: None] * 3 + [lambda: fk5.push("Стоп")]
        fk5.push("/start")
        HOOK_PATHS[0] = p5
        try:
            os.makedirs(p5.var, mode=0o700)
            with under("prove"):
                rc5 = mode_prove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, drill_wait=600)
            with under("clear-stop"):
                clear_stop(p5, fk5.telegram)
            with under("serve"):
                ok(rc5 == 0 and mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=3) == 0,
                   "the reprove's world: proved and serving")
            t5 = [o["ticker"] for o in fk5.orders if o["status"] == "resting"][0]
            fk5.hit(t5, Fr(1, 10))
            clk.sleep(LEDGER_S)
            with under("serve"):
                mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=14)
            fk5.settle(t5, "yes")
            clk.sleep(LEDGER_S)
            with under("serve"):
                mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=40)
            TERM[0] = True                               # systemd's stop before the code is replaced
            try:
                with under("serve"):
                    rc_t = mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
            finally:
                TERM[0] = False
            ok(rc_t == 0 and not [o for o in fk5.orders if o["status"] == "resting"],
               "systemd's stop before the reprove: every bid of subaccount 1 cancelled")
            pv = R.load_json(p5.var + "/prove-1.json")
            pv["code_sha256"] = "0" * 64
            R.write_atomic(p5.var + "/prove-1.json", (json.dumps(pv, sort_keys=True, indent=1) + "\n").encode())
            st0 = R.load_json(p5.state) or {}
            R.write_stop(p5, {"reason": "selftest", "t": clk()})
            n_orders = len(fk5.orders)
            with under("reprove"):
                ok(mode_reprove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep) == 4 and
                   len(fk5.orders) == n_orders, "G-REPROVE FAIL with a stop record standing: Q5, no order")
            fk5.push("x")
            with under("clear-stop"):
                clear_stop(p5, fk5.telegram)
            clk.sleep(SCAN_S)
            with under("reprove"):
                rc = mode_reprove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep)
            rp = R.load_json(R.prove_paths(p5)[-1]) or {}
            st1 = R.load_json(p5.state) or {}
        finally:
            HOOK_PATHS[0] = paths
        ok(rc == 0 and rp.get("pass") is True and rp.get("kind") == "reprove" and rp.get("prior") == ["0" * 64] and
           (R.stop_record(p5) or {}).get("reason") == "reprove" and
           not [o for o in fk5.orders if o["status"] == "resting"] and R.proved(p5, code_sha()) is not None and
           len(fk5.orders) > n_orders and rp.get("ledger", {}).get("fills") == 1 and
           rp.get("ledger", {}).get("settlements") == 1, "G-REPROVE PASS: %s" % {g: rp.get(g) for g in (
               "G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER", "ledger", "diff")})
        ok(all(st1.get(x) == st0.get(x) for x in ("start_ts", "b0", "ceil")) and
           st1.get("reading") == st0.get("reading"), "the state and its reading carried on")
        # the scan's memory (TZ-71; map section 7 item 238 (3)): a pass over SCAN_TEST_PAGES pages of PAGE_MARKETS
        # markets, a page about PAGE_BYTES of JSON as the listing of 2026-11-30 measured, every market in its window,
        # two-sided and its own key - the population's upper bound - traced: what its candidates hold at the pass's end,
        # a candidate's share of it, and what the pass held beside them at its peak; that share times SCAN_PAGES pages'
        # markets, with the same beside it, under SCAN_PEAK_BOUND. A candidate is cand_of's four fields; a market's
        # document kept for the pass would be some three kilobytes a candidate more
        p3 = Paths(etc=root + "/etc", var=root + "/var3", svc=here, attest=root + "/attest/attest.json")
        os.makedirs(p3.var, mode=0o700)
        pad = PAGE_BYTES // PAGE_MARKETS - len(json.dumps(syn("SC000000-E000-M", clk(), "0.8600", "0.8800")))

        def page(i):
            return [dict(syn("SC%06d-E%03d-M" % (i * PAGE_MARKETS + j, i), clk(), "0.8600", "0.8800", end_in=7200),
                         rules_primary="r" * (pad - 20)) for j in range(PAGE_MARKETS)]

        fk3, got = KFake(clk, K, K.ed_public(kseed), kid), {}
        fk3.listing = (SCAN_TEST_PAGES, page)
        HOOK_PATHS[0] = p3
        try:
            with under("serve"):
                K_, T_, k3, tg3 = open_venue(p3, fk3.kalshi, fk3.telegram)
                R.write_private(p3.state, (json.dumps(new_state(Fr(50), clk)) + "\n").encode())
                u3 = Unit(p3, k3, tg3, T_, clock=clk, sleep=clk.sleep)
                u3.between = lambda: None
                u3.place_pass = lambda cands, n: got.update(keys=len(cands), cands=sum(
                    len(v) for v in cands.values()), shape=next(iter(cands.values()))[0],
                    held=tracemalloc.get_traced_memory()[0])
                tracemalloc.start()
                try:
                    u3.scan_pass()
                    got["peak"] = tracemalloc.get_traced_memory()[1]
                finally:
                    tracemalloc.stop()
        finally:
            HOOK_PATHS[0] = paths
        share = got["held"] / got["cands"]
        whole = share * SCAN_PAGES * PAGE_MARKETS + (got["peak"] - got["held"])
        size = len(json.dumps({"markets": page(0), "cursor": "1"}))
        out("SCAN MEMORY %d pages of %d markets, %d bytes a page: %d candidates held %d bytes, %.1f a candidate, the "
            "pass's peak %d; at %d pages %d bytes, its bound %d" % (SCAN_TEST_PAGES, PAGE_MARKETS, size, got["cands"],
                                                                  got["held"], share, got["peak"], SCAN_PAGES, whole,
                                                                  SCAN_PEAK_BOUND))
        ok(got.get("cands") == got.get("keys") == SCAN_TEST_PAGES * PAGE_MARKETS and len(got["shape"]) == 4 and
           abs(size - PAGE_BYTES) * 100 < PAGE_BYTES and got["peak"] >= got["held"] and whole < SCAN_PEAK_BOUND,
           "the scan's pass: %.1f bytes a candidate, %d at %d pages, under %d" % (share, whole, SCAN_PAGES,
                                                                                 SCAN_PEAK_BOUND))
        # the orders' memory (TZ-71): orders.jsonl of 30,000 orders final and empty whose windows ended, and a lost
        # order a day past its window - read line by line, none kept, its traced peak under the file's size; an order
        # filled and one whose window is open kept; prune drops what dies while the unit runs
        p4 = Paths(etc=root + "/etc", var=root + "/var4", svc=here, attest=root + "/attest/attest.json")
        os.makedirs(p4.var, mode=0o700)
        base = {"key": "D|2026-12-01", "ticker": "D-E-M", "event": "D-E", "side": "yes", "price": "43/50",
                "count": "1/10", "cap": "1/10", "mult": "1", "series": "D", "category": "Economics", "kind": "bid"}
        with open(p4.orders, "w", encoding="utf-8") as fh:
            for i in range(30000):
                c = "km1-dead-%05d" % i
                fh.write(json.dumps(dict(base, coid=c, t=clk() - 9000, wend=clk() - 7200, status="sent")) + "\n")
                fh.write(json.dumps({"coid": c, "status": "closed", "fill": "0", "closed_t": clk() - 8000}) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-lost", t=clk() - 200000, wend=clk() - 2 * 86400,
                                     status="lost")) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-open", key="D|2026-12-09", t=clk(), wend=clk() + 3600,
                                     status="closed", fill="0")) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-filled", t=clk() - 9000, wend=clk() - 7200, status="closed",
                                     fill="1/10")) + "\n")
        fsize = os.path.getsize(p4.orders)
        tracemalloc.start()
        try:
            kept, dropped = replay_file(p4.orders, clk())
            rpeak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
        ok(set(kept) == {"km1-open", "km1-filled"} and dropped == 30001 and rpeak < fsize,
           "orders.jsonl read line by line: %d dropped, %d kept, traced peak %d bytes of a %d-byte file" % (
               dropped, len(kept), rpeak, fsize))
        HOOK_PATHS[0] = p4
        try:
            with under("serve"):
                fk4 = KFake(clk, K, K.ed_public(kseed), kid)
                K_, T_, k4, tg4 = open_venue(p4, fk4.kalshi, fk4.telegram)
                u4 = Unit(p4, k4, tg4, T_, clock=clk, sleep=clk.sleep)
                n_kept = len(u4.orders)
                ok(key_state(u4.by_key("D|2026-12-01")) == ("owned", "D-E-M", "yes", Fr(1, 10)) and
                   key_state(u4.by_key("D|2026-12-09"))[0] == "free", "the keys read as before")
                clk.sleep(3600 + PRUNE_EMPTY_S + 1)
                u4.prune()
        finally:
            HOOK_PATHS[0] = paths
        ok(n_kept == 2 and set(u4.orders) == {"km1-filled"} and u4.pruned == 30002 and
           "D|2026-12-09" not in u4.idx, "prune: the order whose window ended left memory, the filled one kept")
        # a state that ends by itself holds KM1 and stops it never (TZ-77), in a world of its own: KM1 serving the
        # stand-in, each turn of its loop a minute - every poll of the chat moves the clock on
        p7 = Paths(etc=root + "/etc", var=root + "/var7", svc=here, attest=root + "/attest/attest.json")
        fk7 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 6):
            fk7.series["N%d" % i] = {"ticker": "N%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk7.markets.append(syn("N%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=86000 - 600 * i))
            fk7.books["N%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}

        def serve7(minutes, acts=None):
            """KM1 for `minutes` turns of a minute, `acts` by the turn before which each runs."""
            fk7.on_poll = [lambda i=i: ((acts or {}).get(i, lambda: None)(), clk.sleep(LEDGER_S - TG_POLL_S))
                           for i in range(minutes)]
            with under("serve"):
                return mode_serve(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep, max_loops=minutes)

        def st7():
            return R.load_json(p7.state) or {}

        def orders7(i):
            return [o for o in replay((R.read_text(p7.orders, "") or "").split("\n")).values()
                    if o.get("ticker") == "N%d-E%d-M" % (i, i)]

        def rest7():
            return sorted(o["ticker"][1] for o in fk7.orders if o["status"] == "resting")

        def said7(word):
            return len([t for t, _s in fk7.sent if word in t])

        def rec7():
            return (R.stop_record(p7) or {}).get("reason")

        was_room, room7 = R.disk_available, [10 ** 11]
        R.disk_available = lambda path="/": room7[0]
        HOOK_PATHS[0] = p7
        try:
            os.makedirs(p7.var, mode=0o700)
            R.write_private(p7.state, (json.dumps(new_state(Fr(50), clk), sort_keys=True, indent=1) + "\n").encode())
            ok(serve7(3) == 0 and rest7() == ["1", "2", "3", "4", "5"], "the holds' world: five bids resting")
            # 2026-12-19: a bid filled whole, its fill and the cash listed, its order's record nowhere for 25 minutes
            oid1 = [o["order_id"] for o in fk7.orders if o["ticker"] == "N1-E1-M"][0]
            fk7.norec.add(oid1)
            fk7.hit("N1-E1-M", Fr(1, 10))
            ok(serve7(25) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4", "5"] and
               [(o["status"], o.get("by"), o["fill"]) for o in orders7(1)] == [("closed", "fills", "1/10")],
               "a whole fill whose order's record is not listed closes it by its fills: no stop, no hold: %s" % (
                   [rec7(), st7().get("hold"), rest7(), orders7(1)],))
            # a bid Kalshi cancelled itself, its record nowhere: it waits, its key takes no bid, the others stay; its
            # record listed, it closes and the key is bid again
            o2 = [o for o in fk7.orders if o["ticker"] == "N2-E2-M"][0]
            fk7.norec.add(o2["order_id"])
            o2["status"] = "canceled"
            o2["_hist"].append((0, "canceled"))
            ok(serve7(25) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["3", "4", "5"] and
               [(o["status"], "norec" in o) for o in orders7(2)] == [("gone", True)],
               "an order gone with no record waits: no stop, no hold, no second bid on its key: %s" % (
                   [rec7(), st7().get("hold"), rest7(), orders7(2)],))
            fk7.norec.clear()
            ok(serve7(8) == 0 and rest7() == ["2", "3", "4", "5"] and
               sorted(o["status"] for o in orders7(2)) == ["closed", "live"], "its record listed: closed, its key bid "
                                                                              "again")
            # a position settled, won, its settlement listed 40 minutes late: the position gone, the cash ahead by it
            fk7.settle("N1-E1-M", "yes")
            fk7.settles[-1]["_seen"] = 10 ** 9
            ok(serve7(40) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4", "5"],
               "a settlement listed late: no stop, no hold: %s" % ([rec7(), st7().get("hold"), rest7()],))
            # beside the row Kalshi owes, the cash apart by more than it could move: a hold all the same; back - lifted
            fk7.cash += 5
            ok(serve7(8) == 0 and st7()["hold"]["reason"] == "UNRECONCILED", "a deposit beside a late settlement holds it")
            fk7.cash -= 5
            fk7.settles[-1]["_seen"] = 0
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["2", "3", "4", "5"], "both put right: lifted")
            # a fill listed over an hour late, its order's record and its market's settlement before it: the same
            fk7.hit("N5-E5-M", Fr(1, 10))
            fk7.fills[-1]["_seen"] = 10 ** 9
            ok(serve7(6) == 0 and rec7() is None and "hold" not in st7(), "a fill listed late: no stop, no hold")
            fk7.settle("N5-E5-M", "no")
            fk7.settles[-1]["_seen"] = 0
            ok(serve7(75) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4"],
               "a settlement listed before its fill waits for it: no stop, no hold: %s" % (
                   [rec7(), st7().get("hold"), rest7()],))
            late7 = fk7.fills[-1]
            fk7.hit("N2-E2-M", Fr(1, 10))        # another market's fill, listed at once: the last one read, hours later
            fk7.fills[-1].update(ts=int(clk()) + 5400, _seen=0)
            ok(serve7(4) == 0 and rest7() == ["3", "4"] and len(st7()) and "hold" not in st7(), "another fill ingested")
            late7["_seen"] = 0
            ok(serve7(3) == 0 and rec7() is None and "hold" not in st7(), "the late fill listed: no stop, no hold")
            with under("serve"):
                K_, T_, k7, tg7 = open_venue(p7, fk7.kalshi, fk7.telegram)
                u7 = Unit(p7, k7, tg7, T_, clock=clk, sleep=clk.sleep)
                u7.st["fills_ts"], u7.lag = int(clk()) + 5400, {}
                was7, fk7.fills[-1]["_seen"] = late7["_seen"], 0
                late7["_seen"] = 10 ** 9
                u7.load_venue()
                u7.loaded = True
                u7.ledger_cycle()
                n1 = len(u7.fills)
                late7["_seen"] = was7
                u7.ledger_cycle()
                x7, n2 = u7.tally(), len(u7.fills)
            ok((n1, n2, sorted(u7.lag)) == (2, 3, []) and
               (x7["n"], x7["won"], x7["open_n"], x7["result"]) == (2, 1, 1, Fr(14, 1000) - Fr(86, 1000)),
               "a fill listed long after others is read back to, and both settled, to the cent: %s" % (
                   [n1, n2, u7.lag, x7],))
            # «Сделки»: the trades by name and by result, newest first; a name not read - its ticker; nothing changed
            fk7.markets[0].update(title="Smith: 110+  **yards**", yes_sub_title="Smith: 110+")
            fk7.markets[4].update(title="Highest temperature in NYC", yes_sub_title="58 to 59 " + "x" * 60)
            n7, lines7 = len(fk7.orders), u7.trades_text().split("\n")
            t7 = {s_["ticker"][1]: R.iso_epoch(s_["settled_time"])
                  for s_ in fk7.settles}

            def at7(t_):
                return time.strftime("%d.%m %H:%M", time.gmtime(t_)) + time.strftime(" (%H:%M)", time.gmtime(t_ + 14400))

            ok(lines7 == ["KM1 · сделки, по 0,10 контракта · время UTC, в скобках Батуми",
                          "За 24 часа рассчитано 2: выиграли 1, проиграли 1, итог -0,07 $", "",
                          "Рассчитано — последние 2 из 2:",
                          "%s Highest temperature in NYC · 58 to 59 %s [E5] — «да» по 0,86 $ → проиграла -0,0860 $" % (
                              at7(t7["5"]), "x" * 42),
                          "%s Smith: 110+ yards [E1] — «да» по 0,86 $ → выиграла +0,0140 $" % at7(t7["1"]), "",
                          "Куплено, ждёт расчёта — последние 1 из 1:",
                          "%s N2-E2-M — «да» по 0,86 $" % at7(R.iso_epoch(fk7.fills[-1]["created_time"]))] and len(fk7.orders) == n7,
               "«Сделки»: the trades by name, newest first, and the last day's sum: %s" % lines7)
            with under("serve"):
                was7, u7.k = u7.k, types.SimpleNamespace(call=lambda *a_, **k_: types.SimpleNamespace(status=503,
                                                                                                     doc=None))
                last7 = u7.trades_text().split("\n")[-1]
                u7.k = was7
            ok(last7 == lines7[-1] and [tg_command(x_) for x_ in ("Сделки", " /Trades ", "Стоп", "/start x", "a")] ==
               ["trades", "trades", "stop", "start", "other"], "the names unread: the tickers; the commands")
            c7 = [o["coid"] for o in u7.orders.values() if o["ticker"] == "N2-E2-M" and o["status"] == "closed"][-1]
            with under("serve"):
                u7.note(c7, fill="0", by=None)
                u7.whole()
                u7.confirm(u7.positions)
            ok((u7.orders[c7]["fill"], u7.orders[c7]["by"], u7.mismatch) == ("1/10", "fills", {}),
               "a closed order whose fills are more than its record said: its fills")
            with under("serve"):
                for t_, text in ((1796669999, "day"), (1796670000, "night")):
                    u7.clock = lambda t_=t_: t_
                    u7.report(text)
            ok(fk7.sent[-2:] == [("day", False), ("night", True)], "no message sounds in his night: %s" % fk7.sent[-2:])
            # a position no order of the unit's explains, ten minutes and more: a hold; gone - lifted, bids again
            fk7.positions["ALIEN-E-M"] = Fr(1)
            ok(serve7(14) == 0 and rec7() is None and st7()["hold"]["reason"] == "UNCONFIRMED" and rest7() == [] and
               "position ALIEN-E-M" in st7()["hold"]["detail"], "records apart with no lag to explain them: a hold")
            del fk7.positions["ALIEN-E-M"]
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "agreeing again: lifted, "
                                                                                           "its bids placed again")
            # the key refused ten minutes in its run: a hold, «Статус» answered in it; taken again, everything agreeing -
            # lifted, the bids Kalshi never cancelled kept with their places
            n7, kid7 = said7("Сверка с балансом: пауза с "), fk7.kid
            ids7 = [o["order_id"] for o in fk7.orders if o["status"] == "resting"]
            ok(serve7(26, {2: lambda: setattr(fk7, "kid", "another"), 8: lambda: fk7.push("Статус"),
                           12: lambda: setattr(fk7, "kid", kid7)}) == 0 and rec7() is None and "hold" not in st7() and
               said7("KM1 · пауза: Kalshi не принимает ключ бота. Снять заявки пока не удалось, бот повторит") == 1 and
               said7("Сверка с балансом: пауза с ") == n7 + 1 and rest7() == ["3", "4"],
               "the key refused: a hold, its chat answered, and on again: %s" % ([rec7(), st7().get("hold"), rest7()],))
            ok([o["order_id"] for o in fk7.orders if o["status"] == "resting"] == ids7, "its bids kept their places")
            # refused again, the cash moved meanwhile: taken again, the hold stands and the bids left on the book are
            # cancelled; the cash put back - lifted, its bids placed again
            ok(serve7(16, {2: lambda: setattr(fk7, "kid", "another"), 8: lambda: setattr(fk7, "cash", fk7.cash + 5),
                           10: lambda: setattr(fk7, "kid", kid7)}) == 0 and rec7() is None and
               st7()["hold"]["reason"] == "AUTH" and rest7() == [], "a hold that stands cancels the bids left to it")
            fk7.cash -= 5
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "lifted, its bids placed again")
            # Kalshi's clock thirty seconds from the host's, ten minutes: the same
            ok(serve7(26, {2: lambda: setattr(fk7, "skew", 30), 5: lambda: fk7.push("Сделки"),
                           12: lambda: setattr(fk7, "skew", 0)}) == 0 and said7("KM1 · сделки, по 0,10") == 1 and
               rec7() is None and "hold" not in st7() and said7("KM1 · пауза: часы сервера") == 1 and
               rest7() == ["3", "4"], "the clock off: a hold, and on again")
            # the account unread a quarter of an hour: the same
            ok(serve7(30, {2: lambda: fk7.down.add("/portfolio/fills"), 17: fk7.down.clear}) == 0 and rec7() is None and
               "hold" not in st7() and said7("KM1 · пауза: Kalshi не отвечает на чтение счёта") == 1 and
               rest7() == ["3", "4"], "the account unread: a hold, and on again")
            # the room on `/` under the floor: a hold; over it by less than ROOM_OVER - the hold stands; by more - lifted;
            # within ROOM_WARN of it - the Boss told, once a day
            room7[0] = DISK_FLOOR - 1
            ok(serve7(3) == 0 and st7()["hold"]["reason"] == "DISK" and rest7() == [], "no room on `/`: a hold")
            room7[0] = DISK_FLOOR + ROOM_OVER - 1
            ok(serve7(3) == 0 and st7()["hold"]["reason"] == "DISK", "room by less than ROOM_OVER: the hold stands")
            room7[0] = DISK_FLOOR + ROOM_OVER
            ok(serve7(8) == 0 and serve7(2) == 0 and "hold" not in st7() and rest7() == ["3", "4"] and
               said7("осталось") >= 1 and said7("осталось") == len({st7()["room_day"], (clk() - 13 * 60) // 86400}),
               "room again: lifted; the Boss told of it once a day: %d" % said7("осталось"))
            room7[0] = 10 ** 11
            # a start while Kalshi does not serve the account: it waits in a hold, the Boss's commands read, and starts;
            # «Стоп» and systemd's stop end the wait
            fk7.down.add("/portfolio/fills")
            ok(serve7(12, {4: lambda: fk7.push("Статус"), 6: fk7.down.clear}) == 0 and "hold" not in st7() and
               said7("счёт ещё не прочитан") == 1 and rest7() == ["3", "4"], "a start with the account unread "
                                                                                     "waits, and goes on")
            fk7.down.add("/portfolio/fills")
            ok(serve7(12, {3: lambda: fk7.push("Стоп")}) == 3 and rec7() == "Стоп", "«Стоп» ends the wait at a start")
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            rc7 = serve7(12, {3: lambda: TERM.__setitem__(0, True)})
            TERM[0] = False
            ok(rc7 == 0 and rec7() is None, "systemd's stop ends it too, with no stop record")
            fk7.down.clear()
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "started again")
            # «Стоп» in a hold; an order whose answer was lost in one: looked up, lost, and the cash reconciled again
            fk7.cash += 5
            ok(serve7(12, {8: lambda: fk7.push("Стоп")}) == 3 and rec7() == "Стоп" and rest7() == [], "«Стоп» in a hold")
            fk7.cash -= 5
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            with under("serve"):
                K_, T_, k7, tg7 = open_venue(p7, fk7.kalshi, fk7.telegram)
                u7 = Unit(p7, k7, tg7, T_, clock=clk, sleep=clk.sleep)
                u7.load_venue()
                o3 = dict(orders7(3)[0], coid="km1-noanswer", key="N9|x", status="sent", t=clk() - 5000)
                u7.note(o3.pop("coid"), **{k_: v_ for k_, v_ in o3.items() if k_ not in ("oid", "fill", "seen_fill")})
                u7.ledger_cycle()
                u7.note("km1-own", **dict({k_: v_ for k_, v_ in o3.items() if k_ not in ("fill", "seen_fill")},
                                          oid="nowhere", key="N8|x", status="gone", gone_t=clk(), t=clk()))
                own7 = [final_reads(u7, {"t": t_}, 2) for t_ in (clk() - 1, clk() + 10)]
                u7.note("km1-own", status="closed", fill="0")
                dig7 = [u7.hold("READ"), u7.digest_text(slot_of(clk()))][1]
            ok(u7.orders["km1-noanswer"]["status"] == "lost" and u7.reconcile() is True and
               "Пауза с " in dig7 and "Kalshi не отвечает на чтение счёта" in dig7, "an order whose answer was lost "
               "looked up and lost; a hold named in the digest")
            ok(own7 == [False, True], "a proof waits for the record of its own orders, not of those before it")
            ok(all(s_ is True for t_, s_ in fk7.sent if t_.startswith("KM1 · пауза")), "a hold told without a sound")
            # a reprove over a tree that holds an order whose answer was lost, another gone with no record, and beside
            # a settlement listed late: none of them its own, it passes; an order of its own with no record - it fails
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "bids resting again")
            o4 = [o for o in fk7.orders if o["ticker"] == "N4-E4-M"][-1]
            fk7.norec.add(o4["order_id"])
            o4["status"] = "canceled"
            o4["_hist"].append((0, "canceled"))
            ok(serve7(2) == 0 and "hold" not in st7(), "an order gone with no record")
            for i in range(6, 12):
                fk7.series["N%d" % i] = dict(fk7.series["N1"], ticker="N%d" % i)
                fk7.markets.append(syn("N%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=40000 + 600 * i))
                fk7.books["N%d-E%d-M" % (i, i)] = {"yes": {Fr(86, 100): Fr(12)}, "no": {Fr(12, 100): Fr(8)}}
            fk7.settle("N2-E2-M", "yes")
            fk7.settles[-1]["_seen"] = 10 ** 9
            R.write_private(p7.var + "/prove-1.json", json.dumps({"code_sha256": "0", "pass": True}).encode())
            R.write_atomic(p7.state, json.dumps(dict(st7(), hold={"t": clk() - 60, "reason": "READ"})).encode())
            with under("reprove"):
                rc7 = mode_reprove(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep)
            states = sorted(o["status"] for c_, o in replay((R.read_text(p7.orders) or "").split("\n")).items()
                            if c_ == "km1-noanswer" or o.get("oid") == o4["order_id"])
            ok(rc7 == 0 and rec7() == "reprove" and states == ["gone", "lost"], "a reprove beside Kalshi's lag, an order "
               "lost and one with no record: %s" % ([rc7, rec7(), states],))
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            os.rename(p7.var + "/prove-2.json", p7.var + "/prove-2.was")
            was_shown, old7, n0 = fk7.shown, {o["order_id"] for o in fk7.orders}, len(fk7.log)
            fk7.shown = lambda o: None if o["status"] == "canceled" and o["order_id"] not in old7 and any(
                m_ == "DELETE" and p_ == "/portfolio/events/orders" for m_, p_, _q in fk7.log[n0:]) else was_shown(o)
            with under("reprove"):
                rc7 = mode_reprove(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep)
            del fk7.shown
            ok(rc7 == 4 and rec7() == "reprove" and {g_: R.load_json(p7.var + "/prove-2.json")[g_] for g_ in (
                "G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER")} == {
                    "G-POST": True, "G-REST": True, "G-CROSS": True, "G-CANCEL": True, "G-STOP": True, "G-LEDGER": False},
               "an order of its own with no record: the reprove fails: %s" % rc7)
        finally:
            TERM[0] = False
            R.disk_available = was_room
            HOOK_PATHS[0] = paths
        # the Boss's messages (TZ-72), in a world of their own: KM1 serving the stand-in from a state of its own - three
        # bids, two filled at 0.86; «Статус» with both open; one settled won, then a results digest; the other settled
        # lost, then a digest counting from the last; a start after slots passed while it was down; the digest and
        # «Статус» reading nothing of the venue; the attestation's reminders, its renewal and a reminder late. Every
        # line expected is the stand-in's own money: 50 less two fills of 0.10 at 0.86, plus 0.10 for the one won
        p6 = Paths(etc=root + "/etc", var=root + "/var6", svc=here, attest=root + "/attest6/attest.json")
        fk6 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 4):
            fk6.series["M%d" % i] = {"ticker": "M%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk6.markets.append(syn("M%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=86000 - 600 * i))
            fk6.books["M%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}

        def serve6(n):
            with under("serve"):
                return mode_serve(p6, fk6.kalshi, fk6.telegram, clock=clk, sleep=clk.sleep, max_loops=n)

        def news(since, word):
            return [(t_, s_) for t_, s_ in fk6.sent[since:] if word in t_]

        def next_slot():
            return min(x_ for x_ in (slot_of(clk() + 3600 * h_) for h_ in range(1, 13)) if x_ > clk())

        def attest6(exp_):
            R.write_atomic(p6.attest, json.dumps({"t": clk(), "http": 200, "exp": exp_}).encode())

        HOOK_PATHS[0] = p6
        try:
            os.makedirs(p6.var, mode=0o700)
            os.makedirs(os.path.dirname(p6.attest), mode=0o700)
            R.write_private(p6.state, (json.dumps(new_state(Fr(50), clk), sort_keys=True, indent=1) + "\n").encode())
            t6 = clk()
            d6 = time.strftime("%d.%m", time.gmtime(int(t6)))
            ok(serve6(3) == 0 and len([o for o in fk6.orders if o["status"] == "resting"]) == 3,
               "the messages' world: three bids resting")
            fk6.hit("M1-E1-M", Fr(1, 10))
            fk6.hit("M2-E2-M", Fr(1, 10))
            clk.sleep(LEDGER_S)
            ok(serve6(14) == 0, "serve runs")
            n6 = len(fk6.sent)
            fk6.push("Статус")
            ok(serve6(4) == 0, "serve runs")
            said = [t_ for t_, _s in fk6.sent[n6:] if t_.startswith("KM1 · Kalshi · ")]
            ok(len(said) == 1 and "Открытых позиций: 2, в них 0,17 $" in said[0].split("\n") and
               "Баланс на Kalshi: 49,83 $ · с купленным 50,00 $ (на старте 50,00 $)" in said[0].split("\n") and
               "Купленное, ещё не рассчитано" not in said[0] and "M1-E1-M" not in said[0],
               "«Статус» with two positions open: their count, their sum and the cash, never their list: %s" % said)
            fk6.settle("M1-E1-M", "yes")
            clk.sleep(LEDGER_S)
            ok(serve6(40) == 0 and [t_ for t_, _s in fk6.sent if t_.startswith("KM1 запущен")][-1].count(
                "\nБаланс на Kalshi: ещё не прочитан\n") == 1, "a start shows no cash read before it beside the "
                                                                "positions read at it")
            s1 = next_slot()
            clk.sleep(s1 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines1 = dig[0][0].split("\n") if len(dig) == 1 else []
            want1 = ["KM1 · сводка на %s" % clock_text(s1, s1), "Баланс на Kalshi: 49,93 $",
                     "Купленное ждёт расчёта: 1 поз. на 0,09 $ по цене покупки", "Всего: 50,01 $ (на старте 50,00 $)",
                     "С %s: рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $" % clock_text(t6, s1),
                     "С запуска %s: рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $ · на контракт +14,00 ¢" % d6]
            ok(len(dig) == 1 and dig[0][1] is True and lines1[:6] == want1 and len(lines1) == 9 and
               re.fullmatch(r"Под риском: [0-9]+,[0-9]{2} \$ из лимита 50 \$", lines1[6]) and
               lines1[7] == "Проверка: решения пока нет; единиц готово 0, следующая проверка — на 100" and
               lines1[8] == "Спорт, выборы, развлечения пропускаются: срок подтверждения местоположения не прочитан "
                            "(reader unread)" and R.fx((R.load_json(p6.state) or {}).get("cash")) == fk6.cash,
               "one results digest at its slot, without sound, its lines the stand-in's money: %s" % lines1)
            fk6.settle("M2-E2-M", "no")
            clk.sleep(LEDGER_S)
            ok(serve6(40) == 0, "serve runs")
            s2 = next_slot()
            clk.sleep(s2 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines2 = dig[0][0].split("\n") if len(dig) == 1 else []
            want2 = ["KM1 · сводка на %s" % clock_text(s2, s2), "Баланс на Kalshi: 49,93 $",
                     "Купленное ждёт расчёта: 0 поз. на 0,00 $ по цене покупки", "Всего: 49,93 $ (на старте 50,00 $)",
                     "С %s: рассчитано 1 — выиграли 0, проиграли 1; итог -0,09 $" % clock_text(s1, s2),
                     "С запуска %s: рассчитано 2 — выиграли 1, проиграли 1; итог -0,07 $ · на контракт -36,00 ¢" % d6]
            ok(len(dig) == 1 and dig[0][1] is True and lines2[:6] == want2 and not news(0, "итог дня"),
               "the next digest counts from the last; no day's summary: %s" % lines2)
            fk6.tg_down = True                           # the next slot's digest refused by Telegram
            s3 = next_slot()
            clk.sleep(s3 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            refused = (len(fk6.sent) == n6, (R.load_json(p6.state) or {}).get("digest_mark", {}).get("t"),
                       (R.load_json(p6.state) or {}).get("digest_slot"))
            fk6.tg_down = False
            s4 = next_slot()
            clk.sleep(s4 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines4 = dig[0][0].split("\n") if len(dig) == 1 else []
            ok(refused == (True, s2, s3) and len(dig) == 1 and lines4[:2] == ["KM1 · сводка на %s" % clock_text(
                s4, s4), "Баланс на Kalshi: 49,93 $"] and lines4[4] == "С %s: рассчитано 0 — выиграли 0, проиграли 0; "
                                                                     "итог +0,00 $" % clock_text(s2, s4),
               "a digest Telegram refused: its slot passed, its mark kept - the next counts from the last the Boss "
               "received: %s %s" % (refused, lines4))
            clk.sleep(13 * 3600)
            n6 = len(fk6.sent)
            ok(serve6(2) == 0 and not news(n6, "KM1 · сводка на ") and not news(0, "итог дня") and
               not news(0, "поставлено заявок"), "a start after slots passed while it was down: no digest of them, no "
                                                "day's summary, no hourly digest")
            with under("serve"):
                K6, T6, k6, tg6 = open_venue(p6, fk6.kalshi, fk6.telegram)
                u6 = Unit(p6, k6, tg6, T6, clock=clk, sleep=clk.sleep)
                u6.load_venue()
                n_log = len(fk6.log)
                txt6 = u6.digest_text(slot_of(clk())) + "\n" + u6.status_text()
                u6.st["cash_t"] = clk() - CASH_FRESH_S - 1
                stale = u6.cash_parts(u6.tally())
            ok(len(fk6.log) == n_log and "Баланс на Kalshi: 49,93 $" in txt6.split("\n") and
               stale == ("49,93 $ — прочитан %s" % clock_text(clk() - CASH_FRESH_S - 1, clk()), "49,93 $"),
               "the digest and «Статус» read nothing of the venue: the cash as the reconciliation read it, its instant "
               "beside it once older than CASH_FRESH_S")
            # the attestation's end read from the reader's record, kept fresh, at instants of Batumi's day: no reminder
            # a day and more ahead; a day before, three hours before and at the cut-off, each once, with a sound; a
            # later end - the renewal, once; an end read three hours or less ahead - its last reminder alone; an end
            # whose day ahead falls in Batumi's night - its reminder at 21:00 in Batumi before it, never in the night
            def pre(exp_, t_):
                return ("KM1 · через %d ч, %s, истекает подтверждение местоположения в Kalshi. Подтвердите его в "
                        "приложении Kalshi — иначе в %s бот снимет заявки на спорт, выборы и развлечения." % (
                            (exp_ - t_ + 1800) // 3600, clock_text(exp_, t_), clock_text(exp_ - 3600, t_)), False)

            t_day = (int(clk()) // 86400 + 1) * 86400 + 8 * 3600     # the next 08:00 UTC, 12:00 in Batumi
            clk.sleep(t_day - clk())
            exp6 = t_day + 25 * 3600                                 # 09:00 UTC the day after, 13:00 in Batumi
            attest6(exp6)
            n6 = len(fk6.sent)
            ok(serve6(3) == 0 and not news(n6, "подтверждение местоположения") and
               (R.load_json(p6.state) or {}).get("attest_last") == exp6,
               "the first end read, a day and more ahead: no reminder, no renewal")
            told = []
            for at_, kind in ((exp6 - 86400 + 30, "pre"), (None, None), (exp6 - 3 * 3600 + 30, "pre"),
                              (exp6 - 3600 + 30, "off")):
                if at_ is not None:
                    clk.sleep(at_ - clk())
                attest6(exp6)
                t_r, n6 = clk(), len(fk6.sent)
                serve6(3)
                got = news(n6, "подтверждение местоположения")
                if kind is None:
                    told.append(got == [])
                elif kind == "off":
                    told.append(got == [("KM1 · подтверждение местоположения в Kalshi истекает %s: заявки на спорт, "
                                         "выборы и развлечения сняты и не ставятся, пока вы не подтвердите его в "
                                         "приложении Kalshi." % clock_text(exp6, t_r), False)])
                else:
                    told.append(got == [pre(exp6, t_r)])
            ok(told == [True, True, True, True], "the reminders a day and three hours before the end and at the "
                                                 "cut-off, each once, with a sound: %s" % told)
            exp_r = exp6 + 7 * 86400
            attest6(exp_r)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            renew = news(n6, "подтверждение местоположения")
            n6 = len(fk6.sent)
            serve6(3)
            ok(renew == [("KM1 · подтверждение местоположения обновлено — действует до %s. Всё в порядке." %
                          clock_text(exp_r, t_r), False)] and not news(n6, "подтверждение местоположения"),
               "a later end: the renewal told once, with a sound; the same end again - nothing: %s" % renew)
            exp_l = int(clk()) + 2 * 3600
            attest6(exp_l)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            late = news(n6, "подтверждение местоположения")
            ok(late == [pre(exp_l, t_r)], "an end read three hours ahead: its last reminder due alone: %s" % late)
            exp_n = (int(clk()) // 86400 + 3) * 86400 + 21 * 3600    # 21:00 UTC: its day ahead 01:00 in Batumi
            clk.sleep(exp_n - 28 * 3600 - 60 - clk())                # a minute before 21:00 in Batumi the day before
            attest6(exp_n)
            n6 = len(fk6.sent)
            serve6(3)
            before = news(n6, "подтверждение местоположения")
            clk.sleep(90)
            attest6(exp_n)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            night = news(n6, "подтверждение местоположения")
            ok(before == [] and night == [pre(exp_n, t_r)] and night[0][0].startswith("KM1 · через 28 ч, "),
               "an end whose day ahead falls in Batumi's night: its reminder at 21:00 in Batumi before it: %s" % night)
        finally:
            HOOK_PATHS[0] = paths
        # the unit's read of systemd and KH, each under its own policy; systemctl stood in by a script on PATH that
        # writes to its stderr, which subprocess discards to the null device
        bindir = root + "/bin"
        os.makedirs(bindir, mode=0o700)
        R.write_private(bindir + "/systemctl", b"#!/bin/sh\nprintf 'LoadState=not-found\\nActiveState=inactive\\n'\n"
                                               b"echo 'a warning' >&2\n")
        os.chmod(bindir + "/systemctl", 0o700)
        saved = os.environ.get("PATH")
        os.environ["PATH"] = bindir + ":" + (saved or "/usr/bin:/bin")
        buf, n_refused = io.StringIO(), len(REFUSED)
        try:
            with under("unit"), contextlib.redirect_stdout(buf):
                rc_u = mode_unit("selftest")
            with under("host"):
                kh = assert_kalshi_host()
        finally:
            os.environ["PATH"] = saved if saved is not None else "/usr/bin:/bin"
        sys.stdout.write(buf.getvalue())
        ok(rc_u == 0 and "UNIT selftest LoadState=not-found ActiveState=inactive" in buf.getvalue() and len(kh) == 2
           and len(kh[1]) == 5 and len(REFUSED) == n_refused, "systemd's read and KH under their own policies")
    finally:
        HOOK_PATHS[0] = P
        remove_tree(root)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], R.peak_line()))
    return 0

# ---- main ----------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("KM1 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    try:
        if mode == "serve":
            rc = mode_serve()
        elif mode == "host":
            rc = mode_host()
        elif mode == "find-chat":
            rc = mode_find_chat()
        elif mode == "ready":
            rc = mode_ready()
        elif mode == "prove":
            rc = mode_prove()
        elif mode == "reprove":
            rc = mode_reprove()
        elif mode == "clear-stop":
            rc = clear_stop(P)
        elif mode == "status":
            rc = mode_status()
        elif mode == "unit" and len(argv) == 3:
            rc = mode_unit(argv[2])
        elif mode == "selftest":
            rc = mode_selftest()
        else:
            out("usage: km1-bot.py serve|host|find-chat|ready|prove|reprove|clear-stop|status|unit LABEL|selftest")
            rc = 2
    finally:
        out("END %s; %s" % (mode, RULES["r"].peak_line() if RULES else "frozen files not loaded"))
    return rc


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
