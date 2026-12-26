# TZ-90b — SE0's gate, its instrument made to read a price level of a million shares: in Polymarket's daily markets on single stocks, does buying the side that the stock's own public price says is too cheap earn, held to settlement? — no money, no key, no order

**Canonical filename:** `TZ-90b-se0-stocks-past.md`. The committed file takes this name and no other.

**Corrects TZ-90a** (CANON hard rule 4), BLOCKED on 2026-12-25 in `census`, at the 50th of the set's `138` hours, before any
purchase was computed. The archive writes a size as a decimal of eighteen digits, and DuckDB reckoned the instrument's
`size * 1000000` in eighteen digits too, where a level of a million shares or more does not fit: the hour `2026-05-06T15` holds
one, and the reader stopped. No stock's market of an odd date holds a level so large, and the Architect had proved the reader on
those alone. The fault is his design, not the host's or the Executor's.

**What changes, and nothing else:** a size is widened before it is multiplied (§1.3, `HOUR_SQL`); and an error of the reader's is
printed with its digits struck out (`read_hour`), because TZ-90a's traceback had quoted one level's size into its log. **The dates,
the markets, the chance, the rule, what an ask is, the reading, its critical values, its decisions and the rehearsal stay as TZ-90a
fixed them**, and may be judged now because no one has computed a score of them (CANON PART II).

**What is new is what was done before this file was sent.** Two runs had stopped on what a file of the set held and no file of the
odd dates did. So the Architect gave this very instrument the run's own `138` files, as the rule on readiness asks (CANON hard rule
8): on 2026-12-26 its `rehearse`, `frame`, `census` and `recensus` went through them from the first to the last. **He read whether
each hour was read, each date's breaks and each gate's line, and nothing of a book, a purchase or a result: the counts of purchases
were struck out before anything was printed, `score` was not run, its files were given to nothing but a hash, and all were removed**
(§5). The rule, its reading and its decisions had stood on `main` since `10313df`, before that read, and this file moves none of
them.

**Written 2026-12-26, and run at any hour once it is uploaded:** every date it reads is past, so its answer comes the hour it
runs.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of books no one has read.

**Required System Map revision:** `2026-12-26-b`, **or any later one** that still says `SE0's gate waits for TZ-90b`; it ships
with this TZ in one upload. The map in force is asked for the anchors below, and its table is compared with the tree whole
(§0.2).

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
code table's rows of `research/tz56-k0-favourite.py`, `research/tz78-gf0-gas-follow.py` and `research/tz88-te0-truev.py`; §5,
the row of what has been read on Polymarket's past books; §6, its rows `host`, `host identity, for TZ host gates`, `the capture
host's memory`, `git remote`, `disk`, `disk floors and caps, as each code reads them`, `memory`, `sandbox limit — network`,
`GitHub Releases — the archives' destination`, `sandbox limit — destructive actions`, `harness — background output` and the
archive's; §7 items 77, 82, 91, 95, 118, 119, 124, 137, 138, 144, 150, 174, 228, 254, 255, 270, 290 — its part (4) — and 309 to
314; §9, the row O22.

**Host gate:** §0.3 — the capture host, for its interpreter, its forensic store and `gh`. No unit of it is read or touched,
and the Kalshi host is not reached.

**Written authorization (contract §10).** Anonymously, by the instrument's four modes that §5 names:
`files.pythonhosted.org`, one file; `gamma-api.polymarket.com`, `data.binance.vision` and `dl.pendulumflow.com`; `git` and
`gh` for the branch, its pull request, the closing of TZ-90a's and the Release, and GitHub's public pages for the Release's
proof. No other host is asked for anything.

**Money: none. Time:** about an hour and a half of wall clock, most of it the archive's downloads, `62` GB read one file at a
time and none of it kept but what the rule needs. **No step is the Boss's** between his `EXECUTE` and the report.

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
if len(rev) != 1 or rev[0] < "2026-12-26-b" or "SE0's gate waits for TZ-90b" not in text:
    why.append("MAP")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub не та версия SYSTEM-MAP.md: загрузите в корень
файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-90b.»; `ROOM` — «На сервере сейчас
мало места или памяти: отправьте EXECUTE TZ-90b через час.» Then:

```
mkdir /root/tz90b-work /root/tz90b-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz90b-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz90b-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz90b-se0-stocks.py": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6",
        "research/tz88-te0-truev.py": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0",
        "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-90b-se0-stocks-past.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz90b-se0-stocks.py")
found = {"research/tz90b-se0-stocks.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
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
| `research/tz90b-se0-stocks.py`, Appendix A | 1,328 | 80,020 | `908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6` |
| `research/tz88-te0-truev.py` | 1,259 | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Four lines, or BLOCKED; the last three files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz90b-work/stage/research/tz90b-se0-stocks.py`, and **`I`** the same of `/root/tz90b-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz90b-work`, which every mode asserts. Then **B-LIBRARY**, one paste, the
Executor's attempt first, the Boss's where it is refused (§3):

```
cd /root/tz90b-work && nice -n 19 /root/tz04a-env/venv/bin/python -B stage/research/tz90b-se0-stocks.py library >> logs/01-library.log 2>&1; cat logs/01-library.log
```

DuckDB `2.0.1`, one wheel of `24,944,619` bytes by its SHA-256 from Python's own package index, unpacked under the work tree and
leaving with it, because the archive's files are Parquet: `LIBRARY PASS` and `exit 0`. Then `I0 selftest` into
`logs/01-selftest.log`, before its first use here (CANON PART VI, its eighth rule), whose worlds print gates of their own, one made
to differ on purpose — its last two lines decide: **`SELFTEST PASS: 40 checks`** and `exit 0`. Anything else is BLOCKED.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 against **the map in force** in
`/root/btc-5m-twap`: one revision string, `2026-12-26-b` or later; the words this TZ waits by; the six anchors, `A2`, `A4`,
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
echo "$S" | tee /root/tz90b-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

**Memory `157,499,106` bytes available**, the loaded files' own floor, above every mode's peak — the largest read in the
Architect's session `136,085,504` bytes, `rehearse`'s, and `125,915,136` over the set's own `138` files (§5).
**Disk `4,361,691,000` bytes free** while anything is written and `5,661,691,000` at a mode's start, the difference this run's
bound: one hour of the archive at a time, `632,868,397` bytes the largest of the set's `138`, removed once
read; the library, `90,000,000`; what is kept, under `120,000,000`; the worktree, `33,000,000`.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-90b*' 'refs/tags/tz-90b*'; echo "refs exit=$?"
```

---
## 1. What is fixed, and what this run decides

Function names are Appendix A's, or a loaded file's where its name stands before them.

### 1.1 What stands behind it

**Polymarket lists daily markets on single stocks** — whether Tesla closes up or down on the day, and whether it closes above
each of five to thirteen prices — that settle on the exchange's official close at 16:00 in New York. **The stock's own price is
public second by second**, on Binance's perpetual among others, whose last minute stands five to ten basis points from the
official close and gave the same answer in `592` of `600` closes. So the chance of either answer is arithmetic at every minute:
how far the price stands from the line, and how much it still moves by the close. **A maker who is slow there sells one side
under its chance**, and that takes no opinion of where the stock goes.

**The first gate of this project on Polymarket's own past books.** The venue keeps none; the PMXT archive kept every change of
every book from 2026-04-13 to 2026-08-09 (map §7 item 309), so the ask a robot would have met is read at the very second it stood,
and other traders' purchases, which misled WX0's gate (map §7 item 290 (4)), are not used at all. **Two traps were met, and the
instrument closes both.** The archive's own clock runs behind the venue's by up to five minutes on some days, so every state here
is placed by the venue's own time. **And the archive breaks off** — for seconds, for minutes, on 2026-05-22 for close to three
hours — and a stale ask beside a live price is a false edge: on 2026-06-05, where it lost two hours of the rule's five, TZ-90's terms
made `32` purchases and these make `8` (map §7 item 311).

**Explored, in sample, on the twenty-one odd dates from 2026-04-15 to 2026-06-11**, by this very rule: `136` purchases, `107`
won — `79%`, where the rule's chances promised `78%` and the asks `68%` — `+9.3` cents a share after the fee, `17` of `21` dates
above zero, t `2.60` with the dates as clusters; without its best date `+7.9` cents, t `2.10`. *TZ-90 had `+12.2` cents on `166`:
the `30` it bought where the archive was blind made `+23.2` cents, a money no robot could have had.* At an edge of `0.05` instead of
`0.07`, `207` purchases and `+5.4` cents; at `0.09`, `77` and `+10.9`. **It hangs on none of its figures and is no race:** over an
edge from five cents to nine, the ask required to stand two minutes to five, or bought one minute to five later where it is no
dearer — forty-five ways — every one kept money, `+2` to `+23` cents. About a hundred shares stand at the ask at the median. In
October to December, where no books are kept, other traders' purchases on odd dates at prices five cents under the same chances —
`236` of them — won `72%` where they paid `65` cents: `+5.7` cents a share, t `1.5`, and less by the month, `+12.7`, `+4.6`,
`+2.4`. **The slowness was still there and may be fading**, which only orders of our own on today's books will say.

**It is a candidate and no more.** The rule's edge, its window and its stocks were chosen on those dates, among other markets that
showed nothing (map §7 item 309); that is what this run tests on dates no one has read.

### 1.2 The rule (`Odds`, `stretches`, `asks_of`, `purchase`)

**The chance, at the end of each whole minute of the session,** from the closes of the perpetual's minutes public by then. The
level is the last minute's close of the session before, for "up or down", and the strike times `1.0005`, the perpetual's own
standing above the exchange, for "above". The variance still to come is `0.53` of the last ten sessions' mean, `0.29` of the
session's own so far and `0.14` of its last thirty minutes', each a minute's share — the square of a five-minute move over five,
at most `0.00018` — weighed by the half hour's usual part of a day (`SEASON`) and carried over the minutes left, and `0.0008²`
beside them for the close itself. The chance is Student's t with five degrees of freedom at the distance between the two
logarithms, over `0.8` of the root of that variance. **Every figure was fitted on Binance's minutes of the sessions before
2026-04-14, which no date of either set holds, and on no price of the venue.**

**The purchase.** At the end of each whole minute from 10:30 to 15:50 in New York the best ask standing is read on both sides. A
side holds the edge where its ask lies in `[0.05, 0.95]` and its chance is at least `0.07` above the ask and the taker's fee,
`0.05 · a · (1 − a)`. **The first minute that holds it, where the minute before held it too, five shares or more stand at the ask
and no dearer ask came in the three seconds after, buys one share of the side at that ask**, once a market and side, held to
settlement. Its money is `1` where its side won, less its ask, less the fee.

**The three seconds are a robot's own delay, allowed for:** it reads, decides and sends within one, from a host in Europe beside
the venue's; an ask gone sooner is not counted as bought.

**An ask is counted only while the archive was recording its book — TZ-90a's correction of TZ-90.** *A break* is five seconds or
more, by the venue's own time, in which the archive holds no change of any of the date's markets; in the hours it recorded whole
the longest such gap is `3.1` s. An ask whose last change stands before a break is none, from the first look whose three seconds
reach the break, until its book changes again; a size last set before a break is none the same way. And an ask is none where its
book holds no change in the five minutes before the look, or none in the five after it, so that a few markets lost while the rest
go on are seen too. **Nothing hangs on the figures:** with breaks from three seconds or from ten, and three minutes or ten, the
odd dates give the same `136` purchases. *It replaces TZ-90's one line, an ask carried thirty minutes, and moves nothing that a
robot decides:* a robot reads its asks from the venue.

### 1.3 The set, and its three sources (`SET`, `build_frame`, `closes`, `read_hour`, `gather`)

**`23` dates: every session on an even date from 2026-04-14 to 2026-06-16**, the span in which the archive holds the stocks'
markets — it had stopped following new daily ones by the middle of June. **No quote, trade or result of any of them has been seen by
any session,** and this is all that has been touched of them: TZ-90's run kept thirteen hours of their books on the capture host and
TZ-90a's forty-nine, each with the list of their markets, and neither printed a price, a state or a result; TZ-90a's traceback put one
figure into its log, the size of one level of an unnamed market, which its report masks; and the Architect read the files' sizes, the
footers' counts of rows and bytes, the two clocks' columns of some row groups — when the archive recorded, and not what — and gave
this instrument the whole of them blind (§5). *The stocks' own prices of every session were read from Binance, to see that the
chances come true as often as they say — set beside no quote.*

**The archive broke off in them as in the odd ones, and more** [read by this instrument, blind, 2026-12-26]: of the `441,669`
seconds of the set's looks it lost `44,573`, a tenth where the odd dates lost a fortieth. It holds nothing at all of 2026-06-16, whose
markets it had ceased to follow, so that date buys nothing; it lost `11,397` s of 2026-05-22, `5,044` of 2026-04-20, `4,199` of
2026-06-08, `4,055` of 2026-06-10, and under six minutes each of 2026-04-16, 2026-04-28, 2026-05-18 and 2026-05-20; and it held `260`
of the `358` sides of 2026-06-12, `72` of the `96` of 2026-05-20. **Nothing is bought there**, and `census` prints each date's breaks
and the seconds of its looks they took, free of any price — `-1` breaks for the date it holds nothing of.

**Gamma** gives the markets: `30` series of fourteen stocks, each market resolved to one side, `13` to `179` a date on the odd
dates, `1,590` over the set's by TZ-90's run and TZ-90a's. **Binance's archive** gives the closes: `56` monthly files, one a stock
and month; a stock not listed there yet has no chance and buys nothing. **The books' archive** gives six hours of each date, 14:00
to 20:00 UTC, `138` files: one is downloaded, read for the date's markets and removed, and what is kept is the stretches it
records and each side's state at the end of each minute — the best ask and bid after the last change, the size last set at the
best ask, and the dearest ask of the three seconds that follow — with the file's address, bytes and SHA-256 at its head. **DuckDB
reads a row group as it is asked for and never whole ahead of it**, which is what failed in TZ-90, under `64` MB, and a file that
asks for more is read again under `96` and `128`: what is read hangs on nothing of the kind. **A size is widened to thirty-eight
digits before it is multiplied**, which is what failed in TZ-90a, so that the most the archive's own type can hold is read
exactly; a price's type leaves its product room.

### 1.4 The reading (`cluster`, `reading_of`)

**The money a share over all the purchases, with its deviation taken from the dates as clusters:** the stocks move together, so a
date is one draw however many purchases it holds, and each share weighs the same, as in a robot's account. With `T` the sum of
money, `S` the sum of squares of each date's money less its shares at the mean, and `n` the dates with a purchase, `t = T √((n −
1) / (n S))`. **One look, over every date.**

**EARN** — the t against `0` is at least the critical value for `n` dates, `T_CRIT`: `2.405472747` at `23`, `2.593092683` at
`12`. **NO EARN** — otherwise, where the t against one cent a share is at most its negative. **UNDECIDABLE** — neither; and where
fewer than `12` dates hold a purchase, the test not made.

**The false-reading probability is `1/80` an answer by the t's own table, and `4.5` in `100` on the odd dates resampled with their
mean taken out** — looser than the `1/400` of the gates before it, and this is why it may be (CANON PART II): a false EARN opens a
live unit that can lose `20` pUSD, its fixed limit, of the `25` that lie idle in the bot's wallet since the weather robot stopped,
and that unit's own purchases are read at `1/400` before anything is added; a stricter gate would need months of dates that no
archive holds. **Its power** [modelled, `40,000` resamplings of the odd dates]: `0.64` where the truth is what the odd dates
showed, `0.40` at seven tenths of it and `0.26` at half, had the archive kept all `23` dates; **with the tenth it lost, as twenty-one
dates, `0.60`, `0.38` and `0.25`.**

### 1.5 The rehearsal

**Two dates read already, by this instrument from the three sources themselves, against `EXPECTED`:** 2026-04-27, which the archive
recorded whole, and 2026-06-05, its most broken — `30` breaks, two hours and eleven minutes of the looks' five hours and twenty, and
a clock some minutes behind. The figures are the Architect's own program's, which works on whole arrays at once and shares no
function with it.

| markets | states | looks | purchases | won | money, USD |
|---|---|---|---|---|---|
| `227` | `112,756` | `87,644` | `26` | `24` | `26306281/5000000` |

*A look is a side's minute with an ask that counts.* **All six equal, or BLOCKED.** *TZ-90a's `rehearse` passed so on this host on
2026-12-25, and this very file's in the Architect's session on 2026-12-26, both from the sources themselves.*

### 1.6 The decisions, fixed now

| `score`'s last line | what follows |
|---|---|
| **READING EARN …; THE LIVE UNIT'S TZ COMES NEXT** | the live unit's TZ is written at once: this rule on today's markets, on the Stockholm host, in the body of the weather robot that stopped — its wallet with some `25` pUSD, its key, its chat, its order path — five shares a purchase, a loss limit of `20` pUSD, its reading by dates fixed before its first order |
| **READING UNDECIDABLE …; A PAPER RUN ON TODAY'S BOOKS COMES NEXT** — the money is two cents a share or more | no order: the rule is run on paper on today's books, its gate fixed before its first date |
| **READING UNDECIDABLE …; THE ROUTE CLOSES** — less than two cents | no unit and no paper run: nothing is built on a leaning so small |
| **READING NO EARN …; THE ROUTE CLOSES** | the single stocks' daily markets are not looked at again by a chance from the stock's price |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts. TE1, GF1, GF2's gate and
the weather's paper run are moved by none of these. The parts of the set and the variants `score` prints decide nothing.

### 1.7 What this gate cannot say

**What stands on the books today:** the archive ends for these markets in June, and since December they trade on the venue's new
contracts. The live unit answers it, five shares at a time. **How many shares are to be had:** the size at the ask is recorded
beside each purchase, but no order of ours was there. **Whether the maker stays slow** once someone takes from him each day.

### 1.8 The outcomes of this run

| what is read | what follows |
|---|---|
| `ready=0` | nothing begins (§0.0) |
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable`, the bytes free, `no reply in` or `not whole in` | the block again after an hour, twice at most — `sleep 3600;` and the block unchanged, one background command: every mode goes on from what it kept; then **BLOCKED** |
| `B-RUN END exit=1` after any other line | **BLOCKED**, the line quoted; no result is set beside a price |
| B-RUN's process ends without its `END` line, as at the harness's limit | the block again, unchanged, three times at most: it goes on from the hours it kept |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz90b-se0-stocks.py`, new, byte for byte Appendix A, on branch `tz-90b-se0-stocks-past`, then a pull request. Not
   merged by the Executor.
2. `CryptoReports/TZ-90b-se0-stocks-past-report.md` — straight to `main`, in one commit. **The one path pushed to `main`,
   and the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-90b-se0-inputs` at the instrument's commit**, published and not the latest, its eight assets — **the named exemption to
items 5 and 6:** they carry the set's quotes and results, because a reading's inputs leave the host with it (CANON hard
rule 16); the books' states are derived from an archive licensed CC BY 4.0, which the Release's notes name. **One it closes:** pull
request #90, TZ-90a's, unmerged, its branch kept (§3.1).

**Host paths it may write:** `/root/tz90b-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under §3.2
and §9 alone:** `/root/tz90b-work/` with its worktree, the directories `I scratch` names earlier, and **one file of the forensic
store, `tz90a-work--hour.parquet`**, the hour that stopped TZ-90a, `421,260,256` bytes, in B-RECLAIM-OWN and by
its SHA-256 alone — the named exemption to CANON hard rule 15, because the archive serves the same bytes at their own address.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written**: the instrument's hooks refuse it. Named
   exemptions, shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed: DuckDB is unpacked inside the work tree and is on no path of the host's. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No page or file of any source is asked by hand.**
5. **No result of the set is put beside a price before its files are on disk under the SHA-256 `state.json` records,
   the rehearsal and the rebuild have passed, and the instrument's commit is on `origin`** — `score` asserts all of it
   (`tz78.label_gate`). **No price, state or result of a single market of the set is printed** but in `score`'s own lines,
   sums over a date or the set. This binds the Executor's own reads (map §7 item 118): no file under `run/`, `recensus/` or
   `release/`, nor a copy of TZ-90's or TZ-90a's under `/root/btc-forensics/`, is printed by any command but the instrument's modes
   and `sha256sum`, `stat`, `wc` and `du`.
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
git -C /root/btc-5m-twap worktree add -b tz-90b-se0-stocks-past /root/tz90b-work/wt origin/main
install -m 0644 /root/tz90b-work/stage/research/tz90b-se0-stocks.py /root/tz90b-work/wt/research/tz90b-se0-stocks.py
git -C /root/tz90b-work/wt add research/tz90b-se0-stocks.py
(cd /root/tz90b-work/wt && sha256sum research/tz90b-se0-stocks.py research/tz88-te0-truev.py research/tz78-gf0-gas-follow.py research/tz56-k0-favourite.py)
git -C /root/tz90b-work/wt commit -m "TZ-90b: SE0's gate - the daily markets on single stocks against the stocks' own prices, a level of any size read - research/tz90b-se0-stocks.py"
git -C /root/tz90b-work/wt diff --numstat origin/main HEAD
git -C /root/tz90b-work/wt push -u origin tz-90b-se0-stocks-past; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-90b-se0-stocks-past
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's four hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz90b-work/wt && { gh pr create --base main --head tz-90b-se0-stocks-past --fill; echo "pr exit=$?"; gh pr close 90 --repo seahomebatumi-ai/btc-5m-twap --comment "Superseded by TZ-90b, never merged."; echo "close exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The new pull request's address and `pr exit=0`; #90 closed, `close exit=0` — closed already is no failure. **B-RUN is not run
before the push is read on `origin`.**

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz90b-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz90b-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz90b-se0-stocks.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the rehearsal, the books, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz90b-work && { s=0; for m in rehearse frame census recensus score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz90b-se0-stocks.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 60 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`rehearse`** (G-REHEARSAL) — Binance's `56` files, read once for both sets, then §1.5's six figures from `12` of the books'
  hours.
- **`frame`** (G-FRAME) — the `23` dates' markets, counted by date and by the reason one is no row; no price or result printed.
- **`census`** (G-CENSUS) — the books' `138` hours, one line each with its bytes and its seconds, then the rule's purchases and the
  archive's breaks by date, free of results; after the twelfth hour the whole is projected, and above `14,400` s it is BLOCKED; a run
  ended early goes on from the hours it kept.
- **`recensus`** (DETERMINISM; TZ-78's mode over this file's `build_frame` and `census`) — both files again from what was kept
  alone, `2 of 2`.
- **`score`**, twice — `tz78.label_gate`, the dates' lines, the parts and the variants, which decide nothing, the look and
  **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's eight assets, their bytes and SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz90b-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-90b-se0-stocks-past | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-90b-se0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-90b SE0, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-90b-se0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz90b-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 8 of 8 … G-DOWNLOAD PASS: 8 of 8 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-90b*' 'refs/tags/tz-90b*'` into `logs/35-refs.log`.

---
## 4. The gates

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's four lines; `LIBRARY PASS`; `SELFTEST PASS`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | `6 of 6` figures equal | `logs/33-run.log` |
| **G-FRAME** | markets listed for each of the `23` dates | the same |
| **G-CENSUS** | every market of the frame read, and every one of the `138` hours served | the same |
| **DETERMINISM** | `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | §1.4's — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s lines `LOOK …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `8 of 8` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A is TZ-90a's file with this correction and nothing else moved: a size widened before it is multiplied (`HOUR_SQL`), an
error of the reader's named with its digits struck out (`read_hour`), this TZ's names, and the self-test of both. It stands on the
standard library and DuckDB: it loads TZ-88's committed instrument by its SHA-256, which loads TZ-78's and TZ-56a's by theirs, gives
them this TZ's tree, branch, tag and number, and puts its own frame, census and rehearsal in the places of theirs. The kept replies,
the exact arithmetic's helpers, `mode_recensus`, `label_gate`, `fingerprint`, `verify`, `reclaim` and both audit hooks are the loaded
files' own. **Four modes ask a source:** `library`, `rehearse`, `frame` and `census`; no other may.

**Its self-test, `40` checks, no request** — TZ-90a's, and: a level of `31,004,354.99` shares and one of `999,999,999,999.999999`,
the most the archive's type holds, read to the last digit; and an error of the reader's that names its kind and no figure of a book.
**`42` defects put back one at a time — TZ-90a's size in the archive's own type, the collector's clock and TZ-90's half hour among
them — each fail it.**

**What the Architect ran before sending it:**

- **The run's own files, blind.** `rehearse` and `frame` as this TZ runs them; the `138` hours, `57,212,722,497` bytes, by the
  instrument's own `gather`, two readers side by side; `census` and `recensus` as this TZ runs them. **`138` of `138` hours read,
  `918,742` states, none asking DuckDB for more than `64` MB; `G-REHEARSAL PASS`, `G-FRAME PASS`, `G-CENSUS PASS`,
  `DETERMINISM PASS: 2 of 2`.** What was printed: an hour's bytes, seconds and count of states; a date's markets, sides, breaks
  and seconds lost; a gate's line; and `#` where a count of purchases stood. *That every book of the set can be read is known, and
  what they say is not.*
- **TZ-90a's fault, made again and gone.** On every market of a whole hour, 2026-04-27T14, read already — `43,760` markets, `87,520`
  books, `85,390,816` changes — TZ-90a's reader stops with the same `OutOfRangeException`; this one reads `2,265,827` states. `1,410` of
  those books hold a level of a million shares or more, the largest `31,005,385.07`: every one of their `64,204` states equals the
  Architect's own program's, `2,542` of them with a million shares or more at the best ask.
- **TZ-90a's own bytes.** This instrument's rehearsal, its list of the set's markets and the `49` hours of the set that TZ-90a's
  run kept are byte for byte that run's: each file's SHA-256 is the one its report gives, so the correction moves no state it had
  read.
- **The purchases, by his own program from the archive's rows, whole arrays and none of the instrument's functions:** `136` on the odd
  dates on these terms, each one the instrument's, the same side, minute, ask, size, chance and result (map §7 item 312).
- **The reading, on `400` random thinnings of the odd dates' purchases,** empty dates and an empty set among them: each reading
  and each t as a second reckoning in floating point has it.
- **The whole run on a double of the host** — a checkout, an origin and a store of its own at the host's paths, Python `3.12.3`,
  GitHub's API, its downloads and `gh` stood in — **with the twenty-one odd dates, read already, in the set's place:** every
  block, from `ready=1` to `tz90b-work exit=1` and `hour exit=1`, but one removal (§10, C9). Three of its `138` hours came from
  the archive itself, the others were kept from earlier reads of the same files: the rehearsal `6 of 6`; `1,555` markets,
  `985,676` states, `824,640` looks; and **`136` purchases, each one his own program's, and the census, the states and the score
  byte for byte TZ-90a's double's.** B-RUN, ended by force while `census` downloaded, was run again unchanged and went on from
  what it had. `DETERMINISM PASS`, every second run `unchanged`; `8 of 8` assets up and down; `RECLAIM PASS`; and the stopped
  hour's own file, asked of the archive again, stood at the hash TZ-90a's report gives before the block removed it. *Its reading
  there, EARN at `+9.34` cents and t `2.604` against `2.423`, is the odd dates' own, in sample: it says nothing of the set.* And
  the refusals: `ready=0` for the map before this one, a work tree that stands already, and a second file of the number.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `library`, `selftest`, `fingerprint`, `number` | `1`, `25` MB | under 2 min |
| `rehearse` | `50` of Gamma's, `56` of Binance's, `12` hours of `4.8` GB | 6 to 8 min |
| `frame` | about `50` of Gamma's | under 1 min |
| `census` | `138` hours, `57` GB | by TZ-90a's run on this host `28` s an hour, nine tenths of it the download: about an hour and five minutes; BLOCKED where the first twelve project it above `14,400` s |
| `recensus`, `score` ×2, `pack` ×2 | 0 | under 3 min in all |
| `verify` | 2 API, 8 downloads | under 2 min; the assets under `60,000,000` bytes |

No check reaches `3,600` s of compute: the set's `138` hours were read in `138` s beyond their
downloads in the Architect's session, its census computed in `5` s and rebuilt in as many.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; four lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | B-LIBRARY, `I0 selftest` | `LIBRARY PASS`; `40` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision …; anchors 6 of 6, 4 re-derived; … rows, frozen N of N equal`, the revision `2026-12-26-b` or later | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's four hashes; one file on the branch, its line count and `0`; the pull request opened, #90 closed | yes |
| V6 | B-RUN | every gate of §4's from G-REHEARSAL to DETERMINISM PASS, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s dates | `23` lines, in date order, each with its purchases | read |
| V8 | §3.4 | `upload exit=0`; `8 of 8` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `157,499,106`; `refused by the hooks 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz90b-work exit=1`; `hour exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.6; the
purchases, how many won, their money a share and the dates above zero; his next action, which is to send the Architect
`DONE TZ-90b` and no report (CANON PART III). In `## 2. Measurements`: the rehearsal's lines, the frame's, the census's by date —
its breaks and unrecorded seconds among them — and its seconds an hour, and `score`'s every line, whole, the barred under their
own heading. In `## 4. Gate`: §4's table filled from the logs, and **§1.8's row the run took**. Every figure is quoted from a line
the instrument printed (map §7 item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-90b-se0-stocks-past-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz90b-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz90b-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz90b-se0-stocks.py reclaim /root/tz90b-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz90b-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz90b-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz90b-work/wt && rm -rf /root/tz90b-work && test -e /root/tz90b-work; echo "tz90b-work exit=$?"; echo "58bd4cbc892775de6e50afdfd9a4ffbf17242a8e8e7ed3da285c959195f18a8f  /root/btc-forensics/tz90a-work--hour.parquet" | sha256sum -c - && rm -f /root/btc-forensics/tz90a-work--hour.parquet; test -e /root/btc-forensics/tz90a-work--hour.parquet; echo "hour exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz90b-work exit=1`; the stopped hour's file `OK` and then `hour exit=1`; and the worktree list holds the primary checkout and
   `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---
## 10. Pre-send checks

Performed by the Architect on 2026-12-26 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-25-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-90b-se0-stocks-past.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of the map's table, `125` rows on revision `2026-12-26-b`, read by `fingerprint`; `research/tz88-te0-truev.py`, `research/tz78-gf0-gas-follow.py` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes; `research/tz90b-se0-stocks.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's thirteen modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `lib/`, `closes.jsonl.gz`, `run/`, `recensus/`, `rehearsal/`, `release/` and the state's files; the forensic copies, and the removal of one of TZ-90a's by its SHA-256; the branch, its pull request, the closing of #90, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`. **By content class:** prices, states and results enter `run/`, `recensus/`, `rehearsal/` and `release/` — items 5 and 6, the Release their named exemption; TZ-90's and TZ-90a's copies of the set's hours in the forensic store — item 5 bars their printing by name, and the one §2 lets B-RECLAIM-OWN remove is hashed and never opened; an error of the reader's, which could quote a book — `read_hour` strikes its digits out; `frame` prints counts, `census` counts, bytes, seconds and the archive's breaks, `score` sums over a date or the set |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** the revision's least value, the anchors and the count sentence's form — map §0; `31612203008` and `e3975b5d…` — map §6; the three loaded files' hashes — map §0; the floors — TZ-78's instrument; `28` s an hour, `1,590` markets, and the stopped hour's `421,260,256` bytes and `58bd4cbc…` — TZ-90a's report, the last two read again in the archive's own file. **Computed by code independent of the code under test:** §0.1's row of Appendix A — `hashlib` over the appendix as §0.1's own script extracts it; `EXPECTED`'s six figures — the Architect's own program, `pyarrow` and `numpy` over his own copy of the archive's rows, Binance's files and Gamma's listing, no function of the instrument's in it; the self-test's world, `2,482` states, `1,885` looks, `867` seconds, and its two sizes above a million shares — by hand; `T_CRIT`'s `12` values — `mpmath` at `40` digits again, `12` of `12`, rounded up; the powers — `numpy`'s resamplings of the odd dates; the wheel's bytes and SHA-256 — Python's package index, and a download of it. **No expectation depends on a quantity this TZ measures:** the set's markets, breaks, purchases and money are read, none expected; `12` dates and `14,400` s are bounds |
| **C3** | shape of every diff | `research/tz90b-se0-stocks.py` and the report — new, each absent at `df3372f`: replaced lines none; no committed file is changed. Against TZ-90a's Appendix A, which `main` does not hold, the new file takes out `34` lines and brings `42`: the two of the correction, this TZ's names, and the self-test's |
| **C4** | cost of every check | §6, taken at the upper bound known: `23` dates, `179` markets the largest date's, `138` hours of `632,868,397` bytes at most, `57` GB in all by the files' own headers. In the Architect's session `census` read and reduced an hour of the set in `0.1` to `2.4` s beyond its download, `138` s for all `138`, and computed the purchases of its `23` dates in `5` s; `recensus` the same; `score` and `pack`, on the double, under a second each. The largest peak `136,085,504` bytes, `rehearse`'s, and `125,915,136` over the set's own hours, against the floor's `157,499,106`; on disk under `880,000,000` bytes at the most, one hour's file among them, against the `1,300,000,000` between §0.4's floors. The one fail-fast bound, `14,400` s for the archive's `138` hours, is `104` s an hour, near four times what TZ-90a read on this host, projected from the first twelve. Nothing reaches `3,600` s of compute; the wall clock is the line's |
| **C5** | every count | Re-derived by a script over the assembled file: `13` blocks; four staged files; eight steps in B-RUN, six modes; eight assets; `23` dates in `SET` and two in `REH`; `30` series, fourteen stocks; `12` critical values; §0.3's six conditions; §1.5's six figures; §1.6's four rows, §1.8's six, §4's seven, §7's ten; `40` checks and `42` defects; §1.3's nine dates that lost seconds and their sum, `44,573` of `23` times `19,203`. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` — each mode's own process; `MemAvailable` and free space — the capture host; the look — every purchase of the rule on every date of the set, the dates that hold one as clusters; `breaks` and `unrecorded_s` — a date's looks, from the first to three seconds after the last, over the changes of its own markets; the barred parts — the purchases each names, under the rule; the barred variants — every date of the set, under the term each names; `size_median` — the shares at the ask at each purchase; §1.1's figures — the `21` odd dates it names, and for the autumn the odd dates from 2026-10-16 to 2026-12-24; §1.2's `3.1` s — the `113` of the odd dates' `126` hours with no break; §1.3's seconds lost — the set's looks, by every change of its own markets, and the odd dates' beside them |
| **C7** | every signature and every behaviour | **Read at `df3372f`, `research/tz88-te0-truev.py`:** `def student5(x)` (263), "P(T <= x) for Student's t with five degrees of freedom"; `def map_reading(text)` (577), `rev[0] >= OURS["MAP_REVISION"] and ANCHOR in text`, both names this file sets; `def settle(names)` (460), which sets `k0.Net`, `k0.VENUE_HOSTS` and the names of `OWN` and `NAMES`; `def mode_fingerprint()` (590), `if state == "frozen"` … `assert got == want`. **`research/tz78-gf0-gas-follow.py`:** `def mode_recensus()` (880), which calls `build_frame(DAYS, LIST_MIN, LIST_MAX, …)` and `census(fb, …, cb)` by their names in that file, where this one puts its own, and `assert ok == 2`; `def label_gate(st)` (900), `assert "rehearse" in st and "recensus" in st` and `assert remote == [head] and mine == committed`; `def t_text(m, s2, n, places=6)` (605), `m sqrt(n / s^2)`. **`research/tz56-k0-favourite.py`:** `class Net` (488), one request at a time, `assert host in VENUE_HOSTS`; `class Source` (609), which replays a kept reply only for the very request — `assert got_url == url`; `def write_once(path, data)` (296) and `def finish_once(tmp, path)` (308), a second run asserting the first's bytes; `def mode_verify()` (1687), `assert ok_api == n and ok_dl == n and not beyond and tag_ok`; `def mode_reclaim(trees)` (1779), exclusive creates, `R release` for what the Release holds. **DuckDB `2.0.1`'s own setting,** read from `duckdb_settings()`: `disable_parquet_prefetching`, "Disable the prefetching mechanism in Parquet", refused at `connect` and taken by `set` — which is where the instrument puts it; and its arithmetic, by experiment: `DECIMAL(18,6) * 1000000` passes at `999,999.999999` and overflows at `1,000,000`, `DECIMAL(38,6) * 1000000` passes at `999,999,999,999.999999`, and `DECIMAL(9,4) * 10000`, the prices', at the most its type holds |
| **C8** | every cross-reference | Every map row and item the header names read on revision `2026-12-26-b`, 313 and 314 written with it; contract §1, §2, §4, §5, §8 to §10; CANON §1.2, §1.3 and §1.12, hard rules 2, 4, 5, 8, 11, 13, 15, 16 and 17, PART II, PART III and PART VI. **CANON §1.12 and PART II's SE track carry TZ-90's figures,** `166` purchases and `+12.2` cents, which a later verdict moved: the map's are in force, its row O22 (the CANON's first lines). **Duties discharged (CANON PART VI's fifth rule):** item 313 — every source of the run given to the instrument blind before it is sent, and a library's error without its figures: the header and §5; item 311 — a quote counted only while the recorder recorded its book, and the reader's memory proved on the worst structure: §1.2 and §5; item 290 (4) — the gate counts the asks displayed at the rule's own instants: §1.2; item 255 — dates as units: §1.4; item 309 — the books placed by the venue's own time: §1.1, the self-test's first defect; item 270 — `reclaim`'s log beside the tree: §9; item 254 — no block waits in the foreground: §1.8 and §3.3; item 124 — every paste appends under a `date -u` line. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5), the odd dates in the set's place, GitHub's API, its downloads and `gh` stood in; §0's blocks with `library`, `selftest`, `fingerprint` and `number` again with Appendix A as it is sent; and that very file's `rehearse`, `frame`, `census` and `recensus` over the run's own sources (§5), `score`, `pack` and `verify` on the double alone. **One command was not run there:** B-RECLAIM-SCRATCH's removal, its target held in a variable, which this session's own guard lets no command do; the block is TZ-90's, which this host ran whole on 2026-12-25, both directories `exit=1`, and the tree's name alone is changed in it |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule 13):
**(1)** what the set's own books say, which no session may read before this file is on `main` — `score` alone, once every gate
before it has passed; that they can be read was tried here, blind; **(2)** the archive, Gamma and Python's package index as the
capture host reaches them — `library` and `rehearse`, before any of the set is asked for; **(3)** the map in force — §0.0's `MAP`,
and `fingerprint`; **(4)** the host's room, memory and line — §0.0, §0.3 and `census`'s projection; **(5)** GitHub's own API,
which refuses this session — §4's last row; **(6)** whether the classifier lets the Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz90b-se0-stocks.py`

```python file=research/tz90b-se0-stocks.py
#!/usr/bin/env python3
"""TZ-90b - SE0's gate: in Polymarket's daily markets on single stocks, does buying the side whose displayed ask stands
seven cents or more under the chance that the stock's own public price gives it, held to settlement, earn after the taker's
fee? One look over twenty-three dates of 2026-04-14 to 2026-06-16 whose quotes no one had read when this file was
committed. The quotes are a public archive's record of every change of every book, placed by the venue's own time, and an
ask is none where the archive broke off after it; the stock's price is Binance's perpetual's, minute by minute.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-90b
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    library         DuckDB's wheel by its SHA-256, unpacked in the work tree: the archive's files are Parquet
    selftest        this file's checks; no request
    rehearse        two dates read already, from the sources, against the figures of the Architect's own program (G-REHEARSAL)
    frame census    the set's markets; then the archive's hours and the rule's purchases, free of results (G-FRAME, G-CENSUS)
    recensus        both again from what the run kept, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests, anonymously: files.pythonhosted.org in library; gamma-api.polymarket.com, data.binance.vision and
dl.pendulumflow.com in rehearse, frame and census; GitHub's in verify; git against origin. It writes under /root/tz90b-work/
and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held. Exit 1: one failed, and its
message names it.

Its fingerprint, number, scratch, verify and reclaim modes, its kept replies and its guards are those of the committed
research/tz88-te0-truev.py and the two files under it, loaded by SHA-256 and executed as they stand.
Written for CryptoTZ/TZ-90b-se0-stocks-past.md, which corrects TZ-90 and TZ-90a; the TZ is the specification.
"""

import bisect
import collections
import gzip
import hashlib
import heapq
import io
import json
import math
import os
import re
import resource
import shutil
import sys
import time
import types
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz90b: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz90b-se0-stocks.py"
TE0 = ("tz88-te0-truev.py", "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0")
WORK = "/root/tz90b-work"


def load():
    """TZ-88's committed instrument, executed from the very bytes whose SHA-256 is asserted; it loads TZ-78's the same way."""
    path = os.path.join(HERE, TE0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == TE0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, TE0[1])
    mod = types.ModuleType("tz88")
    mod.__file__ = path
    sys.modules["tz88"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t = load()
g, k0, out, was, DAY = t.g, t.k0, t.out, t.WORK, t.DAY

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

t.ANCHOR = "SE0's gate waits for TZ-90b"     # the words of the map in force that say this TZ has not run
# the set: the exchange's sessions on even dates while the archive holds the stocks' markets; the odd ones found the rule
SET = tuple(t.dates_of("APR 14 16 20 22 24 28 30 MAY 4 6 8 12 14 18 20 22 26 28 JUN 2 4 8 10 12 16"))
REH = tuple(t.dates_of("APR 27 JUN 5"))      # read already (map section 5): a whole day of the archive's, and its most broken
_shut = t.dates_of("APR 3 MAY 25")           # the exchange's holidays between the first session read and the last
SESSIONS = tuple(d for d in range(t.dates_of("MAR 16")[0], max(SET) + 1, DAY)
                 if time.gmtime(d).tm_wday < 5 and d not in _shut)
HELD = 300                   # candles a session holds at least; a minute with none takes the close before it
OPEN_M, MINUTES = 13 * 60 + 30, 390          # 09:30 in New York in summer time, UTC, in minutes of the day; a session's
HOURS = tuple(range(14, 20))                 # the archive's hours a date is read from, UTC: the rule's first look is 14:30
MONTHS = ("03", "04", "05", "06")
# the series: Gamma's id, its slug, the stock; the "up or down" ones first, then the "close above" ones
SERIES = tuple((n, s, y) for n, s, y in (x.split(":") for x in (
    "10375:tsla-daily-up-down:TSLA 10374:nvda-daily-up-down:NVDA 10380:aapl-daily-up-down:AAPL 10379:msft-daily-up-down:MSFT "
    "10377:googl-daily-up-down:GOOGL 10376:meta-daily-up-down:META 10378:amzn-daily-up-down:AMZN "
    "10944:hood-daily-up-or-down:HOOD 10943:coin-daily-up-or-down:COIN 10391:pltr-daily-up-or-down:PLTR "
    "11304:ewy-daily-up-or-down:EWY 11812:mu-daily-up-or-down:MU 10393:rklb-daily-up-or-down:RKLB "
    "10390:nflx-daily-up-or-down:NFLX 10946:aapl-multi-strikes-weekly:AAPL 10948:amzn-multi-strikes-weekly:AMZN "
    "10949:googl-multi-strikes-weekly:GOOGL 10497:meta-multi-strikes-weekly:META 10947:msft-multi-strikes-weekly:MSFT "
    "10953:nvda-multi-strikes-weekly:NVDA 10952:tsla-multi-strikes-weekly:TSLA 10495:amazon-multi-strikes-weekly:AMZN "
    "10493:apple-multi-strikes-weekly:AAPL 10496:google-multi-strikes-weekly:GOOGL 11809:micron-multi-strikes-weekly:MU "
    "10494:microsoft-multi-strikes-weekly:MSFT 10500:netflix-multi-strikes-weekly:NFLX "
    "10499:nvidia-multi-strikes-weekly:NVDA 10501:palantir-multi-strikes-weekly:PLTR "
    "10498:tesla-multi-strikes-weekly:TSLA").split()))
STOCKS = tuple(sorted({y for _n, _s, y in SERIES}))
GAMMA, BINANCE, ARCHIVE, PYPI = ("gamma-api.polymarket.com", "data.binance.vision", "dl.pendulumflow.com",
                                 "files.pythonhosted.org")
WHEEL = ("https://%s/packages/0d/3e/da0560077b09e964a42c9e4ec735610aaf24e8f010aa46d33c3ef62760e1/duckdb-2.0.1-cp312-abi3-"
         "manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl" % PYPI, 24944619,
         "39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647", "2.0.1")
PAGE = 25                    # events a page of Gamma's
# the chance of the close, fitted on Binance's minutes of the sessions before 2026-04-14 and on no price of the venue:
SEASON = (3.938, 1.826, 1.346, 0.977, 0.759, 0.66, 0.614, 0.505, 0.496, 0.444, 0.384, 0.508, 0.544)   # a half hour's share
W_PAST, W_TODAY, W_NOW = 0.53, 0.29, 0.14    # of the variance to come: the last ten sessions', today's, the last half hour's
SCALE, CAP, FLOOR2 = 0.8, 0.00018, 0.0008 ** 2       # Student's t's scale; a minute's variance at most; the least that is left
PAST, PAST_MIN = 10, 3
BASIS = 1.0005               # a strike in the perpetual's own terms
# the rule: prices in ten-thousandths, sizes in millionths of a share, minutes of the session from 0
EDGE, LOW, HIGH = 0.07, 500, 9500
FEE = Fr(1, 20)              # the taker's coefficient of the venue's finance markets
FIRST, LAST = 59, 379        # the minutes looked at: an hour after the open to ten minutes before the close
MIN_SIZE = 5000000
STALE_M, STAND_MS = 5, 3000
BREAK_MS = 5000              # with no change of any of a date's markets for so long the archive had broken off
MEMORY = (64, 96, 128)       # megabytes DuckDB may hold, the next where a file needs it
VARIANTS = (("the rule", {}),                          # over the same dates; the others decide nothing
            ("an edge of 0.05", {"edge": 0.05}),
            ("an edge of 0.09", {"edge": 0.09}),
            ("a minute late", {"late": 1}),
            ("whether or not the ask stands", {"still": False}),
            ("from 09:45 to 15:55", {"first": 15, "last": 384}))
MIN_DATES = 12               # dates with a purchase: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/80 for 12 to 23 dates, their degrees of freedom one less; the tails at most 1/80
T_CRIT = dict(enumerate("2.593092683 2.560032960 2.532637815 2.509569412 2.489879704 2.472878323 2.458050721 2.445005617 "
                        "2.433440212 2.423116540 2.413845017 2.405472747".split(), 12))
CENT, PAPER = Fr(1, 100), Fr(2, 100)
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "NO EARN": "THE ROUTE CLOSES",
             "PAPER": "A PAPER RUN ON TODAY'S BOOKS COMES NEXT", "UNDECIDABLE": "THE ROUTE CLOSES"}
PROJECT_FILES, CENSUS_MAX_S = 12, 14400      # census's fail-fast: its time for all the hours, projected after its first dozen
# the rehearsal's figures by the Architect's own program, none of this file's functions in it (TZ-90b section 1.5)
FIGURES = ("markets", "states", "looks", "purchases", "won", "money")
EXPECTED = (227, 112756, 87644, 26, 24, "26306281/5000000")
LIB, CLOSES, TMP = WORK + "/lib", WORK + "/closes.jsonl.gz", WORK + "/hour.parquet"

# ---- TZ-88's instrument and the two under it, pointed at this TZ -----------------------------------------------------


def moved(value):
    """A path of TZ-88's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


SOURCES = (GAMMA, BINANCE, ARCHIVE)
OURS = {"UA": "btc-5m-twap-tz90b", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz90b"}), "NUMBER": "TZ-90b-",
        "OWN_TZ": "CryptoTZ/TZ-90b-se0-stocks-past.md", "BRANCH": "tz-90b-se0-stocks-past", "TAG": "tz-90b-se0-inputs",
        "MAP_REVISION": "2026-12-26-b", "MAP_ROWS": t.THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "DAYS": SET, "NOT_BEFORE": 0,
        "MIN_FILLS": 1, "NET": {**g.NET, "library": (PYPI,), "rehearse": SOURCES, "frame": SOURCES, "census": SOURCES},
        "Net": t.THEIRS["Net"], "HOSTS": SOURCES + (PYPI,)}


# ---- the sources ------------------------------------------------------------------------------------------------------


def grab(url, dest, tries=6, sleep=time.sleep):
    """A file of a public archive, whole, onto the disk: (its bytes, its SHA-256), or None where the archive says 404."""
    for n in range(1, tries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": OURS["UA"]}), timeout=120) as r:
                want, h, got = r.headers.get("Content-Length"), hashlib.sha256(), 0
                assert want is not None and k0.free_bytes() - int(want) >= k0.DISK_FLOOR, \
                    "BLOCKED: %s bytes to write at %s, %d free, the floor %d" % (want, url, k0.free_bytes(), k0.DISK_FLOOR)
                with open(dest, "wb") as fh:
                    for chunk in iter(lambda: r.read(1 << 20), b""):
                        fh.write(chunk)
                        h.update(chunk)
                        got += len(chunk)
            if got == int(want):
                return got, h.hexdigest()
            why = "%d bytes of %s" % (got, want)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            why = "HTTP %d" % e.code
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            why = "%s %s" % (type(e).__name__, e)
        out("%s: %s, try %d of %d" % (url, why, n, tries))
        sleep(min(120, 5 * 2 ** n))
    raise AssertionError("BLOCKED: %s: not whole in %d tries" % (url, tries))


def write_gz(path, lines):
    """JSON lines as one gzip member of fixed bytes, onto the disk whole or not at all."""
    k0.write_atomic(path, k0.gz(b"".join(k0.jline(x) for x in lines)))


def read_gz(path):
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return [json.loads(x) for x in fh]


def binance_url(stock, month):
    return "https://%s/data/futures/um/monthly/klines/%sUSDT/1m/%sUSDT-1m-2026-%s.zip" % (BINANCE, stock, stock, month)


def closes_of(path, stock):
    """A month's file of one-minute candles: a line a session it holds: the closes of its 390 minutes, a minute with no
    candle at the close before it. A session no candle of the hour before stands ahead of is a listing's first, and none."""
    rows = {}
    with zipfile.ZipFile(path) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        with z.open(z.namelist()[0]) as fh:
            for raw in fh:
                f = raw.decode("ascii").split(",")
                if f[0].isdigit():
                    m = int(f[0]) // 60000
                    if OPEN_M - 60 <= m % 1440 < OPEN_M + MINUTES:
                        rows[m] = float(f[4])
                        assert rows[m] > 0, "no price: %s" % raw[:60]
    got = []
    for d in SESSIONS:
        first = d // 60 + OPEN_M
        ahead = [rows[m] for m in range(first - 60, first) if m in rows]
        if not ahead or sum(m in rows for m in range(first, first + MINUTES)) < HELD:
            continue
        c = ahead[-1:]
        for m in range(first, first + MINUTES):
            c.append(rows.get(m, c[-1]))
        got.append({"stock": stock, "day": d, "c": c[1:]})
    return got


def closes(live=True):
    """Every stock's sessions, read once from Binance's archive and kept with the address, bytes and SHA-256 of each file
    they came from: {(stock, day): [390 closes]}."""
    if not os.path.exists(CLOSES):
        assert live, "BLOCKED: %s is not kept" % CLOSES
        lines, zpath = [], WORK + "/month.zip"
        for y in STOCKS:
            for m in MONTHS:
                url = binance_url(y, m)
                got = grab(url, zpath)
                lines.append({"url": url, "bytes": got and got[0], "sha256": got and got[1]})
                if got:
                    lines += closes_of(zpath, y)
                    os.remove(zpath)
        write_gz(CLOSES, lines)
    lines = read_gz(CLOSES)
    files = [x for x in lines if "url" in x]
    out("closes: %d files of Binance's minutes, %d absent; %d sessions of %d stocks; sha256 %s" % (
        len(files), sum(x["sha256"] is None for x in files), len(lines) - len(files), len(STOCKS), g.sha256_file(CLOSES)))
    return {(x["stock"], x["day"]): x["c"] for x in lines if "url" not in x}


# ---- the chance of the close (TZ-90b section 1.2) -----------------------------------------------------------------------


def variances(c):
    """Each minute's share of the variance: the square of the last five minutes' move over five; the first five minutes take
    the next five's mean; none above CAP. Pure."""
    x = [math.log(v) for v in c]
    x = [0.0] * 5 + [(x[k] - x[k - 5]) ** 2 / 5 for k in range(5, MINUTES)]
    x[:5] = [math.fsum(x[5:10]) / 5] * 5
    return [min(v, CAP) for v in x]


class Odds:
    """The chance that a stock's session closes above a level, at each of its minutes, from the closes public by then."""

    def __init__(self, held):
        self.held, self.means, self.paths = held, {}, {}

    def mean(self, stock, d):
        if (stock, d) not in self.means:
            c = self.held.get((stock, d))
            self.means[stock, d] = None if c is None else math.fsum(variances(c)) / MINUTES
        return self.means[stock, d]

    def previous(self, stock, d):
        """The close the session starts from: the last minute's of the session before; None where it is not held."""
        c = self.held.get((stock, SESSIONS[SESSIONS.index(d) - 1]))
        return None if c is None else c[-1]

    def path(self, stock, d):
        """[(the price, the variance still to come)] at the end of each minute; None where a session is not held, or fewer
        than PAST_MIN of the ten before it are."""
        if (stock, d) not in self.paths:
            i = SESSIONS.index(d)
            past = [v for v in (self.mean(stock, b) for b in SESSIONS[max(0, i - PAST):i]) if v is not None]
            c = self.held.get((stock, d))
            self.paths[stock, d] = None if c is None or len(past) < PAST_MIN else self.walk(c, math.fsum(past) / len(past))
        return self.paths[stock, d]

    @staticmethod
    def walk(c, past):
        season = [s for s in SEASON for _ in range(MINUTES // len(SEASON))]
        left, got, sums = math.fsum(season), [], [0.0]
        for k, v in enumerate(variances(c)):
            sums.append(sums[-1] + v / season[k])
            left -= season[k]
            today = sums[k + 1] / (k + 1)
            now = (sums[k + 1] - sums[k - 29]) / 30 if k >= 29 else today
            got.append((c[k], (W_PAST * past + W_TODAY * today + W_NOW * now) * max(0.0, left) + FLOOR2))
        return got

    def above(self, stock, d, strike):
        """The chance at each minute that the close is above `strike`, or, where None, above the session's before; or None."""
        path = self.path(stock, d)
        level = self.previous(stock, d) if strike is None else float(strike) * BASIS
        if path is None or level is None:
            return None
        return [t.student5(math.log(p / level) / math.sqrt(v) / SCALE) for p, v in path]


# ---- the archive's books (TZ-90b section 1.3) ---------------------------------------------------------------------------


def database(megabytes=MEMORY[0]):
    """DuckDB, unpacked by library: one thread, nothing fetched by itself, and a row group read as it is asked for and
    never whole ahead of it, which is what a file of few rows a market has no room for."""
    if LIB not in sys.path:
        sys.path.insert(0, LIB)
    import duckdb
    assert duckdb.__version__ == WHEEL[3], "DuckDB %s" % duckdb.__version__
    con = duckdb.connect(config={"threads": 1, "memory_limit": "%dMB" % megabytes, "preserve_insertion_order": "false",
                                 "temp_directory": WORK + "/spill", "autoinstall_known_extensions": "false",
                                 "autoload_known_extensions": "false"})
    con.execute("set disable_parquet_prefetching = true")
    return con


# a book's state at the end of each minute, from every change of a price level: the best ask and bid after the last change,
# the size last set at the best ask and its price, and the dearest best ask of the first STAND_MS after the minute before
HOUR_SQL = """
with e as (
  select tk.i, tk.o, epoch_ms(timestamp) t, epoch_ms(timestamp_received) - epoch_ms(timestamp) lag,
         (best_ask * 10000)::integer a, (best_bid * 10000)::integer b, (price * 10000)::integer p,
         (size::decimal(38, 6) * 1000000)::bigint z, side, epoch_ms(timestamp)::hugeint * 1000000000 + file_row_number k
  from read_parquet(?, file_row_number = true) join tk using (asset_id)
  where event_type = 'price_change' and market in (select m from w))
select i, o, (t + 59999) // 60000 - ? u, arg_max(a, k) a, arg_max(b, k) b, max(t) t,
       arg_max(z, k) filter (where side = 'SELL' and p = a) z, arg_max(p, k) filter (where side = 'SELL' and p = a) p,
       max(t) filter (where side = 'SELL' and p = a) tz, max(a) filter (where (t + 59999) % 60000 < ?) x,
       max(lag) lag, count(*) n
from e group by 1, 2, 3 order by 1, 2, 3"""
I, O, U, A, B, T, Z, P, TZ, X, LAG, N = range(12)      # a state's figures, in the order of HOUR_SQL's columns
# the first and the last change of any of the date's markets in each second that holds one, by the venue's own time
SEEN_SQL = """
select min(epoch_ms(timestamp)) a, max(epoch_ms(timestamp)) b from read_parquet(?)
where event_type = 'price_change' and market in (select m from w) group by epoch_ms(timestamp) // 1000 order by 1"""


def stretches(spans):
    """Spans of time, sorted, as the stretches the archive recorded: joined where less than BREAK_MS parts them. Pure."""
    got = []
    for a, b in spans:
        if got and a - got[-1][1] < BREAK_MS:
            got[-1][1] = max(b, got[-1][1])
        else:
            got.append([a, b])
    return got


def states_of(con, path, rows, d):
    """One hour's file: the stretches it records the date's markets in; and their states, minutes of the day `d` counted
    from its midnight."""
    con.execute("create or replace temp table tk (asset_id varchar, i integer, o integer)")
    con.execute("create or replace temp table w (m blob)")
    con.executemany("insert into tk values (?, ?, ?)", [(x, i, o) for i, r in enumerate(rows) for o, x in enumerate(r["tokens"])])
    con.executemany("insert into w values (?::varchar::blob)", [(r["condition"],) for r in rows])
    seen = stretches(con.execute(SEEN_SQL, [path]).fetchall())
    return seen, [list(x) for x in con.execute(HOUR_SQL, [path, d // 60, STAND_MS]).fetchall()]


def read_hour(path, rows, d):
    """states_of under each of MEMORY in turn, a new database each, so that no hour's memory outlives it. What a file asks for
    hangs on how its rows are grouped; what is read from it hangs on nothing of the kind. Any other error of the reader's is
    named with its digits struck out, because its message may quote a figure of a book."""
    for megabytes in MEMORY:
        con = database(megabytes)
        try:
            return states_of(con, path, rows, d)
        except sys.modules["duckdb"].OutOfMemoryException as e:
            out("%s: %d MB were not enough: %s" % (os.path.basename(path), megabytes, str(e).split("\n")[0]))
        except sys.modules["duckdb"].Error as e:
            raise AssertionError("BLOCKED: an hour of %s was not read: %s: %s" % (
                g.iso(d)[:10], type(e).__name__, re.sub(r"\d", "#", str(e).split("\n")[0]))) from None
        finally:
            con.close()
    raise AssertionError("BLOCKED: %s asks DuckDB for more than %d MB" % (path, MEMORY[-1]))


def hour_name(d, h):
    return "%sT%02d" % (g.iso(d)[:10], h)


def gather(days, rows_by_day, root, clock=time.monotonic):
    """The archive's hours of the days, each downloaded, read and removed; its states kept as one gzip member of JSON
    lines, the file's address, bytes and SHA-256 and the stretches it records first. An hour kept before is not asked for
    again."""
    todo = [(d, h) for d in days for h in HOURS if rows_by_day.get(d) and not os.path.exists(state_path(root, d, h))]
    os.makedirs(os.path.join(root, "states"), exist_ok=True)
    t0 = clock()
    for n, (d, h) in enumerate(todo, 1):
        url = "https://%s/pmxt/v2/polymarket_orderbook_%s.parquet" % (ARCHIVE, hour_name(d, h))
        a = clock()
        got = grab(url, TMP)
        b = clock()
        seen, lines = ([], []) if got is None else read_hour(TMP, rows_by_day[d], d)
        write_gz(state_path(root, d, h), [{"url": url, "bytes": got and got[0], "sha256": got and got[1], "seen": seen}] + lines)
        if got:
            os.remove(TMP)
        out("hour %s: %s bytes in %.1f s, %d states read in %.1f s; %d of %d" % (
            hour_name(d, h), got and got[0], b - a, len(lines), clock() - b, n, len(todo)))
        if n == PROJECT_FILES < len(todo):
            whole = (clock() - t0) * len(todo) / n
            out("census: %.0f s projected for %d hours" % (whole, len(todo)))
            assert whole <= CENSUS_MAX_S, "BLOCKED: the archive's hours projected above %d s" % CENSUS_MAX_S
    return len(todo)


def state_path(root, d, h):
    return os.path.join(root, "states", hour_name(d, h) + ".jsonl.gz")


def read_head(path):
    """A kept hour's first line: its file's address, bytes and SHA-256, and the stretches it records."""
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return json.loads(next(fh))


def lines_of(path):
    """A kept hour's lines but its first, one at a time."""
    with gzip.open(path, "rt", encoding="ascii") as fh:
        next(fh)
        for x in fh:
            yield json.loads(x)


def merged(old, new):
    """Two hours' files' states of one minute: of each figure the later change, and the dearest of the look after it. Pure."""
    a, b = (old, new) if new[T] >= old[T] else (new, old)
    size = max((a, b), key=lambda v: -1 if v[TZ] is None else v[TZ])
    late = [v[X] for v in (a, b) if v[X] is not None]
    return b[:Z] + size[Z:TZ + 1] + [max(late) if late else None, max(a[LAG], b[LAG]), a[N] + b[N]]


def sides_of(root, d):
    """A date's states, side by side in order, one side in memory at a time: ((market, side), {minute of the day: state})."""
    side, by_u = None, {}
    for x in heapq.merge(*(lines_of(state_path(root, d, h)) for h in HOURS), key=lambda x: x[:3]):
        if side != (x[I], x[O]):
            if by_u:
                yield side, by_u
            side, by_u = (x[I], x[O]), {}
        by_u[x[U]] = merged(by_u[x[U]], x) if x[U] in by_u else x
    if by_u:
        yield side, by_u


def asks_of(by_u, d, ends):
    """A side's session, minute by minute: (the ask at its end, the size there, whether no dearer ask came in the three
    seconds after). A size last set at another price is none. An ask is none where no change of its book is recorded in the
    STALE_M minutes before the look, or none in the STALE_M after it; and so are an ask and a size where the archive broke off
    between their last change and the end of those seconds: `ends`, the ends of the date's stretches, in order. Pure."""
    got, ask, size = [], None, None
    for u in range(min(min(by_u, default=OPEN_M + 1), OPEN_M + 1), OPEN_M + MINUTES + 1):
        s = by_u.get(u)
        if s is not None:
            if s[A] is not None:
                ask = (s[A], u, s[T])
            if s[Z] is not None:
                size = (s[Z], s[P], s[TZ])
        if u > OPEN_M:
            after = by_u.get(u + 1)
            x = None if after is None else after[X]
            broke = bisect.bisect_left(ends, (d + u * 60) * 1000 + STAND_MS)      # the stretches ended before the look is over
            since = lambda at: bisect.bisect_left(ends, at) < broke               # one of them after `at`
            goes_on = any(u + k in by_u for k in range(1, STALE_M + 1))
            here = ask[0] if ask is not None and u - ask[1] <= STALE_M and goes_on and not since(ask[2]) else None
            there = size[0] if size is not None and size[1] == here and not since(size[2]) else None
            got.append((here, there, here is not None and (x is None or x <= here)))
    return got


def unrecorded(seen, d):
    """Seconds of the rule's looks, from the first to three seconds after the last, outside the stretches. Pure."""
    lo, hi = (d + (OPEN_M + FIRST + 1) * 60) * 1000, (d + (OPEN_M + LAST + 1) * 60) * 1000 + STAND_MS
    return (hi - lo - sum(max(0, min(b, hi) - max(a, lo)) for a, b in seen)) // 1000


# ---- the rule (TZ-90b section 1.2) ----------------------------------------------------------------------------------------


def purchase(chance, asks, edge=EDGE, first=FIRST, last=LAST, late=0, still=True):
    """A side's purchase: at the first minute whose ask, and the ask a minute before it, both stand `edge` or more under
    their chances after the fee, inside the band, five shares or more at it and no dearer ask in the three seconds after it;
    `late` minutes after such a minute, where the ask then is no dearer. (The minute, the ask, the size, the chance of the
    decision) or None. Pure."""
    def holds(k):
        a = asks[k][0]
        if a is None or not LOW <= a <= HIGH:
            return False
        v = a / 10000
        return chance[k] - v - 0.05 * v * (1 - v) >= edge

    def there(k):
        return asks[k][0] is not None and (asks[k][1] or 0) >= MIN_SIZE and (asks[k][2] or not still)

    for k in range(first + 1, last + 1):
        if holds(k - 1) and holds(k) and there(k):
            m = k + late
            return (m, asks[m][0], asks[m][1], chance[k]) if m <= last and there(m) and asks[m][0] <= asks[k][0] else None
    return None


def money(won, a):
    """A share's money, exact: 1 where its side won, less its ask, less the taker's fee. Pure."""
    a = Fr(a, 10000)
    return (1 if won else 0) - a - FEE * a * (1 - a)


# ---- the frame and the census, in the places of TZ-78's (TZ-90b section 1.3) --------------------------------------------


def events_url(series, days, offset):
    return "https://%s/events?%s" % (GAMMA, urllib.parse.urlencode([
        ("closed", "true"), ("series_id", series), ("end_date_min", g.iso(min(days))), ("end_date_max", g.iso(max(days) + DAY)),
        ("limit", PAGE), ("offset", offset), ("order", "endDate"), ("ascending", "true")]))


def class_of(m, stock, kind, days):
    """A listed market of a series: (row, None), or (None, the first reason it is no row). Pure."""
    end = m.get("endDate") or ""
    d = k0.us_of(end) // k0.US if end else 0
    if d // DAY * DAY not in days:
        return None, "another date"
    if d % DAY != (OPEN_M + MINUTES) * 60 or not re.fullmatch(r"0x[0-9a-f]{64}", m.get("conditionId") or "") or not m.get("slug"):
        return None, "shape"
    tokens, names, pays = (json.loads(m.get(x) or "[]") for x in ("clobTokenIds", "outcomes", "outcomePrices"))
    if names != (["Up", "Down"] if kind == "up or down" else ["Yes", "No"]) or len(set(tokens)) != 2 or not all(
            x.isdigit() for x in tokens):
        return None, "shape"
    if m.get("closed") is not True or sorted(float(x) for x in pays) != [0.0, 1.0]:
        return None, "result"
    strike = None
    if kind == "close above":
        said = re.search(r"above \$?([\d,.]*\d)", m.get("question") or "")
        strike = re.sub(r"[^0-9.]", "", m.get("groupItemTitle") or "")
        if said is None or not strike or float(said.group(1).replace(",", "")) != float(strike):
            return None, "strike"
    return {"day": d // DAY * DAY, "stock": stock, "kind": kind, "slug": m["slug"], "condition": m["conditionId"],
            "tokens": tokens, "strike": strike, "won": [float(x) for x in pays].index(1.0)}, None


def build_frame(days, _lo, _hi, src, path):
    """The markets of the series' events that end on the days, resolved to one side; sorted by day and slug; the others
    counted by reason. Returns (markets, reasons, requests, the markets of each day)."""
    lines, reasons, asked = [], collections.Counter(), 0
    for series, slug, stock in SERIES:
        kind, offset = "close above" if "strikes" in slug else "up or down", 0
        while True:
            events = src.json(events_url(series, days, offset))
            asked += 1
            assert isinstance(events, list), "a listing of %s that is no list" % slug
            for e in events:
                for m in e.get("markets") or []:
                    row, why = class_of(m, stock, kind, days)
                    if row is None:
                        reasons[why] += 1
                    else:
                        lines.append(row)
            if len(events) < PAGE:
                break
            offset += PAGE
    lines.sort(key=lambda r: (r["day"], r["slug"]))
    assert len({r["condition"] for r in lines}) == len(lines) == len({x for r in lines for x in r["tokens"]}) // 2, \
        "BLOCKED: a market listed twice"
    k0.write_once(path, b"".join(k0.jline(r) for r in lines))
    per_day = collections.Counter(r["day"] for r in lines)
    return len(lines), dict(sorted(reasons.items())), asked, {g.iso(d): per_day[d] for d in days}


def by_day_of(frame_path, days):
    got = {d: [] for d in days}
    for r in g.read_rows(frame_path):
        got[r["day"]].append(r)
    return got


ROOT = [None]                # the tree the census reads the kept hours from: the run's, or the rehearsal's


def census(frame_path, _src, out_path):
    """Every market of the frame, in its order: each variant's purchases, free of its result; one line, written as it is
    made; a first run writes the file, a later one must write the same bytes. Returns its summary."""
    days = sorted({r["day"] for r in g.read_rows(frame_path)})
    rows, odds, sm, per_day = by_day_of(frame_path, days), Odds(closes(live=False)), collections.Counter(), {}
    with open(out_path + ".tmp", "wb") as fd:
        for d in days:
            heads = [read_head(state_path(ROOT[0], d, h)) for h in HOURS]
            files = sum(x["sha256"] is not None for x in heads)
            seen_in = stretches(sorted(x for head in heads for x in head["seen"]))
            ends = [b for _a, b in seen_in]
            sides, made, seen, lag, n = sides_of(ROOT[0], d), 0, 0, 0, 0
            here = next(sides, None)
            for i, r in enumerate(rows[d]):
                up, buys, looks = odds.above(r["stock"], d, r["strike"]), {name: {} for name, _terms in VARIANTS}, 0
                for o in (0, 1):
                    by_u = {}
                    if here is not None and here[0] == (i, o):
                        by_u, here, seen = here[1], next(sides, None), seen + 1
                        lag, n = max(lag, max(s[LAG] for s in by_u.values())), n + len(by_u)
                    asks = asks_of(by_u, d, ends)
                    if up is None:
                        continue
                    chance = up if o == 0 else [1.0 - p for p in up]
                    looks += sum(asks[k][0] is not None for k in range(FIRST, LAST + 1))
                    for name, terms in VARIANTS:
                        v = purchase(chance, asks, **terms)
                        if v is not None:
                            buys[name][str(o)] = [d + (OPEN_M + v[0] + 1) * 60, v[1], v[2], round(v[3], 6)]
                fd.write(k0.jline({"day": d, "slug": r["slug"], "looks": looks, "odds": up is not None, "buys": buys}))
                made += len(buys[VARIANTS[0][0]])
                sm.update(rows=1, looks=looks, blind=up is None)
            assert here is None, "BLOCKED: a state of %s of no market of the frame: %s" % (g.iso(d)[:10], here[0])
            sm.update(fills=made, files=files, states=n)
            per_day[g.iso(d)] = {"markets": len(rows[d]), "sides": seen, "files": files, "lag_s": lag // 1000, "purchases": made,
                                 "breaks": len(seen_in) - 1, "unrecorded_s": unrecorded(seen_in, d)}
        fd.flush()
        os.fsync(fd.fileno())
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "fills", "looks", "blind", "files", "states")} | {
        "sha256": sha, "per_day": per_day, "days": len(per_day)}


OURS.update(build_frame=build_frame, census=census)
for _name, _value in list(vars(g).items()):
    if isinstance(_value, str) and moved(_value) != _value:
        setattr(g, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
    setattr(k0, _name, moved(_value))
t.settle(OURS)
t.OURS = OURS                # its fingerprint reads the least revision from here
g.K0_MODE["library"] = "probe"


# ---- the reading (TZ-90b section 1.4) ----------------------------------------------------------------------------------


def books_money(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(slug, side, the second,
    ask, size, money, chance, kind)]}}. The money exact."""
    rows = {(r["day"], r["slug"]): r for r in g.read_rows(frame_path)}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for c in g.read_rows(census_path):
        r = rows[c["day"], c["slug"]]
        for name, got in c["buys"].items():
            for o, (at, a, z, p) in sorted(got.items()):
                made[name][c["day"]].append((c["slug"], int(o), at, a, z, money(int(o) == r["won"], a), p, r["kind"]))
    return made


def cluster(by_day):
    """The purchases as clusters of a date: (dates with one, the money of a share over all of them, the sum of money, the sum
    of squares of each date's money less its shares at that mean). Exact. Pure."""
    got = [(sum((f[5] for f in fs), Fr(0)), len(fs)) for fs in by_day.values() if fs]
    if not got:
        return 0, None, Fr(0), Fr(0)
    total, shares = sum((x for x, _n in got), Fr(0)), sum(n for _x, n in got)
    each = total / shares
    return len(got), each, total, sum(((x - each * n) ** 2 for x, n in got), Fr(0))


def t_of(n, total, squares, less, shares):
    """The t, for print, of the money a share over date clusters against `less`: every comparison is made exactly by
    reading_of. Pure."""
    return g.t_text(total - less * shares, Fr(n * n, n - 1) * squares, n) if n >= 2 else None


def reading_of(by_day):
    """The one look: the money a share, its deviation from the dates as clusters - a t with their number less one degrees of
    freedom. EARN where the t against 0 is at least the critical one; NO EARN, otherwise, where the t against a cent is at
    most its negative; UNDECIDABLE otherwise, and where fewer than MIN_DATES dates hold a purchase. With T = the sum of money,
    S = the sum of squares: t = T sqrt((n - 1) / (n S)). Exact. Pure."""
    n, each, total, squares = cluster(by_day)
    shares = sum(len(fs) for fs in by_day.values())
    doc = {"reading": "UNDECIDABLE", "dates": n, "shares": shares, "each": each, "crit": None}
    if n >= MIN_DATES:
        doc["crit"], c = T_CRIT[n], Fr(T_CRIT[n])
        low = total - CENT * shares
        if total > 0 and total * total * (n - 1) >= c * c * n * squares:
            doc["reading"] = "EARN"
        elif low < 0 and low * low * (n - 1) >= c * c * n * squares:
            doc["reading"] = "NO EARN"
        doc["t"], doc["t_cent"] = t_of(n, total, squares, Fr(0), shares), t_of(n, total, squares, CENT, shares)
    said = doc["reading"]
    doc["decision"] = DECISIONS["PAPER" if said == "UNDECIDABLE" and each is not None and each >= PAPER else said]
    return doc


def line_of(by_day):
    """The figures of some purchases by date. Pure."""
    fs = [f for x in by_day.values() for f in x]
    n, each, total, squares = cluster(by_day)
    doc = {"purchases": len(fs), "won": sum(f[5] > 0 for f in fs), "dates": n, "money": g.dec(total, 2)}
    if fs:
        sizes = sorted(f[4] for f in fs)
        doc.update(a_share=g.dec(each, 4), paid=g.dec(Fr(sum(f[3] for f in fs), 10000 * len(fs)), 3),
                   chance="%.3f" % (sum(f[6] for f in fs) / len(fs)), size_median=sizes[len(sizes) // 2] // 1000000,
                   dates_above_0=sum(sum((f[5] for f in x), Fr(0)) > 0 for x in by_day.values() if x),
                   worst=g.dec(min(sum((f[5] for f in x), Fr(0)) for x in by_day.values() if x), 2))
        if n >= 2 and squares:
            doc["t"] = t_of(n, total, squares, Fr(0), len(fs))[:-4]
    return doc


def parts_of(mine):
    """The rule's purchases by parts, which decide nothing. Pure."""
    cuts = [(k, lambda d, f, k=k: f[7] == k) for k in ("up or down", "close above")]
    cuts += [("2026-%02d" % m, lambda d, f, m=m: time.gmtime(d).tm_mon == m) for m in (4, 5, 6)]
    cuts += [("Fridays", lambda d, f: time.gmtime(d).tm_wday == 4), ("other days", lambda d, f: time.gmtime(d).tm_wday != 4)]
    cuts += [("three hours or more before the close", lambda d, f: (OPEN_M + MINUTES) * 60 + d - f[2] >= 10800),
             ("less than three", lambda d, f: (OPEN_M + MINUTES) * 60 + d - f[2] < 10800)]
    cuts += [("asks under 0.50", lambda d, f: f[3] < 5000), ("asks from 0.50", lambda d, f: f[3] >= 5000),
             ("fifty shares or more at the ask", lambda d, f: f[4] >= 50000000)]
    return {name: line_of({d: [f for f in fs if keep(d, f)] for d, fs in mine.items()}) for name, keep in cuts}


def score_doc(frame_path, census_path, days):
    made = books_money(frame_path, census_path, days)
    mine = made[VARIANTS[0][0]]
    r = reading_of(mine)
    return {"reading": r["reading"], "decision": r["decision"], "dates": r["dates"], "purchases": r["shares"],
            "a_share": None if r["each"] is None else k0.fr_text(r["each"]), "t": r.get("t"), "t_cent": r.get("t_cent"),
            "t_crit": r["crit"],
            "by_date": {g.iso(d)[:10]: {"purchases": len(fs), "won": sum(f[5] > 0 for f in fs),
                                        "money": k0.fr_text(sum((f[5] for f in fs), Fr(0))),
                                        "list": [[f[0], f[1], f[2], f[3], f[4], k0.fr_text(f[5]), f[6]] for f in fs]}
                        for d, fs in mine.items()},
            "parts": parts_of(mine), "variants": {name: line_of(made[name]) for name, _terms in VARIANTS}}


# ---- modes -----------------------------------------------------------------------------------------------------------


def mode_library():
    """DuckDB's wheel, by its SHA-256, unpacked; its Parquet reader proved present with nothing else fetched."""
    wheel = WORK + "/duckdb.whl"
    assert not os.path.exists(LIB), "%s stands already" % LIB
    got = grab(WHEEL[0], wheel)
    assert got == (WHEEL[1], WHEEL[2]), "BLOCKED: the wheel is %s, required %s" % (got, WHEEL[1:3])
    with zipfile.ZipFile(wheel) as z:
        z.extractall(LIB)
    os.remove(wheel)
    con = database()
    have = con.execute("select installed, loaded from duckdb_extensions() where extension_name = 'parquet'").fetchall()
    assert have == [(True, True)], "DuckDB without its Parquet reader: %s" % have
    out("LIBRARY PASS: DuckDB %s, sha256 %s" % (WHEEL[3], WHEEL[2]))


def frame_and_hours(days, root, label):
    """The days' markets and the archive's hours under `root`, resumed from what it kept, and the census of them."""
    os.makedirs(root, exist_ok=True)
    net, fpath = k0.Net(), os.path.join(root, g.FRAME)
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, src, fpath)
    out("%s frame: %d markets; left out %s; %d requests, %d replayed; retries %s" % (
        label, rows, reasons, asked, src.kept, dict(net.retries)))
    out("%s frame: markets by date %s" % (label, json.dumps({d[5:10]: n for d, n in per_day.items()})))
    return rows, reasons, fpath, per_day


def hours_and_census(days, root, fpath, label):
    closes()
    n = gather(days, by_day_of(fpath, days), root)
    ROOT[0] = root
    sm = census(fpath, None, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d of them without a chance; %d of the archive's hours, %d new; %d states, %d looks, %d "
        "purchases" % (label, sm["rows"], sm["blind"], sm["files"], n, sm["states"], sm["looks"], sm["fills"]))
    for d, x in sm["per_day"].items():
        out("%s census: %s, label-free: %s" % (label, d[:10], json.dumps(x, sort_keys=True)))
    return sm


def mode_rehearse():
    """G-REHEARSAL: two dates read already, by this file from the sources themselves, against EXPECTED."""
    g.floor_check()
    _rows, _why, fpath, _n = frame_and_hours(REH, g.REH, "rehearsal")
    sm = hours_and_census(REH, g.REH, fpath, "rehearsal")
    fs = [f for x in books_money(fpath, os.path.join(g.REH, g.CENSUS), REH)[VARIANTS[0][0]].values() for f in x]
    mine = (sm["rows"], sm["states"], sm["looks"], len(fs), sum(f[5] > 0 for f in fs), k0.fr_text(sum((f[5] for f in fs), Fr(0))))
    for name, a, b in zip(FIGURES, mine, EXPECTED):
        out("G-REHEARSAL %-9s %s, the Architect's %s: %s" % (name, a, b, "equal" if a == b else "DIFFERENT"))
    assert mine == EXPECTED, "BLOCKED: G-REHEARSAL %d of %d" % (sum(a == b for a, b in zip(mine, EXPECTED)), len(FIGURES))
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": len(FIGURES)}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (len(FIGURES), len(FIGURES)))


def mode_frame():
    """G-FRAME: the set's markets; no price, state or result printed."""
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    rows, reasons, fpath, per_day = frame_and_hours(SET, g.RUN, "the set's")
    empty = [d for d, n in per_day.items() if not n]
    assert not empty, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d markets over %d dates" % (rows, len(per_day)))


def mode_census():
    """G-CENSUS: the archive's hours and the rule's purchases, free of results; resumes from the hours it kept."""
    g.floor_check()
    st, fpath = g.load_state(), os.path.join(g.RUN, g.FRAME)
    assert g.sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    sm = hours_and_census(SET, g.RUN, fpath, "the set's")
    assert sm["rows"] == st["frame"]["rows"] and sm["files"] == len(SET) * len(HOURS), "BLOCKED: G-CENSUS: %d markets of %d, %d " \
        "hours of %d" % (sm["rows"], st["frame"]["rows"], sm["files"], len(SET) * len(HOURS))
    st["census"] = {k: sm[k] for k in ("rows", "fills", "looks", "sha256", "files", "states")} | {"at": g.utc(time.time())}
    g.save_state(st)
    out("G-CENSUS PASS: %d markets over %d dates, every hour of the archive read" % (sm["rows"], sm["days"]))


def mode_recensus():
    """DETERMINISM, TZ-78's mode, over the hours the run kept."""
    ROOT[0] = g.RUN
    g.mode_recensus()


def mode_score():
    """The look, its decision, the parts and the variants; written once, a second run asserting the same bytes."""
    g.label_gate(g.load_state())
    doc = score_doc(os.path.join(g.RUN, g.FRAME), os.path.join(g.RUN, g.CENSUS), SET)
    for d, x in doc["by_date"].items():
        out("date %s: %d purchases, %d won, money %s at one share each" % (d, x["purchases"], x["won"], g.dec(k0.fr_of(x["money"]), 4)))
    for kind in ("parts", "variants"):
        for name, x in doc[kind].items():
            out("barred, %s: %s: %s" % (kind, name, json.dumps(x, sort_keys=True)))
    out("LOOK at %d purchases over %d dates: %s a share, t %s against 0, %s against a cent, critical %s" % (
        doc["purchases"], doc["dates"], None if doc["a_share"] is None else g.dec(k0.fr_of(doc["a_share"]), 6), doc["t"],
        doc["t_cent"], doc["t_crit"]))
    k0.write_once(os.path.join(g.RUN, "score.json"), json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    out("READING %s over %d dates; %s" % (doc["reading"], doc["dates"], doc["decision"]))


def joined(root, days, dest):
    """The kept hours of the days as one file: their gzip members one after another, in order; the first run writes it, a
    later one must write the same bytes."""
    with open(dest + ".tmp", "wb") as fo:
        for d in days:
            for h in HOURS:
                with open(state_path(root, d, h), "rb") as fi:
                    shutil.copyfileobj(fi, fo, 1 << 20)
        fo.flush()
        os.fsync(fo.fileno())
    return k0.finish_once(dest + ".tmp", dest)


def release_plan():
    """(asset name, its source, how it is made: gzipped here, linked, or the hours joined). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz90b-frame.jsonl.gz", os.path.join(run, g.FRAME), "gz"), ("tz90b-census.jsonl.gz", os.path.join(run, g.CENSUS), "gz"),
            ("tz90b-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), "link"), ("tz90b-closes.jsonl.gz", CLOSES, "link"),
            ("tz90b-states.jsonl.gz", run, "join"), ("tz90b-score.json", os.path.join(run, "score.json"), "link"),
            ("tz90b-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), "link"),
            ("tz90b-rehearsal-states.jsonl.gz", reh, "join")]


def mode_pack():
    st = g.load_state()
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, how in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if how == "gz":
            k0.gz_file_once(src, dest)
        elif how == "join":
            joined(src, SET if src == g.RUN else REH, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-36s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-90b, SE0's gate on Polymarket's daily markets of single stocks, %d dates of 2026-04-14 to 2026-06-16: the frame, the "
        "census of the rule's purchases, Gamma's replies, the closes of Binance's perpetuals by minute, the states of every book "
        "by minute, the score, and the rehearsal's. The states are derived from the PMXT archive of Polymarket's order books, "
        "version 2, licensed CC BY 4.0 (archive.pmxt.dev; read from dl.pendulumflow.com); each hour's first line names its file, "
        "bytes and SHA-256. Instrument research/%s at %s, over research/%s.\n" % (len(SET), PYFILE, commit, TE0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _zip(path, rows):
    """A month's file as Binance writes it: a head, then a line a minute."""
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("m.csv", "open_time,open,high,low,close,volume\n" + "".join(
            "%d,1,1,1,%r,5\n" % (m * 60000, c) for m, c in sorted(rows.items())))


def _hour(con, path, events, beats=()):
    """An hour of the archive: (the venue's millisecond, the collector's lag, the market, the token, side, price, size, best
    bid, best ask[, the event's type]) in the file's own order; then, for each of `beats`, (from, to, the market, the token, its
    best ask), a change deep in that book every four seconds."""
    con.execute("create or replace temp table ev (n bigint, timestamp_received timestamptz, timestamp timestamptz, market blob, "
                "event_type varchar, asset_id varchar, price decimal(9,4), size decimal(18,6), side varchar, "
                "best_bid decimal(9,4), best_ask decimal(9,4))")
    if events:
        con.executemany("insert into ev values (?, to_timestamp(? / 1000.0), to_timestamp(? / 1000.0), ?::varchar::blob, ?, ?, ?, ?, ?, "
                        "?, ?)", [(n, x[0] + x[1], x[0], x[2], (x + ("price_change",))[9], x[3], x[5], x[6], x[4], x[7], x[8])
                                  for n, x in enumerate(events)])
    for a, b, market, token, ask in beats:
        con.execute("insert into ev select r, to_timestamp((r + 300) / 1000.0), to_timestamp(r / 1000.0), ?::varchar::blob, "
                    "'price_change', ?, 0.01, 5, 'BUY', 0.01, ? from (select ? + unnest(range(0, ? - ?, 4000)) r)",
                    [market, token, ask, a, b, a])
    con.execute("copy (select * exclude (n) from ev order by n) to '%s' (format parquet)" % path)


def _market(d, slug, condition, tokens, kind, pays, **more):
    m = {"conditionId": "0x" + condition * 64, "slug": slug, "clobTokenIds": json.dumps(tokens), "closed": True,
         "endDate": g.iso(d + 72000), "outcomePrices": json.dumps(pays), "outcomes": json.dumps(
             ["Up", "Down"] if kind == "up or down" else ["Yes", "No"])}
    return dict(m, **more)


def mode_selftest():
    root = g.ST_ROOT
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in ("-set.json", "-notes.md"):
        if os.path.exists(root + name):
            os.remove(root + name)
    os.makedirs(root)
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args, **kw):
        try:
            fn(*args, **kw)
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError, IndexError) as exc:
            return str(exc) or "refused"
        return ""

    # this TZ's names stand everywhere, and TZ-88's nowhere; the constants
    ok(k0.WORK == g.WORK == WORK and not [x for m in (g, k0) for x in vars(m).values() if isinstance(x, str) and
                                          (x + "/").startswith(was + "/")] and
       (k0.NUMBER, k0.OWN_TZ, k0.BRANCH, k0.TAG, g.PYFILE, k0.UA) == tuple(OURS[x] for x in ("NUMBER", "OWN_TZ", "BRANCH", "TAG",
                                                                                           "PYFILE", "UA")), "the names and paths")
    ok(len(SET) == 23 and all(d in SESSIONS and time.gmtime(d).tm_mday % 2 == 0 for d in SET) and SET == tuple(sorted(set(SET))) and
       not set(SET) & set(REH) and all(d in SESSIONS for d in REH) and SESSIONS.index(SET[0]) >= PAST and
       {g.iso(d)[5:10] for d in range(SESSIONS[0], SESSIONS[-1], DAY)} - {g.iso(d)[5:10] for d in SESSIONS} >= {"04-03", "05-25"},
       "twenty-three even sessions, ten before the first")
    ok(len(SERIES) == 30 == len({x[0] for x in SERIES}) and len(STOCKS) == 14 and sorted(T_CRIT) == list(range(12, 24)) and
       all(0 <= 1 / 80 - g.t_tail(c, k - 1) < 1e-9 for k, c in ((k, float(c)) for k, c in T_CRIT.items())),
       "the series; the critical t's tails at 1/80 and never above")
    ok(HOURS[0] * 60 <= OPEN_M + FIRST + 1 - STALE_M and OPEN_M + LAST + 1 + STALE_M <= (HOURS[-1] + 1) * 60 and
       len(SEASON) * 30 == MINUTES and abs(sum(SEASON) - 13) < 0.01, "the hours read reach every look; the half hours")

    # the closes: a missing minute, a listing's first session, a session too thin, a holiday
    d1, d2 = SESSIONS[20], SESSIONS[21]
    first = lambda d: d // 60 + OPEN_M
    rows = {first(d1) + k: 100.0 + k for k in range(-5, 390) if k not in (0, 7, 8)}
    rows.update({first(d2) + k: 200.0 for k in range(-1, 299)})
    _zip(root + "/a.zip", rows)
    got = closes_of(root + "/a.zip", "TSLA")
    ok(len(got) == 1 and got[0]["day"] == d1 and got[0]["c"][:3] == [99.0, 101.0, 102.0] and got[0]["c"][6:10] == [106.0] * 3 + [109.0]
       and len(got[0]["c"]) == 390, "a minute with no candle takes the close before it; 299 candles are no session")
    _zip(root + "/a.zip", {first(d1) + k: 100.0 for k in range(390)})
    ok(closes_of(root + "/a.zip", "TSLA") == [], "a session with nothing before its open is a listing's first")

    # a file of an archive: whole or not at all, asked for again after a cut or a refusal, none where the archive has none
    class Answer(io.BytesIO):
        def __init__(self, body, said):
            super().__init__(body)
            self.headers = {"Content-Length": said}

    def answers(*given):
        given, waits = list(given), []

        def opener(_req, timeout=None):
            x = given.pop(0)
            if isinstance(x, int):
                raise urllib.error.HTTPError("u", x, "no", None, None)
            if x is None:
                raise TimeoutError("slow")
            return Answer(*x)
        real, urllib.request.urlopen = urllib.request.urlopen, opener
        try:
            return grab("https://%s/f" % ARCHIVE, root + "/f", sleep=waits.append), waits
        finally:
            urllib.request.urlopen = real

    whole = (5, hashlib.sha256(b"hello").hexdigest())
    ok(answers((b"hello", "5")) == (whole, []) and answers((b"hel", "5"), 503, None, (b"hello", "5")) == (whole, [10, 20, 40]) and
       answers(404) == (None, []) and "not whole in 6 tries" in says(answers, *[(b"hel", "5")] * 6) and
       "to write at" in says(answers, (b"x", str(10 ** 15))), "a file whole, cut, refused, absent, or too large for the disk")

    # the chance: against the formula written out, and causal
    seed, walk = [7], [100.0]
    for _ in range(389):
        seed[0] = seed[0] * 1103515245 % 2147483648 + 12345
        walk.append(walk[-1] * (1 + (seed[0] / 2147483648 - 0.5) * 0.004))
    walk = walk[:150] + [v * 1.05 for v in walk[150:]]        # a jump no minute's variance may carry whole
    path = Odds.walk(walk, 2e-6)

    def by_words(c, past, k):
        x = [min((math.log(c[max(j, 5)] / c[max(j, 5) - 5])) ** 2 / 5, CAP) if j >= 5 else None for j in range(k + 1)]
        head = min(sum(math.log(c[j] / c[j - 5]) ** 2 / 5 for j in range(5, 10)) / 5, CAP)
        x = [head if v is None else v for v in x]
        s = [SEASON[j // 30] for j in range(390)]
        y = [v / s[j] for j, v in enumerate(x)]
        return (0.53 * past + 0.29 * sum(y) / (k + 1) + 0.14 * sum(y[-30:]) / 30) * sum(s[k + 1:]) + 0.0008 ** 2

    ok(all(abs(path[k][1] / by_words(walk, 2e-6, k) - 1) < 1e-9 and path[k][0] == walk[k] for k in (29, 59, 60, 200, 379, 389)),
       "the variance still to come, by the formula written out")
    bent = walk[:200] + [v * 1.02 for v in walk[200:]]
    ok(Odds.walk(bent, 2e-6)[:200] == path[:200] and Odds.walk(bent, 2e-6)[200] != path[200],
       "causality: a price after a minute moves nothing at it, a price at it does")
    held = {("TSLA", d): [50.0] * 390 for d in SESSIONS[8:20]}
    held["TSLA", d1], held["TSLA", d2] = [50.4] + [50.5] * 389, [50.0] * 390
    odds = Odds(held)
    ok(odds.previous("TSLA", d1) == 50.0 and odds.previous("TSLA", d2) == 50.5 and odds.above("TSLA", SESSIONS[10], None) is None and
       odds.above("TSLA", SESSIONS[11], None) is not None and odds.above("NVDA", d1, None) is None and
       odds.above("TSLA", d1, None)[389] > 0.999 and odds.above("TSLA", d2, None)[389] < 0.001 and
       abs(odds.above("TSLA", d1, "%.10f" % (50.5 / BASIS))[100] - 0.5) < 1e-6 and odds.above("TSLA", d1, "49")[60] > 0.99,
       "the level of either kind; no chance before three sessions; the strike in the perpetual's terms")

    # one hour's file: placed by the venue's own time, a minute's end belonging to it, ties in the file's order
    con, m0 = database(), d1 * 1000 + 15 * 3600000
    ok(con.execute("select current_setting('disable_parquet_prefetching'), current_setting('threads'), current_setting('memory_limit')"
                   ).fetchone() == (True, 1, "61.0 MiB"), "a row group is read as it is asked for, by one thread, in 64 MB")
    market = {"condition": "0x" + "a" * 64, "tokens": ["11", "12"]}
    c = market["condition"]
    events = [(m0 + 61000, 200000, c, "11", "SELL", 0.52, 40, 0.50, 0.52),       # the later change, first in the file
              (m0 + 60000, 0, c, "11", "SELL", 0.55, "31004354.99", 0.50, 0.55), # the last millisecond of 15:01's minute
              (m0 + 60000, 0, c, "11", "BUY", 0.50, 70, 0.50, 0.56),             # the same millisecond, later in the file
              (m0 + 63000, 0, c, "11", "SELL", 0.54, 9, 0.50, 0.54),             # the look's last millisecond
              (m0 + 63001, 0, c, "11", "SELL", 0.57, "999999999999.999999", 0.50, 0.57),     # after it, the most its type holds
              (m0 + 90000, 0, c, "12", "SELL", 0.60, 5, 0.40, 0.48),             # not the best ask: no size of it
              (m0 + 95000, 0, c, "12", "SELL", 0.20, 5, 0.40, 0.20, "book"),     # no change of a level
              (m0 + 95000, 0, "0x" + "b" * 64, "11", "SELL", 0.10, 5, 0.40, 0.10)]      # another market's
    _hour(con, root + "/h.parquet", events)
    seen, got = states_of(con, root + "/h.parquet", [market], d1)
    ok(got == [[0, 0, 901, 5600, 5000, m0 + 60000, 31004354990000, 5500, m0 + 60000, None, 0, 2],
               [0, 0, 902, 5700, 5000, m0 + 63001, 999999999999999999, 5700, m0 + 63001, 5400, 200000, 3],
               [0, 1, 902, 4800, 4000, m0 + 90000, None, None, None, None, 0, 1]], "the states of an hour: %r" % (got,))
    ok(seen == [[m0 + 60000, m0 + 63001], [m0 + 90000, m0 + 90000]], "the stretches of an hour, of this market's changes alone")
    ok(stretches([(0, 900), (1000, 1999), (6998, 7000), (12000, 12001)]) == [[0, 7000], [12000, 12001]] and
       stretches(sorted([[14999, 15000], [0, 10000], [2000, 3000], [20000, 20000]])) == [[0, 15000], [20000, 20000]] and
       stretches([]) == [], "a break is five seconds or more; two hours' files' stretches")
    globals().update(MEMORY=(1, 64))
    held_hour = read_hour(root + "/h.parquet", [market], d1)
    globals().update(MEMORY=(1,))
    short = says(read_hour, root + "/h.parquet", [market], d1)
    globals().update(MEMORY=(64, 96, 128))
    ok(held_hour == (seen, got) and "asks DuckDB for more than 1 MB" in short, "a file that asks for more memory is read under more")
    con.execute("copy (select * replace ('12x34' as size) from read_parquet('%s/h.parquet')) to '%s/bad.parquet' (format parquet)" % (root, root))
    broken = says(read_hour, root + "/bad.parquet", [market], d1)
    ok("BLOCKED: an hour of %s was not read: ConversionException" % g.iso(d1)[:10] in broken and "##x##" in broken and "12x34" not in broken,
       "an error of the reader names its kind and no figure of a book: %s" % broken)
    one, two = got[1], [0, 0, 902, 5800, 5000, m0 + 70000, None, None, None, 5600, 9, 1]
    ok(merged(one, two) == merged(two, one) == [0, 0, 902, 5800, 5000, m0 + 70000, 999999999999999999, 5700, m0 + 63001, 5600, 200000, 4],
       "two hours' files' states of one minute")
    side = {OPEN_M + 1: [0, 0, 0, 6000, 0, 0, 7, 6000, 0, None, 0, 1], OPEN_M + 3: [0, 0, 0, 6100, 0, 0, None, None, None, 6001, 0, 1],
            OPEN_M + 4: [0, 0, 0, None, 0, 0, 8, 6100, 0, 6100, 0, 1], OPEN_M + 9: [0, 0, 0, 6100, 0, 0, None, None, None, None, 0, 1],
            OPEN_M + 20: [0, 0, 0, 6200, 0, 0, None, None, None, None, 0, 1]}
    a, none = asks_of(side, d1, []), (None, None, False)
    ok(len(a) == 390 and a[0] == (6000, 7, True) and a[1] == (6000, 7, False) and a[2] == (6100, None, True) and
       a[3] == a[7] == (6100, 8, True) and a[8] == a[13] == a[14] == a[19] == none == asks_of({}, d1, [])[5],
       "a side's asks: none five minutes after a change or before the next, a size of another price none, a dearer ask in the look after")
    end = lambda k: (d1 + (OPEN_M + k + 1) * 60) * 1000              # the instant minute k of the session ends at, and by hand the
    at0, at3, at5 = end(0) - 2000, end(3) - 2000, end(5) - 2000      # asks where the archive breaks off once, at `ends`' first
    side = {OPEN_M + 1: [0, 0, 0, 6000, 0, at0, 7, 6000, at0, None, 0, 1], OPEN_M + 4: [0, 0, 0, 6000, 0, at3, None, None, None, None, 0, 1],
            OPEN_M + 6: [0, 0, 0, 6000, 0, at5, 9, 6000, at5, None, 0, 1], OPEN_M + 8: [0, 0, 0, 6000, 0, end(7) - 2000, None, None, None, None, 0, 1]}
    cut = lambda *ends: [x[:2] for x in asks_of(side, d1, list(ends))[:7]]
    whole, none = [(6000, 7)] * 5 + [(6000, 9)] * 2, (None, None)
    ok(cut() == cut(at0 - 1) == whole and cut(at0) == cut(end(0) + 2999) == [none] * 3 + [(6000, None)] * 2 + [(6000, 9)] * 2 and
       cut(end(0) + 3000) == [(6000, 7)] + [none] * 2 + [(6000, None)] * 2 + [(6000, 9)] * 2 and
       cut(end(6) + 3000) == whole and cut(end(6) + 2999)[5:] == [(6000, 9), none],
       "an ask, and a size, are none from the look the archive broke off before the end of, until a change after it")
    lo, hi = end(FIRST), end(LAST) + STAND_MS
    ok(unrecorded([[lo - 9000, hi + 9000]], d1) == 0 and unrecorded([], d1) == 320 * 60 + 3 and
       unrecorded([[lo - 9000, lo + 10000], [lo + 70000, hi - 5000]], d1) == 65, "the seconds of the looks the archive recorded nothing in")

    # the rule, by hand
    flat = lambda ask, size=9000000, still=True: [(ask, size, still)] * 390
    sure, buy = [0.9] * 390, lambda asks, **kw: (purchase(sure, asks, **kw) or (None,))[:2]
    ok(buy(flat(8000)) == (60, 8000) and buy(flat(8300)) == (None,) and buy(flat(8300), edge=0.05) == (60, 8300) and
       buy(flat(400)) == buy(flat(9600)) == (None,) and buy(flat(500)) == (60, 500) and buy(flat(8000, 4999999)) == (None,) and
       buy(flat(8000, None)) == (None,) and buy(flat(8000, still=False)) == (None,) and
       buy(flat(8000, still=False), still=False) == (60, 8000) and buy(flat(8000), first=15) == (16, 8000),
       "the edge after the fee, the band, five shares, the standing ask")
    some = lambda at, base=9700: [(8000 if k in at else base, 9000000, True) for k in range(390)]
    ok(buy(some({100, 102})) == (None,) and buy(some({100, 101})) == (101, 8000) and buy(some({58, 59, 60})) == (60, 8000) and
       buy(some({378, 379})) == (379, 8000) and buy(some({379, 380})) == (None,) and buy(some({100, 101, 102}), late=1) == (102, 8000) and
       buy(some({100, 101}), late=1) == (None,), "two minutes running, inside the window; a minute late, no dearer")
    ok(money(True, 6000) == Fr(388, 1000) and money(False, 6000) == Fr(-612, 1000), "a share's money")

    # a listed market
    good = _market(d1, "s", "a", ["11", "12"], "close above", ["0", "1"], groupItemTitle="$1,205", question="Will X close above $1,205 on")
    row, why = class_of(good, "TSLA", "close above", (d1,))
    ok(why is None and row == {"day": d1, "stock": "TSLA", "kind": "close above", "slug": "s", "condition": "0x" + "a" * 64,
                               "tokens": ["11", "12"], "strike": "1205", "won": 1}, "a market as a row: %r" % (row,))
    ok([class_of(dict(good, **x), "TSLA", "close above", (d1,))[1] for x in (
        {"endDate": g.iso(d2 + 72000)}, {"endDate": g.iso(d1 + 75600)}, {"conditionId": "0x1"}, {"clobTokenIds": '["11","11"]'},
        {"outcomes": '["Up","Down"]'}, {"closed": False}, {"outcomePrices": '["0.5","0.5"]'}, {"groupItemTitle": "$1,210"},
        {"question": ""})] == ["another date"] + ["shape"] * 4 + ["result"] * 2 + ["strike"] * 2, "the reasons a market is no row")

    # the reading: by exact comparison, against the float formula
    def clusters(*sums):
        return {i: [("s", 0, 0, 5000, 6000000, Fr(x, 100 * k), 0.5, "up or down")] * k for i, (x, k) in enumerate(sums)}

    def t_float(sums, less=0.0):
        T, S, N = sum(x for x, _k in sums) / 100, 0.0, sum(k for _x, k in sums)
        for x, k in sums:
            S += (x / 100 - T / N * k) ** 2
        return (T - less * N) / math.sqrt(S * len(sums) / (len(sums) - 1))

    win = [(60 + 9 * (i % 4), 4 + i % 3) for i in range(12)]
    lose = [(-60 - 9 * (i % 4), 4 + i % 3) for i in range(12)]
    even = [((-1) ** i * 50 + 14, 4) for i in range(12)]
    dull = [((-1) ** i * 50 + 6, 4) for i in range(12)]
    under, over = ([((-1) ** i * 500 + m, 4) for i in range(12)] for m in (384, 392))       # t 2.547 and 2.600, 2.593 asked
    r = {name: reading_of(clusters(*x)) for name, x in (("win", win), ("lose", lose), ("even", even), ("dull", dull), ("few", win[:11]),
                                                        ("under", under), ("over", over))}
    ok([(r[x]["reading"], r[x]["decision"]) for x in ("win", "lose", "even", "dull", "few")] == [
        ("EARN", DECISIONS["EARN"]), ("NO EARN", DECISIONS["NO EARN"]), ("UNDECIDABLE", DECISIONS["PAPER"]),
        ("UNDECIDABLE", DECISIONS["UNDECIDABLE"]), ("UNDECIDABLE", DECISIONS["PAPER"])] and r["few"]["crit"] is None and
       reading_of({1: []})["reading"] == "UNDECIDABLE" and [r[x]["reading"] for x in ("under", "over")] == ["UNDECIDABLE", "EARN"],
       "the readings and their decisions")
    ok(all(abs(float(r[x]["t"]) - t_float(v)) < 1e-5 and abs(float(r[x]["t_cent"]) - t_float(v, 0.01)) < 1e-5
           for x, v in (("win", win), ("lose", lose), ("even", even), ("dull", dull))), "the t of the dates as clusters")

    # the modes themselves, each under its own hooks' policy, over a world of two dates: Gamma's pages, Binance's months and
    # the archive's hours of files made here
    price = {d: 50.0 for d in SESSIONS[8:20]}
    price.update({d1: 50.5, d2: 50.0})         # up a hundredth on the first date, down as much on the second
    month = lambda stock: {first(d) + k: p * (4 if stock == "NVDA" else 1) for d, p in price.items() for k in range(-3, 390)}
    up1, up2, st1, st2 = (_market(d1, "tsla-1", "1", ["101", "102"], "up or down", ["1", "0"]),
                          _market(d2, "tsla-2", "2", ["201", "202"], "up or down", ["1", "0"]),
                          _market(d1, "nvda-1", "3", ["301", "302"], "close above", ["1", "0"], groupItemTitle="$190",
                                  question="close above $190 on"),
                          _market(d1, "pltr-1", "4", ["401", "402"], "close above", ["0", "1"], groupItemTitle="$20",
                                  question="close above $20 on"))
    listed = {"10375": [{"markets": [up1]}, {"markets": [up2]}], "10953": [{"markets": [st1]}], "10501": [{"markets": []}] * PAGE + [{"markets": [st2]}]}
    at = lambda d, h, m, s=0.0: int((d + h * 3600 + m * 60 + s) * 1000)
    tape = [(at(d, 14, 20), 300, "0x" + c * 64, tok, "SELL", a, z, 0.01, a) for d, c, tok, a, z in (
        (d1, "1", "101", 0.60, 100), (d1, "1", "102", 0.45, 100), (d1, "3", "301", 0.90, 7), (d1, "3", "302", 0.45, 100),
        (d1, "4", "401", 0.50, 100), (d2, "2", "201", 0.45, 100), (d2, "2", "202", 0.96, 100))]
    tape += [(at(d2, h, m, s), 300, "0x" + "2" * 64, "202", "SELL", a, z, 0.01, best) for h, m, s, a, z, best in (
        (14, 50, 30, 0.70, 50, 0.70),       # fifty shares, and then this side alone is recorded no more till 15:01
        (15, 5, 30, 0.70, 50, 0.70),        # fifty again, and four seconds later the archive breaks off
        (15, 20, 1, 0.70, 0, 0.96),         # and comes back to find them gone
        (16, 0, 30, 0.70, 3, 0.70),         # three shares
        (16, 10, 30, 0.70, 50, 0.70),       # fifty, gone two seconds
        (16, 11, 2, 0.70, 0, 0.80),         # after the minute's end
        (16, 11, 40, 0.80, 60, 0.80))]
    # beside them a change deep in each side's book every four seconds it is recorded in: the seconds after 14:00
    pulse = [(d1, "1", "101", 0.60, 0, 21600), (d1, "1", "102", 0.45, 0, 21600), (d1, "3", "301", 0.90, 0, 21600),
             (d1, "3", "302", 0.45, 0, 21600), (d1, "4", "401", 0.50, 0, 21600), (d2, "2", "201", 0.45, 0, 3938),
             (d2, "2", "201", 0.45, 4800, 21600), (d2, "2", "202", 0.96, 0, 3030), (d2, "2", "202", 0.96, 3660, 3930),
             (d2, "2", "202", 0.96, 4801, 7230), (d2, "2", "202", 0.70, 7230, 7862), (d2, "2", "202", 0.80, 7862, 21600)]

    def beats(d, h):
        lo = (h - 14) * 3600
        return [(at(d, 14, 0, max(a, lo) + 2), at(d, 14, 0, min(b, lo + 3600)), "0x" + c * 64, tok, ask)
                for day, c, tok, ask, a, b in pulse if day == d and max(a, lo) + 2 < min(b, lo + 3600)]

    asked = []

    def fake_grab(url, dest, **_kw):
        asked.append(url)
        host, name = urllib.parse.urlsplit(url).hostname, url.rsplit("/", 1)[1]
        if host == BINANCE:
            stock = name.split("USDT")[0]
            if stock not in ("TSLA", "NVDA"):
                return None
            _zip(dest, {m: p for m, p in month(stock).items() if time.strftime("%m", time.gmtime(m * 60)) == name[-6:-4]})
        else:
            d, h = [(d, h) for d in (d1, d2) for h in HOURS if hour_name(d, h) in name][0]
            _hour(con, dest, [x for x in tape if (d + h * 3600) * 1000 <= x[0] < (d + h * 3600 + 3600) * 1000], beats(d, h))
        return os.path.getsize(dest), g.sha256_file(dest)

    class World:
        retries = {}

        def get(self, url):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
            a = int(q["offset"])
            return json.dumps(listed.get(q["series_id"], [])[a:a + int(q["limit"])]).encode("ascii")

    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate", "git",
             "floor_check", "DAYS")
    held_g, st, days = {name: getattr(g, name) for name in names}, {}, (d1, d2)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40, "floor_check": lambda: None,
            "DAYS": days}
    by_hand = [["nvda-1", 0, at(d1, 14, 31) // 1000, 9000, 7000000], ["tsla-1", 0, at(d1, 14, 31) // 1000, 6000, 100000000],
               ["tsla-2", 1, at(d2, 16, 12) // 1000, 8000, 60000000]]
    total = money(True, 9000) + money(True, 6000) + money(False, 8000)
    ours, done = {x: globals()[x] for x in ("SET", "REH", "EXPECTED", "CLOSES", "TMP", "grab")}, []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = World
        globals().update(SET=days, REH=days, EXPECTED=(4, 2482, 1885, 3, 2, k0.fr_text(total)), CLOSES=root + "/closes.jsonl.gz",
                         TMP=root + "/hour.parquet", grab=fake_grab)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", mode_census), ("recensus", mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(here["RUN"] + "/score.json", encoding="utf-8") as fh:
            doc = json.load(fh)
        ok([f[:5] for x in doc["by_date"].values() for f in x["list"]] == by_hand and doc["purchases"] == 3 and
           Fr(doc["a_share"]) == total / 3 and st["census"]["rows"] == 4, "the world's three purchases, by hand: %r" % (doc["by_date"],))
        broke = [(x["breaks"], x["unrecorded_s"]) for x in census(here["RUN"] + "/" + g.FRAME, None, here["RUN"] + "/" + g.CENSUS)[
            "per_day"].values()]
        ok(broke == [(0, 0), (1, 867)], "the world's one break, of 867 seconds: %r" % (broke,))
        ok([doc["variants"][name]["purchases"] for name, _t in VARIANTS] == [3, 3, 3, 3, 3, 3] and
           doc["variants"]["whether or not the ask stands"]["paid"] == "0.733" and doc["parts"]["Fridays"]["purchases"] +
           doc["parts"]["other days"]["purchases"] == 3 and doc["parts"]["up or down"]["purchases"] == 2, "the variants and the parts")
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            packed = json.load(fh)
        ok(packed["assets_n"] == 8 and all(g.sha256_file(os.path.join(g.RELEASE_DIR, x["asset"])) == x["sha256"] for x in packed["assets"])
           and len(read_gz(g.RELEASE_DIR + "/tz90b-states.jsonl.gz")) == 12 + st["census"]["states"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET), "the Release's eight assets, the hours joined into one file")
        before, kept = len(asked), g.sha256_file(here["RUN"] + "/" + g.CENSUS)
        os.remove(state_path(here["RUN"], d2, 16))
        mode_census()
        ok(asked[before:] == ["https://%s/pmxt/v2/polymarket_orderbook_%s.parquet" % (ARCHIVE, hour_name(d2, 16))] and
           st["census"]["sha256"] == kept and len([x for x in asked if BINANCE in x]) == 56, "a run cut short asks for what it lacks alone")
        up2["outcomePrices"] = '["0","1"]'
        g.RUN = root + "-again"
        shutil.rmtree(g.RUN)
        shutil.copytree(here["RUN"] + "/states", g.RUN + "/states")
        mode_frame()
        mode_census()
        ok(st["census"]["sha256"] == kept and st["frame"]["sha256"] != g.sha256_file(here["RUN"] + "/" + g.FRAME),
           "the census is the same whatever the results")
        globals().update(EXPECTED=(4, 2482, 1885, 3, 3, k0.fr_text(total)))
        ok("G-REHEARSAL 5 of 6" in says(mode_rehearse), "one figure off is BLOCKED")
        st.clear()
        ok("no pass of rehearse" in says(mode_frame), "no market of the set before the rehearsal")
    finally:
        k0.Net = OURS["Net"]
        globals().update(ours)
        for name, value in held_g.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"], "every mode under its own policy")
    g.load_state, kept = lambda: {}, g.load_state
    try:
        gate = [says(mode_score), says(mode_pack)]
    finally:
        g.load_state = kept
    ok(all("no G-REHEARSAL or DETERMINISM PASS" in x for x in gate), "no result is read before the passes")

    # the guards: hosts by mode, writes in the tree alone; the map in force
    asks = {GAMMA: ("rehearse", "frame", "census"), BINANCE: ("rehearse", "frame", "census"),
            ARCHIVE: ("rehearse", "frame", "census"), PYPI: ("library",)}
    modes = ("library", "rehearse", "frame", "census", "recensus", "score", "pack", "fingerprint", "selftest", "number")
    ok(all((g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None) == (m in allowed) == (
        g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None and k0.policy(g.K0_MODE[m], "urllib.Request", (
        "https://%s/x" % h,), WORK) is None) for h, allowed in asks.items() for m in modes) and
       g.policy("census", "urllib.Request", ("https://clob.polymarket.com/x",)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and
       g.policy("frame", "open", ("/var/lib/wx1-paper/x", "wb", 0)) and all(
           g.policy(m, "open", (os.devnull, "r", 0)) is None for m in modes), "requests and writes by mode")
    text = ("**Revision string:** `%s`\n" + t.ANCHOR + "\n" + "".join("| `%s` — x | `%s` |\n" % x for x in sorted(k0.ANCHORS.items())) +
            "**This revision's table holds 1 rows — 1 `frozen`, 0 `tracked`, 0 `reported`**\n| `a.py` | 1 | 2 | frozen | `" + "0" * 64 + "` |\n")
    ok([t.map_reading(text % x)[1] for x in ("2026-12-26-b", "2026-12-27-a", "2026-12-26-a")] == [True, True, False] and
       not t.map_reading((text % "2026-12-26-b").replace(t.ANCHOR, ""))[1], "the map in force: its revision and the words this TZ waits by")
    ok(len(EXPECTED) == len(FIGURES) == 6 and Fr(EXPECTED[-1]) > 0 and len(release_plan()) == 8 and all(
        x[0].startswith("tz90b-") and k0._under(x[1], WORK) for x in release_plan()), "the rehearsal's figures; the Release's assets")
    con.close()
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in ("-set.json", "-notes.md"):
        os.remove(root + name)
    out("SELFTEST PASS: %d checks" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": t.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "library": mode_library,
             "selftest": mode_selftest, "rehearse": mode_rehearse, "frame": mode_frame, "census": mode_census,
             "recensus": mode_recensus, "score": mode_score, "pack": mode_pack, "verify": k0.mode_verify,
             "reclaim": lambda *x: k0.mode_reclaim(list(x))}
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
