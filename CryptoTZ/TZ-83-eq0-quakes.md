# TZ-83 — EQ0's gate: on Kalshi's daily markets of the biggest earthquake, on 86 dates whose prices no one has read, did the takers who bought YES pay enough over the odds of the public catalogues for a seller a cent under them to keep money, by days? — no money, no key, no order

**Canonical filename:** `TZ-83-eq0-quakes.md`. The committed file takes this name and no other.

**Written 2026-12-23.**

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
Reads of one public venue, a gate's arithmetic and the first read of prices no one has read.

**Required System Map revision:** `2026-12-23-a`, the one on `main` as this TZ is sent. **One TZ at a time:** this one runs
after TZ-82's report stands on `main`, or before TZ-82 is begun, never beside it (§0.5).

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
table's row of `research/tz56-k0-favourite.py`; §5's "What has been read", its rows of Kalshi's markets; §6, its rows
`host`, `host identity, for TZ host gates`, `the capture host's memory, read by TZ-74, 2026-12-18`, `language`, `git
remote`, `egress`, `Kalshi's public API — read by the Architect, 2026-11-22 and 2026-11-27, from his session`, `disk`,
`disk floors and caps, as each code reads them`, `memory`, `sandbox limit — network`, `GitHub Releases — the archives'
destination`, `sandbox limit — destructive actions` and `harness — background output`; §7 items 77, 82, 84, 91, 95, 96,
118, 119, 124, 132, 137, 138, 144, 150, 167, 174, 228, 254, 261, 266, 268, 270, 279 and 281; §9, the row O17.

**Host gate:** §0.3 — the capture host, for its interpreter, its network, `gh` and the forensic store. Its paper run,
`wx1-paper.service`, is neither read nor touched.

**Written authorization (contract §10).** Public pages alone, no credential and no order among them:
`api.elections.kalshi.com`, its public market data — the series' markets and their trades. Beside them `git` and `gh`
for the branch, its pull request and the Release, and GitHub's public pages for the Release's proof. Nothing else.

**Money: none. When:** at any hour — every date of the set is past. About an hour of wall clock, thirty minutes of it one
background command. **No step is the Boss's** between his `EXECUTE` and the report.

**What this TZ is.** Map §9 O17's first measurement. Each day Kalshi asks how big the day's biggest earthquake will be, and
its takers pay for a big one more than the public catalogues say it is worth: on the `25` dates read by price already, a
seller one cent under them kept about ten cents a contract. **The odds, the rule and the reading are judged here in one run
on the `86` dates before them, on others' orders, by days.** An OPEN opens a live unit at the least size, whose own fills
decide (§1.5); a CLOSED ends the route.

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
if rev != ["2026-12-23-a"]:
    why.append("MAP")
if not os.path.exists("/root/btc-5m-twap/research/tz81a-wx1-past.py"):
    why.append("MERGE")
if os.path.exists("/root/tz82-work"):
    why.append("TZ-82")
if free < 5661691000 or mem < 121940000:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 121940000 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md, чем просит ТЗ-83:
пришлите Архитектору эту строку.»; `MERGE` — «Сначала слейте на GitHub pull request #80, затем снова отправьте EXECUTE
TZ-83.»; `TZ-82` — «Сначала должно закончиться ТЗ-82: отправьте EXECUTE TZ-83 после его отчёта.»; `ROOM` — «На сервере
сейчас мало места или памяти: отправьте EXECUTE TZ-83 через час.» Then:

```
mkdir /root/tz83-work /root/tz83-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz83-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument and the shocks, staged beside the committed file they stand on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz83-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz83-eq0-quakes.py": "bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888",
        "research/tz83-shocks.txt": "02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-83-eq0-quakes.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
found = {}
for name, head in (("research/tz83-eq0-quakes.py", "```python file="), ("research/tz83-shocks.txt", "```text file=")):
    i = lines.index(head + name)
    found[name] = ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")
with open(REPO + "research/tz56-k0-favourite.py", "rb") as fh:
    found["research/tz56-k0-favourite.py"] = fh.read()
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
| `research/tz83-eq0-quakes.py`, Appendix A | 974 | 54,550 | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` |
| `research/tz83-shocks.txt`, Appendix B | 1,359 | 56,163 | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Three lines, or BLOCKED; the last file is map §0's row. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz83-work/stage/research/tz83-eq0-quakes.py`, and **`I`** the same of `/root/tz83-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz83-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: TZ-56a's `SELFTEST PASS: 67 of
67 checks`, then this file's `SELFTEST PASS: 33 checks`, and `exit 0`, or BLOCKED. No request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-23-a`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **110** rows — **107** `frozen`, each asserted equal in lines, bytes and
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
echo "$S" | tee /root/tz83-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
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
  Python 3.12.3 (§5): `selftest` `47,333,376`, `reread` `41,328,640` and `score` `44,396,544` over an invented tape larger than the set's, `rehearse` under `57,000,000` with the whole of the venue's listing in the same process; on the double (§5), whose stand-in of the venue lives in the instrument's own process, `selftest` `49,287,168`, `score` `48,914,432`, and `read` over all `860` markets `786,432` more than `probe`, which holds nothing of the set. Every mode that asks the venue reads the memory again at its start, five times at most,
  `60` s apart (TZ-56a's `floor_check`). TZ-56a's `157,499,106` is not this TZ's (map §6, the capture host's memory).
- **Disk: `4,361,691,000` bytes free while anything is written** — the host's `2,000,000,000` and a day of the fastest
  drain map §6 records there, `2,361,691,000` — read every `200` replies, and `1,300,000,000` more at a mode's start,
  `5,661,691,000`. The run writes under `200,000,000` bytes (§6).

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-83*' 'refs/tags/tz-83*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's.

### 1.1 What stands behind it

**The market.** `KXBIGGESTQUAKE` asks each UTC day whether the day's biggest earthquake, by the United States Geological
Survey, reads `M` or more, for `M` from `5.2` to `7.0` by `0.2`. It opens the evening before and closes at the day's end, or
once a reviewed shock reaches `M`; what is left settles on the sizes the Survey shows at midnight in New York. About twelve
thousand contracts change hands a day; the taker's fee is `0.07 · P · (1 − P)`, a maker pays none.

**The odds are a public fact's, never a price's** (`Odds`). Shocks of 5.0 and over come at a steady rate and in the wake of
those before them — an aftershock sequence fitted on the Survey's catalogue of 2012 to 2026-08 — and each `M`'s chance over
the rest of a day is calibrated on the same `5,357` days. **No date of this TZ taught the model, and no price.** What was
public of each shock at each second stands in Appendix B: GEOFON's first record, some five minutes after the shock at the
median, and every size the Survey itself showed, some sixteen minutes after it.

**On the `25` dates read by price already, 2026-11-27 to 2026-12-21, by this TZ's terms (§1.3)** [the Architect,
2026-12-23, two programs equal]:

| orders | contracts | money | a contract, by dates | t | by the chance | t | laid out a date |
|---|---|---|---|---|---|---|---|
| `397` | `1,840.51` | `+176.88` USD | `+9.95` cents | `1.49` | `+5.40` cents | `7.48` | `44.23` USD |

**"By the chance" is not money:** it is what the seller's price stood over the odds once every shock that had come by that
second is counted, known to him or not (`Odds.came`) — the luck of the rest of the day taken out, and the takers who knew a
shock before the catalogues left in. **It is a proxy, named so wherever it is used, and right only where the odds are.**

### 1.2 The dates

**Every date from 2026-09-02, the series' first day, to 2026-11-26** (`UNREAD`): `86`. The `25` after them taught the rule
its terms. Map §7 item 281 counted `40` of them on 2026-12-22, from a listing that held no date before 2026-10-04; the
venue serves the older ones on a listing of its own, found on 2026-12-23.

**What the Architect read of them:** the listings' strikes, contracts traded and instants of opening and closing; how many
trades, and the first and last instant, of six markets of these dates, to learn which page of the venue's holds them; for
2026-10-04 to 2026-11-26 the results, set against the Survey's catalogue as one count — today's catalogue gives `616` of
the `623` strikes settled from 2026-10-04 to 2026-12-21; and the catalogues, which are public facts. **No price of these
dates was printed, kept or compared by him** (map §5).

### 1.3 The seller, as others' orders show him

`sold`, over `orders_of`, a market of a date at a time:

1. **An order that bought YES** — the trades of one instant that took that side — met the best offer first: its best price,
   `p`, is what stood there.
2. **The seller's offer** stands one cent under it, at `p − 0.01`, where that is `0.05` or more, and **five cents or more and
   less than twenty over the odds of what was public at that second** (`Odds.yes`). A price further over them knows a shock
   no catalogue has published: on the read dates the sales twenty cents over and more lost `3` cents a contract by the
   chance.
3. **No offer stands on a strike while GEOFON alone has recorded a shock of the date near it** — at `0.4` under it or more —
   until the Survey gives a size.
4. **Ten contracts at most a strike and a date**, held to settlement: a contract sold keeps its price and pays a dollar where
   the shock came.

### 1.4 The reading, fixed before any price of the dates is read

**A unit is a date that holds ten contracts sold or more** (`units_of`), its value its money a contract. **One look**
(`reading_of`), one-sided t tests over the units:

| reading | where |
|---|---|
| **CLOSED** | by the chance, the t against one cent at or below minus the critical t at `1/400`; or the money less the chance's — the luck — at or below it: the odds are wrong |
| **OPEN** | by the chance, the t against `0` at or above the critical t at `1/400`; the units' mean money above `0`; and the luck's t above minus the critical t at `1/20` |
| **UNDECIDABLE** | neither, or fewer than `20` units, the tests not made |

**An OPEN is not an EARN.** It says that the takers still overpaid on dates no one had read and that the outcomes do not
gainsay the odds; that the money itself is above `0` at `1/400` it does not say, because a day turns on one shock: the read
dates' mean is `0.30` of its deviation, and `86` such dates read an EARN on money alone in `0.48` of draws, `0.13` with their
luck taken out. **The reading's own chances** [modelled: `1,500` draws of `86` units from the read dates' `25`, each]:

| the edge | OPEN | CLOSED | UNDECIDABLE |
|---|---|---|---|
| the read dates', their luck taken out — `5.4` cents | `0.94` | `0.00` | `0.06` |
| half of it | `0.76` | `0.00` | `0.24` |
| one cent | `0.31` | `0.00` | `0.69` |
| none | `0.01` | `0.35` | `0.63` |

`86` units are expected; the critical values for `20` to `86` are in Appendix A (`CRIT`) — `2.8822` and `1.6630` at `86`.

### 1.5 The decisions, fixed before any price of the dates is read

| `score`'s last line | what follows |
|---|---|
| **READING OPEN; EQ1'S TZ, A LIVE UNIT AT THE LEAST SIZE** | **the live unit's TZ is written next:** one offer a strike by §1.3's terms, one contract each, on the Kalshi host, a loss limit and a ceiling of its own; its reading by days on its own fills, by the chance and by money, decides whether it grows |
| **READING CLOSED; THE ROUTE CLOSES** | no unit; the earthquakes close in map §9 O17 |
| **READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK** | the same instrument, its dates 2026-12-23 to 2027-01-20, on 2027-01-21, at the same terms: the two looks together answer wrongly with probability at most `1/200` |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts.

### 1.6 What this gate cannot say

**Whether the orders would have been his.** The seller here is first in every queue, one cent under the best, and no other
seller answers him; a robot's would be answered. This is a replay that holds the book fixed, and **no quoting rule is gated
by one (CANON §1.6): it can close the route and cannot prove it**, which is why an OPEN opens one contract a strike and not
a scale-up. **Whether the odds are right** is judged on `86` outcomes that hang together strike by strike, a weak judge: on
odds five cents too low for the whole set, no money left in it, the reading still says OPEN in about half of draws
[modelled]. Against that stand the `5,357` days they were calibrated on.

### 1.7 The outcomes of this run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| B-RUN stops on the venue's refusal, already waited out (TZ-56a's `Net`) | the block again after an hour — `sleep 3600;` and the block unchanged, one background command — six times at most; then BLOCKED, the refusal quoted |
| B-RUN's process ends without its `END` line | the block again: every reply kept is replayed, and the run goes on |
| `G-REHEARSAL FAIL` | **BLOCKED**: this host reads the read dates otherwise than the Architect did, and no unread date is asked |
| `G-READ FAIL` | **BLOCKED**, its counts quoted: the venue no longer serves the dates whole; no result is set beside a price |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---
## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz83-eq0-quakes.py` and `research/tz83-shocks.txt`, new, byte for byte Appendices A's and B's, on branch
   `tz-83-eq0-quakes`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-83-eq0-quakes-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-83-eq0-inputs` at the instrument's commit**, published and not the latest, its nine assets — **the named exemption to
items 5 and 6:** they carry the set's prices and results, because a reading's inputs leave the host with it (CANON hard
rule 16).

**Host paths it may write:** `/root/tz83-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under
§3.2 and §9 alone:** `/root/tz83-work/` with its worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — the paper run's record,
   `/var/lib/wx1-paper`, first among them: the instrument's hook refuses it (`k0.CAPTURE_ROOTS`). Named exemptions,
   shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store, and `systemctl show`.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
5. **No result of the `86` dates is set beside a price before their three files are on disk under the SHA-256
   `state.json` records, the rehearsal and the second reading have passed, and the instrument's commit is on `origin`** —
   `score` asserts all four (`answer_gate`); `read` writes the results into a file of their own, uninterpreted. **No price,
   trade or result of a single market is printed** but in `score`'s own lines, sums over a date, a strike or the set. This
   binds the Executor's own reads (map §7 item 118): no file under `run/`, `rehearsal/`, `reread/` or `release/` is printed
   by any command but the instrument's modes and `sha256sum`, `stat`, `wc` and `du`.
6. Nothing is pushed to `main` except the report; no dataset, archive or binary enters git history but Appendix B's
   file, public facts and no price among them.

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`; after it, the run goes to §3.5 and §9, skipping what needs a PASS it lacks.

### 3.1 The branch and its two files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-83-eq0-quakes /root/tz83-work/wt origin/main
for f in research/tz83-eq0-quakes.py research/tz83-shocks.txt; do install -m 0644 "/root/tz83-work/stage/$f" "/root/tz83-work/wt/$f"; git -C /root/tz83-work/wt add "$f"; done
(cd /root/tz83-work/wt && sha256sum research/tz83-eq0-quakes.py research/tz83-shocks.txt research/tz56-k0-favourite.py)
git -C /root/tz83-work/wt commit -m "TZ-83: EQ0's gate - Kalshi's biggest-earthquake markets on 86 dates no one has read, by days - research/tz83-eq0-quakes.py, research/tz83-shocks.txt"
git -C /root/tz83-work/wt diff --numstat origin/main HEAD
git -C /root/tz83-work/wt push -u origin tz-83-eq0-quakes; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-83-eq0-quakes
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` two lines, §0.1's line counts and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz83-work/wt && { gh pr create --base main --head tz-83-eq0-quakes --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`:** the rule, the
reading and the decisions stand on GitHub before the first unread date is asked.

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz83-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz83-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83-eq0-quakes.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the probe, the rehearsal, the 86 dates, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz83-work && { s=0; for m in probe rehearse read reread score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83-eq0-quakes.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 40 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`probe`** (G-PROBE) — the venue's cutoff between its two tapes, a page of each of its two listings, and one market of a
  date read already on each tape; counts alone are printed.
- **`rehearse`** (G-REHEARSAL) — 2026-11-27 to 2026-12-21, read already, through every step of `read`; each date's orders,
  contracts, dollars and dollars by the chance against the Architect's own, made by another program (`EXPECTED`). PASS: `25`
  dates, at least `23` equal.
- **`read`** (G-READ) — the `86` dates: their markets from both listings, then each one's trades from the tape that holds
  them, or both where the venue's cutoff falls inside it, every reply kept in `run/raw.jsonl.gz` before it is used. PASS:
  all `86` dates, `82` or more with all ten strikes, at most one market in fifty without a trade.
- **`reread`** (DETERMINISM) — the three files again from the kept replies alone, byte for byte.
- **`score`**, twice — `answer_gate`, then the units, the rule's line, and the barred ones, which decide nothing: each half
  of the dates, each strike, thirteen other terms; the figures, and **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's nine assets, their bytes and SHA-256; the second run the same.

**Where it stops, §1.7.** Run again it begins at `probe`, replays what it kept and goes on.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz83-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-83-eq0-quakes | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-83-eq0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-83 EQ0, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-83-eq0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz83-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-83*' 'refs/tags/tz-83*'` into `logs/35-refs.log`.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's three lines; both self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-PROBE** | `G-PROBE PASS` | `logs/33-run.log` |
| **G-REHEARSAL** | `25` of `25` dates, `23` equal or more | the same |
| **G-READ**, **DETERMINISM** | `G-READ PASS`; `DETERMINISM PASS: 3 of 3`, `score`'s and `pack`'s second runs unchanged | the same |
| **the reading** | §1.4's table — OPEN, CLOSED or UNDECIDABLE, each a valid result | `score`'s last two lines |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `9 of 9` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone. The requests, the kept replies and their replay, the fingerprint, `scratch`,
`verify` and `reclaim` are TZ-56a's, executed from the bytes whose SHA-256 is asserted. Its own code: the dates and the
critical values; the odds — `shocks_of`, `public`, `expected`, `chance`, `Odds`; the markets and their trades —
`market_of`, `trade_of`, `read_days`; the seller — `orders_of`, `sold`, `book_of`, `units_of`, `reading_of`. TZ-56a's
audit hook governs the process, given this TZ's one host and three asking modes.

**Its self-test, `33` checks**, walks a world of its own through every step — two dates, nineteen markets over two
listings, trades over two tapes with the cutoff between them, five shocks with their versions — and holds: GEOFON's record
known ninety seconds after its stamp and not one before, the Survey's sixty; **a shock not yet public changing nothing of
the odds, and counted by the chance**; a strike certain once a reviewed size reaches it, held while GEOFON alone knows of a
shock near it; an automatic size, and one shown after the cutoff, settling nothing; the shocks expected by another
arithmetic; an order that swept two prices met at the better; the edge and its bound to the millionth; ten contracts a
strike; a date's money by hand; each reading; no reading before its passes. **Each of `36` defects put back one at a
time fails it.**

**Against another implementation** [the Architect, 2026-12-23]: his own program — another walk of the trades and the
shocks, floating point throughout — over the same `25` read dates: **each equal in its orders, its contracts, its dollars
and its dollars by the chance to half a cent**, `397` orders, `1,840.51` contracts, `+176.88` and `+103.13` USD.

**On a double of the capture host** — this file's blocks verbatim, Python 3.12.3, the repository and an `origin` of its own,
the venue stood in by its replies of 2026-12-22 for the read dates and by an invented tape for the `86`, the host's `df`,
`systemctl` and `gh` stood in: the whole run on this file's last words, `27` of `27` steps as this text expects them, in some three minutes, the Release proved `9 of 9`; one cut off in the middle of `read` and run again, its kept replies replayed, `28` of `28`; one with two dates missing from the venue's listing, `G-READ FAIL` and no result set beside a price, `22` of `22`; §9 after each, and §0.0 refusing before pull request #80's merge and while TZ-82's tree stands. **No price of an unread date was asked.**

---

## 6. Cost

| step | requests | wall clock | at its bound |
|---|---|---|---|
| `probe` | 5 | under 10 s | — |
| `rehearse` | about 255 | about 4 min | `250` markets, each on one tape, a page of a thousand trades each |
| `read` | about 880 | about 12 min | `860` markets; both tapes for those the cutoff falls inside; three listings' pages |
| `reread` | 0 | under 1 min | — |
| `score` ×2, `pack` ×2 | 0 | under 4 min each | `24` books of the set, their odds computed once: `32` s in the Architect's run on an invented tape as large as the real one |
| `verify` | 2 API, 9 downloads | under 2 min | the assets, under `60,000,000` bytes |

The venue's public limit counts tokens, `600` in some three seconds and `50` a page of trades [measured, 2026-12-23]; the
instrument asks one page in `0.7` s, about a third of it. **No check reaches `3,600` s of compute**, and there is no fail-fast: the
wall clock is the venue's replies, and a run that ends early goes on from what it kept. A dropped connection, a `429` or one
of four `5xx` waits as TZ-56a's `Net.get` waits, `20` tries at most.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; three lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `SELFTEST PASS: 67 of 67 checks`, `SELFTEST PASS: 33 checks`, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-23-a; anchors 6 of 6, 4 re-derived; rows 110: frozen 107 of 107 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's three hashes; two files on the branch, their line counts and `0`; the pull request opened | yes |
| V6 | B-RUN | `G-PROBE PASS`, `G-REHEARSAL PASS`, `G-READ PASS`, `DETERMINISM PASS: 3 of 3`, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s units | every unit printed, one a date, in order, ten contracts or more in each | read |
| V8 | §3.4 | `upload exit=0`; `9 of 9` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `60,000,000`; `refused by the hook 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz83-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.5;
the seller's orders, contracts, money a contract and in all; his next action. In `## 2. Measurements`: the rehearsal's
lines, `read`'s counts, and `score`'s every line, whole, the barred under their own heading. In `## 4. Gate`: §4's table
filled from the logs, and **§1.7's row the run took**. Every figure is quoted from a line the instrument printed (map §7
item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-83-eq0-quakes-report.md` in the primary checkout, uncommitted, naming by SHA-256
   every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz83-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz83-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83-eq0-quakes.py reclaim /root/tz83-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz83-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz83-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz83-work/wt && rm -rf /root/tz83-work && test -e /root/tz83-work; echo "tz83-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz83-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-23 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-83-eq0-quakes.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `110` rows, read by `fingerprint`, one of them, `research/tz81a-wx1-past.py`, looked for by §0.0; `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by its hash; `research/tz83-eq0-quakes.py` and `research/tz83-shocks.txt`, new on the branch; `CryptoReports/TZ-83-eq0-quakes-report.md`, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's twelve modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `run/`, `rehearsal/`, `reread/`, `release/` and the state's files; the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`, and Appendix B's file on the branch, public facts, named. **By content class:** prices, trades and results enter `run/`, `rehearsal/` and the Release — item 5, the Release its named exemption; `score` prints sums over a date, a strike or the set, `probe` and `read` counts alone, `rehearse` the sums of dates read already |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendices as §0.1's own script extracts them; `CRIT` — `mpmath` 1.4.1, three of its values TZ-75's and three a textbook's; `EXPECTED` and §1.1's table — the Architect's other program (§5), against a tolerance of half a cent; §0.4's floors — `⌈60,000,000 × 1.199⌉ + 50,000,000 = 121,940,000`, `2,000,000,000 + 2,361,691,000 + 1,300,000,000 = 5,661,691,000`; §1.4's chances — draws of the read dates' units through `reading_of` itself, named modelled. **Quoted from committed artifacts:** the revision, `110`, `107`, `2`, `1`, the six anchors, TZ-56a's row — map §0; `31612203008` and `e3975b5d…` — map §6; `67 of 67` — TZ-56a's instrument; `616` of `623` — map §7 item 281. **The appendices' own:** `33`, `25`, `23`, `86`, `82`, nine assets — their counts and constants. **No expectation depends on a quantity this TZ measures:** `EXPECTED` is of dates read already, and no reading of the `86` is expected |
| **C3** | shape of every diff | `research/tz83-eq0-quakes.py`, `research/tz83-shocks.txt` and the report — new, each absent at `08dfe11` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, each at its population's upper bound: `read` and `reread` at the `860` markets; `score`'s `24` books over an invented tape of `109,606` trades, more than the read dates' pace gives the `86`; the self-test its fixed world; `fingerprint` the `107` files of its rows and the map; `verify` nine downloads. **Every mode's peak** in §0.4, at the same bounds. The waits are the requests' own, TZ-56a's. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived by a script over the assembled file: `110` rows; `86` and `25` dates — asserted by the self-test; ten strikes; `860` markets; `24` books — the rule's, ten strikes', thirteen terms'; `25` barred lines with the two halves; nine assets; three staged files; six conditions at §0.3; §1.7's six rows, §4's six, §7's ten; `33` checks and `36` defects; `1,359` shocks. **The appendices' lines, bytes and hashes** stand in §0.1's table and its script, and Appendix B's hash in Appendix A, which loads it: this file was searched for them |
| **C6** | every population | `PEAK` and §0.4's peaks — each mode's own process; `MemAvailable` and free space — the capture host; a unit — the seller's contracts on one date; the reading — every unit of the `86` dates; §1.1's figures — the `25` read dates; §1.4's chances — draws of those units; the barred lines — the same dates under the term, the strike or the half each names; the catalogues' medians — the shocks of 5.2 and over since October |
| **C7** | every signature and every behaviour | **Read at `08dfe11`:** `research/tz56-k0-favourite.py` — `class Net` (488), whose `get` waits a `429` as the venue's own header says, `TRIES` times; `class Sink` (551); `class Source` (609) — `assert got_url == url`; `def mode_fingerprint()` (1286), `def mode_number()` (1324), `def mode_scratch(own)` (1383), whose `parent = os.path.dirname(own)` is why §3.2 passes the session's own directory; `def mode_verify()` (1687); `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `def public(q, u)` (199) — `seen = [v for v in versions if v[0] + SURVEY_LAG <= u]`; `def expected(` (211); `class Odds` (226) — `yes`, `(MICRO, False) if top >= m`, and `came`, `if v[0] <= self.b + CUTOFF_S`; `def market_of(` (308); `def read_days(` (358) — `((True, opened < edge), (False, closed >= edge))`; `def orders_of(` (408) — `min(was[1], p)`; `def sold(` (419) — `if held or ask < LEAST or not edge <= ask - (…) < far`; `def units_of(book)` (462); `def reading_of(units)` (475) — CLOSED first, then OPEN's three conditions; `def answer_gate(st)` (662) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-22-c`, and items 281 and 283 as this TZ's revision carries them; each §6 row by its name; §0, §3's row, §5's rows of Kalshi's markets and §9's O17; contract §1, §2, §4, §5, §8 to §10; CANON §1.6, hard rules 2, 5, 7, 10 and 13 to 17, OWNER, PART II and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 281 (1) — this TZ, its dates `86` and not `40`, and why: §1.2; item 261 — an order of ours stood in others' orders, its queue's assumption named: §1.6; item 268 — a mode's memory at its population's upper bound: §0.4; item 270 — `reclaim`'s log beside the tree: §9. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` and `shellcheck` 0.12.0 over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5): the whole run; a run cut in the middle of `read` and run again; two dates missing from the venue's listing; `verify` against GitHub stood in; §9. **Found and repaired in writing it:** an offer credited with the prices of every level an order swept, where it would have met the first alone — the read dates' figures fell by half and are §1.1's; sales to takers who already knew a shock, kept out now by a bound above; a shock known to GEOFON alone counted as settling a strike |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that the capture host stands as map §6 names it, with the room and the memory — §0.0 and §0.3; **(2)** its way
to the venue, whose public limit this session's address shares with others, so that the rehearsal was read here from
replies kept since 2026-12-22 — G-PROBE and G-REHEARSAL; **(3)** GitHub's own API, which refuses this session — §4's
G-UPLOAD, G-DOWNLOAD and G-TAG; **(4)** whether the classifier lets the Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz83-eq0-quakes.py`, the instrument, byte for byte

```python file=research/tz83-eq0-quakes.py
#!/usr/bin/env python3
"""TZ-83 - EQ0's gate: on Kalshi's daily markets of the biggest earthquake, KXBIGGESTQUAKE, on the 86 dates from
2026-09-02 to 2026-11-26 whose prices no one has read, did the takers who bought YES pay enough over the odds of the
public catalogues for a seller a cent under them to keep money, by days?

The odds are a frozen model of a public fact (section "the odds"): the shocks a day still has to bring, given those
before it, and each threshold's chance calibrated on 2012 to 2026-08; what was public of each shock at each second
stands in research/tz83-shocks.txt, frozen, loaded by its SHA-256. The kept replies, the fingerprint, the Release's
proof and the reclaim are TZ-56a's committed instrument, loaded the same way, and its audit hook governs this process.

    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-83
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks, then this file's own on a world of its own; no request
    probe           one live request of each kind, of a date read already
    rehearse        2026-11-27 to 2026-12-21, read already, through every step, against the Architect's own figures
    read            the 86 dates: their markets, their results, every trade of their days, every reply kept
    reread          the same three files again from the kept replies alone, byte for byte
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com, anonymously, in probe, rehearse and read; GitHub's in verify; git against origin.
It writes under /root/tz83-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode
held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-83-eq0-quakes.md; the TZ is the specification.
"""

import bisect
import calendar
import collections
import contextlib
import hashlib
import json
import math
import os
import re
import resource
import shutil
import subprocess
import sys
import time
import types
import urllib.parse
from datetime import date, timedelta
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz83: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz83-eq0-quakes.py"
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
SHOCKS = ("tz83-shocks.txt", "02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5")
WORK = "/root/tz83-work"
WT, RUN, REH, REREAD = WORK + "/wt", WORK + "/run", WORK + "/rehearsal", WORK + "/reread"
TAG, BRANCH = "tz-83-eq0-inputs", "tz-83-eq0-quakes"
UA = "btc-5m-twap-tz83"
NET_MODES = ("probe", "rehearse", "read")
MEM_FLOOR, DISK_FLOOR, DISK_GATE = 121940000, 4361691000, 5661691000       # TZ-83 section 0.4
K0_SET = {"WORK": WORK, "WT": WT, "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl", "RUN": RUN,
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": BRANCH,
          "TAG": TAG, "UA": UA, "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-23-a", "MAP_ROWS": {"frozen": 107, "tracked": 2, "reported": 1}, "NUMBER": "TZ-83-",
          "OWN_TZ": "CryptoTZ/TZ-83-eq0-quakes.md", "ST_ROOT": WORK + "/selftest-k0", "MEM_FLOOR": MEM_FLOOR,
          "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE, "VENUE_HOSTS": ("api.elections.kalshi.com",),
          "NET_MODES": NET_MODES, "GAP_S": {"api.elections.kalshi.com": 0.7}}
K0_OWN = ("MEM_FLOOR", "DISK_FLOOR", "DISK_GATE", "VENUE_HOSTS", "NET_MODES", "GAP_S")    # its self-test's own


def frozen(name, sha):
    """A committed file's bytes, asserted at their SHA-256."""
    path = os.path.join(HERE, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    return raw, path


def load_file(name, sha):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    raw, path = frozen(name, sha)
    mod = types.ModuleType(name.split("-")[0])
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


k0 = load_file(*K0)
K0_WAS = {name: getattr(k0, name) for name in K0_OWN}
for _name, _value in K0_SET.items():
    assert hasattr(k0, _name), _name
    setattr(k0, _name, _value)
k0.CAPTURE_ROOTS += ("/var/lib/wx1-paper", "/root/wx1-paper-svc")          # the paper run's own: not this run's to open
out, dec = k0.out, k0.dec
KALSHI = k0.KALSHI

# ---- the dates and the terms, fixed before any of their prices was read (TZ-83 section 1) ----------------------------

SERIES = "KXBIGGESTQUAKE"
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
TICKER = re.compile(r"KXBIGGESTQUAKE-(\d\d)([A-Z]{3})(\d\d)-(\d\.\d)")
STRIKES = tuple(52 + 2 * i for i in range(10))      # tenths of a magnitude: 5.2 to 7.0
DAY = 86400


def dates(a, b):
    """The dates from a to b. Pure."""
    a, b = date.fromisoformat(a), date.fromisoformat(b)
    return tuple(a + timedelta(i) for i in range((b - a).days + 1))


UNREAD = dates("2026-09-02", "2026-11-26")
REHEARSAL = dates("2026-11-27", "2026-12-21")       # read by the Architect on 2026-12-22 (map section 7 item 281)
MICRO = 1000000                          # odds and prices are compared in millionths of a dollar
EDGE, FAR = 50000, 200000                # the offer stands so far over the odds, or more, and under so far: a price
#                                          higher than that knows a shock no catalogue has published yet
UNDER = 10000                            # and a cent under the price the taker paid
LEAST = 50000                            # at five cents or more
SIZE = Fr(10)                            # contracts sold of a strike on a date, at most
UNIT_LEAST = Fr(10)                      # contracts a date's unit holds, at least
UNITS_MIN = 20                           # units: fewer is UNDECIDABLE, the tests not made
CENT = 0.01                              # CLOSED rejects a mean, by the chance, of a cent a contract
ALPHA_INV, DOUBT_INV = 400, 20           # the answers' one-sided test; the doubt that keeps an OPEN back
# the critical values of a one-sided t with n - 1 degrees of freedom, by n, at 1/400 and at 1/20
CRIT = {ALPHA_INV: dict(zip(range(20, 87), map(float, """
3.173724531 3.153400533 3.135206246 3.118824207 3.103996964 3.090513549 3.078199461 3.066909117 3.056520109
3.046928776 3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573
2.985244060 2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128
2.948781311 2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965
2.924701037 2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217
2.907612561 2.906015287 2.904467941 2.902968218 2.901513953 2.900103111 2.898733775 2.897404142 2.896112508
2.894857270 2.893636909 2.892449993 2.891295165 2.890171142 2.889076707 2.888010708 2.886972051 2.885959697
2.884972661 2.884010003 2.883070831 2.882154298
""".split()))), DOUBT_INV: dict(zip(range(20, 87), map(float, """
1.729132812 1.724718243 1.720742903 1.717144375 1.713871528 1.710882080 1.708140762 1.705617920 1.703288446
1.701130935 1.699127027 1.697260887 1.695518783 1.693888749 1.692360310 1.690924256 1.689572458 1.688297715
1.687093620 1.685954461 1.684875122 1.683851014 1.682878003 1.681952358 1.681070704 1.680229977 1.679427393
1.678660414 1.677926722 1.677224197 1.676550893 1.675905026 1.675284951 1.674689154 1.674116237 1.673564907
1.673033966 1.672522304 1.672028889 1.671552763 1.671093033 1.670648865 1.670219484 1.669804163 1.669402222
1.669013026 1.668635976 1.668270515 1.667916115 1.667572281 1.667238549 1.666914480 1.666599659 1.666293697
1.665996224 1.665706893 1.665425374 1.665151354 1.664884538 1.664624645 1.664371410 1.664124579 1.663883913
1.663649185 1.663420175 1.663196680 1.662978500
""".split())))}

# ---- the odds: the frozen model of a public fact ---------------------------------------------------------------------
#
# The shocks of 5.0 and over come at a rate a day of MU and, after each one of size m at t, of K 10^(A (m - 5)) /
# (days since it + C)^P for WINDOW_S: an epidemic-type aftershock sequence, fitted on the Survey's catalogue of
# 2012-01-01 to 2026-08-31. The chance that the rest of a UTC day brings one of M or more is 1 - exp(-kappa E^gamma), E
# the count it expects, kappa and gamma of each M calibrated on the same days.

MU, K, A, C, P1 = (math.exp(x) for x in (0.7773069694402118, -3.6130488457364924, -0.4487517368064053,
                                         -4.940541316102003, -7.464123671681305))        # P1 is P - 1
WINDOW_S = 60 * DAY
CHANCE = {52: (-0.4933014376461171, 1.0163459369912737),
          54: (-0.9719107584869455, 0.9972086043329909),
          56: (-1.445330759958689, 0.9982050314276422),
          58: (-1.8965620414191435, 0.9849492013755483),
          60: (-2.3560056672702423, 0.9901699223268224),
          62: (-2.8185659867706843, 0.9601160475127473),
          64: (-3.245715074386686, 0.9505808447853615),
          66: (-3.6723865234680906, 0.9832632864407969),
          68: (-4.0723551229739785, 0.998568616356033),
          70: (-4.575940178568472, 1.002105501390929)}
GEOFON_LAG, SURVEY_LAG = 90, 60          # seconds after a record's own stamp that a reader is taken to hold it
BLIND_S = 360                            # the last seconds before now, of which no catalogue yet speaks
NEAR = 4                                 # tenths: a shock GEOFON alone has recorded holds the strikes up to so much over it
CUTOFF_S = 5 * 3600                      # midnight in New York: the size the Survey shows by then settles a day


def shocks_of(raw):
    """The frozen file's shocks, in time: (second, last size, GEOFON's (stamp, size) or None, the Survey's versions
    [(stamp, size, reviewed)]), sizes in tenths; a dash where nothing was kept or published. Pure."""
    got = []
    for ln in raw.decode("ascii").splitlines():
        t, m, geo, own = ln.split()
        versions = [] if own == "-" else [(int(v.split(":")[0]), tenths(v.split(":")[1][:-1]), v[-1] == "r")
                                          for v in own.split(",")]
        got.append((int(t), tenths(m), None if geo == "-" else (int(geo.split(":")[0]), tenths(geo.split(":")[1])),
                    versions))
    assert got == sorted(got, key=lambda q: q[0]), "the shocks out of order"
    return got


def tenths(text):
    """A size as the catalogues print it, in tenths. Pure."""
    whole, _dot, part = text.partition(".")
    assert re.fullmatch(r"\d", whole) and re.fullmatch(r"\d", part or "0"), "a size %r" % text
    return 10 * int(whole) + int(part or 0)


def public(q, u):
    """What was public of a shock at second u: (its size in force, the biggest reviewed size so far, whether GEOFON
    alone gave it); None where nothing was. A shock kept without its versions is one of an earlier month. Pure."""
    t, last, geo, versions = q
    if geo is None and not versions:
        return (last, last, False) if t < u else None
    seen = [v for v in versions if v[0] + SURVEY_LAG <= u]
    if seen:
        return seen[-1][1], max((v[1] for v in seen if v[2]), default=0), False
    return (geo[1], 0, True) if geo and geo[0] + GEOFON_LAG <= u else None


def expected(history, a, b):
    """The shocks of 5.0 and over to come in [a, b), given [(second, tenths)] of those before it. Pure."""
    n = MU * (b - a) / DAY
    for t, m in history:
        if a - WINDOW_S < t <= a and m >= 50:
            n += K * 10 ** (A * (m - 50) / 10) * (((a - t) / DAY + C) ** -P1 - ((b - t) / DAY + C) ** -P1) / P1
    return n


def chance(m, n):
    """The chance of a shock of m tenths or more where n of 5.0 and over are expected, in millionths. Pure."""
    kappa, gamma = CHANCE[m]
    return round(MICRO * (1 - math.exp(-math.exp(kappa) * max(n, 1e-9) ** gamma)))


class Odds:
    """One date's odds: from what was public at a second, and from what had come by it."""

    def __init__(self, shocks, day):
        self.a = calendar.timegm(day.timetuple())
        self.b = self.a + DAY
        lo = bisect.bisect_left(shocks, (self.a - WINDOW_S - DAY,))
        self.shocks = shocks[lo:bisect.bisect_left(shocks, (self.b,))]
        self.memo, self.past = {}, {}

    def known(self, u):
        """(the biggest reviewed size of the date, the sizes GEOFON alone gave, the shocks expected) at second u."""
        if u not in self.memo:
            top, alone, history = 0, [], []
            for q in self.shocks:
                if q[0] > u:
                    break
                p = public(q, u)
                if p is not None:
                    history.append((q[0], p[0]))
                    if q[0] >= self.a:
                        top = max(top, p[1])
                        if p[2]:
                            alone.append(p[0])
            start = min(max(u - BLIND_S, self.a), self.b - 1)
            self.memo[u] = top, alone, expected(history, start, self.b)
        return self.memo[u]

    def yes(self, m, u):
        """The odds of `m tenths or more` at second u in millionths, and whether the strike is held: a shock near it
        or over it is known by GEOFON's record alone."""
        top, alone, n = self.known(u)
        return (MICRO, False) if top >= m else (chance(m, n), any(x >= m - NEAR for x in alone))

    def came(self, m, u):
        """The same odds once every shock that had come by u is counted, known or not, at its size by the cutoff."""
        if u not in self.past:
            top, history = 0, []
            for q in self.shocks:
                if q[0] > u:
                    break
                by = [v for v in q[3] if v[0] <= self.b + CUTOFF_S]
                history.append((q[0], by[-1][1] if by else q[2][1] if q[2] else 0 if q[3] else q[1]))
                if q[0] >= self.a:
                    top = max([top] + [v[1] for v in by if v[2]])
            self.past[u] = top, expected(history, max(u, self.a), self.b)
        top, n = self.past[u]
        return MICRO if top >= m else chance(m, n)


# ---- the markets and their trades ------------------------------------------------------------------------------------


def listing_url(old, cursor):
    q = [("series_ticker", SERIES), ("limit", 1000)] + ([("cursor", cursor)] if cursor else [])
    return KALSHI + ("/historical" if old else "") + "/markets?" + urllib.parse.urlencode(q)


def trades_url(old, ticker, cursor):
    q = [("ticker", ticker), ("limit", 1000)] + ([("cursor", cursor)] if cursor else [])
    return KALSHI + ("/historical/trades?" if old else "/markets/trades?") + urllib.parse.urlencode(q)


def pages(src, url_of, key):
    """Every row of a listing, page by page on its cursor."""
    rows, cursor = [], None
    while True:
        doc = src.json(url_of(cursor))
        assert isinstance(doc.get(key), list), "a reply without %s" % key
        rows += doc[key]
        cursor = doc.get("cursor") or None
        if not cursor or not doc[key]:
            return rows


def stamp_us(text):
    """An instant of Kalshi's, in microseconds. Pure."""
    m = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,6}))?Z", text)
    assert m, "an instant %r" % text
    return calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S")) * MICRO + int((m.group(2) or "").ljust(6, "0"))


def market_of(m, days):
    """A listed market of the dates: ([ticker, date, tenths, contracts traded, opened, closed], its result), or the
    reason it is none. Pure."""
    got = TICKER.fullmatch(m["ticker"])
    if not got:
        return "ticker"
    day = date(2000 + int(got.group(3)), MONTHS.index(got.group(2)) + 1, int(got.group(1)))
    if day not in days:
        return "date"
    size = tenths(got.group(4))
    if size not in STRIKES or m.get("market_type") != "binary" or m.get("strike_type") != "greater_or_equal" or \
            Fr(str(m.get("floor_strike"))) * 10 != size:
        return "shape"
    if m.get("status") != "finalized" or m.get("result") not in ("yes", "no"):
        return "result"
    return [m["ticker"], day.isoformat(), size, str(m["volume_fp"]), stamp_us(m["open_time"]),
            stamp_us(m["close_time"])], m["result"]


def trade_of(x, ticker):
    """A trade: [instant in microseconds, id, the taker's side, contracts, the price of YES in millionths]; None of a
    block. Pure."""
    assert x.get("ticker") == ticker and x.get("taker_side") in ("yes", "no"), "a trade that is not %s's" % ticker
    yes, no, n = (Fr(str(x[k])) for k in ("yes_price_dollars", "no_price_dollars", "count_fp"))
    assert yes + no == 1 and 0 < yes < 1 and n > 0 and (yes * MICRO).denominator == 1, "a trade's price or count"
    return None if x.get("is_block_trade") else [stamp_us(x["created_time"]), x["trade_id"], x["taker_side"], str(n),
                                                 int(yes * MICRO)]


FILES = ("markets.jsonl", "answers.jsonl", "trades.jsonl")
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


def read_days(days, src, root):
    """Every settled market of the dates, from the venue's two listings; then each one's trades of its date, from the
    tape that holds them - the older before the venue's own cutoff, the newer after it, both where a market spans it.
    Writes FILES, a market a line: what it is, its result alone, its trades in time. Returns the counts."""
    os.makedirs(root, exist_ok=True)
    w = [Writer(root, name) for name in FILES]
    sums, why, t0 = collections.Counter(), collections.Counter(), time.monotonic()
    edge = stamp_us(src.json(KALSHI + "/historical/cutoff")["trades_created_ts"])
    found = {}
    for old in (True, False):
        for m in pages(src, lambda c, old=old: listing_url(old, c), "markets"):
            got = market_of(m, days)
            if isinstance(got, str):
                why[got] += 1
                continue
            was = found.setdefault(got[0][0], got)
            assert was[1] == got[1] and was[0][:3] == got[0][:3], "%s listed twice and not alike" % got[0][0]
    for (ticker, day, size, volume, opened, closed), result in (found[k] for k in sorted(
            found, key=lambda k: (found[k][0][1], found[k][0][2]))):
        rows = {}
        for old, asked in ((True, opened < edge), (False, closed >= edge)):
            if asked and Fr(volume) > 0:
                for x in pages(src, lambda c, old=old: trades_url(old, ticker, c), "trades"):
                    row = trade_of(x, ticker)
                    if row is None:
                        sums["blocks"] += 1
                        continue
                    assert rows.setdefault(row[1], row) == row, "a trade listed twice and not alike"
        a = calendar.timegm(date.fromisoformat(day).timetuple()) * MICRO
        inside = sorted(r for r in rows.values() if a <= r[0] < a + DAY * MICRO)
        w[0].line({"ticker": ticker, "day": day, "m": size, "volume": volume, "trades": len(rows), "inside": len(inside)})
        w[1].line({"ticker": ticker, "result": result})
        w[2].line({"ticker": ticker, "t": [[r[0], r[2], r[3], r[4]] for r in inside]})
        sums.update(markets=1, trades=len(rows), inside=len(inside), silent=not rows)
        if size == STRIKES[-1]:
            out("%s: read; %d markets, %d trades, %.0f s" % (day, sums["markets"], sums["trades"], time.monotonic() - t0))
    per = collections.Counter(found[k][0][1] for k in found)
    return dict(sums, dates=len(per), whole=sum(n == len(STRIKES) for n in per.values()), reasons=dict(sorted(why.items())),
                sha256={x: y.done() for x, y in zip(FILES, w)})


def jsonl(root, name):
    with open(os.path.join(root, name), "rb") as fh:
        for ln in fh:
            yield json.loads(ln)


# ---- the seller, the units and the reading ---------------------------------------------------------------------------


def orders_of(trades, side):
    """The takers' orders that bought a side: its trades of one instant, summed - [(instant, contracts, the best price of
    that side they paid)], in time. Pure."""
    got = {}
    for us, taker, n, yes in trades:
        if taker == side:
            p, was = yes if side == "yes" else MICRO - yes, got.get(us, (Fr(0), MICRO))
            got[us] = was[0] + Fr(n), min(was[1], p)
    return [(us, *got[us]) for us in sorted(got)]


def sold(m, trades, odds, side="yes", edge=EDGE, far=FAR, under=UNDER, size=SIZE, hours=(0, 24)):
    """What a seller sold of one side of a market to the takers who bought it: [contracts, price in millionths, the
    chance of that side, in millionths, once what had come by then is counted] an order, `size` contracts at most on the
    date. The offer stands a cent under the best price the order paid, where that is `edge` or more over the odds of
    what was public at its second and less than `far`, LEAST or more, and no shock near the strike is known by GEOFON
    alone. Pure."""
    left, got = size, []
    for us, n, paid in orders_of(trades, side):
        u = us // MICRO
        if not left or not hours[0] <= (u - odds.a) / 3600 < hours[1]:
            continue
        p, held = odds.yes(m, u)
        ask = paid - under
        if held or ask < LEAST or not edge <= ask - (p if side == "yes" else MICRO - p) < far:
            continue
        k = min(left, n)
        left -= k
        came = odds.came(m, u)
        got.append([k, ask, came if side == "yes" else MICRO - came])
    return got


def book_of(root, odds, sides=("yes",), strikes=STRIKES, **terms):
    """{date: [orders, contracts, dollars, dollars by the chance, dollars laid out]} of the seller over a run's files and
    its dates' odds, {date: Odds}: a contract sold keeps its price and pays a dollar where its side won."""
    answers = {r["ticker"]: r["result"] for r in jsonl(root, FILES[1])}
    book = {}
    for mk, tr in zip(jsonl(root, FILES[0]), jsonl(root, FILES[2])):
        assert mk["ticker"] == tr["ticker"] in answers, "the files differ"
        day = date.fromisoformat(mk["day"])
        if day not in odds or mk["m"] not in strikes:
            continue
        for side in sides:
            for k, ask, came in sold(mk["m"], tr["t"], odds[day], side, **terms):
                b = book.setdefault(day, [0, Fr(0), Fr(0), Fr(0), Fr(0)])
                b[0] += 1
                b[1] += k
                b[2] += k * (Fr(ask, MICRO) - (answers[mk["ticker"]] == side))
                b[3] += k * Fr(ask - came, MICRO)
                b[4] += k * (1 - Fr(ask, MICRO))
    return book


def units_of(book):
    """[(date, orders, contracts, dollars, by the chance, laid out)] of the dates that hold UNIT_LEAST contracts."""
    return [(d, *book[d]) for d in sorted(book) if book[d][1] >= UNIT_LEAST]


def t_of(xs, against=0.0):
    """The one-sample t of figures against a mean. Pure."""
    n, xs = len(xs), [float(x) for x in xs]
    mean = math.fsum(xs) / n
    var = math.fsum((x - mean) ** 2 for x in xs) / (n - 1)
    return (mean - against) / math.sqrt(var / n)


def reading_of(units):
    """(reading, its figures), section 1.4's: over the units' cents a contract - by the chance against 0 and against a
    cent, and the money less the chance's, its luck - OPEN, CLOSED or UNDECIDABLE."""
    n = len(units)
    if n < UNITS_MIN:
        return "UNDECIDABLE", {"n": n}
    money, by = [u[3] / u[2] for u in units], [u[4] / u[2] for u in units]
    luck = [x - y for x, y in zip(money, by)]
    f = {"n": n, "mean": float(sum(money) / n), "chance": float(sum(by) / n), "t": t_of(money), "t_chance": t_of(by),
         "t_cent": t_of(by, CENT), "t_luck": t_of(luck), "crit": CRIT[ALPHA_INV][n], "doubt": CRIT[DOUBT_INV][n]}
    if f["t_cent"] <= -f["crit"] or f["t_luck"] <= -f["crit"]:
        return "CLOSED", f
    ok = f["t_chance"] >= f["crit"] and f["mean"] > 0 and f["t_luck"] > -f["doubt"]
    return "OPEN" if ok else "UNDECIDABLE", f


DECISIONS = {"OPEN": "EQ1'S TZ, A LIVE UNIT AT THE LEAST SIZE", "CLOSED": "THE ROUTE CLOSES",
             "UNDECIDABLE": "THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK"}
BARRED = (("three cents over the odds or more", {"edge": 30000}), ("eight or more", {"edge": 80000}),
          ("twelve at most", {"far": 120000}), ("no bound above", {"far": MICRO}), ("twenty or more", {
              "edge": FAR, "far": MICRO}), ("two cents under the price paid", {"under": 20000}), ("at the price paid", {"under": 0}),
          ("30 contracts a strike", {"size": Fr(30)}), ("100 contracts a strike", {"size": Fr(100)}),
          ("from 00:00 to 08:00", {"hours": (0, 8)}), ("from 08:00 to 16:00", {"hours": (8, 16)}),
          ("from 16:00", {"hours": (16, 24)}), ("the sellers of NO", {"sides": ("no",)}))


def line_of(book, dates_n):
    """A book said in one line: its orders, contracts, money, and its units' figures."""
    units = units_of(book)
    if not book:
        return "nothing sold"
    n, k, y, c, laid = (sum((b[i] for b in book.values()), Fr(0)) for i in range(5))
    tail = "" if len(units) < 2 else "; a contract by dates %+.4f, t %.4f; by the chance %+.4f, t %.4f" % (
        float(sum(u[3] / u[2] for u in units) / len(units)), t_of([u[3] / u[2] for u in units]),
        float(sum(u[4] / u[2] for u in units) / len(units)), t_of([u[4] / u[2] for u in units]))
    return "%d orders, %s contracts, %s USD, %s by the chance, %s laid out a date; %d units%s" % (
        n, dec(k, 2), dec(y, 4), dec(c, 4), dec(laid / dates_n, 2), len(units), tail)


def score_doc(root, days, shocks):
    """The reading's document, and the lines that say it."""
    odds = {d: Odds(shocks, d) for d in days}
    book = book_of(root, odds)
    units = units_of(book)
    reading, f = reading_of(units)
    say = ["UNIT %d %s: %d orders, %s contracts, %s USD, %s by the chance, %s laid out" % (
        i, u[0], u[1], dec(u[2], 2), dec(u[3], 4), dec(u[4], 4), dec(u[5], 2)) for i, u in enumerate(units, 1)]
    say.append("RULE %s" % line_of(book, len(days)))
    half = len(days) // 2
    for name, part in (("the first %d dates" % half, days[:half]), ("the last %d" % (len(days) - half), days[half:])):
        say.append("BARRED %s: %s" % (name, line_of({d: b for d, b in book.items() if d in part}, len(part))))
    for m in STRIKES:
        say.append("BARRED %.1f or more: %s" % (m / 10, line_of(book_of(root, odds, strikes=(m,)), len(days))))
    for name, terms in BARRED:
        say.append("BARRED %s: %s" % (name, line_of(book_of(root, odds, **terms), len(days))))
    say.append("over %d units: %s" % (f["n"], ", ".join("%s %.6f" % (k, f[k]) for k in (
        "mean", "t", "chance", "t_chance", "t_cent", "t_luck", "crit", "doubt") if k in f)))
    say.append("READING %s; %s" % (reading, DECISIONS[reading]))
    return {"reading": reading, "decision": DECISIONS[reading], "figures": f, "say": say, "units": [
        [u[0].isoformat(), u[1]] + [k0.fr_text(x) for x in u[2:]] for u in units]}, say


# ---- modes -----------------------------------------------------------------------------------------------------------


def the_shocks():
    return shocks_of(frozen(*SHOCKS)[0])


def mode_probe():
    """G-PROBE: the cutoff, both listings' first page, and one market's trades from each tape, of dates read already;
    counts alone are printed."""
    k0.floor_check()
    net = k0.Net()
    edge = k0.jloads(net.get(KALSHI + "/historical/cutoff"))["trades_created_ts"]
    lists = [k0.jloads(net.get(listing_url(old, None)))["markets"] for old in (True, False)]
    mine = [sum(not isinstance(market_of(m, UNREAD + REHEARSAL), str) for m in x) for x in lists]
    new = [m for m in lists[1] if not isinstance(market_of(m, REHEARSAL[-3:]), str)]
    assert mine[0] and mine[1] and new, "BLOCKED: G-PROBE: the listings"
    n = [len(k0.jloads(net.get(trades_url(old, new[0]["ticker"], None)))["trades"]) for old in (False, True)]
    out("PROBE cutoff %s; the older listing %d markets, %d of the dates; the newer %d, %d; one market of %s: %d trades on "
        "the newer tape, %d on the older" % (edge, len(lists[0]), mine[0], len(lists[1]), mine[1], new[0]["ticker"][:23],
                                             n[0], n[1]))
    assert n[0], "BLOCKED: G-PROBE: no trade"
    st = k0.load_state()
    st["probe"] = edge
    k0.save_state(st)
    out("G-PROBE PASS: both listings and both tapes answer")


# the seller of the twenty-five dates read already, by the Architect's other implementation: date, orders, contracts,
# dollars, dollars by the chance
EXPECTED = """
2026-11-27 17 82.07 36.4045 6.2015
2026-11-28 14 90.00 -41.5548 6.6231
2026-11-29 14 77.09 24.5201 5.7250
2026-11-30 14 93.87 -59.0915 1.8917
2026-12-01 21 97.25 38.0659 7.0104
2026-12-02 20 95.85 21.8873 5.8757
2026-12-03 15 55.72 15.5133 4.3894
2026-12-04 14 74.36 -35.3442 1.9738
2026-12-05 18 77.70 -6.9728 4.1488
2026-12-06 16 86.92 10.2081 5.9661
2026-12-07 18 86.20 38.5726 5.3366
2026-12-08 15 90.00 19.3713 6.8342
2026-12-09 23 90.00 -3.5662 5.4055
2026-12-10 17 80.00 36.4009 5.9534
2026-12-11 16 70.00 26.8502 6.0380
2026-12-12 20 78.61 13.2297 6.2471
2026-12-13 13 71.66 3.9923 4.8923
2026-12-14 16 43.71 0.8686 2.9258
2026-12-15 15 53.92 23.9261 3.6170
2026-12-16 8 57.28 13.1538 2.6138
2026-12-17 15 51.21 23.4566 3.9600
2026-12-18 17 54.06 -30.9259 2.2603
2026-12-19 13 60.00 -7.1197 -0.1565
2026-12-20 17 53.93 0.8977 -4.5348
2026-12-21 11 69.10 14.1348 1.9365
"""
REH_EQUAL = 23                           # of 25 dates equal at least


def compare(book, expected):
    """(dates equal, lines): each date's orders, contracts and money against the Architect's."""
    equal, lines = 0, []
    for day, n, k, y, c in (ln.split() for ln in expected.strip().splitlines()):
        b = book.get(date.fromisoformat(day), [0, Fr(0), Fr(0), Fr(0)])
        same = b[0] == int(n) and all(abs(x - Fr(z)) <= Fr(1, 200) for x, z in zip(b[1:4], (k, y, c)))
        equal += same
        lines.append("REHEARSAL %s: %d orders, %s contracts, %s USD, %s by the chance; the Architect's %s, %s, %s, %s: %s" % (
            day, b[0], dec(b[1], 2), dec(b[2], 4), dec(b[3], 4), n, k, y, c, "equal" if same else "DIFFERENT"))
    return equal, lines


def mode_rehearse():
    """G-REHEARSAL: the twenty-five dates, read already, through every step of `read`; the seller's day against the
    Architect's other implementation's."""
    k0.floor_check()
    st = k0.load_state()
    assert st.get("probe"), "BLOCKED: no G-PROBE PASS recorded"
    os.makedirs(REH, exist_ok=True)
    src = k0.Source(k0.Sink(os.path.join(REH, RAW)), k0.Net())
    got = read_days(REHEARSAL, src, REH)
    out("rehearsal: %s; %d requests, %d replayed" % (json.dumps(got, sort_keys=True), src.i, src.kept))
    shocks = the_shocks()
    book = book_of(REH, {d: Odds(shocks, d) for d in REHEARSAL})
    equal, lines = compare(book, EXPECTED)
    for ln in lines + ["REHEARSAL RULE %s" % line_of(book, len(REHEARSAL))]:
        out(ln)
    ok = got["dates"] == len(REHEARSAL) and equal >= REH_EQUAL
    out("G-REHEARSAL %s: %d of %d dates, %d equal" % ("PASS" if ok else "FAIL", got["dates"], len(REHEARSAL), equal))
    assert ok, "BLOCKED: G-REHEARSAL"
    st["rehearse"] = {"at": k0.utc(time.time()), "equal": equal}
    k0.save_state(st)


def mode_read():
    """G-READ: the 86 dates, every reply kept before it is used; a run ended early is run again and goes on."""
    k0.floor_check()
    st = k0.load_state()
    assert "rehearse" in st, "BLOCKED: no G-REHEARSAL PASS recorded"
    os.makedirs(RUN, exist_ok=True)
    net = k0.Net()
    src = k0.Source(k0.Sink(os.path.join(RUN, RAW)), net)
    got = read_days(UNREAD, src, RUN)
    out("read: %s" % json.dumps(got, sort_keys=True))
    out("requests %s, retries %s; %d replies replayed" % (dict(net.count), dict(net.retries), src.kept))
    ok = got["dates"] == len(UNREAD) and got["whole"] >= len(UNREAD) - 4 and got["silent"] <= got["markets"] // 50
    out("G-READ %s: %d of %d dates, %d of them with all ten strikes; %d markets, %d without a trade; %d trades, %d in "
        "their date" % ("PASS" if ok else "FAIL", got["dates"], len(UNREAD), got["whole"], got["markets"], got["silent"],
                        got["trades"], got["inside"]))
    assert ok, "BLOCKED: G-READ"
    st["read"] = dict(got, at=k0.utc(time.time()))
    k0.save_state(st)


def mode_reread():
    """DETERMINISM: the three files again from the kept replies alone."""
    st = k0.load_state()
    got = read_days(UNREAD, k0.Source(k0.Sink(os.path.join(RUN, RAW))), REREAD)
    same = sum(got["sha256"][x] == st["read"]["sha256"][x] == k0.sha256_file(os.path.join(RUN, x)) for x in FILES)
    assert same == len(FILES), "DETERMINISM FAIL: %d of %d" % (same, len(FILES))
    st["reread"] = k0.utc(time.time())
    k0.save_state(st)
    out("DETERMINISM PASS: %d of %d files from the kept replies, byte for byte" % (same, len(FILES)))


def answer_gate(st):
    """No result of the 86 dates is set beside a price before their files are on disk under their recorded SHA-256, the
    rehearsal and the second reading have passed, and this file's commit is on origin."""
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
    doc, say = score_doc(RUN, UNREAD, the_shocks())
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
            asset = "tz83-%s%s%s" % (tail, name, "" if name.endswith((".gz", ".json")) else ".gz")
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
        "TZ-83: EQ0's gate - Kalshi's daily markets of the biggest earthquake dated 2026-09-02 to 2026-11-26, their "
        "results, the trades of their dates, the score, every reply they rest on, and the same of the rehearsal, "
        "2026-11-27 to 2026-12-21. Instrument research/%s at %s; the shocks, research/%s. A reply is one gzip member of "
        "one JSON line: url, bytes, sha256, body.\n" % (PYFILE, head, SHOCKS[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": k0.sha256_file(k0.RELEASE_SET), "commit": head}
    k0.save_state(st)
    out("PACK: %d assets, %d bytes" % (len(assets), doc["bytes_total"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------

ST_ROOT = WORK + "/selftest"
ST_DAYS = (date(2026, 9, 2), date(2026, 9, 3))
ST_A = 1788307200                        # 2026-09-02 00:00:00 UTC
ST_SHOCKS = b"""1788220000 6.0 - -
1788310800 5.3 1788311000:5.6 1788311700:5.5r,1788320000:5.3r
1788340000 6.1 1788340300:6.2 1788341000:5.9a,1788342000:6.1r
1788360000 5.1 1788360200:5.4 -
1788400000 5.7 - 1788400900:5.7r
"""


def st_market(tag, size, result, volume="50.00", **over):
    day = date(2000 + int(tag[5:]), MONTHS.index(tag[2:5]) + 1, int(tag[:2]))
    return dict({"ticker": "%s-%s-%s" % (SERIES, tag, size), "market_type": "binary", "strike_type": "greater_or_equal",
                 "floor_strike": float(size), "status": "finalized", "result": result, "volume_fp": volume,
                 "open_time": (day - timedelta(1)).isoformat() + "T20:00:00Z",
                 "close_time": day.isoformat() + "T23:59:59Z"}, **over)


def st_trade(ticker, i, u, side, yes, n="4.00", block=False):
    return {"ticker": ticker, "trade_id": "t%d" % i, "taker_side": side, "count_fp": n, "is_block_trade": block,
            "yes_price_dollars": "%.4f" % yes, "no_price_dollars": "%.4f" % (1 - yes),
            "created_time": time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(u)) + ".250000Z"}


class StNet:
    """The self-test's venue: two rows a page, the older markets and trades on their own tapes, a trade of the cutoff's
    second on both."""

    def __init__(self, markets, trades, edge):
        self.markets, self.trades, self.edge, self.asked = markets, trades, edge, []

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        q, old = {k: v[0] for k, v in urllib.parse.parse_qs(parts.query).items()}, "/historical/" in parts.path
        if parts.path.endswith("/cutoff"):
            return json.dumps({"trades_created_ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.edge))}).encode()
        if parts.path.endswith("/markets"):
            key, rows = "markets", [m for i, m in enumerate(self.markets) if (i % 3 != 2 if old else i % 3 != 0)]
        else:
            key, rows = "trades", [x for x in self.trades if x["ticker"] == q["ticker"] and (
                stamp_us(x["created_time"]) <= self.edge * MICRO + 250000 if old else
                stamp_us(x["created_time"]) >= self.edge * MICRO)]
        at = int(q.get("cursor") or 0)
        return json.dumps({key: rows[at:at + 2], "cursor": str(at + 2) if at + 2 < len(rows) else ""},
                          default=float).encode()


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
    ok("BLOCKED" in says(frozen, SHOCKS[0], "0" * 64) and (k0.NUMBER, k0.WORK, k0.TAG) == ("TZ-83-", WORK, TAG),
       "a committed file at another hash refused; TZ-56a's instrument is this TZ's")
    ok((len(UNREAD), len(REHEARSAL)) == (86, 25) and not set(UNREAD) & set(REHEARSAL) and
       UNREAD[-1] + timedelta(1) == REHEARSAL[0] and (str(UNREAD[0]), str(REHEARSAL[-1])) == ("2026-09-02", "2026-12-21"),
       "the dates no one has read, then those read already")
    ok(all(0 <= CRIT[a][k] - v < 2e-9 for a, k, v in ((400, 30, 3.0380467448491750), (400, 46, 2.9520791273444186), (
        400, 55, 2.9269649641151638))) and all(abs(CRIT[20][k] - v) < 6e-7 for k, v in (
            (30, 1.699127), (41, 1.683851), (61, 1.670649))) and all(
                [c[k] for k in sorted(c)] == sorted(c.values(), reverse=True) and sorted(c) == list(range(20, 87))
                for c in CRIT.values()), "the critical values, three of them TZ-75's, three a textbook's")
    # what is public of a shock, and when
    q = shocks_of(ST_SHOCKS)
    ok(q[0] == (1788220000, 60, None, []) and q[1] == (1788310800, 53, (1788311000, 56), [
        (1788311700, 55, True), (1788320000, 53, True)]) and "out of order" in says(shocks_of, b"2 5.0 - -\n1 5.0 - -\n") and
       "a size" in says(tenths, "55.1") and tenths("7.0") == 70, "the frozen file's shocks")
    ok([public(q[1], u) for u in (1788311089, 1788311090, 1788311759, 1788311760, 1788320060)] == [
        None, (56, 0, True), (56, 0, True), (55, 55, False), (53, 55, False)],
       "GEOFON's record ninety seconds on, the Survey's sixty, its biggest reviewed size kept")
    ok([public(q[2], u) for u in (1788341060, 1788342060)] == [(59, 0, False), (61, 61, False)] and
       public(q[0], 1788220000) is None and public(q[0], 1788220001) == (60, 60, False) and
       public(q[3], 1788360000 + 9 * DAY) == (54, 0, True), "an automatic size settles nothing; a shock the Survey never listed")
    # the odds
    a, b = ST_A + 3600, ST_A + DAY
    quad = sum(K * 10 ** A * ((t + 0.5) / 1000 + C) ** -(1 + P1) / 1000 for t in range(500, 1400))
    ok(abs(expected([], a, b) - MU * 23 / 24) < 1e-12 and
       abs(expected([(ST_A, 60)], ST_A + DAY // 2, ST_A + 7 * DAY // 5) - MU * 0.9 - quad) < 1e-6 and
       expected([(a - WINDOW_S, 60), (a + 1, 70), (a, 49)], a, b) == expected([], a, b),
       "the shocks expected, by another arithmetic; none after its window, none to come, none under 5.0")
    ok([chance(m, 2.0) for m in (52, 60, 70)] == [round(1e6 * (1 - math.exp(-math.exp(x) * 2.0 ** y))) for x, y in (
        CHANCE[52], CHANCE[60], CHANCE[70])] and chance(52, 3.0) > chance(52, 2.0) > chance(54, 2.0) and
       sorted(CHANCE) == list(STRIKES), "a chance by its constants, higher for more shocks and a lower strike")
    o = Odds(q, ST_DAYS[0])
    ok(o.shocks == q[:4] and o.a == ST_A, "a date's shocks: sixty-one days back and to its end")
    before, after = o.yes(60, 1788310000), o.yes(60, 1788311090)
    ok(before == (chance(60, expected([(1788220000, 60)], 1788310000 - BLIND_S, b)), False) and after == (chance(
        60, expected([(1788220000, 60), (1788310800, 56)], 1788311090 - BLIND_S, b)), True) and
       o.yes(62, 1788311090)[1] is False and o.yes(60, 1788311760)[1] is False,
       "the odds of what is public, the last six minutes to come; held while GEOFON alone knows of 5.6")
    ok([o.yes(m, u)[0] == MICRO for m, u in ((54, 1788311759), (54, 1788311760), (54, 1788330000), (56, 1788311760), (
        60, 1788342059), (60, 1788342060), (62, 1788350000))] == [False, True, True, False, False, True, False],
       "certain once a reviewed size reaches the strike, and never less after")
    ok([o.came(m, u) == MICRO for m, u in ((54, 1788310799), (54, 1788310800), (60, 1788340000), (62, 1788340000), (
        52, 1788306000))] == [False, True, True, False, False] and
       o.came(62, 1788360100) == chance(62, expected([(1788220000, 60), (1788310800, 53), (1788340000, 61), (
           1788360000, 54)], 1788360100, b)), "what had come, known or not, at its size by the cutoff")
    late = shocks_of(b"1788310800 6.0 - 1788310900:5.5r,1788500000:6.0r\n1788310900 6.0 - 1788500000:6.0r\n")
    ok([Odds(late, ST_DAYS[0]).came(m, 1788320000) == MICRO for m in (54, 56, 60)] == [True, False, False],
       "a size or a shock published after the cutoff settles nothing")
    # the listing and the tapes
    m = st_market("02SEP26", "5.4", "yes")
    ok(market_of(m, ST_DAYS) == ([m["ticker"], "2026-09-02", 54, "50.00", (ST_A - 4 * 3600) * MICRO, (b - 1) * MICRO], "yes"),
       "a market, and its result apart")
    ok([market_of(x, ST_DAYS) for x in (dict(m, ticker="KXBIGGESTQUAKE-25-8.0"), st_market("04SEP26", "5.4", "no"), dict(
        m, ticker=m["ticker"][:-3] + "5.5", floor_strike=5.5), dict(m, floor_strike=5.6), dict(m, strike_type="between"), dict(
            m, status="closed"), dict(m, result=""))] == ["ticker", "date", "shape", "shape", "shape", "result", "result"],
       "what is no market of the dates")
    x = st_trade(m["ticker"], 1, ST_A, "yes", 0.37)
    ok(trade_of(x, m["ticker"]) == [ST_A * MICRO + 250000, "t1", "yes", "4", 370000] and
       trade_of(dict(x, is_block_trade=True), m["ticker"]) is None and "not" in says(trade_of, x, "other") and
       "price" in says(trade_of, dict(x, no_price_dollars="0.6200"), m["ticker"]) and
       stamp_us("1970-01-01T00:00:01Z") == MICRO and "an instant" in says(stamp_us, "1970-01-01T00:00:01+00:00"),
       "a trade, a block, and what is refused")
    marks = [st_market(tag, "%d.%d" % divmod(s, 10), "yes" if s <= top else "no") for tag, top in (
        ("02SEP26", 60), ("03SEP26", 56)) for s in STRIKES if (tag, s) != ("03SEP26", 70)]
    marks += [st_market("04SEP26", "5.4", "no"), st_market("02SEP26", "5.4", "yes")]
    tick = [k["ticker"] for k in marks]
    u0 = 1788310000
    said = [(0, u0, "yes", 0.80, "4.00"), (0, ST_A - 5, "yes", 0.99, "4.00"), (4, u0, "yes", 0.32, "4.00"),
            (4, u0 + 1, "yes", 0.32, "9.00"), (4, u0 + 2, "yes", 0.32, "9.00"), (4, u0 + 3, "no", 0.32, "9.00"),
            (4, 1788311100, "yes", 0.90, "9.00"), (5, 1788342100, "yes", 0.20, "2.50"), (14, 1788394000, "yes", 0.35, "5.00")]
    trades = [st_trade(tick[i], k, u, side, yes, z) for k, (i, u, side, yes, z) in enumerate(said)]
    trades.append(st_trade(tick[4], 99, u0, "yes", 0.60, "4.00", block=True))
    net = StNet(marks, trades, u0 + 2)
    src = k0.Source(k0.Sink(ST_ROOT + "/raw"), net)
    first = read_days(ST_DAYS, src, ST_ROOT + "/one")
    again = read_days(ST_DAYS, k0.Source(k0.Sink(ST_ROOT + "/raw")), ST_ROOT + "/two")
    ok(first == again and len(net.asked) == src.live and [first[k] for k in ("markets", "dates", "whole", "trades", "inside",
                                                                            "blocks", "silent")] == [19, 2, 1, 9, 8, 1, 15] and
       first["reasons"] == {"date": 2}, "read from both listings and both tapes, and again from the kept replies")
    ok(sum("/historical/trades" in u for u in net.asked) >= 10 and not any(
        "/historical/trades" in u and "03SEP26" in u for u in net.asked) and
       [len(r["t"]) for r in jsonl(ST_ROOT + "/one", FILES[2])][:6] == [1, 0, 0, 0, 5, 1],
       "each market asked of the tapes that hold it, a trade of both kept once, none of another date")
    # the seller
    o = Odds(q, ST_DAYS[0])
    p60, _held = o.yes(60, u0)

    def deal(over, z="4", u=u0, side="yes"):
        return [u * MICRO, side, z, p60 + EDGE + UNDER + over]
    ok([len(sold(60, [deal(x)], o)) for x in (0, -1, FAR - EDGE - 1, FAR - EDGE)] == [1, 0, 1, 0],
       "five cents over the odds and under twenty, to the millionth")
    ok(sold(60, [deal(9000, "4"), deal(9500, "9", u0 + 1), deal(9500, "9", u0 + 2)], o) == [
        [Fr(4), p60 + EDGE + 9000, o.came(60, u0)], [Fr(6), p60 + EDGE + 9500, o.came(60, u0 + 1)]],
       "ten contracts of a strike, a cent under the price paid")
    ok(orders_of([[5, "yes", "2", 400000], [5, "yes", "3", 380000], [5, "no", "7", 300000], [4, "yes", "1", 500000], [
        5, "no", "1", 350000]], "yes") == [(4, Fr(1), 500000), (5, Fr(5), 380000)] and orders_of([[
            5, "no", "7", 300000], [5, "no", "1", 350000]], "no") == [(5, Fr(8), 650000)],
       "an order that swept two prices met at the better, either side's")
    known, unsure = (o.yes(60, u)[0] + EDGE + UNDER for u in (1788311800, 1788311100))
    ok(not sold(60, [[1788311100 * MICRO, "yes", "4", unsure], deal(0, side="no")], o) and
       sold(60, [[1788311800 * MICRO, "yes", "4", known]], o) and
       not sold(70, [[u0 * MICRO, "yes", "4", 59999]], o, edge=-MICRO) and
       len(sold(70, [[u0 * MICRO, "yes", "4", 60000]], o, edge=-MICRO)) == 1,
       "nothing while a shock is known by GEOFON alone, to a buyer of NO, or under five cents")
    ok([len(sold(60, [deal(0)], o, hours=x)) for x in ((0, 1), (1, 24))] == [1, 0] and
       len(sold(60, [deal(-1)], o, under=UNDER - 1)) == 1 and
       sold(52, [[u0 * MICRO, "no", "3", 300000]], o, side="no", far=MICRO) == [
           [Fr(3), 690000, MICRO - o.came(52, u0)]], "the barred terms, and a seller of NO")
    book = book_of(ST_ROOT + "/one", {d: Odds(q, d) for d in ST_DAYS})
    by = Fr(4 * (310000 - o.came(60, u0)) + 6 * (310000 - o.came(60, u0 + 1)) + Fr(5, 2) * (
        190000 - o.came(62, 1788342100)), MICRO)
    ok(790000 - o.yes(52, u0)[0] < EDGE and sorted(book) == list(ST_DAYS) and book[ST_DAYS[0]] == [
        3, Fr("12.5"), Fr("-6.90") + Fr("0.475"), by, Fr("6.90") + Fr("2.025")],
       "a date's book: ten sold at 0.31 and lost, two and a half at 0.19 and kept")
    ok([u[0] for u in units_of(book)] == [ST_DAYS[0]] and book[ST_DAYS[1]][1] == 5, "a unit holds ten contracts")
    # the reading
    ok(abs(t_of([1, 2, 3, 4]) - 2.5 / math.sqrt(5 / 12)) < 1e-12 and abs(t_of([1, 2, 3, 4], 2.0) - 0.5 / math.sqrt(
        5 / 12)) < 1e-12, "a t by hand")

    def made(money, wave, by, wave2=0.01, days_n=40):
        return [(None, 3, Fr(10), Fr(10 * round(MICRO * (money + (-1) ** i * wave)), MICRO), Fr(10 * round(
            MICRO * (by + (-1) ** (i // 2) * wave2)), MICRO), Fr(5)) for i in range(days_n)]
    ok([reading_of(x)[0] for x in (made(0.05, 0.3, 0.05), made(-0.01, 0.3, 0.05), made(0.05, 0.3, 0.02, 0.1), made(
        0.05, 0.3, -0.02), made(-0.2, 0.3, 0.05), made(0.001, 0.12, 0.05), made(0.05, 0.3, 0.05, days_n=19))] == [
            "OPEN", "UNDECIDABLE", "UNDECIDABLE", "CLOSED", "CLOSED", "UNDECIDABLE", "UNDECIDABLE"],
       "open; money lost; the chance's mean undecided; under a cent; the odds refuted; doubted; too few units")
    f = reading_of(made(0.05, 0.3, 0.05))[1]
    ok(f["crit"] == CRIT[400][40] and f["doubt"] == CRIT[20][40] and abs(f["mean"] - 0.05) < 1e-9 and sorted(DECISIONS) == [
        "CLOSED", "OPEN", "UNDECIDABLE"], "its figures and its decisions")
    doc, say = score_doc(ST_ROOT + "/one", ST_DAYS, q)
    ok(doc["reading"] == "UNDECIDABLE" and len(doc["units"]) == 1 and say[0].startswith(
        "UNIT 1 2026-09-02: 3 orders, 12.50 contracts, -6.4250 USD") and say[1].startswith("RULE 4 orders, 17.50") and
       sum(s.startswith("BARRED") for s in say) == 2 + len(STRIKES) + len(BARRED) and
       say[-1] == "READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK", "the score's lines")
    text = "2026-09-02 3 12.50 -6.4250 %.4f\n2026-09-03 1 5.00 0.0000 0.0000" % book[ST_DAYS[0]][3]
    ok(compare(book, text)[0] == 1 and "DIFFERENT" in compare(book, text)[1][1], "a date equal and a date not")
    # what the hook and the gate let through
    asked = (("read", KALSHI), ("probe", KALSHI), ("rehearse", KALSHI), ("score", KALSHI), ("reread", KALSHI),
             ("read", "https://gamma-api.polymarket.com"), ("verify", KALSHI))
    ok([k0.policy(mode, "urllib.Request", (url,)) is None for mode, url in asked] == [True] * 3 + [False] * 4,
       "a request's host and mode")
    ok(k0.policy("read", "open", (WORK + "/run/x", "w", 0)) is None and k0.policy("read", "open", ("/root/x", "w", 0)) and
       k0.policy("read", "open", ("/var/lib/wx1-paper/state.json", "r", 0)),
       "no write outside the work tree, no read of the paper run's record")
    ok("a PASS before the score" in says(answer_gate, {"rehearse": 1, "read": {"sha256": {}}}),
       "no reading before its passes")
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

## Appendix B — `research/tz83-shocks.txt`, the shocks, byte for byte

A line a shock, in time: its second; its last size on the Survey's catalogue; GEOFON's first record, `stamp:size`; every
size the Survey itself showed, `stamp:size`, `r` where reviewed and `a` where automatic. A dash where nothing was kept — a
shock before 2026-08-31 — or published.

```text file=research/tz83-shocks.txt
1782902563 5.6 - -
1782907709 6.0 - -
1782928622 5.5 - -
1782940420 5.6 - -
1782958677 5.0 - -
1782961065 5.2 - -
1782969240 5.2 - -
1782969797 5.4 - -
1782990381 5.3 - -
1783043089 5.0 - -
1783045887 6.2 - -
1783051488 6.1 - -
1783066969 5.9 - -
1783110138 5.3 - -
1783131682 5.0 - -
1783134573 5.0 - -
1783155349 5.1 - -
1783168463 5.0 - -
1783168946 5.0 - -
1783174342 5.2 - -
1783237025 5.0 - -
1783261345 5.7 - -
1783265413 5.0 - -
1783266813 5.0 - -
1783325470 5.9 - -
1783327298 5.2 - -
1783349018 5.1 - -
1783354552 5.0 - -
1783387605 5.7 - -
1783400443 5.0 - -
1783403740 5.3 - -
1783408589 5.4 - -
1783413055 5.0 - -
1783447890 5.2 - -
1783453492 5.3 - -
1783462349 5.0 - -
1783476528 5.0 - -
1783504222 5.8 - -
1783509784 5.0 - -
1783510970 5.4 - -
1783511139 5.0 - -
1783513140 5.3 - -
1783515670 5.3 - -
1783537630 5.5 - -
1783554254 5.0 - -
1783601936 5.0 - -
1783708004 5.0 - -
1783739699 5.0 - -
1783752749 5.4 - -
1783756707 5.1 - -
1783765602 6.4 - -
1783767073 5.4 - -
1783783998 5.1 - -
1783792170 5.2 - -
1783841363 5.6 - -
1783854583 5.0 - -
1783862426 5.1 - -
1783863993 5.4 - -
1783904042 5.4 - -
1783925131 5.0 - -
1783932807 6.4 - -
1783953949 6.3 - -
1783960289 5.1 - -
1783964672 5.0 - -
1783976616 5.0 - -
1783991998 5.0 - -
1784012693 5.2 - -
1784015048 5.1 - -
1784017266 5.4 - -
1784031138 5.2 - -
1784034907 5.2 - -
1784044179 6.2 - -
1784055067 5.4 - -
1784069411 5.5 - -
1784075728 5.1 - -
1784077760 5.1 - -
1784083338 5.0 - -
1784083725 5.0 - -
1784127097 5.5 - -
1784156230 5.8 - -
1784188150 5.3 - -
1784193293 5.9 - -
1784201841 5.2 - -
1784231094 5.0 - -
1784231731 5.0 - -
1784233311 5.3 - -
1784236593 5.0 - -
1784238583 5.3 - -
1784238838 5.0 - -
1784289675 5.3 - -
1784294220 5.0 - -
1784294862 5.1 - -
1784299719 7.3 - -
1784300104 5.1 - -
1784300152 5.0 - -
1784300198 5.0 - -
1784301295 5.3 - -
1784301586 5.1 - -
1784301606 6.4 - -
1784302004 5.0 - -
1784302238 5.0 - -
1784303833 5.1 - -
1784304086 5.1 - -
1784304776 5.3 - -
1784307818 5.1 - -
1784308522 5.1 - -
1784309010 5.0 - -
1784312806 5.1 - -
1784326383 5.4 - -
1784339340 5.2 - -
1784341420 5.3 - -
1784344860 5.0 - -
1784353607 5.1 - -
1784357509 5.3 - -
1784368762 5.2 - -
1784390923 5.1 - -
1784395586 5.8 - -
1784404236 5.5 - -
1784421584 5.1 - -
1784425643 5.3 - -
1784427531 5.3 - -
1784427875 5.5 - -
1784483113 5.5 - -
1784519330 5.2 - -
1784525936 5.5 - -
1784529689 5.6 - -
1784540446 5.0 - -
1784540708 5.2 - -
1784544825 5.1 - -
1784580258 5.0 - -
1784581884 5.0 - -
1784582909 5.6 - -
1784582974 5.0 - -
1784583048 5.0 - -
1784590677 5.0 - -
1784595814 5.2 - -
1784603828 5.0 - -
1784634187 5.2 - -
1784636075 5.6 - -
1784639591 5.3 - -
1784658807 5.1 - -
1784693901 5.0 - -
1784713639 5.0 - -
1784754175 5.1 - -
1784788197 5.1 - -
1784798542 5.1 - -
1784802103 5.0 - -
1784812442 5.0 - -
1784847515 5.7 - -
1784854996 5.1 - -
1784880078 5.1 - -
1784891494 5.1 - -
1784895268 5.0 - -
1784896023 5.1 - -
1784910801 5.1 - -
1784911897 5.7 - -
1784913296 5.0 - -
1784921921 5.3 - -
1784927982 5.1 - -
1784929071 6.0 - -
1784934630 5.4 - -
1784936649 5.0 - -
1784957193 5.1 - -
1785029563 5.3 - -
1785054918 5.8 - -
1785063456 5.3 - -
1785089980 5.4 - -
1785105542 5.0 - -
1785117254 5.1 - -
1785121924 5.0 - -
1785123403 5.2 - -
1785141848 5.4 - -
1785142040 5.3 - -
1785142664 5.1 - -
1785162816 5.0 - -
1785183001 5.0 - -
1785191522 5.0 - -
1785193593 5.1 - -
1785193932 5.1 - -
1785202072 5.1 - -
1785208568 5.7 - -
1785209645 5.8 - -
1785213738 5.8 - -
1785216914 5.9 - -
1785216999 5.4 - -
1785223634 6.8 - -
1785225849 5.1 - -
1785226114 5.6 - -
1785245073 5.3 - -
1785266889 5.0 - -
1785270476 5.4 - -
1785271764 5.0 - -
1785286079 5.4 - -
1785295850 5.1 - -
1785297141 5.1 - -
1785321058 5.1 - -
1785331019 5.0 - -
1785331176 5.3 - -
1785331436 5.0 - -
1785334263 5.1 - -
1785337798 5.4 - -
1785344855 5.0 - -
1785348586 5.1 - -
1785358330 5.1 - -
1785358422 5.0 - -
1785360963 5.0 - -
1785362887 5.5 - -
1785364078 5.9 - -
1785364945 5.1 - -
1785379583 5.3 - -
1785386528 5.4 - -
1785388112 5.8 - -
1785388128 5.6 - -
1785394735 5.0 - -
1785433689 5.1 - -
1785434157 5.9 - -
1785435632 5.0 - -
1785443192 5.0 - -
1785448407 5.1 - -
1785459524 5.6 - -
1785470572 5.0 - -
1785479422 5.0 - -
1785514557 5.2 - -
1785520025 5.0 - -
1785524288 5.2 - -
1785529166 5.3 - -
1785539750 5.1 - -
1785539857 5.1 - -
1785552480 5.5 - -
1785559740 5.6 - -
1785570364 5.4 - -
1785577833 5.1 - -
1785582440 5.6 - -
1785599472 5.1 - -
1785611453 5.3 - -
1785614567 5.2 - -
1785629619 5.1 - -
1785659727 5.6 - -
1785662231 5.0 - -
1785666854 5.2 - -
1785671552 5.6 - -
1785676246 5.1 - -
1785684932 5.0 - -
1785694905 5.0 - -
1785715233 5.0 - -
1785721344 5.2 - -
1785753922 5.2 - -
1785855374 5.0 - -
1785874597 5.7 - -
1785903246 6.3 - -
1785903561 5.1 - -
1785903904 5.2 - -
1785909558 5.1 - -
1785912265 5.0 - -
1785915803 6.3 - -
1785924369 5.0 - -
1785941741 5.0 - -
1785948618 5.3 - -
1785959187 5.2 - -
1785966087 5.6 - -
1786023732 5.1 - -
1786038216 5.3 - -
1786042641 5.3 - -
1786070286 5.3 - -
1786079310 5.1 - -
1786112489 5.0 - -
1786144747 5.1 - -
1786161571 5.0 - -
1786164634 5.6 - -
1786189287 5.5 - -
1786196970 5.2 - -
1786211878 5.5 - -
1786244531 5.0 - -
1786276653 5.2 - -
1786288503 5.2 - -
1786313844 5.1 - -
1786340504 5.6 - -
1786363942 5.0 - -
1786365268 7.4 - -
1786367889 5.0 - -
1786381686 5.0 - -
1786467978 5.0 - -
1786479258 5.0 - -
1786480289 5.0 - -
1786506513 5.2 - -
1786511486 5.1 - -
1786518891 5.0 - -
1786535232 6.0 - -
1786535382 5.3 - -
1786572814 5.1 - -
1786581005 5.5 - -
1786581319 5.1 - -
1786612978 5.1 - -
1786637505 5.6 - -
1786642768 5.1 - -
1786646370 5.3 - -
1786744701 7.8 - -
1786745189 5.8 - -
1786745630 5.9 - -
1786745819 5.5 - -
1786745840 5.4 - -
1786745887 5.6 - -
1786745928 5.5 - -
1786746114 5.1 - -
1786746422 5.0 - -
1786746517 6.1 - -
1786747037 5.5 - -
1786747992 5.3 - -
1786748680 5.0 - -
1786749151 5.1 - -
1786749425 5.0 - -
1786754414 5.3 - -
1786754419 5.1 - -
1786754609 5.5 - -
1786756640 5.1 - -
1786766053 5.0 - -
1786772707 5.0 - -
1786775330 5.1 - -
1786779578 5.2 - -
1786789890 5.0 - -
1786791291 6.9 - -
1786792224 5.3 - -
1786796080 5.1 - -
1786811117 5.8 - -
1786822349 5.6 - -
1786834376 5.4 - -
1786835574 5.0 - -
1786850419 6.1 - -
1786863106 5.5 - -
1786875276 5.3 - -
1786876294 5.2 - -
1786877949 5.5 - -
1786887519 5.0 - -
1786895567 5.3 - -
1786925286 5.0 - -
1786927599 5.5 - -
1786937798 5.2 - -
1786938482 5.1 - -
1786958164 5.0 - -
1786963361 5.3 - -
1786963489 5.2 - -
1786964422 5.4 - -
1786970285 5.8 - -
1786971063 5.0 - -
1786975114 5.0 - -
1787002595 5.1 - -
1787007191 5.3 - -
1787029351 5.8 - -
1787032940 5.6 - -
1787082670 5.2 - -
1787088987 5.6 - -
1787109206 5.1 - -
1787156258 5.5 - -
1787162838 5.3 - -
1787165130 5.4 - -
1787178488 5.2 - -
1787179517 5.7 - -
1787185224 5.0 - -
1787194018 5.6 - -
1787212503 5.0 - -
1787212890 5.0 - -
1787218252 5.1 - -
1787219387 5.0 - -
1787234100 5.0 - -
1787248818 6.7 - -
1787249571 5.2 - -
1787250320 5.1 - -
1787250602 5.0 - -
1787253842 5.0 - -
1787255631 5.0 - -
1787269001 5.0 - -
1787299953 5.1 - -
1787303540 5.1 - -
1787304157 5.1 - -
1787313728 5.3 - -
1787317600 5.4 - -
1787334104 5.7 - -
1787343713 5.0 - -
1787362258 5.2 - -
1787362497 5.3 - -
1787373848 5.0 - -
1787381019 5.0 - -
1787384412 5.7 - -
1787386957 6.2 - -
1787418039 5.8 - -
1787472758 5.2 - -
1787484161 5.3 - -
1787492693 6.0 - -
1787520015 5.2 - -
1787520740 5.2 - -
1787527235 5.1 - -
1787565778 5.4 - -
1787580616 6.0 - -
1787598003 5.0 - -
1787641209 5.5 - -
1787648840 5.0 - -
1787659923 5.5 - -
1787669934 5.0 - -
1787670954 5.2 - -
1787753730 5.0 - -
1787772101 5.6 - -
1787804348 5.2 - -
1787809465 5.2 - -
1787826804 5.2 - -
1787864858 5.9 - -
1787882008 5.0 - -
1787884757 5.0 - -
1787893146 5.2 - -
1787894015 5.0 - -
1787905956 5.0 - -
1787908336 5.0 - -
1787948378 5.0 - -
1787982006 5.1 - -
1787987455 5.0 - -
1787990926 5.0 - -
1788062129 5.0 - -
1788080528 5.5 - -
1788149071 4.9 1788149424:5.0 1788149854:4.9r
1788163407 5.2 1788163675:5.3 1788164308:5.5r,1790257802:5.4r,1793020724:5.2r
1788167997 5.0 1788168617:5.0 -
1788226151 5.0 1788226527:5.0 1788227088:4.8r,1790134523:5.0r
1788245078 5.3 1788245458:5.3 1788245678:5.2r,1788248145:5.3r
1788250940 5.4 1788251245:5.4 1788251885:5.6r,1790235267:5.4r
1788258884 5.0 1788259241:5.2 1788260148:5.0r,1788260485:4.9r,1790261257:5.0r
1788268949 5.2 1788269260:5.3 1788270241:5.2r
1788287848 5.0 1788288140:4.9 1788288869:5.0r
1788306323 4.7 1788312842:5.0 1788312496:4.6r,1790211623:4.7r
1788307494 5.3 1788307750:5.5 1788308173:5.6r,1789078119:5.3r,1790212604:5.7r,1793050901:5.3r
1788325824 5.1 1788326269:5.1 -
1788326037 5.1 1788326411:5.1 1788326476:5.1r,1788327120:5.2r,1793360949:5.1r
1788329613 5.1 1788329900:5.2 1788330739:5.3r,1790250896:5.1r
1788332232 5.2 1788332520:5.1 1788333297:5.2r
1788346444 5.3 1788346905:5.2 1788347566:5.2r,1790259154:5.3r
1788352110 5.6 1788352377:5.5 1788353316:5.6r
1788352318 5.2 1788352691:5.4 1788353228:5.2r
1788352556 5.9 1788352979:5.9 1788353712:5.9r
1788357182 4.9 1788357681:5.0 1788364603:4.9r
1788379472 5.4 1788379696:5.4 1788380675:5.4r
1788384127 5.4 1788384408:5.4 1788385197:5.4r
1788392816 6.2 1788393165:6.2 1788393711:6.2r
1788415443 5.1 1788415530:5.1 1788416410:5.1r
1788421581 5.0 1788422010:5.0 -
1788423396 5.1 1788423610:4.7 1788424304:5.1r
1788434241 6.3 1788434594:6.3 1788435215:6.1r,1788435419:6.3r
1788434690 5.2 1788437762:5.2 1788437523:4.8r,1788438256:5.2r,1790579144:5.1r,1792070401:5.2r
1788435577 4.9 1788436036:5.2 1788436858:4.9r
1788435582 5.5 1788435838:5.5 1788436428:5.4r,1790590428:5.5r
1788439170 4.8 1788439545:4.9 1788439674:5.3r,1788440143:4.9r,1790601824:5.0r,1792071046:4.8r
1788440598 5.2 1788440973:5.3 1788440961:5.2a,1788441311:5.3r,1788441957:5.2r
1788443230 4.8 1788443534:5.2 1788444406:4.8r
1788444691 5.0 1788445101:5.2 1788445841:5.1r,1789224809:5.0r
1788451882 5.1 1788452325:5.1 -
1788455080 5.1 1788455369:5.2 1788456301:5.2r,1789057384:5.1r
1788460265 4.9 - 1788461390:5.0r,1789074310:4.9r
1788461139 5.3 1788461512:5.1 1788461480:5.3r
1788466874 5.4 1788467253:5.3 1788467291:5.2r,1788468142:5.5r,1789400885:5.4r
1788466940 5.2 - 1789401856:5.0r,1794758353:5.2r
1788469516 4.9 1788469844:5.1 1788472482:4.9r
1788477310 5.0 1788477861:5.0 -
1788488919 4.8 1788489329:4.8 1788489789:5.0r,1790574726:4.8r
1788498293 5.2 1788498580:5.3 1788499399:5.2r
1788504354 5.0 1788505622:5.0 1788505519:5.0r
1788523198 5.4 1788523577:5.5 1788524380:5.4r
1788529670 5.0 1788530494:5.1 1788530799:4.9r,1791640664:5.0r
1788539080 5.1 1788539284:4.8 1788540120:5.1r
1788565120 5.1 1788565550:5.0 1788566229:5.1r
1788565950 5.5 1788566260:5.4 1788566992:5.5r
1788584407 5.0 1788584785:5.0 1788585592:5.0r
1788605957 4.9 1788606281:5.0 1788607097:5.0r,1789566821:4.9r
1788608232 5.0 1788608352:5.0 1788609532:5.1r,1794657558:5.0r
1788617166 5.2 - 1788621559:5.2r
1788617527 5.5 1788617793:5.5 1788618648:5.5r
1788627731 5.6 1788628025:5.7 1788628663:5.6r
1788629152 5.4 1788629802:5.3 1788968896:5.4r
1788631207 4.9 1788631606:5.0 1788632094:4.9r
1788642361 4.7 1788642937:5.0 1788644342:4.7r
1788663392 5.3 1788663708:5.2 1788664195:5.3r
1788667527 5.6 1788667806:5.7 1788668677:5.6r
1788671746 4.9 1788672257:5.0 1788672851:4.9r
1788690747 5.5 1788691270:5.5 1788692214:5.2r,1791632246:5.5r
1788691099 5.1 1788691779:5.2 1788693672:5.1r,1788698056:5.2r,1790700014:5.1r
1788691172 4.9 1788694142:5.0 1788694086:4.8r,1790699305:4.9r
1788691949 4.8 1788692677:5.0 1790605695:4.8r
1788696015 5.2 1788696566:5.2 1788697101:5.2r
1788699036 5.0 1788699260:4.9 1788700228:4.7r,1790701225:4.6r,1791635042:5.0r
1788744624 5.3 1788744835:5.3 1788746895:5.3r
1788746807 5.0 1788747111:5.1 1788747844:5.0r
1788747110 4.9 1788747410:5.2 1788748863:4.9r
1788760244 5.5 1788760533:5.5 1788761390:5.5r
1788828721 5.2 1788829054:5.1 1788829672:5.1r,1789514068:5.2r
1788842428 5.2 1788842695:5.2 1788843252:5.3r,1790825398:5.2r
1788850244 5.2 1788850661:5.3 1788851189:5.1r,1790701983:5.2r
1788868269 5.1 1788868752:5.0 1788869448:5.2r,1788870847:5.3r,1790869860:5.1r,1792995270:5.3r,1796151260:5.1r
1788868319 5.0 1788869058:5.0 -
1788881794 5.3 1788882100:5.2 1788882983:5.2r,1794416123:5.3r
1788882237 4.9 1788883921:5.1 1788883580:4.9r
1788883714 4.9 1788884000:5.0 1788885484:4.9r
1788909822 4.9 1788910361:5.0 1788918557:4.9r
1788918796 5.0 1788919429:5.0 -
1788919586 4.9 1788920172:5.2 1789876341:4.9r
1788919817 4.9 1788920446:5.1 1789875018:4.9r
1788937622 5.0 1788937999:4.8 1788938716:5.0r
1788948417 4.9 1788948535:5.0 1788950305:5.0r,1790838764:4.9r
1788973312 5.2 1788973635:5.3 1788976310:5.2r
1788974325 5.1 1788974669:5.1 1788976822:5.1r
1788985272 4.7 1788988982:5.0 1788988847:4.7r
1789022560 5.3 1789022843:5.3 1789023520:5.3r
1789028813 5.0 1789029159:5.0 1789029763:5.0r
1789046895 5.1 1789047338:5.2 1789048082:5.1r
1789064479 5.4 1789064926:5.3 1789066329:5.4r
1789065880 5.0 1789066140:4.9 1789067060:5.3r,1792071808:5.0r
1789123632 5.1 1789124039:5.4 1789123973:5.7r,1789124448:5.3r,1791449512:5.1r
1789127783 5.9 1789128043:6.0 1789128718:5.9r
1789141475 4.9 1789141951:5.2 1789321972:4.9r
1789161835 6.5 1789162075:6.5 1789162910:6.6r,1789217862:6.5r
1789174508 5.1 1789174980:5.2 1789175671:5.1r
1789202796 5.0 1789203110:5.0 -
1789211146 4.9 1789211775:5.0 1789212190:4.9r
1789245177 5.1 1789245360:5.0 1789246263:5.1r
1789271431 4.8 1789271984:5.0 1789272535:4.9r,1790902449:4.8r
1789283963 5.2 1789284362:5.2 1789285000:5.2r
1789284623 5.0 1789284921:5.0 1789285530:5.0r
1789328503 4.8 1789328911:5.0 1789329676:4.9r,1790271126:4.8r
1789339201 5.0 1789339505:5.0 1789340075:5.1r,1789965634:5.0r
1789350128 4.8 1789350470:5.0 1789351429:4.8r
1789354499 4.8 1789355029:5.3 1791156515:4.8r
1789354577 5.4 - 1789355729:5.1r,1789356832:5.4r
1789371182 5.2 1789371781:5.2 -
1789378058 5.3 1789378359:5.6 1789379129:5.5r,1791375948:5.3r
1789383483 5.6 1789383832:5.6 1789384385:5.6r
1789402505 5.0 1789402777:5.0 1789403537:5.2r,1789834803:5.1r,1792091988:5.0r
1789413409 4.8 1789413680:5.1 1789414492:4.8r
1789418339 5.3 1789418675:5.2 1789419480:5.3r
1789423613 5.0 1789423865:5.0 1789424334:5.2r,1789443992:5.0r
1789425887 5.3 1789427042:5.3 -
1789429967 5.0 1789431210:5.0 1789512760:4.8r,1791416489:5.0r
1789447942 5.0 1789448363:5.0 -
1789530302 5.0 1789530622:5.0 1789531364:5.0r
1789537923 5.0 1789538230:4.8 1789539088:5.0r
1789547820 5.0 1789548345:5.1 1789549054:5.1r,1792590581:5.0r
1789559411 4.8 1789559791:5.0 1789561765:4.9r,1791445267:4.8r
1789571258 4.7 1789571430:5.0 1789572147:5.0r,1790187306:4.8r,1794758876:4.7r
1789582000 5.1 1789582401:5.4 1789588158:5.1r
1789589572 4.9 1789589919:4.9 1789590492:5.0r,1789759931:4.9r
1789590084 5.1 1789590417:5.0 1789591050:4.9r,1789765881:5.1r
1789592812 5.0 - 1790120189:5.0r
1789618013 5.3 1789618644:5.2 1789619071:5.3r
1789626053 5.2 1789626398:5.2 1789627069:5.2r
1789627360 5.3 1789627844:5.3 1789628530:5.3r
1789627721 5.0 1789629061:5.0 1789628856:5.0r
1789651850 4.7 1789652465:5.0 1789653727:4.7r
1789654792 6.5 1789655132:6.5 1789655538:6.4r,1789656023:6.5r
1789672746 4.9 1789673175:5.0 1789674019:4.9r
1789715969 5.0 1789716382:5.0 1789717282:5.0r
1789742177 5.2 1789742505:5.3 1789743345:5.2r
1789750327 4.9 1789750397:4.8 1789751395:5.2r,1790368555:4.8r,1792687762:4.9r
1789773508 5.3 1789773898:5.3 1789774573:5.5r,1791258531:5.3r
1789791515 5.2 1789791800:5.3 1789792428:5.2r
1789811997 5.0 - 1789812913:5.0r
1789813877 4.8 1789814165:5.0 1789814893:4.8r
1789825475 4.7 1789825821:5.0 1789841673:4.8r,1793118802:4.7r
1789826160 5.2 1789826458:4.9 1789844064:5.1r,1792010762:5.2r
1789849482 5.3 1789849771:5.3 1789850596:5.2r,1790437847:5.3r
1789865894 5.3 1789866190:5.3 1789866820:5.3r
1789875804 5.2 1789876313:5.4 1789876747:5.3r,1792795391:5.2r
1789880823 5.0 1789881279:5.2 1789881822:5.0r
1789889302 5.1 1789889490:5.1 1789890357:5.1r
1789894074 5.3 1789894191:5.3 1789895133:5.3r
1789895856 6.4 1789896110:6.3 1789896802:6.4r
1789908352 5.4 1789908593:5.4 1789909393:5.4r
1789909245 5.2 - 1789941500:5.2r
1789937677 5.5 1789938113:5.5 1789938715:5.7r,1790611583:5.5r
1789938379 4.7 1789938757:5.1 1789940597:4.7r,1789942091:5.0r,1792615286:4.7r
1789942199 4.9 1789942535:5.0 1789943337:4.7r,1789954005:4.9r
1789944680 5.0 1789945254:5.0 1789958918:4.9r,1790379014:5.0r
1789946738 5.0 1789947260:5.0 -
1789954896 5.0 1789955194:5.1 1789955850:5.5r,1791504479:5.0r
1789975867 4.9 1789976207:5.0 1789977112:5.0r,1792060560:4.9r
1789991311 4.9 1789991398:4.8 1789992463:5.2r,1792675937:4.9r
1789997911 4.7 1789998277:4.8 1789998975:5.0r,1790876710:4.7r
1790026624 5.0 1790027254:5.1 1790027679:5.0r
1790034493 5.3 1790034795:5.0 1790035216:5.2r,1790051462:5.3r
1790047852 4.8 1790048545:5.1 1791776580:4.8r
1790054304 5.1 1790054669:4.9 1790055484:5.0r,1791816517:5.1r
1790057470 4.9 1790057964:5.2 1790058653:4.9r
1790073981 5.0 1790074215:5.1 1790075179:5.1r,1792055043:5.0r
1790107909 5.0 1790108415:4.9 1790109985:4.8r,1791133454:5.0r
1790116058 5.0 1790116426:5.0 -
1790148984 4.9 1790149742:5.0 1790232347:4.9r
1790152917 5.0 1790153245:5.2 1790154296:4.9r,1791963141:5.0r
1790155274 5.3 1790155390:5.3 1790156245:5.3r
1790168511 5.0 1790168806:4.9 1790170349:5.0r
1790174462 5.7 1790174925:5.7 1790175604:5.7r
1790184032 4.9 1790184560:5.0 1790185254:4.9r
1790185566 5.0 1790186216:5.1 1790188725:5.0r
1790235658 5.2 1790235871:5.1 1790236675:5.3r,1791366645:5.1r,1793172938:5.2r
1790248104 4.9 1790248575:5.2 1790250141:4.9r
1790252999 5.0 1790253293:5.0 1790253894:5.2r,1792395755:5.0r
1790272848 5.1 1790273175:5.2 1790273876:5.1r
1790288579 5.0 1790289055:5.2 1790295112:4.9r,1791770237:5.0r
1790292629 5.3 1790292866:5.2 1790293735:5.3r
1790310460 5.1 1790310661:5.1 1790311281:5.0r,1792025223:5.1r
1790334736 5.3 1790335095:5.1 1790335890:5.3r
1790339836 4.9 1790340304:5.1 1790341190:4.9r
1790347382 5.0 - 1795896251:5.0r
1790350148 5.2 1790350217:5.2 1790351209:5.2r
1790370087 5.0 1790370324:5.0 1790371110:5.0r
1790371383 6.7 1790371659:6.7 1790371864:7.0r,1790372431:6.6r,1792214458:6.7r
1790374054 5.0 1790374423:5.2 1790375268:5.1r,1792296029:5.0r
1790377110 4.8 1790377677:5.1 1791171605:4.8r
1790379164 4.8 1790379921:5.0 1790380233:4.9r,1792299655:4.8r
1790379580 5.5 1790379857:5.5 1790380445:5.5r
1790380353 5.4 1790380680:5.4 -
1790380653 5.0 1790381042:5.0 1790381625:5.0r
1790385018 4.7 1790385338:5.5 1790385736:5.3r,1797717205:4.7r
1790385436 4.7 1790386061:5.0 1790482736:4.7r
1790401848 4.9 1790402152:5.1 1790402920:5.1r,1792447167:4.9r
1790406482 4.9 - 1790408892:5.1r,1793299254:4.9r
1790406498 5.1 - 1792454845:5.1r
1790407334 5.0 1790407655:5.5 1790408382:5.0r
1790411098 5.0 1790411476:5.1 1790412120:5.0r
1790413639 4.7 1790415062:5.1 1790415894:4.7r
1790413830 4.8 1790414473:5.0 1790415080:4.8r
1790418065 5.0 1790418364:5.4 1790419048:4.9r,1793173083:5.0r
1790421373 4.9 1790421920:5.1 1792561234:4.9r
1790424860 5.0 1790425403:5.3 1790425903:5.2r,1790426796:5.0r
1790424889 5.0 - 1790426537:5.2r,1791449661:5.3r,1791701029:5.0r
1790424897 5.2 - 1791700510:5.3r,1797717479:5.2r
1790430529 4.8 1790430947:5.0 1790432349:4.8r,1792604758:5.0r,1793372566:4.8r
1790431697 5.6 1790431960:5.5 1790432748:5.6r
1790433222 5.0 - 1792690248:5.0r
1790434896 5.0 1790435235:5.1 1790436048:5.1r,1790696179:5.0r
1790438808 4.9 1790439453:5.0 1790444633:4.8r,1792694024:4.9r
1790440423 5.2 1790440818:5.2 1790441540:5.2r
1790445022 5.1 1790446322:5.1 -
1790447123 4.8 1790447492:5.1 1790448468:4.8r
1790451421 4.9 1790451662:5.1 1790452486:5.0r,1791045729:4.9r
1790459368 4.9 1790459701:5.1 1790460396:4.9r
1790471905 5.1 1790472247:5.2 1790472668:5.0r,1791930148:5.1r
1790475730 5.1 1790476075:5.1 1790476734:5.1r
1790503613 4.8 1790504829:5.0 1792091728:4.8r
1790523664 5.3 - 1790869446:5.3r
1790527390 4.9 1790527695:5.1 1790528479:5.0r,1793283095:4.9r
1790543615 5.0 1790544000:4.9 1790544731:5.0r
1790545787 4.8 1790545973:4.7 1790546201:5.2r,1790546690:4.8r
1790565352 5.1 1790566623:5.1 -
1790565906 5.3 1790566224:5.3 1790566767:5.3r
1790567024 5.2 1790567402:5.4 1790567822:5.1r,1792034160:5.2r
1790570483 5.4 1790570660:5.4 1790571247:5.4r
1790570493 4.9 1790571004:5.0 1790572032:4.9r
1790573288 5.0 1790573635:5.2 1790574508:5.1r,1792681394:5.0r
1790574151 4.9 1790574688:5.0 1790578772:4.9r
1790574328 5.0 1790574663:4.8 1790575340:5.2r,1792683734:5.1r,1793689831:5.0r
1790586819 5.2 1790586993:5.1 1790587837:5.2r
1790601759 5.4 1790602008:5.3 1790602787:5.4r
1790602720 4.9 1790606293:5.0 1790607384:4.9r
1790607700 4.9 1790608000:5.0 1790609295:4.9r
1790624707 4.9 1790625058:5.0 1790626116:4.9r
1790652233 5.3 1790652558:5.3 1790653178:5.3r
1790678577 5.0 1790678921:5.1 1790679559:5.0r
1790685636 5.5 1790686055:5.4 1790686821:5.4r,1793689962:5.5r
1790687170 5.6 1790687641:5.6 1790689203:5.6r,1790776471:5.5r,1792701296:5.6r
1790691245 4.9 - 1790694934:5.0r,1790774711:4.9r
1790695882 5.0 1790696643:5.0 -
1790698376 4.8 1790702402:5.2 1790702124:4.8r,1790778029:4.7r,1792785851:4.8r
1790732046 4.8 1790732305:5.0 1790733737:4.8r
1790743683 5.4 1790745662:5.3 1790745280:5.4r
1790744425 5.5 1790744598:5.6 1790745314:5.6r,1792479361:5.5r
1790751003 5.0 1790751371:5.1 1790752024:5.0r
1790752035 5.2 1790752641:5.2 1790754131:5.2r
1790756120 5.0 - 1790757071:5.1r,1792496896:5.0r
1790765929 4.9 1790766155:4.8 1790767262:5.0r,1792680382:4.9r
1790792478 4.9 1790792916:5.3 1790793462:5.0r,1792792399:4.9r
1790793382 4.9 1790793840:5.2 1790794791:4.9r
1790805326 5.6 1790805579:5.6 1790806148:5.6r
1790818160 5.0 1790818330:5.0 1790818986:5.2r,1792629511:5.0r
1790818280 5.0 1790819522:5.0 -
1790832850 5.3 1790833170:5.1 1790833746:5.0r,1792055923:5.3r
1790844344 4.9 1790845031:5.2 1790845949:4.9r
1790857634 5.2 1790857817:5.2 1790858818:5.3r,1793178822:5.2r
1790860870 5.0 1790861675:5.0 -
1790864399 5.0 1790864603:4.9 1790865515:5.0r
1790865984 5.1 1790866494:5.1 -
1790875037 5.1 1790875370:5.0 1790876253:5.1r
1790883481 5.1 1790883812:5.2 1790884982:5.1r
1790884833 4.9 - 1790886037:5.1r,1791900488:4.9r
1790914258 4.9 1790914740:5.0 1790916591:4.9r
1790915227 4.8 1790915561:5.0 1790916138:5.0r,1793075127:4.8r
1790916293 5.1 1790916590:4.8 1790917177:5.1r
1790939653 5.0 1790940020:4.8 1790940834:5.0r
1790956928 5.0 1790957560:5.0 -
1790958684 5.0 1790958970:4.7 1790959874:5.0r
1790958879 5.7 1790959235:5.8 1790960113:5.8r,1792186345:5.7r
1790965520 5.0 1790966089:5.2 1790966786:5.0r
1790972730 4.9 1790973184:5.2 1790974821:4.9r
1790972847 4.9 1790973514:5.2 1790979275:5.1r,1791294621:5.0r,1793208473:4.9r
1790974455 5.0 1790975015:5.2 1790975850:5.0r,1793214752:4.9r,1794411027:5.0r
1790985700 4.7 1790986294:5.0 1790990350:4.8r,1792980987:4.7r
1790996346 5.1 1790996867:5.3 1790997259:5.0r,1792618086:5.1r
1791007520 4.8 1791008325:5.0 1791008752:4.8r
1791057644 4.9 1791058091:4.9 1791058934:5.1r,1792317004:4.9r
1791068152 5.7 1791068359:5.9 1791069247:5.9r,1792878735:5.7r
1791070654 5.3 1791070909:5.3 1791071616:5.6r,1791117359:5.3r
1791108787 5.0 1791109082:4.7 1791109868:5.0r
1791112368 5.1 1791112662:5.2 1791113562:5.5r,1791204469:5.1r
1791114202 5.1 1791114372:5.0 1791115206:5.2r,1791118268:5.0r,1792958514:5.1r
1791122770 5.0 1791122985:5.0 1791124122:5.0r
1791145644 5.0 1791145862:5.0 1791146587:4.8r,1792318091:5.0r
1791163130 5.3 1791163640:5.2 1791164149:5.3r
1791178005 5.0 1791178516:5.2 1791179210:5.0r
1791184417 4.9 1791186362:5.0 1791186032:4.9r
1791197529 5.0 1791197963:5.1 1791201080:5.0r
1791231779 5.0 1791232108:5.2 1791233096:5.0r
1791276327 4.9 1791276666:5.0 1791277967:4.9r
1791292282 5.0 1791292549:4.8 1791294452:4.9r,1791383028:5.0r
1791305302 5.8 1791305640:5.8 1791306499:5.9r,1791384698:5.8r
1791305592 5.0 1791305878:5.1 1791306585:5.1r,1793296369:5.0r
1791311671 5.5 1791311881:5.5 1791311729:5.4a,1791311751:5.5a,1791311920:5.6a,1791311945:5.5r
1791333008 4.8 1791333554:5.1 1791347055:4.8r
1791341399 4.8 1791341739:5.0 1791342849:4.8r
1791347965 4.9 1791348535:5.0 1791350810:4.9r
1791358997 4.9 1791359305:5.1 1791360136:4.9r
1791385165 5.2 1791385621:5.3 1791386542:5.2r
1791396904 4.8 1791397431:5.2 1791399168:4.8r
1791434940 5.0 1791435241:5.1 1791435854:5.0r
1791442007 5.5 1791442280:5.5 1791442979:5.5r
1791446877 5.5 1791447165:5.5 1791447983:5.5r
1791450008 6.3 1791450307:6.3 1791450543:6.6r,1791451065:6.3r
1791468713 4.8 1791468900:5.0 1791470673:4.9r,1792352541:4.8r
1791493170 5.1 1791493600:5.2 1791905250:5.1r
1791495263 4.9 1791495965:5.1 1791581545:4.9r
1791522663 5.2 1791522915:5.1 1791523859:5.2r
1791523023 4.9 1791526862:5.0 1791526755:4.9r
1791534430 4.8 1791534777:5.0 1791535337:4.8r
1791538157 5.0 1791538745:4.9 1791539784:4.8r,1796036265:5.0r
1791541335 5.1 1791541404:5.0 1791542386:5.1r
1791553902 5.2 1791554210:5.3 1791555051:5.4r,1792353532:5.2r
1791557379 5.9 1791557758:5.9 1791558514:5.9r
1791559135 5.0 1791559466:5.0 -
1791565745 4.8 1791566365:5.0 1791566646:4.7r,1791566817:4.8r
1791568565 7.7 1791568747:7.6 1791568943:8.0r,1791569472:7.6r,1791570479:7.7r
1791568910 5.2 - 1793003254:5.3r,1793083323:5.2r
1791568962 5.3 - 1793089711:5.4r,1794892989:5.3r
1791569190 5.1 - 1793084886:5.1r
1791569807 5.1 - 1792401723:5.1r
1791570135 5.5 1791570378:5.8 1791570990:5.5r
1791571036 5.0 1791571359:6.1 1793085823:5.0r
1791571065 5.8 - 1791571699:5.8r
1791571346 5.0 - 1792494282:5.0r
1791571624 4.9 1791572142:5.2 1791573213:5.0r,1793614515:4.9r
1791571812 4.9 - 1791572859:5.0r,1793614321:4.9r
1791572689 5.0 1791573139:5.1 1791573901:5.0r
1791573440 4.9 1791573813:5.1 1791574501:4.8r,1793744879:4.9r
1791575157 4.8 1791575642:5.1 1791584015:4.8r
1791575335 5.2 1791575577:5.4 1791576462:5.2r
1791577211 5.4 1791577539:5.4 -
1791577222 5.0 1791577652:5.0 1791579439:4.9r,1793820569:5.0r
1791577298 5.0 1791577763:5.2 1791583145:5.1r,1791583193:5.0r
1791577538 6.6 1791577720:6.6 1791577928:6.9r,1791578273:6.6r
1791577681 5.6 - 1793822583:5.6r
1791578157 5.1 - 1793829063:5.1r
1791578464 4.9 1791578979:5.2 1791583144:4.9r,1791994840:5.0r,1793829270:4.9r
1791578528 5.0 1791579113:5.3 1791582650:5.0r
1791579925 4.9 1791580348:5.0 1791582829:4.9r
1791587402 5.0 1791587635:5.1 1791589087:5.0r,1793417057:5.1r,1794872840:5.0r
1791587558 5.4 1791587799:5.6 1791588811:5.4r
1791588193 5.0 1791588513:5.1 1791589218:4.9r,1793419890:5.0r
1791594707 5.1 1791594947:5.1 -
1791597642 5.1 1791597907:5.3 1791598793:5.1r
1791599192 4.9 1791599439:5.2 1791600314:5.1r,1793246295:5.0r,1796964612:4.9r
1791604698 5.3 1791605069:5.4 1791605421:5.3r
1791605641 6.0 1791605841:6.0 1791606566:6.0r
1791610321 5.0 1791610574:5.2 1791611442:5.0r
1791613135 4.9 1791613513:5.0 1791614061:4.9r
1791613803 4.9 1791614184:5.0 1791614923:4.9r
1791640016 4.8 1791640244:5.1 1791648707:4.8r
1791647899 4.8 1791648276:5.1 1791649827:4.8r
1791648343 4.7 1791648733:5.1 1791650950:4.7r
1791664549 4.9 1791664928:5.1 1791666182:4.9r
1791668042 5.3 1791668365:5.3 1791669566:5.3r
1791683452 4.9 1791683651:5.1 1791684138:5.0r,1793403334:4.9r
1791689417 5.2 1791689633:5.4 1791690572:5.2r
1791717508 5.0 1791718100:5.0 -
1791720798 4.8 1791720923:5.3 1791721914:4.8r
1791726180 4.8 1791726300:5.4 1791727164:5.2r,1792701516:5.3r,1797092548:4.8r
1791727640 6.2 1791727895:6.1 1791728700:6.2r
1791738026 5.3 1791738504:5.2 1791739376:5.2r,1793615006:5.3r
1791738689 4.8 1791739069:5.0 1791742063:4.8r
1791754493 5.3 1791754690:5.2 1791755571:5.3r,1791813903:5.2r,1796955962:5.3r
1791770364 4.7 1791770899:5.0 1791772065:4.8r,1793593187:4.7r
1791779891 5.5 1791780281:5.5 1791780821:5.5r
1791804523 5.4 1791804899:5.5 1791805687:5.7r,1791808716:5.4r
1791812681 5.2 1791813245:4.9 1791813882:4.8r,1794927328:5.2r
1791819873 4.9 1791820357:5.1 1791821664:4.9r
1791829661 4.7 1791830220:5.0 1791831104:4.7r
1791829820 5.0 1791831602:5.0 -
1791835525 4.8 1791835898:5.0 1791837528:4.8r
1791847236 6.1 1791847427:6.1 1791847998:6.1r
1791847670 5.0 - 1792630685:5.0r
1791848206 4.9 1791848576:5.0 1791848996:4.8r,1791855594:4.9r
1791864015 5.1 1791864297:5.0 1791864946:5.1r
1791870281 6.7 1791870740:6.6 1791871467:6.7r
1791871283 5.0 1791871485:4.8 1791875231:4.7r,1793563189:5.0r
1791880708 5.3 1791881229:5.4 1791881877:5.3r
1791893140 4.9 1791893628:5.2 1791896531:4.9r
1791894187 6.8 1791894640:6.7 1791894843:6.8r,1791895153:6.9r,1791902460:6.8r
1791902172 5.3 1791902477:4.8 1791903253:5.3r
1791908893 5.1 1791909176:5.0 1791910714:5.1r
1791917102 6.0 1791917355:6.0 1791918097:6.0r
1791937847 4.7 1791937941:4.8 1791939038:5.1r,1792723686:4.7r
1791946934 4.8 1791948722:5.0 1791948600:4.8r
1791974987 5.9 1791975266:5.9 1791975961:5.9r
1792035368 4.7 1792035923:5.2 1792036956:4.8r,1793833435:4.7r
1792035389 5.1 - 1792036486:5.1r
1792041931 5.3 1792042265:5.1 1792042874:5.3r
1792062421 5.6 1792062697:5.0 1792062518:5.3a,1792062530:5.4a,1792062546:5.3a,1792062570:5.4a,1792062600:5.5a,1792062681:5.6a,1792063071:5.6r
1792063004 5.4 1792063444:5.4 1792065222:4.8r,1792160274:5.4r
1792069611 5.2 1792069924:5.0 1792070828:5.2r
1792070971 5.2 1792071517:5.3 1792072367:5.2r
1792121732 6.9 1792122064:6.9 1792122429:6.9r
1792141468 4.8 1792142306:5.1 1792145205:4.8r
1792142020 5.0 1792142352:5.1 1792143285:4.9r,1794482874:5.0r
1792151839 4.9 1792152345:5.0 1792152981:4.9r
1792159794 4.9 1792160104:5.3 1792161175:5.0r,1792855479:4.9r
1792179250 5.2 1792179612:5.3 1792180524:5.2r
1792198979 4.8 1792199304:5.1 1792199882:4.9r,1793844250:4.8r
1792213617 5.7 1792213894:5.7 1792214686:5.7r
1792227591 4.8 1792227934:5.0 1792228920:4.8r
1792245575 5.2 1792245875:5.0 1792246659:5.2r
1792310405 5.2 1792310670:5.1 1792311286:5.2r
1792351945 5.1 1792352428:5.4 1792354380:5.2r,1794177684:5.1r
1792362703 5.1 1792362993:5.2 1792363728:5.1r
1792387115 4.9 1792387485:5.1 1792390091:4.9r
1792396144 6.0 1792396467:6.0 1792397330:5.9r,1792400101:6.0r
1792396536 5.3 1792396834:5.5 1792397531:5.3r
1792397510 4.9 1792397833:5.3 1794507616:4.9r
1792397558 5.3 - 1792398665:5.4r,1794503285:5.3r
1792398106 5.1 1792398405:5.3 1792399267:5.2r,1797754270:5.1r
1792406420 5.5 1792406712:5.4 1792407347:5.4r,1794405709:5.5r
1792406447 5.3 - 1793366460:5.3r
1792407427 5.0 1792407761:4.7 1792408735:5.0r
1792421064 5.3 1792421285:5.3 1792421993:5.3r
1792424137 4.7 1792424453:5.0 1792425318:4.9r,1797796819:4.7r
1792431950 5.1 1792432416:5.4 1792432907:5.1r
1792434468 5.0 1792434934:5.0 -
1792435956 5.7 1792436246:5.6 1792436982:5.7r
1792436137 5.5 1792436451:5.6 1792437346:5.7r,1794165455:5.5r
1792456707 5.0 1792457028:4.9 1792457894:5.0r
1792464855 4.9 1792465225:5.0 1792465756:5.0r,1793859553:4.9r
1792470038 6.3 1792470326:6.3 1792470574:6.6r,1792470690:6.3r
1792477762 5.2 1792478060:5.5 1792478482:5.3r,1792480300:5.2r
1792478483 5.1 1792478773:5.2 1792479359:5.1r
1792480148 5.0 1792480459:5.0 -
1792492840 5.1 1792493140:5.3 1792493894:5.0r,1794467667:5.1r
1792513777 5.0 1792514030:5.3 1792514695:5.0r
1792515947 5.4 1792516340:5.4 1792517006:5.4r
1792519637 5.1 1792519958:5.1 1792521225:5.1r
1792538667 4.9 1792539007:4.9 1792539492:5.1r,1792542098:4.9r
1792545602 5.0 1792545991:5.0 1792546574:5.0r
1792568654 5.1 1792568872:5.0 1792569862:5.1r
1792571865 5.1 1792572213:5.2 1792572887:5.2r,1796052506:5.1r
1792594587 5.0 1792594888:5.1 1792595835:5.0r
1792606355 5.1 - 1792608623:5.1r
1792608031 4.7 1792608444:5.0 1792614391:4.7r
1792608065 5.0 - 1792617764:5.0r
1792609565 5.0 - 1792611086:5.0r
1792614890 5.0 1792615548:5.0 1792616098:4.8r,1792616537:4.9r,1794515133:5.0r
1792618734 5.4 1792619034:5.4 1792619509:5.3r,1793711981:5.4r
1792619927 5.1 1792620240:5.1 1792620741:5.0r,1793326809:5.1r
1792628738 5.0 - 1792799152:5.0r
1792644256 4.8 1792644692:5.0 1792646170:4.8r
1792679620 7.0 1792679915:7.0 1792680771:7.0r
1792681924 5.2 1792682210:5.4 1792683656:5.2r
1792692403 5.0 1792692692:5.1 1792693727:5.0r
1792699503 5.0 - 1792701502:5.0r
1792749099 4.9 1792749228:5.0 1792750268:4.9r
1792750756 5.7 1792750882:5.7 1792751621:5.7r
1792763736 5.2 1792763867:5.2 1792764939:5.2r
1792771670 5.1 1792771861:5.3 1792772826:5.1r
1792787861 4.8 1792788151:5.0 1792789578:4.8r
1792789081 5.0 - 1792855831:4.9r,1794957090:5.0r
1792793111 5.1 1792793406:5.2 1792794072:5.1r
1792794255 4.8 1792794611:5.0 1792795980:4.8r
1792809088 6.8 1792809372:7.0 1792809949:6.9r,1794011007:6.8r
1792809357 6.1 1792809688:6.3 1792810694:6.3r,1794022330:6.1r
1792810023 5.1 - 1794093569:5.1r
1792811145 5.0 - 1794351441:5.0r
1792811325 5.1 1792811628:5.3 1792812312:5.1r
1792811694 5.1 - 1794354448:5.1r
1792811875 5.2 1792812200:5.2 1792813059:5.2r
1792813894 4.9 1792814204:5.1 1792814837:4.9r
1792814736 5.7 1792815025:5.8 1792815546:5.7r
1792815124 5.9 1792815408:5.9 1792815902:5.8r,1794462543:5.9r
1792815578 5.2 1792815905:5.3 1792816744:5.3r,1794464745:5.2r
1792817085 4.9 - 1792818131:5.0r,1794528947:4.9r
1792817361 4.7 1792817668:5.0 1792818378:5.1r,1794535157:4.7r
1792819420 5.8 1792819707:5.9 1792820400:5.8r
1792819574 5.1 - 1794127538:5.1r
1792821856 5.3 1792822150:5.3 1792823023:5.3r
1792824189 5.5 1792824471:5.3 1792825297:5.5r
1792824723 4.9 1792825028:5.0 1792825599:5.0r,1794738374:4.9r
1792830166 5.1 1792830465:5.3 1792831050:5.1r
1792830482 5.1 1792830789:5.2 1792832440:5.1r
1792830825 5.1 1792831206:5.1 -
1792831193 5.3 1792831475:5.3 1792832164:5.3r
1792832188 5.9 1792832480:6.0 1792832810:5.9r
1792832820 5.0 - 1792834051:5.0r
1792834728 5.1 - 1792835671:4.9r,1793959313:5.1r
1792840440 5.1 1792840755:5.0 1792841392:4.9r,1794038963:5.1r
1792840827 5.0 1792841230:4.9 1792841763:4.9r,1794040758:5.0r
1792855165 4.9 1792855471:5.0 1792857100:4.9r
1792855459 5.9 1792855933:6.1 1792856584:5.8r,1793208396:5.9r
1792868835 4.7 - 1792869873:5.0r,1794669940:4.7r
1792874102 5.0 1792874470:5.6 1792875268:5.3r,1795966599:5.0r
1792882029 5.0 - 1792883459:5.0r
1792885147 4.8 1792885454:5.0 1792886156:4.8r
1792885498 5.0 1792885810:5.0 1792887049:5.0r
1792886377 5.1 1792886810:5.4 1792887489:5.3r,1794016033:5.1r
1792892783 5.1 - 1792893964:5.1r
1792893970 5.1 1792894259:5.2 1792896285:5.1r
1792894162 6.5 1792894346:6.5 1792894224:7.0a,1792895065:6.5r
1792894184 6.0 - 1794550852:6.0r
1792895040 6.1 1792895322:6.1 1792895985:6.2r,1792904240:6.1r
1792895792 5.0 1792896225:5.1 1792896740:4.8r,1794623070:5.0r
1792898950 5.1 1792899181:5.4 1792899950:5.2r,1794627852:5.1r
1792917659 5.4 1792917947:5.3 1792918593:5.4r
1792924227 5.4 1792924454:5.3 1792925224:5.4r
1792927453 5.0 1792927737:5.2 1792928904:5.1r,1794745160:5.0r
1792927557 5.9 1792927845:5.9 1792928589:5.8r,1792930123:5.9r
1792950264 5.2 1792950415:5.2 1792951070:5.2r
1792960242 4.8 1792960541:5.0 1792961354:4.8r
1792966455 5.3 1792966684:5.3 1792967325:5.3r
1792977741 5.0 - 1792978709:4.9r,1794016488:5.0r
1792990420 5.0 1792990663:5.0 1792991435:5.0r
1793009581 5.5 1793009865:5.5 1793010557:5.5r
1793010533 5.5 1793010997:5.5 -
1793013474 5.0 1793013788:5.0 1793014476:5.0r
1793014674 5.0 1793015113:5.0 -
1793016810 5.2 1793017101:5.2 1793017859:5.2r
1793047279 5.0 1793047705:5.0 -
1793049491 4.7 1793049594:5.1 1793051792:4.7r
1793060713 4.7 1793061083:5.0 1793062665:4.8r,1793920730:4.7r
1793063871 4.7 1793064563:5.0 1793065271:4.6r,1794967562:4.7r
1793066575 4.9 1793066928:5.0 1793067737:4.9r
1793091323 5.8 1793091620:5.8 1793092162:5.8r
1793092065 5.0 1793092646:5.1 1793093230:5.0r
1793092854 5.1 - 1793093996:5.0r,1795093837:5.1r
1793095591 5.0 - 1793098239:5.0r
1793098235 5.1 1793098538:5.1 1793099351:5.2r,1796043118:5.1r
1793112190 4.9 1793112472:5.1 1793113955:4.9r
1793112244 5.3 1793112573:5.3 1793114016:5.4r,1795193470:5.3r
1793114763 5.1 1793115001:5.0 1793115661:5.0r,1795199569:5.1r
1793115103 4.8 1793116622:4.7 1793116256:5.0r,1793201061:4.8r
1793127472 5.4 1793127761:5.1 1793128723:5.4r
1793142857 5.2 1793143188:5.2 1793143574:5.4r,1795991966:5.2r
1793144633 5.1 1793144960:5.1 1793145520:5.1r
1793149917 5.0 1793150220:5.0 1793151002:5.2r,1794632709:5.1r,1795844145:5.0r
1793151550 5.5 1793151846:5.6 1793152454:5.5r
1793153836 5.1 1793154146:5.0 1793154920:5.2r,1794696060:5.1r
1793154104 5.9 1793154400:5.9 1793154912:6.0r,1795844430:5.9r
1793156387 5.6 1793156680:5.4 1793157377:5.6r
1793161863 5.0 - 1793162869:5.0r
1793167968 5.0 1793168629:5.2 1793169303:5.0r
1793180631 5.1 1793184481:5.1 -
1793187469 5.5 1793187731:5.4 1793188405:5.5r
1793188577 5.0 1793188974:5.1 1793189647:5.0r
1793191628 5.0 1793191975:5.0 1793192532:5.0r
1793196721 5.0 - 1794332819:4.6r,1796062547:5.0r
1793200072 5.5 1793200211:5.4 1793201047:5.5r
1793216732 5.2 1793217079:5.2 1793217910:5.2r
1793217407 5.3 1793217673:5.0 1793218341:5.3r
1793225205 5.7 1793225385:5.8 1793225933:5.7r
1793232500 5.4 1793232805:5.5 1793233400:5.4r
1793240303 5.0 1793240804:5.0 -
1793243874 5.4 1793244182:5.6 1793244628:5.4r
1793243944 5.8 1793244276:5.8 1793244772:5.7r,1793247215:5.8r
1793244401 5.7 1793244627:5.5 1793245182:5.7r
1793250408 5.4 1793250770:5.4 1793251422:5.6r,1793262098:5.4r
1793252016 5.1 1793252436:5.1 1793252972:5.1r
1793259090 5.4 1793259377:5.5 1793260089:5.4r
1793260190 6.4 1793260718:6.4 1793261211:6.4r
1793263782 5.2 1793263962:5.2 1793264668:5.1r,1794474332:5.2r
1793270000 5.0 - 1793271352:4.9r,1795597758:5.0r
1793304872 5.0 1793305215:5.0 1793305626:4.8r,1793306097:5.0r
1793305931 5.2 1793306133:5.2 1793307286:5.0r,1796308456:5.2r
1793310403 6.2 1793310687:6.3 1793311469:6.2r
1793329457 4.9 1793329723:4.9 1793330313:5.1r,1795666120:4.9r
1793337020 4.8 1793337418:5.0 1793338023:4.8r
1793355147 5.4 1793355519:5.3 1793356255:5.1r,1796372547:5.4r
1793446272 5.0 1793446566:5.0 1793447241:5.0r
1793461818 5.2 1793462057:5.1 1793462786:5.2r
1793481639 5.1 1793481913:5.2 1793482556:5.0r,1794892680:5.1r
1793484902 6.0 1793485072:6.0 1793485814:6.0r
1793486559 5.1 1793486856:5.0 1793488268:5.2r,1794894299:5.1r
1793514402 5.4 1793514693:5.4 1793515298:5.4r
1793516454 5.1 1793516760:5.0 1793518153:5.1r
1793533624 6.0 1793533912:6.0 1793534506:6.0r
1793533841 5.1 - 1794824808:5.1r
1793553113 5.1 1793553571:5.3 1793554232:5.1r
1793558079 5.0 1793558667:4.9 1793559241:5.0r
1793580789 5.1 1793580979:4.9 1793581760:5.1r
1793582296 5.1 1793582763:5.2 1793583368:5.1r
1793594749 5.2 1793596382:5.2 -
1793607191 5.1 1793607434:5.2 1793608069:5.1r
1793628323 4.7 1793628657:5.1 1793629822:4.7r
1793633293 5.1 1793633575:5.1 1793634527:5.1r
1793638156 5.1 1793638257:5.1 1793639236:5.3r,1794600995:5.1r
1793675591 4.7 1793676202:5.0 1793679960:4.7r
1793697196 5.4 1793697452:5.3 1793698341:5.4r
1793712845 4.9 1793713311:5.2 1793713920:4.9r,1793897067:5.0r,1795801731:4.9r
1793724491 5.2 1793724763:5.2 1793725518:5.2r
1793730072 5.2 1793730601:5.3 1793731576:5.2r
1793730451 4.9 1793730658:5.0 1793730465:5.4a,1793730584:4.7a,1793730674:4.7r,1793734786:4.6r,1793735310:4.9r
1793741648 5.2 1793741767:5.1 1793742557:5.2r
1793778011 4.9 1793778400:4.9 1793779221:5.0r,1795508689:4.9r
1793854562 5.0 1793854774:5.0 1793854590:4.6a,1793854977:4.6r,1793855306:5.0r
1793870552 5.3 1793871020:5.2 1793871628:5.1r,1796221318:5.3r
1793873374 4.8 1793873598:5.1 1793874271:4.8r
1793897786 5.0 1793897964:5.1 1793898826:5.0r
1793899305 6.1 1793899591:6.1 1793900307:6.1r
1793932524 4.7 1793932968:5.0 1793933112:4.7r
1793961568 6.1 1793961721:6.0 1793962491:6.1r
1794049662 5.5 1794049805:5.5 1794050598:5.5r
1794051338 4.9 1794052032:5.0 1794052528:4.9r
1794067475 5.5 1794067821:5.5 1794068474:5.5r
1794093425 5.8 1794093895:5.8 1794094540:5.9r,1794117720:5.8r
1794094029 5.1 1794094812:5.3 1794095070:5.1r
1794129815 4.7 1794130336:5.0 1794131578:4.7r
1794139112 4.7 1794139171:5.0 1794139897:4.7r
1794140957 4.7 1794141606:5.0 1794142283:4.7r
1794155604 4.9 1794156134:5.0 1794158459:4.8r,1795211336:4.9r
1794168989 4.7 1794169489:5.0 1794170029:4.8r,1794170183:4.5r,1796917823:4.7r
1794185137 5.6 - 1795041700:5.6r
1794185219 5.2 1794185556:5.2 1794186196:5.3r,1794199103:5.1r,1795042719:5.2r
1794190916 4.9 1794191361:5.0 1794192092:4.9r
1794195298 6.4 1794195601:6.3 1794195856:6.4r
1794199973 5.7 1794200130:5.6 1794200576:5.7r
1794217707 5.4 1794217915:5.4 1794218648:5.2r,1794221109:5.4r
1794218018 4.8 1794218536:5.0 1794219257:4.8r
1794219833 5.3 1794220104:5.3 1794220569:5.3r
1794223506 4.7 1794223782:5.0 1794224791:4.7r
1794236673 4.9 1794237285:5.0 1794237793:4.9r
1794250305 5.0 - 1794251468:4.6r,1796057434:5.0r
1794251387 5.0 1794251746:5.0 -
1794252474 5.0 - 1794254108:4.8r,1796056765:5.0r
1794261788 4.8 1794262336:5.0 1794262647:4.7r,1795062004:4.8r
1794267926 5.0 1794268320:5.0 1794269099:5.0r,1794273025:4.9r,1795066371:5.0r
1794275604 5.3 1794275801:5.2 1794276455:5.4r,1796156074:5.3r
1794276002 5.0 1794276391:4.8 1794276989:4.9r,1796158064:5.0r
1794281866 5.3 1794282176:5.1 1794282737:5.2r,1796166673:5.3r
1794288008 4.9 1794288511:5.0 1794290037:4.9r
1794292990 5.3 1794293556:5.2 1794296040:4.8r,1795343397:5.3r
1794299643 5.0 1794299901:5.0 1794300801:5.0r,1796284288:5.1r,1797517960:5.0r
1794322458 5.5 1794322753:5.6 1794323650:5.6r,1794417756:5.5r
1794325895 5.1 1794326110:5.2 1794327096:5.2r,1794417990:5.1r
1794332188 5.2 1794332721:5.2 1794333330:5.2r
1794332209 5.2 1794332412:5.2 1794333189:5.2r
1794340458 5.0 1794340751:5.0 1794341572:4.9r,1795468341:5.0r
1794374784 4.9 1794375109:4.9 1794375772:5.0r,1797516880:4.9r
1794378105 5.1 1794378571:5.1 1794379133:5.1r
1794396744 5.1 1794396972:5.0 1794398102:5.1r
1794397011 4.8 1794397086:4.7 1794397945:5.1r,1795932570:4.8r
1794411566 5.1 1794412121:5.3 1794412661:5.1r
1794418704 5.1 1794418960:5.0 1794419884:5.1r
1794424875 4.9 1794425021:4.9 1794425802:5.0r,1794586213:4.9r
1794446324 4.8 1794446846:5.0 1794447189:4.8r
1794455153 5.4 1794455557:5.4 1794456156:5.4r
1794513793 4.7 1794514134:5.0 1794516498:4.9r,1796229434:4.7r
1794517754 5.1 1794518091:4.8 1794524412:5.1r
1794518156 4.9 1794518509:5.0 1794632322:4.9r
1794521047 5.8 1794521332:5.8 1794521963:5.8r
1794528303 4.9 1794528403:4.9 1794529200:5.1r,1796089800:5.2r,1797648031:4.9r
1794532366 5.0 1794532941:5.0 1794533249:5.0r
1794563750 4.9 1794564101:5.0 1794565278:4.9r
1794568683 4.9 1794569173:5.0 1794570691:4.8r,1796899946:4.9r
1794579167 5.2 1794579501:5.2 1794580355:5.2r
1794586671 4.9 1794586847:4.8 1794587701:5.2r,1795903742:5.3r,1797622684:4.9r
1794587758 4.7 1794588279:5.0 1794588567:4.8r,1795905528:4.7r
1794588182 5.8 1794588358:5.7 1794589232:5.8r
1794596648 5.1 1794597962:5.2 1794597749:5.1r
1794612638 5.0 1794612930:5.2 1794613828:5.1r,1796105440:5.0r
1794625168 5.1 1794625397:5.3 1794626202:5.2r,1795750942:5.1r
1794632366 5.1 1794635162:5.1 -
1794637999 5.0 1794638340:5.0 1794639423:4.8r,1795415561:5.0r
1794639146 5.2 1794639528:5.2 1794640083:5.2r
1794648373 5.5 1794648806:5.6 1794649318:5.5r
1794662240 4.9 1794668489:5.0 1794668969:4.9r
1794672262 5.0 1794672606:5.1 1794673450:4.9r,1796836884:5.0r
1794719701 5.5 1794720006:5.5 1794720662:5.5r
1794728189 4.8 1794728638:5.0 1794729489:4.7r,1796208518:4.8r
1794750095 5.5 1794750396:5.4 1794750880:5.5r
1794750131 5.4 1794750940:5.7 1796420968:5.5r,1797623262:5.4r
1794757274 5.1 1794757471:5.4 1794758352:5.1r
1794764916 5.0 1794765076:4.9 1794766098:5.0r
1794775917 5.0 1794776092:5.0 1794776943:5.0r
1794803051 5.4 1794803190:5.3 1794803542:5.4r
1794813254 4.9 1794813588:4.8 1794815737:5.0r,1796921546:4.9r
1794845805 5.4 1794845983:5.3 1794846885:5.4r
1794858660 5.1 1794858836:5.1 -
1794863480 6.6 1794863653:6.6 1794864349:6.6r
1794877867 5.0 1794878108:5.0 -
1794880817 5.0 1794881120:4.9 1794882162:5.0r
1794887550 4.9 1794887876:5.2 1794888535:4.9r
1794911578 4.9 1794911736:5.0 1794913345:4.9r
1794925233 5.2 1794925568:5.3 1794926421:5.2r
1794930567 4.9 1794993129:5.1 1794934948:4.9r
1794962791 4.8 1794962927:5.0 1794978320:5.3r,1796018917:5.2r,1797372775:4.8r
1794962935 5.3 1794963021:5.3 1794963921:5.3r
1794968576 5.8 1794968910:5.8 1794969085:5.9r,1794969428:5.8r
1794972237 4.8 1794972506:5.1 1794973354:4.8r
1794973354 5.8 1794973591:5.8 1794974154:5.8r
1794975695 5.1 1794975952:5.1 1794976538:5.2r,1795915635:5.1r
1794976891 5.9 1794977091:5.8 1794977824:5.8r,1797649421:5.9r
1794977009 5.1 - 1797953668:5.1r
1794979541 5.2 1794979988:5.3 1794980316:5.2r
1794982061 5.9 1794982224:5.8 1794982947:5.9r
1794994620 4.8 - 1794997417:5.2r,1796916396:5.3r,1797772308:4.8r
1795018010 5.3 1795018401:5.1 1795018985:5.3r
1795022543 5.3 1795022701:5.4 1795023498:5.3r
1795025281 4.8 1795025962:5.0 1795026748:5.0r,1795110100:4.8r
1795029263 6.0 1795029801:6.0 1795030466:6.1r,1795109548:6.0r
1795029674 5.2 - 1795108979:5.2r
1795034319 4.7 1795034664:4.8 1795040150:5.0r,1795040242:4.7r
1795037327 5.2 1795037794:5.3 1795038278:5.1r,1795047536:5.2r
1795039608 4.9 1795039944:5.0 1795049747:4.8r,1797374341:4.9r
1795052088 5.2 1795052357:5.1 1795052856:5.2r
1795067366 4.8 1795067679:5.0 1795068421:4.8r
1795085587 4.9 1795085842:5.0 1795086470:5.0r,1797409770:4.9r
1795093521 4.8 1795094043:5.1 1795094692:4.9r,1797258050:4.8r
1795111786 5.1 1795111867:5.1 1795112939:5.1r
1795118829 5.0 1795119426:5.1 1795120029:5.0r
1795118868 5.3 1795119229:5.3 1795119743:5.3r
1795135754 5.6 1795136061:5.5 1795136707:5.6r
1795151865 4.8 1795152118:5.0 1795152699:4.9r,1797412881:4.8r
1795157356 5.0 1795157565:5.0 1795157366:5.4a,1795157579:5.1a,1795157757:5.1r,1795158304:5.0r
1795164251 5.4 1795164743:5.3 1795165263:5.4r
1795170600 5.0 1795171436:5.0 1795171651:5.0r
1795171724 4.7 1795172086:5.0 1795173384:4.7r
1795180144 5.2 1795180426:5.2 1795180934:5.1r,1796596242:5.2r
1795197197 5.0 1795198622:4.9 1795198273:5.1r,1797276505:5.0r
1795214078 4.9 1795214607:5.2 1795215504:4.9r
1795219761 6.7 1795219967:6.7 1795220196:6.9r,1795220692:6.7r
1795237924 4.9 1795238151:4.8 1795238678:5.0r,1795936583:4.9r
1795254128 6.8 1795254306:6.8 1795254771:6.8r
1795255745 5.1 - 1795259856:5.2r,1796370152:5.1r
1795257933 5.7 1795258211:5.7 1795258820:5.9r,1797405830:5.7r
1795287783 4.9 1795287886:5.0 1795288902:4.9r
1795326719 5.0 1795326931:5.0 1795327615:5.0r
1795331223 4.9 1795332541:5.0 1795332326:4.9r
1795334079 5.4 1795334334:5.3 1795335164:5.4r
1795338507 5.0 1795338714:5.0 1795339403:5.1r,1795938207:5.0r
1795344364 4.9 1795344815:5.2 1795348014:4.9r
1795383330 5.4 1795383535:5.2 1795384258:5.4r
1795401658 6.5 1795401907:6.5 1795402063:6.5r
1795407501 5.0 1795407829:5.0 1795409038:5.0r
1795419382 5.4 1795419546:5.4 1795420490:5.4r
1795420886 5.5 1795421249:5.4 1795422057:5.5r
1795430363 5.0 1795430661:5.0 -
1795483961 5.3 1795484235:5.2 1795484638:5.3r
1795518373 6.4 1795518884:6.4 1795519412:6.4r
1795521104 5.2 1795521413:5.4 1795522078:5.2r
1795521315 4.9 1795521837:4.9 1795522573:5.0r,1797325257:4.9r
1795554701 5.1 1795555034:4.9 1795555793:5.0r,1796168043:5.1r
1795562995 4.7 1795563311:5.1 1795564453:4.7r
1795570725 5.9 1795571100:5.9 1795571415:5.9r
1795588445 5.2 1795588800:5.2 1795590191:5.2r
1795596436 5.3 1795596593:5.3 1795597440:5.3r
1795608493 5.1 1795608747:5.0 1795609540:5.0r,1797519695:5.1r
1795657724 5.2 1795658082:5.3 1795658497:5.2r
1795658957 5.0 1795659341:4.9 1795659873:5.0r
1795684120 5.5 1795684343:5.4 1795684945:5.5r
1795684965 5.2 1795685332:5.1 1795685676:5.2r
1795706803 5.7 1795707075:5.7 1795707897:5.7r
1795721588 5.1 1795721794:5.1 1795722651:5.1r
1795738020 5.1 1795738311:4.9 1795739200:5.1r
1795745600 5.0 1795746082:5.0 1795746886:5.0r
1795754675 5.0 1795754904:5.0 1795755778:5.0r
1795777345 4.9 1795777911:5.1 1795778253:4.8r,1797945470:4.9r
1795828662 5.1 1795829042:5.0 1795829523:5.1r
1795832705 5.2 1795832799:5.1 1795833447:5.2r
1795871707 6.7 1795872036:6.7 1795872293:6.7r
1795885804 5.5 1795886178:5.4 1795886897:5.5r
1795887029 5.0 1795887235:5.1 1795887039:5.2a,1795887166:4.7a,1795887247:4.7r,1795887760:5.0r
1795887494 5.2 1795887874:5.5 1795888531:5.2r
1795896812 5.1 1795896993:5.0 1795897598:5.1r
1795899807 5.2 1795900139:5.0 1795900896:5.2r
1795900365 5.1 1795900779:4.9 1795908628:5.0r,1797125962:5.1r
1795900464 5.2 1795900817:5.1 1795902764:5.1r,1797126420:5.2r
1795915850 5.4 1795916146:5.3 1795916732:5.4r
1795919279 5.1 1795919731:5.3 1795920265:5.1r
1795925649 5.1 1795925946:5.1 1795926558:5.1r
1795925831 5.0 1795926206:5.2 1795927091:5.0r
1795928064 5.0 1795928419:5.1 1795928838:4.9r,1797638186:5.0r
1795935115 5.3 1795935874:5.2 1796193850:5.3r
1795937699 5.3 1795938130:4.9 1795938709:5.3r
1795984147 5.2 1795984456:5.1 1795985216:5.2r
1795988899 5.0 1795989649:4.8 1795989784:4.9r,1796011286:5.0r
1796006910 5.1 1796007058:4.8 1796007899:5.1r
1796008061 7.4 1796008435:7.3 1796008770:7.4r
1796008370 5.8 1796009104:6.2 1796009708:6.0r,1797825055:5.8r
1796008690 5.3 1796009383:5.9 1796009607:5.4r,1797826468:5.3r
1796009706 5.4 1796010103:5.8 1796010264:5.6r,1797896518:5.4r
1796015905 5.0 1796016344:5.2 1796016531:5.5r,1796016895:5.0r
1796016110 5.5 1796016516:5.5 -
1796016118 5.3 - 1796016980:4.8r,1796019869:5.3r
1796019901 4.9 1796020353:5.1 1796020638:4.8r,1796021009:4.9r
1796021574 5.4 1796021964:5.6 1796022378:5.4r
1796022281 4.9 1796022717:5.2 1796022659:5.0r,1796023249:4.9r
1796022732 5.2 1796023158:5.3 1796023923:5.2r
1796024742 4.7 1796025258:5.1 1796025274:5.0r,1796025858:4.6r,1797932754:4.7r
1796034739 4.8 - 1796036121:5.0r,1797139048:4.8r
1796034839 5.3 1796035280:5.3 1796035867:5.3r
1796043196 5.2 1796043588:5.4 1796044148:5.1r,1796045005:5.2r
1796043599 5.0 1796044098:5.2 1796044709:5.0r
1796045759 6.8 1796046034:6.8 1796046273:6.8r
1796059527 4.7 1796059836:5.0 1796151673:4.7r
1796070258 5.2 1796070662:5.1 1796070583:5.5r,1796071296:5.2r
1796075556 5.0 1796076030:5.0 1796076388:5.0r
1796081377 4.8 1796081874:5.2 1796082403:4.8r,1796101074:4.9r,1796689222:4.8r
1796140781 4.8 1796141307:4.9 1796141323:5.1r,1796141579:4.8r
1796180245 5.2 1796180522:5.1 1796180286:3.7a,1796180302:4.8a,1796180324:5.1a,1796180336:5.2a,1796180400:5.1a,1796180411:5.2a,1796180495:5.3a,1796181102:5.2r
1796184644 4.8 1796185247:5.0 1796185737:4.8r
1796188155 4.8 1796188471:5.0 1796188256:5.1a,1796188325:4.9a,1796188355:4.8a,1796188713:4.8r
1796191363 5.3 1796191652:5.1 1796192293:5.3r
1796192916 5.1 1796193403:5.1 1796193328:5.0r,1796193920:5.1r
1796205702 5.0 1796206012:5.3 1796206758:5.1r,1797860801:5.0r
1796209650 5.2 1796209951:5.4 1796210490:5.2r
1796217465 5.0 1796217656:5.0 1796218404:5.0r
1796227177 5.3 1796227471:5.2 1796228181:5.2r,1797442386:5.3r
1796230264 5.1 1796230600:5.0 1796232563:5.1r
1796233512 5.0 1796233721:4.9 1796234497:5.0r
1796235621 5.1 1796236175:5.2 1796236508:5.1r
1796238344 5.1 1796238856:5.0 1796239560:5.1r
1796242030 5.4 1796242323:5.4 1796243135:5.4r
1796248061 4.9 1796248611:4.9 1796248498:5.4r,1796249122:4.9r
1796266625 5.6 1796267053:5.6 1796268161:5.6r
1796295588 5.7 1796295973:5.6 1796296208:6.0r,1796296516:5.7r
1796297528 5.3 1796297774:5.1 1796298552:5.3r
1796299301 5.4 1796299428:5.3 1796300392:5.4r
1796313791 4.9 1796314361:5.2 1796314993:4.9r
1796319771 5.0 1796320020:4.8 1796320814:5.0r
1796333875 4.8 1796334599:5.0 1796338991:4.9r,1797651225:4.8r
1796354601 5.4 1796354968:5.4 1796355250:5.1r,1796355626:5.4r
1796382427 5.1 1796384642:5.1 1796384372:5.1r
1796388444 5.3 1796388746:5.3 1796389630:5.3r
1796409030 5.0 1796409761:5.3 1796410225:5.0r
1796422557 6.4 1796422868:6.4 1796423445:6.4r
1796449776 6.0 1796450300:6.1 1796451000:6.1r,1797153174:6.0r
1796478959 4.9 1796479557:5.0 1796480309:4.9r
1796498557 4.8 1796500502:5.0 1796500216:4.8r
1796536998 5.6 1796537212:5.6 1796537753:5.6r
1796557228 4.9 1796557592:5.0 1796558990:4.8r,1797229990:4.9r
1796559693 5.5 1796559979:5.6 1796560601:5.6r,1797230481:5.5r
1796561258 5.2 1796562602:5.1 1796562381:5.2r
1796578437 5.2 1796578651:5.0 1796579623:5.3r,1796598934:5.2r
1796581884 5.0 1796582331:5.1 1796582817:5.0r
1796605725 5.0 1796605987:5.1 1796606655:5.0r
1796612427 4.9 1796612769:5.5 1796613332:4.9r
1796649135 5.0 1796649234:5.0 1796650006:5.0r
1796657000 4.7 1796657518:5.0 1796659254:4.7r
1796691825 5.0 1796692075:5.0 1796692736:5.0r
1796693331 5.0 1796693892:5.2 1796694368:5.0r
1796706372 5.1 1796706921:5.1 -
1796706725 4.9 1796707061:4.9 1796708078:5.0r,1797243198:4.9r
1796709357 5.0 1796709581:5.0 1796710326:4.9r,1797244456:5.0r
1796768030 5.1 1796768451:5.1 1796768955:5.4r,1796908273:5.1r
1796807334 5.1 1796807553:5.0 1796808458:5.1r
1796814438 5.3 1796814706:4.9 1796815109:5.3r
1796827745 5.9 1796828040:5.9 1796828775:5.9r
1796839283 5.0 1796839570:5.0 1796840537:5.0r
1796852504 5.1 1796852738:5.0 1796853612:5.1r
1796859949 5.0 1796860381:5.1 1796861182:5.0r
1796868457 5.1 1796868887:5.1 1796869631:5.1r
1796888382 4.9 1796889017:5.0 1796889192:4.9r
1796919733 5.1 1796919964:5.0 1796920864:5.1r
1796955427 5.0 1796955745:4.8 1796958022:5.0r
1796965244 5.2 1796965442:5.0 1796965296:4.8a,1796965342:5.1a,1796965429:5.2a,1796966208:5.2r
1796993902 5.0 1796994051:4.9 1796994794:5.0r
1796995200 5.1 1796995711:5.1 1796996174:5.1r
1797004409 5.0 1797004606:5.0 1797007327:5.0r
1797038431 5.0 1797038814:4.8 1797039503:5.0r
1797062360 4.8 1797062648:5.3 1797063281:4.8r
1797067667 5.0 1797067954:5.1 1797068565:4.9r,1797756358:5.0r
1797074241 5.2 1797074745:4.9 1797075248:5.2r
1797074438 5.5 1797074725:5.3 1797075312:5.4r,1797759643:5.5r
1797080949 5.2 1797081288:5.1 1797081892:5.1r,1797346255:5.2r
1797089722 4.9 1797090154:5.0 1797090635:4.9r
1797110549 4.8 1797111060:5.0 1797112334:4.8r
1797112323 5.0 1797112642:5.2 1797113004:5.3r,1797893278:5.0r
1797124554 5.0 1797124938:5.0 1797125434:5.0r
1797151146 5.1 1797151465:5.1 1797152166:5.1r
1797152131 5.0 1797152656:4.9 1797153842:5.0r
1797181982 4.8 1797182401:5.0 1797182984:4.8r
1797185712 5.1 1797186037:4.8 1797186821:5.1r
1797191144 5.4 1797191539:5.4 1797191786:5.5r,1797192148:5.4r
1797196400 5.4 1797196685:5.4 1797197330:5.4r
1797199418 5.0 1797199936:5.0 -
1797199790 5.1 1797200102:5.3 1797200679:5.2r,1797340025:5.1r
1797214163 5.1 1797214693:5.2 1797215360:5.2r,1797898210:5.1r
1797217677 4.9 1797218196:5.1 1797218776:4.9r
1797224158 5.1 1797224503:4.8 1797225125:5.1r
1797230489 4.9 1797231112:5.0 1797233065:4.9r
1797238597 4.8 1797239150:5.0 1797241167:4.8r
1797238838 4.8 1797239300:5.0 1797240142:4.8r
1797242903 5.7 1797243287:5.5 1797243809:5.7r
1797260004 5.2 1797260404:5.3 1797261048:5.2r
1797265252 5.0 1797267422:5.0 -
1797282204 4.8 1797282823:5.0 1797283263:4.8r
1797315717 5.3 1797316106:5.1 1797316696:5.3r
1797340311 4.9 1797340657:5.1 1797341390:4.9r
1797343917 5.2 1797344366:5.4 1797345109:5.2r
1797357126 4.8 1797357504:5.2 1797358701:4.8r
1797361947 5.3 1797362241:5.2 1797362980:5.3r
1797367855 5.0 1797368388:5.0 -
1797382848 5.7 1797383036:5.7 1797383349:5.7r
1797396797 5.0 1797397246:4.7 1797397856:5.0r
1797400789 5.4 1797401068:5.3 1797401879:5.4r
1797414426 5.0 1797414765:5.2 1797417847:5.0r
1797418439 5.2 1797418867:5.0 1797419752:5.2r
1797421896 4.9 1797422263:5.1 1797422876:4.9r
1797442046 4.8 1797442385:5.1 1797445320:4.8r
1797454167 4.9 1797454761:5.0 1797455521:4.9r
1797455582 5.7 1797455968:5.7 1797455942:5.7r
1797495527 5.0 1797496237:5.0 1797496571:5.0r
1797518217 5.1 1797518533:5.1 1797520312:5.1r
1797526394 5.0 1797526639:5.0 -
1797533840 4.8 1797534331:5.0 1797535678:4.8r
1797563481 5.2 1797563986:5.1 1797564286:5.2r
1797565523 5.2 1797565963:5.4 1797566493:5.2r
1797567695 4.8 1797567971:5.0 1797568480:4.8r
1797577608 5.9 1797577786:5.9 1797578759:5.9r
1797588803 4.8 1797589414:5.0 1797596440:4.8r
1797598485 7.1 1797598686:7.1 1797599526:7.1r
1797622975 5.5 1797623541:5.5 1797624219:5.5r
1797631883 5.0 1797632201:5.0 1797632990:5.0r
1797632892 5.6 1797633204:5.3 1797633841:5.6r
1797633497 5.1 1797633596:4.7 1797634337:5.1r
1797634813 5.0 1797635447:5.2 1797636732:5.0r
1797636092 4.9 1797636290:5.0 1797638212:4.9r
1797653551 5.3 1797653861:5.4 1797654667:5.3r
1797656206 5.5 1797656480:5.5 1797657264:5.5r
1797660181 5.7 1797660362:5.7 1797661075:5.7r
1797713599 4.7 1797714157:5.0 1797714845:4.7r
1797716182 5.8 1797716360:5.6 1797717354:5.8r
1797728418 5.8 1797728877:5.7 1797729391:5.8r
1797739263 4.9 1797740762:5.0 1797740632:4.9r
1797745694 4.9 1797745955:5.0 1797746726:4.9r
1797753670 4.9 1797754031:5.0 1797754607:4.9r
1797757005 5.4 1797757311:5.4 1797757933:5.4r
1797772165 5.2 1797772655:5.4 1797773372:5.2r
1797817725 4.9 1797818169:5.1 1797818807:4.9r
1797837791 5.0 - 1797841844:5.0r
1797856837 5.3 1797857063:5.3 1797857932:5.3r
1797879331 5.1 1797879681:4.9 1797880648:5.1r
1797886024 5.5 1797886441:5.1 1797886354:5.2r,1797886898:5.5r
1797902179 4.9 1797902797:5.2 1797903032:4.9r
1797931813 5.0 1797932044:5.0 1797933469:5.0r
1797961411 5.4 1797961646:5.4 1797962467:5.4r
1797970868 5.2 1797971371:5.5 1797972121:5.2r
```
