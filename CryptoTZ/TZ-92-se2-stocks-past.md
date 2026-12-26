# TZ-92 — SE2, the second gate of the daily markets on single stocks, on thirty-eight sessions of August to October no one has read: does buying the "up or down" side that the stock's own public price says is too cheap earn, held to settlement? — no money, no order

**Canonical filename:** `TZ-92-se2-stocks-past.md`. The committed file takes this name and no other.

**What it follows, and what it replaces.** SE0's gate read UNDECIDABLE on 2026-12-26 (TZ-90b): `101` purchases on dates no one had
read, `77` won, `+6.13` cents a share, t `2.128` where `2.433` was asked. TZ-90b §1.6 had fixed what follows — no order, and the rule
on paper on today's books, whose first look would come in the middle of January and whose last at the end of February. **That run
now waits behind this gate, because the same day the past books of these markets were found, from March to this week, in a public
archive whose terms allow an individual's own trading and research, six hundred files of it free** (§1.3): *where past data no one
has read can answer a question, it is read before a run into the future is awaited* (CANON, the first pages). No order follows from
the change by itself: it moves the answer from weeks to an hour.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of books no one has read.

**Required System Map revision:** `2026-12-26-c`, **or any later one** that still says `SE2's gate waits for TZ-92`; it ships
with this TZ in one upload. The map in force is asked for the anchors below, and its table is compared with the tree whole
(§0.2). **Pull request #91, TZ-90b's, is merged before this TZ runs**: its instrument stands under this one.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), each read in full: §0 and its table; §3, the code
table's rows of `research/tz56-k0-favourite.py`, `research/tz78-gf0-gas-follow.py`, `research/tz88-te0-truev.py` and
`research/tz90b-se0-stocks.py`; §5, the rows of what has been read on Polymarket's past books and of the autumn's stocks; §6, its
rows `host`, `host identity, for TZ host gates`, `the capture host's memory`, `git remote`, `disk`, `disk floors and caps, as each
code reads them`, `memory`, `sandbox limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit — destructive
actions`, `harness — background output`, the two archives' of past books and the stocks' settlement's; §7 items 77, 82, 91, 95, 118,
119, 124, 137, 138, 144, 150, 174, 228, 254, 255, 270, 290 — its part (4) — and 309 to 316; §9, the row O22.

**Host gate:** §0.3 — the capture host, for its interpreter, its forensic store and `gh`. No unit of it is read or touched,
and the Kalshi host is not reached.

**Written authorization (contract §10).** Anonymously, by the instrument's four modes that §5 names:
`files.pythonhosted.org`, one file; `gamma-api.polymarket.com` and `data.binance.vision`; GitHub's public pages, for TZ-90b's Release
and this one's proof; `git` and `gh` for the branch, its pull request and the Release. **With one key: `api.pmdata.dev`, six
hundred files at most** — the free account of the Boss's own at that archive, which trades nothing and holds no money.
No other host is asked for anything.

**The Boss's one step, before his `EXECUTE`:** he opens the free account at PMData and types its key on this host himself, into
`/root/pmdata.key`, by the paste the Architect's message carries. **No one asks him for the key; no command prints it, and it is in
no log, report, repository or chat.** The run ends with its file overwritten and gone (§9).

**Money: none. Time:** some twenty to thirty minutes of wall clock, at any hour. **No step is the Boss's** between his `EXECUTE` and
the report.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
R, K = "/root/btc-5m-twap", "/root/pmdata.key"
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open(R + "/SYSTEM-MAP.md", encoding="utf-8") as fh:
    text = fh.read()
rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", text, re.M)
why = []
if len(rev) != 1 or rev[0] < "2026-12-26-c" or "SE2's gate waits for TZ-92" not in text:
    why.append("MAP")
if not os.path.exists(R + "/research/tz90b-se0-stocks.py"):
    why.append("MERGE")
if not os.path.exists(K) or os.stat(K).st_mode & 0o077 or os.path.getsize(K) < 8:
    why.append("KEY")
if free < 6101691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 6101691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub не та версия SYSTEM-MAP.md: загрузите в корень
файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-92.»; `MERGE` — «Слейте на GitHub pull
request №91 и снова отправьте EXECUTE TZ-92.»; `KEY` — «На сервере нет ключа архива pmdata: вставьте в Termius блок с ключом из
последнего сообщения Архитектора и снова отправьте EXECUTE TZ-92.»; `ROOM` — «На сервере сейчас мало места или памяти:
отправьте EXECUTE TZ-92 через час.» Then:

```
mkdir /root/tz92-work /root/tz92-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz92-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz92-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz92-se2-stocks.py": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60",
        "research/tz90b-se0-stocks.py": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6",
        "research/tz88-te0-truev.py": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0",
        "research/tz78-gf0-gas-follow.py": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-92-se2-stocks-past.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz92-se2-stocks.py")
found = {"research/tz92-se2-stocks.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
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
| `research/tz92-se2-stocks.py`, Appendix A | 929 | 58,342 | `9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60` |
| `research/tz90b-se0-stocks.py` | 1,328 | 80,020 | `908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6` |
| `research/tz88-te0-truev.py` | 1,259 | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Five lines, or BLOCKED; the last four files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz92-work/stage/research/tz92-se2-stocks.py`, and **`I`** the same of `/root/tz92-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz92-work`, which every mode asserts. Then **B-LIBRARY**, one paste, the
Executor's attempt first, the Boss's where it is refused (§3):

```
cd /root/tz92-work && nice -n 19 /root/tz04a-env/venv/bin/python -B stage/research/tz92-se2-stocks.py library >> logs/01-library.log 2>&1; cat logs/01-library.log
```

DuckDB `2.0.1`, one wheel of `24,944,619` bytes by its SHA-256 from Python's own package index, unpacked under the work tree and
leaving with it, because the archive's files are Parquet: `LIBRARY PASS` and `exit 0`. Then `I0 selftest` into
`logs/01-selftest.log`, before its first use here (CANON PART VI, its eighth rule), whose worlds print gates of their own, some made
to differ on purpose — its last two lines decide: **`SELFTEST PASS: 31 checks`** and `exit 0`. Anything else is BLOCKED.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 against **the map in force** in
`/root/btc-5m-twap`: one revision string, `2026-12-26-c` or later; the words this TZ waits by; the six anchors, `A2`, `A4`,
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
echo "$S" | tee /root/tz92-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `6,101,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

**Memory `157,499,106` bytes available**, the loaded files' own floor, above every mode's peak — the largest read in the
Architect's session `120,676,352` bytes, the self-test's, and `119,975,936` over the double's twenty-one dates of books, the
census's (§5). **Disk `4,361,691,000` bytes free** while anything is written, the floor, and `6,101,691,000` before the run
begins, the difference this run's bound: the books, kept — `525,000,000` bytes at most, `584` of them at a hundred thousand
changes each, twice what the last dates of spring held, and nine bytes a change as in the archive's own example — as many again in
one file of them and as many in the forensic store's copy; the library, `90,000,000`; the worktree, `33,000,000`; the rest,
`42,000,000`. *This host showed `7,395,405,824` free when TZ-90b ended.* A mode begins above `5,661,691,000`, the loaded files'
own gate, and a book is asked for only while `268,435,456` bytes stand free above the floor.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-92*' 'refs/tags/tz-92*'; echo "refs exit=$?"
```

---
## 1. What is fixed, and what this run decides

Function names are Appendix A's, or a loaded file's where its name stands before them; `tz90b.` is `research/tz90b-se0-stocks.py`.

### 1.1 What stands behind it

**Polymarket lists, each session, whether a stock closes up or down on the day.** The stock's own price is public second by
second, so the chance of either answer is arithmetic at every minute: how far the price stands from yesterday's close, and how much
it still moves by today's. **A maker who is slow there sells one side under its chance**, and that takes no opinion of where the
stock goes (TZ-90 §1.1, TZ-90b §1.1).

**SE0's gate left it open.** On twenty-three even dates of April to June, read by no one before, the rule bought `101` times and won
`77`, `+6.13` cents a share after the fee, `12` of `20` dates above zero, t `2.128` against `2.433`. The odd dates that had found the
rule showed `+9.3` cents, t `2.60`. **Neither set refutes the edge, and the clean one does not prove it.**

**Beside its audit the Architect found a fault of his own, in the price and not in the market** [measured, 2026-12-26]. The rule
had taken Binance's perpetual for the stock and given it a fixed standing of five hundredths of a percent above the exchange,
measured in spring. The venue settles on the stock's last price of the session in dollars, and that has a better public twin:
**Binance's index of the stock, which is in USDT, over USDC's price in USDT.** Of the results of November and December it gives
`2,598` of `2,603` strikes and `569` of `570` "up or down" as they were paid, every miss within three hundredths of a percent of
the line; the perpetual stands fifteen hundredths above it now, not five. *So TZ-90b §1.1's words, that the autumn's money grew
less by the month, are withdrawn: it was the rule's own price that had grown wrong.*

**With the price put right, in sample, on what has been read already** — nothing here is a test:

| what | purchases | won | paid, cents | a share after the fee | dates above 0 | t |
|---|---|---|---|---|---|---|
| "up or down", the forty-four dates of April to June, on the asks that stood | `148` | `78%` | `68` | `+9.8` cents | `31` of `39` | `3.36` |
| — its odd dates | `81` | `79%` | `68` | `+10.0` | `17` of `20` | `2.46` |
| — its even dates | `67` | `78%` | `67` | `+9.7` | `14` of `19` | `2.22` |
| "up or down", 2026-11-02 to 2026-12-23, **other traders' purchases** at such prices | `105` | `77%` | `65` | `+11.7` | `23` of `32` | `3.66` |
| "close above", the same autumn, the same way | `146` | `79%` | `72` | `+6.4` | `19` of `29` | `2.14` |

The chances came true as often as they say: `78%` promised and `78%` won on the read dates, `76%` and `77%` in the autumn. On the read
dates an edge of five, six, eight or nine cents instead of seven gives `+6.8`, `+9.1`, `+13.8` and `+14.4` cents, and a purchase a
minute late `+14.3`: it hangs on none of its figures and is no race. *Other traders' purchases are no gate* (map §7 item 290 (4)):
they say the slowness was there last week, and not what a robot would have met.

**Why "up or down" alone.** The archive gives a free account six hundred files, a market's day each. On the read dates `148` purchases
came from `581` such markets, a quarter of a purchase a file, where "close above" gave one in twenty-four; and the line of an
"up or down" market is yesterday's close by the same index, so that no standing between two prices enters it at all.

### 1.2 The rule (`closes`, `tz90b.Odds`, `tz90b.asks_of`, `tz90b.purchase`)

**It is SE0's, as TZ-90b §1.2 fixed it and by the same committed functions**: the variance still to come — `0.53` of the last ten
sessions' mean, `0.29` of the session's own so far, `0.14` of its last thirty minutes', by the half hour's usual part of a day — and
Student's t with five degrees of freedom; the end of each whole minute from 10:30 to 15:50 in New York; an ask in `[0.05, 0.95]` that
stands `0.07` or more under its chance after the fee, `0.05 · a · (1 − a)`, at two whole minutes running, five shares or more at it
and no dearer ask in the three seconds after; one share, once a market and side, held to settlement. **Three things differ, each
fixed here before its data:**

1. **The market: "up or down" alone**, fifteen stocks — SE0's fourteen and SpaceX, listed since June.
2. **The price: the stock in dollars**, the close of each minute of Binance's index over USDC's of the same minute, for the price,
   for yesterday's close and for the variance (`in_dollars`). *It replaces the perpetual and its fixed standing.*
3. **A break of the record: thirty seconds** in which the archive holds no change of any of a date's fifteen books, where TZ-90b's
   had five over some seventy: fifteen books rest longer. An outage shorter than that cannot make an ask look cheap at two looks a
   minute apart. An ask is none, as before, where its book holds no change in the five minutes before the look or none in the five
   after.

### 1.3 The set, and its three sources (`SET`, `tz90b.build_frame`, `closes`, `fetch`, `replay`, `gather`)

**`38` sessions: every one from 2026-08-24 to 2026-10-15**, the latest before the autumn's dates the Architect has read. **No quote,
trade or result of these markets on them has been seen by any session,** and this is all that has been touched: this instrument's
`frame` was given their list blind — `570` markets, `15` a date, each resolved to one side, counts alone printed; the archive's
public catalogue was read, which names each market and the days it was recorded, and holds no price; and the stocks' own prices were
read from Binance, those from September on in one table of how often the chances come true — set beside no quote.

**Gamma** gives the markets and their results, `570`. **Binance's public archive** gives the prices: `80` monthly files, fifteen
stocks' index and USDC, May, June and August to October.

**PMData gives the books** — `pmdata.dev`, a record of every message of the venue's own feed since 2026-03-15, a file a market and a
day, each change with the venue's time and the recorder's. *Its terms, read by the Architect on 2026-12-26, their revision of
2026-12-09, allow a free account "personal research, analysis, and individual trading", its files on the account holder's own
servers and in his own programs, and forbid their being given to anyone.* **So the books stay on this host:** the Release carries
their names, bytes and SHA-256, the stocks' prices, the markets' results, and of each purchase its market, side, price and money —
neither when the ask stood nor how much of it, which are the archive's own figures (§3.3); the reading's arithmetic is re-derived
from public bytes, and its asks are entered as measured (CANON hard rule 16). A free account asks for files older than
twenty-one days, `600` at its start; **`584` are needed**, the rehearsal's fourteen among them, and sixteen are left for a file the
line cuts, because each one sent is charged. Each is written down as it is sent (`spent`), and none is asked for once it is kept.

**A book is replayed in the archive's own order** (`replay`): a whole book replaces what was kept, a change sets or removes one
level. The best prices are the ones the venue prints beside each change, the size at them the kept book's; the "down" side's ask is
one less the best "up" bid, at its size, as the venue matches the two. A state stands for the end of each minute by the venue's own
time. A side with no order asks a dollar and is bought by no one. **The files also hold, at their end, the word that says which side
won; no line of the instrument reads it.**

### 1.4 The reading (`tz90b.cluster`, `tz90b.reading_of`)

**SE0's, over this set: the money a share over all the purchases, its deviation taken from the dates as clusters**, `t = T √((n − 1) /
(n S))`, one look over every date. **EARN** — the t against `0` is at least the critical value for the `n` dates with a purchase,
`T_CRIT`: `2.336315997` at `38`, `2.433440212` at `20`. **NO EARN** — otherwise, where the t against one cent a share is at most its
negative. **UNDECIDABLE** — neither; and where fewer than `20` dates hold a purchase, the test not made.

**The false-reading probability is SE0's, `1/80` an answer by the t's own table, and `2` in `100` on the read dates resampled with
their mean taken out; over the two gates of this rule together, `1/40`.** It is looser than the `1/400` where money moves that is not
yet a unit's, for the reason TZ-90b §1.4 gives (CANON PART II): a false EARN opens a live unit that can lose `20` pUSD, its fixed limit,
of the `25` that lie idle since the weather robot stopped, and that unit's own purchases are read at `1/400` before anything is
added. **The level is left where it was, not moved to one that SE0's `2.128` would have passed.** Its power [modelled, `200,000`
resamplings of thirty-eight dates]: `0.76` where the truth is what the read dates showed and `0.88` where it is what the autumn did;
`0.27` and `0.35` at half of them.

### 1.5 The rehearsal

**2026-06-02, a date read already, which the PMXT archive recorded whole, in two steps.** *First the rule, without the new archive:*
the date's fourteen "up or down" markets, their asks out of TZ-90b's own Release, their prices in dollars from Binance, against
`EXPECTED` — the figures of the Architect's own program, which shares no function with the instrument:

| markets | looks | purchases | won | money, USD |
|---|---|---|---|---|
| `14` | `8,322` | `4` | `4` | `6848699/5000000` |

*Then the new archive against the old one:* the same markets' fourteen books out of PMData, look by look. **Of the looks at which the
old archive has an ask the new one has one too at nine tenths or more, and of those the two asks are equal at nine tenths or more**;
the sizes and the purchases by each are printed beside. *A look is a side's minute with an ask that counts.* **All of it, or
BLOCKED, before a book of the set is asked for.**

### 1.6 The decisions, fixed now

| `score`'s last line | what follows |
|---|---|
| **READING EARN …; THE LIVE UNIT'S TZ COMES NEXT** | SE1, the live unit, its TZ at once: this rule on today's "up or down" markets, on the Stockholm host, in the body of the weather robot that stopped — its wallet with some `25` pUSD, its key, its chat, its order path — five shares a purchase, a loss limit of `20` pUSD, its reading by dates fixed before its first order |
| **READING UNDECIDABLE …; A PAPER RUN ON TODAY'S BOOKS COMES NEXT** — the money is two cents a share or more | no order: the rule is run on paper on today's books, its gate fixed before its first date |
| **READING UNDECIDABLE …; THE ROUTE CLOSES** — less than two cents | no unit and no paper run: nothing is built on a leaning so small |
| **READING NO EARN …; THE ROUTE CLOSES** | the single stocks' daily markets are not looked at again by a chance from the stock's price |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts. TE1, GF1, GF2's gate and
the weather's paper run are moved by none of these. The parts of the set and the variants `score` prints decide nothing.

### 1.7 What this gate cannot say

**What stands on the books today:** these markets trade on the venue's new contracts since December, and a quarter of spring's
money passes through them. The live unit answers it, five shares at a time. **How many shares are to be had:** the size at the ask
is read beside each purchase, but no order of ours was there. **Whether the maker stays slow** once someone takes from him each
day. **Whether the index in dollars says these weeks' results as it said November's:** none of them may be read before the gate.
What could differ is small — an "up or down" market's line is yesterday's close by the same index, so that only a move of USDT's
own price from one close to the next could enter — and the audit reads from the Release how many of the `570` the index gives as
they were paid.

### 1.8 The outcomes of this run

| what is read | what follows |
|---|---|
| `ready=0` | nothing begins (§0.0) |
| a §0 gate FAILs | **BLOCKED**, §9 with `I0`, the key's file left |
| `B-RUN END exit=1` after an `ASSERT` that names `HTTP 401` | the Executor gives the Boss this line — «Архив не принял ключ: откройте pmdata.dev/app, скопируйте ключ целиком, вставьте в Termius блок с ключом из последнего сообщения Архитектора ещё раз и напишите сюда: ключ введён.» — and runs the block again on his word, twice at most; then **BLOCKED** |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable`, the bytes free, `no reply in` or `not whole in` | the block again after an hour, twice at most — `sleep 3600;` and the block unchanged, one background command: every mode goes on from what it kept; then **BLOCKED** |
| `B-RUN END exit=1` after any other line, `HTTP 403`, `HTTP 429` and `files sent` among them | **BLOCKED**, the line quoted; no result is set beside a price; the books kept stay for the TZ that follows (§9) |
| B-RUN's process ends without its `END` line, as at the harness's limit | the block again, unchanged, three times at most: it goes on from the books it kept |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz92-se2-stocks.py`, new, byte for byte Appendix A, on branch `tz-92-se2-stocks-past`, then a pull request. Not
   merged by the Executor.
2. `CryptoReports/TZ-92-se2-stocks-past-report.md` — straight to `main`, in one commit. **The one path pushed to `main`,
   and the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-92-se2-inputs` at the instrument's commit**, published and not the latest, its six assets — **the named exemption to
items 5 and 6:** they carry the set's results and the rule's purchases, because a reading's inputs leave the host with it (CANON
hard rule 16), and none of the archive's books, because its terms forbid it (§1.3).

**Host paths it may write:** `/root/tz92-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Removed, under §3.2
and §9 alone:** `/root/tz92-work/` with its worktree, the directories `I scratch` names earlier, and **`/root/pmdata.key`**, the
Boss's own, overwritten first.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written**: the instrument's hooks refuse it. Named
   exemptions, shell reads alone: §0.3's `df`, `find` and `grep -c` of the recorder's store.
3. No unit is started, stopped, enabled, disabled or changed. No account, package or setting of the host is
   changed: DuckDB is unpacked inside the work tree and is on no path of the host's. No other host is reached. **The key's file is
   read by the instrument alone** — §0.0's and §9's reads are of its mode, size and absence — **and what it holds is printed,
   copied, hashed and sent nowhere but in the header of a request to `api.pmdata.dev`.**
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No page or file of any source is asked by hand**, and no second account is opened for more files.
5. **No result of the set is put beside a price before its files are on disk under the SHA-256 `state.json` records,
   the rehearsal and the rebuild have passed, and the instrument's commit is on `origin`** — `score` asserts all of it
   (`tz78.label_gate`). **No price, state or result of a single market of the set is printed** but in `score`'s own lines,
   sums over a date or the set. This binds the Executor's own reads (map §7 item 118): no file under `l2/`, `run/`, `recensus/`,
   `rehearsal/` or `release/`, nor `tz92-books.tar`, is printed by any command but the instrument's modes and `sha256sum`, `stat`,
   `wc` and `du`.
6. Nothing is pushed to `main` except the report; no dataset, archive or binary enters git history; **no book of the archive's leaves
   this host by any way.**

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
git -C /root/btc-5m-twap worktree add -b tz-92-se2-stocks-past /root/tz92-work/wt origin/main
install -m 0644 /root/tz92-work/stage/research/tz92-se2-stocks.py /root/tz92-work/wt/research/tz92-se2-stocks.py
git -C /root/tz92-work/wt add research/tz92-se2-stocks.py
(cd /root/tz92-work/wt && sha256sum research/tz92-se2-stocks.py research/tz90b-se0-stocks.py research/tz88-te0-truev.py research/tz78-gf0-gas-follow.py research/tz56-k0-favourite.py)
git -C /root/tz92-work/wt commit -m "TZ-92: SE2's gate - the daily up-or-down markets on single stocks against the stocks' own prices in dollars, August to October - research/tz92-se2-stocks.py"
git -C /root/tz92-work/wt diff --numstat origin/main HEAD
git -C /root/tz92-work/wt push -u origin tz-92-se2-stocks-past; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-92-se2-stocks-past
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's five hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz92-work/wt && { gh pr create --base main --head tz-92-se2-stocks-past --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The new pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`.**

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz92-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz92-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz92-se2-stocks.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the rehearsal, the books, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz92-work && { s=0; for m in rehearse frame census recensus score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz92-se2-stocks.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 60 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`rehearse`** (G-REHEARSAL) — the key's file, the read date's markets, Binance's `80` files, read once for both sets, TZ-90b's two
  assets by their SHA-256, gone again once read; §1.5's five figures; then the archive's fourteen books of that date against them.
- **`frame`** (G-FRAME) — the `38` dates' markets, counted by date and by the reason one is no row; no price or result printed.
- **`census`** (G-CENSUS) — the set's books, a line a date with its bytes, its seconds and the files spent, then the rule's purchases
  and the archive's breaks by date, free of results. **At least `541` of the `570` books, and `12` of each date's fifteen**, or
  BLOCKED; a run ended early goes on from the books it kept. *Its last line, TZ-90b's own, says "every hour of the archive": here a
  date is one.*
- **`recensus`** (DETERMINISM; TZ-78's mode over `tz90b.build_frame` and `tz90b.census`) — both files again from what was kept
  alone, `2 of 2`.
- **`score`**, twice — `tz78.label_gate`, the dates' lines, the parts and the variants, which decide nothing, the look and
  **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — `KEPT`, the books as one file, `tz92-books.tar`, for this host alone; the Release's six assets, their bytes and
  SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz92-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-92-se2-stocks-past | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-92-se2-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-92 SE2, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-92-se2-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz92-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 6 of 6 … G-DOWNLOAD PASS: 6 of 6 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-92*' 'refs/tags/tz-92*'` into `logs/35-refs.log`.

---
## 4. The gates

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's five lines; `LIBRARY PASS`; `SELFTEST PASS`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | `5 of 5` figures equal, and the two archives agree | `logs/33-run.log` |
| **G-FRAME** | markets listed for each of the `38` dates | the same |
| **G-CENSUS** | every market of the frame read, `541` books of the `570` and `12` of each date's | the same |
| **DETERMINISM** | `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | §1.4's — EARN, NO EARN or UNDECIDABLE, each a valid result | `score`'s lines `LOOK …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `6 of 6` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A loads TZ-90b's committed instrument by its SHA-256, which loads the three under it by theirs, and gives them this TZ's
tree, branch, tag, number, dates, series and critical values. **The chance, the asks, the purchase, the census, the reading and
every mode but `rehearse`, `pack` and the self-test are the loaded files' own**; what is new is the price in dollars, the
archive's books and how they are asked for, kept and replayed, the rehearsal, and a Release that holds none of them. It stands on
the standard library and DuckDB. **Four modes ask a source:** `library`, `rehearse`, `frame` and `census`, and `verify` GitHub; no
other may.

**Its self-test, `31` checks, no request:** the set, the series, the quota and the critical values; the index over USDC's close;
the key — absent, open to others, sent with each asking and in no word printed; a book whole, cut, late, absent, refused, and one
more than the account is given; a book replayed by hand — both sides, a whole book over an old one, a level gone, two changes of
one millisecond, the dearest ask of the look, a side with no order; two archives compared; and every mode under its own hooks over
a world of two dates and one read before, its purchases, its break and its five asked files by hand, and what is told of a
purchase. **`39` defects put back one at a time each fail it.**

**What the Architect ran before sending it:**

- **The rehearsal's first step from the sources themselves**, on 2026-12-26: fourteen markets, `80` of Binance's files, TZ-90b's Release
  — `5 of 5` figures equal to his own program's; and then the archive itself, asked with a key made up: `ASSERT BLOCKED:
  api.pmdata.dev answers HTTP 401`.
- **The archive's own example** — a public file, `77,239` rows of one book of 2026-09-01, in the very form of the paid ones — by this
  reader and by a second program that starts each minute anew from the last whole book before it: `26` states of `26` equal, each in
  its two prices, its size, its dearest ask and its count of changes.
- **The set's list, blind:** `570` markets, `15` a date, none left out, every slug the archive's catalogue's, every one of them recorded
  there on its date with "Up" as its first side, and a chance for each.
- **The whole run on a double of the host** — a checkout, an origin and a store of its own at the host's paths, Python `3.12.3`,
  GitHub's API, its downloads and `gh` stood in, and the archive's host too — **with the twenty-one odd dates of spring, read
  already, in the set's place, their books drawn from the PMXT archive's rows and laid in this archive's form:** every block, from
  `ready=1` to `tz92-work exit=1` and `key exit=1`, but one removal (§10, C9). On the rehearsal's date the two archives held an
  ask at the same `8,962` looks and the same ask at `8,959`; a server's `503` and a book cut in half were each asked for again;
  then `277` markets, `274` books of some `30,000` changes each, `188,594` states, `147,612` looks, and **`83` purchases, each one
  his own program's — the same side, minute, ask, size, chance and result — `+9.62` cents, t `2.317133`, to the last figure.**
  B-RUN, ended by force amid the books, was run again unchanged, asked for what it lacked alone, and wrote the same census, score
  and file of books byte for byte. `DETERMINISM PASS`, every second run `unchanged`; `6 of 6` assets up and down; `RECLAIM PASS`.
  *Its reading there, UNDECIDABLE at `20` dates, is spring's own, in sample: it says nothing of the set.* And the refusals:
  `ready=0` where the key's file does not stand, and a work tree that stands already.

**What could not be tried here is one thing: a stock's book out of the archive**, because the key is the Boss's. The rehearsal
tries it on this host first, on a date read already and against another archive's record of the same books, and a book once sent is
kept, so that a fault found there costs no second file.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `library`, `selftest`, `fingerprint`, `number` | `1`, `25` MB | under 2 min |
| `rehearse` | `15` of Gamma's, `80` of Binance's, `2` of GitHub's, `14` books | under 3 min |
| `frame` | `30` of Gamma's | under 1 min |
| `census` | `570` books, `180` to `515` MB | 5 to 15 min, by a second a file asked and a third of a second a book of `77,239` rows read |
| `recensus`, `score` ×2, `pack` ×2 | 0 | under 3 min in all |
| `verify` | 2 API, 6 downloads | under 2 min; the assets under `5,000,000` bytes |

No check reaches `3,600` s of compute.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; five lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | B-LIBRARY, `I0 selftest` | `LIBRARY PASS`; `31` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision …; anchors 6 of 6, 4 re-derived; … rows, frozen N of N equal`, the revision `2026-12-26-c` or later | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's five hashes; one file on the branch, its line count and `0`; the pull request opened | yes |
| V6 | B-RUN | every gate of §4's from G-REHEARSAL to DETERMINISM PASS, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s dates | `38` lines, in date order, each with its purchases | read |
| V8 | §3.4 | `upload exit=0`; `6 of 6` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `157,499,106`; `refused by the hooks 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz92-work exit=1`; `key exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.6; the
purchases, how many won, their money a share and the dates above zero; his next action, which is to send the Architect
`DONE TZ-92` and no report (CANON PART III). In `## 2. Measurements`: the rehearsal's lines, the frame's, the books' and the
census's by date, and `score`'s every line, whole, the barred under their own heading; the SHA-256 of `run/census-kalshi.jsonl`,
as `census` wrote it, and `pack`'s line `KEPT`: named here, they are what makes the reclaim keep the purchases' own times and
sizes, and the books, on this host. In `## 4. Gate`: §4's table filled from the logs, and **§1.8's row the run took**. Every
figure is quoted from a line the instrument printed (map §7 item 82). **The key is named by its file's path alone.**

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-92-se2-stocks-past-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites, `tz92-books.tar` and `run/census-kalshi.jsonl` among them.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz92-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz92-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz92-se2-stocks.py reclaim /root/tz92-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold — the books among
   them, which no Release may hold — and every file under `logs/`, copied into `/root/btc-forensics/` as `tz92-work--<path with /
   as -->` by exclusive create, its hash checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its
   output is not filtered** (map §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz92-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz92-work/wt && rm -rf /root/tz92-work && test -e /root/tz92-work; echo "tz92-work exit=$?"; shred -u /root/pmdata.key; test -e /root/pmdata.key; echo "key exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz92-work exit=1`; `key exit=1`, the key's file overwritten and gone; and the worktree list holds the primary checkout and
   `/root/btc-recorder-svc` alone, map §3's two.
   **On a BLOCK the books and the key are the next TZ's:** `pack` has not run, so before B-RECLAIM the Executor names in the
   report's draft the SHA-256 of every file under `/root/tz92-work/l2/` — `find /root/tz92-work/l2 -type f -exec sha256sum {} +`, into
   `logs/` — and of `/root/tz92-work/spent.jsonl`, and in B-RECLAIM-OWN leaves out the words from `shred` to `key exit=$?";`.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---
## 10. Pre-send checks

Performed by the Architect on 2026-12-26 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-25-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-92-se2-stocks-past.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of the map's table, `126` rows on revision `2026-12-26-c`, read by `fingerprint`; `research/tz90b-se0-stocks.py`, `research/tz88-te0-truev.py`, `research/tz78-gf0-gas-follow.py` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes; `research/tz92-se2-stocks.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's thirteen modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `lib/`, `closes.jsonl.gz`, `old/`, `l2/`, `spent.jsonl`, `run/`, `recensus/`, `rehearsal/`, `release/`, `tz92-books.tar` and the state's files; the forensic copies; the branch, its pull request, the Release and the report; the key's file, read and at the end destroyed. **Intersections by path:** item 2 — §0.3's shell reads, named; item 3 — the key's file, named; item 6 — the report alone on `main`. **By content class:** prices, states and results enter `old/`, `run/`, `recensus/`, `rehearsal/` and `release/`, books `l2/` and the tar — items 5 and 6, the Release their named exemption, and it was read asset by asset on the double: the markets as Gamma lists them with their results, the stocks' prices, the books' names, bytes and hashes, the score and the rehearsal's counts, no time a purchase was made at and no size but a median; the key — no log, asset, state's file or forensic copy of the double's run holds it, `grep` over all of them; an error of the reader's, which could quote a book — `read_market` strikes its digits out; `frame` prints counts, `census` counts, bytes, seconds and the archive's breaks, `score` sums over a date or the set |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** the revision's least value, the anchors and the count sentence's form — map §0; `31612203008` and `e3975b5d…` — map §6; the four loaded files' hashes — map §0; the memory's floor and a mode's gate — TZ-78's instrument; TZ-90b's two assets, their bytes and SHA-256 — its report and its Release; `7,395,405,824` — its report. **Computed by code independent of the code under test:** §0.1's row of Appendix A — `hashlib` over the appendix as §0.1's own script extracts it; `EXPECTED`'s five figures — the Architect's own program over the PMXT archive's rows, Binance's files and Gamma's listing, no function of the instrument's in it; the self-test's worlds — by hand; `T_CRIT`'s `19` values — `mpmath` at `40` digits again, `19` of `19`, rounded up; the powers — `numpy`'s resamplings of the read dates and of the autumn's; the wheel's bytes and SHA-256 — Python's package index. **Terms, fixed and expected of nothing:** `541`, `12`, nine tenths, thirty seconds, twenty dates. **No expectation depends on a quantity this TZ measures:** the set's books, breaks, purchases and money are read, none expected |
| **C3** | shape of every diff | `research/tz92-se2-stocks.py` and the report — new, each absent at `d862894` and at PR #91's head `742122b`: replaced lines none; no committed file is changed |
| **C4** | cost of every check | At the upper bound, `584` books of a hundred thousand changes each: `584` s asked at a second a file, `260` s read at the third of a second that `77,239` rows took; on the double `274` books of `8,121,108` changes in all took `57` s of `census`, twenty of them the waits after two made faults, the largest book of them `201,679` changes. `recensus`, `score` ×2 and `pack` ×2 — `3` s there, under `10` at the bound. **Peaks at that bound:** `120,676,352` bytes the self-test, `119,975,936` `census`, `113,360,896` `rehearse`, `91,058,176` `library`, under `63,000,000` every other, the double's largest book, twice the bound, among those read: none is held whole; the floor is `157,499,106`. **The bounds that stop early:** the quota, `600` = `570` + `14` + `16`; five tries a file, `130` s of waits at most; none projects a time, because a run ended by the harness goes on from what it kept. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived by a script over the assembled file: `13` shell blocks; `5` files staged and `5` rows of §0.1's table; `8` steps of B-RUN over `6` modes; `38` sessions, 2026-08-24 to 2026-10-15, times `15` stocks, `570`, and `14` make `584`, `16` under `600`; `80` files of Binance's, five months of fifteen stocks and USDC; `30` of Gamma's pages at twenty-five events; `19` critical values; `6` assets; `6` conditions of §0.3; `5` figures of §1.5; `4` decisions of §1.6, `7` rows of §1.8 and `7` of §4, `10` checks of §7; `31` calls of the self-test's `ok`, `39` defects; `13` modes; `4` words of §0.0. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` — each mode's own process; `MemAvailable` and free space — the capture host; the look — every purchase of the rule on every date of the set, the dates that hold one as clusters; the rehearsal's five figures — the fourteen markets of 2026-06-02, over the PMXT archive's books; its agreement — the looks of those markets' twenty-eight sides at which that archive holds an ask; `breaks` and `unrecorded_s` — a date's looks, from the first to three seconds after the last, over the changes of its own fifteen markets; the barred parts — the purchases each names, under the rule; the barred variants — every date of the set, under the term each names; §1.1's table — the dates each row names, those with a purchase as clusters; its `2,598` of `2,603` and `569` of `570` — every resolved market of the two kinds and the fifteen stocks, 2026-11-02 to 2026-12-24; §1.4's powers — thirty-eight dates drawn from the `44` read ones, and from the autumn's |
| **C7** | every signature and every behaviour | **Read at `742122b`, which PR #91 merges, `research/tz90b-se0-stocks.py`:** `def closes_of(path, stock)` (205), "a minute with no candle at the close before it"; `class Odds` (266), whose `above` takes for an "up or down" market `self.previous(stock, d)` and no `BASIS`; `def stretches(spans)` (352), `a - got[-1][1] < BREAK_MS`; `def asks_of(by_u, d, ends)` (460), `u - ask[1] <= STALE_M and goes_on and not since(ask[2])`; `def purchase(chance, asks, edge=EDGE, …)` (494), `if holds(k - 1) and holds(k) and there(k)`; `def build_frame(days, _lo, _hi, src, path)` (555); `def census(frame_path, _src, out_path)` (593), which reads `HOURS`, `BREAK_MS` through `stretches`, and `closes(live=False)` by their names in that file, where this one puts its own; `def cluster(by_day)` (664); `def reading_of(by_day)` (681), `total * total * (n - 1) >= c * c * n * squares`, and `if n >= MIN_DATES`; `def mode_census()` (815), `sm["files"] == len(SET) * len(HOURS)`, `38` here. **At `d862894`, `research/tz78-gf0-gas-follow.py`:** `def mode_recensus()` (880), `assert ok == 2`; `def label_gate(st)` (900), `assert "rehearse" in st and "recensus" in st` and `assert remote == [head] and mine == committed`. **`research/tz88-te0-truev.py`:** `def map_reading(text)` (577), `rev[0] >= OURS["MAP_REVISION"] and ANCHOR in text`; `def mode_fingerprint()` (590), `assert got == want` for every `frozen` row. **`research/tz56-k0-favourite.py`:** `def write_once(path, data)` (296), `def finish_once(tmp, path)` (308), a second run asserting the first's bytes; `def mode_verify()` (1687), `assert ok_api == n and ok_dl == n and not beyond and tag_ok`; `def mode_reclaim(trees)` (1779), exclusive creates, `R release` for what the Release holds, `assert free - size >= DISK_FLOOR` before each copy. **PMData's own pages, read on 2026-12-26:** the address of a file, the header `api_key`, the rows' order, what is charged and what is not, the free account's files and their age, the answers `401`, `403`, `404` and `429`, and §6 of its terms, from which §1.3 quotes one phrase |
| **C8** | every cross-reference | Every map row and item the header names read on revision `2026-12-26-c`, 315 and 316 written with it; contract §1, §2, §4, §5, §8 to §10; CANON's first pages, §1.3 and §1.12, hard rules 2, 4, 5, 8, 11, 13, 15, 16 and 17, PART II, PART III and PART VI; TZ-90 §1.1; TZ-90b §1.1, §1.2, §1.4 and §1.6. **CANON §1.12 and PART II's SE track carry TZ-90's figures and its perpetual,** which later verdicts moved: the map's row O22 is in force (the CANON's first lines). **Duties discharged (CANON PART VI's fifth rule):** item 315 — a price that stands for a settlement's is measured against results of the season it is used in: §1.1, for November and December; of the set's own weeks no result may be read before the gate, so §1.7 says what is left open and how the audit reads it from the Release; item 313 — every source of the run given to the instrument blind before it is sent, but the books, which take the key: §5 and the list below; item 311 — a quote counted only while the recorder recorded its book: §1.2 (3); item 290 (4) — the gate counts the asks displayed at the rule's own instants: §1.2; item 255 — dates as units: §1.4; item 309 — the books placed by the venue's own time: §1.3, the self-test's first defect; item 270 — `reclaim`'s log beside the tree: §9; item 254 — no block waits in the foreground: §1.8 and §3.3; item 124 — every paste appends under a `date -u` line. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` `4.1.0` over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` over every shell block — no finding. **On a double of the host, every block verbatim, in the order of this text, with the double's own instrument, which differs from the sent one in its dates, its months, its two least counts of books and its self-test, one printed line there — the sent file's own was run apart (§5):** §0.0's read — `ready=0 KEY` without the key's file and `ready=1` with it, `mkdir` `exit=0` and, a second time, `exit=1`; §0.1 — five lines, `LIBRARY PASS`; §0.3 to §0.5; §3.1 — five hashes, one file, `push exit=0`, `pr exit=0`; `scratch`; B-RUN — `exit=0 at pack`; B-UPLOAD — `upload exit=0`; `verify` — `6 of 6`, `6 of 6`, `G-TAG PASS`; §3.5; B-RECLAIM — `RECLAIM PASS`, `reclaim exit=0`; B-RECLAIM-OWN — `tz92-work exit=1`, `key exit=1`. **This file itself, as sent, with the map as sent, on the same double:** §0.0, §0.1, `library`, `selftest` — `31` checks, `exit 0` — `fingerprint` — `123 of 123` — `number` and §0.5's read. **Unrun: one block, B-RECLAIM-SCRATCH**, because this session refuses a removal whose target is a variable; it is TZ-90b's word for word but for the two names of the tree and the instrument, compared by hash, and that one ran on the host at 07:05 UTC the same day, `earlier: 2`, each `exit=1`. The Boss's paste of the key was tried on a terminal of its own: the key in no line shown and in no history, its file `600`; and the sent file's `rehearse` was run there over the live sources with the archive's host stood in: a wrong key, `ASSERT BLOCKED: api.pmdata.dev answers HTTP 401`; the right one after it, `G-REHEARSAL PASS`, one book of the fourteen asked for twice, the one the stand-in had cut |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule 13):
**(1)** a stock's book out of PMData's archive, which takes the Boss's key — `rehearse`, which reads fourteen of a date read
already and sets them beside another archive's record of the same books before one of the set is asked for; **(2)** the archive,
Gamma, Binance and Python's package index as the capture host reaches them — `library` and `rehearse`; **(3)** what the set's own
books say, which no session may read before this file is on `main` — `score` alone, once every gate before it has passed; **(4)**
the map in force — §0.0's `MAP`, and `fingerprint`; **(5)** the host's room and memory — §0.0, §0.3 and `fetch`'s own read before
each book; **(6)** GitHub's own API, which refuses this session — §4's last row; **(7)** whether the classifier lets the Executor
run a B- block — §3's paste.

---
## Appendix A — `research/tz92-se2-stocks.py`

```python file=research/tz92-se2-stocks.py
#!/usr/bin/env python3
"""TZ-92 - SE2's gate: in Polymarket's daily "up or down" markets on single stocks, does buying the side whose displayed ask
stands seven cents or more under the chance that the stock's own public price gives it, held to settlement, earn after the
taker's fee? One look over the thirty-eight sessions of 2026-08-24 to 2026-10-15, whose quotes, trades and results no one had
read when this file was committed. The quotes are PMData's record of every change of every book, read under the Boss's own key
and its personal licence, and never published; the stock's price is Binance's index of it, in dollars, minute by minute.

    fingerprint     contract section 1 steps 3 and 4, asserted, against the map in force
    number          CANON hard rule 2, of the number TZ-92
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    library         DuckDB's wheel by its SHA-256, unpacked in the work tree: the archive's files are Parquet
    selftest        this file's checks; no request
    rehearse        a date read already: TZ-90b's own books against the Architect's figures, then PMData's against them
    frame census    the set's markets; then their books and the rule's purchases, free of results (G-FRAME, G-CENSUS)
    recensus        both again from what the run kept, byte for byte (DETERMINISM)
    score           the reading; a second run writes the same bytes
    pack            the Release's set, no book of the archive's in it; and the books as one file, for this host alone
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: files.pythonhosted.org in library; gamma-api.polymarket.com, data.binance.vision, api.pmdata.dev - the one asked with
the key, six hundred files at most - and TZ-90b's Release at GitHub in rehearse, frame and census; GitHub's in verify; git
against origin. It writes under /root/tz92-work/ and, in reclaim, new files in /root/btc-forensics/. The key is read from
/root/pmdata.key, sent to its own host alone and written nowhere. Exit 0: every assert of the mode held. Exit 1: one failed.

The rule, the chance, the census, the reading and the modes are the committed research/tz90b-se0-stocks.py's, loaded by its
SHA-256 and executed as they stand. Written for CryptoTZ/TZ-92-se2-stocks-past.md; the TZ is the specification.
"""

import collections
import gzip
import hashlib
import http.client
import io
import json
import os
import re
import resource
import shutil
import sys
import tarfile
import time
import types
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz92: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz92-se2-stocks.py"
SE0 = ("tz90b-se0-stocks.py", "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6")
WORK = "/root/tz92-work"


def load():
    """TZ-90b's committed instrument, executed from the very bytes whose SHA-256 is asserted; it loads the three under it so."""
    path = os.path.join(HERE, SE0[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == SE0[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, SE0[1])
    mod = types.ModuleType("tz90b")
    mod.__file__ = path
    sys.modules["tz90b"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


s = load()
t, g, k0, out, was, DAY = s.t, s.g, s.k0, s.out, s.WORK, s.DAY

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

t.ANCHOR = "SE2's gate waits for TZ-92"      # the words of the map in force that say this TZ has not run
_day = lambda x: t.dates_of(x)[0]
_shut = t.dates_of("MAY 25 SEP 7")           # the exchange's holidays inside the two spans
SESSIONS = tuple(d for a, b in (("MAY 11", "JUN 2"), ("AUG 3", "OCT 15")) for d in range(_day(a), _day(b) + DAY, DAY)
                 if time.gmtime(d).tm_wday < 5 and d not in _shut)
SET = tuple(d for d in SESSIONS if d >= _day("AUG 24"))       # the latest thirty-eight sessions no one has read
REH = (_day("JUN 2"),)                       # read already (map section 5): the PMXT archive recorded it whole
SERIES = tuple(x for x in s.SERIES if "strikes" not in x[1]) + (("11979", "spcx-daily-up-or-down", "SPCX"),)
STOCKS = tuple(sorted(y for _n, _s, y in SERIES))
MONTHS = ("05", "06", "08", "09", "10")
HOURS = (0,)                                 # a date's states stand in one file: a market's day is one file of the archive's
PMDATA, KEY = "api.pmdata.dev", "/root/pmdata.key"
QUOTA = 600                                  # files the archive sends a free account at its start, a second asking charged too
REFUSALS = {401: "the key is not one of the archive's", 403: "the account may not ask for this file",
            429: "the account's downloads are used up"}
BREAK_MS = 30000                             # with no change of any of a date's fifteen books for so long the archive broke off
HELD_MIN, DATE_MIN = 541, 12                 # books of the set's 570, and of each date's 15, that the census asks for
MIN_DATES = 20                               # dates with a purchase: fewer is UNDECIDABLE, the test not made
# the one-sided critical t at 1/80 for 20 to 38 dates, their degrees of freedom one less; the tails at most 1/80
T_CRIT = dict(enumerate("2.433440212 2.423116540 2.413845017 2.405472747 2.397875065 2.390949316 2.384610201 2.378786267 "
                        "2.373417201 2.368451750 2.363846074 2.359562459 2.355568283 2.351835181 2.348338378 2.345056135 "
                        "2.341969300 2.339060933 2.336315997".split(), 20))
# the rehearsal: TZ-90b's Release, the PMXT archive's books of the date; the figures by the Architect's own program over it
OLD = "https://github.com/seahomebatumi-ai/btc-5m-twap/releases/download/tz-90b-se0-inputs/"
OLD_FRAME = ("tz90b-frame.jsonl.gz", 216166, "c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb")
OLD_STATES = ("tz90b-states.jsonl.gz", 13939622, "d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e")
OLD_BREAK_MS = s.BREAK_MS
FIGURES = ("markets", "looks", "purchases", "won", "money")
EXPECTED = (14, 8322, 4, 4, "6848699/5000000")
AGREE = Fr(9, 10)                            # of the old looks, those PMData has an ask at too; of those, the asks equal
L2, SPENT, OLD_ROOT = WORK + "/l2", WORK + "/spent.jsonl", WORK + "/old"

# ---- TZ-90b's instrument and the three under it, pointed at this TZ ---------------------------------------------------


def moved(value):
    """A path of TZ-90b's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


SOURCES = (s.GAMMA, s.BINANCE, PMDATA) + g.GH_HOSTS
OURS = dict(s.OURS, UA="btc-5m-twap-tz92", HEADERS=dict(g.HEADERS, **{"User-Agent": "btc-5m-twap-tz92"}), NUMBER="TZ-92-",
            OWN_TZ="CryptoTZ/TZ-92-se2-stocks-past.md", BRANCH="tz-92-se2-stocks-past", TAG="tz-92-se2-inputs",
            MAP_REVISION="2026-12-26-c", PYFILE=PYFILE, DAYS=SET, HOSTS=SOURCES + (s.PYPI,),
            NET={**s.OURS["NET"], "rehearse": SOURCES, "frame": SOURCES, "census": SOURCES})
for _module in (g, k0, s):
    for _name, _value in list(vars(_module).items()):
        if moved(_value) != _value:
            setattr(_module, _name, moved(_value))
for _name, _value in list(g.K0_SET.items()):
    g.K0_SET[_name] = moved(_value)
t.settle(OURS)
t.OURS = s.OURS = OURS
_terms = {"SET": SET, "REH": REH, "SESSIONS": SESSIONS, "SERIES": SERIES, "STOCKS": STOCKS, "MONTHS": MONTHS, "HOURS": HOURS,
          "BREAK_MS": BREAK_MS, "MIN_DATES": MIN_DATES, "T_CRIT": T_CRIT}
vars(s).update(_terms)
OPEN_M, MINUTES, FIRST, LAST = s.OPEN_M, s.MINUTES, s.FIRST, s.LAST


# ---- the stock's own price, in dollars (TZ-92 section 1.2) ------------------------------------------------------------


def price_url(what, month):
    kind = "spot/monthly/klines" if what == "USDC" else "futures/um/monthly/indexPriceKlines"
    return "https://%s/data/%s/%sUSDT/1m/%sUSDT-1m-2026-%s.zip" % (s.BINANCE, kind, what, what, month)


def usdc_of(path):
    """A month's file of USDC's price in USDT: {the minute: its close}. Its instants are microseconds, the index's milliseconds."""
    with zipfile.ZipFile(path) as z:
        assert len(z.namelist()) == 1, "a file of %d members" % len(z.namelist())
        rows = [x.split(b",") for x in z.read(z.namelist()[0]).splitlines()]
    return {int(f[0]) // 60000000: float(f[4]) for f in rows if f[0].isdigit()}


def in_dollars(rows, usdc):
    """Sessions of the index's closes, which are in USDT, over USDC's close of the same minute, a minute with none at the last
    before it: the stock's price in dollars, to a millionth. Pure."""
    got = []
    for r in rows:
        first = r["day"] // 60 + OPEN_M
        rate, c = next(usdc[m] for m in range(first, first - 1440, -1) if m in usdc), []
        for k, v in enumerate(r["c"]):
            rate = usdc.get(first + k, rate)
            c.append(round(v / rate, 6))
        got.append(dict(r, c=c))
    return got


def closes(live=True):
    """Every stock's sessions in dollars, read once from Binance's archive and kept with the address, bytes and SHA-256 of each
    file they came from: {(stock, day): [390 closes]}."""
    if not os.path.exists(s.CLOSES):
        assert live, "BLOCKED: %s is not kept" % s.CLOSES
        lines, zpath, usdc = [], WORK + "/month.zip", None
        for m in MONTHS:
            for y in ("USDC",) + STOCKS:
                got = s.grab(price_url(y, m), zpath)
                lines.append({"url": price_url(y, m), "bytes": got and got[0], "sha256": got and got[1]})
                assert got or y != "USDC", "BLOCKED: no file of USDC's price in 2026-%s" % m
                if y == "USDC":
                    usdc = usdc_of(zpath)
                elif got:
                    lines += in_dollars(s.closes_of(zpath, y), usdc)
                if got:
                    os.remove(zpath)
        s.write_gz(s.CLOSES, lines)
    lines = s.read_gz(s.CLOSES)
    files = [x for x in lines if "url" in x]
    out("closes: %d files of Binance's minutes, %d absent; %d sessions of %d stocks; sha256 %s" % (
        len(files), sum(x["sha256"] is None for x in files), len(lines) - len(files), len(STOCKS), g.sha256_file(s.CLOSES)))
    return {(x["stock"], x["day"]): x["c"] for x in lines if "url" not in x}


# ---- the archive's books (TZ-92 section 1.3) --------------------------------------------------------------------------


def the_key():
    """The archive's key, from the file the Boss typed it into: his alone to read, and named in no message."""
    assert os.path.exists(KEY), "BLOCKED: %s does not stand" % KEY
    assert not os.stat(KEY).st_mode & 0o077, "BLOCKED: %s may be read by others" % KEY
    with open(KEY, encoding="ascii") as fh:
        key = fh.read().strip()
    assert re.fullmatch(r"[!-~]{8,512}", key), "BLOCKED: %s holds no key" % KEY
    return key


def l2_url(d, slug):
    return "https://%s/v1/polymarket/l2/%s/%s.parquet" % (PMDATA, time.strftime("%Y/%m/%d", time.gmtime(d)), slug)


def spent():
    """Files the archive has sent this run, every one of them charged."""
    if not os.path.exists(SPENT):
        return 0
    with open(SPENT, "rb") as fh:
        return sum(1 for _ in fh)


def fetch(d, slug, dest, tries=5, sleep=time.sleep):
    """One market's book of one day, whole, onto the disk: (its bytes, its SHA-256), or None where the archive has none. A file
    sent is written down as spent before its body is read; a refusal that asking again cannot mend is BLOCKED at once."""
    url, why = l2_url(d, slug), None
    for n in range(1, tries + 1):
        assert spent() < QUOTA, "BLOCKED: %d files sent, all that the free account is given" % spent()
        assert k0.free_bytes() >= k0.DISK_FLOOR + (1 << 28), "BLOCKED: %d bytes free" % k0.free_bytes()
        try:
            asked = urllib.request.Request(url, headers={"User-Agent": OURS["UA"], "api_key": the_key()})
            with urllib.request.urlopen(asked, timeout=120) as r:
                with open(SPENT, "a", encoding="ascii") as fh:
                    fh.write(json.dumps({"at": g.utc(time.time()), "url": url}) + "\n")
                want, body = r.headers.get("Content-Length"), r.read()
            if want in (None, str(len(body))) and len(body) > 8 and body[:4] == body[-4:] == b"PAR1":
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                k0.write_atomic(dest, body)
                return len(body), g.sha256_bytes(body)
            why = "%d bytes of %s, no whole file" % (len(body), want)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            assert e.code not in REFUSALS, "BLOCKED: %s answers HTTP %d: %s" % (PMDATA, e.code, REFUSALS[e.code])
            why = "HTTP %d" % e.code
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, ConnectionError, OSError) as e:
            why = type(e).__name__
        out("%s: %s, try %d of %d" % (slug, why, n, tries))
        sleep(min(60, 5 * 2 ** n))
    raise AssertionError("BLOCKED: %s of %s: not whole in %d tries" % (slug, g.iso(d)[:10], tries))


# the changes of one book in the archive's own order, which it says is the order to replay them in; never a market's result
ROWS_SQL = """
select file_row_number, epoch_ms(timestamp), epoch_ms(local_timestamp) - epoch_ms(timestamp), event_type = 'book', best_ask::double, best_bid::double,
       pc_price::double, pc_size::double, pc_side = 'SELL', ask_prices, ask_sizes, bid_prices, bid_sizes
from read_parquet(?, file_row_number = true) where event_type in ('book', 'price_change')"""


def in_order(cursor):
    """A query's rows as they come, each asserted to stand later in the file than the one before, and its number taken off: no
    sort holds a day's book in memory at once."""
    last = -1
    for x in iter(cursor.fetchone, None):
        assert x[0] > last, "BLOCKED: a book's rows came out of the file's order"
        last = x[0]
        yield x[1:]


def replay(rows, i, d, seconds):
    """A market's book replayed: its two sides' states at the end of each minute of the session, laid as TZ-90b's are. The file
    is the first side's book; the second's asks are its bids seen from the other end, one less the price at the same size. The
    best prices are the venue's own after each change, the size at them the kept book's; a side with no order asks one dollar.
    `seconds` gathers the first and the last change of each second, over the date's markets. Pure but for it."""
    lo, hi = (d + (OPEN_M - 10) * 60) * 1000, (d + (OPEN_M + MINUTES + 10) * 60) * 1000
    price = lambda v: None if v is None or v != v else round(v * 10000)
    asks, bids, by_u = {}, {}, {}
    for at, lag, whole, a, b, p, z, sell, *levels in rows:
        if whole:
            asks, bids = ({price(x): round(y * 1000000) for x, y in zip(levels[k] or (), levels[k + 1] or ()) if y} for k in (0, 2))
            a, b = min(asks, default=None), max(bids, default=None)
        else:
            side, p, z, a, b = asks if sell else bids, price(p), round((z or 0) * 1000000), price(a), price(b)
            if z:
                side[p] = z
            else:
                side.pop(p, None)
        if not lo < at <= hi:
            continue
        a, b = a or 10000, b or 0
        x = by_u.setdefault((at + 59999) // 60000 - d // 60, [None] * 7 + [0, 0])
        x[:5] = a, b, at, asks.get(a), bids.get(b)
        if (at + 59999) % 60000 < s.STAND_MS:
            x[5], x[6] = max(x[5] or 0, a), min(b if x[6] is None else x[6], b)
        x[7], x[8] = max(x[7], lag), x[8] + 1
        k = at // 1000
        seconds[k] = (min(at, seconds[k][0]), max(at, seconds[k][1])) if k in seconds else (at, at)
    got = []
    for o in (0, 1):
        for u, (a, b, at, za, zb, xa, xb, lag, n) in sorted(by_u.items()):
            a, b, z, x = (a, b, za, xa) if o == 0 else (10000 - b, 10000 - a, zb, None if xb is None else 10000 - xb)
            got.append([i, o, u, a, b, at, z, None if z is None else a, None if z is None else at, x, lag, n])
    return got


def read_market(path, i, d, seconds):
    """replay of a file, read under each of TZ-90b's memories in turn; another error of the reader's named, its digits struck out."""
    for megabytes in s.MEMORY:
        con, mine = s.database(megabytes), dict(seconds)
        try:
            con.execute("set preserve_insertion_order = true")
            got = replay(in_order(con.execute(ROWS_SQL, [path])), i, d, mine)
            seconds.update(mine)
            return got
        except sys.modules["duckdb"].OutOfMemoryException as e:
            out("%s: %d MB were not enough: %s" % (os.path.basename(path), megabytes, str(e).split("\n")[0]))
        except sys.modules["duckdb"].Error as e:
            raise AssertionError("BLOCKED: a book of %s was not read: %s: %s" % (
                g.iso(d)[:10], type(e).__name__, re.sub(r"\d", "#", str(e).split("\n")[0]))) from None
        finally:
            con.close()
    raise AssertionError("BLOCKED: %s asks DuckDB for more than %d MB" % (path, s.MEMORY[-1]))


def gather(days, rows_by_day, root, clock=time.monotonic):
    """The books of the days' markets, each asked for once and kept, and each date's states as one file: at its head the files
    it was read from and the stretches they record. A date kept before is not read again, nor a book asked for twice."""
    todo = [d for d in days if rows_by_day.get(d) and not os.path.exists(s.state_path(root, d, HOURS[0]))]
    os.makedirs(os.path.join(root, "states"), exist_ok=True)
    for n, d in enumerate(todo, 1):
        files, lines, seconds, t0, new = [], [], {}, clock(), spent()
        for i, r in enumerate(rows_by_day[d]):
            path = os.path.join(L2, g.iso(d)[:10], r["slug"] + ".parquet")
            got = (os.path.getsize(path), g.sha256_file(path)) if os.path.exists(path) else fetch(d, r["slug"], path)
            files.append([r["slug"]] + list(got or (None, None)))
            if got:
                lines += read_market(path, i, d, seconds)
        sizes = [f[1] for f in files if f[1]]
        s.write_gz(s.state_path(root, d, HOURS[0]), [
            {"url": "https://%s/v1/polymarket/l2/" % PMDATA, "bytes": sum(sizes), "files": files,
             "sha256": g.sha256_bytes(json.dumps(files).encode("ascii")), "seen": s.stretches(sorted(seconds.values()))}] + lines)
        out("books %s: %d of %d markets, %d bytes, %d asked for, %d states, %.1f s; %d of %d; %d of %d files spent" % (
            g.iso(d)[:10], len(sizes), len(files), sum(sizes), spent() - new, len(lines), clock() - t0, n, len(todo), spent(), QUOTA))
    return len(todo)


def books_and_census(days, root, fpath, label):
    """TZ-90b's hours_and_census, over this archive's books: every book the rule needs, or as many as the TZ asks."""
    closes()
    gather(days, s.by_day_of(fpath, days), root)
    s.ROOT[0] = root
    held = {d: sum(f[1] is not None for f in s.read_head(s.state_path(root, d, HOURS[0]))["files"]) for d in days}
    out("%s books: %d held; by date %s" % (label, sum(held.values()), json.dumps({g.iso(d)[5:10]: k for d, k in held.items()})))
    if days == s.SET:
        assert sum(held.values()) >= HELD_MIN and min(held.values()) >= DATE_MIN, "BLOCKED: G-CENSUS: %d books of the set, %d of " \
            "its poorest date" % (sum(held.values()), min(held.values()))
    sm = s.census(fpath, None, os.path.join(root, g.CENSUS))
    out("%s census: %d markets, %d of them without a chance; %d states, %d looks, %d purchases" % (
        label, sm["rows"], sm["blind"], sm["states"], sm["looks"], sm["fills"]))
    for d, x in sm["per_day"].items():
        out("%s census: %s, label-free: %s" % (label, d[:10], json.dumps(x, sort_keys=True)))
    return sm


# ---- the rehearsal (TZ-92 section 1.5) --------------------------------------------------------------------------------


def old_books(d, rows, root):
    """The date's states of these markets by the PMXT archive, out of TZ-90b's own Release, laid as one date of this file's."""
    os.makedirs(root + "/states", exist_ok=True)
    for name, size, sha in (OLD_FRAME, OLD_STATES):
        path = os.path.join(root, name)
        got = (os.path.getsize(path), g.sha256_file(path)) if os.path.exists(path) else s.grab(OLD + name, path)
        assert got == (size, sha), "BLOCKED: %s is %s" % (name, got)
    then = [r["slug"] for r in s.read_gz(os.path.join(root, OLD_FRAME[0])) if r["day"] == d]
    place = {then.index(r["slug"]): i for i, r in enumerate(rows)}
    seen, lines, here = [], [], False
    with gzip.open(os.path.join(root, OLD_STATES[0]), "rt", encoding="ascii") as fh:
        for x in fh:
            if x[0] == "{":
                x = json.loads(x)
                here = "_%sT" % g.iso(d)[:10] in x["url"]
                seen += x["seen"] if here else []
            elif here:
                x = json.loads(x)
                if x[0] in place:
                    lines.append([place[x[0]]] + x[1:])
    s.write_gz(s.state_path(root, d, HOURS[0]), [{"url": OLD, "bytes": size, "sha256": sha, "seen": sorted(seen)}] +
               sorted(lines, key=lambda x: x[:3]))


def asks_by_look(root, d, break_ms):
    """{(market, side): [(the ask, the size there)] at the rule's looks}, under breaks of so many milliseconds."""
    s.BREAK_MS = break_ms
    try:
        ends = [b for _a, b in s.stretches(sorted(s.read_head(s.state_path(root, d, HOURS[0]))["seen"]))]
    finally:
        s.BREAK_MS = BREAK_MS
    return {side: [x[:2] for x in s.asks_of(by_u, d, ends)[FIRST:LAST + 1]] for side, by_u in s.sides_of(root, d)}


def agreement(new, old):
    """(Looks the old archive has an ask at, those the new has one at too, of these the asks equal, the asks within a cent, and
    of the equal ones that both know the size at, all and the equal sizes.) Pure."""
    n = collections.Counter()
    for side, theirs in old.items():
        for (a, z), (b, y) in zip(theirs, new.get(side) or [(None, None)] * len(theirs)):
            n["old"] += a is not None
            if a is not None and b is not None:
                n["both"] += 1
                n["equal"] += a == b
                n["near"] += abs(a - b) <= 100
                n["sized"] += a == b and None not in (z, y)
                n["same"] += a == b and None not in (z, y) and z == y
    return tuple(n[k] for k in ("old", "both", "equal", "near", "sized", "same"))


def figures(fpath, cpath, sm, days):
    fs = [f for x in s.books_money(fpath, cpath, days)[s.VARIANTS[0][0]].values() for f in x]
    return sm["rows"], sm["looks"], len(fs), sum(f[5] > 0 for f in fs), k0.fr_text(sum((f[5] for f in fs), Fr(0)))


def mode_rehearse():
    """G-REHEARSAL: a date read already. The rule over the PMXT archive's books, out of TZ-90b's Release, against the figures of
    the Architect's own program; then PMData's books of the same markets against those, look by look."""
    g.floor_check()
    the_key()
    _rows, _why, fpath, _n = s.frame_and_hours(REH, g.REH, "rehearsal")
    closes()
    d, rows = REH[0], s.by_day_of(fpath, REH)[REH[0]]
    old_books(d, rows, OLD_ROOT)
    s.ROOT[0], s.BREAK_MS = OLD_ROOT, OLD_BREAK_MS
    try:
        sm = s.census(fpath, None, os.path.join(OLD_ROOT, g.CENSUS))
    finally:
        s.BREAK_MS = BREAK_MS
    mine = figures(fpath, os.path.join(OLD_ROOT, g.CENSUS), sm, REH)
    for name, a, b in zip(FIGURES, mine, EXPECTED):
        out("G-REHEARSAL %-9s %s, the Architect's %s: %s" % (name, a, b, "equal" if a == b else "DIFFERENT"))
    assert mine == EXPECTED, "BLOCKED: G-REHEARSAL %d of %d" % (sum(a == b for a, b in zip(mine, EXPECTED)), len(FIGURES))
    sm = books_and_census(REH, g.REH, fpath, "rehearsal")
    ours = figures(fpath, os.path.join(g.REH, g.CENSUS), sm, REH)
    got = agreement(asks_by_look(g.REH, d, BREAK_MS), asks_by_look(OLD_ROOT, d, OLD_BREAK_MS))
    out("G-REHEARSAL the two archives: %d looks with an ask in the PMXT's, %d of them in PMData's too, %d of these asks equal, %d "
        "within a cent; of %d sizes both know %d equal; the rule buys %d there and %d here" % (got + (mine[2], ours[2])))
    assert got[1] >= AGREE * got[0] and got[2] >= AGREE * got[1] > 0, "BLOCKED: G-REHEARSAL: the two archives do not agree"
    k0.write_once(os.path.join(g.REH, "rehearsal.json"), json.dumps(
        {"date": g.iso(d)[:10], "old": dict(zip(FIGURES, mine)), "new": dict(zip(FIGURES, ours)),
         "looks": dict(zip(("old", "both", "equal", "near", "sized", "same"), got))}, sort_keys=True, indent=1).encode("ascii") + b"\n")
    for name, _size, _sha in (OLD_FRAME, OLD_STATES):
        os.remove(os.path.join(OLD_ROOT, name))      # their own Release holds them
    st = g.load_state()
    st["rehearse"] = {"at": g.utc(time.time()), "equal": len(FIGURES)}
    g.save_state(st)
    out("G-REHEARSAL PASS: %d of %d figures equal; the two archives agree" % (len(FIGURES), len(FIGURES)))


# ---- the reading and the Release (TZ-92 sections 1.4 and 3.4) ---------------------------------------------------------


def parts_of(mine):
    """The rule's purchases by parts, which decide nothing. Pure."""
    close = (OPEN_M + MINUTES) * 60
    cuts = [("2026-%02d" % m, lambda d, f, m=m: time.gmtime(d).tm_mon == m) for m in (8, 9, 10)]
    cuts += [("Fridays", lambda d, f: time.gmtime(d).tm_wday == 4), ("other days", lambda d, f: time.gmtime(d).tm_wday != 4)]
    cuts += [("three hours or more before the close", lambda d, f: close + d - f[2] >= 10800),
             ("less than three", lambda d, f: close + d - f[2] < 10800)]
    cuts += [("asks under 0.50", lambda d, f: f[3] < 5000), ("asks from 0.50", lambda d, f: f[3] >= 5000),
             ("up", lambda d, f: f[1] == 0), ("down", lambda d, f: f[1] == 1),
             ("fifty shares or more at the ask", lambda d, f: f[4] >= 50000000)]
    return {name: s.line_of({d: [f for f in fs if keep(d, f)] for d, fs in mine.items()}) for name, keep in cuts}


_score_doc = s.score_doc


def score_doc(frame_path, census_path, days):
    """TZ-90b's, its list of purchases cut to what this rule did - the market, the side, the price paid, the money, the chance: when
    it stood and how much of it are the archive's own figures, kept in the census and published nowhere."""
    doc = _score_doc(frame_path, census_path, days)
    for x in doc["by_date"].values():
        x["list"] = [[f[0], f[1], f[3], f[5], f[6]] for f in x["list"]]
    return doc


def release_plan():
    """(asset name, its source, whether it is gzipped here). Pure."""
    run, reh = g.RUN, g.REH
    return [("tz92-frame.jsonl.gz", os.path.join(run, g.FRAME), True), ("tz92-raw-frame.jsonl.gz", os.path.join(run, g.RAW_FRAME), False),
            ("tz92-closes.jsonl.gz", s.CLOSES, False), ("tz92-files.jsonl.gz", os.path.join(run, "files.jsonl"), True),
            ("tz92-score.json", os.path.join(run, "score.json"), False), ("tz92-rehearsal.json", os.path.join(reh, "rehearsal.json"), False)]


def keep_books(dest):
    """Every book the archive sent, as one file of fixed bytes: (its files, its bytes, its SHA-256). It leaves this host nowhere."""
    n = 0
    with tarfile.open(dest + ".tmp", "w", format=tarfile.USTAR_FORMAT) as tar:
        for day in sorted(os.listdir(L2)):
            for name in sorted(os.listdir(os.path.join(L2, day))):
                path = os.path.join(L2, day, name)
                info = tarfile.TarInfo("%s/%s" % (day, name))
                info.size, info.mode = os.path.getsize(path), 0o600
                with open(path, "rb") as fh:
                    tar.addfile(info, fh)
                n += 1
    sha = k0.finish_once(dest + ".tmp", dest)
    return n, os.path.getsize(dest), sha


def mode_pack():
    """The Release's set - results, prices and names, none of the archive's books - and the books for the forensic store."""
    st = g.load_state()
    g.label_gate(st)
    commit, assets = g.git("rev-parse", "HEAD"), []
    heads = [(g.iso(d)[:10], f) for r, days in ((g.REH, REH), (g.RUN, s.SET)) for d in days
             for f in s.read_head(s.state_path(r, d, HOURS[0]))["files"]]
    k0.write_once(os.path.join(g.RUN, "files.jsonl"), b"".join(
        k0.jline({"date": day, "slug": f[0], "bytes": f[1], "sha256": f[2]}) for day, f in heads))
    out("KEPT: %d books, %d bytes, sha256 %s: tz92-books.tar, for this host alone" % keep_books(os.path.join(WORK, "tz92-books.tar")))
    os.makedirs(g.RELEASE_DIR, exist_ok=True)
    for name, src, packed in release_plan():
        dest = os.path.join(g.RELEASE_DIR, name)
        if packed:
            k0.gz_file_once(src, dest)
        elif not os.path.exists(dest):
            os.link(src, dest)
        assets.append({"asset": name, "bytes": os.path.getsize(dest), "sha256": g.sha256_file(dest)})
        out("asset %-26s %11d bytes sha256 %s" % (name, assets[-1]["bytes"], assets[-1]["sha256"]))
    doc = {"tag": g.TAG, "commit": commit, "repo": g.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(g.RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("ascii") + b"\n")
    k0.write_once(g.RELEASE_NOTES, (
        "TZ-92, SE2's gate on Polymarket's daily up-or-down markets of fifteen stocks, %d sessions of 2026-08-24 to 2026-10-15: the "
        "markets and their results from Gamma, the stocks' prices in dollars by minute from Binance's public archive, the score, the "
        "rehearsal's figures, and the names, bytes and SHA-256 of the order books the gate was read from. The books are PMData's "
        "(pmdata.dev), read under a personal licence that forbids their redistribution, and are not here. Instrument "
        "research/%s at %s, over research/%s.\n" % (len(SET), PYFILE, commit, SE0[0])).encode("ascii"))
    st["pack"] = {"set_sha256": g.sha256_file(g.RELEASE_SET), "commit": commit, "assets_n": len(assets)}      # verify's
    g.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit, st["pack"]["set_sha256"]))


_ours = {"closes": closes, "gather": gather, "hours_and_census": books_and_census, "parts_of": parts_of, "score_doc": score_doc}
vars(s).update(_ours)                        # in the places of TZ-90b's, whose modes call them by these names


# ---- the self-test ---------------------------------------------------------------------------------------------------


def _parquet(con, path, rows):
    """A file as the archive writes it: (the venue's millisecond, the lag, the type, best ask, best bid, price, size, side[, asks'
    prices and sizes, bids' prices and sizes[, the winner]])."""
    con.execute("create or replace temp table ev (n bigint, market_slug varchar, timestamp timestamp, local_timestamp timestamp, "
                "event_type varchar, ask_prices double[], ask_sizes double[], bid_prices double[], bid_sizes double[], best_ask double, "
                "best_bid double, pc_price double, pc_size double, pc_side varchar, new_tick_size varchar, winning_outcome varchar)")
    for n, x in enumerate(rows):
        x = tuple(x) + (None,) * (13 - len(x))
        con.execute("insert into ev values (?, 's', make_timestamp(? * 1000), make_timestamp(? * 1000), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, "
                    "null, ?)", [n, x[0], x[0] + x[1], x[2]] + list(x[8:12]) + list(x[3:8]) + [x[12]])
    con.execute("copy (select * exclude (n) from ev order by n) to '%s' (format parquet)" % path)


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

    # this TZ's names stand everywhere, and TZ-90b's nowhere; the set and the constants
    ok(k0.WORK == g.WORK == s.WORK == WORK and not [x for m in (g, k0, s) for x in vars(m).values() if isinstance(x, str) and
                                                    (x + "/").startswith(was + "/")] and
       (k0.NUMBER, k0.OWN_TZ, k0.BRANCH, k0.TAG, g.PYFILE, k0.UA) == tuple(OURS[x] for x in ("NUMBER", "OWN_TZ", "BRANCH", "TAG",
                                                                                           "PYFILE", "UA")), "the names and paths")
    named = [g.iso(d)[5:10] for d in SESSIONS]
    ok(len(SET) == 38 and (named[-38], named[-1]) == ("08-24", "10-15") and SESSIONS.index(SET[0]) == SESSIONS.index(_day("AUG 3")) + 15
       and SESSIONS.index(REH[0]) == 15 and "09-07" not in named and "05-25" not in named and named[:2] == ["05-11", "05-12"] and
       max(s.t.dates_of("JUN 16")) < SET[0] and all(time.gmtime(d).tm_wday < 5 for d in SESSIONS), "thirty-eight sessions, ten before each")
    ok(len(SERIES) == 15 == len(set(STOCKS)) == len({x[0] for x in SERIES}) and "SPCX" in STOCKS and all("strikes" not in x[1] for x in SERIES)
       and HELD_MIN >= 0.949 * len(SET) * len(SERIES) and len(SET) * len(SERIES) + 14 + 16 == QUOTA, "the series, the files and the quota")
    ok(sorted(T_CRIT) == list(range(20, 39)) and all(0 <= 1 / 80 - g.t_tail(c, k - 1) < 1e-9 for k, c in (
        (k, float(c)) for k, c in T_CRIT.items())) and all(vars(s)[k] is v for k, v in {**_terms, **_ours}.items()),
       "the critical t's tails at 1/80 and never above; these terms and functions in the places of TZ-90b's")

    # the price in dollars
    d1, d2 = SET[20], SET[21]
    first = lambda d: d // 60 + OPEN_M
    with zipfile.ZipFile(root + "/a.zip", "w") as z:
        z.writestr("m.csv", "open_time,open\n" + "".join("%d,1,1,1,%r,5\n" % (m * 60000000, c) for m, c in (
            (first(d1) - 3, 1.001), (first(d1) + 1, 1.002), (first(d1) + 2, 0.999))))
    usdc = usdc_of(root + "/a.zip")
    got = in_dollars([{"stock": "TSLA", "day": d1, "c": [100.0] * 390}], usdc)[0]["c"]
    ok(usdc == {first(d1) - 3: 1.001, first(d1) + 1: 1.002, first(d1) + 2: 0.999} and got[:4] == [99.9001, 99.800399, 100.1001, 100.1001] and
       len(got) == 390 and "StopIteration" in repr(_raises(in_dollars, [{"day": d2, "c": [1.0]}], {})) and
       price_url("USDC", "09") == "https://data.binance.vision/data/spot/monthly/klines/USDCUSDT/1m/USDCUSDT-1m-2026-09.zip" and
       "/um/monthly/indexPriceKlines/EWYUSDT/1m/EWYUSDT-1m-2026-10.zip" in price_url("EWY", "10"), "the index over USDC's close: %r" % got[:4])

    # the key and the archive's answers: whole, cut, absent, refused, hung; each file sent is counted once it is sent
    held = {name: globals()[name] for name in ("KEY", "SPENT", "QUOTA", "L2", "OLD_ROOT", "EXPECTED", "OLD_FRAME", "OLD_STATES", "SET", "REH",
                                               "HELD_MIN", "DATE_MIN")}
    globals().update(KEY=root + "/key", SPENT=root + "/spent.jsonl", QUOTA=9)
    blocked = [says(the_key)]
    with open(KEY, "w", encoding="ascii") as fh:
        fh.write("k3y-0f-the-b0ss\n")
    os.chmod(KEY, 0o644)
    blocked.append(says(the_key))
    os.chmod(KEY, 0o600)
    ok("does not stand" in blocked[0] and "read by others" in blocked[1] and the_key() == "k3y-0f-the-b0ss", "a key his alone to read")
    sent, printed, body = [], [], b"PAR1" + b"x" * 40 + b"PAR1"

    class Answer(io.BytesIO):
        def __init__(self, data, said):
            super().__init__(data)
            self.headers = {} if said is None else {"Content-Length": said}

    def answers(*given):
        given, waits = list(given), []

        def opener(asked, timeout=None):
            sent.append(asked)
            x = given.pop(0)
            if isinstance(x, int):
                raise urllib.error.HTTPError(asked.full_url, x, "no", None, None)
            if x is None:
                raise TimeoutError("slow")
            return Answer(*x)
        real, urllib.request.urlopen = urllib.request.urlopen, opener
        kept, globals()["out"] = globals()["out"], printed.append
        try:
            return fetch(d1, "tsla-1", root + "/b/f", sleep=waits.append), waits
        finally:
            urllib.request.urlopen, globals()["out"] = real, kept

    whole = (48, hashlib.sha256(body).hexdigest())
    ok(answers((body, "48")) == (whole, []) and spent() == 1 and answers((body[:20], "48"), 503, None, (body, None)) == (whole, [10, 20, 40]) and
       spent() == 3 and answers(404) == (None, []) and spent() == 3 and sent[0].full_url ==
       "https://api.pmdata.dev/v1/polymarket/l2/%s/tsla-1.parquet" % g.iso(d1)[:10].replace("-", "/"), "a book whole, cut, late, absent")
    refused = [says(answers, x) for x in (401, 403, 429)] + [says(answers, (b"<html>", "6"), 500, 500, 500, 500), says(answers, *[(b"", "0")] * 5),
                                                             says(answers, (body, "48"))]
    ok(all("BLOCKED" in x for x in refused) and "is not one of" in refused[0] and "may not ask" in refused[1] and "used up" in refused[2] and
       "not whole in 5 tries" in refused[3] and "not whole in 5 tries" in refused[4] and spent() == QUOTA and "9 files sent" in refused[5],
       "a refusal is BLOCKED at once, a page that is no book is not a book, and the tenth file of nine is not asked for: %r" % refused)
    ok(all(x.get_header("Api_key") == "k3y-0f-the-b0ss" for x in sent) and not any("b0ss" in x for x in printed + refused + blocked),
       "the key sent with each asking, and in no word printed")

    # one book replayed: both sides, a snapshot, a level gone, ties in the file's order, the look's dearest, no order at all
    con, m0 = s.database(), (d1 + 15 * 3600) * 1000
    rows = [(m0 - 3600000 * 9, 5, "book", None, None, None, None, None, [0.60, 0.61], [7, 8.5], [0.55, 0.50], [3, 4]),
            (m0 + 60000, 9, "price_change", 0.60, 0.56, 0.56, 12.345678, "BUY"),       # the last millisecond of 15:01's minute
            (m0 + 60000, 0, "price_change", 0.59, 0.56, 0.59, 31.5, "SELL"),           # the same one, later in the file
            (m0 + 61000, 0, "price_change", 0.61, 0.54, 0.54, 6, "BUY"),               # after it: 0.60 and 0.59 still kept
            (m0 + 63000, 0, "price_change", 0.59, 0.55, 0.56, 0, "BUY"),               # the look's last millisecond
            (m0 + 63001, 0, "price_change", 0.99, 0.01, 0.01, 1, "BUY"),               # past it
            (m0 + 90000, 2, "book", None, None, None, None, None, [0.7], [1000000.25], [], []),
            (m0 + 90000, 0, "tick_size_change"), (m0 + 95000, 0, "market_resolved", None, None, None, None, None, None, None, None, None, "yes"),
            (m0 + 130000, 0, "price_change", float("nan"), 0.0, 0.7, 0, "SELL"),
            (m0 + 190000, 0, "price_change", 0.9, 0.2, 0.2, 4, "BUY"),
            (m0 + 200000, 0, "price_change", 0.9, 0.2, 0.2, 0, "BUY")]                 # the best price still named, its level gone
    _parquet(con, root + "/m.parquet", rows)
    seconds = {5: (5000, 5999)}
    got = read_market(root + "/m.parquet", 3, d1, seconds)
    A, B = m0 + 60000, m0 + 90000
    ok(got == [[3, 0, 901, 5900, 5600, A, 31500000, 5900, A, None, 9, 2], [3, 0, 902, 7000, 0, B, 1000000250000, 7000, B, 6100, 2, 4],
               [3, 0, 903, 10000, 0, m0 + 130000, None, None, None, None, 0, 1], [3, 0, 904, 9000, 2000, m0 + 200000, None, None, None, None, 0, 2],
               [3, 1, 901, 4400, 4100, A, 12345678, 4400, A, None, 9, 2], [3, 1, 902, 10000, 3000, B, None, None, None, 4600, 2, 4],
               [3, 1, 903, 10000, 0, m0 + 130000, None, None, None, None, 0, 1], [3, 1, 904, 8000, 1000, m0 + 200000, None, None, None, None, 0, 2]],
       "the states of a book: %r" % (got,))
    ok(seconds == {5: (5000, 5999), A // 1000: (A, A), A // 1000 + 1: (A + 1000, A + 1000), A // 1000 + 3: (A + 3000, A + 3001),
                   B // 1000: (B, B), **{B // 1000 + k: (B + k * 1000, B + k * 1000) for k in (40, 100, 110)}}, "the seconds with a change: %r" % (seconds,))
    rows = iter([(4, "a", 1), (9, "b", 2), (9, "c", 3), None])
    taken = in_order(types.SimpleNamespace(fetchone=lambda: next(rows)))
    ok([next(taken), next(taken)] == [("a", 1), ("b", 2)] and "out of the file's order" in says(next, taken), "a book's rows in the file's order alone")
    s.MEMORY = (1, 64)
    ok(read_market(root + "/m.parquet", 3, d1, {}) == got, "a book that asks for more memory is read under more")
    s.MEMORY = (64, 96, 128)
    con.execute("copy (select * replace ('12x34' as pc_size) from read_parquet('%s/m.parquet')) to '%s/bad.parquet' (format parquet)" % (root, root))
    with open(root + "/junk.parquet", "wb") as fh:
        fh.write(body)
    broken = [says(read_market, "%s/%s.parquet" % (root, x), 3, d1, {}) for x in ("junk", "bad")]
    ok(all(("BLOCKED: a book of %s was not read" % g.iso(d1)[:10]) in x and not re.search(r"\d", x.split(": ", 3)[3]) for x in broken) and
       "##x##" in broken[1], "a file that is no book, or holds another kind of figure, is named, and no figure of it: %r" % (broken,))

    # the two archives, side by side
    old = {(0, 0): [(6000, 5), (6100, 5), (None, None), (6200, None)], (0, 1): [(4000, 5)] * 4}
    new = {(0, 0): [(6000, 5), (6000, 5), (6000, 5), (6200, 7)], (0, 1): [(4000, 6), (4000, 5), (4300, 5), (None, None)]}
    ok(agreement(new, old) == (7, 6, 4, 5, 3, 2) and agreement({}, old) == (7, 0, 0, 0, 0, 0), "looks, asks and sizes of two archives compared")

    # the modes themselves, each under its own hooks' policy, over a world of two dates and one read before: Gamma's pages, Binance's
    # months, the archive's books and TZ-90b's Release, made here
    dr = REH[0]
    price = {d: 50.0 for d in SESSIONS}
    price.update({d1: 50.5, d2: 50.0, dr: 50.5})        # up a hundredth on the first date, down as much on the second
    month = lambda stock: {first(d) + k: p * (4 if stock == "NVDA" else 1) * 1.001 for d, p in price.items() for k in range(-3, 390)}
    up1, up2, nv1, nv2, upr = (s._market(d, slug, c, [c * 3, c * 4], "up or down", pays) for d, slug, c, pays in (
        (d1, "tsla-1", "1", ["1", "0"]), (d2, "tsla-2", "2", ["1", "0"]), (d1, "nvda-1", "3", ["1", "0"]), (d2, "nvda-2", "4", ["0", "1"]),
        (dr, "tsla-r", "5", ["1", "0"])))
    listed = {"10375": [{"markets": [up1]}, {"markets": [up2]}, {"markets": [upr]}], "10374": [{"markets": [nv1]}, {"markets": [nv2]}]}
    at = lambda d, h, m, sec=0.0: int((d + h * 3600 + m * 60 + sec) * 1000)

    def tape(d, steps, stop=(0, 0)):
        """A book from 14:20 to 20:02, stated anew every ten seconds: (from this second, best ask, its size, best bid, its size); none
        between the two instants of `stop`."""
        got, k = [], 0
        for ms in range(at(d, 14, 20), at(d, 20, 2), 10000):
            while k + 1 < len(steps) and steps[k + 1][0] <= ms:
                k += 1
            _from, a, z, b, y = steps[k]
            if not stop[0] < ms < stop[1]:
                got.append((ms, 4, "book", None, None, None, None, None, [a, 0.99], [z, 5], [b, 0.01], [y, 5]))
        return got

    books = {"tsla-1": tape(d1, [(0, 0.60, 100, 0.55, 100)]),                                    # up at sixty cents all day: bought at 14:31
             "nvda-1": tape(d1, [(0, 0.97, 100, 0.90, 100), (at(d1, 16, 0), 0.80, 7, 0.75, 9), (at(d1, 16, 30), 0.97, 9, 0.9, 9)]),
             "tsla-2": tape(d2, [(0, 0.45, 100, 0.04, 100), (at(d2, 15, 0), 0.45, 100, 0.30, 50), (at(d2, 15, 4), 0.45, 100, 0.04, 9),
                                 (at(d2, 17, 0), 0.45, 9, 0.20, 60)], (at(d2, 15, 0, 5), at(d2, 15, 6)))}      # down at 0.70 while all is still
    books["tsla-r"] = [(x[0] + dr * 1000 - d1 * 1000,) + x[1:] for x in books["tsla-1"]]
    asked = []

    def fake_grab(url, dest, **_kw):
        asked.append(url)
        name = url.rsplit("/", 1)[1]
        if url.startswith(OLD):
            shutil.copyfile(root + "/" + name, dest)
        elif name.startswith("USDC"):
            with zipfile.ZipFile(dest, "w") as z:
                z.writestr("m.csv", "".join("%d,1,1,1,1.001,5\n" % (m * 60000000) for m in month("TSLA")))
        elif name.split("USDT")[0] in ("TSLA", "NVDA"):
            s._zip(dest, {m: p for m, p in month(name.split("USDT")[0]).items() if time.strftime("%m", time.gmtime(m * 60)) == name[-6:-4]})
        else:
            return None
        return os.path.getsize(dest), g.sha256_file(dest)

    def fake_open(request, timeout=None):
        asked.append(request.full_url)
        slug = request.full_url.rsplit("/", 1)[1][:-8]
        if slug not in books:
            raise urllib.error.HTTPError(request.full_url, 404, "none", None, None)
        _parquet(con, root + "/sent.parquet", books[slug])
        with open(root + "/sent.parquet", "rb") as fh:
            data = fh.read()
        return Answer(data, str(len(data)))

    class World:
        retries = {}

        def get(self, url):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
            a = int(q["offset"])
            return json.dumps(listed.get(q["series_id"], [])[a:a + int(q["limit"])]).encode("ascii")

    # TZ-90b's Release of the date read before: two markets, the second this run's; the same book in two hours' files, the second
    # ten seconds blind from two seconds past 18:00, a break by the five that archive is held to
    s.write_gz(root + "/old-frame", [{"day": dr, "slug": "aapl-above"}, {"day": dr, "slug": "tsla-r"}, {"day": d1, "slug": "x"}])
    lines = [[1] + x[1:] for x in replay([(x[0], 0, True, None, None, None, None, None) + x[8:] for x in books["tsla-r"]], 1, dr, {})]
    cut = [x for x in lines if x[2] <= 1000], [x for x in lines if x[2] > 1000]
    s.write_gz(root + "/old-states", [{"url": "a_%sT14.parquet" % g.iso(dr)[:10], "seen": [[at(dr, 14, 20), at(dr, 16, 40)]]}] + cut[0] +
               [{"url": "a_%sT15.parquet" % g.iso(dr)[:10], "seen": [[at(dr, 16, 40), at(dr, 18, 0, 2)], [at(dr, 18, 0, 12), at(dr, 20, 2)]]}, [0, 0, 1100, 1, 1, 1, 1, 1, 1, 1, 1, 1]] + cut[1] +
               [{"url": "a_%sT14.parquet" % g.iso(d1)[:10], "seen": [[0, 1]]}, [1, 0, 900, 1, 1, 1, 1, 1, 1, 1, 1, 1]])
    sized = lambda name: (name, os.path.getsize(root + "/" + name), g.sha256_file(root + "/" + name))
    names = ("RUN", "REH", "RECENSUS", "RELEASE_DIR", "RELEASE_SET", "RELEASE_NOTES", "load_state", "save_state", "label_gate", "git",
             "floor_check", "DAYS")
    held_g, st, days = {name: getattr(g, name) for name in names}, {}, (d1, d2)
    here = {"RUN": root + "-run", "REH": root + "-reh", "RECENSUS": root + "-again", "RELEASE_DIR": root + "-out",
            "RELEASE_SET": root + "-set.json", "RELEASE_NOTES": root + "-notes.md", "load_state": lambda: st,
            "save_state": lambda x: None, "label_gate": lambda x: None, "git": lambda *a, **kw: "c" * 40, "floor_check": lambda: None,
            "DAYS": days}
    by_hand = [["nvda-1", 0, at(d1, 16, 1) // 1000, 8000], ["tsla-1", 0, at(d1, 14, 31) // 1000, 6000], ["tsla-2", 1, at(d2, 17, 1) // 1000, 8000]]
    total = s.money(True, 8000) + s.money(True, 6000) + s.money(False, 8000)
    theirs, done, real = {x: vars(s)[x] for x in ("SET", "REH", "CLOSES", "grab", "MIN_DATES")}, [], urllib.request.urlopen
    try:
        for name, value in here.items():
            setattr(g, name, value)
        k0.Net, urllib.request.urlopen = World, fake_open
        vars(s).update(SET=days, REH=REH, CLOSES=root + "/closes.jsonl.gz", grab=fake_grab)
        os.remove(SPENT)
        globals().update(SET=days, L2=root + "/l2", OLD_ROOT=root + "/old", QUOTA=5, HELD_MIN=3, DATE_MIN=1, OLD_FRAME=sized("old-frame"),
                         OLD_STATES=sized("old-states"), EXPECTED=(1, 640, 1, 1, k0.fr_text(s.money(True, 6000))))
        for mode, fn in (("rehearse", mode_rehearse), ("frame", s.mode_frame), ("census", s.mode_census), ("recensus", s.mode_recensus),
                         ("score", s.mode_score), ("score", s.mode_score), ("pack", mode_pack), ("pack", mode_pack)):
            g.MODE[0], k0.MODE[0] = mode, g.K0_MODE[mode]
            fn()
            done.append(mode)
        with open(here["RUN"] + "/score.json", encoding="utf-8") as fh:
            doc = json.load(fh)
        made = [list(f[:4]) for x in s.books_money(here["RUN"] + "/" + g.FRAME, here["RUN"] + "/" + g.CENSUS, days)["the rule"].values() for f in x]
        ok(made == by_hand and doc["purchases"] == 3 and Fr(doc["a_share"]) == total / 3 and st["census"]["rows"] == 4 and
           doc["reading"] == "UNDECIDABLE", "the world's three purchases, by hand: %r" % (made,))
        told = [f for x in doc["by_date"].values() for f in x["list"]]
        ok([f[:3] + [Fr(f[3]) > 0, f[4] > 0.99] for f in told] == [[*x, won, True] for x, won in zip(
            ([b[0], b[1], b[3]] for b in by_hand), (True, True, False))] and all(len(f) == 5 for f in told), "and told with neither time nor size")
        with open(here["REH"] + "/rehearsal.json", encoding="ascii") as fh:
            told = json.load(fh)
        ok(told["looks"] == dict.fromkeys(("old", "both", "equal", "near", "sized", "same"), 640) and
           dict(told["old"], looks=642) == told["new"] and
           spent() == 4 and sum(PMDATA in x for x in asked) == 5, "the rehearsal's two archives, one book in each; four books sent, one absent")
        broke = [(x["breaks"], x["unrecorded_s"]) for x in s.census(here["RUN"] + "/" + g.FRAME, None, here["RUN"] + "/" + g.CENSUS)["per_day"].values()]
        ok(broke == [(0, 0), (1, 360)], "the world's one break, from 15:00:00 to 15:06:00: %r" % (broke,))
        with open(g.RELEASE_SET, encoding="utf-8") as fh:
            packed = json.load(fh)
        with tarfile.open(WORK + "/tz92-books.tar") as tar:
            inside = tar.getnames()
        files = s.read_gz(g.RELEASE_DIR + "/tz92-files.jsonl.gz")
        ok(packed["assets_n"] == 6 and all(g.sha256_file(os.path.join(g.RELEASE_DIR, x["asset"])) == x["sha256"] for x in packed["assets"]) and
           not any("states" in x["asset"] or "census" in x["asset"] or "books" in x["asset"] for x in packed["assets"]) and
           inside == ["%s/%s.parquet" % (g.iso(d)[:10], x) for d, x in ((dr, "tsla-r"), (d1, "nvda-1"), (d1, "tsla-1"), (d2, "tsla-2"))] and
           [(x["slug"], x["sha256"] is None) for x in files] == [("tsla-r", False), ("nvda-1", False), ("tsla-1", False), ("nvda-2", True),
                                                                 ("tsla-2", False)], "six assets, no book among them, and the books kept as one file")
        before, kept = len(asked), g.sha256_file(here["RUN"] + "/" + g.CENSUS)
        for d in days:
            os.remove(s.state_path(here["RUN"], d, 0))
        os.remove(root + "/l2/%s/tsla-2.parquet" % g.iso(d2)[:10])
        s.mode_census()
        ok(sorted(x.rsplit("/", 1)[1] for x in asked[before:]) == ["nvda-2.parquet", "tsla-2.parquet"] and spent() == 5 and
           st["census"]["sha256"] == kept, "a run cut short asks for the books it lacks alone")
        up2["outcomePrices"] = '["0","1"]'
        g.RUN = root + "-again"
        shutil.rmtree(g.RUN)
        shutil.copytree(here["RUN"] + "/states", g.RUN + "/states")
        s.mode_frame()
        s.mode_census()
        ok(st["census"]["sha256"] == kept and st["frame"]["sha256"] != g.sha256_file(here["RUN"] + "/" + g.FRAME),
           "the census is the same whatever the results")
        globals().update(HELD_MIN=4)
        poor = says(s.mode_census)
        globals().update(HELD_MIN=3, EXPECTED=(1, 640, 1, 1, "1"))
        ok("3 books of the set" in poor and "G-REHEARSAL 4 of 5" in says(mode_rehearse), "too few books, or one figure off, is BLOCKED")
        globals().update(EXPECTED=(1, 640, 1, 1, k0.fr_text(s.money(True, 6000))))
        shutil.rmtree(root + "-reh")
        os.remove(root + "/l2/%s/tsla-r.parquet" % g.iso(dr)[:10])
        books["tsla-r"] = [x[:8] + ([x[8][0] + 0.01, 0.99],) + x[9:] for x in books["tsla-r"]]
        os.remove(SPENT)
        ok("do not agree" in says(mode_rehearse), "an archive of other asks is BLOCKED before the set is asked for")
        st.clear()
        ok("no pass of rehearse" in says(s.mode_frame), "no market of the set before the rehearsal")
    finally:
        k0.Net, urllib.request.urlopen = OURS["Net"], real
        globals().update(held)
        vars(s).update(theirs)
        for name, value in held_g.items():
            setattr(g, name, value)
        g.MODE[0], k0.MODE[0] = "selftest", "selftest"
    ok(done == ["rehearse", "frame", "census", "recensus", "score", "score", "pack", "pack"], "every mode under its own policy")
    g.load_state, kept = lambda: {}, g.load_state
    try:
        gate = [says(s.mode_score), says(mode_pack)]
    finally:
        g.load_state = kept
    ok(all("no G-REHEARSAL or DETERMINISM PASS" in x for x in gate), "no result is read before the passes")

    # the reading at this gate's own dates and critical values
    clusters = lambda *sums: {i: [("s", 0, 0, 5000, 6000000, Fr(x, 100 * k), 0.5, "up or down")] * k for i, (x, k) in enumerate(sums)}
    even = [((-1) ** i * 50 + 14, 4) for i in range(38)]
    read = [s.reading_of(clusters(*x)) for x in ([(60 + 9 * (i % 4), 4 + i % 3) for i in range(20)], [(-60 - 9 * (i % 4), 4) for i in range(38)],
                                                 even[:20], even[:19], [((-1) ** i * 50 + 6, 4) for i in range(20)])]
    ok([(x["reading"], x["decision"], x["crit"]) for x in read] == [
        ("EARN", s.DECISIONS["EARN"], T_CRIT[20]), ("NO EARN", s.DECISIONS["NO EARN"], T_CRIT[38]), ("UNDECIDABLE", s.DECISIONS["PAPER"], T_CRIT[20]),
        ("UNDECIDABLE", s.DECISIONS["PAPER"], None), ("UNDECIDABLE", s.DECISIONS["UNDECIDABLE"], T_CRIT[20])], "the readings and their decisions")

    # the guards: hosts by mode, writes in the tree alone; the map in force
    three, modes = ("rehearse", "frame", "census"), ("library", "rehearse", "frame", "census", "recensus", "score", "pack", "fingerprint",
                                                     "selftest", "number")
    ok(all((g.policy(m, "urllib.Request", ("https://%s/x" % h,)) is None) == (m in allowed) for h, allowed in (
        (s.GAMMA, three), (s.BINANCE, three), (PMDATA, three), (s.PYPI, ("library",)), (s.ARCHIVE, ())) for m in modes) and
       all(k0.policy(g.K0_MODE[m], "urllib.Request", ("https://%s/x" % PMDATA,), WORK) is None for m in three) and
       g.policy("census", "urllib.Request", ("https://clob.polymarket.com/x",)) and g.policy("frame", "open", (was + "/run/x", "wb", 0)) and
       g.policy("frame", "open", (WORK + "/run/x", "wb", 0)) is None and g.policy("census", "open", (KEY, "r", 0)) is None and
       g.policy("census", "open", (KEY, "w", 0)) and g.policy("frame", "open", ("/var/lib/wx1-paper/x", "wb", 0)), "requests and writes by mode")
    text = ("**Revision string:** `%s`\n" + t.ANCHOR + "\n" + "".join("| `%s` — x | `%s` |\n" % x for x in sorted(k0.ANCHORS.items())) +
            "**This revision's table holds 1 rows — 1 `frozen`, 0 `tracked`, 0 `reported`**\n| `a.py` | 1 | 2 | frozen | `" + "0" * 64 + "` |\n")
    ok([t.map_reading(text % x)[1] for x in ("2026-12-26-c", "2026-12-27-a", "2026-12-26-b")] == [True, True, False] and
       not t.map_reading((text % "2026-12-26-c").replace(t.ANCHOR, ""))[1] and t.ANCHOR == "SE2's gate waits " + "for TZ-92", "the map in force: its revision and the words this TZ waits by")
    ok(len(EXPECTED) == len(FIGURES) == 5 and Fr(EXPECTED[-1]) != 0 and all(len(x[2]) == 64 for x in (OLD_FRAME, OLD_STATES)) and
       all(x[0].startswith("tz92-") and k0._under(x[1], WORK) for x in release_plan()), "the rehearsal's figures; the Release's assets")
    con.close()
    for tree in (root, root + "-run", root + "-reh", root + "-again", root + "-out"):
        shutil.rmtree(tree, ignore_errors=True)
    for name in (root + "-set.json", root + "-notes.md", WORK + "/tz92-books.tar"):
        os.remove(name)
    out("SELFTEST PASS: %d checks" % n[0])


def _raises(fn, *args):
    """What `fn` raises, or None. For the self-test."""
    try:
        fn(*args)
    except Exception as exc:
        return exc
    return None


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": t.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch, "library": s.mode_library,
             "selftest": mode_selftest, "rehearse": mode_rehearse, "frame": s.mode_frame, "census": s.mode_census,
             "recensus": s.mode_recensus, "score": s.mode_score, "pack": mode_pack, "verify": k0.mode_verify,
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
