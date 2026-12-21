# TZ-80 — WX1: the weather rule's paper run on Polymarket's lowest-temperature markets, on the capture host — no money, no key, no order

**Canonical filename:** `TZ-80-wx1-paper.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** A new long-lived unit that reads five public sources, its deployment under
systemd, and a gate's arithmetic frozen before its first day.

**Required System Map revision:** `2026-12-21-h`, which ships with this TZ in one upload.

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
table's rows of `research/tz56-k0-favourite.py` and `research/tz79-gf1-unit.py`, the units on the capture host and the
trees there; §5's "What has been read", its rows of Polymarket's markets outside the reward book and of the stations'
reports; §6, its rows `host`,
`host identity, for TZ host gates`, `the capture host's memory, read by TZ-74, 2026-12-18`, `language`, `git remote`,
`egress`, `venue edge — the User-Agent`, `disk`, `disk floors and caps, as each code reads them`, `CLOB order book,
REST`, `Polymarket's weather markets — their fee type`, `the stations' readings and the weather markets' books`,
`process supervision`, `memory`, `sandbox limit — destructive actions` and `harness — background output`; §7 items 77,
82, 91, 95, 118, 119, 124, 137, 138, 144, 150, 174, 228, 254, 261, 271, 273 and 274; §9, the rows O4 and O7.

**Host gate:** §0.3 — the capture host, where the Executor runs and the unit will.

**Written authorization (contract §10).** From the capture host, by Appendix A's modes `probe` and `serve` alone, the
second under systemd, these public pages, no credential and no order among them: Polymarket's `gamma-api.polymarket.com`,
its events, and `clob.polymarket.com`, `POST /books`, a read of order books; `aviationweather.gov`,
`tgftp.nws.noaa.gov` and `api.met.no`, weather reports and forecasts. Beside them, `git` and `gh` for the branch and its
pull request. Nothing else.

**Money: none.** The unit holds no key, reads no account and can place no order.

**When:** at any hour. A start before 03:00 UTC on 2026-12-23 — 07:00 in Batumi — reads that date whole, the first one that
can count; a later start loses the evenings it missed. About an hour of the session's wall clock, thirty minutes of it
one wait. **No step is the Boss's.**

**What this TZ is.** Map §9 O4's next step, decided in map §7 item 273 and settled in item 274. On the lowest-temperature
markets a model of the resolving station's public readings beat the prices other traders paid, in both periods read. What
no stored record says is what a robot would have found itself: which asks stood in the books when the odds came, how many
shares, for how long. **This run starts a unit that writes that down for the days ahead, and fixes the rule, the model's
bytes and the reading before the first of them.**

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
if rev != ["2026-12-21-h"]:
    why.append("MAP")
if free < 5661691000 or mem < 115104000:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 115104000 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень
ту, что пришла с ТЗ-80, и снова отправьте EXECUTE TZ-80.»; `ROOM` — «На сервере сейчас мало места или памяти: отправьте
EXECUTE TZ-80 через час.» Then:

```
mkdir /root/tz80-work /root/tz80-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz80-work/logs/`, one file per step**, and nothing to the session's scratchpad but
the outputs of §9's B-RECLAIM and B-RECLAIM-OWN. **No block waits in the foreground** (map §7 item 228): a block this
text calls a background command is run as one, with the harness's longest limit, its log read until its last line.

### 0.1 The five appendices, staged

**Appendix B is data, not text: the model's bytes in base85. The Executor does not read it** — this TZ's own exemption
from the contract's §1 step 2 — the script below extracts it and checks its hash. Verbatim, its output into
`logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz80-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
OWN = {"research/wx1-paper.py": "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578",
       "research/wx1-model.txt": "73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e",
       "deploy/systemd/wx1-paper.service": "7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a",
       "research/tz80-wx1-paper.py": "11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4",
       "b-deploy.sh": "7f7efa55a930c391d8ca59d0fa83a5c49a98ff3af1e71529daf62adfd61e0e90"}
T56 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"
with open(REPO + "CryptoTZ/TZ-80-wx1-paper.md", encoding="utf-8") as fh:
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
assert sorted(found) == sorted(OWN), sorted(found)
want = dict(OWN, **{"research/tz56-k0-favourite.py": T56})
with open(REPO + "research/tz56-k0-favourite.py", "rb") as fh:
    found["research/tz56-k0-favourite.py"] = fh.read()
for name in sorted(found):
    data = found[name]
    assert hashlib.sha256(data).hexdigest() == want[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest())
EOR
```

| path | appendix | lines | bytes | SHA-256 |
|---|---|---|---|---|
| `research/wx1-paper.py` | A | 1,609 | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `research/wx1-model.txt` | B | 390 | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |
| `deploy/systemd/wx1-paper.service` | C | 30 | 1,116 | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` |
| `research/tz80-wx1-paper.py` | D | 106 | 4,607 | `11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4` |
| `b-deploy.sh` | E | 95 | 4,697 | `7f7efa55a930c391d8ca59d0fa83a5c49a98ff3af1e71529daf62adfd61e0e90` |

Six lines, or BLOCKED. **This table is the one place the five files' lines, bytes and hashes are written**, beside the
script that checks them, Appendix A, which names the model's, and Appendix E, which names the first three; the sixth
file is map §0's row. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz80-work/stage/research/tz80-wx1-paper.py`, and **`I`** the same of `/root/tz80-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz80-work`, which every mode asserts.

**The two self-tests, before the first use of either file here** (CANON PART VI, its eighth rule), into
`logs/01-selftest.log`:

```
cd /root/tz80-work && { nice -n 19 /root/tz04a-env/venv/bin/python -B stage/research/tz80-wx1-paper.py selftest; echo "instrument exit=$?"; nice -n 19 /root/tz04a-env/venv/bin/python -B stage/research/wx1-paper.py selftest; echo "unit exit=$?"; } > logs/01-selftest.log 2>&1; grep -E 'SELFTEST|exit=' logs/01-selftest.log
```

**`SELFTEST PASS: 2 checks`, TZ-56a's `SELFTEST PASS: 67 of 67 checks` and `instrument exit=0`; `SELFTEST PASS: 53
checks` and `unit exit=0`**, or BLOCKED. No request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-21-h`; the six anchors, `A2`, `A4`,
`A5` and `A6` re-derived; the table's **105** rows — **102** `frozen`, each asserted equal in lines, bytes and SHA-256,
**2** `tracked`, **1** `reported`; the map's own. `FINGERPRINT PASS`, or BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, with `S` first set to the scratchpad directory the session's system prompt names, output
verbatim into `logs/03-host-gate.log`:

```
date -u; nproc; uptime -s; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
TZ=UTC systemctl show adv3-bot.service liq-guard.service ssh.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState
for d in /root/wx1-paper-svc /var/lib/wx1-paper /etc/systemd/system/wx1-paper.service; do test -e $d; echo "$d exit=$?"; done
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S" | tee /root/tz80-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login. **H5** — the three paths
  `exit=1` each: nothing of the unit's stands yet.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `115,104,000` (§0.4), read
  again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these seven failing is BLOCKED. The rest is printed and carries no threshold. The scratchpad's path, kept in a
file, is what §3.3's and §9's blocks read, so that none of them holds a blank.

### 0.4 Resource floors, in exact bytes

- **Memory: `115,104,000` bytes available** — `2 × ⌈48,000,000 × 1.199⌉`, `48,000,000` above every peak the Architect read:
  the instrument's modes `30,035,968` at most, the unit's self-test `35,606,528`, its `probe` `39,153,664`, its `live`
  `38,645,760`, and the unit itself `44,453,888` over an evening of seventeen live events. The unit's file caps it at
  `96M`. **It leaves the host about `45,000,000` bytes less available than before** — `131,772` kB to `263,000` kB at
  the reads of TZ-74 to TZ-79 — and a later TZ here states its floor from its own peak, never from TZ-56a's
  `157,499,106` (map §7 item 274).
- **Disk: `4,361,691,000` bytes free while anything is written** — the host's `2,000,000,000` and a day of the fastest
  drain map §6 records there, `2,361,691,000` — under which the unit holds, writing nothing, and `1,300,000,000` more at
  the start, `5,661,691,000`. **The unit's record grows about `7,000,000` bytes a day**, gzipped; this run writes under
  `40,000,000` beside it.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-80*' 'refs/tags/tz-80*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's.

### 1.1 What was explored, and what changed since map §7 item 273

A market of the series `<city>-daily-lowest-temperature` pays on the lowest whole degree a named station's routine METARs
report on a local date, read from the Aviation Weather Center's public page. Item 273 found, in sample, that a model of
those readings beat the prices traders paid on these markets. **Explored again by the Architect on 2026-12-21, on the
same days read already — in sample for the rule, deciding nothing — with one change that makes the model's part of it a
test:** the model below was fitted on readings of 2023-01-01 to 2026-03-30 alone, before the first of these markets
existed (2026-04-13), so **no day of any lowest-temperature market is among those it learned from**, where item 273's
was fitted on the same weeks with each tested day left out.

**The rule on the public fills of those days** — the first purchase any trader made at a price ten cents or more under
the odds of the last reading `60` s public, once a market and side, ten shares at most, held to settlement, the fee at
`0.01`:

| hours, local | days | purchases | won | cents a share, by days | t | days above 0 | USD a day |
|---|---|---|---|---|---|---|---|
| 16:00 to 24:00, 2026-09-02 to 2026-10-26 | `45` | `350` | `64.3%` | `+16.4` | `7.04` | `40` | `9.3` |
| 16:00 to 24:00, 2026-12-01 to 2026-12-16 | `16` | `184` | `67.4%` | `+15.0` | `3.84` | `13` | `11.4` |
| 08:00 to 16:00, the same two periods | `46`, `16` | `393`, `151` | `51.9%`, `49.7%` | `+3.7`, `+2.7` | `1.28`, `0.84` | `32`, `8` | `3.2`, `1.4` |
| 16:00 to 24:00, the odds five minutes behind each reading, not one | `45`, `16` | `342`, `178` | `63.5%`, `66.9%` | `+16.0`, `+14.2` | `6.78`, `3.43` | `41`, `13` | `8.9`, `10.8` |
| 16:00 to 24:00, another trader's purchase a minute later | `42`, `15` | `150`, `82` | `59.3%`, `68.3%` | `+11.1`, `+10.2` | `2.76`, `1.33` | `26`, `11` | `1.7`, `6.4` |

**So the window is 16:00 to 24:00, and that is a change of course: it replaces item 273's 08:00, and the third row is the
data that changed it.** By 16:00 the morning's low is history and one question is left — whether the evening goes under
it — which the station's last readings answer and a thin book does not. **Nor is it a race for a reading:** the fourth row
keeps all but a cent of it.

**What the fills cannot say.** They are other traders' purchases, at instants they chose, some of them knowing the next
reading before it was public. A robot buys at its own instants what stands in the book then. **That is this run's
question, and no replay of the fills answers it.**

### 1.2 The model, frozen as bytes

**One number a step: the chance that the rest of the station's local day reads `k` degrees or more under its lowest so
far** — `k` from 1 to 10 where the market counts in Celsius, to 18 in Fahrenheit (`undercut`). The chance that the day's
low falls in a market's range is a difference of two of them (`odds_of`), in whole millionths.

`25` inputs at the last routine reading (`Station.state`, the gap first): how far the temperature stands above the step;
hours to local midnight; the temperature, its height over the day's low, its change over 1, 3 and 6 hours and since
yesterday at this hour; the dew point's distance and its change over 3 hours; the wind's speed and two components; the
cloud's cover and lowest ceiling; the pressure's change over 3 hours; how far the five days before went on falling from
this hour, their mean and their deepest; the night before's low; the sun's height, the hours since sunset and the day's
length; the station's place and height. A reading after the last one moves nothing (the self-test's perturbation).

**Its fit** [the Architect, 2026-12-21; LightGBM 4.7.0, binary, 150 trees of 31 leaves, rate `0.2`, at least 1,000 rows
a leaf, the chance never rising with the gap, seed 7]: `4,720,365` rows of `49,357` whole station-days, 48 stations, from
NOAA's hourly archives and, for Karachi and Istanbul, Ogimet's. The same fit stopped at 2025-06 and read on 2025-07 to
2026-03 had a log loss of `0.1120`, against `0.2038` for the rate alone. On the read days' evenings its odds came true:
of the ranges it gave `0.2` to `0.4`, a mean of `0.284` and `0.291`, `27.9%` and `27.0%` won in autumn and December;
`0.4` to `0.6`, `0.491` and `0.490`, `43.3%` and `46.2%`; `0.6` to `0.8`, `0.713` and `0.709`, `65.5%` and `73.1%`;
above, `0.974` and `0.968`, `96.4%` and `96.1%`.

**Appendix B is the sum of trees itself**, xz and base85, loaded by its SHA-256; `Model.chance` equals LightGBM's own
answer within `4e-8` on 3,000 rows, and the self-test holds five of LightGBM's answers.

### 1.3 The rule, frozen

Read every five seconds, both sides of every market of an event, from 16:00 local to the end of its date (`Rule`):

1. **A signal** — the side's best ask is `0.05` or more, and at least `5` shares, the venue's least order, stand at asks
   `0.10` or more under the side's odds. The dearest of those asks is its limit. The odds are the last reading's as the
   unit had it, never one older than two hours.
2. **A purchase** — what stands at or under the limit **at the next read**, five seconds on, best ask first, `10` shares
   at most, where `5` or more still stand; none where that read comes more than `15` s late. A robot in Stockholm needs a
   fraction of a second, so the paper buys only what was slow to go.
3. **Once a market and side; held to settlement.** Its money is the shares won less their cost and the taker's fee the
   market's own document gives, `rate × p × (1 − p)` a share, `0.01` today.

### 1.4 The reading, fixed before its first day

**A unit is one date from 2026-12-23 on**: at least `10` of its events read whole — a whole read of the event's books,
its odds in force, in `90%` or more of the minutes of its window — every one of them settled, and at least `5` purchases
on them; the unit's value is those purchases' money over their shares. Dates are taken in order, to the first not
settled yet; a date that is no unit is listed with its counts and passed (`days_of`). **At `14`, `21`, `28` and `42`
units, once each** (`reading_of`): **EARN** where the units' mean over its standard error is at or above the look's
critical t, **NO EARN** where the same of the mean less one cent is at or below its negative, else UNDECIDABLE. Each
critical t is one-sided at `1/1600`, so the four looks read a wrong EARN, or a wrong NO EARN, with probability at most
`1/400`, in the t-test's own model:

| units | critical t | power of EARN by then, the day means' mean over their deviation `0.35` | `0.5` | `0.75` | `1.0`, near the read days' `1.04` |
|---|---|---|---|---|---|
| `14` | `4.1013404820893139696` | `0.02` | `0.04` | `0.17` | `0.42` |
| `21` | `3.7538822509973952966` | `0.04` | `0.13` | `0.43` | `0.79` |
| `28` | `3.6036779515531635381` | `0.08` | `0.23` | `0.66` | `0.95` |
| `42` | `3.4667910673433068797` | `0.16` | `0.46` | `0.91` | `1.00` |

[modelled: 200,000 draws of normal day means; the read days' deviation is `15.7` cents a share]. The day means' own shape
on the read days, centred on 0, reads a wrong EARN at `0.0005`.

| the reading | what follows |
|---|---|
| **EARN** | the robot's TZ, on the Stockholm host, its size from the depth this record holds, its loss limit stated by the Boss |
| **NO EARN** | the unit stops, and the stations' readings close as a route |
| **UNDECIDABLE at `42`** | no more looks; the Architect decides on the record |
| **fewer than `14` units** among the first `42` dates, 2026-12-23 to 2027-02-02, once they are settled | the rule meets too little to be a robot: none is built on it, and the Architect decides on the record |

**It is made by a later TZ**, at `14` units or more, that publishes the record as a Release and runs this file's `score`
over it; running figures decide nothing. **`score` prints nine other sets of terms beside the rule, and they decide
nothing:** a purchase at once and one a minute later; `5`, `15` and `20` cents under the odds; 08:00 to 16:00 and from
20:00; `25` and `100` shares. Asks above `0.90` are not kept, so the five-cent terms see none of them.

### 1.5 The unit

| every | what it reads (`Unit`) | what it writes |
|---|---|---|
| `5` s | the order books of both sides of every market of the events between 08:00 and 24:00 local, in one request a `400` sides | each side's asks at `0.90` or under, ten at most, as the venue prints them, where they changed; the read itself |
| `30` s | the Aviation Weather Center's reports of those events' stations, and the Weather Service's own file of a station whose next report is due | each report's text as each source gave it, the second it was first seen; after a new routine reading, the odds' chances |
| `30` min | the open events of the venue's tag `lowest-temperature`, a page of ten a cycle | each new event's ranges, sides, fee and local day; an event it does not follow, and why |
| `15` min | an event over and not settled | the range that won |
| `3` h, `1` h | MET Norway's forecast of each of `49` stations; their terminal forecasts | the replies whole — for the highest-temperature markets, which the model loses to and the rule leaves out (map §7 item 273) |

A METAR reaches those sources three to sixteen minutes after its hour, by its station; the unit prices it in the same
cycle. **A station's day is read from its own midnight:** at 07:00 local its last five days and a half are read anew. The
Weather Service's file carries no METAR or SPECI label, so it counts as routine at the station's regular minutes alone,
and a report the centre calls special is taken out. A source that hangs holds a cycle up once, ten seconds at most.
**Whole books are not kept** — `760,000,000` bytes a day gzipped, more than the host has room for: what the rule
can read of them is. **It rests on three facts measured by the Architect on 2026-12-21** (map §6): `POST /books` serves
`396` sides in `0.4` s; the centre's page serves at most `400` reports a request and answers `502` now and then; the
venue changes its markets' titles and drops cities without notice — five of December's twenty-nine were gone — so an
event whose ranges do not share out every degree, or whose station the table lacks, is not followed.

**No stop of its own.** A read that fails is written down and asked again, a minute later at most; a disk under its
floor is a hold. systemd restarts it, and its own record carries the open events over. **It sends no message:** it holds
no money, and the Architect reads its record.

### 1.6 The outcomes of this run, fixed before it

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing installed |
| `B-DEPLOY END exit=0` | the unit runs; G-LIVE thirty minutes after its start |
| `exit=1` at G-PROBE | a source this host cannot read, or a venue in maintenance: the block again, `sleep 1800 &&` before it, twice at most; then the report quotes the source and its refusal — the unit is installed and not started |
| `exit=1`, any other, before the start | the unit is not started; the report quotes the FAIL and the lines before it |
| `exit=1` after the start | B-DEPLOY has stopped the unit, `disable --now`; the report the same |
| `exit=6` | the unit has served already: nothing touched, the report says what stands |
| G-LIVE FAILs | the block again thirty minutes later, once — a source may be down for a while; a second FAIL is reported with its lines, and **the unit is left as it runs**: it holds no money, and its record says what it missed |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/wx1-paper.py`, `research/wx1-model.txt`, `deploy/systemd/wx1-paper.service` and
   `research/tz80-wx1-paper.py`, new, byte for byte Appendices A to D, on branch `tz-80-wx1-paper`, then a pull request.
   Not merged by the Executor.
2. `CryptoReports/TZ-80-wx1-paper-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request.

**The host.** *Written:* `/root/tz80-work/**`; the self-test's own tree under `/tmp`, by itself;
`/root/btc-forensics/`, by exclusive create only (§9); in the primary checkout, its `.git` for the branch and the
worktree and its `CryptoReports/` for the report. *Made by B-DEPLOY:* `/root/wx1-paper-svc/`, `0700`, its two files
`0600`; `/var/lib/wx1-paper/`, `0700`; `/etc/systemd/system/wx1-paper.service`, `0644`; from its start the unit writes
its own record in `/var/lib/wx1-paper/`. *Units:* `wx1-paper.service`, enabled and started; the transient
`tz80-deploy-<second>.service`. *Removed, under §3.3 and §9 alone:* `/root/tz80-work/` with its worktree, and the
directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified, on any branch; on `main` every `frozen` row of map §0 is byte-identical at run end.
2. **No other unit's tree, record or credential is opened.** **Named exemptions, shell reads alone:** §0.3's `df`, `find`
   and `grep -c` of the recorder's store, and the units' states by `systemctl show`.
3. **No unit is started, stopped, enabled or disabled but the two above.** No key, token, account, package or setting of
   the host is changed.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
5. **No price, no odds and no answer of a market dated from 2026-12-23 on is printed, in a log, the report or the
   session**: `probe` and `live` print counts, and `score` is run by no block of this TZ. This binds the Executor's own
   reads (map §7 item 118): no file under `/var/lib/wx1-paper/` is printed by any command but this TZ's.
6. Nothing is pushed to `main` except the report of item 2 above; no dataset, archive or binary enters git history but
   the model's text, `47,185` bytes, item 1's.

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **Where the session's container restarts and loses a background command**, the same block is
run again; each appends under a new `date -u` line. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and
B-RECLAIM-OWN without its `worktree remove`; after it, the run goes to §3.5 and §9.

### 3.1 The branch and its four files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-80-wx1-paper /root/tz80-work/wt origin/main
for f in research/wx1-paper.py research/wx1-model.txt deploy/systemd/wx1-paper.service research/tz80-wx1-paper.py; do install -m 0644 "/root/tz80-work/stage/$f" "/root/tz80-work/wt/$f"; git -C /root/tz80-work/wt add "$f"; done
(cd /root/tz80-work/wt && sha256sum research/wx1-paper.py research/wx1-model.txt deploy/systemd/wx1-paper.service research/tz80-wx1-paper.py)
git -C /root/tz80-work/wt commit -m "TZ-80: WX1, the weather rule's paper run on Polymarket's lowest-temperature markets - research/wx1-paper.py, its frozen model research/wx1-model.txt, deploy/systemd/wx1-paper.service; the run's instrument, research/tz80-wx1-paper.py"
git -C /root/tz80-work/wt diff --numstat origin/main HEAD
git -C /root/tz80-work/wt push -u origin tz-80-wx1-paper; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-80-wx1-paper
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's four hashes; `--numstat` four lines, §0.1's line counts and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then `gh pr create --base main --head tz-80-wx1-paper
--fill` into `logs/31-pr.log`, from the worktree. **B-DEPLOY is not run before the push is read on `origin`:** the code
the host runs is the branch's, and the rule, the model and the reading stand on GitHub before the first day's data.

### 3.2 B-DEPLOY — installed, probed, started

**It is run only after §3.1's push and §0.1's self-tests PASS.** Appendix E under `systemd-run`, so that no dropped
session ends it; one paste, a background command, the Executor's attempt first and the Boss's where it is refused:

```
cd /root/tz80-work && n=$(grep -c 'B-DEPLOY END exit=' logs/32-deploy.log 2>/dev/null); date -u >> logs/32-start.log && systemd-run --unit=tz80-deploy-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz80-work/stage/b-deploy.sh >> logs/32-start.log 2>&1; echo "run exit=$?" >> logs/32-start.log; for _ in $(seq 1 200); do tail -n 1 logs/32-start.log | grep -qx 'run exit=0' || break; sleep 15; e=$(grep -c 'B-DEPLOY END exit=' logs/32-deploy.log 2>/dev/null); [ "${e:-0}" -gt "${n:-0}" ] && break; done; tail -n 30 logs/32-deploy.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log in `logs/32-deploy.log`,
every run of it under its own `BEGIN`, its last line **`B-DEPLOY END exit=N`**. **Its steps, each gated on the one before
it:** the staged bytes; the unit not served yet; the room and the memory; the unit's code, its model and its unit file
installed and read back; its self-test where it will run; **G-PROBE** — each kind of request once through the unit's own
methods, asked again twice where a server errs: a listing of ten events or more, a station's history, the stations' last
two hours, the books of every active event, a settled event's answer; and three it can go without, printed; the unit
enabled and started; **G-UNIT**, `since=` its record's first line, read once that record holds five reads of the
books, ten minutes at most: active, enabled, not restarted. A FAIL after the start stops the unit. §1.6 says when the block is run again.

### 3.3 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz80-work/scratchpad.path)")"` into `logs/33-scratch.log` — its argument the session's
own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7 items 91, 95
and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz80-work && date -u >> logs/33-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/33-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/33-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz80-wx1-paper.py reclaim "${D[@]/#/$P/}" >> logs/33-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.4 G-LIVE — the unit thirty minutes after its start

A background command, run where B-DEPLOY started the unit:

```
cd /root/tz80-work && N=$(grep -o 'since=[0-9]*' logs/32-deploy.log | tail -n 1 | cut -d= -f2) && w=$(( N + 1800 - $(date -u +%s) )) && { [ "$w" -le 0 ] || sleep "$w"; } && date -u >> logs/34-live.log && (cd /root/wx1-paper-svc && nice -n 19 /root/tz04a-env/venv/bin/python -B wx1-paper.py live "$N"; echo "live exit=$?") >> logs/34-live.log 2>&1; du -sb /var/lib/wx1-paper >> logs/34-live.log; tail -n 12 logs/34-live.log
```

**`G-LIVE PASS: 6 of 6` and `live exit=0`** (`live_checks`, over the unit's own record): the unit active, enabled and
not restarted; one start since, this code's and this model's, no stop and no error of its own; at least `80%` of the
five-second reads made; `95%` of the event reads whole; nine in ten of the last read's events with odds in force; no
hold. Beside them, deciding nothing: the events followed, the reports read, the failures by source, the record's bytes.

### 3.5 The closing reads, and G-PRINT

§0.3's commands again into `logs/35-host.log`, its H5 paths `exit=0` now; `git -C
/root/btc-5m-twap ls-remote origin 'refs/heads/tz-80*' 'refs/tags/tz-80*'` into `logs/35-refs.log`. Then, into
`logs/35-print.log`:

```
cd /root/tz80-work && grep -H -c -E '(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)' logs/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '[0-9]{8,10}:[A-Za-z0-9_-]{35}|PRIVATE KEY|ghp_|github_pat_' logs/* | grep -v ':0$'; echo "G-PRINT secret grep exit=$?"; grep -H -c -E '^BUY |"a":\[|"p":\[|odds [01]\.' logs/* | grep -v ':0$'; echo "G-PRINT market grep exit=$?"
```

**G-PRINT** — no log holds an IPv4 address, a token's or a private key's form, or a purchase, an ask or odds: all three
`grep`s list no file, each `exit=1`. Where it FAILs, the report names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's six lines; both self-tests; `FINGERPRINT PASS`; H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **B-DEPLOY** | `PROBE PASS: 5 of 5 the rule needs`; `G-UNIT PASS`; `END exit=0` | `logs/32-deploy.log` |
| **G-LIVE** | `6 of 6`, where B-DEPLOY started the unit | `logs/34-live.log` |
| **G-PRINT** | three `exit=1` | `logs/35-print.log` |

**§0 alone BLOCKs.** The verdict this TZ exists for is **the paper run running on the capture host by the bytes of
Appendices A and B, or the source that keeps it off**. Its reading, §1.4, is a later TZ's; this run judges none of it.

---

## 5. The code, and what proves it

**The unit**, Appendix A, is a new file for the standard library alone: the readings and the model's inputs, the model,
the venue's documents, one kept connection a host, the record, the loop, the rule over the record and its reading. The
training table was built by its own `Station`, `undercut`'s inputs and `degree`, so the live code and the fitted code are
one. An audit hook refuses it every write outside its own record and every host but its five.

**Its self-test, `53` checks**, runs the unit's own loop over an evening of London and New York on a clock, a sky
and a venue of its own — from 14:50 to 07:00 the next day, a start in the middle, `11,600` turns: a report first from
one source and then from the other; a special left out, and one the unlabelled file passed taken back; a correction
taken in; a low read while neither source answered, found again in the history after it; the next date's low read from
its own midnight; the books refused for half a minute; a book the venue left out; a document the venue changed; replies
of another shape; a source that hangs; a disk under its floor; the record packed hour by hour and read back; eleven asks
whose fate is known — standing as the window opens, gone a read later, under five shares, behind a cheaper one, over
their odds, across a start, on the day's last reading — and the rule buys six of them, each at its second, its shares,
its cost and its fee, the day's money exact to the last digit; the reading each way at fourteen units, four looks and no
fifth; `live` and `probe`, a venue that refuses them; the venue's own examples of its rounding. **Each of `64`
defects put back one at a time fails it.**

**Over four real days** [the Architect, 2026-12-21] — the archived reports of 48 stations from 2026-12-05 09:00 to
2026-12-09 12:00 UTC, days read already, served to the unit's own loop as its two sources serve them — every one of the
`4,726` odds it wrote is the odds of the whole archive read at once, and every reading has its own but a day's last one
published after its midnight; under eight outages of five minutes to two hours and a half and six restarts, `4,705` of
`4,705`, a reading an outage hid passed over for the next.

**On the live pages**, from the Architect's session on 2026-12-21 — the events dated 2026-12-21 and 2026-12-22, which
item 273 took out of every gate's set: the unit's own code through the session's proxy from
19:17 UTC, its final bytes from 20:29 — to 21:02 UTC, `1,169` reads of the books, `19,777` of `19,786` event reads whole;
`167` reports and `171` odds written; ten failures, each asked past — the centre's histories hanging ten seconds six
times, its page once, the Weather Service's file three times. **The rule bought three times:** Milan's `3°C`, Yes, at
19:25:20 UTC, 20:25 there — its odds `0.983`, its limit `0.70`, `26` shares standing at it, for `1,814` s; at New York's
16:00, 21:00:00 UTC, `42-43°F`, No, the odds `0.749` against `0.16`, `35` shares; and 25 s later `40-41°F`, Yes, `0.242`
against `0.14`, `5` shares — both still standing at 21:02. Their answers come after this TZ is sent, and decide nothing.

**The run's instrument**, Appendix D, is TZ-56a's committed instrument pointed at this TZ. **Every block of §0 to §9,
verbatim from this file, on a booted double of the capture host** [the Architect, 2026-12-21] — Ubuntu 24.04 under its
own systemd, Python 3.12.3, the repository and its `origin`, the live pages themselves over TLS —
twice, the second on this file's final bytes: `ready=1`; the stage's six lines; both self-tests; `FINGERPRINT
PASS` with this revision; H1 to H5; `NUMBER PASS - 2 of 2`; the branch pushed; B-DEPLOY `END exit=0` — G-PROBE `5 of 5` and
`3 of 3`, G-UNIT once five reads were made; the earlier directory reclaimed; G-LIVE `6 of 6` thirty minutes on — `357`
and `348` reads of the books in `1,800` s, `6,060` of `6,069` and `5,682` of `5,691` event reads whole, `17` of `17` and
`14` of `14` events with odds in force; G-PRINT
three `exit=1`; RECLAIM PASS, `18` files copied; `tz80-work exit=1`, the unit left running. **And its failures:** the map
of another revision, `ready=0 MAP`; a second file of the number, `NUMBER FAIL`; a staged byte changed, `FAIL at the staged
bytes`, nothing installed; the venue's books closed to the host, three G-PROBE FAILs five minutes apart and `END exit=1`,
nothing started — then open, `END exit=0`, and once more `exit=6`, nothing touched; a unit that cannot start, `FAIL at
G-UNIT`, disabled.

---

## 6. Cost

The self-tests: about seven seconds for the unit's and two for TZ-56a's in the Architect's runs, a few times that on the host's one processor. `fingerprint`,
`number` and `scratch`: seconds. **B-DEPLOY:** the memory's wait `180` s at most; the probe a minute, three attempts
`300` s apart; G-UNIT `120` s at most for the first line and `600` s for five reads; the reading loop's bound, `200`
reads `15` s apart. G-LIVE a wait of `1,800` s. **No check reaches `3,600` s of compute.** **The unit, a day:** `17,280` reads of the books,
about `45,000` bytes each as sent, `800,000,000` bytes in all — a request every five seconds of the venue's `50` a
second; about `2,960` requests of the centre's, two a minute of its `100` and about fifty in the first minute of a start;
`8,500` of the Weather Service's files, six a minute; `400` of MET Norway's [the Architect's simulation of its loop over
four days of the 24 stations it reads now]; of one processor, `9` s in the unit's first `32` minutes on the double, about seven minutes a day.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; six lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 | the script's asserts |
| V2 | the self-tests | `SELFTEST PASS: 2 checks`, `67 of 67`, `SELFTEST PASS: 53 checks`; both exits `0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-21-h; anchors 6 of 6, 4 re-derived; rows 105: frozen 102 of 102 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's four hashes; four files on the branch, each its line count and `0`; the pull request opened | yes |
| V6 | B-DEPLOY | `PROBE PASS: 5 of 5 the rule needs`, `G-UNIT PASS`, `END exit=0` | read |
| V7 | `live` | `G-LIVE PASS: 6 of 6`, or the FAIL it reads | read, where run |
| V8 | §3.3, §3.5 | each earlier directory removed, `exit=1`; G-PRINT three `exit=1` | yes |
| V9 | every mode | `PEAK` under `48,000,000`; the instrument's `refused by the hook 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz80-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`: B-DEPLOY's log and `live`'s, whole; §0.3's and §3.5's reads. In
`## 4. Gate`: §4's table filled from the logs, and **§1.6's row the run took**. **First in the report, three plain lines
for the Boss:** whether the paper run runs, since when, and the first date it can count; what its first thirty minutes
read, in counts; his next action. Every figure is quoted from a line the unit, the instrument or a block printed (map §7
item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-80-wx1-paper-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz80-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz80-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz80-work/wt/research/tz80-wx1-paper.py) && "${I[@]}" reclaim /root/tz80-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the reports name by hash and every file under `logs/` copied into
   `/root/btc-forensics/` as `tz80-work--<path with / as -->` by exclusive create, its hash checked; the worktree asserted
   to hold no file but its `HEAD`'s, at its upstream's. **No `reclaim`'s output is filtered** (map §7 item 119): it is quoted
   whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz80-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz80-work/wt && rm -rf /root/tz80-work && test -e /root/tz80-work; echo "tz80-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz80-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
   The unit's code, its record and its unit file stay: they are the paper run.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-21 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-21-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-80-wx1-paper.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `105` rows, read by `fingerprint`; `research/tz56-k0-favourite.py`, copied by §0.1; the four new files, on the branch; `CryptoReports/TZ-80-wx1-paper-report.md`, new on `main`. **Entry points:** §0.0's read and §0.1's script; the instrument's `fingerprint`, `number`, `scratch`, `reclaim` and `selftest`; the unit's `selftest`, `probe`, `live` and, by systemd, `serve` — `score` named, run by no block; Appendix E; the shell blocks. **Outputs:** the `17` logs and §9's two outputs in the scratchpad; the stage, the worktree, `scratchpad.path` and the forensic copies; the branch, its pull request and the report; on the host `/root/wx1-paper-svc`, `/var/lib/wx1-paper`, the unit file, its enablement, the transient unit. **Intersections by path:** §2 item 1 — no committed file changed; item 2 — §0.3's `df`, `find` and `grep -c` of the recorder's store and the units' `systemctl show`, named there; item 3 — `wx1-paper.service` and `tz80-deploy-<second>.service`, named; item 4 — the header's authorization, the unit's audit hook holding it to its five hosts; item 6 — the report alone on `main`, and the model's text named. **By content class:** prices, odds and answers live in the unit's own record on the host and are printed by no mode a block runs — `probe` and `live` print counts, and G-PRINT's third `grep` reads every log for their forms (item 5); `probe`'s settled event is dated 2026-12-16, in map §5's read set, its answer asserted and not printed |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over each appendix as §0.1's own script extracts it from the assembled file; §1.4's critical t — `mpmath` 1.4.1 at 50 digits, its tails times `1,600` reading `1`, and `scipy`'s `t.isf` beside it; §1.4's powers — a simulation of `200,000` draws of its own; §0.4's floors — `2 × ⌈48,000,000 × 1.199⌉ = 115,104,000`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000` and `+ 1,300,000,000 = 5,661,691,000`; `Model.chance` against LightGBM 4.7.0's own `predict`, `3.58e-8` at most on 3,000 rows, and the five `GOLDEN` answers. **Quoted from committed artifacts:** the revision, `105`, `102`, `2`, `1`, the six anchors and TZ-56a's hash — map §0; `31612203008`, `e3975b5d…`, `2,000,000,000` and `2,361,691,000` — map §6; `67 of 67` — TZ-56a's instrument; `157,499,106` — map §7 item 270's floor. **§1.1's and §1.2's figures** — the Architect's exploration of 2026-12-21 over the Releases `tz-74-pm0-inputs` and `tz-75-pm1-inputs` and the stations' archives, printed by its own replay; **§5's** — his runs of the final bytes. **The appendices' own:** `53`, `2`, `5 of 5`, `3 of 3`, `6 of 6`, the gates' words and the exits — their counts and format strings, read off their runs. **No expectation depends on a quantity this TZ measures:** the gates are verdicts over the run's own reads, and no paper result is expected |
| **C3** | shape of every diff | `research/wx1-paper.py`, `research/wx1-model.txt`, `deploy/systemd/wx1-paper.service`, `research/tz80-wx1-paper.py` and the report — new, each absent at `16297b7` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | Each at its population's upper bound (§6): the self-tests their own fixed populations — the unit's `11,600` turns and its four days' worlds, about seven seconds for the unit's and two for TZ-56a's; `fingerprint` the `102` files of its rows and the map; `number` one `git ls-tree`; `scratch` one directory; `probe` its eight requests, three times each at most, and its listing's `40` pages at most; **B-DEPLOY's fail-fast bounds** — the memory's three reads `60` s apart, G-PROBE's three attempts `300` s apart, G-UNIT's `60` reads `2` s apart for the first line and `60` reads `10` s apart for five reads of the books; the reading loop's `200` reads `15` s apart, `3,000` s, above their sum and inside the harness's `7,200` s; `live` the unit's record from its start, thirty minutes of it; **every mode's peak** in §0.4, at the same bounds. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file: `105` rows of map §0; `13` blocks in §0 to §9, each through `bash -n`; `17` logs; §0.1's six files — five appendices and one committed file; §0.3's seven conditions; §1.4's four looks and four readings; §1.5's five rows; §1.6's seven rows, §4's four, §7's ten; `53` checks and `64` defects. **The five appendices' lines, bytes and hashes** stand in §0.1's table and its script alone, and the first three's in Appendix E, the model's in Appendix A: this file was searched for each hash, two places apiece |
| **C6** | every population | `PEAK` and §0.4's peaks — each mode's own process, the unit's its whole process; `MemAvailable` and free space — the capture host; a unit — the lowest-temperature events of one local date from 2026-12-23, those read whole and settled, and the rule's purchases on them; the reading — the units in the order of their dates, to the first not settled; §1.1's figures — others' fills of the two periods read; §1.4's powers — normal day means at the stated ratios; the four days' check — the archived routine reports of 48 stations, 2026-12-05 09:00 to 2026-12-09 12:00 UTC; G-LIVE — the unit's record from its start's second; G-PRINT — every file of `logs/`; the doubles' — their own hosts |
| **C7** | every signature and every behaviour | **Read at `16297b7`:** `research/tz56-k0-favourite.py` — `def mode_fingerprint()` (1286): the revision, the anchors, `assert states == MAP_ROWS`, every `frozen` row's lines, bytes and SHA-256; `def mode_number()` (1324): `ls-tree` of `origin/main`, `tz == [own] and not rp`; `def mode_scratch(own)` (1383): `parent = os.path.dirname(own)` — so §3.3 passes the session's own directory, one above the scratchpad (map §7 item 150); `def mode_reclaim(trees)` (1779): `pristine(WT)` first, a copy by exclusive create and its hash checked, `assert after == before + copied`. **Appendix A, by line:** `Unit.attempt` (501) — `except Exception as exc:` and a wait of `min(60, 5 * 2 ** min(n - 1, 4))`: no read ends the unit; `Unit.readings` (647), `Unit.metars` (588), `Unit.gateway` (637) — routine only `obs % 3600 in self.regular(name) and (name, obs) not in self.special`; `Unit.report` (553) — `st.add(obs, raw) if routine else src == "awc" and st.drop(obs)`; `Unit.books` (667); `Rule.side` (778) — `asks[0][0] < P_MIN` returns, `good = [(p, z) for p, z in asks if odds - p >= self.edge]`, `if sum(z for _p, z in good) >= LEAST * ONE:`, `"limit": good[-1][0]`; at the next read `if t < sig["t"] + self.wait:` and `if t <= sig["t"] + self.wait + NEXT_S and there >= LEAST * ONE:`; `replay` (814) — `t - q[0] > STALE_S` skipped; `days_of` (859) — `bit_count() >= WHOLE * (e["b"] - e["a"] - H0 * 3600) / 60` and `len(full) - len(void) >= EVENTS_MIN and len(buys) >= BUYS_MIN`; `reading_of` (886) — `"EARN" if up >= crit else "NO EARN" if down <= -crit else "UNDECIDABLE"`, the first answer the last look; `probe` (995) — `for again in (True, True, False):`; `live_checks` (1072) — `L1` to `L6` as §3.4 names them; `guard` (947) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on the revision this TZ ships with; every §6 row by its name; §0, §3's rows and trees, §5's two rows, §9's O4 and O7; contract §1, §2, §4, §5, §8 to §10; CANON hard rules 2, 5, 7, 10 and 13 to 17, OWNER, PART II, PART IV and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 137 — the memory read again before a BLOCK: §0.3 and B-DEPLOY; items 124, 138 and 144 — one paste for the deployment, its reads its own, appended under a `date -u` line: §3.2; item 150 — `"$(dirname "$(cat scratchpad.path)")"`: §3.3, beside `mode_scratch`'s `parent` quoted in C7; items 91 and 95 — the earlier directories reclaimed: §3.3; items 228 and 254 — no wait in the foreground, the longest inside the harness's limit: §0.0, §3.2 and §3.4; item 271 — no blank: the scratchpad's path read from its file; items 82, 118 and 119 — figures from printed lines, the Executor's reads bound, `reclaim` unfiltered: §8, §2 item 5 and §9; item 77 — §2 item 4; item 261 — money a share and days as units: §1.4; item 273 — the paper run, its decisions moved by item 274 and named there. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendices A and D, §0.0's read and §0.1's script — no finding; `shellcheck` 0.12.0 over Appendix E — none; `bash -n` over all thirteen blocks. **Every mode run** — by the self-tests and on the doubles — **and every block of §0 to §9 verbatim from this file** (§5). **Found and repaired in writing it:** from the second date on a station's night would have been missed; a special in the Weather Service's unlabelled file kept, then a routine report taken out by the same file — the four days' check found the second; a report counted at every poll of the centre; a changed document ignored, a redrawn event read at a market no longer there; a reply of another shape ending the unit; a source that hangs holding the books up, and every history of a start in one turn; G-UNIT read `90` s after the start, before the histories of a start were read — found by the first double; the Weather Service asked every ten seconds where nothing is raced — every thirty now |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that the capture host stands as map §6 names it, with the room and the memory — §0.0 and §0.3; **(2)** its
way to the five hosts — G-PROBE, its refusals printed; **(3)** the unit's turns on the host's one processor beside its
other units — G-LIVE's `L3`; **(4)** whether the session's classifier lets the Executor run B-DEPLOY — §3's paste; **(5)**
GitHub's acceptance of the push — §3.1, `gh`'s credential its fallback.

---

## Appendix A — `research/wx1-paper.py`, the unit, byte for byte

```python file=research/wx1-paper.py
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
```

## Appendix B — `research/wx1-model.txt`, the model's bytes — data, not read by the Executor (§0.1)

```text file=research/wx1-model.txt
{Wp48S^xk6X(HY>0stWa8~^|S5YJf5;ML!e{{#R_001167s~7qy^|NWYPx>2oa-5lqq1-Ob&1$^bzy`)K&OM2i6n>?QJ8KfjC!TgE!%%hRWzbR$gNy688=S^
ENbWn0d}Hc#u}Myj*d?fC+fo-b(wY7z~84$A(_lp(9HenABRxdi8i7Y4lYBmhto5#ji=Z=RTlP*x*~n}`dBNaU7M42{!h3;(n2NP8$IvZ@qYc4)h^!P?bM*?
L$bk2FxV=GzS0WK${!){qBGA30*De3ffsgzZ^$XZx#P4zZU7<x)^lyTD6-P}bQ{k<($)NO$b-n4CDP{R-QGxXM`0#gmCVWytc<oJ2rm+i*?^ePM22((1t=t3
!HL1Ty>jevY>$9LE5fg2WLk;0m!57J*zU*j2_tlZG|P)IKq&9h*@JW-Ou2lnaKZn!fNiHo;|?bZ+9KMsCDG$RY_amcJ?MD33o++GAKe+?5ZZ@9C>>&d{@%K9
&Dk&5UVqCP?mYqA{5@SyzGv`)aTQ>sADZsWWSjP>urzsuN)ufwZX<e83)IQwi-m^LQe~0hnM4+KPJ6Gn>M57|o7$O)kthf?oT-4><Vd&kjNHPxO-t)pVqWn_
Zv81~7Rl8q@x1xK_)353Tpel4-@em2fB2q|?uuey5k3F2u9_G2Vl;&f;b2VD;S1tcPW^}oNF3gLr3k|Mtxt0oV^?(SUqmqvY;x>Lb^chv65Q7JL-BA6Zn;GR
tF_UDW3d55rB@M-O|1?<@vEIWgi2@&@KGIJsfzDUW~Zr@`i5(@OTs7MzcmXsa9Mn5(bv(yhc<lMO#CuF;EpXcS&lH1S%PLP;9_Bp>og9$pt)sZR@m(ALC{ng
;?`-T$bHTCy?@qPPb)V8KvR&G24hmMs1Kt2S$R@rRRWwqjeO%&25j%DOSvtFM8>V|FWNM&O5&f%({jzA!1?bOpys^ZyRw10q6tii1n>$hTG(5!Ml%(;|B6@G
3ELvj$y+k;Q$P?lp~M^Gq+yB4L`TIOYr$L+CFk;PeF+Y4HWq!n_TQ9$A#Ai?UH{OQ>Zl!0$7=5XJ`|*O{jC}qWyCtieAZ_0w9C0$@z$*K5<teKqjH1~qef%d
w;*4nQKOAFIpbdIj(G#uQ9H$i3<B)*TJmj!*s_8{Ycf<*tGhPed}76RSY_yQ&4%S~yLzR7ZNT_!rYBHu=gsS+aZUq%!@P?Csuj`CrGol(5V1p^tB7-Zjd5ei
`N4DLxx!`aOP*!G^!_j}wUeA*ymoeN84d||-q-Zcrjzr)5+VDm)VU!Wk{W;ohCa-z!k-5-O3}Y)ma(ShG8FWkL_NCx7sCcrxP%=27(kx9Tq%LQufaVZupy!M
e192%Xm#)eaKiuzmEOxi{OO#^>A~||8n2*gt6-RUA&J@Jln?YVJDv33O7wDk{CK1&Iji<VRlXZM6RkB^)a!ui`|<&83;l`NWj-CJ#R6(`y<apqY0*s|@p3`H
U5`s`Po;s6?Ny+tOa|?W;Nb|nQ9juksc@;u?3o8+Ipv{SF{+^@=JE_pi0ZGms)<*y;-YA%0HNtl6sM!d{0-jrgKRb!8c~^iR9rN~Q73uRHygbe0Nv;P-!+z2
7M7^Su6CB|5A79=)-FquxJ{g9qe`tuGjAl_V{Bg*I2j7mS`vHrEd_l<@W3#B#4MRQoXwcFb>#XTZtGgLLCScriP`mPPMbz6XM|9M>-8UdZrulaB4;=V*|QP;
=K(|Zga&<ZL(^!dxd3JyqAd`ob)|7hv7+3?!7V6(QQPVXAaAn^@H<?>F`e|hR(<F3p?c=!B}E(w*G;vg=~7jQg=dJ|q)QC<eg>DGGkI9jb4BRvLIh_51e^Tt
Mt5Iii(2$BEcped`Nx;stzJ!>uRZi6Qk4Jpu^fhL!wJQa5SfjR50uhwC0HHH#yCIas?ATbMEbAdtUy>&0m|!^(6JsaVjmmlC{yy?CKQd-)6LElHND1NLPIqX
!0BRZDlOd)zkQ5VM`}fSJo3G^LADgFvULvX2brGPISlEO+GGghB^|LfKt`ScuDS}&aWii%c<?2OvSutx+p&$(Cm|9ngQU9mq91Nb*1zo3hl}@J(QV#Zg4DOD
FqsB{(Vluri^vD?bMhe;vZtefgb`#&Q_mz!{K*Oo1@q%^kx(Nix#{OH9e2^Wv_sT;qPyaj26qwR-f*CA^pD`|o7G0}Fj6vUlkj~zUG8&)&o^qQV8%S01d!LQ
qp!MpS`yqKzN8_UbG7OLsvIW;W@$0Gd2WIaW^`(Fdo9KllG1vR=2r$%W`Z;9eiizAkHT7&?$do<QE6c1S%x$=K7OTSMQxh}72(o<B#M)xz{2W2mz-^^5gKxr
7^E;F$N?lVt5#tR7B{7*Nz5VGvZ8DqT#rTBe_n9b#e(oeGW~D|MG}FUD!XYj=h$tq5EC>;kdc+|87xzurW*5mY|{KMB3#{sE<kr<z7dsgb#S_-6;W?dN5JK#
@Bl~HOum_yg<IEBiRjq*7T%}nv}EhCeR2`M^YwBLif(&1^w2Wh^xn7oBUGNmrj}$*JYE9g=$P7pD(dsU%TCUDGFc+0%|=9ToNR2o8%yN>v4Yxn9vBe(BbbNy
8@!LXLQ%~aQS3v|orF8r8Wo#Xt9wbblcoQ#u41%beWs*dDYdCrFCS^+ztfLT8V#I|H`E<$7N7+Iu{m9UgFpQkDzC`oWIJpj9y#Qqo7waAtDVBdT9X6dpdO?k
qn}ll1+(yNk!2Q4syQ`TJ6{48zjxJHE`j!lC*ZsatxJahviLdv!qfD_lw@K+nT*Ds!=4}F->UeXQcUS|6%C^SFiv&UM11eH^s{*U?Z99wlgQVrFsLH~Hm5E>
m9XQ`h;`L+YU^NqXinJd$^4EXeUnV|GFZcexQ||5hz4q6yZ_L{qry}~kxZ|plRLHz3RY)$mMF(oUk21E4DxGz`ZTNp=@m%9{>Z(@<Q~XjwvCU=Z~<d1g$_ES
`_|c*(GKknWNO*tzr1<ku>@PAxwoOX1F1h(z4WKfu5O<GY`i6p@{jukZ{6X|=Xa8>C4rev$E{ZZE7ojS;~0rK>2ddBf%V}5t^KIsj{BkY`Vh+`eVL>n2-M2V
6)gr2Ai=mq5!j*D&+@H-p*o%s^q#I`tten1{r8CTb5Kqdj)Vxi`whI5tyT}KVitgf*bcG9tA+TYT%$CWAquW6BU<6vg-3bfNW^j48`qCs*Re^DwM?D&(kDX|
25#)MVA22j?46!ue~;h4ump4_;N~}-U_&n<yw(&*)pP4H=2T)I@?2%hng&aWbp+gu1~&cl{rMzjo+UE@fh9Z4Q298TKUyX5Fg?r2ieXq$f!G{eMHGMW0oo>6
c>=p7Fbb}_#dc*n{b+fOO{}wYdoEK?(EyR&=mpeZ2kk8tk4`YqZ<Rq35_i?=DO1U6sUX~A%vV9;Kg5qQOmq(*mXUqzz^I=gedn$P>m95irZ?X*)Df6dFq$i?
`RG7%YyJS#cuW{OZ*9O@o=xkO;~$i*E}Gl>T~p%Rk6oN7Q|_15{{9K?!>M{hV`>DBkYc^5kt9Hs0xW#ntJF*WhC_?+d5wT*aQ999Nd;!X$~<+ev`)g?0|SD%
L8CHyDdbt?=Q{qN=B-i~y`;8$Ht_{Nia)_(B7ym%HDT|XL>465``$+x)KE^7#N|n!u>-BhDaZL(HdgrwLkfyQqNWh3CEnQRx-Z1)24d{P)3BX;p%mdVLgNP2
DM$Y{bYbp$9@3+bZ0|&}ffE)CjOe2v!Rw;9)NKM?iG9$7>6M+a9T`rtwBM8&3xU$ur$x<MjDN`Gn|~SQ4sWy7MrftL7e2N`O^L)?*MgTACmb|Rj|7o66VMr~
XY~nXeM|!fS$SsDs|nk5Zg{SRd4x2OogLl0t?>=hG@U=Bx`kcw?9(9~QRXgwX6}<h&_w|UuGeB+Vu!oZGU<@m_FGoCle0kN<w(}JfLo%sl4s=3b8)OPCA0}*
p0Ghdu(&XJS@`8h>7B)SI*`>#Xx{7ad@r@2G(dE*ujM>NUpsG`rRV*lRqQ=)d8tWpzno{MT8Au6@OJ4DqL5s$NUB<6se*W$*8;hiLx%T;d1(zr^P88ovCoyL
uN&L3!Gr}-QX>3Ae*YT<C-TU{M_`u%B-R1RKD@zn1t+uU_)@;s*yde_joqBrXzbVZUZ{5j#sv4*uX48p@3J1Em5ozA2)pLu)-8QbNJ~gE%Y7pna;GbXQWBw2
0E&ZDc~a^tCMMyjaulEUeaF%pnnUuU#B$&&rRXDtHB1YYR-`A~p}<m%p{aZkfig=yjDs8E$?_lq`+D=(fDeXWrK}LUAyb->$1v#S`GO9LIaXvrgot=|q(;(#
v%l5}a8Tu>CR-eyGFV_L@C95wR!@6|Vr{PjHGyg~kJCvS0C?h(u+n$?)gQwUn<Z4;D0-_d4OZ>#)Ogn1>7=U;^#AW2@*SiZsM6j&tz@7D4eN8a{93#j7kJmX
4U8f-YB+u>$|f)<l8zDYEwhr(5<fbX*OI5G&fC8m@voi{9-*tf(K6vtlbDB&1a9Df$+0~;3~fHx-~*E$MCLf&BBC5Y@;a*nEjp_}9fn8{Tt8~Ewf^i06kXJc
5L23Cdo!`>yVl%bU>il{>b)J&cp}>sI+QpPDgIilNvx9M+G0K;kYh;b-rl0z;Pz>TN*y@5Hly_fgls9t_!y{N2~-_n-Q$tN(*U+O5~{SI?Tgz~&sFcDZ%3v}
JrR&_C^8IMLymvkXe_tZCRx4oj*ya?<$e{iLqe0CcqmONq5#;=SPhuF^ed(o^ez?a6_Pc#=f$D$LUg#l6q46k?R<BIsu7otD4SA8MkEbs>yKzkT>K5W!4;Ow
2zLqylJL;1;g0#B4gSZE*Q9spkN5Z^B28L=At&U6tV1M8)%!`qI&U$`r;SprK@32R@s^*3g&%ECy62I-4MEfg_<I8N$f0suV&6_BN0<{701vGW6L5!&OKgr|
81{cb0l%TC_jDGD&0Ux3k~=nF<)wfOZpcn}=sS1%z=xK%NOypxO@3)v7ND!knX<x#0qIePclI0KY7ob3e+ZPuhDv6;-7dS|fUOxBOc5QI?8ObmQ~PBWt62s-
l)EUw;i;L1;K?RZsP!qe3a?gmXVCt}r(n2x{kC3vuk&>Ovf#qU?-h%^D^zc>wlV!3;Z<4vh+|K%A$p~BE^XCBjVE*E>7Hw6<u@eb`S!d<r<ue9vc&=gwPpXX
09MT>5$^g0-OR$ztFO<n{p^|uW^6LDA{?1tbDwSbfRzyZPj?p3?-=HT<+R}_C!E(UZ!$F<q)hwFH%P|B)#J(>bB<)4#{Wc|bfTUFR8`5}D+KULzF`U#P+ye^
mTHDCLarsO)E$<WHs7(hHzu=O&wWFKB)I%DruG+R>Ot1p5cA}G2q!lNziOsG`rxg;KxB8KXZlW5x-erTQj*r|s1wo#>fkM>=9A_MGtwi3@HU+ty%Lfv`+zA8
S>v>xv;!dP73~c&7}rI#L>68W&q@)Wa<LhykJ{%RFfkXTkr>Fiq4{DvDhMV-s8TG|8gevCFdRotUQ{0Q7>b($Q}DU?WhcXjPU1*QSzhtZ0aIyc!8cDmM$Vw2
_mKs^>0HUb!3mIl+6wvzXB;X5qm}Z)jEQg@nS9Z03-^_|$m2^|geK|KJu9Gb8sLvC#Nj_CXSco<6tq$95p|4f#zAl2-jj~(+%G^-o=yoLO*W-DQ|b7x(-R=Y
>e~+19LP}LMM?-!;0IPMtRm2@POjh~B$??9B_zHbk0K52s@g9@#2m}7uY))XYE2u6?GY`WRpe7w)pMKn4e&J`>jd4NInf-{Lm#(bh#u#=B6!+~R?TPaNEKh@
Sv*z+?u+%M#L(2#F=%CIC|JVRs|H)vvFBbiuFR>o8b(v6%hu_l!w{IhfVW|%(8?B#_R|3rF$z15XaT=X1m#nj=Oio;fqp}QLqlugtJ!ZLE(7<uN}2h!NW%FX
=aVxy!9Oz`pR|}mS+U1%rido7*#YM`1q1Muu?Ypy1)vw|)6AJ`I>f)O<@?*@&BRRP<9u%u^y{h7;pf~wj~n7Zh)0Idcvx8U?ch+kL&J5`nSj+=nPVA7+38dl
WnH5EIxN@6hd4&ipfT$c7>V65ZvTxbFel0+b#s?tk)R;%X4tLA=-zIZGSlp=#of9hym)7km4m$7rx7Bp)IMWEKsK;m(ovbV)9}tF^iZ=)`!J@UFrGM7RN^U;
XBF!O--XtYbXGCSRT>_prEsqyDnQ|Ujg#+21JA(f&$$cIM2hOaHH$5Wdx?f<GUSey?}rBd|ESKNvz{a5x40Xbi)|^vD-BbXVZgH*c{HoEGLkvvkqtgZKw;UO
=Zy)?gcpg2wWHEd0e;m$d21X1`qX^EAAP2L{07dnPrcF=f~-~VyaM^>aVL*x&ZvpjEr-XB5Eo9Z7lH~GY(wgXw%JD2_&p<VeB0<*F2s#>AFO{RpAu^&M|Xj2
PEIrr3o}PUcE?7YcPwcssge4IPfBvuw7|XU`>a+*%*h8=cani5wgx;Ip`gY5$oVyohe_h&rNbdZC?S{c>yx@W*vT#~OnU}%VV%+2AZ>!?sfk8ffNNoVgfe?Y
0&zW8srRVE$0_oy0fAb&ZlH_fOJt-!^_D$s?~ZVU&z3Xb7@%2#6GTl`0x7ko2&3vPCIcUH92nf-xctRepNl?qBL9AJi$fKQ&%GPRYi!B0Uj2(`nH6?aGLVAh
q2NhUb&d<b<lTPL93g98*ahxNfN2WVd`|Rdd-|Oauxg{SLvt&yZ{mrW=?=s3-ecEyOdL<Ltyrs@SXOm{|9P~lX>6m9i9!%0KI8!HxJV5r_-yFdFJfCItfgk^
w)A7|YOS&dbp-&_9!1X~RIPRbjV=1@CYdQM2d*h^5(I7RU@QqD!{<N_y0d&6>b(-&NNO|&dgoq%8#;4G(KS8clhNXOM)T6D%e-AKq@>qr8CtPF8m_<ynlfh>
L?2(i9b0pamLB0(Tr)#8ZmNfJohUCag~2bk^&#KN&lKXv63hPC$v&U;^ku6sFk@=@)YOejKbGZ4&uN6385H<Q0z!pLA)Y}?9xvuUfD|Uu>P+@UQJ3r^p*6~%
2cmoAy~)__dz5TgRsgi%7b3yn=AXh=N?`~yL4VwCERSS98t_(VQbVZu7V2e8Y^7f7R?{#c+f{?2idrWuWRmQe(msq4moRwDL6$3Oa$e(-)UgJ1=9t#$zG}9c
yV(i)+T%IA6(F)C3bT0M+JNUUxo40J+?a0GpiJb*$=+wR4;_!bc}~353aH0ulR)d&H(R}XIK0MZnG-92VKz~&L8&v0(zT9Oq%C3I7Euoml8)AJt_+pR$-Xd^
%)r>ALDQ;Fyx<RWF6+T1R{~?`Y}^uNcOl!8oBkEV*{-=aFfZX@Vo9BIy*+%2EsxrpS`??Xd?fR&MTtKzmUte|?cF}PT=Jr3d7hD5EA^IuMvTZ82xU1}4I)Lx
N$f%=gd^XmN^U}($oKSg+WsXF2lZzj4GErZN5{2}bHqscz*b9gKQnp?AzK<Kr0$l43HaTxh@poc5K-4!{Gm$d>y%%4tE?wL|A%}@J#cY2P{pg}U%I*p01U14
Vmqz`J<~dUUZj;ye%QO3$NQw>V)5v_fXH3tVv3U2huhEx&U)Yp0|O@_uu}5~KrOFZli{uKMO<RPXQl`==;j}b)$CFmp{yGrF?A_Hq3YCk5kC_67g!%QF_@M+
o|0o68h;u~w@5y#>@-#~6(xT<n{ovF1)G}nnA@=cKeqx|BsI;VqG8XYl!rMXzGm5nLi-qM12BV@T?-!K3w;D$p}DQi(5+R6x$mCwXv1SzwuBh{X-a|^fxp6e
Y~){hY1kaKu->f{&u9yXL2c9qZiE`^kQftt`BXe{L~ASlNA-|^lv71>`ZnP%&?BB-J7VR6Oj=|6w7htBh>JEya3wN%2mCw8a)mYF^`JP+noCl@bBE;%au7ef
xE*u*j3ogr+6)ok&4jJq<&UHD;bp9_B<9F|54%vYNqPJ1XyfNYO)}rq%q^l-h&JAYu+B*vgQc}+OVzn5tL%8&*vI3^y>pGp=p$6fANO2co`oMn>nb7m+|x3(
zGM-e3Pha<IXd>e<B}yQA~z*yoD<ujI8w4`u#dkXwU>R>iCU(L_W<%D6a;&iXGk5k3>b8jzsxi|MGWmfOQH#w?3Mb`Fq^}|R&}BNz6(KLC!DQaMt?E=hIDeV
%DB74Mf^GdA?sy9auH#x-!dhQD4rU><&nA0f%=wL$79G?gy@n8D=F6j&wBDnFvo3q;gCd;d-^dA0T0l9-c8*2K#`Ze?X%EJys}yVi7|I9f;fR_B!Hub$CLS9
44B4x)`zIHkh#^+iOOG=RYd`XyzI%@fU(JGdcq;is5gi4M9oZH@3kl#&Su=5yw@xAHG*H&M74~}W<RGhs{<_pyNIdZD^$lD_`{P9cJ|jRTL!o_BMpC?{D;IX
u$}#l<#CDNNV#RsdPvitn2axe(u2jIDdm65OLsHutf;aRKS7=+D`@GtpUV}8A}zcPh(C`$XvJNH5{X{Otld*N3fpSbfVe(fui{@?i9s&Lmc*WfNEnN0KO?X~
n?fcmQ-e);vInrz1l3To0oSvKnoz1zTK$q7j9Lb^4w{vEoV}#df#I`$^6_$S=Cn2q#L6l%o!)U*5u3p=gI0;NC!=HF(8dU4M*wWBH}|X6o~7PM;<s5t7t)7O
gZda(CTu!ykichQoR<wg!|hN7xZJ&f`FL(y{a>PGEdE{{qk<-RXpkQ+&y)jW`G;6<3XZJVZ_|P&-BLs-!g|blBOScl{yP|LaIHIHS23$24k;biudG$hh7I4T
QFhgC0}}lEsk5GfoUG@t5z;~{Bnul|6L(*((q7Kn(^c}KeBs>D1#IXgP|35Km=OK8%HNJCH012Mq=5K8%3E~0`*$FJoE`g?bl!7;T0o}mjrMN*g3v2qKezor
jJY^giQ{=5s4GmF=d$5{O-)j@1z{<rLylB|HJ<z*t>lvmoBB%Jmwm$E;?}o&V<*IZf1MiZg#BNcrgj)?D}Ef>J{3mimV$1Ab(CFM%`TYNC)$|o!|e5))!0Up
(D|j@kl2z#Oc1)6!EPJD>REd35}PlQAP)x&CJ)HuvSx>>pDweT;Jb{>r9=w#OZAPA*P+q~L0zuyJp*Dwe+MjaM>}Vjq#?tPT31a0zpiKEISL_4YI#XBv!o2@
q|INOt8*@#Rc6<oz6LaXaB$~4`Dxw%m~6s{Za@Dr8(e8Pjwy^!WyE%R2wTsr4(M|&J$<RSf8;i~h-IzZN-=%Z$_T+B$Y_woC*ad4aLp)u;r<crWs|BM??=|!
c`b9Z<9O)XNKGpAJv784G?7i|Z*z>ye>HP>vXl7tG}0hPBaPbnB)5bCj2K;9fk<F@yhZlc+_II5IDnF4IC*9uKy<Ka^5eZjR@v0jJ+tb;!^MbPgS{q!9S~E1
LFW7pCF<`v|Cog8$@FwDC^3~M;5#0mggu2(;wu!MNub~Wl+cN}d=-rw6dLy)z6t^K#0%cK!rq+YgKwJ{GP+qfplv00L01wl#-fv-6%`jk!#zu<0=PHxSw4j3
4+;*BjEM6Zd=1>XIomKn+zur4FQS@NkT&yt(C=1^eJYtMnQA2bC+E;PI7|uEPK|PR#E`sybwe)habwgzBDu<5SHsYFvckoj(8VJKxf~AK1}l`6=pdmmk~|a|
%XzVDvis+3CS%~feY3guU)4=NW1QwFeiU!lnvOsYrKh2rYD2KVwKvTV+$At!UMdsI;2)oH>lB$auv_A)a@y1H6nThYBm$_h*y(12Yx>P75o|#`a=3dyztv2t
F}*gqwR`yJ9s~zvyl}5@DOX*byp`z11ogangFuUlQoj0H38mmVy7Gp|8=i(LIaH^m*(Jz~84$kGh2+4NTdo%zH$|qe<WZ($1c7Ph1=ian0`(oOf1YZ2LSk1w
>SE7|Gc(2B+<`b2?|%Ao`HY8v%e1=4ty;iLORR_g<E4-vDJnsi>V(;dv1vY{VwzrktklV>H>Y)$j#!=@PK6FG{rvDj-Kv?Z@58E(PrtWEJ{}r`tb%-uk*uXm
HZSx*|CP#C>90szc<ml%_LeJksDo5F;6LOVzH?L2QM)MfL5SJKGi5{96GRcaFFKrH^~P(#(|WNJo5S1me{tz|h+e+CN+)&`Y=bbSLZ`DePvWrk=q{UIxf9%W
cTKAKj?AV?uET#Z2U%4o1fpr3CCbtNA>2t%*w~~`jetPGm5~<*Z$CyM1w5!N9ns^+%s3q7JupxR;$p&`lUIA{<QzNo(hoN|#D*&+Yu4_y)XkV%Lmgo6^~5JO
pJ)>|{e)7yLNO30aZ;+^lMp*)3)O$qSh;KG4$K=44wIG;JZl@m7_BSHDKT^5EN<cFbP`U1`mJmI>6w-AJ1A6u6h*Fje~BpzsMq4tLm=bV7me`mJO0Mya!|28
b1dFS`nAs_`C}mEc0kj$)*%&y3I!)$seR%x#To+(K1Qp%{cOO6@+w}!<hDIo1C^9C=rp>7m{7mXHJ@ydL$js*W8jhT5p-u4EsS9PyX+Ale1~3=R8(_)vUv9t
?5G7e<zg+x%rjhKa-wFMVYzz-Ykd*GEx%41vl#*ZIPgU(j#|rbi<kHzLuOe`=Kd0qhHJBk(o*F;z{gR>#VTQ^$7dDm;$09sU^S9A*q0|Gq2ByU;7*A(0j0lu
=hCs~f)?}<0ye8X9$gS%b^5~it7L%(Oy7cra=c%JFoaaLIB=4dktXXl?ba`Wu62k`3y|;N|G?JhsDqi{*#-w27|}I^0Db5`au{c5^M`2W<bcZS;bLDkl+W+n
BijK#!g6hg)JkmL0e`r5*)f*6;0pqW%KAep*ud(%=38)I*;0F>Tv=(>Z*(aQ8V>`Kq`k-RYz4sJC)G9eX8u>xp0ix63$IYJ9w*Wo(t;n+#(YDWb(44A1m8Fw
9Emf)dA(627(h(MOyl8D6jJ$dxiqer^rF!Z<BblQ-yCIwA6aC)(>}rzMGX3!xmF-OXgUPN&vw}to&_Jw@1VcNxD}99e?=q9v;5sfIg+`c3qh)ogPz{j-+{Nt
EPtO4v@Q4=7PYxAbMdg1Ks<yJ%#hx1Ca5`$-!X6Ms%8*?PV1+CRdpKDyG>l7=RO=`-8ZO7$AP@cXswBxG((o$VykOH40;UvzWNZjS-nhQQfLBF>&xdEd6&0W
gO_L42V{zTR#br#LuCFmgd|9WUVyL}k$$&yay9^05@FoF1<1e4h4Q&Wa>cN00;~j@SqvJbH?=HIP-xvu8H?XxNDp$j8QoKC?A{yGesz$To|8$td3uP3<|P~3
7wdpM{}jO9=lSSiWNuyop8d9;uREbTM#qayb2Ylrs9O*CI`^26cOHg0ilm~sDfReJnDVr#xjlQ!;jauMN=n<Kco4P>NB+Bma6*sA_}|QA9>Gp+D0R6QM-}$<
9f56pzj24;lyrWrQ}jJ1kU|uvPEibOkxhvEu6iOqF+3-v6<eIj<=N261dA7K%(AqVUv_`}2b-hj@%&_pMnw)b{g)S=hwhAh@vwy#ADnvEEpBWP@aMCnb9@=#
wzzEM091H;2=djy573<v(y&ASXFLawY85ruwKHgX{Mk#R_sbwh06GvZ&wk$#DD*4L>_#`?fg*vr+64P4Fbv|0b#^omZ&dpN2QT?gyV=I=<Obnf%RQi>8#n=q
`rtq<y~Got%pnE^_t>Gl+T#ZMcxe`|6u51GaXylZ4GMiL^z6jra<u$ourNcXsm5TTV8NHnog;N<y`!Vz`)})jk@DeQkw-mB7?0=VeK}tEs9Yan{AhyB)C@_0
Oeqx5`&uEwurrvB+IH=1Zijl0(#ja_@A-w?O)ydmK30sn@c63W?2?R>5fo{hl8v1+a00n!mbCNdu3V+47PhOv3XUr^xSO3Z!s9vQkVF)grkV1!y4g%(L1i2>
<`cQ(CntZ|$XJ*oTkB84G(7^uF=r(mAEB+IqK1X%b9o>N%c~<;WE{q1CHMv;oz?Mt>(3-s<<e=!79p{sAn3ZATR7jDV=9P&!3-{<Kh4I*LV0eb0+etVf$%s~
FA~${hwX!@%*6f4^3G4d)ao9}@|DzX?#GxJA|Zux2|_h>QaToDXLPK1*frmagZ@|B2|W^&p>Or-hePaQ^_0meJMdmCJas~i1)D6~0N4FGYzCRUaGu~Yi99*A
dkn2v8tSy}CC@q3*4e^;Q7)E(x0}m@3J&4N$O~pJ`X2`$l_bl*Bj=-2K(GTo7+y+5+3nSS(i1B-(-xO|3&KW7P>ebm^=e4zj!#R1$Sqdk?et{*aR+Mj1+t;m
Tn9)kDg+B!5029WF+(BD9B`@)gr2$!Uj=*=;||j(NucAJh*Dkx{%5pPm0S%lq)#VLSqf<<Att1c<A!LMhA+~ZNS9Qr>FOPHuW0~k0vZrqyjdK~Teau3*7BBq
uMb)U?4(wJy&9tW%O=Tft4H%lDuz5ypm%5R&;>Iyoff$Slw9cHCXT#$j2ftH*M%w#clK25*(1-xNE(jmXm$)=1XJ5XR$w;6-92+6kwD%>k`}>(MF$J|i51s$
(=j-O3cgJ<0Wo*(!^c9Z)jUanPKG%C<S(KYZaf_ssP=3C*8e)^;0en!R-3dhU$gFd)<RgrJ8LynqWY8eq}{}K=iyG_5(ej&20@7pSXQ$4cO@R{>!XCw7^+hu
q~QX7aqhwVfBO|9@mr^yZxIo0_cOosgMvEJa407Kp&J$tL#BRZP()qpc>8zF!(jyYgCdd}yS69()<5Cps*#=|wn8`=$weD~T1J@CBPm-7Cf8fOcg<W$h9vuy
SEt%X&JAX9nt-ok;Az3By*w!0sj~d%L8Lk-dXYFxM-L6U-SX&(UX{g(n5C!1S(!~Ut{Nu2>OtBhG#@7msd%}KEAgPk^mVt!+skJnJ9Y*L%BYNxx!agCN5XLg
pza@7+Ow`;2;|*TEQD4q$u{(m2oZ@EbQwCDv^3waBo>-w6rRuO5Cyot$?S3Zk14<dU5-8?ngRED-uWWLk~Y+{<3PVj_FYjSIiakR6x_|+rR*eME5o(gB!9D9
2%{9j{x0KRA|8Of><LgfT;U^}G`x!v^Qz~WA|%dAbqjYCU&%W!T!2|rp*-iK*)u@6Z}2hqELum`4X)+uc08vnr>Pnr>nH>XtB(PEWIB~d@7hCshb4q}QK|gb
pEM~4ROu{F5Y&C_+)Qntcm=L;`Ud|jzgPyNw%Cc0&OQOK)nvQ+ae@?c2=y<KL;>HA4~tM}Hw)UQX1sVk(pxACD5&vSNP-r2I><Zp*J<@k_9<ZU3dXH*z#Q^6
K#zL481|=QLTQ8v9MLqq%`NSRqM&CP<I5`@kDEw+01Efc`JJ<@jIo9tFInCA%b#YzH8Zbr(}{0_z>q-SnQ6H6bMfmS^KrK3C(bdD4g^um30b}*NF#8z^L2$C
#AQ9-I=wU!to$D}e@u|P<PwOueWF~5jrtp;Ka->_iXdhD<DrM;n793`MK^yH%KOWOBm<%+Kcy<Gewl}74nIHRW>)4-*!+XBIJT>jaX=PLmn7n}V!z^$DSPFg
+KY)A$95iR_|E?<U4OGg&76kTC&QNobYH<;_xx(&=cYT7D})a@w0Lx7))Q$GH7$A(hLOxK?M**`A764#sfgy&H)<@yFzai1!#z<nEaDc@c4*GrTGKf3cmwu(
K{+_sDrqv2EvlMNU|-0WS;ob*(M)|O9x=Nc^q<uo997xxbI9J!0#{!@$N_VK2RndO<HI)euFkx;a^%nnu4Sy*%HSP9AJ(`eq;@>z3v4>*T%^tp_Jwf-)Ecr-
^yxK{>h#^a(^66=ISo-2T)j>CR|28Eyhp~#%pv0N7G^4Ax;5xuqnp~>j(*3qU-9v^y+&+Xg;IBFj0NOn&4y7AchQE1T$Z;hWt;kESudf{nqgBLNX*M@!j`PE
3#{~WQftHZee@%QmD;-q^+~VN2Ud2#q0>Qh=xk?wV*7$a7izh!m+;|L2?Oj7rW<XzF=tW<eq({ypyFXWMb1VzE7)jB+h$ojPs*#_mbn<bD!Uiv(uS2;#3n7I
(euZRL<7<k6;3P9J`EX;y&JX<`JP4n$5$Y;v<2+7zbLn<V?L<91Ou<7El7e|x%2OL*GzpI3{C}LKon29hsVaZA7ntD_*BnUZb6t805kz&8ZBtIONFlOJg?Z`
wgic7f<m<ogx@nZ5<Fbkf_DF1ap2XPw)mLt)^P#7biF)%02N}%%kL~c-;`6S4N>qn*}BT%xGJsYqLB7h6MEfK<q{;_gLhK&vGvE>19EOYZ*whIa@RAq=JBA6
r7+uO$(izRuOESt(!yUGv>naTmtNt&jHN;2nOK>|fZ<cF6URpP4%@-SA-wZMN?Yl9n^)z7zD>e&6Sle9emsuTCkSH)@x+IQ>pG!^w3&0$pqC~|_R62Bbn>=;
5eBv;>GX@60@cTtL}*u4J8yHmNP+{zW62V8bNM!Jne*1&Al{BC%JX=|M?9!9n*uib#}4i?k^JGP?$sI)jEOD(U0tzwiE1nWY@OlsK0K_u<$>@z+_5Y}8;p2a
^gG$7*J2GMvbWnz0GXZWmi}@!m7#xhm}Z=c=tRZ7n>oRnAJ@A$asWG5BuqklpHf{(zFMTVOZat{2VqWcnW(Bu7%UCiu&kh5v@~QpNvr5~N^BG1J@)zQ<*qbs
D->v%+pJY|pL%|8Ha)}&+bDFSFc-fGBz@*Dpo?RtHMf?TGgmdOCmEUgDP2!{G~aS6Q=k5T#<Jw)i!Mby={lxFQpfb*{~VsQI7&Y`dLS0ncNoO19^*gTk=4f~
M-eC)ye(hF=<|hsi|1m6fbQvU(<PjQ=SY7wl#j%93<djm%(ZMgb#%oVD9%#su99uUiu3aWQ>d*{IBeq0knFQgHCO9#P@cE8i>9q0`*RvB;ldd~{diulbW|#)
3g>90a*y%!gNUm*%)jn9lZAe0h{HqIA&%w+DF@XG>57?WKtDt$l+#Cbiu-DpR|0UA)vV9Vye3FTO`f~GJY>{f>Fo|KKAyF8E$#flo5z5+S-f*Ttr(n~!6a+Z
MH7{c#z5^7cEk)q0&1e|(Zb1`DfvB7kt4Fs8^A#bgcQfWq>c%uM_`Cg<PD&V4*!=lu}gJQi2g+v!66;6Lie4`0MO*6@OCnBw~dPwG4N?5c(ZTleNwZ-CWrmb
e_5X-+U`&G8H#vabf^)7205y7K8A+IQrUm_W_c$R!5oQ8%?;-Km!SOH_FS3T0_1b)LAwYE|0Ba55+{#_Wi7GzT#{;#u~wmd*GNc(k>L3w3)@bP@nTp3m|k1A
-njUj>-DvblaDdFEX=e?Pm-i-{Y2V=>-v+Hj8XY^I;PTcb^VaW>>;h$%^)YTw4pujV>Jv?`zF=#M`Hq;m44?K#T}RBpPRSp@xq0K0leMp*%yec4(ZIh+G$Vx
c0gtXEKW36oGP`iYw_EX&eIGrTW>fAV}?l=YdbGzeXo-32l&rRu_j>nA7taX_jU_{-iO~{FjLt-u4yrSUYrGwOe2>RtfP7jUE^6CbLpgLuoO=Mo|Qtgd3%N^
ZV9%n=zGe^B7{u8)2B(-!)IbqkWN_5`jwQJoSpmYS3VHem`n4uQ#Xx;c4u4+M2H&Pj+UcKDGd7XyFGxMKLS>k+v6u29D0h`^I1^zqwBN^r0rL-pH&*D#s_s)
ufVTa-a^#MJ54{hFujvT=T2dnqt-kGQkr?i-XaK=tmqbBq#%OnVa-O~Ao-{WC5M;(n}S;FE)I7Q@;Vzfygho(Z<09LZ>rx(h<)7?VkwGzlnBVz^hg8^QcIHk
yfGK8!yQz;h7nl2Xw;&%(nlOX9!>sCni!aaK7<`pR&dB*+rS%LEIL77-Z@)2A(iq@>J>D)xsT{=Rxc?lco?t>_4mtCcPp9%T{Rs0ZMV&$kf2R?g!#gWYe)8d
Up-fSQnLL7AN_&rcM1!^2#_=?#*n3?FCX$!<mhT1>s2W4z-eY3PW{J#gF#XTBi2b^I9O9O!IDqjpHWTDBet3rh#3XcSqYeV?X%{v@=D)xa`JmOr6(~rV*fs^
c5&d@i8tXpZl3>w56!m1=SS6ng45?)(n@a>4iOz0i1qniGeAK1AA`nGUD{rJ6ogrl?P($VuA(WO`gk~8;0?|qw?1HjtJ+!U4B{d_n?)3L`){<b`H-l+#EGy0
b0i0h&Nc3I39+HKxVo#7C9n~TMOMx}1+{sDN+ZW8xr^IYDoP5iz&JG4!{L(z6j{N5nX6NG2%41;2)<pNgU^S`32&%OW{87fUp?ViX`O~C3TVcZ+Q9wn1rimw
hJVBesfN7o#e-NF$A@#m3MNz}OSv(!Tr!)v_UEYCfpyLQ44oi5Zf{xOl8YnS#mITA3)$zTL4B``Og8XJE?J-exVTWAqgTk2?eY^6MIcxSobIkj?ak=4?#65z
Q`{*!>8_z`3Si|&AhE$FXX}d}1sL3?jkQDDHyESN*mftoWRZlV%eQYPIu$ch0p6ZX?dI5Vhl5^slg-v9p>+tJG?wseAYo<-9Yql`l+JS}*5%u#c=gBU?*Kc4
zJ}o8ZocZ9y{wP*)6Qhg$HUlwujX8*_#GX{6gZP8ZzaAQhS&fTn1*r;ptLx&lK9|Z$T{XX3nW3<Qm)@s_Tc-k)ZoaG#iO+{t*+itaAvV&<j;0_5<qDkKDqMb
S_E+o4@I6n3wj?!G#<=&bicNCvOpi#SA!^k%?Q$1Xa<JZ1MdhC&e^)RePd<#;AK8%cVt^BiNme<+=Eg(a=SQ>6Pn-TK8Rec8r{{dt;GT3Tt0TY-OQPbr6f~6
u)=rhwx8sOqAj#TH-sQIv;FlFI(e0+id9KK9tD~_(I@0QZC>D>jVWx->QbxZGhe+7Q3x&Ki|0RES~rlGOzM50(EW0Z$Lke}005g8v*6-Yr)@bUhSjtj=5BS#
_}K4FxVz2ew;%BgYDjJy0%G;Sud&F{Kt?Sz&VM?Z+z<<2^>t0{=xKOp14~0uU%X3F@8c@_wOmTMPo&Uu^I$=Qbk+W+Q^4$1G%-&V8eI;fx3SArMJLNJD2NBm
_S_`yE6<rWY$4vy537Qcf;m>zH293hc5)ggxS3RM(tKiOE?5kXv}NI*-qKENW?F;Bt!oL6bHI&-^S7#ZMb5PIH(@)0<+h0SZA+Sh+Y6M@owhRK`DD26{GoV+
XKb4COFUDvG#9#k`!6yk6LNBKt%y1cky{8SV3B_QBbayA8fnb+P(~IYbH3Q~WnBGce;vu~MrI;FqO2jrQEGqwI-TdWKENGskOP0Zda&M-zIe#a^Ji!e32#Op
Pg+X?Tw;#j=H1bU9aQ40>=*nP)9>#E9_8o$n+U|BJ@u*<Qxw<lw2ev99CT+kQ2=CAm}~)e17gd*SERph;40Mct)3>#a>dQKteHQ)%1qu#XN^n%6PPW7x$^PF
tRA#Y%7R)s1QD^Z=ti~nx{r;r|MJmdT<MRVjx0%#y8BcSNMqa9Xax%Sr&U|rvsWM2ho*7t{{5`(%6J!9MU_I;$)w!xu=eE2``*+*Jj#GIqkOaMq%SKHt>Ly$
$Bg)wi@W)dmpT9%Na1-kz7UC8{XOS%v!0X8-|{`_u_2=7M5e;r-O_w)p;^IyUZ8F6Pb}M4XQS>P-hEfm!M21Znxuu{V|#|n!y1Is%yx<U^YZSp4{0I{(v}{*
@V$^Ye<T6SEhuR^!hKFS8GW#Hi>?aKS$ayqR#ukriYL{82hk>UOA(}q6c3dBj)R{tiun4kLPVpYF!fu*7j%SGA_B5*wf@O?VC{%2B{Pj<!&DkJ5}^Lnuh$6}
r_Mvh1hO)-y4l+ZGeKRVwoZ9v=pm2Zd2!mVyn+xP=VV_YgCGl-)UJXQ_V>uR(|KvFS6?{~*NhGvXA>i1JJ_z3H|9o+D<*J}$i|f``Y?fTswTf94kF5^ceRR*
tNX8??%EC3tQy>VNui7e#W~2t9OCer6mD-O`c&&(;n1CPwT{=VsKtQ>58f~VJMkCUzS=HN`6hK2TWtpwTTt7|xAW|h^Bg$5Fe4D7qg4ElG|azl0{EWfA8$mM
%mN{v`keS>Zz_lz$?s?J*Bw5)1&LTU0-+8kd4`yZim;eY8&W2M;2@XZj`fvVZUL6Si2$^9Pi7e0LvE~7eW|3}m)Hnke9Y26*&2Xssg7?9bOuc9WVYaCX}{T<
9QVWm>#-!6EhlQjyq(TRL0JbelPmXYuRM~D0%dW}-~e#`+I={SQvDuu#WxAD*Z22_bq}kFO9w6i(8b@TGtj)`eowabUxB5ld}nC6tPlNP1;@+F$8|OFbpDpU
%*-v+o4g69!p?J{E*^a6>HY?pLABQkmU|sAbl}?`uwB24bzUM8^-GRYh80SZw5$%Y&@*tRG)*N%s;yHb;IsACSZzx4@<ONe*g4nVNojfeRS(+F5~K*vL|Us!
mhNHoy#l$118kFm_dMz!mR>k9c9Kx#m}6A0f+Vn<J)M^QM-y87Mg)2Ysg;Ti)s$QG=^YS*GOI@FgxZpt{^dq6XYWKtwzyjfZ1}X5-PjxG7yxNw;G>F~2qIDJ
f$>Ce`V)gOcE}Dq*$je)nzqP&0qN5c6jLP6#^JHgAPtfS6b%Jp<8dk1-rkTxl*hWt5b<YbQQQCu9ZNY7ygW-pD6IGcoy#ee{rT|?vGdWe5b4wD*0Mi<dNJ7@
@S)9f$Uh}BiVLN<bA1d}OLlE=)YQQ}uMvk6ifi#MqY~ioCzMG;2&|(W03kO8quS$8W+}%Kf)SuuRk=a7h~qjguHHYK#A;*D1>`uT!Tw@eC89PhS4Jqg*B_=*
Hhp${k<}_rVI=kqif3uz^Ki7w0wj3_$0@%dNs(%hwy}{7%5j$4lKCth#()k>!=sXwxF(DL2<8aEwsqi&Z1g5w=5uLqy)HO0iLg9yVO^QA-A%+46^(faV27MW
qcC0H+B3~vN?P}(0qEgCe~cW;YPHCO!r5|(*sa1IHL6g|HFuAmD9TW91n^fn9V5}{gZc#)Z+3tro`F`i6-LAfOi2GV1=>E}f3oJ-;DXp`6_${nF9Wp1**6Nq
^fG9qyHsjqcr_uzYkQ<<H|G$oVoTV}foS?IC$V;sU%C#PxVU$zU&B{{%R@k8@4DEsRPmEw_O5qcO={>5NOE2ivsC*JiYf~t*_gPNz-U&QR}nBqu8!x>;ifHp
4&c{wzQJ;M^7u23jkLJW7XIxUbt%GZTRtA63KqqM)y)y7s0{;gAqXf8=R%k;$i7!ahs;$aZC84($y(97$@-ewHvMoEbs#5}qyoovHz&WBlc1@ekwL_~81kY0
|IcMPj7@&ueW4EQ%D-*CSiME>L~3MvTy|F=(V?3%!|{TIQ!$U8h9q(T=_0Ra3_xa2;M7`nk=nRVU)N<d5PHCZ(zQq$Ef4O?b?UZ({*zl_;m+5DaWHdGgddFJ
uiR4O=Uuvk4iSG}^y~-ZMJKMT@u{3nx*hTwV5z(({{mAO_CTMkS=G)tvr|M<M7c{7ryHPHu3~@=!E_56fJtYT-9bq*Dx$ta_z~K-ckmi+Qme|6l7uRbXe5_*
qk6Xxy?&AjIMBF?PU><Y<tcp>*Mf2KoP6d2u@6Kq$NO*=_61_txw2u>J#1DMKp_2Q3?)NIB@5Y+?c^!&{)K~ONS8Pbao8=9pz|C#Qk8~G^SeO0+VuN}`3i2b
M$0(NV{R&d-4RF@P6=bZ!=!mDwrAS1;mOv>V})}-jq}JnaGGeQ5il5C?7eZ3$nGo=(P*xw7;i7g9!gmC{tkIY;X$@i^#_WcL~RL^MrD%EO9aX>z@xtJa1vX4
c?BS0(tAY7VCmjJfw!HjMC3(EVmazV)>Rv|wC;}ie_^U=nAey8#Z(-LDxv$<HJclk2qYV8g6#*cGMqL>@1P>QC(y~!603qeTLYplM$YTnc{D~rtxvfKVu4(N
UK9G<8ite8Ey_tvSHZ3~9sNFMjj;SOkmNFh0jl7}x;&v;E*ikMD(%J1+in2-M_LD+KsyE~UNLcz?=~op%Pnv}1|khg6+i1{5!&p-oQa_=r23M{Qd6!xSKfop
Yk@UHG+?iMCNxRmDi<)wV4sD@*3S?@XGzqP(P*{)%h%S%%QlgcE*PU%=HqK?4-3g;-{li1o{lMYVd06*Gm@#GP<4sGFDU<OU0@>O%&?waF{T7b!9TKhZUOLn
A9QSlNpQ7d`d(T&xtLOdQNJBveJ91cQqOqAHTU2Q^FADgyY&_lgzFy5WcMyF0D{3J$^lyIFL=qP`vEnQ#psWkEPyPRj}3wo%4`>L{+2w%qv4=(@+QVH%ed}S
;=G9tda4TbQEBjc+pag}d5t9T$@t1eG<C7$nJI=rFLtkXjrvhGaBHw$;A^X`Y)-T51^|aLbr>N+Ch_8E5(Z7G$SaF~CiayHsqQh)+_0W(UC9S=-Y*8rDe=L-
!(>@`fpHLV^~qaX^TFgqBvSsk^2IPG38-Z1Q2OsW!<7n`?Qny*DD}*MsyHsWJ<4IR>;2NafyJEW21%$PcJYRbr}}pJrJcJk9XNw?$lk+4>ZXnUNu;_6q@s7b
uR4R?>!gPJ4=RMM6#w5$iK-u5R0}elRQckHb=44p!*vj?T|x!TuJ%NX3!ghseO~Sfz^}|5T_69oR}+MN@lQKPS`?u04T2P7Q7O+3uL$$(F7%B+-yyaW*t9XV
-K{6Uhmzr#Vd-DH$9EBFIH8w5L>WV_v3n+_A@|k2SKq1049jysGIAnoAgRdQVQHYA!B5MlX;h27hA!2Oy65aEr>5u}bbu~vT3zHl3x^d<)^iAN8Ri9q-jg&E
gI)3o+N@{K;4(UKq{$Wh3vX2lBP#4<)WhZW8VF^H-Znugl0k4_Ua~4d1bi^kpl|}$85Goo8;z4B?CgZv4MO{>O}Sc+6q45i^~8c+@FEx%rv9cw-nJXe6(mTK
wDt7dqn6lGjVLoqiQ%4ll!w=)@*IhzI^<+~qFZ@();>R_Va)S}6+*JQ1h832!DUGdesjMA8nwB^Td_&afL<WNQ}-af(ci8l%GmulCv`5Pf$xSm`=|ZyVwV4z
o%P7924cV&qzK5+`skUGnehY&NtL+lBaKt#;}xb3QGpO2-h8y)tR|Q$z}YkDUq9-cT9e?YTLpJY>64TgQo0>CaZC?i<#=%E)!T4$I)<D?s!&n&I>Un*<+Ra`
h4@=lHq5#&v5zus&Kt)0Nw9ZYP&IjFb@wuckPnJSBf(HF6c)v72FGW1vNd)fSDCTcy_h*9GAHO<e*qqL1<vYwQQx-6+O1=?!yP=UVy+CD`Juf8?%MxLPFrtt
P0G}vO@vDOC^;+BjAk{`Yryl4+Z$9JTMc``?E^#d&Lp+9y(px-i$Gy9s~)#_KO5*AGTRjOH#TbVEY-J^5tw#YVDD}c*YDG^*}6%l(23C&@%+?=K~#-Z81<eS
s5MH;*LbBb_9w4#PjWT}U1F<p+S?1F&<q;zlmHo^`+Mv*0PP$qiJ!MQ7X2&`<hoJZ4-1b&0fNg%%Z%1jI@_|g6ZjdDuA>DgrV|y$sU9AE!<i$q<8s4!K9b_?
YuiI4?=xM18(H`Dq5*~CRXf6lNCM*B$Nkgpq&a<U_do#gO#vHj;oZks%teWggWdASE*UQWM)79AvTis?MqD7pfT`>jzv&xpzzjG@6fh%Z`Dy}pR8(IJ(>=l9
pvck6vAb#tLTa!rD2JQKZNuKv1<yPi!Xw{vgTfh5kJY>l{6Nt8H<mCu$V(}WvdJ!7?(YrnV>B@#v*9(6psL;sc<64WcQKHPxZe1DzIyOY`}^msJo0w)6ntII
G{Z^)qWcol7c)|j2FTJfESN3s35UJmoyaOT=@<|THcV=^hOFtNQ@KAqK;phLK8xD}rv&?R-k?a0$A?KlXzb#pppa<EzLZPz6v&Lyg1e@U<Rf{5@5#wTcew-?
@B)~Y-sMOk54!s%z8UR`)1&HDRGFRo!3jJ`YJvN-dFMI07lE{U!o1Gcw|WW9fB@=xo|iF7mAZ2k8Zd(+2mX@0?_w$Gvr-sDcfU4~9YENURwXgeg@jbOxQu<%
e}U5a;~Q%xchf|M?>z4hIMjP9JBDXyPL*1Fk(?bjzuX4@=V}OdkApkxQf8#SuC;*+3O4PUmnsIOd)AC=1TZjJbSRVjNEwA9;_I|V^SZEt3-Gno?LSaw0R9y4
7QGm+gcA#A`E<CMt0$-lKcg0mIox~(oOwULnR@%0IVHvs-am#WhxyBds=DHO%w?OBTw`2&=UsMb7wZ}SEuk45AgVk;YyMckhkGIy<M36O7R;s_7+XUb*@Z@L
{rBwCn*BF2o<?DEpa)Gu1lu(k3_+yFHQR*@2)U^|p5h^-^q%`?;Z8cM)f3jK)z{C>ZeBFWV#C*giO@?a<2&WCK|5}nw5a}_Pvlsn|4cs}eUfOo_e^C*+u>)y
c)Vc)p0xCdB;w1O&?fk^=2^f20(kKFzgmTafl|Z{1%=(AGT=xuC2MTwzfZwrwqI@eQ;ez!64fW1pmqB-37IzIDLJkoFR5jf;)0{BFK)kV5|sR_DhFn==bvYo
fRl*<>P<dUat}r^<`AI_BZbjZ#2@7DFt6yctvf`y$$`?q(c@3xayTRkQsO12A${{e{$Hbexrf}O+)}s4#*UsoE-6v?Lxrg;?oiR@`~HIG%0)>wU7JT@Mvr)K
&@oIT+D3{vRgS2Ky#Qi0gG$le`%|ZYm#mNN^b9en>{x!3yTCA!>e)OZ7<RK$ahoc;BqfHXHrz0H9qP+ewJtO{n{JKPEO1wIR2S|D8}F=GLi2c1L5}ge>kC%m
B!B(Q8KGQU%E%EK&2X2=e<o~yKYc{)6jiGAP05pT4VU?Py0sSa=SN|&5pLYLIZ1%?G#Nz@m-|{$2d6d202-v{nSnLFi3co`^f=gm!jD$Llfp*M11e&Q`ge8j
C6YqXa#kinQxJGYEM8<;<?-KXyQb}uzv}#Wxp<8}fmAu+M?Nt6WcjBv5w~M8cD$vQ{B-_|t51`1`}t?#G`x;w!qlnyHS}y296I@ai#bz=4kQ9_k-^xE+rC^5
$z2g+*T%l&N8@~brQ(%m^&v8Sj!ZKl#gyaZYi07mc>weAyRTqmsP)n^V3!0DGtrC-lp`ZfV4FM(M(3QMufm5}A5U?BQWdlM<w3(K<YucoHw*?7ECC45$3i|s
bIp6?UCX=clUlczGyFF~4x-4}z7EoV2YB5(gQR21dc71J=aRVfYz!yC@Jpv+c@I@jfY)@zSZwK;28pr|7Oopr*dh#T);XwY;}j}*o^cg$Wg&Rmsph5K<8(_H
i0q`Tq_{2Af#|`mnppGVHT(5vRpWvo=GiAUQhVo0SO0Pgr5D^c+B0+oL4G7MzY|~Ibdaz}&cRd%r8j9o-PEPgjs~E-2W}#f!W=W2Qc$B^Exn+5ioq@ZZSQ8m
isv}862@>x;TYiK{GF|3W0bc2?PpgXse|!w;WwwV#Y>36{A>WUCrydMu1iV@%uVLPan$WOTqJdPF3Px=>lqa2QgFT?aH4_hV(V&m-wUyat~1P%B6W3cBLHeQ
P_i3O1aYNJ<E`pP;n;jzxRX!gZx8>-gPsG5c%yKzbmSGRtW(gAyJuJ(SIeW7n9OXKOp2&e?9o~Umc)*Xtz#h)CR@lK_1=?N-~;PbE~FM^DW3>H_zyQ2Kl=}w
K6}7A$5fk5BE=d^F5I*}Wj`3NERG!-tW4oa_v+Ttl<ZGL(4T@6=O;kZH7~}oZ?w%8Crvw2MV<?Vjk4mhw@e0F#E|aEE~GcWz+MMP*cXWN#<^$Rm?B&&K!mns
tfXFr1m)M{cBKsoJ4PEm8i?Ol*-VcY$MlZL(J{)I>kD8gD)co?PaUZ0xleduf|>zD-HOMFEMn^aTngZ_|209ktB6a5!;zu(l+Esr{sdW%r~LkUBsF$F-hUjk
!vZQ1JB_+&<{Jkxvs_pS&bRJIa@X&pjeXv@&4!iV=5x)&xBvDH68_esSE?=3i>p?b4$g=_>o<@WMmMkmf-Mglykil6(Vb8j?F8~$Vfgbv5is<G7=$2OWTx4*
ACninB9A^eATeyMTTXkuvLtwt?>K<E>6gVF&pMuz@A-mJ^boYgt9L3&hF$4;2yEmGXe{tXfO?30*X|009h0|0!Fg6r)7r=VCahqe2GTPIkRJCUX_?E}dWzX_
iw>oFW-=btzO=%FOVW!C80RMQf)K!19iOrzks*K@I~enGek=Uh{=aG>-@ci=!=4-pruJD5XRwpKmFN);(rc@2R~l%`ivwEIP-<GtmVaz-T4d*!oDW6wuHx1{
+S?!Es8X!Em*oTSzMO~BDf7zj-=M0dWu?NAq*U1-K>SD&7VI!+s95J<(vMJ6e%j88Nj{_IO7ad227Ztl#q)w$Cdz*Z(q!G@>f#E;Amok2fN$I^Tjn<ey^3-S
>C4}IVz|3kqaGQ$g*E!2Cf|8^W#aZ}ZSLKOfJxXl<?Gn;xw;*^`R3RoE33UA&h;Wi=C`U!P9~_wEJa?VLU~}uqQOAp=&Xtin)rnuaYvY_&6Hhvi~}H`nzZ)(
lwk$6N*UAF1QbWJPbFpKVhJaskPYi}w;6-|qRuw<IbhYf|MCPQC4FqTE&a4ANF$f>?$Vwn;V9q7am{t??7Djb#9-z_b6}mv0{<@HbZBI*57+niheNhpz2-t5
Yfgwpr@iaUV$-C#pfaZZ5)7IL8y?d+IAv24p^3=97bpe9b`MATFt~hHawZLTtwf<o745rTvdp&3hKTwZ*(U_H6335Sf0n;)CK;!eS!Yk3B`eOCkm|gTz|r%b
C7HUMFI&wdkk^IIvCx1|3;6Q}3WiFioUObGUv7g8FQnuW9w#YfUOc4w)T!_MkDTA7uC#R^RTsn1tO3~`Z<yz2Bt=A}Ca?b`VT<iHrXr<RH=h6#XT1a$#Bt#f
cEtfwSTBD%{_Wm3i$om#1lWLD4p$UC$bcDLT>jF%A<Y&P<d&+z^ky4*rhpk+!uqKU`ygf1w!z%QZ3*c}Uwdi*I!&Lu(7$y$j_nyIuaifpQ{n8j3_`y=9S%!|
ko|-8)Nn6e21ZPvFzButZKp_!Laxo{^~*C8Yi>5iR{R5V<dR7k{W6a}*v17)seEPC_<@e~`s-Dogl+S4?B<a)N@HJxcAp_V&YqRNSGh9l=<{2wA!3r49_Cp^
EEB7-8zljFo2t@=F#7sT5l-17B!}MmVo-H{QliNqZ8OS@AeP$dULkA>x{H`b8eGW!cn~R-&zVbh+$e>Vb|=LK`>fl9whE{c<_8dfGTfGTv*T#<@d@D^nOU_j
-;r~55|MpCd_4eXuCX@&E)mRv5PROk8NUVPB<lV2JBMXt%>Gs`chHml#7QtiUG=*@vkx&fnj_!%QR^5b-oqP)FeX5#AA`>hNvbm2?}1aBOnC#@4<?O)s%%4u
s(X{xc?g|M_H*>-Nvhg+(n(^@<8A<vQ_)*#<W084&oW_}wVvR(V0CaC9>#-+0HtDidP)XgGHQO3iGz}`*2|+ZA3D($Rkwx!1%eW&Q~=M>wBi3n#0f592~3qd
Ko4|Ih{<VA^=DM{giitWA9G<#RsotfQ4nI*^w49Q{|dg?%RQNNY+cpuF2uihY2objDvn5|@KK}%EQG!K!zfo?GW_rH@Kk?bWB-Kd&21`XU7cV3hozD#mrtdU
DO+4%99K6thpX#5S(9z<`%?kJTTnT(5u*KS*<9)8FrgaO8W9e08jz?A?SbpQjZX&M9QxA`R=F1x_Y{byhDS%{xtxU06P?wwC7&$DOX-HimFsWYb>$%E$G3l$
9Z_EsQ}M#A0RHyI5N{-+O9CK3HVsLrM>yc!xFS&3%tWlUs(p(N!9#k#*-cGXFF$TA??W*sV<w&7ouR<XZU4?18yH*8>+&lIHcZQ6XqLzG7eV8Wv>5ld9+y}`
=~604MF)Jeeg8b=&X02lH?4Dx0<q*#E<7oMizmwZ6l~BIkgSr$m<es(|B1a}qriJteBOJRTcrYu;|9Q847mPT@dT8^c84MxMBOPxXxwWA&u+P#56F`LUeA^^
KC&Z3@%ZQyC|Hr!Lp3v@6)=n2xFAs=3_7sX*eHdk2<e%d0`0i{4q!t7tyVKqP4)23#|d?1C4(7j#PbaHM?5^ayh%QGpYxu{m)LK8w+!a2XUq9rP$y#Q-L^#Y
FSB%I*y_K!p!JoaB>Yh%7$kwZeaJ?5K=6f^nrM~&8?k*gj{@c6KFwv;F*MEk3=#7su1paEl~4~L)1kYcxEAkFvU({SCu3bH5EurPHlI}!5svEdNooJk6PsrY
RXj5jZc4Mfbx`IcxUOy~mSN(jo;U13h`P^7O^<D@iRr^|G^i3u8*l?(lF@ibaqCpl)=vAG<`_!CLs$mpvg#&;KO|=&OtU8PTYoj@rlLs}Z?wUQT|vBBCOX=l
JMj$~f-OkAPpuP~`Bj414f)rsa75jxYqp{~c4r9>z<K&iaXQ72ngnPb-XNtVtRem4HW$~_mR2~}Zw70IDS8$%2updK=73<s5VTPGCzQBIyp=yfpoxHkGpg=c
&#vL_`n(^ld;Bl<(6pp}z{ivo96TZnbK|N%fF;2np}^I&;Pjd5K<{x|KT~sYatlGQB!jOL<Bx4c!SKa4yl|PfEc+t(F*$NR){|YlthF6^IBUSv^6GH)76sz_
GE!Z2d-}o!DbUeeCUFwads>(cyg4gh^@MNeAcbImgw#-lD6uk&o|$JKxh|uPiiAC-17DuQbO`Mj<M(5*DoP-#zrRGq|KmmC?KMYPenB&VQuh?ftG<$QA`H1|
<X45(mCSGz#aN9gkT=!mwLFHQsKPruMK+0Cz2{f^g3@dle>UTfe(?2IS0zk<IcIn|xgMgUFn?3lgWVXLO;cRD&Z8_3Nv2!}W8nc11(l6hOizk3N(E4JLC?@h
Hb2pg5*LXnf!FV`sdH$Dni8&#y<Gg&4#>LyJ^b*unsWie6@O40AbGVe&ZXO-OXh#r@HlGFKVYX-`Rr1Cp8k;nRBZ7=wHc#rU;>QO7^bjODOI>J8yp!<q!N}g
uqaKak+7M$YY^Lt<njkPlkv0;ESQ6V?F~=TKW@T<g*2bKx=7wJ&aC%@)KV-#qwU;%&JVIDrY!pfomm5Hgo%Wjzl}MmQl{J74R3b@psQ7{y&ZTPvB?ev)W%S1
TLN6tkz@vh?a8swBA`eAkhpfSSsuUwQllf&3NS^^^%lJNAdgx^bi_uPgQ0t}Zd!$d4tj->0UnH1WDk0CC~=0Kh|BJ!m<#qMaGS2GPxMz)^=A2b`J#7U@5VB0
cPZWq3<rL<=|<(rF=-Q9<iYqrG=Kvvs~AGN2jRp;BA0|@sl{k4j}x$ZDDZAKts0WQ&L$2j1hS?-DpXHgWb*R2@u1!&c7~tyUaEW<St6&e-U%_|7Fp!|58qh_
sCh8d$7!^6n`FJhCf>CteqWoBaCr{_-y(5B9_O^`L$P=VDqy(WXc(MJA3KT9yYOW&#m*(;O9tgGVCx`D8sz}j$1I540hy*cjtfO)N3;yxuFhqNSTH9*@wj2&
C@UwOPr?bf<ByqHwhQSZWaTu8KwTXN_*&@`_3+o-uZC<Hr5&stME%n@1;larjV+)sUe0WcM-hdrkpqTKko)*lNd2(Z3_afr#~h?dlWo8#gXCcQ&%&bAy}g}f
GqUd6?kH{7rIMY8Om1em@{C2r+HbBU?)ENtJpx#T(BZ-Wk$gEw6yi<3Um;BSf)}TggkrDeP~%<{OX`#`=!<Ed6tIgkAnwHuL<tWrHHn@ENtsWW)_erUH_=}R
`%Fc4A%wMzu@q{sI!r7qQaG6ZRnTx1q-d#u*$z0LYSl|pdDFFfE1jXP84*l@$tS?V;5cJ>y1kD>woTLf{KIDVHXa;=$xTC+@Z(HIP&;d3O~e1UANkNL{qGX-
%o|rUqu-8yPJmVHmGh=Kj|7;%=h~3B&H^r4r-rUL{X-Pei690=BKB$G2ons!aa>`G14;HZj2a8LNMzS5aUs9U$A*A)^5Xss=4(z;pz_Be3m_s6cS?FJ1>3EL
KImlu%xbfDNI|>_S9VsN{B4>~0ab^Rvj7Q}(>)ucL_b@YI+m<aazJ@Hu44?xtgr6<boE@JtBnoZ88E)c(B<Q1Z|wCz<4Z;rT>K19*)1qU48e&JEKLnmf8%g}
m)}yg-B1?B24>Ao_F`8>0^a!M82YvLG8Gj~lqlgMdye7OMb=g0P-86;LH9WM9g>a28I_A0r)c#c5cHvy3Bxnbnr!NPSE?1cf+(!`0DtO8SAw)ZWiv{P?Lk^S
o<8h>P+%m@21gK}sT)WG3nmPk=mp0LM?p71hY&xCOBf*7$Z#Wdd*~0W<Ks}uW#a~V?hKq<j!APg>h0>&6x6$6J)Y(yS5T5%5LM)Xj^<uHs%Tb6BUWbu+Ohct
CYmLXH-Pm~nhD)xY^~&matZUuS5BrLUsioY(6xncBoq>%h^+eT2{cU+?_MQCEN4>crX)o{+o^e=LrK!*ahi-E*kxvma<MQ2D~iTi$a>`o@B|bmOx6?ngI5VD
9l#ULfE2~RfXNX-D72GaKH<j2mi)U{JY!5qRu^FXEa-Wv6pQWEY`F8!nmf!F4ItxCDr7uWJe$Os9TjZW>$d&3ABWVt$Cr|QqRUfli&oA3M8L(ZSvrYpDr*>V
7{MVl_Y~IRYXwiSg%Omj;N?^{>K1qW?SDB2FGtQy5tU<PSv#f?qj84NPxs~!xVI58211&478@2uPY{s-KIY<9i0TX;Y!L-7g(11x?u>3Fux7M2i>0Et+Al$R
V1M6E-CTTGW-7u>^WVU)z5EJOq%_7dmZE<`o^SyAoz-ZB`B?V@k}o(b7W;k>E&t+J&wYb<W9CUnKzLl!Py<YT^H4%rW9iR<*iKUwsF4ZEblxwOpz*#mS@0h0
4)4hpG!(FfD{a1M8q6}44#n4b@Qg?Ncg2X0QSS@PPq_C=L1SLhmphY-cZqK2f#5u!{OqP|8!|F_0`P6LzH~C}K5oT`va|@+Io);Hxrnq5%Mz7t<(YI<=DEf`
9Uxiz=JtaNZihf`L@3E)zY%?kz4@^vpW5v|*<9P1mowWaH0L=<ZNv7Y&nVw!U9ZTk7}p=4It#@h<?=R1B5Porg|r}${xg0sK{BggY&i?MbiimK6jy4643lC>
R1;%<j?b%(3Cn8P9q(X4kyVU@89hbC>?R4<mWTd7-dADRvl@0C946_uTpkH!?GDoxdS_df?L3%GplSSIjpA5jx|Wok)A=)OlIeB-`^C6_7ABq+%HXH;8%QlK
6|k&X9;*dmO&}%GY+1pxIZEOK{x#9tjJge^21$RedJLBiBw3I3#yDbWuHe@qWTjYaEzT)x`8Klm?WC=Fg0f-lE5kAhL*vJwQUeG{V=AWUmsG~dJ_R>Qsb$lo
1#8+0N%ngWNE8fMPZmzl1boOqEr~l6W#k<Fke24D;P(;=C|wDuNx9_+wB#6~!g_EYIE2zQZVu54eYt)vyaFgqHf>~vQN|(4DN2)Psy8L|=CGMSaxoB^BoqHT
HOm1&W+b}f^H5){<J_(ZWM##&SYYduOzLoA!{3)S*i?%LmrpMmS!!5ZXe)Qx6t`5_cBoP`)DV^2PaXhZQk;K@j*ChqJ7A!~oV6-xz277Ss%RC(?M2b&9NBhx
Pum1sntf!Rfeq$N39|VNM(JTw?x;*hHI?gR0bC>;DJe9m5sC+B<(EqlnU4LvV5Kf*jk6?6mqspGUK>KfwOXIrIymz@mtP|XmNkFcOhDjiTFaXnKdz!vhXv9J
{2JL%azUdk77h7yKIB9MQUA??33FQf{&wrup-|g6Fn>!>aqq4#Q+AW{%JK*$BXNPen@v>8&e+N7U_>%Rf-NxGE3k)j^!UB-x$S11k9eX_Ge;w;26nu2?Wml;
;i1EUW2!xqtkc0Ix-3@&ED)iQ%i1FmZ^i)dG|Vj-eFL%v=uGnNY5)v^6YPS(M>w93N6q`2V#`^+MQ0VD)+L-?N-fD(@}_eNIgL(N)Ptj;{>IOh;4!0lRf(Z)
IX&Zq#OTk|>QejlLAF^VbF5;#&{j{tbfo5xfoojmtQ+e(7Jh5XwzJ!V^}pgbEVXx)I^FSY^b7|!_<i;?0)x1xmsKfbB5<u`?+lo@8rtm1JcY7wQ|%;Yw4Vs<
LQ|<AX*6b<*(V@<Zjw@u8sN3BZu8WO{XTTV`0m4JJLfsI&#$t8r6tLsmHNyEPl4KrZn<#a^_FXA0$s5$NGs6kI6#BgG~MUH<Q<Pnx$~O{ewa2_>6BAmqkzpL
V!(?f^Qn$t(HCHuHexamHdVk(7mKKWsfSEwL29xl=<1msyG=+&XUTrvAb~+%#xsjQy<zxvhBmQ_qrVs`bMLH7F@X7J*BMLYR_Haf5|n(Tq(NSoe#d-^mHGM&
tV#|~%vfE0%P0&Z#lHHlT#nHu7s}!)l@XU%86?*bc5>z|=Uu?o{-NY=qO%3VV<iS_kK2r+NSPO4eFmK?^d-xQIFOz1J6GfQ{ob4Ll85v^TH<1TR_kn_TtThv
H1@C*A~e_*^8CzXODt`N>`*USn!bK*o;Sg?Nr@?goZ=W;9R&Z$@ZQX!<@zq;GnAL<jof&XHgnYc<gk$j0^Iia+MS%H$yem|kK=+{;fD0Sn|s-a!o>wqK00e<
#(|D)oF@%<W)3fDSmg|${%PQrc+;h*-I8@y@gCRM2{BOAJj5(bnQ&&spY%q|>H_i}y<}ti;4@sf&aXHj60t@F-u1t3_khM=_``|I2m+ikbG=x^=hO3`@%wYo
Xbjswk{uvw2)Wm2sV!h;eb^h!wCej`8c&dsLoHG6L<GjluW)dWASi(_ddo#w<?&sZ!u{0=v@86MbPh^&aE2%!z3yFvBfp)l=>U5)+uUE-=HD&cf&g7)B$#4m
k87`EPJ<P7yF!}eLG>eZ9Rh}`S7yat9Uh#0l;ln)5sGPcn(*A0=Mb?rD?0owDY0@_7&Kx?!zf|`31?s1ZSP}{+-B(;@hPN9)ThPR$o=~j#*Cnq)@CLvLXdxA
{$VrP(^jO;?9$qMG-|*F;2Amh?J+quM33u~A)+ygd)VIF;NL7g1PEZ2ya;=^$oFDx5ukDLkGFRVvLuY6+qTyu)=UYxqL}sN@=kxEwMUz!>wK|ILzjaJj>u##
<mZOn1QT}Dc^R@<S}4$Uw<Oii5_`LD<#GoH$0_6pcCzv91FU9_E&C}zuWmMxBp{*ZeqJ#`hcW&UD}4Q$zgHuzf7SoS0kIy)r^0PdTW;}(KzrhIkPKLhfuDgo
FMgNc$`c<o`@(j(_0Pw~+CHkd2x~#B(lwm#o3^HrCpsY2`RV}*WqjmTOt(=o6G$m!^f;pgr=}oc3rYKlDj0iu*AH30mb+(tT{;;J%08LIO0**z^Z#W#n;e_s
oD2sV3e%7WTWuYvr`?tH>hugfBqFUOpw{pvi?{W;@!s4U0hl?+bnE=}Nm?Gb?T5&X07l;0A!yPLLCropr}iVl&Gp7&S}3xsd>JL_;WN^{_sWZ|Ax3VrLf&2I
)!|SImgXlxdN>0&baG<x3e$$^-SFi~;N6lLU~yt=2=lO9)IkDjffi%tfqNwS8*A`F_M&3?vSQANSmQH*6cC}3f44eb8)!)m`%h$DL)@~-(c=t{T>L8@X~C$b
@z$LKvm%vL08*^OSvc1=QU&P<ZPg@#l}T3-{Ztjm450Ri3d)fm85jGLgjVjJEH2w1ljV!q(w;t#T#c9H-W*h!G~qG$TvtSKdX`l^V__v8#P>=Ux4kne?lwG$
g{F3BCsx(O1vuq%W^RQEzC=&?^pla4TVEIeaiC~~LXIysEtY*V<klRZeBY((G>2jx9Db!}ne^vT4fDwUiZzL10-*C1yJV>s1&eG&P~wGg`jpdnn>^uD>x|%|
3v348ii?{kkj?$``p3f+tQDR3HBkVrtK29vP36TJs3_PiT?^@!4ma2U^Mk>O;zMB}A~2%g=G5qeBW=y^>y^G9o?@6;#fwgRBgY98id>%N<F0mAMzZ#_1x|{(
J2KBdcyCz6Bn(RrZkNxT+~BLV2h2g{{b0fG*)k&?JrTrJ<<;52IpWl;nZaN%14mF{0Ieq~;2<)!`m`63R#xp3gfUKKxa&7=)yC=#-jYdjp>OWieZ;HJGqsi<
Qam<nSN3cIG7k)mz`D37vBV5Ezh#k{oyFVcDh^=gDzQ4ZaPTBSs)I2<?@j2r)3fg&%EEM({D6}kDEGw_YXNh(Pr+~^BTOBJ97VZ%rWrCU&j3^7h(?aNmQtQj
LvdUp$hok+EO18oe8G7gm$cN&H4cIR=jTQ98|qs>9yWw2d`(A=cD$S}lz;{$USB1%Xcl4Bp*rbx{ZCkb9274`v%`$+u~SMnZRFOOhsE)1zdyJHp?blW&gLJQ
#@U=}@n@ghU0by7lS%TbmM4X(iW;@*huafw6@%|*x*k0s+~6VQ|09hj5v)`?u_AMeR!PxeVJ;x=l}+yA6BKi1O#VKbQ428gRj-q#vjaB`C##J_5LSyU?z?Ln
mgHR4$xQVT9uAu;KKg*_lUNsWhqKO=>W@bBZ@7BY2+fyPas-fid&S9X0j>WJb%ltueo)}>4~)`?)TOuB+&_Q=_3Vx`)wE?|GxK9jK$;k_^VqL;i-G{~=(+61
i5qKiaJf00J*&M~4X}4JN?-M-zFb8^sL$Tz?C*OfWLRSU;DMidCJk!Mf>XgRPhv?9!%?WeNHix5YwLpnI$~3emoYevydclJ*Oaz}ou-6_p)iAZmFf7>qaLtq
EQdGA-rJ5lhGnaI>(vFS>z>`He`%^CeX2VLwO<H&1eQoJ*F3uGSQi8T@-3K12%?C@WNgK#U~e!l&n}wQidTe^SLSiRW0Nd4+`Yiog*uutigT~AbrCu2SRwPO
u0k-wjk$EkJ$$bNhj%*$;6$CHYzm#TfTKR@bl?Ojv0KU{a&%SsFh)^;1UE_}yBgvZn^_6q2cwxO^wDOdA~H?~u^j$b3&v)h!@Zg~p$^B_PyC*8`RNb~*AJ1c
uBEL4aG9WekI>NS?o?kMW{seCRN|`z0(#)pYwtv{2<iNYuEQfc%I?;R0Pn4~m$dyT!Cgsk7aux2(vSWs-YVhCV{#2LhY3qxtFfaeer@V5Gg8v-Yt=JidFeEh
q%kDnwJjwIc*!!2>(JK~Pa+UBo{x5IrKc1K=66K$HhCYOZWA5Nt4u^lg#R9zF$(1<TNtIPb%e;SV5AU^?1F^X<HaFtm9sLquY3XHOnz<&nn&2C_TB!e$H?-I
E^OQvt1PJ#X0hFTs#O-Weg4{v;q<IiI)z4aASGS~9w2ngeRQDWUxmJ`i3!Ec?fnByk()NdtO*Q92a8T(b2$;l^1%WelmRj1z&&7zAi^-CN7)<Y&E`^pV|#2u
U_tzg(%mw4g07x!C5e1f#qTHa=}BLgj2v11Ia1EuVPxedj1iqGkO3dx49N&O`G;Ke=*LUJJA1Rs)L{^Qj&bRX-3zFTgdrwi_N{kCP(YzaLb%r`L1D)yuy<13
CwXw=8+7@<l|6_=5p@iluyfnMt1#4a_fdz6!2Hby2nAzK4y%&`z3G2sX|tmChGeL|D?yiLTMsVh+P#avz{{++ExKQl&Kjza9u{FVa#(#?67FLDT!ho@#~q{G
x}B*Lx}$*o-_Y^)^1wqpeL|=DwhBwb1o_>yb*^Zaq6eC-9uN23!kJ6Yu<EqaKAj^OinRWsiLQSIs~`ycBqAygk4h7*rXGS@EXqMJvCuDCIEKFM1HIjkYKwZ-
`rx}sC`-cgKh4n(3|0%VU8#rcYvz4qai#sc*6mKkZ2CXD38Gda{uS7DVwVAR7FG!y8UjB#c~~?ArM8hNEyD7<#5ar2%X-FivRjE`!@bWvi<~0nS_$(lA&HwR
>l&R4g37e4TVpSBQraKo(b0=`NeP=I5B}S&Y__p5{SS5;njuzerxtAG`+W#_8JW9u8ri7CB#)|<-ZJmBoQbLG^M@Km1l-E_F1f$X?;b?!w~`kT@iSb?^6OMN
yZ$nD<RWo&K1x$&g&TiAMx$f9jv3Ej4JP2;(Q`cR&brQA4S^R)HLwj4CsD=+c7#NHd}a&Frj0@S;%hN_xxrD>(X5i>FCgiqPt=l*Tnf&Tv=CfP&oo9wl0hL#
rxa3AcC?ZlV{H+iH~zSMJ>Rrii1^6W+%4w4@g^LYOTrl3$xb}`e=p^jEw7ofe-}KBB6ASVt&rrv!Qdsm^<A3`cmJGS3$?=~&<W&pLKm(#coQfQMV;hjO|$3&
07PYGv^7=k!Z4BL<e~BUpaup>AWBn&E7m2Ywv0V&SOZu!P4GhRxtW?@Pp)L#9}aFV_^|;{@8hNjaRb9)p=!E=|8~m#-R>9M3P{&e`^Vpm`u~!<J`eS$ovN~#
8g`EYw8s%ea&L*fGLK{_ym5#X)jZSWp#M{cE^=M41^tgZ3e!rkvA|)J^qGehl>_wz=M|dA?j9k-<bNsEqfc2k1V&cM0j3h*-mg(6(c6zscrPXIUgLv>aPl}R
*v9Vgs4A=7dwJfqzdHzI(I4e99rOU!!nxjW72!Jem>=AL8FB649~=hOzT*1@K>-(rGU{Cf-xl>Kw0D74jBjqIz>Q(^+SFbAHB57!s77i<NaXAVT&FAl(uX6l
S)4l+wYC&Re~OQ(FmcpNIF4o9bYX*an1}6&A(}7+m|EabkR#E3D8QbiI0|;>!vxqaN>%-`pr<Y~<a#>ijk3M6mR;juK7Ul7&`B6U)2+>ZA%nofPT^)TjP43(
WnxqEa*2QR0yqaE8h+FvZB}rt6i{$qrzBizCDVvvbJiXmq}4p)g&26um!>sFe*b)qO3Yv3I>WTZlIX?}A;V=MGAC--ZbW4ojZ~nAdURXIM=rk>s(tnP73*V=
viqaDFmip3F>$PeJ_Ka`R;y~fNL6cVx#P-`HegID0dh2++t=&PayKen8yZ?hNXPF{Kewav4=hlYxB-;rw4;;*O2)g(AMm=(dxV&*NMY4}!g~W!1;Z$rR8Z^^
I#29)&A9t$o4QW7LcN>;4QE6cE%L!pfVpJsYQ}_EdQz!X@Nkz8PI1q6A*nkAWOWYzB3Vl}172mH<;|)^SKI`tJhA-OysqYx)R3eWvLR4)z?ynE9|;rbJ^C?D
q1&Tq4!g1bN_1CN&$#8*G}rZgf!{K%`aH21BrKAX`r!@E-R@Y(3Jnm-I8pNk)kROn`dYVr@LWgJ#pwKez58J|$u#@IKT1>DKZ#yMgxqZuv)qjD9YfT4VdBK3
-ia;6IMuu_D|mIG%29EhT7_AEs*t5eT1bfOVeWtpk1RxO#c9591fZnkYLEjDS4NuaOeMpFZlYSkJ~I%7BLgcYHA<bctksqYjGTC1ZKi(z-#TLa?_{R;_GsRo
1Ndy%9w?;HLLh`ku(?MV5@!a+KwCXowbYLzPVw*q_dnXL*FJCjHnE?o%#3hMQe&^Qt-_crG-5(Q{4?FI4c|X8=CkH(_bS*<u?R|~qTG8zyYsqbPSx#jInVuQ
wo{$i=d&XNR{yU0ixwhq*gPn?N<lBl%BQKqI1Vp}WA)uN3?jAIo?0ey@LE|1O&vDgl>l1LBA6*nezmkgVP(CjzckG3p*t&suotxgd3@?gSz47D0*8=;)wKYt
bwC$XV+ImG*j=FGUw>|jHsi1zzB;Mf_dO~bD%GW)<V=y_xg^k5D8}Kok}hk*sysbi+WTMed>e*ACZ9?}SE=bip`4xl?390N{9=~4OXQ>zeC_D~1OYKGWjmYg
mo-0yhBA3z+vwX@;R}4>GCXiMdKI*o(Q?pSNLn)V!|*lDh|cmoPlGN^sns`jwMVzf@RyQxTuCcWj18!g57!a3BU#JhYSZD-x%<TBXa{c!>>ddIM0?1rDIV=1
e>=3?@6ydajuF>@NGt=QCya6YYuG|bYGyY^2YyoK^}|PkoQIxF(HEfSjX%tgmZPbEzVFsr83IiaO;XyU{dAM=zTa+P1wPe*K|(|Vy1kS3!bQsuXBzj_JT9{U
(-#`WA2BmTKrZ$;^aVnS3QS&TQG<4a7(m_9Rvi>5ypIuo8jqqT>69JCRB4HfZPgiD1W(&W4pD2GxsM)Sq$O(%LDLPyK05S;9b8(H>yke%vF}5iwhTV=DB(}i
a-4%Q()A{1GTl=g9vT7Zb2cgW@gJNjx*$4S+M=8|uqpceyAQwILYkbk^A9|Sk0~u%Sfydb*TGDHGHkaWRXn}FxH81P-??|pM{MI>>4+vhFzW~36lyhG7+k~l
2fG;|3lihOF>Oqn8Ukq~HT*33d|%lBn(TOT)D3k9UKuMH0|K=9L^jy*pe>9n9VbqdZ(8@RbsO>iPOhx1JUQ{7aQgRlB80l+?2w%?I4#3$o*j|a<8p#WITmMk
tL^&XYqb+9b{FOdK3H&4G!ReFi0m+6?t(z7mzuZ9A(f^@{6<|p31l$I!{KPr%*8P&Y11E{A`SRk9H=*B5@O2r_Q!rmvHDw~E=n!?rt&I2YHf?Pd=#R+LJ9p8
skuzXWBr1Bzb#gAiD~+M=!1{d4(((pYcM5080y%)gZ<DY)cEIp0A*G~ueXd9Xvjre5vWmZxVym{M!*^TiDo|G6^h7nz+A7RA3LDF%g4Qhd+|-~TE7%;7Z9AK
m|o;<7#a3Zb}k_?Rd(*HjXZSVn49Bz#ceHp6i#vq+n9y|FfrTjPP%^5ZX9?)o1OzucXh?C;gFhE-x0}v<w4S1+lCHSvII$u+yrUAuxnLn)T1JWO)P#yd{7Ew
aF=h7nAq=T?iOJTn&Mp%KfUFe3cw09uNk3n!nZy+6zMn>24KH+zw$BB)NlOP)_E=b2W>q443!v~BF>-@L5!@%O`tId<C^vv6ix~My|^9Azn7r@e^g_=AXzwe
JVg;lqcS*4=BGsBf--M<%A1_i#-iwd_j*MJNL<ZGVO_g7q4k!L1d};oIk4QrvEB9jwhsiyh4mxU@uYblzAX=Lm*?ZbID^$|cl{k+&ZXUkvIzEQ=$nHBh+tby
gZD&7GF58yzsKk66zLst%YRlYjSL>>J)fM=f|tOlp=+B91;gFpAKOVLE+Tvm0};a<ZPdB0u`EwDs9~q46gAb=X%))&xH}9AZHNJ7X$gsdPQ@%DUQnwRTRp{m
(~kvWHfwE4@WME?of#H6Ud_N~JNvucyZs1#8cGfFIk5IaX7<hLFB(+#mD;Kb`k4@dr>=9p1V~v%Ov)Kd;k*1LGjBn5vrf8X$^3h*OnKtg!55U&G$2NBCpZ==
`X(ePyvGq@2sa{njC^si>PcXq*&r2hof4a+hxOzU1V4EJI?M3@B?PVU7bS=gs*$iB%hTozUq+UtMCiuFFd`86lnxKVa#2?_iuqTMbEp%mS{4dCN?yW#B*u3?
g3yml1=aM=xNtMObGsysmhK1d4(MRRQFVi+YxzliR9q9saUg>2CH)3ASpdDjzvvgpGf5WmssVdagj-0Lv39;lD$jo_G5vwQiMeUlgiZioh)zY+B&AvbLdPAV
e07ZzfoDd(i>+}|21!HZ#|cDM5_{A6tI{9`W>*xBP#g^>HaJNq(E4-;>Ft2veiWd-3NsPOOHz>RoVEjcKxh5;lJDO=R-Uc_Z`yQ$W^8jO);ByLyqDoDUo+ce
_Dt*rXY6Ns+P|GV0OYSwqF2OjOBhl}Y2ZQ(J_L~Yu$3b|OfJ6N;aeIee5D&?idN1Aw1yd`tOx#7QPHk_mW|6vG%XgLsigcbAeBa%^)vZ!qSt~2D%o}{@!U&j
w7=;9%b)Ru^Kr~yUoz+$Lm8p$O>A`qLlj@<1xI!nVsD5!JADbB{%#xrinS8&HcsPmM{s^{a!QYyNi!zrHr+&YV6hUxn)v`;As(-f;|G^lV$=fyp5x4Ih(ZV?
9g2_{xto2%Sbv0od@Howw0|c6wUjly+85S1DF)VyAPaluJ^Ly5P^F-Dl$s)N!dYJO-TS9!fCLg8@V#XydAHiBaP98&TBdOg!8Rqi!i6`D3;55}AM?pX?(Sad
Q6CHHJ0)Oy_N9Oq1cBX+v7-k4d4JGL?ghWvu7O7Q(Q_92^ci0JJvW*sf_Oh}_{+4^UF1L$JHJqzM?@lqfhUuuku{E9J0OYw2N6zy1;((2UCs-wgTK*H%vRL_
99zbR_I9Yz#?`57if)rPj6zbRS$D<Q6kg_xn+V*68((t!!1%hn$D2~gX;)rFampmg3`+}mlqgN@7Mbtv2S?Z207U57eT_~lkv_s}_xTzb8+!xI&n@L5s)-nh
2*lK1F8T4r^q*0xMi-BXFU1jD+>xsi>6$f=kF@kyS<vO~dY500b1@(=pXpmK8TyN*pqN8)t2Rq+9Ojfu-DIeRJN|}s_M!u6%!8&;YYOgI`O46qd*{!?^wi}|
M7&`HCTr;qgL!T&cqXD!24G_izW4n311!!&=|9P>+F+>KwQ6$)n#M(Txi=i8P2jAaK{fiK2&9|xM@d*%QHszr_$QQY%>(i0zqMTGIqlwEi$O%NpUA4af016^
HVtKCXf?{{RfBkFov<IYe(_xx?_Lxb)ux{RxVcUV@0J4aIw1GutxC)Q*bvF~&{0o?W|!16c?O&TV=e{T!<xB*bV=%vkI=!zEC9+jR<JnXOuj(fh9Hx+C?KKr
H}Z4u2F+{{lM_+PjysxCe_69sm^+ReeDjOaje=LXhI&dsYuE7v>7hQF2AkGEA_r*{2be`GzAj`C6MZ~SAE%$3H(Bnb*5fD=rz?A9-Xwq#pci~NV8Z5ePCx8r
AD!hm%fPBWu5s^^2BR5*^DdC|?7-KkH&dXTX`QOeNAgOV<vz}hk1-5LK~~~3mo{|6b#CWxVRI%%=uoi8d5F9z@bo}5S8f*<4^s1_T9m91y*i|K*#L2*vTplu
nl?GUrBdDHo>OiF+7_AyOh4#rElG|=z5gC6rXmRCPTVbfVEc5q;^V2GkfZk1I@%)4%-uEtx_QC}@_p4qzm2zui>3Uqfv!yej=STPN@j$fY<)&XKo$h|-RcYu
9*JF$ap<V7l!3*+RKW9mT9<0S*NPmz;n^(ST<^TWyB0+o_npR9X$Ff?mIQ^h#TSMf3pm#SGx?ra@uy;zIoJ4b3!CWId8Xzl{GN!TdeU0ywz(FQ<9d?0>x@uC
>1=l$A6hw5W>hsx)@pE7Zh|xP&jRfG0JX_n817e!lyk847!o8u0L1^9E6SkTYcYg1E^`@}b_Pzxq?N9Px2Iy@1zd>=H2hzr;Y)ckQlTnUk*JwETJYyd^Hk2L
L$U02x`o?6`nu0SwP3dodv{IdOgGu-G;L8U<1axWRRanuAuARYK;|$*py}bKdB{hR+wYsNUbp6J$#;V4^+0OqtA+Iv4Y$XIh#=V=(g$9onKSE;phdiWW?(eT
F6i|AAD~3SV3S?NUL-gK%l;kEx4zk6KDae{^E43f6%CsHf(5;%NnorMeI40FTV*OXwJ;7+yl7tnW~^i+T{>1b<!^rTA~YkCCNoN2S9S`4==otfPxs&lV1gDz
B%Uvtd6!i6nc>wY&J(zB?sdd+I{*k(ty$Y$Hl!r}><iEW`WPOPl=Hyn<>J?89F5EC36*m$E+iC|%ok)(vbI%qkeA5XvC8+<sqcNIcW&b;#$*k*uR^$R`q&Z!
`;mse<6G>Us({mm^Ye92TG_2DGs<DIs}ZR(L5-IWN5L9SH`4Pm#7(ZYiD}N9K4pDIVW5~fv}D38`iU@#n(=V35di%ZhO>JCd&Ugd%*pzl3ZGwV5ivQpt!3me
Q(!pu%5rgWp3GJNNxvQ-Ol>?YQMtCo7Ehr&*GA9##IM{#^_sHNomV=&1P7rfp<8_oQ{rJ@8N$HtCg_f>i1po^MqK#|3S#*C{4yFVAvGDD<xiI<1_op$q5%xC
R!dn1E}Lz57ne~eup8ojEk>6DO$A7uA{YcQjDRHw#35W?FHKareoV(AbBXTM&J#3^MJ&#@04+XWCn$7Re(L8b%t;{&g$`CL<tiJ$eR3j$?!8nB2n+bD!nWA>
V<Mftgabb^Q~CEVjjb(yG|BGUH`p)%(5*t2q9(u-#?Ek1Ly;JPwfnng^AqqrE=4m1_~)G^FgNzh`Nx~F5#YTxLeoIM^bT+hlv17#6f(4(r)8mRIt+X;B=r>+
&4rRZJop?7xUM49G)Yh?13izXFrNs~-)nFRR>C|lN78tP{SXO(6Tjv0Zl|s1I9Nz+cZp8~H{q6Xf^pD5hI&ZRyu7e1@=z~LsV_NU!Eq4CsI-F5CEZ?<hWHhz
^gI8;It86@M7^H`IGVa5ptO))Pv4m|KxS=;jrek34gQbDAo%BF6LfM!8FuM_We&;jH@h6vAMPSJWPRv4Wp=4%OII)K!O82Cw2CNno&0R+m$2X%$-&dr=^9Sm
4@-9s&ZI9v?&;pk9a0))tQY)^uW=Osl7e1zeoQrXf7#H0d=(wCRlGI(Lu8d@pU26UgpulLvEJ)H4Zca;i{*l>S4GuqtLjb1CuKS%0ufG_pp+#h@ar<JRWe%{
%vrQ0w2|gc8+1O9D0xe4TBh;l-Lb(b2qq>e3<)=fUx(^#K>G~i;iGQkEzo@^u}>Fq!(mp-l$LYks-+IbLynSF)utWS=V-j4P0m@pwCNVCD0RuS+#VTRO6hP5
XUu$@+V|1jHe;`MZz|8Va6U{Nmsk>bE_y#tPAGh=2AKA<`3)n^Asu#glzOhkf!#mgh+!dHs>eY&LY29h$M8I-PR8!>fk7Mt?Bw>`)0=g^*sx#IGi>3OzV~C_
OT+Mq4o~hoEb!q=1Jw-Oo*DHIq)$_SI6-Vvvo5k>D<mxd+T-105K}*>LMGn<6hyK4^Y|k$lt!-D4eH+QDwz}=OhmR=lI#W_ZOXa*2*GfZ0XkP!NMK&Y+kX*;
M)6rMAa%YnJ{nCMHB?kx@~{JBjVU95)!Ye{@?h6NBtpt~s~x}ZZi|8m^W@{OQAXE`he#7;_@_9-);87p<a=mmi93hty%h0dK#<h+GNzQXfy<u*s(LI!&O?4S
{baYw4iH5s9Wy6vG}Wm>f@H44p$g>LMm8Ml-+@oS;pXI8q|Y6Ib*(*amo`xB;NNrBG@_`_N3ppsp&I4$0{EQ*<v`_|D&=N7v{%2xZIErj-%dr7rEnHTs&UON
fG}C|Tvp`D8EWv#tCD8E#g!2mvr@B94VNH=AC339=p0e8mFCk=w*W-%yxnTL9{C&N_`fP~5Bn;JcIQh{!**lvAL=(%2xu;VMceMZxDjPqb#`pGJMiBks6W8F
&}zo42&-n-oy)=;idH6o$WHHZ^m(&^=nR*+b2%j%x^2+bvaXriAMKkiHlXSkHt{#-BQ3>2b?(Y#Gl5|&?yOWf9eORKO5iSOPP-q(`&fiIYugCCyyf0W5S)Wm
6g-fM$N*D(z@H%)uA>Jlusmq6@Bebd#3byLvhK!JYh;<kaIuV}HO&Z9y>7L`CeL1R?EEjXz|d)j1D{EZ5e}R+v{SXuBV?52n7s>Un^eU9sW2U-QcJk|P)lVA
c~CL_V^m@*G_Qtegr#ci|8I~VZB9SuBQVP#bNp<fA$f*vwc0oQ|6>7qjMpUTBt*DyBXA@%e~e|&Hn3Pl<8yu{<xkb5A!qaIuup|e(*Dfw3Ry#}U(r%vAE9EY
j-|xUTGFI%2K2n|mQqPP?AUoALAQPaBXB^c^R&RhAJ4SDbVcIrG`HpLs0UY*0S$S?c_2pY<^F??5krt>^CWoHOzL8LxyTdT4!z$!hst88USk*qVUDX>EEOo(
ps`CCLn)=_bd=++T@;yZL(@fuwWxd~GdbGjw;p=fosh8{riVXUsgsy%+5bXOjHuB6lw5x^-vmRt5}}JqFRkWN*`yw7i5_zkOVDceXrY_aa)v^E74R7$@jLDK
!R<tm9mVhg7AjSN++vA&cp(6{=jhKY#niSOVnFvf<&$iJc{cD*Kj)5#+-yTDLajmlWG{b8^gh_aJ&dG{Hw4T{b;KMGC5Dj%F~Z7;-Nbx=PGtY5+u9xd$l8Ew
@D5KZXr`7$ev^kO@tX8wy}k;$^GhI%=)%gF`65mJuuZ-qlIVAsd?<l9^#=I*f#p)77`nUW-(d*Ryh!0?ch-Ew#q84WEKeN{a7`=1q1YvSH7c7}x86Z(zqUJL
C_xJPlPrhswd-BEq*>n;Z5L@IMeJjdp<a^ZH=9dg3W_L%;vxn}ckxnrAa+H%;8FcG<(0+-1a;wDyo9UtjJ}xM5LQYYRfz&}#Xx`p69^*>Je?uqZVDg!i~_$b
qVqWQf&p_C$v+@gmDwRrVH1bb6}OQ9*q39xvgk06#)fw_B|q7;PVK;u+B8{>%fFpk11@{Y1%Q!U7I_1d>j2xyKSTT-*^SJvNbFYZ$4(58&lmc~$TxKm&1QPT
E?9=k8GzLd^lE8>xH2rUDG83eMgW@;6#~|!bA{khz${jzf_j8Z_zOskYq+SBQOoW{nqZ;ASTZ~zvw|jQuM1XlVTZ({D5dY^47}~fwc_SF=oKmNa&L`>?G~rF
sJ2S+o-DTqx$9{r-z6wPSUcfG2|F5ucIs5@B|jyp+?CvW8^Bw@Dkm-9*btHBpw>(^9P8OMBnMT`M2TrnbEhQm*os|R@O>8-d8C7U{rKC9%sKBO-A^Q5nYiZ*
2ZAnfVpqfV0_@sAr1}E;tI7=LM$!5p;1>Ae%;`{lo^1Yz<|sO0$G)|7u`wsTkZK@YZ<H(&|K)R=wh<Ij#InNe`^Y8?Y1m)wkY5CeBDwojHZ&CaB*;{?pTbd?
spoz~li@+S`_|N}R<vD+TTP%9hg3e_^F}b>9anZ||D0{N!NFu)+K!vK1(0I*WkSiy$8rl%ra<m3=dYf|(H4X3;eF{-BRMF$Qy^jA5WC4s%T<*J%Ij}a{<OKd
yjVJ87}u+hYRHZf!MvLI89w$z&CGkH^8`YpB^5tO^qAFm_A)OM8)(Y%ftMPB9Vyj#H<@F1Wouxn5q%-=H}>Au6Elc)SXI}I>)?lq?mKr#P~^54of_q1J1{Ge
6E*!YL_Agiy`^b3BwJFUI=PfurTu|PZ|5r7PYPlW4_s=pLHHl*y@kH~Wo)&p+97{`RRG6jmznppvla%oD!!ORa1h{>UPG}b%r6~FH)JUO)^n)|0IP#f?sqd?
a~f{7jt#hMva|d(BtEO)wrlA^H9PsfQIG0*!-S<_g;|Zq1sFcb$C)(5cWC*p$irdb#|!5|$T^sx_&_WKj94B27p}RtE?aFb4;DdXdoPik%N>~+qiFmmq5@+|
=<tz^X*{5Q{#yF%@)=}eD)M~j7<Z#Qcx%iGHl&gE->XYAEfTGH-@3(%`1>r}{7vp$ZqJ*01J)ZF$$@wp`xut`^!f&mC$0Ki(Z#rACjVG;Dv}l!Pxwr<6-!@T
RWBc)c4AZ2Cb4t(i?s0IK(R75tbnG)$(0FLzcjIjP^Hd%S7J8ls`PaX$a9D4Y70;ia|XI;C5br`*uiz;%557?7-y_2{x!o@M}y)v%Wj)i=q#l&L!1A!+u^g0
kM;mLFr%!$*{p(QmD!aBl-(}9apj#Ic&k3sxOLn>mAVt5(><LOTho56Q4uuK4W@gjj;Km-KV7dX3+Kky$!?x9ja9p^KfycO9dLn@p`IE*c|vOAK|q}2@&60t
h8bs8OhIvBXPITmzU2b*m=DU-O`F=Mz(U^9?AE%i#(`tY*)anLt)Sm<qge?+H+uL%OdaFOGEyG^TSwiSKXn*Xk;_>P=7(iGBS-35>573JAnr5gO(s}FU!-DF
y1zGN;udNoBh|Q%Zznm^^;!Mjh=(`RtINw`q8>u5Px_f;2F3*`hnWM2qIrf*NU*=6K^Xk?v61k6=`k*_4#4lOZ?8l*hpG2}cUbWgX61phybUesZS|`;*kCaA
SuiTa44a-RbRK4a(WIc!r@|luzyw0&HVzNm<4PyxKTser!5mgkLjHpot)JNft)Y=gnBvaHz^;k=o%y%kT3U&`)pwG>S}gs|XAaB)=04tP1_RuV=ROe@vU?KI
B{MZoTkPMLPp36MSk(njLGpgywG5rDe*IECms!fW8eJA1lTNB@i;;@wVS6h;^FG5u3T>ptEToM=Ad`5{bEg+evOwdjx`JY{UG|vc1AhH~#A&aQN=2Zv3Aifb
*HxNR+a2*kw)Bt+xoib$PDF)jNRwfQPiJM0u!M_P8G<1+m+&h2=Zg+DRpqO~#JRHkbj_S^vS<LK-S{?l$OGv-97ZkNzXmphGgp@kgqK1xadzuc$?_*{oC#rg
#Xg^6+S_QD7{jka8EiP{E~O6K5Nm4_`a8r-t@BPsvK!)}`hEntTZS%^QZ)?h`PLOz`#o4U&d(B|6<ASR+&FZZ4_W$dNL?c9#3Op)x$cnlF3pI$3w4D}q>O3D
fT-4VbjFg|BhQ$49WKSmrw$Bc8Asn2_>iRnOO{v0C?@1Mq8sPA<)#Yq@%{||87!<4jm$fytiM)^Fb*U13~wt_aIdc&yA-mug-|ZZ(dGz#kjfK<4{p4oen6`z
Ar;jutTbeWfmJf7rI`y}Gw5q-zxYacnY&+;>J<rkKT&pER7UHt?|7u3Xz?Ev1L+zn%EjPV=zUz6zrNFM<#ic#=)y78d&)V@b-v(*cMR15!5DgYqbSL7GYL1k
xj3Di1m&PYawLPfJ_OmwyH@8X=cc$r1-(LLYkN4DF$2qO#IM(!jQ@PEMjS@?F<bEcXIl=H7v~9`!J%4;?o!om{dkyor^5?_?88M8%-37$lOyWMR<(*`Z7ilZ
7xgrsZ#y>ztl|W1E#oB|UD5fL6t@_j8|%^&HNY)4Do0F=b&cCu?1@RqI_h0YX0WFNEZ>?*fy^M>u(y1q_s+qIC!u7vWJ&e%eeMENM^2$Ix+tm?sX+_7f)AcL
Xs~&!hZ!<sxjm#egWxE2di#Gse7Rqwt%Yyq>KVYvkJihug=T5}jfph7ER!H*6mDN^L`3P=`q2SdmlUj0Y^BU;QOsB|AG!aQQSPX|b2pfd2p1r*D<ZMu8KF1~
2`Na>(AGx)jnFOlGjiE>E17`rI-F3WPg_Hq!V&HohgA#ofe{0S2539EKAXUkUE~9U5ad|4&dy1Tm*$Odv6Hagu6Q*r3gM|3**i#7{;t@IVe|XbpXox>={gv}
RZTO%=V(&-tv==j0-fo)K{{Peyk`HHgzkt-fG;sMUFSEnLHs(Zh;oKMv^6ouGnOi$pTEx|n*S>YqAawDD-FWlHz~PfnD(2{q2maoIXju~@GCU~SvdY+w@{Z(
e_u_>;`k=F2Il5A`^8p)e#59f=)f%jrQ_3FEYbZi!|31;#Adm+#`-|+{HThRvM<5R7_zzjEo(sA&3cje=#T&{aEgaO9i(UE@G>O78C=LQO0U!$CgB}FTZ%?i
^dABaZ+=C*8dl5E+n=SxOr3;#kKrOeXZ9u@x=cIq+8hu!98~Tr0Z?;J?=!Fs6k71Xt^bFvPyz2Pwy;qM9(x#KOE%G)X!$UiAyjI0<zrr!zTFo${zbjl`-zgs
*R|dF8HoC$)^hX^J=2e%&^n318Wtv%I}<#hoNY>Pn+sDHc)a7OKpfY?mZW0_Jxy7M-kW}=6TvFWQqowiR7d%_TLRbw9^jKYf~F8Tzu)Xy)Wfqxa@Sf6a((Rm
mwiHfw6iYW(10wWxI`4+cU>C<W?Q*}(d$LG5979%HlzHre*ucXn;81?-yXLLV{|y>_8eLF&F}e>RtI)S>4{|AUOfRE8FlaEmZsaeT4b?>&_#{iFVXi2W}S{U
oUWL2W-HYBGW%lz1y+-fbBjjkIwSk~(m>H#84TQU*ORKr-pXb$s0pE4?|AVVy|zil(RNOv50b?|avI|4;uGMzQmN%juxehYO+~4v1k`0SPKiU2pl@U7<y#Y;
rC{V#SD}VCzAretM=M(sfvM1sZOrIRw+_`$eIA`m<)}G@ou<zR4Q--$tcKrjrI?F<R4DpXkO?IUN5i)Y1?3|0DU5Uo%R%UvJSWt-QyfcLM<b1L4`Zvaz--#y
OI(W?`ggD}M?}&j4GT~W)Vs|K`I9OEe!bS|0HIeaXB8?(6w_@?N_&ZY)g3&iIGp%L>La~RK~}lj(<`D|k6$eC%6^XxElAgxRwhTt;#EYY_EsTB0ADIUnxx9B
G670#;PPBNYpDv~n|R@p)ou=$(|2Eqo_`uAlZa1jfIMro+Ir<=?39UvFNyT~8Ly#@%xm#D7ith;s7{vIqXP69k1-13G!TDMtn9h-<JZ4*flZM?Qk<UB^jIZ5
E={&hwj8Y~!D=kBCLr@YaYO+XSR!P$&w2;k<%lAB?>j$rOuYRw#QPvMJemQLoPM-;A?<B4zG5U<_u)RU{;RzIckScC*E$asm=iKSNuy+n@5|XYYfPx=U3g&(
EIq-r>Oq{X1tx^v;k3ecN*_FznPA(SV3|)`-=Fov-dPN5!n7@ezIip@lY!I`N;B5<w1`D_$3Q%LAQCn_?{{UU;H?;uP%>jaXx49}*vWdl%{}|yYC>|9SoRVH
kD8()hZVBlNIbTT*4h#Cr+Q$C4^nCZgl{$8aPWhIQ40m4mfIzVWCK#FR>Z5aAn7`u{`qay_-#!Cp1bj~CVnt4b&>UYmRRkCN(578Lz;>mP<w2F!6pIm;gQLW
i#2zl_uDFX8hFQn&^Og{&FkzLEDh7i!zs*N;cO(zS2;V9w?QnX<9E-+uOsjSjaDGe`Q*2>yLs0^&4|3x5RHTs?9!rp?NKpo+};pAfmNo9*nlGZA66T~1Ei1R
;y^H%M#Z|Oab?KZr6N76CS=TctL@?LRW(JWb16(0`gvVYiqv#G(3_b085q?9Zc;%{_`w%&HMye!hV2o!UraK^*c*Y8df%_BK^?6X&3z5&4GT6D%VV70-40!y
FqEd%rM>09NI)gVV9aF+rg?F1IBgm-8uUB*MbsSqlG(Ox*udVne~2FR*m~JpW$rd_nPdFf-$AFnq3qAUHNeoqKrZ*AwITXw(|f*nFZ6Af;}=C~Dh&VD_{3G=
n5Q2)%CTLM$rkgxP5qco3s5SXt81>;yM5aUECfI7b;=c(y(C*Ep~rIr8^qP{O7|%bTj)NA8Q;VYow7adFA}WOYfGg>*VCQkyLJT{X!b-}oaoSP<5^P4Axy3p
M>N1<t_)Ex982yw+RNVnYzOC0?w%M|U!OZ9WwEgrnaaXsZA8J7buGt(6m`Z-(9i|u8>`T;`jc*&q39OC4$j|4;H4O&ESS!@xn&*dzS|hJ$3SF}oep2%sCllR
j472g8(abrMCR}MXGEO=;4_TpPA`|3c@%k6FnLw%6&P@4RMiMe@@^>$TQZJ?1f9xf6PorGs~^jnfgi6^2PWEQTCtJ7>;UN@-DifFHBybjkC(ZZi#jt(?GyQl
8|L2Fz*EhY;4oe+L)}v#Fxh1@Ijz1O_ob}ND{ZQvRvC51<i)=m;qAlqd)`PMtTlhZQgTlRTq7jOtr>ZxbXTjEle@B~R}*c`gLt@-<ZNE)-<*<~vL0OPvcjRK
Mu+9(k4j$COubK9vpR2JM_kbdau!ZfS?8m~`{vhGROB?}R%+t^vzv6jmM_Ac|H;8jd*kVW0jTGzr#K^gmPjY2dBd#_Ze8S(Jlf>NVHme*$=8rbCdmdSkvGP2
#xd$rYy-B;hYopCRXDbRjMOUuVCXHCoRFWB29I1Bk(`w?O&8D)csRb5J`Ftc-kkuij2`NYo!eav8wdh|&T#AQ<6q#{e_o<np3?LXGQ=5qPf`FlhD6_^iZ@6V
lCbDm5r=&zf|YQyi#kjRbVjz^go%be_zzdM#je{+VZE-vev$WvL%y)!*N?S(NR-asoFWx>EMlbp$Xgj-r|`*da81f)c!8knbH6%cJ=Aq=;DxIOs||aI(xMSr
<LuUv0R<w{E)ZHuV0|kg#@N62g{8(G@6gST%$&B54FO$o5q6JUF;yxb3LKVLffbN}pdri^W{0(*JXeSCfnJ3!bPT{yt+~{bmiCcXCfN&QJJ{>MChA*IF}i|*
Ku>CD>CU2<$w9uc4>85p1Qf_bE3GXLsWX+_Wo-MV!)}t^sa-2;4DkD-mlu`G#0joN!NeYyyT8pABfAO!tYj;D2OQm<|6txbx0RgcbNS{AGk&g`=3T&hkqfiT
;2?=M(3x$NZLE|Aq9#=BnbP#yzgiwt9yb#&()3C<b35hceHfLc$GV^>kHCBo+Ls+|bP(^7B*z*O#0i&PszZx}*tXzkZgf87+`TkdkiuxE%=lw_QbRAi-|HPk
X)?d&U;kCY6_cG#o6o#wodRwdyqZO^hjGVfaOtp;=YC(xDYvXMWu8@a&jy1ksBG0nhp0OF;Tqg#_W$s`j1lsWnx*Kt!DqpI18ozNP+d#mavHuJYhLb{X|~^)
aDaqEpkZg{H+On?!)sgMic3i4=rFrB|HJ6g5^(h(7D1@TNSda#fT3ml=;@9APo6hp$$EDvH)e)gK2dC9IOi}9J+!6o4Y-Kh^Ra9RjJ?-GX!xXf)j?y@PQ~UG
t(wCC#}{=tQ~(q5wRj}V4lcnRsgzyK-AO+<U@WKRvXiTEjh`@(U_sn3;JgtA!pZ;`CCuXtk&d{fDhU7p2;DW`00Ebz0^q9y!{>mJJ}?c70ssI200CKA
```

## Appendix C — `deploy/systemd/wx1-paper.service`, its unit file, byte for byte

```ini file=deploy/systemd/wx1-paper.service
# btc-5m-twap: WX1, the paper run of the weather rule on Polymarket's lowest-temperature markets (TZ-80, CANON PART II,
# the information route). Installed byte for byte as /etc/systemd/system/wx1-paper.service on the capture host. It holds
# no key and sends no order; its stop is systemctl disable --now.
[Unit]
Description=WX1 - the paper run of the weather rule, public reads alone
Wants=network-online.target
After=network-online.target time-sync.target
StartLimitIntervalSec=3600
StartLimitBurst=20

[Service]
Type=simple
WorkingDirectory=/root/wx1-paper-svc
ExecStart=/root/tz04a-env/venv/bin/python -B -u /root/wx1-paper-svc/wx1-paper.py serve
Environment=LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8 MALLOC_ARENA_MAX=1 MALLOC_TRIM_THRESHOLD_=131072 MALLOC_MMAP_THRESHOLD_=65536
Restart=always
RestartSec=30
RestartPreventExitStatus=2
Nice=10
TimeoutStopSec=60
MemoryMax=96M
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/wx1-paper
StandardOutput=append:/var/lib/wx1-paper/service.log
StandardError=append:/var/lib/wx1-paper/service.log

[Install]
WantedBy=multi-user.target
```

## Appendix D — `research/tz80-wx1-paper.py`, the run's instrument, byte for byte

```python file=research/tz80-wx1-paper.py
#!/usr/bin/env python3
"""TZ-80 - the run that puts WX1, the weather rule's paper run, on the capture host: what the run itself reads there.
The unit's own modes prove it and read it live (research/wx1-paper.py); B-DEPLOY installs it (TZ-80 Appendix E).

From /root/tz80-work, over TZ-56a's committed instrument loaded by its SHA-256 from beside it:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-80
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
    selftest        this file's own check, then TZ-56a's

It makes no request but git's, and reads nothing of the unit's record. Written for CryptoTZ/TZ-80-wx1-paper.md; the TZ
is the specification.
"""

import hashlib
import os
import resource
import sys
import time
import types

if not __debug__:
    sys.stderr.write("tz80: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz80-work"
DISK_FLOOR = 4361691000                   # free bytes while writing: the capture host's 2,000,000,000 and a day's drain
DISK_GATE = 5661691000                    # the floor and TZ-56a's 1,300,000,000 over it; this run writes a tenth of it
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
UA = "btc-5m-twap-tz80"
K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-80-wx1-paper",
          "TAG": "none: this run publishes no Release", "UA": UA,
          "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-21-h", "MAP_ROWS": {"frozen": 102, "tracked": 2, "reported": 1}, "NUMBER": "TZ-80-",
          "OWN_TZ": "CryptoTZ/TZ-80-wx1-paper.md", "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR,
          "DISK_GATE": DISK_GATE}


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def load_file(here, name, sha):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(here, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(name.split("-")[0])
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


def capture():
    """TZ-56a's instrument from its committed bytes, its paths and its identity this TZ's."""
    k0 = load_file(HERE, *K0)
    for name, value in K0_SET.items():
        assert hasattr(k0, name), name
        setattr(k0, name, value)
    return k0


def mode_selftest(k0):
    try:
        load_file(HERE, K0[0], "0" * 64)
        said = ""
    except AssertionError as exc:
        said = str(exc)
    assert "BLOCKED" in said and (k0.NUMBER, k0.WORK, k0.OWN_TZ) == ("TZ-80-", WORK, K0_SET["OWN_TZ"]), "SELFTEST FAIL"
    out("SELFTEST PASS: 2 checks")
    k0.mode_selftest()


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    modes = ("fingerprint", "number", "scratch", "reclaim", "selftest")
    assert mode in modes and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), "modes: %s" % (
        " ".join(modes))
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0, rc = None, 1
    try:
        k0 = capture()
        k0.MODE[0] = mode
        {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
         "reclaim": lambda *t: k0.mode_reclaim(list(t)), "selftest": lambda: mode_selftest(k0)}[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %s" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED) if k0 else 0, rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
```

## Appendix E — `b-deploy.sh`, B-DEPLOY, in the work tree alone, byte for byte

```bash file=b-deploy.sh
#!/bin/bash
# TZ-80 B-DEPLOY - WX1's paper unit on the capture host, one sequence, each step gated on the one before it: the staged
# bytes; the unit not served yet; the room and the memory; its code, its model and its unit file installed byte for
# byte; its self-test where it will run; G-PROBE, one live request of each kind through its own request path; the unit
# enabled and started; G-UNIT, read once its record holds five reads of the books, ten minutes at most. No key is read
# and nothing is sent but public reads. Run by the Executor, or by the Boss with the same line, under systemd-run (TZ-80
# section 3.2). Its log is /root/tz80-work/logs/32-deploy.log. It runs again from its beginning until the unit has
# served. A FAIL after the start stops the unit, systemctl disable --now. Its last line is `B-DEPLOY END exit=N`: 0
# started, 1 a FAIL, 6 served already.
exec >>/root/tz80-work/logs/32-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8 PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
set -u
W=/root/tz80-work
SVC=/root/wx1-paper-svc
VAR=/var/lib/wx1-paper
PY=/root/tz04a-env/venv/bin/python
UNIT=wx1-paper.service
DISK=5661691000
MEM=115104000
SUMS="1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  research/wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  research/wx1-model.txt
7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a  deploy/systemd/wx1-paper.service"
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState -p MemoryPeak | tr '\n' ' '; echo; }
end() { say "END exit=$1"; exit "$1"; }
fail() {
    say "FAIL at $1"
    if [ "$STARTED" = 1 ]; then
        systemctl disable --now "$UNIT"
        say "the unit stopped, disable --now exit=$?: $(props)"
        tail -n 5 "$VAR/service.log"
    fi
    end 1
}
count() { zcat -f "$VAR"/rec/*.jsonl* 2>/dev/null | grep -c "^{\"$1\":"; }

say "BEGIN pid $$"
(cd "$W/stage" && printf '%s\n' "$SUMS" | sha256sum -c -) || fail "the staged bytes"
if [ -d "$VAR/rec" ] || systemctl is-active --quiet "$UNIT"; then
    say "the unit has served: $(props)nothing touched"
    end 6
fi
free=$(df -B1 --output=avail /var/lib | tail -n 1)
mem=0
for _ in 1 2 3; do
    mem=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 ))
    [ "$mem" -ge "$MEM" ] && break
    sleep 60
done
say "$free bytes free on /var/lib, $DISK needed; MemAvailable $mem, $MEM needed"
[ "$free" -ge "$DISK" ] && [ "$mem" -ge "$MEM" ] || fail "the room and the memory"

# -- 1. the unit's code, its model and its unit file ---------------------------------------------------------------------
install -d -m 0700 "$SVC" "$VAR" || fail "the directories"
install -m 0600 "$W/stage/research/wx1-paper.py" "$W/stage/research/wx1-model.txt" "$SVC/" || fail "the code"
install -m 0644 "$W/stage/deploy/systemd/wx1-paper.service" "/etc/systemd/system/$UNIT" || fail "the unit file"
sha256sum "$SVC/wx1-paper.py" "$SVC/wx1-model.txt" "/etc/systemd/system/$UNIT"
systemctl daemon-reload || fail "daemon-reload"

# -- 2. its self-test and G-PROBE, where it will run ---------------------------------------------------------------------
(cd "$SVC" && nice -n 19 "$PY" -B "$SVC/wx1-paper.py" selftest) || fail "the self-test"
probed=1
for k in 1 2 3; do
    (cd "$SVC" && nice -n 10 "$PY" -B "$SVC/wx1-paper.py" probe) && { probed=0; break; }
    say "G-PROBE FAIL, attempt $k of 3"
    [ "$k" = 3 ] || sleep 300
done
[ "$probed" = 0 ] || fail "G-PROBE"
say "G-PROBE PASS"

# -- 3. the start, and G-UNIT --------------------------------------------------------------------------------------------
STARTED=1
systemctl enable --now "$UNIT" || fail "enable --now"
for _ in $(seq 1 60); do
    [ "$(count start)" -ge 1 ] && break
    sleep 2
done
[ "$(count start)" = 1 ] || fail "G-UNIT: no first line in its record"
since=$(zcat -f "$VAR"/rec/*.jsonl* | sed -n 's/^{"start":\([0-9]*\).*/\1/p' | head -n 1)
say "G-UNIT since=$since"
for _ in $(seq 1 60); do                  # its first turns read the stations' histories too
    sleep 10
    [ "$(count r)" -ge 5 ] && break
done
say "$(props)"
systemctl is-active --quiet "$UNIT" || fail "G-UNIT: not active"
[ "$(systemctl is-enabled "$UNIT")" = enabled ] || fail "G-UNIT: not enabled"
[ "$(systemctl show "$UNIT" -p NRestarts --value)" = 0 ] || fail "G-UNIT: restarted"
reads=$(count r)
[ "$reads" -ge 5 ] || fail "G-UNIT: $reads reads of the books, five needed"
say "G-UNIT PASS: active, enabled, not restarted, $reads reads of the books"
end 0
```
