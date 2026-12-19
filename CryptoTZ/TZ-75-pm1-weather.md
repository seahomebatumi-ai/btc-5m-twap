# TZ-75 — PM1's gate: does a post-only bid for the favourite one tick above the best bid on Polymarket's weather markets — first in its queue, filled by the first taker order that gave a maker the favourite at a price in [0.80, 0.95), held to settlement with no fee — earn, by days, on fifty-five past days no one has read?

**Canonical filename:** `TZ-75-pm1-weather.md`. The committed file takes this name and no other.

**Written 2026-12-19.**

**Executor model: Claude Opus 5.5.** Reads of a venue over the network, a gate's arithmetic, a reference's agreement
on kept replies, and the first label read of a set no one has read.

**Required System Map revision:** `2026-12-19-d`, which ships with this TZ.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0 and its table, with its
notes on `research/tz56-k0-favourite.py` and `research/tz74-pm0-maker.py`; §1; §2.3, the recorder's store; §2.6, the
reward book's store; §3, the code table's rows of `research/tz56-k0-favourite.py` and `research/tz74-pm0-maker.py`, the
units and the trees; §4's rows of K0, KM0 and PM0; §5, its phase table and "What has been read"; §6, the rows `host`,
`host identity, for TZ host gates`, `the capture host's memory, read by TZ-74, 2026-12-18`, `language`, `git remote`,
`egress`, `venue edge — the User-Agent`, `disk`, `disk floors and caps, as each code reads them`, `headroom — measured
on total free space, and conditional`, `public fills — Data API v2`, `Polymarket's gamma and Data API outside the reward
book — read by the Architect, 2026-11-22 and 2026-11-27`, `process supervision`, `memory`, `sandbox limit — network`,
`GitHub Releases — the archives' destination`, `sandbox limit — destructive actions` and `harness — background
output`; §7 items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132, 137, 138, 144, 150, 151, 156, 167, 174, 177,
201, 203, 204, 221, 228, 252, 254, 256, 257, 258, 259 and 260; §9, rows O4, O7 and O15.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. It reads nothing
of any capture but §0.3's and §3.13's counts (§2 item 2).

**When:** at any time. Every day of the set ended by 2026-10-27 00:00:00 UTC, and a market of it closed after
**2026-10-28 12:00:00 UTC**, epoch `1793188800`, is counted `late`, not read (§1); `frame` and `census` assert the
instant passed. From §3.1 on, about four to six hours of wall clock, almost all of it the venue's replies (§6).

**What this TZ is.** Map §9 row O4, its first step, and map §7 item 259, which fixed PM1 — the robot's rule — and this
gate before any of its days was read. **PM0's first look read EARN** — the makers' side of the favourite on
Polymarket, `+2.34` cents a share by days on 2026-12-01 to 2026-12-16 (TZ-74; item 257) — but those were every maker's
fills, and explored on those days **a queue ahead of a bid took the edge**: a market's first band fill earned, a fill
behind twenty shares about nothing; and on a weather market **a bid one tick above the best bid stands first in its
queue for a tenth of a cent** (item 259). So the robot bids one tick above the best bid, and this TZ gates that rule:
**on Polymarket's weather markets — `feeType` `weather_fees` — ending 2026-09-02 to 2026-10-26 and created on or after
2026-09-02, each member's money is the first taker order in its window `[endDate − 86,400 s, endDate)` that gave a maker
the favourite at a traded price `p` in `[0.80, 0.95)`, counted at `p` plus one tick, held to settlement, no fee.** Every
such market is read — a census, no draw — each day with at least ten members one unit, and the units' means read once
by a one-sided t at `1/400`: **EARN, NO EARN or UNDECIDABLE**. It writes the weather class, the creation and tick tests,
the census of each member's band fills, the first fill and its tick, the units and the reading; the frame, the maker's
side, the window and the t-test are TZ-74's committed instrument, `research/tz74-pm0-maker.py`, loaded by its SHA-256,
over TZ-56a's, which it loads the same way. **Its rehearsal frames and censuses 2026-11-28, read already, and its eleven
figures must equal those of the Architect's reference, written apart (Appendix B), on the same kept replies, before any
request of the fifty-five days.** Its inputs leave in the Release **`tz-75-pm1-inputs`** (CANON hard rule 16). **An EARN
opens the robot's TZ; a NO EARN or an UNDECIDABLE builds no robot on this edge** (§1, the decisions). Public data alone,
no money, no key, no new server; no unit and no other host is touched.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz75-work /root/tz75-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz75-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument and the reference, staged beside the files the instrument loads

Extract Appendix A and Appendix B from this TZ as the primary checkout carries it after contract §1's pull, and copy
TZ-74's and TZ-56a's committed instruments from the same checkout beside the instrument, with this script, verbatim, its
one argument the destination:

```
/root/tz04a-env/venv/bin/python -B - /root/tz75-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-75-pm1-weather.md"
COPIED = ("research/tz74-pm0-maker.py", "research/tz56-k0-favourite.py")
DEST = sys.argv[1]
WANT = {
    "research/tz75-pm1-weather.py": "a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1",
    "tz75-reference.py": "957ae5162f42b4b5fc85b46746dc0ee1f3db53c31712a05ab238c4d0ecfbc3c1",
    "research/tz74-pm0-maker.py": "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7",
    "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
}
with open(SRC, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
found, i = {}, 0
while i < len(lines):
    if lines[i].startswith("```") and " file=" in lines[i]:
        name, j = lines[i].split(" file=", 1)[1].strip(), i + 1
        while lines[j] != "```":
            j += 1
        found[name] = ("\n".join(lines[i + 1:j]) + "\n").encode("utf-8")
        i = j
    i += 1
assert sorted(found) == ["research/tz75-pm1-weather.py", "tz75-reference.py"], sorted(found)
for rel in COPIED:
    with open(os.path.join("/root/btc-5m-twap", rel), "rb") as fh:
        found[rel] = fh.read()
for name in sorted(found):
    data = found[name]
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest())
EOF
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz75-pm1-weather.py` | 1,191 | 70,766 | `a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1` |
| `tz75-reference.py` | 297 | 13,488 | `957ae5162f42b4b5fc85b46746dc0ee1f3db53c31712a05ab238c4d0ecfbc3c1` |
| `research/tz74-pm0-maker.py` | 1,097 | 64,937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` alone, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz75-work/stage/research/tz75-pm1-weather.py`, run from `/root/tz75-work` —
every mode asserts that its current directory is the work tree (`main`). It needs the standard library alone, and
`research/tz74-pm0-maker.py` beside it, which it executes from the bytes whose SHA-256 it asserts (`load_t74`) and which
executes `research/tz56-k0-favourite.py` beside it the same way (TZ-74's `load_k0`): **a file at any other hash is
BLOCKED before any mode runs.** The reference is not a repository file: it is staged, run once by §3.5, and kept by §9
in the forensic store.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
pointed at this TZ's revision and row counts, and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in
the primary checkout `/root/btc-5m-twap`: revision `2026-12-19-d`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived
as the first 12 hex characters of their files' SHA-256; the table's **98** rows each printed in lines, bytes and SHA-256
— **95** `frozen` rows asserted equal to the map, `research/tz56-k0-favourite.py` and `research/tz74-pm0-maker.py`
among them, **2** `tracked`, **1** `reported`; and the map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS`
or stops at the first mismatch, which is BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, with `S` first set to the scratchpad directory the session's system prompt names, output
verbatim into `logs/03-host-gate.log`:

```
date -u; date -u +%s
nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
uptime -s
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-recorder /var/lib/btc-rewardbook /root/btc-forensics
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c` prints at least `1`. With H1 this is map §6's
  host identity.
- **H3** — the interpreter prints `3.12.` (map §6, language).
- **H4** — `gh auth status` counts at least `1` login: B-UPLOAD's and the pull request's route (map §6, git remote).
- **Memory gate** — `MemAvailable` at least `157,499,106` bytes (§0.4) at the first read above or, where it is below, at
  one of four more reads 60 s apart, the last deciding, run as a background command of the session (map §7 items 137 and
  228) and appended to the same log:

```
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 157499106 ] && break; done >> /root/tz75-work/logs/03-host-gate.log
```

- **Disk gate** — `avail` at least `6,361,691,000` bytes (§0.4).

Any of these six failing is BLOCKED. **The rest is printed and carries no threshold:** the five units — §3.3 records
them for G-STILL; `telemetry-watch`'s state, on which map §6's headroom is conditional; the recorder's, the reward
book's and the forensic store beside `df`, and **free space over the floor** — `avail` − `4,361,691,000`; the
worktrees; and the listing of the directory that holds the session's own, whose UUID directories `I scratch` names live
or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`157,499,106`** bytes (`MEM_FLOOR`): TZ-56a's floor, twice its `PEAK_BOUND`,
`65,679,360`, at the host's ratio TZ-37 measured, `1.199` — `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, an identity the
self-test asserts (map §6 memory; §7 items 137 and 156). **Every mode of this file peaked below that bound in the
Architect's runs under Python 3.12.3 on 2026-12-19** (§1, the path): `selftest` `46,878,720`, `fingerprint` `38,572,032`, `number` `36,904,960`, `still` `36,900,864`, `scratch`
`36,835,328`, `probe` `39,505,920`, **`rehearse` `46,510,080`** — 2026-11-28 framed and censused live — `agree`
`37,105,664`, `frame` `46,620,672` and `census` `44,191,744` at two days' size, `recensus` `46,673,920`, `score`
`37,326,848`, `pack` `38,367,232`, `verify` `40,042,496` and `reclaim` `39,190,528`; **the reference `R` `51,228,672`**,
read by its parent as its child's peak; the memory of TZ-56a's `build_frame` does
not grow with a listing, and the census and `day_units` read their files a line at a time, `day_units` keeping each
member's band fills — about `12` a weather member, a few hundred bytes. TZ-74's modes, this code's frame and fills at
sixteen days' size, peaked on the host at most `47,882,240` (its report §2.10). Every mode that reads the venue or the
set re-reads `MemAvailable` at its start, again every `60` s below the floor, five reads at most, the last deciding
(TZ-56a's `floor_check`); glibc's mmap threshold and arena count are TZ-56a's, set when its file is loaded
(`MALLOC_TUNED`). TZ-74 read `MemAvailable` `218,676` and `222,884` kB at its start and end (map §6).

**Disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while the instrument writes (`DISK_FLOOR`,
read by TZ-56a's `disk_check` after every 200 replies a source serves and every sorted run or `100,000` frame rows
written, and by `reclaim` before each copy) and at least **`6,361,691,000`** at the start of every mode that reads the
venue or the set (`DISK_GATE`). **The floor:** TZ-74's — the host's `2,000,000,000`, kept as the reserve of the units
still running and the host's other tenants, and one day of the fastest drain map §6 records on this host, the
consumer's `2,361,691,000` bytes a day: `4,361,691,000`. **The gate:** the floor and this run's bound, `2,000,000,000` —
`6,361,691,000`, an identity the self-test asserts. **Its tree, about `1,500,000,000` bytes at most** [modelled from the
Architect's runs, §1]: the fifty-five days' kept listings, about `730,000,000` at 2026-11-28's `46,523` bytes a page and
TZ-74's `285` pages a day; the census's kept replies, about `510,000,000` at `ROWS_MAX` and 2026-11-28's `6,137` bytes a
request; the frame's index and sorted runs while it is built, about `320,000,000`, removed by it; the frame and the
census, about `65,000,000` at `ROWS_MAX`; the rehearsal's, about `31,000,000`; `recensus`'s copies, about
`65,000,000`; the Release's gzipped copies, about `15,000,000`; the worktree's checkout, about `29,000,000`; the logs;
and §9's forensic copies, about `20,000,000`. A day's listing at its pages cap, `3,000`, with every page kept would
outgrow the bound, and `disk_check` BLOCKs it before free space falls below the floor. TZ-74's §0.3 read
`8,514,170,880` bytes free at its start, 2026-12-18 (its report).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (TZ-56a's `mode_number` under this TZ's number): **NUMBER** — `CryptoTZ/` on
`origin/main` holds `CryptoTZ/TZ-75-pm1-weather.md` and no other file whose name begins with `TZ-75-`, and
`CryptoReports/` none (CANON hard rule 2); `FAIL` is BLOCKED. Then `git -C /root/btc-5m-twap ls-remote origin`, into
`logs/05-refs.log`, printed as counts by prefix and every line that differs from map §1's read (map §7 item 177).
**BLOCKED** where `refs/heads/tz-75-pm1-weather` or `refs/tags/tz-75-pm1-inputs` already exists, or `main` does not
carry revision `2026-12-19-d`.

---

## 1. Why this TZ exists

Function names here are Appendix A's, TZ-74's instrument's where written `t74.`, or TZ-56a's where written `k0.`.

**The question** — map §9 row O4 and map §7 item 259: on Polymarket's weather markets ending 2026-09-02 to 2026-10-26,
does a post-only bid for the favourite placed one tick above the best bid at the start of a market's last day — first
in its queue, filled by the first taker order that gives a maker the favourite at a price in `[0.80, 0.95)`, at that
price plus the tick, held to settlement, paying no fee — earn, **day by day**? **Why it is asked.** TZ-74 read PM0 EARN:
on 2026-12-01 to 2026-12-16 the makers of the favourite outside crypto, sports and finance earned `+2.34` cents a share
by days, `88%` of its members weather markets (item 257). That reading is every maker's fills, at every place in the
queue. **Explored on those days, in sample** (items 257 and 259): a weather market's first band fill of its window —
what a bid first in its queue meets — earned `+0.97` cents a share at its price; the first fill larger than `5`, `20`
and `50` shares — what a bid with that many shares resting ahead of it meets — `+0.68`, `+0.10` and `−0.10`: **a queue
ahead takes the edge**, so PM0's rule, joining the best bid behind the orders there, would keep about nothing; and every
weather member's document carried a tick of `0.001` — **one tick above the best bid is first in its queue for a tenth of
a cent**. Item 259 therefore changed the robot's rule before any build — **PM1**: on a weather market, inside its window,
a post-only bid for the favourite one tick above the best bid wherever that stays below the best ask and in
`[0.80, 0.95)`, the venue's minimum size, one fill a market, held to settlement — and, on the Boss's question of
2026-12-19 whether the proof can take days, fixed its gate on past days no one has read, where weeks of the robot's own
fills would otherwise be needed. **This TZ is that gate.**

**The rule — fixed by item 259 before any of the fifty-five days was read; its terms written exactly in item 260.**
**The frame** (`pm1_class`, `t74.pm0_class`, `k0.poly_class`, `k0.listing_url`, `k0.build_frame`): for each day `d` of
**2026-09-02 to 2026-10-26**, gamma's `GET /markets/keyset` with `limit=100`, `closed=true`, `end_date_min=d−3600` and
`end_date_max=d+86400+3600`, page by page on its `next_cursor`. A market is a row where TZ-74's tests keep it — closed by
**2026-10-28 12:00:00 UTC**, else `late`; its document `v1`, or `v2` read as `v1`, else `version`; not the V2 pilot's,
else `pilot`; not one of the four markets map §5 names read, else `named`; its `endDate` in one of the fifty-five days,
else `outside`; two outcomes and two tokens, else `shape`; resolved wholly to one outcome, else `result`; carrying its
close, else `close`, and an event, else `event`; its fee type beginning with neither `crypto`, `sports` nor `finance`,
else `domain` — **then, this file's three: its `feeType` exactly `weather_fees`, else `weather`; its `createdAt` at or
after `2026-09-02 00:00:00 UTC`, else `created`, a document without one counted there too; and its
`orderPriceMinTickSize` one of the venue's ticks, `0.1`, `0.01`, `0.001` or `0.0001`, else `tick`.** A row keeps its
`endDate`'s instant, `end_us`, its creation's, `created_us`, and its document's tick. Its **key** is its event's series,
or its event where the event has none — a series-day is a day and a key. A market listed more than once is classified at
its first listing alone; a listing that returns a market outside the range it asked for is BLOCKED; the frame is written
sorted by day, key and id; **a day's listing of more than `3,000` pages, a frame of more than `100,000` series-days or
of more than `82,500` rows is BLOCKED** (`k0.FRAME_PAGES_MAX`, `k0.GROUPS_MAX`, `ROWS_MAX`, `1,500` a day). **G-FRAME:**
at most `82,500` rows, and at least `30` days holding at least `10` rows — else no census could reach `30` units.
**Why created on or after 2026-09-02:** a market created then was open at none of the snapshots of 08-01, 08-15 and
09-01 that map §5 names read; item 259's "after 2026-09-01 23:59:59 UTC" is taken at the next whole second, the second
between counted out — a narrower set, never a wider one.

**The census — every row read** (`census`, `Recorder`, `t74.maker_trade`, `k0.poly_market`, `k0.poly_trade`): each row,
in the frame's order, by K0's own request — `GET /v2/trades` of the Data API with `condition=<id>`, `taker_only=true`
and `limit=1000`, page by page on its `next_cursor`, newest first, until a page ends before its window or the cursor
ends — **its window ending at its `endDate`, `[endDate − 86,400 s, endDate)`**. **The maker acquired the other side, at
the other side's price** — TZ-74's `maker_trade`, which turns the taker's side over and runs K0's checks, unchanged.
**Every fill that gave a maker the favourite in the window and the band is kept, in reply order, as its second, the
maker's side, its price `p` and the taker's size; and the row marks whether any fill of its window — whatever its side
or price — traded at a price that is not a whole cent.** A row whose fee schedule TZ-56a does not read as the venue's
is `fee`, unread (K0's rule); a row with no band fill is `no_trade`; every other row is a **member**. One line a row, in
the frame's order — its day, key, id, its series-day's rows, its reason, its band fills, the cent's mark, pages and
fills read. **G-CENSUS:** at least **30** days hold at least **10 members** each. **The fail-fast:** after its 300th row
the census projects its time for all of them and BLOCKs above `18,000` s.

**A member's money** (`day_units`, `first_fill`, `member_tick`, `member_y`). **Its first fill** is the band fill of the
earliest second, and among the fills of that second the last in reply order — the reply is newest first. **Its tick** is
its document's where some fill of its window traded at a price that is not a whole cent, and otherwise the larger of its
document's and a cent. **Its money**, a share: `y = 1{the first fill's side won} − (p + tick)`. A post-only bid one tick
above the best bid, posted when the window opens, is the best bid: the first taker order that fills a bid for the
favourite — a sale of the favourite, or a purchase of the other outcome, which the venue's book matches against that
bid — meets it before any order at the old best bid, at the bid's own price: the price that order paid, `p`, plus a
tick. No fee — Polymarket charges a maker none — and no rebate, which needs `200,000` USD of 30-day maker volume (CANON
§1.1). **Why the tick so** (item 260): a closed market's document carries the tick of its last state, and the venue's
tick falls to `0.001` as a price nears the wings (map §6, venue constants) — so the document's tick is no evidence of the
tick in the window; a trade at a price that is not a whole cent is. On TZ-74's sixteen days `3,042` of `3,057` weather
members traded below a cent in their windows; the rest are counted at a cent.

**A day's unit.** Its members' mean money, each member weighed by its series-day's share, `1 / (the series-day's rows)`
— TZ-74's weights, so a market of a large event weighs what one of a small event does. **A day with fewer than `10`
members is not a unit, and fewer than `30` units is BLOCKED** (item 259 (b)). Exact rationals throughout. **A label is
read only by `rehearse` and the reference, of 2026-11-28, read already, and by `score`** (§2 item 8).

**The test — one look, over the units' means** (`reading_of`, `t74.look_reading`, `T_CRIT`). With `N` units, `30` to
`55`, `m` the mean of their means and `s²` their variance about it, `N − 1` in its denominator:

- **EARN** where the t against 0, `m √N / s`, reaches the one-sided critical t at **`1/400`** with `N − 1` degrees of
  freedom — `3.0380467448491750043` at 30 units down to `2.9269649641151637905` at 55, §4.6's table;
- **NO EARN** where not, and the t against `δ = 1` cent a share, `(m − δ) √N / s`, falls to the critical t's negative;
- **UNDECIDABLE** otherwise. EARN first where both. Every comparison exact: t reaches `c` where `m > 0` and
  `m² N ≥ c² s²` (`t74.look_reading`).

**False-reading probability: at most `1/400` an answer**, as normal, independent day means give it — stated, not
measured: the rule's sixteen day means on TZ-74's days, in sample, read Shapiro's `p` `0.89`, skew `−0.37` and lag-1
autocorrelation `−0.33` (item 260). The critical t's are mpmath 1.4.1's at 50 digits, each rounded up at its twentieth
significant digit so that its tail is at most `1/400` — scipy 1.18.1's agreeing to `1.5e-16` of each — and the
self-test checks each tail by TZ-74's own `t_tail`.

**Power, before any label — deciding nothing after one** (CANON PART II; map §7 item 60). At the rule's in-sample mean
and spread — `+0.891` cents a share, the sixteen day means' standard deviation `1.116` cents — **EARN `0.998` at 55
units, `0.976` at 40 and `0.897` at 30; at half that mean `0.52`, `0.34` and `0.22`; NO EARN at a true `−1` cent `1.00`
at every count** [modelled: the noncentral t]. December's weather days held `174` to `210` members each; a day of fewer
members has a noisier mean, and the power falls with it — the census prints the members by day.

**The explorations, before this TZ — each in sample, deciding nothing** (CANON PART VI). Items 257 and 259 on TZ-74's
sixteen days — the queue, the first fill, the tick — framed the rule; **item 260 read the rule as this TZ fixes it on
those days:** `+0.891` cents a share by days, 13 of 16 above 0, t `3.19`; barred, with no tick `+0.996`, behind `5`,
`20` and `50` shares `+0.596`, `+0.027` and `−0.197`. Their days, 2026-12-01 to 2026-12-16, are outside this set.

**The path, proved by the Architect on 2026-12-19**, under Python 3.12.3, his session reaching the venue. **`rehearse` —
2026-11-28 framed in `145` s from `519` pages, `883` weather rows in `80` series-days, its others `domain` `46,046`,
`late` `262`, `outside` `4,494`, `result` `75` and `weather` `49`; censused in `254` s, `883` requests, `188` members,
`187` of them below a cent; the reference written apart, on the same kept replies, its eleven figures equal:
`G-REHEARSAL PASS: 11 of 11`** — the same eleven figures again 20 minutes later, in the run below. **Then every block
and every mode of this file, in its order, on a double of the capture host** (§10, C9) — against `main` at `588b8bd`
with this revision's map and this file uploaded on it in one commit: §0.0's block; §0.1's script — the four files at
their hashes; `fingerprint` — `FINGERPRINT PASS: revision 2026-12-19-d; anchors 6 of 6, 4 re-derived; rows 98: frozen
95 of 95 equal, tracked 2, reported 1`; §0.3's block and its memory reread; `number` — `NUMBER PASS - 2 of 2`; §0.5's
refs; §3.1's block and `gh pr create --base main --head tz-75-pm1-weather --fill`; `selftest` — `67 of 67`, `46 of 46`,
`52 of 52`; `still` — recorded; `scratch` — an earlier session's directory `earlier` and a live one `live`, B-RECLAIM-
SCRATCH removing the first and `reclaim` refusing the second; `probe` — `2 of 2`; `rehearse`, `R`, `agree` —
`11 of 11`; then on a test copy of this file that changed only its days — 2026-11-28 and 2026-11-29, both read already
— `MIN_UNITS`, to `2`, and `T_CRIT`, given a row for one degree of freedom: `frame` — `1,786` rows in `163` series-days
from `997` pages in `277` s, `G-FRAME PASS`; `census` — `1,786` requests in `478` s, `385` members, `384` below a cent,
its fail-fast's line `census: 300 rows of 1786 in 72 s; 428 s projected for all`, `G-CENSUS PASS`; `recensus` — 2 of 2
byte for byte, in `13` s from the kept replies alone; `score` refused while the test copy stood uncommitted —
`BLOCKED: this file's commit is not on origin` — then, committed and pushed as §3.1 commits this file, `score` twice
the same bytes and `pack` twice the same bytes, nine assets, `87,339,772` bytes; B-UPLOAD verbatim — `exit=0`, the
stood-in Release holding the nine assets by name, bytes and SHA-256, none beyond, its tag lightweight at the pack's
commit, its notes `release-notes.md`; `still` again — `G-STILL PASS`, and on a unit restarted `G-STILL FAIL: changed
['liq-guard.service']`, the record unchanged; §0.3's block and the refs again; the report's draft; `reclaim` —
`RECLAIM PASS`; B-RECLAIM-OWN — `tz75-work exit=1`, the worktree list the primary checkout and `/root/btc-recorder-svc`;
the report pushed. **`verify`, this file's own code, against TZ-62's Release on GitHub itself** — `G-UPLOAD PASS: 5 of
5 … G-DOWNLOAD PASS: 5 of 5 downloads, 188765098 bytes; G-TAG PASS: tz-62-km0-inputs at 1a6bbd9d…` — and two wrong sets
refused. No `429` was met; the venue answered the Architect's address at about `0.28` s a listing page and `0.27` to
`0.31` s a fill request, where TZ-74's host read `0.112` and `0.185` (its report). Its rates and peaks are §0.4's and
§6's.

**What a reading is, and is not.** EARN says that on the fifty-five days the first taker order that gave a maker the
favourite in each market's last day would have filled a bid one tick above the best bid at a price that earned, day by
day, beyond what the days' spread explains — the takers' orders as they came, the bid taken first in its queue and
unseen by them. **It is not our bid's own fills:** a bid of ours can be met by a better-informed taker, turn the next
taker's choice, or be outbid in turn — a replay that held the book fixed earned where our live quotes lost (L1, CANON
§1.5). **So an EARN opens the live step, which measures our own fills, and opens nothing else.** `score` prints, barred,
the same money with no tick and behind `5`, `20` and `50` shares, each over its own units, the members' mean unweighted
and the members whose window traded below a cent — so that the verdict sees the queue's cost.

**The decisions, fixed now, before any of the fifty-five days is read** (map §7 item 259 (c) and (d)): **EARN** — the
robot's TZ: PM1 on the Stockholm host, the bot's wallet's whole balance (item 258 (1)), one minimum-size fill a market,
held to settlement; item 258 (1)'s stops — no equity stop above the balance, a stop on every sign of a fault; L1's
control and its Telegram bot, `@cryptorobottrader_bot` (item 259 (e)); written while this TZ runs and executed after its
verdict; **money added when item 258 (4)(a)'s engineering proof, this EARN and item 259 (d)'s live check all hold** —
on at least `90%` of the markets the robot fills, its fill is the first band taker order after its post, at its price;
**NO EARN or UNDECIDABLE** — no robot on this edge; a better rule is gated on days no one has read, from the markets
ending 2026-12-17 (map §5). **KM1 runs on whatever this reads.**

**The venue** (map §6, gamma and the Data API; §7 items 201, 203 and 204). Polymarket's documents carry `version`,
`feeType`, `createdAt` and `orderPriceMinTickSize`; a closed market's `feeSchedule` carries the venue's current terms
(item 201), which is why the census needs no fee: the maker pays none. A listing of a day moves after the day (item 203)
and a series' slug is the venue's to rename (item 204) — so this TZ's gates compare two programs on the same kept bytes,
and never a literal of the venue's live replies. Weather markets created before 2026-12-01 19:00 UTC are CTF markets
(CANON §1.1): the set is expected `v1`, and a `v2` document met is read as TZ-74 reads it.

**What this TZ decides.**

1. **The instrument**, `research/tz75-pm1-weather.py`, on the branch `tz-75-pm1-weather`; `main` carries it once the
   Boss merges after the verdict.
2. **The rehearsal of 2026-11-28 equal to the Architect's reference on the same kept replies, eleven figures** — and
   only then any request of the fifty-five days.
3. **The frame and the census on disk under their SHA-256 in `state.json`, rebuilt from their kept replies byte for
   byte, and the instrument's commit on `origin`** — and only then the labels, read once a run by `score`.
4. **PM1's gate**, and through the decisions above the robot's next step.
5. **The Release `tz-75-pm1-inputs`** on a lightweight tag at the instrument's commit: the frame and the census, every
   reply kept, the rehearsal's replies and both its figure files, and the score — verified by name, size, digest and a
   full anonymous download.
6. **Nothing on the host is touched** but this TZ's tree, the forensic store by exclusive create, and the directories
   earlier sessions left (§9).

**Data hygiene** (map §7 item 96). **No fill or result of a market of the set has been read by anyone.** Of
Polymarket's markets ending 2026-09-02 to 2026-10-26, map §5 names read those of the snapshots of 08-01, 08-15 and 09-01
alone — open markets at those instants, every one created by 2026-09-01: a market created on or after 2026-09-02 is in
none of them, and `created` counts every other out before its result is looked at. The venue's reward configurations
were read on 2026-10-27 (map §5), the day after the set's last day — item 259's reason for that day. No TZ, no Release
and no session of the Architect has read a fill or a result of a market ending in the set's days but those snapshots:
K0's looks read November, PM0 and the Architect's explorations December, the reward book's streams began on 2026-10-28.
**This TZ's own listings reach an hour past both ends** — the documents of markets ending from 23:00 UTC on 2026-09-01
and to 01:00 UTC on 2026-10-27 — each counted `outside` before its result is looked at, printed by no line, and
published in the Release unread. Every constant of this TZ — the days, the instants, the class, the creation's bound,
the window, the side, the first fill, the tick, the weights, `T_CRIT`, `MIN_MEMBERS`, `MIN_UNITS`, the decisions — was
fixed on map §7 items 257, 259 and 260, the explorations above and the CANON alone. §2 bars any read of the fifty-five
days outside the instrument's modes.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz75-pm1-weather.py` — new, byte for byte Appendix A's, on branch `tz-75-pm1-weather`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-75-pm1-weather-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; **and, by B-UPLOAD alone, the Release on the lightweight
tag `tz-75-pm1-inputs` at the instrument's commit**, published and not the latest, with §3.10's nine assets — **the
named exemption to items 8 and 10:** they carry the fifty-five days' prices, results and every reply, because publishing
a reading's inputs is CANON hard rule 16.

**Host paths it may write:** `/root/tz75-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); and in the
primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/` for the
report. **Host paths it removes, under §9 alone:** `/root/tz75-work/` with its worktree, and the directories `I scratch`
names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — `/var/lib/btc-recorder`,
   `btc-chainbook`, `btc-pairbook`, `btc-rewardbook`, both archives' state, `/var/lib/adv3-bot`, `/etc/adv3-bot`,
   `/var/lib/liq-guard` and `/etc/liq-guard`: the three audit hooks refuse every open and listing there (`policy`,
   `t74.policy`, `k0.policy`); only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.13's repeat of them read those
   roots.
3. **No unit is signalled, started, stopped, enabled, disabled or changed.** `systemctl show` and `is-enabled` are this
   TZ's reads of a unit, and `journalctl -u` and `/var/log/apt/history.log` its reads of why one changed, at §3.13 alone.
   **Nothing on the Kalshi host, or on any host but the capture host, is touched, read or reached.**
4. `/root/tz04a-env/`, `/root/tz01-env/` and every tree of map §3 are not modified; `/root/btc-forensics/` only by §9's
   exclusive create.
5. **Requests:** `gamma-api.polymarket.com` and `data-api.polymarket.com`, anonymously, through `k0.Net.get` and its
   headers `User-Agent: btc-5m-twap-tz75`, `Accept: application/json`, `Accept-Encoding: gzip`, in `probe`, `rehearse`,
   `frame` and `census` alone; `api.github.com`, `github.com` and its download hosts in `verify`, anonymously; `git`
   against `origin`; `gh` for the pull request, git's credential and B-UPLOAD. **No other request — no Kalshi request, no
   authenticated venue call, no order, no key of any venue — and no read of the fifty-five days by any command but the
   instrument's modes.** The reference makes no request: its own audit hook refuses any. These bind every request of the
   session, the Executor's own included (map §7 item 77).
6. **No process** but `git`, `systemctl` and `stat` from the instrument (`policy`), none from the reference; the shell's
   own commands as §0, §3 and §9 name them.
7. Nothing is pushed to `main` except the report of item 2.
8. **No label of the set is read before the frame and the census are on disk under the SHA-256 `state.json` records,
   G-REHEARSAL's and DETERMINISM's PASS are recorded there, and the instrument's commit is on `origin`** — `score`
   asserts all of them (`label_gate`). A label is a Polymarket market's `outcomePrices`. Exemptions, each named because
   the body needs it: (a) `frame`, which keeps a market as a row only where it resolved to one outcome, keeps every reply
   verbatim and writes each row's label into the frame file uninterpreted — `census` never reads a row's label; (b)
   `rehearse` and the reference, which read the labels of 2026-11-28, read already (map §5); (c) `score`, which reads the
   set's labels once a run, each run a line of the read ledger.
9. **The fail-fast stops the census** where after its 300th row its time for all of them projects past `18,000` s —
   BLOCKED.
10. **No single market's or fill's price, size or result is printed or written outside `/root/tz75-work/`** but in the
    Release: the instrument prints sums over a frame, a day, the units or the members, and the reference its eleven
    figures, sums over 2026-11-28. **This binds the Executor's own reads** (map §7 item 118): no file under `run/`,
    `rehearsal/`, `recensus/` or `release/` is printed, whole or in part, by any command but the instrument's modes, the
    reference and `sha256sum`, `stat`, `wc` and `du`; `state.json`, the read ledger, `release-set.json`, `verify.json` and
    every file under `logs/` may be printed.
11. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz75-work/wt/research/tz75-pm1-weather.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz75-work`. The worktree's `research/` holds TZ-74's and TZ-56a's
files at their frozen hashes (map §0), which `I` loads beside itself. `nice -n 19 /root/tz04a-env/venv/bin/python -B -I
/root/tz75-work/stage/tz75-reference.py` is written **`R`**. Every command's output goes to `logs/`, one file per step,
and is quoted in the report. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without
its `worktree remove`; **on a BLOCK or a FAIL after it**, the run goes to §3.13 and §9, skipping every step that needs a
PASS it lacks. **Where the session's permission classifier refuses a command of a block named B-…**, the Executor
prints the block unchanged, the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it
through the reads this TZ names — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and
144). **No block waits in the foreground** (map §7 item 228): a wait runs as a background command of the session, its
output to its log, read until its last line.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-75-pm1-weather /root/tz75-work/wt origin/main
install -m 0644 /root/tz75-work/stage/research/tz75-pm1-weather.py /root/tz75-work/wt/research/tz75-pm1-weather.py
sha256sum /root/tz75-work/wt/research/tz75-pm1-weather.py /root/tz75-work/wt/research/tz74-pm0-maker.py /root/tz75-work/wt/research/tz56-k0-favourite.py
git -C /root/tz75-work/wt add research/tz75-pm1-weather.py
git -C /root/tz75-work/wt commit -m "TZ-75: PM1's gate - a bid one tick above the best bid on Polymarket's weather markets, by days - research/tz75-pm1-weather.py"
git -C /root/tz75-work/wt push -u origin tz-75-pm1-weather
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-75-pm1-weather
```

`sha256sum` prints §0.1's three hashes; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-75-pm1-weather --fill` into `logs/31-pr.log` — its title and body the
commit's; without `--fill` or both `--title` and `--body`, `gh` refuses a session with no terminal.

### 3.2 The self-test

`I selftest` into `logs/32-selftest.log`: TZ-74's checks on this host first, under this TZ's work tree and TZ-74's own
identity — TZ-56a's **`SELFTEST PASS: 67 of 67 checks`** among them, then **`SELFTEST PASS: 46 of 46 checks`** — then
this file's — **`SELFTEST PASS: 52 of 52 checks`**; no request.

### 3.3 The units, and the directories beside this session

`I still` into `logs/33-still.log` records the five units' `MainPID`, `NRestarts` and `ActiveState`. Then `I scratch
"$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above `$S` — names
each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones
alone, one paste:

```
cd /root/tz75-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz75-work/wt/research/tz75-pm1-weather.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 G-PROBE

`I probe` into `logs/34-probe.log` (TZ-74's `mode_probe`, under this TZ's headers): one request per Polymarket endpoint
the run reads, through TZ-56a's `Net.get` — gamma's keyset listing of 2026-11-28, read already, and a Data API fills page
of K0's probe condition — each asserted served `200` and parsed with its keys, its bytes, SHA-256 and the request's
headers printed. **`G-PROBE PASS: 2 of 2`**; any refusal is BLOCKED and printed in the venue's words. No request of the
fifty-five days.

### 3.5 G-REHEARSAL — 2026-11-28, read already, against the reference

`I rehearse` into `logs/35-rehearse.log` (`mode_rehearse`), **as a background command**, the log read until its last
line: 2026-11-28 framed and censused under this file's rules, every reply kept under `rehearsal/` before it is used;
eleven figures printed — the frame's rows, series-days, other markets by reason and pages; the census's requests,
reasons, members, members whose window traded below a cent and label-free SHA-256; the members' weight and the day's
mean money a share under the rule, an exact fraction — and written, with the kept-reply files' SHA-256, to
`rehearsal/instrument.json`. **Where the process ends before its last line**, `I rehearse` is run again, appending to
the same log: it replays every reply it kept and goes on (`k0.Source`). Then `R /root/tz75-work/rehearsal` into
`logs/35-reference.log`: the reference reads the same kept replies alone and writes `rehearsal/reference.json`. Then
`I agree` into `logs/35-agree.log` (`mode_agree`): each kept-reply file still at the SHA-256 `rehearse` recorded, both
documents naming the same files, and the eleven figures compared, each printed beside the reference's. **`G-REHEARSAL
PASS: 11 of 11 figures`**, recorded in `state.json`; any difference is BLOCKED. About five to ten minutes (§6).

### 3.6 The frame — G-FRAME

`I frame` into `logs/36-frame.log` (`mode_frame`), **as a background command**, the log read until its last line. It
asserts the instant of §1 passed and G-REHEARSAL's PASS, and frames the fifty-five days, every reply kept in
`run/raw-frame-polymarket.jsonl.gz` before it is used. **Where the process ends before its last line** — the session's
restart, a dropped connection — **`I frame` is run again, appending to the same log:** it replays every reply it kept,
asserting each answers the very request it makes, cuts off a reply cut short, and goes on from there (`k0.Source`).
**`G-FRAME PASS: <rows> rows, at most 82500; <n> of the 55 days with at least 10 rows`**, `n` at least `30`. About
twenty minutes to an hour (§6).

### 3.7 The census — G-CENSUS

`I census` into `logs/37-census.log` (`mode_census`), as a background command, run again on an early end exactly as
§3.6: every row's band fills, every reply kept in `run/raw-census-polymarket.jsonl.gz`, the census written to
`run/census-polymarket.jsonl` and its SHA-256 to `state.json`; the fail-fast's line after the 300th row; the members by
day. **`G-CENSUS PASS: <rows> rows read; <n> of the 55 days with at least 10 members`**, `n` at least `30`. About two and
a half to four and a half hours (§6).

### 3.8 DETERMINISM — the frame and the census again, from the kept replies alone

`I recensus` into `logs/38-recensus.log` (`mode_recensus`): no request; the frame and the census rebuilt from the kept
replies under `recensus/`, each file's SHA-256 equal to the one `frame` and `census` wrote and `state.json` records.
**`DETERMINISM PASS: 2 of 2`**, recorded in `state.json`.

### 3.9 The score, twice

`I score` into `logs/39-score-1.log`, then again into `logs/39-score-2.log` (`mode_score`): `label_gate` first; each
day's members, series-days, weight and mean money a share, and whether it is a unit; the mean of the units' means, their
variance, the two t's beside the critical t of the units' count, the units above 0; the barred line; the reading;
`run/score.json` written by the first run and asserted byte for byte by the second (**DETERMINISM**). The report prints
the instant §3.1's push reached `origin` beside the instant of `score`'s first run (map §7 item 63).

### 3.10 The pack

`I pack` into `logs/310-pack-1.log`, then again into `logs/310-pack-2.log` (`mode_pack`): the Release's nine assets under
`release/` — the frame and the census gzipped; the run's and the rehearsal's kept-reply files, the rehearsal's two
figure files and the score as they are — each name, bytes and SHA-256 printed, `release-set.json` and
`release-notes.md` written by the first run and asserted byte for byte by the second. The rehearsal's two figure files
hold the same bytes where they agree — two programs' output, published under two names.

### 3.11 B-UPLOAD — the Release

One paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz75-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-75-pm1-weather | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-75-pm1-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-75 PM1 gate inputs" --notes-file release-notes.md --latest=false >> logs/311-upload.log 2>&1 && gh release upload tz-75-pm1-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz75-* >> logs/311-upload.log 2>&1; echo "exit=$?" >> logs/311-upload.log; date -u >> logs/311-upload.log
```

`exit=0` and its date. B-UPLOAD sits inside the run at the point that needs it, never before `EXECUTE` (map §7 item
132). A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one paste, and
nothing else; the Release is never deleted.

### 3.12 G-TAG, G-UPLOAD and G-DOWNLOAD

At least `120` s after B-UPLOAD's date (map §6, GitHub Releases), `I verify` into `logs/312-verify.log` (TZ-56a's
`mode_verify`, pointed at this TZ's tag and set), with no credential: the Release on `tz-75-pm1-inputs` holds the nine
assets by name, size, `uploaded` state and `sha256:` digest, none beyond them; each downloads anonymously to its set's
bytes and SHA-256; the tag on `origin` is lightweight at the pack's commit. **`G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS:
9 of 9 … G-TAG PASS`**, `verify.json` written. The `120` s wait runs as a background command (map §7 item 228).

### 3.13 The units again, and the closing reads

`I still` into `logs/313-still.log`: **G-STILL** — the five units' `MainPID`, `NRestarts` and `ActiveState` as §3.3
recorded them; a change is FAIL, printed, its cause read from `journalctl -u <unit> --since <§3.3's instant>` and
`/var/log/apt/history.log`'s last 40 lines into the same log, and changes no reading. Then §0.3's commands again into
`logs/313-host.log`, and `git -C /root/btc-5m-twap ls-remote origin` as §0.5 prints it.

---

## 4. The gates — fixed here, before any of their data exists

### 4.1 G-REHEARSAL

**2026-11-28, read already (map §5), framed and censused by this file, and the same kept replies read by the
Architect's reference — eleven figures equal:** the frame's rows, its series-days, its other markets by reason and its
listing pages; the census's requests, its rows by reason, its members, its members whose window traded below a cent, and
its label-free SHA-256 over one line a row,
`<day>|<key>|<id>|<reason or member>|<series-day rows>|<1 or 0, the window below a cent>|<band fills>|<the band fills>`
— the band fills in reply order, each `<second>:<A or B>:<p>:<size>`, `p` and the size exact fractions `num/den`,
joined by commas; the members' weight, the sum of their `1 / (series-day rows)`; and the day's mean money a share under
the rule, an exact fraction. **PASS: 11 of 11 equal**, the two documents naming the same four kept-reply files at the
same SHA-256. It proves that this file's paths, headers, overrides and rules — the domain, the weather class, the
creation, the tick, the end instant, the window, the maker's side, the band fills and the cent's mark, the first fill,
the tick counted and the weights — count what an implementation written apart counts, on the very bytes the venue
served. **The reference** (Appendix B) shares no code with this file, TZ-74's or TZ-56a's: it splits the kept file into
gzip members by its index, asserts each body by its SHA-256, classifies every listed market by its own reading of the
rule — `late`, `version`, `pilot`, `named`, `outside`, `shape`, `result`, `close`, `event`, `domain`, `weather`,
`created`, `tick`, in that order — groups the census's requests by the condition they name, asserting them the rows' in
order, and reads each fill's maker side, the cent's mark and the first fill by its own arithmetic. **It reads kept
replies, never the venue:** two programs that read the same bytes see the same venue (map §7 item 204's rule). **The
day it reads is an exploration** (CANON PART VI): it moves no gate of this TZ. Its figures in the Architect's runs of
2026-12-19 are §1's; the Executor's run reads the venue again and need not reproduce them, only agree with its own
reference.

### 4.2 G-PROBE — `2 of 2` endpoints served `200` and parsed (§3.4).

### 4.3 G-FRAME — at most `82,500` rows, and at least `30` of the fifty-five days holding at least `10` rows (§3.6).

### 4.4 G-CENSUS — at least `30` of the fifty-five days holding at least `10` members; the fail-fast of §2 item 9 not tripped (§3.7).

### 4.5 DETERMINISM — `recensus`'s two files and `score`'s and `pack`'s second runs, byte for byte (§3.8 to §3.10).

### 4.6 PM1's gate — one reading, over the units' means

| reading | where |
|---|---|
| **EARN** | the t of the units' means against 0 at or above the critical t of the units' count |
| **NO EARN** | not EARN, and the t of the units' means against `1` cent a share at or below the critical t's negative |
| **UNDECIDABLE** | neither |
| **BLOCKED** | fewer than `30` units |

**The critical t at `1/400`, by units** — mpmath 1.4.1 at 50 digits, rounded up at the twentieth significant digit:

| units | critical t | units | critical t | units | critical t |
|---|---|---|---|---|---|
| 30 | `3.0380467448491750043` | 39 | `2.9802926466868225225` | 48 | `2.9456300537673275317` |
| 31 | `3.0297982236482426711` | 40 | `2.9756087577929874603` | 49 | `2.9426158034554674945` |
| 32 | `3.0221178343096847085` | 41 | `2.9711712949060725542` | 50 | `2.9397298184209280525` |
| 33 | `3.0149488883545026125` | 42 | `2.9669613203650946564` | 51 | `2.9369640853037625462` |
| 34 | `3.0082419901232793187` | 43 | `2.9629617874787038276` | 52 | `2.9343112443954839328` |
| 35 | `3.0019539014540749412` | 44 | `2.9591573103669319879` | 53 | `2.9317645243457107590` |
| 36 | `2.9960466119017922827` | 45 | `2.9555339666050705216` | 54 | `2.9293176845395944139` |
| 37 | `2.9904865723842787081` | 46 | `2.9520791273444186200` | 55 | `2.9269649641151637905` |
| 38 | `2.9852440597161730651` | 47 | `2.9487813105498912782` | | |

**`α = 1/400` an answer**, one look (§1), as normal, independent day means give it. Power, the Architect's (§1): EARN
`0.998` at 55 units, `0.897` at 30, at the rule's in-sample mean and spread; `0.52` and `0.22` at half that mean; NO
EARN `1.00` at a true `−1` cent. **Power sized this gate before any label; it decides nothing once one is read** (CANON
PART II; map §7 item 60). Then §1's decisions.

### 4.7 G-UPLOAD, G-DOWNLOAD and G-TAG — `9 of 9` by the API's record, `9 of 9` by download, the tag lightweight at the pack's commit (§3.12).

### 4.8 G-STILL — the five units unchanged from §3.3 to §3.13; recorded, reading nothing.

---

## 5. The instrument

`research/tz75-pm1-weather.py`, Appendix A, standard library alone, Python 3.12. Its modes are its docstring's. **It
writes PM1's weather class, its creation and tick tests, the census of each member's band fills, the first fill and its
tick, the units and the reading, and nothing else of TZ-74's or K0's:** `load_t74` executes TZ-74's committed
instrument from the bytes whose SHA-256 it asserts, `e7adb8c4…921d7` — a `frozen` row of map §0 — which executes
TZ-56a's, `7241a14a…335db`, the same way; this file points both at this TZ: TZ-56a's code at its work tree, state,
ledger and Release paths, its branch, tag, headers, map revision, row counts, number and disk floor and gate
(`K0_SET`), and TZ-74's at its work tree and paths (`T74_SET`), so that TZ-74's audit hook allows this TZ's tree and no
other. Every venue request is TZ-56a's `Net.get` — one at a time, at least `0.1` s apart on each Polymarket host, gzip
asked and undone, `429` and `5xx` and a dropped connection asked again after the venue's reset hint or `2^try` s, twenty
tries at most, any other refusal BLOCKED in the venue's words; every reply is kept by TZ-56a's `Sink` before it is used
and replayed by its `Source`, each asserted to answer the very request the code makes; the frame is `k0.build_frame`
over `k0.listing_url`, a market's fills `k0.poly_market`, the fills' checks `k0.poly_trade` under TZ-74's
`maker_trade`, the frame's rule before this file's tests TZ-74's `pm0_class`, the probe TZ-74's `mode_probe`, the
t-test TZ-74's `look_reading` and its print `t_text`, a frame's index `k0.FrameIndex` — unchanged.

**Its own code:** `pm1_class` runs `t74.pm0_class` and then counts `weather`, `created` and `tick` out, keeping the
row's creation and its document's tick (`tick_of`); `Recorder` runs `t74.maker_trade` on every fill a row's
`k0.poly_market` reads and keeps the band fills and the cent's mark; `rule` switches TZ-56a's `poly_class` and
`poly_trade` to `pm1_class` and the recorder by name — `k0.build_frame` and `k0.poly_market` call them by name — and
restores TZ-56a's own, and clears the recorder, on any exit; `census` reads every row of the frame by `k0.poly_market`
with its window ending at its `end_us`, one line a row, asserting the recorder holds as many band fills as K0's sums
count, its fail-fast after `PROJECT_ROWS`; `first_fill`, `member_tick` and `member_y` make a member's money;
`day_units` pools each day's members by their series-days' weights from the census and the frame's labels and ticks
(`frame_fields`), reading the census a line at a time and keeping the members alone, under the rule and the barred
variants (`variants`); `unit_days` and `reading_of` take the days of at least `MIN_MEMBERS` members as units, BLOCK
below `MIN_UNITS` and read the units' means exactly against `T_CRIT`; `phase`, `mode_rehearse` and `mode_agree` carry
G-REHEARSAL; `release_plan` names the nine assets. **Three audit hooks govern the process:** TZ-56a's and TZ-74's,
installed when their files are loaded and given, mode by mode, the modes whose rights this one needs — TZ-74's of the
same names and TZ-56a's by TZ-74's `K0_MODE` — and this file's own, `policy`, which refuses every open, listing, request
and process §2 does not give the running mode — all three must allow an event. Every mode prints its peak, glibc's
settings and the three hooks' refusals on every exit (map §7 item 151). **Every row of the frame, member or not, is a
line of the census with its reason, in order, published in the Release** — the population disclosed whole (map §7 item
105); the logs print its counts.

**Its self-test** runs TZ-74's 46 checks first, TZ-56a's 67 among them, on this host, under this TZ's work tree and
TZ-74's own identity — its headers, map, number, floors, tag and branch, set for that self-test alone (`t74_identity`)
— and then its own 52: this TZ's identity and paths restored in both files' code; both files by their SHA-256; the
headers, the map and the number; the floors; the fifty-five days, the creation's bound and the closing instant, and the
rehearsal's day, against `datetime`; the critical t's, `29` to `54` degrees of freedom, falling, each tail `1/400` by
TZ-74's `t_tail`; the three hooks' answers by mode; the frame's rule on literal documents — a weather row with its end,
creation and tick, TZ-74's reasons first, the domain and then `weather_fees` alone, the creation's bound at its second,
the venue's ticks alone; the recorder — the band fills in reply order, the fill unchanged, a fill below a cent counted
in the window alone, a fill of size 0 and a fill of another row refused; the first fill — the earliest second, the last
of it in reply order, above `Q`; the member's tick and money; the variants; the rule's switch restored with its
recorder after an exception; **a synthetic world of two days whose frame and census meet every reason — five rows in
three series-days, `created`, `domain`, `late`, `pilot`, `result`, `tick` and `weather` counted, `fee` and `no_trade`
beside three members, a tie of seconds, sizes on both sides of `5`, `20` and `50`, a window below a cent beside one that
is not, eight requests each asked once** — the census's band fills and marks row by row and its digest; the fail-fast
at its bound and one over it, the census replayed to the same bytes; the units under the rule and the barred variants,
exact; labels and ticks read once, for the members alone; a day of nine members no unit and of ten one; 27 units
BLOCKED; thirty units read at 29 degrees of freedom and their t at six decimals; fifty-five units UNDECIDABLE and NO
EARN; NO EARN against a cent and not against 0; the census line's fields; the agreement finding a figure apart; the
Release's nine assets; the number; the figures and the reasons. **The Architect put each guarded defect back and ran the
self-test on each copy:** twenty-two of twenty-three copies failed it — the creation not tested, or its bound made strict; weather read by
prefix; the tick not tested; the member's tick its document's alone; the window's cent read outside the window; a
tie's first in reply order; `Q` read as at least `Q`; the money with no tick; equal weights; the maker's sides swapped;
the window ending at the close; a day of nine members a unit; twenty-nine units read; a critical t wrong at its third or
its fifth digit; the fail-fast removed; NO EARN read against 0; the rule not restored; the census line's cent and count
swapped; the label read as its other side; TZ-74's identity not restored — and the twenty-third, a critical t wrong at
its twentieth significant digit, passes: below the float check's `1e-9`, it changes the tail by under `1e-18` of it.

---

## 6. Cost

At the populations' upper bounds, from TZ-74's run on the host on 2026-12-18 (its report) and the Architect's runs of
2026-12-19 (§1, the path). **The listing's pages a day:** TZ-74's sixteen days `4,567` pages, `285` a day, and
2026-11-28's `519` — about `15,700` for the fifty-five days at December's rate; **the weather rows a day:** December's
`880` to `935`, 2026-11-28's `883` — at most `82,500` (`ROWS_MAX`), about `48,000` at December's rate, each about
`1.005` census requests. **The host's rates, TZ-74's:** `0.112` s a listing page and `0.185` s a fill request (its
report); the Architect's, `0.28` s a page and `0.288` s a request.

| step | requests | wall clock | compute | at its bound |
|---|---|---|---|---|
| `probe` | 2 | under 10 s | under 1 s | — |
| `rehearse` | about 1,400 | about 4 to 8 min | about 20 s | the Architect's `519` pages in `145` s and `883` requests in `254` s; at TZ-74's host rates about `58` s and `163` s |
| `reference` | 0 | under 15 s | the same | `6` s on the Architect's run |
| `frame` | about 15,700 | about 30 to 75 min | about 5 min | `FRAME_PAGES_MAX` `3,000` a day, `165,000` pages: `5.1` h at TZ-74's host rate, compute about `53` min at the Architect's `0.0193` s a page — the disk floor BLOCKs a frame that large before it is whole (§0.4) |
| `census` | about 48,000 | about 2.5 to 4.5 h | about 3 min | `ROWS_MAX` `82,500` rows, about `82,900` requests: `4.3` h at TZ-74's host rate of `0.185` s, `6.6` h at the Architect's `0.288` — which the fail-fast stops first, at `18,000` s projected; compute about `5` min at his `0.0037` s a request |
| `recensus` | 0 | about 5 to 15 min | the same | every kept reply parsed once more, the frame sorted again |
| `score` ×2 | 0 | under 2 min each | under 2 min each | at most `82,500` census lines read once, the members' exact sums under five variants |
| `pack` ×2 | 0 | under 5 min each | under 2 min each | the frame and the census gzipped a megabyte at a time |
| `verify` | 2 API, 9 downloads | under 5 min | under 2 min | about `1,300,000,000` bytes at map §6's `13,000,000` a second |
| `reclaim` | 0 | under 1 min | under 1 min | at most `2,000,000,000` bytes, the gate's margin |

**The fail-fast:** the census projected past `18,000` s after its 300th row (`census`) — at TZ-74's host rate about
`8,900` s for `48,000` requests, at the Architect's about `13,900`; a trip is BLOCKED (§2 item 9). A run resumed after
an early end replays its first rows in seconds and projects low: the fail-fast guards a first run's rate. **No step
reaches `3,600` s of compute**; the wall clock is the venue's replies, and every step that waits on them resumes from
its kept replies.

**What could BLOCK, and where:** a refusal of the venue or of GitHub (§3.4, §3.5 or later, in its words); any of the
rehearsal's eleven figures, or the two documents naming other files; a listing past its pages cap, the frame past
`100,000` series-days or `82,500` rows; fewer than `30` days with `10` rows; fewer than `30` days with `10` members; the
fail-fast; any replay that answers another request; the label gate; any determinism; the Release's proof. **Each is
BLOCKED where it stands; nothing is retried but a mode run again to resume.**

---

## 7. Validation

Every check is an assert of the mode named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-19-d; anchors 6 of 6, 4 re-derived; rows 98: frozen 95 of 95 equal, tracked 2, reported 1` |
| **V2** | §0.5 | `I0 number` | `NUMBER PASS - 2 of 2` |
| **V3** | §3.2 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, `SELFTEST PASS: 46 of 46 checks`, then `SELFTEST PASS: 52 of 52 checks`; `opens, requests and processes refused: 0` |
| **V4** | §3.4 | `I probe` | `G-PROBE PASS: 2 of 2 endpoints served and parsed` |
| **V5** | §3.5 | `I rehearse`, `R`, `I agree` | the rehearsal's eleven figure lines and `rehearsal: 11 figures and 4 kept-reply files written for agree`; the reference's eleven lines; four `kept` lines, eleven `G-REHEARSAL … equal` lines and `G-REHEARSAL PASS: 11 of 11 figures equal to the reference's on the same kept replies` |
| **V6** | §3.6 | `I frame` | `now <the run's instant>Z, after 2026-10-28T12:00:00Z`; each day with its pages and markets listed; the rows by day; `G-FRAME PASS: <rows> rows, at most 82500; <n> of the 55 days with at least 10 rows`, `n` at least `30` |
| **V7** | §3.7 | `I census` | the fail-fast's line; the members by day; `G-CENSUS PASS: <rows> rows read; <n> of the 55 days with at least 10 members`, `n` at least `30` |
| **V8** | §3.8 | `I recensus` | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` |
| **V9** | §3.9 | `I score` twice | `label gate: …`; fifty-five `day …` lines; the `over <N> units of 55 days` line with both t's and the critical t of `N − 1` degrees of freedom at `1/400`; the barred line; `PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: <reading>`; the second run `unchanged …score.json` |
| **V10** | §3.10 | `I pack` twice | nine `asset` lines; `PACK: 9 assets, …`; the second run's `unchanged` lines |
| **V11** | §3.11 | B-UPLOAD | `exit=0` and its date |
| **V12** | §3.12 | `I verify` | nine `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 … G-TAG PASS: tz-75-pm1-inputs at <commit>` |
| **V13** | §3.13 | `I still` | `G-STILL PASS` or `FAIL` with its cause, recorded, not asserted |
| **V14** | §9 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: …`; `tz75-work exit=1` |
| **V15** | every mode | its last lines | `peak memory of this run: <n> bytes`, recorded, not asserted; `malloc tuned: True`; `opens, requests and processes refused: 0` |

---

## 8. The report

The contract's §8, and in its `## 2. Measurements`: the rehearsal's eleven figures and the reference's; the frame —
rows, series-days, the others by reason, pages and rows by day; the census — rows, members by day, members below a
cent, reasons, requests, retries, the fail-fast's line, the time; the score's every line, the barred one under its own
heading; the Release's assets. In `## 4. Gate`: §4.6's table filled — the units, both t's to six decimals beside the
critical t, the mean of the units' means to four decimals of a share, the units above 0, the reading — and §1's
decision it takes. Every figure is quoted from a log line the instrument or the reference printed (map §7 item 82). The
report names by SHA-256 `state.json`, `release-set.json`, `verify.json`, `run/score.json`, `rehearsal/instrument.json`
and `rehearsal/reference.json`, and the four staged files of §0.1.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.13 has run:

1. **The report's draft**, `CryptoReports/TZ-75-pm1-weather-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites — §8's among them.
2. **`I reclaim /root/tz75-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports in
   `CryptoReports/` name by hash — the draft counts — or keep by name — `state.json`, `read-ledger.jsonl`,
   `release-set.json`, `verify.json`, `release-notes.md` and every file under `logs/` — copied into
   `/root/btc-forensics/` as `tz75-work--<path with / as -->` by exclusive create and its hash checked, **but a file a
   public Release holds by that hash, which is named with its asset and left to it** (map §7 item 167) — this TZ's nine,
   the rehearsal's among them. The worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **No
   `reclaim`'s output is filtered** (map §7 item 119): `RECLAIM PASS`.
3. **B-RECLAIM-OWN**, one paste, its output into the scratchpad — the one exception of §0.0 — and quoted whole in the
   report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz75-work/wt && rm -rf /root/tz75-work && test -e /root/tz75-work; echo "tz75-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `exit=1`, and the worktree list holds the two worktrees map §3 registers, the primary checkout and
   `/root/btc-recorder-svc` (map §7 item 221).
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz75-pm1-weather.py` on the branch `tz-75-pm1-weather` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `research/tz74-pm0-maker.py` and `research/tz56-k0-favourite.py` by §0.1's script from the primary checkout and by `load_t74` and TZ-74's `load_k0` from the worktree; `SYSTEM-MAP.md` and its table's 98 files by `fingerprint`; `CryptoTZ/` and `CryptoReports/` names by `number`; `CryptoReports/*.md` by `reclaim`'s tokens; the refs by `ls-remote`. *Remote:* the branch, its pull request and the Release `tz-75-pm1-inputs` — §2's remote objects. *Host, written:* `/root/tz75-work/**` — `logs`; `stage` with the four files; `wt`; `rehearsal` with its two kept-reply files, their indexes, its frame and census and `instrument.json` and `reference.json`; `run`; `recensus`; `release`; `selftest`, `selftest-tz74` and `selftest-k0`, made and removed by the self-tests; `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`; and beside each frame and census the files TZ-56a's code writes and removes — `.rows`, `.ids`, `.kept`, `.run-N`, `.off` and `.tmp` — and `/root/btc-forensics/` by exclusive create; removed: the work tree and the earlier session directories — §2's host paths. *Read:* `/proc`, `df`, `du`, `find`, `grep -c` and `ls`; five units by `systemctl show`; `telemetry-watch.service` by `is-enabled`; `journalctl -u` and the package history at §3.13. *Network:* §2 item 5's two venue hosts, GitHub's for `verify`, `git` and `gh`. **Intersections found and resolved:** §0.3's and §3.13's reads of the recorder's and the reward book's roots against item 2 — item 2's named exemption; §3.13's `journalctl` and package history against item 3 — named there, at §3.13 alone; `frame`'s labels written into the frame file, and `rehearse`'s, the reference's and `score`'s label reads, against item 8 — its exemptions (a) to (c); the census's band fills, which carry prices and sizes, against item 10 — written under `/root/tz75-work/` alone and published in the Release; the Release's assets, which carry prices, results and replies, against items 8 and 10 — §2's remote objects' named exemption; the report on `main` against item 7 — item 2's; the reference's prints of its eleven figures, against item 10 — named there, sums over 2026-11-28; B-UPLOAD's `gh release` against item 5 — `gh` named there. No intersection left. |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** V1's revision, `98` rows, `95` `frozen`, `2` `tracked`, `1` `reported` — this revision of the map, shipping with this TZ, its table counted by `fingerprint` in the Architect's run on the double; V3's `67` and `46` — TZ-56a's and TZ-74's self-tests, their committed files; §0.1's hashes, lines and bytes — the files themselves, by `sha256sum` and `wc`. **Computed apart from the code under test:** the critical t's — mpmath 1.4.1 at 50 digits, each rounded up at its twentieth significant digit and its tail checked at most `1/400` there, scipy 1.18.1 agreeing to `1.5e-16` of each, and TZ-74's `t_tail` a third implementation to `1e-9`; the self-test's literals — `27.686610` by mpmath at 40 digits, `89/2000` and `31/400000` beside it, `63/110000` by hand; the synthetic world's money — `109/1000`, `11/100`, `17/100`, `99/1000`, `11/100` with no tick and `12/100`, `18/100` — by hand from its fills, each written in a comment beside the world; the in-sample figures and the power by the Architect's own reader of TZ-74's Release, apart from the instrument, and scipy 1.18.1. **Constants of this TZ, not measured by it:** V4's `2` (TZ-74's `PROBES`), V5's `11` and `4` (`REH_FIGURES` and the four kept-reply files), V6's and V7's `55`, `30`, `10` and `82500` (`DAYS`, `MIN_UNITS`, `MIN_MEMBERS`, `ROWS_MAX`), V10's and V12's `9` (`release_plan`), V3's `52` — the count of this file's `ok` calls, Appendix A's. **G-REHEARSAL compares two programs at run time and quotes no literal of the venue** (map §7 item 204). **No expectation depends on a quantity this TZ measures:** the reading's thresholds are literals, and no Validation row asserts a measured value. |
| **C3** | shape of every diff | One file, new: `research/tz75-pm1-weather.py` replaces no committed line — **none**. The map's revision is the Architect's upload, not this TZ's diff. |
| **C4** | cost of every check | §6's table, each step at its population's upper bound — `FRAME_PAGES_MAX` `3,000` pages a day over 55 days, `165,000` pages; `ROWS_MAX` `82,500` rows; the census's requests at `1.005` a row, `82,913` — at TZ-74's host rates, `0.112` s a page and `0.185` s a request, and the Architect's, `0.28` and `0.288`; compute at `0.0193` s a page and `0.0037` s a request, TZ-74's path's, TZ-75's own `recensus`, the frame and the census rebuilt from `997` pages and `1,786` fill replies in `13` s on the Architect's machine, well under them: **the largest, the frame at its bound, `165,000 × 0.0193 = 3,185` s of compute, below `3,600`**; the wall clock is the venue's. **The fail-fast:** `CENSUS_MAX_S` `18,000` after `PROJECT_ROWS` `300` rows — at December's rate, `48,240` requests, `8,924` s at the host's rate and `13,893` at the Architect's, both under it; at `ROWS_MAX` `15,339` s at the host's rate, under it, and `23,879` at the Architect's, which it stops. `ROWS_MAX` = `1,500` rows a day × 55 — December's `880` to `935` and 2026-11-28's `883` about one and a half times over. The union of the populations: the fifty-five days' listings and their weather rows, and 2026-11-28's. |
| **C5** | every count | V1: `98` = 95 + 2 + 1, the map's table counted; V3: `67`, TZ-56a's, `46`, TZ-74's, and `52`, this file's `ok` calls — every `ok(` call made once on a pass, `52` printed by the Architect's runs; V5: `11` figures = `REH_FIGURES`' eleven names, `4` files = the two kept-reply files and their indexes; V6, V7: `55` = `len(DAYS)`, the days 2026-09-02 to 2026-10-26 — 29 of September and 26 of October; `30` = `MIN_UNITS`, `10` = `MIN_MEMBERS`; V9: fifty-five `day` lines; V10, V12: `9` = `release_plan`'s nine rows — the frame, the census, the run's two kept-reply files, the rehearsal's two and its two figure files, and the score; §4.6's table: `26` critical t's, units `30` to `55`, each `T_CRIT[units − 1]`; the self-test's world: `5` rows, `3` series-days, `3` members, `8` requests — over §5's two synthetic days. |
| **C6** | every population | **A member's `y`:** its first band fill — over the fills of its market inside `[endDate − 86,400 s, endDate)` whose maker side lies in `[0.80, 0.95)`; **its tick:** over every fill of that window, whatever its side or price. **A day's figures:** over the day's members, each weighed `1 / (its series-day's rows)`. **The units:** the days with at least `10` members. **The t's:** over the units' means. **The barred figures:** each variant over its own members and units; the unweighted mean over all members; the members below a cent. **The rehearsal's eleven:** over 2026-11-28's listing, its weather rows and their fills. **G-FRAME:** over each day's rows; **G-CENSUS:** over each day's members. |
| **C7** | every signature and every behaviour | Read from `origin/main` at `588b8bd`. **`research/tz74-pm0-maker.py`:** `def pm0_class(m, days, closed_by):` (256) — `261 row, why = K0_POLY_CLASS(m, days, closed_by)`, `270 if not in_domain(row["fee"]):` and `274 return dict(row, end_us=end), None`, so a row reaching `pm1_class`'s tests carries `fee` and `end_us`; `def maker_trade(x, cid, end_us, tokens):` (282) — `289 return K0_POLY_TRADE(dict(x, side=FLIP[side]), cid, end_us, tokens)`, the fill passed unchanged; `K0_POLY_CLASS = k0.poly_class` (232) and `K0_POLY_TRADE = k0.poly_trade` (233), TZ-56a's own, which this file's `rule` restores; `def look_reading(means, t_crit, delta=DELTA):` (400) — `411 earn = m > 0 and m * m * n >= c * c * s2` and `413 no_earn = low < 0 and low * low * n >= c * c * s2`, called with `DELTA` named; `def t_tail(t, nu):` (417); `def t_text(m, s2, n, places=6):` (445); `def mode_probe():` (545) — `552 url = url or k0.listing_url(VENUE, REH_DAY, None)` with `114 REH_DAY = 1795824000`, 2026-11-28; `def mode_selftest():` (831) — its checks of TZ-56a's identity, `851`, `858` to `865`, among them `860 … "btc-5m-twap-tz74" …` and `862 sum(MAP_ROWS.values()) == 97`, which `t74_identity` meets by setting TZ-56a's ten identity attributes to TZ-74's own for that self-test alone; `def policy(mode, event, args):` (182) reading its module's `WORK` and `NET` (173) at each call, so `T74_SET` points its hook at this TZ's tree; `K0_MODE` (169); `sys.addaudithook(_audit)` (217) at load; `out, utc, iso = k0.out, k0.utc, k0.iso` (219), which the self-test wraps to read TZ-74's pass line. **`research/tz56-k0-favourite.py`:** `def poly_class(m, days, closed_by):` (689) — `723 … "fee": m.get("feeType")}, None`; `def poly_trade(x, cid, close_us, tokens):` (975) — its window `982 if not (close_us - HOLD_S * US <= ts < close_us):`, its band `991 if not (LO <= p < HI):`; `def poly_market(row, src, ctx):` (1066) — `1071 if row["kappa"] is None:` returning `fee` unread, `1084 hit = poly_trade(x, row["id"], c, row["tokens"])` by name for every fill, newest first, `1088 if not cursor or not rows or int(rows[-1]["timestamp"]) * US < c - HOLD_S * US:` with `c` its `row["close_us"]`, so `dict(row, close_us=row["end_us"])` moves the stop to the end's window and every fill of the window is read, and `1090 return (None if a["n"] else "no_trade"), a, kappa, pages, fetched, row.get("fee")`; `def build_frame(venue, days, src, path, closed_by):` (792) — `819 … poly_class(m, days, closed_by)` by name; `class FrameIndex:` (864); `def listing_url(venue, d, cursor):` (726); `def us_of(s):` (446), reading `T`, `Z` and a fraction; `def day_of(us, days):` (477); `def jloads(body):` (365) — `367 return json.loads(body.decode("utf-8"), parse_float=D)`, so a fill's price and size are `Decimal`s, exact under `Fraction`; `class Net:` (488), `class Sink:` (551), `class Source:` (609), `def floor_check(read=None, sleep=None, freef=None):` (403), `def write_once(path, data):` (296), `def finish_once(tmp, path):` (308), `def gz_file_once(src, dest):` (348), `def jline(obj):` (339), `def policy(mode, event, args, work=None):` (221), `def mode_fingerprint():` (1286), `def number_reading(names, own):` (1316), `def mode_number():` (1324), `def mode_still():` (1340), `def mode_scratch(own):` (1383), `def mode_verify():` (1687), `def mode_reclaim(trees):` (1779), `class FakeNet:` (1889), `S0 = 1793145600` (1881) — each called as written, its rule unchanged. |
| **C8** | every cross-reference | Map §7 items 257, 258, 259 and 260 read whole; items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132, 137, 138, 144, 150, 151, 156, 167, 174, 177, 201, 203, 204, 221, 228, 252, 254 and 256 read in their statements, and 124, 132, 177, 221 and 228 with their dispositions, each supporting the sentence that cites it; §5, §6's named rows, §2.3 and §2.6 read; CANON §1.1, §1.5, PART II, PART IV, PART VI and hard rules 2, 8, 13 to 17 read in this session's text; TZ-74's and TZ-56a's lines as C7 quotes; this TZ's own sections cross-checked by name. **No quotation of the Boss's words** is in this TZ. |
| **C9** | names, modes and paths | **pyflakes 4.1.0:** `research/tz75-pm1-weather.py` — none; `tz75-reference.py` — none. **Every block and every mode of this file run, none left out** (CANON PART VI, C9; map §7 item 257 (e): the host's processes and hosts stood in), by the Architect under Python 3.12.3, his session reaching the venue, on 2026-12-19 — **on a double of the capture host:** `systemctl`, `journalctl` and `gh` stood in by scripts first on `PATH` — the five units and `telemetry-watch`, their states set by the double, `gh`'s login, its Release store, its lightweight tag and its refusal of `pr create` with neither `--fill` nor `--title` and `--body`; a bare `origin` for GitHub's repository holding `main` at `588b8bd` and this upload's two files on it in one commit; the capture's roots, the package history and `/root/btc-recorder-svc` stood in; and the session's tree, an earlier UUID directory and a live one born beside a process named `claude`. **Run, each exit `0` but as named:** §0.0's block; §0.1's script — the four files at their hashes; `fingerprint` — `FINGERPRINT PASS`, `95 of 95` frozen rows equal; §0.3's block and its memory reread; `number` — `NUMBER PASS - 2 of 2`; §0.5's refs; §3.1's block and `gh pr create --base main --head tz-75-pm1-weather --fill`; `selftest` — `67 of 67`, `46 of 46`, `52 of 52`; `still` — recorded; `scratch` — the earlier directory `earlier`, the live one `live, process [pid]`; B-RECLAIM-SCRATCH — the earlier directory's one file a report names by hash copied into the store, the directory removed, `exit=1`; `probe` — `2 of 2`; `rehearse`, `R`, `agree` — `G-REHEARSAL PASS: 11 of 11`; on the test copy, §1's, `frame` — `G-FRAME PASS`; `census` — `G-CENSUS PASS`; `recensus` — `DETERMINISM PASS: 2 of 2`; then, the test copy committed and pushed as §3.1 commits this file, `score` twice and `pack` twice — nine assets, `87,339,772` bytes; B-UPLOAD verbatim — `exit=0`, the stood-in Release holding the nine assets by name, bytes and SHA-256, none beyond, its tag lightweight at the pack's commit, its notes `release-notes.md`; `still` again — `G-STILL PASS`; §0.3's block and the refs again; the report's draft; `reclaim` — `RECLAIM PASS`, `41` files copied; B-RECLAIM-OWN — `tz75-work exit=1`, the worktree list the primary checkout and `/root/btc-recorder-svc`; the report pushed. **Each substitution named:** `S`; the directories `scratch` named, for §3.3's placeholders. **The refusals the file must make, each made:** `gh pr create` with neither `--fill` nor `--title` and `--body` — `must provide --title and --body …`; `reclaim` of the live directory — `belongs to the running process`; `score` run from a file not committed — `BLOCKED: this file's commit is not on origin`; a unit restarted — `G-STILL FAIL: changed ['liq-guard.service']`, the record unchanged, `journalctl` and the package history read into its log. **`verify` on GitHub itself:** this file with its tag pointed at TZ-62's Release, under its own audit hooks, with no credential of its own — `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 downloads, 188765098 bytes; G-TAG PASS: tz-62-km0-inputs at 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de`; a set with one digest wrong — `VERIFY FAIL: api 4, download 4 of 5`; a set with one asset left out — `VERIFY FAIL: … beyond ['tz62-score.json']`. **The self-test's twenty-three defects** put back one at a time, §5. **Peaks** `36,835,328` to `46,878,720` bytes, `verify` `40,042,496`, the reference `51,228,672`, all below `PEAK_BOUND`; `0` opens, requests or processes refused in any mode. **What no double can show:** the capture host's own units and disk — §0.3's H1 to H4 and its gates, read there — and GitHub's acceptance of this run's upload — V12's and V13's reads on the host are their gates. |

---

## Appendix A — `research/tz75-pm1-weather.py`, byte for byte

```python file=research/tz75-pm1-weather.py
#!/usr/bin/env python3
"""TZ-75 - PM1's gate: on Polymarket's weather markets, does a post-only bid for the favourite one tick above the best
bid - first in its queue - earn, held to settlement, by days, on fifty-five past days no one has read? PM0 read the
makers' side of the favourite EARN by days on 2026-12-01 to 2026-12-16 (TZ-74), its money mostly weather's; explored on
those days, a queue ahead of a bid took the edge, and a bid one tick above the best bid stands first in its queue (map
section 7 items 257 and 259). This file measures PM1's rule as item 259 fixed it before any of its days was read: on
the weather markets - feeType weather_fees - ending 2026-09-02 to 2026-10-26 and created on or after 2026-09-02, each
member's money is the first taker order in its window [endDate - 86,400 s, endDate) that gave a maker the favourite at
a traded price p in [0.80, 0.95), counted at p plus one tick, held to settlement, no fee. Every such market is read - a
census, no draw - and each day with at least ten members is one unit, its members' mean weighed by their series-days'
shares; the units are read once by a one-sided t at 1/400 an answer. The frame, the maker's side, the window and the
t-test are TZ-74's committed instrument, research/tz74-pm0-maker.py, loaded by its SHA-256 from this file's directory,
over TZ-56a's, which it loads the same way; this file writes the weather class, the created and tick tests, the
census of each member's band fills, the first fill and its tick, the units and the reading.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-75 specification or report on origin/main
    selftest      TZ-74's 46 checks on this host, TZ-56a's 67 among them, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Polymarket endpoint the run reads, through TZ-56a's request function (G-PROBE)
    rehearse      2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its
                  figures for agree
    agree         G-REHEARSAL: rehearse's figures against the reference's, Appendix B's, on the same kept replies
    frame         the frame over the fifty-five days, every reply kept (G-FRAME)
    census        every row's band fills, every reply kept (G-CENSUS)
    recensus      the frame and the census again from the kept replies alone, byte for byte (DETERMINISM)
    score         the reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-75 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, rehearse, frame and census
alone; api.github.com, github.com and its download hosts in verify, anonymously; git against origin. Three audit hooks
- TZ-56a's and TZ-74's, installed when their files are loaded, and this file's - each refuse every open, listing,
request and process TZ-75 section 2 does not give the running mode. It writes under /root/tz75-work/ and, in reclaim,
new files in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert
failed, and its message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-75-pm1-weather.md. The TZ is the specification.
"""

import collections
import contextlib
import hashlib
import json
import os
import resource
import subprocess
import sys
import time
import types
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz75: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz75-pm1-weather.py"

# ---- TZ-74's instrument, by its SHA-256 (map section 0: a frozen row), and TZ-56a's through it -----------------------

T74_NAME = "tz74-pm0-maker.py"
T74_SHA256 = "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7"


def load_t74(path):
    """TZ-74's instrument, executed from the very bytes whose SHA-256 is asserted; it loads TZ-56a's file beside it
    by that file's SHA-256, and both their audit hooks are installed then and govern this process beside this
    file's."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T74_SHA256, "BLOCKED: %s sha256 %s, required %s" % (path, got, T74_SHA256)
    mod = types.ModuleType("tz74")
    mod.__file__ = path
    sys.modules["tz74"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t74 = load_t74(os.path.join(HERE, T74_NAME))
k0 = t74.k0

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

MAP_REVISION = "2026-12-19-d"
MAP_ROWS = {"frozen": 95, "tracked": 2, "reported": 1}
NUMBER = "TZ-75-"
OWN_TZ = "CryptoTZ/TZ-75-pm1-weather.md"
VENUE = "polymarket"
DAY, US = k0.DAY, k0.US
P0 = 1788307200              # 2026-09-02 00:00:00 UTC, the first day
DAYS = tuple(P0 + i * DAY for i in range(55))      # 2026-09-02 ... 2026-10-26
CLOSED_BY = DAYS[-1] + DAY + 129600     # 2026-10-28 12:00:00 UTC: a market closed after it is late, not a row
CREATED_MIN = P0             # created at or after 2026-09-02 00:00:00 UTC: after the snapshot of 09-01 (map section 5)
WEATHER = "weather_fees"     # the robot's class: this fee type exactly (map section 7 item 259 (a))
TICKS = (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10000))     # the venue's ticks; another tick is `tick`
CENT = Fr(1, 100)            # the venue's default tick: a member with no sub-cent fill in its window is counted at it
HOLD_S = k0.HOLD_S           # 86,400: a member's window, [endDate - 86,400 s, endDate)
DELTA = k0.DELTA             # 1/100: NO EARN rejects a mean of at least a cent
ALPHA = Fr(1, 400)           # one look, one answer
# the one-sided critical t at 1/400, its degrees of freedom the units less one: mpmath 1.4.1 at 50 digits, rounded up
# at the 20th significant digit, so that the tail at the literal is at most 1/400 (TZ-75 section 4.6)
T_CRIT = {29: "3.0380467448491750043", 30: "3.0297982236482426711", 31: "3.0221178343096847085",
          32: "3.0149488883545026125", 33: "3.0082419901232793187", 34: "3.0019539014540749412",
          35: "2.9960466119017922827", 36: "2.9904865723842787081", 37: "2.9852440597161730651",
          38: "2.9802926466868225225", 39: "2.9756087577929874603", 40: "2.9711712949060725542",
          41: "2.9669613203650946564", 42: "2.9629617874787038276", 43: "2.9591573103669319879",
          44: "2.9555339666050705216", 45: "2.9520791273444186200", 46: "2.9487813105498912782",
          47: "2.9456300537673275317", 48: "2.9426158034554674945", 49: "2.9397298184209280525",
          50: "2.9369640853037625462", 51: "2.9343112443954839328", 52: "2.9317645243457107590",
          53: "2.9293176845395944139", 54: "2.9269649641151637905"}
MIN_MEMBERS = 10             # members a day: a day with fewer is not a unit
MIN_UNITS = 30               # units: fewer is BLOCKED
QS = (5, 20, 50)             # barred: the first band fill whose taker order exceeds Q shares
ROWS_MAX = 82500             # the frame's rows at most, 1,500 a day: a larger frame is BLOCKED (TZ-75 section 6)
PROJECT_ROWS, CENSUS_MAX_S = 300, 18000    # census's fail-fast: its time projected after 300 rows, at most 5 h
REH_DAY = 1795824000         # 2026-11-28 00:00:00 UTC: the rehearsal's day, read already (TZ-74, map section 5)
REH_DAYS = (REH_DAY,)
REH_CLOSED_BY = REH_DAY + DAY + 129600      # 2026-11-30 12:00:00 UTC
REH_FIGURES = ("rows", "keys", "reasons", "pages", "requests", "census_reasons", "members", "sub_cent", "digest",
               "weight", "day_mean")
CENSUS_REASONS = ("fee", "no_trade")

UA = "btc-5m-twap-tz75"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_HOSTS = t74.GH_HOSTS
REPO = k0.REPO
TAG = "tz-75-pm1-inputs"

WORK = "/root/tz75-work"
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
BRANCH = "tz-75-pm1-weather"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 4361691000      # free bytes while writing: the host's 2,000,000,000 and a day of the consumer's drain
DISK_GATE = 6361691000       # free bytes at a mode's start: the floor and this run's bound, 2,000,000,000

FRAME, CENSUS = "frame-polymarket.jsonl", "census-polymarket.jsonl"
RAW_FRAME, RAW_CENSUS = "raw-frame-polymarket.jsonl.gz", "raw-census-polymarket.jsonl.gz"

# ---- TZ-56a's and TZ-74's code pointed at this TZ: its paths, its identity, its floors ------------------------------

K0_SET = {"WORK": WORK, "WT": WT, "STATE": STATE, "LEDGER": LEDGER, "RUN": RUN, "REHEARSAL": REH,
          "REDRAW": RECENSUS, "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
          "VERIFY_FILE": VERIFY_FILE, "BRANCH": BRANCH, "TAG": TAG, "UA": UA, "HEADERS": HEADERS,
          "MAP_REVISION": MAP_REVISION, "MAP_ROWS": MAP_ROWS, "NUMBER": NUMBER, "OWN_TZ": OWN_TZ,
          "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE}
T74_SET = {"WORK": WORK, "WT": WT, "STATE": STATE, "LEDGER": LEDGER, "RUN": RUN, "REH": REH, "RECENSUS": RECENSUS,
           "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
           "VERIFY_FILE": VERIFY_FILE, "INSTRUMENT_FIGURES": INSTRUMENT_FIGURES,
           "REFERENCE_FIGURES": REFERENCE_FIGURES, "ST_ROOT": WORK + "/selftest-tz74"}
# TZ-74's own identity, which its self-test asserts of TZ-56a's code: set there for that self-test alone
T74_IDENTITY = ("UA", "HEADERS", "MAP_REVISION", "MAP_ROWS", "NUMBER", "OWN_TZ", "DISK_FLOOR", "DISK_GATE", "TAG",
                "BRANCH")
for _name, _value in K0_SET.items():
    setattr(k0, _name, _value)
for _name, _value in T74_SET.items():
    setattr(t74, _name, _value)

# ---- this file's audit hook: TZ-75 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
MODES = ("fingerprint", "number", "selftest", "still", "scratch", "probe", "rehearse", "agree", "frame", "census",
         "recensus", "score", "pack", "verify", "reclaim")
NET = {"probe": VENUE_HOSTS, "rehearse": VENUE_HOSTS, "frame": VENUE_HOSTS, "census": VENUE_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-75 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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
load_state, save_state = k0.load_state, k0.save_state
fr_text, fr_of, dec = k0.fr_text, k0.fr_of, k0.dec


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the frame's rule: TZ-74's, then the weather class, the creation and the tick (TZ-75 section 1) -----------------

FRAME_REASONS = t74.FRAME_REASONS + ("weather", "created", "tick")


def tick_of(v):
    """A document's orderPriceMinTickSize as an exact fraction where it is one of the venue's ticks; else None.
    Pure."""
    if isinstance(v, bool) or not isinstance(v, (int, k0.D, str)):
        return None
    try:
        t = Fr(v)
    except (ValueError, ZeroDivisionError):
        return None
    return t if t in TICKS else None


def pm1_class(m, days, closed_by):
    """A listed market under PM1's frame: TZ-74's pm0_class - TZ-56a's rule, v2 read as v1, the pilot and the named
    markets out, the domain - then a fee type other than weather_fees counted `weather`, a market created before
    CREATED_MIN or with no creation counted `created`, and one whose document gives no tick of the venue's counted
    `tick`; a row kept carries its creation's instant and its document's tick. Pure."""
    row, why = t74.pm0_class(m, days, closed_by)
    if row is None:
        return None, why
    if row["fee"] != WEATHER:
        return None, "weather"
    c = m.get("createdAt")
    c_us = k0.us_of(c) if isinstance(c, str) and c else None
    if c_us is None or c_us < CREATED_MIN * US:
        return None, "created"
    t = tick_of(m.get("orderPriceMinTickSize"))
    if t is None:
        return None, "tick"
    return dict(row, created_us=c_us, tick=fr_text(t)), None


# ---- the census: every row's band fills, in reply order, and whether its window traded below a cent ------------------


class Recorder:
    """One row's fills as TZ-56a's poly_market reads them, newest first: every fill that gave a maker the favourite in
    the window and the band - TZ-74's maker_trade - kept in reply order as [timestamp, the maker's side, its price,
    the taker's size], and whether any fill of the window, whatever its price, traded at a price that is not a whole
    cent. The fill is not changed."""

    def __init__(self, end_us):
        self.end_us, self.fills, self.sub_cent = end_us, [], False

    def trade(self, x, cid, end_us, tokens):
        assert end_us == self.end_us, "a fill of another row"
        hit = t74.maker_trade(x, cid, end_us, tokens)
        if end_us - HOLD_S * US <= int(x["timestamp"]) * US < end_us and (Fr(x["price"]) * 100).denominator != 1:
            self.sub_cent = True
        if hit is not None:
            side_a, p, _slow = hit
            size = Fr(x["size"])
            assert size > 0, "a fill of size %s" % size
            self.fills.append([int(x["timestamp"]), "A" if side_a else "B", fr_text(p), fr_text(size)])
        return hit


REC = [None]


def pm1_trade(x, cid, end_us, tokens):
    return REC[0].trade(x, cid, end_us, tokens)


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `pm1` - its poly_class and poly_trade this file's, which its build_frame and
    poly_market call by name - or `k0`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("pm1", "k0"), name
    k0.poly_class, k0.poly_trade = (pm1_class, pm1_trade) if name == "pm1" else (t74.K0_POLY_CLASS,
                                                                                  t74.K0_POLY_TRADE)
    try:
        yield
    finally:
        k0.poly_class, k0.poly_trade = t74.K0_POLY_CLASS, t74.K0_POLY_TRADE
        REC[0] = None


def census_line(r):
    """A census record's line of the label-free text census's digest hashes, in TZ-75 section 4.1's format. Pure."""
    fills = ",".join("%d:%s:%s:%s" % tuple(f) for f in r["fills"])
    return ("%d|%s|%s|%s|%d|%d|%d|%s\n" % (r["day"], r["key"], r["id"], r["reason"] or "member", r["group_rows"],
                                           1 if r["sub_cent"] else 0, len(r["fills"]), fills)).encode("utf-8")


def census(frame_path, src, out_path, clock=None, after=PROJECT_ROWS):
    """Every row of the frame in file order, each read by TZ-56a's poly_market under PM1's rule with its window ending
    at its endDate: one line a row - its day, key, id, its series-day's rows, its reason or none, its band fills in
    reply order, whether its window traded below a cent, pages and fills read - written as it is made; a first run
    writes the file, a later run must write the same bytes. After `after` rows its time for all of them is projected
    and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    clock = clock or time.monotonic
    fx = k0.FrameIndex(frame_path)
    t0 = clock()
    try:
        why, dig, n, members, per_day, sub = collections.Counter(), hashlib.sha256(), 0, 0, collections.Counter(), 0
        with rule("pm1"), open(out_path + ".tmp", "wb") as fd:
            for gi in range(len(fx)):
                day, key, start, count = fx.group(gi)
                for ri in range(start, start + count):
                    row = fx.row(ri)
                    assert (row["day"], row["key"]) == (day, key) and "end_us" in row, "a row outside its group"
                    REC[0] = Recorder(row["end_us"])
                    reason, a, _kappa, pages, fetched, fee = k0.poly_market(dict(row, close_us=row["end_us"]), src,
                                                                           None)
                    rec_, REC[0] = REC[0], None
                    assert reason in (None,) + CENSUS_REASONS, "a census reason %r" % (reason,)
                    assert len(rec_.fills) == a["n"], "the recorder holds %d fills, the sums %d" % (len(rec_.fills),
                                                                                                  a["n"])
                    rec = {"day": day, "key": key, "id": row["id"], "group_rows": count, "reason": reason,
                           "fills": rec_.fills, "sub_cent": rec_.sub_cent, "pages": pages, "fetched": fetched,
                           "fee": fee}
                    fd.write(k0.jline(rec))
                    dig.update(census_line(rec))
                    why[str(reason)] += 1
                    members += reason is None
                    per_day[day] += reason is None
                    sub += reason is None and rec_.sub_cent
                    n += 1
                    if n == after and fx.rows > after:
                        spent = clock() - t0
                        proj = spent * fx.rows / after
                        out("census: %d rows of %d in %.0f s; %.0f s projected for all" % (n, fx.rows, spent, proj))
                        assert proj <= CENSUS_MAX_S, "BLOCKED: the census projected at %.0f s, above %d" % (
                            proj, CENSUS_MAX_S)
            fd.flush()
            os.fsync(fd.fileno())
        sha = k0.finish_once(out_path + ".tmp", out_path)
        assert n == fx.rows, "the census holds %d rows of the frame's %d" % (n, fx.rows)
        return {"rows": n, "keys": len(fx), "members": members, "reasons": dict(sorted(why.items())),
                "digest": dig.hexdigest(), "sha256": sha, "sub_cent": sub,
                "per_day": {iso(d): per_day[d] for d in sorted(per_day)}}
    finally:
        fx.close()


# ---- a member's money, the units and the reading (TZ-75 section 1 and 4.6) -----------------------------------------


def first_fill(fills, q=0):
    """The first band fill whose taker size exceeds q: the earliest timestamp, and among fills of that second the
    last in reply order - the reply is newest first. None where no fill qualifies. Pure."""
    best = None
    for i, f in enumerate(fills):
        if fr_of(f[3]) > q and (best is None or f[0] <= fills[best][0]):
            best = i
    return None if best is None else fills[best]


def member_tick(tick, sub_cent):
    """The tick a member is counted at: its document's where its window traded below a cent, else at least a cent.
    Pure."""
    t = fr_of(tick) if isinstance(tick, str) else Fr(tick)
    return t if sub_cent else max(t, CENT)


def member_y(fill, label, tick):
    """The money a share of a bid one tick above the price p the first fill paid, held to settlement, no fee:
    1{its side won} - (p + tick). Pure."""
    return (1 if fill[1] == label else 0) - (fr_of(fill[2]) + tick)


def frame_fields(path, ids):
    """The label and the tick of the rows whose ids are in `ids`, read from the frame file: score and rehearse alone
    call it."""
    found = {}
    with open(path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["id"] in ids:
                found[r["id"]] = (r["label"], r["tick"])
    assert set(found) == set(ids), "labels missing for %d ids" % (len(set(ids) - set(found)))
    return found


def variants():
    """The money's variants: the rule's, and barred - with no tick, and behind Q shares. Pure."""
    return [("rule", 0, True)] + [("no_tick", 0, False)] + [("q%d" % q, q, True) for q in QS]


def day_units(frame_path, census_path, days):
    """Each day's figures from the census and the frame's labels and ticks, by variant: its members, its series-days
    with a member, the sum of its members' weights - each the inverse of its series-day's rows - and its mean money
    a share, sum(w y) / sum(w); a member of a variant is a row with a band fill that variant counts. Exact. Returns
    ({variant: {day: (members, groups, weight, mean)}}, the rule's members' y and sub-cent, in census order)."""
    recs = []
    with open(census_path, "rb") as fh:     # a line at a time: the members alone are kept
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                recs.append({k: r[k] for k in ("day", "key", "id", "group_rows", "fills", "sub_cent")})
    fields = frame_fields(frame_path, {r["id"] for r in recs})
    acc = {v: {d: [0, set(), Fr(0), Fr(0)] for d in days} for v, _q, _t in variants()}
    ys = []
    for r in recs:
        assert r["day"] in days, "a member outside the days"
        label, tick = fields[r["id"]]
        mt = member_tick(tick, r["sub_cent"])
        w = Fr(1, r["group_rows"])
        for v, q, ticked in variants():
            f = first_fill(r["fills"], q)
            if f is None:
                assert v != "rule", "a member with no band fill"
                continue
            y = member_y(f, label, mt if ticked else Fr(0))
            a = acc[v][r["day"]]
            a[0] += 1
            a[1].add(r["key"])
            a[2] += w
            a[3] += w * y
            if v == "rule":
                ys.append((y, r["sub_cent"]))
    units = {v: {d: (a[0], len(a[1]), a[2], (a[3] / a[2]) if a[0] else None) for d, a in by.items()}
             for v, by in acc.items()}
    return units, ys


def unit_days(by_day, days):
    """The days that are units: at least MIN_MEMBERS members. Pure."""
    return [d for d in days if by_day[d][0] >= MIN_MEMBERS]


def reading_of(by_day, days):
    """The reading over the units' means: BLOCKED below MIN_UNITS units; else TZ-74's look_reading at T_CRIT of the
    units less one. Returns (reading, units, mean, s^2, df)."""
    ud = unit_days(by_day, days)
    assert len(ud) >= MIN_UNITS, "BLOCKED: %d units, below %d" % (len(ud), MIN_UNITS)
    df = len(ud) - 1
    assert df in T_CRIT, "BLOCKED: %d degrees of freedom outside the table" % df
    reading, m, s2 = t74.look_reading([by_day[d][3] for d in ud], T_CRIT[df], DELTA)
    return reading, ud, m, s2, df


# ---- the rehearsal: a day read already, under this file's rules, against the reference (TZ-75 section 4.1) ---------


def phase(days, root, closed_by, live, label):
    """The frame and the census of `days` under `root`: the kept replies replayed and, where live, the network beside
    them. Returns their summaries."""
    os.makedirs(root, exist_ok=True)
    net = k0.Net() if live else None
    fpath, cpath = os.path.join(root, FRAME), os.path.join(root, CENSUS)
    t0 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_FRAME)), net)
    with rule("pm1"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, days, src, fpath, closed_by)
    out("%s frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s" % (
        label, rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0))
    t1 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_CENSUS)), net)
    sm = census(fpath, src, cpath)
    assert (sm["rows"], sm["keys"]) == (rows, keys), "the census is not the frame's"
    out("%s census: %d rows, %d members; %s; %d requests, %d replayed, %d new, %.0f s" % (
        label, sm["rows"], sm["members"], sm["reasons"], src.i, src.kept, src.live, time.monotonic() - t1))
    if net is not None:
        out("%s retries %s, requests %s" % (label, dict(net.retries), dict(net.count)))
    return {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "requests": src.i,
            "census_reasons": sm["reasons"], "members": sm["members"], "sub_cent": sm["sub_cent"],
            "digest": sm["digest"], "frame_sha256": sha256_file(fpath), "census_sha256": sm["sha256"],
            "per_day": sm["per_day"]}


def mode_rehearse():
    """2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its figures -
    the frame's rows, series-days, other markets by reason and pages, the census's requests, reasons, members, members
    whose window traded below a cent and label-free SHA-256, and the day's members' weight and mean money under the
    rule - written with the kept-reply files' SHA-256 to rehearsal/instrument.json, which agree compares with the
    reference's."""
    k0.floor_check()
    s = phase(REH_DAYS, REH, REH_CLOSED_BY, True, "rehearsal")
    units, _ys = day_units(os.path.join(REH, FRAME), os.path.join(REH, CENSUS), REH_DAYS)
    n, g, w, mean = units["rule"][REH_DAY]
    assert n > 0, "BLOCKED: the rehearsal's day has no member"
    doc = {"figures": {"rows": s["rows"], "keys": s["keys"], "reasons": s["reasons"], "pages": s["pages"],
                       "requests": s["requests"], "census_reasons": s["census_reasons"], "members": s["members"],
                       "sub_cent": s["sub_cent"], "digest": s["digest"], "weight": fr_text(w),
                       "day_mean": fr_text(mean)},
           "files": {name: sha256_file(os.path.join(REH, name))
                     for name in (RAW_FRAME, RAW_FRAME + ".idx", RAW_CENSUS, RAW_CENSUS + ".idx")}}
    for k in REH_FIGURES:
        out("rehearsal %-15s %s" % (k, doc["figures"][k]))
    out("rehearsal: the day's mean money a share %s over %d members in %d series-days (recorded)" % (dec(mean), n, g))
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
        lines.append("G-REHEARSAL %-15s %s, the reference's %s: %s" % (k, a, b, "equal" if a == b else "DIFFERENT"))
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


def clock_gate():
    now = time.time()
    assert now >= CLOSED_BY, "BLOCKED: %s is before %s" % (utc(now), utc(CLOSED_BY))
    out("now %s, after %s" % (utc(now), utc(CLOSED_BY)))


def mode_frame():
    """G-FRAME: the frame over the fifty-five days under this file's rule, every reply kept; resumes from its kept
    replies. At most ROWS_MAX rows, and at least MIN_UNITS days with MIN_MEMBERS rows - else no census could reach
    MIN_UNITS units."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, FRAME)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME)), net)
    t0 = time.monotonic()
    with rule("pm1"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert rows <= ROWS_MAX, "BLOCKED: G-FRAME: %d rows, above %d" % (rows, ROWS_MAX)
    big = sum(1 for d in DAYS if per_day[d] >= MIN_MEMBERS)
    assert big >= MIN_UNITS, "BLOCKED: G-FRAME: %d days with at least %d rows, below %d" % (big, MIN_MEMBERS,
                                                                                         MIN_UNITS)
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: %d rows, at most %d; %d of the %d days with at least %d rows" % (rows, ROWS_MAX, big, len(DAYS),
                                                                                      MIN_MEMBERS))


def mode_census():
    """G-CENSUS: every row's band fills, every reply kept; resumes from its kept replies. At least MIN_UNITS days hold
    at least MIN_MEMBERS members."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    fpath = os.path.join(RUN, FRAME)
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS)), net)
    t0 = time.monotonic()
    sm = census(fpath, src, os.path.join(RUN, CENSUS))
    out("polymarket census: %d rows, %d members, %d of them below a cent; %s; %d requests, %d replayed, %d new, %.0f s; "
        "retries %s" % (sm["rows"], sm["members"], sm["sub_cent"], sm["reasons"], src.i, src.kept, src.live,
                        time.monotonic() - t0, dict(net.retries)))
    out("polymarket members by day: %s" % {iso(d): sm["per_day"].get(iso(d), 0) for d in DAYS})
    units = sum(1 for d in DAYS if sm["per_day"].get(iso(d), 0) >= MIN_MEMBERS)
    assert units >= MIN_UNITS, "BLOCKED: G-CENSUS: %d days with at least %d members, below %d" % (units, MIN_MEMBERS,
                                                                                               MIN_UNITS)
    st["census"] = {"rows": sm["rows"], "members": sm["members"], "reasons": sm["reasons"], "sha256": sm["sha256"],
                    "digest": sm["digest"], "requests": src.i, "units": units, "at": utc(time.time())}
    save_state(st)
    out("G-CENSUS PASS: %d rows read; %d of the %d days with at least %d members" % (sm["rows"], units, len(DAYS),
                                                                                  MIN_MEMBERS))


def mode_recensus():
    """DETERMINISM: the frame and the census built again from the kept replies alone, no request, each file byte for
    byte the one frame and census wrote."""
    st = load_state()
    os.makedirs(RECENSUS, exist_ok=True)
    fb, cb = os.path.join(RECENSUS, FRAME), os.path.join(RECENSUS, CENSUS)
    with rule("pm1"):
        k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME))), fb, CLOSED_BY)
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
    rehearsal and the rebuild have passed, and this file's commit is on origin (TZ-75 section 2 item 8)."""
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


def variant_line(by_day, days):
    """A barred variant's figures over its own units: units, the mean of their means, the t against 0. Pure."""
    ud = unit_days(by_day, days)
    if len(ud) < 2:
        return {"units": len(ud)}
    means = [by_day[d][3] for d in ud]
    m = sum(means, Fr(0)) / len(means)
    s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
    return {"units": len(ud), "mean_12": dec(m), "t": t74.t_text(m, s2, len(ud)),
            "units_positive": sum(1 for x in means if x > 0)}


def score_doc(frame_path, census_path, days):
    """The reading's document: each day's figures under the rule and whether it is a unit, the t over the units'
    means against 0 and against DELTA, the critical t and the reading; barred, deciding nothing - the variants with no
    tick and behind 5, 20 and 50 shares over their own units, the members' mean unweighted, and the members whose
    window traded below a cent."""
    units, ys = day_units(frame_path, census_path, days)
    rule_u = units["rule"]
    reading, ud, m, s2, df = reading_of(rule_u, days)
    means = [rule_u[d][3] for d in ud]
    return {"days": len(days), "units": len(ud), "df": df, "t_crit": T_CRIT[df], "alpha": fr_text(ALPHA),
            "by_day": {iso(d): {"members": rule_u[d][0], "series_days": rule_u[d][1], "weight": fr_text(rule_u[d][2]),
                                "mean": None if rule_u[d][3] is None else fr_text(rule_u[d][3]),
                                "mean_12": None if rule_u[d][3] is None else dec(rule_u[d][3]),
                                "unit": d in ud} for d in days},
            "mean": fr_text(m), "mean_12": dec(m), "var": fr_text(s2), "var_12": dec(s2),
            "t_earn": t74.t_text(m, s2, len(ud)), "t_no_earn": t74.t_text(m - DELTA, s2, len(ud)),
            "units_positive": sum(1 for x in means if x > 0), "reading": reading,
            "barred": {"members": len(ys), "members_mean_12": dec(sum((y for y, _s in ys), Fr(0)) / len(ys)),
                       "members_below_a_cent": sum(1 for _y, s in ys if s),
                       "variants": {v: variant_line(units[v], days) for v, _q, _t in variants() if v != "rule"}}}


def mode_score():
    """PM1's gate: the day units, the two t's against the critical t and the reading, and the barred figures; written
    once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = score_doc(os.path.join(RUN, FRAME), os.path.join(RUN, CENSUS), DAYS)
    for d, u in doc["by_day"].items():
        out("day %s: %d members in %d series-days, weight %s, mean money a share %s%s" % (
            d, u["members"], u["series_days"], dec(fr_of(u["weight"]), 6), u["mean_12"],
            "" if u["unit"] else " - not a unit"))
    out("over %d units of %d days: mean of the unit means %s a share, variance %s; t against 0 %s, against %s %s; "
        "critical t %s at %s, %d degrees of freedom; units above 0: %d" % (
            doc["units"], doc["days"], doc["mean_12"], doc["var_12"], doc["t_earn"], dec(DELTA, 2), doc["t_no_earn"],
            doc["t_crit"], doc["alpha"], doc["df"], doc["units_positive"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: "
        "%s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the frame and the census gzipped, every kept reply - the run's and the
    rehearsal's - and the score as they are, and the rehearsal's two figure files. Pure."""
    return [("tz75-frame-polymarket.jsonl.gz", os.path.join(RUN, FRAME), "gzip"),
            ("tz75-census-polymarket.jsonl.gz", os.path.join(RUN, CENSUS), "gzip"),
            ("tz75-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, RAW_FRAME), "link"),
            ("tz75-raw-census-polymarket.jsonl.gz", os.path.join(RUN, RAW_CENSUS), "link"),
            ("tz75-rehearsal-raw-frame-polymarket.jsonl.gz", os.path.join(REH, RAW_FRAME), "link"),
            ("tz75-rehearsal-raw-census-polymarket.jsonl.gz", os.path.join(REH, RAW_CENSUS), "link"),
            ("tz75-rehearsal-instrument.json", INSTRUMENT_FIGURES, "link"),
            ("tz75-rehearsal-reference.json", REFERENCE_FIGURES, "link"),
            ("tz75-score.json", os.path.join(RUN, "score.json"), "link")]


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
        out("asset %-46s %11d bytes sha256 %s" % (name, size, sha))
    doc = {"tag": TAG, "commit": commit, "repo": REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    notes = ("TZ-75 PM1's gate: a bid one tick above the best bid for the favourite on Polymarket's weather markets, by "
             "days - the frame of the weather markets ending 2026-09-02 to 2026-10-26 created on or after 2026-09-02, "
             "the census of their band fills and every venue reply they rest on, the score, and the rehearsal of "
             "2026-11-28 with both its figure files. Instrument research/tz75-pm1-weather.py at %s, over "
             "research/tz74-pm0-maker.py and research/tz56-k0-favourite.py. Every reply is one gzip member of one "
             "JSON line: url, bytes, sha256, body.\n" % commit)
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


# ---- the self-test: TZ-74's on this host, then this file's on literals and temporary trees -------------------------

ST_ROOT = WORK + "/selftest"
S0 = k0.S0                   # 2026-10-28 00:00:00 UTC: the synthetic world's first day; two days


@contextlib.contextmanager
def t74_identity():
    """TZ-56a's code under TZ-74's own identity - its headers, map, number, floors, tag and branch - for TZ-74's
    self-test alone, which asserts them; this TZ's again after, whatever the exit. The paths stay this TZ's."""
    saved = {k: getattr(k0, k) for k in T74_IDENTITY}
    for k in T74_IDENTITY:
        setattr(k0, k, getattr(t74, k))
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(k0, k, v)


def _pm(cid, end, closed, prices, tokens, key, fee="weather_fees", version="v1", slug=None, exponent=1,
        created="2026-10-27T09:00:00.25Z", tick=0.001):
    d = {"conditionId": cid, "endDate": iso(end), "closedTime": closed, "version": version, "slug": slug or "m",
         "outcomePrices": json.dumps(prices), "clobTokenIds": json.dumps(tokens),
         "outcomes": json.dumps(["Yes", "No"]), "events": [{"slug": "ev-" + key, "series": [{"slug": key}]}],
         "feesEnabled": True, "feeSchedule": {"exponent": exponent, "rate": 0.05, "takerOnly": True},
         "feeType": fee, "orderPriceMinTickSize": tick}
    if created is not None:
        d["createdAt"] = created
    return d


def _pt(cid, tok, oi, side, price, ts, size):
    return {"condition_id": cid, "token_id": tok, "outcome_index": oi, "side": side, "price": price,
            "timestamp": ts, "outcome": "x", "size": size}


def synthetic_world():
    """PM1's synthetic replies over two days: every reason of the frame and the census met at least once, a tie of
    timestamps, sizes on both sides of every Q, and a window traded below a cent beside one that is not."""
    P = {}
    b = lambda o: json.dumps(o).encode("utf-8")
    p_list = lambda d, cur: k0.listing_url(VENUE, d, cur)
    c = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    ok_closed = "2026-10-28 14:00:00+00"
    P[p_list(S0, None)] = b({"markets": [
        _pm(c(1), e1, ok_closed, ["1", "0"], ["11", "12"], "wx"),
        _pm(c(2), e1, ok_closed, ["0", "1"], ["13", "14"], "wx", version="v2"),
        _pm(c(3), e1, ok_closed, ["1", "0"], ["15", "16"], "cr", fee="crypto_fees_v2"),
        _pm(c(4), e1, ok_closed, ["1", "0"], ["17", "18"], "cu", fee="culture_fees"),
        _pm(c(5), e1, ok_closed, ["1", "0"], ["19", "20"], "wx", created="2026-08-20T10:00:00Z"),
        _pm(c(6), e1, ok_closed, ["1", "0"], ["21", "22"], "wx", tick=None),
        _pm(c(7), e1, ok_closed, ["1", "0"], ["23", "24"], "polyv2-soak", version="v2")],
        "next_cursor": "q2"})
    P[p_list(S0, "q2")] = b({"markets": [
        _pm(c(8), e1, "2026-11-05 00:00:00+00", ["1", "0"], ["25", "26"], "wx"),
        _pm(c(9), e1, ok_closed, ["1", "0"], ["27", "28"], "wy", exponent=2),
        _pm(c(10), e1, ok_closed, ["0", "1"], ["29", "30"], "wx"),
        _pm(c(11), e1, ok_closed, ["0.5", "0.5"], ["31", "32"], "wx"),
        _pm(c(1), e1, ok_closed, ["1", "0"], ["11", "12"], "wx")]})
    P[p_list(S0 + DAY, None)] = b({"markets": [
        _pm(c(12), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["33", "34"], "wx", tick=0.01),
        _pm(c(13), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["35", "36"], "wx", created=None)]})
    t = lambda cid, cur: DATA + "/v2/trades?condition=%s&taker_only=true&limit=1000%s" % (
        cid, "&cursor=" + cur if cur else "")
    # c(1), A won, tick 0.001: f1 after the end, a sub-cent price that counts nothing; f2 a buy of B at 0.12 - the
    # maker's A at 0.88, 3 shares; f3 a sale of A at 0.873 - the maker's A at 0.873, 30 shares, below a cent; f4 a buy
    # of A at 0.85 - the maker's B at 0.15, out of the band; page 2: f5 and f6 of one second, the maker's A at 0.90 (25
    # shares) and 0.89 (4 shares); f7 before the window. The first fill: f6, the last of its second in reply order; the
    # first above 5 and 20 shares: f5; none above 50.
    P[t(c(1), None)] = b({"data": [_pt(c(1), "11", 0, "BUY", 0.105, e1 + 100, 10),
                                   _pt(c(1), "12", 1, "BUY", 0.12, e1 - 100, 3),
                                   _pt(c(1), "11", 0, "SELL", 0.873, e1 - 200, 30),
                                   _pt(c(1), "11", 0, "BUY", 0.85, e1 - 300, 10)],
                          "pagination": {"next_cursor": "r2"}})
    P[t(c(1), "r2")] = b({"data": [_pt(c(1), "12", 1, "BUY", 0.10, e1 - 400, 25),
                                   _pt(c(1), "12", 1, "BUY", 0.11, e1 - 400, 4),
                                   _pt(c(1), "12", 1, "BUY", 0.15, e1 - DAY - 1, 50)],
                          "pagination": {"next_cursor": "r3"}})
    # c(2), a v2 document, B won, tick 0.001 but no fill of the window below a cent: g1 a buy of A at 0.05 - the
    # maker's B at 0.95, out; g2 a sale of B at 0.85 - the maker's B at 0.85, 7 shares; g3 a buy of A at 0.12 - the
    # maker's B at 0.88, 100 shares, the first; counted at a cent
    P[t(c(2), None)] = b({"data": [_pt(c(2), "13", 0, "BUY", 0.05, e1 - 10, 10),
                                   _pt(c(2), "14", 1, "SELL", 0.85, e1 - 20, 7),
                                   _pt(c(2), "13", 0, "BUY", 0.12, e1 - 30, 100)],
                          "pagination": {"next_cursor": None}})
    # c(9): its fee schedule is not the venue's - fee, unread. c(10), B won: one fill at 0.505, below a cent, out of the
    # band - no_trade
    P[t(c(10), None)] = b({"data": [_pt(c(10), "29", 0, "BUY", 0.505, e1 - 50, 10)],
                           "pagination": {"next_cursor": None}})
    # c(12), B won, tick 0.01: a buy of A at 0.18 - the maker's B at 0.82, 5 shares
    P[t(c(12), None)] = b({"data": [_pt(c(12), "33", 0, "BUY", 0.18, e2 - 3600, 5)],
                           "pagination": {"next_cursor": ""}})
    return P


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
    # TZ-74's own checks, TZ-56a's 67 among them, under this TZ's work tree and TZ-74's own identity: its pass line
    # read from its print
    said, t74_out = [], t74.out
    t74.out = lambda msg: (said.append(msg), t74_out(msg))
    try:
        with t74_identity():
            t74.mode_selftest()
    finally:
        t74.out = t74_out
    ok(said[-1:] == ["SELFTEST PASS: 46 of 46 checks"] and not os.path.exists(t74.ST_ROOT) and
       not os.path.exists(k0.ST_ROOT) and k0.poly_class is t74.K0_POLY_CLASS and k0.poly_trade is t74.K0_POLY_TRADE,
       "TZ-74's 46 checks on this host, under its own identity, its trees removed")
    ok(all(getattr(k0, k) == v for k, v in K0_SET.items()) and all(getattr(t74, k) == v for k, v in T74_SET.items()),
       "this TZ's identity and paths restored in TZ-56a's and TZ-74's code")
    # the files this one loads, and where it points them
    with open(os.path.join(HERE, T74_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == T74_SHA256 ==
           "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7", "TZ-74's file by its SHA-256")
    with open(os.path.join(HERE, t74.K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == t74.K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH,
        t74.WORK, t74.RUN, t74.REH) ==
       (WORK, WT, STATE, RUN, REH, RECENSUS, RELEASE_SET, VERIFY_FILE, TAG, BRANCH, WORK, RUN, REH),
       "TZ-56a's and TZ-74's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz75" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 98, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       k0.DISK_FLOOR == DISK_FLOOR == 2000000000 + 2361691000 and k0.DISK_GATE == DISK_GATE == 6361691000 and
       DISK_GATE - DISK_FLOOR == 2000000000, "the floors: the host's and a day of the consumer's, and the bound")
    # the instants and the days
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(P0 == e(2026, 9, 2) == CREATED_MIN and len(DAYS) == 55 and DAYS[0] == P0 and DAYS[-1] == e(2026, 10, 26) and
       all(b - a == DAY for a, b in zip(DAYS, DAYS[1:])) and CLOSED_BY == e(2026, 10, 28, 12),
       "the fifty-five days, the creation's bound and the closing instant")
    ok(REH_DAY == e(2026, 11, 28) and REH_CLOSED_BY == e(2026, 11, 30, 12) and REH_DAY not in DAYS and
       REH_DAY > CLOSED_BY, "the rehearsal's day, read already, after the set")
    # the critical t's: one for each count of units from 30 to 55, each tail 1/400 by TZ-74's t_tail
    ok(sorted(T_CRIT) == list(range(MIN_UNITS - 1, len(DAYS))) and ALPHA == Fr(1, 400) and DELTA == Fr(1, 100) and
       all(Fr(T_CRIT[a]) > Fr(T_CRIT[a + 1]) for a in range(29, 54)),
       "the critical t's: 29 to 54 degrees of freedom, falling as the units grow")
    ok(all(abs(t74.t_tail(float(Fr(T_CRIT[nu])), nu) * 400 - 1) < 1e-9 for nu in T_CRIT),
       "each critical t's tail is 1/400 by TZ-74's t_tail")
    # the policy: this file's, and TZ-74's and TZ-56a's under this file's modes
    ok(all(policy(m, "urllib.Request", (GAMMA + "/markets/keyset",)) is None and
           policy(m, "urllib.Request", (DATA + "/v2/trades",)) is None for m in ("probe", "rehearse", "frame",
                                                                                  "census")) and
       policy("frame", "urllib.Request", (k0.KALSHI + "/markets",)) is not None and
       all(policy(m, "urllib.Request", (DATA + "/v2/trades",)) is not None for m in ("agree", "recensus", "score",
                                                                                      "pack", "selftest")) and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       policy("census", "urllib.Request", ("https://github.com/x",)) is not None, "requests by mode")
    ok(policy("census", "open", ("/var/lib/btc-rewardbook/x", "r", 0)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz74-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(MODES) == sorted(t74.K0_MODE) and
       all(t74.policy(m, "urllib.Request", ("https://" + h + "/x",)) is None and
           k0.policy(t74.K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts) and
       t74.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       t74.policy("frame", "open", ("/root/tz74-work/x", "wb", 0)) is not None,
       "TZ-74's and TZ-56a's policies give each mode its requests and this TZ's tree alone")
    # the frame's rule on literal documents
    d0 = (S0, S0 + DAY)
    cid = "0x" + "a" * 64
    doc = lambda **kw: k0.jloads(json.dumps(dict(_pm(cid, S0 + 50000, "2026-10-28 14:00:00+00", ["1", "0"],
                                                     ["1", "2"], "wx"), **kw)).encode("utf-8"))
    row, why = pm1_class(doc(), d0, S0 + 4 * DAY)
    ok(why is None and row["end_us"] == (S0 + 50000) * US and row["day"] == S0 and row["key"] == "series:wx" and
       row["label"] == "A" and row["fee"] == "weather_fees" and row["tick"] == "1/1000" and
       row["created_us"] == k0.us_of("2026-10-27T09:00:00.25Z") == (e(2026, 10, 27, 9) * US + 250000),
       "a weather row, its end, its creation and its tick kept")
    ok(pm1_class(doc(version="v2"), d0, S0 + 4 * DAY) == (row, None) and
       pm1_class(doc(version="v3"), d0, S0 + 4 * DAY) == (None, "version") and
       pm1_class(doc(slug="polyv2-x"), d0, S0 + 4 * DAY) == (None, "pilot") and
       pm1_class(doc(endDate=iso(S0 - 10)), d0, S0 + 4 * DAY) == (None, "outside") and
       pm1_class(doc(closedTime="2026-11-05 00:00:00+00"), d0, S0 + 4 * DAY) == (None, "late"),
       "TZ-74's reasons first")
    ok([pm1_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in ("crypto_fees_v2", "sports_fees_v3",
                                                                  "finance_prices_fees")] == ["domain"] * 3 and
       [pm1_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in (None, "culture_fees", "weather_fees_v2",
                                                                  "economics_fees")] == ["weather"] * 4,
       "the domain, then weather_fees alone")
    ok(pm1_class(doc(createdAt="2026-09-01T23:59:59.999999Z"), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt="2026-09-02T00:00:00Z"), d0, S0 + 4 * DAY)[1] is None and
       pm1_class(doc(createdAt=None), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt=""), d0, S0 + 4 * DAY) == (None, "created") and
       pm1_class(doc(createdAt="2026-08-01T00:00:00Z", feeType="culture_fees"), d0, S0 + 4 * DAY) == (None, "weather"),
       "created on or after 2026-09-02 alone, after the class")
    ok([pm1_class(doc(orderPriceMinTickSize=t), d0, S0 + 4 * DAY)[1] for t in (None, 0.002, 0, True, "x", 1)] ==
       ["tick"] * 6 and pm1_class(doc(orderPriceMinTickSize=0.01), d0, S0 + 4 * DAY)[0]["tick"] == "1/100" and
       tick_of(k0.D("0.0001")) == Fr(1, 10000) and tick_of("0.1") == Fr(1, 10), "the venue's ticks alone")
    # the recorder: the maker's side through TZ-74's maker_trade, the window's cent, the fill unchanged
    end = (S0 + 50000) * US
    f = lambda oi, side, price, at, size=10: k0.jloads(json.dumps(_pt(cid, ("1", "2")[oi], oi, side, price,
                                                                      (end // US) - at, size)).encode("utf-8"))
    rec = Recorder(end)
    one = f(1, "BUY", 0.12, 100, 3)
    hits = [rec.trade(one, cid, end, ["1", "2"]), rec.trade(f(0, "SELL", 0.9, 200, 7.5), cid, end, ["1", "2"]),
            rec.trade(f(0, "BUY", 0.85, 300), cid, end, ["1", "2"])]
    ok(hits == [(True, Fr(22, 25), False), (True, Fr(9, 10), False), None] and
       rec.fills == [[S0 + 49900, "A", "22/25", "3/1"], [S0 + 49800, "A", "9/10", "15/2"]] and not rec.sub_cent and
       one["side"] == "BUY" and one["price"] == k0.D("0.12"), "the band fills kept in reply order, the fill unchanged")
    rec.trade(f(0, "BUY", 0.505, -5), cid, end, ["1", "2"])
    rec.trade(f(0, "BUY", 0.505, DAY + 1), cid, end, ["1", "2"])
    ok(not rec.sub_cent and len(rec.fills) == 2, "a fill below a cent outside the window counts nothing")
    rec.trade(f(0, "BUY", 0.505, DAY), cid, end, ["1", "2"])
    ok(rec.sub_cent and len(rec.fills) == 2, "a fill below a cent in the window, out of the band, marks it")
    try:
        rec.trade(f(0, "BUY", 0.12, 100, 0), cid, end, ["1", "2"])
        ok(False, "a fill of size 0")
    except AssertionError:
        ok(True, "a band fill of size 0 refused")
    try:
        Recorder(end).trade(one, cid, end + 1, ["1", "2"])
        ok(False, "a fill of another row")
    except AssertionError:
        ok(True, "a fill of another row refused")
    # the first fill, the member's tick and its money
    fl = [[10, "A", "22/25", "3/1"], [8, "A", "873/1000", "30/1"], [6, "A", "9/10", "25/1"], [6, "A", "89/100", "4/1"]]
    ok(first_fill(fl) == fl[3] and first_fill(fl, 5) == fl[2] and first_fill(fl, 25) == fl[1] and
       first_fill(fl, 30) is None and first_fill([]) is None, "the first fill: the earliest, the last of its second")
    ok(member_tick("1/1000", True) == Fr(1, 1000) and member_tick("1/1000", False) == Fr(1, 100) and
       member_tick("1/100", True) == Fr(1, 100) and member_tick("1/10", False) == Fr(1, 10),
       "the member's tick: its document's below a cent, else at least a cent")
    ok(member_y(fl[3], "A", Fr(1, 1000)) == Fr(109, 1000) and member_y(fl[3], "B", Fr(1, 1000)) == Fr(-891, 1000) and
       member_y(fl[3], "A", Fr(0)) == Fr(11, 100), "the money: the side won less the price and a tick")
    ok([v for v, _q, _t in variants()] == ["rule", "no_tick", "q5", "q20", "q50"], "the variants")
    # the rule's switch
    with rule("pm1"):
        inside = (k0.poly_class is pm1_class and k0.poly_trade is pm1_trade)
    try:
        with rule("pm1"):
            REC[0] = Recorder(end)
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.poly_class is t74.K0_POLY_CLASS and k0.poly_trade is t74.K0_POLY_TRADE and REC[0] is None,
       "the rule's switch, restored with its recorder")
    # the frame and the census on the synthetic world; the units
    k0.MODE[0] = "selftest"
    t74.MODE[0] = "selftest"
    world = synthetic_world()
    root = os.path.join(ST_ROOT, "world")
    fake = k0.FakeNet(world)
    with rule("pm1"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, d0, k0.Source(k0.Sink(os.path.join(root + "-rf.gz")),
                                                                         fake), root + "-frame.jsonl", S0 + 4 * DAY)
    ok((rows, keys, pages) == (5, 3, 3) and reasons == {"created": 2, "domain": 1, "late": 1, "pilot": 1,
                                                        "result": 1, "tick": 1, "weather": 1},
       "the world's frame: five rows in three series-days, every other market by reason")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    with open(root + "-census.jsonl", "rb") as fh:
        recs = [json.loads(line) for line in fh]
    cid_of = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    got = [(r["day"], r["key"], r["id"], r["group_rows"], r["reason"], r["sub_cent"], r["fills"]) for r in recs]
    ok(got == [(S0, "series:wx", cid_of(1), 3, None, True,
                [[e1 - 100, "A", "22/25", "3/1"], [e1 - 200, "A", "873/1000", "30/1"],
                 [e1 - 400, "A", "9/10", "25/1"], [e1 - 400, "A", "89/100", "4/1"]]),
               (S0, "series:wx", cid_of(2), 3, None, False,
                [[e1 - 20, "B", "17/20", "7/1"], [e1 - 30, "B", "22/25", "100/1"]]),
               (S0, "series:wx", cid_of(10), 3, "no_trade", True, []),
               (S0, "series:wy", cid_of(9), 1, "fee", False, []),
               (S0 + DAY, "series:wx", cid_of(12), 1, None, False, [[e2 - 3600, "B", "41/50", "5/1"]])],
       "the census, row by row: each member's band fills in reply order and its window's cent; fee unread; "
       "no_trade")
    ok((sm["rows"], sm["keys"], sm["members"], sm["sub_cent"], sm["reasons"]) ==
       (5, 3, 3, 1, {"None": 3, "fee": 1, "no_trade": 1}) and
       sm["per_day"] == {iso(S0): 2, iso(S0 + DAY): 1} and recs[0]["pages"] == 2 and recs[0]["fetched"] == 7,
       "the census's summary; c(1) read over two pages, its third not asked")
    ok(len(fake.asked) == 8 and len(set(fake.asked)) == 8 and
       sum(1 for u in fake.asked if u.startswith(DATA)) == 5, "eight requests, each once: three listings, five fills")
    ok(sm["digest"] == hashlib.sha256(b"".join(census_line(r) for r in recs)).hexdigest(), "the census's digest")
    tick = iter(range(0, 10 ** 9, 7200))
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                   clock=lambda: next(tick), after=2)
    tick = iter(range(0, 10 ** 9, 7201))
    try:
        census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census2.jsonl",
               clock=lambda: next(tick), after=2)
        ok(False, "a census projected past its bound")
    except AssertionError as exc:
        ok("projected at" in str(exc) and again["digest"] == sm["digest"] and ROWS_MAX == 1500 * 55 and
           (PROJECT_ROWS, CENSUS_MAX_S) == (300, 18000), "the fail-fast: 18,000 s for five rows from two passes, "
           "18,002.5 s refused; the same bytes replayed from the kept replies")
    # c(1), A won, tick 0.001, below a cent: its first fill the maker's A at 0.89 - y 1 - 0.891; behind 5 and 20
    # shares A at 0.90 - y 1 - 0.901; no fill above 50; with no tick 1 - 0.89. c(2), B won, no fill below a cent: B at
    # 0.88 at a cent - y 1 - 0.89, at every Q; with no tick 1 - 0.88. c(12), B won, tick 0.01: B at 0.82, 5 shares - y
    # 1 - 0.83 under the rule and 1 - 0.82 with no tick; above 5 shares, none.
    units, ys = day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    y1, y2, y12 = Fr(109, 1000), Fr(11, 100), Fr(17, 100)
    ok(units["rule"][S0] == (2, 1, Fr(2, 3), (y1 + y2) / 2) and units["rule"][S0 + DAY] == (1, 1, Fr(1), y12) and
       [y for y, _s in ys] == [y1, y2, y12] and [s for _y, s in ys] == [True, False, False],
       "the units under the rule: series-day weights, exact means")
    ok(units["no_tick"][S0] == (2, 1, Fr(2, 3), (Fr(11, 100) + Fr(12, 100)) / 2) and
       units["no_tick"][S0 + DAY][3] == Fr(18, 100) and
       units["q5"][S0] == (2, 1, Fr(2, 3), (Fr(99, 1000) + y2) / 2) and units["q5"][S0 + DAY][0] == 0 and
       units["q20"][S0][3] == (Fr(99, 1000) + y2) / 2 and units["q50"][S0] == (1, 1, Fr(1, 3), y2),
       "the barred variants: no tick, behind 5, 20 and 50 shares")
    seen = []
    ff = frame_fields
    globals()["frame_fields"] = lambda path, ids: (seen.append(set(ids)), ff(path, ids))[1]
    try:
        day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    finally:
        globals()["frame_fields"] = ff
    ok(seen == [{cid_of(1), cid_of(2), cid_of(12)}], "labels and ticks read for the members alone, once")
    # the units and the reading
    by = {d: (10 if i % 2 else 9, 1, Fr(1), Fr(3, 100) + Fr(i, 1000)) for i, d in enumerate(DAYS)}
    ok(unit_days(by, DAYS) == [d for i, d in enumerate(DAYS) if i % 2] and len(unit_days(by, DAYS)) == 27,
       "a day of nine members is not a unit, of ten is")
    try:
        reading_of(by, DAYS)
        ok(False, "27 units read")
    except AssertionError as exc:
        ok("27 units, below 30" in str(exc), "fewer than 30 units BLOCKED")
    by30 = {d: (10 if i < 30 else 3, 1, Fr(1), Fr(3, 100) + Fr(i, 1000)) for i, d in enumerate(DAYS)}
    r, ud, mm, s2, df = reading_of(by30, DAYS)
    ok(r == "EARN" and len(ud) == 30 and df == 29 and mm == Fr(3, 100) + Fr(29, 2000) and
       t74.t_text(mm, s2, 30) == "27.686610", "thirty units, 29 degrees of freedom, EARN")
    by55 = {d: (12, 1, Fr(1), Fr((-1) ** i * 5, 100)) for i, d in enumerate(DAYS)}
    ok(reading_of(by55, DAYS)[0] == "UNDECIDABLE" and reading_of(by55, DAYS)[4] == 54 and
       reading_of({d: (12, 1, Fr(1), Fr(-3, 100) + Fr(i, 10000)) for i, d in enumerate(DAYS)}, DAYS)[0] == "NO EARN",
       "fifty-five units, 54 degrees of freedom; UNDECIDABLE and NO EARN")
    near = {d: (12, 1, Fr(1), Fr(45, 10000) if i % 2 == 0 else Fr(-35, 10000)) for i, d in enumerate(DAYS)}
    ok(reading_of(near, DAYS)[0] == "NO EARN" and reading_of(near, DAYS)[2] == Fr(63, 110000) and
       t74.look_reading([near[d][3] for d in DAYS], T_CRIT[54], Fr(0))[0] == "UNDECIDABLE",
       "NO EARN rejects a mean of a cent or more, not of 0: a mean above 0 below a cent")
    ok(census_line({"day": 1, "key": "k", "id": "i", "reason": None, "group_rows": 3, "sub_cent": True,
                    "fills": [[7, "A", "22/25", "3/1"], [6, "B", "9/10", "5/2"]]}) ==
       b"1|k|i|member|3|1|2|7:A:22/25:3/1,6:B:9/10:5/2\n" and
       census_line({"day": 1, "key": "k", "id": "i", "reason": "no_trade", "group_rows": 3, "sub_cent": False,
                    "fills": []}) == b"1|k|i|no_trade|3|0|0|\n", "the census digest's line, field by field")
    ok(agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}})[0] == len(REH_FIGURES) and
       agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": dict({k: 1 for k in REH_FIGURES}, sub_cent=2)})[0] ==
       len(REH_FIGURES) - 1, "the agreement finds a figure apart")
    plan = release_plan()
    ok(len(plan) == 9 and len({p[0] for p in plan}) == 9 and all(p[0].startswith("tz75-") for p in plan) and
       all(k0._under(p[1], WORK) for p in plan), "the Release's nine assets")
    ok(k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoTZ/TZ-74-pm0-maker.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoTZ/TZ-75-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-75-pm1-weather.md", "CryptoReports/TZ-75-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 11 and FRAME_REASONS[-4:] == ("domain", "weather", "created", "tick") and
       CENSUS_REASONS == ("fee", "no_trade") and QS == (5, 20, 50), "the rehearsal's figures and the reasons")
    shutil.rmtree(ST_ROOT)
    for p in (root + "-rf.gz", root + "-rc.gz"):
        ok(not os.path.exists(p), "the self-test's tree removed: %s" % p)
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))


# ---- main ---------------------------------------------------------------------------------------------------------


def main(argv):
    if not argv:
        sys.exit("usage: %s MODE [ARG...]" % PYFILE)
    mode, rest = argv[0], argv[1:]
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode in MODES, "unknown mode %r" % (argv,)
    MODE[0] = mode
    t74.MODE[0] = mode
    k0.MODE[0] = t74.K0_MODE[mode]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "selftest": mode_selftest,
             "still": k0.mode_still, "probe": t74.mode_probe, "rehearse": mode_rehearse, "agree": mode_agree,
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
        out("opens, requests and processes refused: %d" % (len(REFUSED) + len(t74.REFUSED) + len(k0.REFUSED)))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (GuardError, t74.GuardError, k0.GuardError) as exc:
        sys.stderr.write("tz75: %s\n" % exc)
        sys.exit(1)
```

## Appendix B — `tz75-reference.py`, the Architect's reference, byte for byte

```python file=tz75-reference.py
#!/usr/bin/env python3
"""TZ-75 Appendix B - the Architect's reference for G-REHEARSAL. It reads the rehearsal's kept replies - the listing of
2026-11-28 and the census's fills - and computes PM1's figures of that day from them alone, written apart from the
instrument, from TZ-74's file and from TZ-56a's, sharing no code with any: the frame's rows, series-days, other
markets by reason and pages; the census's requests, reasons, members, members whose window traded below a cent and
label-free SHA-256; the members' weight and the day's mean money a share under PM1's rule. It writes REH/reference.json,
the same keys as the instrument's figures and the kept-reply files' SHA-256. Standard library alone; no request, no
process; it writes that one file and nothing else.

    tz75-reference.py REH      REH the rehearsal's directory, /root/tz75-work/rehearsal

Written for CryptoTZ/TZ-75-pm1-weather.md, its section 4.1. The TZ is the specification.
"""

import calendar
import decimal
import gzip
import hashlib
import json
import os
import sys
import time
from fractions import Fraction

DAY0 = 1795824000                   # 2026-11-28 00:00:00 UTC
CLOSED_BY = DAY0 + 86400 + 129600   # 2026-11-30 12:00:00 UTC
CREATED_MIN = 1788307200            # 2026-09-02 00:00:00 UTC
MARGIN = 3600
HOLD = 86400
LO, HI = Fraction(4, 5), Fraction(19, 20)
OUT_PREFIXES = ("crypto", "sports", "finance")
WEATHER = "weather_fees"
TICKS = (Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000), Fraction(1, 10000))
PILOT = "polyv2"
NAMED = ("kim-jong-un-visits-china-by-december-31-2026", "p-vs-bqp-proven-equal-by-end-of-2027",
         "will-bitcoin-dip-to-40k-in-december-2026",
         "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026")
TRADES = "https://data-api.polymarket.com/v2/trades?"
LISTING = "https://gamma-api.polymarket.com/markets/keyset?"
FILES = ("raw-frame-polymarket.jsonl.gz", "raw-frame-polymarket.jsonl.gz.idx", "raw-census-polymarket.jsonl.gz",
         "raw-census-polymarket.jsonl.gz.idx")
OUT = [None]


def guard(event, args):
    if event in ("socket.connect", "socket.getaddrinfo", "urllib.Request", "subprocess.Popen", "os.system",
                 "os.exec", "os.posix_spawn"):
        raise RuntimeError("reference: %s refused" % event)
    if event == "open" and args and isinstance(args[0], str):
        mode, flags = (args[1] if len(args) > 1 else "r"), (args[2] if len(args) > 2 else 0)
        writing = (isinstance(mode, str) and any(c in mode for c in "wax+")) or (
            isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC))
        if writing and os.path.abspath(args[0]) not in (OUT[0], OUT[0] + ".tmp"):
            raise RuntimeError("reference: a write to %s refused" % args[0])


def micros(s):
    """An instant as gamma or the Data API writes it - 2026-11-28T12:00:00Z, 2026-11-28 12:00:00.25+00 - in integer
    microseconds UTC."""
    t = s.strip().replace("T", " ")
    for suffix in ("Z", "+00:00:00", "+00:00", "+00"):
        if t.endswith(suffix):
            t = t[:-len(suffix)]
            break
    whole, _, frac = t.partition(".")
    assert frac == "" or (frac.isdigit() and len(frac) <= 9), s
    sec = calendar.timegm(time.strptime(whole, "%Y-%m-%d %H:%M:%S"))
    return sec * 1000000 + int((frac + "000000")[:6])


def kept(path):
    """The kept replies of one file in order, one at a time - each a gzip member whose end its index names, each body
    asserted whole by its own SHA-256 and place."""
    with open(path + ".idx", encoding="ascii") as fh:
        ends = [int(x) for x in fh.read().split()]
    assert ends and ends[-1] == os.path.getsize(path), "%s: its index ends at %s" % (path, ends[-1:])
    with open(path, "rb") as fh:
        start = 0
        for i, end in enumerate(ends):
            rec = json.loads(gzip.decompress(fh.read(end - start)).decode("ascii"))
            body = rec["body"].encode("utf-8")
            assert rec["i"] == i and rec["bytes"] == len(body) and hashlib.sha256(body).hexdigest() == rec["sha256"], i
            yield rec["url"], json.loads(body.decode("utf-8"), parse_float=decimal.Decimal)
            start = end


def as_list(v):
    if isinstance(v, list):
        return v
    if isinstance(v, str) and v:
        got = json.loads(v)
        return got if isinstance(got, list) else []
    return []


def fee_rate(m):
    """The taker fee coefficient a market's own document states, or None where it states another schedule."""
    if m.get("feesEnabled") is False:
        return Fraction(0)
    fs = m.get("feeSchedule")
    if m.get("feesEnabled") is True and isinstance(fs, dict) and fs.get("exponent") == 1 and \
            fs.get("takerOnly") is True:
        r = fs.get("rate")
        if isinstance(r, (int, decimal.Decimal)) and not isinstance(r, bool) and 0 <= Fraction(r) <= Fraction(7, 50):
            return Fraction(r)
    return None


def named_pilot(m):
    ev = m.get("events") or []
    names = [m.get("slug")]
    if ev and isinstance(ev[0], dict):
        names.append(ev[0].get("slug"))
        ser = ev[0].get("series") or []
        if ser and isinstance(ser[0], dict):
            names.append(ser[0].get("slug"))
    return any(isinstance(n, str) and n.startswith(PILOT) for n in names)


def tick_of(v):
    if isinstance(v, bool) or not isinstance(v, (int, decimal.Decimal, str)):
        return None
    try:
        t = Fraction(v)
    except (ValueError, ZeroDivisionError):
        return None
    return t if t in TICKS else None


def classify(m):
    """(row, None) or (None, reason): late, version, pilot, named, outside, shape, result, close, event, domain,
    weather, created, tick - the first that holds."""
    ct = m.get("closedTime")
    if isinstance(ct, str) and ct and micros(ct) > CLOSED_BY * 1000000:
        return None, "late"
    if m.get("version") not in ("v1", "v2"):
        return None, "version"
    if named_pilot(m):
        return None, "pilot"
    if m.get("slug") in NAMED:
        return None, "named"
    end = m.get("endDate")
    if not (isinstance(end, str) and end) or not (DAY0 * 1000000 <= micros(end) < (DAY0 + 86400) * 1000000):
        return None, "outside"
    outcomes, tokens = as_list(m.get("outcomes")), as_list(m.get("clobTokenIds"))
    if len(outcomes) != 2 or len(tokens) != 2:
        return None, "shape"
    prices = as_list(m.get("outcomePrices"))
    if prices not in (["1", "0"], ["0", "1"]):
        return None, "result"
    if not ct:
        return None, "close"
    ev = m.get("events") or []
    if not ev or not isinstance(ev[0], dict):
        return None, "event"
    ser = ev[0].get("series") or []
    if ser and isinstance(ser[0], dict) and ser[0].get("slug"):
        key = "series:" + ser[0]["slug"]
    else:
        key = "event:" + str(ev[0].get("slug") or ev[0].get("id"))
    fee = m.get("feeType")
    if fee is not None and fee.startswith(OUT_PREFIXES):
        return None, "domain"
    if fee != WEATHER:
        return None, "weather"
    created = m.get("createdAt")
    if not (isinstance(created, str) and created) or micros(created) < CREATED_MIN * 1000000:
        return None, "created"
    tick = tick_of(m.get("orderPriceMinTickSize"))
    if tick is None:
        return None, "tick"
    return {"day": DAY0, "key": key, "id": m["conditionId"], "end": micros(end), "a_won": prices[0] == "1",
            "tokens": [str(tokens[0]), str(tokens[1])], "rate": fee_rate(m), "tick": tick}, None


def ftext(x):
    return "%d/%d" % (x.numerator, x.denominator)


def main(argv):
    assert len(argv) == 1, "usage: tz75-reference.py REH"
    reh = os.path.abspath(argv[0])
    OUT[0] = os.path.join(reh, "reference.json")
    sys.addaudithook(guard)
    # the frame: every market of the listing, classified at its first listing; the rows sorted by day, key and id
    seen, rows, reasons, pages = set(), [], {}, 0
    for url, doc in kept(os.path.join(reh, FILES[0])):
        pages += 1
        assert url.startswith(LISTING), url
        for m in doc["markets"]:
            mid = m["conditionId"]
            end = m.get("endDate")
            if isinstance(end, str) and end:
                assert (DAY0 - MARGIN - 1) * 1000000 <= micros(end) <= (DAY0 + 86400 + MARGIN + 1) * 1000000, mid
            if mid in seen:
                continue
            seen.add(mid)
            row, why = classify(m)
            if row is None:
                reasons[why] = reasons.get(why, 0) + 1
            else:
                rows.append(row)
    rows.sort(key=lambda r: (r["day"], r["key"], r["id"]))
    group = {}
    for r in rows:
        group[(r["day"], r["key"])] = group.get((r["day"], r["key"]), 0) + 1
    # the census: each reply's fills, read one reply at a time into the record of the row whose condition it names;
    # the rows asked, in the frame's order, those with a fee rate. A band fill is kept as [timestamp, the maker's
    # side, its price, the taker's size], in reply order; a fill of the window at a price that is not a whole cent
    # marks the row
    want = [r for r in rows if r["rate"] is not None]
    fills, below, order, last, requests = {}, {}, [], {}, 0
    for url, doc in kept(os.path.join(reh, FILES[2])):
        requests += 1
        assert url.startswith(TRADES), url
        qs = dict(kv.split("=", 1) for kv in url[len(TRADES):].split("&"))
        assert qs["taker_only"] == "true" and qs["limit"] == "1000", url
        cid = qs["condition"]
        if not order or order[-1] != cid:
            assert cid not in fills and len(order) < len(want) and want[len(order)]["id"] == cid, \
                "the requests are not the rows' in order at %s" % cid
            order.append(cid)
            fills[cid], below[cid] = [], False
        r = want[len(order) - 1]
        for x in doc["data"]:
            ts = int(x["timestamp"])
            assert last.get(cid) is None or ts <= last[cid], "fills not newest first"
            last[cid] = ts
            assert x["condition_id"] == cid and x["outcome_index"] in (0, 1) and \
                str(x["token_id"]) == r["tokens"][x["outcome_index"]], cid
            if not (r["end"] - HOLD * 1000000 <= ts * 1000000 < r["end"]):
                continue
            pr = Fraction(x["price"])
            assert 0 < pr < 1
            if (pr * 100).denominator != 1:
                below[cid] = True
            if x["side"] == "BUY":
                maker_a, mp = x["outcome_index"] == 1, 1 - pr
            else:
                assert x["side"] == "SELL", x["side"]
                maker_a, mp = x["outcome_index"] == 0, pr
            if not (LO <= mp < HI):
                continue
            size = Fraction(x["size"])
            assert size > 0
            fills[cid].append((ts, "A" if maker_a else "B", mp, size))
    assert order == [r["id"] for r in want], "the rows with a fee rate are not each asked"
    digest, census = hashlib.sha256(), {"None": 0, "fee": 0, "no_trade": 0}
    weight, weighted, sub_cent = Fraction(0), Fraction(0), 0
    for r in rows:
        f, b = fills.get(r["id"], []), below.get(r["id"], False)
        reason = "fee" if r["rate"] is None else (None if f else "no_trade")
        census[str(reason)] += 1
        g = group[(r["day"], r["key"])]
        digest.update(("%d|%s|%s|%s|%d|%d|%d|%s\n" % (
            r["day"], r["key"], r["id"], reason or "member", g, 1 if b else 0, len(f),
            ",".join("%d:%s:%s:%s" % (ts, side, ftext(p), ftext(s)) for ts, side, p, s in f))).encode())
        if reason is None:
            sub_cent += b
            # the first: the earliest second, and in it the last in reply order
            first = None
            for k, x in enumerate(f):
                if first is None or x[0] <= f[first][0]:
                    first = k
            ts, side, p, _s = f[first]
            tick = r["tick"] if b else max(r["tick"], Fraction(1, 100))
            y = (1 if (side == "A") == r["a_won"] else 0) - (p + tick)
            weight += Fraction(1, g)
            weighted += Fraction(1, g) * y
    assert census["None"] > 0, "no member"
    figures = {"rows": len(rows), "keys": len(group), "reasons": dict(sorted(reasons.items())), "pages": pages,
               "requests": requests, "census_reasons": {k: v for k, v in sorted(census.items()) if v},
               "members": census["None"], "sub_cent": sub_cent, "digest": digest.hexdigest(),
               "weight": ftext(weight), "day_mean": ftext(weighted / weight)}
    files = {}
    for name in FILES:
        h = hashlib.sha256()
        with open(os.path.join(reh, name), "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        files[name] = h.hexdigest()
    data = json.dumps({"figures": figures, "files": files}, sort_keys=True, indent=1).encode("utf-8") + b"\n"
    if os.path.exists(OUT[0]):
        with open(OUT[0], "rb") as fh:
            assert fh.read() == data, "reference.json differs from the first run"
        print("reference: unchanged %s sha256 %s" % (OUT[0], hashlib.sha256(data).hexdigest()))
    else:
        with open(OUT[0] + ".tmp", "wb") as fh:
            fh.write(data)
        os.replace(OUT[0] + ".tmp", OUT[0])
        print("reference: wrote %s sha256 %s" % (OUT[0], hashlib.sha256(data).hexdigest()))
    for k in sorted(figures):
        print("reference %-15s %s" % (k, figures[k]))


if __name__ == "__main__":
    main(sys.argv[1:])
```
