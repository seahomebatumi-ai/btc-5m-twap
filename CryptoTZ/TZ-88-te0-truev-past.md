# TZ-88 — TE0's gate: in Kalshi's daily market of Truflation's electric-vehicle index, does buying what the metals' public prices say is too cheap earn, held to settlement? — the rule, seventy dates whose quotes no one has read, one look and its decisions fixed before any of them is read — no money, no key, no order

**Canonical filename:** `TZ-88-te0-truev-past.md`. The committed file takes this name and no other.

**Written 2026-12-24, and run at any hour once it is uploaded:** every date it reads is past, so its answer comes the hour it
runs.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of quotes no one has read.

**Required System Map revision:** `2026-12-25-a`, **or any later one** that still says `TE0's gate waits for TZ-88`. That
revision counts TZ-87's instrument among its rows, so **pull request #86 is merged before this run**: §0.0 reads whether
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
144, 150, 167, 174, 228, 254, 255, 268, 270, 290 — its parts (3) and (4) — 293 — its part (5) — 295, 300 and 301; §9, the
row O21.

**Host gate:** §0.3 — the capture host, for its interpreter, its forensic store and `gh`. No unit of it is read or
touched, and the Kalshi host is not reached.

**Written authorization (contract §10).** `api.elections.kalshi.com` and `data.binance.vision`, anonymously, by the
instrument's three modes that §5 names; `git` and `gh` for the branch, its pull request and the Release, and GitHub's public
pages for the Release's proof. No other host is asked for anything.

**Money: none. Time:** about half an hour of wall clock. **No step is the Boss's** between his `EXECUTE` and the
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
if len(rev) != 1 or rev[0] < "2026-12-25-a" or "TE0's gate waits for TZ-88" not in text:
    why.append("MAP")
if not os.path.exists(R + "/research/tz87-ng0-natgas-follow.py"):
    why.append("MERGE")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; pull request 86 merged %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, "
      "157499106 needed; %s" % (not why, " ".join(why), rev, "MERGE" not in why, free, mem, time.strftime(
          "%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub не та версия SYSTEM-MAP.md: загрузите в корень
файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-88.»; `MERGE` — «Сначала слейте на
GitHub pull request №86, потом снова отправьте EXECUTE TZ-88.»; `ROOM` — «На сервере сейчас мало места или памяти:
отправьте EXECUTE TZ-88 через час.» Then:

```
mkdir /root/tz88-work /root/tz88-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz88-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz88-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz88-te0-truev.py": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0",
        "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-88-te0-truev-past.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz88-te0-truev.py")
found = {"research/tz88-te0-truev.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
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
| `research/tz88-te0-truev.py`, Appendix A | 1,259 | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Three lines, or BLOCKED; the last two files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz88-work/stage/research/tz88-te0-truev.py`, and **`I`** the same of `/root/tz88-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz88-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: `SELFTEST PASS: 67 of 67
checks`, `SELFTEST PASS: 45 of 45 checks`, `SELFTEST PASS: 32 checks of TZ-88's own` and `exit 0`, or BLOCKED. No
request leaves the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 against **the map in force** in
`/root/btc-5m-twap`: one revision string, `2026-12-25-a` or later; the words this TZ waits by; the six anchors, `A2`, `A4`,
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
echo "$S" | tee /root/tz88-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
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
bound. The run writes under `90,000,000` bytes, the worktree's `33,000,000` among them (§6).

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-88*' 'refs/tags/tz-88*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's, or TZ-78's instrument's where its name stands before them.

### 1.1 What stands behind it

**Kalshi lists a market each trading day on an index that is a formula over public prices.** Truflation's electric-vehicle
index is the metals in an average electric car, kilograms times price: copper about six tenths of its value, nickel two,
palladium, cobalt, lithium and platinum the rest, the kilograms fixed for a year, the prices the day's [its methodology,
version 2.0 of 2026-02-05]. `KXTRUEV` asks whether the day's value ends above each of fifteen strikes ten points apart. It
opens in the small hours of the day, when even the day before's value is not out — that comes about 14:00 UTC — and
closes at midnight in New York, most days; the day's own value comes some nine hours later.

**Found on 2026-12-24** (map §7 item 301), by asking why Kalshi's takers earn `11.3` cents a contract there, t `4.6`, where
in most markets they pay (map §7 item 295). **Copper's, platinum's and palladium's prices at 17:00 in New York, the close of
the metals' session, tell `85%` of the index's daily moves** and leave about `0.3%` of its level — three points, where the
strikes stand ten apart. **And the market's quotes follow them late:** bought a whole hour after the minute that shows an
edge, the rule below keeps `0.72` of its `1.27` USD a date. **This is no race.**

**Explored, in sample, on the seventy-five even dates:** the rule of §1.2 makes `554` purchases, `7.4` a date at a mean ask of
`0.57`, and wins `421` of them: `+96.66` USD at one contract each; by dates `+17.6` cents a contract, t `10.39`, `58` of `62`
units above zero, the worst date `−0.35` USD; since November `+18.6` cents, t `4.58`, `15` of `18`. It hangs on none of its
figures: the edge asked for from three cents to sixteen, either deviation a quarter smaller or a third larger, copper alone,
asks from twenty cents or under eighty — each moved by itself leaves t at `7.8` or more.

**What was read, and what was not.** On 2026-12-24 the Architect read the documents of all `154` events the venue lists for
their strikes, results, values and volumes, and set the values of every date, odd and even, beside the metals to find the
formula. **No quote and no trade of an odd date was asked for by any session, and none was set beside this forecast or beside
its market's result.** *One trace of them is known: KM1 rests its bids of a tenth of a contract in this market among some two
thousand others, and its own records, read in sums alone, hold its bids and fills there.* The formula is the same from the even
dates alone: weights `0.63`, `0.01` and `0.09`, 17:00 in New York among the best hours, `0.36%` a day left out.

### 1.2 The rule (`forecast`, `edges`, `purchase`)

**The forecast, at each whole minute `u` after a market's opening and before its close,** from what is public by then alone.
Its base is the latest value, among the three events before the date, that was settled at least `60` s before `u`. The
logarithm of the index expected is the base's, plus `0.65` times the change in copper's logarithm, `0.05` in platinum's and
`0.05` in palladium's, from the base's own reading — 17:00 in New York on its date, `21:00` UTC to October and `22:00` from
2026-11-01 — to `u`, or to the date's own reading once that has passed. A price is the close of the one-minute candle of
Binance's perpetuals `COPPERUSDT`, `XPTUSDT` and `XPDUSDT` that ended by then. Its deviation is the root of `n · 0.0033² +
0.0115² · h / 23`: `n` the events from the base to the date, `h` the hours left to the reading, none after it. **The chance that
the index ends above a strike** is Student's t with five degrees of freedom at the distance between the two logarithms, in
deviations.

**The purchase.** At each minute the quote standing is read: the ask of yes, and of no — one less the bid of yes. A side holds
the edge where its ask lies in `[0.05, 0.95]` and its chance is at least `0.08` above the ask and the taker's fee, `0.07 · a ·
(1 − a)`. **The first minute that holds it, where the minute before held it too, buys one contract of the side at that
minute's ask**, once a market and side, held to settlement. Its money is `1` where its side won, less its ask, less the fee.

**It counts money as a robot would hold it:** the ask displayed, a minute after the edge was first seen, bought whether or not
another trader took it — the lesson WX0's gate cost (map §7 item 290 (4)). **It is a model of a public number, never of where
a price will go:** past the minute it reads, copper is taken to move either way (CANON §1.2).

### 1.3 The set, and its two sources (`SET`, `build_frame`, `census`)

**`70` dates, in Appendix A's `CALENDAR` and `LEFT_OUT`:** the odd dates from 2026-04-17 to 2026-12-23 of the venue's `153` events
to that day, but the seven whose markets closed from 2026-11-12 to 2026-11-28, which TZ-56a's and TZ-62's frames read; the
first event, 2026-04-15, has none before it to start from. **From 2026-10-01 on there are `23`.** *(The venue listed none
from 2026-06-13 to 2026-07-22.)*

**Kalshi keeps a market settled before its cutoff, 2026-11-08 on the day this was written, on its `/historical/` pages alone,
a later one on the live ones.** `build_frame` reads the cutoff first, asks the half a date belongs to, and the other where the
first lists nothing. It keeps the fifteen markets of each date of the set, traded or not, and **the value and the settlement's
instant of every event a forecast may start from**. `census` then reads the metals — `data.binance.vision`, the publisher's own
archive, one file a metal and day — and each market's one-minute quotes from its opening to its close.

### 1.4 The units, the look and the reading (`reading_of`)

**A unit is a date with three purchases or more**, its purchases' mean money a contract, exact; the strikes of one day move
together, so a day is one unit however many it holds. **One look, over every unit the set holds:** TZ-78's `look_reading`, a
one-sided t of the units' means, at `1/400` an answer.

**EARN** — the t against `0` is at least the critical value of the units' number, `T_CRIT`: `3.038046745` at `30` units,
`2.920420192` at `58`, `2.900103111` at `70`. **NO EARN** — otherwise, where the t against one cent is at most its negative.
**UNDECIDABLE** — neither; and where fewer than `30` units have come, the test not made. **The false-reading probability**
is `1/400` an answer where the day means are independent and normal — assumed, not measured, as in GF0.

**Its power** [modelled, a noncentral t, the even dates' deviation from unit to unit, `13.3` cents]:

| units | a true mean of 4 cents | 5 cents | 6 cents | 8 cents | 10 cents |
|---|---|---|---|---|---|
| `40` | `0.16` | `0.29` | `0.46` | `0.79` | `0.96` |
| `58`, the even dates' share | `0.28` | `0.48` | `0.70` | `0.95` | above `0.99` |

### 1.5 The rehearsal

**Two dates read already, one from either half of the venue,** by this instrument from both sources, against `EXPECTED`: the
figures of the Architect's own program, which takes whole arrays of minutes at once where the instrument goes minute by
minute and shares no function with it.

| event | markets | candles | purchases | won | money, USD |
|---|---|---|---|---|---|
| `KXTRUEV-26SEP16`, the archive's | `15` | `6,568` | `5` | `2` | `87973/1000000` |
| `KXTRUEV-26DEC22`, the live pages' | `15` | `707` | `4` | `2` | `192301/500000` |

**All ten equal, or BLOCKED.** *The instrument's `rehearse` passed so on 2026-12-24, from the sources themselves.*

### 1.6 The decisions, fixed now

| `score`'s last line | what follows |
|---|---|
| **READING EARN …; THE LIVE UNIT'S TZ COMES NEXT** — the units from 2026-10-01 on mean more than one cent | the live unit's TZ is written at once: this rule on the series' new events, on the Kalshi host, its prices read live from the same three perpetuals; ten contracts a purchase at most and never more than the ask shows; **on KM1's subaccount, key, chat and money, some `49` USD, KM1 ended first**; its loss limit and its reading by dates fixed in that TZ before its first order |
| **READING EARN …; NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS** | no unit: what earned in spring and summer may be gone; the Architect decides whether a count of days to come is worth its time |
| **READING NO EARN …; THE ROUTE CLOSES** | no unit, and the market is not looked at again by a forecast from the metals |
| **READING UNDECIDABLE …; NO UNIT ON THIS READING** | no unit; nothing is built on a leaning |

**The first row moves one decision taken before:** KM1 was to end at TZ-85's verdict, about 2027-01-02, its money GF2's (map
§7 item 293 (5)). KM1's own `4,579` settled bets stand at `−1.09` USD (map §7 item 290 (3)); a rule that reads EARN here has the
better claim to that money, a week sooner, and GF2's is then the Boss's to give or what GF1 has earned. **No part of it is the
Executor's to act on:** he reports the line, and the Architect's verdict acts. **GF1 and GF2's gate are moved by none of
these.** The parts of the set and the variants `score` prints decide nothing.

### 1.7 What this gate cannot say

**How many contracts stand at the ask** a purchase meets: minute candles carry no size, and each purchase is counted at one
contract. *On the evening of 2026-12-24 the day's book held about `100` contracts at the best ask of the strikes in the band,
minute after minute; and on the even dates since November other traders took, at the rule's price or better and after its
instant, `77` contracts a purchase on average.* **How long the maker stays this slow** once more traders take from him: the
venue's volume there fell from some `40,000` contracts a day in summer to `1,500` in December. Each is a live unit's own fills
to show.

### 1.8 The outcomes of this run

| what is read | what follows |
|---|---|
| `ready=0` | nothing begins (§0.0) |
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable` or the bytes free, or after a line of either source's refusals | the block again after an hour, twice at most — `sleep 3600;` and the block unchanged, one background command: every mode goes on from its kept replies; then **BLOCKED** |
| `B-RUN END exit=1` after any other `ASSERT` | **BLOCKED**, the line quoted; no result is set beside a price |
| B-RUN's process ends without its `END` line, as at the harness's limit | the block again, unchanged, three times at most: it goes on from its kept replies |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz88-te0-truev.py`, new, byte for byte Appendix A, on branch `tz-88-te0-truev-past`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-88-te0-truev-past-report.md` — straight to `main`, in one commit. **The one path pushed to `main`,
   and the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-88-te0-inputs` at the instrument's commit**, published and not the latest, its seven assets — **the named exemption to
items 5 and 6:** they carry the set's quotes, values and results, because a reading's inputs leave the host with it (CANON hard
rule 16).

**Host paths it may write:** `/root/tz88-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under §3.2
and §9 alone:** `/root/tz88-work/` with its worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written**: the instrument's hooks refuse it. Named
   exemptions, shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No page of either source is asked by hand.**
5. **No result of the set is put beside a price before its files are on disk under the SHA-256 `state.json` records,
   the rehearsal and the rebuild have passed, and the instrument's commit is on `origin`** — `score` asserts all of it
   (`tz78.label_gate`). **No price, value or result of a single market of the set is printed** but in `score`'s own lines,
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
git -C /root/btc-5m-twap worktree add -b tz-88-te0-truev-past /root/tz88-work/wt origin/main
install -m 0644 /root/tz88-work/stage/research/tz88-te0-truev.py /root/tz88-work/wt/research/tz88-te0-truev.py
git -C /root/tz88-work/wt add research/tz88-te0-truev.py
(cd /root/tz88-work/wt && sha256sum research/tz88-te0-truev.py research/tz78-gf0-gas-follow.py research/tz56-k0-favourite.py)
git -C /root/tz88-work/wt commit -m "TZ-88: TE0's gate - the electric-vehicle index's daily market against its metals - research/tz88-te0-truev.py"
git -C /root/tz88-work/wt diff --numstat origin/main HEAD
git -C /root/tz88-work/wt push -u origin tz-88-te0-truev-past; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-88-te0-truev-past
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz88-work/wt && { gh pr create --base main --head tz-88-te0-truev-past --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`.**

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz88-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz88-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz88-te0-truev.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the rehearsal, the markets, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz88-work && { s=0; for m in rehearse frame census recensus score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz88-te0-truev.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 60 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`rehearse`** (G-REHEARSAL) — §1.5's ten figures.
- **`frame`** (G-FRAME) — the cutoff; the `70` dates' markets, counted by date and by the reason one is no row, and the values
  a forecast may start from; no price or result printed; at most three dates may list none.
- **`census`** (G-CENSUS) — the metals' files, then every market's quotes and each variant's purchases, free of results; every
  reply kept before it is used; a run ended early goes on from them.
- **`recensus`** (DETERMINISM; TZ-78's mode over this file's `build_frame` and `census`) — both files again from the kept replies
  alone, `2 of 2`.
- **`score`**, twice — `tz78.label_gate`, the dates' lines, the parts and the variants, which decide nothing, the look, the
  units since October and **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's seven assets, their bytes and SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz88-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-88-te0-truev-past | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-88-te0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-88 TE0, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-88-te0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz88-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 7 of 7 … G-DOWNLOAD PASS: 7 of 7 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-88*' 'refs/tags/tz-88*'` into `logs/35-refs.log`.

---

## 4. The gates

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's three lines; the three self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | `10 of 10` figures equal, the first event the archive's | `logs/33-run.log` |
| **G-FRAME** | markets listed for `67` of the `70` dates or more | the same |
| **G-CENSUS** | every market of the frame read: as many records as rows | the same |
| **DETERMINISM** | `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | §1.4's — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s lines `LOOK …`, `SINCE …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `7 of 7` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone: it loads TZ-78's committed instrument by its SHA-256, which loads TZ-56a's by its own,
gives both this TZ's tree, branch, tag and number, adds the metals' archive to the hosts its three modes may ask, and puts
its own frame, census and rehearsal in the places of theirs. The kept replies, the money, the arithmetic of the reading,
`mode_recensus`, `label_gate`, `verify`, `reclaim` and both audit hooks are the loaded files' own. **Three modes ask the two
sources:** `rehearse`, `frame` and `census`; no other may.

**Its self-test** runs TZ-56a's `67` checks and TZ-78's `45`, then `32` of its own: no name of TZ-78's left standing; the
`153` dates and the set; the chance against its tail by another way; a price by the second it is wanted at, holes and files of
other days among them; the forecast by hand, before and after a value is out and after the reading; the edge and the purchase
by hand, on either side and at the band's ends; **`160` drawn markets on which the purchases are the rule's as its words have
it, a minute at a time by a program of its own, and stand when every later quote, price and value is changed**; a venue of two
halves with every reason a market is no row; the census's sums, its variants' own weights and its second bytes; a slow venue, a
file cut short and a map that cannot serve refused; the critical t of every number of units; the reading and its decisions on
drawn units; the pace; the order of the passes; and every pass of B-RUN under its own hooks' policy, a rehearsal one figure off
or of the wrong halves refused. **Each of `59` defects put back one at a time fails it.**

**Two programs agree on everything read before.** On all seventy-five even dates — `1,125` markets, `201,931` minutes with a
quote on both sides — this instrument's functions and the Architect's own program find the same `554` purchases, each at the
same minute and ask. **Nothing later than its minute enters a purchase** (CANON, the causality rule), by perturbation on those
`554`: every quote, price and value after a purchase's minute changed — `114,611` quotes and `1,684,842` prices — and each stood,
`554` of `554`; the one quote standing at its minute put out of reach, and each was gone or moved, `554` of `554`.

**Its rehearsal passed from the sources themselves** on 2026-12-24, on the two read dates of §1.5, from the Architect's session:
`10 of 10`. *It is the only mode run there against them: the set's quotes are asked for by this run and by no one before it.*

**Every block of §0 to §9, verbatim from this file, ran on a double of the capture host**, booted under its own systemd: its
`main` as the Boss's steps leave it — pull request #86 merged, this file and the map's revision `2026-12-25-a` uploaded; both
sources stood in over TLS at their own names, the rehearsal's dates as they were read and **every other date a world made from a
seed** — metals that wander, an index that is their basket and a little more, a maker about it — so that no unread quote was in
it; GitHub's API, its downloads and `gh` stood in. **The whole run, at the instrument's own pace:** `1,050` markets, the
census's `1,473` requests in `326` s, B-RUN from its first line to its last in six and a half minutes; every gate of §4 PASS;
the reading there EARN, `+6.9` cents, the made maker's six hours of lateness, which says nothing of the set; `RECLAIM PASS`,
`tz88-work exit=1`. **And each refusal and other answer:** `ready=0` for the map and the merge; the work tree there already; a
second file of the number, closed by §9 with `I0`; the census killed and run again, its file the same bytes; one request in ten
refused, `164` of them waited out; `score` before its passes and with the commit not on `origin`; four dates that list nothing —
BLOCKED; a maker who keeps pace with the metals — five units, UNDECIDABLE; one late to September and in pace from October — an
EARN that opens nothing; an index that goes against the metals on every second date — UNDECIDABLE over `67` units. *NO EARN was
met by the self-test's drawn units alone.* **At the upper bound** — a candle on both sides at every minute of every market,
`1,543,650` of them — every mode's peak stayed under `51,000,000` bytes.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `selftest`, `fingerprint`, `number` | 0 | under 1 min: the self-test's drawn markets are `10` s of compute on the double |
| `rehearse` | `63`: the cutoff, `8` listings, `24` files of the metals and `30` markets' quotes | under 1 min |
| `frame` | `142`, and one more for each date the half asked first does not list | under 2 min |
| `census` | `1,473`: `423` files of the metals and `1,050` markets' quotes | 6 to 10 min, the venue's allowance of `200` tokens a second the measure: a page here costs `50`, so `0.27` s apart; the metals' files `0.1`; its own fail-fast projects from the first ten dates and BLOCKS above `7,200` s |
| `recensus`, `score` ×2, `pack` ×2 | 0 | under 3 min in all |
| `verify` | 2 API, 7 downloads | under 2 min; the assets under `60,000,000` bytes |

No check reaches `3,600` s of compute: at the upper bound, a candle on both sides at every minute of every market —
`1,543,650` of them — `census` computes for `40` s on the double and `recensus` for `21`.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; three lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `67 of 67`, `45 of 45` and `32` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision …; anchors 6 of 6, 4 re-derived; … rows, frozen N of N equal`, the revision `2026-12-25-a` or later | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's three hashes; one file on the branch, its line count and `0`; the pull request opened | yes |
| V6 | B-RUN | every gate of §4's from G-REHEARSAL to DETERMINISM PASS, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s dates | `70` lines, in date order, each with its purchases and whether it is a unit | read |
| V8 | §3.4 | `upload exit=0`; `7 of 7` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `150,000,000`; `refused by the hooks 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz88-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.6;
the purchases, their money a contract, by day and in all, and the same since October; his next action. In `## 2.
Measurements`: the rehearsal's lines, the frame's and the census's, and `score`'s every line, whole, the barred under
their own heading. In `## 4. Gate`: §4's table filled from the logs, and **§1.8's row the run took**. Every figure is
quoted from a line the instrument printed (map §7 item 82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-88-te0-truev-past-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz88-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz88-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz88-te0-truev.py reclaim /root/tz88-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz88-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz88-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz88-work/wt && rm -rf /root/tz88-work && test -e /root/tz88-work; echo "tz88-work exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz88-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-24 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-88-te0-truev-past.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; `research/tz87-ng0-natgas-follow.py`, its presence alone, by §0.0; the files of the map's table, `121` rows on revision `2026-12-25-a`, read by `fingerprint`; `research/tz78-gf0-gas-follow.py` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes, and `research/tz74-pm0-maker.py`, read by TZ-78's self-test; `research/tz88-te0-truev.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's twelve modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `run/`, `recensus/`, `rehearsal/`, `release/` and the state's files; the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`. **By content class:** quotes, values and results enter `run/`, `recensus/`, `rehearsal/` and `release/` — items 5 and 6, the Release their named exemption; `frame` prints counts by date and reason, `census` counts by date, `rehearse` the figures of two dates read already, `score` sums over a date or the set |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** the revision's least value, the anchors and the count sentence's form — map §0; `31612203008` and `e3975b5d…` — map §6; `67`, `45` and the two floors — TZ-78's report and its instrument; `200` tokens a second and `50` a page — map §6; `11.3` cents and t `4.6` — map §7 item 295; `4,579` and `−1.09` USD — map §7 item 290. **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendix as §0.1's own script extracts it; `EXPECTED`'s ten figures — the Architect's own program over his own copy of both sources, no function of the instrument's in it; `T_CRIT`'s `41` values — TZ-87's table, set against `scipy`'s to the ninth decimal; the powers — `scipy`'s noncentral t. **The appendix's own:** `32` and `59`, seven assets. **No expectation depends on a quantity this TZ measures:** the set's markets, purchases and money are read, none expected; `67` dates and `7,200` s are bounds |
| **C3** | shape of every diff | `research/tz88-te0-truev.py` and the report — new, each absent at `9c7d46c` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, its compute taken at the upper bound: `70` dates of `15` markets, a candle on both sides at every minute — `1,543,650`. `census`: `1,473` requests, `1,050` of them at `0.27` s, `423` at `0.1`: some six minutes; the computing alone, on the double, `40` s for `census`, `21` for `recensus`, under one each for `score` and `pack`. The largest peak `50,581,504` bytes, `census`'s, against the floor's `157,499,106`; `47,778,740` bytes on disk on the double, whose made files of the metals are `22,000` bytes where the archive's own are about `45,000`: under `70,000,000` against the `90,000,000` §0.4 allows. The self-test runs its fixed worlds; `fingerprint` the table's files and the map. The one fail-fast bound, the census's `7,200` s, is twelve times the expected ten minutes, projected from the first ten dates. Nothing reaches `3,600` s of compute; the wall clock is the venue's pace |
| **C5** | every count | Re-derived by a script over the assembled file: `12` blocks; three staged files; eight steps in B-RUN, six modes; seven assets; `153` dates in `CALENDAR`, `70` in the set, `23` from 2026-10-01, eight left out; `41` critical values; §0.3's six conditions; §1.4's table of two rows; §1.5's ten figures; §1.6's four rows, §1.8's six, §4's seven, §7's ten; `32` checks and `59` defects; `63`, `142` and `1,473` requests. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` and §5's peaks — each mode's own process; `MemAvailable` and free space — the capture host; a unit — every purchase of the rule on one date, over all its markets and sides; the look — every unit of the set; `SINCE …` — the units dated from 2026-10-01; the barred parts — the dates or the purchases each names, under the rule; the barred variants — all `70` dates, under the term each names; a variant's `money`, `paid`, `chance` and `worst` — every purchase or date, a unit or not; §1.1's figures — the `75` even dates, and the `153` published values it names |
| **C7** | every signature and every behaviour | **Read at `9c7d46c`, `research/tz78-gf0-gas-follow.py`:** `def quote_index(candles)` (418), which drops a candle with `b is not None and a is not None` unmet; `def ask_of(q, side)` (430), `return q[2] if side == "yes" else 1 - q[1]`; `def money(side, label, a)` (465), `(1 if side == label else 0) - a - FEE * a * (1 - a)`; `def look_reading(means, t_crit, delta=DELTA)` (588), `"EARN" if earn else "NO EARN" if no_earn else "UNDECIDABLE"`; `def unit_means(by_day, days)` (653), `len(by_day[d]) >= MIN_FILLS`, which this file sets to `3`; `def clock_gate()` (825), `now >= NOT_BEFORE`, set to 15:00 UTC on 2026-12-24; `def mode_recensus()` (880), which calls `build_frame(DAYS, LIST_MIN, LIST_MAX, …)` and `census(fb, …, cb)` by their names in that file, where this one puts its own, and `assert ok == 2`; `def label_gate(st)` (900), `assert remote == [head] and mine == committed`. **`research/tz56-k0-favourite.py`:** `class Net` (488), one request at a time, `TRIES` `20`, its gap read from `GAP_S[host]`, `assert host in VENUE_HOSTS`, a refusal waited out by the venue's own hint (`retry_wait`, 535); `class Source` (609), which replays a kept reply only to the very request it answered; `def write_once(path, data)` (296), a second run's bytes the first's; `def mode_number()` (1324), `def mode_scratch(own)` (1383), `def mode_verify()` (1687), `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `dates_of` (134), `read_at` (151), `before` (156), `Paced` (165), `listed` (179), `quotes_of` (199), `closes_of` (222), `Metals` (237), `student5` (263), `minutes_of` (269), `forecast` (274), `edges` (293), `purchase` (314), `class_of` (330), `value_of` (346), `build_frame` (355), `census` (400), `settle` (460), `books` (496), `reading_of` (509), `parts_of` (543), `score_doc` (554), `map_reading` (577), `walk` (615), `mode_rehearse` (642), `mode_frame` (664), `mode_census` (684), `mode_score` (704), `mode_pack` (736) |
| **C8** | every cross-reference | Every map item the header names read, its disposition column included, on revision `2026-12-24-d`, and 293, 295, 300 and 301 on `2026-12-25-a`; each §6 row by its name; §0, §3's rows, §5's row and §9's O21; contract §1, §2, §4, §5, §8 to §10; CANON §1.2 and hard rules 2, 5, 11, 13, 15, 16 and 17, PART II, PART III and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 290 (4) — the gate counts the asks displayed at the rule's own instants: §1.2; item 255 — days as units: §1.4; item 295's lesson as item 300 (4) has it — the rule's figures moved one at a time and the most recent season read apart: §1.1, §1.4; item 293 (5) — the decision this one moves is named: §1.6; item 270 — `reclaim`'s log beside the tree: §9; item 254 — no block waits in the foreground: §1.8 and §3.3; item 124 — every paste appends under a `date -u` line. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` and `shellcheck` over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5), the two sources, GitHub's API, its downloads and `gh` stood in; none recorded unrun |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** the set's own quotes, which no session may read before this file is on `main` — the rehearsal on both halves of
the venue, and the dates that may list nothing; **(2)** the archive's cutoff on the day of the run — `build_frame` reads it,
and asks the other half where one lists nothing; **(3)** the metals' archive from the capture host — `rehearse`'s first
`24` files; **(4)** the merge of pull request #86 and the map in force — §0.0's `MERGE` and `MAP`, and `fingerprint`; **(5)** the
host's room and memory — §0.0 and §0.3; **(6)** GitHub's own API, which refuses this session — §4's last row; **(7)** whether the
classifier lets the Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz88-te0-truev.py`, the instrument, byte for byte

```python file=research/tz88-te0-truev.py
#!/usr/bin/env python3
"""TZ-88 - TE0's gate: in Kalshi's daily market of Truflation's electric-vehicle index, KXTRUEV, does buying the side
whose displayed ask stands eight cents or more under the chance that three metals' public prices give it, held to
settlement, earn after the taker's fee, by days? One look over seventy dates of 2026-04-17 to 2026-12-23 whose quotes no
one had read when this file was committed. The index is a basket of metals, copper most of it, read at the close of New
York's session; its last published value moved by copper's, platinum's and palladium's prices since says where today's will
stand. The band's arithmetic, the fee, the reading and the kept replies are GF0's, whose committed instrument,
research/tz78-gf0-gas-follow.py, is loaded by its SHA-256 and executed as it stands; this file adds the market and its
dates, the metals' prices, the forecast, the rule and the terms of the reading.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-88
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-78's, then this file's own; no request
    rehearse        two dates read already, one of the archive and one of the live pages, against the figures of the
                    Architect's own program (G-REHEARSAL)
    frame census    the set's markets and every value published before them; then the metals' minutes, each market's
                    quotes and its purchases, every reply kept (G-FRAME, G-CENSUS)
    recensus        both again from the kept replies alone, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: api.elections.kalshi.com and data.binance.vision, anonymously, in rehearse, frame and census; GitHub's in verify;
git against origin. It writes under /root/tz88-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every
assert of the mode held. Exit 1: one failed, and its message names it.

Written for CryptoTZ/TZ-88-te0-truev-past.md; the TZ is the specification.
"""

import array
import base64
import calendar
import collections
import contextlib
import hashlib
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
import urllib.parse
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz88: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz88-te0-truev.py"
GF0 = ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c")
WORK = "/root/tz88-work"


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

ANCHOR = "TE0's gate waits for TZ-88"      # the words of the map in force that say this TZ has not run
SERIES = "KXTRUEV"
# every event the venue lists to 2026-12-23, by the date it is named for
CALENDAR = ("APR 15 16 17 18 19 20 21 22 23 24 27 28 29 30 MAY 1 4 6 7 8 11 12 13 14 15 18 19 20 21 22 25 26 27 28 29 "
            "JUN 1 2 3 4 5 8 9 10 11 12 JUL 23 27 28 29 30 31 AUG 3 4 5 6 7 10 11 12 13 14 17 18 19 20 21 24 25 26 27 28 31 "
            "SEP 1 2 3 4 7 8 9 10 11 14 15 16 17 18 21 22 23 24 25 28 29 30 OCT 1 2 5 6 7 8 9 12 13 14 15 16 19 20 21 22 23 26 "
            "27 28 29 30 NOV 2 3 4 5 6 9 10 11 12 13 16 17 18 19 20 23 24 25 26 27 30 DEC 1 2 3 4 7 8 9 10 11 14 15 16 17 18 21 "
            "22 23")
# the set is its odd dates, but the first event, which none precedes, and those whose markets closed from 2026-11-12 to
# 2026-11-28, which TZ-56a's and TZ-62's frames read; the even dates were read to find the rule
LEFT_OUT = "APR 15 NOV 11 13 17 19 23 25 27"
AUTUMN = 1790812800          # 2026-10-01 00:00:00 UTC: the units a live unit's opening hangs on begin here
NOVEMBER = 1793491200        # 2026-11-01 00:00:00 UTC: New York leaves summer time
METALS = "data.binance.vision"
SYMBOLS = ("COPPERUSDT", "XPTUSDT", "XPDUSDT")      # copper, platinum and palladium, Binance's perpetuals
WEIGHTS = (0.65, 0.05, 0.05)       # the index's move for a move of one in each: the even dates' own, rounded to 0.05
READ_H = (21, 22)            # the hour, UTC, the index's prices are read at: 17:00 in New York, summer and winter
SD_DAY = 0.0033              # the forecast's deviation, a share of the index: what the three metals leave out, a trading day,
SD_COPPER, COPPER_S = 0.0115, 82800          # and copper's own in the 23 hours before the reading, by the root of time
PUBLIC_S = 60                # seconds after a value's settlement from which it is used
BASES = 3                    # events back a published value is looked for at most
EDGE, LOW, HIGH = 0.08, 0.05, 0.95           # the ask under its chance, after the fee; and the band of asks bought
VARIANTS = (("the rule", {}),                          # over the same dates; the others decide nothing
            ("an edge of 0.05", {"edge": 0.05}),
            ("an edge of 0.12", {"edge": 0.12}),
            ("asks under 0.80", {"high": 0.799}),
            ("ten minutes late", {"late": 10}),
            ("copper alone", {"weights": (0.70, 0.0, 0.0)}))
MIN_BUYS = 3                 # purchases a date holds at least to be a unit
MIN_UNITS = 30               # units: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/400 for 30 to 70 units, their degrees of freedom one less: TZ-87's table, whose tails are at
# most 1/400
T_CRIT = dict(enumerate((
    "3.038046745 3.029798224 3.022117835 3.014948889 3.008241991 3.001953902 2.996046612 2.990486573 2.985244060 "
    "2.980292647 2.975608758 2.971171295 2.966961321 2.962961788 2.959157311 2.955533967 2.952079128 2.948781311 "
    "2.945630054 2.942615804 2.939729819 2.936964086 2.934311245 2.931764525 2.929317685 2.926964965 2.924701037 "
    "2.922520971 2.920420192 2.918394454 2.916439808 2.914552576 2.912729331 2.910966875 2.909262217 2.907612561 "
    "2.906015287 2.904467941 2.902968218 2.901513953 2.900103111"
).split(), 30))
SPAN_S = 279960              # seconds of one-minute candles a request spans at most: 4,666, under the venue's 5,000
PROJECT_DAYS = 10
CENSUS_MAX_S = 7200          # census's fail-fast: its time projected after its first ten dates
EMPTY_MAX = 3                # dates that may list no market
# two dates read already (map section 5): one of the archive, one of the live pages
REHEARSED = "SEP 16 DEC 22"
# their figures by the Architect's own program, none of this file's functions in it (TZ-88 section 1.5)
FIGURES = ("markets", "candles", "purchases", "won", "money")
EXPECTED = {"KXTRUEV-26SEP16": (15, 6568, 5, 2, "87973/1000000"),
            "KXTRUEV-26DEC22": (15, 707, 4, 2, "192301/500000")}
DECISIONS = {"EARN": "THE LIVE UNIT'S TZ COMES NEXT", "LATE": "NO UNIT: SINCE OCTOBER ITS UNITS MEAN ONE CENT OR LESS",
             "NO EARN": "THE ROUTE CLOSES", "UNDECIDABLE": "NO UNIT ON THIS READING"}


def dates_of(text):
    """The dates' midnights, UTC, in order, of a calendar's text. Pure."""
    got, month = [], None
    for w in text.split():
        if w in g.MONTHS:
            month = g.MONTHS.index(w) + 1
        else:
            got.append(calendar.timegm((2026, month, int(w), 0, 0, 0)))
    return got


ORDER = dates_of(CALENDAR)
EVENTS = {d: "%s-%s" % (SERIES, g.day_tag(d)) for d in ORDER}
SET = tuple(d for d in ORDER if time.gmtime(d).tm_mday % 2 and d not in dates_of(LEFT_OUT))
REH = tuple(dates_of(REHEARSED))


def read_at(d):
    """The second the index of date `d` reads its prices at: 17:00 in New York. Pure."""
    return d + READ_H[d >= NOVEMBER] * 3600


def before(d):
    """The BASES events before date `d`, the latest first. Pure."""
    i = ORDER.index(d)
    return ORDER[max(0, i - BASES):i][::-1]


# ---- the two sources, and the pace of the requests (TZ-88 section 1.3) -------------------------------------------------


class Paced(k0.Net):
    """TZ-56a's requests at the pace their cost allows: Kalshi refills an address by 200 tokens a second and a page here
    costs 50. A file of the metals' archive is kept as the text of its base64, since a kept reply is text."""

    def get(self, url):
        k0.GAP_S.update({"api.elections.kalshi.com": 0.27, METALS: 0.1})
        body = super().get(url)
        return base64.b64encode(body) if urllib.parse.urlsplit(url).hostname == METALS else body


def page_url(path, **q):
    return g.KALSHI + path + "?" + urllib.parse.urlencode([(k, v) for k, v in q.items() if v is not None])


def listed(event, old, src):
    """An event's markets: from the archive where `old`, from the live pages where not, and where the one asked first
    lists none, from the other. Returns ([market], whether the archive holds them, requests)."""
    asked = 0
    for half in (old, not old):
        doc = src.json(page_url("/historical/markets" if half else "/markets", event_ticker=event, limit=1000))
        asked += 1
        ms = doc.get("markets")
        assert isinstance(ms, list) and not (ms and doc.get("cursor")), "a listing of %s without its markets, or cut" % event
        if ms:
            return ms, half, asked
    return [], old, asked


def close_text(side):
    """A minute's closing quote as the venue writes it: `close_dollars` on the live pages, `close` in the archive. Pure."""
    v = (side or {}).get("close_dollars", (side or {}).get("close"))
    return None if v is None else g.dec_text(v)


def quotes_of(row, src):
    """A market's quotes from its opening to its close: ([(the minute's end, yes bid, yes ask)], requests). A candle two
    spans share must agree."""
    path = ("/historical/markets/%s/candlesticks" % row["ticker"] if row["old"] else
            "/series/%s/markets/%s/candlesticks" % (SERIES, row["ticker"]))
    got, a, until, asked = {}, row["open_us"] // US, -(-row["close_us"] // US), 0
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
    return g.quote_index((e, v[0], v[1]) for e, v in got.items()), asked


def metal_url(symbol, d):
    return "https://%s/data/futures/um/daily/klines/%s/1m/%s-1m-%s.zip" % (METALS, symbol, symbol, g.iso(d)[:10])


def closes_of(raw, d):
    """A day's file of one-minute candles: the closing price of each of its 1,440 minutes, NaN where it holds none. Pure."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        text = z.read(z.namelist()[0]).decode("ascii")
    got = array.array("d", [math.nan]) * 1440
    for line in text.split("\n"):
        f = line.split(",")
        if f[0].isdigit():
            i, rest = divmod(int(f[0]) - d * 1000, 60000)
            assert 0 <= i < 1440 and not rest and float(f[4]) > 0, "a candle of another day, or no price: %s" % line[:60]
            got[i] = float(f[4])
    return got


class Metals:
    """The three metals' minutes, by day; a price is asked for by the second it is wanted at."""

    def __init__(self):
        self.closes = {}

    def read(self, days, src):
        for d in sorted(days):
            for s in SYMBOLS:
                self.closes[s, d] = closes_of(base64.b64decode(src.get(metal_url(s, d))), d)
        return len(days) * len(SYMBOLS)

    def price(self, symbol, u):
        """The last price at or before second `u`: the close of the minute that ended then, or of the last of that day that
        holds one."""
        d = (u - 60) // DAY * DAY
        day, i = self.closes[symbol, d], (u - 60 - d) // 60
        while i >= 0 and math.isnan(day[i]):
            i -= 1
        assert i >= 0, "BLOCKED: no price of %s at %s" % (symbol, g.utc(u))
        return day[i]


# ---- the forecast and the rule (TZ-88 section 1.2) ---------------------------------------------------------------------


def student5(x):
    """P(T <= x) for Student's t with five degrees of freedom, in closed form. Pure."""
    r, q = x / math.sqrt(5.0), 1.0 / (1.0 + x * x / 5.0)
    return 0.5 + (math.atan(r) + r * q * (1.0 + 2.0 * q / 3.0)) / math.pi


def minutes_of(row):
    """The whole minutes a market is looked at: after its opening, before its close. Pure."""
    return range(row["open_us"] // US // 60 * 60 + 60, -(-row["close_us"] // US), 60)


def forecast(d, minutes, values, metals, weights):
    """At each minute, from what was public by then alone: (the index's logarithm expected, its deviation), or None where no
    value was. `values`: {date: (value, the instant it was settled at)}."""
    got, level, end, held = [], {}, read_at(d), [(b,) + values[b] for b in before(d) if b in values]
    for u in minutes:
        base = next(((b, v) for b, v, at in held if at + PUBLIC_S * US <= u * US), None)
        if base is None:
            got.append(None)
            continue
        b, v = base
        if b not in level:
            level[b] = math.log(v) - sum(w * math.log(metals.price(s, read_at(b))) for s, w in zip(SYMBOLS, weights) if w)
        now = min(u, end)
        mean = level[b] + sum(w * math.log(metals.price(s, now)) for s, w in zip(SYMBOLS, weights) if w)
        days = ORDER.index(d) - ORDER.index(b)
        got.append((mean, math.sqrt(days * SD_DAY ** 2 + SD_COPPER ** 2 * max(0, end - u) / COPPER_S)))
    return got


def edges(minutes, quotes, path, strike):
    """For each side, at each minute: (its ask, exact; the chance it wins; the chance less the ask and the taker's fee), or
    None where no quote or no forecast stands or the ask is out of the band. Pure."""
    got, j, q, k = {"yes": [], "no": []}, 0, None, math.log(strike)
    for u, f in zip(minutes, path):
        while j < len(quotes) and quotes[j][0] <= u:
            q = quotes[j]
            j += 1
        up = None
        for side in ("yes", "no"):
            ask = None if q is None or f is None else g.ask_of(q, side)
            if ask is None or not LOW <= float(ask) <= HIGH:
                got[side].append(None)
                continue
            if up is None:
                up = student5((f[0] - k) / f[1])
            p, a = up if side == "yes" else 1.0 - up, float(ask)
            got[side].append((ask, p, p - a - float(g.FEE) * a * (1.0 - a)))
    return got


def purchase(looks, edge=EDGE, high=HIGH, late=0):
    """One side's purchase: at the first minute whose look, and the look a minute before it, both hold the edge at an ask of
    the band - or, `late` minutes after such a minute, where the ask then is no dearer. Returns (the look's index, the ask,
    the chance) or None. Pure."""
    good = [x is not None and x[2] >= edge and float(x[0]) <= high for x in looks]
    for n in range(1, len(looks)):
        if good[n] and good[n - 1]:
            m = n + late
            if m < len(looks) and looks[m] is not None and looks[m][0] <= looks[n][0]:
                return m, looks[m][0], looks[n][1]
    return None


# ---- the frame and the census, in the places of TZ-78's (TZ-88 section 1.3) --------------------------------------------


def class_of(m, d, old):
    """A listed market of date `d`'s event: (row, None), or (None, the first reason it is no row). Traded or not, for an ask
    stands without a trade. Pure."""
    t = m.get("ticker")
    if not isinstance(t, str) or not t.startswith(EVENTS[d] + "-") or m.get("event_ticker") != EVENTS[d]:
        return None, "shape"
    if m.get("market_type") != "binary" or m.get("strike_type") != "greater" or not (m.get("floor_strike") or 0) > 0:
        return None, "type"
    if m.get("status") != "finalized":
        return None, "status"
    if m.get("result") not in ("yes", "no"):
        return None, "result"
    return {"kind": "market", "day": d, "ticker": t, "old": old, "open_us": k0.us_of(m["open_time"]),
            "close_us": k0.us_of(m["close_time"]), "strike": float(m["floor_strike"]), "label": m["result"]}, None


def value_of(ms, d):
    """The value an event settled on and the instant it did, one for all its markets; None where they hold none. Pure."""
    got = {(m.get("expiration_value"), m.get("settlement_ts")) for m in ms}
    if len(got) != 1 or not all(next(iter(got))):
        return None
    v, at = got.pop()
    return {"kind": "value", "day": d, "value": float(v.replace(",", "")), "settled_us": k0.us_of(at)}


def build_frame(days, _lo, _hi, src, path):
    """The markets of the days' events, resolved yes or no, and the value of every event before them that a forecast may
    start from; sorted by day, kind and ticker; the others counted by reason. The archive's cutoff, read first, says which
    half of the venue is asked first. Returns (markets, reasons, requests, the markets listed for each day)."""
    cut = k0.us_of(src.json(g.KALSHI + "/historical/cutoff")["market_settled_ts"]) // US
    lines, reasons, asked, per_day = [], collections.Counter(), 1, {}
    for d in sorted(set(days).union(*map(before, days))):
        ms, old, n = listed(EVENTS[d], d < cut, src)
        asked += n
        assert len({m.get("ticker") for m in ms}) == len(ms), "BLOCKED: a market of %s listed twice" % EVENTS[d]
        v = value_of(ms, d) if ms else None
        if v is None:
            reasons["no value"] += 1
        else:
            lines.append(v)
        if d in days:
            per_day[g.iso(d)] = len(ms)
            for m in ms:
                row, why = class_of(m, d, old)
                if row is None:
                    reasons[why] += 1
                else:
                    lines.append(row)
    lines.sort(key=lambda r: (r["day"], r["kind"], r.get("ticker", "")))
    k0.write_once(path, b"".join(k0.jline(r) for r in lines))
    return sum(r["kind"] == "market" for r in lines), dict(sorted(reasons.items())), asked, per_day


def split(frame_path):
    """A frame's markets, and its values: {date: (value, the instant it was settled at)}."""
    lines = g.read_rows(frame_path)
    return [r for r in lines if r["kind"] == "market"], {r["day"]: (r["value"], r["settled_us"]) for r in lines
                                                        if r["kind"] == "value"}


def days_priced(rows, values):
    """The days whose metals a forecast asks for: each market's own from its opening to the reading, and the reading of
    every event it may start from. Pure."""
    got = set()
    for d, a, b in {(r["day"], r["open_us"] // US, r["close_us"] // US) for r in rows}:
        got.update(range(a // DAY * DAY, min(b, read_at(d)) + 1, DAY))
        got.update(x for x in before(d) if x in values)
    return got


def census(frame_path, src, out_path, clock=time.monotonic):
    """The metals' days, then every market of the frame in its order: its quotes, and each variant's purchases, free of its
    result; one line, written as it is made; a first run writes the file, a later one must write the same bytes. After
    PROJECT_DAYS dates its time for all of them is projected and BLOCKED above CENSUS_MAX_S. Returns its summary."""
    rows, values = split(frame_path)
    metals, days_n, per_day, sm, paths = Metals(), len({r["day"] for r in rows}), {}, collections.Counter(), {}
    priced = days_priced(rows, values)
    sm["files"] = metals.read(priced, src)
    out("census: %d files of the metals' minutes, %d days" % (sm["files"], len(priced)))
    t0 = clock()
    with open(out_path + ".tmp", "wb") as fd:
        for r in rows:
            d, mins = r["day"], minutes_of(r)
            if g.iso(d) not in per_day and len(per_day) == PROJECT_DAYS:
                spent = clock() - t0
                out("census: %d dates of %d in %.0f s; %.0f s projected for all" % (
                    PROJECT_DAYS, days_n, spent, spent * days_n / PROJECT_DAYS))
                assert spent * days_n <= CENSUS_MAX_S * PROJECT_DAYS, "BLOCKED: the census projected above %d s" % CENSUS_MAX_S
            quotes, asked = quotes_of(r, src)
            looks, buys = {}, {}
            for name, terms in VARIANTS:
                terms = dict(terms)
                w = terms.pop("weights", WEIGHTS)
                if (d, mins, w) not in paths:
                    paths = {k: v for k, v in paths.items() if k[0] == d}
                    paths[d, mins, w] = forecast(d, mins, values, metals, w)
                if w not in looks:
                    looks[w] = edges(mins, quotes, paths[d, mins, w], r["strike"])
                got = {s: purchase(looks[w][s], **terms) for s in ("yes", "no")}
                buys[name] = {s: [mins[v[0]], k0.fr_text(v[1]), round(v[2], 6)] for s, v in got.items() if v}
            fd.write(k0.jline({"day": d, "ticker": r["ticker"], "candles": len(quotes), "asked": asked, "buys": buys}))
            made = len(buys[VARIANTS[0][0]])
            per_day[g.iso(d)] = per_day.get(g.iso(d), 0) + made
            sm.update(rows=1, fills=made, candles=len(quotes), requests=asked, blind=sum(x is None for x in paths[d, mins, WEIGHTS]))
        fd.flush()
        os.fsync(fd.fileno())
    sha = k0.finish_once(out_path + ".tmp", out_path)
    return {k: sm[k] for k in ("rows", "fills", "candles", "requests", "files", "blind")} | {
        "sha256": sha, "per_day": per_day, "days": len(per_day)}


# ---- TZ-78's instrument pointed at this TZ ---------------------------------------------------------------------------


def moved(value):
    """A path of TZ-78's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


NAMES = ("UA", "HEADERS", "NUMBER", "OWN_TZ", "BRANCH", "TAG", "MAP_REVISION", "MAP_ROWS")      # TZ-56a's file's too
OWN = ("PYFILE", "build_frame", "census", "DAYS", "NOT_BEFORE", "MIN_FILLS", "NET")            # TZ-78's file's alone
THEIRS = dict({name: getattr(g, name) for name in NAMES + OWN}, Net=k0.Net, HOSTS=k0.VENUE_HOSTS)
HOSTS = ("api.elections.kalshi.com", METALS)
OURS = {"UA": "btc-5m-twap-tz88", "HEADERS": dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz88"}), "NUMBER": "TZ-88-",
        "OWN_TZ": "CryptoTZ/TZ-88-te0-truev-past.md", "BRANCH": "tz-88-te0-truev-past", "TAG": "tz-88-te0-inputs",
        "MAP_REVISION": "2026-12-25-a", "MAP_ROWS": THEIRS["MAP_ROWS"], "PYFILE": PYFILE, "build_frame": build_frame,
        "census": census, "DAYS": SET, "NOT_BEFORE": max(SET) + DAY + 15 * 3600, "MIN_FILLS": MIN_BUYS,
        "NET": {**g.NET, "rehearse": HOSTS, "frame": HOSTS, "census": HOSTS}, "Net": Paced, "HOSTS": HOSTS}


def settle(names):
    """TZ-78's instrument, TZ-56a's under it and TZ-78's own table of TZ-56a's names, at `names`."""
    k0.Net, k0.VENUE_HOSTS = names["Net"], names["HOSTS"]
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
        k0.GAP_S.clear()
        k0.GAP_S.update(gaps)


# ---- the units and the reading (TZ-88 section 1.4) -------------------------------------------------------------------


def books(frame_path, census_path, days):
    """Each variant's purchases by date, the census's joined to the frame's results: {name: {day: [(ticker, side, minute,
    ask, money, chance)]}}. The money exact."""
    labels = {r["ticker"]: r["label"] for r in split(frame_path)[0]}
    made = {name: {d: [] for d in days} for name, _terms in VARIANTS}
    for r in g.read_rows(census_path):
        for name, got in r["buys"].items():
            for side, (m, a, p) in sorted(got.items()):
                ask = k0.fr_of(a)
                made[name][r["day"]].append((r["ticker"], side, m, ask, g.money(side, labels[r["ticker"]], ask), p))
    return made


def reading_of(by_day, days):
    """The one look: the units - the dates with MIN_BUYS purchases or more - and TZ-78's look_reading of their means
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
    """The figures of some purchases over some dates: beside the units' mean, the money of a date at one contract a
    purchase, over every date, a date without a purchase counted at nothing. Pure."""
    ud, means = g.unit_means(by_day, days)
    rows = [f for d in days for f in by_day[d]]
    doc = {"dates": len(days), "purchases": len(rows), "won": sum(f[4] > 0 for f in rows), "units": len(ud),
           "money": g.dec(sum((f[4] for f in rows), Fr(0)), 2)}
    if rows:
        doc.update(a_contract=g.dec(sum((f[4] for f in rows), Fr(0)) / len(rows), 4), paid=g.dec(sum(
            (f[3] for f in rows), Fr(0)) / len(rows), 3), chance="%.3f" % (sum(f[5] for f in rows) / len(rows)),
            worst=g.dec(min(sum((f[4] for f in by_day[d]), Fr(0)) for d in days), 2))
    if len(ud) >= 2:
        m = sum(means, Fr(0)) / len(means)
        s2 = sum(((x - m) ** 2 for x in means), Fr(0)) / (len(means) - 1)
        doc.update(mean=g.dec(m, 4), t=g.t_text(m, s2, len(ud), 2), above_0=sum(x > 0 for x in means))
    return doc


def parts_of(mine, days):
    """The barred parts of the rule's purchases: by season, by month, and by the hours from a purchase to the index's
    reading. Pure."""
    parts = [("from 2026-10-01", [d for d in days if d >= AUTUMN], None), ("from 2026-11-01", [d for d in days if d >= NOVEMBER], None)]
    parts += [("2026-%02d" % m, [d for d in days if time.gmtime(d).tm_mon == m], None) for m in range(4, 13)]
    for name, a, b in (("twelve hours or more before the reading", 12, 99), ("the twelve hours before it", 0, 12),
                       ("after it", -99, 0)):
        parts.append((name, days, lambda d, f, a=a, b=b: a * 3600 <= read_at(d) - f[2] < b * 3600))
    return {name: line_of({d: [f for f in mine[d] if keep is None or keep(d, f)] for d in ds}, ds) for name, ds, keep in parts if ds}


def score_doc(frame_path, census_path, days):
    """The reading's document: each date's purchases, their money and whether it is a unit; the look and the decision; and,
    deciding nothing, the rule by parts and the variants over every date."""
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
                                   "list": [[f[0], f[1], f[2], k0.fr_text(f[3]), k0.fr_text(f[4]), f[5]] for f in mine[d]]}
                        for d in days},
            "parts": parts_of(mine, days),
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


def walk(days, root, live, label):
    """The frame and the census of `days` under `root`, resumed from its kept replies. Returns (markets, the markets listed
    for each day, the census's summary)."""
    os.makedirs(root, exist_ok=True)
    net, fpath = k0.Net() if live else None, os.path.join(root, g.FRAME)
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(days, 0, 0, src, fpath)
    out("%s frame: %d markets; left out %s; %d requests, %d replayed" % (label, rows, reasons, asked, src.kept))
    src = k0.Source(k0.Sink(os.path.join(root, g.RAW_CENSUS)), net)
    sm = census(fpath, src, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d candles, %d purchases; %d requests, %d replayed; retries %s" % (
        label, sm["rows"], sm["candles"], sm["fills"], src.i, src.kept, dict(net.retries) if net else {}))
    assert sm["rows"] == rows, "the census is not the frame's"
    return rows, per_day, sm


def figures_of(root):
    """The rehearsal's figures by event, in FIGURES' order."""
    fpath, cpath, got = os.path.join(root, g.FRAME), os.path.join(root, g.CENSUS), {}
    made, recs = books(fpath, cpath, REH)[VARIANTS[0][0]], g.read_rows(cpath)
    for d in REH:
        mine = [r for r in recs if r["day"] == d]
        got[EVENTS[d]] = (len(mine), sum(r["candles"] for r in mine), len(made[d]), sum(f[4] > 0 for f in made[d]),
                          sum((f[4] for f in made[d]), Fr(0)))
    return got


def mode_rehearse():
    """G-REHEARSAL: two dates read already, by this file from the venue's pages and the metals' archive, against EXPECTED;
    and that one of them is the archive's and the other the live pages'."""
    g.floor_check()
    walk(REH, g.REH, True, "rehearsal")
    halves = {EVENTS[r["day"]]: r["old"] for r in split(os.path.join(g.REH, g.FRAME))[0]}
    equal = 0
    for event, got in figures_of(g.REH).items():
        for name, a, b in zip(FIGURES, got, EXPECTED[event]):
            same = a == (Fr(b) if name == "money" else b)
            equal += same
            out("G-REHEARSAL %s %-9s %s, the Architect's %s: %s" % (event, name, a, b, "equal" if same else "DIFFERENT"))
    out("G-REHEARSAL the halves of the venue: %s" % json.dumps(halves, sort_keys=True))
    want = len(FIGURES) * len(REH)
    assert equal == want and halves == {EVENTS[REH[0]]: True, EVENTS[REH[1]]: False}, "BLOCKED: G-REHEARSAL %d of %d, %s" % (
        equal, want, halves)
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": equal}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal" % (equal, want))


def mode_frame():
    """G-FRAME: the set's markets and the values before them, every reply kept; resumes from its kept replies."""
    g.clock_gate()
    g.floor_check()
    st = g.load_state()
    assert "rehearse" in st, "BLOCKED: no pass of rehearse recorded"
    os.makedirs(g.RUN, exist_ok=True)
    fpath, net = os.path.join(g.RUN, g.FRAME), k0.Net()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_FRAME)), net)
    rows, reasons, asked, per_day = build_frame(g.DAYS, 0, 0, src, fpath)
    empty, (kept, values) = [d for d, n in per_day.items() if not n], split(fpath)
    out("frame: %d markets, %d of them the archive's; %d values; left out %s; %d requests, %d replayed; retries %s" % (
        rows, sum(r["old"] for r in kept), len(values), reasons, asked, src.kept, dict(net.retries)))
    out("frame: markets listed by date %s" % json.dumps({d[5:10]: n for d, n in per_day.items()}))
    assert len(empty) <= EMPTY_MAX, "BLOCKED: G-FRAME: no market listed for %s" % empty
    st["frame"] = {"rows": rows, "reasons": reasons, "sha256": g.sha256_file(fpath), "at": g.utc(time.time())}
    g.save_state(st)
    out("G-FRAME PASS: %d markets over %d dates; dates with no market %d" % (rows, len(per_day) - len(empty), len(empty)))


def mode_census():
    """G-CENSUS: the metals' minutes, every market's quotes and the rule's purchases, every reply kept; resumes from its
    kept replies."""
    g.clock_gate()
    g.floor_check()
    st, fpath = g.load_state(), os.path.join(g.RUN, g.FRAME)
    assert g.sha256_file(fpath) == st["frame"]["sha256"], "BLOCKED: the frame is not frame's"
    net, t0 = k0.Net(), time.monotonic()
    src = k0.Source(k0.Sink(os.path.join(g.RUN, g.RAW_CENSUS)), net)
    sm = census(fpath, src, os.path.join(g.RUN, g.CENSUS))
    out("census: %d markets, %d candles, %d purchases, %d minutes of a market with no value to start from; %d requests, %d "
        "replayed, %d new, %.0f s; retries %s" % (sm["rows"], sm["candles"], sm["fills"], sm["blind"], src.i, src.kept, src.live,
                                                 time.monotonic() - t0, dict(net.retries)))
    out("census: purchases by date, label-free: %s" % json.dumps({d[5:10]: n for d, n in sm["per_day"].items()}))
    assert sm["rows"] == st["frame"]["rows"], "BLOCKED: G-CENSUS: %d markets of %d" % (sm["rows"], st["frame"]["rows"])
    st["census"] = {k: sm[k] for k in ("rows", "fills", "candles", "sha256", "files")} | {"at": g.utc(time.time())}
    g.save_state(st)
    out("G-CENSUS PASS: %d markets read over %d dates" % (sm["rows"], sm["days"]))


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
    return [("tz88-frame.jsonl.gz", os.path.join(run, g.FRAME), True),
            ("tz88-census.jsonl.gz", os.path.join(run, g.CENSUS), True),
            ("tz88-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz88-raw-census.jsonl.gz", os.path.join(run, g.RAW_CENSUS), False),
            ("tz88-score.json", os.path.join(run, "score.json"), False),
            ("tz88-rehearsal-raw-frame.jsonl.gz", os.path.join(reh, g.RAW_FRAME), False),
            ("tz88-rehearsal-raw-census.jsonl.gz", os.path.join(reh, g.RAW_CENSUS), False)]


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
        "TZ-88, TE0's gate on Kalshi's daily market of Truflation's electric-vehicle index, %d dates of KXTRUEV from 2026-04-17 "
        "to 2026-12-23: the frame, the census of the rule's purchases, every reply they rest on - the venue's, and the files "
        "of data.binance.vision as the text of their base64 - the score, and the rehearsal's replies. Instrument research/%s "
        "at %s, over research/%s. Every reply is one gzip member of one JSON line.\n" % (
            len(SET), PYFILE, commit, GF0[0])).encode("utf-8"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (
        len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _j(obj):
    return json.dumps(obj).encode("utf-8")


def _m(d, strike, result="yes", mtype="binary", status="finalized", whose=None, value="1000", settled=None, stype="greater",
       opened=600, closed=100740):
    """A market as the venue writes it, opened and closed so many seconds after its date's midnight."""
    return {"ticker": "%s-T%s" % (EVENTS[d], strike), "event_ticker": whose or EVENTS[d], "market_type": mtype,
            "strike_type": stype, "floor_strike": strike, "status": status, "result": result, "expiration_value": value,
            "settlement_ts": settled or g.iso(d + DAY + 51600), "volume_fp": "0.00", "open_time": g.iso(d + opened),
            "close_time": g.iso(d + closed)}


def _c(end, bid, ask, old):
    k = "close" if old else "close_dollars"
    return {"end_period_ts": end, "yes_bid": {k: bid}, "yes_ask": {k: ask}}


def _zip(d, price, head=True, holes=()):
    """A day's file as the archive holds it: `price(minute)` at the close of each minute but the holes'."""
    lines = ["open_time,open,high,low,close,volume,close_time,quote_volume,count,x,y,ignore"] * head + [
        "%d,9,9,9,%s,1,%d,1,1,1,1,0" % (d * 1000 + i * 60000, price(i), d * 1000 + i * 60000 + 59999)
        for i in range(1440) if i not in holes]
    fh = io.BytesIO()
    with zipfile.ZipFile(fh, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("x.csv", "\n".join(lines) + "\n")
    return fh.getvalue()


class World:
    """The self-test's two sources: markets by event and candles by ticker on either half of the venue, and the metals'
    files; a request it does not know is a failed assert."""

    def __init__(self, cut, markets, candles, metals):
        self.cut, self.markets, self.candles, self.metals = cut, markets, candles, metals
        self.asked, self.retries, self.count = [], {}, {}

    def get(self, url):
        self.asked.append(url)
        parts = urllib.parse.urlsplit(url)
        if parts.hostname == METALS:
            got = re.fullmatch(r"/data/futures/um/daily/klines/(\w+)/1m/\1-1m-(\d{4})-(\d\d)-(\d\d)\.zip", parts.path)
            return base64.b64encode(self.metals(got.group(1), calendar.timegm(tuple(map(int, got.groups()[1:])) + (0, 0, 0))))
        path, q = parts.path[len("/trade-api/v2"):], dict(urllib.parse.parse_qsl(parts.query))
        if path == "/historical/cutoff":
            return _j({"market_settled_ts": g.iso(self.cut)})
        old = path.startswith("/historical/")
        if path.endswith("/candlesticks"):
            t = path.split("/")[-2]
            assert (old, t) in self.candles and q["period_interval"] == "1", "selftest: no candles for %s" % url
            a, b = int(q["start_ts"]), int(q["end_ts"])
            assert 0 < b - a <= 300000, "a span the venue refuses"
            return _j({"ticker": t, "candlesticks": [c for c in self.candles[old, t] if a <= c["end_period_ts"] <= b]})
        assert path in ("/markets", "/historical/markets") and q["limit"] == "1000", "selftest: %s" % url
        return _j({"markets": self.markets.get((old, q["event_ticker"]), []), "cursor": ""})


def _flat(symbol, d):
    return _zip(d, lambda i: {"COPPERUSDT": "5.0000", "XPTUSDT": "1400.0", "XPDUSDT": "900.0"}[symbol])


def by_words(row, quotes, values, price, terms):
    """The rule as its words have it, a minute at a time, no function of the census's in it: {side: (minute, ask)}. `price`:
    the last price of a metal at a second."""
    d, a, b = row["day"], row["open_us"] // US, row["close_us"] // US
    w = terms.get("weights", (0.65, 0.05, 0.05))
    noon = d + (22 if time.gmtime(d).tm_mon > 10 else 21) * 3600
    held, buys = {}, {}

    def chance(u):
        past = [x for x in values if x < d and values[x][1] <= (u - 60) * US and ORDER.index(d) - ORDER.index(x) <= 3]
        if not past:
            return None
        x = max(past)
        then = x + (22 if time.gmtime(x).tm_mon > 10 else 21) * 3600
        level = values[x][0]
        for s, share in zip(SYMBOLS, w):
            level *= (price(s, min(u, noon)) / price(s, then)) ** share
        far = ((ORDER.index(d) - ORDER.index(x)) * 0.0033 ** 2 + 0.0115 ** 2 * max(0, noon - u) / 82800) ** 0.5
        z = math.log(level / row["strike"]) / far
        return 1 - g.t_tail(z, 5) if z > 1.5 else g.t_tail(-z, 5) if z < -1.5 else student5(z)

    def look(u, side):
        if (u, side) not in held:
            q = [x for x in quotes if x[0] <= u]
            p = chance(u) if q and u > a and u < b else None
            held[u, side] = None
            if p is not None:
                ask = q[-1][2] if side == "yes" else 1 - q[-1][1]
                p = p if side == "yes" else 1 - p
                if Fr(5, 100) <= ask <= Fr(95, 100):
                    held[u, side] = ask, p - float(ask + Fr(7, 100) * ask * (1 - ask))
        return held[u, side]
    for side in ("yes", "no"):
        for u in range(a - a % 60 + 120, b, 60):
            two = look(u - 60, side), look(u, side)
            if all(x and x[1] >= terms.get("edge", 0.08) and x[0] <= Fr(str(terms.get("high", 0.95))) for x in two):
                then = look(u + 60 * terms.get("late", 0), side)
                if then and then[0] <= two[1][0]:
                    buys[side] = (u + 60 * terms.get("late", 0), then[0])
                    break
    return buys


def drawn(seed):
    """A market drawn from a seed with the metals and the values before it: (row, quotes, values, metals)."""
    import random
    r = random.Random(seed)
    d = r.choice([x for x in SET if x > ORDER[4]])
    row = {"day": d, "ticker": "x", "old": True, "open_us": (d + r.choice((600, 4200, 75600))) * US,
           "close_us": (d + r.choice((86340, 97200, 104340))) * US, "strike": 1000.0 + r.randrange(-30, 31), "label": "yes"}
    metals = Metals()
    for s, p, v in zip(SYMBOLS, (5.0, 1400.0, 900.0), (0.0006, 0.0008, 0.001)):
        x = p
        for day in sorted(set(before(d)) | {d, d + DAY}):
            got = array.array("d")
            for _i in range(1440):
                x *= math.exp(r.gauss(0, v))
                got.append(round(x, 4) if r.random() > 0.01 else math.nan)
            got[0] = x
            metals.closes[s, day] = got
    values = {b: (round(1000 * math.exp(r.gauss(0, 0.012)), 2), (b + DAY + r.randrange(0, 60000)) * US + r.randrange(US))
              for b in before(d) if r.random() < 0.9}
    quotes, e, bid = [], row["open_us"] // US + 60, r.randrange(5, 90)
    while e <= row["close_us"] // US:
        bid = min(96, max(0, bid + r.randrange(-4, 5)))
        quotes.append((e, Fr(bid, 100), Fr(min(100, bid + r.randrange(1, 12)), 100)))
        e += 60 * r.choice((1, 1, 3, 20, 90))
    return row, quotes, values, metals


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
        except (AssertionError, g.GuardError, k0.GuardError, OSError, KeyError, IndexError, zipfile.BadZipFile) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-78's nowhere
    left = [(m.__name__, name) for m in (g, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"]) == (
        "TZ-88-", "CryptoTZ/TZ-88-te0-truev-past.md", "tz-88-te0-inputs", "tz-88-te0-truev-past", "btc-5m-twap-tz88",
        "btc-5m-twap-tz88") and (g.PYFILE, g.TAG, g.BRANCH, g.WORK, k0.WORK, k0.STATE, g.MIN_FILLS) == (
        PYFILE, "tz-88-te0-inputs", "tz-88-te0-truev-past", WORK, WORK, WORK + "/state.json", 3) and
       (g.build_frame, g.census, k0.Net) == (build_frame, census, Paced), "a name of TZ-78's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7],
       "a path of the tree moved, and no other")
    # the dates
    e = lambda *a: calendar.timegm(a + (0,) * (6 - len(a)))
    ok(len(ORDER) == 153 == len(set(ORDER)) and ORDER == sorted(ORDER) and (ORDER[0], ORDER[-1]) == (
        e(2026, 4, 15), e(2026, 12, 23)) and len(SET) == 70 and (SET[0], SET[-1]) == (e(2026, 4, 17), e(2026, 12, 23)) and
       all(time.gmtime(d).tm_mday % 2 for d in SET) and not set(SET) & set(REH) and
       not [d for d in SET if e(2026, 11, 11) <= d <= e(2026, 11, 27)] and sum(d >= AUTUMN for d in SET) == 23 and
       (AUTUMN, NOVEMBER) == (e(2026, 10, 1), e(2026, 11, 1)) and g.DAYS == SET and
       [d for d in ORDER if time.gmtime(d).tm_mday % 2 and d not in SET] == [
           e(2026, 4, 15)] + [e(2026, 11, x) for x in (11, 13, 17, 19, 23, 25, 27)] and
       (EVENTS[SET[0]], EVENTS[SET[-1]]) == ("KXTRUEV-26APR17", "KXTRUEV-26DEC23") and
       sum(time.gmtime(d).tm_wday > 4 for d in ORDER) == 2 and REH == (e(2026, 9, 16), e(2026, 12, 22)),
       "153 dates in order, seventy odd ones of them the set, none read before, 23 of them since October")
    ok((before(e(2026, 11, 9)), before(ORDER[1]), before(ORDER[0]), read_at(e(2026, 10, 30)), read_at(e(2026, 11, 2))) == (
        [e(2026, 11, 6), e(2026, 11, 5), e(2026, 11, 4)], [ORDER[0]], [], e(2026, 10, 30, 21), e(2026, 11, 2, 22)),
       "the three events before a date, the latest first; 17:00 in New York, in summer and in winter")
    # the chance, the prices
    ok(abs(student5(0) - 0.5) < 1e-15 and all(abs(1 - student5(x) - g.t_tail(x, 5)) < 1e-12 and abs(
        student5(-x) + student5(x) - 1) < 1e-15 for x in (1.6, 2.0, 2.5706, 3.3649, 4.0321, 6.0, 20.0)) and
       abs(student5(0.7266868) - 0.75) < 1e-7, "Student's t with five degrees of freedom, against its tail by another way and its quartile")
    d = e(2026, 9, 1)
    day = closes_of(_zip(d, lambda i: "%.4f" % (5 + i / 1000), holes=(0, 1, 700, 701)), d)
    m = Metals()
    m.closes["COPPERUSDT", d] = day
    ok(m.price("COPPERUSDT", d + 180) == 5.002 and m.price("COPPERUSDT", d + 700 * 60) == 5.699 and
       m.price("COPPERUSDT", d + 701 * 60) == 5.699 and m.price("COPPERUSDT", d + 702 * 60) == 5.699 and
       m.price("COPPERUSDT", d + 703 * 60) == 5.702 and m.price("COPPERUSDT", d + DAY) == 6.439 and
       "no price of COPPERUSDT" in says(m.price, "COPPERUSDT", d + 120) and says(m.price, "COPPERUSDT", d + DAY + 60) and
       closes_of(_zip(d, lambda i: "7", head=False), d)[1439] == 7.0,
       "a price is the close of the minute that ended by then, or of the last that day before it")
    ok(all("another day" in says(closes_of, _zip(x, lambda i, p=p: p), d) for x, p in ((d + DAY, "7"), (d - DAY, "7"), (d, "0"))) and says(closes_of, b"PK", d) and metal_url("XPTUSDT", d) ==
       "https://data.binance.vision/data/futures/um/daily/klines/XPTUSDT/1m/XPTUSDT-1m-2026-09-01.zip",
       "a file of another day, one without a price and one cut short are refused")
    # the forecast: the base before and after the day before's value is out, the reading, the deviation
    d, b1, b2, b3 = e(2026, 9, 1), e(2026, 8, 31), e(2026, 8, 28), e(2026, 8, 27)
    m = Metals()
    steps = {b1: "4.8", b2: "5.0", b3: "9.9"}
    for x in (d, b1, b2, b3):
        for s in SYMBOLS:
            m.closes[s, x] = closes_of(_zip(x, lambda i, s=s, x=x: (steps.get(x) or ("5.1" if i < 1300 else "6.0")) if
                                            s == "COPPERUSDT" else "10" if x == d else "8"), x)
    out_at = (d + 51600) * US + 1
    values = {b1: (1010.0, out_at), b2: (1000.0, (b1 + 51600) * US), b3: (5.0, b2 * US)}
    mins = [d + 660, d + 51660, d + 51720, d + 75600, d + 75660, d + 90000]
    f = forecast(d, mins, values, m, WEIGHTS)
    near = lambda a, b: abs(a - b) < 1e-12
    want = [(math.log(1000 * (5.1 / 5) ** .65 * 1.25 ** .1), (2 * .0033 ** 2 + .0115 ** 2 * (75600 - 660) / 82800) ** .5),
            (math.log(1000 * (5.1 / 5) ** .65 * 1.25 ** .1), (2 * .0033 ** 2 + .0115 ** 2 * (75600 - 51660) / 82800) ** .5),
            (math.log(1010 * (5.1 / 4.8) ** .65 * 1.25 ** .1), (.0033 ** 2 + .0115 ** 2 * (75600 - 51720) / 82800) ** .5)] + [
        (math.log(1010 * (5.1 / 4.8) ** .65 * 1.25 ** .1), .0033)] * 3
    ok(all(near(a[0], b[0]) and near(a[1], b[1]) for a, b in zip(f, want)) and len(f) == 6 and
       forecast(d, mins[:1], {b1: values[b1]}, m, WEIGHTS) == [None] and near(
           forecast(d, mins[:1], values, m, (0.7, 0.0, 0.0))[0][0], math.log(1000 * (5.1 / 5) ** .7)),
       "the forecast by hand: from the value two events back until a minute after the day before's is out, by the price of the "
       "reading once it has come, its deviation by the events between and the hours left")
    ok([list(minutes_of({"open_us": (d + a) * US + b, "close_us": (d + 900) * US + b})) for a, b in ((600, 0), (605, 9), (659, 0))] ==
       [[d + 660, d + 720, d + 780, d + 840], [d + 660, d + 720, d + 780, d + 840, d + 900], [d + 660, d + 720, d + 780, d + 840]],
       "the whole minutes after an opening and before a close")
    # the edge and the purchase, by hand
    qs = [(d + 660, Fr(20, 100), Fr(30, 100)), (d + 780, Fr(20, 100), Fr(41, 100)), (d + 840, Fr(66, 100), Fr(70, 100))]
    mins = range(d + 600, d + 960, 60)
    look = edges(mins, qs, [None] + [(math.log(1000.0), 0.01)] * 5, 1000.0)
    ok([None if x is None else (x[0], round(x[1], 6), round(x[2], 6)) for x in look["yes"]] == [
        None, (Fr(3, 10), .5, round(.2 - .07 * .21, 6)), (Fr(3, 10), .5, round(.2 - .07 * .21, 6)),
        (Fr(41, 100), .5, round(.09 - .07 * .41 * .59, 6)), (Fr(7, 10), .5, round(-.2 - .07 * .21, 6)),
        (Fr(7, 10), .5, round(-.2 - .07 * .21, 6))] and [x and x[0] for x in look["no"]] == [
        None, Fr(4, 5), Fr(4, 5), Fr(4, 5), Fr(34, 100), Fr(34, 100)] and
       purchase(look["yes"]) == (2, Fr(3, 10), .5) and purchase(look["no"]) == (5, Fr(34, 100), .5) and
       purchase(look["yes"], edge=.19) is None and purchase(look["yes"], high=.29) is None and
       purchase(look["yes"], late=1) is None and purchase(look["no"], late=1) is None and
       purchase([look["yes"][1], None, look["yes"][1], look["yes"][1], look["yes"][1]]) == (3, Fr(3, 10), .5) and
       purchase([look["yes"][1]] * 4, late=2) == (3, Fr(3, 10), .5) and purchase([]) is None,
       "the two sides' asks, their chances and what is left after the fee; two looks running, and no purchase on one")
    ok([edges([d], [(d, Fr(b, 100), Fr(a, 100))], [(9.0, .01)], 1000.0)[s][0] is None for b, a, s in (
        (5, 96, "yes"), (5, 95, "yes"), (5, 95, "no"), (4, 95, "no"), (1, 4, "yes"), (1, 5, "yes"))] == [
        True, False, False, True, True, False], "asks from five cents to ninety-five, on either side")
    # the rule as its words have it, on drawn markets; and nothing later than a purchase's minute in it
    same = met = stands = moves = 0
    for seed in range(160):
        row, quotes, values, metals = drawn(seed)
        mins = minutes_of(row)
        for name, terms in VARIANTS[seed % 6:seed % 6 + 1]:
            t = {k: v for k, v in terms.items() if k != "weights"}
            path = forecast(row["day"], mins, values, metals, terms.get("weights", WEIGHTS))
            look = edges(mins, quotes, path, row["strike"])
            got = {s: purchase(look[s], **t) for s in ("yes", "no")}
            got = {s: (mins[v[0]], v[1]) for s, v in got.items() if v}
            same += got == by_words(row, quotes, values, metals.price, terms)
            met += bool(got)
            for s, (u, _ask) in got.items():
                if t.get("late"):
                    continue
                late = Metals()
                late.closes = {k: array.array("d", [x if k[1] + 60 * (i + 1) <= u else x * 1.07 for i, x in enumerate(v)])
                               for k, v in metals.closes.items()}
                q2 = [q if q[0] <= u else (q[0], Fr(1, 100), Fr(2, 100)) for q in quotes]
                v2 = {k: v if v[1] + 60 * US <= u * US else (v[0] * 2, v[1]) for k, v in values.items()}
                p2 = forecast(row["day"], mins, v2, late, terms.get("weights", WEIGHTS))
                again = purchase(edges(mins, q2, p2, row["strike"])[s], **t)
                stands += (mins[again[0]], again[1]) == (u, _ask)
                q3 = [q for q in quotes if q[0] <= u]
                q3 = quotes[:len(q3) - 1] + [(q3[-1][0], Fr(0), Fr(1))] + quotes[len(q3):]
                again = purchase(edges(mins, q3, path, row["strike"])[s], **t)
                moves += again is None or (mins[again[0]], again[1]) != (u, _ask)
    ok(same == 160 and met > 90 and stands == moves > 80, "160 drawn markets: the census's purchases are the rule's by its "
       "words in %d, %d with a purchase; every later quote, price and value changed, %d purchases stand; their own quote "
       "changed, %d go" % (same, met, stands, moves))
    # the frame: two halves of the venue, every reason, the values; the census over it
    k0.MODE[0] = "selftest"
    d1, d2 = e(2026, 9, 1), e(2026, 11, 9)
    m1 = [_m(d1, 1000), _m(d1, 1010, "no"), _m(d1, 1020, mtype="scalar"), _m(d1, 1030, ""), _m(d1, 1040, status="determined"),
          _m(d1, 1050, whose=EVENTS[d2]), _m(d1, 1060, stype="less")]
    m2 = [_m(d2, 1000, "no", opened=4200, closed=104340), _m(d2, 990, "no", opened=4200, closed=104340)]
    markets = {(True, EVENTS[d1]): m1, (False, EVENTS[d2]): m2}
    for d in (d1, d2):
        for i, b in enumerate(before(d)):
            markets[True, EVENTS[b]] = [_m(b, 1, value="1,0%d0.00" % i, settled=g.iso(b + DAY + 51600)), _m(
                b, 2, value="1,0%d0.00" % i, settled=g.iso(b + DAY + 51600))]
    markets[True, EVENTS[before(d2)[1]]][1]["expiration_value"] = "7"      # two values in one event: none
    markets[True, EVENTS[before(d2)[2]]] = []
    a1, b1, a2, b2 = (x["ticker"] for x in (m1[0], m1[1], m2[0], m2[1]))
    candles = {(True, a1): [_c(d1 + 660, "0.40", "0.50", True), _c(d1 + 720, "0.40", "0.45", True), _c(d1 + 1200, "0.40", "0.99", True)],
               (True, b1): [_c(d1 + 660, "0.97", "0.99", True)],
               (False, a2): [_c(d2 + 4260, None, "0.55", False), _c(d2 + 4320, "0.60", "0.70", False)],
               (False, b2): [_c(d2 + 4260, "0.10", "0.20", False)]}
    world = World(e(2026, 11, 8), markets, candles, _flat)
    root = os.path.join(g.ST_ROOT, "world")
    os.makedirs(g.ST_ROOT)
    days = (d1, d2)
    got = build_frame(days, 0, 0, k0.Source(k0.Sink(root + "-rf.gz"), world), root + "-frame.jsonl")
    rows, values = split(root + "-frame.jsonl")
    ok(got == (4, {"no value": 2, "result": 1, "shape": 1, "status": 1, "type": 2}, 10, {g.iso(d1): 7, g.iso(d2): 2}) and
       [(r["ticker"], r["old"], r["label"], r["strike"]) for r in rows] == [
           (a1, True, "yes", 1000.0), (b1, True, "no", 1010.0), (a2, False, "no", 1000.0), (b2, False, "no", 990.0)] and
       values == {before(d1)[0]: (1000.0, (d1 + 51600) * US), before(d1)[1]: (1010.0, (before(d1)[1] + DAY + 51600) * US),
                  before(d1)[2]: (1020.0, (before(d1)[2] + DAY + 51600) * US), before(d2)[0]: (1000.0, (
                      before(d2)[0] + DAY + 51600) * US)} | {d: (1000.0, (d + DAY + 51600) * US) for d in days} and
       sum("/historical/markets?" in u for u in world.asked) == 7 and sum("v2/markets?" in u for u in world.asked) == 2,
       "the frame: the archive asked for a date before its cutoff; every reason met; a value only where an event's markets agree on one")
    sm = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz"), world), root + "-census.jsonl")
    recs = {r["ticker"]: r["buys"] for r in g.read_rows(root + "-census.jsonl")}
    ok(recs[a1]["the rule"] == {"yes": [d1 + 720, "9/20", round(student5(math.log(1010 / 1000) / math.sqrt(
        2 * .0033 ** 2 + .0115 ** 2 * (75600 - 720) / 82800)), 6)]} and recs[b1]["the rule"] == {} and
       recs[a2]["the rule"] == {"no": [d2 + 4380, "2/5", .5]} and
       recs[b2]["the rule"] == {"yes": [d2 + 4320, "1/5", round(student5(math.log(1000 / 990) / math.sqrt(
           .0033 ** 2 + .0115 ** 2 * (79200 - 4320) / 82800)), 6)]},
       "the purchases by hand, each at the second look: one from the value two events back, two from the day before's; and a "
       "market whose asks are out of the band")
    ok((sm["rows"], sm["fills"], sm["files"], sm["requests"], sm["days"], sm["blind"]) == (4, 3, 18, 4, 2, 0) and
       sm["per_day"] == {g.iso(d1): 1, g.iso(d2): 2} and
       sorted({u.rsplit("1m-", 1)[1][:10] for u in world.asked if METALS in u}) == [
           "2026-08-27", "2026-08-28", "2026-08-31", "2026-09-01", "2026-11-06", "2026-11-09"],
       "the census's sums, and the metals' days it asked for")
    again = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl")
    ok(again["sha256"] == sm["sha256"], "a second census writes the same bytes")
    rich = World(world.cut, markets, candles, lambda s, d: _flat(s, d) if d != d2 or s == SYMBOLS[0] else _zip(
        d, lambda i: {"XPTUSDT": "1680.0", "XPDUSDT": "1080.0"}[s]))
    census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rr.gz"), rich), root + "-rich.jsonl")
    two = {r["ticker"]: r["buys"] for r in g.read_rows(root + "-rich.jsonl")}[a2]
    ok({k: {s: v[:2] for s, v in two[k].items()} for k in ("the rule", "copper alone")} == {
        "the rule": {"yes": [d2 + 4380, "7/10"]}, "copper alone": {"no": [d2 + 4380, "2/5"]}},
       "each variant by its own weights: platinum and palladium a fifth up are a purchase of yes, copper alone one of no")
    tick, old_days = iter(range(0, 10 ** 9, 200)), PROJECT_DAYS
    try:
        globals()["PROJECT_DAYS"] = 1
        slow = says(census, root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-slow.jsonl",
                    clock=lambda: next(tick) * 19)
        fine = census(root + "-frame.jsonl", k0.Source(k0.Sink(root + "-rc.gz")), root + "-census.jsonl",
                      clock=lambda: next(tick) * 18)
    finally:
        globals()["PROJECT_DAYS"] = old_days
    ok("projected above 7200" in slow and fine["sha256"] == sm["sha256"] and PROJECT_DAYS == 10,
       "the fail-fast: 3,800 s a date for two dates refused, 3,600 let through")
    # the reading: its critical t's, and its answers on drawn units
    ds = list(SET)
    ok(sorted(T_CRIT) == list(range(30, 71)) and all(
        -1e-10 < 1 - g.t_tail(float(c), u - 1) * 400 < 1e-7 for u, c in T_CRIT.items()) and MIN_UNITS == 30 and
       g.ALPHA == Fr(1, 400), "a critical t for every number of units from 30 to 70, its tail 1/400 and never above")
    cents = lambda days, f, k=3: {d: [("t", "yes", read_at(d) - 7200, Fr(1, 2), Fr(f(i), 100), .6)] * (k if d in days else 0)
                                  for i, d in enumerate(ds)}
    wave = lambda m: lambda i: m + (3 if i % 2 else -3)
    said = lambda by: (lambda r: (r["reading"], r["decision"], len(r["units"]), r["late_n"]))(reading_of(by, ds))
    ok(said(cents(ds, wave(4))) == ("EARN", "THE LIVE UNIT'S TZ COMES NEXT", 70, 23) and
       said(cents(ds, wave(-1))) == ("NO EARN", "THE ROUTE CLOSES", 70, 23) and
       said(cents(ds, lambda i: 1 + (40 if i % 2 else -40))) == ("UNDECIDABLE", "NO UNIT ON THIS READING", 70, 23),
       "four cents a contract by days earn; a loss closes the route; a cent under a deviation of forty decides nothing")
    ok(said(cents(ds, lambda i: wave(6 if ds[i] < AUTUMN else 0)(i)))[:2] == ("EARN", DECISIONS["LATE"]) and
       said(cents([d for d in ds if d < AUTUMN], wave(6)))[1:] == (DECISIONS["LATE"], 47, 0) and
       said(cents([d for d in ds if d < AUTUMN], wave(6), 2)) == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 0, 0) and
       said(cents(ds[:29], wave(9)))[:3] == ("UNDECIDABLE", DECISIONS["UNDECIDABLE"], 29) and
       said(cents(ds[:30], wave(9)))[0] == "EARN" and [reading_of(cents(ds[:u], wave(9)), ds)["crit"] for u in (30, 58, 70)]
       == ["3.038046745", "2.920420192", "2.900103111"], "an EARN whose units since October mean a cent or less, or are none, "
       "opens no unit; two purchases are no unit; twenty-nine units are not read")
    # the books and the document
    made = books(root + "-frame.jsonl", root + "-census.jsonl", days)
    mine = made["the rule"]
    ok(sorted(f[:5] for f in mine[d2]) == [(a2, "no", d2 + 4380, Fr(2, 5), 1 - Fr(2, 5) - Fr(7, 100) * Fr(2, 5) * Fr(3, 5)), (
        b2, "yes", d2 + 4320, Fr(1, 5), -Fr(1, 5) - Fr(7, 100) * Fr(1, 5) * Fr(4, 5))] and [
        f[:2] + f[3:4] for f in mine[d1]] == [(a1, "yes", Fr(9, 20))] and mine[d1][0][4] == g.money("yes", "yes", Fr(9, 20)),
       "each purchase joined to its result")
    doc = score_doc(root + "-frame.jsonl", root + "-census.jsonl", days)
    p = doc["parts"]
    ok(doc["reading"] == "UNDECIDABLE" and doc["look"] is None and doc["units"] == [] and list(doc["variants"]) == [
        v[0] for v in VARIANTS] and doc["variants"]["the rule"]["purchases"] == 3 and sum(
            x["purchases"] for k, x in p.items() if k.startswith("2026-")) == 3 and
       [p[k]["purchases"] for k in ("twelve hours or more before the reading", "the twelve hours before it", "after it")] ==
       [3, 0, 0] and (p["from 2026-10-01"]["dates"], p["from 2026-11-01"]["won"]) == (1, 1), "the document of two dates; its parts add up")
    three = {d: [("t", "yes", read_at(d) + x, Fr(1, 2), Fr(1, 9), .5) for x in (-43200, -43199, 0, 1, 9999)] for d in ds}
    p = parts_of(three, ds)
    ok([p[k]["purchases"] for k in ("twelve hours or more before the reading", "the twelve hours before it", "after it")] ==
       [70, 140, 140] and len(p) == 14 and sum(p["2026-%02d" % x]["dates"] for x in range(4, 13) if "2026-%02d" % x in p) == 70 and
       line_of(cents(ds, wave(4)), ds)["worst"] == "0.03" and [dict(v[1]) for v in VARIANTS] == [
           {}, {"edge": .05}, {"edge": .12}, {"high": .799}, {"late": 10}, {"weights": (.7, 0., 0.)}], "the parts of the set; the variants' terms")
    # the map in force
    row = "| `a.py` | 1 | 2 | %s | `" + "0" * 64 + "` |"
    text = "**Revision string:** `%s`\n" + "\n".join("| `%s` — x | `%s` |" % kv for kv in k0.ANCHORS.items()) + "\n" + \
        "\n".join(row % s for s in ("frozen", "frozen", "tracked", "reported")) + \
        "\n**This revision's table holds %d rows — 2 `frozen`, 1 `tracked`, 1 `reported`.**\n" + ANCHOR
    least = OURS["MAP_REVISION"]
    ok([len(k0.ROW.findall(text)), len(k0.ANCHOR_ROW.findall(text % (least, 4)))] == [4, 6] and
       [map_reading(text % x)[1] for x in ((least, 4), ("2026-12-28-b", 4), ("2027-01-01-a", 4), ("2026-12-24-d", 4),
                                          ("2026-12-28-b", 5))] == [True, True, True, False, False] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(ANCHOR, ""))[1] and
       not map_reading((text % ("2026-12-28-b", 4)).replace(k0.ANCHORS["A1"], "0" * 12))[1],
       "a later map serves where it says this TZ waits, holds the anchors and counts its rows")
    # the requests, their pace, the opens, the order of the passes
    asks = [(g.KALSHI + "/markets?event_ticker=x",), (metal_url("XPDUSDT", d1),)]
    ok(all(g.policy(m, "urllib.Request", a) is None and k0.policy(g.K0_MODE[m], "urllib.Request", a, WORK) is None
           for m in ("rehearse", "frame", "census") for a in asks) and
       all(g.policy(m, "urllib.Request", a) for m in ("score", "pack", "recensus", "fingerprint", "selftest") for a in asks) and
       g.policy("census", "urllib.Request", ("https://fapi.binance.com/fapi/v1/klines",)) and
       g.policy("frame", "open", ("/var/lib/live-records/ledger.jsonl", "w", 0)) and
       g.policy("frame", "open", (was + "/run/x", "wb", 0)) and g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None,
       "the two sources asked by three modes; this TZ's tree written and no other")
    waits, clock, real = [], [0.0], k0.time.monotonic

    class Answer:
        status, headers = 200, {}
        __enter__ = lambda self: self
        __exit__ = lambda self, *a: None
        read = lambda self: b"\xff\x00"
    try:
        k0.time.monotonic = lambda: clock[0]
        net = k0.Net(sleep=lambda s: (waits.append(round(s, 2)), clock.__setitem__(0, clock[0] + s)), opener=lambda *a, **k: Answer())
        bodies = [net.get(u) for u in (asks[0][0], asks[0][0], asks[1][0], asks[1][0])]
    finally:
        k0.time.monotonic = real
    ok(waits == [0.27, 0.1] and bodies == [b"\xff\x00"] * 2 + [b"/wA="] * 2,
       "under four pages of the venue a second, ten of the metals' files, each kept as its base64: %r" % waits)
    was_state, was_floor = g.load_state, g.floor_check
    try:
        g.load_state, g.floor_check = lambda: {}, lambda: None
        gate = [says(mode_score), says(mode_pack), says(mode_frame)]
    finally:
        g.load_state, g.floor_check = was_state, was_floor
    ok(["no G-REHEARSAL or DETERMINISM PASS" in x for x in gate[:2]] == [True, True] and "no pass of rehearse" in gate[2] and
       g.NOT_BEFORE == e(2026, 12, 24, 15), "no result is read before the passes, no market of the set before the rehearsal")
    ok([len(v) for v in EXPECTED.values()] == [len(FIGURES)] * 2 and list(EXPECTED) == [EVENTS[d] for d in REH] and
       all(Fr(v[-1]) and v[0] == 15 for v in EXPECTED.values()), "two dates, five figures each")
    # the modes themselves, each under its own hooks' policy, over the same world: a rehearsal of its two events against
    # figures made by hand, the passes in their order, each writing the same bytes twice, and the pack that verify reads
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate",
             "git", "floor_check", "clock_gate", "DAYS")
    held, st, ours = {name: getattr(g, name) for name in names}, {}, (REH, EXPECTED, EMPTY_MAX)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda s: None, "label_gate": lambda s: None, "git": lambda *a, **kw: "c" * 40,
            "floor_check": lambda: None, "clock_gate": lambda: None, "DAYS": days}
    by_hand = {EVENTS[d1]: (2, 4, 1, 1, k0.fr_text(mine[d1][0][4])), EVENTS[d2]: (2, 2, 2, 1, k0.fr_text(sum(f[4] for f in mine[d2])))}
    done = []
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net = lambda: world
        globals().update(REH=days, EXPECTED=by_hand, EMPTY_MAX=0)
        for mode, fn in (("rehearse", mode_rehearse), ("frame", mode_frame), ("census", mode_census), ("recensus", g.mode_recensus),
                         ("score", mode_score), ("score", mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            doc = json.load(fh)
        ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"] and
           st["pack"]["set_sha256"] == g.sha256_file(g.RELEASE_SET) and doc["assets_n"] == len(doc["assets"]) == 7 and
           all(g.sha256_file(os.path.join(g.RELEASE_DIR, a["asset"])) == a["sha256"] for a in doc["assets"]) and
           st["census"]["fills"] == 3 and st["rehearse"]["equal"] == 10, "every pass under its own policy, the pack as verify reads it")
        globals().update(EXPECTED=dict(by_hand, **{EVENTS[d2]: (2, 2, 2, 2) + by_hand[EVENTS[d2]][-1:]}))
        world.markets[True, EVENTS[e(2026, 9, 3)]] = []
        g.REH, g.RUN, g.DAYS = root + "-reh2", root + "-run2", (d1, e(2026, 9, 3))
        wrong = says(mode_rehearse), says(mode_frame)
        globals().update(REH=days[::-1], EXPECTED=by_hand)
        g.REH = root + "-reh3"
        ok("9 of 10" in wrong[0] and "no market listed for ['2026-09-03" in wrong[1] and "10 of 10, {" in says(mode_rehearse),
           "one figure off, the two dates of the wrong halves, or one date more without a market than the run allows, is BLOCKED")
    finally:
        k0.Net = Paced
        globals().update(REH=ours[0], EXPECTED=ours[1], EMPTY_MAX=ours[2])
        for name, value in held.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(len(release_plan()) == 7 and all(x[0].startswith("tz88-") and k0._under(x[1], WORK) for x in release_plan()),
       "the Release's seven assets, each of this TZ's tree")
    shutil.rmtree(g.ST_ROOT)
    out("SELFTEST PASS: %d checks of TZ-88's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "selftest": mode_selftest,
             "rehearse": mode_rehearse, "frame": mode_frame, "census": mode_census, "recensus": g.mode_recensus,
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
