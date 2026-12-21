# TZ-78 — GF0's gate: does buying the side an informed order bought in Kalshi's fifty state gas markets, at the displayed ask no higher than the price that order paid, earn after the taker's fee, held to settlement, by days, on seven days no one has read?

**Canonical filename:** `TZ-78-gf0-gas-follow.md`. The committed file takes this name and no other.

**Written 2026-12-21.**

**Executor model: Claude Opus 5.5.** Reads of a venue over the network, a gate's arithmetic, a reference's agreement
on kept replies, and the first label read of a set no one has read.

**Required System Map revision:** `2026-12-21-a`, which ships with this TZ. **Pull request #75 is merged before its
upload** — the revision's table carries KM1's fourth version and TZ-77's instrument at the hashes that merge brings
(map §0; CANON hard rule 17).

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
notes on `research/tz56-k0-favourite.py`, `research/tz74-pm0-maker.py` and `research/tz77-km1-v4.py`; §1; §3, the code
table's rows of `research/tz56-k0-favourite.py` and `research/tz74-pm0-maker.py`, the units and the trees; §4's rows of
K0 and KM0; §5, its phase table and "What has been read"; §6, the rows `host`, `host identity, for TZ host gates`,
`language`, `git remote`, `egress`, `disk`, `disk floors and caps, as each code reads them`, `headroom — measured on
total free space, and conditional`, `Kalshi's public API — read by the Architect, 2026-11-22 and 2026-11-27, from his
session`, `Kalshi's public API for GF0 — measured by the Architect, 2026-12-20 and 2026-12-21`, `Kalshi's candlesticks
and the listing's quotes — measured by the Architect, 2026-11-30`, `process supervision`, `memory`, `sandbox limit —
network`, `GitHub Releases — the archives' destination`, `sandbox limit — destructive actions` and `harness —
background output`; §7 items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132, 137, 138, 144, 150, 151, 156,
167, 174, 177, 202, 204, 221, 228, 256, 257, 261, 265, 266 and 267; §9, rows O7, O9 and O18.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. It reads nothing
of any capture but §0.3's and §3.13's counts (§2 item 2).

**When:** at any time from **2026-12-21 00:00:00 UTC**, epoch `1797811200`, which `frame` and `census` assert passed —
every market of the seven days closed by then. From §3.1 on, about thirty to sixty minutes of wall clock, almost all of
it the venue's replies (§6).

**What this TZ is.** Map §9 row O18, its first step, and map §7 item 267, which fixed GF's rule and this gate before any
of the seven days was read. **Kalshi's fifty daily state gas markets are quoted by a naive maker, and informed takers
take from it** — about `1,200` USD a day in December, `12` to `14` cents a contract after the fee, above 0 on 10 of the
11 days from 2026-12-02 (item 267). **Explored on 2026-11-15 to 2026-12-13, a follower who waited for the ask to come
back to the price an informed order paid kept about `7` cents a fill after the fee — `9` by its days' means — 23 of
24 days above 0** — and the
rest of Kalshi pays nothing so simple (item 266). This TZ gates that rule: **on the markets of the fifty series
`KXAAAGASCD<state>` whose events are dated 2026-12-14 to 2026-12-20, every taker order of at least `10` contracts at an
average price `p` in `[0.03, 0.97]` on its side is a signal; from the first whole minute at least `120` s after it to
`1,800` s after it — or the side's next signal, or the market's close, whichever is first — the quote standing at each
whole minute's end is read, and the first whose ask on that side lies in `[0.50, 0.95]` and is at most `p` is the
side's one fill; its money a contract `1{the side won} − a − 0.07 a (1 − a)`.** Every market is read — a census, no
draw — each day with at least five fills one unit, its fills' mean; the units read once by a one-sided t at `1/400`:
**EARN, NO EARN or UNDECIDABLE**. The kept replies, the request function, the fingerprint, the units' checks and the
Release are TZ-56a's committed instrument, `research/tz56-k0-favourite.py`, loaded by its SHA-256; this file writes
the gas frame, the census of each market's orders and quotes, the rule, the units and the reading. **Its rehearsal
frames and censuses 2026-12-13, read already, and its eleven figures must equal those of the Architect's reference,
written apart (Appendix B), on the same kept replies, before any request of the seven days.** Its inputs leave in the
Release **`tz-78-gf0-inputs`** (CANON hard rule 16). **An EARN opens the robot's TZ, GF1; a NO EARN builds no robot; an
UNDECIDABLE a second look** (§1, the decisions). Public data alone, no money, no key, no new server; no unit and no
other host is touched.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz78-work /root/tz78-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz78-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument and the reference, staged beside the file the instrument loads

Extract Appendix A and Appendix B from this TZ as the primary checkout carries it after contract §1's pull, and copy
TZ-56a's committed instrument from the same checkout beside the instrument, with this script, verbatim, its one
argument the destination:

```
/root/tz04a-env/venv/bin/python -B - /root/tz78-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-78-gf0-gas-follow.md"
COPIED = ("research/tz56-k0-favourite.py",)
DEST = sys.argv[1]
WANT = {
    "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
    "tz78-reference.py": "e4699069bf8f57363415890d5297bdc476ee874d504a82703e82eb240b2e56e6",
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
assert sorted(found) == ["research/tz78-gf0-gas-follow.py", "tz78-reference.py"], sorted(found)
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
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `tz78-reference.py` | 177 | 8,061 | `e4699069bf8f57363415890d5297bdc476ee874d504a82703e82eb240b2e56e6` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` alone, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz78-work/stage/research/tz78-gf0-gas-follow.py`, run from `/root/tz78-work`
— every mode asserts that its current directory is the work tree (`main`). It needs the standard library alone, and
`research/tz56-k0-favourite.py` beside it, which it executes from the bytes whose SHA-256 it asserts (`load_k0`): **a
file at any other hash is BLOCKED before any mode runs.** The reference is not a repository file: it is staged, run
once by §3.5, and kept by §9 in the forensic store.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
pointed at this TZ's revision and row counts, and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in
the primary checkout `/root/btc-5m-twap`: revision `2026-12-21-a`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived
as the first 12 hex characters of their files' SHA-256; the table's **101** rows each printed in lines, bytes and SHA-256
— **98** `frozen` rows asserted equal to the map, `engine/km1-bot.py` at `184eb36e…` and `research/tz77-km1-v4.py` at
`16bcd40c…` among them, **2** `tracked`, **1** `reported`; and the map's own lines, bytes and SHA-256. It prints
`FINGERPRINT PASS` or stops at the first mismatch, which is BLOCKED — **a `frozen` row of `engine/km1-bot.py` at
`83ad1562…` says pull request #75 was not merged before this upload, and is BLOCKED there.**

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
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 157499106 ] && break; done >> /root/tz78-work/logs/03-host-gate.log
```

- **Disk gate** — `avail` at least `5,661,691,000` bytes (§0.4).

Any of these six failing is BLOCKED. **The rest is printed and carries no threshold:** the five units — §3.3 records
them for G-STILL; `telemetry-watch`'s state, on which map §6's headroom is conditional; the recorder's, the reward
book's and the forensic store beside `df`, and **free space over the floor** — `avail` − `4,361,691,000`; the
worktrees; and the listing of the directory that holds the session's own, whose UUID directories `I scratch` names live
or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`157,499,106`** bytes (`MEM_FLOOR`): TZ-56a's floor, twice its `PEAK_BOUND`,
`65,679,360`, at the host's ratio TZ-37 measured, `1.199` — `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, an identity the
self-test asserts (map §6 memory; §7 items 137 and 156). **Every mode of this file peaked below that bound in the
Architect's runs under Python 3.12.3 on 2026-12-21** (§1, the path): `selftest` `44,355,584`, `fingerprint`
`36,450,304`, `number` `34,406,400`, `still` `34,693,120`, `scratch` `34,349,056`, `probe` `36,253,696`, **`rehearse`
`40,947,712`** — 2026-12-13 framed and censused live — `agree` `34,627,584`, `frame` `36,691,968` and `census`
`44,548,096` at two days' size, `recensus` `43,159,552`, `score` `43,053,056`, `pack` `34,971,648` and `reclaim`
`36,450,304`; **the reference** read the same day's replies in seconds; at seven days' size the census holds one day's
rows and quotes at a time, its file written a line at a time. Every mode that reads the
venue re-reads `MemAvailable` at its start, again every `60` s below the floor, five reads at most, the last deciding
(TZ-56a's `floor_check`); glibc's mmap threshold and arena count are TZ-56a's, set when its file is loaded
(`MALLOC_TUNED`).

**Disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while the instrument writes (`DISK_FLOOR`,
read by TZ-56a's `disk_check` after every 200 replies a source serves) and at least **`5,661,691,000`** at the start of
every mode that reads the venue (`DISK_GATE`). **The floor:** TZ-74's and TZ-75's — the host's `2,000,000,000`, kept as
the reserve of the units still running and the host's other tenants, and one day of the fastest drain map §6 records on
this host, `2,361,691,000` bytes: `4,361,691,000`. **The gate:** the floor and this run's bound, `1,300,000,000` —
`5,661,691,000`, TZ-56a's own difference, an identity the self-test asserts. **Its tree, about `60,000,000` bytes at
most** [modelled from the Architect's runs, §1]: the test copy's nine assets — two days and the rehearsal's —
`1,510,943` bytes; the seven days', about `10,000,000` at most at that rate; the frames, censuses and their gzipped copies, a few MB; the worktree's checkout, about
`29,000,000`; the logs; §9's forensic copies. TZ-77's run read `8,190,000,000` bytes free on 2026-12-20 (its report).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (TZ-56a's `mode_number` under this TZ's number): **NUMBER** — `CryptoTZ/` on
`origin/main` holds `CryptoTZ/TZ-78-gf0-gas-follow.md` and no other file whose name begins with `TZ-78-`, and
`CryptoReports/` none (CANON hard rule 2); `FAIL` is BLOCKED. Then `git -C /root/btc-5m-twap ls-remote origin`, into
`logs/05-refs.log`, printed as counts by prefix and every line that differs from map §1's read (map §7 item 177).
**BLOCKED** where `refs/heads/tz-78-gf0-gas-follow` or `refs/tags/tz-78-gf0-inputs` already exists, or `main` does not
carry revision `2026-12-21-a`.

---

## 1. Why this TZ exists

Function names here are Appendix A's, or TZ-56a's where written `k0.`.

**The question** — map §9 row O18 and map §7 item 267: on Kalshi's state gas markets of the events dated 2026-12-14 to
2026-12-20, does a taker who follows an informed order — buying its side once the displayed ask comes back to the price
that order paid, within half an hour — earn after the taker's fee, held to settlement, **day by day**? **Why it is
asked.** KM1's rule does not earn and KM0's figure was a bias of averaging (map §7 items 265 and 266); the one place
where Kalshi's public data showed a large, steady transfer is these markets — a naive maker quoting 25-contract lots
about 20 cents wide, and informed takers keeping `12` to `14` cents a contract from it after the fee, about `1,200` USD
a day in December. Following those takers needs no outside data and no speed: the maker puts the same price back.
**This TZ is the gate of that rule, on days no one has read.**

**The markets** (map §7 item 267; §6, Kalshi's public API for GF0). Fifty series `KXAAAGASCD<state>` — the states of
`STATES`, AK to WY, no DC — each an event a day, `KXAAAGASCD<state>-<YYMMMDD>`, five binary markets an event: `LD`,
`SD`, `MC`, `SI` and `LI`, the change of AAA's average regular gasoline price for the state from the previous calendar
day in five bins; opened at 13:00 UTC the day before, closed when AAA publishes, settled on its first published price,
fee type `quadratic`.

**The rule — fixed by item 267 before any of the seven days was read.**

- **The frame** (`series_url`, `gas_class`, `build_frame`): for each of the fifty series, Kalshi's `GET /markets` with
  `series_ticker`, `status=settled`, `min_close_ts` `1797206400` and `max_close_ts` `1797897600` — markets closed in
  2026-12-14 00:00:00 to 2026-12-22 00:00:00 UTC — `limit=1000`, page by page on its `cursor`. A market is a row where
  its ticker is the series', its event dated one of the seven days by its ticker's tag — else `outside`; its bin one of
  the five and its event the ticker's — else `shape`; binary — else `type`; finalized — else `status`; resolved `yes` or
  `no` — else `result`; traded — else `volume`. **Each day holds its 250 markets or none:** Kalshi lists a day's markets
  once settled, all of them; a day of another count, a ticker listed twice, or a market closed outside the window asked
  is BLOCKED. The frame is written sorted by day and ticker, each row its day, ticker, event, state, bin, opening, close,
  label and volume.
- **The census** (`market_trades`, `orders_of`, `day_quotes`, `follow`, `census`): day by day, each row's every trade —
  Kalshi's `GET /markets/trades` with `ticker` and `limit=1000`, page by page on its `cursor` — **summed into taker
  orders: the trades of one instant and one taker side, block trades out, each an order of `n` contracts at the average
  price `p` on its side**, exact; a trade of another market, a trade listed twice, a side other than `yes` or `no`,
  prices that do not sum to a dollar, or a trade of no contracts is a failed assert. Then the day's quotes: `GET
  /markets/candlesticks` with `market_tickers` of at most `100` of the day's rows, sorted, `period_interval=1` and
  `include_latest_before_start=true`, spans of at most `5,940` s from the day's first opening to its last close; a
  candle repeated across two spans must agree. **A quote** is a candle's `yes_bid` and `yes_ask` `close_dollars`; a
  candle missing either is no quote. One line a row — its trades, block trades, orders, signals, every order, every
  candle, the rule's fills and pages — in the frame's order; **no label is read by the census.**
- **A signal:** a taker order of at least `10` contracts at `p` in `[0.03, 0.97]`.
- **A fill** (`follow`): for each side of a market, its signals in time order; for each, the whole minutes from the
  first at least `120` s after it to the earliest of `1,800` s after it, the side's next signal and the market's close,
  each inclusive; at each, **the quote standing — the last whose minute ended at or before it**; the first whose ask on
  that side — the yes ask for `yes`, one less the yes bid for `no` — lies in **`[0.50, 0.95]` and is at most `p`** fills
  the side at that ask. **A side fills once a market.** Held to settlement.
- **Its money**, a contract: `y = 1{the side won} − a − 0.07 a (1 − a)` (`money`) — Kalshi's taker fee on a
  `quadratic` series, unrounded: Kalshi rounds a fill's fee up to a hundredth of a cent (map §6, Kalshi's Trade API for
  K2 — TZ-59b's prove), under a hundredth of a cent a contract at one contract a fill.

**A day's unit.** Its fills' mean money, each fill alike. **A day with fewer than `5` fills is not a unit; fewer than
`5` units is UNDECIDABLE, the test not made.** Exact rationals throughout. **A label is read only by `rehearse` and the
reference, of 2026-12-13, read already, and by `score`** (§2 item 8).

**The test — one look, over the units' means** (`reading_of`, `look_reading`, `T_CRIT`). With `N` units, `5` to `7`,
`m` the mean of their means and `s²` their variance about it, `N − 1` in its denominator:

- **EARN** where the t against 0, `m √N / s`, reaches the one-sided critical t at **`1/400`** with `N − 1` degrees of
  freedom — `5.5975683670754589883` at 5 units, `4.7733406048555220518` at 6, `4.3168271036333728997` at 7;
- **NO EARN** where not, and the t against `δ = 1` cent a contract, `(m − δ) √N / s`, falls to the critical t's
  negative;
- **UNDECIDABLE** otherwise. EARN first where both. Every comparison exact: t reaches `c` where `m > 0` and
  `m² N ≥ c² s²` — TZ-74's `look_reading`, written again here character for character because TZ-74's file, loaded,
  would refuse Kalshi's host; the self-test asserts it, `t_tail` and `t_text` equal to that file's text.

**False-reading probability: at most `1/400` an answer**, as normal, independent day means give it — stated, not
measured: in sample the day means of December were all above 0 and of November all but one. The critical t's are
mpmath 1.4.1's at 50 digits, each rounded up at its twentieth significant digit so that its tail is at most `1/400`,
and the self-test checks each tail by TZ-74's `t_tail`.

**Power, before any label — deciding nothing after one** (CANON PART II; map §7 item 60). At December's in-sample unit
means — `+12.42` cents, spread `4.96` — **EARN `0.94` at 7 units, `0.82` at 6, `0.58` at 5; at both months' — `+8.91`,
spread `7.02` — `0.32`, `0.21` and `0.13`; NO EARN at a true `−1` cent about `0.01`** [modelled: the noncentral t]. An
UNDECIDABLE is likely where December's maker has gone; the census prints the fills by day.

**The explorations, before this TZ — each in sample, deciding nothing** (CANON PART VI). Item 266: KM0's figure a bias,
nothing simple paying on Kalshi; item 267: the gas markets, the takers' money, the rule framed on 2026-11-15 to
2026-12-13 — December `274` fills, `+12.97` cents a fill, unit means `+12.42`, t `7.9`, 10 of 10 units above 0;
November `694`, `+4.96`, `+6.40`, t `3.3`, 13 of 14. Their days are outside this set.

**The path, proved by the Architect on 2026-12-21**, under Python 3.12.3, his session reaching the venue, against `main`
at `9b1e64f` with pull request #75's two files and this revision's map on it. **`fingerprint` — `FINGERPRINT PASS:
revision 2026-12-21-a; anchors 6 of 6, 4 re-derived; rows 101: frozen 98 of 98 equal, tracked 2, reported 1`;
`selftest` — `67 of 67`, then `45 of 45`; `probe` — `4 of 4`; `rehearse` — 2026-12-13 framed
from `50` pages, `246` rows, `4` markets `volume`, the day's `250`; censused with `282` requests, `906` trades, `0`
block trades, `702` orders, `255` signals, `15` fills, all `15` won, the day's mean `13729/78125` a contract, its
label-free SHA-256 `58f591eb…`, in `124` s; the reference written apart, on the same kept replies, its eleven figures
equal: `G-REHEARSAL PASS: 11 of 11`** — the same eleven figures in the Architect's two runs, and the exploration's own
reading of that day the same, `15` fills, `+0.1757312`. **Then, on a test copy
of this file that changed only its days — 2026-12-11 and 2026-12-12, both read already — `MIN_UNITS`, to `2`, and
`T_CRIT`, given a row for one degree of freedom:** `frame` — `435` rows, both days `250`, `G-FRAME PASS`; `census` —
`510` requests in `173` s, `24` and `22` fills, `G-CENSUS PASS`; `recensus` — `DETERMINISM PASS: 2 of 2`; then, the test
copy committed and pushed to a stood-in `origin` as §3.1 commits this file, `score` twice the same bytes — the two days'
means equal to the exploration's own, `24` fills at `+0.176396` and `22` at `+0.116187` — and `pack` twice the same
bytes, nine assets. The venue answered the Architect's address at about `0.3` s a request, `429` to `2` to `9` % of its requests at its
pace, each answered again by TZ-56a's `Net`.

**What a reading is, and is not.** EARN says that on the seven days a taker following the informed orders by this rule
would have bought at prices that earned after the fee, day by day, beyond what the days' spread explains. **It is not
our orders' own fills:** the size a quote shows is not read — one contract a fill is assumed; our order can meet a
quote another follower took first, or the maker can change its quoting on any day. **So an EARN opens the live step,
which measures our own fills, and opens nothing else.** `score` prints, barred, the rule's money with a `600` s and a
`3,600` s wait, with orders of `25`, with every ask from `0.05` and with asks to `0.90`, each over its own units — so
that the verdict sees the rule's neighbours.

**The decisions, fixed now, before any of the seven days is read** (map §7 item 267): **EARN** — GF1, the robot's TZ:
the rule live on the Kalshi host from the main account, subaccount `0`, through K2's key and K2's Telegram bot, so that
the Boss sees its trades in Kalshi's app; one contract a fill at its start; its money and loss limit the Boss's, stated
then; held to settlement; its own reading at `1/400`; **NO EARN** — no robot on this edge; **UNDECIDABLE** — a second
look over the events of 2026-12-22 to 2026-12-28, its TZ written then, at `1/400` again — from 2026-12-22, because this
TZ's listings reach 2026-12-21's settled markets. **KM1 runs on whatever this reads.**

**The venue** (map §6, Kalshi's public API). Every request is anonymous; `api.elections.kalshi.com` answers the capture
host (map §6, egress; TZ-56's, TZ-56a's and TZ-62's runs). A settled market's document carries its result; its trades
and candles are the live endpoints' for markets settled after the venue's historical cutoff — `2026-10-27T00:00:00Z`
for markets and trades in the Architect's `probe` of 2026-12-21, which the run's `probe` prints again (map §6, Kalshi's
public API for GF0). The candlesticks
endpoint serves only the minutes whose quote or trade changed; with `include_latest_before_start` the last candle
before a span; so the quote standing at a minute is the last candle at or before it (map §6).

**What this TZ decides.**

1. **The instrument**, `research/tz78-gf0-gas-follow.py`, on the branch `tz-78-gf0-gas-follow`; `main` carries it once
   the Boss merges after the verdict.
2. **The rehearsal of 2026-12-13 equal to the Architect's reference on the same kept replies, eleven figures** — and
   only then any request of the seven days.
3. **The frame and the census on disk under their SHA-256 in `state.json`, rebuilt from their kept replies byte for
   byte, and the instrument's commit on `origin`** — and only then the labels, read once a run by `score`.
4. **GF0's gate**, and through the decisions above the robot's next step.
5. **The Release `tz-78-gf0-inputs`** on a lightweight tag at the instrument's commit: the frame and the census, every
   reply kept, the rehearsal's replies and both its figure files, and the score — verified by name, size, digest and a
   full anonymous download.
6. **Nothing on the host is touched** but this TZ's tree, the forensic store by exclusive create, and the directories
   earlier sessions left (§9).

**Data hygiene** (map §7 item 96). **No trade, quote or result of a market of the set has been read by anyone.** The
Architect read the gas series' events dated 2026-11-11 to 2026-12-13, and every gas market open at 20:09 UTC on
2026-12-20 — the state series' events of 2026-12-21 and the monthly series' of 2026-12-31 — quotes alone (map §5); KM1
bid on no gas market, so its Release holds none; TZ-77 read none.
**This TZ's listings reach past the seven days** — the markets closed to 2026-12-22 00:00:00 UTC, among them the events
of 2026-12-21 where settled — each counted `outside` before its result is looked at, printed by no line, and published
in the Release unread. Every constant of this TZ — the series, the days, the window, the signal, the minutes, the
ask's band, the fee, `MIN_FILLS`, `MIN_UNITS`, `T_CRIT`, the decisions — was fixed on map §7 items 266 and 267, the
explorations above and the CANON alone. §2 bars any read of the seven days outside the instrument's modes.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz78-gf0-gas-follow.py` — new, byte for byte Appendix A's, on branch `tz-78-gf0-gas-follow`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-78-gf0-gas-follow-report.md` — straight to `main`, in one commit. **The one path pushed to `main`,
   and the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; **and, by B-UPLOAD alone, the Release on the lightweight
tag `tz-78-gf0-inputs` at the instrument's commit**, published and not the latest, with §3.10's nine assets — **the
named exemption to items 8 and 10:** they carry the seven days' prices, results and every reply, because publishing a
reading's inputs is CANON hard rule 16.

**Host paths it may write:** `/root/tz78-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); and in the
primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/` for the
report. **Host paths it removes, under §9 alone:** `/root/tz78-work/` with its worktree, and the directories `I scratch`
names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — `/var/lib/btc-recorder`,
   `btc-chainbook`, `btc-pairbook`, `btc-rewardbook`, both archives' state, `/var/lib/adv3-bot`, `/etc/adv3-bot`,
   `/var/lib/liq-guard` and `/etc/liq-guard`: both audit hooks refuse every open and listing there (`policy`,
   `k0.policy`); only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.13's repeat of them read those roots.
3. **No unit is signalled, started, stopped, enabled, disabled or changed.** `systemctl show` and `is-enabled` are this
   TZ's reads of a unit, and `journalctl -u` and `/var/log/apt/history.log` its reads of why one changed, at §3.13 alone.
   **Nothing on the Kalshi host, or on any host but the capture host, is touched, read or reached.**
4. `/root/tz04a-env/`, `/root/tz01-env/` and every tree of map §3 are not modified; `/root/btc-forensics/` only by §9's
   exclusive create.
5. **Requests:** `api.elections.kalshi.com`, anonymously, through `k0.Net.get` and its headers `User-Agent:
   btc-5m-twap-tz78`, `Accept: application/json`, `Accept-Encoding: gzip`, in `probe`, `rehearse`, `frame` and `census`
   alone; `api.github.com`, `github.com` and its download hosts in `verify`, anonymously; `git` against `origin`; `gh`
   for the pull request, git's credential and B-UPLOAD. **No other request — no Polymarket request, no authenticated
   venue call, no order, no key of any venue, no read of AAA's or any other site — and no read of the seven days by any
   command but the instrument's modes.** The reference makes no request. These bind every request of the session, the
   Executor's own included (map §7 item 77).
6. **No process** but `git`, `systemctl` and `stat` from the instrument (`policy`), none from the reference; the shell's
   own commands as §0, §3 and §9 name them.
7. Nothing is pushed to `main` except the report of item 2.
8. **No label of the set is read before the frame and the census are on disk under the SHA-256 `state.json` records,
   G-REHEARSAL's and DETERMINISM's PASS are recorded there, and the instrument's commit is on `origin`** — `score`
   asserts all of them (`label_gate`). A label is a market's `result`. Exemptions, each named because the body needs it:
   (a) `frame`, which keeps a market as a row only where it resolved `yes` or `no`, keeps every reply verbatim and
   writes each row's label into the frame file uninterpreted — `census` never reads a row's label; (b) `rehearse` and
   the reference, which read the labels of 2026-12-13, read already (map §5); (c) `score`, which reads the set's labels
   once a run, each run a line of the read ledger.
9. **The fail-fast stops the census** where after its first day its time for all of them projects past `7,200` s —
   BLOCKED.
10. **No single market's trade, quote, fill or result is printed or written outside `/root/tz78-work/`** but in the
    Release and in `score`'s own lines — the days' fills, money and means, and `score.json`, whose fills list the
    Release carries: the instrument prints sums over a frame, a day or the units, and the reference its eleven figures,
    sums over 2026-12-13. **This binds the Executor's own reads** (map §7 item 118): no file under `run/`,
    `rehearsal/`, `recensus/` or `release/` is printed, whole or in part, by any command but the instrument's modes, the
    reference and `sha256sum`, `stat`, `wc` and `du`; `state.json`, the read ledger, `release-set.json`, `verify.json` and
    every file under `logs/` may be printed.
11. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz78-work/wt/research/tz78-gf0-gas-follow.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz78-work`. The worktree's `research/` holds TZ-56a's file at its
frozen hash (map §0), which `I` loads beside itself, and TZ-74's, whose three functions the self-test compares from the
primary checkout. `nice -n 19 /root/tz04a-env/venv/bin/python -B -I /root/tz78-work/stage/tz78-reference.py` is written
**`R`**. Every command's output goes to `logs/`, one file per step, and is quoted in the report. **On a BLOCK before
§3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its `worktree remove`; **on a BLOCK or a FAIL after
it**, the run goes to §3.13 and §9, skipping every step that needs a PASS it lacks. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged, the Boss runs it verbatim
in a root shell on the capture host, and the Executor verifies it through the reads this TZ names — never from the
Boss's account (map §6, destructive actions; §7 items 124, 138 and 144). **No block waits in the foreground** (map §7
item 228): a wait runs as a background command of the session, its output to its log, read until its last line.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-78-gf0-gas-follow /root/tz78-work/wt origin/main
install -m 0644 /root/tz78-work/stage/research/tz78-gf0-gas-follow.py /root/tz78-work/wt/research/tz78-gf0-gas-follow.py
sha256sum /root/tz78-work/wt/research/tz78-gf0-gas-follow.py /root/tz78-work/wt/research/tz56-k0-favourite.py
git -C /root/tz78-work/wt add research/tz78-gf0-gas-follow.py
git -C /root/tz78-work/wt commit -m "TZ-78: GF0's gate - following the informed orders in Kalshi's state gas markets, by days - research/tz78-gf0-gas-follow.py"
git -C /root/tz78-work/wt push -u origin tz-78-gf0-gas-follow
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-78-gf0-gas-follow
```

`sha256sum` prints §0.1's two hashes; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-78-gf0-gas-follow --fill` into `logs/31-pr.log` — its title and body
the commit's; without `--fill` or both `--title` and `--body`, `gh` refuses a session with no terminal.

### 3.2 The self-test

`I selftest` into `logs/32-selftest.log`: TZ-56a's checks on this host first, under this TZ's work tree and TZ-56a's
own floors — **`SELFTEST PASS: 67 of 67 checks`** — then this file's — **`SELFTEST PASS: 45 of 45
checks`**; no request.

### 3.3 The units, and the directories beside this session

`I still` into `logs/33-still.log` records the five units' `MainPID`, `NRestarts` and `ActiveState`. Then `I scratch
"$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above `$S` — names
each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones
alone, one paste:

```
cd /root/tz78-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz78-work/wt/research/tz78-gf0-gas-follow.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 G-PROBE

`I probe` into `logs/34-probe.log` (`mode_probe`): one request per Kalshi endpoint the run reads, through TZ-56a's
`Net.get` under this TZ's headers — the historical cutoff, the series listing of `KXAAAGASCDLA` for 2026-12-13, read
already, the trades of `KXAAAGASCDLA-26DEC13-SD` and its candlesticks of 2026-12-13's first hour — each asserted served
`200` and parsed with its keys, its bytes, SHA-256 and the request's headers printed. **`G-PROBE PASS: 4 of 4`**; any
refusal is BLOCKED and printed in the venue's words. No request of the seven days.

### 3.5 G-REHEARSAL — 2026-12-13, read already, against the reference

`I rehearse` into `logs/35-rehearse.log` (`mode_rehearse`), **as a background command**, the log read until its last
line: 2026-12-13 framed and censused under this file's rules, every reply kept under `rehearsal/` before it is used;
eleven figures printed — the frame's rows and other markets by reason; the requests; the census's trades, block trades,
orders, signals and fills; the fills won; its label-free SHA-256; the day's mean money a fill, an exact fraction — and
written, with the kept-reply files' SHA-256, to `rehearsal/instrument.json`. **Where the process ends before its last
line**, `I rehearse` is run again, appending to the same log: it replays every reply it kept and goes on
(`k0.Source`). Then `R /root/tz78-work/rehearsal /root/tz78-work/rehearsal/reference.json` into `logs/35-reference.log`:
the reference reads the same kept replies alone and writes `rehearsal/reference.json`. Then `I agree` into
`logs/35-agree.log` (`mode_agree`): each kept-reply file still at the SHA-256 `rehearse` recorded, both documents naming
the same files, and the eleven figures compared, each printed beside the reference's. **`G-REHEARSAL PASS: 11 of 11
figures`**, recorded in `state.json`; any difference is BLOCKED. About three to six minutes (§6).

### 3.6 The frame — G-FRAME

`I frame` into `logs/36-frame.log` (`mode_frame`), **as a background command**, the log read until its last line. It
asserts the instant of §1 passed and G-REHEARSAL's PASS, and frames the seven days, every reply kept in
`run/raw-frame-kalshi.jsonl.gz` before it is used. **Where the process ends before its last line**, **`I frame` is run
again, appending to the same log:** it replays every reply it kept, asserting each answers the very request it makes,
cuts off a reply cut short, and goes on from there (`k0.Source`). **`G-FRAME PASS: <rows> rows; <n> of the 7 days hold
their 250 markets`**, `n` at least `5`. About one minute (§6).

### 3.7 The census — G-CENSUS

`I census` into `logs/37-census.log` (`mode_census`), as a background command, run again on an early end exactly as
§3.6: every row's trades and the days' quotes, every reply kept in `run/raw-census-kalshi.jsonl.gz`, the census written
to `run/census-kalshi.jsonl` and its SHA-256 to `state.json`; the fail-fast's line after the first day; the fills by day,
label-free. **`G-CENSUS PASS: <rows> rows read over <n> days`**. About ten to thirty minutes (§6).

### 3.8 DETERMINISM — the frame and the census again, from the kept replies alone

`I recensus` into `logs/38-recensus.log` (`mode_recensus`): no request; the frame and the census rebuilt from the kept
replies under `recensus/`, each file's SHA-256 equal to the one `frame` and `census` wrote and `state.json` records.
**`DETERMINISM PASS: 2 of 2`**, recorded in `state.json`.

### 3.9 The score, twice

`I score` into `logs/39-score-1.log`, then again into `logs/39-score-2.log` (`mode_score`): `label_gate` first; each
day's fills, fills won, money at one contract a fill and mean, and whether it is a unit; the mean of the units' means,
their variance, the two t's beside the critical t of the units' count, the units above 0; the barred line; the reading;
`run/score.json` written by the first run and asserted byte for byte by the second (**DETERMINISM**). The report prints
the instant §3.1's push reached `origin` beside the instant of `score`'s first run (map §7 item 63).

### 3.10 The pack

`I pack` into `logs/310-pack-1.log`, then again into `logs/310-pack-2.log` (`mode_pack`): the Release's nine assets under
`release/` — the frame and the census gzipped; the run's and the rehearsal's kept-reply files, the rehearsal's two
figure files and the score as they are — each name, bytes and SHA-256 printed, `release-set.json` and
`release-notes.md` written by the first run and asserted byte for byte by the second.

### 3.11 B-UPLOAD — the Release

One paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz78-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-78-gf0-gas-follow | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-78-gf0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-78 GF0 gate inputs" --notes-file release-notes.md --latest=false >> logs/311-upload.log 2>&1 && gh release upload tz-78-gf0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz78-* >> logs/311-upload.log 2>&1; echo "exit=$?" >> logs/311-upload.log; date -u >> logs/311-upload.log
```

`exit=0` and its date. B-UPLOAD sits inside the run at the point that needs it, never before `EXECUTE` (map §7 item
132). A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one paste, and
nothing else; the Release is never deleted.

### 3.12 G-TAG, G-UPLOAD and G-DOWNLOAD

At least `120` s after B-UPLOAD's date (map §6, GitHub Releases), `I verify` into `logs/312-verify.log` (TZ-56a's
`mode_verify`, pointed at this TZ's tag and set), with no credential: the Release on `tz-78-gf0-inputs` holds the nine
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

**2026-12-13, read already (map §5), framed and censused by this file, and the same kept replies read by the
Architect's reference — eleven figures equal:** the frame's rows and other markets by reason; the requests, the frame's
pages and the census's together; the census's trades, block trades, orders, signals and fills; the fills won; its
label-free SHA-256 over one line a row,
`<day>|<ticker>|<trades>|<block trades>|<orders>|<candles>|<trade pages>|<signals>|<fills>` — the signals in time
order, each `<instant in µs>:<side>:<n>:<p>`, `n` and `p` exact fractions `num/den`, joined by commas; the fills
`yes:<minute>:<ask>` or `yes:-`, then `no:…`; and the day's mean money a fill, an exact fraction. **PASS: 11 of 11
equal**, the two documents naming the same four kept-reply files at the same SHA-256. It proves that this file's paths,
headers and rules — the frame, the orders, the signals, the quotes standing, the minutes, the ask's band, the price's
bound, a side once, the money — count what an implementation written apart counts, on the very bytes the venue served.
**The reference** (Appendix B) shares no code with this file or TZ-56a's: it splits each kept file into gzip members by
its index, asserts each body by its SHA-256, reads each reply by what its URL asks rather than by the order the
instrument asks it, classifies every listed market by its own reading of the rule, sums the orders, merges the candles
and walks each side's minutes once. **It reads kept replies, never the venue:** two programs that read the same bytes
see the same venue (map §7 item 204's rule). **The day it reads is an exploration** (CANON PART VI): it moves no gate
of this TZ. Its figures in the Architect's runs of 2026-12-21 are §1's; the Executor's run reads the venue again and
need not reproduce them, only agree with its own reference.

### 4.2 G-PROBE — `4 of 4` endpoints served `200` and parsed (§3.4).

### 4.3 G-FRAME — each of the seven days holds its `250` markets or none, and at least `5` of them hold their `250` (§3.6).

### 4.4 G-CENSUS — every row read, the fail-fast of §2 item 9 not tripped (§3.7).

### 4.5 DETERMINISM — `recensus`'s two files and `score`'s and `pack`'s second runs, byte for byte (§3.8 to §3.10).

### 4.6 GF0's gate — one reading, over the units' means

| reading | where |
|---|---|
| **EARN** | the t of the units' means against 0 at or above the critical t of the units' count |
| **NO EARN** | not EARN, and the t of the units' means against `1` cent a contract at or below the critical t's negative |
| **UNDECIDABLE** | neither, or fewer than `5` units — the test not made |

**The critical t at `1/400`, by units** — mpmath 1.4.1 at 50 digits, rounded up at the twentieth significant digit:

| units | critical t |
|---|---|
| 5 | `5.5975683670754589883` |
| 6 | `4.7733406048555220518` |
| 7 | `4.3168271036333728997` |

**`α = 1/400` an answer**, one look (§1), as normal, independent day means give it. Power, the Architect's (§1): EARN
`0.94` at 7 units at December's in-sample units, `0.32` at both months'; NO EARN about `0.01` at a true `−1` cent.
**Power sized this gate before any label; it decides nothing once one is read** (CANON PART II; map §7 item 60). Then
§1's decisions.

### 4.7 G-UPLOAD, G-DOWNLOAD and G-TAG — `9 of 9` by the API's record, `9 of 9` by download, the tag lightweight at the pack's commit (§3.12).

### 4.8 G-STILL — the five units unchanged from §3.3 to §3.13; recorded, reading nothing.

---

## 5. The instrument

`research/tz78-gf0-gas-follow.py`, Appendix A, standard library alone, Python 3.12. Its modes are its docstring's. **It
writes GF's frame, the census of each market's orders and quotes, the rule, the units and the reading, and nothing else
of TZ-56a's:** `load_k0` executes TZ-56a's committed instrument from the bytes whose SHA-256 it asserts,
`7241a14a…335db` — a `frozen` row of map §0 — and this file points it at this TZ: its work tree, state, ledger and
Release paths, its branch, tag, headers, map revision, row counts, number and disk floor and gate (`K0_SET`). Every
venue request is TZ-56a's `Net.get` — one at a time, at least `0.25` s apart on Kalshi's host, gzip asked and undone,
`429` and `5xx` and a dropped connection asked again after the venue's reset hint or `2^try` s, twenty tries at most,
any other refusal BLOCKED in the venue's words; every reply is kept by TZ-56a's `Sink` before it is used and replayed by
its `Source`, each asserted to answer the very request the code makes; the fingerprint, the number, `still`, `scratch`,
`verify` and `reclaim` are TZ-56a's modes — unchanged.

**Its own code:** `series_url`, `gas_class` and `build_frame` make the frame and its 250-a-day check; `trades_url`,
`market_trades` and `orders_of` read a market's trades and sum its taker orders; `signals_of` keeps the signals;
`candles_url` and `day_quotes` read a day's quotes; `quote_index`, `standing` and `ask_of` give the quote standing at a
minute and a side's ask; `follow` makes a market's fills; `money` a fill's money; `census` writes the census day by day
with its fail-fast; `day_fills` reads the fills back with the frame's labels, under the rule or a barred variant
(`VARIANTS`); `unit_means` and `reading_of` take the days of at least `MIN_FILLS` fills as units and read their means
against `T_CRIT` — UNDECIDABLE, the test not made, below `MIN_UNITS`; `look_reading`, `t_tail` and `t_text` are
TZ-74's, character for character; `phase`, `mode_rehearse` and `mode_agree` carry G-REHEARSAL; `mode_probe` G-PROBE;
`release_plan` names the nine assets. **Two audit hooks govern the process:** TZ-56a's, installed when its file is
loaded and given, mode by mode, the mode whose rights this one needs (`K0_MODE`), and this file's own, `policy`, which
refuses every open, listing, request and process §2 does not give the running mode — both must allow an event. Every
mode prints its peak, glibc's settings and both hooks' refusals on every exit (map §7 item 151). **Every row of the
frame is a line of the census, in order, published in the Release** — the population disclosed whole (map §7 item
105); the logs print its counts.

**Its self-test** runs TZ-56a's 67 checks first, on this host, under this TZ's work tree and TZ-56a's own floors
(`k0_floors`), and then its own 45: TZ-56a's file by its SHA-256, its paths and identity this TZ's; the
headers, the map and the number; the floors; the seven days, the listing's window, the waiting instant and the
rehearsal's day against `datetime`, the tags as Kalshi writes them; the fifty states, five bins and 250 markets; the
rule's constants; the critical t's, falling, each tail `1/400` by `t_tail`; both hooks' answers by mode; the frame's
rule on literal documents — every reason in order; the orders — one instant and side summed, its price exact, a block
trade out — and five malformed trades refused; the signals' bounds; the quote standing and a side's ask; `follow` — the
first minute after `120` s, the window closed by the close and by `wait_s`, its last minute inclusive, the ask's band
on the side's own ask, the next signal ending a window and opening its own; the money and the fee; the reading on
literals — EARN, UNDECIDABLE, NO EARN, and EARN first where both tails hold; **`look_reading`, `t_tail` and `t_text`
equal to TZ-74's file's, character for character, at its SHA-256**; **a synthetic world of one day and two series
whose frame and census meet every reason and every branch of the rule** — four rows, `outside`, `result`, `status`,
`type` and `volume` counted, the day's 250; ten trades, a block trade, eight orders, six signals and three fills, row by
row; seventeen requests; the census's digest; the fail-fast at its bound and one over it, the census replayed to the
same bytes; the fills' money with the labels, two won and one lost; three fills no unit and no test; seven units of
five fills EARN; four units UNDECIDABLE; the census line's fields; the agreement finding a figure apart; the Release's
nine assets; the number; the variants and figures.

---

## 6. Cost

At the populations' upper bounds, from the Architect's runs of 2026-12-21 (§1, the path): **the rehearsal, one day,
`50` pages and `282` census requests in `124` and `166` s; the test copy's two days, `435` rows, `50` pages in `15` s
and `510` census requests in `173` s.** A day holds at most
`250` rows; each at least one trade page — a page holds `1,000` trades, and of the `5,019` gas markets explored from
2026-11-11 to 2026-12-13 the most traded held `312`; two pages a row is the bound taken — and its day's quotes at most
`3` groups of markets times `ceil(span / 5,940)` spans, a span of at most about `31` hours where a day's publication
came late, `19` spans: at most `57` candle requests a day.

| step | requests | wall clock | compute | at its bound |
|---|---|---|---|---|
| `probe` | 4 | under 10 s | under 1 s | — |
| `rehearse` | about 330 | about 3 to 6 min | under 10 s | `332` in `124` and `166` s in the Architect's two runs, the venue's `429`s answered again |
| `reference` | 0 | under 10 s | the same | a few seconds in the Architect's run |
| `frame` | 50 | about 1 min | under 5 s | `50` pages, one a series |
| `census` | about 1,700 | about 10 to 30 min | under 1 min | seven days of `250` rows, each two trade pages, and `57` candle requests: `3,899` requests, about `33` min at `0.5` s each with its `429`s |
| `recensus` | 0 | under 1 min | the same | every kept reply parsed once more |
| `score` ×2 | 0 | under 1 min each | the same | at most `1,750` census lines read six times, one a variant |
| `pack` ×2 | 0 | under 1 min each | the same | a few MB |
| `verify` | 2 API, 9 downloads | under 2 min | under 1 min | about `20,000,000` bytes |
| `reclaim` | 0 | under 1 min | under 1 min | at most `60,000,000` bytes |

**The fail-fast:** the census projected past `7,200` s after its first day — at the Architect's rate about `620` s for
seven days; a trip is BLOCKED (§2 item 9). A run resumed after an early end replays its first day in seconds and
projects low: the fail-fast guards a first run's rate. **No step reaches `3,600` s of compute**; the wall clock is the
venue's replies, and every step that waits on them resumes from its kept replies.

**What could BLOCK, and where:** a refusal of the venue or of GitHub (§3.4, §3.5 or later, in its words); any of the
rehearsal's eleven figures, or the two documents naming other files; a day of another count than `250` or none, or
fewer than `5` days whole; a ticker listed twice; a market closed outside the window; two spans' candles that disagree;
the fail-fast; any replay that answers another request; the label gate; any determinism; the Release's proof. **Each is
BLOCKED where it stands; nothing is retried but a mode run again to resume.**

---

## 7. Validation

Every check is an assert of the mode named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-21-a; anchors 6 of 6, 4 re-derived; rows 101: frozen 98 of 98 equal, tracked 2, reported 1` |
| **V2** | §0.5 | `I0 number` | `NUMBER PASS - 2 of 2` |
| **V3** | §3.2 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 45 of 45 checks`; `opens, requests and processes refused: 0` |
| **V4** | §3.4 | `I probe` | `G-PROBE PASS: 4 of 4 endpoints served and parsed` |
| **V5** | §3.5 | `I rehearse`, `R`, `I agree` | the rehearsal's eleven figure lines and `rehearsal: 11 figures and 4 kept-reply files written for agree`; the reference's eleven lines; four `kept` lines, eleven `G-REHEARSAL … equal` lines and `G-REHEARSAL PASS: 11 of 11 figures equal to the reference's on the same kept replies` |
| **V6** | §3.6 | `I frame` | `now <the run's instant>Z, after 2026-12-21T00:00:00Z`; the markets by day; `G-FRAME PASS: <rows> rows; <n> of the 7 days hold their 250 markets`, `n` at least `5` |
| **V7** | §3.7 | `I census` | the fail-fast's line; the fills by day; `G-CENSUS PASS: <rows> rows read over <n> days` |
| **V8** | §3.8 | `I recensus` | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` |
| **V9** | §3.9 | `I score` twice | `label gate: …`; seven `day …` lines; the `over <N> units of 7 days` line with both t's and the critical t of `N − 1` degrees of freedom at `1/400`, or the line that the test is not made; the barred line; `GF0, one look, following the informed orders in Kalshi's state gas markets by days: <reading>`; the second run `unchanged …score.json` |
| **V10** | §3.10 | `I pack` twice | nine `asset` lines; `PACK: 9 assets, …`; the second run's `unchanged` lines |
| **V11** | §3.11 | B-UPLOAD | `exit=0` and its date |
| **V12** | §3.12 | `I verify` | nine `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 … G-TAG PASS: tz-78-gf0-inputs at <commit>` |
| **V13** | §3.13 | `I still` | `G-STILL PASS` or `FAIL` with its cause, recorded, not asserted |
| **V14** | §9 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: …`; `tz78-work exit=1` |
| **V15** | every mode | its last lines | `peak memory of this run: <n> bytes`, recorded, not asserted; `malloc tuned: True`; `opens, requests and processes refused: 0` |

---

## 8. The report

The contract's §8, and in its `## 2. Measurements`: the rehearsal's eleven figures and the reference's; the frame —
rows, the others by reason, pages and markets by day; the census — rows, trades, block trades, orders, signals, fills by
day, requests, retries, the fail-fast's line, the time; the score's every line, the barred one under its own heading;
the Release's assets. In `## 4. Gate`: §4.6's table filled — the units, both t's to six decimals beside the critical t,
the mean of the units' means to four decimals of a dollar a contract, the units above 0, the reading — and §1's
decision it takes. Every figure is quoted from a log line the instrument or the reference printed (map §7 item 82). The
report names by SHA-256 `state.json`, `release-set.json`, `verify.json`, `run/score.json`, `rehearsal/instrument.json`
and `rehearsal/reference.json`, and the three staged files of §0.1.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.13 has run:

1. **The report's draft**, `CryptoReports/TZ-78-gf0-gas-follow-report.md` in the primary checkout, uncommitted, naming
   by SHA-256 every file it cites — §8's among them.
2. **`I reclaim /root/tz78-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports in
   `CryptoReports/` name by hash — the draft counts — or keep by name — `state.json`, `read-ledger.jsonl`,
   `release-set.json`, `verify.json`, `release-notes.md` and every file under `logs/` — copied into
   `/root/btc-forensics/` as `tz78-work--<path with / as -->` by exclusive create and its hash checked, **but a file a
   public Release holds by that hash, which is named with its asset and left to it** (map §7 item 167) — this TZ's nine,
   the rehearsal's among them. The worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **No
   `reclaim`'s output is filtered** (map §7 item 119): `RECLAIM PASS`.
3. **B-RECLAIM-OWN**, one paste, its output into the scratchpad — the one exception of §0.0 — and quoted whole in the
   report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz78-work/wt && rm -rf /root/tz78-work && test -e /root/tz78-work; echo "tz78-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `exit=1`, and the worktree list holds the two worktrees map §3 registers, the primary checkout and
   `/root/btc-recorder-svc` (map §7 item 221).
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz78-gf0-gas-follow.py` on the branch `tz-78-gf0-gas-follow` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `research/tz56-k0-favourite.py` by §0.1's script from the primary checkout and by `load_k0` from the worktree; `research/tz74-pm0-maker.py` by the self-test from the primary checkout, as text; `SYSTEM-MAP.md` and its table's 101 files by `fingerprint`; `CryptoTZ/` and `CryptoReports/` names by `number`; `CryptoReports/*.md` by `reclaim`'s tokens; the refs by `ls-remote`. *Remote:* the branch, its pull request and the Release `tz-78-gf0-inputs` — §2's remote objects. *Host, written:* `/root/tz78-work/**` — `logs`; `stage` with the three files; `wt`; `rehearsal` with its two kept-reply files, their indexes, its frame and census and `instrument.json` and `reference.json`; `run`; `recensus`; `release`; `selftest` and `selftest-k0`, made and removed by the self-tests; `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`; and the `.tmp` files TZ-56a's `write_once` and `finish_once` write and rename — and `/root/btc-forensics/` by exclusive create; removed: the work tree and the earlier session directories — §2's host paths. *Read:* `/proc`, `df`, `du`, `find`, `grep -c` and `ls`; five units by `systemctl show`; `telemetry-watch.service` by `is-enabled`; `journalctl -u` and the package history at §3.13. *Network:* §2 item 5's venue host, GitHub's for `verify`, `git` and `gh`. **Intersections found and resolved:** §0.3's and §3.13's reads of the recorder's and the reward book's roots against item 2 — item 2's named exemption; §3.13's `journalctl` and package history against item 3 — named there, at §3.13 alone; `frame`'s labels written into the frame file, and `rehearse`'s, the reference's and `score`'s label reads, against item 8 — its exemptions (a) to (c); the census's orders, quotes and fills, which carry prices and sizes, against item 10 — written under `/root/tz78-work/` alone and published in the Release; `score`'s day lines and `score.json`'s fills list against item 10 — named there; the Release's assets, which carry prices, results and replies, against items 8 and 10 — §2's remote objects' named exemption; the report on `main` against item 7 — item 2's; the reference's prints of its eleven figures, against item 10 — named there, sums over 2026-12-13; B-UPLOAD's `gh release` against item 5 — `gh` named there. No intersection left. |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** V1's revision, `101` rows, `98` `frozen`, `2` `tracked`, `1` `reported` — this revision of the map, shipping with this TZ, its table counted by `fingerprint` in the Architect's run against `main` at `9b1e64f` with pull request #75's two files; V3's `67` — TZ-56a's self-test, its committed file; §0.1's hashes, lines and bytes — the files themselves, by `sha256sum` and `wc`. **Computed apart from the code under test:** the critical t's — mpmath 1.4.1 at 50 digits, each rounded up at its twentieth significant digit, its tail at most `1/400` there, and TZ-74's `t_tail` a second implementation to `1e-9`; the self-test's literals — the readings and `61/500`, `57/100000` by hand and by mpmath; the synthetic world's orders, fills and money — `7199/12000`, `59/100`, `11/20`, `21/25` and `17/20` by hand from its trades and candles, each written in a comment beside the world; the in-sample figures, the power and the rehearsal's agreement by the Architect's own exploration code, apart from the instrument, and scipy. **Constants of this TZ, not measured by it:** V4's `4` (`PROBES`), V5's `11` and `4` (`REH_FIGURES` and the four kept-reply files), V6's `7`, `5` and `250` (`DAYS`, `MIN_UNITS`, `MARKETS_A_DAY`), V10's and V12's `9` (`release_plan`), V3's `45` — the count of this file's `ok` calls, Appendix A's. **G-REHEARSAL compares two programs at run time and quotes no literal of the venue** (map §7 item 204). **No expectation depends on a quantity this TZ measures:** the reading's thresholds are literals, and no Validation row asserts a measured value. |
| **C3** | shape of every diff | One file, new: `research/tz78-gf0-gas-follow.py` replaces no committed line — **none**. The map's revision is the Architect's upload, not this TZ's diff. |
| **C4** | cost of every check | §6's table, each step at its population's upper bound — seven days of `250` rows, each `2` trade pages, and `57` candle requests a day: `3,899` census requests, about `33` min at `0.5` s with the venue's `429`s; compute at the Architect's runs' rate, the census of two days parsed and rebuilt in about `1` s, under a minute at the bound: **no step near `3,600` s of compute**; the wall clock is the venue's. **The fail-fast:** `CENSUS_MAX_S` `7,200` after `PROJECT_DAYS` `1` day — at the Architect's rate, `89` s for the test copy's first day, about `620` s for seven, under it; at the bound `33` min, under it. The union of the populations: the seven days' fifty listings and their rows, and 2026-12-13's. |
| **C5** | every count | V1: `101` = 98 + 2 + 1, the map's table counted; V3: `67`, TZ-56a's, and `45`, this file's `ok` calls — every `ok(` call made once on a pass, `45` printed by the Architect's runs; V5: `11` figures = `REH_FIGURES`' eleven names, `4` files = the two kept-reply files and their indexes; V6: `7` = `len(DAYS)`, 2026-12-14 to 2026-12-20; `5` = `MIN_UNITS`; `250` = 50 states × 5 bins; V9: seven `day` lines; V10, V12: `9` = `release_plan`'s nine rows — the frame, the census, the run's two kept-reply files, the rehearsal's two and its two figure files, and the score; §4.6's table: `3` critical t's, units `5` to `7`, each `T_CRIT[units − 1]`; the self-test's world: `4` rows, `10` trades, `1` block trade, `8` orders, `6` signals, `3` fills, `17` requests — `5` trade pages and `12` candle spans, `(cl − (W0 − 39,600)) / 5,940` rounded up = `69,000 / 5,940` → `12`. |
| **C6** | every population | **A fill's `y`:** its side's first quote, in the windows of its signals, whose ask lies in `[0.50, 0.95]` and at most the signal's price — over the candles of its market in its day's spans. **A signal:** over its market's taker orders, block trades out. **A day's figures:** over its fills, each alike. **The units:** the days with at least `5` fills. **The t's:** over the units' means. **The barred figures:** each variant over its own fills and units. **The rehearsal's eleven:** over 2026-12-13's fifty listings, its rows, their trades and its quotes. **G-FRAME:** over each day's listed markets; **G-CENSUS:** over every row. |
| **C7** | every signature and every behaviour | Read from `origin/main` at `9b1e64f`. **`research/tz56-k0-favourite.py`:** `KALSHI = "https://api.elections.kalshi.com/trade-api/v2"` (138) and `GAP_S = {"api.elections.kalshi.com": 0.25, …}` (142), the host this file asks and its pace; `NET_MODES = ("probe", "rehearse", "frame", "draw")` (192), the modes whose requests TZ-56a's hook allows — this file's `K0_MODE` maps `census` to `draw`; `def policy(mode, event, args, work=None):` (221), reading its module's `WORK` at each call; `def write_once(path, data):` (296) and `def finish_once(tmp, path):` (308) — the first run writes, a later run asserts the same bytes; `def fr_text(x):` (322), `def fr_of(s):` (327), `def dec(x, places=12):` (332); `def jline(obj):` (339), sorted keys, ASCII; `def gz_file_once(src, dest):` (348); `def jloads(body):` (365) — `367 return json.loads(body.decode("utf-8"), parse_float=D)`; `def floor_check(read=None, sleep=None, freef=None):` (403); `def git(*args, tree=WT):` (431); `def us_of(s):` (446), which reads `T`, `Z` and a fraction to the microsecond, the instant of a trade's `created_time`; `class Net:` (488), its `def get(self, url):` (497) asserting the host in `VENUE_HOSTS`, asking `429` and `5xx` again; `def redact(url):` (547); `class Sink:` (551) and `class Source:` (609), whose `def get(self, url):` (619) replays a kept reply only where its URL is the very request, and reads the disk floor every 200 (`630 if self.i % 200 == 0:`); `def dec60(x):` (1193); `def mode_fingerprint():` (1286); `def number_reading(names, own):` (1316); `def mode_number():` (1324); `def mode_still():` (1340); `def mode_scratch(own):` (1383); `def mode_verify():` (1687); `def mode_reclaim(trees):` (1779); `class FakeNet:` (1889); `def mode_selftest():` (2016), whose arithmetic asserts its own floors, which `k0_floors` restores for it alone — each called as written, its rule unchanged. **`research/tz74-pm0-maker.py`:** `def look_reading(means, t_crit, delta=DELTA):` (400), `def t_tail(t, nu):` (417) and `def t_text(m, s2, n, places=6):` (445) — their text this file's, character for character, which the self-test asserts. |
| **C8** | every cross-reference | Map §7 items 265, 266 and 267 read whole; items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132, 137, 138, 144, 150, 151, 156, 167, 174, 177, 202, 204, 221, 228, 256, 257 and 261 read in their statements, each supporting the sentence that cites it; §5, §6's named rows and §9's O7, O9 and O18 read; CANON §1.8, PART II, PART IV, PART VI and hard rules 2, 8, 13 to 17 read in this session's text; TZ-56a's and TZ-74's lines as C7 quotes; this TZ's own sections cross-checked by name. **No quotation of the Boss's words** is in this TZ. |
| **C9** | names, modes and paths | **pyflakes 4.1.0:** `research/tz78-gf0-gas-follow.py` — none; `tz78-reference.py` — none. **Every block of this file and every mode of the instrument but `verify` run, in this file's order, by the Architect under Python 3.12.3, his session reaching the venue, on 2026-12-21, on a stand-in of the capture host** (CANON PART VI, C9; map §7 item 257 (e)): `systemctl` and `gh` stood in by scripts first on `PATH` — the five units and `telemetry-watch` answered, `gh`'s login, its pull request, its Release store and its lightweight tag in the stood-in `origin`; a bare `origin` whose `main` carries `9b1e64f`, pull request #75's merge and this upload's map and file; the capture's roots stood in for the shell's reads; the session's directory and an earlier UUID directory beside it. **Run, each exit `0` but as named:** §0.0's block — `exit=0`; §0.1's script verbatim — the three files at their hashes; `fingerprint` — `FINGERPRINT PASS: revision 2026-12-21-a; anchors 6 of 6, 4 re-derived; rows 101: frozen 98 of 98 equal, tracked 2, reported 1`; §0.3's block and its memory loop, which stopped at its first reread; `number` — `NUMBER PASS - 2 of 2`; §0.5's refs; §3.1's block and `gh pr create --base main --head tz-78-gf0-gas-follow --fill`; `selftest` — `67 of 67`, then `45 of 45`; `still` — recorded; `scratch` — the earlier directory `earlier`; B-RECLAIM-SCRATCH — `RECLAIM PASS`, the directory removed, `exit=1`; `probe` — `4 of 4`; `rehearse`, `R`, `agree` — `G-REHEARSAL PASS: 11 of 11`, §1's figures; then, on the test copy of §1, `frame` — `G-FRAME PASS: 435 rows; 2 of the 2 days hold their 250 markets`; `census` — the fail-fast's line `1 day(s) of 2 in 89 s; 178 s projected for all`, `G-CENSUS PASS: 435 rows read over 2 days`; `recensus` — `DETERMINISM PASS: 2 of 2`; then, the test copy committed and pushed as §3.1 commits this file, `score` twice — the second `unchanged`, the same `7,152` bytes — and `pack` twice, nine assets, `1,510,943` bytes, the second `unchanged`; B-UPLOAD verbatim — `exit=0`, the stood-in Release holding the nine assets, its tag lightweight at the pack's commit; `still` again — `G-STILL PASS`; §0.3's block and the refs again; the report's draft; `reclaim` — `RECLAIM PASS: 63 files considered, 11 named by a report, 31 kept by name, 42 copied`; B-RECLAIM-OWN — `tz78-work exit=1`, the worktree list the primary checkout alone, the stand-in having no `/root/btc-recorder-svc`; the report pushed. **The refusals the file must make, each made:** `score` before the rebuild — `BLOCKED: no G-REHEARSAL or DETERMINISM PASS recorded`; `score` run from a file not committed — `BLOCKED: this file's commit is not on origin`; a census projected past its bound — the self-test's `BLOCKED: the census projected at 7202 s, above 7200`. **Not run here: `verify`** — the session's proxy refuses GitHub's API for this repository (`403`, «GitHub access to this repository is not enabled for this session»); it is TZ-56a's `mode_verify`, unchanged, under both hooks with the four GitHub hosts TZ-56a's own allows, both hooks' answers for them the self-test's, and the same code passed `30 of 30` on the capture host in TZ-77's run of 2026-12-20 (its report) — **so V12's read on the host is its gate** (CANON hard rule 13). **Peaks** `34,349,056` to `44,548,096` bytes, all below `PEAK_BOUND`; `0` opens, requests or processes refused in any mode. **What no stand-in can show:** the capture host's own units and disk — §0.3's H1 to H4 and its gates, read there — and GitHub's acceptance of this run's upload. |

---

## Appendix A — `research/tz78-gf0-gas-follow.py`, byte for byte

```python file=research/tz78-gf0-gas-follow.py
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
```

## Appendix B — `tz78-reference.py`, the Architect's reference, byte for byte

```python file=tz78-reference.py
#!/usr/bin/env python3
"""TZ-78's reference for G-REHEARSAL, written apart from the instrument: the rehearsal's day, 2026-12-13, read from the
kept replies alone - the frame's and the census's gzip members, each one JSON line of url, bytes, sha256 and body -
and its eleven figures computed again: the frame's rows and other markets by reason, the requests, the trades, block
trades, orders, signals and fills, the fills won, the census's label-free SHA-256 and the day's mean money a fill.
It shares no code with the instrument: it reads each reply by what its URL asks, not by the order the instrument
asks it, and walks each side's minutes once. It makes no request. Written for CryptoTZ/TZ-78-gf0-gas-follow.md.

    python tz78-reference.py REHEARSAL_DIR OUT_JSON
"""

import gzip
import hashlib
import json
import sys
import urllib.parse
from fractions import Fraction

DAY = 86400
REH_DAY = 1797120000                 # 2026-12-13 00:00:00 UTC
TAG = "26DEC13"
STATES = "AK AL AR AZ CA CO CT DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH " \
         "OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split()
BINS = ["LD", "SD", "MC", "SI", "LI"]
FIGURES = ["rows", "reasons", "requests", "trades", "blocks", "orders", "signals", "fills", "won", "digest",
           "day_mean"]


def members(path):
    """Every gzip member of a kept-reply file, cut at the lengths its index records, each checked by its sha256."""
    with open(path + ".idx") as fh:
        ends = [int(x) for x in fh.read().split()]
    with open(path, "rb") as fh:
        blob = fh.read()
    start, out = 0, []
    for i, end in enumerate(ends):
        rec = json.loads(gzip.decompress(blob[start:end]))
        body = rec["body"].encode("utf-8")
        assert rec["i"] == i and hashlib.sha256(body).hexdigest() == rec["sha256"], (path, i)
        out.append((rec["url"], json.loads(body)))
        start = end
    return out


def frac(s):
    return Fraction(s)


def micro(s):
    """Kalshi's 2026-12-12T13:06:30.123456Z as integer microseconds."""
    import calendar
    import time
    head, _, rest = s.rstrip("Z").partition(".")
    sec = calendar.timegm(time.strptime(head, "%Y-%m-%dT%H:%M:%S"))
    return sec * 1000000 + int((rest + "000000")[:6])


def text(x):
    return "%d/%d" % (x.numerator, x.denominator)


def main(root, out):
    fr = members(root + "/raw-frame-kalshi.jsonl.gz")
    ce = members(root + "/raw-census-kalshi.jsonl.gz")
    # the frame: every market listed, classified in its own way
    rows, reasons = {}, {}
    for url, doc in fr:
        q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
        series = q["series_ticker"][0]
        for m in doc["markets"]:
            parts = m["ticker"].split("-")
            why = None
            if len(parts) != 3 or parts[0] != series or parts[1] != TAG:
                why = "outside"
            elif parts[2] not in BINS or m["event_ticker"] != parts[0] + "-" + parts[1]:
                why = "shape"
            elif m["market_type"] != "binary":
                why = "type"
            elif m["status"] != "finalized":
                why = "status"
            elif m["result"] not in ("yes", "no"):
                why = "result"
            elif Fraction(m["volume_fp"]) <= 0:
                why = "volume"
            if why:
                reasons[why] = reasons.get(why, 0) + 1
            else:
                rows[m["ticker"]] = (m["result"], micro(m["close_time"]))
    # the census: trades by ticker in page order, candles by ticker over every span
    trades, pages, candles = {}, {}, {}
    for url, doc in ce:
        u = urllib.parse.urlsplit(url)
        q = urllib.parse.parse_qs(u.query)
        if u.path.endswith("/markets/trades"):
            t = q["ticker"][0]
            trades.setdefault(t, []).extend(doc["trades"])
            pages[t] = pages.get(t, 0) + 1
        else:
            assert u.path.endswith("/markets/candlesticks"), url
            for m in doc["markets"]:
                for c in m["candlesticks"] or []:
                    bid = (c.get("yes_bid") or {}).get("close_dollars")
                    ask = (c.get("yes_ask") or {}).get("close_dollars")
                    candles.setdefault(m["market_ticker"], {})[int(c["end_period_ts"])] = (
                        None if bid is None else frac(bid), None if ask is None else frac(ask))
    n_trades = n_blocks = n_orders = n_signals = n_fills = won = 0
    total = Fraction(0)
    dig = hashlib.sha256()
    for t in sorted(rows):
        label, close = rows[t]
        book = {}
        blocks = 0
        for x in trades.get(t, []):
            if x["is_block_trade"]:
                blocks += 1
                continue
            key = (micro(x["created_time"]), x["taker_side"])
            px = frac(x["yes_price_dollars"]) if x["taker_side"] == "yes" else frac(x["no_price_dollars"])
            n = frac(x["count_fp"])
            a, b = book.get(key, (0, 0))
            book[key] = (a + n, b + n * px)
        orders = sorted((k[0], k[1], v[0], v[1] / v[0]) for k, v in book.items())
        sigs = [o for o in orders if o[2] >= 10 and Fraction(3, 100) <= o[3] <= Fraction(97, 100)]
        cs = candles.get(t, {})
        quotes = sorted((e, v) for e, v in cs.items() if v[0] is not None and v[1] is not None)
        fills = {}
        for side in ("yes", "no"):
            fills[side] = None
            mine = [o for o in sigs if o[1] == side]
            for k, (at, _s, _n, p) in enumerate(mine):
                stop = min(at + 1800 * 10 ** 6, close, mine[k + 1][0] if k + 1 < len(mine) else close)
                minute = (at + 120 * 10 ** 6 + 60 * 10 ** 6 - 1) // (60 * 10 ** 6) * 60
                j, last = 0, None
                while minute * 10 ** 6 <= stop and fills[side] is None:
                    while j < len(quotes) and quotes[j][0] <= minute:
                        last = quotes[j][1]
                        j += 1
                    if last is not None:
                        ask = last[1] if side == "yes" else 1 - last[0]
                        if Fraction(1, 2) <= ask <= Fraction(19, 20) and ask <= p:
                            fills[side] = (minute, ask)
                    minute += 60
                if fills[side] is not None:
                    break
        line = "%d|%s|%d|%d|%d|%d|%d|%s|%s\n" % (
            REH_DAY, t, len(trades.get(t, [])), blocks, len(orders), len(cs), pages.get(t, 0),
            ",".join("%d:%s:%s:%s" % (o[0], o[1], text(o[2]), text(o[3])) for o in sigs),
            ",".join("%s:%s" % (s, "-" if fills[s] is None else "%d:%s" % (fills[s][0], text(fills[s][1])))
                     for s in ("yes", "no")))
        dig.update(line.encode("utf-8"))
        n_trades += len(trades.get(t, []))
        n_blocks += blocks
        n_orders += len(orders)
        n_signals += len(sigs)
        for s in ("yes", "no"):
            if fills[s] is not None:
                ask = fills[s][1]
                y = (1 if s == label else 0) - ask - Fraction(7, 100) * ask * (1 - ask)
                total += y
                n_fills += 1
                won += y > 0
    figures = {"rows": len(rows), "reasons": dict(sorted(reasons.items())), "requests": len(fr) + len(ce),
               "trades": n_trades, "blocks": n_blocks, "orders": n_orders, "signals": n_signals, "fills": n_fills,
               "won": won, "digest": dig.hexdigest(), "day_mean": text(total / n_fills)}
    files = {}
    for name in ("raw-frame-kalshi.jsonl.gz", "raw-frame-kalshi.jsonl.gz.idx", "raw-census-kalshi.jsonl.gz",
                 "raw-census-kalshi.jsonl.gz.idx"):
        with open(root + "/" + name, "rb") as fh:
            files[name] = hashlib.sha256(fh.read()).hexdigest()
    with open(out, "x", encoding="utf-8") as fh:
        fh.write(json.dumps({"figures": figures, "files": files}, sort_keys=True, indent=1) + "\n")
    for k in FIGURES:
        print("reference %-10s %s" % (k, figures[k]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
```
