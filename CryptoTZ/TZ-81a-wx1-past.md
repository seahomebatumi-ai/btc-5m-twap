# TZ-81a — TZ-81's gate, its reports from archives that serve the host: WX1's rule on past days no one has read — did the prices other traders paid on Polymarket's lowest-temperature markets stand ten cents or more under the frozen model's odds and earn, by days, held to settlement? — no money, no key, no order

**Canonical filename:** `TZ-81a-wx1-past.md`. The committed file takes this name and no other.

**Corrects TZ-81** (CANON hard rule 4), BLOCKED on 2026-12-22 in `read`, before any reading: the archive of the
airports' reports its probe had chosen, Ogimet's, refused the host after some thirty requests with the status `501`,
which TZ-56a's `Net.get` does not wait out, and no other archive could take its place once a past day was asked. That is
the Architect's design, not the host's or the Executor's fault. **The days, the rule, the units, the reading and the
decisions stay TZ-81's, word for word, and may be judged now because no one has computed a score of them:** its run
listed the first period's events and kept `197` replies, uninterpreted, and printed no price, fill, report or answer of
a past day (its report; map §7 item 278). **What changes is the reports' way alone** (§3.3, `Net`, `gather`): a station
at a time, Iowa State's archive, then Ogimet's; and a refusal of any status is waited out.

**Written 2026-12-22.**

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
Reads of four public sites, a gate's arithmetic and the first read of answers no one has read.

**Required System Map revision:** `2026-12-22-c`, which ships with this TZ in one upload.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0 and its table; §3, the code
table's rows of `research/tz56-k0-favourite.py`, `research/wx1-paper.py` and `research/wx1-model.txt`; §5's "What has
been read", its rows of Polymarket's markets outside the reward book and of the stations' reports; §6, its rows `host`,
`host identity, for TZ host gates`, `the capture host's memory, read by TZ-74, 2026-12-18`, `language`, `git remote`,
`egress`, `venue edge — the User-Agent`, `disk`, `disk floors and caps, as each code reads them`, `public fills — Data
API v2`, `the stations' readings and the weather markets' books`, `the reports' archives and the past lowest-temperature
events`, `memory`, `sandbox limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit —
destructive actions` and `harness — background output`; §7 items 77, 82, 84, 91, 95, 96, 118, 119, 124, 132, 137, 138,
144, 150, 167, 174, 228, 254, 261, 270 and 273 to 279; §9, the row O4.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. Its paper run,
`wx1-paper.service`, is neither read nor touched.

**Written authorization (contract §10).** Public pages alone, no credential and no order among them:
`gamma-api.polymarket.com`, its events; `data-api.polymarket.com`, their fills; `mesonet.agron.iastate.edu` and
`www.ogimet.com`, archives of the airports' weather reports. Beside them `git` and `gh` for the branch, its
pull request and the Release, and GitHub's public pages for the Release's proof. Nothing else.

**Money: none. When:** at any hour — every day of the set is past. About an hour and a quarter of wall clock, forty
minutes of it one background command. **No step is the Boss's** between his `EXECUTE` and the report.

**What this TZ is.** Map §9 O4's next step and the CANON's WX0, decided in map §7 item 274 (10) before any of its days
was read. On days read already, a model of the resolving station's public reports beat the prices traders paid on
Polymarket's lowest-temperature markets by thirteen to fifteen cents a share, and the paper run that asks the same of
the days ahead, WX1 (TZ-80), needs weeks. **The same bytes of the model and the same rule are judged here in one run on
`140` past dates no one has read, on others' fills, once, by days, at `1/400`.** A reading that says the rule never
earned stops the paper run early; one that says it did opens the robot's TZ at once (§1.5).

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open("/root/btc-5m-twap/SYSTEM-MAP.md", encoding="utf-8") as fh:
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", fh.read(), re.M)
why = []
if rev != ["2026-12-22-c"]:
    why.append("MAP")
if free < 5661691000 or mem < 121940000:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 121940000 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень
ту, что пришла с ТЗ-81a, и снова отправьте EXECUTE TZ-81a.»; `ROOM` — «На сервере сейчас мало места или памяти:
отправьте EXECUTE TZ-81a через час.» Then:

```
mkdir /root/tz81a-work /root/tz81a-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz81a-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the three committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz81a-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz81a-wx1-past.py": "9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
        "research/wx1-paper.py": "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578",
        "research/wx1-model.txt": "73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e"}
with open(REPO + "CryptoTZ/TZ-81a-wx1-past.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz81a-wx1-past.py")
found = {"research/tz81a-wx1-past.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
for name in WANT:
    if name not in found:
        with open(REPO + name, "rb") as fh:
            found[name] = fh.read()
os.makedirs(os.path.join(DEST, "research"))
for name, data in sorted(found.items()):
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    with open(os.path.join(DEST, name), "xb") as fh:
        fh.write(data)
    print(os.path.join(DEST, name), data.count(b"\n"), len(data), WANT[name])
EOR
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz81a-wx1-past.py`, Appendix A | 1,197 | 68,123 | `9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/wx1-paper.py` | 1,609 | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `research/wx1-model.txt` | 390 | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |

Four lines, or BLOCKED; the last three files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python
-B /root/tz81a-work/stage/research/tz81a-wx1-past.py`, and **`I`** the same of `/root/tz81a-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz81a-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: TZ-56a's `SELFTEST PASS: 67 of
67 checks`, then this file's `SELFTEST PASS: 41 checks`, and `exit 0`, or BLOCKED. No request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-22-c`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **109** rows — **106** `frozen`, each asserted equal in lines, bytes and
SHA-256, **2** `tracked`, **1** `reported`; the map's own. `FINGERPRINT PASS`, or BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, with `S` first set to the scratchpad directory the session's system prompt names, output
verbatim into `logs/03-host-gate.log`:

```
date -u; nproc; uptime -s; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
TZ=UTC systemctl show adv3-bot.service liq-guard.service wx1-paper.service -p Id -p MainPID -p NRestarts -p ActiveState
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S" | tee /root/tz81a-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `121,940,000` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold: the three units are read here and at
§3.5, a change printed and named, never a FAIL.

### 0.4 Resource floors, in exact bytes

- **Memory: `121,940,000` bytes available** — `⌈60,000,000 × 1.199⌉`, the host's ratio TZ-37 measured, and `50,000,000`
  left to the host's units at the run's own peak. `60,000,000` stands above every peak of the Architect's runs under
  Python 3.12.3: `selftest` under `50,000,000`, `rehearse` under `49,500,000`, and over `2,355` events of days read
  already, more than this set holds, `read` `53,932,032`, `reread` `51,425,280`, `score` `47,374,336`, `pack` `42,090,496`.
  Every mode that asks a site reads the memory again at its start, five times at most, `60` s apart (TZ-56a's
  `floor_check`). TZ-56a's `157,499,106` is not this TZ's (map §6, the capture host's memory).
- **Disk: `4,361,691,000` bytes free while anything is written** — the host's `2,000,000,000` and a day of the fastest
  drain map §6 records there, `2,361,691,000` — read every `200` replies, and `1,300,000,000` more at a mode's start,
  `5,661,691,000`. The run writes under `600,000,000` bytes (§6).

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-81a*' 'refs/tags/tz-81*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's; `wx.` names are `research/wx1-paper.py`'s, the paper run's own, frozen by TZ-80.

### 1.1 What stands behind it

A market of the series `<city>-daily-lowest-temperature` pays on the lowest whole degree one named airport reports on a
local date. The model gives, after each routine report, the chance that the rest of the day goes lower; it was fitted on
reports of 2023-01-01 to 2026-03-30 alone, before the first of these markets, so **no day of this TZ taught it**. The
rule was chosen on 2026-09-02 to 2026-10-26 and 2026-12-01 to 2026-12-16 (map §7 items 273 and 274), so no day of this
TZ chose it either. **On those read days, by this TZ's terms (§1.3)** [the Architect, 2026-12-22, two implementations
equal]:

| days read already | purchases | won | cents a share, by dates | t | USD a date |
|---|---|---|---|---|---|
| 2026-09-02 to 2026-10-26, `55` dates | `401` | `246` | `+13.0` | `5.58` | `7.2` |
| 2026-12-01 to 2026-12-16, `16` dates | `175` | `119` | `+15.2` | `3.93` | `11.4` |
| of these the seven cities of April to August alone, by units (§1.4) | `230`, `78` | `124`, `45` | `+5.9`, `+7.6` | `2.30`, `1.70` | `2.2`, `3.7` |

**The last row is why this gate can fail:** from April to August the venue ran seven cities the model follows, and there
the read days' edge is less than half.

### 1.2 The days

**Every date from 2026-04-22, when the series began to run daily, to 2026-08-29, and from 2026-10-28 to 2026-11-15**
(`PERIODS`), but the nine whose prices or listings map §5 names read: 2026-08-01 to 2026-08-04 and 2026-08-15 to
2026-08-18, on or beside the two snapshots of 2026-11-22's exploration, and 2026-11-12. `122` and `18` dates, `140`. The
days after them — 2026-11-16 to 2026-11-30 — were drawn from by K0's looks; 2026-08-30's American evenings run into
reports read already.

**What the Architect read of them, all of it on 2026-12-22, for this text:** of every event of these dates the name, the
site its answer comes from, the instants it was made and closed, its fee type and its ranges' titles; of `32` events on
four dates how many rows of fills the venue serves; and his replay of the read days loaded the stations' reports from
2026-08-25 on, as the history behind 2026-09-02. **No price, size, odds, report or answer of an event of these dates was
printed, kept or compared by him** (map §5); TZ-81's run read none either. After TZ-81 was committed that day he fitted
and tested another model, for Kalshi's markets of the United States, on the reports of 25 stations from 2019 to 2026,
eight of this set's among them, and on Kalshi's quotes of November: no event, price or answer of Polymarket's was opened
for it, and no term of this TZ moved (map §7 item 279). By their names alone `1,901` events are followed, `1,154` and
`747` — TZ-81's run followed `1,141` of the first, thirteen resolved to no one market: seven a date to 2026-08-20, some
`45` after; five dates, 2026-05-17 to 2026-05-21, list none under the series' own name.

An event is followed where its own document names a station the model knows, on any of the three sites these markets
settled by — Weather Underground's daily history, the Weather Service's time series, the Aviation Weather Center — where
its ranges share out every degree, and where one market alone resolved Yes (`past_event`, over `wx.event_of` and
`wx.settled`). An event that is not is counted by its reason. **The answer is the venue's own resolution**, never the
reports'.

### 1.3 The rule, as others' fills show it

`purchases`, over `candidates`:

1. **An ask that stood.** Every fill of a taker is read as the ask it took: a purchase of a side at `p` took that side's
   ask; a sale of the other side at `1 − p` took the bid that is the same order seen from this side. Its price is the
   fill's own, in whole millionths.
2. **The odds in force** are those of the last routine report of the station's local day that had been public for `60` s
   — its hour, plus the lag within which the Aviation Weather Center had nine in ten of that station's reports (`LAG`,
   measured 2026-12-22), plus `60` s — and never one older than two hours.
3. **A purchase:** the first fill of a market's side, from 16:00 local to the end of the date, at `0.05` or more and
   `0.10` or more under that side's odds, of five shares or more — the venue's least order, so what a robot could have
   bought stood there — taken at the fill's price, **ten shares at most, once a market and side, held to settlement**.
4. **Its money:** the shares won less their cost and the taker's fee a robot pays today, `0.01 × p × (1 − p)` a share.

These are the paper run's terms (TZ-80 §1.3), but for the one thing a past day cannot give: what stood in the book at a
robot's own instant (§1.6).

### 1.4 The reading, fixed before any of the days is read

**A unit is dates taken in order until they hold five purchases** — most of a full listing's dates alone, two or so of
the seven cities' — within a period; what a period's last dates leave short is no unit (`units_of`). Its value is its
purchases' money over their shares. **One look, over every unit of both periods** (`reading_of`), the unit's own t
(`wx.t_of`) against the one-sided critical value at `1/400` of their count less one:

| reading | where |
|---|---|
| **EARN** | the t of the units' mean against `0` at or above the critical t |
| **NO EARN** | not EARN, and the t against one cent a share at or below its negative |
| **UNDECIDABLE** | neither, or fewer than `20` units, the test not made |

Each answer is wrong with probability at most `1/400` as normal, independent units give it. **Its power** [modelled, a
noncentral t], by the units' mean over their deviation — `0.78` and `1.03` on the read days' whole listings, `0.43` and
`0.60` on the seven cities alone:

| units | critical t | `0.25` | `0.35` | `0.5` | `0.6` |
|---|---|---|---|---|---|
| `60` | `2.916` | `0.17` | `0.43` | `0.83` | `0.95` |
| `80` | `2.888` | `0.27` | `0.60` | `0.94` | `0.99` |
| `100` | `2.871` | `0.36` | `0.73` | `0.98` | `1.00` |

About `90` units are expected at the read days' pace. The critical values for `20` to `150` units are in Appendix A
(`CRIT`).

**A second number stands beside the reading, not a test: the mean of the units of 2026-10-28 to 2026-11-15** (`lately`),
the days nearest today, against one cent a share. An edge that lived in summer and died by autumn reads EARN and is
worth nothing to a robot.

### 1.5 The decisions, fixed before any of the days is read

| `score`'s last line | what follows |
|---|---|
| **READING EARN; THE ROBOT'S TZ** — the late units' mean above one cent | **the live robot's TZ is written next**, without waiting for the paper run's first look: the Stockholm host, the bot's own wallet and its whole balance, as the Boss allowed on 2026-12-19 (map §7 item 258), ten shares a purchase at most, a loss limit of `20` pUSD of settled purchases, its own reading by days; the paper run's count ends at its first order (map §7 item 276) |
| **READING EARN; THE PAPER RUN'S FIRST LOOK** — the late mean at a cent or under, or none | the edge was there and may be gone: no robot before the paper run's first look |
| **READING UNDECIDABLE; THE PAPER RUN GOES ON** | nothing changes: the paper run goes to its own reading |
| **READING NO EARN; THE PAPER RUN STOPS** | the paper run is stopped by the verdict's next TZ, and the stations' reports close as a route |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts.

### 1.6 What this gate cannot say

The fills are purchases other traders chose, at instants they chose; some knew the next report before it was public.
What a robot meets at its own instants — how much stands, and for how long — no past page holds: the paper run writes
it down now, and a robot's own fills will say it. **So an EARN here is a reason to risk a small, limited sum, and no
proof of income** (CANON PART II).

**And three in five of these events were settled by another page than today's:** `873` by Weather Underground's daily
history, `281` by the Weather Service's time series; autumn's `747` by the Aviation Weather Center's reports, as today's
are. On the read days the lowest routine report was the answer in `51` of `51`, `2,106` of `2,128` and `176` of `176` of
their events; `score` prints the same of these days, and each site's money, barred.

### 1.7 The outcomes of this run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| B-RUN stops at `probe` or on a site's refusal, already waited out (`Net`, `gather`) | the block again after an hour — `sleep 3600;` and the block unchanged, one background command — six times at most; then BLOCKED, the refusal quoted |
| B-RUN's process ends without its `END` line | the block again: every reply kept is replayed, and the run goes on |
| `G-REHEARSAL FAIL` | **BLOCKED**: this host reads the read days otherwise than the Architect did, and no past day is asked |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz81a-wx1-past.py`, new, byte for byte Appendix A's, on branch `tz-81a-wx1-past`, then a pull request. Not
   merged by the Executor.
2. `CryptoReports/TZ-81a-wx1-past-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-81a-wx1-past-inputs` at the instrument's commit**, published and not the latest, its nine assets — **the named
exemption to items 5 and 6:** they carry the set's prices, reports and answers, because a reading's inputs leave the
host with it (CANON hard rule 16). **One it closes:** pull request #79, TZ-81's, unmerged, its branch kept (§3.1).

**Host paths it may write:** `/root/tz81a-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under
§3.2 and §9 alone:** `/root/tz81a-work/` with its worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — the paper run's record,
   `/var/lib/wx1-paper`, first among them: the instrument's hook refuses it (`k0.CAPTURE_ROOTS`). Named exemptions,
   shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store, and `systemctl show`.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
5. **No answer of the past days is read before their three files are on disk under the SHA-256 `state.json` records, the
   rehearsal and the second reading have passed, and the instrument's commit is on `origin`** — `score` asserts all four
   (`answer_gate`); `read` writes the answers into a file of their own, uninterpreted. **No price, fill, report or
   answer of a single market is printed** but in `score`'s own lines, sums over a unit, a period, a site, a city or the
   set. This binds the Executor's own reads (map §7 item 118): no file under `run/`, `rehearsal/`, `reread/` or
   `release/` is printed by any command but the instrument's modes and `sha256sum`, `stat`, `wc` and `du`.
6. Nothing is pushed to `main` except the report; no dataset, archive or binary enters git history.

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`; after it, the run goes to §3.5 and §9, skipping what needs a PASS it lacks.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-81a-wx1-past /root/tz81a-work/wt origin/main
install -m 0644 /root/tz81a-work/stage/research/tz81a-wx1-past.py /root/tz81a-work/wt/research/tz81a-wx1-past.py
(cd /root/tz81a-work/wt && sha256sum research/tz81a-wx1-past.py research/tz56-k0-favourite.py research/wx1-paper.py research/wx1-model.txt)
git -C /root/tz81a-work/wt add research/tz81a-wx1-past.py
git -C /root/tz81a-work/wt commit -m "TZ-81a: WX1's rule on past days no one has read, by days - research/tz81a-wx1-past.py"
git -C /root/tz81a-work/wt diff --numstat origin/main HEAD
git -C /root/tz81a-work/wt push -u origin tz-81a-wx1-past; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-81a-wx1-past
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's four hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz81a-work/wt && { gh pr create --base main --head tz-81a-wx1-past --fill; echo "pr exit=$?"; gh pr close 79 --repo seahomebatumi-ai/btc-5m-twap --comment "Superseded by TZ-81a, never merged."; echo "close exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The new pull request's address and `pr exit=0`; #79 closed, `close exit=0` — closed already is no failure. **B-RUN is
not run before the push is read on `origin`:** the rule, the reading and the decisions stand on GitHub before the first
past day is asked.

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz81a-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz81a-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz81a-wx1-past.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the probe, the rehearsal, the past days, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz81a-work && { s=0; for m in probe rehearse read reread score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz81a-wx1-past.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 40 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`probe`** (G-PROBE) — one page of events, one event's fills and one day of an airport's reports from each archive,
  of 2026-12-10, read already. One archive that serves is enough to go on.
- **`rehearse`** (G-REHEARSAL) — 2026-12-01 to 2026-12-16, read already, through every step of `read`; each day's
  purchases, shares and dollars against the Architect's own, made by another program (`EXPECTED`). PASS: `464` events,
  at least `14` of `16` days equal, at most `4` purchases apart — an archive may add a late report.
- **`read`** (G-READ) — the `140` dates: the events listed, then a station at a time its reports and each event's fills,
  every reply kept in `run/raw.jsonl.gz` before it is used. **A station's reports are Iowa State's where its routine
  ones stand in nine tenths of the hours asked, else Ogimet's, else the fuller of the two that served** (`gather`), and
  the archive's name is kept before them, so that a run gone on and the second reading take the same one. Over the read
  days, with fills of any size, the two archives made the same purchases but six of `608` [the Architect, 2026-12-22].
  PASS where at most one event in a hundred has no report of its day.
- **`reread`** (DETERMINISM) — the three files again from the kept replies alone, byte for byte.
- **`score`**, twice — `answer_gate`, then the units, the rule's line, the two periods', twelve barred terms', each
  settling site's and each city's, which decide nothing, the t's, and **`READING …; …`**; the second run writes the same
  bytes.
- **`pack`**, twice — the Release's nine assets, their bytes and SHA-256; the second run the same.

**Where it stops, §1.7.** Run again it begins at `probe`, replays what it kept and goes on.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz81a-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-81a-wx1-past | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-81a-wx1-past-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-81a WX1 past days, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-81a-wx1-past-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz81a-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-81*' 'refs/tags/tz-81*'` into `logs/35-refs.log`.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's four lines; both self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-PROBE** | `G-PROBE PASS`, the archives that serve named | `logs/33-run.log` |
| **G-REHEARSAL** | `464` of `464` events, `14` of `16` days equal or more, `4` purchases apart or fewer | the same |
| **G-READ**, **DETERMINISM** | `G-READ PASS`; `DETERMINISM PASS: 3 of 3`, `score`'s and `pack`'s second runs unchanged | the same |
| **the reading** | §1.4's table — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s last three lines |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `9 of 9` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone. **The model, a station's day, the odds, an event's reading of its document, the t
and the rule's five constants are the paper run's own** — `research/wx1-paper.py`, executed from the bytes whose SHA-256
is asserted, its `Unit` never made; the requests, the kept replies and their replay, the fingerprint, `scratch`,
`verify` and `reclaim` are TZ-56a's. Its own code: the dates, the lags and the critical values; `past_event`; the two
archives, `report_urls`, `lines_of`, `routine`, `Net`, `gather` and `Source`; `taken`, `odds_at` and `candidates`;
`read_days`; `purchases`, `money`, `book_of`, `units_of`, `reading_of`, `lately` and `decision_of`. TZ-56a's audit hook
governs the process, given this TZ's four hosts and three asking modes.

**Its self-test, `41` checks**, walks a world of its own through every step — two cities, eleven events of one
date over two pages, fills over several, each archive's page as that archive writes it — and holds: a sale of the other
side as this side's ask; the first of two fills of one second; a report's odds from its public second on and not one
before; **every later report changed and the odds the same, the last readable one changed and the odds others**
(causality, by perturbation); a special report outside them; a quota's words, sent with status `200`, never taken for a
report; the least order, the cap, the window, once a side; units pooled within a period and its rest dropped; each
reading and each decision; no answer before its passes. **And the correction:** a refusal of any status waited out and
asked again; each mix of two archives, whole, partial and refusing, ending in the one §3.3 names; neither serving, three
rounds, then a BLOCK; a run ended after an archive was named going on with that one. **Each of `60` defects put
back one at a time fails it.**

**Against another implementation** [the Architect, 2026-12-22]: his own program — another parser of the events, another
walk of the fills, floating point throughout, the odds alone the unit's — over the same `464` December and `2,355`
September and October events read already: **each of `71` dates equal in its purchases, its shares and its dollars to a
hundredth of a cent**, `175` and `401` purchases, `182.47` and `397.72` USD.

**On a double of the capture host** — this file's blocks verbatim, Python 3.12.3, the repository and an `origin` of its
own, the four sites themselves, the host's `df`, `systemctl` and `gh` stood in. **Every block of §0 to §9, the two periods
alone set to 2026-09-02 to 2026-10-11 and 2026-10-12 to 2026-10-26, read already:** B-RUN went whole to `END exit=0 at
pack` in `28` min — `16` of `16` December days equal; then `2,355` events, `219,257` fills, `90` stations of two periods,
`88` of them by Iowa State's reports and Mexico City's twice by Ogimet's; six refusals of Iowa State's, `429`, waited out;
`DETERMINISM PASS: 3 of 3`, the second runs unchanged; `401` purchases, `247` won, `416.47` USD, where Ogimet's reports
alone had made `401`, `246` and `397.72`; nine assets of `43,907,171` bytes; `verify`, GitHub stood in, `9 of 9` twice and `G-TAG PASS`; `RECLAIM
PASS`, `tz81a-work exit=1`. **`rehearse` killed after `159` replies and run again** replayed them and wrote the same three
files, byte for byte. **This very file, its own bytes and hash:** §0 to §3.2, then `probe` and `rehearse` alone — `464` of
`464` events, `16` of `16` days equal, `0` purchases apart — and §9 as after a BLOCK. **No past day was asked.**

---

## 6. Cost

| step | requests | wall clock | at its bound |
|---|---|---|---|
| `probe` | 5 | under 10 s | — |
| `rehearse` | about 590 | about 4 min | `464` events of `29` stations in `3` min `58` s on the double |
| `read` | about 2,500 | about 25 min | `1,901` events of `49` stations: `254` pages of ten events; `89` stations of a period, two requests of Iowa State each, `178`, and Ogimet's in their place at most `117`; two pages of fills an event at most, `3,802`; on the double `2,355` read events, `2,841` requests, took `24` min |
| `reread` | 0 | under 2 min | `10` s there |
| `score` ×2, `pack` ×2 | 0 | under 1 min each | under `1` s each there |
| `verify` | 2 API, 9 downloads | under 2 min | the assets, under `600,000,000` bytes |

Compute: `read` about `30` s and `reread` `9` s of one processor in the Architect's run, a few times that on the host.
**No check reaches `3,600` s of compute**, and there is no fail-fast: the wall clock is the sites' replies, and a run
that ends early goes on from what it kept. **Refusals:** a dropped connection, a `429` or one of four `5xx` waits as
TZ-56a's `Net.get` waits, `8` tries at most, six minutes in all; that spent, any other status, and an archive's reply
that holds no report are asked again a minute later, ten times at most for the venue's two sites and three for an
archive's (`Net`); an archive that still refuses gives its place to the other, and both are asked again, three rounds at
most (`gather`). So a site down for good stops the run within some two hours, or four and a half where every request
dies on its own minute, and nothing shorter does.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; four lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `SELFTEST PASS: 67 of 67 checks`, `SELFTEST PASS: 41 checks`, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-22-c; anchors 6 of 6, 4 re-derived; rows 109: frozen 106 of 106 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's four hashes; one file on the branch, its line count and `0`; the pull request opened, #79 closed | yes |
| V6 | B-RUN | `G-PROBE PASS`, `G-REHEARSAL PASS`, `G-READ PASS`, `DETERMINISM PASS: 3 of 3`, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s units | every unit printed, its dates in order, no date in two units, five purchases or more in each | read |
| V8 | §3.4 | `upload exit=0`; `9 of 9` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `60,000,000`; `refused by the hook 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz81a-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by
§1.5; the rule's purchases, how many won, its money a share and in all; his next action. In `## 2. Measurements`: the
rehearsal's lines and `read`'s counts — events followed and not, by reason, fills, reports, the stations of each
archive, requests, retries — and `score`'s every line, whole, the barred under their own heading. In `## 4. Gate`: §4's
table filled, both t's to three decimals beside the critical t, the units' count, the late units' mean, `score`'s last
line and §1.5's row. The push's instant beside `read`'s and `score`'s first (map §7 item 84). Every figure is quoted
from a printed line (map §7 item 82). It names by SHA-256 the staged files, `state.json`, `release-set.json`,
`verify.json`, `run/score.json` and the three files of `run/`.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.5 has ended:

1. **The report's draft**, `CryptoReports/TZ-81a-wx1-past-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the
   line that copies it (map §7 item 270):

```
S=$(cat /root/tz81a-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz81a-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz81a-wx1-past.py reclaim /root/tz81a-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the reports name by hash and every file under `logs/` copied into
   `/root/btc-forensics/` as `tz81a-work--<path with / as -->` by exclusive create, its hash checked — but one the
   Release holds by that hash, left to it; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's.
   **Its output is not filtered** (map §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz81a-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz81a-work/wt && rm -rf /root/tz81a-work && test -e /root/tz81a-work; echo "tz81a-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz81a-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's
   two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-22 against this file as sent, each of TZ-81's made again, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-81a-wx1-past.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `109` rows, read by `fingerprint`; `research/tz56-k0-favourite.py`, `research/wx1-paper.py` and `research/wx1-model.txt`, copied by §0.1 and loaded by their hashes; `research/tz81a-wx1-past.py`, new on the branch; `CryptoReports/TZ-81a-wx1-past-report.md`, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's twelve modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `state.json`, `read-ledger.jsonl`, `rehearsal/`, `run/`, `reread/`, `release/`, `release-set.json`, `release-notes.md`, `verify.json`, the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** §2 item 1 — none; item 2 — §0.3's `df`, `find`, `grep -c` and `systemctl show`, named there; item 4 — the header's authorization, the hook holding the process to its four hosts; pull request #79's closing — §2's remote objects, named; item 6 — the report and the Release, named. **By content class:** answers — `answers.jsonl`, the raw replies and `score.json` hold them, read by `score` and `pack` alone behind `answer_gate`, and published by the exemption §2 names; prices and odds — `fills.jsonl` and the raw replies, printed by no mode but in `score`'s sums; `compare`'s lines are the rehearsal's days, read already |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendix as §0.1's own script extracts it; `CRIT` — `mpmath` 1.4.1 at 50 digits, three of its values TZ-75's; §1.4's powers — a noncentral t's tail, `scipy`; `EXPECTED` — the Architect's other program (§5), its money in decimal from the venue's own strings to the fourteenth place, against a tolerance of the fourth; §1.1's figures and §5's — the same program; §0.4's floors — `⌈60,000,000 × 1.199⌉ + 50,000,000 = 121,940,000`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000` and `+ 1,300,000,000 = 5,661,691,000`. **Quoted from committed artifacts:** the revision, `109`, `106`, `2`, `1`, the six anchors and the three files' hashes — map §0; `31612203008`, `e3975b5d…`, `2,000,000,000`, `2,361,691,000` and `157,499,106` — map §6; `67 of 67` — TZ-56a's instrument. **The appendix's own:** `41`, `464`, `14`, `4`, `9`, the five numbers that bound a refusal's wait — `8`, `60`, `10`, `3`, `3` — and the gates' words, read off its code and its runs; §6's two hours are `6 × (3 × 366 + 120)` = `7,308` s, its four and a half `6 × (3 × 846 + 120)` = `15,948` s. **No expectation depends on a quantity this TZ measures:** no unit, no t and no money of the past days is expected |
| **C3** | shape of every diff | `research/tz81a-wx1-past.py` and the report — new, each absent at `cd944e8` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, each at its population's upper bound: `read` and `reread` at the `1,901` events listed by name, two pages of fills each at most, measured over `2,355` read events; `score` and `pack` over the same; the self-test its fixed world; `fingerprint` the `106` files of its rows and the map; `verify` nine downloads. **Every mode's peak** in §0.4, at the same bounds. The waits are the requests' own — `Net`'s, `gather`'s and TZ-56a's, bounded in §6 — and compute nothing. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived by a script over the assembled file: `109` rows; `140` dates, `122` and `18`, `9` left out — `PERIODS` itself, asserted by the self-test; `1,901` events, `1,154` and `747`, `873`, `281` and `747` by site, `49` stations, `254` pages, `89` stations of a period, `178` requests of Iowa State's and at most `117` of Ogimet's — the instrument's own parser over the listing's names; `12` barred terms; `9` assets; `41` checks and `60` defects. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for the hash, two places |
| **C6** | every population | `PEAK` and §0.4's peaks — each mode's own process; `MemAvailable` and free space — the capture host; a unit — the rule's purchases on the followed events of consecutive dates of one period; the reading — every unit of both periods; the late mean — the units of 2026-10-28 to 2026-11-15; §1.1's figures — others' fills of the two read sets; §1.4's powers — normal units at the stated ratios; the barred lines — the same events under the term, the site or the city each names; the archives' comparison — fills of any size of the read days |
| **C7** | every signature and every behaviour | **Read at `cd944e8`:** `research/tz56-k0-favourite.py` — `def mode_fingerprint()` (1286), `def mode_number()` (1324), `def mode_scratch(own)` (1383), whose `parent = os.path.dirname(own)` is why §3.2 passes the session's own directory; `def mode_verify()` (1687) — `ok_api == n and ok_dl == n and not beyond and tag_ok`; `def reclaimable(tree)` (1763) — a UUID directory under `/tmp/` whose parent names `btc-5m-twap`; `def mode_reclaim(trees)` (1779) — `if h in released and not is_kept:` left to the Release, else an exclusive copy; `class Net` (488) — `raise AssertionError("BLOCKED: %s answered %d: %s"` for a status outside its five, `for attempt in range(1, TRIES + 1)` else; `class Source` (609) — `assert got_url == url`: a replay answers the very request; `def floor_check(` (403). `research/wx1-paper.py` — `def event_of(doc)` (331), `def settled(doc)` (363) — `return y[0] if len(y) == 1 else None`; `def undercut(` (277); `def odds_of(` (298); `class Station` (183). **The appendix, by line:** `past_event` (191); `Net` (273) — `if not paged or lines_of(url, body) is not None:` returned, any refusal's `AssertionError` caught, `if n < most: self.sleep(REST_S)`; `share_of` (295); `gather` (301) — `if share >= FULL: break`, else the other archive, `return best[1:]`; `Source` (325) — `self.keep(key, archive.encode())` before the pages, `archive = self.get(key).decode()` on a replay; `taken` (363) — `[t, place, 1 - side, ONE - p, z, 0]` for a sale; `odds_at` (386) — `bisect.bisect_right(st.ts, t - LAG[e["s"]] - late) - 1`; `purchases` (505) — `odds - p < edge or z < least * ONE` passed over; `units_of` (538) — `if cur[3] >= wx.BUYS_MIN:`; `reading_of` (562) — `"EARN" if up >= crit else "NO EARN" if down <= -crit else "UNDECIDABLE"`; `decision_of` (578); `answer_gate` (751) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on the revision this TZ ships with; each §6 row by its name, by a script; §0, §3's three rows, §5's two and §9's O4; contract §1, §2, §4, §5, §8 to §10; CANON §1.10, hard rules 2, 5, 7, 10 and 13 to 17, OWNER, PART II's WX track and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 274 (10) — this TZ, its bounds moved and why, item 277 (1); item 278 (3) — a second source able to take over in the middle of a run, and a refusal of any status waited out: §3.3 and §6; item 137 — the memory read again before a BLOCK: §0.3; items 124, 138 and 144 — each B- block one paste; items 91, 95 and 150 — §3.2; items 228 and 254 — no wait in the foreground: §0.0; item 270 — `reclaim`'s log beside its tree: §9; items 82, 84, 118 and 119 — §8, §2 item 5 and §9; item 77 — §2 item 4; item 261 — money a share and days as units: §1.4; item 96 — the set named against map §5: §1.2; item 275 (1), the minutes without odds, binds the paper run's own reading and not this one, which reads no minute of it. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` over Appendix A, §0.0's read and §0.1's script — no finding; `shellcheck` over the shell blocks — `0.12.0`, no finding; `bash -n` over every block. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5) — the past days' two periods alone replaced there by days read already, since no past day may be asked before the push: the whole run; `rehearse` killed and run again; earlier directories beside the session; `verify` against GitHub stood in; §9 after the whole run and after a BLOCK at §0; the ready read's two refusals; `score` and `pack` before their passes, each BLOCKED. **This file's own bytes:** §0 to §3.2, `probe`, `rehearse` and §9; its `read` on the past days is the one mode not run here, by §2 item 5, and its code is the same but for `PERIODS`. **The correction's own proof, live:** Iowa State's archive refused this session six times and was waited out, and held too few of Mexico City's hours, so Ogimet's took its place, in both periods and in the rehearsal, without a hand |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that the capture host stands as map §6 names it, with the room and the memory — §0.0 and §0.3; **(2)** its way
to the four sites — G-PROBE; **(3)** GitHub's own API, which refuses this session, so `verify` met a stand-in of it here —
§4's G-UPLOAD, G-DOWNLOAD and G-TAG; **(4)** whether the classifier lets the Executor run a B- block — §3's paste; **(5)**
GitHub's acceptance of the push and the Release — §3.1 and §3.4.

---

## Appendix A — `research/tz81a-wx1-past.py`, byte for byte

```python file=research/tz81a-wx1-past.py
#!/usr/bin/env python3
"""TZ-81a - WX1's rule on past days no one has read: on Polymarket's lowest-temperature markets dated 2026-04-22 to
2026-08-29 and 2026-10-28 to 2026-11-15, but the nine dates map section 5 names read, did the prices other traders paid
stand far enough under the frozen model's odds to earn, by days, held to settlement?

The model's bytes, the station's day and the odds are research/wx1-paper.py's, the unit that runs the same rule forward
on paper (TZ-80), loaded by its SHA-256; the kept replies, the fingerprint, the Release's proof and the reclaim are
TZ-56a's committed instrument, loaded the same way, and its audit hook governs this process. This file writes the past
events' frame, the reports' two archives, the rule over others' fills, the units and the reading. It is TZ-81's, whose
run no past day's fills ever reached, with one thing changed: a station's reports come from the first archive that
serves them whole, Iowa State's before Ogimet's, and no refusal ends the run before it was waited out (Net, gather).

    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-81a
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks, then this file's own on a world of its own; no request
    probe           one live request of each kind, of days read already, both archives of reports among them
    rehearse        2026-12-01 to 2026-12-16, read already, through every step, against the Architect's own figures
    read            the past days: events, reports, fills, every reply kept, and the fills the rule could take
    reread          the same three files again from the kept replies alone, byte for byte
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: gamma-api.polymarket.com, data-api.polymarket.com, mesonet.agron.iastate.edu and www.ogimet.com, anonymously,
in probe, rehearse and read; GitHub's in verify; git against origin. It writes under /root/tz81a-work/ and, in reclaim,
new files in /root/btc-forensics/. Exit 0: every assert of the mode held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-81a-wx1-past.md; the TZ is the specification.
"""

import bisect
import calendar
import collections
import contextlib
import decimal
import hashlib
import io
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
import types
import urllib.error
import urllib.parse
import zlib
from datetime import date, timedelta
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz81a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz81a-wx1-past.py"
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
WX = ("wx1-paper.py", "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578")
WORK = "/root/tz81a-work"
WT, RUN, REH, REREAD = WORK + "/wt", WORK + "/run", WORK + "/rehearsal", WORK + "/reread"
TAG, BRANCH = "tz-81a-wx1-past-inputs", "tz-81a-wx1-past"
UA = "btc-5m-twap-tz81a"
GAMMA, DATA = "https://gamma-api.polymarket.com", "https://data-api.polymarket.com"
OGIMET, IEM = "https://www.ogimet.com", "https://mesonet.agron.iastate.edu"
HOSTS = tuple(urllib.parse.urlsplit(u).hostname for u in (GAMMA, DATA, OGIMET, IEM))
NET_MODES = ("probe", "rehearse", "read")
ARCHIVES = ("iowa state", "ogimet")       # a station's reports: asked in this order
FULL = Fr(9, 10)                          # an archive serves a station whose routine reports stand in so many hours
TRIES, REST_S, ASKS, PAGE_ASKS, ROUNDS = 8, 60, 10, 3, 3                # how long a refusal is waited out
MEM_FLOOR, DISK_FLOOR, DISK_GATE = 121940000, 4361691000, 5661691000       # TZ-81a section 0.4
K0_SET = {"WORK": WORK, "WT": WT, "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl", "RUN": RUN,
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": BRANCH,
          "TAG": TAG, "UA": UA, "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-22-c", "MAP_ROWS": {"frozen": 106, "tracked": 2, "reported": 1}, "NUMBER": "TZ-81a-",
          "OWN_TZ": "CryptoTZ/TZ-81a-wx1-past.md", "ST_ROOT": WORK + "/selftest-k0", "MEM_FLOOR": MEM_FLOOR,
          "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE, "VENUE_HOSTS": HOSTS, "NET_MODES": NET_MODES,
          "TRIES": TRIES, "GAP_S": dict(zip(HOSTS, (0.1, 0.1, 2.0, 2.0)))}
K0_OWN = ("MEM_FLOOR", "DISK_FLOOR", "DISK_GATE", "VENUE_HOSTS", "NET_MODES", "GAP_S", "TRIES")    # its self-test's own


def load_file(name, sha):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(name.split("-")[0])
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


k0, wx = load_file(*K0), load_file(*WX)
K0_WAS = {name: getattr(k0, name) for name in K0_OWN}
for _name, _value in K0_SET.items():
    assert hasattr(k0, _name), _name
    setattr(k0, _name, _value)
k0.CAPTURE_ROOTS += ("/var/lib/wx1-paper", "/root/wx1-paper-svc")          # the paper run's own: not this run's to open
out, dec, ONE = k0.out, k0.dec, wx.ONE


# ---- the days and the terms, fixed before any of them was read (TZ-81a section 1) ------------------------------------


def dates(a, b, but=()):
    """Every date from a to b, both ends included, but those listed. Pure."""
    a, b = date.fromisoformat(a), date.fromisoformat(b)
    return tuple(d for d in (a + timedelta(i) for i in range((b - a).days + 1)) if d.isoformat() not in but)


READ_ALREADY = tuple("2026-08-%02d" % d for d in (1, 2, 3, 4, 15, 16, 17, 18)) + ("2026-11-12",)
PERIODS = (("spring and summer", dates("2026-04-22", "2026-08-29", READ_ALREADY)),
           ("autumn", dates("2026-10-28", "2026-11-15", READ_ALREADY)))
REHEARSAL = (("rehearsal", dates("2026-12-01", "2026-12-16")),)
RATE = Fr(1, 100)                         # the taker's fee a robot pays today: rate x p x (1 - p) a share
SOON_S, LATE_S = 60, 300                  # odds are in force from this long after their report was public; barred: 300
WIDE = 50000                              # a fill this far under the odds is kept, in millionths, for the barred terms
BOOK_H0 = 8                               # and from this local hour on
ALPHA_INV = 400                           # one look, one-sided, an answer
UNITS_MIN = 20                            # units: fewer is UNDECIDABLE, the test not made
# seconds after its own hour by which the Aviation Weather Center had nine in ten of a station's routine reports of the
# 24 hours to 08:58 UTC on 2026-12-22, by its own receiptTime; none where it had them before their hour
LAG = {"CYYZ": 493, "EDDM": 378, "EFHK": 381, "EGLC": 371, "EHAM": 190, "EPWA": 369, "FACT": 318, "KATL": 275,
       "KAUS": 220, "KBKF": 725, "KDAL": 217, "KDEN": 217, "KHOU": 220, "KLAX": 217, "KLGA": 192, "KMIA": 217,
       "KORD": 193, "KSEA": 224, "KSFO": 273, "LEMD": 262, "LFPB": 367, "LIMC": 379, "LLBG": 135, "LTAC": 971,
       "LTFM": 482, "MMMX": 1237, "MPMG": 725, "NZWN": 278, "OEJN": 53, "OPKC": 0, "RCSS": 571, "RJTT": 528,
       "RKPK": 279, "RKSI": 277, "RPLL": 393, "SAEZ": 785, "SBGR": 0, "UUWW": 371, "VILK": 1347, "WMKK": 510,
       "WSSS": 67, "ZBAA": 392, "ZGGG": 392, "ZGSZ": 394, "ZHHH": 394, "ZSPD": 392, "ZSQD": 383, "ZUCK": 394,
       "ZUUU": 393}
# the one-sided critical t at 1/400 for 20 to 150 units, their count less one its degrees of freedom: mpmath 1.4.1 at
# 50 digits, rounded up at the ninth decimal
CRIT = dict(zip(range(20, 151), map(float, """
3.173724531 3.153400533 3.135206246 3.118824207 3.103996964 3.090513549 3.078199461 3.066909117 3.056520109
3.046928776 3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573
2.985244060 2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128
2.948781311 2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965
2.924701037 2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217
2.907612561 2.906015287 2.904467941 2.902968218 2.901513953 2.900103111 2.898733775 2.897404142 2.896112508
2.894857270 2.893636909 2.892449993 2.891295165 2.890171142 2.889076707 2.888010708 2.886972051 2.885959697
2.884972661 2.884010003 2.883070831 2.882154298 2.881259594 2.880385949 2.879532627 2.878698929 2.877884184
2.877087754 2.876309028 2.875547423 2.874802380 2.874073364 2.873359864 2.872661391 2.871977473 2.871307662
2.870651524 2.870008647 2.869378631 2.868761094 2.868155670 2.867562006 2.866979762 2.866408612 2.865848242
2.865298349 2.864758643 2.864228843 2.863708678 2.863197890 2.862696225 2.862203442 2.861719307 2.861243594
2.860776086 2.860316572 2.859864849 2.859420721 2.858983996 2.858554493 2.858132033 2.857716444 2.857307560
2.856905220 2.856509269 2.856119555 2.855735932 2.855358259 2.854986398 2.854620216 2.854259583 2.853904376
2.853554471 2.853209752 2.852870104 2.852535415 2.852205579 2.851880490 2.851560046 2.851244149 2.850932702
2.850625613 2.850322790 2.850024145 2.849729592 2.849439048
""".split())))
# the rehearsal's days by the Architect's other implementation, 2026-12-22: purchases, shares, dollars
EXPECTED = """
2026-12-01 6 43.51000000000000 9.02621104883844
2026-12-02 4 25.31000000000000 6.70306821781297
2026-12-03 14 118.72000000000000 25.75610192338108
2026-12-04 4 31.15000000000000 13.99374979728651
2026-12-05 11 92.74285600000000 -5.94069116884357
2026-12-06 11 85.39938600000000 -1.59130493312460
2026-12-07 22 186.43428600000000 4.52630826974450
2026-12-08 15 130.00000000000000 32.80286785543341
2026-12-09 17 140.00000000000000 38.31117326989992
2026-12-10 7 59.87903100000000 7.74586940197901
2026-12-11 13 98.18803200000000 -2.03311750142706
2026-12-12 11 85.13575400000000 20.82838327199822
2026-12-13 8 65.00000000000000 19.71706090000000
2026-12-14 9 70.91428200000000 -6.21091362578890
2026-12-15 10 69.52083400000000 13.89478439184889
2026-12-16 13 101.41000000000000 4.93561771759153
"""
REH_EVENTS, REH_EQUAL, REH_APART = 464, 14, 4     # its events; days equal at least; purchases apart in all at most


# ---- the events ------------------------------------------------------------------------------------------------------

SOURCES = (re.compile(r"https://aviationweather\.gov/api/data/metar\?ids=([A-Z]{4})&.*"),
           re.compile(r"https://www\.weather\.gov/wrh/timeseries\?site=([A-Za-z]{4})(?:&.*)?"),
           re.compile(r"https://www\.wunderground\.com/history/daily/(?:[a-z0-9-]+/)+([A-Z]{4})/?"))


def events_url(day, offset):
    return GAMMA + "/events?" + urllib.parse.urlencode([
        ("tag_slug", "lowest-temperature"), ("closed", "true"), ("order", "id"), ("ascending", "true"), ("limit", 10),
        ("offset", offset), ("end_date_min", "%sT00:00:00Z" % day), ("end_date_max", "%sT23:59:59Z" % day)])


def past_event(doc, day):
    """(event, conditions, answer), or the word that says why it is none: `source` or `station` where its document names
    no station of the model's, `date` where its name's date is not the day asked, `answer` where not one market alone
    resolved Yes, else the unit's own word (wx.event_of). The event is the unit's; its conditions are {condition id:
    [the market's place, {token or position id: 0 for Yes, 1 for No}]}; the answer the place of the market that won."""
    names = [m.group(1).upper() for m in (p.fullmatch(doc.get("resolutionSource") or "") for p in SOURCES) if m]
    if not names:
        return "source"
    site = urllib.parse.urlsplit(doc["resolutionSource"]).hostname
    doc = dict(doc, resolutionSource="https://aviationweather.gov/api/data/metar?ids=%s&" % names[0])
    e = wx.event_of(doc)
    if isinstance(e, str):
        return e
    if e["day"] != day.isoformat():
        return "date"
    won = wx.settled(doc)
    if won is None:
        return "answer"
    place, conditions = {row[0]: i for i, row in enumerate(e["m"])}, {}
    for m in doc["markets"]:
        sides, ids = json.loads(m["outcomes"]), json.loads(m["clobTokenIds"])
        more = m.get("positionIds") or []
        more = json.loads(more) if isinstance(more, str) else more
        conditions[m["conditionId"]] = [place[wx.range_of(m["groupItemTitle"])[0]],
                                        {str(x): 1 - (side == "Yes") for part in (ids, more)
                                         for x, side in zip(part, sides)}]
    assert len(conditions) == len(e["m"]), "two markets of one condition in %s" % e["slug"]
    return dict(e, m=[row[:2] for row in e["m"]], site=site), conditions, won


# ---- the stations' reports, from either archive ----------------------------------------------------------------------


def report_urls(archive, name, a, b):
    """The requests that hold a station's reports of the dates a to b: Ogimet's, thirty days each; Iowa State's, its
    routine reports and then its others."""
    if archive == "ogimet":
        while a <= b:
            end = min(b, a + timedelta(29))
            yield OGIMET + "/cgi-bin/getmetar?" + urllib.parse.urlencode([
                ("icao", name), ("begin", a.strftime("%Y%m%d0000")), ("end", end.strftime("%Y%m%d2359"))])
            a = end + timedelta(1)
    else:
        n = b + timedelta(1)
        for kind in (3, 4):
            yield IEM + "/cgi-bin/request/asos.py?" + urllib.parse.urlencode([
                ("station", name[1:] if name[0] == "K" else name), ("data", "metar"), ("year1", a.year),
                ("month1", a.month), ("day1", a.day), ("year2", n.year), ("month2", n.month), ("day2", n.day),
                ("tz", "Etc/UTC"), ("format", "onlycomma"), ("latlon", "no"), ("missing", "M"), ("trace", "T"),
                ("direct", "no"), ("report_type", kind)])


def lines_of(url, body):
    """A reply's reports, [second, text], as its archive writes them; None where the reply is not the archive's page -
    a quota's words come with status 200."""
    text = body.decode("utf-8", "replace")
    if url.startswith(OGIMET):
        name = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["icao"][0]
        rows = [ln.split(",", 6) for ln in text.splitlines() if ln.startswith(name + ",")]
        return [[calendar.timegm(tuple(int(x) for x in r[1:6]) + (0,)), r[6]] for r in rows if len(r) == 7] or None
    head, _, rest = text.partition("\n")
    if not head.startswith("station,valid,metar"):
        return None
    rows = [ln.split(",", 2) for ln in rest.splitlines() if ln]
    return [[calendar.timegm(time.strptime(r[1], "%Y-%m-%d %H:%M")), r[2].strip('" ')] for r in rows if len(r) == 3]


def routine(archive, name, pages):
    """The routine reports of a station's pages in time order. Ogimet labels a special SPECI. Iowa State's type is the
    station's own label in the United States; elsewhere a report counts at the minutes a tenth or more of them carry -
    the unit's own rule for a file without labels (wx.Unit.regular)."""
    if archive == "ogimet":
        rows = [r for page in pages for r in page if not r[1].startswith("SPECI")]
    elif name[0] == "K":
        rows = list(pages[0])
    else:
        rows = [r for page in pages for r in page]
        minutes = collections.Counter(t % 3600 for t, _raw in rows)
        rows = [r for r in rows if 10 * minutes[r[0] % 3600] >= len(rows)]
    return sorted(rows, key=lambda r: r[0])


class Net(k0.Net):
    """TZ-56a's request function, asked again a minute later whatever refused it - any status, a connection, a reply
    that is not the archive's page: a venue's request ASKS times at most, an archive's PAGE_ASKS."""

    def get(self, url):
        paged = url.startswith((OGIMET, IEM))
        most = PAGE_ASKS if paged else ASKS
        for n in range(1, most + 1):
            try:
                body = super().get(url)
                if not paged or lines_of(url, body) is not None:
                    return body
                why = "no report in %d bytes: %s" % (len(body), k0.said(body))
            except AssertionError as exc:
                why = str(exc)
            out("%s: refusal %d of %d at most: %s" % (urllib.parse.urlsplit(url).hostname, n, most,
                                                     why[:300].replace("\n", " ")))
            if n < most:
                self.sleep(REST_S)
        raise AssertionError("BLOCKED: %s refused %d times" % (k0.redact(url), most))


def share_of(rows, a, b):
    """The part of the hours of the dates a to b, UTC, that hold a routine report. Pure."""
    lo, n = calendar.timegm(a.timetuple()) // 3600, 24 * ((b - a).days + 1)
    return Fr(len({t // 3600 for t, _raw in rows} & set(range(lo, lo + n))), n)


def gather(get, name, a, b):
    """A station's reports of the dates a to b: (the archive, its replies), from the first of ARCHIVES whose routine
    reports stand in FULL of the hours; where none has so many, from the fuller of those that served. A refusal is one
    archive's and not the run's: the other is asked, and both again, ROUNDS times at most."""
    for _n in range(ROUNDS):
        best = None
        for archive in ARCHIVES:
            urls = list(report_urls(archive, name, a, b))
            try:
                bodies = [get(u) for u in urls]
            except AssertionError as exc:
                out("%s gives no reports of %s: %s" % (archive, name, str(exc)[:200]))
                continue
            share = share_of(routine(archive, name, [lines_of(u, x) for u, x in zip(urls, bodies)]), a, b)
            if best is None or share > best[0]:
                best = share, archive, bodies
            if share >= FULL:
                break
            out("%s holds %s of %s's hours" % (archive, dec(share, 3), name))
        if best is not None:
            return best[1:]
    raise AssertionError("BLOCKED: neither archive gives the reports of %s" % name)


class Source(k0.Source):
    """TZ-56a's kept replies; before a station's reports stands the name of the archive that gave them, so that every
    replay takes the same one."""

    def keep(self, url, body):
        self.sink.append(self.i, url, body)
        self.live, self.i = self.live + 1, self.i + 1
        if self.i % 200 == 0:
            k0.disk_check()

    def reports(self, name, label, a, b):
        """(the archive, the station's pages as lines_of reads them)."""
        key, bodies = "the archive of %s, %s" % (name, label), []
        if self.i < self.kept:
            archive = self.get(key).decode()
        else:
            assert self.net is not None, "REPLAY: request %d, %s, has no kept reply" % (self.i, key)
            archive, bodies = gather(self.net.get, name, a, b)
            self.keep(key, archive.encode())
        urls = list(report_urls(archive, name, a, b))
        for u, body in zip(urls, bodies):
            self.keep(u, body)
        return archive, [lines_of(u, x) for u, x in zip(urls, bodies or [self.get(u) for u in urls])]


# ---- the fills the rule could take -----------------------------------------------------------------------------------


def fills_url(conditions, cursor):
    q = [("condition", ",".join(sorted(conditions))), ("taker_only", "true"), ("limit", 1000)]
    return DATA + "/v2/trades?" + urllib.parse.urlencode(q + ([("cursor", cursor)] if cursor else []))


def micro(x):
    """A price or a size in whole millionths, half even."""
    return int((k0.D(x) * ONE).to_integral_value(decimal.ROUND_HALF_EVEN))


def taken(e, conditions, src):
    """The event's taker fills from BOOK_H0 local to its end in time order - the venue lists them newest first - each as
    the ask it took: [second, market, side, price, size, 1 where the taker bought that side, 0 where he sold the other,
    whose bid is this side's ask]; and the fills and pages read."""
    rows, n, pages, cursor, last = [], 0, 0, None, None
    while True:
        doc = src.json(fills_url(conditions, cursor))
        pages += 1
        for x in doc["data"]:
            t = int(x["timestamp"])
            assert last is None or t <= last, "fills not newest first"
            last, n = t, n + 1
            if not e["a"] + BOOK_H0 * 3600 <= t < e["b"]:
                continue
            place, sides = conditions[x["condition_id"]]
            side, p, z = sides[str(x["token_id"])], micro(x["price"]), micro(x["size"])
            assert x["side"] in ("BUY", "SELL") and 0 <= p <= ONE and z >= 0, "a fill %r" % (x["side"],)
            rows.append([t, place, side, p, z, 1] if x["side"] == "BUY" else [t, place, 1 - side, ONE - p, z, 0])
        cursor = (doc.get("pagination") or {}).get("next_cursor") or None
        if not cursor or not doc["data"]:
            return rows[::-1], n, pages


def odds_at(e, st, model, seen, t, late):
    """The low so far and the chances of the last report of the event's day public `late` seconds or more before t, None
    where that report is older than the unit's own bound (wx.STALE_S) or there is none. `seen` keeps each report's."""
    i = bisect.bisect_right(st.ts, t - LAG[e["s"]] - late) - 1
    if i < 0 or st.ts[i] < e["a"] or t - st.ts[i] > wx.STALE_S:
        return None
    ob = st.ts[i]
    if ob not in seen:
        seen[ob] = wx.undercut(st, model, ob, e["a"], e["b"], e["f"])
    return seen[ob]


def side_odds(q, row, side):
    """A side's odds in millionths, -1 where none are in force."""
    if q is None:
        return -1
    yes = wx.odds_of(q[0], q[1], row[0], row[1])
    return yes if side == 0 else ONE - yes


def candidates(e, rows, st, model):
    """Of the fills, those at the rule's least price or more and WIDE or more under the side's odds, prompt or five
    minutes late: each fill's row and the two odds."""
    seen, kept = {}, []
    for t, place, side, p, z, own in rows:
        if p < wx.P_MIN or p > ONE - WIDE or z == 0:
            continue
        q = [side_odds(odds_at(e, st, model, seen, t, late), e["m"][place], side) for late in (SOON_S, LATE_S)]
        if max(q) - p >= WIDE:
            kept.append([t, place, side, p, z, own] + q)
    return kept


# ---- the three files -------------------------------------------------------------------------------------------------

FILES = ("events.jsonl", "answers.jsonl", "fills.jsonl")
RAW = "raw.jsonl.gz"


class Writer:
    """A file written a line at a time and named once whole; a later run must write the same bytes."""

    def __init__(self, root, name):
        self.path = os.path.join(root, name)
        self.fh = open(self.path + ".tmp", "wb")

    def line(self, doc):
        self.fh.write(k0.jline(doc))

    def done(self):
        self.fh.flush()
        os.fsync(self.fh.fileno())
        self.fh.close()
        return k0.finish_once(self.path + ".tmp", self.path)


def read_days(periods, src, root, model):
    """Every event of the periods' dates, listed; then, a period and a station at a time, the station's reports and each
    event's fills, and of these the ones the rule or a barred term could take. Writes FILES, an event a line: the unit's
    own fields, the site that settled it, its fills and reports counted, the lowest routine report of its day in its own
    degrees; its answer, uninterpreted; its candidate fills. Returns the counts, the stations of each archive among
    them."""
    os.makedirs(root, exist_ok=True)
    w = [Writer(root, name) for name in FILES]
    sums, why, t0 = collections.Counter(), collections.Counter(), time.monotonic()
    for label, days in periods:
        rows = []
        for d in days:
            offset = 0
            while True:
                page = src.json(events_url(d, offset))
                assert isinstance(page, list), "a listing that is no list"
                for doc in page:
                    got = past_event(doc, d)
                    if isinstance(got, str):
                        why[got] += 1
                    else:
                        rows.append(((got[0]["s"], got[0]["day"], got[0]["id"]), zlib.compress(k0.jline(got), 1)))
                offset += 10
                if len(page) < 10:
                    break
        rows.sort(key=lambda r: r[0])
        assert len({r[0] for r in rows}) == len(rows), "BLOCKED: an event listed twice"
        out("%s: %d dates, %d events followed; not followed so far %s; %.0f s" % (
            label, len(days), len(rows), dict(sorted(why.items())), time.monotonic() - t0))
        for name in sorted({r[0][0] for r in rows}):
            mine = [json.loads(zlib.decompress(raw)) for key, raw in rows if key[0] == name]
            a, b = (date.fromisoformat(mine[i][0]["day"]) for i in (0, -1))
            archive, pages = src.reports(name, label, a - timedelta(6), b + timedelta(1))
            assert None not in pages, "a kept reply that is not the archive's page"
            sums["reports of " + archive] += 1
            st = wx.Station(name)
            for t, raw in routine(archive, name, pages):
                st.add(t, raw)
            for e, conditions, won in mine:
                got, n, asked = taken(e, conditions, src)
                kept = candidates(e, got, st, model)
                i, j = bisect.bisect_left(st.ts, e["a"]), bisect.bisect_left(st.ts, e["b"])
                low = wx.degree(st.low(e["a"], e["b"]), e["f"]) if j > i else None
                w[0].line(dict({k: e[k] for k in ("id", "slug", "day", "s", "f", "a", "b", "m", "site")}, period=label,
                               fills=n, inside=len(got), reports=j - i, low=low))
                w[1].line({"id": e["id"], "won": won})
                w[2].line({"id": e["id"], "day": e["day"], "period": label, "s": name, "f": e["f"], "a": e["a"],
                           "b": e["b"], "site": e["site"], "c": kept})
                sums.update(events=1, fills=n, pages=asked, inside=len(got), kept=len(kept), bare=j == i)
        out("%s: read to %s; %d fills of %d events, %.0f s" % (label, days[-1], sums["fills"], sums["events"],
                                                              time.monotonic() - t0))
    return dict(sums, reasons=dict(sorted(why.items())), sha256={x: y.done() for x, y in zip(FILES, w)})


def jsonl(root, name):
    with open(os.path.join(root, name), "rb") as fh:
        for ln in fh:
            yield json.loads(ln)


# ---- the rule over them, the units and the reading (TZ-81a section 1) ------------------------------------------------


def purchases(rec, h0=wx.H0, h1=24, edge=wx.EDGE, cap=wx.CAP, least=wx.LEAST, own=False, late=False, after=0):
    """The rule's purchases on one event: the first fill of a market's side, of `least` shares or more - the venue's own
    least order - that took an ask at the least price or more and `edge` or more under the odds in force, from h0 local
    to h1; `after` seconds or more behind the first where a barred term asks it; `cap` shares at most. [market, side,
    second, price, shares], prices and shares in millionths."""
    got, first = {}, {}
    for t, place, side, p, z, bought, soon, five in rec["c"]:
        key, odds = (place, side), five if late else soon
        if key in got or (own and not bought) or odds - p < edge or z < least * ONE or not \
                rec["a"] + h0 * 3600 <= t < min(rec["b"], rec["a"] + h1 * 3600):
            continue
        if t >= first.setdefault(key, t) + after:
            got[key] = [place, side, t, p, min(z, cap * ONE)]
    return [got[k] for k in sorted(got)]


def money(p, n, won, rate=RATE):
    """What n millionths of a share bought at p millionths of a dollar and held to settlement bring, in dollars."""
    p = Fr(p, ONE)
    return Fr(n, ONE) * ((1 if won else 0) - p - rate * p * (1 - p))


def book_of(recs, answers, rate=RATE, **terms):
    """{(period, date): [purchases, won, shares, money]} over the events' records."""
    book = {}
    for r in recs:
        for place, side, _t, p, n in purchases(r, **terms):
            won = (answers[r["id"]] == place) == (side == 0)
            b = book.setdefault((r["period"], r["day"]), [0, 0, Fr(0), Fr(0)])
            b[0], b[1], b[2], b[3] = b[0] + 1, b[1] + won, b[2] + Fr(n, ONE), b[3] + money(p, n, won, rate)
    return book


def units_of(book, periods):
    """The units in the order of their dates: within a period, dates are taken one after another until they hold
    BUYS_MIN purchases, and those are one unit; what a period's last dates leave short is none. [period, first date,
    last date, purchases, won, shares, money]."""
    units = []
    for label, days in periods:
        cur = None
        for d in days:
            b = book.get((label, d.isoformat()))
            if b is None:
                continue
            cur = cur or [label, d.isoformat(), None, 0, 0, Fr(0), Fr(0)]
            cur[2] = d.isoformat()
            cur[3:] = [x + y for x, y in zip(cur[3:], b)]
            if cur[3] >= wx.BUYS_MIN:
                units.append(cur)
                cur = None
    return units


def value(unit):
    return unit[6] / unit[5]


def reading_of(units):
    """(reading, t against 0, t against a cent, the critical t): EARN, NO EARN or UNDECIDABLE, the unit's own arithmetic
    (wx.t_of) over the units' money a share; fewer than UNITS_MIN units are not tested."""
    means = [value(u) for u in units]
    if len(means) < UNITS_MIN:
        return "UNDECIDABLE", None, None, None
    up, down, crit = wx.t_of(means), wx.t_of(means, wx.DELTA), CRIT[len(means)]
    return "EARN" if up >= crit else "NO EARN" if down <= -crit else "UNDECIDABLE", up, down, crit


def lately(units, label):
    """The mean money a share of one period's units, None where it has none."""
    means = [value(u) for u in units if u[0] == label]
    return sum(means, Fr(0)) / len(means) if means else None


def decision_of(reading, late):
    """TZ-81a section 1.5's row, by the reading and the last period's mean."""
    if reading == "EARN":
        return "THE ROBOT'S TZ" if late is not None and late > wx.DELTA else "THE PAPER RUN'S FIRST LOOK"
    return {"NO EARN": "THE PAPER RUN STOPS", "UNDECIDABLE": "THE PAPER RUN GOES ON"}[reading]


BARRED = (("the taker's own side alone", {"own": True}), ("odds five minutes late", {"late": True}),
          ("a purchase a minute later", {"after": 60}), ("5 cents under the odds", {"edge": 50000}),
          ("15 cents", {"edge": 150000}), ("20 cents", {"edge": 200000}), ("08:00 to 16:00", {"h0": 8, "h1": 16}),
          ("from 20:00", {"h0": 20}), ("50 shares at most", {"cap": 50}), ("200 shares at most", {"cap": 200}),
          ("fills of any size", {"least": 0}), ("the old fee, 0.05", {"rate": Fr(5, 100)}))


def within(row, low):
    """Whether a range of an event holds a whole degree."""
    return low is not None and (row[0] is None or low >= row[0]) and (row[1] is None or low <= row[1])


def line_of(book, units):
    n, won = sum(b[0] for b in book.values()), sum(b[1] for b in book.values())
    shares, dollars = sum((b[2] for b in book.values()), Fr(0)), sum((b[3] for b in book.values()), Fr(0))
    means = [value(u) for u in units]
    text = "%d purchases, %d won, %s a share pooled, %s USD in all, %d units" % (
        n, won, dec(dollars / shares, 4) if shares else "-", dec(dollars, 2), len(units))
    if len(means) >= 2:
        text += ", mean %s, t %.3f, %d above 0" % (dec(sum(means, Fr(0)) / len(means), 4), wx.t_of(means),
                                                  sum(m > 0 for m in means))
    return text


def score_doc(root, periods):
    """The reading's document, and the lines that say it."""
    answers = {r["id"]: r["won"] for r in jsonl(root, FILES[1])}
    recs = list(jsonl(root, FILES[2]))
    assert len(answers) == len(recs) and all(r["id"] in answers for r in recs), "events and answers differ"
    book = book_of(recs, answers)
    units = units_of(book, periods)
    reading, up, down, crit = reading_of(units)
    last = periods[-1][0]
    late = lately(units, last)
    say = ["UNIT %d %s, %s to %s: %d purchases, %d won, %s shares, %s USD, %s a share" % (
        i, u[0], u[1], u[2], u[3], u[4], dec(u[5], 2), dec(u[6], 4), dec(value(u), 4)) for i, u in enumerate(units, 1)]
    say.append("RULE %s" % line_of(book, units))
    for label, _days in periods:
        part = {k: b for k, b in book.items() if k[0] == label}
        say.append("PERIOD %s: %s" % (label, line_of(part, [u for u in units if u[0] == label])))
    for name, terms in BARRED:
        other = book_of(recs, answers, **terms)
        say.append("BARRED %s: %s" % (name, line_of(other, units_of(other, periods))))
    events = list(jsonl(root, FILES[0]))
    for name in sorted({r["site"] for r in recs}):
        there = [r for r in events if r["site"] == name]
        mine = book_of([r for r in recs if r["site"] == name], answers)
        say.append("BARRED settled by %s: the routine low its answer in %d of %d events; %s" % (
            name, sum(within(r["m"][answers[r["id"]]], r["low"]) for r in there), len(there),
            line_of(mine, units_of(mine, periods))))
    for name in sorted({r["s"] for r in recs}):
        mine = book_of([r for r in recs if r["s"] == name], answers)
        if mine:
            say.append("BARRED %s: %s" % (name, line_of(mine, []).rpartition(",")[0]))
    say.append("over %d units: mean %s a share; t against 0 %s, against 0.01 %s; critical t %s at 1/%d" % (
        len(units), "-" if up is None else dec(sum((value(u) for u in units), Fr(0)) / len(units), 6),
        *("-" if x is None else "%.6f" % x for x in (up, down, crit)), ALPHA_INV))
    say.append("the units of %s: mean %s a share" % (last, "-" if late is None else dec(late, 6)))
    say.append("READING %s; %s" % (reading, decision_of(reading, late)))
    doc = {"reading": reading, "decision": decision_of(reading, late), "t": up, "t_cent": down, "crit": crit,
           "late": None if late is None else k0.fr_text(late), "say": say,
           "units": [u[:5] + [k0.fr_text(u[5]), k0.fr_text(u[6])] for u in units]}
    return doc, say


# ---- modes -----------------------------------------------------------------------------------------------------------


def the_model():
    return wx.Model(os.path.join(HERE, wx.MODEL[0]), wx.MODEL[1])


def mode_probe():
    """G-PROBE: an event's page, its fills, and a day of reports from each archive, of 2026-12-10, read already. One
    archive that serves is enough: a station's reports are asked of both (gather)."""
    k0.floor_check()
    net, day = Net(), date(2026, 12, 10)
    page = k0.jloads(net.get(events_url(day, 0)))
    got = [e for e in (past_event(doc, day) for doc in page) if not isinstance(e, str)]
    assert got, "BLOCKED: G-PROBE: no event of %s read" % day
    out("PROBE events: %d of %d listed followed" % (len(got), len(page)))
    fills = k0.jloads(net.get(fills_url(got[0][1], None)))["data"]
    sides = {x for _place, ids in got[0][1].values() for x in ids}
    assert fills and all(str(x["token_id"]) in sides for x in fills), "BLOCKED: G-PROBE: fills"
    out("PROBE fills: %d of one event, each of a side its document names" % len(fills))
    served = []
    for archive in ARCHIVES:
        try:
            pages = [lines_of(u, k0.Net.get(net, u)) for u in report_urls(archive, "EGLC", day, day)]
            n = len(routine(archive, "EGLC", pages)) if None not in pages else 0
        except AssertionError as exc:
            n, pages = 0, str(exc)[:200]
        out("PROBE %s: %d of the 48 routine reports of London City%s" % (archive, n, "" if n else ", %s" % pages))
        if n >= 40:
            served.append(archive)
    assert served, "BLOCKED: G-PROBE: neither archive serves this host"
    st = k0.load_state()
    st["probe"] = served
    k0.save_state(st)
    out("G-PROBE PASS: events, fills and %d of 2 archives: %s" % (len(served), ", ".join(served)))


def compare(book, expected):
    """(days equal, days, purchases apart, lines): each day's purchases and shares, and its dollars to a hundredth of a
    cent, against the Architect's."""
    equal, apart, lines = 0, 0, []
    want = [ln.split() for ln in expected.strip().splitlines()]
    for day, n, shares, dollars in want:
        b = book.get((REHEARSAL[0][0], day), [0, 0, Fr(0), Fr(0)])
        same = b[0] == int(n) and abs(b[2] - Fr(shares)) <= Fr(1, 10000) and abs(b[3] - Fr(dollars)) <= Fr(1, 10000)
        equal, apart = equal + same, apart + abs(b[0] - int(n))
        lines.append("REHEARSAL %s: %d purchases, %s shares, %s USD; the Architect's %s, %s, %s: %s" % (
            day, b[0], dec(b[2], 4), dec(b[3], 4), n, shares, dollars, "equal" if same else "DIFFERENT"))
    return equal, len(want), apart, lines


def mode_rehearse():
    """G-REHEARSAL: the sixteen days, read already, through every step of `read`; the rule's purchases a day against the
    Architect's other implementation's. The archives may add a late report, so not every day need agree."""
    k0.floor_check()
    st = k0.load_state()
    assert st.get("probe"), "BLOCKED: no G-PROBE PASS recorded"
    src = Source(k0.Sink(os.path.join(REH, RAW)), Net())
    os.makedirs(REH, exist_ok=True)
    got = read_days(REHEARSAL, src, REH, the_model())
    out("rehearsal: %s; %d requests, %d replayed" % (json.dumps(got, sort_keys=True), src.i, src.kept))
    answers = {r["id"]: r["won"] for r in jsonl(REH, FILES[1])}
    equal, days, apart, lines = compare(book_of(jsonl(REH, FILES[2]), answers), EXPECTED)
    for ln in lines:
        out(ln)
    ok = got["events"] == REH_EVENTS and equal >= REH_EQUAL and apart <= REH_APART
    out("G-REHEARSAL %s: %d of %d events, %d of %d days equal, %d purchases apart" % (
        "PASS" if ok else "FAIL", got["events"], REH_EVENTS, equal, days, apart))
    assert ok, "BLOCKED: G-REHEARSAL"
    st["rehearse"] = {"at": k0.utc(time.time()), "equal": equal}
    k0.save_state(st)


def mode_read():
    """G-READ: the past days, every reply kept before it is used; a run ended early is run again and goes on."""
    k0.floor_check()
    st = k0.load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    net = Net()
    src = Source(k0.Sink(os.path.join(RUN, RAW)), net)
    got = read_days(PERIODS, src, RUN, the_model())
    out("read: %s" % json.dumps(got, sort_keys=True))
    out("requests %s, retries %s; %d replies replayed" % (dict(net.count), dict(net.retries), src.kept))
    assert got["bare"] <= got["events"] // 100, "BLOCKED: G-READ: %d events without a report" % got["bare"]
    st["read"] = dict(got, at=k0.utc(time.time()))
    k0.save_state(st)
    out("G-READ PASS: %d events, %d fills, %d events without a report" % (got["events"], got["fills"], got["bare"]))


def mode_reread():
    """DETERMINISM: the three files again from the kept replies alone."""
    st = k0.load_state()
    got = read_days(PERIODS, Source(k0.Sink(os.path.join(RUN, RAW))), REREAD, the_model())
    same = sum(got["sha256"][x] == st["read"]["sha256"][x] == k0.sha256_file(os.path.join(RUN, x)) for x in FILES)
    assert same == len(FILES), "DETERMINISM FAIL: %d of %d" % (same, len(FILES))
    st["reread"] = k0.utc(time.time())
    k0.save_state(st)
    out("DETERMINISM PASS: %d of %d files from the kept replies, byte for byte" % (same, len(FILES)))


def answer_gate(st):
    """No answer of the past days is read before their files are on disk under their recorded SHA-256, the rehearsal and
    the second reading have passed, and this file's commit is on origin."""
    assert st.get("rehearse") and st.get("read") and st.get("reread"), "BLOCKED: a PASS before the score is missing"
    for name in FILES:
        assert k0.sha256_file(os.path.join(RUN, name)) == st["read"]["sha256"][name], "BLOCKED: %s is another" % name
    head = k0.git("rev-parse", "HEAD", tree=WT)
    remote = k0.git("ls-remote", "origin", "refs/heads/" + BRANCH, tree=k0.PRIMARY).split("\t")[0]
    committed = subprocess.run(["git", "-C", WT, "show", "HEAD:research/" + PYFILE], capture_output=True,
                               check=True).stdout
    assert remote == head and k0.sha256_bytes(committed) == k0.sha256_file(os.path.join(HERE, PYFILE)), \
        "BLOCKED: this file's commit is not on origin"
    out("answer gate: the files as recorded, both passes, HEAD %s on origin" % head)
    return head


def mode_score():
    answer_gate(k0.load_state())
    doc, say = score_doc(RUN, PERIODS)
    for ln in say:
        out(ln)
    k0.write_once(os.path.join(RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")


def mode_pack():
    st = k0.load_state()
    head = answer_gate(st)
    os.makedirs(k0.RELEASE_DIR, exist_ok=True)
    assets = []
    for root, tail in ((RUN, ""), (REH, "rehearsal-")):
        for name in FILES + (RAW,) + (("score.json",) if root == RUN else ()):
            asset = "tz81a-%s%s%s" % (tail, name, "" if name.endswith((".gz", ".json")) else ".gz")
            path, dest = os.path.join(root, name), os.path.join(k0.RELEASE_DIR, asset)
            if asset.endswith(".jsonl.gz") and name != RAW:
                k0.gz_file_once(path, dest)
            elif not os.path.exists(dest):
                os.link(path, dest)
            assets.append({"asset": asset, "bytes": os.path.getsize(dest), "sha256": k0.sha256_file(dest)})
            out("asset %-32s %11d bytes sha256 %s" % (asset, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": TAG, "commit": head, "repo": k0.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(k0.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(k0.RELEASE_NOTES, (
        "TZ-81a: WX1's rule on past days no one has read - Polymarket's lowest-temperature events dated 2026-04-22 to "
        "2026-08-29 and 2026-10-28 to 2026-11-15, their answers, the fills the rule could take, the score, every reply "
        "they rest on, and the same of the rehearsal, 2026-12-01 to 2026-12-16. Instrument research/%s at %s. A reply "
        "is one gzip member of one JSON line: url, bytes, sha256, body; before a station's reports a line names the "
        "archive that gave them.\n" % (PYFILE, head)).encode("utf-8"))
    st["pack"] = {"set_sha256": k0.sha256_file(k0.RELEASE_SET), "commit": head}
    k0.save_state(st)
    out("PACK: %d assets, %d bytes" % (len(assets), doc["bytes_total"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------

ST_ROOT = WORK + "/selftest"
MAYDAY, FALL = date(2026, 5, 5), date(2026, 11, 5)
ST_PERIODS = (("first", dates("2026-05-05", "2026-05-06")), ("second", dates("2026-11-05", "2026-11-05")))


def st_report(name, t):
    """The world's report of a station at a second, labelled as Ogimet labels it, or None: London City's at :20 and :50,
    New York's at :51; 15 degrees at noon falling half a degree an hour, a special at 17:05."""
    zone = wx.STATIONS[name][0]
    d = date(1970, 1, 1) + timedelta((t - 43200) // 86400)
    a = max(x for x in (wx.bounds(zone, d + timedelta(i))[0] for i in (0, 1, 2)) if x <= t)
    h, stamp = (t - a) / 3600, time.strftime("%d%H%MZ", time.gmtime(t))
    deg = 15 - abs(h - 12) / 2
    if t - a == 17 * 3600 + 300:
        return "SPECI %s %s 24010KT 9999 SCT030 M05/M06 Q1012=" % (name, stamp)
    if name == "EGLC" and t % 3600 in (1200, 3000):
        return "METAR EGLC %s AUTO 24010KT 9999 SCT030 %02d/02 Q1012=" % (stamp, int(deg))
    if name == "KLGA" and t % 3600 == 3060:
        return "METAR KLGA %s 31012KT 10SM FEW250 %02d/M05 A3010 RMK AO2 T0%03d1050=" % (stamp, int(deg), int(deg * 10))
    return None


def st_doc(i, city, day, source, lows, won, fahrenheit=False, **over):
    """An event of eleven ranges or fewer as gamma serves it, market `won` resolved Yes."""
    unit, step, markets = "F" if fahrenheit else "C", 2 if fahrenheit else 1, []
    for k, lo in enumerate(lows):
        title = "%d°%s or below" % (lows[1] - 1, unit) if lo is None else "%d°%s or higher" % (lo, unit) \
            if k == len(lows) - 1 else "%d-%d°F" % (lo, lo + 1) if step == 2 else "%d°C" % lo
        markets.append({"groupItemTitle": title, "outcomes": '["Yes", "No"]', "conditionId": "c%d-%d" % (i, k),
                        "clobTokenIds": '["%d%d0", "%d%d1"]' % (i, k, i, k), "feesEnabled": True, "closed": True,
                        "feeSchedule": {"exponent": 1, "rate": 0.01, "takerOnly": True},
                        "outcomePrices": '["1", "0"]' if k == won else '["0", "1"]'})
    slug = "lowest-temperature-in-%s-on-%s-%d-2026" % (city, day.strftime("%B").lower(), day.day)
    return dict({"id": str(i), "slug": slug, "resolutionSource": source, "markets": markets[::-1]}, **over)


WU = "https://www.wunderground.com/history/daily/gb/london/EGLC"
WG = "https://www.weather.gov/wrh/timeseries?site=klga"
AW = "https://aviationweather.gov/api/data/metar?ids=EGLC&format=raw&date=2026-11-06T02:00:00Z&hours=30"
C_LOWS, F_LOWS = (None, 6, 7, 8, 9, 10, 11), (None, 44, 46, 48, 50, 52)


class StNet:
    """The self-test's network: every page of its world by the request asked, newest fill first, and a count; a host of
    `out_of` refuses every request."""

    def __init__(self, docs, fills, out_of=()):
        self.docs, self.fills, self.out_of, self.asked = docs, fills, tuple(out_of), []

    def get(self, url):
        assert not url.startswith(self.out_of), "BLOCKED: answered 501: "
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        q = {k: v[0] for k, v in urllib.parse.parse_qs(parts.query).items()}
        if url.startswith(GAMMA):
            page = [d for day, d in self.docs if q["end_date_min"].startswith(day.isoformat())]
            return json.dumps(page[int(q["offset"]):int(q["offset"]) + 10]).encode()
        if url.startswith(DATA):
            rows = sorted((f for f in self.fills if f["condition_id"] in q["condition"].split(",")),
                          key=lambda f: -f["timestamp"])
            at = int(q.get("cursor") or 0)
            more = str(at + 2) if at + 2 < len(rows) else None
            return json.dumps({"data": rows[at:at + 2], "pagination": {"next_cursor": more}}).encode()
        name = q.get("icao") or {"LGA": "KLGA"}.get(q["station"], q["station"])
        a = calendar.timegm(time.strptime(q["begin"], "%Y%m%d%H%M") if "begin" in q else tuple(
            int(q[k]) for k in ("year1", "month1", "day1")) + (0, 0, 0))
        b = calendar.timegm(time.strptime(q["end"], "%Y%m%d%H%M")) + 60 if "end" in q else calendar.timegm(tuple(
            int(q[k]) for k in ("year2", "month2", "day2")) + (0, 0, 0))
        rows = [(t, r) for t in range(a, b, 300) for r in (st_report(name, t),) if r] + \
               [(t, r) for t in range(a + 60, b, 3600) for r in (st_report(name, t + 3000),) if r and name == "KLGA"]
        rows = sorted((t if name == "EGLC" or "SPECI" in r else t + 3000, r) for t, r in rows)
        if "icao" in q:
            return "".join("%s,%s,%s\n" % (name, time.strftime("%Y,%m,%d,%H,%M", time.gmtime(t)), r)
                           for t, r in rows).encode()
        first = [x for x in rows if x[0] % 3600 in (3000, 3060)]
        rows = first if q["report_type"] == "3" else [x for x in rows if x not in first]
        return ("station,valid,metar\n" + "".join("%s,%s,%s\n" % (q["station"], time.strftime(
            "%Y-%m-%d %H:%M", time.gmtime(t)), r.partition(" ")[2].rstrip("=")) for t, r in rows)).encode()


def mode_selftest():
    with k0_own():
        k0.mode_selftest()
    n = [0]
    if os.path.exists(ST_ROOT):
        shutil.rmtree(ST_ROOT)

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args):
        try:
            fn(*args)
        except (AssertionError, k0.GuardError) as exc:
            return str(exc) or "refused"
        return ""
    ok("BLOCKED" in says(load_file, WX[0], "0" * 64) and (k0.NUMBER, k0.WORK, k0.TAG, k0.TRIES) == (
        "TZ-81a-", WORK, TAG, TRIES),
       "a committed file at another hash refused; TZ-56a's instrument is this TZ's")
    # the days, the lags and the critical values
    spring, autumn = PERIODS[0][1], PERIODS[1][1]
    every = {d.isoformat() for d in spring + autumn}
    ok((len(spring), len(autumn), len(REHEARSAL[0][1]), len(every)) == (122, 18, 16, 140) and
       not every & set(READ_ALREADY) and max(spring) < date(2026, 8, 30) and
       date(2026, 10, 27) < min(autumn) < max(autumn) < date(2026, 11, 16),
       "the past days, none read already")
    ok(sorted(LAG) == sorted(wx.STATIONS) and all(0 <= v <= 1347 for v in LAG.values()), "a lag a station")
    crit = [CRIT[k] for k in sorted(CRIT)]
    ok(sorted(CRIT) == list(range(20, 151)) and crit == sorted(crit, reverse=True) and all(
        0 <= CRIT[k] - v < 2e-9 for k, v in ((30, 3.0380467448491750), (46, 2.9520791273444186),
                                             (55, 2.9269649641151638))), "the critical values, three of them TZ-75's")
    # the events
    a, b = wx.bounds("Europe/London", MAYDAY)
    doc = st_doc(7, "london", MAYDAY, WU, C_LOWS, 4)
    e, conditions, won = past_event(doc, MAYDAY)
    ok((e["s"], e["f"], e["a"], e["b"], won, e["m"][0], e["m"][-1], e["site"]) == (
        "EGLC", False, a, b, 4, [None, 5], [11, None], "www.wunderground.com") and
       conditions["c7-4"] == [4, {"740": 0, "741": 1}] and len(conditions) == 7, "an event, its sides and its answer")
    v2 = json.loads(json.dumps(doc))
    v2["markets"][0]["positionIds"] = ["91", "92"]
    ok(past_event(v2, MAYDAY)[1]["c7-6"] == [6, {"760": 0, "761": 1, "91": 0, "92": 1}],
       "a Protocol V2 market's positions")
    sites = [past_event(st_doc(1, "x", MAYDAY, s, C_LOWS, 1), MAYDAY) for s in (WU, WG, AW, None, WU[:-4] + "ZSJN")]
    ok([x if isinstance(x, str) else x[0]["s"] for x in sites] == ["EGLC", "KLGA", "EGLC", "source", "station"],
       "the three sites that settled these markets, and none")
    void = st_doc(1, "london", MAYDAY, WU, C_LOWS, 1)
    void["markets"][0]["outcomePrices"] = '["0.5", "0.5"]'
    ok([past_event(d, MAYDAY) for d in (void, st_doc(1, "london", FALL, WU, C_LOWS, 1), st_doc(
        1, "london", MAYDAY, WU, C_LOWS, 1, slug="arch-lowest-temperature-in-london-on-may-5-2026"), st_doc(
        1, "london", MAYDAY, WU, (None, 6, 8, 9), 1))] == ["answer", "date", "slug", "ranges"],
       "what is no event of the set")
    # the archives
    spans = [urllib.parse.parse_qs(urllib.parse.urlsplit(u).query)
             for u in report_urls("ogimet", "EGLC", MAYDAY, date(2026, 6, 5))]
    ok([(q["begin"][0], q["end"][0]) for q in spans] == [
        ("202605050000", "202606032359"), ("202606040000", "202606052359")], "Ogimet's spans, thirty days at most")
    urls = list(report_urls("iowa state", "KLGA", MAYDAY, MAYDAY))
    ok(len(urls) == 2 and "station=LGA&" in urls[0] and "day2=6" in urls[1] and urls[1].endswith("report_type=4"),
       "Iowa State's two requests")
    og, ia = (next(report_urls(x, "EGLC", MAYDAY, MAYDAY)) for x in ("ogimet", "iowa state"))
    ok(lines_of(og, b"EGLC,2026,05,05,00,20,METAR EGLC 050020Z 12/02=\n#x\n") == [
        [a + 4800, "METAR EGLC 050020Z 12/02="]] and
       lines_of(ia, b"station,valid,metar\nEGLC,2026-05-05 00:20,EGLC 050020Z 12/02\n") == [
           [a + 4800, "EGLC 050020Z 12/02"]] and
       lines_of(og, b"#Sorry, Your quota limit for slow queries rate has been reached") is None and
       lines_of(ia, b"<html>") is None and lines_of(ia, b"station,valid,metar\n") == [], "each archive's page")
    rows = [[k * 1800 + 1200, "METAR"] for k in range(40)] + [[300, "SPECI X"]]
    ok(len(routine("ogimet", "EGLC", [rows])) == 40 and
       len(routine("iowa state", "EGLC", [rows[:20], rows[20:]])) == 40 and
       routine("iowa state", "KLGA", [rows[:3], rows[3:]]) == rows[:3], "routine reports by label, by minute, by type")
    page, waits = b"EGLC,2026,05,05,00,20,METAR EGLC 050020Z 12/02=\n", []

    class Reply:
        status, headers = 200, {}

        def __init__(self, body):
            self.read = lambda: body

        def __enter__(self):
            return self

        def __exit__(self, *_x):
            return False

    def net_of(*said):
        """The run's own request function over a list of answers, a status or a body each, the last for ever."""
        said = list(said)

        def opener(r, timeout):
            x = said.pop(0) if len(said) > 1 else said[0]
            if isinstance(x, int):
                raise urllib.error.HTTPError(r.full_url, x, "", {}, io.BytesIO(b""))
            return Reply(x)
        return Net(sleep=waits.append, opener=opener)
    with contextlib.redirect_stdout(io.StringIO()):
        served = [net_of(*x).get(og) for x in ((b"#Sorry", page), (501, 403, page), (429, page))]
        rests = waits.count(REST_S)
        last = net_of(*[418] * 9, b"[]").get(GAMMA + "/events")
        never = [says(net_of(*x).get, u) for x, u in (((501,), og), ((b"#Sorry",), og), ((418,), GAMMA + "/events"))]
    ok(served == [page] * 3 and rests == 3 and last == b"[]" and
       [x[-16:] for x in never] == [" refused 3 times", " refused 3 times", "refused 10 times"],
       "a refusal of any status, and a page that is none, waited out and asked again, and never taken for a reply")
    # the archives' order
    calls = []

    def asks(ia_hours, og_hours):
        """An archive's stand-in for London City on one date: its reports of so many hours, or None, its refusal."""
        def get(url):
            calls.append("ia" if url.startswith(IEM) else "og")
            h = ia_hours if url.startswith(IEM) else og_hours
            assert h is not None, "BLOCKED: answered 501: "
            if url.startswith(IEM):
                return ("station,valid,metar\n" + "".join("EGLC,2026-05-05 %02d:20,EGLC 12/02\n" % x for x in range(
                    h) if url.endswith("3"))).encode()
            return b"".join(b"EGLC,2026,05,05,%02d,20,METAR EGLC 12/02=\n" % x for x in range(h))
        return get
    found = []
    with contextlib.redirect_stdout(io.StringIO()):
        for hours in ((24, 24), (22, 24), (21, 24), (21, 20), (21, None), (None, 3), (0, 24)):
            calls.clear()
            found.append((gather(asks(*hours), "EGLC", MAYDAY, MAYDAY)[0], "".join(calls)))
        calls.clear()
        none = says(gather, asks(None, None), "EGLC", MAYDAY, MAYDAY)
    ok(found == [("iowa state", "iaia"), ("iowa state", "iaia"), ("ogimet", "iaiaog"), ("iowa state", "iaiaog"),
                 ("iowa state", "iaiaog"), ("ogimet", "iaog"), ("ogimet", "iaiaog")],
       "Iowa State's reports where they stand in nine tenths of the hours, else the fuller archive's")
    ok("neither archive" in none and "".join(calls) == "iaog" * ROUNDS,
       "both archives asked again, three rounds at most")
    zero = calendar.timegm(MAYDAY.timetuple())
    ok([share_of([[zero + 3600 * h, ""] for h in hh], MAYDAY, MAYDAY) for hh in ((), (0, 0, 23), (-1, 24))] == [
        0, Fr(2, 24), 0], "the hours that hold a report")
    # a world of two periods, two cities, both archives
    def fill(i, k, side, buy, t, p, z=10.0):
        return {"condition_id": "c%d-%d" % (i, k), "token_id": "%d%d%d" % (i, k, side), "timestamp": t, "price": p,
                "size": z, "side": "BUY" if buy else "SELL"}
    ny, nyb = wx.bounds("America/New_York", FALL)
    docs = [(MAYDAY, st_doc(20 + i, "hong-kong", MAYDAY, None, C_LOWS, 1)) for i in range(10)] + [
            (MAYDAY, st_doc(1, "london", MAYDAY, WU, C_LOWS, 4)),
            (MAYDAY + timedelta(1), st_doc(3, "london", MAYDAY + timedelta(1), WU, C_LOWS, 4)),
            (FALL, st_doc(4, "nyc", FALL, WG, F_LOWS, 3, True))]
    fills = [fill(1, 0, 1, True, a + 16 * 3600, 0.5), fill(1, 0, 1, True, a + 16 * 3600 + 1, 0.4),
             fill(1, 1, 0, False, a + 17 * 3600, 0.75, 7.5), fill(1, 2, 1, True, a + 17 * 3600, 0.3, 4.9),
             fill(1, 2, 1, True, a + 18 * 3600, 0.3000004, 200.0), fill(1, 3, 1, True, a + 15 * 3600 + 3599, 0.3),
             fill(1, 5, 1, True, a + 7 * 3600, 0.3), fill(1, 5, 1, True, b, 0.3), fill(1, 6, 1, True, b - 1, 0.04),
             fill(3, 0, 1, True, a + 41 * 3600, 0.5), fill(4, 0, 1, True, ny + 20 * 3600, 0.5, 60.0)]
    got = {}
    for archive, refused in (("ogimet", (IEM,)), ("iowa state", (OGIMET,))):
        root, model = "%s/%s" % (ST_ROOT, archive[:4]), the_model()
        net = StNet(docs, fills, refused)
        os.makedirs(root, exist_ok=True)
        src = Source(k0.Sink(os.path.join(root, RAW)), net)
        first = read_days(ST_PERIODS, src, root, model)
        again = read_days(ST_PERIODS, Source(k0.Sink(os.path.join(root, RAW))), root + "-again", model)
        ok(first == again and len(net.asked) == src.live - 2 and first["reasons"] == {"source": 10} and
           [first[k] for k in ("events", "fills", "inside", "bare", "reports of " + archive)] == [3, 11, 9, 0, 2],
           "read, and read again from its kept replies, its reports from the archive that serves")
        got[archive] = list(jsonl(root, FILES[2]))
    sink = k0.Sink(ST_ROOT + "/cut")
    sink.append(0, "the archive of EGLC, first", b"ogimet")
    net = StNet(docs, fills)
    src = Source(sink, net)
    name, pages = src.reports("EGLC", "first", MAYDAY, MAYDAY)
    ok((name, len(pages), src.i, src.live) == ("ogimet", 1, 2, 1) and net.asked[0].startswith(OGIMET) and
       len(routine(name, "EGLC", pages)) == 48, "a run ended after an archive was named goes on with that one")
    ok(got["ogimet"] == got["iowa state"], "either archive's reports make the same candidates")
    ok([(r["site"][4:11], r["low"], r["reports"]) for r in jsonl(ST_ROOT + "/ogim", FILES[0])] == [
        ("wunderg", 9, 48), ("wunderg", 9, 48), ("weather", 48, 24)] and
       [within(row, 9) for row in ([None, 8], [None, 9], [9, 9], [10, None], [9, None], [10, 11])] == [
           False, True, True, False, True, False] and not within([None, None], None),
       "each day's lowest routine report, and the range that holds it")
    one, three, four = got["ogimet"]
    ok([[c[0] - a] + c[1:6] for c in one["c"]] == [
        [57599, 3, 1, 300000, 10 * ONE, 1], [57600, 0, 1, 500000, 10 * ONE, 1], [57601, 0, 1, 400000, 10 * ONE, 1],
        [61200, 2, 1, 300000, 4900000, 1], [61200, 1, 1, 250000, 7500000, 0], [64800, 2, 1, 300000, 200 * ONE, 1]],
       "the fills in time order, a sale of the other side as this side's ask, the first of a second first")
    # the odds in force
    st, model = wx.Station("EGLC"), the_model()
    for t in range(a - 6 * 86400, b, 600):
        raw = st_report("EGLC", t)
        if raw and raw.startswith("METAR"):
            st.add(t, raw)
    e1, last = past_event(docs[10][1], MAYDAY)[0], a + 17 * 3600 + 1200
    full = wx.undercut(st, model, last, a, b, False)
    edge = last + LAG["EGLC"] + SOON_S
    ok(odds_at(e1, st, model, {}, edge, SOON_S) == full and odds_at(e1, st, model, {}, edge - 1, SOON_S) == wx.undercut(
        st, model, last - 1800, a, b, False) and odds_at(e1, st, model, {}, edge, LATE_S) == wx.undercut(
        st, model, last - 1800, a, b, False), "a report's odds from its public second on, and not a second before")
    ok(odds_at(e1, st, model, {}, a + 60, SOON_S) is None and
       odds_at(e1, st, model, {}, st.ts[-1] + wx.STALE_S + 1, SOON_S) is None,
       "no odds before the day's first report, nor of one two hours old")
    other = wx.Station("EGLC")
    for t in st.ts:
        other.add(t, "METAR EGLC 010000Z 24010KT 9999 SCT030 M09/M10 Q1012" if t > last else st_report("EGLC", t))
    ok(odds_at(e1, other, model, {}, edge, SOON_S) == full, "every later report changed: the same odds")
    other.add(last, "METAR EGLC 010000Z 24010KT 9999 SCT030 03/02 Q1012")
    ok(odds_at(e1, other, model, {}, edge, SOON_S) != full, "the last readable report changed: other odds")
    yes = [side_odds(full, row, 0) for row in e1["m"]]
    ok(sum(yes) == ONE and all(side_odds(full, row, 1) == ONE - y for row, y in zip(e1["m"], yes)) and
       side_odds(None, e1["m"][0], 0) == -1, "the ranges share out the odds; the other side has the rest")
    near = [[edge, 0, 1, ONE - yes[0] - under, 10 * ONE, 1] for under in (WIDE - 1, WIDE)]
    ok([c[:6] for c in candidates(e1, near, st, model)] == near[1:], "a fill five cents under kept, one nearer not")
    # the rule
    def buys(rec, **terms):
        return [(x[0], x[1], x[2] - rec["a"], x[3], x[4]) for x in purchases(rec, **terms)]
    ok(buys(one) == [(0, 1, 57600, 500000, 10 * ONE), (1, 1, 61200, 250000, 7500000), (2, 1, 64800, 300000, 10 * ONE)],
       "the first of a side from 16:00 on, five shares or more, ten at most")
    ok(buys(one, own=True) == [buys(one)[0], buys(one)[2]] and
       buys(one, h0=8, h1=16) == [(3, 1, 57599, 300000, 10 * ONE)] and buys(one, cap=200)[2][4] == 200 * ONE and
       buys(one, least=0)[2] == (2, 1, 61200, 300000, 4900000) and
       buys(one, after=1)[0] == (0, 1, 57601, 400000, 10 * ONE), "each barred term")
    flat = {"a": 0, "b": 86400, "c": [[60000, 0, 0, 500000, 10 * ONE, 1, 599999, 600000],
                                      [61000, 1, 0, 500000, 10 * ONE, 1, 600000, 599999]]}
    ok([x[0] for x in purchases(flat)] == [1] and [x[0] for x in purchases(flat, late=True)] == [0] and
       len(purchases(flat, edge=50000)) == 2, "ten cents under, to the millionth, at either lateness")
    ok(money(700000, 10 * ONE, True) == Fr("2.979") and money(700000, 10 * ONE, False) == Fr("-7.021") and
       money(500000, 4 * ONE, True, Fr(5, 100)) == Fr("1.95") and
       [micro(x) for x in ("0.1499999925", "0.0000005", "3.5")] == [150000, 0, 3500000],
       "a purchase's money, its fee, and whole millionths")
    # the units and the reading
    answers = {r["id"]: r["won"] for r in jsonl(ST_ROOT + "/ogim", FILES[1])}
    book = book_of(got["ogimet"], answers)
    ok(answers == {1: 4, 3: 4, 4: 3} and
       sorted(book) == [("first", "2026-05-05"), ("first", "2026-05-06"), ("second", "2026-11-05")] and
       book["first", "2026-05-05"] == [3, 3, Fr("27.5"), sum(money(p, z, True) for p, z in (
           (500000, 10 * ONE), (250000, 7500000), (300000, 10 * ONE)))], "the days' book")
    days = (("p", dates("2026-05-01", "2026-05-06")), ("q", dates("2026-06-01", "2026-06-02")))
    made = {("p", "2026-05-01"): [5, 4, Fr(50), Fr(5)], ("p", "2026-05-02"): [3, 1, Fr(20), Fr(-4)],
            ("p", "2026-05-04"): [2, 2, Fr(20), Fr(6)], ("p", "2026-05-05"): [4, 0, Fr(9), Fr(-9)],
            ("q", "2026-06-01"): [1, 1, Fr(5), Fr(1)], ("q", "2026-06-02"): [9, 9, Fr(5), Fr(1)]}
    units = units_of(made, days)
    ok(units == [["p", "2026-05-01", "2026-05-01", 5, 4, Fr(50), Fr(5)],
                 ["p", "2026-05-02", "2026-05-04", 5, 3, Fr(40), Fr(2)],
                 ["q", "2026-06-01", "2026-06-02", 10, 10, Fr(10), Fr(2)]] and lately(units, "q") == Fr(1, 5) and
       lately(units, "r") is None, "dates pooled to five purchases, a period's rest dropped")

    def unit(cents):
        return ["p", "d", "d", 5, 3, Fr(100), Fr(cents)]
    up, flat, nil = ([unit(c + (-1) ** k * w) for k in range(24)] for c, w in ((12, 10), (1, 10), (0, 1)))
    ok([reading_of(x)[0] for x in (up, [unit(-u[6]) for u in up], flat, nil)] == [
        "EARN", "NO EARN", "UNDECIDABLE", "NO EARN"] and
       reading_of(up)[3] == CRIT[24] and reading_of(up[:19]) == ("UNDECIDABLE", None, None, None),
       "each reading, and too few units")
    ok([decision_of(*x) for x in (("EARN", Fr(2, 100)), ("EARN", Fr(1, 100)), ("EARN", None), ("NO EARN", Fr(1)), (
        "UNDECIDABLE", Fr(1)))] == ["THE ROBOT'S TZ", "THE PAPER RUN'S FIRST LOOK", "THE PAPER RUN'S FIRST LOOK",
                                   "THE PAPER RUN STOPS", "THE PAPER RUN GOES ON"], "each decision")
    doc, say = score_doc(ST_ROOT + "/ogim", ST_PERIODS)
    ok(doc["reading"] == "UNDECIDABLE" and len(doc["units"]) == 0 and say[0].startswith("RULE 5 purchases, 5 won") and
       sum(s.startswith("BARRED") for s in say) == len(BARRED) + 4 and
       "BARRED settled by www.wunderground.com: the routine low its answer in 2 of 2 events; 4 purchases, 4 won" in
       " ".join(say) and say[-1] == "READING UNDECIDABLE; THE PAPER RUN GOES ON", "the score's lines")
    text = "2026-05-05 3 27.5000 %.4f\n2026-05-06 1 10.0000 9.9999" % book["first", "2026-05-05"][3]
    ok(compare({("rehearsal", d): b for (_p, d), b in book.items()}, text)[:3] == (1, 2, 0),
       "a day equal and a day not")
    # what the hook and the gate let through
    asked = (("read", OGIMET), ("probe", IEM), ("rehearse", GAMMA), ("read", DATA), ("score", DATA), ("reread", OGIMET),
             ("read", k0.KALSHI), ("verify", GAMMA))
    ok([k0.policy(m, "urllib.Request", (u,)) is None for m, u in asked] == [True] * 4 + [False] * 4,
       "a request's host and mode")
    ok(k0.policy("read", "open", (WORK + "/run/x", "w", 0)) is None and
       k0.policy("read", "open", ("/root/x", "w", 0)) and
       k0.policy("read", "open", ("/var/lib/wx1-paper/state.json", "r", 0)),
       "no write outside the work tree, no read of the paper run's record")
    ok("a PASS before the score" in says(answer_gate, {"rehearse": 1, "read": {"sha256": {}}}),
       "no answer before its passes")
    out("SELFTEST PASS: %d checks" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


@contextlib.contextmanager
def k0_own():
    """TZ-56a's own floors, hosts and modes, for its self-test alone, which asserts them; this TZ's again after."""
    for name, val in K0_WAS.items():
        setattr(k0, name, val)
    try:
        yield
    finally:
        for name in K0_WAS:
            setattr(k0, name, K0_SET[name])


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
             "selftest": mode_selftest, "probe": mode_probe, "rehearse": mode_rehearse, "read": mode_read,
             "reread": mode_reread, "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify,
             "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0.MODE[0], rc = mode, 1
    try:
        if mode in ("rehearse", "read", "reread", "score", "pack"):
            rec = {"mode": mode, "at": k0.utc(time.time()), "file": k0.sha256_file(os.path.join(HERE, PYFILE))}
            with open(k0.LEDGER, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
```
