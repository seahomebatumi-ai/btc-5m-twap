# TZ-62 — KM0, the maker's side of the favourite on Kalshi: does the maker whose resting bid for the favourite a longshot's taker filled at a price in [0.80, 0.95), held to settlement and paying no fee, earn — on seven days no one has read?

**Canonical filename:** `TZ-62-km0-maker.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** Reads of a venue over the network, a gate's arithmetic, a Release's inputs rebuilt
byte for byte, and the first label read of a set no one has read.

**Required System Map revision:** `2026-11-29-g`, which ships with this TZ.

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
note on `research/tz56-k0-favourite.py`; §1; §2.3, the recorder's store and its manifest exception; §2.6, the reward
book's store; §3, the code table's row of `research/tz56-k0-favourite.py`, the units and the trees; §4's row of K0; §5,
its phase table and "What has been read"; §6, the rows `host`, `host identity, for TZ host gates`, `language`, `git
remote`, `egress`, `Kalshi's public API — read by the Architect, 2026-11-22 and 2026-11-27, from his session`, `disk`,
`disk floors and caps, as each code reads them`, `memory`, `process supervision`, `sandbox limit — network`, `GitHub
Releases — the archives' destination`, `sandbox limit — destructive actions` and `harness — background output`; §7
items 60, 63, 77, 82, 84, 87, 91, 93, 95, 96, 105, 118, 119, 120, 124, 131, 132, 137, 138, 144, 150, 151, 154, 156,
167, 174, 175, 177, 188, 191, 201, 202, 204, 205, 214, 221, 222 and 223; §9, rows O2, O3, O7 and O8.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. It reads nothing
of any capture but §0.3's and §3.13's counts and §3.13's manifests (§2 item 2).

**When:** §3.6 and everything after it **no earlier than 2026-11-29 12:00:00 UTC**, epoch `1795953600` — an instant
already past when this TZ was written, which §3.6's command still waits for in its own text and `frame` and `draw`
assert: twelve hours after the last day ends, the instant from which a market of the set is read finalized or counted
out (§1). From §3.1 on, about one and a half to two hours of wall clock, almost all of it the venue's rate limits (§6).

**What this TZ is.** The first step of map §9 row O7, the Boss's standing instruction of 2026-11-29 (map §7 item 222):
the robots improved by the next measurement of a better rule. **K2 buys the favourite at the ask and pays the taker's
fee** — about `0.7` cent a contract of K0's `+4.50` before it (TZ-56a). **Every trade K0 counted has a second side: the
maker whose resting order the taker filled.** This TZ asks of that side what K0 asked of the taker's: on Kalshi's binary
markets closing **2026-11-22 to 2026-11-28**, days no one has read, does the side a maker acquired at a traded price in
`[0.80, 0.95)` within the day before the close — the favourite, bought by a resting bid that a longshot's taker filled —
and held to settlement earn? **The maker pays no fee on a `quadratic` series** (Kalshi's fee schedule, §1), so its money
is its gross. It draws **5,000 members by K0's own rule** under a new salt and reads them **once: EARN, NO EARN or
UNDECIDABLE**, at `1/400` an answer, by K0's two betting tests. **It writes one rule of its own** — the side a trade is
counted on, the maker's — and one exclusion, a series whose makers pay a fee; everything else is TZ-56a's committed
instrument, `research/tz56-k0-favourite.py`, loaded by its SHA-256. **Its rehearsal rebuilds TZ-56a's published Kalshi
reading from TZ-56a's own Release, byte for byte, and then runs the maker's rule over the very same draws against the
Architect's own reference, before any request of the seven days.** Its inputs leave in the Release
**`tz-62-km0-inputs`** (CANON hard rule 16). **An EARN opens a live maker step on Kalshi beside K2; a NO EARN keeps K2 a
taker** (§1, the decisions). Public data alone, no money, no key, no new server; K2's unit and the Kalshi host are not
touched.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz62-work /root/tz62-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz62-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument, staged beside the file it loads

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, and copy TZ-56a's committed
instrument from the same checkout beside it, with this script, verbatim, its one argument the destination:

```
/root/tz04a-env/venv/bin/python -B - /root/tz62-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-62-km0-maker.md"
K0 = "/root/btc-5m-twap/research/tz56-k0-favourite.py"
DEST = sys.argv[1]
WANT = {
    "research/tz62-km0-maker.py": "2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72",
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
assert sorted(found) == ["research/tz62-km0-maker.py"], sorted(found)
with open(K0, "rb") as fh:
    found["research/tz56-k0-favourite.py"] = fh.read()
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
| `research/tz62-km0-maker.py` | 895 | 50,054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` alone, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz62-work/stage/research/tz62-km0-maker.py`, run from `/root/tz62-work` —
every mode asserts that its current directory is the work tree (`main`). It needs the standard library alone, and
`research/tz56-k0-favourite.py` beside it, which it executes from the bytes whose SHA-256 it asserts (`load_k0`): **a
file at any other hash is BLOCKED before any mode runs.**

### 0.2 Fingerprint

`I0 fingerprint` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`, pointed at this TZ's revision and
row counts, and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-11-29-g`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **80** rows each printed in lines, bytes and SHA-256 — **77** `frozen`
rows asserted equal to the map, `research/tz56-k0-favourite.py` among them, **2** `tracked`, **1** `reported`; and the
map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS` or stops at the first mismatch, which is BLOCKED.

### 0.3 Host gate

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
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-rewardbook /root/btc-forensics
find /var/lib/btc-rewardbook -name '*.stream.jsonl.gz' -printf '%s\n' | awk '{s += $1} END {print s + 0}'
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c` prints at least `1`. With H1 this is map §6's
  host identity.
- **H3** — the interpreter prints `3.12.`.
- **H4** — `gh auth status` counts at least `1` login: B-UPLOAD's route (map §6, git remote).
- **Memory gate** — `MemAvailable` at least `157,499,106` bytes (§0.4).
- **Disk gate** — `avail` at least `8,200,000,000` bytes (§0.4).

Any of these six failing is BLOCKED. **The rest is printed and carries no threshold:** the units — §3.3 records them for
G-STILL; `telemetry-watch.service`'s state, on which map §6's headroom is conditional; the reward book's store and the
forensic store, beside `df` (map §2.6, §7 items 175 and 214), and the margin `avail` + the reward book's stream files,
the `find`'s sum, − `7,300,000,000` − `445,535,636`; the worktrees; and the listing of the directory that holds the
session's own, whose UUID directories `I scratch` names live or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`157,499,106`** bytes (`MEM_FLOOR`): TZ-56a's floor, twice its `PEAK_BOUND`,
`65,679,360`, at the host's ratio TZ-37 measured, `1.199` — `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, an identity both
self-tests assert (map §6 memory; §7 items 93, 131 and 156). **Every mode of this file the sandbox can run peaked below
that bound in the Architect's runs under Python 3.12.3 on 2026-11-29** (§1, the path): `selftest` `44,654,592`,
`fingerprint` `34,705,408`, `number` `34,926,592`, `probe` `43,757,568`, `fetch56` `42,668,032`, **`rehearse`
`57,466,880` and `57,458,688`** — TZ-56a's six days framed and 7,935 draws replayed twice — `frame` `54,861,824` and
`draw` `41,779,200` at one day's size, `redraw` `55,615,488`, `score` `36,405,248` and `pack` `36,569,088`; the memory
of TZ-56a's `build_frame`, `run_draws` and `score_venue` does not grow with a listing, a frame or a set of draws (TZ-56a
§0.4). `still`, `scratch`, `verify` and `reclaim` are TZ-56a's code, which peaked on the host at most `58,503,168`, its
two-venue `redraw` (TZ-56a's report, §2.9). Every mode that reads the venue or the set re-reads `MemAvailable` at its
start, again every `60` s below the floor, five reads at most, the last deciding (TZ-56a's `floor_check`, map §7 item
137); glibc's mmap threshold and arena count are TZ-56a's, set when its file is loaded (`MALLOC_TUNED`). Map §6
records the host: `1,002,127,360` bytes in all, one processor; `MemAvailable` read from `223,784,960` to `239,996,928`
at TZ-59b's reads on 2026-11-29 (its report, §2.11).

**Disk.** `/dev/vda2` free at least **`8,200,000,000`** bytes at each such mode's start (`DISK_GATE`), and at least
**`7,400,000,000`** after every 200 replies a source serves and every sorted run or `100,000` frame rows written
(`DISK_FLOOR`, TZ-56a's `disk_check`): the reward book's `STREAM_FLOOR`, `7,300,000,000`, and one slot of its streams at
the cut, `100,000,000` (map §6, disk floors), so nothing this TZ writes can stop the reward book's streams. **The gate's
`800,000,000` above the floor bounds this run's tree, derived here, not TZ-56a's `1,300,000,000`, which bounded two
venues:** the worktree, `21,746,955` bytes in the Architect's copy; TZ-56a's two Kalshi reply files and its score,
`149,439,575`, and their indexes, `103,034`; the rehearsal's rebuilt frame, draws and maker's draws, `33,110,101`,
removed by `rehearse` once G-REHEARSAL holds; the seven days' kept listing replies, about `49,000,000` at TZ-56a's
`59,224` bytes a page over about `118` pages a day; the kept draw replies, about `141,000,000` at TZ-56a's `9,957` bytes
a request over about `14,200` requests, **`273,000,000` at the draws' bound of `20,000`**; the frame, about
`33,000,000` at `155.5` bytes a row over about `212,000` rows, and its sort files while it is built, about `100,000,000`;
the draws file, about `3,000,000` at `286` bytes a draw, `5,720,000` at the bound; the redraw's frame and draws, the
Release's gzipped copies, the logs, and §9's forensic copies of the frame, the draws and the logs, about `41,000,000`
[modelled from TZ-56a's report and the Architect's path, §1] — **about `600,000,000` expected and `740,000,000` at the
draws' bound.** A day's listing at its pages cap, `400`, with every market kept would outgrow the margin, and
`disk_check` BLOCKs it before free space falls below the floor. TZ-59b read `9,144,373,248` bytes free at its closing
read, 12:08:53 UTC on 2026-11-29 (its report, §2.11).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (TZ-56a's `mode_number` under this TZ's number): **NUMBER** — `CryptoTZ/` on
`origin/main` holds `CryptoTZ/TZ-62-km0-maker.md` and no other file whose name begins with `TZ-62-`, and
`CryptoReports/` none (CANON hard rule 2); `FAIL` is BLOCKED. Then `git -C /root/btc-5m-twap ls-remote origin`, into
`logs/05-refs.log`, printed as counts by prefix and every line that differs from map §1's read (map §7 item 177).
**BLOCKED** where `refs/heads/tz-62-km0-maker` or `refs/tags/tz-62-km0-inputs` already exists, or `main` does not
carry revision `2026-11-29-g`.

---

## 1. Why this TZ exists

Function names here are Appendix A's, or TZ-56a's instrument's where written `k0.`.

**The question** — map §9 row O7, its first step: on Kalshi's binary markets closing 2026-11-22 to 2026-11-28, does the
maker who sells the longshot earn — the side a maker acquired at a traded price in `[0.80, 0.95)` within the day before
the market closed, held to settlement, paying no fee? **Why it is asked.** K0 read Kalshi EARN for the taker's side —
`+3.80` cents a contract after the taker's fee, `+4.50` before it, over 5,000 members of the markets closing 2026-11-16
to 2026-11-21 (TZ-56a; map §4, §7 item 205) — and K2 trades it live, at the ask (map §9 O2). On every trade K0 counted,
the favourite changed hands between two traders: the taker, who crossed the spread and paid the fee, and the maker, whose
resting order the taker filled. **A resting bid for the favourite is filled by a taker who buys the longshot,** at the
bid's price and with no fee on a `quadratic` series. Two facts point at that side: Bürgi, Deng and Whelan's makers on
Kalshi earned more than their takers, and CANON §1.8's exploration of 2026-11-12 had the makers against longshot takers
at `+5.0%` [`+2.8`, `+6.7`] and `+7.9%` [`+3.0`, `+12.1`]. Against them, a resting bid is filled when someone wants the
longshot — sometimes because the favourite is about to lose. Only the tape of days no one has read can weigh the two.

**The one rule this TZ adds** (`maker_trade`). Kalshi's public trade names its taker's side, `taker_outcome_side`, and
both sides' prices, summing to 1 (map §6, Kalshi's public API). **The maker acquired the other side, at the other side's
price:** a taker who bought `yes` at `0.12` filled a maker who bought `no` at `0.88`. `maker_trade` turns the taker's
side over and runs `k0.kalshi_trade` on the trade so turned — so block trades, the hold, the band and every assert are
K0's, unchanged; the trade itself is not altered. **The one exclusion** (`km_market`): Kalshi charges makers nothing on
a series whose `fee_type` is `quadratic`, and a maker's fee on `quadratic_with_maker_fees` [Kalshi's TypeScript SDK
3.13.0, `models/series.ts`, read by the Architect on 2026-11-29: `quadratic` the General Trading Fees Table,
`quadratic_with_maker_fees` with the maker fees of its Maker Fees section; not measured]. `km_market` runs
`k0.kalshi_market` — the series' fee terms as the venue states them at the run (map §7 item 201), its fee changes, its
event's overrides and every trade inside the hold, read by the very requests K0 makes — and marks a would-be member
whose series' fee type is not `quadratic` `maker_fee`, a non-member; the maker's fee coefficient it returns is `0`, so
K0's `money` reads the maker's money as its gross. **`rule` switches TZ-56a's `kalshi_trade` and `kalshi_market` to
these two by name** — `k0.run_draws` and `k0.kalshi_market` call them by name — for the draws alone, and restores
TZ-56a's own after any exit.

**The frame — TZ-56a's rule, on seven new days** (`k0.kalshi_class`, `k0.listing_url`, `k0.build_frame`): for each day
`d` of **2026-11-22 to 2026-11-28**, `GET /markets` with `limit=1000`, `min_close_ts=d−3600`,
`max_close_ts=d+86400+3600` and `mve_filter=exclude`, page by page on its `cursor`. A market is a row where it closes in
`[d, d + 86,400)` of one of the seven days and is `binary`, `finalized`, resolved `yes` or `no` and traded (`volume_fp`
above `0`); otherwise it is counted by the first of `outside`, `type`, `status`, `result`, `volume` it fails. **Why the
instant:** a market is read finalized or counted `status` at the frame's read, which waits for 2026-11-29 12:00:00 UTC.
On TZ-56a's six days, of `181,682` finalized traded markets, `0.51`% settled more than 12 hours after their close,
`0.29`% more than 24 and `0.16`% more than 36, and `108` stood unfinalized six days on [measured by the Architect from
TZ-56a's Release, `settlement_ts` against `close_time`, 2026-11-29] — so at the instant the last day's markets lose
about `0.3`% to `status`, the frame under `0.1`%. A market listed more than once is classified at its first listing
alone; a listing that returns a market outside the range it asked for is BLOCKED; the frame is written sorted by day,
key and id; **a day's listing of more than `400` pages, or a frame of more than `100,000` series-days, is BLOCKED**
(`k0.FRAME_PAGES_MAX`, `k0.GROUPS_MAX`). Its **key** is its series, the event ticker before its first hyphen.
**G-FRAME:** every one of the seven days holds rows.

**The draw — TZ-56a's, under its own salt** (`k0.uidx`, `k0.run_draws`): a series and day first, then a market of it,
each uniform, with replacement — draw `k = 0, 1, 2, …` takes group `uidx("TZ-62-KM0", "kalshi", k, 1, groups)` and in it
row `uidx("TZ-62-KM0", "kalshi", k, 2, rows)`, the SHA-256 of `TZ-62-KM0|kalshi|<k>|<stage>`, big-endian, modulo the
count. A drawn market is read once and its result kept for every later draw of it. **A member** is a draw whose series'
fee type K0 reads (`quadratic`, `quadratic_with_maker_fees` or `quadratic_with_combo_maker_fees`), with no series fee
change from a day before the days to two after their last and no override of its event's fee, that has at least one
counted trade, **and whose series' fee type is `quadratic`**; every other draw is a non-member — `fee_type`,
`fee_changed`, `fee_event`, `no_trade` or `maker_fee`. **The draws run until the 5,000th member, at most `20,000` draws**
(`DRAWS_MAX`, TZ-56a's for Kalshi); fewer members is G-SET's BLOCK. The members are independent draws from the seven
days' qualifying markets, each weighed by its group's share.

**A member's trades and money** (`maker_trade`, `k0.agg_add`, `k0.money`): every trade of the market executed in
`[close − 86,400 s, close)` — its `close_time` — whose **maker** acquired a side at a price `p` with `0.80 ≤ p < 0.95`,
block trades out, read by `GET /markets/trades` for the ticker between those instants, every page. **`y`** = the mean
over its counted trades of `1{the side won} − p` — the money a contract of a maker filled at a random one of those
trades and holding to settlement, in `(−1, 1/5]`; the side won where `result` is its side. Each trade counts once,
whatever its size, as in K0. **A label is read only by `rehearse`, of TZ-56a's published set, and by `score`** (§2 item 8).

**The test — TZ-56a's bets, from a capital of `1`** (`k0.score_venue`, `k0.bet_log`, `k0.reading`). `x = (y + 1) /
(6/5)`; the members in draw order, a market drawn twice counted twice.

- **EARN** rejects that the population's mean `y` is at most `0`: the capital `∏ (1 + λᵢ (xᵢ − 5/6))`.
- **NO EARN** rejects that it is at least `δ = 1` cent a contract: the capital `∏ (1 + λᵢ (101/120 − xᵢ))`.
- `λᵢ = min(d / vᵢ, cap)`, `vᵢ = (1/4 + the sum over j < i of (xⱼ − μⱼ)²) / i`, `μⱼ = (1/2 + x₁ + … + xⱼ) / (j + 1)`;
  `d` `1/60`, `cap` `3/5` and `60/19` (`k0.D_E`, `k0.CAP_E`, `k0.D_N`, `k0.CAP_N`) — EARN aiming at `+2` cents, NO EARN
  at `−1` cent, no factor below `1/2`. Every figure at 60 significant digits, every member's money in exact rationals.
- **Read once, at the 5,000th member:** **EARN** where the EARN capital's log reaches `ln 400`, **NO EARN** where only
  the NO EARN capital's does, **UNDECIDABLE** otherwise. **False-reading probability: at most `1/400` an answer**
  (Ville's inequality), exact for the seven days' population the draws sample, the hash being the draw's only chance.
  One venue, one reading: no family-wise doubling.

**Power, before any label — deciding nothing after one** (CANON PART II). The Architect simulated the reading, his own
code: the maker's members of TZ-56a's draws, read by his reference (below) — `4,100` members, mean `y` `+3.87` cents a
contract, standard deviation `0.239` — resampled with replacement, shifted to the alternative and held in `(−1, 1/5]`,
`400` runs a point. **At 5,000 members: EARN `1.000` at a true `+3` cents, `0.887` at `+2`, `0.438` at `+1.5`, `0.035`
at `+1`, `0.000` at `0`; NO EARN `0.993` at `−1` cent and `0.255` at `0`.** At 2,500 members EARN `0.975` at `+3`
cents and `0.555` at `+2`, NO EARN `0.865` at `−1`: 5,000 it is. **Between about `0` and `+1.5` cents a contract the
reading is most often UNDECIDABLE.** In-sample, on a set the Architect read; no datum of KM0.

**The explorations, before this TZ — each in sample, deciding nothing** (CANON PART VI). On TZ-56a's 7,935 Kalshi draws,
re-read from its Release on 2026-11-29 by the Architect's own reference — an implementation of K0's frame, draw, rules
and bets written apart from both instruments, sharing no code with either, which reproduces TZ-56a's published Kalshi
reading to every digit — the maker's side held `4,100` members, `150` draws `maker_fee` and `3,685` `no_trade`; its
members kept `+3.87` cents a contract with no fee, beside the taker's `+3.80` after the fee on K0's own `5,000`; Sports
`2,815` members at `+4.65`, Climate and Weather `357` at `+3.25`, Crypto `240` at `+4.89`, Entertainment `59` at
`−12.98`. On 2026-11-12, the path's `300` members by this TZ's code kept `+1.64` cents (§1, the path). These framed the
power and nothing else: no constant of this TZ was tuned on them, and their days are outside its set.

**What a reading is, and is not.** EARN says that the seven days paid the favourite's makers, beyond what the draws'
chance explains — every maker's fills on those days, at the prices and instants the takers chose, not the fills a bot of
ours would get from its place in a queue: a quote of ours at the touch kept nothing on Polymarket where the makers' pool
earned (CANON §1.5, W0 and W1), and a replay that held the book fixed earned where our live quotes lost (L1). **So an EARN
opens a live step, which measures our own fills, and opens nothing else.** It does not remove what moved every market of
a week together. `score` prints, barred, the money by day, on the trades at least `300` s before the close, on members
whose makers bought both sides and one, and by category of at least 30 — so that the verdict sees where the money is.

**The decisions, fixed now, before any of the seven days is read** (map §7 item 223): **EARN** — the maker's live step
on Kalshi opens, its own TZ: resting bids for the favourite at the minimum size with a fixed loss limit, on `quadratic`
series, held to settlement, designed so that K2's rule and its reading stand unchanged (CANON PART II; map §7 item 222);
**NO EARN** — the maker's side of the favourite closes on Kalshi, and K2 stays a taker; **UNDECIDABLE** — closes
nothing and admits nothing: no maker step, and a later look continues this sequence only by a TZ of its own, on days no
one has read. **K2 runs on whatever this reads.**

**The venue, read by the Architect on 2026-11-29** (map §7 item 87): Kalshi's API answered his session — the historical
cutoff for markets and trades `2026-09-30`, before every day of the set, which `k0.kalshi_open` asserts; the series fee
changes `17,840` bytes at SHA-256 `c13cb76f…`, the same bytes as TZ-56a's probe of 2026-11-27, so no series' fee has
changed since; the event fee overrides none, `36` bytes at `4d755a11…`, the same; and the maker's fee by fee type, from
Kalshi's SDK as above. Kalshi's member agreement restricts members located in Poland; its public data answers the
capture host all the same — TZ-56a's probe and its runs (map §7 item 202) — and §3.4's probe reads it first again.

**The path, proved by the Architect on 2026-11-29, from 15:59 to 16:16 UTC**, under Python 3.12.3, against a copy of
`main` at `b9d7aeb` with this revision's map and this TZ's draft committed on it — its Appendix A the one below — and a
local `origin`: first the whole path at one day's size, on a test copy of this file that changed only the days, the
instant, the salt, the count, the branch, the tag and the work tree — 2026-11-12, read already, 300 members — `frame`
`28,563` rows from `103` pages in `50` s, `draw` `624` draws, `300` members, `8` `maker_fee` and `316` `no_trade`,
`1,139` requests in `543` s, `85` `429`s waited out, `redraw` 2 of 2 byte for byte, `score` twice and `pack` twice the
same bytes; then this file from a new work tree, as §0 and §3 run it: §0.1's script, both files at their hashes;
`fingerprint` — `FINGERPRINT PASS`, 77 of 77 `frozen` rows equal; `number` — `NUMBER PASS - 2 of 2`; §3.1's branch;
`selftest` — TZ-56a's `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 37 of 37 checks`, in `2` s; `probe` —
`G-PROBE PASS: 6 of 6`, one `429` waited out; `fetch56` — TZ-56a's three assets by their SHA-256, `149,439,575` bytes in
`5` s; **`rehearse` — `G-REHEARSAL PASS: 15 of 15 figures` in `142` s**, as in an earlier run of this file at `139` s.
Its rates and peaks are §0.4's and §6's.

**What this TZ decides.**

1. **The instrument**, `research/tz62-km0-maker.py`, on the branch `tz-62-km0-maker`; `main` carries it once the Boss
   merges after the verdict.
2. **TZ-56a's Kalshi reading rebuilt from its Release, byte for byte, and the maker's rule over its very draws equal to
   the Architect's reference** — and only then any request of the seven days.
3. **The frame and the draws on disk under their SHA-256 in `state.json`, rebuilt from their kept replies byte for byte,
   and the instrument's commit on `origin`** — and only then the labels, read once a run by `score`.
4. **KM0's reading**, and through the decisions above the maker's next step on Kalshi.
5. **The Release `tz-62-km0-inputs`** on a lightweight tag at the instrument's commit: the seven days' frame and draws,
   every reply kept and the score, verified by name, size, digest and a full anonymous download.
6. **Nothing on the host is touched** but this TZ's tree, the forensic store by exclusive create, and the directories
   earlier sessions left (§9).

**Data hygiene** (map §7 item 96). **No trade or result of a market of the set has been read by anyone:** of Kalshi's
markets closing 2026-11-22 to 2026-11-28, no TZ and no session of the Architect has read a trade or a result (map §5).
Three artifacts touch their edges, and none read an outcome of the set: TZ-56a's Release holds its listing of
2026-11-21, which reached an hour past that day and so returned the documents of markets closing before 01:00 UTC on
2026-11-22 — each counted `outside` by `k0.kalshi_class` before its `result` is looked at, by TZ-56a's run, by this TZ's
rehearsal and by the Architect's reference alike, and printed by no line; TZ-58's and the Architect's selections of
2026-11-28 read quotes alone of the open markets closing 2026-11-28 to 2026-12-01 — no trade and no result (map §5); and
K2's unit, whose first position was bought at 11:50:53 UTC on 2026-11-29, trades markets ending from then on. Every
constant of this TZ — the days, the instant, the salt, `NEED`, the one rule, the one exclusion and the decisions — was
fixed on TZ-56a's reading, the explorations above and the CANON alone. §2 bars any read of the seven days outside the
instrument's modes.

**Map item 214's duty, and item 188's watch** (CANON PART VI, the fifth rule). Item 214 left the Architect two decisions
"before the next TZ that writes a frame — TZ-60"; this TZ now precedes TZ-60 and writes a frame, so they are taken here,
before it was written, and recorded in map revision `2026-11-29-g` (map §7 item 214): **the reward book stops** — the L
and H tracks it served are closed (CANON PART II), and it holds memory beside every measurement TZ's floor on this host
— by TZ-60, the next TZ on the capture host, before its frame; **no forensic file moves yet** — with the reward book
stopped its floor binds nothing, and the next, the recorder's `2,000,000,000` bytes free, stood `7,144,373,248` below
the free space TZ-59b read at its close. **This TZ does not carry the stop, with its reason:** its own room is the
`800,000,000` bytes §0.4 derives above a floor its writes keep, and TZ-59b's closing read left `944,373,248` above this
gate. Item 188 asks the first TZ on the capture host after 2026-11-30 00:00 UTC whether the recorder's settlement feed
still records; **§3.13 reads it** from the manifests of the intervals since that instant — none where this TZ runs
before it, and then TZ-60 reads it.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz62-km0-maker.py` — new, byte for byte Appendix A's, on branch `tz-62-km0-maker`, then a pull request.
   Not merged by the Executor.
2. `CryptoReports/TZ-62-km0-maker-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; **and, by B-UPLOAD alone, the Release on the lightweight
tag `tz-62-km0-inputs` at the instrument's commit**, published and not the latest, with §3.10's assets — **the named
exemption to items 8 and 10:** they carry the seven days' prices, results and every reply, because publishing a
reading's inputs is CANON hard rule 16.

**Host paths it may write:** `/root/tz62-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); and in the
primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/` for the
report. **Host paths it removes, under §9 alone:** `/root/tz62-work/` with its worktree, and the directories `I scratch`
names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — `/var/lib/btc-recorder`,
   `btc-chainbook`, `btc-pairbook`, `btc-rewardbook`, both archives' state, `/var/lib/adv3-bot`, `/etc/adv3-bot`,
   `/var/lib/liq-guard` and `/etc/liq-guard`: both audit hooks refuse every open and listing there (`policy`,
   `k0.policy`); only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.13's repeat of them read those roots — **and
   §3.13's read of the recorder's manifests**, the named exemption: the listing of
   `/var/lib/btc-recorder/btc-updown-5m/` and each `manifest.json` of an interval opening at or after 2026-11-30
   00:00:00 UTC, of which it prints counts alone — the manifest exception of map §2.3.
3. **No unit is signalled, started, stopped, enabled, disabled or changed.** `systemctl show`, `is-enabled` and
   `is-active` are this TZ's reads of a unit, and `journalctl -u` and `/var/log/apt/history.log` its reads of why one
   changed, at §3.13 alone. **Nothing on the Kalshi host or the live host is touched, read or reached.**
4. `/root/tz04a-env/`, `/root/tz01-env/` and every tree of map §3 are not modified; `/root/btc-forensics/` only by §9's
   exclusive create.
5. **Requests:** `api.elections.kalshi.com`, anonymously, through `k0.Net.get` and its headers `User-Agent:
   btc-5m-twap-tz62`, `Accept: application/json`, `Accept-Encoding: gzip`, in `probe`, `frame` and `draw` alone;
   `github.com` and its download hosts in `fetch56`, and `api.github.com`, `github.com` and its download hosts in
   `verify`, anonymously; `git` against `origin`; `gh` for the pull request, git's credential and B-UPLOAD. **No other
   request — no Polymarket request, no authenticated venue call, no order, no key of any venue — and no read of the
   seven days by any command but the instrument's modes.** These bind every request of the session, the Executor's own
   included (map §7 item 77).
6. **No process** but `git`, `systemctl` and `stat` from the instrument (`policy`); the shell's own commands as §0, §3
   and §9 name them.
7. Nothing is pushed to `main` except the report of item 2.
8. **No label of the set is read before the frame and the draws are on disk under the SHA-256 `state.json` records,
   G-REHEARSAL's PASS is recorded there, and the instrument's commit is on `origin`** — `score` asserts all three
   (`label_gate`). A label is a Kalshi market's `result`. Exemptions, each named because the body needs it: (a) `frame`,
   which keeps a market as a row only where it resolved to one side, keeps every reply verbatim and writes each row's
   label into the frame file uninterpreted — `draw` never reads a row's label; (b) `rehearse`, which reads the labels of
   TZ-56a's set, published in TZ-56a's Release and read by TZ-56a's `score`; (c) `score`, which reads the set's labels
   once a run, each run a line of the read ledger.
9. **The fail-fast stops the draws** where after its 300th draw the time to 5,000 members projects past `10,800` s
   (`k0.run_draws`) — BLOCKED.
10. **No single market's or trade's price, size or result is printed or written outside `/root/tz62-work/`** but in the
    Release: the instrument prints sums over a frame, a day, the members, a subset of them or a category of at least
    30 — TZ-56a's `score_venue` filters its categories alone, and a barred cell of a day, of the slow trades or of the
    members whose makers bought both sides or one, if under 30, is printed and the report names it so. **This binds the
    Executor's own reads** (map §7 item 118): no file under `run/`, `rehearsal/`, `redraw/` or `release/` is printed,
    whole or in part, by any command but the instrument's modes and `sha256sum`, `stat`, `wc` and `du`; `state.json`,
    the read ledger, `release-set.json`, `verify.json` and every file under `logs/` may be printed.
11. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz62-work/wt/research/tz62-km0-maker.py` is written
**`I`**; a mode is `I <mode>`, run from `/root/tz62-work`. The worktree's `research/` holds TZ-56a's file at its frozen
hash (map §0), which `I` loads beside itself. Every command's output goes to `logs/`, one file per step, and is quoted in
the report. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its `worktree
remove`; **on a BLOCK or a FAIL after it**, the run goes to §3.13 and §9, skipping every step that needs a PASS it lacks.

**Where the session's permission classifier refuses a command of a block named B-…**, the Executor prints the block
unchanged, the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it through the reads
this TZ names — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and 144).

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-62-km0-maker /root/tz62-work/wt origin/main
install -m 0644 /root/tz62-work/stage/research/tz62-km0-maker.py /root/tz62-work/wt/research/tz62-km0-maker.py
sha256sum /root/tz62-work/wt/research/tz62-km0-maker.py /root/tz62-work/wt/research/tz56-k0-favourite.py
git -C /root/tz62-work/wt add research/tz62-km0-maker.py
git -C /root/tz62-work/wt commit -m "TZ-62: KM0, the maker's side of the favourite on Kalshi - research/tz62-km0-maker.py"
git -C /root/tz62-work/wt push -u origin tz-62-km0-maker
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-62-km0-maker
```

`sha256sum` prints §0.1's two hashes; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-62-km0-maker`, its title the commit's.

### 3.2 The self-test

`I selftest` into `logs/32-selftest.log`: TZ-56a's checks on this host first, under this TZ's work tree and TZ-56a's
own disk gate — **`SELFTEST PASS: 67 of 67 checks`** — then this file's — **`SELFTEST PASS: 37 of 37 checks`**; no
request (§7 V3).

### 3.3 The units, and the directories beside this session

`I still` into `logs/33-still.log` records the five units' `MainPID`, `NRestarts` and `ActiveState`. Then
`I scratch "$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above
`$S` — names each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for
the earlier ones alone, one paste:

```
cd /root/tz62-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz62-work/wt/research/tz62-km0-maker.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 G-PROBE

`I probe` into `logs/34-probe.log` (`mode_probe`): one request per Kalshi endpoint the run reads, through TZ-56a's
`Net.get` with this TZ's headers — the historical cutoff, a listing page and a trades page of 2026-11-12, read already,
one series, and both fee-change lists, the very requests TZ-56a's probe made — each asserted served `200` and parsed with
its keys, its bytes, SHA-256 and the request's headers printed, the cutoff printed whole. **`G-PROBE PASS: 6 of 6`**;
any refusal is BLOCKED and printed in the venue's words (map §7 item 191) — Kalshi refusing this host's address among
them (§7 item 202). No request of the seven days.

### 3.5 G-REHEARSAL — TZ-56a's Kalshi reading, rebuilt from its Release, and the maker's rule over its draws

`I fetch56` into `logs/35-fetch56.log` (`mode_fetch56`): TZ-56a's three Kalshi inputs from its Release
`tz-56a-k0-inputs`, anonymously — its frame's and its draws' kept replies and its score — each asserted by its size and
SHA-256, the kept replies indexed for TZ-56a's `Sink`. **`FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and
SHA-256`.** Then `I rehearse` into `logs/35-rehearse.log` (`mode_rehearse`), no request. **First, under TZ-56a's rule:**
TZ-56a's `venue_phase` rebuilds its Kalshi frame and draws under `rehearsal/` from those replies alone, under TZ-56a's
days, salt and counts, and TZ-56a's `score_venue` scores them; nine figures, each printed beside TZ-56a's — the frame's
rows, its series-days, its other rows by reason, the draws considered, the members, the draws' label-free SHA-256, the
frame's and the draws file's SHA-256, and the score's document equal to TZ-56a's published `tz56a-score.json`'s Kalshi
part whole. **Then, under the maker's rule:** `k0.run_draws` over the same frame and the same kept replies, under
TZ-56a's salt, `k = 0` to `7,934` — TZ-56a's draws, which ask the very requests TZ-56a kept, every one asserted consumed
— and `k0.score_venue` over them; six figures, each printed beside the Architect's reference's on the same bytes — the
draws, the maker's members, the draws by reason, the draws' label-free SHA-256, the members' money before any fee summed
exactly, and both log capitals to six decimals. **`G-REHEARSAL PASS: 15 of 15 figures`**; any difference is BLOCKED.
The three rebuilt files are then removed, their SHA-256 recorded in `state.json` — TZ-56a's bytes, which its Release and
the forensic store keep, and the maker's draws, which anyone rebuilds from the Release. About two to four minutes.

### 3.6 The frame — G-FRAME

```
cd /root/tz62-work && while [ "$(date -u +%s)" -lt 1795953600 ]; do sleep 60; done; date -u
```

It runs in the background where the instant is more than five minutes away, its output read until it prints the date;
then `I frame` into `logs/36-frame.log` (`mode_frame`), **in the background** (the harness's own; map §6, harness), the
log read until its last line. It frames Kalshi over the seven days, every reply kept in `run/raw-frame-kalshi.jsonl.gz`
before it is used. **Where the process ends before its last line** — the session's restart, a dropped connection — **`I
frame` is run again, appending to the same log:** it replays every reply it kept, asserting each answers the very
request it makes, cuts off a reply cut short, and goes on from there (`k0.Source`). **`G-FRAME PASS`**: every one of the
seven days holds rows. About four to seven minutes (§6).

### 3.7 The draws — G-SET

`I draw` into `logs/37-draw.log` (`mode_draw`), in the background, run again on an early end exactly as §3.6. The
draws under the maker's rule to 5,000 members, every reply kept in `run/raw-draw-kalshi.jsonl.gz`; the draws written to
`run/draws-kalshi.jsonl` and its SHA-256 to `state.json`. **`G-SET PASS: 5000 members`.** The fail-fast (§2 item 9)
prints its projection after the 300th draw. About one to one and a half hours (§6).

### 3.8 DETERMINISM — the frame and the draws again, from the kept replies alone

`I redraw` into `logs/38-redraw.log` (`mode_redraw`): no request; the frame and the draws rebuilt from the kept replies
under `redraw/`, the draws under the maker's rule, each file's SHA-256 equal to the one `frame` and `draw` wrote and
`state.json` records. **`DETERMINISM PASS: 2 of 2`.**

### 3.9 The score, twice

`I score` into `logs/39-score-1.log`, then again into `logs/39-score-2.log` (`mode_score`): `label_gate` first; the
maker's members, the draws by reason, their mean money a contract and the maker's fee, `0`, asserted; both log capitals
beside `ln 400`, and the reading; the barred line; `run/score.json` written by the first run and asserted byte for byte
by the second (**DETERMINISM**). The report prints the instant §3.1's push reached `origin` beside the instant of
`score`'s first run (map §7 item 63).

### 3.10 The pack

`I pack` into `logs/310-pack-1.log`, then again into `logs/310-pack-2.log` (`mode_pack`): the Release's five assets
under `release/` — the frame and the draws gzipped, the two kept-reply files and the score as they are — each name,
bytes and SHA-256 printed, `release-set.json` and `release-notes.md` written by the first run and asserted byte for byte
by the second. TZ-56a's inputs are not re-published: they are its Release's, named in the notes.

### 3.11 B-UPLOAD — the Release

One paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz62-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-62-km0-maker | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-62-km0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-62 KM0 inputs" --notes-file release-notes.md --latest=false >> logs/311-upload.log 2>&1 && gh release upload tz-62-km0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz62-* >> logs/311-upload.log 2>&1; echo "exit=$?" >> logs/311-upload.log; date -u >> logs/311-upload.log
```

`exit=0` and its date. B-UPLOAD sits inside the run at the point that needs it, never before `EXECUTE` (map §7 item
132). A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one paste, and
nothing else; the Release is never deleted.

### 3.12 G-TAG, G-UPLOAD and G-DOWNLOAD

At least `120` s after B-UPLOAD's date (map §6, GitHub Releases), `I verify` into `logs/312-verify.log` (TZ-56a's
`mode_verify`, pointed at this TZ's tag and set), with no credential: the Release on `tz-62-km0-inputs` holds the five
assets by name, size, `uploaded` state and `sha256:` digest, none beyond them; each downloads anonymously to its set's
bytes and SHA-256; the tag on `origin` is lightweight at the pack's commit. **`G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS:
5 of 5 … G-TAG PASS`**, `verify.json` written.

### 3.13 The units again, and the closing reads

`I still` into `logs/313-still.log`: **G-STILL** — the five units' `MainPID`, `NRestarts` and `ActiveState` as §3.3
recorded them; a change is FAIL, printed, its cause read from `journalctl -u <unit> --since <§3.3's instant>` and
`/var/log/apt/history.log`'s last 40 lines into the same log (map §7 item 120's rule), and changes no reading. Then
§0.3's commands again into `logs/313-host.log`, and `git -C /root/btc-5m-twap ls-remote origin` as §0.5 prints it.
**Then the recorder's settlement feed since 2026-11-30 00:00:00 UTC** (map §7 item 188), counts alone, into
`logs/313-recorder.log`:

```
cd /root/tz62-work && date -u >> logs/313-recorder.log && /root/tz04a-env/venv/bin/python -B - >> logs/313-recorder.log 2>&1 <<'EOF'
import json, os
root = "/var/lib/btc-recorder/btc-updown-5m"
t0s = sorted(int(n) for n in os.listdir(root) if n.isdigit() and int(n) >= 1795996800)
rows = []
for t in t0s:
    p = os.path.join(root, str(t), "manifest.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            s = json.load(fh)["streams"]
        rows.append((t, s["twap60"]["messages"], s["chainlink"]["messages"], s["binance"]["messages"]))
print("intervals from 1795996800: %d, with a manifest: %d" % (len(t0s), len(rows)))
print("twap60 > 0: %d, chainlink > 0: %d, binance > 0: %d" % tuple(sum(1 for r in rows if r[i] > 0) for i in (1, 2, 3)))
for r in rows[:3] + rows[-3:]:
    print("T0 %d twap60 %d chainlink %d binance %d" % r)
EOF
```

It prints the intervals opening since that instant, those with a manifest, how many of them hold any `twap60`,
`chainlink` and `binance` message, and the first and last three intervals' counts — no price, no outcome. Where this
TZ runs before that instant it prints `0` intervals, and TZ-60 reads it.

---

## 4. The gates — fixed here, before any of their data exists

### 4.1 G-REHEARSAL

**TZ-56a's Kalshi set, read already and published — nine figures**, computed by TZ-56a's committed code from TZ-56a's
published kept replies under this TZ's paths, **equal to TZ-56a's report and Release**: the frame's `181,682` rows in
`3,909` series-days, its other rows `outside` `17,313`, `result` `3,261`, `status` `108` and `volume` `438,385`; the
draws `7,935` considered and `5,000` members; the draws' label-free SHA-256 `2b464744…97136a`; the frame's
`c2e97ad8…7a200c8` and the draws file's `96943fd7…3eb3812`; and the score's document equal to `tz56a-score.json`'s Kalshi
part, whose capitals print `EARN 67.938691, NO EARN -109.053683`. **The maker's rule over those very draws — six
figures**, each equal to the Architect's reference on the same bytes (§1, the explorations): the draws `7,935`; the
maker's members `4,100`; the draws by reason `{"None": 4100, "maker_fee": 150, "no_trade": 3685}`; the draws'
label-free SHA-256 `5edfe234…eef462b`; the members' money before any fee, summed exactly, the fraction `MAKER_WANT`
carries; and the log capitals `38.233901` and `-55.260979`. **PASS: 15 of 15 equal.** It proves that this TZ's paths,
headers and overrides leave TZ-56a's rules exactly as they ran, that the rule's switch leaves the requests K0 makes
unchanged, and that `maker_trade` and `km_market` count what an implementation written apart counts. **It reads kept
replies a Release holds, never the venue:** two programs that read the same bytes see the same venue (map §7 item 204's
rule). **The sets it reads are explorations** (CANON PART VI): it moves no gate of this TZ.

**The Architect's runs, 2026-11-29, Python 3.12.3:** `fetch56` `149,439,575` bytes in `5` s; `rehearse` `G-REHEARSAL
PASS: 15 of 15` in `139` and `142` s, this file both times.

### 4.2 G-PROBE — `6 of 6` endpoints served `200` and parsed (§3.4).

### 4.3 G-FRAME — every one of the seven days holds at least one row (§3.6).

### 4.4 G-SET — `5,000` members within `20,000` draws; the fail-fast of §2 item 9 not tripped (§3.7).

### 4.5 DETERMINISM — `redraw`'s two files and `score`'s and `pack`'s second runs, byte for byte (§3.8 to §3.10).

### 4.6 KM0's reading — one reading, at the 5,000th member

| reading | where |
|---|---|
| **EARN** | the log of the EARN capital over the 5,000 members at or above `ln 400` = `5.991464547107981986870447152285081551353203245978056460308015820921932` |
| **NO EARN** | not EARN, and the log of the NO EARN capital over the 5,000 at or above `ln 400` |
| **UNDECIDABLE** | neither |

**`α = 1/400` an answer**, by Ville's inequality (§1). Power at 5,000 members, the Architect's simulation (§1): EARN
`0.887` at a true `+2` cents a contract and `0.438` at `+1.5`; NO EARN `0.993` at a true `−1` cent. **Power sized this
look before any label; it decides nothing once one is read** (CANON PART II; map §7 item 60). Then §1's decisions.

### 4.7 G-UPLOAD, G-DOWNLOAD and G-TAG — `5 of 5` by the API's record, `5 of 5` by download, the tag lightweight at the
pack's commit (§3.12).

### 4.8 G-STILL — the five units unchanged from §3.3 to §3.13; recorded, reading nothing.

---

## 5. The instrument

`research/tz62-km0-maker.py`, Appendix A, standard library alone, Python 3.12. Its modes are its docstring's. **It writes
one of K0's rules anew — the side a trade is counted on — and one exclusion, and nothing else of K0's:** `load_k0`
executes TZ-56a's committed instrument from the bytes whose SHA-256 it asserts, `7241a14a…335db` — a `frozen` row of map
§0 — and points that code at this TZ: its work tree, state, ledger and Release paths, its branch, tag, headers, map
revision, row counts, number and disk gate. Every venue request is TZ-56a's `Net.get` — one at a time, at least `0.25`
s apart on Kalshi, gzip asked and undone, `429` and `5xx` and a dropped connection asked again after the venue's reset
hint or `2^try` s, twenty tries at most, any other refusal BLOCKED in the venue's words; every reply is kept by
TZ-56a's `Sink` before it is used and replayed by its `Source`, each asserted to answer the very request the code makes;
the frame is `k0.build_frame`, the draws `k0.run_draws`, a market's read `k0.kalshi_market`, the trades' checks
`k0.kalshi_trade`, a member's money `k0.money`, the bets `k0.bet_log`, the reading `k0.reading` and the score
`k0.score_venue` — §1's rules, unchanged.

**Its own code is the maker's rule and its plumbing:** `maker_trade` runs `k0.kalshi_trade` on the trade with its
taker's side turned over; `km_market` runs `k0.kalshi_market` and marks a would-be member of a series whose makers pay a
fee `maker_fee`, its fee coefficient `0`; `rule` switches TZ-56a's two names to these for `draw`, `redraw` and the
rehearsal's maker pass, and restores TZ-56a's own on any exit; `fetch56` downloads TZ-56a's three Kalshi inputs by their
SHA-256 and writes the index of their gzip members that TZ-56a's `Sink` keeps beside a file (`member_ends`,
`write_index`); `rehearsal_figures` rebuilds TZ-56a's frame, draws and score through `k0.venue_phase` and
`k0.score_venue`, then runs the maker's draws over the same replies and sums their money (`gross_sum`); `compare` prints
each figure beside its expectation. **Two audit hooks govern the process:** TZ-56a's, installed when its file is loaded
and given, mode by mode, the TZ-56a mode whose rights this one needs (`K0_MODE`: `fetch56` runs under `verify`'s,
`rehearse` under `redraw`'s), and this file's own, `policy`, which refuses every open, listing, request and process §2
does not give the running mode — both must allow an event. Every mode prints its peak, glibc's settings and both hooks'
refusals on every exit (map §7 item 151). **Every draw considered, member or not, is a line of the draws file with its
reason, in order, published in the Release** — the population disclosed whole (map §7 item 105); the logs print its
counts.

**Its self-test** runs TZ-56a's 67 checks first, on this host, under this TZ's work tree and TZ-56a's own disk gate —
`k0_floors`, since TZ-56a's checks assert its gate's arithmetic — and then its own 37: TZ-56a's file by its SHA-256 and
every override in place; the floors; the days, the instant and the salt against `datetime` and `hashlib`; both hooks'
answers by mode; the maker's side, band, hold and block trades on literal trades, the trade unaltered, a side that is
neither refused; the rule's switch and its restore after an exception; **TZ-56a's synthetic Kalshi world with every
trade's taker side turned over, whose makers' sums under this file's rule equal TZ-56a's takers' sums on the world as
it is, draw for draw, the money its gross**; a series whose makers pay a fee counted `maker_fee`; the comparison; the
index of a kept-reply file equal to the one TZ-56a's `Sink` writes, a member cut short refused; TZ-56a's three assets
left to its Release by `reclaim`; the Release's five assets; the number; the figures' shapes.

---

## 6. Cost

At the populations' upper bounds, from TZ-56a's run on the host on 2026-11-27 (its report, §2.3 and §2.4) and the
Architect's runs of 2026-11-29 (§1, the path). **The listing's pages a day:** Kalshi `106` to `125` on 2026-11-16 to
2026-11-21, `693` in all, and `103` to `138` on 2026-11-08 to 2026-11-15, the Sundays the largest (map §6); the seven
days here run Sunday to Saturday, 2026-11-26 the United States' Thanksgiving — about `830` pages expected.

| step | requests | wall clock | compute | at its bound |
|---|---|---|---|---|
| `probe` | 6 | under 30 s | under 1 s | one to three `429`s waited out on the Architect's shared address |
| `fetch56` | 3 downloads | about 15 s | about 5 s | `149,439,575` bytes; `5` s on 2026-11-29 |
| `rehearse` | 0 | about 2 to 4 min | the same | TZ-56a's `693` frame replies and `10,886` draw replies replayed twice, `181,682` rows sorted; `139` and `142` s on 2026-11-29 |
| `frame` | about 830 | about 4 to 7 min | about 1 min | TZ-56a's `693` pages in `211` s on the host, the path's `103` in `50` s; `FRAME_PAGES_MAX` `400` a day, `2,800` pages, about `14` to `19` min at those rates — the disk floor BLOCKs a frame that large before it is whole (§0.4) |
| `draw` | about 14,000 | about 60 to 90 min | under 5 min | `20,000` draws, about `27,400` requests at TZ-56a's `1.37` a draw: about `1.9` h at its host's `0.253` s a request; at the path's `0.477`, its `429`s' waits included, `3.6` h, which the fail-fast stops first; TZ-56a's bound with no network `97` s |
| `redraw` | 0 | about 2 to 3 min | the same | every kept reply parsed once more, the frame sorted again |
| `score` ×2 | 0 | under 1 min each | under 1 min each | `5,000` members' two capitals at 60 digits and the barred figures |
| `pack` ×2 | 0 | under 1 min each | under 1 min each | the frame gzipped a megabyte at a time |
| `verify` | 2 API, 5 downloads | under 3 min | under 1 min | about `190,000,000` bytes, `330,000,000` at the draws' bound, at map §6's `13,000,000` a second |
| `reclaim` | 0 | under 1 min | under 1 min | at most `800,000,000` bytes, the gate's margin |

**The fail-fast:** the draws projected past `10,800` s after their 300th (`k0.run_draws`), from their own draws and
members so far — at TZ-56a's host rate, `179` s for its first 300 draws, and the maker's members of the rehearsal's
pass, `158` in its first 300, it would project about `9,490` draws and `5,660` s; at the host's rate and the path's
members, `139` in 300, about `10,790` draws and `6,440` s. **At the path's own rate it would trip** — `303` s for its
first 300 draws, about `10,900` s — but that rate is the Architect's shared address's: `85` `429`s in `1,139` requests,
each waited out about `2.9` s, where TZ-56a's host met none in its `693` Kalshi pages and `10,886` draw requests (its
report, §2.3 and §2.4). A trip is BLOCKED (§2 item 9). **No step reaches `3,600` s of compute**; the wall clock is the
venue's rate limits, and every step that waits on them resumes from its kept replies.

**What could BLOCK, and where:** a refusal of the venue or of GitHub (§3.4, §3.5 or later, in its words); an asset of
TZ-56a's Release at another size or hash; any of the rehearsal's fifteen figures, or its maker's pass asking other
requests than TZ-56a kept; a listing past its pages cap or the frame past `100,000` series-days; a day without rows;
fewer than 5,000 members in `20,000` draws; the fail-fast; Kalshi's historical cutoff reaching into the days
(`k0.kalshi_open`); a series that does not answer as its key; any replay that answers another request; the label gate;
any determinism; the Release's proof. **Each is BLOCKED where it stands; nothing is retried but a mode run again to
resume.**

---

## 7. Validation

Every check is an assert of the mode named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-11-29-g; anchors 6 of 6, 4 re-derived; rows 80: frozen 77 of 77 equal, tracked 2, reported 1` |
| **V2** | §0.5 | `I0 number` | `NUMBER PASS - 2 of 2` |
| **V3** | §3.2 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 37 of 37 checks`; `opens, requests and processes refused: 0` |
| **V4** | §3.4 | `I probe` | `G-PROBE PASS: 6 of 6 endpoints served and parsed` |
| **V5** | §3.5 | `I fetch56`, `I rehearse` | three `fetched` lines and `FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256`; fifteen `G-REHEARSAL … equal` lines, the capitals line `EARN 67.938691, NO EARN -109.053683`, three `removed` lines, and `G-REHEARSAL PASS: 15 of 15 figures - 9 equal to TZ-56a's published Kalshi reading, 6 to the reference's maker figures over the same draws` |
| **V6** | §3.6 | `I frame` | `now <the run's instant>Z, at or after 2026-11-29T12:00:00Z`; each day with its pages and markets listed; the rows by day, seven days each above 0; `G-FRAME PASS: every one of the seven days holds rows` |
| **V7** | §3.7 | `I draw` | the projection line; `G-SET PASS: 5000 members` |
| **V8** | §3.8 | `I redraw` | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` |
| **V9** | §3.9 | `I score` twice | `label gate: …`; `kalshi maker: 5000 members of …`, its fee `0.000000000000`; the capitals' line; the barred line; `KM0, the maker's side of the favourite on Kalshi: <reading>`; the second run `unchanged …score.json` |
| **V10** | §3.10 | `I pack` twice | five `asset` lines; `PACK: 5 assets, …`; the second run's `unchanged` lines |
| **V11** | §3.11 | B-UPLOAD | `exit=0` and its date |
| **V12** | §3.12 | `I verify` | five `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 … G-TAG PASS: tz-62-km0-inputs at <commit>` |
| **V13** | §3.13 | `I still`, the recorder's read | `G-STILL PASS` or `FAIL` with its cause; `intervals from 1795996800: …`, recorded, not asserted |
| **V14** | §9 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: …`; `tz62-work exit=1` |
| **V15** | every mode | its last lines | `peak memory of this run: <n> bytes`, recorded, not asserted; `malloc tuned: True`; `opens, requests and processes refused: 0` |

---

## 8. The report

The contract's §8, and in its `## 2. Measurements`: `fetch56`'s three assets and the rehearsal's fifteen figures; the
frame — rows, groups, the others by reason, pages and rows by day; the draws — considered, members, markets fetched,
reasons, requests, retries, the time; the score's every line, the barred one under its own heading; the Release's
assets; the recorder's read of §3.13. In `## 4. Gate`: §4.6's table filled — both log capitals at the 5,000th member to
six decimals, the mean money a contract to four, the reading — and §1's decision it takes. Every figure is quoted from a
log line the instrument printed (map §7 item 82). The report names by SHA-256 `state.json`, `release-set.json`,
`verify.json` and `run/score.json`.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.13 has run:

1. **The report's draft**, `CryptoReports/TZ-62-km0-maker-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites — `state.json`, `release-set.json`, `verify.json` and `run/score.json` among them.
2. **`I reclaim /root/tz62-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports in
   `CryptoReports/` name by hash — the draft counts — or keep by name — `state.json`, `read-ledger.jsonl`,
   `release-set.json`, `verify.json`, `release-notes.md` and every file under `logs/` — copied into
   `/root/btc-forensics/` as `tz62-work--<path with / as -->` by exclusive create and its hash checked, **but a file a
   public Release holds by that hash, which is named with its asset and left to it** (map §7 item 167) — this TZ's five,
   and TZ-56a's three under `rehearsal/`, `R release … is tz-56a-k0-inputs/…`. The rehearsal's rebuilt files are gone by
   §3.5. The worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **No `reclaim`'s output is
   filtered** (map §7 item 119): `RECLAIM PASS`.
3. **B-RECLAIM-OWN**, one paste, its output into the scratchpad — the one exception of §0.0 — and quoted whole in the
   report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz62-work/wt && rm -rf /root/tz62-work && test -e /root/tz62-work; echo "tz62-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `exit=1`, and the worktree list holds the two worktrees map §3 registers, the primary checkout and
   `/root/btc-recorder-svc` (map §7 item 221).
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz62-km0-maker.py` on the branch `tz-62-km0-maker` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `research/tz56-k0-favourite.py` by §0.1's script from the primary checkout and by `load_k0` from the worktree; `SYSTEM-MAP.md` and its table's 80 files by `fingerprint`; `CryptoTZ/` and `CryptoReports/` names by `number`; `CryptoReports/*.md` by `reclaim`'s tokens; the refs by `ls-remote`. *Remote:* the branch, its pull request and the Release `tz-62-km0-inputs` — §2's remote objects; TZ-56a's Release `tz-56a-k0-inputs` read, never written. *Host, written:* `/root/tz62-work/**` — `logs`, `stage` with the two files, `wt`, `rehearsal` with `fetch56`'s three files, the `.idx` beside each kept-reply file and the rebuilt frame, draws and maker's draws, which `rehearse` removes, `run`, `redraw`, `release`, `selftest` and `selftest-k0` (made and removed by the two self-tests), `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`, and beside each frame and draws file the files TZ-56a's code writes and removes — `.rows`, `.ids`, `.kept`, `.run-N`, `.off` and `.tmp` — and `/root/btc-forensics/` by exclusive create; removed: the work tree and the earlier session directories — §2's host paths. *Read:* `/proc`, `df`, `du`, `find`, `grep -c` and `ls`, the stream files' sizes by `find -printf`; six units by `systemctl show` at §0.3, five of them `still`'s; `telemetry-watch.service` by `is-enabled`; `journalctl -u` and the package history at §3.13; the recorder's directory listing and its manifests since 2026-11-30 00:00:00 UTC at §3.13. *Network:* §2 item 5's one venue host, GitHub's for `fetch56` and `verify`, `git` and `gh`. **Intersections found and resolved:** §0.3's and §3.13's reads of the recorder's and the reward book's roots — the stream files' `find` among them — against item 2: item 2's named exemption; §3.13's listing of `/var/lib/btc-recorder/btc-updown-5m/` and its opens of `manifest.json` against item 2: named there, the manifest exception of map §2.3, counts alone; that read's interpreter against item 6: a shell command §3.13 names; §3.13's `journalctl` and package history against item 3: named there, at §3.13 alone; `frame`'s labels written into the frame file, and `rehearse`'s and `score`'s label reads, against item 8: its exemptions (a) to (c); the rehearsal's rebuilt files and the index files under `run/`, `rehearsal/` and `redraw/` against item 10: under its bar, printed by no line but sums, and removed by the code that wrote them; the Release's prices, results and replies against items 8 and 10: the remote objects' named exemption; TZ-56a's published prices and results under `rehearsal/` against item 10: written inside `/root/tz62-work/` and printed by no line but sums — the maker's money over 4,100 members among them; a barred cell under 30 against item 10: named there, the report naming it so. **By content class:** an output carrying a price, a size, a result or a reply — the frame, the draws, the kept replies, TZ-56a's three inputs and the files rebuilt from them, the index files and `score.json` — all under `/root/tz62-work/`, in this TZ's Release or in TZ-56a's; every mode's log prints counts, sums over a frame, a day, the members or a category, hashes, sizes and keys — `probe` the keys of its replies and Kalshi's cutoff; the recorder's read message counts alone. **No other intersection.** |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** §4.1's nine K0 figures — TZ-56a's report: `181,682` rows in `3,909` groups and the four reasons (§2.3's frame line), `7,935` draws and `5,000` members (§2.4's table), the digest `2b464744…` (§2.4), the frame's `c2e97ad8…` and the draws file's `96943fd7…` (§1's table), and the published `tz56a-score.json`, `ae7e8ee6…`, whole (§1's table and the Release), whose Kalshi capitals are V5's `67.938691` and `-109.053683` (§2.6); `FETCH56`'s sizes and SHA-256 — §1's and §2.7's tables of the same report; `ln 400` to 70 digits — TZ-56a's §4.6; `K0_SHA256` and TZ-56a's file's `2,269` lines and `116,543` bytes — map §0's `frozen` row of revision `2026-11-29-g`; V1's revision and `80`, `77`, `2`, `1` — map §0 of that revision, which ships with this file; map §6's `7,300,000,000`, `100,000,000` and `445,535,636`; `PEAK_BOUND`, `DISK_FLOOR` and TZ-56a's `DISK_GATE` — TZ-56a's committed constants, its lines 180, 183 and 184; TZ-59b's report for its free bytes and `MemAvailable` reads (§2.11) and TZ-56a's for its host peaks (§2.9). **Computed by an implementation independent of the one under test:** §4.1's six maker figures — the Architect's own reference, not shipped, written apart from both instruments and sharing no code with either, over the very Release bytes `fetch56` pins by SHA-256: two integers, a dictionary of counts, a SHA-256 of label-free text and an exact fraction, each compared for equality, and the two capitals at 110 digits by `mpmath`, rounded to six decimals, against the instrument's at 60 — an error near `10⁻⁵⁰` against a rounding step of `10⁻⁶`; the reference reproduces TZ-56a's published Kalshi reading to every digit, its own check; the self-test's instants — `datetime`; its draw indices — `hashlib` directly; **`67` and `37` checks — counted by a tracer outside the self-tests' own counters, `sys.setprofile` counting the calls of `ok`, `67` in TZ-56a's file and `37` in this one's, on 2026-11-29**; §0.1's lines, bytes and SHA-256 — `wc` and `sha256sum` over the extracted bytes, and §0.1's script run against this file. **An identity holding for every admissible world, not a literal:** the maker's sums on TZ-56a's synthetic world turned over equal TZ-56a's takers' sums on the world as it is. **Integer arithmetic on constants, asserted by the self-test:** `MEM_FLOOR` `157,499,106` = `2 × ⌈65,679,360 × 1.199⌉`; `DISK_GATE` − `DISK_FLOOR` = `800,000,000`; TZ-56a's gate `8,700,000,000` under its own checks. **Measured by the Architect, not expectations:** §1's power, the settlement lags, §0.4's peaks and §6's rates and times, asserted by nothing; V15 records the host's peaks. **Inequalities, holding for every admissible value:** `MemAvailable` and free space at or above their floors; a day's pages and the frame's series-days at or below their caps; `5,000` members within `20,000` draws; the fail-fast's projection at or below `10,800` s. **No expectation depends on a quantity this TZ measures:** G-REHEARSAL's literals are TZ-56a's published figures and the reference's on TZ-56a's Release, whose bytes `fetch56` asserts by SHA-256 before `rehearse` reads them. |
| **C3** | shape of every diff | `research/tz62-km0-maker.py` is new: `main`'s tree at `b9d7aeb` holds no file of that name, so no committed line is replaced. `research/tz56-k0-favourite.py` is read and loaded, never written. No other file of the repository changes. |
| **C4** | cost of every check | §6, at the populations' upper bounds: `selftest` about `2` s, `2` in the Architect's run; `fingerprint` and `number` about `1` s each over 80 rows; `probe` under `30` s; `fetch56` about `15` s for `149,439,575` bytes; `rehearse` about `2` to `4` min of compute over TZ-56a's `693` and `10,886` kept replies, replayed twice, `139` and `142` s in the Architect's runs; `frame` about `4` to `7` min on the counted days' pages, and at its cap, `400` pages a day over seven days, about `14` to `19` min of the venue's rate before `disk_check` BLOCKs it; `draw` at most `20,000` draws, about `1.9` h of wall clock at TZ-56a's host rate and `3.6` h at the path's, which the fail-fast stops first, and `97` s of compute with no network at TZ-56a's bound; `redraw` about `2` to `3` min; `score` and `pack` under `1` min each, twice each; `verify` under `3` min over at most about `330,000,000` bytes; `reclaim` under `1` min over at most `800,000,000` bytes; §3.13's recorder read a listing of about `23,000` directories and a manifest an interval since 2026-11-30, seconds. **The fail-fast:** `10,800` s, projected after the 300th draw from the draws' own rate — `5,660` s at TZ-56a's host rate and the rehearsal's maker members, `6,440` s at that rate and the path's members; the path's own rate, its `85` `429`s' waits on the Architect's shared address included, projects `10,900` s and would trip it, where TZ-56a's host met no `429` in `11,579` Kalshi requests — `179` s, `303` s, `158` and `139` members in 300 draws, each figure §6's. **No check reaches `3,600` s of compute**; the wall clock is the venue's rate limits, and every waiting step resumes from its kept replies. |
| **C5** | every count | `67` and `37` checks — `ok`'s calls in the two self-tests, by the tracer; `6` endpoints — `PROBES`, six rows; `3` assets — `FETCH56`, three rows; `15` figures — `REH_FIGURES`, nine, and `MAKER_FIGURES`, six; `5` reasons of the frame — `k0.KALSHI_REASONS`, line 640; `5` reasons of a non-member — `fee_type`, `fee_changed` and `fee_event` at `k0.kalshi_market`'s lines 1041, 1043 and 1045, `no_trade` at 1063, and `maker_fee` at Appendix A's line 285; `7` days — `DAYS`, 2026-11-22 to 2026-11-28; `400` pages a day, `100,000` series-days and `50,000` lines a sorted run — `k0.FRAME_PAGES_MAX["kalshi"]`, `k0.GROUPS_MAX`, `k0.SORT_CHUNK`, lines 132 to 134; `5,000` members and `20,000` draws — `NEED` and `DRAWS_MAX`, `k0.DRAWS_MAX["kalshi"]` at line 110; `7,935` draws in the rehearsal's maker pass — `REH_WANT["draws"]`, TZ-56a's; `2` files rebuilt — `mode_redraw`'s loop over the frame and the draws; `3` files removed by `rehearse` — the rebuilt frame, draws and maker's draws; `5` assets — `release_plan`, five rows; `5` units — `k0.UNITS`, line 172; `80` rows, `77` `frozen`, `2` `tracked`, `1` `reported` — map §0's table at revision `2026-11-29-g` and `MAP_ROWS`; `11` prohibitions and `2` repository paths in §2; `15` V-rows; `8` gates of §4; `38` map items, `14` §6 rows and `4` §9 rows in the header. Each re-derived from the set it counts. |
| **C6** | every population | **KM0's two capitals, its mean money and its reading** — this TZ's 5,000 members in their draw order, a market drawn twice counted twice. **The frame's counts** — every market the seven days' listings returned, each once, at its first listing. **The draws' reasons and markets fetched** — every draw considered. **Barred cells:** by day — the members whose market's day it is; slow — the members with a counted trade at least `300` s before the close, on those trades; mixed and single — the members whose makers bought both sides, and one; by category — a series' category with at least `30` members. **G-REHEARSAL** — TZ-56a's Kalshi frame and draws, rebuilt from its Release's kept replies under its own days, salt and counts, and its published score; then the maker's rule over its 7,935 draws on the same replies, scored over their 4,100 members. **The recorder's read** — the five-minute intervals opening at or after 2026-11-30 00:00:00 UTC whose directories the recorder made. **G-STILL** — the five units of §3.3. **Memory and disk floors** — each mode's reads at its start, and the disk's while the instrument writes. |
| **C7** | every signature and every behaviour | **Committed, read from `research/tz56-k0-favourite.py` at `b9d7aeb`** (a `frozen` row, the bytes TZ-57 quoted at `71e7608`): `def policy(mode, event, args, work=None):` 221–249 — the venue hosts in its network modes at 226, a capture's tree refused at 239; `def write_once(path, data):` 296–305 — a second run's bytes asserted at 300; `def gz_file_once(src, dest):` 348–362; `def floor_check(read=None, sleep=None, freef=None):` 403–414 — `DISK_GATE` read by name at 414, so the override reaches it; `def disk_check():` 417–419; `def uidx(salt, venue, k, stage, n):` 470–474; `class Net:` 488–532 — `GAP_S` `0.25` s for Kalshi at line 142; `class Sink:` 551–606; `class Source:` 609–635 — a replay asserted to answer the very request at 622; `def kalshi_class(m, days):` 644–662 — `outside` at 649, `type` at 651, `status` at 653, `result` at 655, `volume` at 657, the key the event ticker before its first hyphen at 661; `def listing_url(venue, d, cursor):` 726–736; `def build_frame(venue, days, src, path, closed_by):` 792–861 — a day's pages capped at 810, a listing outside its range BLOCKED at 816–818, a market kept at its first listing at 836, a row twice refused at 848; `class FrameIndex:` 864–908 — its series-days capped at 883; `def frame_labels(path, ids):` 911–920; `def kalshi_trade(t, ticker, close_us):` 956–972 — block trades out at 960, the hold at 963, the side asserted at 966, the prices summing to 1 at 968, the band at 970, slow at 972; `def kalshi_open(src, ctx):` 1005–1022 — the cutoff asserted at 1011; `def kalshi_market(row, src, ctx):` 1025–1063 — the series read once and kept as its fee type, multiplier and category at 1032–1034, `fee_type` at 1041, `fee_changed` at 1043, `fee_event` at 1045, `kalshi_trade` called by name at 1057, `no_trade` at 1063; `def run_draws(venue, frame_path, days, src, salt, need, dmax, draws_path, clock=None):` 1096–1147 — `kalshi_market` chosen by name at 1109, the two stages at 1117 and 1118, each draw written as made at 1129, members counted at 1132, the fail-fast at 1139; `def money(a, a_won, kappa, s=""):` 1175–1181 — its return at 1181; `def gross(a, a_won, s=""):` 1184–1185; `def x_of(y):` 1188–1190 — `(−1, 1/5]` asserted at 1189; `def bet_log(xs, m, d, cap, up):` 1198–1218 — no factor below `1/2` at 1212; `def threshold():` 1221–1222; `def reading(lk_e, lk_n):` 1225–1233 — EARN at 1230, NO EARN at 1232; `def score_venue(venue, frame_path, draws_path):` 1236–1280 — each draw's own `kappa` read at 1254, the categories of at least `30` alone at 1279; `def mode_fingerprint():` 1286–1313; `def number_reading(names, own):` 1316–1321 and `def mode_number():` 1324–1331; `def mode_still():` 1340–1354; `def mode_scratch(own):` 1383–1395 — **the parent of its argument listed, `parent = os.path.dirname(own)` at 1385 and `for name in sorted(os.listdir(parent)):` at 1389**, so §3.3's `"$(dirname "$S")"` lists the directory that holds the session's own (map §7 item 150); `def venue_phase(venue, days, root, salt, need, dmax, live, label, closed_by):` 1435–1457 — no network where `live` is false at 1439; `def mode_verify():` 1687–1733; `def released_by(path=None):` 1771–1776; `def mode_reclaim(trees):` 1779–1837 — `released_by` called by name at 1789, so the override reaches it, a file a Release holds left to it at 1813; `class FakeNet:` 1889–1898; `def synthetic_world():` 1933–1998; `def mode_selftest():` 2016–2265 — `DISK_GATE − DISK_FLOOR == 1300000000` asserted at 2039, which `k0_floors` serves. **Appendix A's own, by its syntax tree:** `load_k0` 67–78 — the SHA-256 asserted at line 73 before the bytes are executed at 77; the overrides at 164–170; `k0_floors` 174–180; `policy` 200–223; `_audit` 226–232, installed at 235; `released_by` 240–246 — TZ-56a's three added at 245, installed at 249; `floor_check` at 260; `maker_trade` 269–275 — the side asserted at 274, TZ-56a's `kalshi_trade` on the trade turned over at 275; `km_market` 278–286 — `maker_fee` at 285, the fee coefficient `0` at 286; `rule` 290–298 — the switch at 294, TZ-56a's own restored in a `finally` at 298; `member_ends` 304–323 — a member cut short at 322; `write_index` 326–330; `download` 333–347 — size and SHA-256 at 345; `c6` 353–354; `gross_sum` 357–367; `compare` 370–378; `mode_probe` 392–411 — G-PROBE at 410; `mode_fetch56` 414–434; `rehearsal_figures` 437–469 — the inputs asserted at 443, TZ-56a's rule at 447, the maker's at 457, every kept request consumed at 461, the members counted three ways at 464; `mode_rehearse` 472–495 — G-REHEARSAL at 488, the rebuilt files removed at 490; `clock_gate` 498–501 — the instant at 500; `mode_frame` 504–527 — G-FRAME at 523; `mode_draw` 530–550 — the frame's hash at 536, the maker's rule at 540, G-SET at 545; `mode_redraw` 553–569 — the maker's rule at 559, DETERMINISM at 568; `label_gate` 572–587 — the rehearsal recorded at 575, the two files at 578, the commit on `origin` at 585; `mode_score` 590–604 — the members and the fee at 596, the score written once at 603; `release_plan` 607–614; `mode_pack` 617–647; `read_ledger` 650–657; `flipped` 665–675; `mode_selftest` 678–855 — TZ-56a's checks under its own rule and floors at 694; `main` 861–887 — the work tree at 865, TZ-56a's mode set at 868, the closing lines in a `finally` at 884. **Each behaviour §1, §3 and §5 attribute to Appendix A is pinned by a self-test check** — TZ-56a's file and the overrides, the floors, the days, the instant and the salt, both hooks by mode, the maker's side, band, hold and block trades, the trade unaltered, the rule's switch and restore, the world turned over draw for draw, `maker_fee`, the comparison, the kept-reply index, a cut member, TZ-56a's three assets, the five assets and the number — or by G-REHEARSAL, which runs `fetch56`, `rehearsal_figures`, `maker_trade`, `km_market` and `gross_sum` on TZ-56a's own published bytes. **The venue's behaviours** — the listing, its cursor, the fields, the cutoff, the fee lists, the rate limits — are TZ-56a's, measured by its run of 2026-11-27, re-read by the Architect on 2026-11-29 and by §3.4's probe (map §7 item 87). |
| **C8** | every cross-reference | **This file:** §0.0 to §0.5, §1, §2 items 1 to 11, §3.1 to §3.13, §4.1 to §4.8, §5, §6, §7's V1 to V15, §8, §9 and §10 — each reference resolved to the heading or item it names. **CANON `2026-11-29-a`:** PART II's K track — its question, its decisions and "UNDECIDABLE closes nothing and admits nothing" — and its gate rules, power sizing a set before any label; §1.5's W0, W1 and L1; §1.8's exploration of 2026-11-12, `+5.0%` [`+2.8`, `+6.7`] and `+7.9%` [`+3.0`, `+12.1`], quoted from it character for character; hard rules 2, 15 and 16; PART VI's fourth and fifth rules — each read in the file and supporting its sentence. **The map, revision `2026-11-29-g`:** §0 with its note, §1, §2.3, §2.6, §3's row and trees, §4's row of K0, §5, the fourteen §6 rows the header names, the thirty-eight §7 items it lists and §9's rows O2, O3, O7 and O8, each read in full; every item the body cites is in the header's list; items 154 and 174 are cited by the header alone; item 214's words, "before the next TZ that writes a frame — TZ-60", quoted from its disposition character for character. **TZ-56a's report:** §1's tables, §2.3's frame, §2.4's draws, §2.6's capitals, §2.7's assets and §2.9's peaks, each supporting the sentence that cites it. **TZ-56a:** §0.4's memory not growing with a listing, §4.6's `ln 400`, §6's bound with no network. **TZ-59b's report:** §2.10's closing read and §2.11's free bytes and `MemAvailable` reads. **The contract:** §1 steps 1 to 4 and §8. **The Boss's words:** none is quoted. |

---

## Appendix A — `research/tz62-km0-maker.py`, byte for byte

Extracted by §0.1's script; the block's content is the file.


```python file=research/tz62-km0-maker.py
#!/usr/bin/env python3
"""TZ-62 - KM0, the maker's side of the favourite on Kalshi. K0 read Kalshi EARN for the taker who buys the favourite at
a traded price in [0.80, 0.95) within the day before a market closes and holds it to settlement, after the taker's fee
(TZ-56a). This file asks the same of each such trade's other side: the maker whose resting bid for the favourite a
longshot's taker filled at a price in [0.80, 0.95), held to settlement - who pays no fee on a quadratic series - on
Kalshi's binary markets closing 2026-11-22 to 2026-11-28, five thousand members drawn by K0's own rule under a new salt
and read once by K0's two betting tests. Every rule but one - the frame, the draw, the hold, the band, a market's fee
terms, the money, the bets and the reading - is TZ-56a's, run from TZ-56a's committed instrument,
research/tz56-k0-favourite.py, loaded by its SHA-256 from this file's directory. This file's one rule is the side a
trade is counted on - the maker's, the side the taker did not acquire, at that side's price - and its one exclusion a
series whose makers pay a fee; the maker pays nothing, so a member's money is its gross.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-62 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Kalshi endpoint the run reads, through TZ-56a's request function (G-PROBE)
    fetch56       TZ-56a's Kalshi inputs from its Release tz-56a-k0-inputs, each asserted by its SHA-256
    rehearse      G-REHEARSAL: TZ-56a's Kalshi reading rebuilt from them, then the maker's rule over the same draws
    frame         Kalshi's frame over the seven days, every reply kept (G-FRAME)
    draw          its draws to 5,000 members under the maker's rule, every reply kept (G-SET)
    redraw        the frame and the draws again from the kept replies alone, byte for byte (DETERMINISM)
    score         KM0's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-62 section 9 (TZ-56a's code)

Its requests: api.elections.kalshi.com, anonymously, in probe, frame and draw alone; github.com and its download hosts
in fetch56, and api.github.com, github.com and its download hosts in verify, both anonymously; git against origin. Two
audit hooks - TZ-56a's, installed when its file is loaded, and this file's - each refuse every open, listing, request
and process TZ-62 section 2 does not give the running mode. It writes under /root/tz62-work/ and, in reclaim, new files
in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its
message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-62-km0-maker.md. The TZ is the specification.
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
import urllib.request
import zlib
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz62: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz62-km0-maker.py"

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

MAP_REVISION = "2026-11-29-g"
MAP_ROWS = {"frozen": 77, "tracked": 2, "reported": 1}
NUMBER = "TZ-62-"
OWN_TZ = "CryptoTZ/TZ-62-km0-maker.md"
VENUE = "kalshi"
DAY = k0.DAY
V0 = 1795305600              # 2026-11-22 00:00:00 UTC, KM0's first day
DAYS = tuple(V0 + i * DAY for i in range(7))    # 2026-11-22 ... 2026-11-28; 2026-11-29 00:00:00 UTC ends them
NOT_BEFORE = 1795953600      # 2026-11-29 12:00:00 UTC: frame and draw wait for it, 12 h after the last day ends
SALT = "TZ-62-KM0"
NEED = 5000                  # members
DRAWS_MAX = k0.DRAWS_MAX[VENUE]     # 20,000: draws considered at most before G-SET is BLOCKED, TZ-56a's for Kalshi
MAKER_FEE_FREE = "quadratic"        # the one fee type under which Kalshi charges a maker nothing (its fee schedule)

# TZ-56a's Kalshi set, rebuilt by rehearse from its Release (TZ-56a's report), and the maker's rule over its draws
DAYS56 = k0.DAYS
CLOSED_BY56 = k0.CLOSED_BY
SALT56 = k0.SALT
NEED56 = k0.NEED
DRAWS_MAX56 = k0.DRAWS_MAX[VENUE]
TAG56 = "tz-56a-k0-inputs"
FETCH56 = (("tz56a-raw-frame-kalshi.jsonl.gz", "raw-frame-kalshi.jsonl.gz", 41042366,
            "bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389"),
           ("tz56a-raw-draw-kalshi.jsonl.gz", "raw-draw-kalshi.jsonl.gz", 108392880,
            "ae5317f2fd44a59731afa17fe90d33abfef35885378d344e2414b02a26871560"),
           ("tz56a-score.json", "tz56a-score.json", 4329,
            "ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e"))
REH_WANT = {"rows": 181682, "keys": 3909,
            "reasons": {"outside": 17313, "result": 3261, "status": 108, "volume": 438385},
            "draws": 7935, "members": 5000,
            "digest": "2b4647446004f68b223ab9533f00afbfc3f1e8efe9b9c22f66d6b6a99f97136a",
            "frame_sha256": "c2e97ad87b0c88434145d4c74d34259c8da209a2185b4d03c565dc19f7a200c8",
            "draws_sha256": "96943fd7ec919a01d2b3babe91f84e1ab8f08807d273c257908cdbeba3eb3812"}
REH_FIGURES = ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256", "score")
# the maker's rule over TZ-56a's 7,935 Kalshi draws - the very requests TZ-56a kept - by the Architect's own reference
MAKER_WANT = {"draws": 7935, "members": 4100, "reasons": {"None": 4100, "maker_fee": 150, "no_trade": 3685},
              "digest": "5edfe234ddec434f0cd90a9352cef3d977cf30f5a7720da9b11dae99eeef462b",
              "gross": ("12722793042923784011862228908001471069203623142879347271443125700776725914846437425744333022"
                        "27527617078226829650906831584794127263205283529605655892351290356209071561511787820714908101"
                        "55781224028938340063936779571004097686437119510142952749263852678929287075305124945232091665"
                        "855072426445165023141/8027815145738434003297962896256382404065877025042727810135475986637426"
                        "84171291231471229703140033801988439309812296391196033049994770032442227996780771850615930919"
                        "88381878998128303297382382195511299864950516429724138498558227686235605519961862545530239525"
                        "3264141987330280727548873627783480000000"),
              "capitals": ("38.233901", "-55.260979")}
MAKER_FIGURES = ("draws", "members", "reasons", "digest", "gross", "capitals")

UA = "btc-5m-twap-tz62"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
KALSHI = k0.KALSHI
VENUE_HOSTS = ("api.elections.kalshi.com",)
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
DL_URL = "https://github.com/" + REPO + "/releases/download/%s/%s"
TAG = "tz-62-km0-inputs"

WORK = "/root/tz62-work"
WT = WORK + "/wt"
STATE = WORK + "/state.json"
LEDGER = WORK + "/read-ledger.jsonl"
RUN = WORK + "/run"
REH = WORK + "/rehearsal"
REDRAW = WORK + "/redraw"
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
PRIMARY = k0.PRIMARY
FORENSICS = k0.FORENSICS
BRANCH = "tz-62-km0-maker"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = k0.DISK_FLOOR   # 7,400,000,000: the reward book's STREAM_FLOOR and one slot of its streams more
DISK_GATE = 8200000000       # free bytes at a mode's start: DISK_FLOOR and this run's bound, 800,000,000 (TZ-62 0.4)
K0_DISK_GATE = k0.DISK_GATE  # 8,700,000,000: TZ-56a's own, under which its self-test runs

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", REDRAW), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0"), ("DISK_GATE", DISK_GATE)):
    setattr(k0, _name, _value)


@contextlib.contextmanager
def k0_floors():
    """TZ-56a's own disk gate, for its self-test alone, whose arithmetic asserts it; this TZ's again after."""
    k0.DISK_GATE = K0_DISK_GATE
    try:
        yield
    finally:
        k0.DISK_GATE = DISK_GATE


# ---- this file's audit hook: TZ-62 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
K0_MODE = {"fingerprint": "fingerprint", "number": "number", "selftest": "selftest", "still": "still",
           "scratch": "scratch", "probe": "probe", "fetch56": "verify", "rehearse": "redraw", "frame": "frame",
           "draw": "draw", "redraw": "redraw", "score": "score", "pack": "pack", "verify": "verify",
           "reclaim": "reclaim"}
NET = {"probe": VENUE_HOSTS, "frame": VENUE_HOSTS, "draw": VENUE_HOSTS, "fetch56": GH_DOWNLOAD_HOSTS,
       "verify": GH_HOSTS}
PROCESSES = ("git", "systemctl", "stat")


class GuardError(RuntimeError):
    pass


def policy(mode, event, args):
    """None where TZ-62 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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

_k0_released_by = k0.released_by


def released_by(path=None):
    """SHA-256 -> asset for every asset a public Release holds by that hash: this TZ's, as verify proved them, and
    the three of TZ-56a's that fetch56 read by their SHA-256 - each left to its Release by reclaim (CANON hard
    rule 15)."""
    got = _k0_released_by(path)
    got.update({sha: "%s/%s" % (TAG56, asset) for asset, _name, _n, sha in FETCH56})
    return got


k0.released_by = released_by

out, utc, iso = k0.out, k0.utc, k0.iso
sha256_file, sha256_bytes = k0.sha256_file, k0.sha256_bytes
write_once, load_state, save_state = k0.write_once, k0.load_state, k0.save_state


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


floor_check = k0.floor_check


# ---- the maker's rule: the one rule this file adds to TZ-56a's (TZ-62 section 1) ----------------------------------

K0_TRADE = k0.kalshi_trade
K0_MARKET = k0.kalshi_market


def maker_trade(t, ticker, close_us):
    """(side is yes, price, slow) where a Kalshi trade's maker acquired the favourite inside the hold; else None. The
    maker acquires the side the taker did not, at that side's price: TZ-56a's kalshi_trade - its block trades, hold,
    band and asserts - run on the trade with its taker's side turned over. The trade itself is not changed. Pure."""
    side = t["taker_outcome_side"]
    assert side in ("yes", "no"), "taker_outcome_side %r" % (side,)
    return K0_TRADE(dict(t, taker_outcome_side="no" if side == "yes" else "yes"), ticker, close_us)


def km_market(row, src, ctx):
    """A drawn Kalshi market under the maker's rule: TZ-56a's kalshi_market - its series' fee terms, its fee changes,
    its event's overrides and every trade inside the hold, read by the same requests - its sums counting the makers'
    acquisitions; a member of a series whose makers pay a fee is `maker_fee`. The maker's fee coefficient, 0, is the
    one returned: the maker pays nothing on a quadratic series."""
    reason, a, _kappa, pages, fetched, cat = K0_MARKET(row, src, ctx)
    if reason is None and ctx.series[row["key"]][0] != MAKER_FEE_FREE:
        reason = "maker_fee"
    return reason, a, Fr(0), pages, fetched, cat


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `maker` - its kalshi_trade and kalshi_market this file's, which its run_draws and
    kalshi_market call by name - or `taker`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("maker", "taker"), name
    k0.kalshi_trade, k0.kalshi_market = (maker_trade, km_market) if name == "maker" else (K0_TRADE, K0_MARKET)
    try:
        yield
    finally:
        k0.kalshi_trade, k0.kalshi_market = K0_TRADE, K0_MARKET


# ---- the kept replies TZ-56a published: their gzip members, indexed for TZ-56a's Sink ------------------------------


def member_ends(path, chunk=1 << 20):
    """The byte length of a multi-member gzip file after each complete member - the index TZ-56a's Sink keeps beside
    the file it writes - read once, `chunk` bytes at a time; a member cut short is an assert."""
    ends, fed, d = [], 0, zlib.decompressobj(31)
    with open(path, "rb") as fh:
        pending = b""
        while True:
            data = pending or fh.read(chunk)
            if not pending:
                fed += len(data)
            pending = b""
            if not data:
                break
            d.decompress(data)
            if d.eof:
                rest = d.unused_data
                ends.append(fed - len(rest))
                d, pending = zlib.decompressobj(31), rest
    assert ends and ends[-1] == os.path.getsize(path), "%s: a gzip member cut short" % path
    return ends


def write_index(path):
    """TZ-56a's index of `path`'s members, written beside it: one decimal length a line."""
    ends = member_ends(path)
    k0.write_atomic(path + ".idx", "".join("%d\n" % e for e in ends).encode("ascii"))
    return len(ends)


def download(asset, dest, nbytes, sha, tag=TAG56):
    """One asset of a Release, anonymously, a megabyte at a time, asserted by its size and SHA-256."""
    url = DL_URL % (tag, asset)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/octet-stream"})
    h, n = hashlib.sha256(), 0
    with urllib.request.urlopen(req, timeout=300) as r, open(dest + ".tmp", "wb") as fo:
        for chunk in iter(lambda: r.read(1 << 20), b""):
            h.update(chunk)
            fo.write(chunk)
            n += len(chunk)
        fo.flush()
        os.fsync(fo.fileno())
    assert n == nbytes and h.hexdigest() == sha, "BLOCKED: %s: %d bytes sha256 %s, required %d %s" % (
        asset, n, h.hexdigest(), nbytes, sha)
    os.replace(dest + ".tmp", dest)


# ---- the members' figures (TZ-62 section 1) --------------------------------------------------------------------------


def c6(lk):
    return k0.dec(Fr(lk), 6)


def gross_sum(frame_path, draws_path):
    """The members' money before any fee, summed exactly over a draws file in draw order - TZ-56a's gross on each
    member's sums and its frame's label; a market drawn twice counted twice."""
    mem = []
    with open(draws_path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r)
    labels = k0.frame_labels(frame_path, {r["id"] for r in mem})
    return sum((k0.gross(k0.agg_of(r["agg"]), labels[r["id"]] == "yes") for r in mem), Fr(0)), len(mem)


def compare(got, want, names, who):
    """(figures equal, the lines to print): each named figure beside its expectation. Pure."""
    lines, eq = [], 0
    for k in names:
        same = got[k] == want[k]
        eq += same
        lines.append("G-REHEARSAL %-6s %-12s %s, %s %s: %s" % (who[0], k, got[k], who[1], want[k],
                                                                "equal" if same else "DIFFERENT"))
    return eq, lines


# ---- modes -----------------------------------------------------------------------------------------------------------

PROBES = (("kalshi cutoff", KALSHI + "/historical/cutoff", ("market_settled_ts", "trades_created_ts")),
          ("kalshi markets", None, ("markets", "cursor")),
          ("kalshi trades", KALSHI + "/markets/trades?" + urllib.parse.urlencode(
              [("ticker", "KXZEC15M-26NOV121900-00"), ("limit", 5)]), ("trades", "cursor")),
          ("kalshi series", KALSHI + "/series/KXBTCD", ("series",)),
          ("kalshi series fees", KALSHI + "/series/fee_changes?show_historical=true", ("series_fee_change_arr",)),
          ("kalshi event fees", KALSHI + "/events/fee_changes?limit=1000", ("event_fee_changes", "cursor")))


def mode_probe():
    """G-PROBE: one live request per Kalshi endpoint the run reads, of 2026-11-12, read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed; the cutoff printed."""
    floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, k0.R0, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-18s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
        if name == "kalshi cutoff":
            out("kalshi historical cutoff: %s" % json.dumps({k: doc.get(k) for k in sorted(doc)}, sort_keys=True))
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def mode_fetch56():
    """TZ-56a's Kalshi inputs from its Release, each by its size and SHA-256, its kept replies indexed for TZ-56a's
    Sink; nothing is fetched twice."""
    floor_check()
    st = load_state()
    os.makedirs(REH, exist_ok=True)
    rec = {}
    for asset, name, nbytes, sha in FETCH56:
        dest = os.path.join(REH, name)
        if os.path.exists(dest) and sha256_file(dest) == sha:
            out("held %s %d bytes sha256 %s" % (dest, nbytes, sha))
        else:
            download(asset, dest, nbytes, sha)
            out("fetched %s of %s to %s: %d bytes sha256 %s" % (asset, TAG56, dest, nbytes, sha))
        if name.endswith(".jsonl.gz"):
            n = write_index(dest)
            out("indexed %s: %d kept replies" % (dest, n))
        rec[name] = sha
    st["fetch56"] = {"files": rec, "at": utc(time.time())}
    save_state(st)
    out("FETCH56 PASS: %d of %d assets of %s by size and SHA-256" % (len(rec), len(FETCH56), TAG56))


def rehearsal_figures():
    """Under rehearsal/, from TZ-56a's kept replies alone, no request: TZ-56a's Kalshi frame, draws and reading
    rebuilt by its own rule; then the maker's rule over the same frame and the same draws, k = 0 to 7,934, which ask
    the very requests TZ-56a kept, every one of them consumed. Returns the figures G-REHEARSAL compares."""
    st = load_state()
    for _a, name, _n, sha in FETCH56:
        assert sha256_file(os.path.join(REH, name)) == sha == st["fetch56"]["files"][name], \
            "BLOCKED: %s is not as fetch56 recorded it" % name
    fpath, dpath = os.path.join(REH, "frame-kalshi.jsonl"), os.path.join(REH, "draws-kalshi.jsonl")
    mpath, raw = os.path.join(REH, "draws-maker.jsonl"), os.path.join(REH, "raw-draw-kalshi.jsonl.gz")
    with rule("taker"):
        sm = k0.venue_phase(VENUE, DAYS56, REH, SALT56, NEED56, DRAWS_MAX56, False, "rehearsal", CLOSED_BY56)
    with open(os.path.join(REH, "tz56a-score.json"), "rb") as fh:
        published = json.loads(fh.read())[VENUE]
    doc = json.loads(json.dumps(k0.score_venue(VENUE, fpath, dpath), sort_keys=True))
    got = {k: sm[k] for k in ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256")}
    got["score"] = doc == published
    want = dict(REH_WANT, score=True)
    src = k0.Source(k0.Sink(raw))
    t0 = time.monotonic()
    with rule("maker"):
        mk = k0.run_draws(VENUE, fpath, DAYS56, src, SALT56, REH_WANT["draws"] + 1, REH_WANT["draws"], mpath)
    out("rehearsal maker draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, "
        "%.0f s" % (mk["draws"], mk["members"], mk["markets"], mk["reasons"], src.i, src.kept, time.monotonic() - t0))
    assert src.i == src.kept, "BLOCKED: the maker's draws asked %d requests of TZ-56a's %d" % (src.i, src.kept)
    mdoc = k0.score_venue(VENUE, fpath, mpath)
    g, n = gross_sum(fpath, mpath)
    assert n == mk["members"] == mdoc["members"], "the maker's members %d %d %d" % (n, mk["members"], mdoc["members"])
    mgot = {"draws": mk["draws"], "members": mk["members"], "reasons": mk["reasons"], "digest": mk["digest"],
            "gross": k0.fr_text(g), "capitals": (c6(k0.D(mdoc["log_capital_earn"])),
                                                c6(k0.D(mdoc["log_capital_no_earn"])))}
    files = {os.path.basename(f): sha256_file(f) for f in (fpath, dpath, mpath)}
    return got, want, mgot, (doc, published, mdoc), files


def mode_rehearse():
    """G-REHEARSAL: TZ-56a's published Kalshi reading rebuilt from its own kept replies by its own code under this
    file's paths, every figure equal to TZ-56a's; and the maker's rule over the same draws, every figure equal to the
    Architect's own reference on the same bytes. The rebuilt files are removed once both hold: their bytes are
    TZ-56a's, kept in its Release and the forensic store, and this rehearsal's, rebuilt from the Release by anyone."""
    floor_check()
    st = load_state()
    got, want, mgot, (doc, published, mdoc), files = rehearsal_figures()
    eq_a, lines_a = compare(got, want, REH_FIGURES, ("K0", "TZ-56a's"))
    eq_b, lines_b = compare(mgot, MAKER_WANT, MAKER_FIGURES, ("maker", "the reference's"))
    for ln in lines_a + lines_b:
        out(ln)
    out("TZ-56a's Kalshi capitals at its 5,000th member: EARN %s, NO EARN %s (its score.json: %s, %s)" % (
        c6(k0.D(doc["log_capital_earn"])), c6(k0.D(doc["log_capital_no_earn"])),
        published["log_capital_earn"][:12], published["log_capital_no_earn"][:12]))
    total = len(REH_FIGURES) + len(MAKER_FIGURES)
    assert eq_a + eq_b == total, "BLOCKED: G-REHEARSAL %d of %d" % (eq_a + eq_b, total)
    for name in sorted(files):
        os.remove(os.path.join(REH, name))
        out("removed %s, its sha256 %s recorded" % (os.path.join(REH, name), files[name]))
    st["rehearse"] = {"files": files, "maker_capitals": list(mgot["capitals"]), "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures - %d equal to TZ-56a's published Kalshi reading, %d to the reference's "
        "maker figures over the same draws" % (eq_a + eq_b, total, eq_a, eq_b))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: Kalshi's frame over the seven days, every reply kept; resumes from its kept replies."""
    clock_gate()
    floor_check()
    st = load_state()
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, "frame-kalshi.jsonl")
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-kalshi.jsonl.gz")), net)
    t0 = time.monotonic()
    rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, NOT_BEFORE)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("kalshi frame: %d rows in %d groups; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("kalshi rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the seven days holds rows")


def mode_draw():
    """G-SET: the draws to NEED members under the maker's rule, every reply kept; resumes from its kept replies."""
    clock_gate()
    floor_check()
    st = load_state()
    fpath = os.path.join(RUN, "frame-kalshi.jsonl")
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-kalshi.jsonl.gz")), net)
    t0 = time.monotonic()
    with rule("maker"):
        sm = k0.run_draws(VENUE, fpath, DAYS, src, SALT, NEED, DRAWS_MAX, os.path.join(RUN, "draws-kalshi.jsonl"))
    out("kalshi draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, %d new, "
        "%.0f s; retries %s" % (sm["draws"], sm["members"], sm["markets"], sm["reasons"], src.i, src.kept, src.live,
                                time.monotonic() - t0, dict(net.retries)))
    assert sm["members"] == NEED, "BLOCKED: G-SET: %d members in %d draws, %d needed" % (sm["members"], sm["draws"],
                                                                                         NEED)
    st["draw"] = {"draws": sm["draws"], "members": sm["members"], "sha256": sm["sha256"], "digest": sm["digest"],
                  "at": utc(time.time())}
    save_state(st)
    out("G-SET PASS: %d members" % NEED)


def mode_redraw():
    """DETERMINISM: the frame and the draws again from the kept replies alone, no request, each byte for byte."""
    st = load_state()
    os.makedirs(REDRAW, exist_ok=True)
    fb, db = os.path.join(REDRAW, "frame-kalshi.jsonl"), os.path.join(REDRAW, "draws-kalshi.jsonl")
    k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-kalshi.jsonl.gz"))), fb, NOT_BEFORE)
    with rule("maker"):
        k0.run_draws(VENUE, fb, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-kalshi.jsonl.gz"))), SALT, NEED,
                     DRAWS_MAX, db)
    ok = 0
    for a, b, want in ((os.path.join(RUN, "frame-kalshi.jsonl"), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-kalshi.jsonl"), db, st["draw"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte")


def label_gate(st):
    """No label of the set is read before its frame and draws are on disk under their recorded SHA-256, the
    rehearsal has passed, and this file's commit is on origin (TZ-62 section 2 item 8)."""
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    for path, want in ((os.path.join(RUN, "frame-kalshi.jsonl"), st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-kalshi.jsonl"), st["draw"]["sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frame and draws as recorded; G-REHEARSAL passed; HEAD %s on origin; this file %s, committed" % (
        head, mine))


def mode_score():
    """KM0's reading: TZ-56a's score_venue over the maker's members - their money after the maker's fee, 0, the two
    capitals and the reading, and its barred figures; written once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = k0.score_venue(VENUE, os.path.join(RUN, "frame-kalshi.jsonl"), os.path.join(RUN, "draws-kalshi.jsonl"))
    assert doc["members"] == NEED and doc["mean_fee_12"] == k0.dec(0), "the maker's members and fee"
    out("kalshi maker: %d members of %d draws; %s; mean money a contract %s (the maker's fee %s)" % (
        doc["members"], doc["draws"], doc["reasons"], doc["mean_y_12"], doc["mean_fee_12"]))
    out("log capital EARN %s, NO EARN %s, threshold ln 400 = %s: %s" % (
        c6(k0.D(doc["log_capital_earn"])), c6(k0.D(doc["log_capital_no_earn"])), c6(k0.D(doc["threshold"])),
        doc["reading"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("KM0, the maker's side of the favourite on Kalshi: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the seven days' frame and draws gzipped, their kept replies and the score as
    they are. TZ-56a's inputs are its own Release's. Pure."""
    return [("tz62-frame-kalshi.jsonl.gz", os.path.join(RUN, "frame-kalshi.jsonl"), "gzip"),
            ("tz62-draws-kalshi.jsonl.gz", os.path.join(RUN, "draws-kalshi.jsonl"), "gzip"),
            ("tz62-raw-frame-kalshi.jsonl.gz", os.path.join(RUN, "raw-frame-kalshi.jsonl.gz"), "link"),
            ("tz62-raw-draw-kalshi.jsonl.gz", os.path.join(RUN, "raw-draw-kalshi.jsonl.gz"), "link"),
            ("tz62-score.json", os.path.join(RUN, "score.json"), "link")]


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
        out("asset %-40s %11d bytes sha256 %s" % (name, size, sha))
    doc = {"tag": TAG, "commit": commit, "repo": REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    notes = ("TZ-62 KM0, the maker's side of the favourite on Kalshi: the inputs of its reading - the frame of the "
             "markets closing 2026-11-22 to 2026-11-28, the draws and every venue reply they rest on, and the score. "
             "Its rehearsal read TZ-56a's inputs from their own Release, %s. Instrument research/tz62-km0-maker.py at "
             "%s, over research/tz56-k0-favourite.py. Every reply is one gzip member of one JSON line: url, bytes, "
             "sha256, body.\n" % (TAG56, commit))
    write_once(RELEASE_NOTES, notes.encode("utf-8"))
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


def flipped(world):
    """TZ-56a's synthetic world with every Kalshi trade's taker side turned over: its makers acquire what its takers
    acquired before, at the same prices."""
    w = dict(world)
    for url, body in world.items():
        if url.startswith(KALSHI + "/markets/trades?"):
            doc = json.loads(body)
            for t in doc["trades"]:
                t["taker_outcome_side"] = "no" if t["taker_outcome_side"] == "yes" else "yes"
            w[url] = json.dumps(doc).encode("utf-8")
    return w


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
        with rule("taker"), k0_floors():
            k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       k0.DISK_GATE == DISK_GATE, "TZ-56a's 67 checks on this host, its tree removed, this TZ's gate again")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, REDRAW, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz62" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 80, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       DISK_GATE - DISK_FLOOR == 800000000 and DISK_FLOOR == 7400000000 and K0_DISK_GATE == 8700000000,
       "the floors: TZ-56a's memory and disk floors, this TZ's disk gate")
    # the instants, the days, the salt
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(DAYS == tuple(e(2026, 11, 22 + i) for i in range(7)) and NOT_BEFORE == e(2026, 11, 29, 12),
       "the days and the instant")
    ok(DAYS56 == tuple(e(2026, 11, 16 + i) for i in range(6)) and SALT56 == "TZ-56-K0" and NEED56 == 5000 and
       DRAWS_MAX56 == 20000 == DRAWS_MAX and NEED == 5000, "TZ-56a's Kalshi set, and this TZ's counts")
    ok(not set(DAYS) & set(DAYS56) and DAYS[0] == DAYS56[-1] + DAY, "KM0's days follow TZ-56a's")
    for k, stage, n in ((0, 1, 3900), (17, 2, 33), (4999, 1, 977)):
        h = int.from_bytes(hashlib.sha256(("TZ-62-KM0|kalshi|%d|%d" % (k, stage)).encode()).digest(), "big")
        ok(k0.uidx(SALT, VENUE, k, stage, n) == h % n, "the draw's index under this salt, k %d" % k)
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(policy("frame", "urllib.Request", (KALSHI + "/markets",)) is None and
       policy("draw", "urllib.Request", (KALSHI + "/markets/trades",)) is None and
       policy("frame", "urllib.Request", (k0.GAMMA + "/markets/keyset",)) is not None and
       policy("draw", "urllib.Request", (k0.DATA + "/v2/trades",)) is not None and
       policy("score", "urllib.Request", (KALSHI + "/markets",)) is not None and
       policy("rehearse", "urllib.Request", (KALSHI + "/markets",)) is not None and
       policy("fetch56", "urllib.Request", ("https://github.com/x",)) is None and
       policy("fetch56", "urllib.Request", ("https://api.github.com/x",)) is not None and
       policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None and
       policy("rehearse", "urllib.Request", ("https://github.com/x",)) is not None, "requests by mode")
    ok(policy("frame", "open", ("/var/lib/btc-rewardbook/x", "r", 0)) is not None and
       policy("frame", "os.listdir", ("/etc/liq-guard",)) is not None and
       policy("frame", "open", ("/root/tz56a-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(K0_MODE) == sorted(["fingerprint", "number", "selftest", "still", "scratch", "probe", "fetch56",
                                  "rehearse", "frame", "draw", "redraw", "score", "pack", "verify", "reclaim"]) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts), "TZ-56a's policy gives each mode its requests")
    ok(k0.policy("redraw", "urllib.Request", ("https://github.com/x",), WORK) is not None and
       k0.policy("score", "urllib.Request", (KALSHI + "/x",), WORK) is not None, "TZ-56a's policy refuses the rest")
    # the maker's rule: the taker's side turned over, at the other side's price, through TZ-56a's own checks
    c = k0.S0 * k0.US
    t = lambda side, yes, at, block=False: {"ticker": "T", "is_block_trade": block, "created_time":
                                            time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(at // k0.US)) +
                                            ".%06dZ" % (at % k0.US), "taker_outcome_side": side,
                                            "yes_price_dollars": yes,
                                            "no_price_dollars": format(k0.D(1) - k0.D(yes), "f")}
    ok(maker_trade(t("yes", "0.1500", c - 1), "T", c) == (False, Fr(17, 20), False) and
       maker_trade(t("no", "0.9000", c - 1), "T", c) == (True, Fr(9, 10), False) and
       maker_trade(t("yes", "0.2000", c - DAY * k0.US), "T", c) == (False, Fr(4, 5), True), "the maker's favourite")
    ok(maker_trade(t("yes", "0.8500", c - 1), "T", c) is None and maker_trade(t("yes", "0.0500", c - 1), "T", c)
       is None and maker_trade(t("no", "0.9499", c - 1), "T", c) == (True, Fr(9499, 10000), False) and
       maker_trade(t("no", "0.9500", c - 1), "T", c) is None, "the maker's band, 0.95 out")
    ok(maker_trade(t("yes", "0.1500", c - 1, True), "T", c) is None and
       maker_trade(t("yes", "0.1500", c), "T", c) is None and
       maker_trade(t("yes", "0.1500", c - DAY * k0.US - 1), "T", c) is None, "block trades and the hold, TZ-56a's")
    one = t("yes", "0.1500", c - 1)
    ok(maker_trade(one, "T", c) is not None and one["taker_outcome_side"] == "yes" and
       K0_TRADE(one, "T", c) is None, "the trade itself unchanged; the taker's rule does not count it")
    try:
        maker_trade(dict(one, taker_outcome_side="maybe"), "T", c)
        ok(False, "a side that is neither")
    except AssertionError:
        ok(True, "a side that is neither refused")
    # the rule's switch: TZ-56a's names this file's under `maker` alone, TZ-56a's own after any exit
    with rule("maker"):
        inside = (k0.kalshi_trade is maker_trade and k0.kalshi_market is km_market)
    try:
        with rule("maker"):
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.kalshi_trade is K0_TRADE and k0.kalshi_market is K0_MARKET, "the rule's switch and its restore")
    # the maker's rule on TZ-56a's synthetic world turned over: TZ-56a's taker sums, member for member; maker_fee
    k0.MODE[0] = "selftest"
    world, days = k0.synthetic_world(), k0.ST_DAYS
    res = {}
    for name, w, rl in (("taker", world, "taker"), ("maker", flipped(world), "maker")):
        root = os.path.join(ST_ROOT, name)
        os.makedirs(root)
        fpath, dpath = os.path.join(root, "frame-kalshi.jsonl"), os.path.join(root, "draws-kalshi.jsonl")
        with rule(rl):
            k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(w)), fpath,
                           k0.ST_CLOSED_BY)
            sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(w)),
                              "TZ-62-ST", 3, 60, dpath)
        res[name] = (sm, k0.read_draws(dpath), k0.score_venue(VENUE, fpath, dpath), fpath, dpath)
    (ts, tr, tdoc, tf, td), (ms, mr, mdoc, mf, md) = res["taker"], res["maker"]
    ok(ms["members"] == ts["members"] == 3 and [(r["k"], r["id"], r["reason"], r["agg"]) for r in mr] ==
       [(r["k"], r["id"], r["reason"], r["agg"]) for r in tr] and ms["digest"] == ts["digest"],
       "the maker's sums on the world turned over are the taker's on the world, draw for draw")
    ok(all(r["kappa"] == "0/1" for r in mr) and mdoc["mean_fee_12"] == k0.dec(0) and
       mdoc["mean_y"] == k0.fr_text(gross_sum(mf, md)[0] / 3) == k0.fr_text(gross_sum(tf, td)[0] / 3) and
       mdoc["mean_y"] != tdoc["mean_y"], "the maker's money is its gross: no fee")
    ok(k0.fr_text(gross_sum(tf, td)[0]) != "0/1" and gross_sum(mf, md)[1] == 3, "gross_sum over the members")
    w2 = flipped(world)
    w2[KALSHI + "/series/KXA"] = json.dumps({"series": {"ticker": "KXA", "fee_type": "quadratic_with_maker_fees",
                                                        "fee_multiplier": 1, "category": "Synthetic"}}).encode()
    root = os.path.join(ST_ROOT, "maker-fee")
    os.makedirs(root)
    fpath, dpath = os.path.join(root, "frame-kalshi.jsonl"), os.path.join(root, "draws-kalshi.jsonl")
    with rule("maker"):
        k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(w2)), fpath,
                       k0.ST_CLOSED_BY)
        sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(w2)),
                          "TZ-62-ST", 3, 60, dpath)
    got = k0.read_draws(dpath)
    ok(sm["members"] == 0 and sorted({r["reason"] for r in got if r["id"].startswith("KXA-26OCT28")}) ==
       ["maker_fee"] and all(r["agg"]["n"] > 0 for r in got if r["reason"] == "maker_fee"),
       "a series whose makers pay a fee: maker_fee, its sums kept")
    # the rehearsal's comparison, the kept replies' index, the assets, the number
    ok(compare({"a": 1, "b": 2}, {"a": 1, "b": 2}, ("a", "b"), ("x", "y"))[0] == 2 and
       compare({"a": 1, "b": 3}, {"a": 1, "b": 2}, ("a", "b"), ("x", "y"))[0] == 1,
       "the comparison finds a figure apart")
    sk = k0.Sink(os.path.join(ST_ROOT, "s.jsonl.gz"))
    for i in range(7):
        sk.append(i, KALSHI + "/%d" % i, json.dumps({"i": i, "pad": "x" * (i * 9000)}).encode())
    ok(member_ends(sk.path, chunk=4096) == sk.lengths() == member_ends(sk.path), "member_ends equals Sink's index")
    os.remove(sk.index)
    ok(write_index(sk.path) == 7 and sk.lengths() == member_ends(sk.path), "write_index")
    src = k0.Source(k0.Sink(sk.path))
    ok(all(src.json(KALSHI + "/%d" % i)["i"] == i for i in range(7)), "replayed by its index")
    with open(sk.path, "rb") as fh:
        whole = fh.read()
    with open(os.path.join(ST_ROOT, "cut.gz"), "wb") as fh:
        fh.write(whole[:-5])
    try:
        member_ends(os.path.join(ST_ROOT, "cut.gz"))
        ok(False, "a member cut short accepted")
    except AssertionError:
        ok(True, "a member cut short refused")
    held = released_by(os.path.join(ST_ROOT, "no-verify.json"))
    ok(k0.released_by is released_by and len(held) == 3 and
       held["bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389"] ==
       "tz-56a-k0-inputs/tz56a-raw-frame-kalshi.jsonl.gz", "TZ-56a's three assets are left to its Release")
    plan = release_plan()
    ok(len(plan) == 5 and len({p[0] for p in plan}) == 5 and all(p[0].startswith("tz62-") for p in plan) and
       all(k0._under(p[1], RUN) for p in plan), "the Release's five assets")
    ok(k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoTZ/TZ-56a-k0-favourite.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoTZ/TZ-62-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-62-km0-maker.md", "CryptoReports/TZ-62-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 9 and len(MAKER_FIGURES) == 6 and len(FETCH56) == 3 and len(PROBES) == 6 and
       sorted(MAKER_WANT) == sorted(MAKER_FIGURES) and set(REH_WANT) < set(REH_FIGURES),
       "the rehearsal's figures, its inputs and the probes")
    shutil.rmtree(ST_ROOT)
    ok(not os.path.exists(ST_ROOT), "the self-test's tree removed")
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))


# ---- main ---------------------------------------------------------------------------------------------------------


def main(argv):
    if not argv:
        sys.exit("usage: %s MODE [ARG...]" % PYFILE)
    mode, rest = argv[0], argv[1:]
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode in K0_MODE, "unknown mode %r" % (argv,)
    MODE[0] = mode
    k0.MODE[0] = K0_MODE[mode]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "selftest": mode_selftest,
             "still": k0.mode_still, "probe": mode_probe, "fetch56": mode_fetch56, "rehearse": mode_rehearse,
             "frame": mode_frame, "draw": mode_draw, "redraw": mode_redraw, "score": mode_score, "pack": mode_pack,
             "verify": k0.mode_verify}
    try:
        if mode in ("rehearse", "frame", "draw", "redraw", "score", "pack"):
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
        sys.stderr.write("tz62: %s\n" % exc)
        sys.exit(1)
```
