# TZ-86 — GF1's second version, put in the first's place on the Kalshi host: every read by Kalshi's new read host, every order by its trading host on a connection that is never stale — before Kalshi ends the reads the robot lives by

**Canonical filename:** `TZ-86-gf1-read-host.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection). An
order path on the Boss's main account, two hosts.

**Required System Map revision:** `2026-12-24-c`, which ships with this TZ in one upload.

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
table's rows of `engine/gf1-bot.py`, `engine/k2-bot.py`, `engine/km1-bot.py` and `research/tz79-gf1-unit.py`, the units on
the Kalshi host and the trees there; §6, its rows of the capture host, of the Kalshi host and its identity, of Kalshi's
Trade API and its hosts, and of `git remote`, `disk`, `memory`, `process supervision`, `sandbox limit — destructive
actions` and `harness — background output`; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 174, 212,
219 to 221, 228, 233, 254, 264, 267 to 271 and 294; §9, the rows O7, O9, O14 and O18.

**Host gates:** §0.3, the capture host, where the Executor runs; §0.6, the Kalshi host, reached as `kalshi-host`.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, by Appendix A's modes `ready`, `reprove`
and `serve`, the last by systemd — and by the first version's `serve`, where G-RESTORE puts it back:

- to Kalshi's Trade API, `external-api-read.kalshi.com` for every read and `external-api.kalshi.com` for every order,
  signed by the key GF1 trades by: what TZ-79 authorized of GF1, and nothing beside it; **of new orders, the reprove's
  two — `0.01` contract bought at an ask, and one contract bid for at one cent, which meets nothing — and the unit's own
  by its rule**;
- to Telegram's Bot API, GF1's bot in its pinned chat: `getMe`, and the unit's own `getUpdates` and `sendMessage`.

From the capture host: `git` and `gh` for the branch and its pull request, and `ssh` with the Kalshi host. Nothing else,
of either host.

**Money.** About `0.005` USD in the reprove; from the start, GF1's own purchases under the ceiling, the loss limit and the
size it has, none of them changed. **No transfer, no deposit, no key made, changed or deleted, no order but GF1's own, and
nothing of the Boss's own orders or positions there cancelled, sold or printed.**

**When:** from 13:20 UTC to 06:30 UTC the next day — 17:20 to 10:30 in Batumi — while the day's gas markets trade: the
reprove reads and buys on them; §0.0 reads the clock. **Before 2026-12-31 if it can be:** Kalshi names no day for the end
of the reads (§1.1). About an hour of the session's wall clock, most of it waits; GF1 stands still for some three minutes
of it. **No step is the Boss's** between his `EXECUTE` and the report; the bot will tell him in Telegram that GF1 was
switched off and, minutes later, that it runs again.

**What this TZ is.** A defect of a running unit fixed at once (CANON, his instruction of 2026-11-29): GF1's rule, money,
reading and messages stay byte for byte what TZ-79 made them; where its requests go, and on what connection, changes.
KM1, WX2's stopped unit, the attestation's reader and the studio are not touched.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
now = int(time.time()); s = now % 86400
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open("/root/btc-5m-twap/SYSTEM-MAP.md", encoding="utf-8") as fh:
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", fh.read(), re.M)
why = []
if rev != ["2026-12-24-c"]:
    why.append("MAP")
if 23400 <= s < 48000:
    why.append("CLOCK")
if os.path.exists("/root/tz85-work"):
    why.append("TZ-85")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень
ту, что пришла с ТЗ-86, и снова отправьте EXECUTE TZ-86.»; `CLOCK` — «Рынки бензина сейчас закрываются или закрыты:
отправьте EXECUTE TZ-86 после 17:20 по Батуми.»; `TZ-85` — «Сначала должно закончиться ТЗ-85: отправьте EXECUTE TZ-86
после его отчёта.»; `ROOM` — «На сервере сейчас мало места или памяти: отправьте EXECUTE TZ-86 через час.» Then:

```
mkdir /root/tz86-work /root/tz86-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz86-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): a block this text calls a background command is run
as one, with the harness's longest limit, `7,200,000` ms, its log read until its last line.

### 0.1 The three appendices and the files beside them, staged

Extract Appendices A to C from this TZ as the primary checkout carries it, and copy beside them the committed files they
load, and GF1's first version, with this script, verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz86-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
OWN = {"engine/gf1-bot.py": "8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf",
       "research/tz86-gf1-read-host.py": "0df021f80185e83b8caa096b45fc99d9893b0839090af5b4bef99e1dba394114",
       "b-deploy.sh": "49adf8e1141d5e5bd67c3a74cb21f574f0e5de5f95a6727c6f5063b29f8492ee"}
COPY = {"engine/k2-bot.py": ("engine/k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
        "engine/km1-bot.py": ("engine/km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
        "engine/tz56-k0-favourite.py": ("research/tz56-k0-favourite.py",
                                        "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
        "engine/tz58-kalshi-host.py": ("research/tz58-kalshi-host.py",
                                       "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
        "engine/tz78-gf0-gas-follow.py": ("research/tz78-gf0-gas-follow.py",
                                          "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c"),
        "v1/gf1-bot.py": ("engine/gf1-bot.py", "00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc"),
        "research/tz56-k0-favourite.py": ("research/tz56-k0-favourite.py",
                                          "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
        "research/tz72-km1-v3.py": ("research/tz72-km1-v3.py",
                                    "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34"),
        "research/tz79-gf1-unit.py": ("research/tz79-gf1-unit.py",
                                      "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")}
with open(REPO + "CryptoTZ/TZ-86-gf1-read-host.md", encoding="utf-8") as fh:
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
want = dict(OWN, **{n: sha for n, (_src, sha) in COPY.items()})
for name, (src, _sha) in COPY.items():
    with open(REPO + src, "rb") as fh:
        found[name] = fh.read()
for name in sorted(found):
    data = found[name]
    assert hashlib.sha256(data).hexdigest() == want[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), want[name])
EOR
```

| path | appendix | lines | bytes | SHA-256 |
|---|---|---|---|---|
| `engine/gf1-bot.py` | A | 2,422 | 145,881 | `8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf` |
| `research/tz86-gf1-read-host.py` | B | 62 | 2,987 | `0df021f80185e83b8caa096b45fc99d9893b0839090af5b4bef99e1dba394114` |
| `b-deploy.sh` | C | 113 | 6,485 | `49adf8e1141d5e5bd67c3a74cb21f574f0e5de5f95a6727c6f5063b29f8492ee` |

Twelve lines, or BLOCKED. **This table is the one place the three files' lines, bytes and hashes are written**, beside
the script that checks them and Appendix C, which names the first; the others are map §0's rows. **`I0`** is `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz86-work/stage/research/tz86-gf1-read-host.py`, and **`I`** the same of
`/root/tz86-work/wt/`, the committed instrument, from §3.1 on; each run from `/root/tz86-work`, which every mode asserts.

**The instrument's self-test, before its first use here** (CANON PART VI, its eighth rule): `I0 selftest` into
`logs/01-selftest.log` — **`SELFTEST PASS: 4 checks`**, TZ-79's own, then TZ-56a's **`SELFTEST PASS: 67 of 67 checks`** —
or BLOCKED; `fingerprint` and `number` wait for it.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-24-c`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **119** rows — **116** `frozen`, each asserted equal in lines, bytes and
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
TZ=UTC systemctl show adv3-bot.service liq-guard.service wx1-paper.service live-records.timer -p Id -p MainPID -p NRestarts -p ActiveState
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
git worktree list
echo "$S" | tee /root/tz86-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

**The capture host.** Memory: `157,499,106` bytes available — TZ-56a's floor, `2 × ⌈65,679,360 × 1.199⌉` (map §6,
memory). Disk: `4,361,691,000` bytes free while the instrument writes — the host's `2,000,000,000` and a day of the
fastest drain map §6 records there, `2,361,691,000` — and `1,300,000,000` more at the start, `5,661,691,000`; this run
writes under `40,000,000`.

**The Kalshi host, where GF1 runs**, by GF1's own floors at the start of `ready`, `reprove` and `serve` (`floors`), the
first version's, unchanged:

- **memory: `201,432,000` bytes available** — `2 × ⌈84,000,000 × 1.199⌉`, `84,000,000` above every mode's peak in the
  Architect's runs, the self-test's `78,532,608` the highest. `ready` is read while the first version still runs, which
  held `46,628,864` bytes at its peak in its first twenty minutes (TZ-79's G-LIVE); two versions never trade at once;
- **the room on `/`: `2,247,483,648` bytes** — TZ-79's floor. This run writes under `2,000,000` bytes there.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-86*' 'refs/tags/tz-86*'; echo "refs exit=$?"
```

### 0.6 The Kalshi host — its access, its identity, its logins, and this run's files on it

Into `logs/06-access.log`:

```
K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; }
K true; echo "access exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh-keygen -lF kalshi-host
K 'hostname -s; id -un; test -e /root/tz86-work; echo "/root/tz86-work exit=$?"; command -v systemd-run cmp install; echo "tools exit=$?"; sha256sum /root/gf1-bot-svc/gf1-bot.py /root/km1-bot-svc/k2-bot.py; test -e /var/lib/gf1-bot/stop.json; echo "GF1 stop record exit=$?"; systemctl show gf1-bot.service km1-bot.service -p Id -p ActiveState -p UnitFileState -p NRestarts -p MainPID'
K 'mkdir -p -m 0700 /root/tz86-work/logs'; echo "mkdir exit=$?"
(cd /root/tz86-work/stage && tar -cf - engine v1 b-deploy.sh -C research tz86-gf1-read-host.py tz79-gf1-unit.py tz72-km1-v3.py) | K 'tar -C /root/tz86-work -xf -'; echo "copy exit=$?"
K 'cd /root/tz86-work && sha256sum engine/* v1/* b-deploy.sh tz86-gf1-read-host.py tz79-gf1-unit.py tz72-km1-v3.py'
K 'cd /root/tz86-work/engine && /usr/bin/python3 -B gf1-bot.py host'; echo "KH exit=$?"
```

**`access exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned host key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types beside it allowed; `root`; `/root/tz86-work
exit=1`; `tools exit=0`; GF1's file at §0.1's hash of `v1/gf1-bot.py` and K2's at that of `engine/k2-bot.py`; `mkdir
exit=0`, `copy exit=0` and the eleven files at §0.1's hashes; `KH PASS: 5 of 5` and `KH exit=0`** — GF1's own read of the
host's identity (`mode_host`). Anything else is BLOCKED. `GF1 stop record exit=1` is expected; where it is `0`, a stop
stands, B-DEPLOY will read it and touch nothing (§1.4). The units' states are read here and gate nothing. Where the host
does not answer at all — `access exit=255` — the report says so first: the host is down or out of reach, GF1 with it, and
the Boss's step is the server's restart in Vultr's panel.

**G-LOGINS** (map §7 items 212 and 220), into `logs/06-logins.log`, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/km1-bot-svc && nice -n 19 /usr/bin/python3 -B k2-bot.py logins' >> /root/tz86-work/logs/06-logins.log 2>&1; echo "logins exit=$?" >> /root/tz86-work/logs/06-logins.log; echo "sessions of another address but the Boss's own of 2026-11-28: $(grep 'ANOTHER ADDRESS$' /root/tz86-work/logs/06-logins.log | grep -c -v 'SESSION root on pts/0 at 2026-11-28T15:07:04Z: ANOTHER ADDRESS$')" >> /root/tz86-work/logs/06-logins.log
```

K2's `mode_logins`, from the copy of K2's file KM1 loads, its hash read above. **`L2`, `L3`, `L4` and `L5`, each `PASS`,
go on**; `L1` — the journal still holding the boot's first minute — decides nothing. **Where `L1` reads `FAIL`, `L3` may
read `FAIL` with it and the run goes on, only where the last line counts `0`** (map §7 item 264 (5)). **Any other `FAIL`
of the four is BLOCKED**, and the report tells the Boss first of all to delete the keys `k1-stockholm` and `km1-stockholm`
in his Kalshi account at once, and which login failed, by its instant.

**The host read, and GF1's self-test there**, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz86-work && /usr/bin/python3 -I -B tz86-gf1-read-host.py selftest && /usr/bin/python3 -I -B tz86-gf1-read-host.py studio' >> /root/tz86-work/logs/06-studio.log 2>&1; echo "studio exit=$?" >> /root/tz86-work/logs/06-studio.log; ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz86-work/engine && systemd-run --scope --quiet -p MemoryMax=128M -p MemorySwapMax=0 nice -n 19 /usr/bin/python3 -B gf1-bot.py selftest' >> /root/tz86-work/logs/06-gf1-selftest.log 2>&1; echo "gf1 selftest exit=$?" >> /root/tz86-work/logs/06-gf1-selftest.log
```

**`SELFTEST PASS: 4 checks` and `studio exit=0`; `SELFTEST PASS: 97 checks` and `gf1 selftest exit=0`**, or BLOCKED.
`studio` reads the room, the memory, the units' states and G-STUDIO — map §7 item 233's conditions, a report: each
condition that fails goes into the report's §6 for the Boss to give the studio's architect. The self-test runs in a tree
of its own, which it removes, in a scope whose memory is its unit's; no request leaves the host.

---

## 1. What changes, and why

Function names are Appendix A's.

### 1.1 What Kalshi changed

**On 2026-12-24 Kalshi opened a read host and asked for every read there** [read by the Architect that day from its
changelog and its page of API environments, `docs.kalshi.com`]: every `GET`, the account's own among them, goes to
`external-api-read.kalshi.com`, every `POST` and `DELETE` stays on `external-api.kalshi.com`; paths, parameters and
signatures are the same; the trading host still answers a `GET` "during the transition", and Kalshi will end that "in the
coming weeks", naming no day. A read refused by the read host is not to be asked of the trading host.

**GF1's first version sends every request to the trading host.** The day Kalshi ends the reads there, its listing goes
unread, ten minutes later it holds, and the one unit that earns buys nothing until a new version is proved. KM1 and the
attestation's reader read the same way and are left as they are (map §7 item 294): KM1 ends about 2027-01-02 (map §9 O9),
and what it has bought is held to settlement whatever it reads.

### 1.2 What the second version does

| where | the first version | the second |
|---|---|---|
| **a request's host** (`Hosts`) | one host | a `GET` to the read host, everything else to the trading host, each over a connection of its own |
| **a connection's age** (`Line`) | kept as long as it holds, in use every few seconds | used again only within `20` s of its last use, opened anew after |
| **before a whole minute that may buy** (`turn`) | nothing | three seconds before it both connections are opened, where they are not fresh, so that neither its books nor its order waits for a handshake |
| **`reprove`** | — | this code proved over the state of a unit that serves (§3.2) |
| **`ready`** | asks a start's cash, `20` USD | of a unit that has served, ten cents: its money stands in purchases not settled yet |
| **`live`** | five checks | a sixth: no order of the unit's own without an answer |

**Nothing of the rule, of the size, the ceiling, the loss limit, the reading, the holds, the stops or the messages is
changed**: TZ-79 §1 stands whole, its look at seven units among it, and the unit goes on from its own state and orders.

### 1.3 The trap in the simple change

Sending orders to a host of their own leaves that host's connection idle between them, and a load balancer closes an idle
connection — Amazon's, behind which both hosts stand, after sixty seconds where nothing else is set. **Of GF1's first `192`
live orders, `71%` came more than sixty seconds after the one before** [the live records of 2026-12-21 to 2026-12-23]. An
order sent on a closed connection has no answer: the unit looks for it for half a minute, does not find it, and by its own
rule takes the side as bought and holds its money for two days — a purchase lost in silence, no hold and no stop. **Over
GF0's seven days on the stand-in, whose hosts close a connection idle for sixty seconds, the simple change makes `130` of
`216` purchases and loses `86`; this version makes all `216`** (§5). So the connection's age is the unit's own to know, the
self-test's stand-in closes idle connections in every flow, and G-LIVE reads that no order went without its answer.

### 1.4 The outcomes of this run, fixed before it

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing touched; GF1 runs on by its first version |
| `B-DEPLOY END exit=0` | the second version runs; G-LIVE twenty minutes after its start |
| `exit=1` at G-READY | GF1 was not stopped. Where `R1` or `R6` is its one FAIL — trading paused, the day's markets not open — the block again, `sleep 1800 &&` before it, twice at most; else the report quotes the FAIL |
| `exit=1` at G-REPROVE, `books [0, 0]` in its record's line, `G-RESTORE PASS` | no gas market is quoted on both sides yet; the first version runs on: the block again, `sleep 1800 &&` before it, twice at most |
| `exit=1`, any other, `G-RESTORE PASS` | the first version runs on, unless the line says a stop record keeps it stopped; the report quotes the FAIL and the ten lines before it |
| `exit=1` and `G-RESTORE FAIL` | **GF1 does not run: the first line of the report**, and to the Boss at once, in Russian: «GF1 сейчас не работает: купленное держится до расчёта, новых покупок нет. Причина — в отчёте, архитектор даст следующий шаг.» |
| `exit=5` | a stop record stands, or the unit was disabled by hand: someone's decision, which this run does not undo; nothing touched, and the report says which |
| `exit=6` | the second version ran already: G-LIVE is read, and the report says so |
| G-LIVE FAILs, but `L5` alone | **B-RESTORE** (§3.4): the first version put back; the report names the check |
| G-LIVE FAILs, `L5` alone | a hold, a state that ends by itself: GF1 is left as it runs, and the report names its ground |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/gf1-bot.py`, replaced, and `research/tz86-gf1-read-host.py`, new, byte for byte Appendices A and B, on branch
   `tz-86-gf1-read-host`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-86-gf1-read-host-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request.

**The capture host.** *Written:* `/root/tz86-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report; the session's
scratchpad, §9's two logs. *Removed, under §3.3 and §9 alone:* `/root/tz86-work/` with its worktree, and the directories
`I scratch` names earlier.

**The Kalshi host.** *Written and removed by §9:* `/root/tz86-work/**`; the self-tests' trees, by themselves. *By
B-DEPLOY:* `/root/gf1-bot-svc/gf1-bot.py`, replaced `0600`; the reprove's record `prove-2.json`, its lines in GF1's own
orders and journal, and from the start GF1's own record, in `/var/lib/gf1-bot/`. *Units:* `gf1-bot.service` stopped once
and started once — and once more each by G-RESTORE — its unit file and its enablement unchanged; the transient
`tz86-deploy-<second>.service` and the scope of §0.6's self-test. *Read:* §0.6's; GF1's own files; the key, the Key ID,
the token and the chat GF1 trades by, by its signing modes alone; `/proc`; and G-STUDIO's reads, TZ-72's.

**Prohibited, each absolutely:**

1. No committed file is modified on `main`, where every `frozen` row of map §0 is byte-identical at run end. **Named
   exemption, on the branch alone:** `engine/gf1-bot.py`, item 1 above.
2. **Nothing of KM1's, of K2's, of WX2's, of the attestation's reader's or of the studio's is written, moved, removed or
   restarted.** GF1's own hook refuses it a path of KM1's, K2's or the reader's (`PROTECTED`), and every write outside
   `/var/lib/gf1-bot/`.
3. **No other unit's tree or credential is opened** on either host. **Named exemptions, shell reads alone:** §0.3's `df`,
   `find` and `grep -c` of the recorder's store; §0.6's `sha256sum` of K2's file in KM1's directory and K2's own `logins`;
   the units' states by `systemctl show`.
4. **No unit is started, stopped, enabled or disabled but `gf1-bot.service`, stopped and started as above, and the
   transient ones.** No key, token, account, file system, package or setting of either host is changed.
5. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
6. **No process** of the unit's but `systemctl` in its `unit` and `live`; of the instrument's but `git` and `stat` on the
   capture host, and `systemctl` and `docker` in `studio`, TZ-72's reads of them alone; and the shell's own commands as
   §0, §3, §9 and Appendix C name them.
7. Nothing is pushed to `main` except the report of item 2 above; no dataset, archive or binary enters git history.
8. **No address, private key, token, chat's id, whole Key ID or whole order id is printed, copied or published**: GF1
   prints no more of an id than its first eight characters, and G-PRINT reads every log (§3.5). This binds the Executor's
   own reads (map §7 item 118): no file of `/etc/kalshi-bot`, `/var/lib/gf1-bot`, `/var/lib/k2-bot`, `/var/lib/km1-bot` or
   `/root/.ssh` is printed by any command but this TZ's.
9. **Of the Boss's own orders, fills and positions nothing is printed:** GF1 prints and records the count of markets that
   differ, and no more.
10. **The branch is pushed before the host runs its code, and `b-deploy.sh` is run by §3.2's and §3.4's lines alone.**

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **Where the session's container restarts and loses a background command**, the same block is
run again; each appends under a new `date -u` line. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and
B-RECLAIM-OWN without its `worktree remove`; after it, the run goes to §3.5 and §9.

### 3.1 The branch and its two files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-86-gf1-read-host /root/tz86-work/wt origin/main
for f in engine/gf1-bot.py research/tz86-gf1-read-host.py; do install -m 0644 "/root/tz86-work/stage/$f" "/root/tz86-work/wt/$f"; git -C /root/tz86-work/wt add "$f"; done
(cd /root/tz86-work/wt && sha256sum engine/gf1-bot.py research/tz86-gf1-read-host.py)
git -C /root/tz86-work/wt commit -m "TZ-86: GF1's second version - every read by Kalshi's read host, every order by its trading host on a connection never stale - engine/gf1-bot.py; the run's instrument, research/tz86-gf1-read-host.py"
git -C /root/tz86-work/wt diff --numstat origin/main HEAD
git -C /root/tz86-work/wt push -u origin tz-86-gf1-read-host; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-86-gf1-read-host
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's two hashes; `--numstat` two lines, `374 38` of
`engine/gf1-bot.py` and the instrument's line count and `0`; `ls-remote` the commit the worktree's `HEAD` names. Where
`git push` fails on the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote).
Then `gh pr create --base main --head tz-86-gf1-read-host --fill` into `logs/31-pr.log`. **B-DEPLOY is not run before the
push is read on `origin`:** the code the host runs is the branch's.

### 3.2 B-DEPLOY — read beside the first version, proved, put in its place

**It is run only after §3.1's push, §0.6's self-tests and G-LOGINS PASS.** Appendix C, on the Kalshi host under
`systemd-run`, so that no dropped connection ends it; one paste, a background command, the Executor's attempt first and
the Boss's where it is refused:

```
cd /root/tz86-work && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; } && E() { K 'grep -c "B-DEPLOY END exit=" /root/tz86-work/logs/60-deploy.log 2>/dev/null'; } && n=$(E; true) && { date -u; K 'systemd-run --unit=tz86-deploy-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz86-work/b-deploy.sh'; echo "run exit=$?"; } >> logs/32-start.log 2>&1; for _ in $(seq 1 120); do tail -n 1 logs/32-start.log | grep -qx 'run exit=0' || break; sleep 30; e=$(E); [ "${e:-0}" -gt "${n:-0}" ] && break; done; K 'cat /root/tz86-work/logs/60-deploy.log' > logs/32-deploy.log; tail -n 40 logs/32-deploy.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log whole in
`logs/32-deploy.log`, every run of it under its own `BEGIN`, its last line **`B-DEPLOY END exit=N`**. **Its steps, each
gated on the one before it:** KH and the staged bytes of both versions; the five frozen files and the unit file GF1 runs
by, as they were; the unit enabled and no stop record, or nothing is touched; **G-READY**, `7 of 7`, by the second
version's own code beside the first, which trades on; the first stopped by systemd; **G-REPROVE**, each of its eight
gates, by the second's own code from the work tree (`reprove_flow`) — **G-STATE**, a unit that has served by a code that
was proved; **G-FEED**, every open gas market's trades read until no more than three are behind Kalshi's volume;
**G-OWN**, GF1's last purchase found by the read host and its fills summing to it; **G-BOOKS**, a batch of books read
whole; **G-BUY** and **G-FEE**, `0.01` contract bought at the ask nearest `0.50` and its fill, price and fee confirmed;
**G-NONE**, one contract bid for at one cent, which meets nothing and rests nowhere; **G-KEPT**, the unit's state byte for
byte as it stood; then its bytes in the first's place, read back; `since=` and the start; **G-UNIT**, 20 s after the unit's
start line: active, running, enabled, not restarted. **No unproved code is ever installed: a host that boots in the middle
starts the first version again.** **A FAIL once the first is stopped is G-RESTORE:** the first's bytes put back and read,
and the unit started by them, unless a stop record stands. §1.4 says when the block is run again.

### 3.3 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz86-work/scratchpad.path)")"` into `logs/33-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz86-work && date -u >> logs/33-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/33-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/33-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz86-gf1-read-host.py reclaim "${D[@]/#/$P/}" >> logs/33-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.4 G-LIVE — the second version twenty minutes after its start, and B-RESTORE

A background command, run where B-DEPLOY ended `exit=0` or `exit=6`:

```
cd /root/tz86-work && N=$(grep -o 'since=[0-9]*' logs/32-deploy.log | tail -n 1 | cut -d= -f2) && w=$(( N + 1200 - $(date -u +%s) )) && { [ "$w" -le 0 ] || sleep "$w"; } && date -u >> logs/34-live.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "cd /root/gf1-bot-svc && nice -n 19 /usr/bin/python3 -B gf1-bot.py live $N; echo live exit=\$?; nice -n 19 /usr/bin/python3 -B gf1-bot.py status; cd /root/tz86-work && /usr/bin/python3 -I -B tz86-gf1-read-host.py studio" >> logs/34-live.log 2>&1; echo "read exit=$?" >> logs/34-live.log
```

**`G-LIVE PASS: 6 of 6` and `live exit=0`** (`live_checks`, over the unit's own journal): the unit active and running;
no stop record; one start since, this code's, no error and no stop; at least three quarters of the whole minutes since
decided within `10` s each; no hold; no order without its answer. After it, `status`, and the host's room, memory and
units again. **B-RESTORE**, where §1.4 asks for it, one paste, a background command, its log `logs/34-restore.log`:

```
cd /root/tz86-work && date -u >> logs/34-restore.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host '/bin/bash /root/tz86-work/b-deploy.sh restore; echo "restore exit=$?"; tail -n 12 /root/tz86-work/logs/60-deploy.log' >> logs/34-restore.log 2>&1; tail -n 14 logs/34-restore.log
```

`G-RESTORE PASS` and `restore exit=0`: the first version's bytes back and the unit running by them.

### 3.5 The closing reads, and G-PRINT

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-86*' 'refs/tags/tz-86*'` into `logs/35-refs.log`. Then, into `logs/35-print.log`:

```
cd /root/tz86-work && grep -H -c -E '(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)' logs/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '[0-9]{8,10}:[A-Za-z0-9_-]{35}|PRIVATE KEY|ghp_|github_pat_' logs/* | grep -v ':0$'; echo "G-PRINT secret grep exit=$?"; grep -H -c -E '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' logs/* | grep -v -E '^logs/(03-host-gate|33-scratch|33-reclaim-scratch)\.log:|:0$'; echo "G-PRINT UUID grep exit=$?"
```

**G-PRINT** — no log holds an IPv4 address, a token's or a private key's form, or a whole UUID but the session
directories' names the three logs named print: all three `grep`s list no file, each `exit=1`. Where it FAILs, the report
names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's twelve lines; the self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it | `logs/00-` to `06-` |
| **B-DEPLOY** | `G-READY PASS: 7 of 7`, twice — beside the first version, and the reprove's own; `G-REPROVE PASS`, each of its eight gates; `G-UNIT PASS`; `END exit=0` | `logs/32-deploy.log` |
| **G-RESTORE**, where B-DEPLOY FAILs once the first is stopped, or B-RESTORE is run | `G-RESTORE PASS` | `logs/32-deploy.log`, `logs/34-restore.log` |
| **G-LIVE** | `6 of 6`, where the second version runs | `logs/34-live.log` |
| **G-PRINT** | three `exit=1` | `logs/35-print.log` |

**§0 alone BLOCKs.** The verdict this TZ exists for is **GF1 running by the bytes of Appendix A, its reads by Kalshi's read
host, or the gate that kept it on its first version**. This run judges none of its trades.

---

## 5. The code, and what proves it

**GF1's second version**, Appendix A, is the first's bytes with §1.2's changes and no other: `38` committed lines
replaced, `374` written, `187` of them its self-test's. Its frozen files load as before, each by its SHA-256.

**Its self-test, `97` checks, `23` more than the first's**, keeps every one of the first's and puts every flow of it over
the unit's own `Hosts` and K2's own `Link`: in the place of the socket stands `Wire`, which opens in a quarter of a second,
closes a connection idle for sixty, serves a `GET` on the read host alone and everything else on the trading host alone,
and refuses the rest. **In every flow no read is asked of the trading host, no order of the read host, none meets a
connection its host had closed, and each order goes on one opened before it.** Beside it: the second version proved over a
unit at its ceiling with `73` purchases open, its state byte for byte as it was; refused where the unit was never proved,
never served or its last prove failed, with the cash short, the tapes or the fills unserved and the read host refusing;
and served on from the first's own state, its purchases the replay's. **Each of `35` defects put back one at a time fails
it**, an idle connection used again and none opened before the minute among them.

**GF0's own seven days, by this code** [the Architect, 2026-12-24, deciding nothing]: the unit run turn by turn over
TZ-78's kept orders and quotes, its hosts closing a connection idle for sixty seconds — **`216` of `216` purchases GF0's,
by market, side, minute and ask, and none beside them**; `184` won, `+17.23` USD after Kalshi's rounded fees, the first
version's own figures (TZ-79 §5); every one of `9,715` whole minutes decided, every one of `3,201` signals known at most
`64.7` s after its order; no order lost and none on a connection opened late. The same code with its connections kept
whatever their age, which is the simple change of §1.3: `130` of the `216`, `86` orders without an answer, `+10.69` USD.

**On Kalshi's live public hosts** the unit's own `Hosts` read the exchange's status, a series, two closed gas markets and
a book by the read host, on one connection after nineteen idle seconds and on a new one after twenty-two.

**The run's instrument**, Appendix B, `4` checks, is TZ-79's committed instrument pointed at this run, as TZ-82's was.

**Every block of §0 to §9, verbatim from this file, on a pair of booted doubles** [the Architect, 2026-12-24] — each host
an Ubuntu 24.04 under its own systemd with an `sshd` of its own; on the Kalshi host's, GF1's first version proved, started
and trading, KM1's and WX2's units stood in, the studio absent; Kalshi's two hosts and Telegram's behind TLS at their own
names on the real clock, a connection to Kalshi closed once idle for sixty seconds; the capture host's with the repository and an
`origin` of its own; the pinned host key answered to by the interpreter's start file, no byte of a file changed for it, and
G-LOGINS, which knows the real hosts' keys alone, read and not gated there. **The change itself:** `75` s from the first
version's stop to the second's start line; G-LIVE `6 of 6` twenty minutes on, `19` of `20` minutes decided — the first
passed while the tapes loaded — `58` orders answered and none lost, the trading host refusing every `GET` all that time and
asked for none, `708` reads on the read host. **And each way it ends short:** `ready=0` before 13:20 UTC; the read host
silent at G-READY, the first version untouched; silent once the first had stopped — G-REPROVE FAIL, and the first read running
again `36` s after its stop; the Boss's stop falling into the reprove — G-UNIT FAIL, the first's bytes back and GF1 stopped,
as he asked; a stop record standing, and the unit disabled by hand — `exit=5`, nothing touched; the same block again —
`exit=6`; B-RESTORE; both hosts left clean.

---

## 6. Cost

The self-tests: the instrument's `10` s, GF1's `28` s in the Architect's runs, a few times that on either host's one
processor. `fingerprint`, `number`, `scratch`, `studio`: seconds. **B-DEPLOY:** `ready` about sixty requests at ten a
second, the first version's own beside them; the reprove the same sixty, then `250` markets' trades once, four a second,
about a minute, its fail-fast three passes of `300` s; its purchase, five markets at most, its fill waited for `30` reads
a second apart; the unit's start line `360` s at most and `20` s more, and as much again where G-RESTORE runs — under
`2,700` s in all with every wait at its longest, no compute of note; the reading loop's bound, `120` reads `30` s apart,
`3,600` s of waiting. **GF1 stands still from its stop until its tapes are read again: some three minutes** — `75` s
to its start line on the double, and a minute more to its first decided minute. G-LIVE a wait of `1,200` s. **No check
reaches `3,600` s of compute.** The unit asks Kalshi what it asked before, and opens a connection or two a minute while it
watches a market.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; twelve lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 | the script's asserts |
| V2 | the self-tests | the instrument's `SELFTEST PASS: 4 checks` on each host, here also `67 of 67`; GF1's `SELFTEST PASS: 97 checks` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-24-c; anchors 6 of 6, 4 re-derived; rows 119: frozen 116 of 116 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §0.6 | the access, the hashes, `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it; `studio exit=0` | yes |
| V6 | §3.1 | §0.1's two hashes; two files on the branch, as `--numstat` is said to print them; the pull request opened | yes |
| V7 | B-DEPLOY | `G-READY PASS`, `G-REPROVE PASS`, `G-UNIT PASS`, `END exit=0` | read |
| V8 | `live` | `G-LIVE PASS: 6 of 6`, or the FAIL it reads | read, where run |
| V9 | §3.3, §3.5 | each earlier directory removed, `exit=1`; G-PRINT three `exit=1` | yes |
| V10 | every mode of the instrument's | `refused by the hook 0`; `PEAK` under `65,679,360` | recorded |
| V11 | §9 | `RECLAIM PASS`; `tz86-work exit=1` on both hosts; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`: B-DEPLOY's log and `live`'s, whole; §0.3's, §0.6's and §3.5's reads
— of G-LOGINS its lines `L1` to `L5`, its `ACCOUNT` lines and its last two alone. In `## 4. Gate`: §4's table filled
from the logs, and **§1.4's row the run took**. **First in the report, three plain lines for the Boss:** which version GF1
runs by, since when, and for how long it stood still; what its first twenty minutes read, its orders and their answers in
milliseconds among it; his next action. Every figure is quoted from a line the unit, the instrument or a block printed
(map §7 item 82).

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The Kalshi host**, one line, the Executor's attempt first:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'rm -rf /root/tz86-work; test -e /root/tz86-work; echo "kalshi tz86-work exit=$?"' >> /root/tz86-work/logs/9-kalshi.log 2>&1; cat /root/tz86-work/logs/9-kalshi.log
```

   `kalshi tz86-work exit=1`. GF1's code and record, KM1's, K2's, WX2's, the reader's and the studio's stay.
2. **The report's draft**, `CryptoReports/TZ-86-gf1-read-host-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
3. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz86-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz86-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz86-gf1-read-host.py reclaim /root/tz86-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the reports name by hash and every file under `logs/` copied into
   `/root/btc-forensics/` as `tz86-work--<path with / as -->` by exclusive create, its hash checked; the worktree asserted
   to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map §7 item 119): it is quoted
   whole in the report.
4. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz86-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz86-work/wt && rm -rf /root/tz86-work && test -e /root/tz86-work; echo "tz86-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz86-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's
   two.
5. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-24 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-86-gf1-read-host.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `119` rows, read by `fingerprint`; the eight committed files §0.1 copies, `engine/gf1-bot.py` among them as the first version; `engine/gf1-bot.py`, replaced, and `research/tz86-gf1-read-host.py`, new, on the branch; `CryptoReports/TZ-86-gf1-read-host-report.md`, new on `main`. **Entry points:** §0.0's read and §0.1's script; the instrument's `fingerprint`, `number`, `scratch`, `reclaim`, `studio` and `selftest`; GF1's `host`, `ready`, `reprove`, `unit`, `live`, `status`, `selftest` and, by systemd, `serve`; K2's `logins`; Appendix C, with `restore` and without; the shell blocks. **Outputs:** `23` logs under `logs/` on the capture host, one on the Kalshi host, §9's two in the scratchpad; the stage, the worktree and the forensic copies; the branch, its pull request and the report; on the Kalshi host §2's list. **Intersections by path:** item 1 of §2 — `engine/gf1-bot.py` on the branch, named; items 2 and 3 — §0.6's `sha256sum` of K2's file and `logins`, the units' states, named; item 4 — `gf1-bot.service` and the transient units, named; item 7 — the report alone on `main`, named. **By content class:** the account's cash and GF1's own purchases are printed by `ready`, `reprove` and `live`, as TZ-79's were; ids cut to eight characters; the Boss's own trades by none (item 9); prices of the event then trading, on GF2's dates (map §9 O18), by GF1's own record alone, which that row allows, and by `reprove`, which computes no rule |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over each appendix as §0.1's own script extracts it from the assembled file; `2 × ⌈84,000,000 × 1.199⌉ = 201,432,000`, `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, `5,661,691,000`; `71%` of `192` orders — a script over the live records' Release; the seven days' `216`, `184` and `+17.23` — the unit run over TZ-78's published rows, against the census's own fills. **Quoted from committed artifacts:** the revision, `119`, `116`, `2`, `1`, the anchors and the copied files' hashes — map §0; `31612203008` and `e3975b5d…` — map §6; `46,628,864` — map §3; the three key fingerprints — `engine/k2-bot.py` and TZ-79 §0.6; `67 of 67` — TZ-56a's instrument. **The appendices' own:** `97`, `4`, `7 of 7`, `5 of 5`, `6 of 6`, the eight gates, `eleven files` and the exits — their counts and format strings, read off their runs on their final bytes. **No expectation depends on a quantity this TZ measures** |
| **C3** | shape of every diff | `engine/gf1-bot.py` against `a1a9f78`: `38` committed lines replaced — of the unit, the two docstrings, `K_HOST`'s comment, `NET`, `SIGNING`, `WRITERS`, `open_venue`'s client, `ready_flow`'s signature, docstring and `R3`, `mode_ready`'s call and docstring, `prove_order`'s first and last purchase, `prove_flow`'s feed, moved whole into `feed_all`, `turn`'s sleep, `live_checks`' last line, `main`'s table and usage; of its self-test, the modes' table, the calls that name the stand-in, G-LIVE's count — and `374` written. `research/tz86-gf1-read-host.py` and the report — new, absent at `a1a9f78`: none |
| **C4** | cost of every check | Each at its population's upper bound (§6): the self-tests their own fixed populations; `fingerprint` the `116` files of its rows and the map; the reprove's three passes over `250` markets' trades; the unit's start line `36` reads `10` s apart, ended at once where the unit has failed; the reading loop's bound, `3,600` s, above the sum of what it waits for, `2,700`. **Peak memory** — the self-test's `78,532,608` bytes on Python 3.12.3 and `75,837,440` on 3.13, each the highest of its runs, under `84,000,000`, §0.4's bound. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file: `119` rows; `17` blocks in §0 to §9; §0.1's twelve files — three appendices, the first version, five files GF1 loads and three the instrument loads; §0.6's eleven — six in `engine/`, one in `v1/`, the script and three instruments; §0.3's six conditions; §1.2's six rows, §1.4's ten, §4's five, §7's eleven; the reprove's eight gates; `97` checks and `35` defects. **The three appendices' lines, bytes and hashes** stand in §0.1's table and its script, and the first's in Appendix C |
| **C6** | every population | The peaks — each mode's own process; `MemAvailable` and free space — the host named beside them; G-LIVE — the unit's journal from the start's second; the `192` orders — GF1's, the prove's among them, to the end of 2026-12-23; the seven days — TZ-78's census of the events dated 2026-12-14 to 2026-12-20; G-LOGINS — the journal's acceptances since the boot and `wtmp`'s sessions; G-PRINT — every file of `logs/`; the doubles' — their own hosts |
| **C7** | every signature and every behaviour | **Read at `a1a9f78`:** `engine/k2-bot.py` — `class Conn4(http.client.HTTPSConnection)` (548), `class Link` (563), whose `__call__` raises what a dropped connection raises, `self.close()` before it; `def floors(…)` (448); `def proved(paths, code_sha)` (993); `def kh_checks(…)` (1658); `def mode_logins(…)` (1776). `research/tz58-kalshi-host.py` — `def call(self, method, path, query=None, body=None, signed=True)` (760) — `except (OSError, http.client.HTTPException, ssl.SSLError) as exc: return Reply(0, {}, None, None, err_of(exc))`, a write's lost answer never sent again. `engine/km1-bot.py` — `def policy(mode, event, args, paths=None)` (302) — `return None if host in NET.get(mode, ()) else …`. `research/tz79-gf1-unit.py` — `def host_lines(root="", runner=run)` (92), `def main(argv)` (182). `research/tz56-k0-favourite.py` — `mode_fingerprint` (1286), `mode_number` (1324), `def mode_scratch(own)` (1383), `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `def answer(self, coid, r)` (713) — `self.note(coid, status="lost", …) if f is None`; `def turn(self)` (1023); `class Line(R.Link)` (1135); `class Hosts` (1171); `def ready_flow(u, least=READY_CASH)` (1196); `def mode_ready(…)` (1225); `def prove_order(u, rec)` (1242); `def feed_all(u, rec)` (1274); `def own_reads(u, rec)` (1357); `def reprove_flow(…)` (1377) — `rec["G-KEPT"] = R.read_text(paths.state, "") == kept and …`; `def mode_reprove(…)` (1408) — `exit 4` on FAIL and `not run again` where this code was proved; `def live_checks(…)` (1478); `def mode_serve(…)` (1512) — exit `3` where a stop record stands, `BLOCKED: no prove of this code read PASS`; `class Wire` (1742) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition included, on revision `2026-12-24-b`, and item 294 as this TZ's revision carries it; §6's rows by their names; §9's O7, O9, O14 and O18; contract §1, §5, §8 to §10; CANON hard rules 2, 5, 10 and 13 to 17, OWNER, PART IV and PART VI; TZ-79 §1 to §9 and its report. **Duties discharged (CANON PART VI's fifth rule):** item 219 — every mode under its own policy in the self-test; items 212 and 220 — G-LOGINS; item 221 — the two worktrees named; item 264 — a lag a wait or a hold; item 271 — `system.slice` and the unit file unchanged; O14 — the memory and `/` on the host read by this TZ. **CANON hard rule 17:** this TZ replaces a `frozen` row while TZ-85 waits; TZ-85 §0.2 takes whatever table the map in force holds, so this merge, which lands with the map revision that carries its rows, waits for no report. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` over Appendices A and B — no finding; `bash -n` and `shellcheck` over Appendix C — no finding. **Every mode of Appendix A but `prove` and `clear-stop`, whose code no step of this run calls, run on the double**, and every one by the self-test under its own policy; **every block of §0 to §9 verbatim from this file** (§5). **Found and repaired in writing it:** §1.3's trap, met in reading `Link` and shown by the double before the self-test knew it; a reprove refused by the unit's own ceiling, and one refused for want of a dollar where a busy day leaves cents; a reprove run from the installed copy, which left unproved code behind a reboot; six minutes waited for the start line of a unit that had already failed |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that both hosts stand as map §6 names them — §0.3 and §0.6; **(2)** whether Kalshi's read host answers the
Kalshi host, over IPv4 and with this key — G-READY, before the first version is stopped; **(3)** how long Kalshi keeps an
idle connection — no figure rests on it but that it is above `20` s, and G-LIVE's `L6` reads the outcome; **(4)** whether the
session's classifier lets the Executor run B-DEPLOY — §3's pastes.

---

## Appendix A — `engine/gf1-bot.py`, GF1's second version, byte for byte

```python file=engine/gf1-bot.py
#!/usr/bin/env python3
"""GF1's unit - following the informed orders in Kalshi's fifty state gas markets, one contract a fill, held to
settlement, from the Boss's main account, on the Kalshi host in Stockholm (GF0, TZ-78; TZ-79). Its second version,
TZ-86's: every read goes to Kalshi's read host and every order to its trading host, as Kalshi asks since 2026-12-24;
nothing of the rule, of its money, of its reading or of its messages is changed.

The rule is GF0's and TZ-78's own code decides every purchase: a taker order of at least ten contracts at an average
price p in [0.03, 0.97] is a signal; from the first whole minute 120 s after it to 1,800 s after it - or the side's
next signal, or the market's close - the first whole minute whose ask on that side lies in [0.50, 0.95] and is at most
p buys the side at that ask, once a market and side. This file gives `follow` the orders of Kalshi's own tape and the
book it reads at each whole minute, sends what `follow` answers for that minute alone, and keeps the money.

    serve          the unit, as systemd runs it. Every FEED_S the state gas markets' listing: a market whose volume
                   passed the contracts of its tape has its trades read again, whole. At every whole minute the books
                   of the markets with a signal 120 to 1,800 s old, in one read; where `follow` answers a purchase the
                   market's trades are read once more, `follow` asked again, and one immediate-or-cancel order of SIZE
                   contract sent at that ask. A minute read later than MINUTE_LATE_S is passed over, and an order that
                   met nothing leaves its side free: `follow` goes on at the next minute. Every LEDGER_S its fills by
                   their orders' ids, its markets' results, the account's cash and positions; its loss limit; its
                   reading by days at LOOKS; its reports and the one command that acts, «Стоп», in the Boss's pinned
                   chat. A state that ends by itself - Kalshi's refusal of the key or of its orders, its reads
                   unserved, the host's clock, the room on `/` - holds it: no order, until it ends. It stops - a stop
                   record that holds across restarts and boots, exit 3 - on «Стоп», on its settled loss at LOSS_LIMIT,
                   on its reading NO EARN and on a fill that is not what its order asked. What it bought is held to
                   settlement whatever stops it.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    ready          G-READY: the account, the fifty series, the open markets and the bot read, by both of Kalshi's hosts'
                   client; it writes nothing and may be read beside the unit that serves; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts: every open gas market's trades read whole;
                   its books; PROVE_SIZE contract bought at an ask and its fill, price and fee confirmed; an order that
                   meets nothing left nowhere; the Boss's «Стоп», the stop record written. Its record is prove-N.json;
                   exit 4 on FAIL
    reprove        G-REPROVE: this code proved over the state of a unit that has served, before it serves it: every kind
                   of read the unit makes, by Kalshi's read host, its own last purchase found there; PROVE_SIZE contract
                   bought and an order that meets nothing, by its trading host; the unit's state left as it was. Its
                   record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way the
                   unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it
    live SINCE     G-LIVE: the unit since that epoch second, from its own journal; exit 4 on FAIL
    selftest       this file's checks on literals, temporary trees and an in-process stand-in of Kalshi and Telegram,
                   every flow under its own mode's audit policy

The Boss trades by hand in the same account: the unit knows its own orders by their ids and asks Kalshi for those
alone; no other order, fill, position or movement of cash is its own, none stops it and it cancels none. Its money is
its own fills' cost and fees less their markets' results. It uses K2's key and K2's Telegram bot: K2 is retired, its stop
record stands and its unit is disabled (TZ-79 section 3.2).

Nothing of the rule, of Kalshi's client, of the ledger's rows or of Telegram is written again: TZ-78's rule, TZ-58's
Ed25519 and client, TZ-56a's instants, K2's and KM1's rules are taken by name from their frozen files beside this one,
each by its SHA-256, and nothing else of any of them runs (load_frozen). IPv4 alone. No mode prints the private key, the
bot's token, an address, the chat's id, or more of the Key ID or an order's id than its first eight characters.

Written for CryptoTZ/TZ-79-gf1-unit.md, its second version for CryptoTZ/TZ-86-gf1-read-host.md. The TZ is the
specification.
"""

import ast
import base64
import bisect
import builtins
import calendar
import collections
import datetime
import decimal
import email.utils
import gc
import hashlib
import http.client
import itertools
import json
import math
import os
import re
import signal
import socket
import ssl
import subprocess
import sys
import time
import traceback
import types
import urllib.parse
from decimal import Decimal as D
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("gf1-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "gf1-bot.py"
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- where it lives -------------------------------------------------------------------------------------------------

SVC = "/root/gf1-bot-svc"                # this file and the five frozen files it takes rules from
ETC = "/etc/kalshi-bot"                  # K2's key k1-stockholm, its Key ID, the Boss's bot's token and pinned chat
VAR = "/var/lib/gf1-bot"                 # the unit's state, orders, journal, prove records and stop
UNIT = "gf1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/var/lib/km1-bot",
             "/root/km1-bot-svc", ETC + "/km1", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc", "/root/.ssh")
FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "tz78": ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
          "km1": ("km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask", "said",
              "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["DELTA", "C60", "dec60", "us_of"]
TZ78_NAMES = ["DAY", "US", "STATES", "PREFIX", "SERIES", "BINS", "MARKETS_A_DAY", "MIN_ORDER", "P_LO", "P_HI", "A_LO",
              "A_HI", "DELAY_S", "WAIT_S", "FEE", "MIN_FILLS", "DELTA", "MONTHS", "day_tag", "dec_text", "orders_of",
              "signals_of", "quote_index", "standing", "ask_of", "follow", "money", "look_reading", "t_text", "t_tail"]
KM1_NAMES = ["IPV4", "WRITE_FLAGS", "CHANGE_EVENTS", "HOOKED", "_under", "_path", "_writing", "policy", "num",
             "tg_command", "KEYBOARD", "DIGEST_HOURS", "BATUMI_S", "NIGHT_H", "EVENING_H", "slot_of", "asleep",
             "clock_text", "book_of", "decimal_text", "err_parts", "create_kind", "Stop", "Wait", "Term"]
K2_NAMES = ["CAPTURE_MARK", "CENTICENT", "Conn4", "HOST_KEY_DIR", "Journal", "KALSHI_HOST_KEY", "LIVE_HOSTNAME",
            "LIVE_HOST_KEY", "Link", "PRIMARY", "TAKER", "Tg", "TgError", "append_order", "chat_commands", "day_text",
            "disk_available", "ensure_dir", "fee_model", "file_state", "fill_row", "first_label", "floors", "fr", "fx",
            "host_keys", "iso_epoch", "kh_checks", "load_json", "load_key", "mem_available", "meminfo", "peak_line",
            "print_checks", "private_file_ok", "prove_paths", "proved", "read_chat", "read_text", "read_token",
            "resolve4", "stop_record", "sub_cash", "usd", "usd_signed", "utc", "write_atomic", "write_private",
            "write_stop"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR):
        self.etc, self.var = etc, var
        self.key, self.pub, self.keyid = etc + "/ed25519.key", etc + "/ed25519.pub", etc + "/key-id"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.state, self.orders = var + "/state.json", var + "/orders.jsonl"
        self.stop, self.stops, self.journal = var + "/stop.json", var + "/stops", var + "/journal"


P = Paths()

# ---- the venues -----------------------------------------------------------------------------------------------------

UA = "btc-5m-twap-gf1"
K_HOST = "external-api.kalshi.com"       # Kalshi's trading host: every POST and every DELETE
K_READ = "external-api-read.kalshi.com"  # its read host: every GET, the account's own reads among them. Kalshi opened
#                                          it on 2026-12-24 and ends reads by the trading host "in the coming weeks" (its
#                                          changelog and its page of API environments, read that day)
K_PREFIX = "/trade-api/v2"
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second, beside KM1's 10, of the Advanced tier's 30
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- GF1's terms: TZ-79 section 1; the rule's own are TZ-78's file's -------------------------------------------------

SIZE = Fr(1)                             # contracts a fill
PROVE_SIZE = Fr(1, 100)                  # contracts the prove buys once: Kalshi's smallest
LOSS_LIMIT = Fr(20)                      # USD: the settled loss that stops it
READY_CASH = Fr(35)                      # USD at a first start: GF0's heaviest day laid out 34.03, fees included
REPROVE_CASH = Fr(1, 10)                 # USD at a reprove, whose two orders take under two cents: a unit that serves
#                                          may hold all but its last cents in purchases not settled yet
FRESH_S, DIAL_S = 20, 2                  # a connection to Kalshi serves again this long after its last use: a load
#                                          balancer closes an idle one, Amazon's after sixty seconds where nothing else is
#                                          set; and the wait each step of its opening may take, GUARD_S before a minute
SUB, SHARD = 0, 0                        # the main account and the shard its cash and these markets are on
FEE_TYPE = "quadratic"                   # a series on another fee type is not traded
LOOKS = {7: "5.7089638957809215082", 14: "4.1013404820893139696", 21: "3.7538822509973952966",
         28: "3.6036779515531635381"}    # the reading's looks, in units - days of MIN_FILLS fills or more, every one
#                                          settled - each with its one-sided critical t at 1/1600, so that the four
#                                          together read a wrong answer in at most 1 of 400: mpmath 1.4.1 at 50 digits,
#                                          rounded up at the 20th significant digit (TZ-79 section 1.4)
DONE = ("sent", "filled", "lost")        # an order whose side of its market is taken
ENDED = ("closed", "determined", "disputed", "amended", "finalized")     # a market that trades no more

FEED_S, LEDGER_S, TG_POLL_S, HEALTH_S, EVENT_S = 30, 60, 5, 3600, 300
MINUTE_LATE_S = 10                       # a minute's books read later than this after it are not that minute's quote
GUARD_S = 3                              # nothing long begun this close to the next whole minute
LIST_MAX, BOOK_BATCH = 250, 100          # tickers a listing's read, and a read of books, name at most
TAPE_GAP_S = 0.25                        # between two tapes read: Kalshi counts a read of trades 50 tokens of the 300 a
#                                          second its Advanced tier refills, which KM1's requests draw on beside it
READS, READ_GAP_S = 30, 1.0              # the reads of an order whose create was not answered
PENDING_MAX_S, LAG_MAX_S = 600, 86400    # reads unserved this long hold the unit; a fill Kalshi has not listed this long
REFUSED_N, REFUSED_S = 3, 3600           # orders refused in this many markets running hold it this long
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
ROOM_OVER = 500000000                    # bytes over DISK_FLOOR that end a hold for the room
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
PROVE_TRIES = 5                          # the prove's purchases at most, until one fills
DISK_FLOOR = 2147483648 + 100000000      # KM1's: journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 84000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 201,432,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60
TRADES_DONE, TRADES_OPEN = 15, 8         # «Сделки»: the last settled and the last bought it names

# ---- the audit hook: TZ-79 section 2, by KM1's own pure policy over this unit's hosts, paths and modes ---------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"serve": (K_HOST, K_READ, TG_HOST), "ready": (K_HOST, K_READ, TG_HOST), "prove": (K_HOST, K_READ, TG_HOST),
       "reprove": (K_HOST, K_READ, TG_HOST), "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",), "live": ("systemctl",)}
SIGNING = ("serve", "ready", "prove", "reprove")
WRITERS = ("serve", "prove", "reprove", "clear-stop")


class GuardError(RuntimeError):
    pass


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def others(p):
    """Whether a path is another unit's - its record, its code or its credentials. Pure."""
    return any(p == r or p.startswith(r + "/") for r in PROTECTED)


def write_ok(mode, p, paths):
    """Whether a mode may write a path: the unit's own record in its writing modes; in the self-test its own trees."""
    if mode == "selftest":
        return "/gf1-selftest-" in p
    return mode in WRITERS and (p == paths.var or p.startswith(paths.var + "/"))


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()

# ---- the frozen files, each by its SHA-256, nothing of any of them run but the names taken ---------------------------


def _bound(tree):
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            names.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            names.add(n.name)
        elif isinstance(n, ast.arg):
            names.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            names.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            names.update((a.asname or a.name).split(".")[0] for a in n.names)
    return names


def _targets(node):
    """The names a top-level statement gives: a function's or a class's, or an assignment's, a tuple's among them."""
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        es = t.elts if isinstance(t, ast.Tuple) else [t]
        return [e.id for e in es if isinstance(e, ast.Name)]
    return []


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at `sha`; every name they read is one of them, a builtin or `env`'s. Nothing else of the file
    runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert hashlib.sha256(data).hexdigest() == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    keep = [n for n in ast.parse(data, filename=path).body if set(_targets(n)) & set(names)]
    found = [t for n in keep for t in _targets(n)]
    assert sorted(found) == sorted(names), "BLOCKED: %s gives %s" % (path, sorted(set(names) ^ set(found)))
    mod = ast.Module(body=keep, type_ignores=[])
    used = {n.id for n in ast.walk(mod) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    free = used - _bound(mod) - set(dir(builtins)) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in names})


def load_rules(here):
    """(TZ-58's signing and client, K2's rules, KM1's, GF0's): each run with this unit's own agent, hosts, floors,
    counters and paths - the names its own file leaves to its environment."""
    def frozen(key, names, env):
        return load_frozen(os.path.join(here, FROZEN[key][0]), FROZEN[key][1], names, env)

    k = frozen("tz58", TZ58_NAMES, {
        "base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os, "re": re, "ssl": ssl, "time": time,
        "urllib": urllib, "UA": UA, "K_HOST": K_HOST, "K_PREFIX": K_PREFIX, "GAP_S": GAP_S,
        "BALANCE_GAP_S": BALANCE_GAP_S, "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
    k0 = frozen("tz56", TZ56_NAMES, {"D": D, "Fr": Fr, "calendar": calendar, "decimal": decimal, "re": re, "time": time,
                                     "US": 10 ** 6})
    k0.D, k0.DAY, k0.US = D, 86400, 10 ** 6
    g = frozen("tz78", TZ78_NAMES, {"k0": k0, "Fr": Fr, "bisect": bisect, "math": math, "time": time,
                                    "decimal": decimal})
    m = frozen("km1", KM1_NAMES, {
        "os": os, "re": re, "socket": socket, "datetime": datetime, "decimal": decimal, "D": D, "Fr": Fr, "P": P,
        "EXECS": EXECS, "NET": NET, "RESOLVED": RESOLVED, "SIGNING": SIGNING, "_k2s": others, "_write_ok": write_ok,
        "k2": lambda: r})
    r = frozen("k2", K2_NAMES, {
        "collections": collections, "datetime": datetime, "decimal": decimal, "http": http, "json": json, "math": math,
        "os": os, "re": re, "socket": socket, "ssl": ssl, "time": time, "D": D, "Fr": Fr, "UA": UA, "TG_HOST": TG_HOST,
        "TIMEOUT_S": TIMEOUT_S, "COUNTS": COUNTS, "RESOLVED": RESOLVED, "ETC": ETC, "MEM_FLOOR": MEM_FLOOR,
        "DISK_FLOOR": DISK_FLOOR, "MEM_READS": MEM_READS, "MEM_WAIT_S": MEM_WAIT_S, "REFUSED": REFUSED, "out": out,
        "frozen": lambda: (k, None), "KEYBOARD": m.KEYBOARD, "tg_command": m.tg_command})
    g.us_of = k0.us_of
    return k, r, m, g


K, R, M, G = load_rules(HERE)
Stop, Wait, Term = M.Stop, M.Wait, M.Term
US = G.US


def _audit(event, args):
    if event not in M.HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = M.policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


HOOK_PATHS = [P]
sys.addaudithook(_audit)


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

# ---- the markets, the quote and the order - pure ---------------------------------------------------------------------


def day_tickers(day):
    """The 250 markets of the event dated `day`, by Kalshi's own tag of it (TZ-78's day_tag). Pure."""
    tag = G.day_tag(day)
    return ["%s-%s-%s" % (s, tag, b) for s in G.SERIES for b in G.BINS]


def day_of(ticker):
    """The day a gas market's event is dated, epoch seconds. Pure."""
    tag = ticker.split("-")[1]
    return calendar.timegm((2000 + int(tag[:2]), G.MONTHS.index(tag[2:5]) + 1, int(tag[5:]), 0, 0, 0))


def facts_of(m):
    """What the unit keeps of a listed market: its state, its opening and close, its volume, its quote, its last price
    and, once Kalshi has paid it, what a Yes contract was worth and when; None where the document does not read. Pure."""
    try:
        t, st = m["ticker"], m["status"]
        ok = m["market_type"] == "binary" and m["event_ticker"] == t.rsplit("-", 1)[0] and m["exchange_index"] == SHARD
        paid = st == "finalized" and R.fr(m.get("settlement_value_dollars")) is not None
        return {"status": st, "open": R.iso_epoch(m["open_time"]) + 0, "close_us": G.us_of(m["close_time"]),
                "volume": G.dec_text(m["volume_fp"]),
                "yb": R.fr(m.get("yes_bid_dollars")), "ya": R.fr(m.get("yes_ask_dollars")),
                "last": R.fr(m.get("last_price_dollars")), "result": m.get("result"),
                "value": R.fr(m["settlement_value_dollars"]) if paid else None,
                "paid": R.iso_epoch(m.get("settlement_ts")) if paid else None} if ok else None
    except (AssertionError, AttributeError, KeyError, TypeError, ValueError, decimal.InvalidOperation):
        return None


def quote_of(book):
    """A book's (yes bid, yes ask) as the rule reads a minute's quote: an empty side is a bid of 0 and an ask of 1,
    which no purchase meets - Kalshi's own listing of one. Pure."""
    yes, no = ([p for p, s in side.items() if s > 0] for side in book)
    return max(yes, default=Fr(0)), 1 - max(no, default=Fr(0))


def offered(book, side, a, p):
    """The contracts offered on `side` at its ask `a`, and at `p` or under it - the other side's bids at one less: what
    a scale-up will be sized from. Pure."""
    bids = book[1] if side == "yes" else book[0]
    return bids.get(1 - a, Fr(0)), sum((s for q, s in bids.items() if 1 - q <= p), Fr(0))


def order_body(ticker, coid, side, a, count):
    """The order: `count` contracts of `side` at its ask `a` or better, immediate or cancel - Yes bought at `a`, or No
    by selling Yes at one less - K2's body, which names no subaccount: the main account's. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": M.decimal_text(count, 2), "price": M.decimal_text(a if side == "yes" else 1 - a, 4),
            "time_in_force": "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross"}


def cap_of(a, count):
    """The most an order takes from the account: its price, Kalshi's taker fee and a centicent of its rounding. Pure."""
    return count * a + R.fee_model(a, count, 1) + R.CENTICENT


def replay(lines):
    """The unit's orders from its order lines, an order's later line replacing its fields. Pure."""
    orders = {}
    for ln in lines:
        if ln.strip():
            r = json.loads(ln)
            orders.setdefault(r["coid"], {}).update(r)
    return orders


def back_of(o):
    """What a settled purchase paid back: its contracts at what its side was worth. Pure."""
    v = R.fx(o["value"])
    return R.fx(o["fill"]) * (v if o["side"] == "yes" else 1 - v)


BINS_RU = {"LD": "падение от 1,5 ¢", "SD": "падение 0,5–1,5 ¢", "MC": "почти без изменений", "SI": "рост 0,5–1,5 ¢",
           "LI": "рост от 1,5 ¢"}


def name_of(ticker):
    """A market as the Boss reads it: the state, the day and the change of its gasoline price asked about. Pure."""
    s, _tag, b = ticker.split("-")
    return "%s %s, %s" % (s[len(G.PREFIX):], time.strftime("%d.%m", time.gmtime(day_of(ticker))), BINS_RU[b])


HELD = {"AUTH": "Kalshi не принимает ключ бота", "CLOCK": "часы сервера расходятся с часами Kalshi",
        "READ": "Kalshi не отвечает на чтение", "DISK": "на диске сервера бота мало места",
        "REFUSED": "Kalshi отказывает в заявках", "UNCONFIRMED": "Kalshi сутки не показывает исполнение заявки"}
ENDS = {"Стоп": "кнопка «Стоп»", "LOSS": "предел убытка — рассчитанные сделки потеряли 20 $",
        "NO EARN": "проверка по дням — правило не зарабатывает",
        "FAULT": "Kalshi исполнила заявку не так, как просил бот — Архитектор разберёт",
        "drill": "проверка кнопки «Стоп» пройдена, бота запустят снова на хосте",
        "prove": "проверка на хосте не пройдена — Архитектор разберёт"}

# ---- the unit --------------------------------------------------------------------------------------------------------


class Unit:
    """GF1 live: its orders in orders.jsonl, each carried to its end - sent, filled, its fills confirmed, its market
    paid - and nothing of the venue's read again for one that ended; the tapes and quotes in memory alone."""

    def __init__(self, paths, k, tg, clock=time.time, sleep=time.sleep, dry=False):
        self.paths, self.k, self.tg, self.clock, self.sleep, self.dry = paths, k, tg, clock, sleep, dry
        self.j = R.Journal(paths, clock)
        self.st = R.load_json(paths.state) or {}
        self.orders = replay((R.read_text(paths.orders, "") or "").split("\n"))
        self.by_t = collections.defaultdict(list)        # a market's orders, by client id
        for c, o in self.orders.items():
            self.by_t[o["ticker"]].append(c)
        self.frame, self.tape, self.series = {}, {}, {}  # the listing's facts, the taker orders, the series' documents
        self.todo = collections.deque()                  # the markets whose tape is behind Kalshi's volume
        self.due, self.hour, self.strikes = collections.defaultdict(float), collections.Counter(), collections.Counter()
        self.cash, self.apart, self.last_m, self.loaded, self.stop_reason = None, [], None, False, None
        self.feed_t = self.read_t = clock()

    # -- its records ---------------------------------------------------------------------------------------------------

    def save(self):
        R.write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def note(self, coid, **fields):
        rec = dict(fields, coid=coid)
        R.append_order(self.paths, rec)
        if coid not in self.orders:
            self.by_t[fields["ticker"]].append(coid)
        self.orders.setdefault(coid, {}).update(rec)

    def bought(self, kind="rule"):
        """Its purchases, the rule's or the prove's, in the order they were made."""
        return [o for o in self.orders.values() if o.get("status") == "filled" and o.get("kind") == kind]

    def taken(self, ticker, side):
        """Whether the rule's one purchase of a side of a market is made, or may be."""
        return any(self.orders[c].get("side") == side and self.orders[c].get("status") in DONE and
                   self.orders[c].get("kind") == "rule" for c in self.by_t.get(ticker, ()))

    def cost(self, o):
        """What a purchase took: its fills' price and fees once Kalshi lists them, else its order's most."""
        return R.fx(o["cost"]) + R.fx(o["fee"]) if o.get("confirmed") else R.fx(o["cap"])

    def money(self):
        """Its money from its own orders alone: `lost`, the settled purchases' cost less what they paid back; `open`,
        the cost of those not settled; `risk`, money out and not back with every order of no known end at its most."""
        lost = open_ = wait = Fr(0)
        for o in self.orders.values():
            if o.get("status") == "filled":
                if "value" in o:
                    lost += self.cost(o) - back_of(o)
                else:
                    open_ += self.cost(o)
            elif o.get("status") in DONE:
                wait += R.fx(o["cap"])
        return {"lost": lost, "open": open_, "risk": lost + open_ + wait}

    def units(self):
        """The units of its reading: each day an event is dated whose purchases by the rule number at least MIN_FILLS -
        (day, the mean of its purchases' money a contract), by day, up to the first day with a market still open, a
        purchase not settled or an order of no known end, so that a look's first units are the first days."""
        days, found = collections.defaultdict(list), []
        for o in self.orders.values():
            if o.get("kind") == "rule" and o.get("status") in DONE:
                days[day_of(o["ticker"])].append(o)
        live = {day_of(t) for t, f in self.frame.items() if f["status"] == "active"}
        for d, os_ in sorted(days.items()):
            if d in live or any("value" not in o for o in os_):
                break
            if len(os_) >= G.MIN_FILLS:
                found.append((d, sum(((back_of(o) - self.cost(o)) / R.fx(o["fill"]) for o in os_), Fr(0)) / len(os_)))
        return found

    # -- the venue's reads ---------------------------------------------------------------------------------------------

    def term_check(self):
        if TERM[0]:
            raise Term()

    def call(self, method, path, query=None, body=None):
        r = self.k.call(method, path, query=query, body=body)
        if r.status == 401:
            self.strikes["auth"] += 1
            self.j.write("refused", path=path, status=401, said=K.said(r.doc) if r.doc else r.err)
            if self.strikes["auth"] >= AUTH_STRIKES:
                raise Wait("AUTH", "Kalshi refused the key %d times running" % self.strikes["auth"])
        elif r.status in (200, 201):
            self.strikes["auth"] = 0
            self.clock_check(r.headers)
        return r

    def clock_check(self, headers):
        try:
            t = email.utils.parsedate_to_datetime((headers or {}).get("date")).timestamp()
        except (TypeError, ValueError, AttributeError):
            return
        self.strikes["clock"] = self.strikes["clock"] + 1 if abs(self.clock() - t) > CLOCK_SKEW_S + 1 else 0
        if self.strikes["clock"] >= CLOCK_STRIKES:
            raise Wait("CLOCK", "the host's clock %d s from Kalshi's" % round(self.clock() - t))

    def pages(self, path, query, key, cap=50):
        """Every page of a cursored read, at most `cap`: the items under `key`; None where a page does not read."""
        found, cursor = [], ""
        for _n in range(cap):
            r = self.call("GET", path, query=dict(query, cursor=cursor) if cursor else query)
            if r.status != 200 or not isinstance(r.doc, dict) or not isinstance(r.doc.get(key), list):
                return None
            found += r.doc[key]
            cursor = r.doc.get("cursor") or ""
            if not cursor or not r.doc[key]:
                return found
        return None

    def listing(self, tickers):
        """The markets named, by Kalshi's listing: {ticker: facts}, one not listed or not read absent; None where a
        read failed."""
        found = {}
        for i in range(0, len(tickers), LIST_MAX):
            chunk = tickers[i:i + LIST_MAX]
            r = self.call("GET", "/markets", query={"tickers": ",".join(chunk), "limit": 1000})
            if r.status != 200 or not isinstance(r.doc, dict) or not isinstance(r.doc.get("markets"), list):
                return None
            for m in r.doc["markets"]:
                f = facts_of(m)
                if f is not None and m["ticker"] in chunk:
                    found[m["ticker"]] = f
        return found

    def feed(self):
        """The listing of the gas markets that trade or that it holds, and which tapes are behind: an event's 250 markets
        at every feed while one of them trades or is about to open, every EVENT_S else - yesterday's, today's and
        tomorrow's. Kalshi's volume of a market is the sum of its trades (TZ-79 section 1.2), so a volume above its
        tape's contracts is a trade not read yet."""
        now = self.clock()
        self.due["feed"] = now + FEED_S
        today = int(now // G.DAY) * G.DAY
        ask, days = {o["ticker"] for o in self.orders.values() if o.get("status") in DONE and "value" not in o}, []
        for d in (today - G.DAY, today, today + G.DAY):
            names = day_tickers(d)
            if now >= self.due[d] or any(f["status"] not in ENDED and f["open"] <= now + EVENT_S + FEED_S for f in (
                    self.frame[t] for t in names if t in self.frame)):
                days.append(d)
                ask.update(names)
        if not ask:
            return
        docs = self.listing(sorted(ask))
        if docs is None:
            self.hour["feed_errors"] += 1
            if now - self.feed_t > PENDING_MAX_S:
                raise Wait("READ", "the listing unread for %d s" % (now - self.feed_t))
            return
        self.feed_t = now
        self.due.update({d: now + EVENT_S for d in days})
        self.frame.update(docs)
        for t, f in docs.items():
            if f["status"] == "active" and f["volume"] > self.tape.get(t, {"n": Fr(0)})["n"] and t not in self.todo:
                self.todo.append(t)
        for t in [t for t in self.frame if day_of(t) < today - G.DAY and t not in ask]:
            self.frame.pop(t)
            self.tape.pop(t, None)
        self.loaded = self.loaded or not self.todo

    def read_tape(self, t):
        """A market's every trade, and its taker orders by TZ-78's own orders_of: whether it read. A signal new since
        the start's own load is journalled with how late it was seen."""
        trades = self.pages("/markets/trades", {"ticker": t, "limit": 1000}, "trades")
        try:
            assert trades is not None, "unread"
            orders, _n, _b = G.orders_of(trades, t)
            n = sum((G.dec_text(x["count_fp"]) for x in trades), Fr(0))
        except (AssertionError, AttributeError, KeyError, TypeError, ValueError, decimal.InvalidOperation) as exc:
            self.hour["tape_errors"] += 1
            self.j.write("tape", ticker=t, error=str(exc)[:200])
            return False
        old = {(s[0], s[1]) for s in self.tape.get(t, {"signals": ()})["signals"]}
        self.tape[t] = {"orders": orders, "signals": G.signals_of(orders), "n": n}
        now = self.clock()
        for s in self.tape[t]["signals"]:
            if self.loaded and (s[0], s[1]) not in old:
                self.hour["signals"] += 1
                self.j.write("signal", ticker=t, side=s[1], t=s[0] / US, n=str(s[2]), p=str(s[3]),
                             seen_s=round(now - s[0] / US, 1))
        return True

    def drain(self, until):
        """The tapes behind, read one by one, TAPE_GAP_S apart, until `until`; a start is loaded once none is."""
        while self.todo and self.clock() < until:
            self.term_check()
            t0 = self.clock()
            self.read_tape(self.todo.popleft())
            self.sleep(max(t0 + TAPE_GAP_S - self.clock(), 0))
        self.loaded = self.loaded or not self.todo

    def books(self, tickers):
        """The order books of markets, BOOK_BATCH a read: {ticker: (yes bids, no bids)}; one not read is absent."""
        found = {}
        for i in range(0, len(tickers), BOOK_BATCH):
            chunk = tickers[i:i + BOOK_BATCH]
            r = self.call("GET", "/markets/orderbooks", query=[("tickers", t) for t in chunk])
            for ob in (r.doc.get("orderbooks") or []) if r.status == 200 and isinstance(r.doc, dict) else ():
                b = M.book_of(ob.get("orderbook_fp")) if isinstance(ob, dict) and ob.get("ticker") in chunk else None
                if b is not None:
                    found[ob["ticker"]] = b
        return found

    # -- the rule at a whole minute ------------------------------------------------------------------------------------

    def watched(self, m):
        """The markets whose book a whole minute reads: active, a side not taken, a signal DELAY_S to WAIT_S old then."""
        lo, hi = (m - G.WAIT_S) * US, (m - G.DELAY_S) * US
        return sorted(t for t, x in self.tape.items() if self.frame.get(t, {}).get("status") == "active" and
                      any(lo <= s[0] <= hi and not self.taken(t, s[1]) for s in x["signals"]))

    def decide(self, t, m, q):
        """TZ-78's `follow` over the market's taker orders and one minute's quote: {side: its fill at minute m, or
        None}. Every other minute stands an empty book, bid 0 and ask 1, which fills nothing: one before it was read
        then, or missed, and one after it is not here yet."""
        quotes = [(0, Fr(0), Fr(1)), (m, q[0], q[1]), (m + 60, Fr(0), Fr(1))]
        return G.follow(self.tape[t]["orders"], quotes, self.frame[t]["close_us"])

    def minute(self, m):
        """One whole minute: the watched markets' books in one read, `follow` over each, and an order for each side it
        buys at this minute - its market's trades read once more first, since a later signal ends an earlier one's
        wait."""
        self.hour["minutes"] += 1
        why = "hold" if self.st.get("hold") is not None else None if self.loaded else "loading"
        act = [] if why else self.watched(m)
        bk = self.books(act) if act else {}
        s = round(self.clock() - m, 2)
        if why or s > MINUTE_LATE_S:
            self.hour["missed"] += 1
            self.j.write("minute", m=m, s=s, n=len(act), missed=why or "late")
            return
        quotes = {t: quote_of(b) for t, b in bk.items()}
        self.j.write("minute", m=m, s=s, n=len(act), unread=len(act) - len(bk),
                     q={t: [str(x) for x in q] for t, q in quotes.items()})
        picks = [(t, side) for t in sorted(quotes) for side, f in self.decide(t, m, quotes[t]).items()
                 if f is not None and not self.taken(t, side)]
        for t, side in picks:
            self.term_check()
            f = self.decide(t, m, quotes[t])[side] if self.read_tape(t) else None
            if f is None:
                self.j.write("passed", ticker=t, side=side, m=m)
                continue
            self.buy(t, side, m, f[1], f[2], f[3], bk[t])

    def series_ok(self, s):
        """Whether a series takes the fee the rule was measured under: its document, read once a day."""
        rec = self.series.get(s)
        if rec is None or self.clock() - rec[0] > G.DAY:
            r = self.call("GET", "/series/" + urllib.parse.quote(s, safe=""))
            d = r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
            if not isinstance(d, dict):
                return rec[1] if rec else False
            rec = self.series[s] = (self.clock(), d.get("fee_type") == FEE_TYPE and d.get("fee_multiplier") == 1)
        return rec[1]

    def buy(self, t, side, m, a, sig_us, p, book, count=SIZE, kind="rule"):
        """One order: under the ceiling and the cash; its line written before it is sent and its answer before anything
        else. Returns what became of it."""
        cap, at, under = cap_of(a, count), *offered(book, side, a, p)
        why = "dry" if self.dry and kind == "rule" else "series" if not self.series_ok(t.split("-")[0]) else \
            "ceiling" if self.money()["risk"] + cap > R.fx(self.st["ceil"]) else \
            "cash" if self.cash is not None and self.cash < cap else None
        if why is None and any(self.orders[c].get("status") == "refused" for c in self.by_t.get(t, ())):
            why = "refused before"
        if why is not None:
            self.hour["not:" + why] += 1
            self.j.write("not", ticker=t, side=side, m=m, ask=str(a), why=why)
            if why in ("cash", "ceiling", "series"):
                self.daily(why)
            return why
        coid = "gf1-" + os.urandom(8).hex()
        self.note(coid, kind=kind, ticker=t, side=side, m=m, price=str(a), count=str(count), cap=str(cap),
                  t=self.clock(), sig_t=sig_us, sig_p=str(p), at_ask=str(at), under_p=str(under), status="sent")
        r = self.call("POST", "/portfolio/events/orders", body=order_body(t, coid, side, a, count))
        return self.answer(coid, r)

    def answer(self, coid, r):
        """An order's answer: bought, or nothing met and nothing left; refused; or unknown, and looked up by its client
        id - `lost` where Kalshi does not show it, its side taken and its money at its most until it does."""
        o, doc = self.orders[coid], r.doc if isinstance(r.doc, dict) else {}
        kind, code = M.create_kind(r.status, r.doc), M.err_parts(r.doc)[0]
        fill = R.fr(doc.get("fill_count"))
        if kind == "placed" and fill is not None and isinstance(doc.get("order_id"), str):
            self.note(coid, oid=doc["order_id"], fill=str(fill), status="filled" if fill > 0 else "none", ms=r.ms)
        elif kind in ("placed", "unknown"):
            f = self.find(o["ticker"], coid, READS)
            self.note(coid, status="lost", why=str(r.err or r.status)[:200]) if f is None else self.adopt(coid, f)
        elif kind == "none" or code == "insufficient_balance":
            self.note(coid, status="none", why="%s %s" % (r.status, code))
            if code == "insufficient_balance":
                self.daily("cash")
        else:
            self.note(coid, status="refused", why=("%s %s" % (r.status, K.said(r.doc) if r.doc else r.err))[:300])
        st = self.orders[coid]["status"]
        self.strikes["refused"] = self.strikes["refused"] + 1 if st == "refused" else 0
        self.hour[st] += 1
        self.j.write("result", coid=coid, ticker=o["ticker"], side=o["side"], price=o["price"], status=st,
                     fill=o.get("fill"), oid=K.mask(o.get("oid")), http=r.status, ms=r.ms, why=o.get("why"),
                     s=round(self.clock() - o["m"], 2))
        if self.strikes["refused"] >= REFUSED_N:
            raise Wait("REFUSED", o.get("why", ""))
        return st

    def find(self, ticker, coid, reads=1):
        """An order of ours in its market's orders by its client id, `reads` reads at most; None where not listed."""
        for n in range(reads):
            for o in self.pages("/portfolio/orders", {"ticker": ticker, "limit": 100, "subaccount": SUB}, "orders") or ():
                if o.get("client_order_id") == coid and isinstance(o.get("order_id"), str):
                    return o
            if n + 1 < reads:
                self.sleep(READ_GAP_S)
        return None

    def adopt(self, coid, f):
        fill = R.fr(f.get("fill_count_fp")) or Fr(0)
        self.note(coid, oid=f["order_id"], fill=str(fill), status="filled" if fill > 0 else "none", found=True)

    # -- the ledger: its orders carried to their ends ------------------------------------------------------------------

    def ledger_cycle(self):
        """Orders of no known end looked up; fills confirmed by Kalshi's list of them; markets paid; the cash and the
        positions read; then the loss limit, the reading, and a hold ended where nothing keeps it."""
        now = self.clock()
        self.due["ledger"] = now + LEDGER_S
        for c, o in list(self.orders.items()):
            if o.get("status") in ("sent", "lost"):
                f = self.find(o["ticker"], c)
                if f is not None:
                    self.adopt(c, f)
                    self.j.write("result", coid=c, ticker=o["ticker"], status=o["status"], fill=o.get("fill"), found=True)
                elif self.frame.get(o["ticker"], {}).get("value") is not None and now - o["t"] > 2 * LAG_MAX_S:
                    self.note(c, status="none", why="never listed by Kalshi, its market paid")
            if o.get("status") == "filled" and not o.get("confirmed"):
                self.confirm(c, o)
            f = self.frame.get(o["ticker"], {})
            if o.get("status") == "filled" and o.get("confirmed") and "value" not in o and f.get("value") is not None:
                self.note(c, value=str(f["value"]), result=f["result"], settled=f["paid"] or now)
                self.hour["settled"] += 1
                self.j.write("settle", coid=c, ticker=o["ticker"], side=o["side"], value=str(f["value"]),
                             money=str(back_of(o) - self.cost(o)))
        rows = self.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances")
        pos = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                         "market_positions")
        cash = R.sub_cash(rows, SUB, SHARD)
        if cash is None or pos is None:
            if now - self.read_t > PENDING_MAX_S:
                raise Wait("READ", "the account unread for %d s" % (now - self.read_t))
        else:
            self.read_t, self.cash = now, cash
            self.compare({p["ticker"]: R.fr(p.get("position_fp")) for p in pos if isinstance(p.get("ticker"), str)})
        lost = self.money()["lost"]
        if lost >= LOSS_LIMIT:
            raise Stop("LOSS", "the settled loss %s USD at its limit %s" % (R.usd(lost), R.usd(LOSS_LIMIT)))
        self.check()
        old = [o for o in self.orders.values() if o.get("status") == "filled" and not o.get("confirmed") and
               now - o["t"] > LAG_MAX_S]
        h = self.st.get("hold")
        if old:
            self.hold("UNCONFIRMED", "%s on %s" % (K.mask(old[0].get("oid")), old[0]["ticker"]))
        elif h is not None and self.read_t == now and now - self.feed_t <= 2 * FEED_S + EVENT_S and \
                not self.strikes["clock"] and self.room() and (h["reason"] != "REFUSED" or now - h["t"] >= REFUSED_S):
            self.unhold()
        self.save()

    def confirm(self, coid, o):
        """A purchase's fills by its order's id: once they sum to it, its price and fees are theirs. A fill of another
        side, above the order's price or of more than it asked is not what it asked, and stops the unit."""
        rows = self.pages("/portfolio/fills", {"ticker": o["ticker"], "order_id": o["oid"], "limit": 100,
                                               "subaccount": SUB}, "fills")
        fs = [f for f in map(R.fill_row, rows or ()) if f is not None and f["oid"] == o["oid"]]
        got = sum((f["count"] for f in fs), Fr(0))
        bad = [f for f in fs if f["ticker"] != o["ticker"] or f["side"] != o["side"] or f["price"] > R.fx(o["price"])]
        if bad or got > R.fx(o["count"]):
            raise Stop("FAULT", "the fill of %s on %s: %s contracts at %s where %s at %s was asked" % (
                K.mask(o["oid"]), o["ticker"], R.usd(got), ", ".join("%s %s" % (f["side"], f["price"]) for f in fs),
                o["count"], o["price"]))
        if got >= R.fx(o["fill"]) and got > 0:
            cost, fee = sum((f["count"] * f["price"] for f in fs), Fr(0)), sum((f["fee"] for f in fs), Fr(0))
            self.note(coid, confirmed=True, fill=str(got), cost=str(cost), fee=str(fee))
            self.j.write("fill", coid=coid, ticker=o["ticker"], side=o["side"], count=str(got), cost=str(cost),
                         fee=str(fee), ask=o["price"])

    def compare(self, positions):
        """The markets where the account holds another number of contracts than the unit's own fills: the Boss's own
        trades there, or a fill not yet listed - told in «Статус», deciding nothing."""
        net = collections.defaultdict(Fr)
        for o in self.orders.values():
            if o.get("status") == "filled" and "value" not in o:
                net[o["ticker"]] += R.fx(o["fill"]) * (1 if o["side"] == "yes" else -1)
        self.apart = sorted(t for t, n in net.items() if (positions.get(t) or 0) != n)

    def check(self):
        """The reading at each of LOOKS, once, over its first units: TZ-78's look_reading at that look's critical t.
        EARN is told and ends the reading; NO EARN stops the unit."""
        us, rd = self.units(), self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        for n, crit in LOOKS.items():
            if not self.frame or rd["n"] >= n or len(us) < n or rd["verdict"] != "UNDECIDABLE":
                continue
            means = [y for _d, y in us[:n]]
            verdict, m, s2 = G.look_reading(means, crit)
            rd.update({"n": n, "verdict": verdict, "mean": str(m), "var": str(s2), "t": G.t_text(m, s2, n),
                       "t1": G.t_text(m - G.DELTA, s2, n), "days": [R.day_text(d) for d, _y in us[:n]],
                       "at": self.clock()})
            self.j.write("reading", **rd)
            self.save()
            if verdict == "NO EARN":
                raise Stop("NO EARN", "GF1 read NO EARN at %d days" % n)
            self.report("GF1 · проверка после %d дней: %s. В среднем по дням %s ¢ на контракт, t %s при пороге %s. %s" % (
                n, "EARN — бот зарабатывает на своих сделках (ошибка не больше 1 из 400)" if verdict == "EARN" else
                "решения пока нет", R.usd_signed(m * 100), rd["t"][:5].replace(".", ","), crit[:4].replace(".", ","),
                "Следующий шаг — увеличение размера, за Архитектором." if verdict == "EARN" else
                "Бот продолжает." if n < max(LOOKS) else "Проверок больше нет; бот продолжает, решение за Архитектором."))

    # -- the holds, the room and the reports ---------------------------------------------------------------------------

    def room(self):
        over = ROOM_OVER if (self.st.get("hold") or {}).get("reason") == "DISK" else 0
        return R.disk_available() >= DISK_FLOOR + over

    def hold(self, reason, detail=""):
        """No order from now until its ground is gone (ledger_cycle): recorded, the Boss told once, without a sound."""
        if self.st.get("hold") is not None:
            return
        self.st["hold"] = {"t": self.clock(), "reason": reason, "detail": detail}
        self.j.write("hold", reason=reason, detail=detail)
        self.save()
        self.report("GF1 · пауза: %s. Новых покупок нет, купленное держится до расчёта. Бот продолжит сам — от вас "
                    "ничего не нужно.%s" % (HELD[reason], " Ответ Kalshi: %s" % detail if reason == "REFUSED" else ""),
                    silent=True)

    def unhold(self):
        h = self.st.pop("hold")
        self.strikes["refused"] = 0
        self.j.write("unhold", reason=h["reason"], s=round(self.clock() - h["t"], 1))
        self.save()
        self.report("GF1 · пауза снята через %d мин. Бот снова покупает по правилу." % math.ceil(
            (self.clock() - h["t"]) / 60), silent=True)

    def daily(self, why):
        """What keeps a purchase from being made, told the Boss once a UTC day."""
        day, told = int(self.clock() // G.DAY), self.st.setdefault("told", {})
        if told.get(why) != day:
            told[why] = day
            self.report("GF1 · " + {
                "cash": "на основном счёте Kalshi не хватает денег на покупку по одному контракту — бот её пропустил.",
                "ceiling": "бот дошёл до своего предела %s $ — покупки сверх него пропускает." % R.usd(
                    R.fx(self.st["ceil"])),
                "series": "Kalshi изменила комиссию на рынке газа — такие рынки бот пропускает до решения Архитектора."}[
                    why], silent=True)

    def report(self, text, silent=False):
        """One message to the pinned chat, no sound where `silent` or in the Boss's night; a refusal journalled."""
        try:
            self.tg.send(text, silent=silent or M.asleep(self.clock()))
            return True
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            return False

    def tally(self):
        """Its purchases by the rule: settled - their count, won, contracts and result - and open - their count, cost,
        and what they would bring at the best bid and at the last trade as the listing shows them. No request."""
        done = [o for o in self.bought() if "value" in o]
        wait = [o for o in self.bought() if "value" not in o]

        def worth(o, bid):
            f = self.frame.get(o["ticker"], {})
            v = (f.get("yb") if o["side"] == "yes" else None if f.get("ya") is None else 1 - f["ya"]) if bid else \
                (f.get("last") if o["side"] == "yes" else None if f.get("last") is None else 1 - f["last"])
            return R.fx(o["fill"]) * (v or Fr(0))
        return {"n": len(done), "won": sum(1 for o in done if back_of(o) > self.cost(o)),
                "count": sum((R.fx(o["fill"]) for o in done), Fr(0)),
                "result": sum((back_of(o) - self.cost(o) for o in done), Fr(0)), "open_n": len(wait),
                "open": sum((self.cost(o) for o in wait), Fr(0)), "bid": sum((worth(o, True) for o in wait), Fr(0)),
                "last": sum((worth(o, False) for o in wait), Fr(0))}

    def lines(self, x):
        """What every report says: the cash, the open purchases, the loss against its limit, the reading."""
        rd, n = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"}), len(self.units())
        nxt = [k for k in LOOKS if k > rd["n"]]
        read = "EARN после %d дней — заработок доказан" % rd["n"] if rd["verdict"] == "EARN" else \
            "NO EARN после %d дней" % rd["n"] if rd["verdict"] == "NO EARN" else \
            "решения нет; готово дней: %d, %s" % (n, "следующая — после %d" % nxt[0] if nxt else "проверок больше нет")
        got = ["Деньги на основном счёте Kalshi: %s" % (R.usd(self.cash) + " $" if self.cash is not None else
                                                        "ещё не прочитаны")]
        if x["open_n"]:
            got.append("Ждут расчёта: %d, куплены за %s $; сейчас по последним сделкам %s $, по лучшей цене покупки %s $ — "
                       "это не убыток, бот держит до расчёта" % (x["open_n"], R.usd(x["open"]), R.usd(x["last"]),
                                                                 R.usd(x["bid"])))
        else:
            got.append("Ждут расчёта: 0")
        got += ["Бот остановится сам, когда рассчитанные сделки потеряют %s $; сейчас их итог %s $" % (
            R.usd(LOSS_LIMIT, 0), R.usd_signed(-self.money()["lost"])), "Проверка по дням: " + read]
        h = self.st.get("hold")
        if h is not None:
            got.append("Пауза с %s: %s" % (M.clock_text(h["t"], self.clock()), HELD[h["reason"]]))
        return got

    def digest_text(self, slot):
        """The results digest: the settled since the last one and since the start, then what every report says."""
        x, m, now = self.tally(), self.st.get("digest_mark") or {}, self.clock()
        dn, dw, dr = x["n"] - m.get("n", 0), x["won"] - m.get("won", 0), x["result"] - (R.fx(m.get("result")) or Fr(0))
        return "\n".join([
            "GF1 · сводка на %s" % M.clock_text(slot, now),
            "С прошлой сводки рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (dn, dw, dn - dw, R.usd_signed(dr))
            if dn else "С прошлой сводки расчётов не было",
            "С запуска рассчитано %d: выиграли %d, проиграли %d, итог %s $%s" % (
                x["n"], x["won"], x["n"] - x["won"], R.usd_signed(x["result"]),
                " · %s ¢ на контракт" % R.usd_signed(x["result"] / x["count"] * 100) if x["count"] else "")] +
            self.lines(x))

    def status_text(self):
        """«Статус»: the rule in one line, the results and what every report says. No request."""
        x, start = self.tally(), self.st.get("start_ts", 0)
        sizes = sorted(R.fx(o["at_ask"]) for o in self.bought())
        got = ["GF1 · Kalshi, цены на бензин по штатам · покупает вслед за крупными заявками, по 1 контракту",
               "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
               R.utc(start)[:16].replace("T", " "),
               "Рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (x["n"], x["won"], x["n"] - x["won"],
                                                                        R.usd_signed(x["result"]))] + self.lines(x)
        if sizes:
            got.append("По цене покупки обычно предлагали %s контрактов" % R.usd(sizes[len(sizes) // 2], 0))
        if self.apart:
            got.append("Рынков, где на счёте другое число контрактов, чем купил бот: %d — ваши сделки там или "
                       "запаздывание Kalshi" % len(self.apart))
        return "\n".join(got)

    def trades_text(self):
        """«Сделки»: the last settled and the last bought, newest first. No request."""
        now, mine = self.clock(), sorted(self.bought(), key=lambda o: -o["t"])
        done = sorted((o for o in mine if "value" in o), key=lambda o: (-o["settled"], -o["t"]))
        wait = [o for o in mine if "value" not in o]
        day = [back_of(o) - self.cost(o) for o in done if o["settled"] > now - 86400]

        def line(o, tail=""):
            return "%s — «%s» по %s $%s" % (name_of(o["ticker"]), {"yes": "да", "no": "нет"}[o["side"]],
                                            R.usd(R.fx(o["price"])), tail)
        won = sum(1 for y in day if y > 0)
        return "\n".join(
            ["GF1 · сделки, по 1 контракту", "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                len(day), won, len(day) - won, R.usd_signed(sum(day, Fr(0)))), "",
             "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))] +
            [line(o, " → %s $" % R.usd_signed(back_of(o) - self.cost(o))) for o in done[:TRADES_DONE]] +
            ["", "Ждут расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))] +
            [line(o) for o in wait[:TRADES_OPEN]])

    def mark(self, t):
        x = self.tally()
        return {"t": t, "n": x["n"], "won": x["won"], "result": str(x["result"])}

    def digests(self):
        """The hour's counts into the journal; the results digest at KM1's hours, without a sound, the next counting
        from the last Telegram took."""
        now = self.clock()
        h, slot = int(now // 3600), M.slot_of(now)
        if h > self.st.setdefault("hour", h):
            self.j.write("hour", t0=self.st["hour"] * 3600, **dict(self.hour))
            self.hour, self.st["hour"] = collections.Counter(), h
        if slot > self.st.setdefault("digest_slot", slot):
            if self.report(self.digest_text(slot), silent=True):
                self.st["digest_mark"] = self.mark(slot)
            self.st["digest_slot"] = slot

    def poll(self, wait):
        """The pinned chat's commands: «Стоп» sets the stop; «Статус», /start and «Сделки» answer."""
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            self.sleep(wait)
            return
        if not ups:
            return
        self.st["tg_offset"] = max(u.get("update_id", 0) for u in ups if isinstance(u, dict)) + 1
        for _uid, cmd in R.chat_commands(ups, self.tg.chat):
            self.j.write("command", cmd=cmd)
            if cmd == "stop":
                self.stop_reason = "Стоп"
            elif cmd in ("status", "start"):
                self.report(self.status_text())
            elif cmd == "trades":
                self.report(self.trades_text())
        self.save()

    # -- the run -------------------------------------------------------------------------------------------------------

    def turn(self):
        """One turn of the loop, one job: a whole minute the instant it has passed; else the tapes behind, the listing,
        the ledger, the room or a report, whichever is due and ends before the next; else the chat until one is."""
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        now = self.clock()
        m = int(now // 60) * 60
        end = m + 60 - GUARD_S
        if self.last_m is None:
            self.last_m = m
        if m > self.last_m:
            if m - self.last_m > 60:
                self.hour["missed"] += (m - self.last_m) // 60 - 1
                self.j.write("minute", m=m - 60, missed="passed", n=(m - self.last_m) // 60 - 1)
            self.last_m = m
            self.minute(m)
        elif now >= end:
            if self.watched(m + 60):     # that minute may buy: its books and its order find their connections open
                self.k.transport.warm()
            self.sleep(max(m + 60 - self.clock(), 0.01))
        elif now >= self.due["feed"]:
            self.feed()
        elif self.todo:
            self.drain(end)
        elif now >= self.due["ledger"] and now < end - 2 * GUARD_S:
            self.ledger_cycle()
        elif now >= self.due["health"]:
            self.due["health"] = now + HEALTH_S
            if not self.room():
                self.hold("DISK", "%d bytes available on /" % R.disk_available())
        else:
            self.digests()
            left = min([end, self.due["feed"]] + ([self.due["ledger"]] if now < end - 2 * GUARD_S else [])) - now
            if left >= 1:
                self.poll(int(min(left, TG_POLL_S)))
            else:
                self.sleep(left)

    def step(self):
        """One turn; a state met in it that ends by itself holds the unit, its reads and the Boss's commands going on."""
        try:
            self.turn()
        except Wait as w:
            self.hold(w.reason, w.detail)
            self.poll(1)

    def run(self, max_loops=None):
        """The loop until a stop. Returns 3 after a stop, 0 on systemd's."""
        try:
            self.st["digest_slot"], self.st["served"] = M.slot_of(self.clock()), True
            self.st.setdefault("digest_mark", self.mark(self.clock()))
            self.j.write("start", ceil=self.st["ceil"], orders=len(self.orders), bought=len(self.bought()),
                         code_sha256=code_sha())
            out("SERVE start: %d orders, %d bought, ceiling %s" % (len(self.orders), len(self.bought()), self.st["ceil"]))
            self.report("GF1 запущен: покупает по 1 контракту вслед за крупными заявками на рынках цен на бензин и держит "
                        "до расчёта — обычно около 14:00 по Батуми следующего дня. Кнопки: «Стоп», «Статус», «Сделки».")
            n = 0
            while max_loops is None or n < max_loops:
                n += 1
                self.step()
            return 0
        except Term:
            self.j.write("term")
            self.save()
            self.report("GF1 выключен на хосте: новых покупок нет, купленное держится до расчёта.")
            return 0
        except Stop as s:
            return self.stop(s.reason, s.detail)

    def own_resting(self):
        """The unit's own orders among the account's resting ones - none, its orders being immediate or cancel: each
        found is cancelled by its id, the Boss's own left. How many, or None where the list did not read."""
        rows = self.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        mine = [o for o in rows or () if str(o.get("client_order_id") or "").startswith("gf1-")]
        for o in mine:
            self.k.call("DELETE", "/portfolio/events/orders/" + urllib.parse.quote(o["order_id"], safe=""),
                        query={"market_ticker": o["ticker"], "subaccount": SUB})
        return None if rows is None else len(mine)

    def stop(self, reason, detail=""):
        """The stop record written, none of its own orders left resting, the Boss told: exit 3, not restarted."""
        try:
            left = self.own_resting()
        except Wait:
            left = None
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "own_resting": left, "code_sha256": code_sha()}
        R.write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = ENDS.get(reason) or HELD.get(reason, reason)
        self.save()
        self.report("GF1 остановлен: %s. Новых покупок нет; купленное держится до расчёта. Запуск снова — только на "
                    "хосте.\n\n%s" % (self.stop_reason, self.status_text()))
        return 3

# ---- the modes -------------------------------------------------------------------------------------------------------


def assert_kalshi_host():
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)],
                         R.host_keys(), os.path.isdir(ETC))
    return all(checks.values()), checks


def mode_host():
    ok, checks = assert_kalshi_host()
    R.print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


class Line(R.Link):
    """K2's kept connection to one host, never used once that host may have closed it. A load balancer closes an idle
    connection, and a request sent on a closed one has no answer: for an order, its side taken, its money held and
    nothing bought. So a connection serves again within FRESH_S of its last use alone and is opened anew after; `warm`
    opens it before the request that needs it, so that none waits for a handshake."""
    clock = staticmethod(time.monotonic)

    def __init__(self, host):
        super().__init__(host)
        self.used = None

    def fresh(self):
        return self.conn is not None and self.used is not None and self.clock() - self.used < FRESH_S

    def warm(self):
        """Whether an open connection stands; where it does not open, the next request opens its own."""
        if self.fresh():
            return True
        self.close()
        conn = R.Conn4(self.host, 443, timeout=DIAL_S, context=self.ctx)
        try:
            conn.connect()
        except (OSError, http.client.HTTPException):
            return False
        self.conn, self.used = conn, self.clock()
        return True

    def __call__(self, method, host, path_qs, headers, body=None, timeout=None):
        if not self.fresh():
            self.close()
        try:
            return super().__call__(method, host, path_qs, headers, body, timeout)
        finally:
            self.used = self.clock()


class Hosts:
    """Kalshi's two production hosts as the one transport its client takes: a GET goes to the read host, everything
    else to the trading host, each over a connection of its own. A signature names no host, so nothing signed changes;
    a read the read host refuses or drops is never asked of the trading host, as Kalshi's page asks."""

    def __init__(self):
        self.read, self.trade = Line(K_READ), Line(K_HOST)

    def warm(self):
        """Both hosts' connections open, just before a whole minute that may buy: its books, then its order."""
        return self.read.warm() and self.trade.warm()

    def __call__(self, method, host, path_qs, headers, body=None, timeout=None):
        line = self.read if method == "GET" else self.trade
        return line(method, line.host, path_qs, headers, body, timeout)


def open_venue(paths, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    """Kalshi's client and Telegram's; over a stand-in the client's pace too is on its clock, never on the host's."""
    kid, seed = R.load_key(paths)
    k = K.Kalshi(transport or Hosts(), kid, seed, clock=clock, sleep=sleep, mono=clock if transport else
                 time.monotonic)
    return k, R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))


def ready_flow(u, least=READY_CASH):
    """G-READY's reads and checks over a unit's own reads: (checks, facts). `least` is the cash a start needs; a unit that
    has served holds most of its own in purchases not settled, and its reprove asks for REPROVE_CASH alone."""
    f, k = {}, u.k
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    r = k.call("GET", "/api_keys")
    mine = [x for x in (r.doc or {}).get("api_keys") or [] if x.get("api_key_id") == k.key_id] if r.status == 200 else []
    f["scopes"] = sorted(mine[0].get("scopes") or []) if mine else None
    f["cash"] = R.sub_cash(u.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances"), SUB, SHARD)
    f["own_resting"] = u.own_resting()
    f["series"] = sum(1 for s in G.SERIES if u.series_ok(s))
    u.feed()
    f["active"] = sum(1 for x in u.frame.values() if x["status"] == "active")
    try:
        f["bot"] = bool(u.tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    return {"R1 the exchange trading": f["trading"],
            "R2 this key listed, read and write::trade": bool(f["scopes"]) and "read" in f["scopes"] and bool(
                {"write", "write::trade"} & set(f["scopes"])),
            "R3 the main account's cash on shard 0 at least %s USD" % R.usd(least, 0 if least >= 1 else 1):
                f["cash"] is not None and f["cash"] >= least,
            "R4 none of the unit's own orders resting": f["own_resting"] == 0,
            "R5 the fifty series at the fee type %s" % FEE_TYPE: f["series"] == len(G.SERIES),
            "R6 at least %d gas markets open" % (G.MARKETS_A_DAY * 4 // 5): f["active"] >= G.MARKETS_A_DAY * 4 // 5,
            "R7 the bot answers, its chat pinned": f["bot"]}, f


def mode_ready(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        R.floors()
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)

    class Dry(Unit):                     # it reads: no journal, no order's line, no state
        def note(self, coid, **fields):
            raise GuardError("a write in ready")

    u = Dry(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    u.j = types.SimpleNamespace(write=lambda *a, **kw: None)
    served = bool((R.load_json(paths.state) or {}).get("served"))     # read beside the unit that serves, before it stops
    checks, f = ready_flow(u, REPROVE_CASH if served else READY_CASH)
    out("ACCOUNT %s" % {x: str(v) if isinstance(v, Fr) else v for x, v in f.items()})
    return 0 if R.print_checks("G-READY", checks) else 4


def prove_order(u, rec):
    """G-BUY and G-NONE by the unit's own order path: PROVE_SIZE contract bought at the ask nearest 0.50 of the open
    markets whose book is two-sided, tried on another market until one fills; then SIZE bid for there at 0.01, which
    nothing meets."""
    act = sorted((t for t, f in u.frame.items() if f["status"] == "active" and f["yb"] and f["ya"] and f["yb"] >=
                  Fr(1, 20) and f["ya"] <= Fr(19, 20)), key=lambda t: (abs(u.frame[t]["ya"] - Fr(1, 2)), t))[:BOOK_BATCH]
    bk = u.books(act)
    rec["books"], rec["G-BOOKS"] = [len(act), len(bk)], bool(act) and len(bk) == len(act)
    pick, trade = None, u.k.transport.trade
    held = trade.conn if u.k.transport.warm() else None        # as the loop opens it before a minute that may buy
    u.sleep(GUARD_S)
    for t in act[:PROVE_TRIES]:
        yb, ya = quote_of(bk[t]) if t in bk else (Fr(0), Fr(1))
        if ya < 1 and u.buy(t, "yes", int(u.clock() // 60) * 60, ya, 0, ya, bk[t], PROVE_SIZE, "prove") == "filled":
            pick = t
            break
    o, rec["warm"] = u.bought("prove")[-1] if pick else None, held is not None and trade.conn is held
    for _n in range(READS):
        if o is None or o.get("confirmed"):
            break
        u.confirm(o["coid"], o)
        u.sleep(READ_GAP_S)
    if o is not None and o.get("confirmed"):
        most = R.fee_model(R.fx(o["price"]), R.fx(o["fill"]), 1) + R.CENTICENT
        rec["buy"] = {x: o.get(x) for x in ("ticker", "side", "price", "fill", "cost", "fee", "at_ask", "ms")}
        rec["G-BUY"], rec["G-FEE"] = R.fx(o["fill"]) == PROVE_SIZE, Fr(0) <= R.fx(o["fee"]) <= most
    if pick:
        u.k.transport.warm()
        what = u.buy(pick, "yes", int(u.clock() // 60) * 60, Fr(1, 100), 0, Fr(1, 100), bk[pick], SIZE, "none")
        rec["none"], rec["G-NONE"] = what, what == "none" and u.own_resting() == 0


def feed_all(u, rec):
    """G-FEED: every open gas market's trades read whole, until none but three at most are behind Kalshi's volume."""
    for _n in range(3):                  # a trade made while the tapes are read puts one behind: read again
        u.drain(u.clock() + 300)
        u.feed()
    behind = [t for t, x in u.frame.items() if x["status"] == "active" and x["volume"] >
              u.tape.get(t, {"n": Fr(0)})["n"]]
    rec["feed"] = {"tapes": len(u.tape), "orders": sum(len(x["orders"]) for x in u.tape.values()), "signals": sum(
        len(x["signals"]) for x in u.tape.values()), "behind": len(behind)}
    return bool(u.tape) and len(behind) <= 3


GATES = ("G-FEED", "G-BOOKS", "G-BUY", "G-FEE", "G-NONE", "G-STOP")


def prove_flow(paths, k, tg, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE over the unit's own code: G-READY; its state begun, the ceiling the main account's cash; G-FEED - every
    open market's tape read until none is behind Kalshi's volume; prove_order's; then the unit's own loop, buying
    nothing, until the Boss's «Стоп» - G-STOP. Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    assert not (R.load_json(paths.state) or {}).get("served"), "BLOCKED: the unit has served: its state is its own"
    u = Unit(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    checks, f = ready_flow(u)
    rec["ready"], rec["facts"] = checks, {x: str(v) if isinstance(v, Fr) else v for x, v in f.items()}
    if not R.print_checks("G-READY", checks):
        rec["pass"] = False
        return rec
    u.st = {"v": 1, "start_ts": int(clock()), "b0": str(f["cash"]), "ceil": str(f["cash"]), "code_sha256": code_sha(),
            "reading": {"n": 0, "verdict": "UNDECIDABLE"}}
    ups = tg.updates(None, 0)            # a command the chat still holds from before this run is not this run's
    u.st["tg_offset"] = max(x["update_id"] for x in ups) + 1 if ups else None
    tg.send("GF1 · проверка связи: новый бот пишет в этот чат вместо K2. Идёт проверка, около пяти минут.")
    u.save()
    try:
        rec["G-FEED"] = feed_all(u, rec)
        prove_order(u, rec)
        if all(rec.get(g) for g in GATES[:-1]):
            ask = ("GF1 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят "
                   "снова — уже работать.")
            out("ASK the Boss in Telegram: %s" % ask)
            tg.send(ask)
            t0 = clock()
            while clock() - t0 < drill_wait and not u.stop_reason:
                u.step()
            rec["drill_s"], pressed = round(clock() - t0, 1), u.stop_reason == "Стоп"
            u.stop("drill" if pressed else "prove", "" if pressed else "no «Стоп» within the drill's wait")
            sr = R.stop_record(paths) or {}
            rec["G-STOP"] = sr.get("reason") == "drill" and sr.get("own_resting") == 0
        else:
            u.stop("prove", "a check before the drill failed")
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.stop(s.reason, s.detail)
    rec["minutes"] = dict(u.hour)
    rec["pass"] = all(rec.get(g) for g in GATES)
    return rec


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    if transport is None:
        ok, _checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host"
        R.floors()
    R.ensure_dir(paths.var)
    if R.proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    rec = prove_flow(paths, k, tg, clock, sleep, drill_wait)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    for g in GATES:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: feed %s; books %s; bought %s; a bid nothing meets: %s; drill %s s; stop %s" % (
        n, rec.get("feed"), rec.get("books"), rec.get("buy"), rec.get("none"), rec.get("drill_s"), rec.get("stop")))
    out("G-PROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    return 0 if rec["pass"] else 4


REPROVE = ("G-STATE", "G-FEED", "G-OWN", "G-BOOKS", "G-BUY", "G-FEE", "G-NONE", "G-KEPT")


def own_reads(u, rec):
    """G-OWN: the account's own reads by the read host - the unit's last whole purchase by the rule found in its
    market's orders by its client id, at its order's id, and its fills summing to what the unit holds of it; the
    positions listed. A unit with none yet has the lists served alone."""
    mine = [o for o in u.bought() if o.get("confirmed") and o.get("oid")]
    pos = u.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                  "market_positions")
    if not mine:
        rows = u.pages("/portfolio/fills", {"limit": 100, "subaccount": SUB}, "fills")
        rec["own"], rec["G-OWN"] = "none yet", pos is not None and rows is not None
        return
    o = mine[-1]
    f = u.find(o["ticker"], o["coid"], READS)
    rows = u.pages("/portfolio/fills", {"ticker": o["ticker"], "order_id": o["oid"], "limit": 100, "subaccount": SUB},
                   "fills")
    got = sum((x["count"] for x in map(R.fill_row, rows or ()) if x is not None and x["oid"] == o["oid"]), Fr(0))
    rec["own"] = {"ticker": o["ticker"], "found": f is not None, "fill": str(got), "positions": pos is not None}
    rec["G-OWN"] = f is not None and f["order_id"] == o["oid"] and got == R.fx(o["fill"]) and pos is not None


def reprove_flow(paths, k, tg, clock=time.time, sleep=time.sleep):
    """G-REPROVE over the unit's own code and its own state: G-READY; G-STATE - a unit that served, by a code that was
    proved, no stop record standing; G-FEED, every open market's tape read until none is behind; own_reads;
    prove_order's; G-KEPT - the state file byte for byte as it stood and the order lines it held all there. It asks
    nothing of the Boss: his «Стоп» and its record are the code the first prove's drill read. Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock(), "kind": "reprove"}
    kept, lines = R.read_text(paths.state, ""), R.read_text(paths.orders, "")
    st = R.load_json(paths.state) or {}
    prior = sorted({r.get("code_sha256") for r in (R.load_json(p) or {} for p in R.prove_paths(paths)) if r.get("pass")})
    rec["prior"] = prior
    rec["G-STATE"] = bool(st.get("served") and st.get("start_ts") and st.get("ceil") and prior) and \
        R.stop_record(paths) is None
    u = Unit(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    if rec["G-STATE"]:                   # in memory alone: a unit at its ceiling still proves its order path, two cents
        u.st["ceil"] = str(R.fx(st["ceil"]) + REPROVE_CASH)
    checks, f = ready_flow(u, REPROVE_CASH)
    rec["ready"], rec["facts"] = checks, {x: str(v) if isinstance(v, Fr) else v for x, v in f.items()}
    if not R.print_checks("G-READY", checks) or not rec["G-STATE"]:
        rec["pass"] = False
        return rec
    try:
        rec["G-FEED"] = feed_all(u, rec)
        own_reads(u, rec)
        prove_order(u, rec)
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
    rec["G-KEPT"] = R.read_text(paths.state, "") == kept and R.read_text(paths.orders, "").startswith(lines)
    rec["pass"] = all(rec.get(g) for g in REPROVE)
    return rec


def mode_reprove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        ok, _checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host"
        R.floors()
    if R.proved(paths, code_sha()):
        out("G-REPROVE read PASS for this code already: not run again")
        return 0
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    rec = reprove_flow(paths, k, tg, clock, sleep)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    for g in REPROVE:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("REPROVE record prove-%d.json: prior %s; feed %s; own %s; books %s; bought %s, on a connection opened before it "
        "%s; a bid nothing meets: %s; stop %s" % (
            n, [str(x)[:12] for x in rec["prior"]], rec.get("feed"), rec.get("own"), rec.get("books"), rec.get("buy"),
            rec.get("warm"), rec.get("none"), rec.get("stop")))
    out("G-REPROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    return 0 if rec["pass"] else 4


def clear_stop(paths=P, tg_transport=None):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    rec = R.stop_record(paths)
    assert rec is not None, "no stop record stands"
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))
    ups, st = tg.updates(None, 0), R.load_json(paths.state) or {}      # first: with Telegram silent the stop stands
    if ups:
        st["tg_offset"] = max(u["update_id"] for u in ups) + 1
        tg.updates(st["tg_offset"], 0)
    R.write_atomic(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    R.ensure_dir(paths.stops)
    n = len([x for x in os.listdir(paths.stops) if x.endswith(".json")]) + 1
    dest = os.path.join(paths.stops, "%d-%s.json" % (n, {"Стоп": "stop"}.get(rec["reason"], rec["reason"]).replace(
        " ", "-")))
    os.rename(paths.stop, dest)
    out("CLEARED the stop record %s into %s; the chat read past %d update(s)" % (rec["reason"], dest, len(ups or [])))
    return 0


def mode_status(paths=P):
    st = R.load_json(paths.state) or {}
    orders = replay((R.read_text(paths.orders, "") or "").split("\n")).values()
    c = collections.Counter("%s/%s" % (o.get("kind"), o.get("status")) for o in orders)
    done = [o for o in orders if o.get("status") == "filled" and "value" in o and o.get("kind") == "rule"]
    out("STATUS started %s; ceiling %s; orders %s; settled %d, money %s; reading %s; hold %s; stop %s" % (
        R.utc(st["start_ts"]) if st.get("start_ts") else "never", st.get("ceil"), dict(sorted(c.items())), len(done),
        sum((back_of(o) - R.fx(o["cost"]) - R.fx(o["fee"]) for o in done), Fr(0)), st.get("reading"), st.get("hold"),
        (R.stop_record(paths) or {}).get("reason")))
    return 0


def unit_props():
    cp = subprocess.run(["systemctl", "show", UNIT, "-p", "LoadState", "-p", "ActiveState", "-p", "SubState", "-p",
                         "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p", "UnitFileState", "-p",
                         "MemoryPeak", "-p", "ActiveEnterTimestamp"], capture_output=True, text=True, timeout=60,
                        env=dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER=""))
    return dict(ln.split("=", 1) for ln in cp.stdout.split("\n") if "=" in ln)


def mode_unit(label):
    out("UNIT %s %s" % (label, " ".join("%s=%s" % kv for kv in unit_props().items())))
    out("UNIT FILE %s byte for byte the service's copy: %s" % (UNIT_FILE, os.path.exists(UNIT_FILE) and R.read_text(
        UNIT_FILE) == R.read_text(os.path.join(HERE, UNIT))))
    return 0


def live_checks(props, stop, events, span):
    """G-LIVE over the unit's journal of the last `span` seconds: (checks, counts). Pure."""
    c = collections.Counter(e["k"] for e in events)
    mins = [e for e in events if e["k"] == "minute"]
    read = [e for e in mins if "missed" not in e]
    want = span // 60 * 3 // 4
    lost = sum(1 for e in events if e["k"] == "result" and e.get("status") == "lost")
    return {"L1 the unit active and running": props.get("ActiveState") == "active" and props.get("SubState") == "running",
            "L2 no stop record": stop is None,
            "L3 one start, this code's; no error, no stop: starts %d, errors %d" % (c["start"], c["error"]):
                [e.get("code_sha256") for e in events if e["k"] == "start"] == [code_sha()] and not c["error"] + c["stop"],
            "L4 at least %d whole minutes decided within %d s each: %d of %d" % (want, MINUTE_LATE_S, len(read), len(mins)):
                len(read) >= want,
            "L5 no hold: %d" % c["hold"]: c["hold"] == 0,
            "L6 every order answered: %d of %d lost" % (lost, c["result"]): lost == 0}, c


def mode_live(since, paths=P, clock=time.time):
    since, events = int(since), []
    for n in sorted(os.listdir(paths.journal)):
        if n[:10] >= R.day_text(since):
            events += [e for e in map(json.loads, (R.read_text(os.path.join(paths.journal, n)) or "").splitlines())
                       if e.get("t", 0) >= since]
    checks, c = live_checks(unit_props(), R.stop_record(paths), events, int(clock()) - since)
    out("LIVE events since %s: %s" % (R.utc(since), " ".join("%s:%d" % kv for kv in sorted(c.items()))))
    for e in events:
        if e["k"] in ("start", "hold", "unhold", "stop", "error", "result", "fill", "settle", "reading", "command"):
            out("LIVE event %s" % json.dumps(e, sort_keys=True, ensure_ascii=False)[:500])
    late = [e["s"] for e in events if e["k"] == "minute" and "missed" not in e]
    out("LIVE the minutes' books read %s s after them at most; signals seen %s s after their orders at most" % (
        max(late, default=None), max((e["seen_s"] for e in events if e["k"] == "signal"), default=None)))
    return 0 if R.print_checks("G-LIVE", checks) else 4


def mode_serve(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, max_loops=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if transport is None:
        ok, checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
        R.floors()
        signal.signal(signal.SIGTERM, _term)
        assert R.proved(paths, code_sha()), "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts") and st.get("ceil"), "BLOCKED: no state of the unit's"
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    u = Unit(paths, k, tg, clock=clock, sleep=sleep)
    try:
        rc = u.run(max_loops)
    except Exception:
        u.j.write("error", trace=traceback.format_exc()[-2000:])
        u.report("GF1: ошибка в работе — systemd запустит его снова через минуту; купленное держится.")
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi and Telegram ----------------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += max(s, 0)


class Fake:
    """Kalshi's Trade API as K2's key meets it, and Telegram's Bot API, in process, over a world of gas markets served
    as of the clock: each market's opening, close, payment and result; its trades, listed the instant they are made;
    its quotes, each standing from its second to the next. The listing is a copy up to fifteen seconds old, as Kalshi
    caches it; a request takes `lat` seconds beside the client's own pause; an order meets the book of its instant, a
    level of it `depth` contracts; its record is listed after `olag` reads and its fill after `flag`. Beside them the
    Boss's own trades of the same account: `boss` orders, fills and positions the unit must leave alone."""
    signed = 40                          # the first requests whose Ed25519 signature is verified

    def __init__(self, clock, pub, kid, world, cash=Fr(48), chat=777003):
        self.clock, self.pub, self.kid, self.world, self.cash, self.chat = clock, pub, kid, world, cash, chat
        self.orders, self.fills, self.paid, self.log, self.boss = [], [], set(), [], {}
        self.boss_orders, self.boss_fills = [], []
        self.lat, self.depth, self.olag, self.flag, self.skew, self.reads = 0.05, Fr(25), 1, 1, 0, collections.Counter()
        self.down, self.answers, self.gone, self.boom, self.no_series = {}, {}, 0, False, {}     # down: a path, until when
        self.updates, self.sent, self.uid, self.tg_down, self.on_poll = [], [], 100, False, []
        self.at = {t: ([G.us_of(x["created_time"]) for x in w["trades"]], [q[0] for q in w["quotes"]], list(
            itertools.accumulate((Fr(x["count_fp"]) for x in w["trades"]), initial=Fr(0)))) for t, w in world.items()}

    def reply(self, status, doc):
        return status, {"date": email.utils.formatdate(self.clock() + self.skew, usegmt=True)}, \
            json.dumps(doc).encode("utf-8"), None, 5

    def err(self, status, code, details=""):
        return self.reply(status, {"error": {"code": code, "message": code, "details": details}})

    def quote(self, t, at):
        i = bisect.bisect_right(self.at[t][1], at)
        return self.world[t]["quotes"][i - 1][1:] if i else (Fr(0), Fr(1))

    def made(self, t, at):
        """How many of a market's trades an instant has seen."""
        return bisect.bisect_right(self.at[t][0], at * US)

    def book(self, t):
        yb, ya = self.quote(t, self.clock())
        return ({yb: self.depth} if yb > 0 else {}), ({1 - ya: self.depth} if ya < 1 else {})

    def market(self, t, at):
        w = self.world[t]
        st = "active" if w["open"] <= at < w["close"] else "initialized" if at < w["open"] else \
            "finalized" if at >= w["paid"] else "closed"
        yb, ya = self.quote(t, at) if st == "active" else (Fr(0), Fr(1))
        n = self.made(t, at)
        m = {"ticker": t, "event_ticker": t.rsplit("-", 1)[0], "market_type": "binary", "exchange_index": 0, "status": st,
             "open_time": iso(w["open"]), "close_time": iso(w["close"] if st != "active" else w["open"] + 8 * 86400),
             "yes_bid_dollars": "%.4f" % yb,
             "yes_ask_dollars": "%.4f" % ya, "volume_fp": "%.2f" % self.at[t][2][n],
             "last_price_dollars": w["trades"][n - 1]["yes_price_dollars"] if n else "0.0000", "result": ""}
        if st == "finalized":
            m.update(result=w["result"], settlement_value_dollars="1.0000" if w["result"] == "yes" else "0.0000",
                     settlement_ts=iso(w["paid"]))
        return m

    def pay(self):
        """What the account holds of a market paid since is credited, as Kalshi does, before anything lists it."""
        for t in {f["ticker"] for f in self.fills} - self.paid:
            if self.clock() >= self.world[t]["paid"]:
                self.paid.add(t)
                self.cash += sum(Fr(f["count_fp"]) for f in self.fills if f["ticker"] == t and
                                 f["outcome_side"] == self.world[t]["result"])

    def kalshi(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        q, p = urllib.parse.parse_qs(qs), path[len(K_PREFIX):]
        one = {k: v[-1] for k, v in q.items()}
        self.clock.sleep(self.lat)
        self.log.append((method, p, one, body, self.clock()))
        self.reads["all"] += 1
        self.pay()
        if h.get("KALSHI-ACCESS-KEY") != self.kid or self.reads["all"] <= self.signed and not K.ed_verify(
                self.pub, K.pre_sign(h.get("KALSHI-ACCESS-TIMESTAMP", ""), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", ""))):
            return self.err(401, "authentication_error")
        if self.clock() < self.down.get(p, 0):
            return self.err(503, "service_unavailable")
        if p.startswith("/portfolio/") and method == "GET" and p != "/portfolio/subaccounts/balances":
            assert one.get("subaccount") == "0", "a read of the account naming no subaccount: %s" % p
        if p == "/exchange/status":
            return self.reply(200, {"trading_active": True})
        if p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "scopes": ["read", "write::trade"]}]})
        if p == "/portfolio/subaccounts/balances":
            return self.reply(200, {"subaccount_balances": [
                {"subaccount_number": 1, "exchange_index": 0, "balance": "49.098300"},
                {"subaccount_number": 0, "exchange_index": 0, "balance": "%.6f" % self.cash}]})
        if p.startswith("/series/"):
            return self.reply(200, {"series": dict({"ticker": p[8:], "fee_type": "quadratic", "fee_multiplier": 1},
                                                   **self.no_series.get(p[8:], {}))})
        if p == "/markets":
            at = self.clock() - self.clock() % 15
            return self.reply(200, {"cursor": "", "markets": [self.market(t, at) for t in one["tickers"].split(",") if
                                                              t in self.world and at >= self.world[t]["open"] - 7200]})
        if p == "/markets/trades":
            ts = self.world[one["ticker"]]["trades"][:self.made(one["ticker"], self.clock())]
            return self.reply(200, {"trades": ts[::-1], "cursor": ""})
        if p == "/markets/orderbooks":
            return self.reply(200, {"orderbooks": [{"ticker": t, "orderbook_fp": {
                k: [["%.4f" % x, "%.2f" % s] for x, s in sorted(side.items())] for k, side in zip(
                    ("yes_dollars", "no_dollars"), self.book(t))}} for t in q["tickers"]]})
        if p == "/portfolio/positions":
            net = collections.Counter(self.boss)
            for f in self.fills:
                if f["ticker"] not in self.paid:
                    net[f["ticker"]] += Fr(f["count_fp"]) * (1 if f["outcome_side"] == "yes" else -1)
            return self.reply(200, {"cursor": "", "market_positions": [
                {"ticker": t, "position_fp": "%.2f" % n} for t, n in sorted(net.items()) if n]})
        if p == "/portfolio/fills":
            self.reads["fills"] += 1
            return self.reply(200, {"cursor": "", "fills": [
                {k: v for k, v in f.items() if k != "_seen"} for f in self.fills + self.boss_fills if f["_seen"] <=
                self.reads["fills"] and one.get("order_id") in (None, f["order_id"])]})
        if p == "/portfolio/orders" and method == "GET":
            self.reads["orders"] += 1
            return self.reply(200, {"cursor": "", "orders": [
                {k: v for k, v in o.items() if k != "_seen"} for o in self.orders + self.boss_orders if o["_seen"] <=
                self.reads["orders"] and one.get("ticker") in (None, o["ticker"]) and one.get("status") in (
                    None, o["status"])]})
        if p == "/portfolio/events/orders" and method == "POST":
            return self.order(json.loads(body.decode("utf-8")))
        raise AssertionError("a request the unit never makes: %s %s" % (method, p))

    def order(self, b):
        assert set(b) == {"ticker", "client_order_id", "side", "count", "price", "time_in_force",
                          "self_trade_prevention_type"} and b["time_in_force"] == "immediate_or_cancel", b
        if self.boom:
            raise IndexError("a fault of the stand-in's, which no code of the unit's catches")
        w = self.answers.get(b["ticker"], self.answers.get("*"))
        if w and w[0] != "lose":
            return self.err(*w)
        if self.market(b["ticker"], self.clock())["status"] != "active":
            return self.err(409, "market_inactive")
        yes, no = self.book(b["ticker"]) if not self.gone else ({}, {})
        self.gone = max(self.gone - 1, 0)
        side, y, count, got = b["side"], Fr(b["price"]), Fr(b["count"]), Fr(0)
        at = max(yes, default=None) if side == "ask" else 1 - max(no) if no else None
        if at is not None and (at >= y if side == "ask" else at <= y):
            got = min(count, (yes if side == "ask" else no)[at if side == "ask" else 1 - at])
        n = len(self.orders) + 1
        oid = "%08x-0000-4000-8000-%012x" % (0x6f100000 + n, n)
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": b["ticker"],
                            "status": "executed" if got == count else "canceled", "fill_count_fp": "%.2f" % got,
                            "_seen": self.reads["orders"] + self.olag})
        doc = {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": "%.2f" % got,
               "remaining_count": "0.00", "ts_ms": 1}
        if got:
            os_ = "yes" if side == "bid" else "no"
            px = at if side == "bid" else 1 - at
            fee = Fr(math.ceil(Fr(7, 100) * got * px * (1 - px) * 10000), 10000)
            self.cash -= got * px + fee
            self.fills.append({"fill_id": "f-%d" % n, "trade_id": "f-%d" % n, "order_id": oid, "ticker": b["ticker"],
                               "outcome_side": os_, "count_fp": "%.2f" % got, "yes_price_dollars": "%.4f" % at,
                               "no_price_dollars": "%.4f" % (1 - at), "fee_cost": "%.6f" % fee, "is_taker": True,
                               "created_time": iso(self.clock()), "_seen": self.reads["fills"] + self.flag})
            self.paid.discard(b["ticker"])
            doc.update(average_fill_price="%.4f" % at, average_fee_paid="%.4f" % fee)
        if w and w[0] == "lose":
            raise OSError(104, "connection reset")
        return self.reply(201, doc)

    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name, params = path_qs.rsplit("/", 1)[1], json.loads(body.decode("utf-8")) if body else {}

        def ok(result):
            return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1
        if self.tg_down:
            return 200, {}, b'{"ok": false, "error_code": 502, "description": "Bad Gateway"}', None, 1
        if name == "getMe":
            return ok({"id": 2, "is_bot": True})
        if name == "getUpdates":
            if params.get("timeout") and self.on_poll:
                self.on_poll.pop(0)()
            rows = [u for u in self.updates if u["update_id"] >= (params.get("offset") or 0)]
            if not rows:
                self.clock.sleep(params.get("timeout") or 0)
            return ok(rows)
        assert name == "sendMessage" and params["chat_id"] == self.chat, name
        self.sent.append((params["text"], params["disable_notification"]))
        return ok({"message_id": len(self.sent)})

    def push(self, text, chat=None):
        self.uid += 1
        self.updates.append({"update_id": self.uid, "message": {"text": text, "chat": {
            "id": self.chat if chat is None else chat, "type": "private"}}})


class Wire:
    """A connection of K2's Link to one of Kalshi's hosts before the stand-in, in Conn4's place. The read host serves a
    GET and nothing else, the trading host everything but a GET - as Kalshi's page says each will - and refuses the
    rest as its load balancer does. Opening one takes a quarter of a second; the host closes one idle for IDLE_S, and a
    request sent on it has no answer."""
    IDLE_S = 60
    host = None                          # the stand-in's host of its own: its Fake, its clock and these counts

    def __init__(self, name, _port, timeout=None, context=None):
        self.name, self.timeout, self.sock = name, timeout, None

    def connect(self):
        n = Wire.host.wires
        if self.name in Wire.host.cut:
            raise OSError(113, "No route to host")
        self.sock, n[self.name, "opened"] = types.SimpleNamespace(settimeout=lambda _s: None), n[self.name, "opened"] + 1
        Wire.host.clk.sleep(0.25)
        self.at = Wire.host.clk()

    def close(self):
        self.sock = None

    def request(self, method, path_qs, body=None, headers=None):
        COUNTS["requests"] -= 1          # Link counted a request of the network's
        if self.sock is None:
            Wire.host.wires[self.name, "cold"] += 1
            self.connect()
        self.sent = method, path_qs, list((headers or {}).items()), body

    def getresponse(self):
        h, (method, path_qs, headers, body) = Wire.host, self.sent
        if h.clk() - self.at > self.IDLE_S:
            h.wires[self.name, "dropped"] += 1
            raise http.client.RemoteDisconnected("Remote end closed connection without response")
        if (method == "GET") != (self.name == K_READ) or self.name in h.refuse:
            h.wires[self.name, "refused"] += 1
            status, hdrs, data = 403, {}, b"<html><head><title>403 Forbidden</title></head></html>"
        else:
            status, hdrs, data, _src, _ms = h.fk.kalshi(method, K_HOST, path_qs, headers, body)
        self.at = h.clk()
        return types.SimpleNamespace(status=status, will_close=False, read=lambda: data, getheaders=lambda: list(
            hdrs.items()))


def trade(t, at, side, n, yes, i):
    """A trade's document as Kalshi's public tape gives it."""
    return {"ticker": t, "trade_id": "%s-%d" % (t, i), "created_time": iso(at), "taker_side": side, "is_block_trade": False,
            "yes_price_dollars": "%.4f" % yes, "no_price_dollars": "%.4f" % (1 - yes), "count_fp": "%.2f" % n}


def world_of(now, n, seed=7):
    """A world of `n` markets of the event dated the day after `now`'s, opened at `now`: each its own quotes, moved at
    whole minutes, and trades of every size at its asks of the instant or a few cents over - by a generator of its
    own, the same on every run."""
    x, made = [seed], {}

    def rnd(k):
        x[0] = (x[0] * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        return (x[0] >> 33) % k
    for t in day_tickers(int(now // G.DAY) * G.DAY + G.DAY)[:n]:
        yb, ya, quotes, trades = 40 + rnd(30), 0, [], []
        ya = yb + 4 + rnd(18)
        for i in range(1, 16 * 60):
            if rnd(9) == 0:
                yb = min(max(yb + rnd(15) - 7, 0), 90)
                ya = min(yb + 2 + rnd(20), 100)
                quotes.append((now + 60 * i, Fr(yb, 100), Fr(ya, 100)))
            if rnd(20) == 0:
                side = ("yes", "no")[rnd(2)]
                over = min((ya if side == "yes" else 100 - yb) + rnd(5), 97)
                yes = Fr(max(over, 3), 100) if side == "yes" else 1 - Fr(max(over, 3), 100)
                trades.append(trade(t, now + 60 * i + rnd(59) + rnd(1000) / 1000, side, (1, 4, 10, 12, 25, 40)[rnd(6)],
                                    yes, len(trades)))
        made[t] = {"open": now, "close": now + 69600, "paid": now + 75000, "quotes": quotes, "trades": trades,
                   "result": ("yes", "no")[rnd(2)]}
    return made


def replayed(world, t0, t1):
    """The purchases GF0's replay makes of a world between two instants: TZ-78's `follow` over every order and every
    quote at once, as TZ-78's census runs it."""
    found = {}
    for t, w in world.items():
        fills = G.follow(G.orders_of(w["trades"], t)[0], [q for q in w["quotes"]], int(w["close"] * US))
        found.update({(t, s): (f[0], f[1]) for s, f in fills.items() if f is not None and t0 <= f[0] <= t1})
    return found


def mode_selftest():
    passed = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        passed[0] += 1

    def fails(fn, exc=AssertionError):
        try:
            fn()
        except exc:
            return True
        return False

    class under:
        """A flow under its own mode's audit policy, as its host runs it (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    # the frozen files: Ed25519 against RFC 8032's first vector, the loader, and the rule as TZ-78 gated it
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a" and
       K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1")
    f78 = (os.path.join(HERE, FROZEN["tz78"][0]), FROZEN["tz78"][1])
    ok(fails(lambda: load_frozen(f78[0], "0" * 64, ["BINS"], {})) and fails(lambda: load_frozen(*f78, ["A_LO"], {"Fr": Fr}))
       and fails(lambda: load_frozen(*f78, ["follow"], {})) and load_frozen(*f78, ["A_LO", "A_HI"], {"Fr": Fr}).A_HI ==
       Fr(19, 20), "a frozen file at another hash, half a pair, or a rule whose names its environment lacks refused")
    ok((G.MIN_ORDER, G.P_LO, G.P_HI, G.A_LO, G.A_HI, G.DELAY_S, G.WAIT_S, G.FEE, G.MIN_FILLS, G.DELTA, len(G.SERIES),
        G.MARKETS_A_DAY) == (10, Fr(3, 100), Fr(97, 100), Fr(1, 2), Fr(19, 20), 120, 1800, Fr(7, 100), 5, Fr(1, 100), 50,
                             250), "the rule's terms, TZ-78's own")
    ok(list(LOOKS) == [7, 14, 21, 28] and all(0 <= 1 - G.t_tail(float(c), n - 1) * 1600 < 1e-9 or abs(
        1 - G.t_tail(float(c), n - 1) * 1600) < 1e-9 for n, c in LOOKS.items()), "each look's tail 1/1600, four in all")
    ok((SIZE, LOSS_LIMIT, SUB, FEE_TYPE, MEM_FLOOR, DISK_FLOOR) == (1, 20, 0, "quadratic", 201432000, 2247483648),
       "the size, the loss limit, the account and the floors")
    # the markets, the quote and the order
    now = 1797858000                     # 2026-12-21 13:00:00 UTC, an event's opening
    t = "KXAAAGASCDTX-26DEC22-SI"
    ok(day_of(t) == 1797897600 and t in day_tickers(1797897600) and len(set(day_tickers(1797897600))) == 250 and
       name_of(t) == "TX 22.12, рост 0,5–1,5 ¢", "a market's day and its name")
    w1 = {t: {"open": now, "close": now + 69600, "paid": now + 75000, "result": "yes", "quotes": [
        (now + 60, Fr(55, 100), Fr(75, 100))], "trades": [trade(t, now + 90, "yes", 25, Fr(3, 4), 0)]}}
    fk = Fake(Clock(now + 120), b"", "", w1)
    f, g = facts_of(fk.market(t, now + 120)), facts_of(fk.market(t, now + 80000))
    ok((f["status"], f["volume"], f["yb"], f["ya"], f["last"], f["value"]) == ("active", 25, Fr(55, 100), Fr(3, 4), Fr(
        3, 4), None) and f["close_us"] == (now + 8 * 86400) * US and (g["status"], g["value"], g["paid"], g["result"]) ==
       ("finalized", 1, now + 75000, "yes"), "a listed market, open and paid")
    bad = fk.market(t, now + 120)
    ok(facts_of(dict(bad, exchange_index=2)) is None and facts_of(dict(bad, volume_fp=None)) is None and facts_of(
        dict(bad, event_ticker="X")) is None and facts_of("x") is None and facts_of(
            dict(fk.market(t, now + 80000), settlement_value_dollars=None))["value"] is None, "a document that does not read")
    bk = ({Fr(55, 100): Fr(25), Fr(1, 100): Fr(0)}, {Fr(1, 4): Fr(7), Fr(20, 100): Fr(30), Fr(1, 100): Fr(900)})
    ok(quote_of(bk) == (Fr(55, 100), Fr(3, 4)) and quote_of(({}, {})) == (0, 1) and quote_of(({Fr(1, 2): Fr(0)}, {})) ==
       (0, 1), "a book's quote, an empty side an ask of 1")
    ok(offered(bk, "yes", Fr(3, 4), Fr(4, 5)) == (7, 37) and offered(bk, "no", Fr(45, 100), Fr(1, 2)) == (25, 25),
       "the contracts at the ask, and under the signal's price")
    ok(order_body(t, "gf1-x", "yes", Fr(3, 4), SIZE) == {
        "ticker": t, "client_order_id": "gf1-x", "side": "bid", "count": "1.00", "price": "0.7500", "time_in_force":
        "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross"} and [order_body(
            t, "gf1-y", "no", Fr(45, 100), PROVE_SIZE)[k] for k in ("side", "count", "price")] == ["ask", "0.01", "0.5500"],
       "Yes bought at its ask, No by selling Yes at one less")
    ok(cap_of(Fr(3, 4), SIZE) == Fr(3, 4) + Fr(13125, 1000000) + Fr(1, 10000) and back_of({"fill": "1", "value": "1",
       "side": "no"}) == 0 and back_of({"fill": "1/2", "value": "1", "side": "yes"}) == Fr(1, 2), "a purchase's most, its pay")
    # the hook: KM1's policy over this unit's hosts, trees and modes
    modes = ("serve", "host", "ready", "prove", "reprove", "clear-stop", "status", "unit", "live")
    ok((SIGNING, WRITERS, sorted(NET), EXECS) == (("serve", "ready", "prove", "reprove"), (
        "serve", "prove", "reprove", "clear-stop"), ["clear-stop", "prove", "ready", "reprove", "serve"], {
            "unit": ("systemctl",), "live": ("systemctl",)}), "what each mode may do")
    tp = Paths("/tmp/gf1-selftest-e", "/tmp/gf1-selftest-v")
    look, op = "socket.getaddrinfo", "open"
    ok(M.policy("serve", look, (K_HOST, 443, socket.AF_INET), tp) is None and M.policy(
        "serve", look, (K_HOST, 443, socket.AF_INET6), tp) and M.policy("serve", look, ("x.example", 443, socket.AF_INET), tp)
       and M.policy("status", look, (K_HOST, 443, socket.AF_INET), tp) and M.policy(
           "clear-stop", look, (K_HOST, 443, socket.AF_INET), tp), "IPv4 alone, and the hosts by mode")
    ok([m for m in modes if M.policy(m, look, (K_READ, 443, socket.AF_INET), tp) is None] == ["serve", "ready", "prove",
       "reprove"] and (K_HOST, K_READ) == ("external-api.kalshi.com", "external-api-read.kalshi.com"),
       "Kalshi's read host in the modes that ask it")
    ok(all(M.policy(m, op, (tp.var + "/state.json", "w", None), tp) is None for m in WRITERS) and all(M.policy(
        m, op, (tp.var + "/state.json", "w", None), tp) for m in modes if m not in WRITERS) and M.policy(
            "serve", op, (tp.token, "w", None), tp) and M.policy("prove", op, ("/etc/passwd", "a", None), tp),
       "its own record written by its writing modes alone, and nothing else")
    ok(all(M.policy(m, op, (tp.key, "r", None), tp) for m in modes if m not in SIGNING) and all(M.policy(m, op, (
        r + "/x", "r", None), tp) for m in modes for r in PROTECTED) and all(M.policy(m, op, (os.devnull, "w", None), tp)
        is None for m in modes) and M.policy("serve", op, (ETC + "/km1/ed25519.key", "r", None), tp),
       "the key in signing modes, no other unit's file in any")
    ok(M.policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) and not M.policy(
        "live", "subprocess.Popen", ("systemctl", ["systemctl"]), tp), "systemctl where a mode reads the unit")

    # the flows, on trees of their own and the stand-in, each under its own mode's policy
    base, trees = "/tmp/gf1-selftest-%d" % os.getpid(), [0]
    kid, kseed = "cad5ba43-0000-4000-8000-000000000001", hashlib.sha256(b"btc-5m-twap TZ-79 selftest").digest()

    class Host:
        """A host of its own: its tree, its clock and its stand-in; `served` its state as a prove leaves it."""

        def __init__(self, world, at, served=True, **kw):
            gc.collect()                 # what the hosts before it held is let go first: the self-test's peak
            trees[0] += 1
            root = "%s/%d" % (base, trees[0])
            os.makedirs(root + "/etc", 0o700)
            os.makedirs(root + "/var", 0o700)
            self.p, self.clk = Paths(root + "/etc", root + "/var"), Clock(at)
            HOOK_PATHS[0] = self.p
            self.fk = Fake(self.clk, K.ed_public(kseed), kid, world, **kw)
            self.net, self.wires, self.cut, self.refuse = Hosts(), collections.Counter(), set(), set()
            self.net.read.clock = self.net.trade.clock = self.clk
            Wire.host = self
            wires.append(self.wires)
            for path, data in ((self.p.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed)), (self.p.pub, K.public_pem(
                    K.ed_public(kseed))), (self.p.keyid, kid + "\n"), (self.p.token, "987654321:" + "B" * 35 + "\n"), (
                        self.p.chat, "777003\n")):
                R.write_private(path, data.encode())
            if served:
                self.put({})

        def put(self, st, orders=()):
            R.write_atomic(self.p.state, json.dumps(dict({"v": 1, "start_ts": int(self.clk()), "ceil": "48"}, **st)).encode())
            for o in orders:
                R.append_order(self.p, o)

        def serve(self, until=None, loops=None, then=None):
            """The unit served until an instant, or for some turns; `then` run at its end inside the unit's process."""
            HOOK_PATHS[0] = self.p
            unit = []

            class Kept(Unit):
                def step(u):
                    unit[:] = [u]
                    if until is not None and self.clk() >= until:
                        raise Term()
                    super().step()
            keep, globals()["Unit"] = Unit, Kept
            try:
                with under("serve"):
                    rc = mode_serve(self.p, self.net, self.fk.telegram, self.clk, self.clk.sleep, loops)
            finally:
                globals()["Unit"] = keep
            return (rc, unit[0]) if unit else (rc, None)

        def events(self, *kinds):
            names = sorted(os.listdir(self.p.journal))
            return [e for n in names for e in map(json.loads, R.read_text(self.p.journal + "/" + n).splitlines())
                    if e["k"] in kinds]

        def said(self, text):
            return [x for x in self.fk.sent if text in x[0]]

        def reason(self):
            return (R.stop_record(self.p) or {}).get("reason")

    def bought(u):
        return {(o["ticker"], o["side"]): (o["m"], R.fx(o["price"])) for o in u.bought()}
    wires = []
    R.Link.__call__.__globals__["Conn4"] = R.Conn4 = Wire
    try:
        # the unit's purchases are GF0's replay's: six hours of twelve markets, by market, side, minute and ask; a stop
        # and a start in the middle change none
        world = world_of(now, 12)
        want = replayed(world, now + 120, now + 6 * 3600)
        h = Host(world, now - 600)
        rc, u = h.serve(now + 3 * 3600 + 1234)
        ok(rc == 0 and h.reason() is None and h.said("GF1 выключен на хосте") and len(want) >= 8, "systemd's stop: exit 0")
        K.Kalshi.call.__globals__["ed_sign"], Fake.signed = lambda *a: b"x" * 64, 0     # proved above and by those reads
        seen = {(e["ticker"], e["side"], round(e["t"], 3)): e["seen_s"] for e in h.events("signal")}
        sig = {(t_, s_[1], round(s_[0] / US, 3)) for t_, w in world.items() for s_ in G.signals_of(G.orders_of(
            w["trades"], t_)[0]) if s_[0] / US <= now + 3 * 3600 + 1234 - 60}
        ok(sig <= set(seen) and max(seen.values()) <= 60, "every signal seen within 60 s: %d" % len(sig))
        rc, u = h.serve(now + 6 * 3600 + 30)
        late = {k: v for k, v in want.items() if not now + 3 * 3600 + 1234 <= v[0] <= now + 3 * 3600 + 1400}
        ok({k: v for k, v in bought(u).items() if k in late} == late and set(bought(u)) <= set(replayed(
            world, 0, now + 7 * 3600)), "the unit's purchases are the replay's: %d" % len(want))
        ok(all(o.get("confirmed") and R.fx(o["fee"]) == Fr(math.ceil(700 * R.fx(o["price"]) * (1 - R.fx(o["price"]))),
                                                          10000) for o in u.bought()) and u.apart == [] and u.cash ==
           48 - sum(u.cost(o) for o in u.bought()), "each fill, its price and fee, by its order's id; the cash")
        # the day's end: closed, paid, counted; the digests; «Сделки» and «Статус» from the chat, another chat's ignored
        h.fk.push("Сделки")
        h.fk.push("статус")
        h.fk.push("Стоп", chat=5)
        rc, u = h.serve(now + 26 * 3600)
        n, res = len(u.bought()), sum((back_of(o) - u.cost(o) for o in u.bought()), Fr(0))
        ok(rc == 0 and all("value" in o for o in u.bought()) and h.fk.cash == 48 + res == 48 - u.money()["lost"] and
           u.money()["open"] == u.money()["risk"] + res == 0, "every purchase paid, its money the account's: %s" % float(res))
        x = u.tally()
        ok(u.units() == [(1797897600, sum((back_of(o) - u.cost(o) for o in u.bought()), Fr(0)) / n)] and x["n"] == n,
           "the event's day one unit, its purchases' mean")
        dg = [s for s, quiet in h.fk.sent if s.startswith("GF1 · сводка на") and quiet]
        ok([s.split("\n")[0] for s in dg] == ["GF1 · сводка на %s" % M.clock_text(now + d, now + d) for d in (
            18000, 61200, 82800)] and "рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                n, x["won"], n - x["won"], R.usd_signed(res)) in dg[2] and "по последним сделкам" in dg[0],
           "the digest at 18:00, 06:00 and 12:00 UTC without a sound")
        ok(h.said("GF1 · сделки, по 1 контракту") and h.said("покупает вслед за крупными") and h.reason() is None,
           "«Сделки» and «Статус» answered, another chat's «Стоп» ignored")
        # an order that meets nothing is tried at the next minute; a signal after the first ends its wait
        q = [(now + 60, Fr(55, 100), Fr(75, 100))]
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.gone = 1
        rc, u = h.serve(now + 600)
        ok([o["status"] for o in u.orders.values()] == ["none", "filled"] and bought(u) == {(t, "yes"): (now + 300, Fr(
            3, 4))} and u.own_resting() == 0, "a quote gone before the order: none, and the next minute buys")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.down["/markets"] = now + 100
        rc, u = h.serve(now + 600)
        ok(bought(u) == {(t, "yes"): (now + 240, Fr(3, 4))}, "a listing unread is asked for again at the next feed")
        h = Host({t: dict(w1[t], quotes=q, trades=w1[t]["trades"] + [trade(t, now + 240 - 5, "yes", 10, Fr(3, 4), 1)])},
                 now - 60)
        rc, u = h.serve(now + 700)
        ok(bought(u) == {(t, "yes"): (now + 360, Fr(3, 4))} == replayed(h.fk.world, 0, now + 700) and [
            e["m"] for e in h.events("passed")] == [now + 240], "a second signal seen as the first is bought: its own wait")
        # partial and better fills, the depth recorded
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.depth = Fr(37, 100)
        rc, u = h.serve(now + 600)
        o = u.bought()[0]
        ok((o["fill"], o["at_ask"], o["under_p"]) == ("37/100", "37/100", "37/100") and len(u.orders) == 1 and u.cost(o) ==
           Fr(37, 100) * Fr(3, 4) + Fr(49, 10000), "a level under a contract: what it held, its side taken")
        # answers: lost and found, lost and unlisted, refused, short of cash, paused
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.answers[t] = ("lose",)
        rc, u = h.serve(now + 600)
        ok([o["status"] for o in u.orders.values()] == ["filled"] and u.bought()[0]["found"] and len(h.fk.orders) == 1 and
           u.bought()[0]["confirmed"], "an answer lost: the order found by its client id, not sent again")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.answers[t], h.fk.olag = ("lose",), 60
        rc, u = h.serve(now + 900)
        ok([o["status"] for o in u.orders.values()] == ["lost"] and u.taken(t, "yes") and u.money()["risk"] == cap_of(Fr(
            3, 4), SIZE) and len(h.fk.orders) == 1, "not listed: its side taken, its money at its most")
        rc, u = h.serve(now + 7200)
        ok([o["status"] for o in u.orders.values()] == ["filled"] and u.bought()[0]["confirmed"], "and found an hour on")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.answers[t] = (400, "insufficient_balance")
        rc, u = h.serve(now + 600)
        ok({o["status"] for o in u.orders.values()} == {"none"} and len(h.said("не хватает денег")) == 1 and not u.st.get(
            "hold"), "short of cash: no hold, told once a day")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60, cash=Fr(1, 2))
        rc, u = h.serve(now + 600)
        ok(not h.fk.orders and h.events("not")[0]["why"] == "cash", "and no order sent where the cash read says so")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.put({"ceil": "1/2"})
        rc, u = h.serve(now + 600)
        ok(not h.fk.orders and h.events("not")[0]["why"] == "ceiling", "nor past its ceiling")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.no_series["KXAAAGASCDTX"] = {"fee_type": "quadratic_with_maker_fees"}
        rc, u = h.serve(now + 600)
        ok(not h.fk.orders and len(h.said("изменила комиссию")) == 1, "nor on a series of another fee")
        ts = [x_ for x_ in day_tickers(1797897600) if x_.endswith("-SI")][:4]
        many = {x_: dict(w1[t], quotes=q, trades=[trade(x_, now + 90 + 60 * i, "yes", 25, Fr(3, 4), 0)]) for i, x_ in
                enumerate(ts)}
        h = Host(many, now - 60)
        h.fk.answers["*"] = (403, "region_not_allowed")
        rc, u = h.serve(now + 900)
        ok([o["status"] for o in u.orders.values()] == ["refused"] * 3 and u.st["hold"]["reason"] == "REFUSED" and len(
            h.said("пауза: Kalshi отказывает в заявках")) == 1, "three markets' orders refused running: a hold")
        h.fk.answers.clear()
        rc, u = h.serve(now + 5400)
        ok(not u.st.get("hold") and len(h.said("пауза снята")) == 1, "ended an hour on")
        # what ends by itself holds and never stops: the key, the clock, the reads, the room
        for reason, on, off in (
                ("AUTH", lambda h_: setattr(h_.fk, "kid", "x"), lambda h_: setattr(h_.fk, "kid", kid)),
                ("CLOCK", lambda h_: setattr(h_.fk, "skew", 60), lambda h_: setattr(h_.fk, "skew", 0)),
                ("READ", lambda h_: h_.fk.down.update({"/markets": now * 2}), lambda h_: h_.fk.down.clear()),
                ("READ", lambda h_: h_.fk.down.update({"/portfolio/positions": now * 2}), lambda h_: h_.fk.down.clear())):
            h = Host({t: dict(w1[t], quotes=q)}, now - 60)
            h.serve(now + 60)
            on(h)
            rc, u = h.serve(now + 1500)
            held = u.st.get("hold")
            off(h)
            rc, u = h.serve(now + 2400)
            ok(rc == 0 and held and held["reason"] == reason and not u.st.get("hold") and h.reason() is None and len(
                h.said("GF1 · пауза: ")) == 1 and h.said("GF1 · пауза: ")[0][1], "a hold for %s, ended by itself: %s, %s" % (
                    reason, held, h.events("hold", "unhold")))
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        keep, R.disk_available = R.disk_available, lambda *a: DISK_FLOOR - 1
        try:
            rc, u = h.serve(now + 600)
            held = u.st.get("hold")
            R.disk_available = lambda *a: DISK_FLOOR + ROOM_OVER
            rc, u = h.serve(now + 1200)
        finally:
            R.disk_available = keep
        ok(held["reason"] == "DISK" and [e.get("missed") for e in h.events("minute")][1] == "hold" and not u.st.get("hold")
           and bought(u) == {(t, "yes"): (h.events("unhold")[0]["t"] // 60 * 60 + 60, Fr(3, 4))},
           "no order in a hold; the rule goes on after it")
        # a minute read late is not that minute's quote
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.serve(now + 130)
        h.fk.lat = 11
        rc, u = h.serve(now + 1000)
        ok(not h.fk.orders and {e["missed"] for e in h.events("minute") if e["m"] >= now + 240} <= {"late", "passed"},
           "a book read 11 s after its minute: passed over")
        # the Boss's own trades in the same account: none counted, none cancelled, none stops it
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.boss[t] = Fr(40)
        h.fk.boss_orders.append({"order_id": "b0550001-0", "client_order_id": "app", "ticker": t, "status": "resting",
                                 "_seen": 0})
        h.fk.boss_fills.append({"fill_id": "b1", "order_id": "b0550002-0", "ticker": t, "outcome_side": "yes", "count_fp":
                                "40.00", "yes_price_dollars": "0.6000", "no_price_dollars": "0.4000", "fee_cost": "0.1",
                                "is_taker": True, "created_time": iso(now + 200), "_seen": 0})
        rc, u = h.serve(now + 600)
        ok(rc == 0 and len(u.bought()) == 1 and u.bought()[0]["fill"] == "1" and u.apart == [t] and "ваши сделки" in
           u.status_text() and u.own_resting() == 0 and not [x_ for x_ in h.fk.log if x_[0] == "DELETE"],
           "the Boss's position, fill and resting order left alone")
        # the stops: «Стоп», the settled loss, NO EARN, a fill not asked for - each its record, exit 3, held after a start
        h.fk.push("Стоп")
        rc, u = h.serve(now + 900)
        n_log = len(h.fk.log)
        ok(rc == 3 and h.reason() == "Стоп" and h.said("GF1 остановлен: кнопка «Стоп». Новых покупок нет") and
           h.serve(now + 990) == (3, None) and len(h.fk.log) == n_log, "«Стоп», and no request while its record stands")
        with under("clear-stop"):
            h.fk.tg_down = True
            ok(fails(lambda: clear_stop(h.p, h.fk.telegram), R.TgError) and h.reason() == "Стоп",
               "with Telegram silent the stop stands")
            h.fk.tg_down = False
            clear_stop(h.p, h.fk.telegram)
        ok(h.reason() is None and os.listdir(h.p.stops) == ["1-stop.json"] and h.serve(now + 1000)[0] == 0,
           "cleared on the host, it starts again")

        def past(days, wins, n_=5, price=Fr(3, 4)):
            """Purchases of `days` past events, `n_` a day at `price`, `wins[d]` of them won, as orders.jsonl holds them."""
            got = []
            for d in range(days):
                for i, x_ in enumerate(day_tickers(1797897600 - (days - d + 1) * 86400)[:n_]):
                    got.append({"coid": "gf1-%d-%d" % (d, i), "kind": "rule", "ticker": x_, "side": "yes", "m": now - 9 *
                                86400, "price": str(price), "count": "1", "cap": "77/100", "t": now - 9 * 86400, "status":
                                "filled", "oid": "o", "fill": "1", "confirmed": True, "cost": str(price), "fee": "33/2500",
                                "at_ask": "25", "value": "1" if i < wins[d] else "0", "settled": now - 86400})
            return got
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.put({}, past(6, [0] * 6))
        ok(h.serve(now + 600)[0] == 3 and h.reason() == "LOSS" and h.said("GF1 остановлен: предел убытка"),
           "a settled loss of 20 USD")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.put({}, past(5, [0] * 5) + past(6, [4] * 6)[25:])
        ok(h.serve(now + 600)[0] == 0 and h.reason() is None, "19.08 lost: it goes on")
        for wins, verdict in (([5, 5, 5, 4, 5, 5, 5], "EARN"), ([4, 5, 3, 4, 5, 4, 4], "UNDECIDABLE"), (
                [3, 3, 2, 3, 3, 3, 3], "NO EARN")):
            h = Host({t: dict(w1[t], quotes=q)}, now - 60)
            rows = past(7, wins)
            h.put({}, rows + [dict(rows[0], coid="gf1-p", kind="prove", value="0")])
            rc, u = h.serve(now + 300)
            ys = [Fr(k, 5) - Fr(3, 4) - Fr(33, 2500) for k in wins]
            ok(u.st["reading"]["verdict"] == verdict == G.look_reading(ys, LOOKS[7])[0] and u.st["reading"]["n"] == 7 and
               Fr(u.st["reading"]["mean"]) == sum(ys) / 7 and
               rc == (3 if verdict == "NO EARN" else 0) and (verdict == "NO EARN" and h.reason() == "NO EARN" or len(
                   h.said("проверка после 7 дней")) == 1), "seven days: %s, by TZ-78's look_reading" % verdict)
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        rows = past(8, [5] * 8)
        for r in rows[10:15]:
            r.pop("value")
        h.put({}, rows + past(9, [5] * 9, 4)[-4:])
        u = Unit(h.p, None, None, clock=h.clk)
        ok(len(u.units()) == 2, "the units are the first days: none past a day not settled")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        rows = past(3, [5] * 3)
        rows[7].update(status="lost")
        rows[7].pop("value")
        h.put({}, rows)
        ok(len(Unit(h.p, None, None, clock=h.clk).units()) == 1, "nor past a day with an order of no known end")
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        real = h.fk.order
        h.fk.order = lambda b: (real(b), h.fk.fills[-1].update(yes_price_dollars="0.8000"))[0]
        ok(h.serve(now + 600)[0] == 3 and h.reason() == "FAULT", "a fill above the price its order asked")
        # an unexpected error is raised for systemd; Telegram's silence and the Boss's night
        h = Host({t: dict(w1[t], quotes=q)}, now - 60)
        h.fk.boom = True
        ok(fails(lambda: h.serve(now + 600), IndexError) and h.events("error") and h.said("ошибка в работе"),
           "an unexpected error told and raised")
        h.fk.boom = False
        rc, u = h.serve(now + 600)
        ok([o["status"] for o in u.orders.values()] == ["sent"] and u.taken(t, "yes") and u.money()["risk"] > 0 and len(
            [1 for x_ in h.fk.log if x_[1] == "/portfolio/orders" and x_[2].get("ticker") == t]) > 3,
           "its order's line stands: its side taken, looked up after the restart, not sent again")
        h = Host({}, now - 60)
        h.fk.tg_down = True
        ok(h.serve(now + 600)[0] == 0 and len(h.events("tg")) > 5, "Telegram down: it goes on")
        h = Host({}, now + 9 * 3600)
        h.serve(now + 9 * 3600 + 60)
        ok(h.said("GF1 запущен")[0][1] is True, "no sound in his night")
        # ready and prove: the whole request path, the purchase, the drill; then its state served
        world = world_of(now, 210)
        h = Host(world, now + 7200, served=False)
        keep, globals()["PROVE_TRIES"] = PROVE_TRIES, 5
        with under("ready"):
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and not os.listdir(h.p.var),
               "G-READY, 7 of 7, writing nothing")
            h.fk.cash = Fr(34)
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4, "short of cash: FAIL")
            h.fk.cash = Fr(48)
        h.fk.push("Стоп")
        h.fk.on_poll = [lambda: None] * 3 + [lambda: h.fk.push("Стоп")]
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0, "G-PROVE")
        rec = R.load_json(h.p.var + "/prove-1.json")
        o, none = ([x_ for x_ in replay(R.read_text(h.p.orders).split("\n")).values() if x_["kind"] == k][0] for k in (
            "prove", "none"))
        ok((none["count"], none["price"], none["fill"]) == ("1", "1/100", "0"), "the unit's own size, met by nothing")
        ok(all(rec[g_] for g_ in GATES) and h.reason() == "drill" and o["fill"] == "1/100" and o["confirmed"] and rec[
            "drill_s"] < 60 and R.fx(o["fee"]) <= Fr(2, 10000) and len(h.said("проверка кнопки: нажмите «Стоп»")) == 1 and
           h.fk.kid not in json.dumps(rec), "its record: a hundredth of a contract bought, the button of this run's own ask")
        ts = [x_[4] for x_ in h.fk.log if x_[1] == "/markets/trades"]
        ok(len(ts) >= 200 and min(b_ - a_ for a_, b_ in zip(ts, ts[8:])) >= 8 * TAPE_GAP_S - GAP_S - 0.001,
           "its tapes four a second")
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and len(R.prove_paths(h.p)) == 1,
               "proved once for its code")
        with under("clear-stop"):
            clear_stop(h.p, h.fk.telegram)
        h.clk.sleep(2)
        t0 = h.clk()
        rc, u = h.serve(t0 + 1300)
        ok(rc == 0 and [x_["kind"] for x_ in u.orders.values()][:2] == ["prove", "none"] and u.units() == [] and all(
            x_["kind"] == "rule" for x_ in u.bought()) and u.st["served"], "served from the state its prove began")
        bindir = base + "/bin"
        os.makedirs(bindir, 0o700)
        R.write_private(bindir + "/systemctl", b"#!/bin/sh\nprintf 'ActiveState=active\\nSubState=running\\n'\necho x >&2\n")
        os.chmod(bindir + "/systemctl", 0o700)
        saved, os.environ["PATH"] = os.environ.get("PATH", ""), bindir + ":" + os.environ.get("PATH", "/usr/bin:/bin")
        try:
            with under("live"):
                ok(mode_live(int(t0), h.p, h.clk) == 0, "G-LIVE, 6 of 6, over the unit's own journal")
                ok([v_ for st_ in ("lost", "none") for k_, v_ in live_checks({}, None, [{"k": "result", "status": st_}], 0)[
                    0].items() if k_.startswith("L6")] == [False, True], "an order lost since the start: FAIL")
                ok(mode_live(int(t0) - 4000, h.p, h.clk) == 4, "and FAIL over a span with too few minutes")
            with under("unit"):
                ok(mode_unit("selftest") == 0, "systemd's read of the unit")
        finally:
            os.environ["PATH"] = saved
        with under("status"):
            ok(mode_status(h.p) == 0, "its status")
        h = Host(world, now + 7200, served=False)
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep, 60) == 4 and h.reason() == "prove",
               "no press of the button: G-PROVE FAIL, a stop record")
        # Kalshi's two hosts, each by a connection of its own, opened anew where its host may have closed it
        k_, h.wires, h.fk.log = open_venue(h.p)[0], collections.Counter(), []
        n_ = k_.transport
        ok(isinstance(n_, Hosts) and (n_.read.host, n_.trade.host) == (K_READ, K_HOST) and not h.wires, "the unit's own "
           "client over Kalshi's two hosts, and no request in making it")
        n_.read.clock = n_.trade.clock = h.clk
        h.fk.kalshi = lambda method, _h, path_qs, headers, body=None, timeout=None: h.fk.log.append(
            (method, path_qs, headers, body)) or (200, {}, b"{}", None, 1)

        def ask(method, wait, warm=False):
            h.clk.sleep(wait)
            got = n_.warm() if warm else None
            n_(method, "any", "/p?q=1", [("a", "b")], b"x" if method != "GET" else None)
            return got, dict(h.wires)
        R_, T_ = K_READ, K_HOST
        ok([ask("GET", 0)[1], ask("POST", 0)[1], ask("DELETE", 19)[1]][2] == {(R_, "cold"): 1, (R_, "opened"): 1, (
            T_, "cold"): 1, (T_, "opened"): 1} and h.fk.log == [(m_, "/p?q=1", [("a", "b")], None if m_ == "GET" else b"x")
                                                               for m_ in ("GET", "POST", "DELETE")],
           "a GET to the read host, everything else to the trading host, nothing else of it changed")
        ok(ask("POST", 21)[1][T_, "opened"] == 2 and ask("POST", 3600)[1][T_, "opened"] == 3 and ask("GET", 0)[1][
            R_, "opened"] == 2, "a connection its host may have closed is opened anew, whichever host's")
        cold = h.wires[T_, "cold"], h.wires[R_, "cold"]
        ok(ask("POST", 600, True)[0] is True and ask("GET", 3, True)[0] is True and cold == (h.wires[T_, "cold"], h.wires[
            R_, "cold"]) and h.wires[T_, "opened"] == 4 and h.wires[R_, "opened"] == 3, "warmed: no request waits for one")
        h.cut.add(K_HOST)
        h.clk.sleep(60)
        ok(n_.warm() is False and fails(lambda: n_("POST", "any", "/p", []), OSError) and ask("GET", 0) and not any(
            k__[1] in ("dropped", "refused") for k__ in h.wires), "the trading host out of reach: the read host serves on")
        # the reprove: this code over the state, the open purchases and the orders of a unit that serves by another's
        h = u = held = None              # what the last flow holds is let go before the next is built
        h = Host(world, now + 1800)

        def reprove():
            before = R.read_text(h.p.state), R.read_text(h.p.orders, "")
            n_ = len([x_ for x_ in h.fk.log if x_[0] == "POST"])
            with under("reprove"):
                got = mode_reprove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep)
            now_ = R.read_text(h.p.state), R.read_text(h.p.orders, "")
            rec_ = R.load_json(R.prove_paths(h.p)[-1]) if R.prove_paths(h.p) else {}
            return got, rec_, now_[0] == before[0] and now_[1].startswith(before[1]), len(
                [x_ for x_ in h.fk.log if x_[0] == "POST"]) - n_

        def prior(passed_):
            """The one prove record this code finds: another code's, passed or failed."""
            for p_ in R.prove_paths(h.p):
                os.remove(p_)
            R.write_private(h.p.var + "/prove-1.json", json.dumps({"code_sha256": "0" * 64, "pass": passed_}).encode())
        got = reprove()
        ok(got[0] == 4 and not got[1]["G-STATE"] and got[2:] == (True, 0), "a unit never proved: no reprove, no order")
        prior(True)
        ok(reprove()[1]["G-STATE"] is False, "nor one that never served")
        prior(True)
        rc, u = h.serve(now + 7200)
        held = [o_ for o_ in u.bought() if "value" not in o_]
        h.fk.cash = Fr(1, 5)             # all but twenty cents of its money stands in purchases not settled
        ok(rc == 0 and len(held) >= 3 and not u.st.get("hold") and u.money()["risk"] > Fr("47.98"),
           "a unit that serves, its purchases open, at its ceiling: %d" % len(held))
        prior(False)
        got = reprove()
        ok(got[0] == 4 and got[1]["G-STATE"] is False and got[2:] == (True, 0), "after a prove that failed: no reprove, "
           "no order")
        prior(True)
        with under("ready"):
            was = R.read_text(h.p.state), R.read_text(h.p.orders, ""), sorted(os.listdir(h.p.var)), len(h.fk.log)
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and was[:3] == (R.read_text(
                h.p.state), R.read_text(h.p.orders, ""), sorted(os.listdir(h.p.var))) and {x_[0] for x_ in h.fk.log[
                    was[3]:]} == {"GET"}, "ready beside a unit that has served: ten cents asked, reads alone, none written")
        h.fk.cash, keep_ = Fr("0.09"), h.fk.cash
        with under("ready"):
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4, "and short of the ten cents: FAIL")
        got = reprove()
        ok(got[0] == 4 and got[1]["G-STATE"] and got[2:] == (True, 0), "short of ten cents: FAIL at G-READY, no order")
        h.fk.cash = keep_
        h.fk.down["/markets/trades"] = h.clk() + 7200
        got = reprove()
        ok(got[0] == 4 and not got[1].get("G-FEED") and got[2], "the tapes unserved: FAIL, its state as it was")
        h.fk.down.clear()
        h.fk.down["/portfolio/fills"] = h.clk() + 7200
        got = reprove()
        ok(got[0] == 4 and got[1]["G-OWN"] is False and got[1]["G-FEED"] and got[2], "its fills unserved: FAIL, its state "
           "as it was")
        h.fk.down.clear()
        h.refuse.add(K_READ)
        got = reprove()
        h.refuse.clear()
        wires.remove(h.wires)            # its refusals are this check's
        ok(got[0] == 4 and got[2:] == (True, 0), "the read host refusing every read: FAIL at G-READY, no order, its "
           "state kept")
        prior(True)
        got = reprove()
        o = u.bought()[-1]
        ok(got[0] == 0 and all(got[1][g_] for g_ in REPROVE) and got[1]["prior"] == ["0" * 64] and got[2:] == (True, 2) and
           got[1]["warm"] and got[1]["own"]["ticker"] == o["ticker"] and got[1]["own"]["fill"] == o["fill"] and
           h.reason() is None and got[1]["ready"]["R3 the main account's cash on shard 0 at least 0,1 USD"],
           "G-REPROVE, 8 of 8: two orders, its state kept, a unit at its ceiling")
        ok(reprove()[0] == 0 and len(R.prove_paths(h.p)) == 2, "proved once for its code")
        h = u = held = o = got = None
        h = Host(world, now + 1800, cash=Fr(400))
        h.put({"ceil": "400"})
        prior(True)
        rc, u = h.serve(now + 5400)
        before, t0 = bought(u), h.clk()
        ok(reprove()[0] == 0, "a reprove between two runs of the unit")
        t1 = h.clk()
        rc, u = h.serve(now + 9000)
        want = replayed(world, now + 2400, now + 8900)
        same = {k_: v_ for k_, v_ in want.items() if not t0 - 60 <= v_[0] <= t1 + 300}
        ok(rc == 0 and before.items() <= bought(u).items() and len(before) >= 20 and len(bought(u)) - len(before) >= 5 and
           same.items() <= bought(u).items() and set(bought(u)) <= set(replayed(world, 0, now + 9100)) and u.st["ceil"] ==
           "400" and [x_["kind"] for x_ in u.orders.values()].count("prove") == 1 and all(x_["kind"] == "rule" for x_ in
           u.bought()), "served on from its own state, its purchases the replay's: %d and %d" % (
               len(before), len(bought(u))))
        ok(max(e_["s"] for e_ in h.events("minute") if e_["n"]) < 0.25, "a whole minute's books read on a connection open")
        ok(len(wires) > 30 and not [k_ for w_ in wires for k_ in w_ if k_[1] in ("refused", "dropped") or k_ == (
            K_HOST, "cold")], "every flow: no read asked of the trading host, no order of the read host, none on a "
           "connection its host had closed, each order on one opened before it")
        globals()["PROVE_TRIES"] = keep
        with under("host"):
            ok(len(assert_kalshi_host()[1]) == 5, "KH read under its own policy")
    finally:
        HOOK_PATHS[0] = P
        for d, sub, files in os.walk(base, topdown=False):
            for x_ in files:
                os.remove(os.path.join(d, x_))
            os.rmdir(d)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], R.peak_line()))
    return 0

# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("GF1 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    run = {"serve": mode_serve, "host": mode_host, "ready": mode_ready, "prove": mode_prove, "reprove": mode_reprove,
           "clear-stop": clear_stop, "status": mode_status, "selftest": mode_selftest, "unit": mode_unit,
           "live": mode_live}.get(mode)
    try:
        if run is None or len(argv) != (3 if mode in ("unit", "live") else 2):
            out("usage: gf1-bot.py serve|host|ready|prove|reprove|clear-stop|status|unit LABEL|live SINCE|selftest")
            return 2
        return run(*argv[2:])
    finally:
        out("END %s; %s" % (mode, R.peak_line()))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```

## Appendix B — `research/tz86-gf1-read-host.py`, the run's instrument, byte for byte

```python file=research/tz86-gf1-read-host.py
#!/usr/bin/env python3
"""TZ-86 - the run that puts GF1's second version in its first's place on the Kalshi host: TZ-79's committed instrument,
by its SHA-256, pointed at this run. The unit's own modes prove it and read it live (engine/gf1-bot.py); B-DEPLOY
installs it.

On the capture host, from /root/tz86-work, over TZ-56a's committed instrument, which TZ-79's loads by its SHA-256:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-86
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
On the Kalshi host, from /root/tz86-work there, under /usr/bin/python3, standard library alone:
    studio          a report, exit 0 whatever it reads: the room on `/`, the memory, each unit's state, WX2's among
                    them, and G-STUDIO by TZ-72's committed reader
On both:
    selftest        TZ-79's own checks, with this run's paths and units; on the capture host TZ-56a's after them

Written for CryptoTZ/TZ-86-gf1-read-host.md. The TZ is the specification.
"""

import hashlib
import os
import sys
import types

if not __debug__:
    sys.stderr.write("tz86: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz86-work"
T79 = ("tz79-gf1-unit.py", "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")
UA = "btc-5m-twap-tz86"
SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
       "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json", "RELEASE_NOTES": WORK +
       "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-86-gf1-read-host", "UA": UA, "HEADERS": {
           "User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}, "MAP_REVISION": "2026-12-24-c",
       "MAP_ROWS": {"frozen": 116, "tracked": 2, "reported": 1}, "NUMBER": "TZ-86-", "OWN_TZ":
       "CryptoTZ/TZ-86-gf1-read-host.md", "ST_ROOT": WORK + "/selftest-k0"}


def pointed():
    """TZ-79's instrument from its committed bytes, its paths, its identity and its units this run's."""
    path = os.path.join(HERE, T79[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T79[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, T79[1])
    mod = types.ModuleType("tz79")
    mod.__file__ = path
    exec(compile(raw, path, "exec"), mod.__dict__)
    assert set(SET) < set(mod.K0_SET), sorted(set(SET) - set(mod.K0_SET))
    mod.WORK, mod.UNITS, mod.K0_SET = WORK, mod.UNITS + ("wx2-bot.service",), dict(mod.K0_SET, **SET)
    return mod


if __name__ == "__main__":
    t79 = pointed()
    try:
        sys.exit(t79.main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        t79.out("ASSERT %s" % exc)
        sys.exit(1)
```

## Appendix C — `b-deploy.sh`, B-DEPLOY, on the Kalshi host's work tree alone, byte for byte

```bash file=b-deploy.sh
#!/bin/bash
# TZ-86 B-DEPLOY - GF1's second version in its first's place on the Kalshi host, one sequence, each step gated on the
# one before it: KH and the staged bytes; the unit enabled and no stop record standing; G-READY by the second version's
# own code beside the first, which trades on until it reads PASS; the first stopped by systemd; G-REPROVE over the
# unit's own state, from the work tree; the second installed byte for byte, its five frozen files and its unit file
# unchanged; its start, G-UNIT read 20 s after its start line. A FAIL once the first is stopped is G-RESTORE: the
# first's bytes put back and the unit started again by them. Started by the Executor or by the Boss with the same line,
# under systemd-run, so that no dropped connection ends it (TZ-86 section 3.2); its log is
# /root/tz86-work/logs/60-deploy.log. With the word `restore` it is G-RESTORE alone (section 3.4). Its last line is
# `B-DEPLOY END exit=N`: 0 the second version runs, 1 a FAIL, 5 HOLD - nothing touched, 6 the second ran already.
exec >>/root/tz86-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz86-work
SVC=/root/gf1-bot-svc
VAR=/var/lib/gf1-bot
PY=/usr/bin/python3
UNIT=gf1-bot.service
V1="00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc"
V2="8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf"
KEPT="bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  km1-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  tz78-gf0-gas-follow.py
013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2  gf1-bot.service"
STOPPED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
stage() { (cd "$W/engine" && "$PY" -B "$W/engine/gf1-bot.py" "$@"); }
sum() { sha256sum "$1" 2>/dev/null | cut -c1-64; }
reason() { if [ -e "$VAR/stop.json" ]; then "$PY" -I -B -c 'import json, sys
print(json.load(open(sys.argv[1])).get("reason"))' "$VAR/stop.json"; else echo none; fi; }
starts() { grep -c 'SERVE start: ' "$VAR/service.log"; }
end() { say "END exit=$1"; exit "$1"; }
run_unit() {                             # started, its start line waited for, six minutes at most, and read 20 s after
    local n
    n=$(starts)
    systemctl reset-failed "$UNIT" 2>/dev/null
    say "since=$(date -u +%s)"
    systemctl start "$UNIT" || return 1
    for _ in $(seq 1 36); do
        sleep 10
        [ "$(starts)" -gt "$n" ] || [ "$(prop ActiveState)" = failed ] && break
    done
    sleep 20
    say "read: $(props)its stop record: $(reason); its memory.low: \
$(cat /sys/fs/cgroup/system.slice/gf1-bot.service/memory.low 2>/dev/null || echo unread)"
    [ "$(starts)" -gt "$n" ] && [ "$(prop ActiveState)" = active ] && [ "$(prop SubState)" = running ] &&
        [ "$(prop UnitFileState)" = enabled ] && [ "$(prop NRestarts)" = 0 ]
}
restore() {
    systemctl stop "$UNIT"
    say "G-RESTORE: the unit stopped, exit=$?: $(props)"
    install -m 0600 -o root -g root "$W/v1/gf1-bot.py" "$SVC/gf1-bot.py"
    [ "$(sum "$SVC/gf1-bot.py")" = "$V1" ] || { say "G-RESTORE FAIL: the first version's bytes"; return 1; }
    if [ "$(reason)" != none ]; then
        say "G-RESTORE PASS: the first version's bytes back; its stop record $(reason) keeps GF1 stopped"
        return 0
    fi
    if run_unit; then say "G-RESTORE PASS: GF1 runs on by its first version"; else say "G-RESTORE FAIL: $(props)"
        tail -n 5 "$VAR/service.log"; return 1; fi
}
fail() {
    say "FAIL at $1"
    [ "$STOPPED" = 1 ] && restore
    end 1
}

say "BEGIN pid $$ ${1:-deploy}"
stage host || fail "KH: not the Kalshi host"
[ "$(sum "$W/engine/gf1-bot.py")" = "$V2" ] || fail "the staged bytes of the second version"
[ "$(sum "$W/v1/gf1-bot.py")" = "$V1" ] || fail "the staged bytes of the first version"
(cd "$SVC" && printf '%s\n' "$KEPT" | sha256sum -c -) || fail "the frozen files and the unit file GF1 runs by"
cmp "$SVC/$UNIT" "/etc/systemd/system/$UNIT" || fail "the unit file systemd reads"
say "GF1 before: $(props)its code $(sum "$SVC/gf1-bot.py" | cut -c1-8); its stop record: $(reason)"
if [ "${1:-deploy}" = restore ]; then
    [ "$(sum "$SVC/gf1-bot.py")" = "$V2" ] || { say "HOLD: the second version is not installed"; end 5; }
    restore || end 1
    end 0
fi

# -- 1. Whether there is anything to do, and whether GF1 may be touched at all -----------------------------------------
NOW=$(sum "$SVC/gf1-bot.py")
[ "$NOW" = "$V2" ] && [ "$(prop ActiveState)" = active ] && { say "the second version runs already"; end 6; }
[ "$NOW" = "$V1" ] || [ "$NOW" = "$V2" ] || fail "GF1's code: neither version"
[ "$(reason)" = none ] || { say "HOLD: a stop record stands; nothing touched"; end 5; }
[ "$(prop UnitFileState)" = enabled ] || { say "HOLD: GF1's unit is not enabled; nothing touched"; end 5; }

# -- 2. G-READY, the second version's own reads by Kalshi's two hosts, beside the first, which trades on ---------------
stage ready || fail "G-READY"

# -- 3. The first version stopped by systemd ---------------------------------------------------------------------------
STOPPED=1
systemctl stop "$UNIT" || fail "the first version's stop"
say "GF1 stopped: $(props)"
case "$(prop ActiveState)" in inactive|failed) ;; *) fail "the first version's stop, read" ;; esac

# -- 4. G-REPROVE, once for this code, over the unit's own state: from the work tree, so that no unproved code is installed --
say "G-REPROVE: every open gas market's trades read, GF1's own last purchase found, a hundredth of a contract bought, a \
bid nothing meets"
stage reprove || fail "G-REPROVE"

# -- 5. The second version's bytes in the first's place, and G-UNIT ----------------------------------------------------
install -m 0600 -o root -g root "$W/engine/gf1-bot.py" "$SVC/gf1-bot.py" || fail "install: gf1-bot.py"
[ "$(sum "$SVC/gf1-bot.py")" = "$V2" ] || fail "install: the installed bytes"
run_unit || fail "G-UNIT"
(cd "$SVC" && "$PY" -B "$SVC/gf1-bot.py" unit start)
say "G-UNIT PASS: GF1's second version runs"
end 0
```
