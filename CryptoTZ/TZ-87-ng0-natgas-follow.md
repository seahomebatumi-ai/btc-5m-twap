# TZ-87 — NG0's gate: in Kalshi's daily natural gas market, does buying behind an informed order of fifty contracts or more earn, held to settlement? — the rule, 132 dates no one has read, one look and its decisions fixed before any of them is read — no money, no key, no order

**Canonical filename:** `TZ-87-ng0-natgas-follow.md`. The committed file takes this name and no other.

**Written 2026-12-24, and run at any hour once it is uploaded:** every date it reads is past, so its answer comes the day it
runs.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of prices no one has read.

**Required System Map revision:** `2026-12-24-d`, **or any later one** that still says `NG0's gate waits for TZ-87`. That
revision counts GF1's second version among its rows, so **pull request #85 is merged before this run**: §0.0 reads whether
it is. The map in force is asked for the anchors below, and its table is compared with the tree whole (§0.2).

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
code table's rows of `research/tz56-k0-favourite.py` and `research/tz78-gf0-gas-follow.py`; §5, the row of what has been
read on Kalshi; §6, its rows `host`, `host identity, for TZ host gates`, `git remote`, `disk`, `disk floors and caps, as
each code reads them`, `memory`, `sandbox limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit —
destructive actions`, `harness — background output` and Kalshi's; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138,
144, 150, 167, 174, 228, 254, 255, 267, 268, 270, 290 — its part (4) — 292, 295 and 299; §9, the row O19. **And of
`CryptoTZ/TZ-78-gf0-gas-follow.md`, §1**, whose rule this one carries to another market.

**Host gate:** §0.3 — the capture host, for its interpreter, its forensic store and `gh`. No unit of it is read or
touched, and the Kalshi host is not reached.

**Written authorization (contract §10).** `api.elections.kalshi.com`, anonymously, by the instrument's three modes that §5
names; `git` and `gh` for the branch, its pull request and the Release, and GitHub's public pages for the Release's proof.
No other host is asked for anything.

**Money: none. Time:** about an hour and a half of wall clock. **No step is the Boss's** between his `EXECUTE` and the
report.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
R = "/root/btc-5m-twap"
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open(R + "/SYSTEM-MAP.md", encoding="utf-8") as fh:
    text = fh.read()
rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", text, re.M)
why = []
if len(rev) != 1 or rev[0] < "2026-12-24-d" or "NG0's gate waits for TZ-87" not in text:
    why.append("MAP")
if not os.path.exists(R + "/research/tz86-gf1-read-host.py"):
    why.append("MERGE")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; pull request 85 merged %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, "
      "157499106 needed; %s" % (not why, " ".join(why), rev, "MERGE" not in why, free, mem, time.strftime(
          "%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub не та версия SYSTEM-MAP.md: загрузите в корень
файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-87.»; `MERGE` — «Сначала слейте на
GitHub pull request №85, потом снова отправьте EXECUTE TZ-87.»; `ROOM` — «На сервере сейчас мало места или памяти:
отправьте EXECUTE TZ-87 через час.» Then:

```
mkdir /root/tz87-work /root/tz87-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz87-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz87-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz87-ng0-natgas-follow.py": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474",
        "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-87-ng0-natgas-follow.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz87-ng0-natgas-follow.py")
found = {"research/tz87-ng0-natgas-follow.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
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
| `research/tz87-ng0-natgas-follow.py`, Appendix A | 975 | 59,271 | `534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Three lines, or BLOCKED; the last two files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz87-work/stage/research/tz87-ng0-natgas-follow.py`, and **`I`** the same of `/root/tz87-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz87-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: `SELFTEST PASS: 67 of 67
checks`, `SELFTEST PASS: 45 of 45 checks`, `SELFTEST PASS: 24 checks of TZ-87's own` and `exit 0`, or BLOCKED. No
request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 against **the map in force** in
`/root/btc-5m-twap`: one revision string, `2026-12-24-d` or later; the words this TZ waits by; the six anchors, `A2`, `A4`,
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
echo "$S" | tee /root/tz87-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

TZ-78's own: **memory `157,499,106` bytes available**, TZ-56a's floor, above every mode's peak in §5; **disk
`4,361,691,000` bytes free** while anything is written and `5,661,691,000` at a mode's start, the difference this run's
bound. The run writes under `130,000,000` bytes, the worktree's `33,000,000` among them (§6).

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-87*' 'refs/tags/tz-87*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's, or TZ-78's instrument's where its name stands before them.

### 1.1 What stands behind it

**One rule of this project earns with real money, and its market is thin.** GF1 follows the informed orders in Kalshi's
state gas markets — GF0's rule, EARN on seven days no one had read (TZ-78) — and the ask it takes holds one contract at
three purchases in four (map §7 item 290). So the rule was looked for where the asks are deep. **Of the `33` other series of
Kalshi's whose trades the Architect read on 2026-12-24, over the odd dates since 2026-11-15, one commodity's takers earn as
a body: natural gas**, `KXNATGASD`, `+3,244` USD a day after the fee, t `3.4`, where gold's and oil's lose (map §7 item
295). At 13:44 UTC that day its strikes stood two cents wide with `500` contracts at the ask at the median.

**Explored, in sample, on the sixteen dates of it read before this file was written** (map §7 items 295 and 299): GF0's rule
as it stands, from `10` contracts, `+3.2` cents a contract by days, t `1.16`; from `50` contracts `+5.0` cents, t `1.83`, over
the `12` dates of five purchases or more, `9` of them above zero — `441` purchases on the sixteen, `324` won, `+15.64` USD at
one contract each, the worst day `−5.98`. **The size of `50` was chosen on those dates, so they prove nothing:** the first
nine of them alone had read `+7.0` cents, t `3.35`, and three more took a third of it. This gate reads the rest of the
market's life, once.

### 1.2 The rule (TZ-78's `follow`)

**GF0's, word for word, but one number** (TZ-78 §1; map §7 item 267). A taker's order — the trades of one market at one
instant and one side, block trades out — of **`50` contracts or more** at an average price `p` in `[0.03, 0.97]` is a
signal; GF0's was `10`. From the first whole minute at least `120` s after it to `1,800` s after it, the side's next
signal or the market's close, whichever is first, the quote standing at each whole minute is read; the first whose ask on
that side lies in `[0.50, 0.95]` and is at most `p` buys the side: one contract, once a market and side, held to
settlement. Its money is `1` where its side won, less its ask, less the taker's fee, `0.07 · a · (1 − a)`.

**It counts money as a robot would hold it:** the ask displayed two minutes and more after an order that is public, bought
whether or not another trader took it — the lesson WX0's gate cost (map §7 item 290 (4)).

### 1.3 The set, and where the venue keeps it (`events_of`, `build_frame`, `trades_of`, `quotes_of`)

**`132` events, by date, in Appendix A's `DATES`:** every event the venue lists for the series from its first,
2026-03-29, to 2026-12-22, but those read before this file was written — the eight listed from 2026-11-12 to 2026-11-28,
read by the exploration or by K0's and KM0's frames, and the eight of December's odd closing dates to 2026-12-23. An
event is a day, Monday to Thursday and two Sundays, those marked `+`; its markets, strikes half a cent apart, close at the
hour its name ends with, 17:00 in New York, 18:00 on those Sundays, and settle on the price of natural gas then: Pyth's
index from 2026-08-31, the front-month future before it [the series' own page, 2026-12-24]. **From 2026-10-01 on there are
`29`.** *No session has read a trade, a quote or a result of any of them; the list of their names, which carries none, was
read on 2026-12-24.*

**The venue keeps them in two halves:** a market settled before its cutoff, 2026-11-08 on the day this was written, is
served by its `/historical/` pages alone, a later one by the live pages. `build_frame` reads the cutoff first, asks the
half a date belongs to, and the other where the first lists nothing. **Every market's trades must add up to the volume the
venue states for it**, or the other half is asked too — a market whose trades stand on either side of the cutoff, some
days of them in both halves, the same under the same ids and counted once — and the run is BLOCKED where, over the whole
set, more than a thousandth of the contracts are in no trade read. *On all `864` traded markets of the series read already,
on the `1,693` of TZ-78, on the event of the archive §1.5 names and on one market of another series that straddles the
cutoff, they add up exactly.* Quotes are asked for only where some order of a variant's could buy, from the market's
opening to the end of its last window.

### 1.4 The units, the look and the reading (`reading_of`)

**A unit is an event with five purchases or more**, its purchases' mean money a contract, exact; the strikes of one day
move together, so a day is one unit however many it holds. **One look, over every unit the set holds:** TZ-78's
`look_reading`, a one-sided t of the units' means, at `1/400` an answer.

**EARN** — the t against `0` is at least the critical value of the units' number, `T_CRIT`: `3.038046745` at `30` units,
`2.871307662` at `100`, `2.855358259` at `132`. **NO EARN** — otherwise, where the t against one cent is at most its
negative. **UNDECIDABLE** — neither; and where fewer than `30` units have come, the test not made. **The false-reading
probability** is `1/400` an answer where the day means are independent and normal — assumed, not measured, as in GF0.

**Its power** [modelled, a noncentral t, the explored dates' deviation from day to day, `9.6` cents]:

| units | a true mean of 2 cents | 3 cents | 4 cents | 5 cents |
|---|---|---|---|---|
| `60` | `0.11` | `0.32` | `0.62` | `0.86` |
| `90` | `0.19` | `0.54` | `0.85` | `0.98` |
| `130` | `0.32` | `0.76` | `0.97` | above `0.99` |

### 1.5 The rehearsal

**Two events read already, one from either half of the venue,** by this instrument from Kalshi's pages, against
`EXPECTED`: the figures of the Architect's own program, which goes minute by minute where the instrument goes signal by
signal and shares no function with it.

| event | rows | trades | orders | signals | purchases | won | money, USD |
|---|---|---|---|---|---|---|---|
| `KXTXERCOTPEAKD-26OCT12`, the archive's: Texas's peak demand of 2026-10-11, a route this project has closed (map §7 item 292) | `19` | `164` | `97` | `19` | `4` | `3` | `21581/1000000` |
| `KXNATGASD-26DEC2317`, the live pages' | `58` | `1,392` | `1,138` | `285` | `38` | `30` | `4249139/1000000` |

**All fourteen equal, or BLOCKED.**

### 1.6 The decisions, fixed now

| `score`'s last line | what follows |
|---|---|
| **READING EARN …; THE LIVE UNIT'S TZ COMES NEXT** — the units from 2026-10-01 on mean more than one cent | the live unit's TZ is written at once: this rule on the series' new events, on the Kalshi host from the Boss's main account, GF1's code; one contract a purchase at first, more only by its own fills and the depth it meets; **a loss limit by the day, because a day's strikes move together**; its ceiling the Boss's and its reading by days fixed in that TZ |
| **READING EARN …; NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS** | no unit: what earned in spring and summer may be gone; the Architect decides whether a count of days to come is worth its time |
| **READING NO EARN …; THE ROUTE CLOSES** | no unit, and the market is not looked at again by a follower's rule |
| **READING UNDECIDABLE …; NO UNIT ON THIS READING** | no unit; nothing is built on a leaning |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts. **GF1 and GF2's gate
are moved by none of these.** The parts of the set and the variants `score` prints decide nothing.

### 1.7 What this gate cannot say

**How many contracts stand at the ask** a purchase meets: minute candles carry no size, and each purchase is counted at
one contract. *The books of one evening — the event of 2026-12-24's, no date of the set, read every twenty seconds from
18:53 to 19:25 UTC — held `500` contracts at the median ask of the band and `100` or more at nine in ten: half an hour,
before a holiday.* **What other followers do**, who see the same public orders. **What a live unit's own orders do to the price**
once they grow. Each is a live unit's own fills to show, at one contract first.

### 1.8 The outcomes of this run

| what is read | what follows |
|---|---|
| `ready=0` | nothing begins (§0.0) |
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable` or the bytes free, or after a line of the venue's refusals | the block again after an hour, twice at most — `sleep 3600;` and the block unchanged, one background command: every mode goes on from its kept replies; then **BLOCKED** |
| `B-RUN END exit=1` after any other `ASSERT` | **BLOCKED**, the line quoted; no result is set beside a price |
| B-RUN's process ends without its `END` line, as at the harness's limit | the block again, unchanged, three times at most: it goes on from its kept replies |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz87-ng0-natgas-follow.py`, new, byte for byte Appendix A, on branch `tz-87-ng0-natgas-follow`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-87-ng0-natgas-follow-report.md` — straight to `main`, in one commit. **The one path pushed to `main`,
   and the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-87-ng0-inputs` at the instrument's commit**, published and not the latest, its seven assets — **the named exemption to
items 5 and 6:** they carry the set's prices and results, because a reading's inputs leave the host with it (CANON hard
rule 16).

**Host paths it may write:** `/root/tz87-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under §3.2
and §9 alone:** `/root/tz87-work/` with its worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written**: the instrument's hooks refuse it. Named
   exemptions, shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No page of the venue is asked by hand.**
5. **No result of the set is put beside a price before its files are on disk under the SHA-256 `state.json` records,
   the rehearsal and the rebuild have passed, and the instrument's commit is on `origin`** — `score` asserts all of it
   (`tz78.label_gate`). **No price, trade or result of a single market of the set is printed** but in `score`'s own lines,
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
git -C /root/btc-5m-twap worktree add -b tz-87-ng0-natgas-follow /root/tz87-work/wt origin/main
install -m 0644 /root/tz87-work/stage/research/tz87-ng0-natgas-follow.py /root/tz87-work/wt/research/tz87-ng0-natgas-follow.py
git -C /root/tz87-work/wt add research/tz87-ng0-natgas-follow.py
(cd /root/tz87-work/wt && sha256sum research/tz87-ng0-natgas-follow.py research/tz78-gf0-gas-follow.py research/tz56-k0-favourite.py)
git -C /root/tz87-work/wt commit -m "TZ-87: NG0's gate - informed orders followed in the daily natural gas market - research/tz87-ng0-natgas-follow.py"
git -C /root/tz87-work/wt diff --numstat origin/main HEAD
git -C /root/tz87-work/wt push -u origin tz-87-ng0-natgas-follow; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-87-ng0-natgas-follow
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz87-work/wt && { gh pr create --base main --head tz-87-ng0-natgas-follow --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`.**

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz87-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz87-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz87-ng0-natgas-follow.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the rehearsal, the markets, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz87-work && { s=0; for m in rehearse frame census recensus score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz87-ng0-natgas-follow.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 60 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`rehearse`** (G-REHEARSAL) — §1.5's fourteen figures.
- **`frame`** (G-FRAME) — the cutoff; the `132` events' markets, counted by date and by the reason one is no row, no price
  or result printed; at most three dates may list none.
- **`census`** (G-CENSUS; TZ-78's mode over this file's `census`) — every row's trades, its quotes where an order could buy,
  and each variant's purchases, free of results; every reply kept before it is used; a run ended early goes on from them.
- **`recensus`** (DETERMINISM; TZ-78's) — both files again from the kept replies alone, `2 of 2`.
- **`score`**, twice — `tz78.label_gate`, the dates' lines, the parts and the variants, which decide nothing, the look, the
  units since October and **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's seven assets, their bytes and SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz87-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-87-ng0-natgas-follow | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-87-ng0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-87 NG0, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-87-ng0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz87-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 7 of 7 … G-DOWNLOAD PASS: 7 of 7 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-87*' 'refs/tags/tz-87*'` into `logs/35-refs.log`.

---

## 4. The gates

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's three lines; the three self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | `14 of 14` figures equal, the first event the archive's | `logs/33-run.log` |
| **G-FRAME** | markets listed for `129` of the `132` dates or more | the same |
| **G-CENSUS** | every row's record; at most a thousandth of the set's contracts in no trade read | the same |
| **DETERMINISM** | `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | §1.4's — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s lines `LOOK …`, `SINCE …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `7 of 7` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone: it loads TZ-78's committed instrument by its SHA-256, which loads TZ-56a's by its own,
gives both this TZ's tree, branch, tag and number, and puts three things in the places of theirs — the frame of these
events (`build_frame`), their census (`census`, `measure`) and the pace of the requests (`Paced`) — beside the reading of
`30` to `132` units with its decisions. The orders, the signals, the rule, the money, the arithmetic of the reading,
`mode_census`, `mode_recensus`, `label_gate`, `verify`, `reclaim` and both audit hooks are the loaded files' own. **Three
modes ask the venue:** `rehearse`, `frame` and `census`; no other may.

**Its self-test** runs TZ-56a's `67` checks and TZ-78's `45`, then `24` of its own: no name of TZ-78's left standing; the
`132` dates; the critical t of every number of units; the reading and its decisions on drawn units; a venue of two halves
with every reason a market is no row, trades on either side of the cutoff and one on both, block trades counted in a
volume and left out of one, quotes over two requests; the purchases and the sums of that venue made by hand; **`300` drawn
markets on which the purchases found from the quotes asked for are TZ-78's `follow`'s over every quote**; a shortfall, a
slow venue and a map that cannot serve refused; the pace; the order of the passes; and every pass of B-RUN under its own
hooks' policy, a rehearsal one figure off refused. **Each of `58` defects put back one at a time fails it.**

**Two programs agree on everything read before.** On all sixteen dates of the series read already — `864` traded markets,
`16,961` trades, `309,284` minute candles — this instrument and the Architect's own program find the same `441`
purchases, each at the same minute and ask, and the same money to the last digit (§1.1), as they do on the two events of
§1.5.

**Nothing later than its minute enters a purchase** (CANON, the causality rule), by perturbation on those `441`: every trade
and quote after a purchase's minute changed — `13,269` and `125,899` of them — and each stood, `441` of `441`; the one quote
standing at its minute put out of the order's reach, and each was gone or moved, `441` of `441`.

**Every block of §0 to §9, verbatim from this file, ran on a double of the capture host**, booted under its own
systemd: its `main` as the Boss's three steps leave it — pull request #85 merged, this file and the map's revision
`2026-12-24-d` uploaded; the venue stood in over TLS at its own name, its two halves apart, each date of the set served
by a date read already, moved there; GitHub's API, its downloads and `gh` stood in. **The whole run, at the
instrument's own pace:** `8,712` rows, `183,271` trades, the census's `14,432` requests in `2,195` s; every gate of §4
PASS; the reading there the read dates' own, repeated — EARN, `+4.97` cents, which says nothing of the set; `RECLAIM
PASS`, `tz87-work exit=1`. **A double of its own for each refusal and each answer:** every word of `ready=0`; the work
tree there already; a second file of the number, closed by §9 with `I0`; the census killed and run again, its file the
same bytes; one request in ten refused; `score` before its passes and with the commit not on `origin`; every result
turned — NO EARN; the read dates that lost put from October on — an EARN that opens nothing; good and bad dates in
equal parts — UNDECIDABLE. **At the upper bound,** every date as busy as 2026-11-12, the busiest read — `11,748` rows,
`278,652` trades, `3,486,252` candles — every mode's peak stayed under `56,000,000` bytes, the tree under `124,000,000`
and the Release under `69,700,000`.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `selftest`, `fingerprint`, `number` | 0 | seconds |
| `rehearse` | `127` | under 1 min |
| `frame` | `133`, and one more for each date the half asked first does not list | under 2 min |
| `census` | about `14,400` where the dates are as busy as the read ones of five purchases or more; `16,632` where each is as busy as the busiest | 45 min to an hour, the venue's allowance of `200` tokens a second the measure: a page of the archive's trades `0.06` s apart at the least, everything else `0.27`; its own fail-fast projects from the first ten dates and BLOCKS above `14,400` s |
| `recensus`, `score` ×2, `pack` ×2 | 0 | under 6 min in all |
| `verify` | 2 API, 7 downloads | under 2 min; the assets under `70,000,000` bytes |

No check reaches `3,600` s of compute: at the upper bound, on the double, `census` computes for `110` s, `recensus` for
`39`, `score` and `pack` for one each.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; three lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `67 of 67`, `45 of 45` and `24` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision …; anchors 6 of 6, 4 re-derived; … rows, frozen N of N equal`, the revision `2026-12-24-d` or later | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's three hashes; one file on the branch, its line count and `0`; the pull request opened | yes |
| V6 | B-RUN | every gate of §4's from G-REHEARSAL to DETERMINISM PASS, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s dates | `132` lines, in date order, each with its purchases and whether it is a unit | read |
| V8 | §3.4 | `upload exit=0`; `7 of 7` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `150,000,000`; `refused by the hooks 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz87-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.6;
the purchases, their money a contract, by day and in all, and the same since October; his next action. In `## 2.
Measurements`: the rehearsal's lines, the frame's and the census's, and `score`'s every line, whole, the barred under
their own heading. In `## 4. Gate`: §4's table filled from the logs, and **§1.8's row the run took**. Every figure is
quoted from a line the instrument printed (map §7 item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-87-ng0-natgas-follow-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz87-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz87-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz87-ng0-natgas-follow.py reclaim /root/tz87-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz87-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz87-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz87-work/wt && rm -rf /root/tz87-work && test -e /root/tz87-work; echo "tz87-work exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz87-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-24 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-87-ng0-natgas-follow.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; `research/tz86-gf1-read-host.py`, its presence alone, by §0.0; the files of the map's table, `120` rows on revision `2026-12-24-d`, read by `fingerprint`; `research/tz78-gf0-gas-follow.py` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes, and `research/tz74-pm0-maker.py`, read by TZ-78's self-test; `CryptoTZ/TZ-78-gf0-gas-follow.md`, read by the Executor; `research/tz87-ng0-natgas-follow.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's twelve modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `run/`, `recensus/`, `rehearsal/`, `release/` and the state's files; the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`. **By content class:** prices, trades and results enter `run/`, `recensus/`, `rehearsal/` and `release/` — items 5 and 6, the Release their named exemption; `frame` prints counts by date and reason, `census` counts by date, `rehearse` the figures of two events read already, `score` sums over a date or the set |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** the revision's least value, the anchors and the count sentence's form — map §0; `31612203008` and `e3975b5d…` — map §6; `67`, `45` and the two floors — TZ-78's report and its instrument; `200` tokens a second, `10` and `50` a page — map §6; `+3,244` USD, t `3.4`, `+7.0` cents and t `3.35` — map §7 item 295. **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendix as §0.1's own script extracts it; `EXPECTED`'s fourteen figures — the Architect's own program, minute by minute over his own copy of the venue's pages, no function of the instrument's in it; `T_CRIT`'s `103` values — `mpmath` at 40 digits, rounded up at the ninth decimal, the method giving TZ-78's own three; the powers — `scipy`'s noncentral t. **The appendix's own:** `24` and `58`, seven assets. **No expectation depends on a quantity this TZ measures:** the set's rows, purchases and money are read, none expected; `129` dates, a thousandth and `14,400` s are bounds |
| **C3** | shape of every diff | `research/tz87-ng0-natgas-follow.py` and the report — new, each absent at `9bba27c` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, each taken at the upper bound: `132` dates, every one as busy as 2026-11-12, the busiest read — `11,748` rows, `278,652` trades, `3,486,252` candles. `census`: `16,632` requests — `10,947` pages of the archive's trades at `0.06` s apart or the reply's own time, `5,685` others at `0.27` — about an hour; the computing alone, on the double, `110` s for `census`, `39` for `recensus`, one each for `score` and `pack`. The largest peak under `56,000,000` bytes, `census`'s when it goes on from kept replies, against the floor's `157,499,106`; under `124,000,000` bytes on disk against the `130,000,000` §0.4 allows. The self-test runs its fixed worlds; `fingerprint` the table's files and the map. The one fail-fast bound, the census's `14,400` s, is four times the upper bound's hour, projected from the first ten dates. Nothing reaches `3,600` s of compute; the wall clock is the venue's pace |
| **C5** | every count | Re-derived by a script over the assembled file: `12` blocks; three staged files; eight steps in B-RUN, six modes; seven assets; `132` dates in `DATES`, `29` from 2026-10-01, `16` read dates left out and 2026-12-24's; `103` critical values; §0.3's six conditions; §1.4's table of three rows; §1.5's fourteen figures; §1.6's four rows, §1.8's six, §4's seven, §7's ten; `24` checks and `58` defects. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` and §5's peaks — each mode's own process; `MemAvailable` and free space — the capture host; a unit — every purchase of the rule on one event, over all its markets and sides; the look — every unit of the set; `SINCE …` — the units dated from 2026-10-01; the barred parts — the dates each names, under the rule; the barred variants — all `132` dates, under the term each names; the shortfall — the contracts of every row of the frame; §1.1's figures — the `33` series and the sixteen dates it names |
| **C7** | every signature and every behaviour | **Read at `9bba27c`, `research/tz78-gf0-gas-follow.py`:** `def orders_of(trades, ticker)` (387), its trades summed by `(k0.us_of(x["created_time"]), side)` and skipped where `x.get("is_block_trade")`; `def signals_of(orders, min_order=MIN_ORDER)` (413), `return [o for o in orders if o[2] >= min_order and P_LO <= o[3] <= P_HI]`; `def follow(orders, quotes, close_us, min_order=MIN_ORDER, a_lo=A_LO, a_hi=A_HI, wait_s=WAIT_S)` (435), its `end` the least of `t + wait_s * US`, `close_us` and `sig[i + 1][0]`, its first minute `-(-(t + DELAY_S * US) // (60 * US)) * 60`, its test `a_lo <= a <= a_hi and a <= p`; `def money(side, label, a)` (465), `(1 if side == label else 0) - a - FEE * a * (1 - a)`; `def look_reading(means, t_crit, delta=DELTA)` (588), `"EARN" if earn else "NO EARN" if no_earn else "UNDECIDABLE"`; `def unit_means(by_day, days)` (653), `len(by_day[d]) >= MIN_FILLS`, `MIN_FILLS = 5`; `def phase(days, lo, hi, root, live, label)` (712), which calls `build_frame` and `census` by their names in that file, where this one puts its own; `def mode_census()` (856); `def mode_recensus()` (880), `assert ok == 2`; `def label_gate(st)` (900), `assert remote == [head] and mine == committed`. **`research/tz56-k0-favourite.py`:** `class Net` (488), one request at a time, `TRIES` `20`, its gap read from `GAP_S[host]` at each request, a refusal waited out by the venue's own hint (`retry_wait`, 535); `class Source` (609), which replays a kept reply only to the very request it answered; `def write_once(path, data)` (296), a second run's bytes the first's; `def mode_number()` (1324), `def mode_scratch(own)` (1383), `def mode_verify()` (1687), `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `events_of` (124), `Paced` (143), `pages` (156), `listed` (170), `trades_of` (187), `quotes_of` (212), `class_of` (234), `build_frame` (251), `measure` (273), `census` (290), `settle` (341), `books` (383), `reading_of` (396), `eras` (428), `score_doc` (438), `map_reading` (461), `mode_rehearse` (511), `mode_frame` (532), `mode_score` (552), `mode_pack` (584) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-24-c`, and 295 and 299 on `2026-12-24-d`; each §6 row by its name; §0, §3's rows, §5's row and §9's O19; TZ-78 §1; contract §1, §2, §4, §5, §8 to §10; CANON hard rules 2, 5, 11, 13, 15, 16 and 17, PART II, PART III and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 295 — no trade, quote or result of the set read before this file is on `main`: §1.3; item 290 (4) — the gate counts the asks displayed at the rule's own instants: §1.2; item 255 — days as units: §1.4; item 270 — `reclaim`'s log beside the tree: §9; item 254 — no block waits in the foreground: §1.8 and §3.3; item 124 — every paste appends under a `date -u` line. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` and `shellcheck` 0.12.0 over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5), the venue, GitHub's API, its downloads and `gh` stood in; none recorded unrun |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** the set's own pages, which no session may read before this file is on `main` — the rehearsals on both halves of
the venue, the volume every market's trades must add up to, and the dates that may list nothing; the archive's shapes in
spring were read on one weather market of 2026-03-30; **(2)** the archive's cutoff on the day of the run — `build_frame`
reads it, and asks the other half where one lists nothing; **(3)** the merge of pull request #85 and the map in force —
§0.0's `MERGE` and `MAP`, and `fingerprint`; **(4)** the host's room and memory — §0.0 and §0.3; **(5)** GitHub's own API,
which refuses this session — §4's last row; **(6)** whether the classifier lets the Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz87-ng0-natgas-follow.py`, the instrument, byte for byte

```python file=research/tz87-ng0-natgas-follow.py
#!/usr/bin/env python3
"""TZ-87 - NG0's gate: in Kalshi's daily natural gas market, KXNATGASD, does buying the side an informed order bought - here
a taker's order of fifty contracts or more - at a displayed ask no higher than the price that order paid, held to
settlement, earn after the taker's fee, by days? One look over 132 events of 2026-03-29 to 2026-12-22 whose trades, quotes
and results no one had read when this file was committed. The orders, the signals, the window, the band, the fee and the
reading are GF0's, whose committed instrument, research/tz78-gf0-gas-follow.py, is loaded by its SHA-256 and executed as it
stands; this file adds the market and its dates, the venue's archive, the terms of the reading and its decisions.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-87
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-78's, then this file's own; no request
    rehearse        two events read already, one of the archive and one of the live pages, against the figures of the
                    Architect's own program (G-REHEARSAL)
    frame census    the set's markets, then each one's trades, quotes and purchases, every reply kept (G-FRAME, G-CENSUS)
    recensus        both again from the kept replies alone, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com, anonymously, in rehearse, frame and census; GitHub's in verify; git against origin. It
writes under /root/tz87-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held.
Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-87-ng0-natgas-follow.md; the TZ is the specification.
"""

import calendar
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
    sys.stderr.write("tz87: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz87-ng0-natgas-follow.py"
GF0 = ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c")
WORK = "/root/tz87-work"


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

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

ANCHOR = "NG0's gate waits for TZ-87"      # the words of the map in force that say this TZ has not run
SERIES = "KXNATGASD"
# the 132 dates, every event the venue lists from the series' first to 2026-12-22 but those read before this file was
# written; an event's prices close at 17:00 in New York, and at 18:00 on the two dates marked +
DATES = ("MAR 29+ 30 31 APR 1 2 5+ 6 7 8 15 16 20 21 22 23 27 29 30 MAY 4 5 6 7 11 12 13 14 18 19 20 21 26 27 28 "
         "JUN 1 2 3 4 8 9 10 11 15 16 17 18 22 23 24 25 29 30 JUL 1 2 6 7 8 9 13 14 15 16 20 21 22 23 27 28 29 30 "
         "AUG 3 4 5 6 10 11 12 13 17 18 19 20 24 25 26 27 31 SEP 1 2 3 8 9 10 14 15 16 17 21 22 23 24 28 29 30 "
         "OCT 1 5 6 7 8 13 14 15 19 20 21 22 26 27 28 29 NOV 2 3 4 5 9 10 30 DEC 2 8 10 14 16 22")
AUTUMN = 1790812800          # 2026-10-01 00:00:00 UTC: the units a live unit's opening hangs on begin here
PYTH = 1788134400            # 2026-08-31 00:00:00 UTC: from it the market settles on Pyth's index, before it on the future
MIN_ORDER, LEAST = 50, 10    # contracts a signal holds at least: the rule's, and the smallest variant's
LONGEST = 3600               # seconds a variant waits after a signal at most
VARIANTS = (("the rule", {"min_order": 50}),             # over the same dates; the others decide nothing
            ("from 10 contracts, GF0's rule", {"min_order": 10}),
            ("from 25 contracts", {"min_order": 25}),
            ("from 100 contracts", {"min_order": 100}),
            ("ten minutes", {"min_order": 50, "wait_s": 600}),
            ("an hour", {"min_order": 50, "wait_s": 3600}),
            ("asks under 0.80", {"min_order": 50, "a_hi": Fr(799, 1000)}))
MIN_UNITS = 30               # units: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/400 for 30 to 132 units, their degrees of freedom one less: mpmath at 40 digits, rounded up
# at the ninth decimal, so that each tail is at most 1/400
T_CRIT = dict(enumerate((
    "3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573 2.985244060 "
    "2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128 2.948781311 "
    "2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965 2.924701037 "
    "2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217 2.907612561 "
    "2.906015287 2.904467941 2.902968218 2.901513953 2.900103111 2.898733775 2.897404142 2.896112508 2.894857270 "
    "2.893636909 2.892449993 2.891295165 2.890171142 2.889076707 2.888010708 2.886972051 2.885959697 2.884972661 "
    "2.884010003 2.883070831 2.882154298 2.881259594 2.880385949 2.879532627 2.878698929 2.877884184 2.877087754 "
    "2.876309028 2.875547423 2.874802380 2.874073364 2.873359864 2.872661391 2.871977473 2.871307662 2.870651524 "
    "2.870008647 2.869378631 2.868761094 2.868155670 2.867562006 2.866979762 2.866408612 2.865848242 2.865298349 "
    "2.864758643 2.864228843 2.863708678 2.863197890 2.862696225 2.862203442 2.861719307 2.861243594 2.860776086 "
    "2.860316572 2.859864849 2.859420721 2.858983996 2.858554493 2.858132033 2.857716444 2.857307560 2.856905220 "
    "2.856509269 2.856119555 2.855735932 2.855358259"
).split(), 30))
SPAN_S = 279960              # seconds of one-minute candles a request spans at most: 4,666, under the venue's 5,000
PROJECT_DAYS = 10
CENSUS_MAX_S = 14400         # census's fail-fast: its time projected after its first ten dates
EMPTY_MAX = 3                # dates that may list no market
SHORT = Fr(1, 1000)          # of the set's contracts, that its markets' trades may fall short of their volume
# two events read already (map section 5): one of the archive, Texas's peak demand of 2026-10-11, and one of the live pages
REH = {1791763200: "KXTXERCOTPEAKD-26OCT12", 1797984000: "KXNATGASD-26DEC2317"}
# their figures by the Architect's own program, minute by minute, none of this file's functions in it (TZ-87 section 1.5)
FIGURES = ("rows", "trades", "orders", "signals", "purchases", "won", "money")
EXPECTED = {"KXTXERCOTPEAKD-26OCT12": (19, 164, 97, 19, 4, 3, "21581/1000000"),
            "KXNATGASD-26DEC2317": (58, 1392, 1138, 285, 38, 30, "4249139/1000000")}
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "LATE": "NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS",
             "NO EARN": "THE ROUTE CLOSES", "UNDECIDABLE": "NO UNIT ON THIS READING"}


def events_of(text):
    """{a date's midnight, UTC: its event's ticker}, in order, from DATES' text. Pure."""
    got, month = {}, None
    for w in text.split():
        if w in g.MONTHS:
            month = g.MONTHS.index(w) + 1
            continue
        d = calendar.timegm((2026, month, int(w.rstrip("+")), 0, 0, 0))
        got[d] = "%s-%s%s" % (SERIES, g.day_tag(d), "18" if w.endswith("+") else "17")
    return got


SET = events_of(DATES)
EVENTS = {**SET, **REH}


# ---- the venue: its live pages, its archive, and the pace of the requests (TZ-87 section 1.3) -------------------------


class Paced(k0.Net):
    """TZ-56a's requests at the pace their cost allows: the venue refills an address by 200 tokens a second; a page of the
    archive's trades costs 10, one of the live trades or of candles 50."""

    def get(self, url):
        k0.GAP_S["api.elections.kalshi.com"] = 0.06 if "/historical/trades?" in url else 0.27
        return super().get(url)


def page_url(path, **q):
    return g.KALSHI + path + "?" + urllib.parse.urlencode([(k, v) for k, v in q.items() if v is not None])


def pages(src, path, key, **q):
    """A listing's items, page by page on the cursor until it ends: ([item], pages)."""
    got, cursor, n = [], None, 0
    while True:
        doc = src.json(page_url(path, cursor=cursor, **q))
        n += 1
        items = doc.get(key)
        assert isinstance(items, list), "a reply of %s without its %s" % (path, key)
        got += items
        cursor = doc.get("cursor") or None
        if not cursor or not items:
            return got, n


def listed(event, old, src):
    """An event's markets: from the archive where `old`, from the live pages where not, and where the one asked first
    lists none, from the other. Returns ([market], whether the archive holds them, pages)."""
    asked = 0
    for half in (old, not old):
        ms, n = pages(src, "/historical/markets" if half else "/markets", "markets", event_ticker=event, limit=1000)
        asked += n
        if ms:
            return ms, half, asked
    return [], old, asked


def contracts(trades):
    """The contracts of some trades, exact. Pure."""
    return sum((g.dec_text(x["count_fp"]) for x in trades), Fr(0))


def trades_of(row, src):
    """Every trade of a market, once by its id: from the half of the venue that lists the market, and where what was read
    does not add up to the volume the venue states, its block trades counted or not - trades on either side of the archive's
    cutoff, about which both halves hold some - from the other too. Returns (trades, contracts short, pages)."""
    got, asked, volume = {}, 0, g.dec_text(row["volume"])
    for half in (row["old"], not row["old"]):
        ts, n = pages(src, "/historical/trades" if half else "/markets/trades", "trades", ticker=row["ticker"], limit=1000)
        asked += n
        for x in ts:
            side = x.get("taker_outcome_side") or x.get("taker_side")
            assert x.get("taker_side") in (None, "", side), "a trade's two sides differ: %s" % x["trade_id"]
            got.setdefault(x["trade_id"], dict(x, taker_side=side))
        every, blocks = contracts(got.values()), contracts(x for x in got.values() if x.get("is_block_trade"))
        short = min(abs(volume - every), abs(volume - every + blocks))
        if not short:
            break
    return list(got.values()), short, asked


def close_text(side):
    """A minute's closing quote as the venue writes it: `close_dollars` on the live pages, `close` in the archive. Pure."""
    v = (side or {}).get("close_dollars", (side or {}).get("close"))
    return None if v is None else g.dec_text(v)


def quotes_of(row, until, src):
    """A market's quotes from its opening to second `until`: ([(the minute's end, yes bid, yes ask)], requests). A candle
    two spans share must agree."""
    path = ("/historical/markets/%s/candlesticks" % row["ticker"] if row["old"] else
            "/series/%s/markets/%s/candlesticks" % (row["ticker"].split("-")[0], row["ticker"]))
    got, a, asked = {}, row["open_us"] // US, 0
    while a < until:
        b = min(a + SPAN_S, until)
        cs = src.json(page_url(path, start_ts=a, end_ts=b, period_interval=1)).get("candlesticks")
        asked += 1
        assert isinstance(cs, list), "a candlestick reply without candles: %s" % row["ticker"]
        for c in cs:
            v = (close_text(c.get("yes_bid")), close_text(c.get("yes_ask")))
            e = int(c["end_period_ts"])
            assert got.setdefault(e, v) == v, "BLOCKED: %s's candle at %d differs between two spans" % (row["ticker"], e)
        a = b
    return [(e, v[0], v[1]) for e, v in sorted(got.items())], asked


# ---- the frame and the census, in the places of TZ-78's (TZ-87 section 1.3) --------------------------------------------


def class_of(m, event, day, old):
    """A listed market of `event`: (row, None), or (None, the first reason it is no row). Pure."""
    t = m.get("ticker")
    if not isinstance(t, str) or not t.startswith(event + "-") or m.get("event_ticker") != event:
        return None, "shape"
    if m.get("market_type") != "binary":
        return None, "type"
    if m.get("status") != "finalized":
        return None, "status"
    if m.get("result") not in ("yes", "no"):
        return None, "result"
    if not g.dec_text(m.get("volume_fp")) > 0:
        return None, "volume"
    return {"day": day, "ticker": t, "event": event, "old": old, "open_us": k0.us_of(m["open_time"]),
            "close_us": k0.us_of(m["close_time"]), "label": m["result"], "volume": m["volume_fp"]}, None


def build_frame(days, _lo, _hi, src, path):
    """Every market of the days' events, resolved yes or no and traded, sorted by day and ticker; the others counted by
    reason. The archive's cutoff, read first, says which half of the venue is asked first. Returns (rows, reasons, pages,
    the markets listed for each day)."""
    cut = k0.us_of(src.json(g.KALSHI + "/historical/cutoff")["market_settled_ts"]) // US
    rows, reasons, asked, per_day = [], collections.Counter(), 1, {}
    for d in days:
        ms, old, n = listed(EVENTS[d], d < cut, src)
        asked += n
        assert len({m.get("ticker") for m in ms}) == len(ms), "BLOCKED: a market of %s listed twice" % EVENTS[d]
        per_day[g.iso(d)] = len(ms)
        for m in ms:
            row, why = class_of(m, EVENTS[d], d, old)
            if row is None:
                reasons[why] += 1
            else:
                rows.append(row)
    rows.sort(key=lambda r: (r["day"], r["ticker"]))
    k0.write_once(path, b"".join(k0.jline(r) for r in rows))
    return len(rows), dict(sorted(reasons.items())), asked, per_day


def measure(row, src):
    """A row's record, free of its result: its trades and taker orders counted, the rule's signals, and each variant's
    purchases by TZ-78's follow. Its quotes are asked for only where a signal of a variant's stands at 0.50 or over - no
    ask of the band is at or under a lower price - and to the end of the last such signal's longest wait."""
    trades, short, asked = trades_of(row, src)
    orders, n, blocks = g.orders_of(trades, row["ticker"])
    could = [o[0] for o in g.signals_of(orders, LEAST) if o[3] >= g.A_LO]
    quotes, more = quotes_of(row, -(-min(row["close_us"], could[-1] + LONGEST * US) // US), src) if could else ([], 0)
    buys = {}
    for name, terms in VARIANTS:
        got = g.follow(orders, quotes, row["close_us"], **terms)
        buys[name] = {s: [v[0], k0.fr_text(v[1]), v[2], k0.fr_text(v[3])] for s, v in got.items() if v is not None}
    return {"day": row["day"], "ticker": row["ticker"], "trades": n, "blocks": blocks, "orders": len(orders),
            "short": k0.fr_text(short), "candles": len(quotes), "asked": asked + more, "buys": buys,
            "signals": [[o[0], o[1], k0.fr_text(o[2]), k0.fr_text(o[3])] for o in g.signals_of(orders, MIN_ORDER)]}


def census(frame_path, src, out_path, clock=time.monotonic):
    """Every row of the frame in its order: its record, one line, written as it is made; a first run writes the file, a
    later one must write the same bytes. After PROJECT_DAYS dates its time for all of them is projected and BLOCKED above
    CENSUS_MAX_S; at its end the contracts its markets' trades fall short of their volume are at most SHORT of it. Returns
    its summary, with the names TZ-78's modes print."""
    rows = g.read_rows(frame_path)
    days_n, per_day, sm, t0 = len({r["day"] for r in rows}), {}, collections.Counter(), clock()
    short = Fr(0)
    with open(out_path + ".tmp", "wb") as fd:
        for r in rows:
            d = g.iso(r["day"])
            if d not in per_day and len(per_day) == PROJECT_DAYS:
                spent = clock() - t0
                out("census: %d dates of %d in %.0f s; %.0f s projected for all" % (
                    PROJECT_DAYS, days_n, spent, spent * days_n / PROJECT_DAYS))
                assert spent * days_n <= CENSUS_MAX_S * PROJECT_DAYS, "BLOCKED: the census projected above %d s" % CENSUS_MAX_S
            rec = measure(r, src)
            fd.write(k0.jline(rec))
            made = len(rec["buys"][VARIANTS[0][0]])
            per_day[d] = per_day.get(d, 0) + made
            sm.update(rows=1, trades=rec["trades"], blocks=rec["blocks"], orders=rec["orders"], signals=len(rec["signals"]),
                      fills=made, requests=rec["asked"], candles=rec["candles"], uneven=rec["short"] != "0/1")
            short += k0.fr_of(rec["short"])
        fd.flush()
        os.fsync(fd.fileno())
    volume = sum((g.dec_text(r["volume"]) for r in rows), Fr(0))
    out("census: %d candles; the trades of %d markets do not add up to their volume, %s contracts of %s" % (
        sm["candles"], sm["uneven"], k0.dec(short, 2), k0.dec(volume, 2)))
    assert short <= SHORT * volume, "BLOCKED: more than %s of the set's contracts are in no trade read" % SHORT
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "trades", "blocks", "orders", "signals", "fills", "requests")} | {
        "digest": sha, "sha256": sha, "per_day": per_day, "days": len(per_day)}


# ---- TZ-78's instrument pointed at this TZ ---------------------------------------------------------------------------


def moved(value):
    """A path of TZ-78's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


NAMES = ("UA", "HEADERS", "NUMBER", "OWN_TZ", "BRANCH", "TAG", "MAP_REVISION", "MAP_ROWS")      # TZ-56a's file's too
OWN = ("PYFILE", "build_frame", "census", "DAYS", "NOT_BEFORE")                                 # TZ-78's file's alone
THEIRS = dict({name: getattr(g, name) for name in NAMES + OWN}, Net=k0.Net)
OURS = {"UA": "btc-5m-twap-tz87", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz87"}), "NUMBER": "TZ-87-",
        "OWN_TZ": "CryptoTZ/TZ-87-ng0-natgas-follow.md", "BRANCH": "tz-87-ng0-natgas-follow", "TAG": "tz-87-ng0-inputs",
        "MAP_REVISION": "2026-12-24-d", "MAP_ROWS": THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "build_frame": build_frame,
        "census": census, "DAYS": tuple(SET), "NOT_BEFORE": max(SET) + DAY, "Net": Paced}


def settle(names):
    """TZ-78's instrument, TZ-56a's under it and TZ-78's own table of TZ-56a's names, at `names`."""
    k0.Net = names["Net"]
    for name in OWN:
        setattr(g, name, names[name])
    for name in NAMES:
        setattr(g, name, names[name])
        setattr(k0, name, names[name])
        g.K0_SET[name] = names[name]


for _name, _value in list(vars(g).items()):
    if isinstance(_value, str) and moved(_value) != _value:
        setattr(g, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
    setattr(k0, _name, moved(_value))
settle(OURS)


@contextlib.contextmanager
def as_tz78():
    """TZ-78's own number, names, functions and pace, for its self-test alone, which asserts them; this TZ's after it."""
    gaps = dict(k0.GAP_S)
    settle(THEIRS)
    try:
        yield
    finally:
        settle(OURS)
        k0.GAP_S.update(gaps)


# ---- the units and the reading (TZ-87 section 1.4) -------------------------------------------------------------------


def records(path):
    """A file's records, one at a time."""
    with open(path, "rb") as fh:
        for line in fh:
            yield json.loads(line)


def books(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(ticker, side, minute,
    ask, money)]}}. Exact."""
    labels = {r["ticker"]: r["label"] for r in records(frame_path)}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for r in records(census_path):
        for name, got in r["buys"].items():
            for side, (m, a, _t, _p) in sorted(got.items()):
                ask = k0.fr_of(a)
                made[name][r["day"]].append((r["ticker"], side, m, ask, g.money(side, labels[r["ticker"]], ask)))
    return made


def reading_of(by_day, days):
    """The one look: the units - the dates with MIN_FILLS purchases or more - and TZ-78's look_reading of their means
    against 0 and against one cent, at the critical t of their number; fewer than MIN_UNITS, no test. Then the mean of the
    units from AUTUMN on, and the decision. Returns a dict, exact. Pure."""
    ud, means = g.unit_means(by_day, days)
    late = [x for d, x in zip(ud, means) if d >= AUTUMN]
    doc = {"reading": "UNDECIDABLE", "units": ud, "means": means, "late": sum(late, Fr(0)) / len(late) if late else None,
           "late_n": len(late), "crit": None}
    if len(ud) >= MIN_UNITS:
        doc["crit"] = T_CRIT[len(ud)]
        doc["reading"], doc["mean"], doc["var"] = g.look_reading(means, doc["crit"])
    said = doc["reading"]
    doc["decision"] = DECISIONS["LATE" if said == "EARN" and not (late and doc["late"] > g.DELTA) else said]
    return doc


def line_of(by_day, days):
    """The figures of some purchases over some dates. Pure."""
    ud, means = g.unit_means(by_day, days)
    rows = [f for d in days for f in by_day[d]]
    doc = {"dates": len(days), "purchases": len(rows), "won": sum(f[4] > 0 for f in rows), "units": len(ud),
           "money": g.dec(sum((f[4] for f in rows), Fr(0)), 2)}
    if rows:
        doc["a_contract"] = g.dec(sum((f[4] for f in rows), Fr(0)) / len(rows), 4)
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update(mean=g.dec(m, 4), t=g.t_text(m, s2, len(ud), 2), above_0=sum(x > 0 for x in means),
                   worst=g.dec(min(sum((f[4] for f in by_day[d]), Fr(0)) for d in ud), 2))
    return doc


def eras(days):
    """The barred parts of the set: by what the market settles on, and by month. Pure."""
    parts = [("settled on the future, to 2026-08-30", [d for d in days if d < PYTH]),
             ("settled on Pyth's index, from 2026-08-31", [d for d in days if d >= PYTH]),
             ("from 2026-10-01", [d for d in days if d >= AUTUMN])]
    for m in range(3, 13):
        parts.append(("2026-%02d" % m, [d for d in days if time.gmtime(d).tm_mon == m]))
    return [(name, ds) for name, ds in parts if ds]


def score_doc(frame_path, census_path, days):
    """The reading's document: each date's purchases, their money and whether it is a unit; the look and the decision; and,
    deciding nothing, the rule by parts of the set and the variants over all of it."""
    made = books(frame_path, census_path, days)
    mine = made[VARIANTS[0][0]]
    r = reading_of(mine, days)
    look = None if r["crit"] is None else {
        "mean": k0.fr_text(r["mean"]), "mean_12": g.dec(r["mean"]), "t": g.t_text(r["mean"], r["var"], len(r["units"])),
        "t_cent": g.t_text(r["mean"] - g.DELTA, r["var"], len(r["units"])), "t_crit": r["crit"],
        "above_0": sum(x > 0 for x in r["means"])}
    return {"dates": len(days), "units": [g.iso(d) for d in r["units"]], "reading": r["reading"], "decision": r["decision"],
            "look": look, "late_units": r["late_n"], "late_mean_12": None if r["late"] is None else g.dec(r["late"]),
            "by_date": {g.iso(d): {"event": EVENTS[d], "purchases": len(mine[d]), "won": sum(f[4] > 0 for f in mine[d]),
                                   "money": k0.fr_text(sum((f[4] for f in mine[d]), Fr(0))), "unit": d in r["units"],
                                   "list": [[f[0], f[1], f[2], k0.fr_text(f[3]), k0.fr_text(f[4])] for f in mine[d]]}
                        for d in days},
            "parts": {name: line_of(mine, ds) for name, ds in eras(days)},
            "variants": {name: line_of(made[name], days) for name, _terms in VARIANTS}}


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


def figures_of(root):
    """The rehearsal's figures by event, in FIGURES' order."""
    fpath, cpath, got = os.path.join(root, g.FRAME), os.path.join(root, g.CENSUS), {}
    made, recs = books(fpath, cpath, tuple(REH))[VARIANTS[0][0]], g.read_rows(cpath)
    for d, event in REH.items():
        mine = [r for r in recs if r["day"] == d]
        got[event] = (len(mine), sum(r["trades"] for r in mine), sum(r["orders"] for r in mine),
                      sum(len(r["signals"]) for r in mine), len(made[d]), sum(f[4] > 0 for f in made[d]),
                      sum((f[4] for f in made[d]), Fr(0)))
    return got


def mode_rehearse():
    """G-REHEARSAL: two events read already, by this file from the venue's pages, against EXPECTED; and that one of them is
    the archive's and the other the live pages'."""
    g.floor_check()
    g.phase(tuple(REH), 0, 0, g.REH, True, "rehearsal")
    halves = {r["event"]: r["old"] for r in g.read_rows(os.path.join(g.REH, g.FRAME))}
    equal = 0
    for event, got in figures_of(g.REH).items():
        for name, a, b in zip(FIGURES, got, EXPECTED[event]):
            same = a == (Fr(b) if name == "money" else b)
            equal += same
            out("G-REHEARSAL %s %-9s %s, the Architect's %s: %s" % (event, name, a, b, "equal" if same else "DIFFERENT"))
    out("G-REHEARSAL the halves of the venue: %s" % json.dumps(halves, sort_keys=True))
    want = len(FIGURES) * len(REH)
    assert equal == want and halves[REH[min(REH)]] is True, "BLOCKED: G-REHEARSAL %d of %d" % (equal, want)
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": equal}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (equal, want))


def mode_frame():
    """G-FRAME: the 132 events' markets, every reply kept; resumes from its kept replies."""
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    os.makedirs(g.RUN, exist_ok=True)
    fpath, net = os.path.join(g.RUN, g.FRAME), k0.Net()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(g.DAYS, 0, 0, src, fpath)
    empty = [d for d, n in per_day.items() if not n]
    old = sum(r["old"] for r in g.read_rows(fpath))
    out("frame: %d rows, %d of them the archive's; others %s; %d requests, %d replayed; retries %s" % (
        rows, old, reasons, asked, src.kept, dict(net.retries)))
    out("frame: markets listed by date %s" % json.dumps({d[5:10]: n for d, n in per_day.items()}))
    assert len(empty) <= EMPTY_MAX, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d rows over %d dates; dates with no market %d" % (rows, len(per_day) - len(empty), len(empty)))


def mode_score():
    """The look, its decision, the parts and the variants; written once, a second run asserting the same bytes."""
    st = g.load_state()
    g.label_gate(st)
    doc = score_doc(os.path.join(g.RUN, g.FRAME), os.path.join(g.RUN, g.CENSUS), g.DAYS)
    for d, u in doc["by_date"].items():
        out("date %s: %d purchases, %d won, money %s at one contract each%s" % (
            d[:10], u["purchases"], u["won"], g.dec(g.fr_of(u["money"]), 4), "" if u["unit"] else " - not a unit"))
    for kind in ("parts", "variants"):
        for name, x in doc[kind].items():
            out("barred, %s: %s: %s" % (kind, name, json.dumps(x, sort_keys=True)))
    if doc["look"]:
        out("LOOK at %d units of %d dates: mean %s a contract, t %s against 0, %s against one cent, critical %s; %d units "
            "above 0" % (len(doc["units"]), doc["dates"], doc["look"]["mean_12"], doc["look"]["t"], doc["look"]["t_cent"],
                         doc["look"]["t_crit"], doc["look"]["above_0"]))
    out("SINCE 2026-10-01: %d units, mean %s" % (doc["late_units"], doc["late_mean_12"]))
    k0.write_once(os.path.join(g.RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("READING %s over %d units; %s" % (doc["reading"], len(doc["units"]), doc["decision"]))


def release_plan():
    """(asset name, source path, whether it is gzipped here). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz87-frame.jsonl.gz", os.path.join(run, g.FRAME), True),
            ("tz87-census.jsonl.gz", os.path.join(run, g.CENSUS), True),
            ("tz87-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz87-raw-census.jsonl.gz", os.path.join(run, g.RAW_CENSUS), False),
            ("tz87-score.json", os.path.join(run, "score.json"), False),
            ("tz87-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), False),
            ("tz87-rehearsal-raw-census.jsonl.gz", os.path.join(reh, g.RAW_CENSUS), False)]


def mode_pack():
    st = g.load_state()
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
        "TZ-87, NG0's gate on Kalshi's daily natural gas market, 132 events of KXNATGASD dated 2026-03-29 to 2026-12-22: the "
        "frame, the census of their orders and of the rule's purchases, every reply of the venue they rest on, the score, "
        "and the rehearsal's replies. Instrument research/%s at %s, over research/%s. Every reply is one gzip member of one "
        "JSON line.\n" % (PYFILE, commit, GF0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (
        len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _j(obj):
    return json.dumps(obj).encode("utf-8")


def _m(event, strike, volume, result="yes", mtype="binary", status="finalized", hours=36, whose=None):
    d = [k for k, v in EVENTS.items() if v == event][0]
    close = d + 22 * 3600
    return {"ticker": "%s-%s" % (event, strike), "event_ticker": whose or event, "market_type": mtype, "status": status,
            "result": result, "volume_fp": volume, "open_time": g.iso(close - hours * 3600), "close_time": g.iso(close)}


def _t(i, ticker, at_us, side, price, count, block=False, old=False):
    """A trade as the venue writes it; the archive's without the side it calls deprecated."""
    no = format(k0.D(1) - k0.D(price), "f")
    x = {"trade_id": "t%d" % i, "ticker": ticker, "taker_outcome_side": side, "count_fp": count, "is_block_trade": block,
         "yes_price_dollars": price if side == "yes" else no, "no_price_dollars": no if side == "yes" else price,
         "created_time": "%s.%06dZ" % (g.iso(at_us // US)[:-1], at_us % US)}
    return x if old else dict(x, taker_side=side)


def _c(end, bid, ask, old):
    k = "close" if old else "close_dollars"
    return {"end_period_ts": end, "yes_bid": {k: bid}, "yes_ask": {k: ask}}


class Pages:
    """A venue of the self-test's: markets by event, trades by ticker and candles by ticker on either half, served as the
    requests ask for them, `size` items a page; a request it does not know is a failed assert."""

    def __init__(self, cut, markets, trades, candles, size=1000):
        self.cut, self.markets, self.trades, self.candles, self.size, self.asked = cut, markets, trades, candles, size, []
        self.retries, self.count = {}, {}

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        path, q = parts.path[len("/trade-api/v2"):], dict(urllib.parse.parse_qsl(parts.query))
        if path == "/historical/cutoff":
            return _j({"market_settled_ts": g.iso(self.cut), "trades_created_ts": g.iso(self.cut)})
        old = path.startswith("/historical/")
        if path.endswith("/candlesticks"):
            t = path.split("/")[-2]
            assert (old, t) in self.candles and q["period_interval"] == "1", "selftest: no candles for %s" % url
            a, b = int(q["start_ts"]), int(q["end_ts"])
            assert 0 < b - a <= 300000, "a span the venue refuses"
            return _j({"ticker": t, "candlesticks": [c for c in self.candles[old, t] if a <= c["end_period_ts"] <= b]})
        key, name, book = ("trades", "ticker", self.trades) if path.endswith("/trades") else (
            "markets", "event_ticker", self.markets)
        assert path in ("/markets", "/historical/markets", "/markets/trades", "/historical/trades") and q["limit"] == "1000"
        got, i = book.get((old, q[name]), []), int(q.get("cursor", 0))
        return _j({key: got[i:i + self.size], "cursor": str(i + self.size) if i + self.size < len(got) else ""})


def drawn(seed):
    """A market drawn from a seed: (row, trades, candles), busy enough that every branch of the rule is met."""
    import random
    r, d = random.Random(seed), min(SET)
    old = r.random() < .5
    m = _m(SET[d], "T%d" % seed, "0", r.choice(("yes", "no")), hours=r.choice((3, 5, 90)))
    a, b = k0.us_of(m["open_time"]) // US, k0.us_of(m["close_time"]) // US
    at = sorted(r.randrange(max(a, b - 5 * 3600) * US, b * US) for _ in range(r.randrange(0, 16)))
    trades = [_t(i, m["ticker"], t, r.choice(("yes", "no")), "0.%02d" % r.randrange(2, 99), str(r.choice(
        (1, 9, 10, 25, 49, 50, 100, 400))), r.random() < .05, old) for i, t in enumerate(at)]
    candles, bid, e = [], r.randrange(5, 90), a + 60
    while e <= b:
        bid = min(94, max(1, bid + r.randrange(-6, 7)))
        candles.append(_c(e, "0.%02d" % bid, "0.%02d" % min(99, bid + r.randrange(1, 9)), old))
        e += 60 * r.choice((1, 1, 2, 7, 30) if b - e < 6 * 3600 else (60, 240, 300))
    m["volume_fp"] = str(sum(int(t["count_fp"]) for t in trades))
    return old, m, trades, candles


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
        "TZ-87-", "CryptoTZ/TZ-87-ng0-natgas-follow.md", "tz-87-ng0-inputs", "tz-87-ng0-natgas-follow", "btc-5m-twap-tz87",
        "btc-5m-twap-tz87") and (g.PYFILE, g.TAG, g.BRANCH, g.WORK, k0.WORK, k0.STATE) == (
        PYFILE, "tz-87-ng0-inputs", "tz-87-ng0-natgas-follow", WORK, WORK, WORK + "/state.json") and
       (g.build_frame, g.census, k0.Net) == (build_frame, census, Paced), "a name of TZ-78's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7],
       "a path of the tree moved, and no other")
    # the dates
    e = lambda *a: calendar.timegm(a + (0,) * (6 - len(a)))
    ds = list(SET)
    read = [e(2026, 11, d) for d in range(12, 29)] + [e(2026, 12, d) for d in (1, 3, 7, 9, 15, 17, 21, 23, 24)]
    ok(len(SET) == 132 == len(set(SET.values())) and ds == sorted(ds) and (ds[0], ds[-1]) == (e(2026, 3, 29), e(2026, 12, 22))
       and not set(ds) & set(read) and not set(ds) & set(REH) and (AUTUMN, PYTH) == (e(2026, 10, 1), e(2026, 8, 31)) and
       sum(d >= AUTUMN for d in ds) == 29 and sum(d >= PYTH for d in ds) == 47 and
       (SET[ds[0]], SET[e(2026, 4, 5)], SET[e(2026, 11, 10)]) == ("KXNATGASD-26MAR2918", "KXNATGASD-26APR0518",
                                                                  "KXNATGASD-26NOV1017") and
       sum(v.endswith("18") for v in SET.values()) == 2 and
       {time.gmtime(d).tm_wday for d in ds if not SET[d].endswith("18")} == {0, 1, 2, 3} and g.DAYS == tuple(SET),
       "132 dates in order, Mondays to Thursdays but two Sundays, none of them read before, 29 of them since October")
    # the reading: its critical t's, and its answers on drawn units
    ok(sorted(T_CRIT) == list(range(30, 133)) and all(
        -1e-10 < 1 - g.t_tail(float(c), u - 1) * 400 < 1e-7 for u, c in T_CRIT.items()) and MIN_UNITS == 30 and
       g.ALPHA == Fr(1, 400), "a critical t for every number of units from 30 to 132, its tail 1/400 and never above")
    cents = lambda days, f, k=5: {d: [("t", "yes", 0, Fr(1, 2), Fr(f(i), 100))] * (k if d in days else 0) for i, d in enumerate(ds)}
    wave = lambda m: lambda i: m + (3 if i % 2 else -3)
    said = lambda by: (lambda r: (r["reading"], r["decision"], len(r["units"]), r["late_n"]))(reading_of(by, ds))
    ok(said(cents(ds, wave(4))) == ("EARN", "THE LIVE UNIT'S TZ COMES NEXT", 132, 29) and
       said(cents(ds, wave(0))) == ("NO EARN", "THE ROUTE CLOSES", 132, 29) and
       said(cents(ds, lambda i: 1 + (40 if i % 2 else -40))) == ("UNDECIDABLE", "NO UNIT ON THIS READING", 132, 29),
       "four cents a contract by days earn; none closes the route; a cent under a deviation of forty decides nothing")
    ok(said(cents(ds, lambda i: wave(6 if ds[i] < AUTUMN else 0)(i)))[:2] == ("EARN", DECISIONS["LATE"]) and
       said(cents([d for d in ds if d < AUTUMN], wave(6)))[1:] == (DECISIONS["LATE"], 103, 0) and
       said(cents([d for d in ds if d < AUTUMN], wave(6), 4)) == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 0, 0),
       "an EARN whose units since October mean a cent or less, or are none, opens no unit; four purchases are no unit")
    ok(said(cents(ds[:29], wave(9)))[:3] == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 29) and
       said(cents(ds[:30], wave(9)))[0] == "EARN" and [reading_of(cents(ds[:u], wave(9)), ds)["crit"] for u in (30, 80, 132)]
       == ["3.038046745", "2.888010708", "2.855358259"], "twenty-nine units are not read; thirty are, each number at its own "
       "critical t")
    # the frame: two halves of the venue, two pages, every reason; and the census: a market on both sides of the cutoff
    k0.MODE[0] = "selftest"
    d1, d2, d3 = e(2026, 4, 1), e(2026, 11, 10), e(2026, 12, 22)
    e1, e2, e3 = EVENTS[d1], EVENTS[d2], EVENTS[d3]
    m1 = [_m(e1, "T1", "119"), _m(e1, "T2", "30", "no"), _m(e1, "T3", "5", mtype="scalar"), _m(e1, "T4", "5", ""),
          _m(e1, "T5", "0.00"), _m(e1, "T6", "5", status="determined"), _m(e1, "T7", "5", whose=e2)]
    m2, m3 = [_m(e2, "T1", "170", "no")], [_m(e3, "T1", "60", hours=84), _m(e3, "T2", "7")]
    t1, t2, t3 = d1 + 6 * 3600, d2 + 6 * 3600, d3 - 62 * 3600 + SPAN_S
    a1, b1, c1, c3, c4 = (x + s for x, s in ((e1, "-T1"), (e1, "-T2"), (e2, "-T1"), (e3, "-T1"), (e3, "-T2")))
    trades = {(True, a1): [_t(1, a1, t1 * US + 250000, "yes", "0.59", "40", old=True), _t(2, a1, t1 * US + 250000, "yes",
                                                                                         "0.62", "20", old=True),
                           _t(3, a1, (t1 + 100) * US, "no", "0.30", "9", old=True),
                           _t(4, a1, (t1 + 200) * US, "yes", "0.61", "50", True, True)],
              (True, b1): [_t(5, b1, t1 * US, "no", "0.55", "30", old=True),       # its volume leaves its block out
                           _t(10, b1, (t1 + 50) * US, "yes", "0.45", "40", True, True)],
              (True, c1): [_t(6, c1, t2 * US, "no", "0.70", "100", old=True)],      # either side of the cutoff, one on both
              (False, c1): [_t(6, c1, t2 * US, "no", "0.70", "100"), _t(7, c1, (t2 + 600) * US, "no", "0.80", "70")],
              (False, c3): [_t(8, c3, (t3 + 3600) * US, "yes", "0.70", "60")], (False, c4): [_t(9, c4, t3 * US, "yes", "0.50", "7")]}
    candles = {(True, a1): [_c(t1 + 120, "0.55", "0.65", True), _c(t1 + 300, "0.55", "0.59", True)],
               (True, b1): [_c(t1 + 180, "0.45", "0.60", True)],
               (True, c1): [_c(t2 + 60, "0.19", "0.30", True), _c(t2 + 780, "0.22", "0.24", True)],
               # opened 84 hours before its close: its quotes take two requests, the one that stands is on their border
               (False, c3): [_c(t3, "0.60", "0.68", False)]}
    world = Pages(e(2026, 11, 8), {(True, e1): m1, (True, e2): m2, (False, e3): m3}, trades, candles, size=4)
    root = os.path.join(g.ST_ROOT, "world")
    os.makedirs(g.ST_ROOT)
    days = (d1, d2, d3)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, k0.Source(k0.Sink(root + "-rf.gz"), world), root + "-frame.jsonl")
    kept = g.read_rows(root + "-frame.jsonl")
    ok((rows, asked) == (5, 6) and per_day == {g.iso(d1): 7, g.iso(d2): 1, g.iso(d3): 2} and
       reasons == {"result": 1, "shape": 1, "status": 1, "type": 1, "volume": 1} and
       [(r["ticker"], r["old"], r["label"]) for r in kept] == [(a1, True, "yes"), (b1, True, "no"), (c1, True, "no"),
                                                              (c3, False, "yes"), (c4, False, "yes")] and
       [urllib.parse.urlsplit(u).path[13:] for u in world.asked] == ["/historical/cutoff", "/historical/markets",
                                                                      "/historical/markets", "/markets", "/historical/markets",
                                                                      "/markets"],
       "the archive asked first for a date before its cutoff, the live pages for one after it, and the other where the first "
       "lists none; two pages; every reason met")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), world), root + "-census.jsonl")
    recs = {r["ticker"]: r for r in g.read_rows(root + "-census.jsonl")}
    rule = {t: r["buys"]["the rule"] for t, r in recs.items()}
    ok(rule == {a1: {"yes": [t1 + 300, "59/100", t1 * US + 250000, "3/5"]}, b1: {},
                c1: {"no": [t2 + 780, "39/50", (t2 + 600) * US, "4/5"]},
                c3: {"yes": [t3 + 3720, "17/25", (t3 + 3600) * US, "7/10"]}, c4: {}} and
       recs[b1]["buys"]["from 10 contracts, GF0's rule"] == {"no": [t1 + 180, "11/20", t1 * US, "11/20"]} and
       recs[b1]["buys"]["from 25 contracts"] != {} == recs[b1]["buys"]["from 100 contracts"] and
       recs[c1]["buys"]["from 100 contracts"] == {} and
       (recs[a1]["trades"], recs[a1]["blocks"], recs[a1]["orders"]) == (4, 1, 2),
       "the purchases by hand: an order of two trades, sixty at 0.60, met at 0.59 five minutes on; thirty contracts a "
       "variant's signal alone; a signal of the live pages after one of the archive's; an ask of the request before")
    ok((sm["rows"], sm["trades"], sm["blocks"], sm["orders"], sm["signals"], sm["fills"]) == (5, 10, 2, 7, 4, 3) and
       sm["per_day"] == {g.iso(d1): 1, g.iso(d2): 1, g.iso(d3): 1} and sm["requests"] == 11 and
       [recs[t]["asked"] for t in (a1, b1, c1, c3, c4)] == [2, 2, 3, 3, 1] and all(r["short"] == "0/1" for r in recs.values()),
       "the census's sums; no quote asked for where no order could buy")
    # the same bytes from the kept replies alone; a market whose trades fall short; the clock
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl")
    lame = Pages(world.cut, world.markets, {k: v for k, v in trades.items() if k != (False, c1)}, candles, size=4)
    ok(again["sha256"] == sm["sha256"] and "are in no trade read" in says(
        census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rl.gz"), lame), root + "-lame.jsonl"),
       "a second census writes the same bytes; trades that do not add up to the volume are BLOCKED")
    tick, old_days = iter(range(0, 10 ** 9, 200)), PROJECT_DAYS
    try:
        globals()["PROJECT_DAYS"] = 1
        slow = says(census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-slow.jsonl",
                    clock=lambda: next(tick) * 30)
        fine = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                      clock=lambda: next(tick) * 20)
    finally:
        globals()["PROJECT_DAYS"] = old_days
    ok("projected above 14400" in slow and fine["sha256"] == sm["sha256"] and PROJECT_DAYS == 10,
       "the fail-fast: 6,000 s a date for three dates refused, 4,000 let through")
    # the purchases of drawn markets, asked for as the census asks, are TZ-78's own over every quote of the market
    same = met = asked_n = unasked = 0
    for seed in range(300):
        old, m, ts, cs = drawn(seed)
        row, why = class_of(m, m["event_ticker"], min(SET), old)
        if row is None:
            same += why == "volume"
            continue
        src = k0.Source(k0.Sink(root + "-d%d.gz" % seed), Pages(0, {}, {(old, row["ticker"]): ts}, {(old, row["ticker"]): cs}))
        rec = measure(row, src)
        whole = [(c["end_period_ts"], close_text(c["yes_bid"]), close_text(c["yes_ask"])) for c in cs]
        orders = g.orders_of([dict(t, taker_side=t["taker_outcome_side"]) for t in ts], row["ticker"])[0]
        want = {name: {s: [v[0], k0.fr_text(v[1]), v[2], k0.fr_text(v[3])] for s, v in g.follow(
            orders, whole, row["close_us"], **terms).items() if v is not None} for name, terms in VARIANTS}
        same += rec["buys"] == want and all(k0.fr_of(x[1]) < Fr(4, 5) for x in want["asks under 0.80"].values())
        met += bool(want["the rule"])
        asked_n += rec["candles"] > 0
        unasked += rec["candles"] == 0
    ok(same == 300 and met > 60 and asked_n > 150 and unasked > 20, "300 drawn markets: the census's purchases are follow's "
       "over every quote: %d, %d with a purchase, %d with quotes, %d without" % (same, met, asked_n, unasked))
    # the books and the document
    made = books(root + "-frame.jsonl", root + "-census.jsonl", days)
    mine = made["the rule"]
    ok(mine[d1] == [(a1, "yes", t1 + 300, Fr(59, 100), 1 - Fr(59, 100) - Fr(7, 100) * Fr(59, 100) * Fr(41, 100))] and
       [f[4] > 0 for d in days for f in mine[d]] == [True, True, True] and mine[d2][0][1] == "no" and
       made["from 10 contracts, GF0's rule"][d1][1][4] == g.money("no", "no", Fr(11, 20)), "each purchase joined to its result")
    doc = score_doc(root + "-frame.jsonl", root + "-census.jsonl", days)
    ok(doc["reading"] == "UNDECIDABLE" and doc["look"] is None and doc["units"] == [] and list(doc["variants"]) == [
        v[0] for v in VARIANTS] and doc["variants"]["the rule"]["purchases"] == 3 and
       [x for x in doc["parts"] if not x.startswith("2026")] == ["settled on the future, to 2026-08-30",
                                                                 "settled on Pyth's index, from 2026-08-31", "from 2026-10-01"]
       and sum(x["purchases"] for k, x in doc["parts"].items() if k.startswith("2026-")) == 3 and
       sum(doc["parts"][k]["dates"] for k in list(doc["parts"])[:2]) == 3, "the document of three dates; its parts add up")
    ok(len(eras(ds)) == 13 and sum(len(x) for _n, x in eras(ds)[3:]) == 132 and VARIANTS[0] == ("the rule", {"min_order": 50})
       and (MIN_ORDER, LEAST, LONGEST) == (50, min(v[1]["min_order"] for v in VARIANTS), max(
           v[1].get("wait_s", 0) for v in VARIANTS)) and [tuple(v[1].values()) for v in VARIANTS] == [
        (50,), (10,), (25,), (100,), (50, 600), (50, 3600), (50, Fr(799, 1000))],
       "the parts of the set; the rule's terms, the variants', and what they ask for at most")
    # the map in force
    row = "| `a.py` | 1 | 2 | %s | `" + "0" * 64 + "` |"
    text = "**Revision string:** `%s`\n" + "\n".join("| `%s` — x | `%s` |" % kv for kv in k0.ANCHORS.items()) + "\n" + \
        "\n".join(row % s for s in ("frozen", "frozen", "tracked", "reported")) + \
        "\n**This revision's table holds %d rows — 2 `frozen`, 1 `tracked`, 1 `reported`.**\n" + ANCHOR
    least = OURS["MAP_REVISION"]
    ok([len(k0.ROW.findall(text)), len(k0.ANCHOR_ROW.findall(text % (least, 4)))] == [4, 6] and
       [map_reading(text % x)[1] for x in ((least, 4), ("2026-12-28-b", 4), ("2027-01-01-a", 4), ("2026-12-24-c", 4),
                                          ("2026-12-28-b", 5))] == [True, True, True, False, False] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(ANCHOR, ""))[1] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(k0.ANCHORS["A1"], "0" * 12))[1],
       "a later map serves where it says this TZ waits, holds the anchors and counts its rows")
    # the requests, their pace, the opens, the order of the passes
    venue = (g.KALSHI + "/historical/trades?ticker=x",)
    ok(all(g.policy(m, "urllib.Request", venue) is None and k0.policy(g.K0_MODE[m], "urllib.Request", venue, WORK) is None
           for m in ("rehearse", "frame", "census")) and
       all(g.policy(m, "urllib.Request", venue) for m in ("score", "pack", "recensus", "fingerprint", "selftest")) and
       g.policy("frame", "open", ("/var/lib/live-records/ledger.jsonl", "w", 0)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None,
       "the venue asked by three modes; this TZ's tree written and no other")
    waits, clock = [], [0.0]
    real = k0.time.monotonic

    class Answer:
        status, headers = 200, {}
        __enter__ = lambda self: self
        __exit__ = lambda self, *a: None
        read = lambda self: b"{}"
    try:
        k0.time.monotonic = lambda: clock[0]
        net = k0.Net(sleep=lambda s: (waits.append(round(s, 2)), clock.__setitem__(0, clock[0] + s)), opener=lambda *a, **k: Answer())
        for path in ("/markets/trades?a", "/historical/trades?a", "/historical/trades?b", "/historical/markets/x/candlesticks?a",
                     "/markets?a"):
            net.get(g.KALSHI + path)
    finally:
        k0.time.monotonic = real
    ok(waits == [0.06, 0.06, 0.27, 0.27], "sixteen pages of the archive's trades a second, under four of anything else: %r" % waits)
    was_state, was_floor = g.load_state, g.floor_check
    try:
        g.load_state, g.floor_check = lambda: {}, lambda: None
        gate = [says(mode_score), says(mode_pack), says(mode_frame)]
    finally:
        g.load_state, g.floor_check = was_state, was_floor
    ok(["no G-REHEARSAL or DETERMINISM PASS" in x for x in gate[:2]] == [True, True] and "no pass of rehearse" in gate[2],
       "no result is read before the passes, no market of the set before the rehearsal")
    # the rehearsal's figures against EXPECTED's shape
    ok([len(v) for v in EXPECTED.values()] == [len(FIGURES)] * 2 and set(EXPECTED) == set(REH.values()) and
       all(Fr(v[-1]) for v in EXPECTED.values()) and [g.day_tag(d) for d in REH] == ["26OCT12", "26DEC23"], "two events, seven figures each")
    # the modes themselves, each under its own hooks' policy, over the same world: a rehearsal of two of its events against
    # figures made by hand, the passes in their order, each writing the same bytes twice, and the pack that verify reads
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate",
             "git", "floor_check", "DAYS")
    before, st, ours = {name: getattr(g, name) for name in names}, {}, (REH, EXPECTED, EMPTY_MAX)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40,
            "floor_check": lambda: None, "DAYS": days}
    by_hand = {e1: (2, 6, 3, 1, 1, 1, k0.fr_text(g.money("yes", "yes", Fr(59, 100)))),
               e3: (2, 2, 2, 1, 1, 1, k0.fr_text(g.money("yes", "yes", Fr(68, 100))))}
    done = []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = lambda: world
        globals().update(REH={d1: e1, d3: e3}, EXPECTED=by_hand, EMPTY_MAX=0)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", g.mode_census), ("recensus", g.mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            doc = json.load(fh)
        ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET) and doc["assets_n"] == len(doc["assets"]) == 7 and
           all(g.sha256_file(os.path.join(g.RELEASE_DIR, a["asset"])) == a["sha256"] for a in doc["assets"]) and
           st["census"]["fills"] == 3 and st["rehearse"]["equal"] == 14, "every pass under its own policy, the pack as verify reads it")
        globals().update(EXPECTED=dict(by_hand, **{e1: (2, 6, 3, 1, 1, 0) + by_hand[e1][-1:]}))
        g.REH, g.RUN, g.DAYS = root + "-reh2", root + "-run2", (d1, e(2026, 4, 2))
        wrong = says(mode_rehearse), says(mode_frame)
        ok("13 of 14" in wrong[0] and "no market listed for ['2026-04-02" in wrong[1], "one figure off, or one date more without "
           "a market than the run allows, is BLOCKED")
    finally:
        k0.Net = Paced
        globals().update(REH=ours[0], EXPECTED=ours[1], EMPTY_MAX=ours[2])
        for name, value in before.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(len(release_plan()) == 7 and all(x[0].startswith("tz87-") and k0._under(x[1], WORK) for x in release_plan()),
       "the Release's seven assets, each of this TZ's tree")
    shutil.rmtree(g.ST_ROOT)
    out("SELFTEST PASS: %d checks of TZ-87's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "selftest": mode_selftest,
             "rehearse": mode_rehearse, "frame": mode_frame, "census": g.mode_census, "recensus": g.mode_recensus,
             "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify, "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    g.MODE[0], k0.MODE[0], rc = mode, g.K0_MODE[mode], 1
    try:
        if mode in ("rehearse", "frame", "census", "recensus", "score", "pack"):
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
