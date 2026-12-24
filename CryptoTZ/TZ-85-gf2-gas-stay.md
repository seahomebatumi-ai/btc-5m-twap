# TZ-85 — GF2's gate: in Kalshi's state gas markets, do the asks that still stand at an informed order's price, after GF1's one purchase, earn too? — the rule, the dates, two looks and the decisions fixed before any of those dates opened; read once seven of them have settled — no money, no key, no order

**Canonical filename:** `TZ-85-gf2-gas-stay.md`. The committed file takes this name and no other.

**Written 2026-12-24, and uploaded before the first of its dates has opened: that upload fixes the rule and the dates.
It is executed about a week later** — `EXECUTE TZ-85` from the hour §0.0 names, not before.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of prices no one has read.

**Required System Map revision:** `2026-12-24-a`, **or any later one**: this TZ waits a week, and the map moves meanwhile. The
map in force is asked for the anchors below and for the words `GF2's gate waits for TZ-85`; its table is compared with the
tree whole, whatever it has come to hold (§0.2), so that no merge and no map's upload has to wait for this TZ (CANON hard
rule 17).

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), each read in full: §0 and its table; §3, the
code table's rows of `research/tz56-k0-favourite.py` and `research/tz78-gf0-gas-follow.py`; §6, its rows `host`, `host
identity, for TZ host gates`, `git remote`, `disk`, `disk floors and caps, as each code reads them`, `memory`, `sandbox
limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit — destructive actions` and `harness —
background output`; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 167, 174, 228, 254, 267, 268, 270,
271, 290 — its parts (1) and (4) — and 291; §9, the row O18. **And of `CryptoTZ/TZ-78-gf0-gas-follow.md`, §1**, whose rule
this one extends.

**Host gate:** §0.3 — the capture host, for its interpreter, its forensic store and `gh`. No unit of it is read or
touched, and the Kalshi host is not reached.

**Written authorization (contract §10).** `api.elections.kalshi.com`, anonymously, by the instrument's five modes that
§5 names; `git` and `gh` for the branch, its pull request and the Release, and GitHub's public pages for the Release's
proof. No other host is asked for anything.

**Money: none. Time:** about forty minutes of wall clock, once it may begin. **No step is the Boss's** between his
`EXECUTE` and the report.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, subprocess, time
R = "/root/btc-5m-twap"
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open(R + "/SYSTEM-MAP.md", encoding="utf-8") as fh:
    text = fh.read()
rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", text, re.M)
said = subprocess.run(["git", "-C", R, "log", "-1", "--format=%ct", "origin/main", "--", "CryptoTZ/TZ-85-gf2-gas-stay.md"],
                      capture_output=True, text=True, check=True).stdout.strip()
d, dates = (int(said) + 39600) // 86400 * 86400 + 86400, []
while len(dates) < 7:
    dates += [d] * (time.strftime("%m-%d", time.gmtime(d)) not in ("12-26", "01-02"))
    d += 86400
ready, now = dates[6] + 54000, time.time()
why = []
if len(rev) != 1 or rev[0] < "2026-12-24-a" or "GF2's gate waits for TZ-85" not in text:
    why.append("MAP")
if now < ready:
    why.append("WAIT")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
stamp = lambda t, f="%Y-%m-%d": time.strftime(f, time.gmtime(t))
print("ready=%d %s; map %s; the first date %s, the seventh %s, settled by %s UTC, %s in Batumi; %d bytes free on /var/lib, "
      "5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (not why, " ".join(why), rev, stamp(dates[0]), stamp(
          dates[6]), stamp(ready, "%Y-%m-%d %H:%M"), stamp(ready + 14400, "%Y-%m-%d %H:%M"), free, mem, stamp(
              now, "%Y-%m-%dT%H:%M:%SZ")))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub не та версия SYSTEM-MAP.md: загрузите в корень
файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-85.»; `WAIT` — «Ещё рано: проверка
читает семь новых дней, и последний из них закроется ко времени, которое в строке названо батумским. Отправьте EXECUTE
TZ-85 после него.»; `ROOM` — «На сервере сейчас мало места или памяти: отправьте EXECUTE TZ-85 через час.» Then:

```
mkdir /root/tz85-work /root/tz85-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz85-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz85-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz85-gf2-gas-stay.py": "1722491b7a2e3d35ad991ad0fbc58939f9b1f97af01644cf2d536e3e1affdbe7",
        "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-85-gf2-gas-stay.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz85-gf2-gas-stay.py")
found = {"research/tz85-gf2-gas-stay.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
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
| `research/tz85-gf2-gas-stay.py`, Appendix A | 709 | 41,103 | `1722491b7a2e3d35ad991ad0fbc58939f9b1f97af01644cf2d536e3e1affdbe7` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Three lines, or BLOCKED; the last two files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz85-work/stage/research/tz85-gf2-gas-stay.py`, and **`I`** the same of `/root/tz85-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz85-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: `SELFTEST PASS: 67 of 67
checks`, `SELFTEST PASS: 45 of 45 checks`, `SELFTEST PASS: 21 checks of TZ-85's own` and `exit 0`, or BLOCKED. No
request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 against **the map in force** in
`/root/btc-5m-twap`: one revision string, `2026-12-24-a` or later; the words this TZ waits by; the six anchors, `A2`, `A4`,
`A5` and `A6` re-derived; the table's rows counted as the map's own sentence counts them, every `frozen` row equal to the
tree in lines, bytes and SHA-256. `FINGERPRINT PASS`, or BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, with `S` first set to the scratchpad directory the session's system prompt names, output
verbatim into `logs/03-host-gate.log`:

```
date -u; nproc; uptime -s; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S" | tee /root/tz85-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

TZ-78's own, for the same code over the same kind of set: **memory `157,499,106` bytes available**, TZ-56a's floor, above
every mode's peak in §5; **disk `4,361,691,000` bytes free** while anything is written and `5,661,691,000` at a mode's
start. The run writes under `150,000,000` bytes, the worktree's `33,000,000` among them.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-85*' 'refs/tags/tz-85*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's, or TZ-78's instrument's where its name stands before them.

### 1.1 What stands behind it

**GF1 buys once and stops.** GF0's rule, on which it was opened (TZ-78: EARN, 7 of 7 days, `+7.48` cents a contract), buys
one contract of a market and side the first time an ask at or under an informed order's price is met. **Its own records,
read by the Architect on 2026-12-24 for the first time (map §7 item 290), show what it leaves:** `139` purchases of two
event days settled, `118` won, `+14.51` USD — and at three purchases in four since the evening of 2026-12-22 the ask it
took held one contract, where a day before it held fifty. A larger order would therefore have met nothing. **But the ask
comes back:** a minute after GF1's own purchase it stood at the price paid or under it in one case in four on the event of
2026-12-23 and in one in twenty on that of 2026-12-24, after five minutes in half of them or more on both; and inside the
rule's own windows an ask at or under the informed order's price stood again for `25` minutes a side on the first and `14`
on the second, on the average, though GF1 had taken one.

**Explored, in sample, on 25 of the event days read already** — 2026-11-15, 2026-11-16, 2026-11-18, 2026-11-21,
2026-11-24 to 2026-11-30, 2026-12-03, 2026-12-06, 2026-12-10 and 2026-12-13 to 2026-12-23: a contract at every later
whole minute such an ask stood, ten a side at most with the first, made `+8.4` cents by days, t `6.69`, `24` of the
`25` above 0; `80` to `924` purchases a day, `25` USD a day on the average at one contract each. The one day below 0
opened on Thanksgiving Day (§1.3); without it `+9.3` cents, their deviation from day to day `4.3`. No term near these
turned it on the eight of them they were tried on — other windows, bands, delays, the second purchase or the tenth.
**None of it is evidence of the days to come, and one thing it cannot show at all:** what the market maker does to a
buyer who comes back. That is for a live unit's own fills (§1.7).

### 1.2 The rule (`stays`)

The markets, the orders, the signals, the window and the band are GF0's, word for word (TZ-78 §1; map §7 item 267): the
fifty series `KXAAAGASCD<state>`, five markets an event; a taker's order — the trades of one market at one instant and one
side, block trades out — of `10` contracts or more at an average price `p` in `[0.03, 0.97]` is a signal; its window runs
over the whole minutes from the first at least `120` s after it to `1,800` s after it, the side's next signal or the
close, whichever is first.

**At every whole minute of a window at which the quote standing shows an ask of that side in `[0.50, 0.95]` and at most
`p`, one contract is bought at that ask, until ten are held of the market and side**, and held to settlement. The first of
a side is GF0's purchase, the one GF1 makes; **the gate reads the second to the tenth alone** — what a new unit beside GF1
would add. A purchase's money is `1` where its side won, less its ask, less the taker's fee `0.07 · a · (1 − a)`. **Nothing
is bought on an event that opens on a holiday** (§1.3).

### 1.3 The dates (`first_date`, `dates_of`)

**The first is the first event date whose markets opened after this file's commit on `main`**, by GitHub's clock: an
event's markets open at 13:00 UTC on the day before its date, so a commit before 13:00 UTC on 2026-12-24 makes it
2026-12-25, and one from then to 13:00 UTC on 2026-12-26 makes it 2026-12-27. From it on, every date in order but the two
below: one for which the venue lists no market is passed over; one whose `250` markets are not all finalized ends the
list; sixteen at most. Every market listed is asserted to have opened after the commit. **The dates the first pass of
`dates` records are the run's**, whatever settles before a later pass.

**Two dates are left out by the calendar, their pages never asked for: 2026-12-26 and 2027-01-02, whose markets open on
Christmas Day and on New Year's Day** (`SKIPPED`). Of all the read days of §1.1 the one clear loss is the event dated
2026-11-27, opened on Thanksgiving Day: `−13.9` cents a contract, `−45.04` USD, one hour of that morning alone losing
`57`, when the informed orders paid for falls the pumps did not make on a holiday. One day proves nothing; the exception
is made before any date is read, costs the gate a day at most, and is the live unit's rule too. So an upload before 13:00
UTC on 2026-12-24 gives 2026-12-25, 2026-12-27 to 2026-12-31 and 2027-01-01.

**Seven whole dates or more, or nothing is read:** `NOT YET`, and §1.8 says how long the run waits.

**From the commit to this run no session computes this rule on those dates.** GF1's own record of them, which its audit
reads, is GF1's: it holds the first purchases and no later one.

### 1.4 The units, the looks and the reading (`reading_of`)

**A unit is a date with five such purchases or more**, its purchases' mean money a contract, exact. The units are taken in
date order, and read at most twice:

| look | units | one-sided critical t | its share of `1/400` |
|---|---|---|---|
| first | the first `7` | `4.5851830402086246767` | `3/1600` |
| second, where the first reads UNDECIDABLE and the units have come | the first `14` | `4.1013404820893139696` | `1/1600` |

**EARN** — the t of the units' means against `0` is at least the critical value. **NO EARN** — otherwise, where their t
against one cent is at most its negative. **UNDECIDABLE** — neither; and where fewer than seven units have come. The first
answer other than UNDECIDABLE stands. **The false-reading probability** is `1/400` an answer over both looks together,
where the day means are independent and normal — assumed, not measured, as in GF0. **The power** [modelled, a noncentral t]:
where the units' mean is `1.8` of their deviation, as GF0's were, `0.60` at the first look and `0.98` by the second; at
`2.1`, as explored without the holiday's event, `0.76` and above `0.99`.

### 1.5 The rehearsal

The event of 2026-12-23, read already, by this instrument from Kalshi's pages, against `EXPECTED`: the figures of the
Architect's own implementation, which goes minute by minute where the instrument goes signal by signal and shares no
function with it — `250` rows, `4,809` trades, none of them a block, `3,784` orders, `752` signals, `76` first
purchases, `518` after them, `432` won, `58970619/1000000` USD. **All nine equal, or BLOCKED.**

### 1.6 The decisions, fixed now

| `score`'s last line | what follows |
|---|---|
| **READING EARN …; GF2'S LIVE UNIT'S TZ COMES NEXT** | the live unit's TZ is written at once: this rule, one contract a purchase, on the Kalshi host from the Boss's main account beside GF1, its ceiling the Boss's — about `150` USD holds a day of it — its loss limit and its own reading by days fixed in that TZ |
| **READING NO EARN …; NOTHING IS BOUGHT AFTER THE FIRST; THE RULE CLOSES** | no unit; GF1 runs on as it is |
| **READING UNDECIDABLE …; NO UNIT ON THIS READING** | at fewer than `14` units, the second look by a TZ of its own on the same instrument and terms; at `14`, no unit, and the Architect decides on GF1's own reading |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts. **GF1 — its rule, its
size and its ceiling — is moved by none of these.**

### 1.7 What this gate cannot say

**What the maker does to a buyer who comes back**, and **how many contracts stand** at the later minutes: the quotes are
Kalshi's minute candles, which carry no size, and each purchase is counted as if the one before it had moved nothing. On
GF1's days the ask came back in five minutes in half the cases or more, so a live unit would make a part of these
purchases, a fifth to a half by the Architect's estimate; that the ones it makes earn as these do is the live unit's own
reading to show. **And one other trader doing the same takes the same asks.**

### 1.8 The outcomes of this run

| what is read | what follows |
|---|---|
| `ready=0` | nothing begins (§0.0) |
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable` or the bytes free, or after a line of the venue's refusals | the block again after an hour, once — `sleep 3600;` and the block unchanged, one background command: every mode goes on from its kept replies, and `dates` keeps the dates its first pass recorded; then **BLOCKED** |
| `B-RUN END exit=1 at dates` after `NOT YET` | a date has not settled whole, and no price has been read: the block again after an hour in the same way, three times at most; then **BLOCKED**, the lines quoted, and the Architect names the next hour |
| `B-RUN END exit=1` after any other `ASSERT` | **BLOCKED**, the line quoted; no result is set beside a price |
| B-RUN's process ends without its `END` line | the block again, once |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz85-gf2-gas-stay.py`, new, byte for byte Appendix A, on branch `tz-85-gf2-gas-stay`, then a pull request. Not
   merged by the Executor.
2. `CryptoReports/TZ-85-gf2-gas-stay-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-85-gf2-inputs` at the instrument's commit**, published and not the latest, its seven assets — **the named exemption to
items 5 and 6:** they carry the dates' prices and results, because a reading's inputs leave the host with it (CANON hard
rule 16).

**Host paths it may write:** `/root/tz85-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under §3.2
and §9 alone:** `/root/tz85-work/` with its worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written**: the instrument's hooks refuse it. Named
   exemptions, shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No page of the venue is asked by hand.**
5. **No result of the dates is set beside a price before their files are on disk under the SHA-256 `state.json` records,
   the rehearsal and the rebuild have passed, and the instrument's commit is on `origin`** — `score` asserts all of it
   (`tz78.label_gate`). **No price, trade or result of a single market of the dates is printed** but in `score`'s own lines,
   sums over a date or the set. This binds the Executor's own reads (map §7 item 118): no file under `run/`, `recensus/` or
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
git -C /root/btc-5m-twap worktree add -b tz-85-gf2-gas-stay /root/tz85-work/wt origin/main
install -m 0644 /root/tz85-work/stage/research/tz85-gf2-gas-stay.py /root/tz85-work/wt/research/tz85-gf2-gas-stay.py
git -C /root/tz85-work/wt add research/tz85-gf2-gas-stay.py
(cd /root/tz85-work/wt && sha256sum research/tz85-gf2-gas-stay.py research/tz78-gf0-gas-follow.py research/tz56-k0-favourite.py)
git -C /root/tz85-work/wt commit -m "TZ-85: GF2's gate - the asks that still stand after GF1's purchase - research/tz85-gf2-gas-stay.py"
git -C /root/tz85-work/wt diff --numstat origin/main HEAD
git -C /root/tz85-work/wt push -u origin tz-85-gf2-gas-stay; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-85-gf2-gas-stay
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz85-work/wt && { gh pr create --base main --head tz-85-gf2-gas-stay --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`.**

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz85-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz85-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz85-gf2-gas-stay.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the dates, the rehearsal, the markets, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz85-work && { s=0; for m in dates probe rehearse frame census recensus score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz85-gf2-gas-stay.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 60 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`dates`** (G-DATES) — this file's commit read from `origin/main`; each date's markets counted by their status, no price
  or result printed; the dates recorded: seven to sixteen.
- **`probe`** (G-PROBE) — one request an endpoint, of 2026-12-13, read already.
- **`rehearse`** (G-REHEARSAL) — §1.5's nine figures.
- **`frame`** and **`census`** (G-FRAME, G-CENSUS; TZ-78's) — the dates' markets with their results, then every trade and
  minute quote of each, every reply kept before it is used; a run ended early goes on from them.
- **`recensus`** (DETERMINISM; TZ-78's) — both files again from the kept replies alone, `2 of 2`.
- **`score`**, twice — `tz78.label_gate`, the units, the rule's line and the barred ones, which decide nothing, the looks,
  and **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's seven assets, their bytes and SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz85-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-85-gf2-gas-stay | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-85-gf2-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-85 GF2, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-85-gf2-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz85-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 7 of 7 … G-DOWNLOAD PASS: 7 of 7 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-85*' 'refs/tags/tz-85*'` into `logs/35-refs.log`.

---

## 4. The gates

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's three lines; the three self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-DATES** | seven dates or more, each `whole` or passed over as `none`, the first the first after the commit | `logs/33-run.log` |
| **G-PROBE** | `4 of 4` | the same |
| **G-REHEARSAL** | `9 of 9` figures equal | the same |
| **G-FRAME, G-CENSUS** | every date's `250` markets; every row's trades and quotes | the same |
| **DETERMINISM** | `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | §1.4's — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s lines `LOOK …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `7 of 7` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone: it loads TZ-78's committed instrument by its SHA-256, which loads TZ-56a's by its own,
gives both this TZ's tree, branch, tag and number, and adds the later purchases (`stays`), the dates, the looks, their
modes and a fingerprint that takes the map in force. The frame, the census, the orders, the signals, the quotes, the
money, `label_gate`, `verify`, `reclaim` and both audit hooks are the loaded files' own. **Five modes ask the venue:**
`dates`, `probe`, `rehearse`, `frame` and `census`; no other may.

**Its self-test** runs TZ-56a's `67` checks and TZ-78's `45`, then `21` of its own: no name of TZ-78's tree left
standing; the rule on literals; **`400` drawn markets on which its first purchase is TZ-78's own `follow`'s and all of
them a second implementation's, minute by minute**; the looks and their critical values; the dates, a date never listed, a
date not settled, a market opened before the commit; the map in force, later, short of an anchor, miscounted; the
requests and the opens by mode; the order of the passes; the books on TZ-78's synthetic world. **Each of `40` defects
put back one at a time fails it.**

**Every block of §0 to §9, verbatim from this file, ran on a double of the capture host:** this file committed there
on 2026-12-13, so that its seven dates are TZ-78's, 2026-12-14 to 2026-12-20, whose kept replies stand in for the
venue; the probe's and the rehearsal's replies are the venue's own, asked for by the same code on 2026-12-24, `9 of 9`
figures equal. The reading there is the exploration's own — EARN, `1,480` purchases, `+8.61` cents, t `5.675314` — and
the whole run ends `RECLAIM PASS`, `tz85-work exit=1`. **A double of its own for each refusal and each reading:**
every word of `ready=0`, an upload at 11:30 UTC on 2026-12-24 giving the dates 2026-12-25 to 2027-01-01 and one at
13:00:00 those of 2026-12-27 to 2027-01-03, the two holidays' left out; the work tree there already; a second file of
the number, closed by §9 with `I0`; six dates settled, `NOT YET`; a date never listed; more dates settled by a second
pass, the first's kept; `score` before its passes, and with the commit not on `origin`; the census killed and run
again; every answer turned, NO EARN; a quarter of them, UNDECIDABLE. **At the upper bound,** sixteen dates each as
busy as 2026-12-23 — `4,000` rows, `76,943` trades — every mode's peak stayed under `67,000,000` bytes, the tree under
`101,000,000` and the Release under `20,100,000`.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `selftest`, `fingerprint`, `number` | 0 | seconds |
| `dates` | 3 a date, `48` at most | under 1 min |
| `probe`, `rehearse` | 4, and about `330` | under 5 min |
| `frame` | about `50` | under 2 min |
| `census` | about `286` a date: `2,000` at seven dates, `4,600` at sixteen | 9 min at seven dates, as TZ-78's took on this host, 20 at sixteen; its own fail-fast projects from the first date and BLOCKS above `7,200` s |
| `recensus`, `score` ×2, `pack` ×2 | 0 | under 4 min in all |
| `verify` | 2 API, 7 downloads | under 2 min; the assets under `25,000,000` bytes |

No check reaches `3,600` s of compute.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; three lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `67 of 67`, `45 of 45` and `21` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision …; anchors 6 of 6, 4 re-derived; … rows, frozen N of N equal`, the revision `2026-12-24-a` or later | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's three hashes; one file on the branch, its line count and `0`; the pull request opened | yes |
| V6 | B-RUN | every gate of §4's from G-DATES to DETERMINISM PASS, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s dates | every date recorded by `dates` printed, in order, each with its purchases and whether it is a unit | read |
| V8 | §3.4 | `upload exit=0`; `7 of 7` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `100,000,000`; `refused by the hooks 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz85-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.6;
the purchases, their money a contract, by day and in all; his next action. In `## 2. Measurements`: the dates' lines, the
rehearsal's, the frame's and the census's, and `score`'s every line, whole, the barred under their own heading. In `## 4.
Gate`: §4's table filled from the logs, and **§1.8's row the run took**. Every figure is quoted from a line the instrument
printed (map §7 item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-85-gf2-gas-stay-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz85-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz85-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz85-gf2-gas-stay.py reclaim /root/tz85-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz85-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz85-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz85-work/wt && rm -rf /root/tz85-work && test -e /root/tz85-work; echo "tz85-work exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz85-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-24 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-85-gf2-gas-stay.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number`, `fingerprint` and `dates`; the files of the map's table, `119` rows on revision `2026-12-24-a`, read by `fingerprint`; `research/tz78-gf0-gas-follow.py` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes; `CryptoTZ/TZ-78-gf0-gas-follow.md`, read by the Executor; `research/tz85-gf2-gas-stay.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's fourteen modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `run/`, `recensus/`, `rehearsal/`, `release/` and the state's files; the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`. **By content class:** prices, trades and results enter `run/`, `recensus/`, `rehearsal/` and `release/` — items 5 and 6, the Release their named exemption; `dates` prints counts by status, `frame` and `census` counts by date, `score` sums over a date or the set |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** the revision's least value, the anchors and the count sentence's form — map §0; `31612203008` and `e3975b5d…` — map §6; `67`, `45` and the two floors — TZ-78's report and its instrument; GF0's `7.48` cents and 7 of 7 days — TZ-78's report. **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendix as §0.1's own script extracts it; `EXPECTED`'s nine figures — the Architect's own program, minute by minute over his own copy of the venue's pages, no function of the instrument's in it; the two critical t's — `mpmath` at 60 digits, their tails equal to `3/1600` and `1/1600` to 1e-20; the powers — `scipy`'s noncentral t. **The appendix's own:** `21` and `40`, seven assets. **No expectation depends on a quantity this TZ measures:** the dates, their purchases and their money are read, none expected |
| **C3** | shape of every diff | `research/tz85-gf2-gas-stay.py` and the report — new, each absent at `9a0b4c4` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, each taken at the upper bound: sixteen dates, every one as busy as 2026-12-23, the busiest whole event read — `4,000` rows, `76,943` trades, `60,540` orders. `census`: `4,576` requests, twenty minutes at TZ-78's rate on this host, `1,963` in `515` s; the computing alone, on the double, `29` s for `census`, `12` for `recensus`, `9` for `score`, `2` for `pack`. The largest peak under `66,500,000` bytes, `recensus`'s, against the floor's `157,499,106`; under `100,300,000` bytes on disk against the `150,000,000` §0.4 allows. The self-test runs its fixed worlds; `fingerprint` the table's files and the map. The one fail-fast bound, the census's `7,200` s, is TZ-78's own, projected from the first date. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived by a script over the assembled file: `12` blocks; three staged files; ten steps in B-RUN, eight modes; seven assets; §0.3's six conditions; §1.4's two looks, §1.6's three rows, §1.8's seven, §4's eight, §7's ten; `21` checks and `40` defects; §1.5's nine figures. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` and §5's peaks — each mode's own process; `MemAvailable` and free space — the capture host; a unit — the second to the tenth purchases of every market and side of one date; the looks — the first seven units, then the first fourteen; the barred lines — the same dates under the term each names; §1.1's figures — two events of GF1's own record, and the events it lists |
| **C7** | every signature and every behaviour | **Read at `9a0b4c4`, `research/tz78-gf0-gas-follow.py`:** `def signals_of(orders, min_order=MIN_ORDER)` (413), `return [o for o in orders if o[2] >= min_order and P_LO <= o[3] <= P_HI]`; `def standing(qs, keys, m)` (424) and `def ask_of(q, side)` (430); `def follow(orders, quotes, close_us, min_order=MIN_ORDER, a_lo=A_LO, a_hi=A_HI, wait_s=WAIT_S)` (435), its `end` the least of `t + wait_s * US`, `close_us` and `sig[i + 1][0]`, its first minute `-(-(t + DELAY_S * US) // (60 * US)) * 60`; `def money(side, label, a)` (465); `def look_reading(means, t_crit, delta=DELTA)` (588), `"EARN" if earn else "NO EARN" if no_earn else "UNDECIDABLE"`; `def unit_means(by_day, days)` (653), `len(by_day[d]) >= MIN_FILLS`, `MIN_FILLS = 5`; `def mode_frame()` (831), whose `MIN_UNITS` `5` whole days §1.3's seven exceed; `def mode_census()` (856), its fail-fast `CENSUS_MAX_S = 7200`; `def mode_recensus()` (880), `assert ok == 2`; `def label_gate(st)` (900), `assert remote == [head] and mine == committed`. **`research/tz56-k0-favourite.py`:** `class Net` (488), one request at a time, `TRIES` `20`; `def write_once(path, data)` (296), a second run's bytes the first's; `def mode_number()` (1324), `def mode_scratch(own)` (1383), `def mode_verify()` (1687), `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `stays` (138), `reading_of` (189), `first_date` (235), `state_of` (251), `dates_of` (265), `recorded` (280), `map_reading` (293), `mode_score` (386), `mode_pack` (417) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-24-a`; each §6 row by its name; §0, §3's rows and §9's O18; TZ-78 §1; contract §1, §2, §4, §5, §8 to §10; CANON hard rules 2, 5, 11, 13, 15, 16 and 17, PART II, PART III and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 270 — `reclaim`'s log beside the tree: §9; item 254 — no block waits in the foreground: §1.8 and §3.3; item 124 — every paste appends under a `date -u` line; item 290 (4) — the gate reads the asks displayed at the rule's own instants: §1.2. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` and `shellcheck` 0.12.0 over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5), the venue, GitHub's API, its downloads and `gh` stood in; none recorded unrun |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** when this file reaches `main`, and with it the dates — `first_date` over the commit's own instant, §0.0's
`WAIT` and G-DATES; **(2)** that the seven dates settle whole by the hour §0.0 names — `NOT YET` and §1.8's third row;
**(3)** the map in force a week from now — `fingerprint` and §0.0's `MAP`; **(4)** the host's room and memory — §0.0 and
§0.3; **(5)** GitHub's own API, which refuses this session — §4's last row; **(6)** whether the classifier lets the
Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz85-gf2-gas-stay.py`, the instrument, byte for byte

```python file=research/tz85-gf2-gas-stay.py
#!/usr/bin/env python3
"""TZ-85 - GF2's gate: on Kalshi's fifty state gas markets, do the asks that STILL stand at or under an informed order's
price, minute after minute after GF0's rule has made its one purchase, earn after the taker's fee, held to settlement, by
days - on dates whose markets had not opened when this file was committed? GF1 buys one contract the first time such an
ask is met and never again; on the days read before this file was written the same ask stood for ten to twenty-five
minutes more. The signals, the window, the band and the quotes are GF0's, whose committed instrument,
research/tz78-gf0-gas-follow.py, is loaded by its SHA-256 and executed as it stands; this file adds the later purchases,
the dates, two looks and the reading.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-85
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-78's, then this file's own; no request
    dates           the gate's dates: from the first whose markets opened after this TZ's commit on main, every one
                    settled whole; the venue's states alone are read, no price, no result printed
    probe           one live request per Kalshi endpoint the run reads, of 2026-12-13, read already
    rehearse        2026-12-23, read already, against the figures of the Architect's own implementation (G-REHEARSAL)
    frame census    the dates' markets, their orders and quotes, every reply kept (G-FRAME, G-CENSUS)
    recensus        both again from the kept replies alone, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com, anonymously, in dates, probe, rehearse, frame and census; GitHub's in verify; git
against origin. It writes under /root/tz85-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert
of the mode held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-85-gf2-gas-stay.md; the TZ is the specification.
"""

import bisect
import collections
import contextlib
import hashlib
import json
import os
import re
import resource
import shutil
import sys
import time
import types
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz85: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz85-gf2-gas-stay.py"
GF0 = ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c")
WORK = "/root/tz85-work"


def load():
    """TZ-78's committed instrument, executed from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, GF0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == GF0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, GF0[1])
    mod = types.ModuleType("tz78")
    mod.__file__ = path
    sys.modules["tz78"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


g = load()
k0, out, was, DAY, US = g.k0, g.out, g.WORK, g.DAY, g.US


def moved(value):
    """A path of TZ-78's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


NAMES = ("UA", "HEADERS", "NUMBER", "OWN_TZ", "PYFILE", "BRANCH", "TAG", "MAP_REVISION", "MAP_ROWS")
THEIRS = {name: getattr(g, name) for name in NAMES}
OURS = {"UA": "btc-5m-twap-tz85", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz85"}), "NUMBER": "TZ-85-",
        "OWN_TZ": "CryptoTZ/TZ-85-gf2-gas-stay.md", "PYFILE": PYFILE, "BRANCH": "tz-85-gf2-gas-stay",
        "TAG": "tz-85-gf2-inputs", "MAP_REVISION": "2026-12-24-a", "MAP_ROWS": THEIRS["MAP_ROWS"]}
for _name, _value in list(vars(g).items()):
    if isinstance(_value, str) and moved(_value) != _value:
        setattr(g, _name, moved(_value))


def settle(names):
    """TZ-78's instrument, TZ-56a's under it and TZ-78's own table of TZ-56a's names, at `names`."""
    for name, value in names.items():
        setattr(g, name, value)
        if name != "PYFILE":
            setattr(k0, name, value)
            g.K0_SET[name] = value


for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
    setattr(k0, _name, moved(_value))
settle(OURS)
g.MODES += ("dates",)
g.K0_MODE["dates"] = "frame"
g.NET["dates"] = g.VENUE_HOSTS

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

ANCHOR = "GF2's gate waits for TZ-85"      # the words of the map in force that say this TZ has not run
MOST = 10                    # contracts a market and side: GF0's purchase, the first, and nine more
LOOKS = ((7, "4.5851830402086246767", Fr(3, 1600)),        # units, the one-sided critical t, its share of 1/400: mpmath at
         (14, "4.1013404820893139696", Fr(1, 1600)))       # 60 digits, rounded up at the 20th (TZ-85 section 1.4)
MAX_DATES = 16               # dates read at most: the second look's units, and two that are not units
OPENS = 13 * 3600            # an event's markets open at 13:00 UTC on the day before its date
SKIPPED = (1798243200, 1798848000)         # 2026-12-26 and 2027-01-02, opened on Christmas Day and on New Year's Day:
#                              no date of the gate and never read here (TZ-85 section 1.3)
REH_DAY = 1797984000         # 2026-12-23 00:00:00 UTC, the rehearsal's event date, read already (map section 5)
# the variants, over the same dates, deciding nothing: name, the first purchase counted, the last, and other terms
VARIANTS = (("the rule", 2, MOST, {}),
            ("the first alone, GF0's rule", 1, 1, {}),
            ("the first to the tenth", 1, MOST, {}),
            ("the second to the fifth", 2, 5, {}),
            ("the second to the thirtieth", 2, 30, {}),
            ("one each fifth minute", 2, MOST, {"every": 5}),
            ("a signal of the other side ends it", 2, MOST, {"turn": True}),
            ("signals of 5 or more", 2, MOST, {"min_order": Fr(5)}),
            ("asks from 0.30", 2, MOST, {"a_lo": Fr(3, 10)}))
# the Architect's own implementation over the same public pages, none of this file's functions in it (TZ-85 section 1.5)
EXPECTED = {"rows": 250, "trades": 4809, "blocks": 0, "orders": 3784, "signals": 752, "first": 76, "purchases": 518,
            "won": 432, "money": "58970619/1000000"}
DECISIONS = {"EARN": "GF2'S LIVE UNIT'S TZ COMES NEXT", "NO EARN": "NOTHING IS BOUGHT AFTER THE FIRST; THE RULE CLOSES",
             "UNDECIDABLE": "NO UNIT ON THIS READING"}


# ---- the rule: GF0's windows, and every later whole minute at which the ask still stands (TZ-85 section 1.2) ----------


def stays(orders, quotes, close_us, most=MOST, min_order=g.MIN_ORDER, a_lo=g.A_LO, a_hi=g.A_HI, every=1, turn=False):
    """One market's purchases, a side at most `most`: for each side, its signals in time order; for each, the whole
    minutes of GF0's window - the first at least DELAY_S after it, to the earliest of WAIT_S after it, the side's next
    signal and the close; at each, where the ask of the quote standing lies in [a_lo, a_hi] and is at most the signal's
    price, one contract at it. The first of a side is TZ-78's follow's. `every`: minutes between two purchases of a side
    at the least; `turn`: a signal of the other side ends a window too. Returns {side: [[minute, ask, the signal's
    instant, its price]]}. Pure."""
    qs = g.quote_index(quotes)
    keys = [q[0] for q in qs]
    signals, bought = g.signals_of(orders, min_order), {}
    for side in ("yes", "no"):
        mine = [o for o in signals if o[1] == side]
        others = [o[0] for o in signals if o[1] != side] if turn else []
        got = bought[side] = []
        for i, (t, _s, _n, p) in enumerate(mine):
            ends = [t + g.WAIT_S * US, close_us] + [o[0] for o in mine[i + 1:i + 2]] + \
                others[bisect.bisect_right(others, t):][:1]
            m = -(-(t + g.DELAY_S * US) // (60 * US)) * 60
            while m * US <= min(ends) and len(got) < most:
                q = g.standing(qs, keys, m)
                if q is not None and (not got or m >= got[-1][0] + 60 * every):
                    a = g.ask_of(q, side)
                    if a_lo <= a <= a_hi and a <= p:
                        got.append([m, a, t, p])
                m += 60
    return bought


def records(path):
    """The census's records one at a time, their orders and quotes exact again."""
    with open(path, "rb") as fh:
        for line in fh:
            r = json.loads(line)
            yield r["day"], r["ticker"], [[o[0], o[1], g.fr_of(o[2]), g.fr_of(o[3])] for o in r["all_orders"]], \
                [(e, None if b is None else g.fr_of(b), None if a is None else g.fr_of(a)) for e, b, a in r["quotes"]]


def books(frame_path, census_path, days, variants=VARIANTS):
    """Each variant's purchases by date, from one pass over the census and the frame's results: {name: {day: [(ticker,
    side, minute, ask, money)]}}. Exact."""
    rows = {r["ticker"]: (r["label"], r["close_us"]) for r in g.read_rows(frame_path)}
    made = {v[0]: {d: [] for d in days} for v in variants}
    for day, ticker, orders, quotes in records(census_path):
        assert day in days, "a row outside the dates"
        label, close = rows[ticker]
        for name, first, last, terms in variants:
            for side, got in stays(orders, quotes, close, most=last, **terms).items():
                made[name][day] += [(ticker, side, m, a, g.money(side, label, a)) for m, a, _t, _p in got[first - 1:]]
    return made


def reading_of(by_day, days):
    """The looks in their order over the units - the dates with MIN_FILLS purchases or more, in date order: at each look
    the units have reached, TZ-78's look_reading of the first of them, against 0 and against one cent; the first answer
    other than UNDECIDABLE stands. Returns (the reading, the units, [(units, reading, mean, s^2, critical t)]). Pure."""
    ud, means = g.unit_means(by_day, days)
    looks, said = [], "UNDECIDABLE"
    for n, crit, _share in LOOKS:
        if len(ud) < n or said != "UNDECIDABLE":
            break
        said, m, s2 = g.look_reading(means[:n], crit)
        looks.append((n, said, m, s2, crit))
    return said, ud, looks


def line_of(by_day, days):
    """A variant's figures over the dates. Pure."""
    ud, means = g.unit_means(by_day, days)
    rows = [f for d in days for f in by_day[d]]
    doc = {"purchases": len(rows), "won": sum(f[4] > 0 for f in rows), "units": len(ud),
           "a_day": g.dec(Fr(len(rows), len(days)), 1), "cost_a_day": g.dec(sum((f[3] for f in rows), Fr(0)) / len(days), 2),
           "money_a_day": g.dec(sum((f[4] for f in rows), Fr(0)) / len(days), 2)}
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update(mean=g.dec(m, 6), t=g.t_text(m, s2, len(ud)), above_0=sum(x > 0 for x in means))
    return doc


def score_doc(frame_path, census_path, days):
    """The reading's document: each date's purchases, their money and whether it is a unit; the looks; the variants."""
    made = books(frame_path, census_path, days)
    mine = made[VARIANTS[0][0]]
    said, ud, looks = reading_of(mine, days)
    return {"dates": [g.iso(d) for d in days], "units": [g.iso(d) for d in ud], "reading": said,
            "looks": [{"units": n, "reading": r, "mean": g.fr_text(m), "mean_12": g.dec(m), "t": g.t_text(m, s2, n),
                       "t_cent": g.t_text(m - g.DELTA, s2, n), "t_crit": crit} for n, r, m, s2, crit in looks],
            "by_date": {g.iso(d): {"purchases": len(mine[d]), "won": sum(f[4] > 0 for f in mine[d]),
                                   "money": g.fr_text(sum((f[4] for f in mine[d]), Fr(0))), "unit": d in ud,
                                   "list": [[f[0], f[1], f[2], g.fr_text(f[3]), g.fr_text(f[4])] for f in mine[d]]}
                        for d in days},
            "barred": {v[0]: line_of(made[v[0]], days) for v in VARIANTS}}


# ---- the dates: fixed by this TZ's commit, not by a hand (TZ-85 section 1.3) ------------------------------------------


def first_date(commit):
    """The first event date, none of SKIPPED, whose markets open after the instant `commit`. Pure."""
    d = commit - commit % DAY
    while d - DAY + OPENS <= commit or d in SKIPPED:
        d += DAY
    return d


def tickers_of(d):
    return ["%s-%s-%s" % (s, g.day_tag(d), b) for s in g.SERIES for b in g.BINS]


def state_url(tickers):
    return g.KALSHI + "/markets?" + urllib.parse.urlencode([("tickers", ",".join(tickers)), ("limit", 1000)])


def state_of(d, commit, get):
    """A date's state: "none" where the venue lists no market of it; "whole" where it lists its 250, each finalized;
    "open" otherwise - and its markets by status. A listed market that opened before the commit is a failed assert."""
    want, seen = tickers_of(d), collections.Counter()
    for i in range(0, len(want), g.GROUP):
        ask = want[i:i + g.GROUP]
        ms = k0.jloads(get(state_url(ask)))["markets"]
        assert len({m["ticker"] for m in ms}) == len(ms) and {m["ticker"] for m in ms} <= set(ask), "markets not asked"
        assert all(k0.us_of(m["open_time"]) > commit * US for m in ms), "BLOCKED: %s opened before the rule" % g.iso(d)
        seen.update(m["status"] for m in ms)
    n = sum(seen.values())
    return "none" if n == 0 else "whole" if dict(seen) == {"finalized": g.MARKETS_A_DAY} else "open", dict(seen)


def dates_of(commit, get, now, say):
    """The gate's dates: from the first whose markets opened after the commit, in order - one of SKIPPED passed over
    unasked, one the venue never listed too - to the last before the first that is not settled whole, MAX_DATES at
    most."""
    got, d = [], first_date(commit)
    while len(got) < MAX_DATES and d <= now:
        state, seen = ("skipped", "opened on a holiday") if d in SKIPPED else state_of(d, commit, get)
        say("date %s: %s, %s" % (g.iso(d)[:10], state, seen))
        if state == "open":
            break
        got += [d] * (state == "whole")
        d += DAY
    return got


def recorded(kept, new):
    """The dates a run reads: those its first pass recorded, whatever has settled since; a later pass finds the same
    commit and the same dates before any other. Pure."""
    if kept is None:
        return new
    n = len(kept["days"])
    assert (new["sha"], new["days"][:n]) == (kept["sha"], kept["days"]), "BLOCKED: the dates moved between two reads"
    return kept


# ---- modes -----------------------------------------------------------------------------------------------------------


def map_reading(text):
    """The map in force: (its revision; whether it is MAP_REVISION or later, says this TZ waits, holds the anchors, and
    counts its own rows as its words do; its rows). Pure."""
    rev = re.findall(r"^\*\*Revision string:\*\* `(\d{4}-\d\d-\d\d-[a-z])`$", text, re.M)
    rows = k0.ROW.findall(text)
    said = re.findall(r"^\*\*This revision's table holds (\d+) rows — (\d+) `frozen`, (\d+) `tracked`, (\d+) `reported`",
                      text, re.M)
    n = [sum(r[3] == s for r in rows) for s in ("frozen", "tracked", "reported")]
    good = len(rev) == 1 and rev[0] >= OURS["MAP_REVISION"] and ANCHOR in text and \
        dict(k0.ANCHOR_ROW.findall(text)) == k0.ANCHORS and said == [tuple(map(str, [len(rows)] + n))]
    return rev, good, rows


def mode_fingerprint():
    path = os.path.join(k0.PRIMARY, "SYSTEM-MAP.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    rev, good, rows = map_reading(text)
    out("SYSTEM-MAP.md %d lines sha256 %s, revision %s; the least this TZ asks %s" % (
        text.count("\n"), g.sha256_file(path), rev, OURS["MAP_REVISION"]))
    assert good, "BLOCKED: the map in force is not one this TZ can run against"
    for k, rel in sorted(k0.ANCHOR_FILES.items()):
        h = g.sha256_file(os.path.join(k0.PRIMARY, rel))[:12]
        assert h == k0.ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, k0.ANCHORS[k])
    frozen = 0
    for rel, lines, size, state, sha in rows:
        with open(os.path.join(k0.PRIMARY, rel), "rb") as fh:
            blob = fh.read()
        got = (blob.count(b"\n"), len(blob), g.sha256_bytes(blob))
        if state == "frozen":
            want = (int(lines.replace(",", "")), int(size.replace(",", "")), sha)
            assert got == want, "BLOCKED: frozen row %s: %r, the map %r" % (rel, got, want)
            frozen += 1
        out("%-48s %6d lines %8d bytes %s %s%s" % (rel, got[0], got[1], got[2], state, " equal" * (state == "frozen")))
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, %d re-derived; %d rows, frozen %d of %d equal" % (
        rev[0], len(k0.ANCHOR_FILES), len(rows), frozen, frozen))


def commit_of():
    """The instant of the last commit on origin/main that touched this TZ's text, by GitHub's clock."""
    said = g.git("log", "-1", "--format=%ct %H", "origin/main", "--", OURS["OWN_TZ"], tree=k0.PRIMARY).split()
    assert len(said) == 2, "BLOCKED: no commit of %s on origin/main" % OURS["OWN_TZ"]
    return int(said[0]), said[1]


def mode_dates():
    g.floor_check()
    commit, sha = commit_of()
    net, now = k0.Net(), time.time()
    out("this TZ on main since %s, commit %s; the first date %s" % (g.utc(commit), sha, g.iso(first_date(commit))[:10]))
    got = dates_of(commit, net.get, now, out)
    assert len(got) >= LOOKS[0][0], "NOT YET: %d dates settled whole, %d needed" % (len(got), LOOKS[0][0])
    st = g.load_state()
    st["dates"] = recorded(st.get("dates"), {"commit": commit, "sha": sha, "days": got, "lo": got[0], "hi": int(now)})
    g.save_state(st)
    days = st["dates"]["days"]
    out("G-DATES PASS: %d dates, %s to %s" % (len(days), g.iso(days[0])[:10], g.iso(days[-1])[:10]))


def set_dates(need=()):
    """TZ-78's modes pointed at the recorded dates; the passes a mode needs asserted first."""
    st = g.load_state()
    for key in ("dates",) + tuple(need):
        assert key in st, "BLOCKED: no pass of %s recorded" % key
    g.DAYS = tuple(st["dates"]["days"])
    g.LIST_MIN, g.LIST_MAX, g.NOT_BEFORE = st["dates"]["lo"], st["dates"]["hi"], st["dates"]["days"][-1]
    return st


def figures_of(s, root, day):
    made = books(os.path.join(root, g.FRAME), os.path.join(root, g.CENSUS), (day,))
    f = made[VARIANTS[0][0]][day]
    return {"rows": s["rows"], "trades": s["trades"], "blocks": s["blocks"], "orders": s["orders"], "signals": s["signals"],
            "first": len(made[VARIANTS[1][0]][day]), "purchases": len(f), "won": sum(x[4] > 0 for x in f),
            "money": g.fr_text(sum((x[4] for x in f), Fr(0)))}


def mode_rehearse():
    """G-REHEARSAL: 2026-12-23, read already, by this file from Kalshi's pages, against EXPECTED."""
    g.floor_check()
    s = g.phase((REH_DAY,), REH_DAY, REH_DAY + DAY, g.REH, True, "rehearsal")
    got = figures_of(s, g.REH, REH_DAY)
    equal = sum(got[k] == EXPECTED[k] for k in EXPECTED)
    for k in EXPECTED:
        out("G-REHEARSAL %-10s %s, the Architect's %s: %s" % (k, got[k], EXPECTED[k],
                                                             "equal" if got[k] == EXPECTED[k] else "DIFFERENT"))
    assert equal == len(EXPECTED), "BLOCKED: G-REHEARSAL %d of %d" % (equal, len(EXPECTED))
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "figures": got}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (equal, len(EXPECTED)))


def mode_score():
    """The looks over the units, and the variants; written once, a second run asserting the same bytes."""
    st = set_dates(("rehearse", "recensus"))
    g.label_gate(st)
    doc = score_doc(os.path.join(g.RUN, g.FRAME), os.path.join(g.RUN, g.CENSUS), g.DAYS)
    for d, u in doc["by_date"].items():
        out("date %s: %d purchases after the first, %d won, money %s at one contract each%s" % (
            d[:10], u["purchases"], u["won"], g.dec(g.fr_of(u["money"]), 4), "" if u["unit"] else " - not a unit"))
    for v, x in doc["barred"].items():
        out("%s %s: %s" % ("RULE" if v == VARIANTS[0][0] else "barred", v, json.dumps(x, sort_keys=True)))
    for x in doc["looks"]:
        out("LOOK at %d units: mean %s a contract, t %s against 0, %s against one cent, critical %s: %s" % (
            x["units"], x["mean_12"], x["t"], x["t_cent"], x["t_crit"], x["reading"]))
    k0.write_once(os.path.join(g.RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("READING %s %s, %d units come; %s" % (doc["reading"], "at the look of %d units" % doc["looks"][-1]["units"]
                                             if doc["looks"] else "with no look made", len(doc["units"]),
                                             DECISIONS[doc["reading"]]))


def release_plan():
    """(asset name, source path, whether it is gzipped here). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz85-frame.jsonl.gz", os.path.join(run, g.FRAME), True),
            ("tz85-census.jsonl.gz", os.path.join(run, g.CENSUS), True),
            ("tz85-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz85-raw-census.jsonl.gz", os.path.join(run, g.RAW_CENSUS), False),
            ("tz85-score.json", os.path.join(run, "score.json"), False),
            ("tz85-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), False),
            ("tz85-rehearsal-raw-census.jsonl.gz", os.path.join(reh, g.RAW_CENSUS), False)]


def mode_pack():
    st = set_dates(("rehearse", "recensus"))
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, zipped in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if zipped:
            k0.gz_file_once(src, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-40s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-85, GF2's gate on Kalshi's state gas markets, the events dated %s to %s: the frame, the census of their orders "
        "and quotes, every reply of the venue they rest on, the score, and the rehearsal's replies of 2026-12-23. "
        "Instrument research/%s at %s, over research/%s. Every reply is one gzip member of one JSON line.\n" % (
            g.iso(g.DAYS[0])[:10], g.iso(g.DAYS[-1])[:10], PYFILE, commit, GF0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (
        len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


@contextlib.contextmanager
def as_tz78():
    """TZ-78's own number, names and headers, for its self-test alone, which asserts them; this TZ's again after."""
    settle(THEIRS)
    try:
        yield
    finally:
        settle(OURS)


def slow_stays(orders, quotes, close_us, most, every=1, turn=False):
    """The same purchases found minute by minute instead of signal by signal, for the self-test's comparison: at each
    whole minute the last signal before it, and whether its window holds the minute. Pure."""
    signals, made = g.signals_of(orders), {"yes": [], "no": []}
    qs = [q for q in sorted(quotes) if q[1] is not None and q[2] is not None]
    if not signals:
        return made
    for m in range(signals[0][0] // (60 * US) * 60, close_us // US + 60, 60):
        quote = [q for q in qs if q[0] <= m][-1:]
        for side in ("yes", "no"):
            before = [o for o in signals if o[0] < m * US and (o[1] == side or turn)][-1:]
            if not quote or not before or before[0][1] != side or m * US > close_us or len(made[side]) >= most:
                continue
            t, p = before[0][0], before[0][3]
            a = quote[0][2] if side == "yes" else 1 - quote[0][1]
            if t + 120 * US <= m * US <= t + 1800 * US and Fr(1, 2) <= a <= Fr(19, 20) and a <= p and \
                    (not made[side] or m - made[side][-1][0] >= 60 * every):
                made[side].append([m, a, t, p])
    return made


def drawn(seed):
    """A market drawn from a seed: orders, quotes and a close, busy enough that every branch of the rule is met."""
    import random
    r, t0 = random.Random(seed), g.G0
    orders = sorted([[t0 * US + r.randrange(0, 4 * 3600 * US), r.choice(("yes", "no")), Fr(r.choice((1, 9, 10, 25, 50))),
                      Fr(r.randrange(2, 99), 100)] for _ in range(r.randrange(0, 14))], key=lambda o: (o[0], o[1]))
    quotes, bid = [], r.randrange(5, 90)
    for m in range(0, 4 * 60, r.randrange(1, 9)):
        bid = min(94, max(1, bid + r.randrange(-6, 7)))
        ask = min(99, bid + r.randrange(1, 9))
        quotes.append((t0 + 60 * m, None if r.random() < .05 else Fr(bid, 100), None if r.random() < .05 else Fr(ask, 100)))
    return orders, quotes, (t0 + r.randrange(3600, 4 * 3600)) * US + r.randrange(US)


def mode_selftest():
    for tree in (g.ST_ROOT, k0.ST_ROOT):      # what an earlier run of it left
        shutil.rmtree(tree, ignore_errors=True)
    with as_tz78():
        g.mode_selftest()
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args, **kw):
        try:
            fn(*args, **kw)
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-78's nowhere
    left = [(m.__name__, name) for m in (g, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"]) == (
        "TZ-85-", "CryptoTZ/TZ-85-gf2-gas-stay.md", "tz-85-gf2-inputs", "tz-85-gf2-gas-stay", "btc-5m-twap-tz85",
        "btc-5m-twap-tz85") and (g.PYFILE, g.TAG, g.BRANCH, g.WORK, k0.WORK, k0.STATE) == (
        PYFILE, "tz-85-gf2-inputs", "tz-85-gf2-gas-stay", WORK, WORK, WORK + "/state.json"),
       "a name of TZ-78's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7],
       "a path of the tree moved, and no other")
    # the rule, on literals: the signal of 12 at 0.60 stands from +2 min to +30; the ask at 0.58, gone at +10, back at +20
    t0 = g.G0
    sig = [[t0 * US, "yes", Fr(12), Fr(6, 10)]]
    walk = [(t0, Fr(5, 10), Fr(58, 100)), (t0 + 600, Fr(5, 10), Fr(61, 100)), (t0 + 1200, Fr(5, 10), Fr(60, 100))]
    at = lambda got: [(x[0] - t0) // 60 for x in got["yes"]]
    ok(at(stays(sig, walk, (t0 + 7200) * US)) == [2, 3, 4, 5, 6, 7, 8, 9, 20, 21] and
       at(stays(sig, walk, (t0 + 7200) * US, most=99)) == [2, 3, 4, 5, 6, 7, 8, 9] + list(range(20, 31)) and
       at(stays(sig, walk, (t0 + 7200) * US, most=99, every=5)) == [2, 7, 20, 25, 30] and
       at(stays(sig, walk, (t0 + 1260) * US, most=99)) == [2, 3, 4, 5, 6, 7, 8, 9, 20, 21] and
       stays(sig, walk, (t0 + 7200) * US)["no"] == [],
       "each minute the ask stands at the price or under it: gone, back, to 30 minutes, to the close, ten at most")
    nxt = sig + [[(t0 + 300) * US, "no", Fr(10), Fr(5, 10)], [(t0 + 1500) * US, "yes", Fr(10), Fr(59, 100)]]
    ok(at(stays(nxt, walk, (t0 + 7200) * US, most=99)) == [2, 3, 4, 5, 6, 7, 8, 9, 20, 21, 22, 23, 24, 25] and
       at(stays(nxt, walk, (t0 + 7200) * US, most=99, turn=True)) == [2, 3, 4, 5] and
       [x[0] - t0 for x in stays(nxt, walk, (t0 + 7200) * US, most=99)["no"]] == [60 * i for i in range(7, 36)],
       "the side's next signal ends a window and sets its own price; the other side's ends it only where it is told to")
    # the rule against TZ-78's follow and against a second implementation, on drawn markets
    same = met = longest = 0
    for seed in range(400):
        o, q, close = drawn(seed)
        a, f = stays(o, q, close, most=99), g.follow(o, q, close)
        same += all((a[s][0] if a[s] else None) == f[s] for s in ("yes", "no")) and \
            a == slow_stays(o, q, close, 99) and stays(o, q, close, 10, every=5) == slow_stays(o, q, close, 10, 5) and \
            stays(o, q, close, 10, turn=True) == slow_stays(o, q, close, 10, 1, True)
        met += any(a.values())
        longest = max(longest, len(a["yes"]), len(a["no"]))
    ok(same == 400 and met > 100 and longest > 30, "400 drawn markets: the first is TZ-78's, all are the second's: %d, %d "
       "with a purchase, %d the most" % (same, met, longest))
    # the looks
    ok([(x[0], x[2]) for x in LOOKS] == [(7, Fr(3, 1600)), (14, Fr(1, 1600))] and sum(x[2] for x in LOOKS) == g.ALPHA and
       all(abs(g.t_tail(float(Fr(c)), u - 1) / float(s) - 1) < 1e-9 for u, c, s in LOOKS) and MAX_DATES > LOOKS[1][0],
       "two looks, 1/400 in all, each critical t's tail its share")
    days = tuple(g.G0 + i * DAY for i in range(16))
    many = lambda cents, k=5: {d: [("t", "yes", 0, Fr(1, 2), Fr(c, 100))] * k for d, c in zip(days, cents)}
    good, flat, low = [9, 11, 8, 12, 10, 9, 13], [30, -28, 25, -20, 31, -22, 4], [-6, -7, -5, -8, -6, -7, -6]
    r7, r14, r_low = (reading_of(many(x), days[:len(x)]) for x in (good, flat + good, low))
    ok(r7[0] == "EARN" and len(r7[2]) == 1 and r7[2][0][0] == 7 and r_low[0] == "NO EARN" and r14[0] == "UNDECIDABLE" and
       [x[:2] for x in r14[2]] == [(7, "UNDECIDABLE"), (14, "UNDECIDABLE")] and
       reading_of(many(good + flat), days[:14])[2][0][1] == "EARN" and len(reading_of(many(good + flat), days[:14])[2]) == 1,
       "the first look's answer stands; an UNDECIDABLE is read again at fourteen units")
    late = [6, 9, -2, 12, 8, 3, 15] + good
    ok([x[1] for x in reading_of(many(late), days[:14])[2]] == ["UNDECIDABLE", "EARN"], "an EARN of the second look")
    short = many([9] + good)
    short[days[0]] = short[days[0]][:4]
    ok(reading_of(short, days[:8])[1] == list(days[1:8]) and reading_of(short, days[:8])[0] == "EARN" and
       reading_of(many(good[:6]), days[:6]) == ("UNDECIDABLE", list(days[:6]), []),
       "four purchases are no unit; six units, no look")
    # the dates
    e = lambda *a: int(__import__("datetime").datetime(*a, tzinfo=__import__("datetime").timezone.utc).timestamp())
    ok(REH_DAY == e(2026, 12, 23) and SKIPPED == (e(2026, 12, 26), e(2027, 1, 2)) and [first_date(x) for x in (
        e(2026, 12, 24, 12, 59, 59), e(2026, 12, 24, 13), e(2026, 12, 25, 12), e(2026, 12, 27, 13), e(2026, 12, 31, 13, 0, 1))]
       == [e(2026, 12, 25), e(2026, 12, 27), e(2026, 12, 27), e(2026, 12, 29), e(2027, 1, 3)],
       "the first date whose markets open after the commit: at 13:00:00 it is the next, and none opened on a holiday")
    base = e(2026, 12, 24, 10)
    world = {e(2026, 12, 25): "finalized", e(2026, 12, 27): "finalized", e(2026, 12, 28): None, e(2026, 12, 29): "finalized",
             e(2026, 12, 30): "active", e(2026, 12, 31): "finalized"}

    def get(url, early=False, short=False):
        t = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))["tickers"].split(",")
        d = [x for x in world if g.day_tag(x) == t[0].split("-")[1]][0]      # a date not in the world: IndexError
        rows = [] if world[d] is None else [{"ticker": x, "status": world[d], "open_time": g.iso(
            d - DAY + OPENS - 86400 * early)} for x in t]
        return json.dumps({"markets": rows[1:] if short else rows}).encode()
    said = []
    ok(dates_of(base, get, e(2027, 1, 1), said.append) == [e(2026, 12, 25), e(2026, 12, 27), e(2026, 12, 29)] and
       [x.split(": ")[1].split(",")[0] for x in said] == ["whole", "skipped", "whole", "none", "whole", "open"] and
       dates_of(base, get, e(2026, 12, 27), said.append) == [e(2026, 12, 25), e(2026, 12, 27)], "a date opened on a "
       "holiday is passed over unasked, one never listed too; the first not settled ends them; none past the clock")
    ok("opened before the rule" in says(state_of, e(2026, 12, 25), base, lambda u: get(u, early=True)) and
       state_of(e(2026, 12, 25), base, lambda u: get(u, short=True))[0] == "open" and
       len(tickers_of(e(2027, 1, 1))) == 250 and tickers_of(e(2027, 1, 1))[0] == "KXAAAGASCDAK-27JAN01-LD",
       "a market opened before the commit refused; 247 finalized are not whole")
    one = {"commit": 1, "sha": "a", "days": [1, 2], "lo": 1, "hi": 9}
    ok(recorded(None, one) is one and recorded(one, dict(one, days=[1, 2, 3], hi=20)) is one and
       "moved" in says(recorded, one, dict(one, days=[1, 3])) and "moved" in says(recorded, one, dict(one, sha="b")),
       "a later pass keeps the dates the first recorded, whatever has settled since")
    # the map in force
    row = "| `a.py` | 1 | 2 | %s | `" + "0" * 64 + "` |"
    text = "**Revision string:** `%s`\n" + "\n".join("| `%s` — x | `%s` |" % kv for kv in k0.ANCHORS.items()) + "\n" + \
        "\n".join(row % s for s in ("frozen", "frozen", "tracked", "reported")) + \
        "\n**This revision's table holds %d rows — 2 `frozen`, 1 `tracked`, 1 `reported`.**\n" + ANCHOR
    shape = [len(k0.ROW.findall(text)), len(k0.ANCHOR_ROW.findall(text % ("2026-12-24-a", 4)))]
    if shape == [4, 6]:
        ok([map_reading(text % x)[1] for x in (("2026-12-24-a", 4), ("2026-12-28-b", 4), ("2027-01-01-a", 4), ("2026-12-23-d", 4),
                                               ("2026-12-28-b", 5))] == [True, True, True, False, False] and
           not map_reading((text % ("2026-12-28-b", 4)).replace(ANCHOR, ""))[1] and
           not map_reading((text % ("2026-12-28-b", 4)).replace(k0.ANCHORS["A1"], "0" * 12))[1],
           "a later map serves where it says this TZ waits, holds the anchors and counts its rows")
    else:
        ok(False, "the map's shapes: %r" % shape)
    # the requests, the opens, the order of the passes
    ok(all(g.policy(m, "urllib.Request", (g.KALSHI + "/markets",)) is None and k0.policy(g.K0_MODE[m], "urllib.Request", (
        g.KALSHI + "/markets",), WORK) is None for m in ("dates", "rehearse", "frame", "census")) and
       all(g.policy(m, "urllib.Request", (g.KALSHI + "/markets",)) for m in ("score", "pack", "recensus", "fingerprint")) and
       g.policy("frame", "open", ("/var/lib/live-records/ledger.jsonl", "w", 0)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None,
       "the venue asked by four modes; this TZ's tree written and no other")
    old = g.load_state
    try:
        g.load_state = lambda: {"dates": {"days": [1, 2], "lo": 1, "hi": 3}}
        ok("no pass of rehearse" in says(set_dates, ("rehearse",)) and not says(set_dates) and
           (g.DAYS, g.LIST_MIN, g.LIST_MAX, g.NOT_BEFORE) == ((1, 2), 1, 3, 2), "nothing before the pass it needs")
        g.load_state = lambda: {}
        ok("no pass of dates" in says(set_dates), "nothing before the dates")
    finally:
        g.load_state = old
    # the books and the document, on TZ-78's synthetic world
    k0.MODE[0] = "selftest"
    root = os.path.join(g.ST_ROOT, "world")
    os.makedirs(g.ST_ROOT)
    world78, d1, lo, hi = g.synthetic_world()
    fake = k0.FakeNet(world78)
    g.build_frame(d1, lo, hi, k0.Source(k0.Sink(root + "-rf.gz"), fake), root + "-frame.jsonl")
    g.census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), fake), root + "-census.jsonl")
    made = books(root + "-frame.jsonl", root + "-census.jsonl", d1)
    first = made["the first alone, GF0's rule"][d1[0]]
    ok(sorted(first) == sorted(g.day_fills(root + "-frame.jsonl", root + "-census.jsonl", d1)[d1[0]]) and len(first) == 3 and
       sorted(made["the first to the tenth"][d1[0]]) == sorted(first + made["the rule"][d1[0]]) and
       len(made["the rule"][d1[0]]) > 5, "the first purchases are TZ-78's own; the rule's are the rest")
    doc = score_doc(root + "-frame.jsonl", root + "-census.jsonl", d1)
    ok(doc["reading"] == "UNDECIDABLE" and doc["looks"] == [] and len(doc["barred"]) == len(VARIANTS) and
       doc["by_date"][g.iso(d1[0])]["unit"] and set(DECISIONS) == {"EARN", "NO EARN", "UNDECIDABLE"} and
       doc["barred"]["the rule"]["purchases"] == len(made["the rule"][d1[0]]), "the reading's document on one date")
    # the pack: what TZ-56a's verify reads of it, and a second run's bytes the first's
    names = ("RUN", "REH", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate", "git")
    kept, st = {name: getattr(g, name) for name in names}, {"dates": {"days": [d1[0]], "lo": 1, "hi": 2}, "rehearse": 1,
                                                            "recensus": 1}
    here = {"RUN": root + "-run", "REH": root + "-reh", "RELEASE_DIR": root + "-out", "RELEASE_SET": root + "-set.json",
            "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st, "save_state": lambda s: None,
            "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40}
    try:
        for name, value in here.items():
            setattr(g, name, value)
        for _name, src, _zipped in release_plan():
            os.makedirs(os.path.dirname(src), exist_ok=True)
            with open(src, "wb") as fh:
                fh.write(src.encode())
        mode_pack()
        one_set = g.sha256_file(g.RELEASE_SET)
        mode_pack()
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            doc = json.load(fh)
        ok(st["pack"]["set_sha256"] == one_set == g.sha256_file(g.RELEASE_SET) and doc["assets_n"] == len(doc["assets"]) == 7 and
           all(g.sha256_file(os.path.join(g.RELEASE_DIR, a["asset"])) == a["sha256"] for a in doc["assets"]),
           "the pack leaves what verify reads, and the same bytes twice")
    finally:
        for name, value in kept.items():
            setattr(g, name, value)
    ok(len({v[0] for v in VARIANTS}) == len(VARIANTS) == 9 and VARIANTS[0] == ("the rule", 2, 10, {}) and MOST == 10 and
       len(release_plan()) == 7 and all(x[0].startswith("tz85-") and k0._under(x[1], WORK) for x in release_plan()),
       "the rule's terms, the second to the tenth; the Release's seven assets")
    shutil.rmtree(g.ST_ROOT)
    out("SELFTEST PASS: %d checks of TZ-85's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def dated(fn):
    """A mode of TZ-78's, over the recorded dates."""
    return lambda: (set_dates(), fn())[1]


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "selftest": mode_selftest,
             "dates": mode_dates, "probe": g.mode_probe, "rehearse": mode_rehearse, "frame": dated(g.mode_frame),
             "census": dated(g.mode_census), "recensus": dated(g.mode_recensus), "score": mode_score, "pack": mode_pack,
             "verify": k0.mode_verify, "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    g.MODE[0], k0.MODE[0], rc = mode, g.K0_MODE[mode], 1
    try:
        if mode in ("dates", "rehearse", "frame", "census", "recensus", "score", "pack"):
            g.read_ledger(mode)
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hooks %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(g.REFUSED) + len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
```
