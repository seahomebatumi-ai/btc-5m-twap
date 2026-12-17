# TZ-74 — PM0, its first look: does the maker whose resting bid for the favourite a longshot's taker filled at a price in [0.80, 0.95), on Polymarket outside crypto, sports and finance, held to settlement with no fee, earn — by days, on sixteen days no one has read?

**Canonical filename:** `TZ-74-pm0-maker.md`. The committed file takes this name and no other.

**Written 2026-12-16; re-issued 2026-12-17, before any execution:** §1's path, §3.1's pull request and §10's C9
rewritten once every block and every mode of this file had been run on a double of the capture host; both appendices
unchanged, byte for byte, at §0.1's hashes.

**Executor model: Claude Opus 5.5.** Reads of a venue over the network, a gate's arithmetic, a reference's agreement
on kept replies, and the first label read of a set no one has read.

**Required System Map revision:** `2026-12-17-a`, which ships with this TZ.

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
note on `research/tz56-k0-favourite.py`; §1; §2.3, the recorder's store; §2.6, the reward book's store; §3, the code
table's rows of `research/tz56-k0-favourite.py` and `research/tz60-k0-poly-third-look.py`, the units and the trees;
§4's rows of K0 and KM0; §5, its phase table and "What has been read"; §6, the rows `host`, `host identity, for TZ
host gates`, `language`, `git remote`, `egress`, `venue edge — the User-Agent`, `disk`, `disk floors and caps, as each
code reads them`, `headroom — measured on total free space, and conditional`, `public fills — Data API v2`,
`Polymarket's gamma and Data API outside the reward book — read by the Architect, 2026-11-22 and 2026-11-27`, `process
supervision`, `memory`, `sandbox limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit —
destructive actions` and `harness — background output`; §7 items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132,
137, 138, 144, 150, 151, 156, 167, 174, 177, 201, 203, 204, 221, 228, 247, 252, 254, 255 and 256; §9, rows O4, O7 and O15.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. It reads nothing
of any capture but §0.3's and §3.13's counts (§2 item 2).

**When:** §3.6 and everything after it **no earlier than 2026-12-18 12:00:00 UTC**, epoch `1797595200` — 36 hours after
the last day ends, the instant from which a market of the set is read settled or counted `late` (§1); §3.6's command
waits for it in its own text, and `frame` and `census` assert it. §0 to §3.5 may run before it. From §3.1 on, about two
hours of wall clock, almost all of it the venue's replies (§6).

**What this TZ is.** Map §9 row O4, its next step, and map §7 item 256, which fixed PM0 before any of its markets was
read. **K0 read Polymarket's favourite EARN over three looks with each member a unit; with days as units it reads
UNDECIDABLE** — `+1.49` cents a share, 11 of 15 days above 0 — because a day's markets move together (item 256). So the
bot's rule is gated by days: **on Polymarket's binary markets, CTF `v1` and Protocol V2 `v2`, whose fee type begins
with neither `crypto`, `sports` nor `finance`, the side a trade's maker acquired at a traded price in `[0.80, 0.95)`
within the `86,400` s before the market's `endDate`, held to settlement, with no fee and no rebate.** This TZ is **the
first of three looks fixed by item 256**: every such market ending **2026-12-01 to 2026-12-16** is read — a census, no
draw — each day's members pooled into one unit, and the sixteen day means read once by a one-sided t at `1/1200` an
answer: **EARN, NO EARN or UNDECIDABLE**. It writes the frame's domain and end instant, the maker's side, the census,
the day units and the reading; everything else is TZ-56a's committed instrument, `research/tz56-k0-favourite.py`,
loaded by its SHA-256. **Its rehearsal frames and censuses 2026-11-28, read already, and its ten figures must equal
those of the Architect's reference, written apart (Appendix B), on the same kept replies, before any request of the
sixteen days.** Its inputs leave in the Release **`tz-74-pm0-inputs`** (CANON hard rule 16). **An EARN opens the
Polymarket unit's TZ on the Stockholm host; a NO EARN closes it on this rule; an UNDECIDABLE is read again at look 2**
(§1, the decisions). Public data alone, no money, no key, no new server; no unit and no other host is touched.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz74-work /root/tz74-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz74-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument and the reference, staged beside the file the instrument loads

Extract Appendix A and Appendix B from this TZ as the primary checkout carries it after contract §1's pull, and copy
TZ-56a's committed instrument from the same checkout beside the instrument, with this script, verbatim, its one argument
the destination:

```
/root/tz04a-env/venv/bin/python -B - /root/tz74-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-74-pm0-maker.md"
K0 = "/root/btc-5m-twap/research/tz56-k0-favourite.py"
DEST = sys.argv[1]
WANT = {
    "research/tz74-pm0-maker.py": "e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7",
    "tz74-reference.py": "ae383e3bd4bf8e352af4f483079a089350d703deabbac9a812d3f6c6674e367a",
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
assert sorted(found) == ["research/tz74-pm0-maker.py", "tz74-reference.py"], sorted(found)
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
| `research/tz74-pm0-maker.py` | 1,097 | 64,937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `tz74-reference.py` | 266 | 12,061 | `ae383e3bd4bf8e352af4f483079a089350d703deabbac9a812d3f6c6674e367a` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` alone, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz74-work/stage/research/tz74-pm0-maker.py`, run from `/root/tz74-work` —
every mode asserts that its current directory is the work tree (`main`). It needs the standard library alone, and
`research/tz56-k0-favourite.py` beside it, which it executes from the bytes whose SHA-256 it asserts (`load_k0`): **a
file at any other hash is BLOCKED before any mode runs.** The reference is not a repository file: it is staged, run once
by §3.5, and kept by §9 in the forensic store.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
pointed at this TZ's revision and row counts, and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in
the primary checkout `/root/btc-5m-twap`: revision `2026-12-17-a`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived
as the first 12 hex characters of their files' SHA-256; the table's **97** rows each printed in lines, bytes and SHA-256
— **94** `frozen` rows asserted equal to the map, `research/tz56-k0-favourite.py` among them, **2** `tracked`, **1**
`reported`; and the map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS` or stops at the first mismatch,
which is BLOCKED.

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
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 157499106 ] && break; done >> /root/tz74-work/logs/03-host-gate.log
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
Architect's runs under Python 3.12.3 on 2026-12-16** (§1, the path): `selftest` `45,985,792`, `fingerprint` `38,154,240`, `number` `36,417,536`, `probe` `38,965,248`, **`rehearse`
`45,793,280`** — 2026-11-28 framed and censused live — `agree` `36,368,384`, `frame` `46,071,808` and `census`
`47,882,240` at two days' size, `recensus` `48,246,784`, `score` `36,548,608`, `pack` `36,556,800` and `reclaim`
`38,555,648`; **the reference `R` `50,311,168`**, read by its parent as its child's peak; the memory of TZ-56a's
`build_frame` does not grow with a listing, and the census and `day_units` read their files a line at a time. TZ-60's modes, the same
code at a look's size, peaked on the host at most `56,160,256` (its report). Every mode that reads the venue or the set
re-reads `MemAvailable` at its start, again every `60` s below the floor, five reads at most, the last deciding (TZ-56a's
`floor_check`); glibc's mmap threshold and arena count are TZ-56a's, set when its file is loaded (`MALLOC_TUNED`).
TZ-70 read `MemAvailable` from `258,456` to `188,840` kB on 2026-12-16 (its report).

**Disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while the instrument writes (`DISK_FLOOR`,
read by TZ-56a's `disk_check` after every 200 replies a source serves and every sorted run or `100,000` frame rows
written, and by `reclaim` before each copy) and at least **`5,661,691,000`** at the start of every mode that reads the
venue or the set (`DISK_GATE`). **The floor:** TZ-60's and TZ-73's — the host's `2,000,000,000`, the recorder's floor,
which binds nothing since TZ-70 retired it and is kept as the reserve of the units still running and the host's other
tenants, and one day of the fastest drain map §6 records on this host, the consumer's `2,361,691,000` bytes a day:
`2,000,000,000 + 2,361,691,000 = 4,361,691,000`. **The gate:** the floor and this run's bound, `1,300,000,000`, TZ-56a's
— `5,661,691,000`, an identity both self-tests assert. **Its tree, about `750,000,000` bytes expected** [modelled from
the Architect's path, §1]: the sixteen days' kept listings, about `370,000,000` at `24,138,208` and `22,302,765` bytes
for 2026-11-28's `519` pages and 2026-11-29's `478`; the census's kept replies, about `130,000,000` at `6,573,807` and
`9,022,570` bytes for those days' `937` and `1,055` requests; the frame's index and sorted runs while it is built, about
`170,000,000`, removed by it; the frame and the census, about `12,000,000`; the rehearsal's, about `31,000,000`;
`recensus`'s copies, about `12,000,000`; the Release's gzipped copies, about `3,000,000`; the worktree's checkout, about
`29,000,000`; the logs; and §9's forensic copies, about `20,000,000`. A day's listing at its pages cap, `3,000`, with
every page kept would outgrow the bound, and `disk_check` BLOCKs it before free space falls below the floor. TZ-70's
§0.3 read `8,545,677,312` bytes free at 15:24 UTC on 2026-12-16 and `8,515,391,488` at its close (its report).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (TZ-56a's `mode_number` under this TZ's number): **NUMBER** — `CryptoTZ/` on
`origin/main` holds `CryptoTZ/TZ-74-pm0-maker.md` and no other file whose name begins with `TZ-74-`, and
`CryptoReports/` none (CANON hard rule 2); `FAIL` is BLOCKED. Then `git -C /root/btc-5m-twap ls-remote origin`, into
`logs/05-refs.log`, printed as counts by prefix and every line that differs from map §1's read (map §7 item 177).
**BLOCKED** where `refs/heads/tz-74-pm0-maker` or `refs/tags/tz-74-pm0-inputs` already exists, or `main` does not carry
revision `2026-12-17-a`.

---

## 1. Why this TZ exists

Function names here are Appendix A's, or TZ-56a's instrument's where written `k0.`.

**The question** — map §9 row O4 and map §7 item 256: on Polymarket's binary markets ending 2026-12-01 to 2026-12-16,
outside crypto, sports and finance, does the maker whose resting bid for the favourite a longshot's taker filled — the
side a maker acquired at a traded price in `[0.80, 0.95)` within the day before the market's `endDate`, held to
settlement, paying no fee — earn, **day by day**? **Why it is asked.** K0 read Polymarket EARN for the taker's side over
three looks, TZ-60's `+2.34` cents a share on its new members; KM0 read Kalshi's maker side EARN, `+2.72` cents a
contract, and KM1 quotes it live (map §5). Item 255 explored the maker's side on Polymarket in K0's published members:
`+3.44` cents a share outside crypto and sports with members as units, `+3.0` with days as units. **Item 256 then
re-read K0 and KM0 with days as units:** Kalshi's readings stand — 6 of 6 days and 7 of 7 above 0, t `8.51` and `5.95` —
and Polymarket's does not: `+1.49` cents a share over 15 days, t `1.83`, the day means' variance `3.4` times what
independent series-days would give. A bot earns or loses day by day, so its rule is gated by days.

**The rule — fixed by item 256 before any of the sixteen days was read.** **The frame** (`pm0_class`, `k0.poly_class`,
`k0.listing_url`, `k0.build_frame`): for each day `d` of **2026-12-01 to 2026-12-16**, gamma's `GET
/markets/keyset` with `limit=100`, `closed=true`, `end_date_min=d−3600` and `end_date_max=d+86400+3600`, page by page on
its `next_cursor`. A market is a row where TZ-56a's tests keep it — closed by **2026-12-18 12:00:00 UTC**, else `late`;
its document of the CTF protocol, `version` `v1`, or of Protocol V2, `v2`, read by every other test as `v1` (TZ-60's
rule), else `version`; **not the V2 pilot's**, a slug, event slug or series slug beginning `polyv2`, else `pilot`
(TZ-60's); **not one of the four markets map §5 names read** — TZ-61's two and the Architect's two — else `named`; its
`endDate` in one of the sixteen days, else `outside`; two outcomes and two tokens, else `shape`; resolved wholly to one
outcome, else `result`; carrying its close, else `close`, and an event, else `event` — **and whose `feeType` begins with
neither `crypto`, `sports` nor `finance`**, else `domain`; no fee type at all is in the domain. A row keeps its
`endDate`'s instant, `end_us`. Its **key** is its event's series, or its event where the event has none — a
series-day is a day and a key. A market listed more than once is classified at its first listing alone; a listing that
returns a market outside the range it asked for is BLOCKED; the frame is written sorted by day, key and id; **a day's
listing of more than `3,000` pages, a frame of more than `100,000` series-days or of more than `40,000` rows is BLOCKED**
(`k0.FRAME_PAGES_MAX`, `k0.GROUPS_MAX`, `ROWS_MAX`). **G-FRAME:** every one of the sixteen days holds rows. **Why the
domain:** item 256 — finance's favourites lost together on two of 13 days, its day series skewed `−2.0`, so a t over
days fails its normality with them in, and a market settled on a moving price is where W1 measured our resting quote
picked off, item 255's reason for putting crypto out; sports earned nothing before the game or in it (item 255).

**The census — every row read** (`census`, `k0.poly_market`, `maker_trade`, `k0.poly_trade`): each row, in the frame's
order, by K0's own request — `GET /v2/trades` of the Data API with `condition=<id>`, `taker_only=true` and `limit=1000`,
page by page on its `next_cursor`, newest first, until a page ends before its window or the cursor ends — **its window
ending at its `endDate`, `[endDate − 86,400 s, endDate)`**. **The maker acquired the other side, at the other side's
price:** a taker who bought one outcome at `p` filled a maker who acquired the other at `1 − p`; a taker who sold one
outcome at `p` filled a maker who acquired it at `p`. `maker_trade` turns the taker's side over and runs `k0.poly_trade`
on the fill so turned — so the window, the band, the token and the price checks are K0's, unchanged; the fill itself is
not altered. **A row whose fee schedule TZ-56a does not read as the venue's is `fee`**, unread (K0's rule); **a row with
no counted fill is `no_trade`**; every other row is a **member**. One line a row, in the frame's order, with its day,
key, id, its series-day's rows, its reason, its maker sums, pages and fills read. **G-CENSUS:** every one of the sixteen
days holds at least **10 members** — a day with fewer is BLOCKED, never dropped (CANON hard rule 8 does not apply: a day
is the unit, not a run). **The fail-fast:** after its 300th row the census projects its time for all of them and BLOCKs
above `10,800` s.

**A member's money and a day's unit** (`day_units`, `k0.money`). A member's **`y`** = the mean over its counted fills of
`1{the side won} − p`, the money a share of a maker filled at a random one of those fills and holding to settlement, in
`(−1, 1/5]`; no fee — Polymarket charges a maker none — and no rebate, which needs `200,000` USD of 30-day maker volume
(CANON §1.1). Each fill counts once, whatever its size, as in K0. **A day's unit** is its members' mean, each weighed by
its series-day's share, `1 / (the series-day's rows)` — K0's draw's weights, a series and day first, then a market of it
— so a market of a large event weighs what one of a small event does. Exact rationals throughout. **A label is read only
by `rehearse` and the reference, of 2026-11-28, read already, and by `score`** (§2 item 8).

**The test — at this look, over the 16 day means** (`look_reading`, `T_CRIT`). With `m` their mean and `s²` their
variance about it, `N − 1 = 15` in its denominator:

- **EARN** where the t against 0, `m √N / s`, reaches **`3.8219733888635387812`**, the one-sided critical t at `1/1200`
  with 15 degrees of freedom;
- **NO EARN** where not, and the t against `δ = 1` cent a share, `(m − δ) √N / s`, falls to `−3.8219733888635387812`;
- **UNDECIDABLE** otherwise. EARN first where both. Every comparison exact: t reaches `c` where `m > 0` and `m² N ≥ c² s²`.

**False-reading probability: at most `1/1200` an answer at this look, and `1/400` an answer over item 256's three looks
by the union bound**, as normal, independent day means give it — stated, not measured: item 256 read the takers' day
means of K0's fifteen days in this domain close to normal, Shapiro's `p` `0.29`, and their lag-1 autocorrelation
`−0.10`. The critical t is mpmath 1.4.1's at 50 digits, rounded up at its twentieth significant digit so that its tail
is at most `1/1200` — scipy 1.18.1's agreeing to 15 — and the self-test checks its tail by this file's own `t_tail`.

**Power, before any label — deciding nothing after one** (CANON PART II; map §7 item 60). At a true day mean `0.8` of
the days' spread above 0 — about `+2.5` cents a share against `3.1` — **EARN `0.32` at this look, `0.83` by look 2 and
`0.975` by look 3**; at `0.6`, `0.13`, `0.48` and `0.76`; at `1.0`, `0.58`, `0.98` and `1.00`; NO EARN at a true `−1`
cent `0.17` at this look [modelled: the noncentral t at each look, and 200,000 simulated sequences of normal day means
over the three, the Architect's, which also read a false EARN `0.0022` by look 3]. **At this look the reading is most
often UNDECIDABLE unless the edge is strong**; looks 2 and 3 carry most of the power.

**The explorations, before this TZ — each in sample, deciding nothing** (CANON PART VI). Item 255's maker's side in K0's
published members, item 256's day-level re-read of K0 and KM0, and its takers' day means by category — `+3.14` cents a
share outside crypto, sports and finance, 12 of 15 days, finance's `−26.5` and `−15.1` — framed the domain, the test and
the power, and nothing else; their days, 2026-11-16 to 2026-11-30, are outside this set.

**The path, proved by the Architect on 2026-12-16**, under Python 3.12.3, his session reaching the venue,
against a copy of `main` at `b3c469a` with this revision's map and this TZ on a local `origin`: **`rehearse` — 2026-11-28
framed in `170` s from `519` pages, `932` rows in `103` series-days, its others `domain` `46,046`, `late` `262`,
`outside` `4,494` and `result` `75`; censused in `315` s, `937` requests, `200` members; the reference written apart, on
the same kept replies, its ten figures equal: `G-REHEARSAL PASS: 10 of 10`** — the same ten figures in two earlier runs
of the day, 35 and 50 minutes before; then the whole path at two days' size, on a test copy of this file that changed
only the days, the instant and the critical t — 2026-11-28 replayed from the rehearsal's kept replies and 2026-11-29
read live, both read already: `frame` `1,982` rows in `241` series-days from `997` pages in `154` s, `census` `1,992`
requests in `356` s, `445` members, every day above `10`, `recensus` 2 of 2 byte for byte, `score` twice the same bytes,
`pack` twice the same bytes, nine assets; and this file's own modes in a fresh work tree as §0 and §3 run them:
§0.1's script — the three files at their hashes; `fingerprint` — `FINGERPRINT PASS: revision 2026-12-17-a; anchors 6
of 6, 4 re-derived; rows 97: frozen 94 of 94 equal, tracked 2, reported 1`; `number` — `NUMBER PASS - 2 of 2`; §3.1's
branch, pushed; `selftest` — `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 46 of 46 checks`; `probe` —
`G-PROBE PASS: 2 of 2`; `rehearse` — the ten figures above, its
fail-fast's line `census: 300 rows of 932 in 105 s; 327 s projected for all`; `R` in `7` s; `agree` — `G-REHEARSAL
PASS: 10 of 10`; on the test copy, from the same tree, `frame`, `census`, `recensus`, `score` and `pack` as above, then
`reclaim` — `RECLAIM PASS`, `23` files copied into a store of his own — and B-RECLAIM-OWN, `tz74-work exit=1`. **On 2026-12-17, the whole file again, every block and
every mode in this TZ's order, on a double of the capture host** (§10, C9) — against `main` at `7869c9c`, this
revision's map as the Boss uploaded it, with this file uploaded on it: `rehearse` — the same ten figures, `G-REHEARSAL
PASS: 10 of 10`, in each of its two runs; `still` recorded, then `G-STILL PASS`; `scratch` naming an earlier session's directory
earlier and a live one live, B-RECLAIM-SCRATCH removing the first and `reclaim` refusing the second; on the test copy —
left uncommitted in the first run, which `score` and `pack` refused, `BLOCKED: this file's commit is not on origin`;
committed and pushed in the second, as §3.1 commits this file — `frame` to `pack`, `1,982` rows from `997` pages in `281` s, `1,992`
requests in `571` s, `445` members, `score.json` the same bytes as on 2026-12-16; B-UPLOAD verbatim, the nine assets in
the stood-in Release by name, bytes and SHA-256, none beyond, its tag lightweight at the pack's commit; and `verify`,
this file's own code, against TZ-62's Release on GitHub itself — `5 of 5` by the API and by download, `188,765,098`
bytes, its tag lightweight at its commit — and two wrong sets refused. No `429` was met; the venue
answered the Architect's address at about `0.29` to `0.34` s a request, where TZ-60's host read `0.106` s a listing page and
`0.146` s a fill request (its report). Its rates and peaks are §0.4's and §6's.

**What a reading is, and is not.** EARN says that on the sixteen days the favourite's makers in this domain earned,
day by day, beyond what the days' spread explains — every maker's fills, at the prices and instants the takers chose,
not the fills a bid of ours would get from its place in a queue: a quote of ours at the touch kept nothing where the
makers' pool earned (CANON §1.5, W0 and W1), and a replay that held the book fixed earned where our live quotes lost
(L1). **So an EARN opens a live step, which measures our own fills, and opens nothing else.** `score` prints, barred,
the members' mean unweighted and by fee type of at least 30 members — so that the verdict sees where the money is.

**The decisions, fixed now, before any of the sixteen days is read** (map §7 item 256): **EARN** — the Polymarket
unit's TZ on the Stockholm host, map §9 row O4 step (3): PM0's rule, a post-only bid joining the best bid in this domain
and window at the venue's minimum size, held to settlement, a fixed loss limit whose amount the Boss states then, L1's
control and CANON PART IV's rules; **NO EARN** — no Polymarket unit on this rule; **UNDECIDABLE** — closes nothing and
admits nothing: TZ-74a reads look 2, the markets ending 2026-12-01 to 2026-12-31 at its critical t, `3.4543552515852460325`,
from 2027-01-02 12:00 UTC, over this TZ's instrument by its SHA-256 and this look's published units, and on its
UNDECIDABLE TZ-74b reads look 3, to 2027-01-14 at `3.3498947550697297469`, from 2027-01-16 12:00 UTC; look 3's
UNDECIDABLE is final for this rule. **KM1 runs on whatever this reads.**

**The venue** (map §6, gamma and the Data API; §7 items 201, 203 and 204). Polymarket's documents carry `version` and
`feeType`; since 2026-12-01 19:00 UTC its new crypto, finance, commodities and weather markets are Protocol V2 (CANON
§1.1), so this set is `v1` and `v2` alike. A closed market's `feeSchedule` carries the venue's current terms (item 201),
which is why the census needs no fee: the maker pays none. A listing of a day moves after the day (item 203) and a
series' slug is the venue's to rename (item 204) — so this TZ's gates compare two programs on the same kept bytes, and
never a literal of the venue's live replies.

**What this TZ decides.**

1. **The instrument**, `research/tz74-pm0-maker.py`, on the branch `tz-74-pm0-maker`; `main` carries it once the Boss
   merges after the verdict.
2. **The rehearsal of 2026-11-28 equal to the Architect's reference on the same kept replies, ten figures** — and only
   then any request of the sixteen days.
3. **The frame and the census on disk under their SHA-256 in `state.json`, rebuilt from their kept replies byte for
   byte, and the instrument's commit on `origin`** — and only then the labels, read once a run by `score`.
4. **PM0's first look**, and through the decisions above the Polymarket unit's next step.
5. **The Release `tz-74-pm0-inputs`** on a lightweight tag at the instrument's commit: the frame and the census, every
   reply kept, the rehearsal's replies and both its figure files, and the score — verified by name, size, digest and a
   full anonymous download.
6. **Nothing on the host is touched** but this TZ's tree, the forensic store by exclusive create, and the directories
   earlier sessions left (§9).

**Data hygiene** (map §7 item 96). **No fill or result of a market of the set has been read by anyone:** of
Polymarket's markets ending from 2026-12-01, no TZ and no session of the Architect has read a fill or a result but the
four named in map §5 — TZ-61's two orders' markets and the Architect's two of his dry run, whose fills he read as
counts — which this file's frame counts out by name, `named`. Two artifacts touch the set's edges, and neither read an
outcome of it: TZ-60's Release holds its listing of 2026-11-30, which reached an hour past that day and so returned the
documents of markets ending before 01:00 UTC on 2026-12-01 — each counted `outside` by K0's rule before its result is
looked at, and printed by no line; and the Architect's path read 2026-11-29's listing, which reached 01:00 UTC on
2026-11-30, inside the days read already. **This TZ's own listing of 2026-12-16 reaches 01:00 UTC on 2026-12-17, inside
look 2's days:** those documents are kept and counted `outside` before any result is read, printed by no line, and
published in the Release unread — look 2's TZ reads them as part of its own frame. Every constant of this TZ — the days,
the instant, the domain, the window, the side, the weights, `T_CRIT`, `MIN_MEMBERS`, the decisions — was fixed on map
§7 items 255 and 256, the explorations above and the CANON alone. §2 bars any read of the sixteen days outside the
instrument's modes.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz74-pm0-maker.py` — new, byte for byte Appendix A's, on branch `tz-74-pm0-maker`, then a pull request.
   Not merged by the Executor.
2. `CryptoReports/TZ-74-pm0-maker-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; **and, by B-UPLOAD alone, the Release on the lightweight
tag `tz-74-pm0-inputs` at the instrument's commit**, published and not the latest, with §3.10's nine assets — **the
named exemption to items 8 and 10:** they carry the sixteen days' prices, results and every reply, because publishing a
reading's inputs is CANON hard rule 16.

**Host paths it may write:** `/root/tz74-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); and in the
primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/` for the
report. **Host paths it removes, under §9 alone:** `/root/tz74-work/` with its worktree, and the directories `I scratch`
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
5. **Requests:** `gamma-api.polymarket.com` and `data-api.polymarket.com`, anonymously, through `k0.Net.get` and its
   headers `User-Agent: btc-5m-twap-tz74`, `Accept: application/json`, `Accept-Encoding: gzip`, in `probe`, `rehearse`,
   `frame` and `census` alone; `api.github.com`, `github.com` and its download hosts in `verify`, anonymously; `git`
   against `origin`; `gh` for the pull request, git's credential and B-UPLOAD. **No other request — no Kalshi request, no
   authenticated venue call, no order, no key of any venue — and no read of the sixteen days by any command but the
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
9. **The fail-fast stops the census** where after its 300th row its time for all of them projects past `10,800` s —
   BLOCKED.
10. **No single market's or fill's price, size or result is printed or written outside `/root/tz74-work/`** but in the
    Release: the instrument prints sums over a frame, a day, the members or a fee type of at least 30 members, and the
    reference its ten figures, sums over 2026-11-28. **This binds the Executor's own reads** (map §7 item 118): no file
    under `run/`, `rehearsal/`, `recensus/` or `release/` is printed, whole or in part, by any command but the
    instrument's modes, the reference and `sha256sum`, `stat`, `wc` and `du`; `state.json`, the read ledger,
    `release-set.json`, `verify.json` and every file under `logs/` may be printed.
11. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz74-work/wt/research/tz74-pm0-maker.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz74-work`. The worktree's `research/` holds TZ-56a's file at its
frozen hash (map §0), which `I` loads beside itself. `nice -n 19 /root/tz04a-env/venv/bin/python -B -I
/root/tz74-work/stage/tz74-reference.py` is written **`R`**. Every command's output goes to `logs/`, one file per step,
and is quoted in the report. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`; **on a BLOCK or a FAIL after it**, the run goes to §3.13 and §9, skipping every step that needs a
PASS it lacks. **Where the session's permission classifier refuses a command of a block named B-…**, the Executor
prints the block unchanged, the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it
through the reads this TZ names — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and
144). **No block waits in the foreground** (map §7 item 228): a wait runs as a background command of the session, its
output to its log, read until its last line.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-74-pm0-maker /root/tz74-work/wt origin/main
install -m 0644 /root/tz74-work/stage/research/tz74-pm0-maker.py /root/tz74-work/wt/research/tz74-pm0-maker.py
sha256sum /root/tz74-work/wt/research/tz74-pm0-maker.py /root/tz74-work/wt/research/tz56-k0-favourite.py
git -C /root/tz74-work/wt add research/tz74-pm0-maker.py
git -C /root/tz74-work/wt commit -m "TZ-74: PM0, look 1 - the maker's side of the favourite on Polymarket by days - research/tz74-pm0-maker.py"
git -C /root/tz74-work/wt push -u origin tz-74-pm0-maker
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-74-pm0-maker
```

`sha256sum` prints §0.1's two hashes; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-74-pm0-maker --fill` into `logs/31-pr.log` — its title and body the
commit's; without `--fill` or both `--title` and `--body`, `gh` refuses a session with no terminal.

### 3.2 The self-test

`I selftest` into `logs/32-selftest.log`: TZ-56a's checks on this host first, under this TZ's work tree and TZ-56a's own
rules — **`SELFTEST PASS: 67 of 67 checks`** — then this file's — **`SELFTEST PASS: 46 of 46 checks`**; no request.

### 3.3 The units, and the directories beside this session

`I still` into `logs/33-still.log` records the five units' `MainPID`, `NRestarts` and `ActiveState`. Then `I scratch
"$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above `$S` — names
each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones
alone, one paste:

```
cd /root/tz74-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz74-work/wt/research/tz74-pm0-maker.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 G-PROBE

`I probe` into `logs/34-probe.log` (`mode_probe`): one request per Polymarket endpoint the run reads, through TZ-56a's
`Net.get` with this TZ's headers — gamma's keyset listing of 2026-11-28, read already, and a Data API fills page of
K0's probe condition — each asserted served `200` and parsed with its keys, its bytes, SHA-256 and the request's headers
printed. **`G-PROBE PASS: 2 of 2`**; any refusal is BLOCKED and printed in the venue's words. No request of the sixteen
days.

### 3.5 G-REHEARSAL — 2026-11-28, read already, against the reference

`I rehearse` into `logs/35-rehearse.log` (`mode_rehearse`), **as a background command**, the log read until its last
line: 2026-11-28 framed and censused under this file's rules, every reply kept under `rehearsal/` before it is used;
ten figures printed — the frame's rows, series-days, other markets by reason and pages; the census's requests, reasons,
members and label-free SHA-256; the members' weight and the day's mean money a share, an exact fraction — and written,
with the kept-reply files' SHA-256, to `rehearsal/instrument.json`. **Where the process ends before its last line**,
`I rehearse` is run again, appending to the same log: it replays every reply it kept and goes on (`k0.Source`). Then
`R /root/tz74-work/rehearsal` into `logs/35-reference.log`: the reference reads the same kept replies alone and writes
`rehearsal/reference.json`. Then `I agree` into `logs/35-agree.log` (`mode_agree`): each kept-reply file still at the
SHA-256 `rehearse` recorded, both documents naming the same files, and the ten figures compared, each printed beside the
reference's. **`G-REHEARSAL PASS: 10 of 10 figures`**, recorded in `state.json`; any difference is BLOCKED. About four to
eight minutes (§6).

### 3.6 The frame — G-FRAME

```
cd /root/tz74-work && while [ "$(date -u +%s)" -lt 1797595200 ]; do sleep 60; done; date -u
```

It runs as a background command, its output read until it prints the date; then `I frame` into `logs/36-frame.log`
(`mode_frame`), **as a background command**, the log read until its last line. It asserts G-REHEARSAL's PASS and frames
the sixteen days, every reply kept in `run/raw-frame-polymarket.jsonl.gz` before it is used. **Where the process ends
before its last line** — the session's restart, a dropped connection — **`I frame` is run again, appending to the same
log:** it replays every reply it kept, asserting each answers the very request it makes, cuts off a reply cut short, and
goes on from there (`k0.Source`). **`G-FRAME PASS: every one of the 16 days holds rows`**. About fifteen to forty-five
minutes (§6).

### 3.7 The census — G-CENSUS

`I census` into `logs/37-census.log` (`mode_census`), as a background command, run again on an early end exactly as
§3.6: every row's maker sums, every reply kept in `run/raw-census-polymarket.jsonl.gz`, the census written to
`run/census-polymarket.jsonl` and its SHA-256 to `state.json`; the fail-fast's line after the 300th row; the members by
day. **`G-CENSUS PASS: <rows> rows read, every one of the 16 days with at least 10 members`.** About forty minutes to an
hour and a half (§6).

### 3.8 DETERMINISM — the frame and the census again, from the kept replies alone

`I recensus` into `logs/38-recensus.log` (`mode_recensus`): no request; the frame and the census rebuilt from the kept
replies under `recensus/`, each file's SHA-256 equal to the one `frame` and `census` wrote and `state.json` records.
**`DETERMINISM PASS: 2 of 2`**, recorded in `state.json`.

### 3.9 The score, twice

`I score` into `logs/39-score-1.log`, then again into `logs/39-score-2.log` (`mode_score`): `label_gate` first; each
day's members, series-days, weight and mean money a share; the mean of the sixteen day means, their variance, the two
t's beside the critical t, the days above 0; the barred line; the reading; `run/score.json` written by the first run and
asserted byte for byte by the second (**DETERMINISM**). The report prints the instant §3.1's push reached `origin`
beside the instant of `score`'s first run (map §7 item 63).

### 3.10 The pack

`I pack` into `logs/310-pack-1.log`, then again into `logs/310-pack-2.log` (`mode_pack`): the Release's nine assets under
`release/` — the frame and the census gzipped; the look's and the rehearsal's kept-reply files, the rehearsal's two
figure files and the score as they are — each name, bytes and SHA-256 printed, `release-set.json` and
`release-notes.md` written by the first run and asserted byte for byte by the second. The rehearsal's two figure files
hold the same bytes where they agree — two programs' output, published under two names.

### 3.11 B-UPLOAD — the Release

One paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz74-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-74-pm0-maker | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-74-pm0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-74 PM0 look 1 inputs" --notes-file release-notes.md --latest=false >> logs/311-upload.log 2>&1 && gh release upload tz-74-pm0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz74-* >> logs/311-upload.log 2>&1; echo "exit=$?" >> logs/311-upload.log; date -u >> logs/311-upload.log
```

`exit=0` and its date. B-UPLOAD sits inside the run at the point that needs it, never before `EXECUTE` (map §7 item
132). A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one paste, and
nothing else; the Release is never deleted.

### 3.12 G-TAG, G-UPLOAD and G-DOWNLOAD

At least `120` s after B-UPLOAD's date (map §6, GitHub Releases), `I verify` into `logs/312-verify.log` (TZ-56a's
`mode_verify`, pointed at this TZ's tag and set), with no credential: the Release on `tz-74-pm0-inputs` holds the nine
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
Architect's reference — ten figures equal:** the frame's rows, its series-days, its other markets by reason and its
listing pages; the census's requests, its rows by reason, its members and its label-free SHA-256 over one line a row,
`<day>|<key>|<id>|<reason or member>|<series-day rows>|<n>|<na>|<nb>|<sa>|<sb>|<q>` — `sa`, `sb` and `q` each an exact
fraction `num/den`, the sums of the maker's prices of each side and of `p (1 − p)` over its counted fills; the members'
weight, the sum of their `1 / (series-day rows)`; and the day's mean money a share, an exact fraction. **PASS: 10 of 10
equal**, the two documents naming the same four kept-reply files at the same SHA-256. It proves that this file's paths,
headers, overrides and rules — the domain, the end instant, the window, the maker's side, the census and the weights —
count what an implementation written apart counts, on the very bytes the venue served. **The reference** (Appendix B)
shares no code with this file or TZ-56a's: it splits the kept file into gzip members by its index, asserts each body by
its SHA-256, classifies every listed market by its own reading of the rule — `late`, `version`, `pilot`, `named`,
`outside`, `shape`, `result`, `close`, `event`, `domain`, in that order — groups the census's requests by the condition
they name, asserting them the rows' in order, and counts each fill's maker side by its own arithmetic. **It reads kept
replies, never the venue:** two programs that read the same bytes see the same venue (map §7 item 204's rule). **The day
it reads is an exploration** (CANON PART VI): it moves no gate of this TZ. Its figures in the Architect's run of
2026-12-16 are §1's; the Executor's run reads the venue again and need not reproduce them, only agree with its own
reference.

### 4.2 G-PROBE — `2 of 2` endpoints served `200` and parsed (§3.4).

### 4.3 G-FRAME — every one of the sixteen days holds at least one row, and the frame at most `40,000` rows (§3.6).

### 4.4 G-CENSUS — every one of the sixteen days holds at least `10` members; the fail-fast of §2 item 9 not tripped (§3.7).

### 4.5 DETERMINISM — `recensus`'s two files and `score`'s and `pack`'s second runs, byte for byte (§3.8 to §3.10).

### 4.6 PM0's first look — one reading, over the sixteen day means

| reading | where |
|---|---|
| **EARN** | the t of the day means against 0 at or above `3.8219733888635387812` |
| **NO EARN** | not EARN, and the t of the day means against `1` cent a share at or below `−3.8219733888635387812` |
| **UNDECIDABLE** | neither |

**`α = 1/1200` an answer at this look, `1/400` over item 256's three** (§1), as normal, independent day means give it.
Power at this look, the Architect's (§1): EARN `0.32` at a true day mean `0.8` of the days' spread, `0.58` at `1.0`;
NO EARN `0.17` at a true `−1` cent. **Power sized this look before any label; it decides nothing once one is read**
(CANON PART II; map §7 item 60). Then §1's decisions.

### 4.7 G-UPLOAD, G-DOWNLOAD and G-TAG — `9 of 9` by the API's record, `9 of 9` by download, the tag lightweight at the pack's commit (§3.12).

### 4.8 G-STILL — the five units unchanged from §3.3 to §3.13; recorded, reading nothing.

---

## 5. The instrument

`research/tz74-pm0-maker.py`, Appendix A, standard library alone, Python 3.12. Its modes are its docstring's. **It
writes PM0's frame rule, its counting rule, the census, the day units and the reading, and nothing else of K0's:**
`load_k0` executes TZ-56a's committed instrument from the bytes whose SHA-256 it asserts, `7241a14a…335db` — a `frozen`
row of map §0 — and points that code at this TZ: its work tree, state, ledger and Release paths, its branch, tag,
headers, map revision, row counts, number and disk floor and gate. Every venue request is TZ-56a's `Net.get` — one at a
time, at least `0.1` s apart on each Polymarket host, gzip asked and undone, `429` and `5xx` and a dropped connection
asked again after the venue's reset hint or `2^try` s, twenty tries at most, any other refusal BLOCKED in the venue's
words; every reply is kept by TZ-56a's `Sink` before it is used and replayed by its `Source`, each asserted to answer
the very request the code makes; the frame is `k0.build_frame` over `k0.listing_url`, a market's fills
`k0.poly_market`, the fills' checks `k0.poly_trade`, a member's money `k0.money`, its sums `k0.agg_new` and
`k0.agg_add`, a frame's index `k0.FrameIndex` and its labels `k0.frame_labels` — unchanged.

**Its own code:** `pm0_class` runs `k0.poly_class`, reads a `v2` document as `v1`, counts the V2 pilot out by name
(`pilot`) and the four named markets (`NAMED`), then a row outside the domain (`in_domain`), and keeps the row's
`end_us`; `maker_trade` runs `k0.poly_trade` on the fill with its taker's side turned over; `rule` switches TZ-56a's
`poly_class` and `poly_trade` to these two by name — `k0.build_frame` and `k0.poly_market` call them by name — and
restores TZ-56a's own on any exit; `census` reads every row of the frame by `k0.poly_market` with its window ending at
its `end_us`, one line a row, its fail-fast after `PROJECT_ROWS`; `day_units` pools each day's members by their
series-days' weights from the census and the frame's labels, reading the census a line at a time and keeping the
members alone; `look_reading` reads the day means exactly against `T_CRIT`, and `t_text` prints a t at six decimals;
`phase`, `mode_rehearse` and `mode_agree` carry G-REHEARSAL; `release_plan` names the nine assets. **Two audit hooks
govern the process:** TZ-56a's, installed when its file is loaded and given, mode by mode, the TZ-56a mode whose rights
this one needs (`K0_MODE`: `rehearse` under `rehearse`'s, `census` under `draw`'s, `agree` and `recensus` under
`redraw`'s), and this file's own, `policy`, which refuses every open, listing, request and process §2 does not give the
running mode — both must allow an event. Every mode prints its peak, glibc's settings and both hooks' refusals on every
exit (map §7 item 151). **Every row of the frame, member or not, is a line of the census with its reason, in order,
published in the Release** — the population disclosed whole (map §7 item 105); the logs print its counts.

**Its self-test** runs TZ-56a's 67 checks first, on this host, under this TZ's work tree and TZ-56a's own rules, and then
its own 46: TZ-56a's file by its SHA-256 and every override in place; the floors; the days, the instant and the three
looks' last days against `datetime`; the critical t's, one a look, each tail `1/1200` by `t_tail`, `ALPHA_LOOK` three
times `1/400`; both hooks' answers by mode; the frame's rule on literal documents — a row with its end instant, `v2` read
as `v1` and `v3` not, the domain by fee type, a named market, the pilot after `late`, TZ-56a's reasons before the domain;
the maker's side on both outcomes by a buy and a sell, its band, `0.95` out, its window ending at the end, the fill
unchanged, a side that is neither refused; the rule's switch and its restore after an exception; **a synthetic world of
two days whose frame and census meet every reason — five rows in three series-days, `domain`, `late`, `outside`,
`pilot`, `result` and `version` counted, `fee` and `no_trade` beside three members, every sum exact, eight requests each
asked once** — the census's digest; the fail-fast at its bound and one over it, the census replayed to the same bytes;
the day units and their weights, exact; labels read once, for the members alone; the reading's three answers, its exact
boundary and NO EARN against a cent and not against 0; a sixteen-day look and its t at six decimals; the census line's
fields; the agreement finding a figure apart; the Release's nine assets; the number; the figures, the probes and the
reasons. **The Architect put each guarded defect back and ran the self-test on each copy:** fifteen of sixteen copies failed it — the maker's side not turned over, finance admitted, the window ending at the
close, equal weights, the boundary made strict, `v2` not read as `v1`, the pilot or the named markets not counted out,
the rule not restored, the end instant not kept, a critical t wrong at its third or its fifth digit, the fail-fast
removed, NO EARN read against 0, and the census line's `na` and `nb` swapped; the sixteenth, a critical t wrong at its
twentieth significant digit, passes — below the float check's `1e-9` and changing the tail by under `1e-18` of it.

---

## 6. Cost

At the populations' upper bounds, from TZ-60's run on the host on 2026-12-08 (its report) and the Architect's runs of
2026-12-16 (§1, the path). **The listing's pages a day:** `519` on 2026-11-28 and `478` on 2026-11-29 at gamma's `100`
markets a page — about `8,000` for the sixteen days; **the domain's rows a day:** `932` and `1,050` — about `16,000`
rows, about `16,300` census requests at `1.005` a row.

| step | requests | wall clock | compute | at its bound |
|---|---|---|---|---|
| `probe` | 2 | under 10 s | under 1 s | — |
| `rehearse` | about 1,450 | about 4 to 8 min | about 20 s | the Architect's `519` pages in `144` to `170` s and `937` requests in `270` to `315` s, about `0.3` s a request at his address; at TZ-60's host rates about `55` s and `137` s |
| `reference` | 0 | under 15 s | the same | `7` s on the Architect's run |
| `frame` | about 8,000 | about 15 to 45 min | about 3 min | `FRAME_PAGES_MAX` `3,000` a day, `48,000` pages: `85` min at TZ-60's host rate, about `4.4` h at the Architect's `0.33` s, compute about `16` min at his `0.0193` s a page — the disk floor BLOCKs a frame that large before it is whole (§0.4) |
| `census` | about 16,300 | about 40 to 95 min | about 1 min | `ROWS_MAX` `40,000` rows, about `40,200` requests: `98` min at TZ-60's host rate of `0.146` s, `3.75` h at the Architect's `0.336` — which the fail-fast stops first, at `10,800` s projected; compute about `3` min at his `0.0037` s a request |
| `recensus` | 0 | about 3 to 5 min | the same | every kept reply parsed once more, the frame sorted again |
| `score` ×2 | 0 | under 1 min each | under 1 min each | at most `40,000` census lines read once, the members' exact sums |
| `pack` ×2 | 0 | under 2 min each | under 1 min each | the frame and the census gzipped a megabyte at a time |
| `verify` | 2 API, 9 downloads | under 2 min | under 1 min | about `540,000,000` bytes at map §6's `13,000,000` a second |
| `reclaim` | 0 | under 1 min | under 1 min | at most `1,300,000,000` bytes, the gate's margin |

**The fail-fast:** the census projected past `10,800` s after its 300th row (`census`) — at TZ-60's host rate about
`2,400` s for `16,300` requests, at the Architect's about `5,500`; a trip is BLOCKED (§2 item 9). A run resumed after an
early end replays its first rows in seconds and projects low: the fail-fast guards a first run's rate. **No step reaches
`3,600` s of compute**; the wall clock is the venue's replies, and every step that waits on them resumes from its kept
replies.

**What could BLOCK, and where:** a refusal of the venue or of GitHub (§3.4, §3.5 or later, in its words); any of the
rehearsal's ten figures, or the two documents naming other files; a listing past its pages cap, the frame past
`100,000` series-days or `40,000` rows; a day without rows; a day under `10` members; the fail-fast; any replay that
answers another request; the label gate; any determinism; the Release's proof. **Each is BLOCKED where it stands;
nothing is retried but a mode run again to resume.**

---

## 7. Validation

Every check is an assert of the mode named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-17-a; anchors 6 of 6, 4 re-derived; rows 97: frozen 94 of 94 equal, tracked 2, reported 1` |
| **V2** | §0.5 | `I0 number` | `NUMBER PASS - 2 of 2` |
| **V3** | §3.2 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 46 of 46 checks`; `opens, requests and processes refused: 0` |
| **V4** | §3.4 | `I probe` | `G-PROBE PASS: 2 of 2 endpoints served and parsed` |
| **V5** | §3.5 | `I rehearse`, `R`, `I agree` | the rehearsal's ten figure lines and `rehearsal: 10 figures and 4 kept-reply files written for agree`; the reference's ten lines; four `kept` lines, ten `G-REHEARSAL … equal` lines and `G-REHEARSAL PASS: 10 of 10 figures equal to the reference's on the same kept replies` |
| **V6** | §3.6 | `I frame` | `now <the run's instant>Z, at or after 2026-12-18T12:00:00Z`; each day with its pages and markets listed; the rows by day, sixteen days each above 0; `G-FRAME PASS: every one of the 16 days holds rows` |
| **V7** | §3.7 | `I census` | the fail-fast's line; the members by day; `G-CENSUS PASS: <rows> rows read, every one of the 16 days with at least 10 members` |
| **V8** | §3.8 | `I recensus` | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` |
| **V9** | §3.9 | `I score` twice | `label gate: …`; sixteen `day …` lines; the `over 16 days` line with both t's and `critical t 3.8219733888635387812 at 1/1200, 15 degrees of freedom`; the barred line; `PM0, look 1 of 3, the maker's side of the favourite on Polymarket by days: <reading>`; the second run `unchanged …score.json` |
| **V10** | §3.10 | `I pack` twice | nine `asset` lines; `PACK: 9 assets, …`; the second run's `unchanged` lines |
| **V11** | §3.11 | B-UPLOAD | `exit=0` and its date |
| **V12** | §3.12 | `I verify` | nine `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 … G-TAG PASS: tz-74-pm0-inputs at <commit>` |
| **V13** | §3.13 | `I still` | `G-STILL PASS` or `FAIL` with its cause, recorded, not asserted |
| **V14** | §9 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: …`; `tz74-work exit=1` |
| **V15** | every mode | its last lines | `peak memory of this run: <n> bytes`, recorded, not asserted; `malloc tuned: True`; `opens, requests and processes refused: 0` |

---

## 8. The report

The contract's §8, and in its `## 2. Measurements`: the rehearsal's ten figures and the reference's; the frame — rows,
series-days, the others by reason, pages and rows by day; the census — rows, members by day, reasons, requests,
retries, the fail-fast's line, the time; the score's every line, the barred one under its own heading; the Release's
assets. In `## 4. Gate`: §4.6's table filled — both t's to six decimals beside the critical t, the mean of the day means
to four decimals of a share, the days above 0, the reading — and §1's decision it takes. Every figure is quoted from a
log line the instrument or the reference printed (map §7 item 82). The report names by SHA-256 `state.json`,
`release-set.json`, `verify.json`, `run/score.json`, `rehearsal/instrument.json` and `rehearsal/reference.json`, and
the three staged files of §0.1.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.13 has run:

1. **The report's draft**, `CryptoReports/TZ-74-pm0-maker-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites — §8's among them.
2. **`I reclaim /root/tz74-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports in
   `CryptoReports/` name by hash — the draft counts — or keep by name — `state.json`, `read-ledger.jsonl`,
   `release-set.json`, `verify.json`, `release-notes.md` and every file under `logs/` — copied into
   `/root/btc-forensics/` as `tz74-work--<path with / as -->` by exclusive create and its hash checked, **but a file a
   public Release holds by that hash, which is named with its asset and left to it** (map §7 item 167) — this TZ's nine,
   the rehearsal's among them. The worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **No
   `reclaim`'s output is filtered** (map §7 item 119): `RECLAIM PASS`.
3. **B-RECLAIM-OWN**, one paste, its output into the scratchpad — the one exception of §0.0 — and quoted whole in the
   report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz74-work/wt && rm -rf /root/tz74-work && test -e /root/tz74-work; echo "tz74-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `exit=1`, and the worktree list holds the two worktrees map §3 registers, the primary checkout and
   `/root/btc-recorder-svc` (map §7 item 221).
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz74-pm0-maker.py` on the branch `tz-74-pm0-maker` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `research/tz56-k0-favourite.py` by §0.1's script from the primary checkout and by `load_k0` from the worktree; `SYSTEM-MAP.md` and its table's 97 files by `fingerprint`; `CryptoTZ/` and `CryptoReports/` names by `number`; `CryptoReports/*.md` by `reclaim`'s tokens; the refs by `ls-remote`. *Remote:* the branch, its pull request and the Release `tz-74-pm0-inputs` — §2's remote objects. *Host, written:* `/root/tz74-work/**` — `logs`; `stage` with the three files; `wt`; `rehearsal` with its two kept-reply files, their indexes, its frame and census and `instrument.json` and `reference.json`; `run`; `recensus`; `release`; `selftest` and `selftest-k0`, made and removed by the self-tests; `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`; and beside each frame and census the files TZ-56a's code writes and removes — `.rows`, `.ids`, `.kept`, `.run-N`, `.off` and `.tmp` — and `/root/btc-forensics/` by exclusive create; removed: the work tree and the earlier session directories — §2's host paths. *Read:* `/proc`, `df`, `du`, `find`, `grep -c` and `ls`; five units by `systemctl show`; `telemetry-watch.service` by `is-enabled`; `journalctl -u` and the package history at §3.13. *Network:* §2 item 5's two venue hosts, GitHub's for `verify`, `git` and `gh`. **Intersections found and resolved:** §0.3's and §3.13's reads of the recorder's and the reward book's roots against item 2 — item 2's named exemption; §3.13's `journalctl` and package history against item 3 — named there, at §3.13 alone; `frame`'s labels written into the frame file, and `rehearse`'s, the reference's and `score`'s label reads, against item 8 — its exemptions (a) to (c); the Release's assets, which carry prices, results and replies, against items 8 and 10 — §2's remote objects' named exemption; the report on `main` against item 7 — item 2's; the reference's prints of its ten figures, against item 10 — named there, sums over 2026-11-28; B-UPLOAD's `gh release` against item 5 — `gh` named there. No intersection left. |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** V1's revision, `97` rows, `94` `frozen`, `2` `tracked`, `1` `reported` — this revision of the map, shipping with this TZ, its table counted by `fingerprint` in the Architect's run; V3's `67` — TZ-56a's self-test, its committed file; §0.1's hashes, lines and bytes — the files themselves, by `sha256sum` and `wc`. **Computed apart from the code under test:** the critical t's `3.8219733888635387812`, `3.4543552515852460325` and `3.3498947550697297469` — mpmath 1.4.1 at 50 digits, rounded up, scipy 1.18.1 agreeing to 15 digits, and the self-test's own `t_tail` a third implementation to `1e-9`; the self-test's literals — `31.506302` by mpmath at 40 digits, the synthetic world's sums `129/50`, `17/20`, `41/50`, `889/2500` and `7/50` by hand from its fills, each written in a comment beside the world; the power and the simulated false EARN by scipy and numpy, §1. **Constants of this TZ, not measured by it:** V4's `2` (`PROBES`), V5's `10` and `4` (`REH_FIGURES` and the four kept-reply files), V6's and V9's `16` (`DAYS`), V7's `10` (`MIN_MEMBERS`), V10's and V12's `9` (`release_plan`), V3's `46` — the count of this file's `ok` calls, Appendix A's. **G-REHEARSAL compares two programs at run time and quotes no literal of the venue** (map §7 item 204). **No expectation depends on a quantity this TZ measures:** the reading's thresholds are literals, and no Validation row asserts a measured value. |
| **C3** | shape of every diff | One file, new: `research/tz74-pm0-maker.py` replaces no committed line — **none**. The map's revision is the Architect's upload, not this TZ's diff. |
| **C4** | cost of every check | §6's table, each step at its population's upper bound — `FRAME_PAGES_MAX` `3,000` pages a day over 16 days, `48,000` pages; `ROWS_MAX` `40,000` rows; the census's requests at `1.005` a row — at TZ-60's host rates, `0.106` s a page and `0.146` s a request, and the Architect's, `0.33` and `0.336`; compute at his `0.0193` s a page, the frame's run's user time over `997` pages, and `0.0037` s a request, the census's over `1,992`: **the largest, the frame at its bound, about `930` s of compute, below `3,600`**; the wall clock is the venue's. **The fail-fast:** `CENSUS_MAX_S` `10,800` after `PROJECT_ROWS` `300` rows — at the host's rate `16,300 × 0.146 = 2,380` s, at the Architect's `16,300 × 0.336 = 5,477` s, both under it; at `ROWS_MAX` and his rate `13,507` s, which it stops. `ROWS_MAX` = `2,500` rows a day × 16, the days' `932` and `1,050` read on 2026-11-28 and 2026-11-29 about two and a half times over. The union of the populations: the sixteen days' listings and their domain's rows, and 2026-11-28's. |
| **C5** | every count | V1: `97` = 94 + 2 + 1, the map's table counted; V3: `67`, TZ-56a's, and `46`, this file's `ok` calls — every `ok(` call made once on a pass, `46` printed by the Architect's three runs; V5: `10` figures = `REH_FIGURES`' ten names, `4` files = the two kept-reply files and their indexes; V6, V9: `16` = `LOOK_DAYS[0]`, the days 2026-12-01 to 2026-12-16; V10, V12: `9` = `release_plan`'s nine rows — the frame, the census, the look's two kept-reply files, the rehearsal's two and its two figure files, and the score; the self-test's world: `5` rows, `3` series-days, `3` members, `8` requests — over §5's two synthetic days. |
| **C6** | every population | **A member's `y`:** over its counted fills — the fills of its market inside `[endDate − 86,400 s, endDate)` whose maker side lies in `[0.80, 0.95)`. **A day's unit:** over the day's members, each weighed `1 / (its series-day's rows)`. **The t's:** over the sixteen day units. **The barred figures:** over all members, unweighted, and over the members of each fee type of at least 30. **The rehearsal's ten:** over 2026-11-28's listing, its domain's rows and their fills. **G-CENSUS:** over each day's members. |
| **C7** | every signature and every behaviour | Read from `origin/main` at `b3c469a`, `research/tz56-k0-favourite.py`: `def poly_class(m, days, closed_by):` (689); `def poly_trade(x, cid, close_us, tokens):` (975) — its window `982 if not (close_us - HOLD_S * US <= ts < close_us):`, its band `991 if not (LO <= p < HI):` with `107 LO, HI = Fr(4, 5), Fr(19, 20)`, so a window from `end_us` is the end's day; `def poly_market(row, src, ctx):` (1066) — `1084 hit = poly_trade(x, row["id"], c, row["tokens"])` by name, and `1088 if not cursor or not rows or int(rows[-1]["timestamp"]) * US < c - HOLD_S * US:` with `c` its `row["close_us"]`, so `dict(row, close_us=row["end_us"])` moves the stop to the end's window; `def build_frame(venue, days, src, path, closed_by):` (792) — `819 row, why = kalshi_class(m, days) if venue == "kalshi" else poly_class(m, days, closed_by)` by name, so `rule("pm0")` switches it; `class FrameIndex:` (864), `def frame_labels(path, ids):` (911), `def money(a, a_won, kappa, s=""):` (1175), `def agg_new():` (929), `def agg_text(a):` (948), `def listing_url(venue, d, cursor):` (726), `def us_of(s):` (446), `def day_of(us, days):` (477), `class Net:` (488), `class Sink:` (551), `class Source:` (609), `def floor_check(read=None, sleep=None, freef=None):` (403), `def write_once(path, data):` (296), `def finish_once(tmp, path):` (308), `def gz_file_once(src, dest):` (348), `def jline(obj):` (339), `def mode_fingerprint():` (1286), `def mode_number():` (1324), `def mode_still():` (1340), `def mode_scratch(own):` (1383), `def mode_verify():` (1687), `def mode_reclaim(trees):` (1779) — each called as written, its rule unchanged. TZ-60's `pilot` and `poly_class60`, `research/tz60-k0-poly-third-look.py` 228 and 241, read for the two lines `pm0_class` writes again: loading TZ-60's file would install its audit hook, its modes and its work tree, over this process. |
| **C8** | every cross-reference | Map §7 items 255 and 256 read whole; items 60, 63, 77, 82, 84, 91, 95, 96, 105, 118, 119, 124, 132, 137, 138, 144, 150, 151, 156, 167, 174, 177, 201, 203, 204, 221, 228, 247, 252 and 254 read in their statements, and 124, 132, 177, 221 and 228 with their dispositions, each supporting the sentence that cites it; §5, §6's named rows, §2.3 and §2.6 read; CANON §1.1, §1.5, PART II, PART VI and hard rules 2, 8, 13 to 17 read in this session's text; TZ-56a's and TZ-60's lines as C7 quotes; this TZ's own sections cross-checked by name. **No quotation of the Boss's words** is in this TZ. |
| **C9** | names, modes and paths | **pyflakes 4.1.0:** `research/tz74-pm0-maker.py` — none; `tz74-reference.py` — none. **Every block and every mode of this file run, none left out** (CANON PART VI, C9: the host's processes and hosts stood in), by the Architect under Python 3.12.3, his session reaching the venue. **On 2026-12-16**, in a harness of his own — a bare `origin` holding `main` at `b3c469a` with this upload's two files, the primary checkout cloned from it — §1's path: §0.1's script, `fingerprint`, `number`, §3.1's branch and push, `selftest`, `probe`, `rehearse`, `R`, `agree`, and on a test copy `frame`, `census`, `recensus`, `score` twice, `pack` twice, `reclaim` and B-RECLAIM-OWN, each exit `0`; the sixteen-mutation run of §5. **On 2026-12-17, the whole file again, in this TZ's order, on a double of the capture host:** `systemctl`, `journalctl` and `gh` stood in by scripts first on `PATH` — the five units and `telemetry-watch`, their states set by the double, `gh`'s login, its Release store, its lightweight tag and its refusal of `pr create` with neither `--fill` nor `--title` and `--body` in a session with no terminal; a bare `origin` for GitHub's repository holding `main` at `7869c9c`, this revision's map as the Boss uploaded it, and this file uploaded on it; the capture's roots, the package history and `/root/btc-recorder-svc` stood in; and the session's tree, an earlier UUID directory and a live one born beside a process named `claude`. **Run, each exit `0` but as named:** §0.0's block; §0.1's script — the three files at their hashes; `fingerprint` — `FINGERPRINT PASS`, `94 of 94` frozen rows equal; §0.3's block and its memory rereads; `number` — `NUMBER PASS - 2 of 2`; §0.5's refs; §3.1's block and `gh pr create --base main --head tz-74-pm0-maker --fill`; `selftest` — `67 of 67`, `46 of 46`; `still` — recorded; `scratch` — the earlier directory `earlier`, the live one `live, process [pid]`; B-RECLAIM-SCRATCH — the earlier directory's one file a report names by hash copied into the store, the directory removed, `exit=1`; `probe` — `2 of 2`; `rehearse`, `R`, `agree` — `G-REHEARSAL PASS: 10 of 10`; on the test copy, committed and pushed as §3.1 commits this file, §3.6's block, `frame`, `census`, `recensus` — `DETERMINISM PASS: 2 of 2`, `score` twice, `pack` twice — nine assets, `93,137,130` bytes; B-UPLOAD verbatim — `exit=0`, the stood-in Release holding the nine assets by name, bytes and SHA-256, none beyond, its tag lightweight at the pack's commit, its notes `release-notes.md`; `still` again — `G-STILL PASS`; §0.3's block and the refs again; the report's draft; `reclaim` — `RECLAIM PASS`; B-RECLAIM-OWN — `tz74-work exit=1`, the worktree list the primary checkout and `/root/btc-recorder-svc`; the report pushed. **Each substitution named:** `S`; the directories `scratch` named, for §3.3's placeholders; §3.6's instant, the test copy's. **The refusals the file must make, each made:** `reclaim` of the live directory — `belongs to the running process`; a unit restarted — `G-STILL FAIL: changed ['liq-guard.service']`, the record unchanged, `journalctl` and the package history read into its log; `score` and `pack` run from a file not committed — `BLOCKED: this file's commit is not on origin`. **`verify` on GitHub itself:** this file with its tag pointed at TZ-62's Release, under its own audit hook, with no credential of its own — `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 downloads, 188765098 bytes; G-TAG PASS: tz-62-km0-inputs at 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de`; a set with one digest wrong — `VERIFY FAIL: api 4, download 4 of 5`; a set with one asset left out — `VERIFY FAIL: … beyond ['tz62-score.json']`. **Peaks** `36,233,216` to `47,706,112` bytes, `verify` `38,780,928`, all below `PEAK_BOUND`; `0` opens, requests or processes refused in any mode. **What no double can show:** the capture host's own units and GitHub's acceptance of this run's upload — V12's and V13's reads on the host are their gates. |

---

## Appendix A — `research/tz74-pm0-maker.py`, byte for byte

```python file=research/tz74-pm0-maker.py
#!/usr/bin/env python3
"""TZ-74 - PM0, its first look: the maker's side of the favourite on Polymarket, by days. K0 read Polymarket's
favourite EARN over three looks with each member a unit; with days as units it reads UNDECIDABLE, a day's markets
moving together (map section 7 item 256). This file measures the rule fixed before any of its markets was read: on
Polymarket's binary markets, CTF v1 and Protocol V2 v2, whose fee type begins with neither crypto, sports nor finance,
the side a trade's maker acquired at a traded price in [0.80, 0.95) within the 86,400 s before the market's endDate,
held to settlement, with no fee and no rebate. Every such market ending 2026-12-01 to 2026-12-16 is read - a census,
no draw - and each day is one unit: its members' mean money, each member weighed by its series-day's share. The look
reads a one-sided t-test over the 16 day means at 1/1200 an answer, the first of three looks fixed in map section 7
item 256. Every other rule - the listing, a market's other tests, its fills and their checks, the money - is TZ-56a's,
run from TZ-56a's committed instrument, research/tz56-k0-favourite.py, loaded by its SHA-256 from this file's
directory; this file writes the frame's domain and end instant, the maker's side, the census, the day units and the
reading.

    fingerprint   contract section 1 steps 3 and 4, asserted: the map's revision, anchors and rows
    number        CANON hard rule 2: no other TZ-74 specification or report on origin/main
    selftest      TZ-56a's 67 checks on this host, then this file's own; no request
    still         the host's units: the first run records them, the second compares (G-STILL)
    scratch OWN   the UUID directories beside OWN, this session's, each named live or earlier
    probe         one live request per Polymarket endpoint the run reads, through TZ-56a's request function (G-PROBE)
    rehearse      2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its
                  figures for agree
    agree         G-REHEARSAL: rehearse's figures against the reference's, Appendix B's, on the same kept replies
    frame         the frame over the sixteen days, every reply kept (G-FRAME)
    census        every row's maker sums, every reply kept (G-CENSUS)
    recensus      the frame and the census again from the kept replies alone, byte for byte (DETERMINISM)
    score         the first look's reading; a second run writes the same bytes (DETERMINISM)
    pack          the Release's set: its assets, their bytes and SHA-256, its notes
    verify        G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE  TZ-74 section 9 (TZ-56a's code)

Its requests: gamma-api.polymarket.com and data-api.polymarket.com, anonymously, in probe, rehearse, frame and census
alone; api.github.com, github.com and its download hosts in verify, anonymously; git against origin. Two audit hooks -
TZ-56a's, installed when its file is loaded, and this file's - each refuse every open, listing, request and process TZ-74
section 2 does not give the running mode. It writes under /root/tz74-work/ and, in reclaim, new files in
/root/btc-forensics/ by exclusive create. Exit 0: every assert of the mode held. Exit 1: an assert failed, and its
message names it. Run it with /root/tz04a-env/venv/bin/python.

Written for CryptoTZ/TZ-74-pm0-maker.md. The TZ is the specification.
"""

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
    sys.stderr.write("tz74: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz74-pm0-maker.py"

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

MAP_REVISION = "2026-12-17-a"
MAP_ROWS = {"frozen": 94, "tracked": 2, "reported": 1}
NUMBER = "TZ-74-"
OWN_TZ = "CryptoTZ/TZ-74-pm0-maker.md"
VENUE = "polymarket"
DAY, US = k0.DAY, k0.US
P0 = 1796083200              # 2026-12-01 00:00:00 UTC, PM0's first day
LOOK = 1                     # this TZ's look of the three fixed in map section 7 item 256
LOOK_DAYS = (16, 31, 45)     # the days each look reads, all from P0: to 2026-12-16, 2026-12-31 and 2027-01-14
DAYS = tuple(P0 + i * DAY for i in range(LOOK_DAYS[LOOK - 1]))     # 2026-12-01 ... 2026-12-16
NOT_BEFORE = DAYS[-1] + DAY + 129600     # 2026-12-18 12:00:00 UTC: 36 h after the last day ends
CLOSED_BY = NOT_BEFORE       # a market of the set closed after this instant is late, not a row
EXCLUDED = ("crypto", "sports", "finance")      # a fee type beginning with one of these is outside the domain
PILOT_PREFIX = "polyv2"      # the Protocol V2 pilot's slugs, counted out by name as TZ-60 counted them
NAMED = ("kim-jong-un-visits-china-by-december-31-2026", "p-vs-bqp-proven-equal-by-end-of-2027",
         "will-bitcoin-dip-to-40k-in-december-2026",
         "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026")    # read: map section 5
HOLD_S = k0.HOLD_S           # 86,400: a member's window, [endDate - 86,400 s, endDate)
DELTA = k0.DELTA             # 1/100: NO EARN rejects a mean of at least a cent
ALPHA_LOOK = Fr(1, 1200)     # each answer at each look; three looks, 1/400 an answer over the sequence
# the one-sided critical t at 1/1200, its degrees of freedom the look's days less one: mpmath 1.4.1 at 50 digits,
# rounded up at the 20th significant digit, so that the tail at the literal is at most 1/1200 (TZ-74 section 4.6)
T_CRIT = {15: "3.8219733888635387812", 30: "3.4543552515852460325", 44: "3.3498947550697297469"}
MIN_MEMBERS = 10             # members a day: a day with fewer is BLOCKED, never dropped
ROWS_MAX = 40000             # the frame's rows at most, 2,500 a day: a larger frame is BLOCKED (TZ-74 section 6)
PROJECT_ROWS, CENSUS_MAX_S = 300, 10800    # census's fail-fast: its time projected after 300 rows, at most 3 h
REH_DAY = 1795824000         # 2026-11-28 00:00:00 UTC: the rehearsal's day, read already (TZ-60, map section 5)
REH_DAYS = (REH_DAY,)
REH_CLOSED_BY = REH_DAY + DAY + 129600      # 2026-11-30 12:00:00 UTC
REH_FIGURES = ("rows", "keys", "reasons", "pages", "requests", "census_reasons", "members", "digest", "weight",
               "day_mean")
CENSUS_REASONS = ("fee", "no_trade")

UA = "btc-5m-twap-tz74"
HEADERS = {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}
GAMMA, DATA = k0.GAMMA, k0.DATA
VENUE_HOSTS = ("gamma-api.polymarket.com", "data-api.polymarket.com")
GH_DOWNLOAD_HOSTS = ("github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com")
GH_HOSTS = ("api.github.com",) + GH_DOWNLOAD_HOSTS
REPO = k0.REPO
TAG = "tz-74-pm0-inputs"

WORK = "/root/tz74-work"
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
BRANCH = "tz-74-pm0-maker"
PEAK_BOUND = 65679360        # bytes: TZ-56a's bound, above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 157499106        # MemAvailable: TZ-56a's floor, 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 4361691000      # free bytes while writing: the host's 2,000,000,000 and a day of the consumer's drain
DISK_GATE = 5661691000       # free bytes at a mode's start: the floor and this run's bound, 1,300,000,000

FRAME, CENSUS = "frame-polymarket.jsonl", "census-polymarket.jsonl"
RAW_FRAME, RAW_CENSUS = "raw-frame-polymarket.jsonl.gz", "raw-census-polymarket.jsonl.gz"

# ---- TZ-56a's instrument pointed at this TZ: its paths, its identity, its floors ----------------------------------

for _name, _value in (("WORK", WORK), ("WT", WT), ("STATE", STATE), ("LEDGER", LEDGER), ("RUN", RUN),
                      ("REHEARSAL", REH), ("REDRAW", RECENSUS), ("RELEASE_DIR", RELEASE_DIR),
                      ("RELEASE_SET", RELEASE_SET), ("RELEASE_NOTES", RELEASE_NOTES), ("VERIFY_FILE", VERIFY_FILE),
                      ("BRANCH", BRANCH), ("TAG", TAG), ("UA", UA), ("HEADERS", HEADERS),
                      ("MAP_REVISION", MAP_REVISION), ("MAP_ROWS", MAP_ROWS), ("NUMBER", NUMBER),
                      ("OWN_TZ", OWN_TZ), ("ST_ROOT", WORK + "/selftest-k0"), ("DISK_FLOOR", DISK_FLOOR),
                      ("DISK_GATE", DISK_GATE)):
    setattr(k0, _name, _value)

# ---- this file's audit hook: TZ-74 section 2's reads, writes, requests and processes --------------------------------

MODE = [None]
REFUSED = []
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
    """None where TZ-74 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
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
floor_check = k0.floor_check


def git(*args, tree=None):
    return k0.git(*args, tree=tree or WT)


# ---- the frame's rule: TZ-56a's, the protocols TZ-60 admitted, the domain and the end instant (TZ-74 section 1) ------

K0_POLY_CLASS = k0.poly_class
K0_POLY_TRADE = k0.poly_trade
FRAME_REASONS = ("late", "version", "pilot", "named", "outside", "shape", "result", "close", "event", "domain")


def pilot(m):
    """Whether a listed market is the Protocol V2 pilot's: its own slug, its first event's or that event's first
    series' beginning with PILOT_PREFIX - TZ-60's test. Pure."""
    names = [m.get("slug")]
    ev = m.get("events") or []
    if ev and isinstance(ev[0], dict):
        names.append(ev[0].get("slug"))
        ser = ev[0].get("series") or []
        if ser and isinstance(ser[0], dict):
            names.append(ser[0].get("slug"))
    return any(isinstance(n, str) and n.startswith(PILOT_PREFIX) for n in names)


def in_domain(fee):
    """Whether a market's fee type is PM0's: none, or one beginning with neither crypto, sports nor finance. Pure."""
    assert fee is None or isinstance(fee, str), "a fee type %r" % (fee,)
    return fee is None or not fee.startswith(EXCLUDED)


def pm0_class(m, days, closed_by):
    """A listed market under PM0's frame: TZ-56a's poly_class, a document whose version is "v2" read by its every
    other test as "v1" and the V2 pilot counted out by name after `late` and `version` - TZ-60's rule - then a market
    map section 5 names read counted `named`, then a row outside the domain counted `domain`; a row kept carries its
    endDate's instant, `end_us`. Pure."""
    row, why = K0_POLY_CLASS(m, days, closed_by)
    if why == "version" and m.get("version") == "v2":
        row, why = K0_POLY_CLASS(dict(m, version="v1"), days, closed_by)
    if why not in ("late", "version") and pilot(m):
        return None, "pilot"
    if why not in ("late", "version") and m.get("slug") in NAMED:
        return None, "named"
    if row is None:
        return None, why
    if not in_domain(row["fee"]):
        return None, "domain"
    end = k0.us_of(m["endDate"])
    assert k0.day_of(end, days) == row["day"], "a row's end outside its day"
    return dict(row, end_us=end), None


# ---- the maker's side: the one counting rule this file adds (TZ-74 section 1) --------------------------------------

FLIP = {"BUY": "SELL", "SELL": "BUY"}


def maker_trade(x, cid, end_us, tokens):
    """(side is A, price, slow) where a taker's fill gave its maker the favourite inside [end - 86,400 s, end); else
    None. The maker acquires the side the taker did not, at that side's price: TZ-56a's poly_trade - its window,
    band, token and price checks - run on the fill with its taker's side turned over. The fill is not changed.
    Pure."""
    side = x.get("side")
    assert side in FLIP, "a fill's side %r" % (side,)
    return K0_POLY_TRADE(dict(x, side=FLIP[side]), cid, end_us, tokens)


@contextlib.contextmanager
def rule(name):
    """TZ-56a's code under one rule: `pm0` - its poly_class and poly_trade this file's, which its build_frame and
    poly_market call by name - or `k0`, TZ-56a's own. TZ-56a's own again after, whatever the exit."""
    assert name in ("pm0", "k0"), name
    k0.poly_class, k0.poly_trade = (pm0_class, maker_trade) if name == "pm0" else (K0_POLY_CLASS, K0_POLY_TRADE)
    try:
        yield
    finally:
        k0.poly_class, k0.poly_trade = K0_POLY_CLASS, K0_POLY_TRADE


# ---- the census: every row of the frame, its maker sums (TZ-74 section 1) -----------------------------------------


def census_line(r):
    """A census record's line of the label-free text census's digest hashes, in TZ-74 section 4.1's format. Pure."""
    a = r["agg"]
    return ("%d|%s|%s|%s|%d|%d|%d|%d|%s|%s|%s\n" % (
        r["day"], r["key"], r["id"], r["reason"] or "member", r["group_rows"], a["n"], a["na"], a["nb"], a["sa"],
        a["sb"], a["q"])).encode("utf-8")


def census(frame_path, src, out_path, clock=None, after=PROJECT_ROWS):
    """Every row of the frame in file order, each read by TZ-56a's poly_market under the maker's rule with its window
    ending at its endDate: one line a row - its day, key, id, its series-day's rows, its reason or none, its maker
    sums, pages and fills read - written as it is made; a first run writes the file, a later run must write the same
    bytes. A row's fee coefficient is the taker's and is not kept: the maker pays none. After `after` rows its time
    for all of them is projected and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    clock = clock or time.monotonic
    fx = k0.FrameIndex(frame_path)
    t0 = clock()
    try:
        empty = k0.agg_text(k0.agg_new())
        why, dig, n, members, per_day = collections.Counter(), hashlib.sha256(), 0, 0, collections.Counter()
        with rule("pm0"), open(out_path + ".tmp", "wb") as fd:
            for gi in range(len(fx)):
                day, key, start, count = fx.group(gi)
                for ri in range(start, start + count):
                    row = fx.row(ri)
                    assert (row["day"], row["key"]) == (day, key) and "end_us" in row, "a row outside its group"
                    reason, a, _kappa, pages, fetched, fee = k0.poly_market(dict(row, close_us=row["end_us"]), src,
                                                                           None)
                    assert reason in (None,) + CENSUS_REASONS, "a census reason %r" % (reason,)
                    rec = {"day": day, "key": key, "id": row["id"], "group_rows": count, "reason": reason,
                           "agg": k0.agg_text(a) if a["n"] else empty, "pages": pages, "fetched": fetched,
                           "fee": fee}
                    fd.write(k0.jline(rec))
                    dig.update(census_line(rec))
                    why[str(reason)] += 1
                    members += reason is None
                    per_day[day] += reason is None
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
                "digest": dig.hexdigest(), "sha256": sha, "per_day": {iso(d): per_day[d] for d in sorted(per_day)}}
    finally:
        fx.close()


def read_census(path):
    with open(path, "rb") as fh:
        return [json.loads(line) for line in fh]


# ---- the units and the reading (TZ-74 section 1 and 4.6) -----------------------------------------------------------


def day_units(frame_path, census_path, days):
    """Each day's unit from the census and the frame's labels: its members, its series-days with a member, the sum of
    its members' weights - each the inverse of its series-day's rows - and its mean money a share, sum(w y) / sum(w),
    y a member's TZ-56a money with no fee. Exact. Returns ({day: (members, groups, weight, mean)}, members' y and
    fee type, in census order)."""
    recs = []
    with open(census_path, "rb") as fh:     # a line at a time: the members alone are kept
        for line in fh:
            r = json.loads(line)
            if r["reason"] is None:
                recs.append({k: r[k] for k in ("day", "key", "id", "group_rows", "agg", "fee")})
    labels = k0.frame_labels(frame_path, {r["id"] for r in recs})
    acc = {d: [0, set(), Fr(0), Fr(0)] for d in days}
    ys = []
    for r in recs:
        assert r["day"] in acc, "a member outside the days"
        y = k0.money(k0.agg_of(r["agg"]), labels[r["id"]] == "A", Fr(0))
        w = Fr(1, r["group_rows"])
        a = acc[r["day"]]
        a[0] += 1
        a[1].add(r["key"])
        a[2] += w
        a[3] += w * y
        ys.append((y, r["fee"]))
    units = {}
    for d in days:
        n, g, w, wy = acc[d]
        units[d] = (n, len(g), w, (wy / w) if n else None)
    return units, ys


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


def t_text(m, s2, n, places=6):
    """A t for print, at `places` decimals, from an exact mean and variance: m sqrt(n / s^2). Every comparison is
    made exactly by look_reading. Pure."""
    if s2 == 0:
        return "inf" if m > 0 else "-inf" if m < 0 else "nan"
    c = k0.C60
    v = c.divide(k0.D(n * s2.denominator), k0.D(s2.numerator)).sqrt(c)
    t = c.multiply(k0.dec60(m), v)
    return format(t.quantize(k0.D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN, context=c), "f")


# ---- the rehearsal: a day read already, under this file's rules, against the reference (TZ-74 section 4.1) ---------


def phase(days, root, closed_by, live, label):
    """The frame and the census of `days` under `root`: the kept replies replayed and, where live, the network beside
    them. Returns their summaries."""
    os.makedirs(root, exist_ok=True)
    net = k0.Net() if live else None
    fpath, cpath = os.path.join(root, FRAME), os.path.join(root, CENSUS)
    t0 = time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(root, RAW_FRAME)), net)
    with rule("pm0"):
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
            "census_reasons": sm["reasons"], "members": sm["members"], "digest": sm["digest"],
            "frame_sha256": sha256_file(fpath), "census_sha256": sm["sha256"], "per_day": sm["per_day"]}


def mode_rehearse():
    """2026-11-28, read already: its frame and census under this file's rules, every reply kept, and its figures -
    the frame's rows, series-days, other markets by reason and pages, the census's requests, reasons, members and
    label-free SHA-256, and the day's unit - written with the kept-reply files' SHA-256 to rehearsal/instrument.json,
    which agree compares with the reference's."""
    floor_check()
    s = phase(REH_DAYS, REH, REH_CLOSED_BY, True, "rehearsal")
    units, _ys = day_units(os.path.join(REH, FRAME), os.path.join(REH, CENSUS), REH_DAYS)
    n, g, w, mean = units[REH_DAY]
    assert n > 0, "BLOCKED: the rehearsal's day has no member"
    doc = {"figures": {"rows": s["rows"], "keys": s["keys"], "reasons": s["reasons"], "pages": s["pages"],
                       "requests": s["requests"], "census_reasons": s["census_reasons"], "members": s["members"],
                       "digest": s["digest"], "weight": fr_text(w), "day_mean": fr_text(mean)},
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

PROBES = (("gamma keyset", None, ("markets",)),
          ("data trades", DATA + "/v2/trades?" + urllib.parse.urlencode(
              [("condition", "0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf"),
               ("taker_only", "true"), ("limit", 5)]), ("data", "pagination")))


def mode_probe():
    """G-PROBE: one live request per Polymarket endpoint the run reads, of the rehearsal's day, read already, through
    TZ-56a's Net.get with this TZ's headers, each asserted served and parsed."""
    floor_check()
    net, ok = k0.Net(), 0
    out("headers of every venue request: %s" % json.dumps(k0.HEADERS, sort_keys=True))
    for name, url, keys in PROBES:
        url = url or k0.listing_url(VENUE, REH_DAY, None)
        body = net.get(url)
        doc = k0.jloads(body)
        missing = [k for k in keys if k not in doc]
        out("%-14s GET %s -> 200, %d bytes, sha256 %s, keys %s%s" % (
            name, k0.redact(url), len(body), sha256_bytes(body), sorted(doc)[:8],
            " MISSING %s" % missing if missing else ""))
        ok += not missing
    out("retries %s" % dict(net.retries))
    assert ok == len(PROBES), "BLOCKED: G-PROBE %d of %d" % (ok, len(PROBES))
    out("G-PROBE PASS: %d of %d endpoints served and parsed" % (ok, len(PROBES)))


def clock_gate():
    now = time.time()
    assert now >= NOT_BEFORE, "BLOCKED: %s is before %s" % (utc(now), utc(NOT_BEFORE))
    out("now %s, at or after %s" % (utc(now), utc(NOT_BEFORE)))


def mode_frame():
    """G-FRAME: the frame over the look's days under this file's rule, every reply kept; resumes from its kept
    replies. Every day holds rows."""
    clock_gate()
    floor_check()
    st = load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    fpath = os.path.join(RUN, FRAME)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_FRAME)), net)
    t0 = time.monotonic()
    with rule("pm0"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, DAYS, src, fpath, CLOSED_BY)
    fx = k0.FrameIndex(fpath)
    fx.close()
    per_day = collections.Counter()
    for i in range(len(fx)):
        per_day[fx.days[i]] += fx.counts[i]
    out("polymarket frame: %d rows in %d series-days; others %s; %d pages, %d replayed, %d new, %.0f s; retries %s" % (
        rows, keys, reasons, pages, src.kept, src.live, time.monotonic() - t0, dict(net.retries)))
    out("polymarket rows by day: %s" % {iso(d): per_day[d] for d in DAYS})
    assert all(per_day[d] > 0 for d in DAYS), "BLOCKED: G-FRAME: a day with no row"
    assert rows <= ROWS_MAX, "BLOCKED: G-FRAME: %d rows, above %d" % (rows, ROWS_MAX)
    st["frame"] = {"rows": rows, "keys": keys, "reasons": reasons, "pages": pages, "sha256": sha256_file(fpath),
                   "at": utc(time.time())}
    save_state(st)
    out("G-FRAME PASS: every one of the %d days holds rows" % len(DAYS))


def mode_census():
    """G-CENSUS: every row's maker sums, every reply kept; resumes from its kept replies. Every day holds at least
    MIN_MEMBERS members."""
    clock_gate()
    floor_check()
    st = load_state()
    fpath = os.path.join(RUN, FRAME)
    assert sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW_CENSUS)), net)
    t0 = time.monotonic()
    sm = census(fpath, src, os.path.join(RUN, CENSUS))
    out("polymarket census: %d rows, %d members; %s; %d requests, %d replayed, %d new, %.0f s; retries %s" % (
        sm["rows"], sm["members"], sm["reasons"], src.i, src.kept, src.live, time.monotonic() - t0,
        dict(net.retries)))
    out("polymarket members by day: %s" % sm["per_day"])
    short = [d for d in DAYS if sm["per_day"].get(iso(d), 0) < MIN_MEMBERS]
    assert not short, "BLOCKED: G-CENSUS: days under %d members: %s" % (MIN_MEMBERS, [iso(d) for d in short])
    st["census"] = {"rows": sm["rows"], "members": sm["members"], "reasons": sm["reasons"], "sha256": sm["sha256"],
                    "digest": sm["digest"], "requests": src.i, "at": utc(time.time())}
    save_state(st)
    out("G-CENSUS PASS: %d rows read, every one of the %d days with at least %d members" % (sm["rows"], len(DAYS),
                                                                                         MIN_MEMBERS))


def mode_recensus():
    """DETERMINISM: the frame and the census built again from the kept replies alone, no request, each file byte for
    byte the one frame and census wrote."""
    st = load_state()
    os.makedirs(RECENSUS, exist_ok=True)
    fb, cb = os.path.join(RECENSUS, FRAME), os.path.join(RECENSUS, CENSUS)
    with rule("pm0"):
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
    rehearsal and the rebuild have passed, and this file's commit is on origin (TZ-74 section 2 item 8)."""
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


def score_doc(frame_path, census_path, days):
    """The look's document: each day's unit, the t over the day means against 0 and against DELTA, the critical t
    and the reading; barred, deciding nothing - the members' mean money unweighted, and by fee type of at least 30
    members."""
    units, ys = day_units(frame_path, census_path, days)
    short = [d for d in days if units[d][0] < MIN_MEMBERS]
    assert not short, "BLOCKED: days under %d members: %s" % (MIN_MEMBERS, [iso(d) for d in short])
    means = [units[d][3] for d in days]
    df = len(days) - 1
    reading, m, s2 = look_reading(means, T_CRIT[df])
    by_fee = collections.defaultdict(list)
    for y, fee in ys:
        by_fee[str(fee)].append(y)
    mean = lambda v: sum(v, Fr(0)) / len(v)
    return {"look": LOOK, "days": len(days), "df": df, "t_crit": T_CRIT[df], "alpha": fr_text(ALPHA_LOOK),
            "units": {iso(d): {"members": units[d][0], "series_days": units[d][1], "weight": fr_text(units[d][2]),
                               "mean": fr_text(units[d][3]), "mean_12": dec(units[d][3])} for d in days},
            "mean": fr_text(m), "mean_12": dec(m), "var": fr_text(s2), "var_12": dec(s2),
            "t_earn": t_text(m, s2, len(days)), "t_no_earn": t_text(m - DELTA, s2, len(days)),
            "days_positive": sum(1 for x in means if x > 0), "reading": reading,
            "barred": {"members": len(ys), "members_mean_12": dec(mean([y for y, _f in ys])),
                       "by_fee": {k: [len(v), dec(mean(v))] for k, v in sorted(by_fee.items()) if len(v) >= 30}}}


def mode_score():
    """PM0's first look: the day units, the two t's against the critical t and the reading, and the barred figures;
    written once, a second run asserting the same bytes."""
    st = load_state()
    label_gate(st)
    doc = score_doc(os.path.join(RUN, FRAME), os.path.join(RUN, CENSUS), DAYS)
    for d, u in doc["units"].items():
        out("day %s: %d members in %d series-days, weight %s, mean money a share %s" % (
            d, u["members"], u["series_days"], dec(fr_of(u["weight"]), 6), u["mean_12"]))
    out("over %d days: mean of the day means %s a share, variance %s; t against 0 %s, against %s %s; critical t %s at "
        "%s, %d degrees of freedom; days above 0: %d" % (
            doc["days"], doc["mean_12"], doc["var_12"], doc["t_earn"], dec(DELTA, 2), doc["t_no_earn"],
            doc["t_crit"], doc["alpha"], doc["df"], doc["days_positive"]))
    out("barred: %s" % json.dumps(doc["barred"], sort_keys=True))
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("PM0, look %d of 3, the maker's side of the favourite on Polymarket by days: %s" % (LOOK, doc["reading"]))


def release_plan():
    """(asset name, source path, how): the frame and the census gzipped, every kept reply - the look's and the
    rehearsal's - and the score as they are, and the rehearsal's two figure files. Pure."""
    return [("tz74-frame-polymarket.jsonl.gz", os.path.join(RUN, FRAME), "gzip"),
            ("tz74-census-polymarket.jsonl.gz", os.path.join(RUN, CENSUS), "gzip"),
            ("tz74-raw-frame-polymarket.jsonl.gz", os.path.join(RUN, RAW_FRAME), "link"),
            ("tz74-raw-census-polymarket.jsonl.gz", os.path.join(RUN, RAW_CENSUS), "link"),
            ("tz74-rehearsal-raw-frame-polymarket.jsonl.gz", os.path.join(REH, RAW_FRAME), "link"),
            ("tz74-rehearsal-raw-census-polymarket.jsonl.gz", os.path.join(REH, RAW_CENSUS), "link"),
            ("tz74-rehearsal-instrument.json", INSTRUMENT_FIGURES, "link"),
            ("tz74-rehearsal-reference.json", REFERENCE_FIGURES, "link"),
            ("tz74-score.json", os.path.join(RUN, "score.json"), "link")]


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
    notes = ("TZ-74 PM0, look 1 of 3: the maker's side of the favourite on Polymarket, by days - the frame of the "
             "markets ending 2026-12-01 to 2026-12-16 outside crypto, sports and finance, the census of their maker "
             "sums and every venue reply they rest on, the score, and the rehearsal of 2026-11-28 with both its "
             "figure files. Instrument research/tz74-pm0-maker.py at %s, over research/tz56-k0-favourite.py. Every "
             "reply is one gzip member of one JSON line: url, bytes, sha256, body.\n" % commit)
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
S0 = k0.S0                   # 2026-10-28 00:00:00 UTC: the synthetic world's first day; two days


def _pm(cid, end, closed, prices, tokens, key, fee, version="v1", slug=None, exponent=1):
    return {"conditionId": cid, "endDate": iso(end), "closedTime": closed, "version": version, "slug": slug or "m",
            "outcomePrices": json.dumps(prices), "clobTokenIds": json.dumps(tokens),
            "outcomes": json.dumps(["Yes", "No"]), "events": [{"slug": "ev-" + key, "series": [{"slug": key}]}],
            "feesEnabled": True, "feeSchedule": {"exponent": exponent, "rate": 0.05, "takerOnly": True},
            "feeType": fee}


def _pt(cid, tok, oi, side, price, ts):
    return {"condition_id": cid, "token_id": tok, "outcome_index": oi, "side": side, "price": float(price),
            "timestamp": ts, "outcome": "x", "size": 10.0}


def synthetic_world():
    """PM0's synthetic replies over two days: every reason of the frame and the census met at least once."""
    P = {}
    b = lambda o: json.dumps(o).encode("utf-8")
    p_list = lambda d, cur: k0.listing_url(VENUE, d, cur)
    c = lambda i: "0x" + ("%064x" % i)
    e1, e2 = S0 + 50000, S0 + DAY + 40000
    P[p_list(S0, None)] = b({"markets": [
        _pm(c(1), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["11", "12"], "wx", "weather_fees"),
        _pm(c(2), e1, "2026-10-28 14:00:00+00", ["0", "1"], ["13", "14"], "wx", "weather_fees", version="v2"),
        _pm(c(3), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["15", "16"], "cr", "crypto_fees_v2"),
        _pm(c(4), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["17", "18"], "sp", "sports_fees_v3"),
        _pm(c(5), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["19", "20"], "fi", "finance_prices_fees"),
        _pm(c(6), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["21", "22"], "polyv2-soak", "weather_fees",
            version="v2"),
        _pm(c(7), e1, "2026-10-28 14:00:00+00", ["0.5", "0.5"], ["23", "24"], "wx", "weather_fees"),
        _pm(c(8), e1, "2026-11-05 00:00:00+00", ["1", "0"], ["25", "26"], "wx", "weather_fees"),
        _pm(c(9), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["27", "28"], "cu", None),
        _pm(c(10), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["29", "30"], "cu", "culture_fees", version="v3")],
        "next_cursor": "q2"})
    P[p_list(S0, "q2")] = b({"markets": [
        _pm(c(11), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["31", "32"], "cu", "culture_fees", exponent=2),
        _pm(c(1), e1, "2026-10-28 14:00:00+00", ["1", "0"], ["11", "12"], "wx", "weather_fees"),
        _pm(c(12), S0 - 1800, "2026-10-27 23:40:00+00", ["1", "0"], ["33", "34"], "wx", "weather_fees")]})
    P[p_list(S0 + DAY, None)] = b({"markets": [
        _pm(c(13), e2, "2026-10-29 12:00:00+00", ["0", "1"], ["35", "36"], "po", "politics_fees")]})
    t = lambda cid, cur: DATA + "/v2/trades?condition=%s&taker_only=true&limit=1000%s" % (
        cid, "&cursor=" + cur if cur else "")
    # c(1), A won: a taker buying B at 0.12 gives its maker A at 0.88; a taker selling A at 0.90 gives its maker A at
    # 0.90; a taker buying A at 0.90 gives its maker B at 0.10, out of the band; one fill after the end, one before
    # the window
    P[t(c(1), None)] = b({"data": [_pt(c(1), "11", 0, "BUY", "0.10", e1 + 100),
                                   _pt(c(1), "12", 1, "BUY", "0.12", e1 - 100),
                                   _pt(c(1), "11", 0, "SELL", "0.90", e1 - 200),
                                   _pt(c(1), "11", 0, "BUY", "0.90", e1 - 300)], "pagination": {"next_cursor": "r2"}})
    P[t(c(1), "r2")] = b({"data": [_pt(c(1), "12", 1, "BUY", "0.20", e1 - DAY),
                                   _pt(c(1), "12", 1, "BUY", "0.15", e1 - DAY - 1)], "pagination": {"next_cursor": "r3"}})
    # c(2), a v2 document, B won: a taker buying A at 0.05 gives its maker B at 0.95, out of the band; a taker selling
    # B at 0.85 gives its maker B at 0.85
    P[t(c(2), None)] = b({"data": [_pt(c(2), "13", 0, "BUY", "0.05", e1 - 10),
                                   _pt(c(2), "14", 1, "SELL", "0.85", e1 - 20)], "pagination": {"next_cursor": None}})
    # c(9), no fee type, A won: no fill in the band - no_trade
    P[t(c(9), None)] = b({"data": [_pt(c(9), "27", 0, "BUY", "0.50", e1 - 30)], "pagination": {"next_cursor": None}})
    # c(13), B won: a taker buying A at 0.18 gives its maker B at 0.82
    P[t(c(13), None)] = b({"data": [_pt(c(13), "35", 0, "BUY", "0.18", e2 - 3600)], "pagination": {"next_cursor": ""}})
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
    # TZ-56a's own checks, under this file's work tree and TZ-56a's own rules: its pass line read from its print
    said, k0_out = [], k0.out
    k0.out = lambda msg: (said.append(msg), k0_out(msg))
    try:
        with rule("k0"):
            k0.mode_selftest()
    finally:
        k0.out = k0_out
    ok(said[-1:] == ["SELFTEST PASS: 67 of 67 checks"] and not os.path.exists(k0.ST_ROOT) and
       k0.poly_class is K0_POLY_CLASS and k0.poly_trade is K0_POLY_TRADE,
       "TZ-56a's 67 checks on this host, under its own rules, its tree removed")
    # the file this one loads, and where it points it
    with open(os.path.join(HERE, K0_NAME), "rb") as fh:
        ok(hashlib.sha256(fh.read()).hexdigest() == K0_SHA256 ==
           "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db", "TZ-56a's file by its SHA-256")
    ok((k0.WORK, k0.WT, k0.STATE, k0.RUN, k0.REHEARSAL, k0.REDRAW, k0.RELEASE_SET, k0.VERIFY_FILE, k0.TAG, k0.BRANCH)
       == (WORK, WT, STATE, RUN, REH, RECENSUS, RELEASE_SET, VERIFY_FILE, TAG, BRANCH), "TZ-56a's paths are this TZ's")
    ok(k0.HEADERS == HEADERS and k0.HEADERS["User-Agent"] == "btc-5m-twap-tz74" and k0.UA == UA, "the headers")
    ok((k0.MAP_REVISION, k0.MAP_ROWS, k0.NUMBER, k0.OWN_TZ) == (MAP_REVISION, MAP_ROWS, NUMBER, OWN_TZ) and
       sum(MAP_ROWS.values()) == 97, "the map and the number")
    ok(k0.MEM_FLOOR == MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and k0.PEAK_BOUND == PEAK_BOUND and
       k0.DISK_FLOOR == DISK_FLOOR == 2000000000 + 2361691000 and k0.DISK_GATE == DISK_GATE == 5661691000 and
       DISK_GATE - DISK_FLOOR == 1300000000, "the floors: the host's and a day of the consumer's, and the bound")
    # the instants, the days, the looks
    e = lambda *a: int(datetime.datetime(*a, tzinfo=datetime.timezone.utc).timestamp())
    ok(P0 == e(2026, 12, 1) and DAYS == tuple(e(2026, 12, 1 + i) for i in range(16)) and LOOK == 1 and
       NOT_BEFORE == e(2026, 12, 18, 12) == CLOSED_BY, "the first look's days and its instant")
    ok(tuple(P0 + (n - 1) * DAY for n in LOOK_DAYS) == (e(2026, 12, 16), e(2026, 12, 31), e(2027, 1, 14)) and
       REH_DAY == e(2026, 11, 28) and REH_CLOSED_BY == e(2026, 11, 30, 12) and REH_DAY + DAY < P0,
       "the three looks' last days; the rehearsal's day, before the first")
    ok(sorted(T_CRIT) == [n - 1 for n in LOOK_DAYS] and ALPHA_LOOK * 3 == Fr(1, 400) and DELTA == Fr(1, 100) and
       all(Fr(T_CRIT[a]) > Fr(T_CRIT[b]) for a, b in ((15, 30), (30, 44))),
       "the critical t's: one a look, falling as the days grow; three looks at 1/1200, 1/400 an answer")
    # the policy: this file's, and TZ-56a's under this file's modes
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
       policy("frame", "open", ("/root/tz60-work/x", "w", 0)) is not None and
       policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", 0)) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "wb", 0)) is not None and
       policy("frame", "open", (PRIMARY + "/SYSTEM-MAP.md", "r", 0)) is None, "opens by mode")
    ok(policy("frame", "subprocess.Popen", ("git", ["git"])) is None and
       policy("frame", "subprocess.Popen", ("gh", ["gh"])) is not None, "processes")
    ok(sorted(K0_MODE) == sorted(["fingerprint", "number", "selftest", "still", "scratch", "probe", "rehearse",
                                  "agree", "frame", "census", "recensus", "score", "pack", "verify", "reclaim"]) and
       all(k0.policy(K0_MODE[m], "urllib.Request", ("https://" + h + "/x",), WORK) is None
           for m, hosts in NET.items() for h in hosts), "TZ-56a's policy gives each mode its requests")
    ok(k0.policy(K0_MODE["recensus"], "urllib.Request", (DATA + "/x",), WORK) is not None and
       k0.policy(K0_MODE["score"], "urllib.Request", (GAMMA + "/x",), WORK) is not None and
       k0.policy(K0_MODE["agree"], "urllib.Request", (GAMMA + "/x",), WORK) is not None,
       "TZ-56a's policy refuses the rest")
    # the frame's rule on literal documents
    d0 = (S0, S0 + DAY)
    cid = "0x" + "a" * 64
    doc = lambda **kw: k0.jloads(json.dumps(dict(_pm(cid, S0 + 50000, "2026-10-28 14:00:00+00", ["1", "0"],
                                                     ["1", "2"], "wx", "weather_fees"), **kw)).encode("utf-8"))
    row, why = pm0_class(doc(), d0, S0 + 4 * DAY)
    ok(why is None and row["end_us"] == (S0 + 50000) * US and row["day"] == S0 and row["key"] == "series:wx" and
       row["label"] == "A" and row["kappa"] == "1/20" and row["fee"] == "weather_fees" and
       row["close_us"] == k0.us_of("2026-10-28 14:00:00+00"), "a row in the domain, its end instant kept")
    ok(pm0_class(doc(version="v2"), d0, S0 + 4 * DAY) == (row, None) and
       pm0_class(doc(version="v3"), d0, S0 + 4 * DAY) == (None, "version"), "a v2 document read as v1; v3 not")
    ok([pm0_class(doc(feeType=f), d0, S0 + 4 * DAY)[1] for f in ("crypto_fees_v2", "crypto_btc_5m_15m_fees",
                                                                  "sports_fees_v3", "finance_prices_fees")] ==
       ["domain"] * 4 and pm0_class(doc(feeType=None), d0, S0 + 4 * DAY)[1] is None and
       pm0_class(doc(feeType="culture_fees"), d0, S0 + 4 * DAY)[1] is None and
       pm0_class(doc(feeType="economics_fees"), d0, S0 + 4 * DAY)[1] is None, "the domain by fee type")
    ok(pm0_class(doc(slug=NAMED[3]), d0, S0 + 4 * DAY) == (None, "named") and
       pm0_class(doc(slug=NAMED[3], version="v3"), d0, S0 + 4 * DAY) == (None, "version") and
       pm0_class(doc(slug=NAMED[0], feeType="sports_fees_v3"), d0, S0 + 4 * DAY) == (None, "named") and
       len(NAMED) == 4, "the markets map section 5 names read, counted out after late and version")
    ok(pm0_class(doc(slug="polyv2-x"), d0, S0 + 4 * DAY) == (None, "pilot") and
       pm0_class(doc(slug="polyv2-x", closedTime="2026-11-05 00:00:00+00"), d0, S0 + 4 * DAY) == (None, "late") and
       pm0_class(doc(outcomePrices=json.dumps(["0.5", "0.5"])), d0, S0 + 4 * DAY) == (None, "result") and
       pm0_class(doc(endDate=iso(S0 - 10)), d0, S0 + 4 * DAY) == (None, "outside") and
       pm0_class(doc(feeType="crypto_fees_v2", outcomePrices=json.dumps(["0.5", "0.5"])), d0, S0 + 4 * DAY) ==
       (None, "result"), "the pilot after late; TZ-56a's reasons before the domain")
    ok(in_domain(None) and in_domain("weather_fees") and not in_domain("sports_fees_nfl_cfb_oct26") and
       not in_domain("crypto") and in_domain("zero_fees"), "in_domain by prefix")
    # the maker's side: the taker's turned over, at the other side's price, through TZ-56a's own checks
    end = (S0 + 50000) * US
    f = lambda oi, side, price, at: k0.jloads(json.dumps(_pt(cid, ("1", "2")[oi], oi, side, price,
                                                              (end // US) - at)).encode("utf-8"))
    ok(maker_trade(f(1, "BUY", "0.12", 100), cid, end, ["1", "2"]) == (True, Fr(22, 25), False) and
       maker_trade(f(0, "SELL", "0.90", 100), cid, end, ["1", "2"]) == (True, Fr(9, 10), False) and
       maker_trade(f(0, "BUY", "0.15", 400), cid, end, ["1", "2"]) == (False, Fr(17, 20), True) and
       maker_trade(f(1, "SELL", "0.80", 100), cid, end, ["1", "2"]) == (False, Fr(4, 5), False),
       "the maker's favourite on both sides, by a buy and a sell")
    ok(maker_trade(f(0, "BUY", "0.90", 100), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.05", 100), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.0501", 100), cid, end, ["1", "2"]) == (False, Fr(9499, 10000), False) and
       maker_trade(f(0, "BUY", "0.2001", 100), cid, end, ["1", "2"]) is None, "the maker's band, 0.95 out")
    ok(maker_trade(f(0, "BUY", "0.10", 0), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.10", -1), cid, end, ["1", "2"]) is None and
       maker_trade(f(0, "BUY", "0.10", DAY), cid, end, ["1", "2"]) == (False, Fr(9, 10), True) and
       maker_trade(f(0, "BUY", "0.10", DAY + 1), cid, end, ["1", "2"]) is None, "the window ends at the end")
    one = f(1, "BUY", "0.12", 100)
    ok(maker_trade(one, cid, end, ["1", "2"]) is not None and one["side"] == "BUY" and
       K0_POLY_TRADE(one, cid, end, ["1", "2"]) is None, "the fill unchanged; the taker's rule does not count it")
    try:
        maker_trade(dict(one, side="HOLD"), cid, end, ["1", "2"])
        ok(False, "a side that is neither")
    except AssertionError:
        ok(True, "a side that is neither refused")
    with rule("pm0"):
        inside = (k0.poly_class is pm0_class and k0.poly_trade is maker_trade)
    try:
        with rule("pm0"):
            raise KeyError("x")
    except KeyError:
        pass
    ok(inside and k0.poly_class is K0_POLY_CLASS and k0.poly_trade is K0_POLY_TRADE, "the rule's switch, restored")
    # the frame and the census on the synthetic world; the units and the reading
    k0.MODE[0] = "selftest"
    world = synthetic_world()
    root = os.path.join(ST_ROOT, "world")
    fake = k0.FakeNet(world)
    with rule("pm0"):
        rows, keys, reasons, pages = k0.build_frame(VENUE, d0, k0.Source(k0.Sink(os.path.join(root + "-rf.gz")),
                                                                         fake), root + "-frame.jsonl", S0 + 4 * DAY)
    ok((rows, keys, pages) == (5, 3, 3) and reasons == {"domain": 3, "late": 1, "outside": 1, "pilot": 1,
                                                        "result": 1, "version": 1},
       "the world's frame: five rows in three series-days, every other market by reason")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    recs = read_census(root + "-census.jsonl")
    cid_of = lambda i: "0x" + ("%064x" % i)
    got = [(r["day"], r["key"], r["id"], r["group_rows"], r["reason"], r["agg"]["n"], r["agg"]["na"], r["agg"]["nb"],
            r["agg"]["sa"], r["agg"]["sb"]) for r in recs]
    ok(got == [(S0, "series:cu", cid_of(9), 2, "no_trade", 0, 0, 0, "0/1", "0/1"),
               (S0, "series:cu", cid_of(11), 2, "fee", 0, 0, 0, "0/1", "0/1"),
               (S0, "series:wx", cid_of(1), 2, None, 3, 3, 0, "129/50", "0/1"),
               (S0, "series:wx", cid_of(2), 2, None, 1, 0, 1, "0/1", "17/20"),
               (S0 + DAY, "series:po", cid_of(13), 1, None, 1, 0, 1, "0/1", "41/50")],
       "the census, row by row: the maker's acquisitions in the window and the band, a fee schedule TZ-56a reads "
       "not as the venue's counted fee, a market with no such fill no_trade")
    ok((sm["rows"], sm["keys"], sm["members"], sm["reasons"]) == (5, 3, 3, {"None": 3, "fee": 1, "no_trade": 1}) and
       sm["per_day"] == {iso(S0): 2, iso(S0 + DAY): 1} and recs[2]["pages"] == 2 and recs[2]["fetched"] == 6 and
       recs[2]["agg"]["q"] == "889/2500", "the census's summary; c(1) read over two pages, its third not asked")
    ok(len(fake.asked) == 8 and len(set(fake.asked)) == 8 and
       sum(1 for u in fake.asked if u.startswith(DATA)) == 5, "eight requests, each once: three listings, five fills")
    ok(sm["digest"] == hashlib.sha256(b"".join(census_line(r) for r in recs)).hexdigest(), "the census's digest")
    tick = iter(range(0, 10 ** 9, 4320))
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                   clock=lambda: next(tick), after=2)
    tick = iter(range(0, 10 ** 9, 4321))
    try:
        census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census2.jsonl",
               clock=lambda: next(tick), after=2)
        ok(False, "a census projected past its bound")
    except AssertionError as exc:
        ok("projected at" in str(exc) and again["digest"] == sm["digest"] and ROWS_MAX == 2500 * 16 and
           (PROJECT_ROWS, CENSUS_MAX_S) == (300, 10800), "the fail-fast: 10,800 s for five rows from two passes, "
           "10,802.5 s refused; the same bytes replayed from the kept replies")
    # c(1), A won: the maker's A at 0.88, 0.90 and 0.80; c(2), B won: B at 0.85; c(13), B won: B at 0.82
    units, ys = day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    y1, y2, y13 = (Fr(3) - Fr(129, 50)) / 3, Fr(1) - Fr(17, 20), Fr(1) - Fr(41, 50)
    ok(units[S0] == (2, 1, Fr(1), y1 / 2 + y2 / 2) and units[S0 + DAY] == (1, 1, Fr(1), y13) and
       y1 == Fr(7, 50) and [y for y, _f in ys] == [y1, y2, y13] and [f for _y, f in ys] ==
       ["weather_fees", "weather_fees", "politics_fees"], "the units: series-day weights, exact means")
    labels_seen = []
    k0_labels = k0.frame_labels
    k0.frame_labels = lambda path, ids: (labels_seen.append(set(ids)), k0_labels(path, ids))[1]
    try:
        day_units(root + "-frame.jsonl", root + "-census.jsonl", d0)
    finally:
        k0.frame_labels = k0_labels
    ok(labels_seen == [{cid_of(1), cid_of(2), cid_of(13)}], "labels read for the members alone, once")
    ok(look_reading([Fr(3, 100), Fr(3, 100)], "3.8")[0] == "EARN" and
       look_reading([Fr(-3, 100), Fr(-3, 100)], "3.8")[0] == "NO EARN" and
       look_reading([Fr(1, 100), Fr(3, 100)], "3.8")[0] == "UNDECIDABLE", "the reading's three answers")
    ok(look_reading([Fr(0), Fr(2, 1000)], "2")[0] == "NO EARN" and
       look_reading([Fr(0), Fr(2, 1000)], "2", Fr(0))[0] == "UNDECIDABLE",
       "NO EARN rejects a mean of a cent or more, not of 0: a mean above 0 below a cent")
    # at the boundary: m^2 N = c^2 s^2 exactly - EARN at it, UNDECIDABLE a hair below
    ok(look_reading([Fr(0), Fr(2)], "1")[0] == "EARN" and look_reading([Fr(0), Fr(2)], "1.0000001")[0] ==
       "UNDECIDABLE" and look_reading([Fr(2), Fr(-2)], "0.1")[0] == "UNDECIDABLE", "the boundary, exact")
    m = [Fr(3, 100) + Fr(k, 1000) for k in range(16)]
    r, mm, s2 = look_reading(m, T_CRIT[15])
    ok(r == "EARN" and mm == Fr(3, 80) and s2 == Fr(340, 15 * 10 ** 6) and t_text(mm, s2, 16) == "31.506302" and
       t_text(Fr(0), Fr(0), 16) == "nan" and t_text(-mm, s2, 16) == "-31.506302",
       "a look of 16 days, its t at six decimals")
    ok(all(abs(t_tail(float(Fr(T_CRIT[nu])), nu) * 1200 - 1) < 1e-9 for nu in T_CRIT) and
       abs(t_tail(2.131449545559323, 15) - 0.025) < 1e-12, "each critical t's tail is 1/1200 by this file's t_tail")
    ok(census_line({"day": 1, "key": "k", "id": "i", "reason": None, "group_rows": 3,
                    "agg": {"n": 3, "na": 2, "nb": 1, "sa": "17/10", "sb": "4/5", "q": "13/50"}}) ==
       b"1|k|i|member|3|3|2|1|17/10|4/5|13/50\n" and
       census_line({"day": 1, "key": "k", "id": "i", "reason": "no_trade", "group_rows": 3,
                    "agg": {"n": 0, "na": 0, "nb": 0, "sa": "0/1", "sb": "0/1", "q": "0/1"}}) ==
       b"1|k|i|no_trade|3|0|0|0|0/1|0/1|0/1\n", "the census digest's line, field by field")
    ok(agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}})[0] == len(REH_FIGURES) and
       agreement({"files": {"a": "1"}, "figures": {k: 1 for k in REH_FIGURES}},
                 {"files": {"a": "1"}, "figures": dict({k: 1 for k in REH_FIGURES}, digest=2)})[0] ==
       len(REH_FIGURES) - 1, "the agreement finds a figure apart")
    plan = release_plan()
    ok(len(plan) == 9 and len({p[0] for p in plan}) == 9 and all(p[0].startswith("tz74-") for p in plan) and
       all(k0._under(p[1], WORK) for p in plan), "the Release's nine assets")
    ok(k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoTZ/TZ-74-other.md"], OWN_TZ)[0] and
       not k0.number_reading(["CryptoTZ/TZ-74-pm0-maker.md", "CryptoReports/TZ-74-x-report.md"], OWN_TZ)[0],
       "the number")
    ok(len(REH_FIGURES) == 10 and len(PROBES) == 2 and FRAME_REASONS[:4] == ("late", "version", "pilot", "named")
       and FRAME_REASONS[-1] == "domain", "the rehearsal's figures, the probes and the reasons")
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
    assert mode in K0_MODE, "unknown mode %r" % (argv,)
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
        sys.stderr.write("tz74: %s\n" % exc)
        sys.exit(1)
```

## Appendix B — `tz74-reference.py`, the Architect's reference, byte for byte

```python file=tz74-reference.py
#!/usr/bin/env python3
"""TZ-74 Appendix B - the Architect's reference for G-REHEARSAL. It reads the rehearsal's kept replies - the listing of
2026-11-28 and the census's fills - and computes PM0's figures of that day from them alone, written apart from the
instrument and from TZ-56a's file, sharing no code with either: the frame's rows, series-days, other markets by reason
and pages; the census's requests, reasons, members and label-free SHA-256; the members' weight and the day's mean
money a share. It writes REH/reference.json, the same keys as the instrument's figures and the kept-reply files'
SHA-256. Standard library alone; no request, no process; it writes that one file and nothing else.

    tz74-reference.py REH      REH the rehearsal's directory, /root/tz74-work/rehearsal

Written for CryptoTZ/TZ-74-pm0-maker.md, its section 4.1. The TZ is the specification.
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
MARGIN = 3600
HOLD = 86400
LO, HI = Fraction(4, 5), Fraction(19, 20)
OUT_PREFIXES = ("crypto", "sports", "finance")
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


def classify(m):
    """(row, None) or (None, reason): late, version, pilot, named, outside, shape, result, close, event, domain -
    the first that holds."""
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
    return {"day": DAY0, "key": key, "id": m["conditionId"], "end": micros(end), "a_won": prices[0] == "1",
            "tokens": [str(tokens[0]), str(tokens[1])], "rate": fee_rate(m)}, None


def ftext(x):
    return "%d/%d" % (x.numerator, x.denominator)


def main(argv):
    assert len(argv) == 1, "usage: tz74-reference.py REH"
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
    # the census: each reply's fills, read one reply at a time into the sums of the row whose condition it names; the
    # rows asked, in the frame's order, those with a fee rate
    want = [r for r in rows if r["rate"] is not None]
    sums, order, last, requests = {}, [], {}, 0
    for url, doc in kept(os.path.join(reh, FILES[2])):
        requests += 1
        assert url.startswith(TRADES), url
        qs = dict(kv.split("=", 1) for kv in url[len(TRADES):].split("&"))
        assert qs["taker_only"] == "true" and qs["limit"] == "1000", url
        cid = qs["condition"]
        if not order or order[-1] != cid:
            assert cid not in sums and len(order) < len(want) and want[len(order)]["id"] == cid, \
                "the requests are not the rows' in order at %s" % cid
            order.append(cid)
            sums[cid] = [0, 0, 0, Fraction(0), Fraction(0), Fraction(0)]
        r = want[len(order) - 1]
        acc = sums[cid]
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
            if x["side"] == "BUY":
                maker_a, mp = x["outcome_index"] == 1, 1 - pr
            else:
                assert x["side"] == "SELL", x["side"]
                maker_a, mp = x["outcome_index"] == 0, pr
            if not (LO <= mp < HI):
                continue
            acc[0] += 1
            if maker_a:
                acc[1], acc[3] = acc[1] + 1, acc[3] + mp
            else:
                acc[2], acc[4] = acc[2] + 1, acc[4] + mp
            acc[5] += mp * (1 - mp)
    assert order == [r["id"] for r in want], "the rows with a fee rate are not each asked"
    digest, census = hashlib.sha256(), {"None": 0, "fee": 0, "no_trade": 0}
    weight, weighted = Fraction(0), Fraction(0)
    for r in rows:
        n, na, nb, sa, sb, q = sums.get(r["id"], (0, 0, 0, Fraction(0), Fraction(0), Fraction(0)))
        reason = "fee" if r["rate"] is None else (None if n else "no_trade")
        census[str(reason)] += 1
        g = group[(r["day"], r["key"])]
        digest.update(("%d|%s|%s|%s|%d|%d|%d|%d|%s|%s|%s\n" % (
            r["day"], r["key"], r["id"], reason or "member", g, n, na, nb, ftext(sa), ftext(sb), ftext(q))).encode())
        if reason is None:
            y = (Fraction(na if r["a_won"] else nb) - sa - sb) / n
            weight += Fraction(1, g)
            weighted += Fraction(1, g) * y
    assert census["None"] > 0, "no member"
    figures = {"rows": len(rows), "keys": len(group), "reasons": dict(sorted(reasons.items())), "pages": pages,
               "requests": requests, "census_reasons": {k: v for k, v in sorted(census.items()) if v},
               "members": census["None"], "digest": digest.hexdigest(), "weight": ftext(weight),
               "day_mean": ftext(weighted / weight)}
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
