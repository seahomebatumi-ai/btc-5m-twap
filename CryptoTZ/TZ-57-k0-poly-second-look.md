# TZ-57 — K0's second look on Polymarket: does the favourite, acquired at a traded price in [0.80, 0.95) and held to settlement, earn after a taker's fee on Polymarket — TZ-56a's UNDECIDABLE continued over five days no one has read?

**Canonical filename:** `TZ-57-k0-poly-second-look.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** Reads of a venue over the network, a gate's arithmetic, a Release's inputs rebuilt
byte for byte, and the first label read of a set no one has read.

**Required System Map revision:** `2026-11-28-b`, which ships with this TZ.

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
note on `research/tz56-k0-favourite.py`; §1; §2.6, the reward book's store; §3, the code table's row of
`research/tz56-k0-favourite.py`, the units and the trees; §4's row of K0; §5, its phase table and "What has been read";
§6, the rows `host`, `host identity, for TZ host gates`, `language`, `git remote`, `egress`, `Polymarket's gamma and
Data API outside the reward book`, `disk`, `disk floors and caps, as each code reads them`, `memory`, `process
supervision`, `sandbox limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit — destructive
actions` and `harness — background output`; §7 items 60, 63, 77, 82, 84, 87, 91, 93, 95, 96, 105, 118, 119, 120, 124,
131, 132, 137, 138, 144, 150, 151, 154, 156, 167, 174, 175, 177, 186, 191, 201, 203, 204, 205, 206 and 207.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. It reads nothing
of any capture.

**When:** §3.6 and everything after it **no earlier than 2026-11-28 12:00:00 UTC**, epoch `1795867200` — the instant by
which a market of the set must have closed (§1), which §3.6's command waits for in its own text and `frame` and `draw`
assert. Before it, §0 to §3.5 — about ten minutes. From §3.6 on, about forty-five minutes of wall clock, about two hours
at the draws' bound, almost all of it the venue's rate limits (§6).

**What this TZ is.** K0 (CANON PART II, the K track) read **Kalshi EARN and Polymarket UNDECIDABLE** (TZ-56a; map §4,
§7 item 205): on Polymarket the favourite's buyer kept `+1.60` cents a share after the fee over 5,000 members, and the
EARN capital stood at `e^5.544` against the `400` the gate asks. **That capital is a test supermartingale: Ville's
inequality bounds by `1/400` the chance that it ever reaches `400`, over the whole sequence, wherever a look stops or
goes on.** This TZ goes on. It draws **5,000 more members by TZ-56a's own rule**, under a new salt, from Polymarket's
CTF markets ending **2026-11-22 to 2026-11-26** and closed by the instant above — days no one has read — appends them to
TZ-56a's 5,000 in draw order, and reads the sequence of 10,000 **once, at its end: EARN, NO EARN or UNDECIDABLE**, at
`1/400`. **It writes none of K0's rules again:** its instrument, `research/tz57-k0-poly-second-look.py` (Appendix A),
loads TZ-56a's committed instrument, `research/tz56-k0-favourite.py`, by its SHA-256 and runs its frame, draw, trades,
money, bets and reading unchanged. **Its rehearsal rebuilds TZ-56a's published Polymarket reading from TZ-56a's own
Release, byte for byte, before any request of the five days** — the same code under this TZ's paths, the start of the
capitals with it. Its inputs leave in the Release **`tz-57-k0-poly-inputs`** (CANON hard rule 16). **An EARN opens the
favourite's live step on Polymarket**, from the live host and the wallet already built (§1, the decisions). Public data
alone, no money, no key, no new server.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz57-work /root/tz57-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz57-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument, staged beside the file it loads

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, and copy TZ-56a's committed
instrument from the same checkout beside it, with this script, verbatim, its one argument the destination:

```
/root/tz04a-env/venv/bin/python -B - /root/tz57-work/stage <<'EOF'
import hashlib, os, shutil, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-57-k0-poly-second-look.md"
K0 = "/root/btc-5m-twap/research/tz56-k0-favourite.py"
DEST = sys.argv[1]
WANT = {
    "research/tz57-k0-poly-second-look.py": "8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942",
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
assert sorted(found) == ["research/tz57-k0-poly-second-look.py"], sorted(found)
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
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` alone, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz57-work/stage/research/tz57-k0-poly-second-look.py`, run from
`/root/tz57-work` — every mode asserts that its current directory is the work tree (`main`). It needs the standard
library alone, and `research/tz56-k0-favourite.py` beside it, which it executes from the bytes whose SHA-256 it asserts
(`load_k0`): **a file at any other hash is BLOCKED before any mode runs.**

### 0.2 Fingerprint

`I0 fingerprint` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`, pointed at this TZ's revision and
row counts, and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-11-28-b`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **75** rows each printed in lines, bytes and SHA-256 — **72** `frozen`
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
- **Disk gate** — `avail` at least `8,700,000,000` bytes (§0.4).

Any of these six failing is BLOCKED. **The rest is printed and carries no threshold:** the units — §3.3 records them for
G-STILL; `telemetry-watch.service`'s state, on which map §6's headroom is conditional; the reward book's store and the
forensic store, beside `df` (map §2.6, §7 item 175), and the margin `avail` + the reward book's stream files, the
`find`'s sum, − `7,300,000,000` − `445,535,636`; the worktrees; and the listing of the directory that holds the
session's own, whose UUID directories `I scratch` names live or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`157,499,106`** bytes (`MEM_FLOOR`): TZ-56a's floor, twice its `PEAK_BOUND`,
`65,679,360`, at the host's ratio TZ-37 measured, `1.199` — `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, an identity the
self-test asserts (map §6 memory; §7 items 93, 131 and 156). **Every mode of this file the sandbox can run peaked below
that bound in the Architect's runs under Python 3.12.3 on 2026-11-28** (§1, the path): `selftest` `44,093,440`,
`fingerprint` `34,455,552`, `probe` `37,289,984`, `number` `34,451,456`, `fetch56` `39,530,496`, `rehearse`
`50,544,640`, `frame` `43,450,368` and `draw` `41,971,712` at one day's size, `redraw` `43,294,720`, `score`
`45,826,048` — `48,091,136` over 10,000 members — `pack` `37,040,128` and `reclaim` `36,913,152`; `still`, `scratch` and
`verify` are TZ-56a's code, which peaked on the host at `28,712,960`, `28,708,864` and `33,447,936` (TZ-56a's report,
§2.9). On the host TZ-56a's modes peaked at most `58,503,168`, its two-venue `redraw` (the same section). Every mode
that reads the venue or the set re-reads `MemAvailable` at its start, again every `60` s below the floor, five reads at
most, the last deciding (TZ-56a's `floor_check`, map §7 item 137); glibc's mmap threshold and arena count are TZ-56a's,
set when its file is loaded (`MALLOC_TUNED`). Map §6 records the host: `1,002,127,360` bytes in all, one processor;
`MemAvailable` read from `251,322,368` to `284,434,432` at TZ-56a's modes' starts, with the liquidation guard running
(TZ-56a's report, §2.9).

**Disk.** `/dev/vda2` free at least **`8,700,000,000`** bytes at each such mode's start (`DISK_GATE`, TZ-56a's), and at
least **`7,400,000,000`** after every 200 replies a source serves and every sorted run or `100,000` frame rows written
(`DISK_FLOOR`, TZ-56a's `disk_check`): the reward book's `STREAM_FLOOR`, `7,300,000,000`, and one slot of its streams at
the cut, `100,000,000` (map §6, disk floors), so nothing this TZ writes can stop the reward book's streams. The gate's
`1,300,000,000` above the floor bounds this run's tree: **TZ-56a's two Polymarket reply files, `148,117,115` bytes,
and the frame and draws rebuilt from them, `57,610,046`; the five days' kept replies, frame and draws, about
`185,000,000` at TZ-56a's Polymarket rates [modelled: `48,422` bytes a listing page over about `313` pages a day, `372`
bytes a frame row over about `23,400` rows a day, `3,878` bytes of kept replies and `370` of the draws file a draw over
about `15,000` draws]; a frame's sort files while it is built, about twice its rows; the redraw; the Release's gzipped
copies; the logs; and §9's forensic copies** — about `600,000,000` expected. A
day's listing at its pages cap, `3,000`, with every market kept would outgrow the margin, and `disk_check` BLOCKs it
before free space falls below the floor. TZ-56a read `9,983,430,656` bytes free at its probe on 2026-11-27 (its report,
§2.1).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (TZ-56a's `mode_number` under this TZ's number): **NUMBER** — `CryptoTZ/` on
`origin/main` holds `CryptoTZ/TZ-57-k0-poly-second-look.md` and no other file whose name begins with `TZ-57-`, and
`CryptoReports/` none (CANON hard rule 2); `FAIL` is BLOCKED. Then `git -C /root/btc-5m-twap ls-remote origin`, into
`logs/05-refs.log`, printed as counts by prefix and every line that differs from map §1's read (map §7 item 177).
**BLOCKED** where `refs/heads/tz-57-k0-poly-second-look` or `refs/tags/tz-57-k0-poly-inputs` already exists, or `main`
does not carry revision `2026-11-28-b`.

---

## 1. Why this TZ exists

Function names here are Appendix A's, or TZ-56a's instrument's where written `k0.`.

**The question** — CANON PART II, the K track, K0 on its control venue, looked at again: on Polymarket's CTF markets,
does the favourite's side, acquired at a traded price in `[0.80, 0.95)` within the day before the market closed and held
to settlement, earn after a taker's fee? **Why it is asked again:** TZ-56a read it UNDECIDABLE — `+1.60` cents a share
after the fee, `+1.88` before it, over 5,000 members of the markets ending 2026-11-16 to 2026-11-21, the EARN capital's
log `5.544303` against `ln 400` = `5.991465` (its report, §2.6; map §7 item 205). Polymarket is the venue this project
already trades — its live host in Sofia and the bot's wallet are built (map §6) — so a decided reading there opens a
live step without a new account; UNDECIDABLE "closes nothing and admits nothing" (CANON PART II).

**Why a continuation, and why it is exact.** TZ-56a's two capitals are products of factors `1 + λᵢ sᵢ`, each `λᵢ` fixed
before its member is read. Under each null — EARN's, that every member's money has a mean of at most `0` given those
before it; NO EARN's, at least `δ` = `1` cent — each capital is a nonnegative supermartingale, member by member, so by
**Ville's inequality the probability that it ever reaches `400`, at any member of the whole sequence, is at most
`1/400`** — whatever rule decides where to look and whether to go on. A look that goes on after an UNDECIDABLE keeps the
sequence's false-reading probability at `1/400`; a fresh test on new days would have to spend a new `1/400` and throw
away what TZ-56a measured. **So this TZ appends 5,000 new members to TZ-56a's 5,000, in draw order, and reads both
capitals over the 10,000 at the last one, with TZ-56a's bets unchanged** — the same `d`, the same caps, the running
variance carried across the boundary. The null is composite over the two sets of days: EARN rejects that the favourite's
money had a mean of at most `0` on TZ-56a's days and on these — that both did not pay, not that each did. **Read at the
end, EARN needs the new members to multiply the capital by at least `e^0.447`, `1.56` times:** a second week that lost
would erode it instead. **NO EARN is out of this look's reach unless the favourite loses about `2` cents a
share:** its capital stood at `e^−27.95` at TZ-56a's last member, `33.94` short of `ln 400` in
log, and 5,000 members at a true `−1` cent climb a median `18.7` of it, `30.6` at most in 100 runs; at `−2` cents about
half the runs cross [modelled, the simulation below]. Against TZ-56a's `+1.60`, the answers here are EARN or
UNDECIDABLE.

**The frame — TZ-56a's rule, on five new days** (`k0.poly_class`, `k0.listing_url`, `k0.build_frame`): for each day `d`
of **2026-11-22 to 2026-11-26**, gamma's `GET /markets/keyset` with `limit=100`, `closed=true` and `end_date_min`,
`end_date_max` an hour past both ends, page by page on its `next_cursor`. A market is a row where it **closed at or
before 2026-11-28 12:00:00 UTC** (`CLOSED_BY`, 36 hours after the last day ends — TZ-56a's rule), its document is the
CTF protocol's — `version` `v1` — its `endDate` falls in one of the five days, it has two outcomes and two tokens, it
resolved wholly to one, it carries its `closedTime` and an event; otherwise it is counted by the first of `late`,
`version`, `outside`, `shape`, `result`, `close`, `event`. **The `version` rule now takes more than the pilot:** by the
venue's migration guide, read and not measured (CANON §1.1; map §7 item 186), Protocol V2 reached BNB, DOGE, HYPE, SOL,
XRP and ZEC Up/Down and three temperature markets on 2026-11-23, and BTC and ETH Up/Down, other crypto, the remaining
weather, commodities, finance and minor sports on 2026-11-24; a market it reached whose document reads `v2` is counted
out of the frame by the rule TZ-56a fixed, so the frame leans, from those days on, to the markets still on the CTF
protocol — politics, culture, technology and economics, which no phase names, and the major sports, which its Phase 3
moves on 2026-12-01. A market listed more than once is classified at its first listing alone; a listing that returns a
market outside the range it asked for is BLOCKED; the frame is written sorted by day, key and id; **a day's listing of
more than `3,000` pages, or a frame of more than `100,000` series-days, is BLOCKED** (`k0.FRAME_PAGES_MAX`,
`k0.GROUPS_MAX`). Its **key** is its event's series, or its event where it has none. **G-FRAME:** every one of the five
days holds rows.

**The draw — TZ-56a's, under its own salt** (`k0.uidx`, `k0.run_draws`): a series and day first, then a market of it,
each uniform, with replacement — draw `k = 0, 1, 2, …` takes group `uidx("TZ-57-K0-POLY", "polymarket", k, 1, groups)`
and in it row `uidx("TZ-57-K0-POLY", "polymarket", k, 2, rows)`, the SHA-256 of `TZ-57-K0-POLY|polymarket|<k>|<stage>`,
big-endian, modulo the count. A drawn market is read once and its result kept for every later draw of it. **A member** is
a draw whose market's fee is readable — its document's `feeSchedule` with `exponent` 1 and `takerOnly`, a rate in
`[0, 0.14]`, or fees off — and which has at least one counted trade; every other draw is a non-member, `fee` or
`no_trade`. **The draws run until the 5,000th member, at most `40,000` draws** (`DRAWS_MAX`, TZ-56a's for Polymarket);
fewer members is G-SET's BLOCK. The members are independent draws from the five days' qualifying markets, each weighed by
its group's share.

**A member's trades and money — TZ-56a's** (`k0.poly_market`, `k0.poly_trade`, `k0.money`): every taker's fill of the
market executed in `[closedTime − 86,400 s, closedTime)` that acquired a side at a price `p` with `0.80 ≤ p < 0.95` — a
`BUY` of an outcome at its price, or a `SELL` of the other at `1 − p`, each fill's token asserted its outcome's — read by
Data API v2's `/v2/trades` for the condition, `taker_only=true`, newest first, until a page reaches past the hold. **The
fee** is the taker's fee the market's document states at the run, `rate × p × (1 − p)` a share (map §7 item 201). **`y`**
= the mean over its counted trades of `1{the side won} − p − fee(p)`, in `(−1, 1/5]`; the side won where `outcomePrices`
puts `1` on it. **A label is read only by `rehearse`, of TZ-56a's published set, and by `score`** (§2 item 8).

**The test — TZ-56a's bets over one sequence** (`member_xs`, `capitals`, `k0.bet_log`, `k0.reading`). `x = (y + 1) /
(6/5)`. **The sequence: TZ-56a's 5,000 Polymarket members in their draw order, rebuilt by `rehearse` from TZ-56a's
Release, then this TZ's 5,000 in theirs** — a market drawn twice counted twice.

- **EARN** rejects that the mean `y` is at most `0`: the capital `∏ (1 + λᵢ (xᵢ − 5/6))` over all 10,000.
- **NO EARN** rejects that it is at least `δ = 1` cent: the capital `∏ (1 + λᵢ (101/120 − xᵢ))`.
- `λᵢ = min(d / vᵢ, cap)`, `vᵢ = (1/4 + the sum over j < i of (xⱼ − μⱼ)²) / i`, `μⱼ = (1/2 + x₁ + … + xⱼ) / (j + 1)`, the
  sums running from TZ-56a's first member; `d` `1/60`, `cap` `3/5` and `60/19` (`k0.D_E`, `k0.CAP_E`, `k0.D_N`,
  `k0.CAP_N`). Every figure at 60 significant digits, every member's money in exact rationals.
- **Read once, at the 10,000th member:** **EARN** where the EARN capital's log reaches `ln 400`, **NO EARN** where only
  the NO EARN capital's does, **UNDECIDABLE** otherwise. **False-reading probability: at most `1/400` an answer, for the
  sequence as a whole** (Ville), exact for the two sets of days' populations the draws sample.

**Power, before any label — deciding nothing after one** (CANON PART II). The Architect simulated the reading, his own
code: TZ-56a's 5,000 Polymarket members' money, resampled with replacement, shifted to the alternative and held in
`(−1, 1/5]`, 400 runs a point, each continuing TZ-56a's two capitals from their state at its 5,000th member and read at
the end. **At 5,000 new members: EARN `0.975` at a true `+2` cents a share, `0.848` at `+1.6`, `0.32` at `+1`, `0.05` at
`+0.5`, `0.000` at `0`;** at 2,500 new members `0.935`, `0.797`, `0.318`, `0.087` and `0.015`. NO EARN `0.000` at every
point down to `−1` cent. In-sample, on TZ-56a's set, which is read; no datum of this TZ. **Read once at the end rather
than at any crossing:** from a capital already at `e^5.544`, a reading at any member would cross on noise alone in
about two runs of three at a true `0` (the same simulation, `0.640`) — which Ville still bounds at `1/400` over the whole
sequence, but which would make this look the cheapest part of it; the end reading spends its bets on 5,000 members and
reads them all.

**What a reading is, and is not.** EARN says that the eleven days, as one sequence, paid the favourite's buyer after the
fee beyond what the draws' chance explains — on the prices takers chose, at the instants they chose, not those a bot of
ours would meet: the live step measures its own fills. It does not remove what moved every market of a week together,
and these five days' population differs from TZ-56a's by the `v2` markets the migration took out; `score` prints, barred,
the new members' own figures — their mean, their own capitals from `1`, by day, on the trades at least `300` s before the
close, on members that bought both sides, and by fee type — so that the verdict sees how much of the reading is the
second week's.

**The decisions, fixed now, before any of the five days is read** (CANON PART II, the K track): **EARN** — the
favourite's live step on Polymarket opens, its own TZ: a unit on the live host in Sofia trading from the bot's wallet,
at the minimum size, with a fixed loss limit, on the markets this reading covers; **UNDECIDABLE** — no live step of the
favourite opens on Polymarket, and the sequence stays open: a further look continues it only by a TZ of its own, on days
no one has read; **NO EARN** — the favourite closes on Polymarket. **Kalshi's K1 goes on whatever this reads** (map
§5, §7 item 207).

**The path, proved by the Architect on 2026-11-28 in two runs, the last from 07:57 to 08:03 UTC**, under Python 3.12.3,
against a checkout of `main` at `71e7608` with this revision's map: `selftest` — TZ-56a's `SELFTEST PASS: 67 of 67
checks`, then `SELFTEST PASS: 29 of 29 checks`; `fingerprint` — `FINGERPRINT PASS`, 72 of 72 `frozen` rows equal;
`fetch56` — TZ-56a's three assets by their SHA-256, `148,121,444` bytes in `10` s; **`rehearse` — `G-REHEARSAL PASS: 10
of 10 figures equal to TZ-56a's published Polymarket reading`, in `36` s**; then the whole path at one day's size on a
test copy that changed only the days, the instants, the salt, the count, the branch and the work tree — 2026-11-12, read
already, 300 members — `frame` `22,811` rows from `288` pages in `73` s, `draw` `880` draws and `664` requests in `171`
s, `redraw` 2 of 2 byte for byte, `score` twice and `pack` twice the same bytes, and `reclaim`. Its rates and peaks are
§0.4's and §6's.

**What this TZ decides.**

1. **The instrument**, `research/tz57-k0-poly-second-look.py`, on the branch `tz-57-k0-poly-second-look`; `main` carries
   it once the Boss merges after the verdict.
2. **TZ-56a's Polymarket reading rebuilt from its Release, byte for byte** — and only then any request of the five days.
3. **The frame and the draws on disk under their SHA-256 in `state.json`, rebuilt from their kept replies byte for byte,
   and the instrument's commit on `origin`** — and only then the labels, read once a run by `score`.
4. **K0's second look on Polymarket**, and through the decisions above Polymarket's next step.
5. **The Release `tz-57-k0-poly-inputs`** on a lightweight tag at the instrument's commit: the five days' frame and
   draws, every reply kept and the score, verified by name, size, digest and a full anonymous download.
6. **Nothing on the host is touched** but this TZ's tree, the forensic store by exclusive create, and the directories
   earlier sessions left (§9).

**Data hygiene** (map §7 item 96). **No market of the set has been read by anyone:** no TZ and no session of the
Architect has read a listing, a fill, a price or a result of a Polymarket market ending 2026-11-22 to 2026-11-26 (map
§5). Two artifacts touch their edges, and neither read an outcome of the set or a trade inside a member's hold: TZ-56a's
Release holds its listing of 2026-11-21, which reached an hour past that day and so returned the documents of markets
ending before 01:00 UTC on 2026-11-22 — each counted out `late`, `version` or `outside` before its `outcomePrices` was
looked at, by TZ-56a's `poly_class` and by the Architect's re-derivation alike, and printed by no line; and the reward
book's streams of 2026-11-10 to 2026-11-12, which the Architect read for H's exploration (map §7 item 206), hold the
books and trades of reward markets ending 14 days or more after each day — 2026-11-24 to 2026-11-26 among them — a
fortnight before their ends, outside every member's hold, and no outcome. Every constant of this TZ — the days, the
instant, the salt, `NEED`, the end reading and the decisions — was fixed on TZ-56a's reading and the CANON alone. §2
bars any read of the five days outside the instrument's modes.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz57-k0-poly-second-look.py` — new, byte for byte Appendix A's, on branch `tz-57-k0-poly-second-look`, then
   a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-57-k0-poly-second-look-report.md` — straight to `main`, in one commit. **The one path pushed to
   `main`, and the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; **and, by B-UPLOAD alone, the Release on the lightweight
tag `tz-57-k0-poly-inputs` at the instrument's commit**, published and not the latest, with §3.10's assets — **the named
exemption to items 8 and 10:** they carry the five days' prices, results and every reply, because publishing a
reading's inputs is CANON hard rule 16.

**Host paths it may write:** `/root/tz57-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); and in the
primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/` for the
report. **Host paths it removes, under §9 alone:** `/root/tz57-work/` with its worktree, and the directories `I scratch`
names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — `/var/lib/btc-recorder`,
   `btc-chainbook`, `btc-pairbook`, `btc-rewardbook`, both archives' state, `/var/lib/adv3-bot`, `/etc/adv3-bot`,
   `/var/lib/liq-guard` and `/etc/liq-guard`: both audit hooks refuse every open and listing there (`policy`,
   `k0.policy`); only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.13's repeat of them read those roots.
3. **No unit is signalled, started, stopped, enabled, disabled or changed.** `systemctl show`, `is-enabled` and
   `is-active` are this TZ's reads of a unit, and `journalctl -u` and `/var/log/apt/history.log` its reads of why one
   changed, at §3.13 alone.
4. `/root/tz04a-env/`, `/root/tz01-env/` and every tree of map §3 are not modified; `/root/btc-forensics/` only by §9's
   exclusive create.
5. **Requests:** `gamma-api.polymarket.com` and `data-api.polymarket.com`, anonymously, through `k0.Net.get` and its
   headers `User-Agent: btc-5m-twap-tz57`, `Accept: application/json`, `Accept-Encoding: gzip`, in `probe`, `frame` and
   `draw` alone; `github.com` and its download hosts in `fetch56`, and `api.github.com`, `github.com` and its download
   hosts in `verify`, anonymously; `git` against `origin`; `gh` for the pull request, git's credential and B-UPLOAD.
   **No other request — no Kalshi request, no authenticated venue call, no order, no key of any venue — and no read of
   the five days by any command but the instrument's modes.** These bind every request of the session, the Executor's
   own included (map §7 item 77).
6. **No process** but `git`, `systemctl` and `stat` from the instrument (`policy`); the shell's own commands as §0, §3
   and §9 name them.
7. Nothing is pushed to `main` except the report of item 2.
8. **No label of the set is read before the frame and the draws are on disk under the SHA-256 `state.json` records,
   TZ-56a's rebuilt frame and draws under theirs, and the instrument's commit is on `origin`** — `score` asserts all
   three (`label_gate`). A label is a Polymarket market's `outcomePrices`. Exemptions, each named because the body needs
   it: (a) `frame`, which keeps a market as a row only where it resolved to one side, keeps every reply verbatim and
   writes each row's label into the frame file uninterpreted — `draw` never reads a row's label; (b) `rehearse`, which
   reads the labels of TZ-56a's set, published in TZ-56a's Release and read by TZ-56a's `score`; (c) `score`, which reads
   the set's labels once a run, each run a line of the read ledger.
9. **The fail-fast stops the draws** where after its 300th draw the time to 5,000 members projects past `10,800` s
   (`k0.run_draws`) — BLOCKED.
10. **No single market's or trade's price, size or result is printed or written outside `/root/tz57-work/`** but in the
    Release: the instrument prints sums over a frame, a day, the members, a subset of them or a fee type of at
    least 30 — TZ-56a's `score_venue` filters its fee types alone, and a barred cell of a day, of the slow trades or of
    the members that bought both sides or one, if under 30, is printed and the report names it so. **This binds the
    Executor's own reads** (map §7 item 118): no file under `run/`, `rehearsal/`, `redraw/` or `release/` is printed,
    whole or in part, by any command but the instrument's modes and `sha256sum`, `stat`, `wc` and `du`; `state.json`,
    the read ledger, `release-set.json`, `verify.json` and every file under `logs/` may be printed.
11. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz57-work/wt/research/tz57-k0-poly-second-look.py`
is written **`I`**; a mode is `I <mode>`, run from `/root/tz57-work`. The worktree's `research/` holds TZ-56a's file at
its frozen hash (map §0), which `I` loads beside itself. Every command's output goes to `logs/`, one file per step, and is
quoted in the report. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`; **on a BLOCK or a FAIL after it**, the run goes to §3.13 and §9, skipping every step that needs a PASS
it lacks.

**Where the session's permission classifier refuses a command of a block named B-…**, the Executor prints the block
unchanged, the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it through the reads
this TZ names — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and 144).

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-57-k0-poly-second-look /root/tz57-work/wt origin/main
install -m 0644 /root/tz57-work/stage/research/tz57-k0-poly-second-look.py /root/tz57-work/wt/research/tz57-k0-poly-second-look.py
sha256sum /root/tz57-work/wt/research/tz57-k0-poly-second-look.py /root/tz57-work/wt/research/tz56-k0-favourite.py
git -C /root/tz57-work/wt add research/tz57-k0-poly-second-look.py
git -C /root/tz57-work/wt commit -m "TZ-57: K0's second look on Polymarket - research/tz57-k0-poly-second-look.py"
git -C /root/tz57-work/wt push -u origin tz-57-k0-poly-second-look
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-57-k0-poly-second-look
```

`sha256sum` prints §0.1's two hashes; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-57-k0-poly-second-look`, its title the commit's.

### 3.2 The self-test

`I selftest` into `logs/32-selftest.log`: TZ-56a's checks on this host first, under this TZ's work tree —
**`SELFTEST PASS: 67 of 67 checks`** — then this file's — **`SELFTEST PASS: 29 of 29 checks`**; no request (§7 V3).

### 3.3 The units, and the directories beside this session

`I still` into `logs/33-still.log` records the five units' `MainPID`, `NRestarts` and `ActiveState`. Then
`I scratch "$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above
`$S` — names each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for
the earlier ones alone, one paste:

```
cd /root/tz57-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz57-work/wt/research/tz57-k0-poly-second-look.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 G-PROBE

`I probe` into `logs/34-probe.log` (`mode_probe`): one request per endpoint through TZ-56a's `Net.get` with this TZ's
headers — gamma's keyset page and a Data API trades page of 2026-11-12, read already, the very requests TZ-56a's probe
made — each asserted served `200` and parsed with its keys, its bytes, SHA-256 and the request's headers printed.
**`G-PROBE PASS: 2 of 2`**; any refusal is BLOCKED and printed in the venue's words (map §7 item 191). No request of
the five days.

### 3.5 G-REHEARSAL — TZ-56a's Polymarket reading, rebuilt from its Release

`I fetch56` into `logs/35-fetch56.log` (`mode_fetch56`): TZ-56a's three Polymarket inputs from its Release
`tz-56a-k0-inputs`, anonymously — its frame's and its draws' kept replies and its score — each asserted by its size and
SHA-256, the kept replies indexed for TZ-56a's `Sink`. **`FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and
SHA-256`.** Then `I rehearse` into `logs/35-rehearse.log` (`mode_rehearse`), no request: TZ-56a's `venue_phase` rebuilds
its Polymarket frame and draws under `rehearsal/` from those replies alone, under TZ-56a's days, instant, salt and
counts, and TZ-56a's `score_venue` scores them; ten figures, each printed beside TZ-56a's — the frame's rows, its
series-days, its other rows by reason, the draws considered, the members, the draws' label-free SHA-256, the frame's
and the draws file's SHA-256, the score's document equal to TZ-56a's published `tz56a-score.json` whole, and both log
capitals at the 5,000th member — the start of the second look — equal to that file's. **`G-REHEARSAL PASS: 10 of 10
figures equal to TZ-56a's published Polymarket reading`**; any difference is BLOCKED. The start is written to
`state.json`, and `score` asserts its own equal to it. About one minute.

### 3.6 The frame — G-FRAME

```
cd /root/tz57-work && while [ "$(date -u +%s)" -lt 1795867200 ]; do sleep 60; done; date -u
```

It runs in the background where the instant is more than five minutes away, its output read until it prints the date;
then `I frame` into `logs/36-frame.log` (`mode_frame`), **in the background** (the harness's own; map §6, harness), the
log read until its last line. It frames Polymarket over the five days, every reply kept in
`run/raw-frame-polymarket.jsonl.gz` before it is used. **Where the process ends before its last line** — the session's
restart, a dropped connection — **`I frame` is run again, appending to the same log:** it replays every reply it kept,
asserting each answers the very request it makes, cuts off a reply cut short, and goes on from there (`k0.Source`).
**`G-FRAME PASS`**: every one of the five days holds rows. About three to five minutes (§6).

### 3.7 The draws — G-SET

`I draw` into `logs/37-draw.log` (`mode_draw`), in the background, run again on an early end exactly as §3.6. The
draws to 5,000 members, every reply kept in `run/raw-draw-polymarket.jsonl.gz`; the draws written to
`run/draws-polymarket.jsonl` and its SHA-256 to `state.json`. **`G-SET PASS: 5000 members`.** The fail-fast (§2 item 9)
prints its projection after the 300th draw. About twenty to thirty-five minutes (§6).

### 3.8 DETERMINISM — the frame and the draws again, from the kept replies alone

`I redraw` into `logs/38-redraw.log` (`mode_redraw`): no request; the frame and the draws rebuilt from the kept replies
under `redraw/`, each file's SHA-256 equal to the one `frame` and `draw` wrote and `state.json` records.
**`DETERMINISM PASS: 2 of 2`.**

### 3.9 The score, twice

`I score` into `logs/39-score-1.log`, then again into `logs/39-score-2.log` (`mode_score`): `label_gate` first; the
start asserted equal to `rehearse`'s; the new members' mean money a share after the fee, before it and the fee; TZ-56a's
capitals at its 5,000th member; the sequence of 10,000 — its mean money, both log capitals beside `ln 400`, and the
reading; the barred line; `run/score.json` written by the first run and asserted byte for byte by the second
(**DETERMINISM**). The report prints the instant §3.1's push reached `origin` beside the instant of `score`'s first run
(map §7 item 63).

### 3.10 The pack

`I pack` into `logs/310-pack-1.log`, then again into `logs/310-pack-2.log` (`mode_pack`): the Release's five assets
under `release/` — the frame and the draws gzipped, the two kept-reply files and the score as they are — each name,
bytes and SHA-256 printed, `release-set.json` and `release-notes.md` written by the first run and asserted byte for byte
by the second. TZ-56a's inputs are not re-published: they are its Release's, named in the notes.

### 3.11 B-UPLOAD — the Release

One paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz57-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-57-k0-poly-second-look | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-57-k0-poly-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-57 K0 second look inputs" --notes-file release-notes.md --latest=false >> logs/311-upload.log 2>&1 && gh release upload tz-57-k0-poly-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz57-* >> logs/311-upload.log 2>&1; echo "exit=$?" >> logs/311-upload.log; date -u >> logs/311-upload.log
```

`exit=0` and its date. B-UPLOAD sits inside the run at the point that needs it, never before `EXECUTE` (map §7 item
132). A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one paste, and
nothing else; the Release is never deleted.

### 3.12 G-TAG, G-UPLOAD and G-DOWNLOAD

At least `120` s after B-UPLOAD's date (map §6, GitHub Releases), `I verify` into `logs/312-verify.log`
(TZ-56a's `mode_verify`, pointed at this TZ's tag and set), with no credential: the Release on `tz-57-k0-poly-inputs`
holds the five assets by name, size, `uploaded` state and `sha256:` digest, none beyond them; each downloads anonymously
to its set's bytes and SHA-256; the tag on `origin` is lightweight at the pack's commit. **`G-UPLOAD PASS: 5 of 5 …
G-DOWNLOAD PASS: 5 of 5 … G-TAG PASS`**, `verify.json` written.

### 3.13 The units again, and the closing reads

`I still` into `logs/313-still.log`: **G-STILL** — the five units' `MainPID`, `NRestarts` and `ActiveState` as §3.3
recorded them; a change is FAIL, printed, its cause read from `journalctl -u <unit> --since <§3.3's instant>` and
`/var/log/apt/history.log`'s last 40 lines into the same log (map §7 item 120's rule), and changes no reading. Then
§0.3's commands again into `logs/313-host.log`, and `git -C /root/btc-5m-twap ls-remote origin` as §0.5 prints it.

---

## 4. The gates — fixed here, before any of their data exists

### 4.1 G-REHEARSAL

TZ-56a's Polymarket set, read already and published: `rehearse`'s ten figures, computed by TZ-56a's committed code from
TZ-56a's published kept replies under this TZ's paths, **equal to TZ-56a's report and Release** — the frame's `140,287`
rows in `1,972` series-days, its other rows `late` `458`, `outside` `6,633`, `result` `485` and `version` `11,894`; the
draws `14,707` considered and `5,000` members; the draws' label-free SHA-256 `da78edc9…6d6596`; the frame's
`158200993b…d25320` and the draws file's `6723e621…a68fe8`; the score's document equal to `tz56a-score.json`; and the
start, its two log capitals. **PASS: 10 of 10 equal.** It proves that this TZ's paths, headers and overrides leave
TZ-56a's rules exactly as they ran, and that the sequence this TZ continues is TZ-56a's, member for member. **It reads
kept replies a Release holds, never the venue:** a day's listing moves after the day (map §7 item 203), and no gate
compares a live reading with a literal computed from the venue at another time (item 204).

**The Architect's runs, 2026-11-28, Python 3.12.3:** `fetch56` `148,121,444` bytes in `9` and `10` s; `rehearse`
`G-REHEARSAL PASS: 10 of 10` in `35` and `36` s, the start EARN `5.544303`, NO EARN `−27.951808` — TZ-56a's published
`5.544303…` and `−27.951808…`.

### 4.2 G-PROBE — `2 of 2` endpoints served `200` and parsed (§3.4).

### 4.3 G-FRAME — every one of the five days holds at least one row (§3.6).

### 4.4 G-SET — `5,000` members within `40,000` draws; the fail-fast of §2 item 9 not tripped (§3.7).

### 4.5 DETERMINISM — `redraw`'s two files and `score`'s and `pack`'s second runs, byte for byte (§3.8 to §3.10).

### 4.6 K0's second look on Polymarket — one reading, at the 10,000th member

| reading | where |
|---|---|
| **EARN** | the log of the EARN capital over the 10,000 members at or above `ln 400` = `5.991464547107981986870447152285081551353203245978056460308015820921932` |
| **NO EARN** | not EARN, and the log of the NO EARN capital over the 10,000 at or above `ln 400` |
| **UNDECIDABLE** | neither |

**`α = 1/400` an answer, for TZ-56a's Polymarket sequence and its continuation together**, by Ville's inequality (§1).
Power at 5,000 new members, the Architect's simulation (§1): EARN `0.975` at a true `+2` cents a share, `0.848` at
`+1.6`, `0.32` at `+1`; NO EARN `0.000` down to a true `−1` cent. **Power sized this look before any label; it decides
nothing once one is read** (CANON PART II; map §7 item 60). The new members' own capitals, from `1`, are barred: they
are printed and decide nothing. Then §1's decisions.

### 4.7 G-UPLOAD, G-DOWNLOAD and G-TAG — `5 of 5` by the API's record, `5 of 5` by download, the tag lightweight at the
pack's commit (§3.12).

### 4.8 G-STILL — the five units unchanged from §3.3 to §3.13; recorded, reading nothing.

---

## 5. The instrument

`research/tz57-k0-poly-second-look.py`, Appendix A, standard library alone, Python 3.12. Its modes are its docstring's.
**It writes none of K0's rules:** `load_k0` executes TZ-56a's committed instrument from the bytes whose SHA-256 it asserts,
`7241a14a…335db` — a `frozen` row of map §0 — and points that code at this TZ: its work tree, state, ledger and Release
paths, its branch, tag, headers, map revision, row counts and number. Every venue request is TZ-56a's `Net.get` — one at
a time, at least `0.1` s apart on gamma and the Data API, gzip asked and undone, `429` and `5xx` and a dropped connection
asked again after the venue's reset hint or `2^try` s, twenty tries at most, any other refusal BLOCKED in the venue's
words; every reply is kept by TZ-56a's `Sink` before it is used and replayed by its `Source`, each asserted to answer the
very request the code makes; the frame is `k0.build_frame`, the draws `k0.run_draws`, a member's money `k0.money`, the
bets `k0.bet_log` and the reading `k0.reading` — §1's rules, unchanged.

**Its own code is the continuation and its plumbing:** `fetch56` downloads TZ-56a's three Polymarket inputs by their
SHA-256 and writes the index of their gzip members that TZ-56a's `Sink` keeps beside a file (`member_ends`,
`write_index`); `rehearse` rebuilds TZ-56a's frame, draws and score from them through `k0.venue_phase` and
`k0.score_venue`; `member_xs` is `k0.score_venue`'s own loop over a draws file — each member's `x` from `k0.money` and
`k0.x_of`, in draw order — and `capitals` is `k0.bet_log` twice, so that `score_doc` can run the two capitals over TZ-56a's
5,000 members and then this TZ's 5,000 as one sequence. **Two audit hooks govern the process:** TZ-56a's, installed when
its file is loaded and given, mode by mode, the TZ-56a mode whose rights this one needs (`K0_MODE`: `fetch56` runs under
`verify`'s, `rehearse` under `redraw`'s), and this file's own, `policy`, which refuses every open, listing, request and
process §2 does not give the running mode — both must allow an event. Every mode prints its peak, glibc's settings and
both hooks' refusals on every exit (map §7 item 151). **Every draw considered, member or not, is a line of the draws file
with its reason, in order, published in the Release** — the population disclosed whole (map §7 item 105); the logs print
its counts.

**Its self-test** runs TZ-56a's 67 checks first, on this host and under this TZ's work tree, and then its own 29: TZ-56a's
file by its SHA-256 and every override in place; the days, the instant and the salt against `datetime` and `hashlib`;
both hooks' answers by mode; the index of a kept-reply file equal to the one TZ-56a's `Sink` writes, a member cut short
refused; `member_xs` and `capitals` equal to `k0.score_venue` on TZ-56a's synthetic world, and the sequence's order
mattering; TZ-56a's three assets left to its Release by `reclaim`; the Release's five assets; the number.

---

## 6. Cost

At the populations' upper bounds, from TZ-56a's run on the host on 2026-11-27 (its report, §2.3 and §2.4) and the
Architect's runs of 2026-11-28 (§1, the path). **The listing's pages a day:** Polymarket `236` to `571` on 2026-11-16 to
2026-11-21, `1,881` in all, the Saturday the largest; the five days here run Sunday to Thursday, 2026-11-26 the United
States' Thanksgiving.

| step | requests | wall clock | compute | at its bound |
|---|---|---|---|---|
| `probe` | 2 | under 10 s | under 1 s | — |
| `fetch56` | 3 downloads | about 10 s | about 3 s | `148,121,444` bytes; `9` and `10` s on 2026-11-28 |
| `rehearse` | 0 | about 40 s | about 40 s | TZ-56a's `1,881` frame replies and `8,956` draw replies replayed, `140,287` rows sorted; `35` and `36` s on 2026-11-28 |
| `frame` | about 1,600 gamma | about 3 to 5 min | about 1 min | TZ-56a's `1,881` pages in `205` s; `FRAME_PAGES_MAX` `3,000` a day, `15,000` pages, about `27` min at that rate — the disk floor BLOCKs a frame that large before it is whole (§0.4) |
| `draw` | about 9,000 to 15,000 | about 20 to 35 min | under 5 min | `40,000` draws, about `24,400` requests, about `3,530` s at TZ-56a's `0.088` s a draw; TZ-56a's bound with no network `51` s |
| `redraw` | 0 | about 1 min | about 1 min | every kept reply parsed once more, the frame sorted again; `rehearse`'s figure for TZ-56a's six days |
| `score` ×2 | 0 | under 1 min each | under 1 min each | `10,000` members' two capitals at 60 digits and the new members' barred figures: `3.8` s on 2026-11-28 |
| `pack` ×2 | 0 | under 1 min each | under 1 min each | the frame gzipped a megabyte at a time |
| `verify` | 2 API, 5 downloads | under 3 min | under 1 min | about `150,000,000` bytes, `250,000,000` at the draws' bound, at map §6's `13,000,000` a second |
| `reclaim` | 0 | under 1 min | under 1 min | at most `1,300,000,000` bytes, the gate's margin |

**The fail-fast:** the draws projected past `10,800` s after their 300th (`k0.run_draws`), from their own draws and
members so far — at TZ-56a's Polymarket rates, 300 draws, 103 members and 45 s, it projected `14,563` draws and `2,177` s,
and at the path's on 2026-11-12, 300 draws, 107 members and 67 s, about `3,130` s for about `14,000` draws; it trips below
about a third of the slower. **No step reaches `3,600` s of compute**; the wall clock is the venue's rate limits, and
every step that waits on them resumes from its kept replies.

**What could BLOCK, and where:** a refusal of the venue or of GitHub (§3.4, §3.5 or later, in its words); an asset of
TZ-56a's Release at another size or hash; any of the rehearsal's ten figures; a listing past its pages cap or the frame
past `100,000` series-days; a day without rows; fewer than 5,000 members in `40,000` draws; the fail-fast; any replay
that answers another request; the label gate; any determinism; the Release's proof. **Each is BLOCKED where it stands;
nothing is retried but a mode run again to resume.**

---

## 7. Validation

Every check is an assert of the mode named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-11-28-b; anchors 6 of 6, 4 re-derived; rows 75: frozen 72 of 72 equal, tracked 2, reported 1` |
| **V2** | §0.5 | `I0 number` | `NUMBER PASS - 2 of 2` |
| **V3** | §3.2 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 29 of 29 checks`; `opens, requests and processes refused: 0` |
| **V4** | §3.4 | `I probe` | `G-PROBE PASS: 2 of 2 endpoints served and parsed` |
| **V5** | §3.5 | `I fetch56`, `I rehearse` | three `fetched` lines and `FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256`; ten `G-REHEARSAL … equal` lines, the capitals line `EARN 5.544303, NO EARN -27.951808`, and `G-REHEARSAL PASS: 10 of 10 figures equal to TZ-56a's published Polymarket reading` |
| **V6** | §3.6 | `I frame` | `now <the run's instant>Z, at or after 2026-11-28T12:00:00Z`; each day with its pages and markets listed; the rows by day, five days each above 0; `G-FRAME PASS: every one of the five days holds rows` |
| **V7** | §3.7 | `I draw` | the projection line; `G-SET PASS: 5000 members` |
| **V8** | §3.8 | `I redraw` | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` |
| **V9** | §3.9 | `I score` twice | `label gate: …`; the new members' line; `TZ-56a's capitals at its 5,000th member: EARN 5.544303, NO EARN -27.951808`; the sequence's line; the barred line; `K0, the second look on Polymarket: <reading>`; the second run `unchanged …score.json` |
| **V10** | §3.10 | `I pack` twice | five `asset` lines; `PACK: 5 assets, …`; the second run's `unchanged` lines |
| **V11** | §3.11 | B-UPLOAD | `exit=0` and its date |
| **V12** | §3.12 | `I verify` | five `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 … G-TAG PASS: tz-57-k0-poly-inputs at <commit>` |
| **V13** | §3.13 | `I still` | `G-STILL PASS` or `FAIL` with its cause |
| **V14** | §9 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: …`; `tz57-work exit=1` |
| **V15** | every mode | its last lines | `peak memory of this run: <n> bytes`, recorded, not asserted; `malloc tuned: True`; `opens, requests and processes refused: 0` |

---

## 8. The report

The contract's §8, and in its `## 2. Measurements`: `fetch56`'s three assets and the rehearsal's ten figures; the frame —
rows, groups, the others by reason, pages and rows by day; the draws — considered, members, markets fetched, reasons,
requests, retries, the time; the score's every line, the barred one under its own heading; the Release's assets. In
`## 4. Gate`: §4.6's table filled — both log capitals at TZ-56a's 5,000th member and at the 10,000th to six decimals, the
mean money a share after the fee over the 10,000 and over the new 5,000 to four, the reading — and §1's decision it
takes. Every figure is quoted from a log line the instrument printed (map §7 item 82). The report names by SHA-256
`state.json`, `release-set.json`, `verify.json` and `run/score.json`.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.13 has run:

1. **The report's draft**, `CryptoReports/TZ-57-k0-poly-second-look-report.md` in the primary checkout, uncommitted,
   naming by SHA-256 every file it cites — `state.json`, `release-set.json`, `verify.json` and `run/score.json` among
   them.
2. **`I reclaim /root/tz57-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports in
   `CryptoReports/` name by hash — the draft counts — or keep by name — `state.json`, `read-ledger.jsonl`,
   `release-set.json`, `verify.json`, `release-notes.md` and every file under `logs/` — copied into
   `/root/btc-forensics/` as `tz57-work--<path with / as -->` by exclusive create and its hash checked, **but a file a
   public Release holds by that hash, which is named with its asset and left to it** (map §7 item 167) — this TZ's five,
   and TZ-56a's three under `rehearsal/`, `R release … is tz-56a-k0-inputs/…`. The rebuilt `rehearsal/` frame and draws,
   which TZ-56a's report names by hash, are copied under this tree's name, `57,610,046` bytes beside TZ-56a's own copies.
   The worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **No `reclaim`'s output is filtered** (map
   §7 item 119): `RECLAIM PASS`.
3. **B-RECLAIM-OWN**, one paste, its output into the scratchpad — the one exception of §0.0 — and quoted whole in the
   report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz57-work/wt && rm -rf /root/tz57-work && test -e /root/tz57-work; echo "tz57-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz57-k0-poly-second-look.py` on the branch `tz-57-k0-poly-second-look` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `research/tz56-k0-favourite.py` by §0.1's script from the primary checkout and by `load_k0` from the worktree; `SYSTEM-MAP.md` and its table's 75 files by `fingerprint`; `CryptoTZ/` and `CryptoReports/` names by `number`; `CryptoReports/*.md` by `reclaim`'s tokens; the refs by `ls-remote`. *Remote:* the branch, its pull request and the Release `tz-57-k0-poly-inputs` — §2's remote objects; TZ-56a's Release `tz-56a-k0-inputs` read, never written. *Host, written:* `/root/tz57-work/**` — `logs`, `stage` with the two files, `wt`, `rehearsal` with `fetch56`'s three files, the `.idx` beside each kept-reply file and the rebuilt frame and draws, `run`, `redraw`, `release`, `selftest` and `selftest-k0` (made and removed by the two self-tests), `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`, and beside each frame and draws file the files TZ-56a's code writes and removes — `.rows`, `.ids`, `.kept`, `.run-N`, `.off` and `.tmp` — and `/root/btc-forensics/` by exclusive create; removed: the work tree and the earlier session directories — §2's host paths. *Read:* `/proc`, `df`, `du`, `find`, `grep -c` and `ls`, the stream files' sizes by `find -printf`; five units by `systemctl show`; `telemetry-watch.service` by `is-enabled`; `journalctl -u` and the package history at §3.13. *Network:* §2 item 5's two venue hosts, GitHub's for `fetch56` and `verify`, `git` and `gh`. **Intersections found and resolved:** §0.3's and §3.13's reads of the recorder's and the reward book's roots — the stream files' `find` among them — against item 2: item 2's named exemption; §3.13's `journalctl` and package history against item 3: named there, at §3.13 alone; `frame`'s labels written into the frame file, and `rehearse`'s and `score`'s label reads, against item 8: its exemptions (a) to (c); the index files under `run/`, `rehearsal/` and `redraw/` against item 10: under its bar, and removed by the code that wrote them; the Release's prices, results and replies against items 8 and 10: the remote objects' named exemption; TZ-56a's published prices and results under `rehearsal/` against item 10: written inside `/root/tz57-work/` and printed by no line but sums; a barred cell under 30 members against item 10: named there, the report naming it so. **By content class:** an output carrying a price, a size, a result or a reply — the frame, the draws, the kept replies, TZ-56a's three inputs and the frame and draws rebuilt from them, the index files and `score.json` — all under `/root/tz57-work/`, in this TZ's Release or in TZ-56a's; every mode's log prints counts, sums over a frame, a day, the members or a category, hashes, sizes and keys — `probe` the keys of its replies alone. **No other intersection.** |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** §4.1's ten figures — TZ-56a's report, `140,287` rows in `1,972` groups and the four reasons (§2.3's frame line), `14,707` draws and `5,000` members (§2.4's table), the digest `da78edc9…` (§2.4), the frame's `158200993b…` and the draws file's `6723e621…` (§1's table), and the published `tz56a-score.json`, `ae7e8ee6…`, whole (§1's table and the Release), whose two log capitals are V5's and V9's `5.544303` and `−27.951808` (§2.6); `FETCH56`'s sizes and SHA-256 — §1's and §2.7's tables of the same report; `ln 400` to 70 digits — TZ-56a's §4.6, computed there by `mpmath` at 110 digits; `K0_SHA256` and TZ-56a's file's `2,269` lines and `116,543` bytes — map §0's `frozen` row of revision `2026-11-28-b`; V1's revision and `75`, `72`, `2`, `1` — map §0 of that revision, which ships with this file; map §6's `7,300,000,000`, `100,000,000` and `445,535,636`; `PEAK_BOUND`, `DISK_FLOOR` and `DISK_GATE` — TZ-56a's committed constants, lines 180, 183 and 184. **Computed by an implementation independent of the one under test:** the self-test's instants — `datetime`; its draw indices — `hashlib` directly; **`67` and `29` checks — counted by a tracer outside the self-tests' own counters, `67` calls of `ok` in TZ-56a's file and `29` in this one's, on 2026-11-28**; §0.1's lines, bytes and SHA-256 — `wc` and `sha256sum` over the extracted bytes, and §0.1's script run against this file. **Integer arithmetic on constants, asserted by the self-test:** `MEM_FLOOR` `157,499,106` = `2 × ⌈65,679,360 × 1.199⌉`; `DISK_GATE` − `DISK_FLOOR` = `1,300,000,000`. **Measured by the Architect, not expectations:** §1's power, §0.4's peaks and §6's rates and times, asserted by nothing; V15 records the host's peaks. **Inequalities, holding for every admissible value:** `MemAvailable` and free space at or above their floors; a day's pages and the frame's series-days at or below their caps; `5,000` members within `40,000` draws; the fail-fast's projection at or below `10,800` s. **No expectation depends on a quantity this TZ measures:** G-REHEARSAL's literals are TZ-56a's published figures, and `fetch56` asserts its inputs' SHA-256 before `rehearse` reads them. |
| **C3** | shape of every diff | `research/tz57-k0-poly-second-look.py` is new: `main`'s tree at `71e7608` holds no file of that name, so no committed line is replaced. `research/tz56-k0-favourite.py` is read and loaded, never written. No other file of the repository changes. |
| **C4** | cost of every check | §6, at the populations' upper bounds: `selftest` about `2` s; `fingerprint` and `number` about `1` s each over 75 rows; `probe` under `10` s; `fetch56` about `10` s for `148,121,444` bytes; `rehearse` about `40` s of compute over TZ-56a's `1,881` and `8,956` kept replies; `frame` about `3` to `5` min on the counted days' pages, and at its cap, `3,000` pages a day over five days, about `27` min of the venue's rate before `disk_check` BLOCKs it; `draw` at most `40,000` draws, about `3,530` s of wall clock at TZ-56a's rate, and `51` s of compute with no network at TZ-56a's bound; `redraw` about `1` min; `score` `3.8` s over 10,000 members and `pack` under `1` min, twice each; `verify` under `3` min over at most about `250,000,000` bytes; `reclaim` under `1` min over at most `1,300,000,000` bytes. **The fail-fast:** `10,800` s, projected after the 300th draw from the draws' own rate — at TZ-56a's Polymarket rate `2,177` s, at the path's about `3,130` s, so it trips below about a third of the slower. **No check reaches `3,600` s of compute**; the wall clock is the venue's rate limits, and every waiting step resumes from its kept replies. |
| **C5** | every count | `67` and `29` checks — `ok`'s calls in the two self-tests, by the tracer; `2` endpoints — `PROBES`, two rows; `3` assets — `FETCH56`, three rows; `10` figures — `REH_FIGURES`; `7` reasons — `k0.POLY_REASONS`, line 641; `5` days — `DAYS`, 2026-11-22 to 2026-11-26; `3,000` pages a day, `100,000` series-days and `50,000` lines a sorted run — `k0.FRAME_PAGES_MAX["polymarket"]`, `k0.GROUPS_MAX`, `k0.SORT_CHUNK`, lines 132 to 134; `5,000` members and `40,000` draws — `NEED` and `DRAWS_MAX`; `10,000` members in the sequence — `NEED56` + `NEED`, both `5,000`; `2` files rebuilt — `mode_redraw`'s loop over the frame and the draws; `5` assets — `release_plan`, five rows; `5` units — `k0.UNITS`, line 172; `75` rows, `72` `frozen`, `2` `tracked`, `1` `reported` — map §0's table at revision `2026-11-28-b` and `MAP_ROWS`; `11` prohibitions and `2` repository paths in §2; `15` V-rows; `8` gates of §4; `36` map items and `14` §6 rows in the header. Each re-derived from the set it counts. |
| **C6** | every population | **The sequence's two capitals, its mean money and its reading** — TZ-56a's 5,000 Polymarket members in their draw order, then this TZ's 5,000 in theirs, a market drawn twice counted twice. **The new members' own mean, capitals and reading, barred** — this TZ's 5,000. **The frame's counts** — every market the five days' listings returned, each once, at its first listing. **The draws' reasons and markets fetched** — every draw considered. **Barred cells:** by day — the new members whose market's day it is; slow — the new members with a trade at least `300` s before the close, on those trades; mixed and single — the new members that bought both sides, and one; by fee type — a fee type with at least `30` new members. **G-REHEARSAL** — TZ-56a's Polymarket frame and draws, rebuilt from its Release's kept replies under its own days, instant, salt and counts, and its published score. **G-STILL** — the five units of §3.3. **Memory and disk floors** — each mode's reads at its start, and the disk's while the instrument writes. |
| **C7** | every signature and every behaviour | **Committed, read from `research/tz56-k0-favourite.py` at `71e7608`:** `def policy(mode, event, args, work=None):` 221–249 — the venue hosts in its network modes at line 226, GitHub's in `verify` at 228, a capture's tree refused at 239; `def floor_check(read=None, sleep=None, freef=None):` 403–414; `def disk_check():` 417–419; `def uidx(salt, venue, k, stage, n):` 470–474 — the SHA-256 of `salt|venue|k|stage`, big-endian, modulo `n` at 473–474; `class Net:` 488–532, `def get(self, url):` 497–532 — twenty tries at line 500, a `429` or `5xx` waited at 513, any other refusal BLOCKED in the venue's words at 519, `GAP_S` `0.1` s for gamma and the Data API at line 142; `class Sink:` 551–606; `class Source:` 609–635, `def get(self, url):` 619–632 — a replay asserted to answer the very request at line 622; `def poly_kappa(m):` 665–676 — fees off at 668, the schedule at 671–675, `KAPPA_MAX` `7/50` at 127; `def poly_class(m, days, closed_by):` 689–723 — `late` at 697, `version` at 699, `outside` at 703, `shape` at 706, `result` at 709, `close` at 711, `event` at 714, the key at 716–719; `def listing_url(venue, d, cursor):` 726–736 — `limit` `100`, `closed`, `end_date_min` and `end_date_max` an hour past both ends at 733; `def build_frame(venue, days, src, path, closed_by):` 792–861 — a day's pages capped at 810, a listing outside its range BLOCKED at 816–818, a market kept at its first listing at 836, a row twice refused at 848; `class FrameIndex:` 864–908 — its series-days capped at 883; `def frame_labels(path, ids):` 911–920; `def poly_trade(x, cid, close_us, tokens):` 975–993 — the token its outcome's at 980, the hold at 982, a `SELL` as the other side at `1 − p` at 990, the band at 991; `def poly_market(row, src, ctx):` 1066–1090 — `fee` at 1072, `/v2/trades` with `taker_only` at 1075–1076, newest first asserted at 1081, a page past the hold ending the read at 1088; `def run_draws(venue, frame_path, days, src, salt, need, dmax, draws_path, clock=None):` 1096–1147 — the two stages at 1117 and 1118, each draw written as made at 1129, members counted at 1132, the fail-fast at 1139; `def money(a, a_won, kappa, s=""):` 1175–1181 — its return at 1181; `def x_of(y):` 1188–1190 — `(−1, 1/5]` asserted at 1189; `def bet_log(xs, m, d, cap, up):` 1198–1218 — the variance at 1209, the bet at 1210 and 1211, no factor below `1/2` at 1212; `def threshold():` 1221–1222; `def reading(lk_e, lk_n):` 1225–1233 — EARN at 1230, NO EARN at 1232; `def score_venue(venue, frame_path, draws_path):` 1236–1280 — the fee types of at least `30` alone at 1279; `def mode_fingerprint():` 1286–1313; `def number_reading(names, own):` 1316–1321 and `def mode_number():` 1324–1331 — `NUMBER PASS - 2 of 2` at 1330; `def mode_still():` 1340–1354; `def mode_scratch(own):` 1383–1395; `def venue_phase(venue, days, root, salt, need, dmax, live, label, closed_by):` 1435–1457 — no network where `live` is false at 1439; `def mode_verify():` 1687–1733 — its count from the set's `assets_n` at 1726; `def released_by(path=None):` 1771–1776; `def mode_reclaim(trees):` 1779–1837 — a file a Release holds left to it at 1813, `RECLAIM PASS` at 1835; `def write_once(path, data):` 296–305 — a second run's bytes asserted at 300; `def gz_file_once(src, dest):` 348–362; `MALLOC_TUNED` at 77. **Appendix A's own, by its syntax tree:** `load_k0` 62–73 — the SHA-256 asserted at line 68 before the bytes are executed at 72; the overrides at 146–152; `policy` 171–194 — requests by mode at 175, a capture's tree refused at 184; `_audit` 197–203, installed at 206; `released_by` 211–217 — TZ-56a's three added at 216, installed at 220; `member_ends` 234–253 — a member cut short at 252; `write_index` 256–260; `download` 263–277 — size and SHA-256 at 275; `member_xs` 283–298 — the label and the money at 297; `capitals` 301–303; `mode_probe` 318–335 — G-PROBE at 334; `mode_fetch56` 338–358; `rehearsal_figures` 361–380 — the inputs asserted at 367, the score and the start at 376 and 377; `mode_rehearse` 383–401 — G-REHEARSAL at 396; `clock_gate` 404–407 — the instant at 406; `mode_frame` 410–433 — G-FRAME at 429; `mode_draw` 436–455 — the frame's hash at 442, G-SET at 450; `mode_redraw` 458–473 — DETERMINISM at 472; `label_gate` 476–491 — the four files at 483, the commit on `origin` at 490; `score_doc` 494–510 — the counts at 499, the sequence at 501; `mode_score` 513–530 — the start at 517, the score written once at 529; `release_plan` 533–540; `mode_pack` 543–573; `read_ledger` 576–583; `mode_selftest` 591–711 — TZ-56a's pass line read at 610; `main` 717–743 — the work tree at 721, TZ-56a's mode set at 724, the closing lines in a `finally` at 740. **Each behaviour §1, §3 and §5 attribute to Appendix A is pinned by a self-test check** — TZ-56a's file and the overrides, the days, the instant and the salt, both hooks by mode, the kept-reply index, a cut member, `member_xs` and `capitals` against `k0.score_venue`, the order of the sequence, TZ-56a's three assets, the five assets and the number — or by G-REHEARSAL, which runs `fetch56`, `rehearsal_figures` and `capitals` on TZ-56a's own published bytes. **The venue's behaviours** — the listing, its cursor, the fields, `version`, the fills' order and the fees — are TZ-56a's, measured by its run of 2026-11-27, and re-read by §3.4's probe (map §7 item 87). |
| **C8** | every cross-reference | **This file:** §0.0 to §0.5, §1, §2 items 1 to 11, §3.1 to §3.13, §4.1 to §4.8, §5, §6, §7's V1 to V15, §8, §9 and §10 — each reference resolved to the heading or item it names. **CANON `2026-11-22-a`:** PART II's K track — its question and its decisions — and its gate rules, "UNDECIDABLE closes nothing and admits nothing" and power sizing a set before any label; §1.1's Protocol V2 dates; hard rules 2, 15 and 16; PART VI — each read in the file and supporting its sentence. **The map, revision `2026-11-28-b`:** §0 with its note, §1, §2.6, §3's row and trees, §4's row of K0, §5, the fourteen §6 rows the header names and the thirty-six §7 items it lists, each read in full; every item the body cites is in the header's list; items 154 and 174 are cited by the header alone, 203 and 204 by §4.1, and 87 by C7. **TZ-56a's report:** §1's tables, §2.1's free bytes, §2.3's frame, §2.4's draws, §2.6's capitals, §2.7's assets and §2.9's peaks and `MemAvailable`, each supporting the sentence that cites it. **TZ-56a:** §4.6's `ln 400`, §6's bound with no network. **The contract:** §1 steps 1 to 4 and §8. **The Boss's words:** none is quoted. |

---

## Appendix A — `research/tz57-k0-poly-second-look.py`, byte for byte

Extracted by §0.1's script; the block's content is the file.

```python file=research/tz57-k0-poly-second-look.py
#!/usr/bin/env python3
"""TZ-57 - K0's second look on Polymarket: TZ-56a read Polymarket's favourite UNDECIDABLE, its EARN capital short of
400 at its 5,000th member. This file continues that capital and its NO EARN twin over 5,000 more members, drawn by
TZ-56a's own rule from Polymarket's CTF markets ending 2026-11-22 to 2026-11-26 and closed by 12:00 UTC on 2026-11-28,
and reads the whole sequence of 10,000 once, at its end. Every rule - the frame, the draw, a member's trades, the
money, the bets and the reading - is TZ-56a's, run from TZ-56a's committed instrument, research/tz56-k0-favourite.py,
loaded by its SHA-256 from this file's directory; this file writes none of them again.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-57 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per endpoint the run reads, through TZ-56a's request function (G-PROBE)
    fetch56       TZ-56a's Polymarket inputs from its Release tz-56a-k0-inputs, each asserted by its SHA-256
    rehearse      G-REHEARSAL: TZ-56a's Polymarket frame, draws and reading rebuilt from them, no request
    frame         Polymarket's frame over the five days, every reply kept (G-FRAME)
    draw          its draws to 5,000 members, every reply kept (G-SET)
    redraw        the frame and the draws again from the kept replies alone, byte for byte (DETERMINISM)
    score         the second look's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-57 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, frame and draw alone;
github.com and its download hosts in fetch56, and api.github.com, github.com and its download hosts in verify, both
anonymously; git against origin. Two audit hooks - TZ-56a's, installed when its file is loaded, and this file's - each
refuse every open, listing, request and process TZ-57 section 2 does not give the running mode. It writes under
/root/tz57-work/ and, in reclaim, new files in /root/btc-forensics/ by exclusive create. Exit 0: every assert of the
mode held. Exit 1: an assert failed, and its message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-57-k0-poly-second-look.md. The TZ is the specification.
"""

import collections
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
    sys.stderr.write("tz57: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz57-k0-poly-second-look.py"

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

# ---- this TZ's constants: none of them is measured by this run --------------------------------------------------------

MAP_REVISION = "2026-11-28-b"
MAP_ROWS = {"frozen": 72, "tracked": 2, "reported": 1}
NUMBER = "TZ-57-"
OWN_TZ = "CryptoTZ/TZ-57-k0-poly-second-look.md"
VENUE = "polymarket"
DAY = k0.DAY
V0 = 1795305600              # 2026-11-22 00:00:00 UTC, the second look's first day
DAYS = tuple(V0 + i * DAY for i in range(5))    # 2026-11-22 ... 2026-11-26; 2026-11-27 00:00:00 UTC ends them
NOT_BEFORE = 1795867200      # 2026-11-28 12:00:00 UTC: 36 h after the last day ends, as TZ-56a's instant
CLOSED_BY = NOT_BEFORE       # a market of the set closed after this instant is late, not a row
SALT = "TZ-57-K0-POLY"
NEED = 5000                  # new members
DRAWS_MAX = 40000            # draws considered at most before G-SET is BLOCKED: TZ-56a's for Polymarket

# TZ-56a's Polymarket set, rebuilt by rehearse from its Release and continued by score (TZ-56a's report)
DAYS56 = k0.DAYS
CLOSED_BY56 = k0.CLOSED_BY
SALT56 = k0.SALT
NEED56 = k0.NEED
DRAWS_MAX56 = k0.DRAWS_MAX[VENUE]
TAG56 = "tz-56a-k0-inputs"
FETCH56 = (("tz56a-raw-frame-polymarket.jsonl.gz", "raw-frame-polymarket.jsonl.gz", 91082077,
            "ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602"),
           ("tz56a-raw-draw-polymarket.jsonl.gz", "raw-draw-polymarket.jsonl.gz", 57035038,
            "b005ddd4c30682d6ef46a85392202c37c76bcf8ac5a00e4551c8fef9dd33a04c"),
           ("tz56a-score.json", "tz56a-score.json", 4329,
            "ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e"))
REH_WANT = {"rows": 140287, "keys": 1972, "reasons": {"late": 458, "outside": 6633, "result": 485, "version": 11894},
            "draws": 14707, "members": 5000,
            "digest": "da78edc99b5bfbbe6ca84491fccdde38f79b83f9174977528ee3805ea66d6596",
            "frame_sha256": "158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320",
            "draws_sha256": "6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8"}
REH_FIGURES = ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256", "score",
               "start")

UA = "btc-5m-twap-tz57"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
DL_URL = "https://github.com/" + REPO + "/releases/download/%s/%s"
TAG = "tz-57-k0-poly-inputs"

WORK = "/root/tz57-work"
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
BRANCH = "tz-57-k0-poly-second-look"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = k0.DISK_FLOOR   # 7,400,000,000: the reward book's STREAM_FLOOR and one slot of its streams more
DISK_GATE = k0.DISK_GATE     # 8,700,000,000 free bytes at a mode's start: TZ-56a's gate, above this run's bound

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", REDRAW), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0")):
    setattr(k0, _name, _value)

# ---- this file's audit hook: TZ-57 section 2's reads, writes, requests and processes --------------------------------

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
    """None where TZ-57 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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


# ---- the members' x in draw order, by TZ-56a's money (TZ-57 section 1) --------------------------------------------


def member_xs(frame_path, draws_path):
    """Every member's x = (y + 1) / (6/5) in draw order, y its money after the fee - TZ-56a's `money` and `x_of` on
    TZ-56a's draws file and the labels of its frame; a market drawn twice counts twice. The same loop as TZ-56a's
    `score_venue`, which the self-test asserts."""
    mem = []
    with open(draws_path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                mem.append(r)
    labels = k0.frame_labels(frame_path, {r["id"] for r in mem})
    xs = []
    for r in mem:
        a, kappa = k0.agg_of(r["agg"]), k0.fr_of(r["kappa"])
        xs.append(k0.x_of(k0.money(a, labels[r["id"]] == "A", kappa)))
    return xs


def capitals(xs):
    """The two log capitals over a sequence, TZ-56a's bets and constants: (EARN, NO EARN)."""
    return (k0.bet_log(xs, k0.M0, k0.D_E, k0.CAP_E, True), k0.bet_log(xs, k0.M1, k0.D_N, k0.CAP_N, False))


def c6(lk):
    return k0.dec(Fr(lk), 6)


# ---- modes ------------------------------------------------------------------------------------------------------------

PROBES = (("gamma keyset", None, ("markets",)),
          ("data trades", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", "0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf"),
               ("taker_only", "true"), ("limit", 5)]), ("data", "pagination")))


def mode_probe():
    """G-PROBE: one live request per Polymarket endpoint the run reads, of 2026-11-12, read already, through TZ-56a's
    Net.get with this TZ's headers, each asserted served and parsed."""
    k0.floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, k0.R0, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-12s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def mode_fetch56():
    """TZ-56a's Polymarket inputs from its Release, each by its size and SHA-256, its kept replies indexed for
    TZ-56a's Sink; nothing is fetched twice."""
    k0.floor_check()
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
    """TZ-56a's Polymarket frame, draws and reading rebuilt under rehearsal/ from its kept replies, no request; the
    ten figures G-REHEARSAL compares."""
    st = load_state()
    for _a, name, _n, sha in FETCH56:
        assert sha256_file(os.path.join(REH, name)) == sha == st["fetch56"]["files"][name], \
            "BLOCKED: %s is not as fetch56 recorded it" % name
    sm = k0.venue_phase(VENUE, DAYS56, REH, SALT56, NEED56, DRAWS_MAX56, False, "rehearsal", CLOSED_BY56)
    fpath, dpath = os.path.join(REH, "frame-polymarket.jsonl"), os.path.join(REH, "draws-polymarket.jsonl")
    with open(os.path.join(REH, "tz56a-score.json"), "rb") as fh:
        published = json.loads(fh.read())[VENUE]
    doc = json.loads(json.dumps(k0.score_venue(VENUE, fpath, dpath), sort_keys=True))
    lk_e, lk_n = capitals(member_xs(fpath, dpath))
    got = {k: sm[k] for k in ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256",
                              "draws_sha256")}
    got["score"] = doc == published
    got["start"] = (format(lk_e, "f"), format(lk_n, "f")) == (published["log_capital_earn"],
                                                            published["log_capital_no_earn"])
    want = dict(REH_WANT, score=True, start=True)
    return got, want, (lk_e, lk_n), published


def mode_rehearse():
    """G-REHEARSAL: TZ-56a's published Polymarket reading, rebuilt from its own kept replies by its own code under
    this file's paths - every figure equal to TZ-56a's, and the start of the second look's capitals with them."""
    k0.floor_check()
    st = load_state()
    got, want, (lk_e, lk_n), published = rehearsal_figures()
    equal = 0
    for k in REH_FIGURES:
        same = got[k] == want[k]
        equal += same
        out("G-REHEARSAL %-12s %s, TZ-56a's %s: %s" % (k, got[k], want[k], "equal" if same else "DIFFERENT"))
    out("TZ-56a's Polymarket capitals at its 5,000th member: EARN %s, NO EARN %s (its score.json: %s, %s)" % (
        c6(lk_e), c6(lk_n), published["log_capital_earn"][:12], published["log_capital_no_earn"][:12]))
    assert equal == len(REH_FIGURES), "BLOCKED: G-REHEARSAL %d of %d" % (equal, len(REH_FIGURES))
    st["rehearse"] = {"frame_sha256": got["frame_sha256"], "draws_sha256": got["draws_sha256"],
                      "start": [format(lk_e, "f"), format(lk_n, "f")], "at": utc(time.time())}
    save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal to TZ-56a's published Polymarket reading" % (equal,
                                                                                            len(REH_FIGURES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: Polymarket's frame over the five days, every reply kept; resumes from its kept replies."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, "frame-polymarket.jsonl")
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz")), net)
    t0 = time.monotonic()
    rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d groups; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the five days holds rows")


def mode_draw():
    """G-SET: the draws to NEED members, every reply kept; resumes from its kept replies."""
    clock_gate()
    k0.floor_check()
    st = load_state()
    fpath = os.path.join(RUN, "frame-polymarket.jsonl")
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-polymarket.jsonl.gz")), net)
    t0 = time.monotonic()
    sm = k0.run_draws(VENUE, fpath, DAYS, src, SALT, NEED, DRAWS_MAX, os.path.join(RUN, "draws-polymarket.jsonl"))
    out("polymarket draws: %d considered, %d members, %d markets fetched; %s; %d requests, %d replayed, %d new, "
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
    fb, db = os.path.join(REDRAW, "frame-polymarket.jsonl"), os.path.join(REDRAW, "draws-polymarket.jsonl")
    k0.build_frame(VENUE, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"))), fb, CLOSED_BY)
    k0.run_draws(VENUE, fb, DAYS, k0.Source(k0.Sink(os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"))), SALT, NEED,
                 DRAWS_MAX, db)
    ok = 0
    for a, b, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), fb, st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), db, st["draw"]["sha256"])):
        ha, hb = sha256_file(a), sha256_file(b)
        out("%s %s and %s: %s" % (os.path.basename(a), ha, hb, "equal" if ha == hb == want else "DIFFERENT"))
        ok += ha == hb == want
    assert ok == 2, "DETERMINISM FAIL: %d of 2" % ok
    out("DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte")


def label_gate(st):
    """No label of the set is read before its frame and draws are on disk under their recorded SHA-256, TZ-56a's
    rebuilt files under theirs, and this file's commit is on origin (TZ-57 section 2 item 8)."""
    for path, want in ((os.path.join(RUN, "frame-polymarket.jsonl"), st["frame"]["sha256"]),
                       (os.path.join(RUN, "draws-polymarket.jsonl"), st["draw"]["sha256"]),
                       (os.path.join(REH, "frame-polymarket.jsonl"), REH_WANT["frame_sha256"]),
                       (os.path.join(REH, "draws-polymarket.jsonl"), REH_WANT["draws_sha256"])):
        assert sha256_file(path) == want, "BLOCKED: %s is not as recorded" % path
    head = git("rev-parse", "HEAD")
    remote = [ln.split("\t")[0] for ln in git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=PRIMARY).split("\n")
              if "\t" in ln]
    mine = sha256_file(os.path.join(HERE, PYFILE))
    committed = sha256_bytes(subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE],
                                            capture_output=True, check=True).stdout)
    assert remote == [head] and mine == committed, "BLOCKED: this file's commit is not on origin"
    out("label gate: frames and draws as recorded; HEAD %s on origin; this file %s, committed" % (head, mine))


def score_doc():
    """The second look: TZ-56a's 5,000 members' x, then the new 5,000's, in draw order, one sequence; both capitals
    over it and the reading at its end. Beside it, barred: the new members' own figures by TZ-56a's score_venue."""
    xs56 = member_xs(os.path.join(REH, "frame-polymarket.jsonl"), os.path.join(REH, "draws-polymarket.jsonl"))
    xs57 = member_xs(os.path.join(RUN, "frame-polymarket.jsonl"), os.path.join(RUN, "draws-polymarket.jsonl"))
    assert len(xs56) == NEED56 and len(xs57) == NEED, "members %d and %d" % (len(xs56), len(xs57))
    s56 = capitals(xs56)
    lk_e, lk_n = capitals(xs56 + xs57)
    new = k0.score_venue(VENUE, os.path.join(RUN, "frame-polymarket.jsonl"), os.path.join(RUN, "draws-polymarket.jsonl"))
    y = lambda x: x * Fr(6, 5) - 1
    return {"members": [len(xs56), len(xs57)],
            "start": [format(s56[0], "f"), format(s56[1], "f")],
            "log_capital_earn": format(lk_e, "f"), "log_capital_no_earn": format(lk_n, "f"),
            "threshold": format(k0.threshold(), "f"), "reading": k0.reading(lk_e, lk_n),
            "mean_y_new": k0.fr_text(sum((y(x) for x in xs57), Fr(0)) / len(xs57)),
            "mean_y_all": k0.fr_text(sum((y(x) for x in xs56 + xs57), Fr(0)) / (len(xs56) + len(xs57))),
            "new_alone_barred": new}


def mode_score():
    st = load_state()
    label_gate(st)
    doc = score_doc()
    assert doc["start"] == st["rehearse"]["start"], "BLOCKED: the start is not rehearse's"
    new = doc["new_alone_barred"]
    out("the second look's %d new members of %d draws: mean money a share after the fee %s (before it %s, the fee %s)"
        % (doc["members"][1], new["draws"], new["mean_y_12"], new["mean_gross_12"], new["mean_fee_12"]))
    out("TZ-56a's capitals at its 5,000th member: EARN %s, NO EARN %s" % (c6(k0.D(doc["start"][0])),
                                                                          c6(k0.D(doc["start"][1]))))
    out("the sequence of %d members: mean money a share after the fee %s; log capital EARN %s, NO EARN %s, threshold "
        "ln 400 = %s: %s" % (sum(doc["members"]), k0.dec(k0.fr_of(doc["mean_y_all"])), c6(k0.D(doc["log_capital_earn"])),
                             c6(k0.D(doc["log_capital_no_earn"])), c6(k0.D(doc["threshold"])), doc["reading"]))
    out("barred, the new members alone: log capital EARN %s, NO EARN %s, %s; %s" % (
        c6(k0.D(new["log_capital_earn"])), c6(k0.D(new["log_capital_no_earn"])), new["reading"],
        json.dumps(new["barred"], sort_keys=True)))
    write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("K0, the second look on Polymarket: %s" % doc["reading"])


def release_plan():
    """(asset name, source path, how): the five days' frame and draws gzipped, their kept replies and the score as
    they are. TZ-56a's inputs are its own Release's. Pure."""
    return [("tz57-frame-polymarket.jsonl.gz", os.path.join(RUN, "frame-polymarket.jsonl"), "gzip"),
            ("tz57-draws-polymarket.jsonl.gz", os.path.join(RUN, "draws-polymarket.jsonl"), "gzip"),
            ("tz57-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, "raw-frame-polymarket.jsonl.gz"), "link"),
            ("tz57-raw-draw-polymarket.jsonl.gz", os.path.join(RUN, "raw-draw-polymarket.jsonl.gz"), "link"),
            ("tz57-score.json", os.path.join(RUN, "score.json"), "link")]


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
    notes = ("TZ-57 K0's second look on Polymarket: the inputs of its reading - the frame of the markets ending "
             "2026-11-22 to 2026-11-26, the draws and every venue reply they rest on, and the score, which continues "
             "TZ-56a's Polymarket capitals (Release %s). Instrument research/tz57-k0-poly-second-look.py at %s, over "
             "research/tz56-k0-favourite.py. Every reply is one gzip member of one JSON line: url, bytes, sha256, "
             "body.\n" % (TAG56, commit))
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
    # TZ-56a's own checks, under this file's work tree: its pass line read from its own print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT),
       "TZ-56a's 67 checks on this host, its tree removed")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, REDRAW, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz57" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 75, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       DISK_GATE == 8700000000 and DISK_FLOOR == 7400000000, "the floors: TZ-56a's")
    # the instants, the days, the salt
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(DAYS == tuple(e(2026, 11, 22 + i) for i in range(5)) and NOT_BEFORE == e(2026, 11, 28, 12) == CLOSED_BY,
       "the days and the instant")
    ok(DAYS56 == tuple(e(2026, 11, 16 + i) for i in range(6)) and CLOSED_BY56 == e(2026, 11, 23, 12) and
       SALT56 == "TZ-56-K0" and NEED56 == 5000 and DRAWS_MAX56 == 40000, "TZ-56a's set")
    ok(not set(DAYS) & set(DAYS56) and DAYS[0] == DAYS56[-1] + DAY, "the second look's days follow TZ-56a's")
    for k, stage, n in ((0, 1, 1500), (17, 2, 33), (4999, 1, 977)):
        h = int.from_bytes(hashlib.sha256(("TZ-57-K0-POLY|polymarket|%d|%d" % (k, stage)).encode()).digest(), "big")
        ok(k0.uidx(SALT, VENUE, k, stage, n) == h % n, "the draw's index under this salt, k %d" % k)
    # the policy: this file's, and TZ-56a's under this file's modes
    ok(policy("frame", "urllib.Request", (GAMMA + "/markets/keyset",)) is None and
       policy("draw", "urllib.Request", (DATA + "/v2/trades",)) is None and
       policy("frame", "urllib.Request", (k0.KALSHI + "/markets",)) is not None and
       policy("probe", "urllib.Request", (k0.KALSHI + "/exchange/status",)) is not None and
       policy("score", "urllib.Request", (GAMMA + "/markets",)) is not None and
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
       k0.policy("score", "urllib.Request", (GAMMA + "/x",), WORK) is not None, "TZ-56a's policy refuses the rest")
    # the kept replies' index: equal to the one TZ-56a's Sink writes
    sk = k0.Sink(os.path.join(ST_ROOT, "s.jsonl.gz"))
    for i in range(7):
        sk.append(i, "https://gamma-api.polymarket.com/%d" % i, json.dumps({"i": i, "pad": "x" * (i * 9000)}).encode())
    ok(member_ends(sk.path, chunk=4096) == sk.lengths() == member_ends(sk.path), "member_ends equals Sink's index")
    os.remove(sk.index)
    ok(write_index(sk.path) == 7 and sk.lengths() == member_ends(sk.path), "write_index")
    src = k0.Source(k0.Sink(sk.path))
    ok(all(src.json("https://gamma-api.polymarket.com/%d" % i)["i"] == i for i in range(7)), "replayed by its index")
    with open(sk.path, "rb") as fh:
        whole = fh.read()
    with open(os.path.join(ST_ROOT, "cut.gz"), "wb") as fh:
        fh.write(whole[:-5])
    try:
        member_ends(os.path.join(ST_ROOT, "cut.gz"))
        ok(False, "a member cut short accepted")
    except AssertionError:
        ok(True, "a member cut short refused")
    # member_xs equals TZ-56a's score_venue on a synthetic world, and the continuation is one sequence
    k0.MODE[0] = "selftest"
    root = os.path.join(ST_ROOT, "world")
    os.makedirs(root)
    world = k0.synthetic_world()
    days = k0.ST_DAYS
    fpath, dpath = os.path.join(root, "frame-polymarket.jsonl"), os.path.join(root, "draws-polymarket.jsonl")
    k0.build_frame(VENUE, days, k0.Source(k0.Sink(os.path.join(root, "rf.gz")), k0.FakeNet(world)), fpath,
                   k0.ST_CLOSED_BY)
    sm = k0.run_draws(VENUE, fpath, days, k0.Source(k0.Sink(os.path.join(root, "rd.gz")), k0.FakeNet(world)),
                      "TZ-57-ST", 6, 400, dpath)
    ok(sm["members"] == 6, "six synthetic members")
    doc = k0.score_venue(VENUE, fpath, dpath)
    xs = member_xs(fpath, dpath)
    lk = capitals(xs)
    ok(len(xs) == 6 and (format(lk[0], "f"), format(lk[1], "f")) == (doc["log_capital_earn"],
                                                                    doc["log_capital_no_earn"]),
       "member_xs's capitals are score_venue's")
    ok(k0.fr_text(sum((x * Fr(6, 5) - 1 for x in xs), Fr(0)) / 6) == doc["mean_y"], "member_xs's money is score_venue's")
    ok(capitals(xs[:4] + xs[4:]) == lk and capitals(xs[4:] + xs[:4]) != lk, "one sequence, in its order")
    held = released_by(os.path.join(ST_ROOT, "no-verify.json"))
    ok(k0.released_by is released_by and len(held) == 3 and
       held["ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602"] ==
       "tz-56a-k0-inputs/tz56a-raw-frame-polymarket.jsonl.gz", "TZ-56a's three assets are left to its Release")
    # the pack's plan and the number
    plan = release_plan()
    ok(len(plan) == 5 and len({p[0] for p in plan}) == 5 and all(p[0].startswith("tz57-") for p in plan) and
       all(k0._under(p[1], RUN) for p in plan), "the Release's five assets")
    ok(k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoTZ/TZ-56a-k0-favourite.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoTZ/TZ-57-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-57-k0-poly-second-look.md", "CryptoReports/TZ-57-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(REH_FIGURES == ("rows", "keys", "reasons", "draws", "members", "digest", "frame_sha256", "draws_sha256",
                       "score", "start") and len(FETCH56) == 3, "the rehearsal's figures and inputs")
    shutil.rmtree(ST_ROOT)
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
        sys.stderr.write("tz57: %s\n" % exc)
        sys.exit(1)
```
