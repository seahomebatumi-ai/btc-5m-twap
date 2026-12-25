# TZ-89 — TE1's unit, live in KM1's place: Kalshi's daily market of Truflation's electric-vehicle index bought by the metals' public prices, up to ten contracts a purchase, from subaccount 1

**Canonical filename:** `TZ-89-te1-unit.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection). An
order path on the Boss's money, two hosts.

**Required System Map revision:** `2026-12-25-b`, which ships with this TZ in one upload.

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
table's rows of `engine/gf1-bot.py`, `engine/k2-bot.py`, `engine/km1-bot.py`, `research/tz79-gf1-unit.py`,
`research/tz84-live-records.py` and `research/tz88-te0-truev.py`, the units on the Kalshi host and the trees there; §6, its
rows of the capture host, of the Kalshi host and its identity, of Kalshi's Trade API, its hosts, its subaccounts and keys,
and of `git remote`, `disk`, `memory`, `process supervision`, `sandbox limit — destructive actions` and `harness —
background output`; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 174, 176, 212, 219 to 221, 228, 233,
254, 264, 270, 271, 290, 293, 294, 298 and 301 to 305; §9, the rows O7, O9, O14 and O21.

**Host gates:** §0.3, the capture host, where the Executor runs; §0.6, the Kalshi host, reached as `kalshi-host`.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, by Appendix A's modes `ready`, `prove` and
`serve`, the last by systemd:

- to Kalshi's Trade API — `external-api-read.kalshi.com` for every read, `external-api.kalshi.com` for every order — signed
  by the key KM1 trades by, `/etc/kalshi-bot/km1/ed25519.key`, which Kalshi restricts to subaccount `1`; **of orders, the
  prove's two — `0.01` contract bought at an ask, and ten contracts bid for at one cent, which meet nothing — and the
  unit's own by its rule**, immediate or cancel, on subaccount `1`;
- to Binance's public market data of its perpetual futures, `GET https://fapi.binance.com/fapi/v1/klines` for
  `COPPERUSDT`, `XPTUSDT` and `XPDUSDT`, anonymously, some three a minute;
- to Telegram's Bot API, KM1's bot in its pinned chat, which becomes TE1's: `getMe`, `getUpdates` and `sendMessage`;
- **of KM1, its end:** `systemctl disable --now km1-bot.service`, which KM1's own code answers by cancelling every order it
  has resting on subaccount `1` and telling the Boss; its stop record; and `systemctl disable --now kalshi-attest.timer`.

From the capture host: `git` and `gh` for the branch and its pull request; `ssh` with the Kalshi host; and one run of
`live-records.service`, whose requests are TZ-84's. Nothing else, of either host.

**Money.** Under one cent in the prove. From the start, TE1's own purchases: up to ten contracts each, never more than
stand at the ask, under a ceiling of `50` USD of money out and not back, from what KM1 leaves on subaccount `1` —
`40.02` USD in cash at 00:41 UTC on 2026-12-25, and some `9` more as its last bets settle — **and it stops itself for
good once its settled purchases have lost `25` USD, or stand `40` under the highest they have stood.** No transfer, no
deposit, no key made, changed or deleted; nothing of GF1's money, which is the main account's.

**When:** from 01:20 UTC on a Monday to 03:29 UTC on the Saturday after — 05:20 on Monday to 07:29 on Saturday in Batumi —
while an event of the market is open: the prove reads and buys on it; §0.0 reads the clock. About an hour of the session's
wall clock, most of it waits. **No step is the Boss's** between his `EXECUTE` and the report. The bot of KM1's chat will
tell him that KM1 was switched off, that TE1 is being checked, and, minutes later, that TE1 runs.

**What this TZ is.** The step TZ-88 §1.6 fixed before its data for this reading: TE0 read EARN on seventy dates no one had
read, its units since October above one cent (map §7 item 303). It ends KM1, puts one new unit in its place, proves its
whole request path, starts it, reads it twenty minutes later, adds its record to the public ones, and keeps the package
manager from starting the two robots that trade. **GF1 runs on beside it, untouched.**

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
now = int(time.time()); week = (now - 4 * 86400) % 604800
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open("/root/btc-5m-twap/SYSTEM-MAP.md", encoding="utf-8") as fh:
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", fh.read(), re.M)
why = []
if rev != ["2026-12-25-b"]:
    why.append("MAP")
if not os.path.exists("/root/btc-5m-twap/research/tz88-te0-truev.py"):
    why.append("MERGE")
if not 4800 <= week <= 444540:
    why.append("CLOCK")
if os.path.exists("/root/tz85-work"):
    why.append("TZ-85")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%a %Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень
ту, что пришла с ТЗ-89, и снова отправьте EXECUTE TZ-89.»; `MERGE` — «Сначала слейте на GitHub pull request №87, затем
снова отправьте EXECUTE TZ-89.»; `CLOCK` — «Рынок индекса закрыт на выходные: отправьте EXECUTE TZ-89 в понедельник после
05:20 по Батуми.»; `TZ-85` — «Сначала должно закончиться ТЗ-85: отправьте EXECUTE TZ-89 после его отчёта.»; `ROOM` — «На
сервере сейчас мало места или памяти: отправьте EXECUTE TZ-89 через час.» Then:

```
mkdir /root/tz89-work /root/tz89-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz89-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): a block this text calls a background command is run
as one, with the harness's longest limit, `7,200,000` ms, its log read until its last line.

### 0.1 The five appendices and the files beside them, staged

Extract Appendices A to E from this TZ as the primary checkout carries it, and copy beside them the committed files they
load, with this script, verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz89-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
OWN = {"engine/te1-bot.py": "b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e",
       "deploy/systemd/te1-bot.service": "dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897",
       "research/tz89-te1-unit.py": "022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0",
       "b-deploy.sh": "0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b",
       "records.patch": "245327980fe2797872b63ccf4becdad48cc18069bae0d25832ddf790c543934b"}
T56 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"
COPY = {"engine/k2-bot.py": ("engine/k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
        "engine/km1-bot.py": ("engine/km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
        "engine/gf1-bot.py": ("engine/gf1-bot.py", "8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf"),
        "engine/tz56-k0-favourite.py": ("research/tz56-k0-favourite.py", T56),
        "engine/tz58-kalshi-host.py": ("research/tz58-kalshi-host.py",
                                       "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
        "engine/tz78-gf0-gas-follow.py": ("research/tz78-gf0-gas-follow.py",
                                          "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c"),
        "engine/tz88-te0-truev.py": ("research/tz88-te0-truev.py",
                                     "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0"),
        "research/tz56-k0-favourite.py": ("research/tz56-k0-favourite.py", T56),
        "research/tz72-km1-v3.py": ("research/tz72-km1-v3.py",
                                    "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34"),
        "research/tz79-gf1-unit.py": ("research/tz79-gf1-unit.py",
                                      "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")}
with open(REPO + "CryptoTZ/TZ-89-te1-unit.md", encoding="utf-8") as fh:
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
found["engine/te1-bot.service"], want["engine/te1-bot.service"] = found["deploy/systemd/te1-bot.service"], want[
    "deploy/systemd/te1-bot.service"]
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
| `engine/te1-bot.py` | A | 1,985 | 122,430 | `b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e` |
| `deploy/systemd/te1-bot.service` | B | 33 | 1,443 | `dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897` |
| `research/tz89-te1-unit.py` | C | 62 | 2,988 | `022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0` |
| `b-deploy.sh` | D | 141 | 8,459 | `0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b` |
| `records.patch` | E | 91 | 6,814 | `245327980fe2797872b63ccf4becdad48cc18069bae0d25832ddf790c543934b` |
| `research/tz84-live-records.py`, Appendix E applied | — | 1,175 | 60,411 | `c1361681aebb9be4c9acf0ed20b8f6b6c40ee945da8b8fe2f1dfa6869bf2eb9c` |

Sixteen lines, or BLOCKED. **This table is the one place the files' lines, bytes and hashes are written**, beside the
script that checks them, Appendix D, which names the first two, and §3.1's read of the last; the others are map §0's rows.
**`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz89-work/stage/research/tz89-te1-unit.py`, and **`I`** the
same of `/root/tz89-work/wt/`, the committed instrument, from §3.1 on; each run from `/root/tz89-work`, which every mode
asserts.

**The instrument's self-test, before its first use here** (CANON PART VI, its eighth rule): `I0 selftest` into
`logs/01-selftest.log` — **`SELFTEST PASS: 4 checks`**, TZ-79's own, then TZ-56a's **`SELFTEST PASS: 67 of 67 checks`** —
or BLOCKED; `fingerprint` and `number` wait for it.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-25-b`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **122** rows — **119** `frozen`, each asserted equal in lines, bytes and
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
echo "$S" | tee /root/tz89-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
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

**The Kalshi host**, by TE1's own floors at the start of `ready`, `prove` and `serve` (`floors`), GF1's and unchanged:

- **memory: `201,432,000` bytes available** — `2 × ⌈84,000,000 × 1.199⌉`, `84,000,000` above every mode's peak in the
  Architect's runs, the self-test's `73,850,880` the highest. `ready` is read while KM1 still runs, whose `MemoryMax` is
  `192` MB; with GF1 and KM1 running the host had `414,273,536` available on 2026-12-24 (map §7 item 298), and KM1's end
  frees more than TE1 takes;
- **the room on `/`: `2,247,483,648` bytes** — GF1's floor. This run writes under `2,000,000` bytes there, and TE1's journal
  some `270,000` bytes a day.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-89*' 'refs/tags/tz-89*'; echo "refs exit=$?"
```

### 0.6 The Kalshi host — its access, its identity, its logins, this run's files on it, and TE1's reads

Into `logs/06-access.log`:

```
K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; }
K true; echo "access exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh-keygen -lF kalshi-host
K 'hostname -s; id -un; test -e /root/tz89-work; echo "/root/tz89-work exit=$?"; command -v systemd-run cmp install perl; echo "tools exit=$?"; sha256sum /root/gf1-bot-svc/gf1-bot.py /root/km1-bot-svc/km1-bot.py /root/km1-bot-svc/k2-bot.py; ls /root/te1-bot-svc /var/lib/te1-bot 2>/dev/null | wc -l; systemctl show gf1-bot.service km1-bot.service wx2-bot.service kalshi-attest.timer -p Id -p ActiveState -p UnitFileState -p NRestarts -p MainPID'
K 'mkdir -p -m 0700 /root/tz89-work/logs'; echo "mkdir exit=$?"
(cd /root/tz89-work/stage && tar -cf - engine b-deploy.sh -C research tz89-te1-unit.py tz79-gf1-unit.py tz72-km1-v3.py) | K 'tar -C /root/tz89-work -xf -'; echo "copy exit=$?"
K 'cd /root/tz89-work && sha256sum engine/* b-deploy.sh tz89-te1-unit.py tz79-gf1-unit.py tz72-km1-v3.py'
K 'cd /root/tz89-work/engine && /usr/bin/python3 -B te1-bot.py host'; echo "KH exit=$?"
```

**`access exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned host key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types beside it allowed; `root`; `/root/tz89-work
exit=1`; `tools exit=0`; the three files at §0.1's hashes of `engine/gf1-bot.py`, `engine/km1-bot.py` and
`engine/k2-bot.py`; `mkdir exit=0`, `copy exit=0` and the thirteen files at §0.1's hashes; `KH PASS: 5 of 5` and `KH
exit=0`** — TE1's read of the host's identity (`mode_host`). Anything else is BLOCKED. The count of files of TE1's, `0` at
a first run, and the units' states are read here and gate nothing.

**G-LOGINS** (map §7 items 212 and 220), into `logs/06-logins.log`, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/km1-bot-svc && nice -n 19 /usr/bin/python3 -B k2-bot.py logins' >> /root/tz89-work/logs/06-logins.log 2>&1; echo "logins exit=$?" >> /root/tz89-work/logs/06-logins.log; echo "sessions of another address but the Boss's own of 2026-11-28: $(grep 'ANOTHER ADDRESS$' /root/tz89-work/logs/06-logins.log | grep -c -v 'SESSION root on pts/0 at 2026-11-28T15:07:04Z: ANOTHER ADDRESS$')" >> /root/tz89-work/logs/06-logins.log
```

K2's `mode_logins`, from the copy of K2's file KM1 loads, its hash read above. **`L2`, `L3`, `L4` and `L5`, each `PASS`,
go on**; `L1` — the journal still holding the boot's first minute — decides nothing. **Where `L1` reads `FAIL`, `L3` may
read `FAIL` with it and the run goes on, only where the last line counts `0`** (map §7 item 264 (5)). **Any other `FAIL`
of the four is BLOCKED**, and the report tells the Boss first of all to delete the keys `k1-stockholm` and `km1-stockholm`
in his Kalshi account at once, and which login failed, by its instant.

**The host read, TE1's self-test there, and G-READY's first read**, a background command:

```
Q() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; }; cd /root/tz89-work/logs; Q 'cd /root/tz89-work && /usr/bin/python3 -I -B tz89-te1-unit.py selftest && /usr/bin/python3 -I -B tz89-te1-unit.py studio' >> 06-studio.log 2>&1; echo "studio exit=$?" >> 06-studio.log; Q 'cd /root/tz89-work/engine && systemd-run --scope --quiet -p MemoryMax=128M -p MemorySwapMax=0 nice -n 19 /usr/bin/python3 -B te1-bot.py selftest' >> 06-te1-selftest.log 2>&1; echo "te1 selftest exit=$?" >> 06-te1-selftest.log; Q 'cd /root/tz89-work/engine && /usr/bin/python3 -B te1-bot.py ready' >> 06-ready.log 2>&1; echo "ready exit=$?" >> 06-ready.log
```

**`SELFTEST PASS: 4 checks` and `studio exit=0`; `SELFTEST PASS: 105 checks` and `te1 selftest exit=0`; `G-READY PASS: 9
of 9` and `ready exit=0`**, or BLOCKED, but as §1.7 says of `R1`, `R3`, `R6` and `R7`. `studio` reads the room, the memory, the
units' states and G-STUDIO — map §7 item 233's conditions, a report: each condition that fails goes into the report's §6
for the Boss to give the studio's architect. The self-test runs in a tree of its own, which it removes, in a scope whose
memory is its unit's; no request leaves the host. **`ready` writes and says nothing, and reads beside KM1**: whether this
host is served Binance's prices is known here, before a branch exists or a unit is touched.

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's, but where another file is named.

### 1.1 Fixed before this TZ, and unchanged by it

**The rule is TE0's** (TZ-88 §1.2; map §7 item 301), and TZ-88's own code decides every purchase. The index is a formula
over the prices of six metals, copper three fifths of it, read at 17:00 in New York; its last value public, moved by what
Binance's perpetuals of copper, platinum and palladium did since it was read — by `0.65`, `0.05` and `0.05` — gives each of
the day's fifteen strikes its chance; a side whose ask, in `[0.05, 0.95]`, stands `0.08` or more under its chance after the
taker's fee at two whole minutes running is bought at the second's ask, once a market and side, and held to settlement.
**TE0 read EARN** on `70` dates no one had read: `513` purchases, `392` won, `+16.2` cents a contract by dates, t `7.74`
against `2.93`; since 2026-10-01 `+11.5` cents by dates on `16` units (map §7 item 303). **What an EARN there opens was
fixed with it** (TZ-88 §1.6): this unit, ten contracts a purchase at most and never more than the ask shows, on KM1's
subaccount, key, chat and money, KM1 ended first.

### 1.2 How the unit follows it

| step | what the unit does |
|---|---|
| **the events** (`feed`), every `30` s | Kalshi's listing of the series whole, in one read: the events that trade and those that closed in twelve days — their fifteen markets, the calendar the rule counts trading days by, and every value published, from sixty seconds after its settlement |
| **the prices** (`Metals`) | at each whole minute the closing price of each metal's last one-minute candle — what Binance's archive, which TE0 read, keeps of that minute — and once a date the price at the index's last reading |
| **a whole minute** (`minute`) | TZ-88's `forecast` for each event open; in one read the books of its markets; both sides of each by TZ-88's `edges`, and, where the minute before held the edge too, by its `purchase` |
| **a purchase** (`buy`) | one immediate-or-cancel order at that ask, the most that a dollar earns first where there are several, its line written before it is sent |
| **the ledger** (GF1's `ledger_cycle`), every `60` s | its own fills by its orders' ids, its markets' results, the subaccount's cash; its two limits; its reading |

**The order path, the ledger, the holds, the stops, the loop and the connections are GF1's own code**, taken from its
committed file by its SHA-256 — the bytes that trade on this host since 2026-12-24: every read to Kalshi's read host, every
order to its trading host on a connection opened within `20` s, an answer lost looked up and never sent again.

**Where it departs from TE0's replay, by necessity:** the ask is the book's a second after the minute, where the replay
read the candle's close; **the ask is the price at which a whole contract stands**, the smaller offers better than it
counted with it; an order that met nothing leaves its side free for the next minute; a minute read more than `10` s late, or
without the metals' prices, is passed over, and the two minutes running begin again. **And three guards the dates read never
met:** a metal without one trade in fifteen minutes has no price — at the `1,031` purchases whose minutes are held, copper
had traded within five; a forecast a tenth or more from the middle strike is not believed, `0.052` the farthest of `145`
dates — a value misprinted would else buy every strike; and the series on another fee is not traded.

### 1.3 Its money, its size and its loss limit

**The size: as many whole contracts as stand at the ask, ten at most** — TZ-88 §1.6's — and no more than the money left pays
for. On 2026-12-24's evening some `100` stood there.

**The ceiling is `50` USD, KM1's own limit:** the settled loss and everything bought and not settled, every order of no
known end at its most, never pass it (`money`, `buy`); beside it the cash Kalshi shows on the subaccount. What the unit
earns stays in and is traded with. **A market bought on both sides is closed, and Kalshi pays the pair's dollar at once**
[its help page, read 2026-12-25: netting always happens in one market]: the rule did so in `48` of `198` markets since
October, and the unit counts that dollar as back (`held`). At ten contracts the rule laid out `25` USD a date since October
and `70` at its heaviest, two dates' purchases standing together until the first is paid.

**The loss limit is `25` USD of settled purchases, half of the money entrusted to it** — GF1's and WX2's is `20`. Run over
the read dates at ten contracts and `49` USD of money, from each of the `140` dates a start could have fallen on, the
settled result never stood deeper than `16.44` USD below its start; a rule that kept half of what was read would meet
`25` within forty dates with a chance of `0.06`, `20` with one of `0.10`; one that kept nothing, `0.63` [modelled: the
dates since October drawn again]. **And a second, which no unit of ours has had: a settled result `40` USD under the
highest it has stood stops it too** (`check`), so that what it earns is not given back by a rule that has stopped working.
Its deepest fall over the dates read is the same `16.44`; were the rule, after thirty dates that earned as read, to lose
half as much a date, fifty dates later `174` of the `210` USD made would be kept, by the first limit alone `45`
[modelled]. **What a day may cost:** the worst date read lost `14.19` USD at ten contracts. Kalshi settles an event's
fifteen markets at one instant, on all `153` events read, so both limits are judged on whole dates.

**What it may make, at ten contracts a purchase, were every ask as displayed** [the read dates of both halves, in sample for
the even ones]: `7.0` USD a date since October, `9.5` since November, `8.6` in December — `9` of `53` dates below zero —
and `6.8` to `7.5` in December on the `40` to `49` USD it starts with.

### 1.4 KM1 ends

**KM1 is switched off after G-READY has read PASS, and stays off whatever follows** — the decision of TZ-88 §1.6, which
brought it forward from 2027-01-02 (map §7 items 293 (5) and 301): `4,716` settled bets for `−1.12` USD by 18:00 UTC on
2026-12-24, its reading UNDECIDABLE at `1,700` units. Its own stop cancels every order it has resting and reads them
gone; a stop record keeps it from a start by hand; what it has bought is held to settlement, and Kalshi pays it onto the
subaccount, where TE1 trades with it. The reader of the Boss's location attestation served KM1 alone and goes with it:
**no attestation is asked of him any more** — this market needs none.

### 1.5 Its reading — the looks fixed now, before its first fill

**A unit is a date on which TE1's own purchases number three or more**, every one settled: the mean of their money a
contract, by Kalshi's record of the fills. The units are taken in the order of their dates, up to the first with a market
open, a purchase unsettled or an order of no known end (GF1's `units`). **At `10`, `20`, `30` and `40` units, once each**,
TZ-78's `look_reading`, one-sided at `1/1600` a look, so that the four read a wrong EARN, or a wrong NO EARN, in at most
`1` of `400`, in the t-test's own model:

| units | critical t | power of EARN by then, the mean over its deviation `0.45`, half of what was read | `0.6` | `0.9`, the dates since October | `1.07`, TE0's |
|---|---|---|---|---|---|
| `10` | `4.6224474005126164877` | `0.02` | `0.04` | `0.13` | `0.23` |
| `20` | `3.7856672364941185137` | `0.08` | `0.20` | `0.61` | `0.82` |
| `30` | `3.5752857116594305788` | `0.18` | `0.43` | `0.90` | `0.98` |
| `40` | `3.4799244033207615844` | `0.32` | `0.65` | `0.98` | `1.00` |

[modelled: 2,000,000 draws of normal date means]. Some four dates in five make a unit: `10` about the middle of January,
`20` about the beginning of February, `30` about its end, `40` about the middle of March. **EARN** — told to the Boss,
the unit runs on, and the next step is a scale-up, sized from the depth recorded at every purchase, its size the Boss's;
its TZ first re-derives the reading from the public records. **NO EARN** — the unit stops itself, and the route closes.
**UNDECIDABLE at `40`** — the unit runs on, no more looks, and the Architect decides on its records. **No look, no
figure of a report and no audit changes its rule, its size or its limits before then.**

### 1.6 What stops it, what holds it, and what the Boss reads

**GF1's stops and holds** (TZ-79 §1.5), with this unit's limits: it stops for good on «Стоп», on a settled loss of `25`
USD, on a settled result `40` USD under the highest it has stood, on NO EARN and on a fill that is not what its order
asked; it holds, and goes on by itself, while Kalshi refuses its key or its orders or leaves its reads unserved, while
the host's clock is off or `/` under its floor. **Without the metals' prices it buys nothing and says so once a day**;
short of money, at its ceiling, on another fee or on a forecast it does not believe, the same. **«Стоп», «Статус» and
«Сделки» are KM1's own buttons in KM1's own chat**, which has answered him since 2026-12-06, read here by GF1's own
code, whose stop he proved on 2026-12-21: no drill of the button is asked of him again. Its results come at 06:00, 12:00
and 18:00 UTC — 10:00, 16:00 and 22:00 in Batumi — without a sound. *Kalshi's app shows the main account alone, so TE1's
trades are read in its chat, by «Сделки».*

### 1.7 The outcomes of this run, fixed before it

| what is read | what follows |
|---|---|
| a §0 gate FAILs, §0.6's `ready` among them | **BLOCKED**: nothing installed, KM1 runs on. **Where `R7` FAILs on a status — `metals` in its `ACCOUNT` line naming `451` or `403`** — Binance does not serve this host: the report's first line says so with the words it answered, and the Architect finds another way to the same prices |
| a `ready` whose FAILs are `R1`, `R3`, `R6`, or `R7` on anything but a status, `R8` with them or not | trading paused, KM1's bets holding the cash, no event open, or a metal without a trade in fifteen minutes: that block again, `sleep 1800 &&` before it, twice at most; then BLOCKED before §3.1, and after it the report quotes the FAIL |
| `B-DEPLOY END exit=0` | TE1 runs, KM1 has ended; G-LIVE twenty minutes after its start |
| `exit=1` before KM1's stop | KM1 runs on; what was installed stays, its unit disabled; the report quotes the FAIL and the lines before it |
| `exit=1` at G-PROVE, `books [0, 0]`, `G-BUY FAIL` or `G-LOOK FAIL` its first FAIL | no strike is quoted on both sides, the ask was gone, or a minute's prices came late: the block again, `sleep 1800 &&` before it, twice at most; KM1 stays ended |
| `exit=1`, any other, after KM1's stop | TE1 is not started, or was stopped again, `disable --now`; KM1 stays ended, its bets held; **the report's first line**, and to the Boss at once, in Russian: «KM1 завершён, а новый бот пока не запущен: купленное держится до расчёта, новых покупок нет. Причина — в отчёте, архитектор даст следующий шаг.» |
| `exit=6` | TE1 has served already: nothing touched, G-LIVE is read, the report says what stands |
| G-LIVE FAILs, but `L5` alone | **B-STOP** (§3.4): TE1 stopped and disabled, its purchases held; the report names the check |
| G-LIVE FAILs, `L5` alone | a hold, a state that ends by itself: TE1 is left as it runs, and the report names its ground |
| `G-NEEDRESTART FAIL` or `G-RECORDS FAIL` | TE1 runs all the same; the report quotes the lines |

### 1.8 What this run cannot say

**Whether the size it orders is there when its order comes, and whether the maker goes on being slow** once ten contracts
at a time are taken from him: its own fills say both, day by day, and at every audit the rule's whole day, read from the
public quotes, stands beside its own and decides nothing.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/te1-bot.py`, `deploy/systemd/te1-bot.service` and `research/tz89-te1-unit.py`, new, byte for byte Appendices A, B
   and C, and `research/tz84-live-records.py`, changed by Appendix E alone, on branch `tz-89-te1-unit`, then a pull request.
   Not merged by the Executor.
2. `CryptoReports/TZ-89-te1-unit-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and the
   exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request; by `live-records.service`, as every day, TE1's first asset
and the ledger's in the Release `live-records-<month>`.

**The capture host.** *Written:* `/root/tz89-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report; the session's
scratchpad, §9's two logs; **`/root/live-records-svc/tz84-live-records.py`, replaced, and by that service's one run its own
record under `/var/lib/live-records/`.** *Removed, under §3.3 and §9 alone:* `/root/tz89-work/` with its worktree, and the
directories `I scratch` names earlier.

**The Kalshi host.** *Written and removed by §9:* `/root/tz89-work/**`; the self-tests' trees, by themselves. *Made by
B-DEPLOY:* `/root/te1-bot-svc/`, `0700`, its nine files `0600`; `/var/lib/te1-bot/`, `0700`, where TE1 keeps its own record
from its prove on; `/etc/systemd/system/te1-bot.service`, `0644`; **`/var/lib/km1-bot/stop.json`**, by exclusive create;
**`/etc/needrestart/conf.d/btc-5m-twap.conf`**, `0644`. *Units:* `te1-bot.service` enabled and started; **`km1-bot.service`
and `kalshi-attest.timer` disabled and stopped**; the transient `tz89-deploy-<second>.service` and the scope of §0.6's
self-test. *Read:* §0.6's; TE1's own files; KM1's key, Key ID, token and chat, by TE1's signing modes alone; `/proc`; and
G-STUDIO's reads, TZ-72's.

**Prohibited, each absolutely:**

1. No committed file is modified on `main`, where every `frozen` row of map §0 is byte-identical at run end. **Named
   exemption, on the branch alone:** `research/tz84-live-records.py`, item 1 above.
2. **Nothing of GF1's, of K2's, of WX2's or of the studio's is written, moved, removed or restarted; of KM1's nothing but
   its stop, its enablement and its stop record.** TE1's own hook refuses it a path of any of them, GF1's key, token and
   chat among them (`PROTECTED`), and every write outside `/var/lib/te1-bot/`.
3. **No other unit's tree or credential is opened** on either host. **Named exemptions, shell reads alone:** §0.3's `df`,
   `find` and `grep -c` of the recorder's store; §0.6's `sha256sum` of GF1's file and KM1's two, and K2's own `logins`;
   B-DEPLOY's read of KM1's stop record and of the last two lines of its service log; `live-records.service`'s reads,
   TZ-84's; the units' states by `systemctl show`.
4. **No unit is started, stopped, enabled or disabled but those named above**, and `live-records.service`, started once by
   hand. No key, token, account, file system or package of either host is changed; **of settings, needrestart's one drop-in
   alone.**
5. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
6. **No process** of the unit's but `systemctl` in its `unit` and `live`; of the instrument's but `git` and `stat` on the
   capture host, and `systemctl` and `docker` in `studio`, TZ-72's reads of them alone; and the shell's own commands as
   §0, §3, §9 and Appendix D name them.
7. Nothing is pushed to `main` except the report of item 2 above; no dataset, archive or binary enters git history.
8. **No address, private key, token, chat's id, whole Key ID or whole order id is printed, copied or published**: TE1
   prints no more of an id than its first eight characters and masks an address in a refusal of Binance's, and G-PRINT reads
   every log (§3.6). This binds the Executor's own reads (map §7 item 118): no file of `/etc/kalshi-bot`, `/var/lib/te1-bot`,
   `/var/lib/gf1-bot`, `/var/lib/k2-bot`, `/var/lib/km1-bot` or `/root/.ssh` is printed by any command but this TZ's.
9. **The branch is pushed before the host installs its code, and `b-deploy.sh` is run by §3.2's line alone.**

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **Where the session's container restarts and loses a background command**, the same block is
run again; each appends under a new `date -u` line. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and
B-RECLAIM-OWN without its `worktree remove`; after it, the run goes to §3.6 and §9.

### 3.1 The branch and its four files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-89-te1-unit /root/tz89-work/wt origin/main
for f in engine/te1-bot.py deploy/systemd/te1-bot.service research/tz89-te1-unit.py; do install -m 0644 "/root/tz89-work/stage/$f" "/root/tz89-work/wt/$f"; git -C /root/tz89-work/wt add "$f"; done
git -C /root/tz89-work/wt apply --index --whitespace=nowarn /root/tz89-work/stage/records.patch; echo "patch exit=$?"
(cd /root/tz89-work/wt && sha256sum engine/te1-bot.py deploy/systemd/te1-bot.service research/tz89-te1-unit.py research/tz84-live-records.py)
git -C /root/tz89-work/wt commit -m "TZ-89: TE1's unit - Kalshi's market of Truflation's EV index by the metals' public prices, from subaccount 1 in KM1's place - engine/te1-bot.py, deploy/systemd/te1-bot.service; its record among the public ones, research/tz84-live-records.py; the run's instrument, research/tz89-te1-unit.py"
git -C /root/tz89-work/wt diff --numstat origin/main HEAD
git -C /root/tz89-work/wt push -u origin tz-89-te1-unit; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-89-te1-unit
```

Into `logs/31-branch.log`. `patch exit=0`; `sha256sum` prints §0.1's four hashes; `--numstat` four lines — the three new
files' line counts and `0`, and `17 12` of `research/tz84-live-records.py`; `ls-remote` the commit the worktree's
`HEAD` names. Where `git push` fails on the URL's credential, push through `credential.helper=!gh auth git-credential`
(map §6, git remote). Then `gh pr create --base main --head tz-89-te1-unit --fill` into `logs/31-pr.log`. **B-DEPLOY is
not run before the push is read on `origin`:** the code the host runs is the branch's.

### 3.2 B-DEPLOY — read beside KM1, KM1 ended, proved, started

**It is run only after §3.1's push, §0.6's self-tests and `ready`, and G-LOGINS PASS.** Appendix D, on the Kalshi host
under `systemd-run`, so that no dropped connection ends it; one paste, a background command, the Executor's attempt first
and the Boss's where it is refused:

```
cd /root/tz89-work && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; } && E() { K 'grep -c "B-DEPLOY END exit=" /root/tz89-work/logs/60-deploy.log 2>/dev/null'; } && n=$(E; true) && { date -u; K 'systemd-run --unit=tz89-deploy-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz89-work/b-deploy.sh'; echo "run exit=$?"; } >> logs/32-start.log 2>&1; for _ in $(seq 1 90); do tail -n 1 logs/32-start.log | grep -qx 'run exit=0' || break; sleep 30; e=$(E); [ "${e:-0}" -gt "${n:-0}" ] && break; done; K 'cat /root/tz89-work/logs/60-deploy.log' > logs/32-deploy.log; tail -n 40 logs/32-deploy.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log whole in
`logs/32-deploy.log`, every run of it under its own `BEGIN`, its last line **`B-DEPLOY END exit=N`**. **Its steps, each
gated on the one before it:** the staged bytes and KH; TE1 not served before; TE1's code, the seven frozen files it loads
and its unit file installed and read back, nothing started; **G-READY**, `9 of 9`, beside KM1, which runs on; KM1's unit
disabled and stopped, its stop record written, the attestation's timer with it; **G-PROVE**, each of its six gates, over
the unit's own request path (`prove_flow`) — **G-ALONE**, no order of anyone's resting on the subaccount; **G-BOOKS**, the
books of the markets quoted on both sides; **G-BUY** and **G-FEE**, `0.01` contract bought at the ask nearest `0.50` and
its fill, price and fee confirmed by its order's id; **G-NONE**, ten contracts, the unit's own size, bid for at one cent,
which meet nothing and rest nowhere; **G-LOOK**, the unit's own loop, buying nothing, until two whole minutes running have
been looked at by the metals' prices and the books; `since=` and the start; **G-UNIT**, 20 s after the unit's start line:
active, running, enabled, not restarted; **G-NEEDRESTART**, the package manager's restarts kept from `gf1-bot.service` and
`te1-bot.service` by one drop-in, read back through needrestart's own configuration — on 2026-12-24 at 06:25:33 UTC an
upgrade started both robots again at one instant (map §7 item 304). A FAIL after the start stops TE1, `systemctl disable
--now`; one of G-NEEDRESTART removes the drop-in and touches nothing else. §1.7 says when the block is run again.

### 3.3 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz89-work/scratchpad.path)")"` into `logs/33-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz89-work && date -u >> logs/33-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/33-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/33-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz89-te1-unit.py reclaim "${D[@]/#/$P/}" >> logs/33-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.4 G-LIVE — TE1 twenty minutes after its start, and B-STOP

A background command, run where B-DEPLOY ended `exit=0` or `exit=6`:

```
cd /root/tz89-work && N=$(grep -o 'since=[0-9]*' logs/32-deploy.log | tail -n 1 | cut -d= -f2) && w=$(( N + 1200 - $(date -u +%s) )) && { [ "$w" -le 0 ] || sleep "$w"; } && date -u >> logs/34-live.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "cd /root/te1-bot-svc && nice -n 19 /usr/bin/python3 -B te1-bot.py live $N; echo live exit=\$?; nice -n 19 /usr/bin/python3 -B te1-bot.py status; cd /root/tz89-work && /usr/bin/python3 -I -B tz89-te1-unit.py studio" >> logs/34-live.log 2>&1; echo "read exit=$?" >> logs/34-live.log
```

**`G-LIVE PASS: 6 of 6` and `live exit=0`** (GF1's `live_checks`, over TE1's own journal): the unit active and running; no
stop record; one start since, this code's, no error and no stop; at least three quarters of the whole minutes since
decided within `10` s each; no hold; no order without its answer. After it, `status`, and the host's room, memory and
units again. **B-STOP**, where §1.7 asks for it, one paste, its log `logs/34-stop.log`:

```
cd /root/tz89-work && date -u >> logs/34-stop.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'systemctl disable --now te1-bot.service; echo "stop exit=$?"; systemctl show te1-bot.service -p ActiveState -p UnitFileState' >> logs/34-stop.log 2>&1
```

`stop exit=0`, `ActiveState=inactive`, `UnitFileState=disabled`.

### 3.5 B-RECORDS — TE1's record among the public ones

Run where B-DEPLOY ended `exit=0` or `exit=6`, whatever G-LIVE read. First the changed file's own checks, a background
command, into `logs/35-records-selftest.log`:

```
cd /root/tz89-work && { date -u; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz84-live-records.py selftest; echo "selftest exit=$?"; ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'exec nice -n 19 /usr/bin/python3 -I -B - selftest-live' < wt/research/tz84-live-records.py; echo "selftest-live exit=$?"; } >> logs/35-records-selftest.log 2>&1
```

**`SELFTEST PASS: 60 checks` and `selftest exit=0`; `SELFTEST PASS: 20 checks of the exporter` and `selftest-live exit=0`**,
or the block below is not run and `G-RECORDS FAIL` is reported. Then **B-RECORDS**, one paste, a background command:

```
cd /root/tz89-work && { date -u; s=1; systemctl is-active live-records.service; install -m 0644 wt/research/tz84-live-records.py /root/live-records-svc/tz84-live-records.py && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz84-live-records.py installed && b=$(date -u +%s) && systemctl start live-records.service && s=0; echo "run exit=$s"; tail -n 6 /var/lib/live-records/service.log; /root/tz04a-env/venv/bin/python -B - "${b:-0}" <<'EOR'
import json, sys
with open("/var/lib/live-records/ledger.jsonl", encoding="utf-8") as fh:
    rows = [json.loads(ln) for ln in fh]
sent = [r for r in rows if r["k"] == "asset" and r["source"] == "te1"]
for r in rows:
    if r["t"] >= int(sys.argv[1]) and r["k"] in ("asset", "fail"):
        print(r["k"], r["source"], r.get("asset"), r.get("bytes"), r.get("sha256"), [f["name"] for f in r.get("files", [])], r.get("missing"), r.get("left"), r.get("why"))
print("G-RECORDS %s" % ("PASS" if sent else "FAIL"))
EOR
systemctl show live-records.timer -p ActiveState -p UnitFileState; } >> logs/35-records.log 2>&1; cat logs/35-records.log
```

The service's file replaced by the branch's, `G-INSTALL PASS: 4 of 4`, and one run of the service by hand: it asks for
every source's days not published yet, TE1's since 2026-12-23 among them — days without a journal named, its prove's
record, its state and its orders so far sent — and proves each asset by an anonymous download. **`run exit=0` and
`G-RECORDS PASS`.** The timer goes on as it was: TE1's first whole day follows by itself at 00:41 UTC.

### 3.6 The closing reads, and G-PRINT

§0.3's commands again, but its last line, into `logs/36-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-89*' 'refs/tags/tz-89*'` into `logs/36-refs.log`. Then, into `logs/36-print.log`:

```
cd /root/tz89-work && grep -H -c -E '(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)' logs/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '[0-9]{8,10}:[A-Za-z0-9_-]{35}|PRIVATE KEY|ghp_|github_pat_' logs/* | grep -v ':0$'; echo "G-PRINT secret grep exit=$?"; grep -H -c -E '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' logs/* | grep -v -E '^logs/(03-host-gate|33-scratch|33-reclaim-scratch)\.log:|:0$'; echo "G-PRINT UUID grep exit=$?"
```

**G-PRINT** — no log holds an IPv4 address, a token's or a private key's form, or a whole UUID but the session
directories' names the three logs named print: all three `grep`s list no file, each `exit=1`. Where it FAILs, the report
names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's sixteen lines; the self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it; `G-READY PASS: 9 of 9` | `logs/00-` to `06-` |
| **B-DEPLOY** | `G-READY PASS: 9 of 9`, twice — beside KM1, and the prove's own; KM1 ended; `G-PROVE PASS`, each of its six gates; `G-UNIT PASS`; `END exit=0` | `logs/32-deploy.log` |
| **G-LIVE** | `6 of 6` | `logs/34-live.log` |
| **G-NEEDRESTART**, **G-RECORDS** | `PASS` each | `logs/32-deploy.log`, `logs/35-records.log` |
| **G-PRINT** | three `exit=1` | `logs/36-print.log` |

**§0 alone BLOCKs.** The verdict this TZ exists for is **TE1 running by the bytes of Appendix A in KM1's place, or the gate
that kept it from its start**. This run judges none of its trades.

---

## 5. The code, and what proves it

**TE1's unit**, Appendix A, is 1,985 lines, 994 of them its self-test and its stand-ins. **Nothing of the rule, of the
order path, of the ledger, of the stop or of Telegram is written again:** TZ-88's rule, GF1's unit and connections, TZ-78's
reading, TZ-58's Ed25519 and client, TZ-56a's instants, K2's and KM1's rules are taken by name from their committed files,
each by its SHA-256 (`load_frozen`).

**Its self-test, `105` checks**, under each mode's own audit policy, over a stand-in of its own: a market of three
dates and fifteen strikes, its maker two hours and a half behind the metals; Kalshi's two hosts, Binance's candles and
Telegram, each closing a connection idle for sixty seconds, Kalshi netting both sides of a market and refusing an order the
cash does not cover. **The unit's purchases are TE0's census's, by market, side, minute and ask**, a stop and a start in
the middle changing none but those of the minutes it stood; the journal alone makes each of them again; its money the
account's to the last fee. **Each of `75` defects put back one at a time fails it.**

**The unit's own code over real days:** run turn by turn, on a clock of its own, over every event from 2026-10-01 to
2026-12-23 as Kalshi's candles and Binance's archive kept them, it made **`246` of `246` purchases** that TZ-88's rule
makes there, by market, side, minute and ask, none over, in `122,518` whole minutes, none missed; `171` won, `+370.49`
USD at ten contracts; its journal some `270,000` bytes a day. Two programs that share no line found those purchases, TZ-88's
instrument and the Architect's (map §7 item 303).

**The run's instrument**, Appendix C, `4` checks, is TZ-79's committed instrument pointed at this run, as TZ-86's was.
**Appendix E** adds TE1 to the four sources of TZ-84's service, `17` lines written and `12` replaced; its `60`
checks and the exporter's `20` pass with it.

**Every block of §0 to §9 was run verbatim from this file on a pair of booted doubles of the two hosts** — their own
systemd, the units beside stood in, KM1's among them, whose stop leaves its orders cancelled; Kalshi's two hosts,
Binance's, Telegram's and GitHub's stood in over TLS at their own names, a market of the same shape dated to that day —
on the real clock. The whole run, start to end: B-DEPLOY `END exit=0` two and a half minutes after its `BEGIN`; twenty
minutes later `G-LIVE PASS: 6 of 6`, `21 of 21` whole minutes decided, each minute's books read within `1.18` s of it;
TE1's record published and downloaded again; G-PRINT and both reclaims. **And the ways §1.7 names for it to fail:**
Binance refusing the host's address, `exit=1` with KM1 running on; an order left resting on the subaccount, and no
strike quoted, each `exit=1` at G-PROVE with KM1 ended and TE1 not started, and the block run again after it to
`exit=0`; a unit that cannot start, stopped and disabled again; needrestart not reading the drop-in, the drop-in removed
and TE1 running; B-STOP; «Стоп» in the chat, and the block after it, `exit=6`, nothing touched. G-LOGINS alone reads
FAIL there, as it must, on the doubles' own keys and logins.

---

## 6. Cost

The self-tests: the instrument's `10` s; TE1's `50` to `70` s in the Architect's runs, a few times that on the host's
one processor beside two units; the record service's `2` s and `1`. `fingerprint`, `number`, `scratch`, `studio`:
seconds. **B-DEPLOY:** `ready` a dozen requests; KM1's stop, one request that cancels every order of its subaccount and
the reads until none is listed, its unit's `90` s at most; the prove the same dozen, its purchase — five markets at
most, its fill waited for `30` reads a second apart — and two whole minutes looked at, `240` s at most; the unit's start
line `360` s at most and `20` s more — under `1,200` s in all with every wait at its longest, no compute of note, two
and a half minutes on the doubles; the reading loop's bound, `90` reads `30` s apart, `2,700` s of waiting. G-LIVE a
wait of `1,200` s. B-RECORDS one run of the service, seconds where one source is due. **No check reaches `3,600` s of
compute.** The unit asks Binance three candles a minute, of the `2,400` its public address may ask, and Kalshi four or
five reads a minute.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; sixteen lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 | the script's asserts |
| V2 | the self-tests | the instrument's `SELFTEST PASS: 4 checks` on each host, here also `67 of 67`; TE1's `SELFTEST PASS: 105 checks` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-25-b; anchors 6 of 6, 4 re-derived; rows 122: frozen 119 of 119 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §0.6 | the access, the hashes, `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it; `studio exit=0`; `G-READY PASS: 9 of 9` | yes |
| V6 | §3.1 | `patch exit=0`; §0.1's four hashes; four files on the branch, as `--numstat` is said to print them; the pull request opened | yes |
| V7 | B-DEPLOY | `G-READY PASS`, KM1 `inactive` and `disabled`, `G-PROVE PASS`, `G-UNIT PASS`, `G-NEEDRESTART PASS`, `END exit=0` | read |
| V8 | `live` | `G-LIVE PASS: 6 of 6`, or the FAIL it reads | read, where run |
| V9 | §3.3, §3.5, §3.6 | each earlier directory removed, `exit=1`; `60` and `20` checks, `G-INSTALL PASS`, `G-RECORDS PASS`; G-PRINT three `exit=1` | yes |
| V10 | every mode of the instrument's | `refused by the hook 0`; `PEAK` under `65,679,360` | recorded |
| V11 | §9 | `RECLAIM PASS`; `tz89-work exit=1` on both hosts; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`: B-DEPLOY's log, `live`'s and B-RECORDS's, whole; §0.3's, §0.6's and
§3.6's reads — of G-LOGINS its lines `L1` to `L5`, its `ACCOUNT` lines and its last two alone. In `## 4. Gate`: §4's table
filled from the logs, and **§1.7's row the run took**. **First in the report, three plain lines for the Boss:** whether TE1
runs and since when, and that KM1 has ended; what its first twenty minutes read — the forecast against the last published
value, its purchases and their answers in milliseconds; his next action. Every figure is quoted from a line the unit, the
instrument or a block printed (map §7 item 82).

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

In this order, once §3.4, §3.5 and §3.6 have ended:

1. **The Kalshi host**, one line, the Executor's attempt first:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'rm -rf /root/tz89-work; test -e /root/tz89-work; echo "kalshi tz89-work exit=$?"' >> /root/tz89-work/logs/9-kalshi.log 2>&1; cat /root/tz89-work/logs/9-kalshi.log
```

   `kalshi tz89-work exit=1`. TE1's code and record, GF1's, KM1's, K2's, WX2's, the reader's and the studio's stay.
2. **The report's draft**, `CryptoReports/TZ-89-te1-unit-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
3. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz89-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz89-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz89-te1-unit.py reclaim /root/tz89-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the reports name by hash and every file under `logs/` copied into
   `/root/btc-forensics/` as `tz89-work--<path with / as -->` by exclusive create, its hash checked; the worktree asserted
   to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map §7 item 119): it is quoted
   whole in the report.
4. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz89-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz89-work/wt && rm -rf /root/tz89-work && test -e /root/tz89-work; echo "tz89-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz89-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's
   two.
5. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-25 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-89-te1-unit.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `122` rows, read by `fingerprint`; the ten committed files §0.1 copies; `engine/te1-bot.py`, `deploy/systemd/te1-bot.service` and `research/tz89-te1-unit.py`, new, and `research/tz84-live-records.py`, changed, on the branch; `CryptoReports/TZ-89-te1-unit-report.md`, new on `main`. **Entry points:** §0.0's read and §0.1's script; the instrument's `fingerprint`, `number`, `scratch`, `reclaim`, `studio` and `selftest`; TE1's `host`, `ready`, `prove`, `unit`, `live`, `status`, `selftest` and, by systemd, `serve`; K2's `logins`; TZ-84's `selftest`, `selftest-live`, `installed` and, by systemd, `run`; Appendix D; the shell blocks. **Outputs:** the logs under `logs/` on the capture host, one on the Kalshi host, §9's two in the scratchpad; the stage, the worktree and the forensic copies; the branch, its pull request and the report; the record service's file, its state and its assets; on the Kalshi host §2's list. **Intersections by path:** item 1 of §2 — `research/tz84-live-records.py` on the branch alone, named; item 2 — KM1's stop, its enablement and its stop record, named; item 3 — the shell reads §2 names; item 4 — `te1-bot.service`, `km1-bot.service`, `kalshi-attest.timer`, `live-records.service` and the transient units, named, and needrestart's one drop-in; item 7 — the report alone on `main`, named. **By content class:** prices, values and results of `KXTRUEV`'s events now trading, by TE1's own record and by `ready` and `prove` — a market whose past is read whole and whose reading is TE1's own (map §5); no state gas event's price or result by any step, GF2's dates among them (map §9 O18); the subaccount's cash printed as TZ-79's and TZ-86's were; ids cut to eight characters |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over each appendix as §0.1's own script extracts it from the assembled file; Appendix E's result — `git apply` on the committed file; `2 × ⌈84,000,000 × 1.199⌉ = 201,432,000`, `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, `5,661,691,000`; the four critical values — mpmath's incomplete beta function at 50 digits, and TZ-78's `t_tail` at them in the self-test; the power table — `2,000,000` draws in C, beside the first `400,000` in Python; the money of §1.3 — a program over the purchases of TZ-88's two programs, not the unit's. **Quoted from committed artifacts:** the revision, `122`, `119`, `2`, `1`, the anchors and the copied files' hashes — map §0; `31612203008` and `e3975b5d…` — map §6; the three key fingerprints — `engine/k2-bot.py` and TZ-79 §0.6; `67 of 67` — TZ-56a's instrument. **The appendices' own:** `105`, `4`, `60`, `20`, `9 of 9`, `5 of 5`, `6 of 6`, `4 of 4`, the six gates, the thirteen files and the exits — their counts and format strings, read off their runs on their final bytes. **No expectation depends on a quantity this TZ measures** |
| **C3** | shape of every diff | `engine/te1-bot.py`, `deploy/systemd/te1-bot.service`, `research/tz89-te1-unit.py` and the report — new, absent at `5a894da`: none. `research/tz84-live-records.py` against `5a894da`: `12` committed lines replaced — five of its docstring, `ORDER`, `UNITS`, one of `NOTES`, and of its self-test the count of sources without room, the sources a failing one leaves, `G-FIRST`'s count and the units its second day writes for — and `17` written |
| **C4** | cost of every check | Each at its population's upper bound (§6): the self-tests their own fixed populations; `fingerprint` the `119` files of its rows and the map; the prove's five markets, `30` reads and `240` s; the unit's start line `36` reads `10` s apart, ended at once where the unit has failed; the reading loop's bound, `2,700` s, above the sum of what it waits for, `1,200`. **Peak memory** — the self-test's `73,850,880` bytes on Python 3.12.3, the highest of its runs, under `84,000,000`, §0.4's bound, and under its scope's `128` MB. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file: `122` rows; `19` blocks in §0 to §9; §0.1's sixteen files — five appendices, the unit file's second copy, seven files TE1 loads and three the instrument loads; §0.6's thirteen — nine in `engine/`, the script and three instruments; §0.3's six conditions; §1.2's five rows, §1.5's four, §1.7's ten, §4's five, §7's eleven; G-READY's nine checks, the prove's six gates; `105` checks and `75` defects. **The appendices' lines, bytes and hashes** stand in §0.1's table and its script, and the first two's in Appendix D |
| **C6** | every population | The peaks — each mode's own process; `MemAvailable` and free space — the host named beside them; G-LIVE — the unit's journal from the start's second; the `246` purchases — TZ-88's rule over the events dated 2026-10-01 to 2026-12-23; the money of §1.3 — over the `145` dates read, or its named part; `16.44` — the `140` dates to 2026-12-16 a start could fall on; `153` events — every one settled to 2026-12-22; G-LOGINS — the journal's acceptances since the boot and `wtmp`'s sessions; G-PRINT — every file of `logs/`; the doubles' — their own hosts |
| **C7** | every signature and every behaviour | **Read at `5a894da`:** `engine/gf1-bot.py` — `class Unit` (435), `def ledger_cycle(self)` (756) — `lost = self.money()["lost"]`, `raise Stop("LOSS", …)`, then `self.check()`; `def answer(self, coid, r)` (713); `def turn(self)` (1023) — a whole minute the instant it has passed; `def run(self, max_loops=None)` (1070) — `served` set; `def stop(self, reason, detail="")` (1103); `class Line(R.Link)` (1135), `class Hosts` (1171); `def prove_order(u, rec)` (1242) — `G-BOOKS` to `G-NONE`; `def live_checks(props, stop, events, span)` (1478). `engine/km1-bot.py` — `def policy(mode, event, args, paths=None)` (302). `engine/k2-bot.py` — `def floors(…)` (448), `class Conn4` (548), `def proved(paths, code_sha)` (993), `def kh_checks(…)` (1658), `def mode_logins(…)` (1776). `research/tz58-kalshi-host.py` — `def call(self, method, path, query=None, body=None, signed=True)` (760). `research/tz79-gf1-unit.py` — `def host_lines(root="", runner=run)` (92), `def main(argv)` (182). `research/tz56-k0-favourite.py` — `mode_fingerprint` (1286), `mode_number` (1324), `def mode_scratch(own)` (1383), `def mode_reclaim(trees)` (1779). `research/tz84-live-records.py` — `def publish(env, name, path, rows)` (504) — a ledger's asset under another hash is put again; `def state_of(rows, source)` (541); `def run(env)` (553); `def mode_installed(…)` (635). **At `6fbddfc`, `research/tz88-te0-truev.py`:** `def before(d)` (156), `def student5(x)` (263), `def forecast(d, minutes, values, metals, weights)` (274) — `at + PUBLIC_S * US <= u * US`; `def edges(minutes, quotes, path, strike)` (293); `def purchase(looks, edge=EDGE, high=HIGH, late=0)` (314) — `if good[n] and good[n - 1]`; `def value_of(ms, d)` (346). **KM1's stop by systemd** — `engine/km1-bot.py`'s `def shutdown(self)` (1909): `DELETE /portfolio/events/orders` of subaccount `1`, then `resting_gone`, the resting orders read until none is listed; the public record of 2026-12-24 holds one, answered `204`, none listed at the second read (map §7 item 304) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition included, on revision `2026-12-25-a`, and items 303 to 306 as this TZ's revision carries them; §6's rows by their names; §9's O7, O9, O14 and O21; contract §1, §5, §8 to §10; CANON hard rules 2, 5, 10 and 13 to 17, OWNER, PART II, PART IV and PART VI; TZ-79 §1 and its report, TZ-86 §0 to §9 and its report, TZ-88 §1 and its report. **Duties discharged (CANON PART VI's fifth rule):** item 176 — needrestart kept from the units that trade on this host; item 219 — every mode under its own policy in the self-test; items 212 and 220 — G-LOGINS; item 221 — the two worktrees named; item 264 — a lag a wait or a hold; item 293 (5) — KM1's end; item 298 (3) — the two starts read, item 304; O14 — the memory and `/` on the host read by this TZ. **CANON hard rule 17:** this TZ replaces a `frozen` row, `research/tz84-live-records.py`'s, while TZ-85 waits; TZ-85 §0.2 takes whatever table the map in force holds, so this merge, which lands with the map revision that carries its rows, waits for no report. **CANON hard rule 14's «Стоп»:** the unit's button is read by the code whose stop the Boss pressed at GF1's prove (TZ-79 §1.4; its report). **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` over Appendices A and C and over the changed `research/tz84-live-records.py` — no finding; `bash -n` and `shellcheck` over Appendix D — no finding. **Every mode of Appendix A but `clear-stop`, which no step of this run calls, run on the double**, and every one by the self-test under its own policy; **every block of §0 to §9 verbatim from this file** (§5). **Found and repaired in writing it:** Telegram's `409` after KM1's last poll, which would have ended the prove; the address in a refusal of Binance's, which would have stood in a log and in a public record; a purchase refused for want of a dollar that Kalshi pays at once; `ready` reading the metals at the index's reading and not at its own minute; thirteen defects that the self-test's first form let through, each with a check of its own now; a settled loss of §1.3 first summed in the middle of one settlement |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that both hosts stand as map §6 names them — §0.3 and §0.6; **(2)** whether Binance serves its public prices to
the Kalshi host's address — `R7`, read in §0.6 before a branch exists and again before KM1 is touched; **(3)** whether
Kalshi takes an order of `KXTRUEV`'s at a hundredth of a contract — G-BUY; **(4)** whether needrestart's configuration on the
host reads its `conf.d` — G-NEEDRESTART, read back through that configuration; **(5)** whether the session's classifier lets
the Executor run B-DEPLOY and B-RECORDS — §3's pastes.

---

## Appendix A — `engine/te1-bot.py`, TE1's unit, byte for byte

```python file=engine/te1-bot.py
#!/usr/bin/env python3
"""TE1's unit - Kalshi's daily market of Truflation's electric-vehicle index, KXTRUEV, bought live by the public prices of
the metals the index is made of, up to ten contracts a purchase, held to settlement, from subaccount 1, on the Kalshi host
in Stockholm (TE0, TZ-88; TZ-89).

The rule is TE0's, and TZ-88's own code decides every purchase: the index's last published value, moved by what copper's,
platinum's and palladium's perpetuals did since it was read, gives each strike its chance; a side whose ask, in
[0.05, 0.95], stands eight cents or more under its chance after Kalshi's fee at two whole minutes running is bought at the
second's ask, once a market and side. This file gives `forecast`, `edges` and `purchase` what they ask for - the events
and their values from Kalshi's listing, the three prices from Binance, the books of the open markets - at every whole
minute, sends what they answer as one immediate-or-cancel order, and keeps the money.

    serve          the unit, as systemd runs it. Every FEED_S the series' listing: its events, their markets, every value
                   published. At every whole minute the metals' last closed candles and the open markets' books, the
                   forecast, both sides of every strike looked at, and an order where the rule buys: as many whole
                   contracts as stand at the ask, SIZE at most, and no more than the money left pays for. A minute read
                   later than MINUTE_LATE_S is passed over. Every LEDGER_S its fills by their orders' ids, its markets'
                   results, the subaccount's cash; its loss limit; its reading by dates at LOOKS; its reports and the
                   one command that acts, «Стоп», in the Boss's pinned chat. Without the metals' prices it buys nothing;
                   what else ends by itself - Kalshi's refusal of the key or of its orders, its reads unserved, the
                   host's clock, the room on `/` - holds it until it ends. It stops - a stop record that holds across
                   restarts and boots, exit 3 - on «Стоп», on its settled loss at LOSS_LIMIT, on its settled result
                   FALL_LIMIT under the highest it has stood, on its reading NO EARN and on a fill that is not what its
                   order asked. What it bought is held to settlement whatever stops it.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    ready          G-READY: the exchange, the key and its one subaccount, the series, an event open, Binance's prices, the
                   forecast made of them, the bot; it writes nothing and may be read while KM1 runs; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts: no order of another's resting on the
                   subaccount; the books; PROVE_SIZE contract bought at an ask and its fill, price and fee confirmed; an
                   order that meets nothing left nowhere; two whole minutes looked at by the unit's own loop, buying
                   nothing. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way the
                   unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it
    live SINCE     G-LIVE: the unit since that epoch second, from its own journal; exit 4 on FAIL
    selftest       this file's checks on literals, temporary trees and an in-process stand-in of Kalshi, Binance and
                   Telegram, every flow under its own mode's audit policy

It trades by KM1's key, which Kalshi restricts to subaccount 1, and speaks in KM1's chat: KM1 has ended (TZ-89 section
3.2), and what KM1 bought there is held to settlement beside it. The unit knows its own orders by their ids: no other
order, fill or position is its own, and none stops it.

Nothing of the rule, of the order path, of the ledger, of the stop or of Telegram is written again: TZ-88's rule, GF1's
unit and its connections, TZ-78's reading, TZ-58's Ed25519 and client, TZ-56a's instants, K2's and KM1's rules are taken by
name from their frozen files beside this one, each by its SHA-256, and nothing else of any of them runs (load_frozen).
IPv4 alone. No mode prints the private key, the bot's token, an address, the chat's id, or more of the Key ID or an order's
id than its first eight characters.

Written for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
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
    sys.stderr.write("te1-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "te1-bot.py"
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- where it lives -------------------------------------------------------------------------------------------------

SVC = "/root/te1-bot-svc"                # this file and the seven frozen files it takes rules from
ETC = "/etc/kalshi-bot/km1"              # KM1's key, restricted to subaccount 1, its Key ID, its bot's token and chat
VAR = "/var/lib/te1-bot"                 # the unit's state, orders, journal, prove records and stop
UNIT = "te1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
GF1_ETC = "/etc/kalshi-bot"
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/var/lib/km1-bot",
             "/root/km1-bot-svc", "/var/lib/gf1-bot", "/root/gf1-bot-svc", "/var/lib/wx2-bot", "/root/wx2-bot-svc",
             "/etc/wx2-bot", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc", "/root/.ssh") + tuple(
                 GF1_ETC + "/" + n for n in ("ed25519.key", "ed25519.pub", "key-id", "telegram-token", "chat-id"))
FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "tz78": ("tz78-gf0-gas-follow.py", "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c"),
          "tz88": ("tz88-te0-truev.py", "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
          "km1": ("km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
          "gf1": ("gf1-bot.py", "8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask", "said",
              "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["DELTA", "C60", "dec60", "us_of"]
TZ78_NAMES = ["DAY", "US", "FEE", "DELTA", "MONTHS", "day_tag", "dec_text", "ask_of", "look_reading", "t_text", "t_tail"]
TZ88_NAMES = ["SERIES", "SYMBOLS", "WEIGHTS", "SD_DAY", "SD_COPPER", "COPPER_S", "PUBLIC_S", "BASES", "EDGE", "LOW", "HIGH",
              "MIN_BUYS", "before", "student5", "forecast", "edges", "purchase", "value_of"]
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
GF1_NAMES = ["day_of", "facts_of", "quote_of", "offered", "cap_of", "replay", "back_of", "Unit", "Line", "Hosts",
             "prove_order", "clear_stop", "mode_status", "unit_props", "mode_unit", "live_checks", "mode_live"]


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

UA = "btc-5m-twap-te1"
K_HOST = "external-api.kalshi.com"       # Kalshi's trading host: every POST and every DELETE
K_READ = "external-api-read.kalshi.com"  # its read host: every GET
K_PREFIX = "/trade-api/v2"
F_HOST = "fapi.binance.com"              # Binance's public market data of its perpetuals: no key, no account
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second to Kalshi, GF1's 10 beside them, of the tier's 30
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- TE1's terms: TZ-89 section 1; the rule's own are TZ-88's file's -------------------------------------------------

SIZE = Fr(10)                            # contracts a purchase at most, and never more than stand at the ask
PROVE_SIZE = Fr(1, 100)                  # contracts the prove buys once: Kalshi's smallest
LIMIT = Fr(50)                           # USD: the money out and not back, its settled loss with it, never passes it
LOSS_LIMIT = Fr(25)                      # USD: the settled loss that stops it
FALL_LIMIT = Fr(40)                      # USD: its settled result this far under its highest stops it too
READY_CASH = Fr(20)                      # USD on the subaccount at a first start
SUB, SHARD = 1, 0                        # KM1's subaccount and the shard its cash and this market are on
FEE_TYPE = "quadratic"                   # the series on another fee is not traded
LOOKS = {10: "4.6224474005126164877", 20: "3.7856672364941185137", 30: "3.5752857116594305788",
         40: "3.4799244033207615844"}    # the reading's looks, in units - dates of MIN_BUYS purchases or more, every one
#                                          settled - each with its one-sided critical t at 1/1600, so that the four
#                                          together read a wrong answer in at most 1 of 400: mpmath 1.4.1 at 50 digits,
#                                          rounded up at the 20th significant digit (TZ-89 section 1.5)
FAR = 0.10                               # the forecast this far from the middle strike, in logarithms, is not believed:
#                                          0.052 at most on the 145 dates read
CANDLES = 15                             # one-minute candles asked of each metal: one without a trade in all of them
#                                          has stopped; copper's longest silence since May is 11 minutes
OLD_CANDLE_S = 180                       # a metal's last candle ended longer than this before the minute is no price of it
KEEP_S = 12 * 86400                      # the listing holds the events that closed this long ago or less
MARKETS_MIN = 10                         # markets of an open event at a start, of its fifteen
DONE = ("sent", "filled", "lost")        # an order whose side of its market is taken
ENDED = ("closed", "determined", "disputed", "amended", "finalized")     # a market that trades no more

FEED_S, LEDGER_S, TG_POLL_S, HEALTH_S, EVENT_S = 30, 60, 5, 3600, 300
MINUTE_LATE_S = 10                       # a minute's books read later than this after it are not that minute's quote
GUARD_S = 3                              # nothing long begun this close to the next whole minute
FRESH_S, DIAL_S = 20, 2                  # GF1's: a connection serves again this long after its last use; the wait each step
#                                          of its opening may take, GUARD_S before a minute
LIST_MAX, BOOK_BATCH = 250, 100          # tickers a listing's read, and a read of books, name at most
TAPE_GAP_S = 0.25                        # GF1's, of the tapes this unit does not read
READS, READ_GAP_S = 30, 1.0              # the reads of an order whose create was not answered
PENDING_MAX_S, LAG_MAX_S = 600, 86400    # reads unserved this long hold the unit; a fill Kalshi has not listed this long
REFUSED_N, REFUSED_S = 3, 3600           # orders refused in this many markets running hold it this long
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
ROOM_OVER = 500000000                    # bytes over DISK_FLOOR that end a hold for the room
PROVE_TRIES = 5                          # the prove's purchases at most, until one fills
PROVE_LOOK_S = 240                       # the prove's two whole minutes, waited for this long at most
DISK_FLOOR = 2147483648 + 100000000      # KM1's and GF1's: journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 84000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 201,432,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60
TRADES_DONE, TRADES_OPEN = 15, 12        # «Сделки»: the last settled and the last bought it names

# ---- the audit hook: TZ-89 section 2, by KM1's own pure policy over this unit's hosts, paths and modes ---------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
VENUES = (K_HOST, K_READ, F_HOST, TG_HOST)
NET = {"serve": VENUES, "ready": VENUES, "prove": VENUES, "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",), "live": ("systemctl",)}
SIGNING = ("serve", "ready", "prove")
WRITERS = ("serve", "prove", "clear-stop")


class GuardError(RuntimeError):
    pass


class Unread(RuntimeError):
    """A price the metals' venue did not give: the minute that asks for it is not looked at."""


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def others(p):
    """Whether a path is another unit's - its record, its code or its credentials. Pure."""
    return any(p == r or p.startswith(r + "/") for r in PROTECTED)


def write_ok(mode, p, paths):
    """Whether a mode may write a path: the unit's own record in its writing modes; in the self-test its own trees."""
    if mode == "selftest":
        return "/te1-selftest-" in p
    return mode in WRITERS and (p == paths.var or p.startswith(paths.var + "/"))


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

# ---- the calendar the rule counts by, and what the Boss reads --------------------------------------------------------


EVENTS = []                              # the events' dates, epoch seconds, in order: TZ-88's ORDER, kept by the listing


def read_at(d):
    """The second the index of date `d` reads its prices at: 17:00 in New York, which is on summer time from the second
    Sunday of March to the first of November. Pure."""
    y = time.gmtime(d).tm_year

    def sunday(month, n):
        first = calendar.timegm((y, month, 1, 0, 0, 0))
        return first + ((6 - time.gmtime(first).tm_wday) % 7 + 7 * (n - 1)) * 86400
    return d + (21 if sunday(3, 2) <= d < sunday(11, 1) else 22) * 3600


def name_of(ticker):
    """A market as the Boss reads it: the day and the level its index is asked about. Pure."""
    _s, tag, k = ticker.split("-")
    return "%s, индекс выше %s" % (time.strftime("%d.%m", time.gmtime(B.day_of(ticker))), k[1:].replace(".", ","))


HELD = {"AUTH": "Kalshi не принимает ключ бота", "CLOCK": "часы сервера расходятся с часами Kalshi",
        "READ": "Kalshi не отвечает на чтение", "DISK": "на диске сервера бота мало места",
        "REFUSED": "Kalshi отказывает в заявках", "UNCONFIRMED": "Kalshi сутки не показывает исполнение заявки"}
ENDS = {"Стоп": "кнопка «Стоп»", "LOSS": "предел убытка — рассчитанные сделки потеряли 25 $",
        "FALL": "итог рассчитанных сделок упал на 40 $ от своего лучшего",
        "NO EARN": "проверка по дням — правило не зарабатывает",
        "FAULT": "Kalshi исполнила заявку не так, как просил бот — Архитектор разберёт",
        "prove": "проверка на хосте не пройдена — Архитектор разберёт"}
STARTED = ("TE1 запущен: покупает на Kalshi ставки на индекс металлов для электромобилей там, где цена отстала от самих "
           "металлов, — до 10 контрактов за раз — и держит до расчёта, обычно к 18–19 часам по Батуми следующего дня. "
           "Кнопки: «Стоп», «Статус», «Сделки».")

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
        return [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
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
    """(TZ-58's signing and client, K2's rules, KM1's, TZ-78's reading, TZ-88's rule over this unit's calendar, GF1's
    unit): each run with this unit's own agent, hosts, terms, counters and paths - the names its own file leaves to its
    environment."""
    def frozen(key, names, env):
        return load_frozen(os.path.join(here, FROZEN[key][0]), FROZEN[key][1], names, env)

    k = frozen("tz58", TZ58_NAMES, {
        "base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os, "re": re, "ssl": ssl, "time": time,
        "urllib": urllib, "UA": UA, "K_HOST": K_HOST, "K_PREFIX": K_PREFIX, "GAP_S": GAP_S,
        "BALANCE_GAP_S": BALANCE_GAP_S, "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
    k0 = frozen("tz56", TZ56_NAMES, {"D": D, "Fr": Fr, "calendar": calendar, "decimal": decimal, "re": re, "time": time,
                                     "US": 10 ** 6})
    k0.D, k0.DAY, k0.US = D, 86400, 10 ** 6
    g = frozen("tz78", TZ78_NAMES, {"k0": k0, "Fr": Fr, "math": math, "time": time, "decimal": decimal})
    t = frozen("tz88", TZ88_NAMES, {"k0": k0, "g": g, "US": g.US, "math": math, "ORDER": EVENTS, "read_at": read_at})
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
    g.us_of, g.MIN_FILLS = k0.us_of, t.MIN_BUYS
    b = frozen("gf1", GF1_NAMES, dict(
        {n: globals()[n] for n in (
            "AUTH_STRIKES", "BOOK_BATCH", "CLOCK_SKEW_S", "CLOCK_STRIKES", "DIAL_S", "DISK_FLOOR", "DONE", "ENDED", "ENDS",
            "EVENT_S", "FEED_S", "FEE_TYPE", "FRESH_S", "GUARD_S", "HEALTH_S", "HELD", "HERE", "K_HOST", "K_READ",
            "LAG_MAX_S", "LEDGER_S", "LIST_MAX", "LOOKS", "LOSS_LIMIT", "MINUTE_LATE_S", "P", "PENDING_MAX_S",
            "PROVE_SIZE", "PROVE_TRIES", "READS", "READ_GAP_S", "REFUSED_N", "REFUSED_S", "ROOM_OVER", "SHARD", "SIZE",
            "SUB", "TAPE_GAP_S", "TERM", "TG_HOST", "TG_POLL_S", "TRADES_DONE", "TRADES_OPEN", "UNIT", "UNIT_FILE",
            "code_sha", "name_of", "out")},
        calendar=calendar, collections=collections, decimal=decimal, email=email, http=http, json=json, math=math, os=os,
        subprocess=subprocess, time=time, urllib=urllib, Fr=Fr, K=k, R=r, M=m, G=g, US=g.US, Stop=m.Stop, Wait=m.Wait,
        Term=m.Term, day_tickers=None, order_body=None))      # GF1's own market and body: this unit's `feed` and `buy`
    return k, r, m, g, t, b


K, R, M, G, T, B = load_rules(HERE)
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

# ---- the market, its ask, the order and a metal's candle - pure ------------------------------------------------------


def facts(m):
    """GF1's facts of a listed market and the strike its index is asked to pass; None where it is no market of the kind
    the rule was measured on. Pure."""
    t = m.get("ticker") if isinstance(m, dict) else None
    ok = isinstance(t, str) and re.fullmatch(r"%s-[0-9]{2}(%s)[0-9]{2}-T[0-9.]+" % (T.SERIES, "|".join(G.MONTHS)), t)
    f, k = B.facts_of(m) if ok else None, m.get("floor_strike") if ok else None
    if f is None or m.get("strike_type") != "greater" or isinstance(k, bool) or not isinstance(k, (int, float)) or k <= 0:
        return None
    return dict(f, strike=float(k))


def ask_in(book, side):
    """What a taker of a side meets: (the lowest price at which a whole contract stands, what is better than it counted
    with it; the contracts at that price or better), or (1, 0) where less than one stands in all. Pure."""
    bids, n = book[1] if side == "yes" else book[0], Fr(0)
    for p in sorted(bids, reverse=True):
        n += bids[p]
        if n >= 1:
            return 1 - p, n
    return Fr(1), Fr(0)


def deep(book, side, chance):
    """The contracts offered on a side at every price at which the rule's edge still holds: what a scale-up will be sized
    from. Pure."""
    bids = book[1] if side == "yes" else book[0]
    return sum((n for p, n in bids.items() if chance - float(1 - p) - float(G.FEE) * float(p * (1 - p)) >= T.EDGE), Fr(0))


def order_body(ticker, coid, side, a, count):
    """The order: `count` contracts of `side` at its ask `a` or better, immediate or cancel, on subaccount SUB - Yes bought
    at `a`, or No by selling Yes at one less. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": M.decimal_text(count, 2), "price": M.decimal_text(a if side == "yes" else 1 - a, 4),
            "time_in_force": "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross", "subaccount": SUB}


def candle_of(data, u):
    """The close of the last minute that ended at or before second `u`, from Binance's candles - rows of the opening in
    milliseconds, open, high, low, close, volume, the closing, the turnover, the trades and three more. A reply that does
    not read, a last candle too old, or none with a trade raises Unread. Pure."""
    try:
        rows = [(int(r[0]), float(r[4]), int(r[8])) for r in json.loads(data)]
    except (ValueError, TypeError, IndexError, KeyError) as exc:
        raise Unread("candles that do not read: %s" % type(exc).__name__)
    ended = [(t // 1000 + 60, c) for t, c, _n in rows if t % 60000 == 0 and t // 1000 + 60 <= u]
    if not ended or u - max(ended)[0] > OLD_CANDLE_S:
        raise Unread("no candle of the last %d s" % OLD_CANDLE_S)
    if not any(n > 0 for _t, _c, n in rows):
        raise Unread("no trade in %d minutes" % len(rows))
    close = max(ended)[1]
    if not (math.isfinite(close) and close > 0):
        raise Unread("a price of %r" % close)
    return close

# ---- the venues' connections and the metals --------------------------------------------------------------------------


class Venues(B.Hosts):
    """GF1's transport - every read to Kalshi's read host, every order to its trading host, each on a connection never
    stale - and a third connection of the same kind, to Binance."""

    def __init__(self):
        super().__init__()
        self.metals = B.Line(F_HOST)

    def warm(self):
        """Every connection open, just before a whole minute that looks at a market: its prices, its books, its order."""
        return [x.warm() for x in (self.metals, self.read, self.trade)] == [True, True, True]


class Metals:
    """The three perpetuals as TZ-88's `Metals` gives them to `forecast`: the price of a metal at a second is the close of
    the minute that ended there, asked of Binance once and kept."""

    def __init__(self, line):
        self.line, self.at = line, {}

    def price(self, symbol, u):
        if (symbol, u) not in self.at:
            self.at[symbol, u] = self.ask(symbol, u)
        return self.at[symbol, u]

    def ask(self, symbol, u):
        q = urllib.parse.urlencode({"symbol": symbol, "interval": "1m", "startTime": (u - 60 * CANDLES) * 1000,
                                    "endTime": u * 1000 - 1, "limit": CANDLES})
        try:
            status, _h, data, _none, _ms = self.line("GET", F_HOST, "/fapi/v1/klines?" + q,
                                                     [("User-Agent", UA), ("Accept", "application/json")])
        except (OSError, http.client.HTTPException) as exc:
            raise Unread("%s: %s" % (symbol, type(exc).__name__))
        if status != 200:
            doc = K.json_of(data)
            said = str(doc.get("msg")) if isinstance(doc, dict) else ""      # a refusal of Binance's may name the address
            raise Unread("%s: %d %s" % (symbol, status, re.sub(r"[0-9]{1,3}(\.[0-9]{1,3}){3}", "<address>", said)[:120]))
        try:
            return candle_of(data, u)
        except Unread as exc:
            raise Unread("%s: %s" % (symbol, exc))

    def prune(self, now):
        """What a forecast may ask for again kept - the prices at the index's readings - and an hour of the minutes'."""
        self.at = {(s, u): p for (s, u), p in self.at.items() if u > now - (KEEP_S + 5 * 86400 if u % 3600 == 0 else 3600)}

# ---- the unit --------------------------------------------------------------------------------------------------------


class Unit(B.Unit):
    """TE1 live: GF1's unit - its records, its money, its orders carried to their ends, its holds, its stops and its loop -
    with TZ-88's rule at every whole minute in the place of the informed orders."""

    def __init__(self, paths, k, tg, clock=time.time, sleep=time.sleep, dry=False):
        super().__init__(paths, k, tg, clock=clock, sleep=sleep, dry=dry)
        self.metals, self.metals_t = Metals(k.transport.metals), clock()
        self.values, self.looks, self.shown, self.fed = {}, {}, {}, False
        self.now_at, self.said_not = None, {}      # the index by the metals, for «Статус»; why a side was last not bought

    # -- the listing: the events, their markets, the values published --------------------------------------------------

    def feed(self):
        """The series' listing, whole, every FEED_S: every market of the events that trade or closed in KEEP_S, with
        those it still holds. From it the calendar the rule counts trading days by, and every value published."""
        now = self.clock()
        self.due["feed"] = now + FEED_S
        docs = self.pages("/markets", {"series_ticker": T.SERIES, "min_close_ts": int(now) - KEEP_S, "limit": 1000},
                          "markets")
        if docs is None:
            self.hour["feed_errors"] += 1
            if now - self.feed_t > PENDING_MAX_S:
                raise Wait("READ", "the listing unread for %d s" % (now - self.feed_t))
            return
        self.feed_t, frame, days = now, {}, collections.defaultdict(list)
        for m in docs:
            f = facts(m)
            if f is not None:
                frame[m["ticker"]] = f
                days[B.day_of(m["ticker"])].append(m)
        held = {o["ticker"] for o in self.orders.values() if o.get("status") in DONE and "value" not in o} - set(frame)
        if held:
            frame.update(self.listing(sorted(held)) or {})
        self.frame, EVENTS[:] = frame, sorted(days)
        for d in days:
            try:
                v = T.value_of(days[d], d)
            except (AssertionError, ValueError, AttributeError) as exc:
                v = None
                self.j.write("value", day=G.day_tag(d), error=str(exc)[:120])
            if v is not None and self.values.get(d) != (v["value"], v["settled_us"]):
                self.values[d] = v["value"], v["settled_us"]
                self.j.write("value", day=G.day_tag(d), value=v["value"], settled=v["settled_us"] / US)
        self.values = {d: v for d, v in self.values.items() if d in days}
        self.metals.prune(now)
        self.fed = True

    # -- the rule at a whole minute ------------------------------------------------------------------------------------

    def watched(self, m):
        """The markets a whole minute looks at: TZ-88's minutes of each - after its opening, before its close."""
        return sorted(t for t, f in self.frame.items() if f["status"] == "active" and f.get("strike") and
                      f["open"] // 60 * 60 + 60 <= m and m * US < f["close_us"])

    def forecasts(self, m, act):
        """TZ-88's `forecast` at minute m for each date with a market looked at: {date: (the mean of the index's
        logarithm, its deviation)}, a date with no value public yet absent, and one whose mean stands FAR from the middle
        strike, which is told. None where a metal's price is not given."""
        got = {}
        for d in sorted({B.day_of(t) for t in act}):
            try:
                f = T.forecast(d, [m], self.values, self.metals, T.WEIGHTS)[0]
            except Unread as exc:
                self.hour["metals_errors"] += 1
                self.j.write("metals", m=m, error=str(exc)[:200])
                if m - self.metals_t > PENDING_MAX_S:
                    self.daily("metals")
                return None
            strikes = sorted(x["strike"] for t, x in self.frame.items() if x.get("strike") and B.day_of(t) == d)
            if f is None:
                continue
            if abs(f[0] - math.log(strikes[len(strikes) // 2])) > FAR:
                self.hour["far"] += 1
                self.j.write("far", m=m, day=G.day_tag(d), mean=round(f[0], 6))
                self.daily("far")
                continue
            got[d] = f
        self.metals_t = m
        return got

    def minute(self, m):
        """One whole minute: the forecast by the metals' last closed candles, the open markets' books in one read, both
        sides of each looked at by TZ-88's `edges`, and an order for each side whose look and the look a minute before it
        both hold the edge, by TZ-88's `purchase` - the most the edge makes of a dollar first."""
        self.hour["minutes"] += 1
        act = self.watched(m)
        why = "hold" if self.st.get("hold") is not None else "loading" if not self.fed or self.cash is None else None
        path = self.forecasts(m, act) if act and not why else {}
        if path is None:
            path, why = {}, "metals"
        if not act:
            self.metals_t = m
        bk = self.books(act) if path else {}
        s = round(self.clock() - m, 2)
        if why or s > MINUTE_LATE_S:
            self.hour["missed"] += 1
            self.j.write("minute", m=m, s=s, n=len(act), missed=why or "late")
            return
        picks, seen, quotes = [], {}, {}
        for t in sorted(bk):
            asks = {side: ask_in(bk[t], side) for side in ("yes", "no")}
            q = (m, 1 - asks["no"][0], asks["yes"][0])
            quotes[t] = [str(q[1]), str(q[2]), str(asks["no"][1]), str(asks["yes"][1])]
            looks = T.edges([m], [q], [path.get(B.day_of(t))], self.frame[t]["strike"])
            for side, (_a, n) in asks.items():
                look, was = looks[side][0], self.looks.get((t, side))
                seen[t, side] = m, look
                if was is not None and was[0] == m - 60 and T.purchase([was[1], look]) and not self.taken(t, side):
                    picks.append((-look[2] / float(look[0]), t, side, look, min(SIZE, Fr(int(n)))))
        self.looks = seen
        self.told(m, s, act, bk, path, quotes)
        for _v, t, side, look, n in sorted(picks, key=lambda x: x[:3]):
            self.term_check()
            self.buy(t, side, m, look[0], 0, look[1], bk[t], n)

    def told(self, m, s, act, bk, path, quotes):
        """The minute's line of the journal, from which each of its looks is made again: the metals' prices, each date's
        base, mean and deviation, and the quotes that changed since the line before it - all of them once an hour."""
        if m % 3600 == 0 or self.shown.get("m") != m - 60:
            self.shown = {}
        new = {t: q for t, q in quotes.items() if self.shown.get(t) != q}
        f = {}
        for d, (mean, sd) in path.items():
            base = next(b for b in T.before(d) if b in self.values and self.values[b][1] + T.PUBLIC_S * US <= m * US)
            f[G.day_tag(d)] = [G.day_tag(base), round(mean, 8), round(sd, 8)]
            self.now_at = d, math.exp(mean), base
        self.shown.update(new, m=m)
        self.j.write("minute", m=m, s=s, n=len(act), unread=len(act) - len(bk) if path else 0, f=f, q=new, p={
            x: self.metals.at.get((x, m)) for x in T.SYMBOLS} if path else {})

    def held(self):
        """{market: [the Yes, the No contracts it bought there]}, of the markets not paid yet. Kalshi closes a Yes against a
        No of one market at once and pays the pair's dollar, whatever the market answers."""
        got = collections.defaultdict(lambda: [Fr(0), Fr(0)])
        for o in self.orders.values():
            if o.get("status") == "filled" and "value" not in o:
                got[o["ticker"]][o["side"] == "no"] += R.fx(o["fill"])
        return got

    def money(self):
        """GF1's, the dollar of every pair held taken off what stands open and at risk: it is paid already."""
        x, pairs = super().money(), sum((min(h) for h in self.held().values()), Fr(0))
        return dict(x, open=x["open"] - pairs, risk=x["risk"] - pairs)

    def tally(self):
        """GF1's, what stands open told apart: the contracts closed by the other side of their market - `shut`, the markets,
        and `known`, what they made, which no answer changes - and the rest, their count, cost and worth."""
        x, both = super().tally(), {t: h for t, h in self.held().items() if min(h)}
        x.update(shut=len(both), known=Fr(0))
        for t, h in both.items():
            n, f = min(h), self.frame.get(t, {})
            cost = sum((self.cost(o) * n / h[o["side"] == "no"] for o in self.orders.values() if o["ticker"] == t and
                        o.get("status") == "filled" and "value" not in o), Fr(0))
            x["known"] += n - cost
            x["open"] -= cost
            x["open_n"] -= sum(1 for o in self.bought() if o["ticker"] == t and "value" not in o and h[
                o["side"] == "no"] == n)
            x["last"] -= n if f.get("last") is not None else 0
            x["bid"] -= n * ((f.get("yb") or 0) + (0 if f.get("ya") is None else 1 - f["ya"]))
        return x

    def buy(self, t, side, m, a, sig_us, p, book, count=SIZE, kind="rule"):
        """One order at the ask `a`, for a side whose chance is `p`: `count` contracts, by the rule as many whole ones of
        them as the ceiling and the cash pay for, each that closes one of the other side bringing its pair's dollar; its
        line written before it is sent and its answer before anything else. Returns what became of it."""
        room = {"ceiling": R.fx(self.st["ceil"]) - self.money()["risk"], "cash": self.cash or Fr(0)}
        tight, h = min(room, key=room.get), self.held()[t]
        free = max(h[side == "yes"] - h[side == "no"], Fr(0))

        def takes(n):
            return B.cap_of(a, n) - min(n, free)
        n = next((x for x in range(int(count), 0, -1) if takes(Fr(x)) <= room[tight]), 0) if kind == "rule" else \
            count if takes(count) <= room[tight] else 0
        why = "dry" if self.dry and kind == "rule" else "series" if not self.series_ok(T.SERIES) else \
            "refused before" if any(self.orders[c].get("status") == "refused" for c in self.by_t.get(t, ())) else \
            None if n else tight
        if why is not None:
            self.hour["not:" + why] += 1
            if self.said_not.get((t, side)) != why:       # the same side for the same ground every minute: one line
                self.said_not[t, side] = why
                self.j.write("not", ticker=t, side=side, m=m, ask=str(a), chance=round(float(p), 6), why=why)
            if why in ("cash", "ceiling", "series"):
                self.daily(why)
            return why
        coid, cap, chance = "te1-" + os.urandom(8).hex(), B.cap_of(a, Fr(n)), float(p)
        self.note(coid, kind=kind, ticker=t, side=side, m=m, price=str(a), count=str(Fr(n)), cap=str(cap), t=self.clock(),
                  chance=round(chance, 6), at_ask=str(B.offered(book, side, a, a)[1]), deep=str(deep(book, side, chance)),
                  status="sent")
        r = self.call("POST", "/portfolio/events/orders", body=order_body(t, coid, side, a, Fr(n)))
        got = self.answer(coid, r)
        if got in DONE:
            self.cash -= takes(Fr(n))    # until the ledger reads the account again
        return got

    def own_resting(self):
        """The unit's own orders among the subaccount's resting ones - none, its orders being immediate or cancel: each
        found is cancelled by its id. How many, or None where the list did not read."""
        rows = self.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        mine = [o for o in rows or () if str(o.get("client_order_id") or "").startswith("te1-")]
        for o in mine:
            self.k.call("DELETE", "/portfolio/events/orders/" + urllib.parse.quote(o["order_id"], safe=""),
                        query={"market_ticker": o["ticker"], "subaccount": SUB})
        return None if rows is None else len(mine)

    def check(self):
        """The highest its settled result has stood, kept with its state, and the stop where that result has fallen
        FALL_LIMIT from there; then GF1's reading by dates."""
        made, high = -self.money()["lost"], R.fx(self.st.get("high", "0"))
        if made > high:
            self.st["high"] = str(made)
        elif high - made >= FALL_LIMIT:
            raise Stop("FALL", "the settled result %s USD, %s at its highest" % (R.usd_signed(made), R.usd_signed(high)))
        super().check()

    # -- what the Boss reads -------------------------------------------------------------------------------------------

    def report(self, text, silent=False):
        """GF1's messages in this unit's name, that of its start its own."""
        return super().report(STARTED if text.startswith("GF1 запущен") else text.replace("GF1", "TE1"), silent)

    def daily(self, why):
        """What keeps a purchase from being made, told the Boss once a UTC day."""
        day, told = int(self.clock() // G.DAY), self.st.setdefault("told", {})
        if told.get(why) != day:
            told[why] = day
            self.report("TE1 · " + {
                "cash": "на субсчёте Kalshi не хватает денег на покупку — бот её пропустил.",
                "ceiling": "бот дошёл до своего предела %s $ — покупки сверх него пропускает." % R.usd(R.fx(self.st["ceil"]), 0),
                "series": "Kalshi изменила комиссию на этом рынке — бот не покупает до решения Архитектора.",
                "metals": "Binance больше десяти минут не отдаёт цены металлов — бот не покупает, пока они не вернутся. "
                          "От вас ничего не нужно.",
                "far": "прогноз индекса слишком далеко от ставок Kalshi — бот на них не покупает, Архитектор разберёт."}[why],
                silent=True)

    def lines(self, x):
        """What every report says: the cash, the open purchases, the loss against its limit, the reading."""
        rd, n = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"}), len(self.units())
        nxt = [k for k in LOOKS if k > rd["n"]]
        read = "EARN после %d дней — заработок доказан" % rd["n"] if rd["verdict"] == "EARN" else \
            "NO EARN после %d дней" % rd["n"] if rd["verdict"] == "NO EARN" else \
            "решения нет; готово дней: %d, %s" % (n, "следующая — после %d" % nxt[0] if nxt else "проверок больше нет")
        got = ["Свободные деньги бота на Kalshi: %s" % (R.usd(self.cash) + " $" if self.cash is not None else
                                                        "ещё не прочитаны")]
        if x["open_n"]:
            got.append("Ждут расчёта: %d, куплены за %s $; сейчас по последним сделкам %s $, по лучшей цене покупки %s $ — "
                       "это не убыток, бот держит до расчёта" % (x["open_n"], R.usd(x["open"]), R.usd(x["last"]),
                                                                 R.usd(x["bid"])))
        else:
            got.append("Ждут расчёта: 0")
        if x["shut"]:
            got.append("Закрыты встречной ставкой: %d, их итог %s $ уже известен, в общий войдёт с расчётом дня" % (
                x["shut"], R.usd_signed(x["known"])))
        got += ["Бот остановится сам, если рассчитанные сделки потеряют %s $ или их итог упадёт на %s $ от лучшего; сейчас "
                "итог %s $, лучший %s $" % (R.usd(LOSS_LIMIT, 0), R.usd(FALL_LIMIT, 0), R.usd_signed(
                    -self.money()["lost"]), R.usd_signed(R.fx(self.st.get("high", "0")))), "Проверка по дням: " + read]
        h = self.st.get("hold")
        if h is not None:
            got.append("Пауза с %s: %s" % (M.clock_text(h["t"], self.clock()), HELD[h["reason"]]))
        elif self.clock() - self.metals_t > PENDING_MAX_S:
            got.append("Цены металлов не читаются с %s — покупок нет" % M.clock_text(self.metals_t, self.clock()))
        return got

    def status_text(self):
        """«Статус»: the rule in one line, the results, what every report says and the index by the metals. No request."""
        x, start = self.tally(), self.st.get("start_ts", 0)
        got = ["TE1 · Kalshi, индекс металлов для электромобилей · покупает там, где цена отстала от металлов, до %s "
               "контрактов за раз" % R.usd(SIZE, 0),
               "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
               R.utc(start)[:16].replace("T", " "),
               "Рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (x["n"], x["won"], x["n"] - x["won"],
                                                                        R.usd_signed(x["result"]))] + self.lines(x)
        if self.now_at is not None and self.now_at[2] in self.values:
            d, level, base = self.now_at
            got.append("Индекс %s по металлам сейчас около %s; последний опубликованный — %s за %s" % (
                time.strftime("за %d.%m", time.gmtime(d)), R.usd(Fr(level), 1), R.usd(Fr(self.values[base][0]), 2),
                time.strftime("%d.%m", time.gmtime(base))))
        return "\n".join(got)

    def trades_text(self):
        """«Сделки»: the last settled and the last bought, newest first. No request."""
        now, mine = self.clock(), sorted(self.bought(), key=lambda o: -o["t"])
        done = sorted((o for o in mine if "value" in o), key=lambda o: (-o["settled"], -o["t"]))
        wait = [o for o in mine if "value" not in o]
        day = [B.back_of(o) - self.cost(o) for o in done if o["settled"] > now - 86400]

        def line(o, tail=""):
            n = R.fx(o["fill"])
            return "%s — «%s», %s по %s $%s" % (name_of(o["ticker"]), {"yes": "да", "no": "нет"}[o["side"]],
                                                R.usd(n, 0 if n.denominator == 1 else 2), R.usd(R.fx(o["price"])), tail)
        won = sum(1 for y in day if y > 0)
        return "\n".join(
            ["TE1 · сделки", "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                len(day), won, len(day) - won, R.usd_signed(sum(day, Fr(0)))), "",
             "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))] +
            [line(o, " → %s $" % R.usd_signed(B.back_of(o) - self.cost(o))) for o in done[:TRADES_DONE]] +
            ["", "Ждут расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))] +
            [line(o) for o in wait[:TRADES_OPEN]])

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


def open_venue(paths, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    """Kalshi's client over the three venues' connections, and Telegram's; over a stand-in the client's pace too is on its
    clock, never on the host's."""
    kid, seed = R.load_key(paths)
    k = K.Kalshi(transport or Venues(), kid, seed, clock=clock, sleep=sleep, mono=clock if transport else time.monotonic)
    return k, R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))


def ready_flow(u):
    """G-READY's reads and checks over a unit's own reads: (checks, facts)."""
    f, k = {}, u.k
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    rows = u.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances")
    f["subaccounts"] = sorted({x.get("subaccount_number") for x in rows}) if rows is not None else None
    f["cash"] = R.sub_cash(rows, SUB, SHARD)
    f["own_resting"] = u.own_resting()
    f["series"] = u.series_ok(T.SERIES)
    u.feed()
    m = int(u.clock() // 60) * 60
    act = u.watched(m)
    f["open"], f["values"] = len(act), len(u.values)
    path = u.forecasts(m, act) if act else {}
    f["forecast"] = {G.day_tag(d): [round(math.exp(x[0]), 2), "%.2f%%" % (100 * x[1])] for d, x in (path or {}).items()}
    try:
        f["metals"] = {s: u.metals.price(s, m) for s in T.SYMBOLS}
    except Unread as exc:
        f["metals"] = str(exc)
    try:
        f["bot"] = bool(u.tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    return {"R1 the exchange trading": f["trading"],
            "R2 this key's one subaccount %d: Kalshi's listing of balances holds its rows alone" % SUB:
                f["subaccounts"] == [SUB],
            "R3 its cash on shard 0 at least %s USD" % R.usd(READY_CASH, 0): f["cash"] is not None and f["cash"] >=
                READY_CASH,
            "R4 none of the unit's own orders resting": f["own_resting"] == 0,
            "R5 the series at the fee type %s" % FEE_TYPE: f["series"],
            "R6 an event open, at least %d markets" % MARKETS_MIN: f["open"] >= MARKETS_MIN,
            "R7 Binance's prices of the three metals": isinstance(f["metals"], dict),
            "R8 a forecast made for every event open": bool(path) and set(path) == {B.day_of(t) for t in act},
            "R9 the bot answers, its chat pinned": f["bot"]}, f


def fact_text(f):
    return {x: str(v) if isinstance(v, Fr) else v for x, v in f.items()}


def mode_ready(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        R.floors()
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)

    class Dry(Unit):                     # it reads: no journal, no order's line, no state, no message
        def note(self, coid, **fields):
            raise GuardError("a write in ready")

        def report(self, text, silent=False):
            return True

    u = Dry(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    u.j = types.SimpleNamespace(write=lambda kind, **kw: out("READ %s %s" % (kind, kw)) if "error" in kw else None)
    checks, f = ready_flow(u)
    out("ACCOUNT %s" % fact_text(f))
    return 0 if R.print_checks("G-READY", checks) else 4


GATES = ("G-ALONE", "G-BOOKS", "G-BUY", "G-FEE", "G-NONE", "G-LOOK")


def first_updates(tg, sleep):
    """The chat's pending updates, asked again for half a minute: Telegram answers `409 Conflict` while it still holds the
    last poll of the bot that spoke here before."""
    for n in range(6):
        try:
            return tg.updates(None, 0)
        except R.TgError as exc:
            if n == 5:
                raise
            out("TELEGRAM %s; asked again in 5 s" % str(exc)[:120])
            sleep(5)


def prove_flow(paths, k, tg, clock=time.time, sleep=time.sleep):
    """G-PROVE over the unit's own code: G-READY; its state begun, its ceiling LIMIT; G-ALONE - no order of anyone's resting
    on the subaccount, which KM1's stop left empty; GF1's prove_order - G-BOOKS, G-BUY, G-FEE, G-NONE; then the unit's own
    loop, buying nothing, until two whole minutes running have been looked at - G-LOOK. Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    assert not (R.load_json(paths.state) or {}).get("served"), "BLOCKED: the unit has served: its state is its own"
    u = Unit(paths, k, tg, clock=clock, sleep=sleep, dry=True)
    checks, f = ready_flow(u)
    rec["ready"], rec["facts"] = checks, fact_text(f)
    if not R.print_checks("G-READY", checks):
        rec["pass"] = False
        return rec
    u.cash = f["cash"]
    u.st = {"v": 1, "start_ts": int(clock()), "b0": str(f["cash"]), "ceil": str(LIMIT), "code_sha256": code_sha(),
            "reading": {"n": 0, "verdict": "UNDECIDABLE"}}
    ups = first_updates(tg, sleep)       # a command the chat still holds from before this run is not this run's
    u.st["tg_offset"] = max(x["update_id"] for x in ups) + 1 if ups else None
    tg.send("TE1 · KM1 завершён, теперь в этот чат пишет новый бот — TE1. Идёт проверка, около пяти минут; нажимать ничего "
            "не нужно.", silent=M.asleep(clock()))
    u.save()
    try:
        rest = u.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        rec["rest"], rec["G-ALONE"] = None if rest is None else len(rest), rest == []
        if rec["G-ALONE"]:
            B.prove_order(u, rec)
        t0, looked = clock(), []
        while all(rec.get(g) for g in GATES[:-1]) and not rec.get("G-LOOK") and clock() - t0 < PROVE_LOOK_S:
            was = u.hour["minutes"], u.hour["missed"]
            u.step()
            if u.hour["minutes"] > was[0]:
                looked = looked + [u.last_m] if u.hour["missed"] == was[1] and u.looks else []
            rec["G-LOOK"] = len(looked) >= 2
        rec["look"] = {"minutes": looked, "sides": len(u.looks), "edge": round(max(
            (x[1][2] for x in u.looks.values() if x[1]), default=0), 4), "not": u.hour["not:dry"]}
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
    u.st.pop("hold", None)
    u.save()
    rec["counts"], rec["pass"] = dict(u.hour), all(rec.get(g) for g in GATES)
    return rec


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    if transport is None:
        ok, _checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host"
        R.floors()
    R.ensure_dir(paths.var)
    if R.proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    k, tg = open_venue(paths, transport, tg_transport, clock, sleep)
    rec = prove_flow(paths, k, tg, clock, sleep)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    out("ACCOUNT %s" % rec["facts"])
    for g in GATES:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: resting %s; books %s; bought %s, on a connection opened before it %s; a bid nothing "
        "meets: %s; looked at %s; stop %s" % (n, rec.get("rest"), rec.get("books"), rec.get("buy"), rec.get("warm"),
                                              rec.get("none"), rec.get("look"), rec.get("stop")))
    out("G-PROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    return 0 if rec["pass"] else 4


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
        u.report("TE1: ошибка в работе — systemd запустит его снова через минуту; купленное держится.")
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi, Binance and Telegram -------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += max(s, 0)


class World:
    """Events of KXTRUEV's kind and the metals they are read from, by a generator of its own, the same on every run: three
    prices walking minute by minute; an index that follows them by the rule's weights and a rest of its own, read at 17:00
    in New York and published the day after; fifteen strikes, their maker quoting by the prices of two hours and a half
    before, a few cents wide, moving his quotes between whole minutes."""

    def __init__(self, first, days, seed=5):
        self.x, self.t0, n = seed, first - 4 * 86400, (days + 6) * 1440
        self.closes = {}
        for s, level, sd in zip(T.SYMBOLS, (6.0, 1600.0, 1500.0), (0.0006, 0.0006, 0.0008)):
            p, got = math.log(level), []
            for _i in range(n):
                p += sd * self.bell()
                got.append(math.exp(p))
            self.closes[s] = got
        self.quiet = set()               # (symbol, minute) of candles without a trade
        self.events, self.value = {}, {}
        dates = [d for d in (first + 86400 * i for i in range(-3, days)) if time.gmtime(d).tm_wday < 5]
        level = 1000.0
        for i, d in enumerate(dates):
            if i:
                b = dates[i - 1]
                level *= math.exp(self.lead(read_at(b), read_at(d)) + 0.0022 * self.bell())
            self.value[d] = round(level, 2)
        for i, d in enumerate(dates):
            strikes = [round(self.value[dates[max(i - 2, 0)]] + 10 * j, 2) for j in range(-7, 8)]
            w = {"open": d + 4200, "close": d + 86400 + 17940, "paid": d + 86400 + 50700 + self.rnd(3600), "value":
                 "%.2f" % self.value[d], "markets": {}}
            for k in strikes:
                w["markets"]["%s-%s-T%.2f" % (T.SERIES, G.day_tag(d), k)] = {
                    "strike": k, "quotes": self.maker(d, dates[max(i - 1, 0)], k, w) if i else [],
                    "result": "yes" if self.value[d] > k else "no"}
            self.events[d] = w

    def rnd(self, k):
        self.x = (self.x * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        return (self.x >> 33) % k

    def bell(self):
        """A draw near the normal, of deviation 1: twelve uniform ones."""
        return sum(self.rnd(10000) for _i in range(12)) / 10000 - 6.0

    def price(self, symbol, u):
        """The close of the minute that ended at `u`: what TZ-88's `Metals` reads of the publisher's archive."""
        return self.closes[symbol][(u - 60 - self.t0) // 60]

    def lead(self, a, b):
        return sum(w * math.log(self.price(s, b) / self.price(s, a)) for s, w in zip(T.SYMBOLS, T.WEIGHTS))

    def maker(self, d, b, k, w):
        quotes, end = [], read_at(d)
        for i in range(1, (w["close"] - w["open"]) // 60):
            if i > 1 and self.rnd(11):
                continue
            t = min(w["open"] + 60 * i, end)
            mean = math.log(self.value[b]) + self.lead(read_at(b), max(t - 9000, read_at(b)))
            p = T.student5((mean - math.log(k)) / math.sqrt(0.0045 ** 2 + 0.0115 ** 2 * max(0, end - t) / 82800))
            mid, half = round(100 * p) + self.rnd(9) - 4, 1 + self.rnd(3)
            yb, ya = min(max(mid - half, 0), 99), min(max(mid + half, 1), 100)
            quotes.append((w["open"] + 60 * i - 30 + self.rnd(20), Fr(yb, 100), Fr(ya, 100)))
        return quotes


class Fake:
    """Kalshi's Trade API as KM1's key meets it, Binance's candles and Telegram's Bot API, in process, over a World served
    as of the clock. The listing is a copy up to fifteen seconds old, as Kalshi caches it; a request takes `lat` seconds
    beside the client's own pause; an order meets the book of its instant, a level of it `depth` contracts; its record is
    listed after `olag` reads and its fill after `flag`. Beside them what KM1 left on the subaccount, which the unit must
    leave alone."""
    signed = 40                          # the first requests whose Ed25519 signature is verified

    def __init__(self, clock, pub, kid, world, cash=Fr(49), chat=777003):
        self.clock, self.pub, self.kid, self.world, self.cash, self.chat = clock, pub, kid, world, cash, chat
        self.orders, self.fills, self.paid, self.log, self.left = [], [], set(), [], {}
        self.net = collections.Counter()         # each market's contracts, Yes above zero: Kalshi holds one side alone
        self.left_orders, self.edit, self.better = [], {}, {}      # edit: a market's fields changed; better: a small quote
        self.lat, self.depth, self.olag, self.flag, self.skew, self.reads = 0.05, Fr(100), 1, 1, 0, collections.Counter()
        self.down, self.answers, self.gone, self.boom, self.fee = {}, {}, 0, False, {}       # down: a path, until when
        self.updates, self.sent, self.uid, self.tg_down, self.busy, self.on_poll = [], [], 100, False, 0, []
        self.market_of = {t: (d, x) for d, w in world.events.items() for t, x in w["markets"].items()}
        self.at = {t: [q[0] for q in x["quotes"]] for t, (_d, x) in self.market_of.items()}

    def reply(self, status, doc):
        return status, {"date": email.utils.formatdate(self.clock() + self.skew, usegmt=True)}, \
            json.dumps(doc).encode("utf-8"), None, 5

    def err(self, status, code, details=""):
        return self.reply(status, {"error": {"code": code, "message": code, "details": details}})

    def quote(self, t, at):
        i = bisect.bisect_right(self.at[t], at)
        return self.market_of[t][1]["quotes"][i - 1][1:] if i else (Fr(0), Fr(1))

    def book(self, t):
        yb, ya = self.quote(t, self.clock())
        yes, no = ({yb: self.depth} if yb > 0 else {}), ({1 - ya: self.depth} if ya < 1 else {})
        if t in self.better:             # fewer contracts than one, a cent better on both sides
            (yes.update({yb + Fr(1, 100): self.better[t]}), no.update({1 - ya + Fr(1, 100): self.better[t]}))
        return yes, no

    def market(self, t, at):
        d, x = self.market_of[t]
        w = self.world.events[d]
        st = "active" if w["open"] <= at < w["close"] else "initialized" if at < w["open"] else \
            "finalized" if at >= w["paid"] else "closed"
        yb, ya = self.quote(t, at) if st == "active" else (Fr(0), Fr(1))
        m = {"ticker": t, "event_ticker": t.rsplit("-", 1)[0], "market_type": "binary", "exchange_index": 0, "status": st,
             "open_time": iso(w["open"]), "close_time": iso(w["close"]), "strike_type": "greater", "floor_strike": x["strike"],
             "yes_bid_dollars": "%.4f" % yb, "yes_ask_dollars": "%.4f" % ya, "volume_fp": "0.00",
             "last_price_dollars": "%.4f" % ((yb + ya) / 2), "result": "", "expiration_value": ""}
        if st == "finalized":
            m.update(result=x["result"], settlement_value_dollars="1.0000" if x["result"] == "yes" else "0.0000",
                     settlement_ts=iso(w["paid"]), expiration_value=w["value"])
        m.update(self.edit.get(t, {}))
        return m

    def pay(self):
        """What the account holds of a market paid since is credited, as Kalshi does, before anything lists it."""
        for t in [t for t in self.net if t not in self.paid]:
            d, x = self.market_of[t]
            if self.clock() >= self.world.events[d]["paid"]:
                self.paid.add(t)
                self.cash += max(self.net[t] if x["result"] == "yes" else -self.net[t], 0)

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
            assert one.get("subaccount") == "1", "a read of the account naming no subaccount: %s" % p
        if p == "/exchange/status":
            return self.reply(200, {"trading_active": True})
        if p == "/portfolio/subaccounts/balances":
            return self.reply(200, {"subaccount_balances": [
                {"subaccount_number": 1, "exchange_index": 0, "balance": "%.6f" % self.cash}]})
        if p == "/series/" + T.SERIES:
            return self.reply(200, {"series": dict({"ticker": T.SERIES, "fee_type": "quadratic", "fee_multiplier": 1},
                                                   **self.fee)})
        if p == "/markets":
            at = self.clock() - self.clock() % 15
            ts = one["tickers"].split(",") if "tickers" in one else [
                t for d, w in self.world.events.items() if at >= w["open"] - 600 and w["close"] >= int(one["min_close_ts"])
                for t in w["markets"]] if one.get("series_ticker") == T.SERIES else []
            return self.reply(200, {"cursor": "", "markets": [self.market(t, at) for t in ts if t in self.market_of]})
        if p == "/markets/orderbooks":
            return self.reply(200, {"orderbooks": [{"ticker": t, "orderbook_fp": {
                k: [["%.4f" % x, "%.2f" % s] for x, s in sorted(side.items())] for k, side in zip(
                    ("yes_dollars", "no_dollars"), self.book(t))}} for t in q["tickers"]]})
        if p == "/portfolio/positions":
            net = collections.Counter(self.left)
            for t, n in self.net.items():
                net[t] += n if t not in self.paid else 0
            return self.reply(200, {"cursor": "", "market_positions": [
                {"ticker": t, "position_fp": "%.2f" % n} for t, n in sorted(net.items()) if n]})
        if p == "/portfolio/fills":
            self.reads["fills"] += 1
            return self.reply(200, {"cursor": "", "fills": [
                {k: v for k, v in f.items() if k != "_seen"} for f in self.fills if f["_seen"] <=
                self.reads["fills"] and one.get("order_id") in (None, f["order_id"])]})
        if p == "/portfolio/orders" and method == "GET":
            self.reads["orders"] += 1
            return self.reply(200, {"cursor": "", "orders": [
                {k: v for k, v in o.items() if k != "_seen"} for o in self.orders + self.left_orders if o["_seen"] <=
                self.reads["orders"] and one.get("ticker") in (None, o["ticker"]) and one.get("status") in (
                    None, o["status"])]})
        if p == "/portfolio/events/orders" and method == "POST":
            return self.order(json.loads(body.decode("utf-8")))
        raise AssertionError("a request the unit never makes: %s %s" % (method, p))

    def order(self, b):
        assert set(b) == {"ticker", "client_order_id", "side", "count", "price", "time_in_force",
                          "self_trade_prevention_type", "subaccount"} and b["subaccount"] == 1 and b[
                              "time_in_force"] == "immediate_or_cancel" and b["client_order_id"].startswith("te1-"), b
        if self.boom:
            raise IndexError("a fault of the stand-in's, which no code of the unit's catches")
        w = self.answers.get(b["ticker"], self.answers.get("*"))
        if w and w[0] != "lose":
            return self.err(*w)
        if self.market(b["ticker"], self.clock())["status"] != "active":
            return self.err(409, "market_inactive")
        yes, no = self.book(b["ticker"]) if not self.gone else ({}, {})
        self.gone = max(self.gone - 1, 0)
        side, y, count, got, paid, fee, met = b["side"], Fr(b["price"]), Fr(b["count"]), Fr(0), Fr(0), Fr(0), []
        n, held = len(self.orders) + 1, self.net[b["ticker"]]
        oid = "%08x-0000-4000-8000-%012x" % (0x7e100000 + n, n)
        for p in sorted(yes if side == "ask" else no, reverse=True):     # the best bid of the other side first
            at = p if side == "ask" else 1 - p
            take = min(count - got, (yes if side == "ask" else no)[p])
            if take <= 0 or (at < y if side == "ask" else at > y):
                break
            px = at if side == "bid" else 1 - at
            cut = Fr(math.ceil(Fr(7, 100) * take * px * (1 - px) * 10000), 10000)
            got, paid, fee = got + take, paid + take * px, fee + cut
            met.append({"fill_id": "f-%d-%s" % (n, p), "trade_id": "f-%d-%s" % (n, p), "order_id": oid, "ticker":
                               b["ticker"], "outcome_side": "yes" if side == "bid" else "no", "count_fp": "%.2f" % take,
                               "yes_price_dollars": "%.4f" % at, "no_price_dollars": "%.4f" % (1 - at), "fee_cost":
                               "%.6f" % cut, "is_taker": True, "created_time": iso(self.clock()), "_seen":
                               self.reads["fills"] + self.flag})
        pairs = min(got, max(-held if side == "bid" else held, 0))       # what it closes of the other side, paid at once
        if paid + fee - pairs > self.cash:
            return self.err(400, "insufficient_balance")
        self.cash -= paid + fee - pairs
        self.net[b["ticker"]] += got if side == "bid" else -got
        self.fills += met
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": b["ticker"],
                            "status": "executed" if got == count else "canceled", "fill_count_fp": "%.2f" % got,
                            "_seen": self.reads["orders"] + self.olag})
        if w and w[0] == "lose":
            raise OSError(104, "connection reset")
        return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": "%.2f" % got,
                                "remaining_count": "0.00", "ts_ms": 1})

    def binance(self, method, host, path_qs, headers, body=None, timeout=None):
        """Binance's `GET /fapi/v1/klines`: the candles that opened from startTime to endTime, `limit` at most, the one
        still running among them where it is asked for."""
        path, _q, qs = path_qs.partition("?")
        one = {k: v[-1] for k, v in urllib.parse.parse_qs(qs).items()}
        self.clock.sleep(3 * self.lat)
        self.reads["binance"] += 1
        assert method == "GET" and path == "/fapi/v1/klines" and one["interval"] == "1m" and not body and set(
            dict(headers)) == {"User-Agent", "Accept"}, path_qs
        s = one["symbol"]
        if self.clock() < self.down.get(s, 0) or self.clock() < self.down.get("binance", 0):
            raise OSError(110, "timed out")
        if s in self.answers:
            return self.answers[s][0], {}, json.dumps(self.answers[s][1]).encode(), None, 1
        rows, t = [], -(-int(one["startTime"]) // 60000) * 60
        while t * 1000 <= min(int(one["endTime"]), self.clock() * 1000) and len(rows) < int(one["limit"]):
            c = repr(self.world.price(s, t + 60))
            quiet = (s, t) in self.world.quiet or (s, "all") in self.world.quiet
            rows.append([t * 1000, c, c, c, c, "0" if quiet else "5.1", t * 1000 + 59999, "30", 0 if quiet else 7, "2", "12",
                         "0"])
            t += 60
        return 200, {}, json.dumps(rows).encode(), None, 1

    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name, params = path_qs.rsplit("/", 1)[1], json.loads(body.decode("utf-8")) if body else {}

        def ok(result):
            return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1
        if self.tg_down or name == "getUpdates" and self.busy > 0:
            self.busy -= 1
            return 200, {}, b'{"ok": false, "error_code": 409, "description": "Conflict"}', None, 1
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
    """A connection of K2's Link to one of the venues before the stand-in, in Conn4's place. Kalshi's read host serves a
    GET and nothing else, its trading host everything but a GET; opening one takes a quarter of a second; the host closes
    one idle for IDLE_S, and a request sent on it has no answer."""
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
        if self.name == F_HOST:
            status, hdrs, data, _src, _ms = h.fk.binance(method, F_HOST, path_qs, headers, body)
        elif (method == "GET") != (self.name == K_READ):
            h.wires[self.name, "refused"] += 1
            status, hdrs, data = 403, {}, b"<html><head><title>403 Forbidden</title></head></html>"
        else:
            status, hdrs, data, _src, _ms = h.fk.kalshi(method, K_HOST, path_qs, headers, body)
        self.at = h.clk()
        return types.SimpleNamespace(status=status, will_close=False, read=lambda: data, getheaders=lambda: list(
            hdrs.items()))


def replayed(world, t0, t1):
    """The purchases TE0's census makes of a world between two instants: TZ-88's `forecast`, `edges` and `purchase` over
    every whole minute of every market at once, each value from the instant it was settled at."""
    keep, EVENTS[:] = list(EVENTS), sorted(world.events)
    values = {d: (float(w["value"]), int(w["paid"]) * US) for d, w in world.events.items()}
    found = {}
    for d, w in sorted(world.events.items()):
        mins = [u for u in range(w["open"] // 60 * 60 + 60, w["close"], 60) if t0 <= u <= t1]
        if d == min(world.events) or not mins:
            continue
        path = T.forecast(d, mins, values, world, T.WEIGHTS)
        for t, x in w["markets"].items():
            for side, looks in T.edges(mins, x["quotes"], path, x["strike"]).items():
                got = T.purchase(looks)
                if got is not None:
                    found[t, side] = mins[got[0]], got[1]
    EVENTS[:] = keep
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

    # the frozen files: Ed25519 against RFC 8032's first vector, the loader, and the rule as TZ-88 gated it
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a" and
       K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1")
    f88 = (os.path.join(HERE, FROZEN["tz88"][0]), FROZEN["tz88"][1])
    ok(fails(lambda: load_frozen(f88[0], "0" * 64, ["WEIGHTS"], {})) and fails(lambda: load_frozen(*f88, ["LOW"], {})) and
       fails(lambda: load_frozen(*f88, ["forecast"], {})) and load_frozen(*f88, ["WEIGHTS"], {}).WEIGHTS == T.WEIGHTS,
       "a frozen file at another hash, a part of a statement, or a rule whose names its environment lacks refused")
    ok((T.SERIES, T.SYMBOLS, T.WEIGHTS, T.SD_DAY, T.SD_COPPER, T.COPPER_S, T.PUBLIC_S, T.BASES, T.EDGE, T.LOW, T.HIGH,
        T.MIN_BUYS, G.MIN_FILLS, G.FEE, G.DELTA) == ("KXTRUEV", ("COPPERUSDT", "XPTUSDT", "XPDUSDT"), (0.65, 0.05, 0.05),
                                                     0.0033, 0.0115, 82800, 60, 3, 0.08, 0.05, 0.95, 3, 3, Fr(7, 100),
                                                     Fr(1, 100)), "the rule's terms, TZ-88's own")
    ok(list(LOOKS) == [10, 20, 30, 40] and all(abs(1 - G.t_tail(float(c), n - 1) * 1600) < 1e-9 for n, c in LOOKS.items()),
       "each look's tail 1/1600, four in all")
    ok((SIZE, LIMIT, LOSS_LIMIT, FALL_LIMIT, SUB, FEE_TYPE, MEM_FLOOR, DISK_FLOOR) == (
        10, 50, 25, 40, 1, "quadratic", 201432000, 2247483648),
       "the size, the ceiling, the two limits, the subaccount and the floors")
    # the calendar, the market, its ask, the order, a candle
    day = calendar.timegm
    ok([(read_at(day(d + (0, 0, 0))) - day(d + (0, 0, 0))) // 3600 for d in (
        (2026, 3, 6), (2026, 3, 9), (2026, 7, 23), (2026, 10, 30), (2026, 11, 2), (2026, 12, 23), (2027, 3, 12),
        (2027, 3, 15), (2027, 11, 5), (2027, 11, 8), (2028, 3, 10), (2028, 3, 13))] == [
            22, 21, 21, 21, 22, 22, 22, 21, 21, 22, 22, 21], "17:00 in New York, summer and winter")
    first = day((2026, 12, 7, 0, 0, 0))  # a Monday
    world = World(first, 3)
    t = sorted(world.events[first]["markets"])[9]
    k_ = world.events[first]["markets"][t]["strike"]
    fk = Fake(Clock(first + 40000), b"", "", world)
    f, g = facts(fk.market(t, first + 40000)), facts(fk.market(t, first + 200000))
    ok((f["status"], f["strike"], f["value"], f["open"], f["close_us"]) == ("active", k_, None, first + 4200, (
        first + 104340) * US) and (g["status"], g["value"], g["paid"]) == ("finalized", Fr(int(world.value[first] > k_)),
                                                                          world.events[first]["paid"]), "a market, open and paid")
    doc = fk.market(t, first + 40000)
    ok([facts(dict(doc, **x)) for x in ({"strike_type": "less"}, {"floor_strike": None}, {"floor_strike": 0}, {
        "exchange_index": 2}, {"ticker": "KXTRUEVX-26DEC07-T1"}, {"ticker": "KXTRUEV-26DEZ07-T1"})] + [facts("x")] ==
       [None] * 7, "a market of another kind, or a document that does not read")
    ok(name_of("KXTRUEV-26DEC07-T1028.85") == "07.12, индекс выше 1028,85", "a market as the Boss reads it")
    bk = ({Fr(60, 100): Fr(3, 10), Fr(59, 100): Fr(1, 2), Fr(55, 100): Fr(40)}, {Fr(33, 100): Fr(134), Fr(20, 100): Fr(7)})
    ok(ask_in(bk, "yes") == (Fr(67, 100), 134) and ask_in(bk, "no") == (Fr(45, 100), Fr(408, 10)) and ask_in(({}, {}), "yes")
       == (1, 0) and ask_in(({Fr(1, 2): Fr(9, 10)}, {}), "no") == (1, 0), "the price at which a whole contract stands")
    ok(deep(bk, "yes", 0.79) == 134 and deep(bk, "yes", 0.90) == 141 and deep(bk, "yes", 0.70) == 0,
       "the contracts at every price that keeps the edge")
    ok(order_body(t, "te1-x", "yes", Fr(67, 100), Fr(10)) == {
        "ticker": t, "client_order_id": "te1-x", "side": "bid", "count": "10.00", "price": "0.6700", "time_in_force":
        "immediate_or_cancel", "self_trade_prevention_type": "taker_at_cross", "subaccount": 1} and [order_body(
            t, "te1-y", "no", Fr(45, 100), PROVE_SIZE)[x] for x in ("side", "count", "price")] == ["ask", "0.01", "0.5500"],
       "Yes bought at its ask, No by selling Yes at one less, on subaccount 1")
    u0 = first + 3600

    def rows(*r):
        return json.dumps([[1000 * o, "1", "1", "1", str(c), "1", 0, "1", n, "1", "1", "0"] for o, c, n in r]).encode()
    ok(candle_of(rows((u0 - 180, 5.1, 3), (u0 - 120, 5.2, 0), (u0 - 60, 5.3, 0), (u0, 9.9, 4)), u0) == 5.3 and candle_of(
        rows((u0 - 240, 5.1, 3)), u0) == 5.1, "the last minute that ended, the running one left out")
    ok(all(fails(lambda x=x: candle_of(x, u0), Unread) for x in (
        rows((u0 - 300, 5.1, 3)), rows((u0 - 120, 5.2, 0), (u0 - 60, 5.3, 0)), rows((u0 - 60, 0, 3)), rows(
            (u0 - 60, float("nan"), 3)), b"[]", b"{}", b"<html>", b'[["x"]]')), "no price where none may be read")
    # the hook: KM1's policy over this unit's hosts, trees and modes
    modes = ("serve", "host", "ready", "prove", "clear-stop", "status", "unit", "live")
    ok((SIGNING, WRITERS, sorted(NET), EXECS) == (("serve", "ready", "prove"), ("serve", "prove", "clear-stop"), [
        "clear-stop", "prove", "ready", "serve"], {"unit": ("systemctl",), "live": ("systemctl",)}), "what each mode may do")
    tp = Paths("/tmp/te1-selftest-e", "/tmp/te1-selftest-v")
    look, op = "socket.getaddrinfo", "open"
    ok([[m for m in modes if M.policy(m, look, (h, 443, socket.AF_INET), tp) is None] for h in (
        K_HOST, K_READ, F_HOST, TG_HOST, "api.binance.com")] == [["serve", "ready", "prove"]] * 3 + [[
            "serve", "ready", "prove", "clear-stop"], []] and M.policy("serve", look, (K_HOST, 443, socket.AF_INET6), tp),
       "IPv4 alone, and the hosts by mode")
    ok(all(M.policy(m, op, (tp.var + "/state.json", "w", None), tp) is None for m in WRITERS) and all(M.policy(
        m, op, (tp.var + "/state.json", "w", None), tp) for m in modes if m not in WRITERS) and M.policy(
            "serve", op, (tp.token, "w", None), tp) and M.policy("prove", op, ("/etc/passwd", "a", None), tp),
       "its own record written by its writing modes alone, and nothing else")
    ok(all(M.policy(m, op, (tp.key, "r", None), tp) for m in modes if m not in SIGNING) and all(M.policy(m, op, (
        r if r.startswith(GF1_ETC) else r + "/x", "r", None), tp) for m in modes for r in PROTECTED) and all(M.policy(
            m, op, (os.devnull, "w", None), tp) is None for m in modes) and M.policy("serve", op, (
                ETC + "/ed25519.key", "r", None), P) is None, "the key in signing modes, no other unit's file in any")
    ok(all(M.policy(m, op, (x, "r", None), P) for m in modes for x in (
        "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/key-id", "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id",
        "/var/lib/gf1-bot/orders.jsonl", "/root/gf1-bot-svc/gf1-bot.py", "/var/lib/km1-bot/state.json",
        "/root/km1-bot-svc/km1-bot.py", "/var/lib/k2-bot/state.json", "/etc/wx2-bot/telegram-token", "/root/.ssh/id")),
       "GF1's key, its bot and its record, and every other unit's, by their names on the host")
    ok(M.policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) and not M.policy(
        "live", "subprocess.Popen", ("systemctl", ["systemctl"]), tp), "systemctl where a mode reads the unit")

    # the flows, on trees of their own and the stand-in, each under its own mode's policy
    base, trees, wires = "/tmp/te1-selftest-%d" % os.getpid(), [0], []
    kid, kseed = "cad5ba43-0000-4000-8000-000000000089", hashlib.sha256(b"btc-5m-twap TZ-89 selftest").digest()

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
            self.fk, self.wires, self.cut = Fake(self.clk, K.ed_public(kseed), kid, world, **kw), collections.Counter(), set()
            self.net = Venues()
            self.net.read.clock = self.net.trade.clock = self.net.metals.clock = self.clk
            Wire.host = self
            wires.append(self.wires)
            for path, data in ((self.p.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed)), (self.p.pub, K.public_pem(
                    K.ed_public(kseed))), (self.p.keyid, kid + "\n"), (self.p.token, "987654321:" + "B" * 35 + "\n"), (
                        self.p.chat, "777003\n")):
                R.write_private(path, data.encode())
            if served:
                self.put({})

        def put(self, st, orders=()):
            R.write_atomic(self.p.state, json.dumps(dict({"v": 1, "start_ts": int(self.clk()), "ceil": "50"}, **st)).encode())
            for o in orders:
                R.append_order(self.p, o)

        def serve(self, until=None, loops=None):
            """The unit served until an instant, or for some turns."""
            HOOK_PATHS[0], unit = self.p, []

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

    def one(yb, ya, strike=None, seed_=11):
        """A world of one market that stands at one quote from its opening on, its chance far over the ask, beside others
        no one quotes."""
        w = World(first, 2, seed_)
        for d, e in w.events.items():
            for t_, x in e["markets"].items():
                x["quotes"] = []
        ts = sorted(w.events[first]["markets"], key=lambda t_: w.events[first]["markets"][t_]["strike"])
        t_ = ts[strike if strike is not None else 5]
        w.events[first]["markets"][t_]["quotes"] = [(first + 4201, Fr(yb, 100), Fr(ya, 100))]
        return w, t_
    link = R.Link.__call__.__globals__["Conn4"]
    R.Link.__call__.__globals__["Conn4"] = R.Conn4 = Wire
    try:
        # the unit's purchases are TE0's census's: three dates, by market, side, minute and ask; a stop and a start in the
        # middle of a day change none but those of the minutes it stood
        opening = first + 4200
        want = replayed(world, opening, first + 3 * 86400)
        h = Host(world, opening - 600, cash=Fr(2000))
        h.put({"ceil": "2000"})
        cut = opening + 7 * 3600 + 1234
        rc, u = h.serve(cut)
        ok(rc == 0 and h.reason() is None and h.said("TE1 выключен на хосте") and h.said(STARTED) and len(want) >= 20,
           "systemd's stop: exit 0; the census's purchases: %d" % len(want))
        K.Kalshi.call.__globals__["ed_sign"], Fake.signed = lambda *a: b"x" * 64, 0     # proved above and by those reads
        rc, u = h.serve(first + 3 * 86400)
        near = {x: v for x, v in want.items() if not cut - 60 <= v[0] <= cut + 240}
        ok({x: v for x, v in bought(u).items() if x in near} == near and set(bought(u)) == set(want) and
           len({x[0] for x in want}) < len(want), "the unit's purchases are the census's, by market, side, minute and ask")
        ok(all(o["count"] == o["fill"] == "10" and o.get("confirmed") and R.fx(o["fee"]) == Fr(math.ceil(
            7000 * R.fx(o["price"]) * (1 - R.fx(o["price"]))), 10000) for o in u.bought()), "ten contracts each, their fees")
        done = [o for o in u.bought() if "value" in o]
        res = sum((B.back_of(o) - u.cost(o) for o in done), Fr(0))
        ok(len(done) >= 15 and h.fk.cash == 2000 - u.money()["risk"] == u.cash and u.money()["lost"] == -res,
           "its money the account's, each pair's dollar among it: %s" % float(res))
        n_ = sum(e["n"] > 0 for e in h.events("minute"))
        ok(n_ < h.fk.reads["binance"] <= 3 * n_ + 30 and h.wires[F_HOST, "cold"] == h.wires[K_HOST, "cold"] == 0,
           "each price asked once, on a connection opened before its minute: %d in %d" % (h.fk.reads["binance"], n_))
        at, top = Fr(0), Fr(0)
        for t_ in sorted({o["settled"] for o in done}):
            at += sum((B.back_of(o) - u.cost(o) for o in done if o["settled"] == t_), Fr(0))
            top = max(top, at)
        ok(R.fx(u.st["high"]) == top > 0, "the highest its settled result has stood: %s" % float(top))
        per = collections.defaultdict(list)
        for o in done:
            per[B.day_of(o["ticker"])].append((B.back_of(o) - u.cost(o)) / 10)
        ok(u.units() == [(d, sum(y, Fr(0)) / len(y)) for d, y in sorted(per.items()) if len(y) >= 3] and len(u.units()) == 2,
           "each date paid a unit, its purchases' mean a contract")
        dg = [s for s, quiet in h.fk.sent if s.startswith("TE1 · сводка на") and quiet]
        ok(len(dg) == 9 and "¢ на контракт" in dg[-1] and "Свободные деньги бота" in dg[-1] and not h.said("GF1"),
           "the digest at 06:00, 12:00 and 18:00 UTC without a sound, in its own name")
        vs = {e["day"]: e["value"] for e in h.events("value")}
        ok(vs == {G.day_tag(d): float(w["value"]) for d, w in world.events.items() if w["paid"] <= first + 3 * 86400 - 60},
           "every value published, once")
        # a third program makes the looks again from the journal alone: every purchase's minute holds the edge, and the
        # minute before it
        shown, held, looks_ = {}, {}, set()
        for e in h.events("start", "minute"):
            if e["k"] == "start" or "missed" in e:
                continue
            shown = dict({} if e["m"] % 3600 == 0 or e["m"] != held.get("m", 0) + 60 else shown, **e["q"])
            held["m"] = e["m"]
            for t_, q in shown.items():
                fc = e["f"].get(t_.split("-")[1])
                if fc is None or t_ not in fk.market_of:
                    continue
                up = T.student5((fc[1] - math.log(float(t_.split("-T")[1]))) / fc[2])
                for side, a, p in (("yes", float(Fr(q[1])), up), ("no", 1 - float(Fr(q[0])), 1 - up)):
                    if 0.05 <= a <= 0.95 and p - a - 0.07 * a * (1 - a) >= 0.08:
                        looks_.add((t_, side, e["m"]))
        ok(looks_ >= {(o["ticker"], o["side"], o["m"] - x) for o in u.bought() for x in (0, 60)},
           "the journal alone makes each purchase again")
        del looks_
        # «Статус», «Сделки», another chat's «Стоп»; the connections
        h.fk.push("Сделки")
        h.fk.push("статус")
        h.fk.push("Стоп", chat=5)
        rc, u = h.serve(first + 3 * 86400 + 300)
        st = h.said("индекс металлов для электромобилей · покупает")
        ok(rc == 0 and h.said("TE1 · сделки") and "», 10 по 0," in h.said("TE1 · сделки")[0][0] and st and
           "Проверка по дням: решения нет; готово дней: 2, следующая — после 10" in st[0][0] and h.reason() is None,
           "«Сделки» and «Статус» answered, another chat's «Стоп» ignored")
        ok("по металлам сейчас около" in st[0][0] or "Индекс" not in st[0][0], "the index by the metals")
        h = u = None
        # the size: what stands at the ask, whole contracts, never more than ten, never past the money
        w1, t = one(60, 67)
        need = first + 4200 + 120
        ok(replayed(w1, opening, opening + 3600) == {(t, "yes"): (need, Fr(67, 100))}, "the one market's purchase, by TE0's "
           "census: at the second whole minute")
        for depth, cash, ceil, count, why in ((Fr(100), 49, "50", 10, None), (Fr(73, 10), 49, "50", 7, None), (
                Fr(1), 49, "50", 1, None), (Fr(100), 3, "50", 4, None), (Fr(100), 49, "2", 2, None), (
                    Fr(9, 10), 49, "50", 0, "look"), (Fr(100), Fr(1, 2), "50", 0, "cash"), (Fr(100), 49, "1/2", 0, "ceiling")):
            h = Host(w1, opening - 60, cash=Fr(cash))
            h.fk.depth = depth
            h.put({"ceil": ceil})
            rc, u = h.serve(opening + 400)
            ok([R.fx(o["fill"]) for o in u.bought()] == [count] * bool(count) and (why in (None, "look") or {
                e["why"] for e in h.events("not")} == {why} and len(h.said("TE1 · ")) == 1) and u.money()["risk"] <= R.fx(
                    ceil) and h.fk.cash >= 0, "depth %s, cash %s, ceiling %s: %d bought" % (depth, cash, ceil, count))
        h = Host(w1, opening - 60)
        h.fk.better[t] = Fr(3, 10)
        rc, u = h.serve(opening + 400)
        o = u.bought()[0]
        ok((o["price"], o["fill"], o["cost"], o["at_ask"]) == ("67/100", "10", str(Fr(66 * 3 + 67 * 97, 1000)), "1003/10"),
           "three tenths of a contract a cent better: the ask is where a whole one stands, and they are bought first")
        # both sides of one market: Kalshi pays the pair's dollar at once, so the second needs no money of its own
        w5, t5 = one(30, 35, 8)
        w5.events[first]["markets"][t5]["quotes"].append((opening + 600, Fr(65, 100), Fr(70, 100)))
        h = Host(w5, opening - 60, cash=Fr(375, 100))
        rc, u = h.serve(opening + 1200)
        spent = sum((u.cost(o) for o in u.bought()), Fr(0))
        x = u.tally()
        ok(replayed(w5, opening, opening + 1200) == bought(u) == {(t5, "yes"): (need, Fr(35, 100)), (t5, "no"): (
            opening + 660, Fr(35, 100))} and [o["fill"] for o in u.bought()] == ["10", "10"] and h.fk.cash == Fr(
                375, 100) - spent + 10 == u.cash and u.money()["risk"] == spent - 10 and (x["shut"], x["known"], x["open_n"],
                                                                                         x["open"], x["last"]) == (
                    1, 10 - spent, 0, 0, 0) and "Закрыты встречной ставкой: 1, их итог +" in u.status_text(),
           "a side bought against the other on the last ten cents, its pair's dollar the account's")
        # an uneven pair: four of one side held, the other at sixty cents - the dollars of four pairs, and no more
        w6, t6 = one(5, 10, 9)
        w6.events[first]["markets"][t6]["quotes"].append((opening + 600, Fr(40, 100), Fr(45, 100)))
        h = Host(w6, opening - 60, cash=Fr(63, 100))
        h.fk.depth = Fr(4)

        def deeper():
            if h.clk() < opening + 500:
                h.fk.on_poll.append(deeper)
            else:
                h.fk.depth = Fr(100)
        h.fk.on_poll.append(deeper)
        rc, u = h.serve(opening + 1200)
        ok([(o["side"], o["fill"], o["status"]) for o in u.orders.values()] == [("yes", "4", "filled"), ("no", "6", "filled")]
           and h.fk.cash >= 0 and u.tally()["open_n"] == 1, "four pairs closed, and the money of two contracts more")
        many = World(first, 2, 11)
        h = Host(many, opening - 60, cash=Fr(10))
        rc, u = h.serve(opening + 1000)
        firsts = [o for o in u.bought() if o["m"] == min(x["m"] for x in u.bought())]
        rank = [(-(o["chance"] - float(R.fx(o["price"])) - 0.07 * float(R.fx(o["price"]) * (1 - R.fx(o["price"])))) / float(
            R.fx(o["price"]))) for o in firsts]
        ok([o["fill"] for o in firsts] == ["10", "10", "8"] and rank == sorted(rank) and h.fk.cash >= 0 and {
            o["status"] for o in u.orders.values()} == {"filled"},
           "short of money, the most a dollar earns first, and no order the cash does not cover")
        # an order that meets nothing, and is tried at the next minute; the listing unread
        h = Host(w1, opening - 60)
        h.fk.gone = 1
        rc, u = h.serve(opening + 400)
        ok([o["status"] for o in u.orders.values()] == ["none", "filled"] and bought(u) == {(t, "yes"): (need + 60, Fr(
            67, 100))} and u.own_resting() == 0, "a quote gone before the order: none, and the next minute buys")
        h = Host(w1, opening - 60)
        h.fk.down["/markets"] = opening + 200
        rc, u = h.serve(opening + 500)
        ok(set(bought(u)) == {(t, "yes")} and need < bought(u)[t, "yes"][0] <= need + 180, "a listing unread is asked again")
        h = Host(w1, opening - 60)
        h.fk.down["/portfolio/subaccounts/balances"] = opening + 200
        rc, u = h.serve(opening + 600)
        ok(set(bought(u)) == {(t, "yes")} and not h.said("не хватает денег") and {e.get("missed") for e in h.events("minute")} ==
           {"loading", None}, "the account unread at a start: no minute decided before its cash is read")
        u.frame = {t: {"status": "active", "strike": 1.0, "open": opening + 35, "close_us": (opening + 9000) * US}}
        ok([u.watched(opening + x) for x in (0, 60, 8940, 9000)] == [[], [t], [t], []], "a market looked at from the first "
           "whole minute after its opening's to the last before its close")
        # the metals: one unread breaks the two minutes running; ten minutes of it are told once; a price gone stale
        h = Host(w1, opening - 60)

        def cut_off():
            if h.clk() < opening + 70:
                h.fk.on_poll.append(cut_off)
            else:
                h.fk.down["XPDUSDT"] = opening + 130
        h.fk.on_poll.append(cut_off)
        rc, u = h.serve(opening + 500)
        ok(bought(u) == {(t, "yes"): (need + 120, Fr(67, 100))} and [e["m"] for e in h.events("minute") if e.get("missed") ==
           "metals"] == [opening + 120], "a minute missed between two looks: the two running begin again")
        h = Host(w1, opening - 60)
        h.fk.down["XPDUSDT"] = need + 30
        rc, u = h.serve(opening + 500)
        ok(bought(u) == {(t, "yes"): (need + 120, Fr(67, 100))} and [e["missed"] for e in h.events("minute") if "missed" in e
           and e["missed"] != "loading"] == ["metals"] * 2, "a metal unread for two minutes: two whole minutes from its return")
        for how, said in (({"binance": first * 2}, "COPPERUSDT: TimeoutError"), ({}, "451 Service unavailable from <address>")):
            h = Host(w1, opening - 60)
            h.fk.down.update(how)
            if not how:
                h.fk.answers["COPPERUSDT"] = (451, {"code": 0, "msg": "Service unavailable from 203.0.113.7"})
            rc, u = h.serve(opening + 1500)
            ok(not h.fk.orders and rc == 0 and not u.st.get("hold") and h.events("metals")[0]["error"].endswith(said) and len(
                h.said("Binance больше десяти минут")) == 1 and h.said("Binance больше десяти минут")[0][1] and
               "Цены металлов не читаются с" in u.status_text(), "Binance silent: nothing bought, told once: %s" % said)
            h.fk.down.clear()
            h.fk.answers.clear()
            rc, u = h.serve(opening + 1900)
            ok(set(bought(u)) == {(t, "yes")} and "не читаются" not in u.status_text(), "and it goes on once it answers")
        w2, t2 = one(60, 67)
        w2.quiet = {("COPPERUSDT", "all")}
        h = Host(w2, opening - 60)
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and "COPPERUSDT: no trade in 15 minutes" in h.events("metals")[0]["error"], "a metal that has "
           "stopped trading is no price")
        # the values: a forecast far from the strikes is not believed; a value moves the base from a minute after it
        w3, t3 = one(60, 67)
        prior = min(w3.events)
        w3.events[prior]["value"] = "102.31"
        h = Host(w3, opening - 60)
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and len(h.said("слишком далеко от ставок Kalshi")) == 1, "a value ten times too small: nothing "
           "bought, told once")
        h = Host(world, first + 86400 + 4200 - 60, cash=Fr(2000))
        h.put({"ceil": "2000"})
        rc, u = h.serve(world.events[first]["paid"] + 400)
        tag = G.day_tag(first + 86400)
        bases = [(e["m"], e["f"][tag][0]) for e in h.events("minute") if tag in e.get("f", {})]
        turn = [m_ for (m_, a_), (_m, b_) in zip(bases[1:], bases) if a_ != b_]
        paid = world.events[first]["paid"]
        ok({x[1] for x in bases} == {G.day_tag(first - 3 * 86400), G.day_tag(first)} and turn == [
            -(-(paid + 60) // 60) * 60], "the last value public a minute before is the base, two trading days back till then")
        # answers: lost and found, lost and unlisted, refused, short of cash
        h = Host(w1, opening - 60)
        h.fk.answers[t] = ("lose",)
        rc, u = h.serve(opening + 500)
        ok([o["status"] for o in u.orders.values()] == ["filled"] and u.bought()[0]["found"] and len(h.fk.orders) == 1 and
           u.bought()[0]["confirmed"], "an answer lost: the order found by its client id, not sent again")
        h = Host(w1, opening - 60)
        h.fk.answers[t], h.fk.olag = ("lose",), 60
        rc, u = h.serve(opening + 900)
        ok([o["status"] for o in u.orders.values()] == ["lost"] and u.taken(t, "yes") and u.money()["risk"] == B.cap_of(Fr(
            67, 100), SIZE) and len(h.fk.orders) == 1, "not listed: its side taken, its money at its most")
        h = Host(w1, opening - 60)
        h.fk.answers[t] = (400, "insufficient_balance")
        rc, u = h.serve(opening + 500)
        ok({o["status"] for o in u.orders.values()} == {"none"} and len(h.said("не хватает денег")) == 1 and not u.st.get(
            "hold"), "short of cash: no hold, told once a day")
        h = Host(w1, opening - 60)
        h.fk.fee = {"fee_type": "quadratic_with_maker_fees"}
        rc, u = h.serve(opening + 500)
        ok(not h.fk.orders and len(h.said("изменила комиссию")) == 1, "nothing on a series of another fee")
        wide, w4 = [], World(first, 2, 11)
        h = Host(w4, opening - 60, cash=Fr(400))
        h.put({"ceil": "400"})
        h.fk.answers["*"] = (403, "region_not_allowed")
        rc, u = h.serve(opening + 7200)
        wide = [o["ticker"] for o in u.orders.values()]
        ok({o["status"] for o in u.orders.values()} == {"refused"} and len(set(wide)) == len(wide) >= 3 and len(h.said(
            "пауза: Kalshi отказывает в заявках")) >= 1, "orders refused in three markets running: a hold; a market that "
           "refused is not asked again")
        # what ends by itself holds and never stops: the key, the clock, the reads, the room
        for reason, on, off in (
                ("AUTH", lambda h_: setattr(h_.fk, "kid", "x"), lambda h_: setattr(h_.fk, "kid", kid)),
                ("CLOCK", lambda h_: setattr(h_.fk, "skew", 60), lambda h_: setattr(h_.fk, "skew", 0)),
                ("READ", lambda h_: h_.fk.down.update({"/markets": first * 2}), lambda h_: h_.fk.down.clear()),
                ("READ", lambda h_: h_.fk.down.update({"/portfolio/positions": first * 2}), lambda h_: h_.fk.down.clear())):
            h = Host(w1, opening - 60)
            h.serve(opening + 30)
            on(h)
            rc, u = h.serve(opening + 1500)
            held = u.st.get("hold")
            off(h)
            rc, u = h.serve(opening + 2400)
            ok(rc == 0 and held and held["reason"] == reason and not u.st.get("hold") and h.reason() is None and len(
                h.said("TE1 · пауза: ")) == 1 and h.said("TE1 · пауза: ")[0][1] and set(bought(u)) <= {(t, "yes")},
               "a hold for %s, ended by itself: %s" % (reason, held))
        h = Host(w1, opening - 60)
        keep, R.disk_available = R.disk_available, lambda *a: DISK_FLOOR - 1
        try:
            rc, u = h.serve(opening + 600)
            held = u.st.get("hold")
            R.disk_available = lambda *a: DISK_FLOOR + ROOM_OVER
            rc, u = h.serve(opening + 1200)
        finally:
            R.disk_available = keep
        ok(held["reason"] == "DISK" and {e.get("missed") for e in h.events("minute")} >= {"hold"} and not u.st.get("hold")
           and bought(u) == {(t, "yes"): (h.events("unhold")[0]["t"] // 60 * 60 + 120, Fr(67, 100))},
           "no order in a hold; the rule goes on two whole minutes after it")
        h = Host(w1, opening - 60)
        h.serve(opening + 30)
        h.fk.lat = 4
        rc, u = h.serve(opening + 900)
        ok(not h.fk.orders and {e["missed"] for e in h.events("minute") if "missed" in e and e["m"] > opening + 60} <= {
            "late", "passed", "loading"}, "a minute read 11 s after it: passed over")
        # what KM1 left on the subaccount: none counted, none cancelled, none stops it
        h = Host(w1, opening - 60)
        h.fk.left[t] = Fr(-1, 10)
        h.fk.left_orders.append({"order_id": "b0550001-0", "client_order_id": "km1-1", "ticker": t, "status": "resting",
                                 "_seen": 0})
        rc, u = h.serve(opening + 500)
        ok(rc == 0 and [o["fill"] for o in u.bought()] == ["10"] and u.apart == [t] and u.own_resting() == 0 and not [
            x for x in h.fk.log if x[0] == "DELETE"], "KM1's position and order left alone")
        # the stops: «Стоп», the settled loss, NO EARN, a fill not asked for - each its record, exit 3, held after a start
        h.fk.push("Стоп")
        rc, u = h.serve(opening + 900)
        n_log = len(h.fk.log)
        ok(rc == 3 and h.reason() == "Стоп" and h.said("TE1 остановлен: кнопка «Стоп». Новых покупок нет") and
           h.serve(opening + 990) == (3, None) and len(h.fk.log) == n_log, "«Стоп», and no request while its record stands")
        with under("clear-stop"):
            h.fk.tg_down = True
            ok(fails(lambda: B.clear_stop(h.p, h.fk.telegram), R.TgError) and h.reason() == "Стоп",
               "with Telegram silent the stop stands")
            h.fk.tg_down = False
            B.clear_stop(h.p, h.fk.telegram)
        ok(h.reason() is None and os.listdir(h.p.stops) == ["1-stop.json"] and h.serve(opening + 1000)[0] == 0,
           "cleared on the host, it starts again")

        def past(wins, n_=3, price=Fr(3, 4), size=10):
            """Purchases of past dates, `n_` a date at `price`, `wins[i]` of them won, as orders.jsonl holds them."""
            got = []
            for i, w_ in enumerate(wins):
                tag_ = G.day_tag(first - (len(wins) - i + 9) * 86400)
                for j in range(n_):
                    got.append({"coid": "te1-%d-%d" % (i, j), "kind": "rule", "ticker": "KXTRUEV-%s-T%d.00" % (tag_, 900 + j),
                                "side": "yes", "m": first - 9 * 86400, "price": str(price), "count": str(size), "cap": "8", "t":
                                first - 9 * 86400, "status": "filled", "oid": "o", "fill": str(size), "confirmed": True,
                                "cost": str(price * size), "fee": str(Fr(1313 * size, 100000)), "at_ask": "100", "deep":
                                "100", "chance": 0.9, "value": "1" if j < w_ else "0", "settled": first - 86400})
            return got
        h = Host(w1, opening - 60)
        h.put({}, past([2, 0]))
        ok(h.serve(opening + 600)[0] == 3 and h.reason() == "LOSS" and h.said("TE1 остановлен: предел убытка"),
           "a settled loss of 25 USD")
        h = Host(w1, opening - 60)
        h.put({}, past([2, 1]) + past([2], size=5))
        ok(h.serve(opening + 600)[0] == 0 and h.reason() is None, "under it, it goes on")
        for high, code, why in (("47.2", 3, "FALL"), ("47.1", 0, None)):       # what is settled made 7.1061
            h = Host(w1, opening - 60)
            h.put({"high": high}, past([3]))
            ok((h.serve(opening + 600)[0], h.reason()) == (code, why) and len(h.said(
                "TE1 остановлен: итог рассчитанных сделок упал на 40 $")) == (code == 3),
               "a settled result forty dollars under its highest, %s: %s" % (high, why))
        for wins, verdict in (([3, 3, 3, 2, 3, 3, 3, 3, 3, 3], "EARN"), ([3, 2, 3, 2, 3, 2, 3, 2, 2, 3], "UNDECIDABLE"), (
                [1, 1, 2, 1, 1, 1, 1, 1, 1, 1], "NO EARN")):
            h = Host(w1, opening - 60)
            rows_ = past(wins, size=1)
            h.put({}, rows_ + [dict(rows_[0], coid="te1-p", kind="prove", value="0")])
            rc, u = h.serve(opening + 300)
            ys = [Fr(x, 3) - Fr(3, 4) - Fr(1313, 100000) for x in wins]
            ok(u.st["reading"]["verdict"] == verdict == G.look_reading(ys, LOOKS[10])[0] and u.st["reading"]["n"] == 10 and
               Fr(u.st["reading"]["mean"]) == sum(ys) / 10 and rc == (3 if verdict == "NO EARN" else 0) and (
                   verdict == "NO EARN" and h.reason() == "NO EARN" or len(h.said("проверка после 10 дней")) == 1),
               "ten dates: %s, by TZ-78's look_reading" % verdict)
        h = Host(w1, opening - 60)
        rows_ = past([3] * 6)
        for r in rows_[9:12]:
            r.pop("value")
        h.put({}, rows_)
        ok(len(Unit(h.p, h.fk and types.SimpleNamespace(transport=h.net), None, clock=h.clk).units()) == 3,
           "the units are the first dates: none past a date not settled")
        h = Host(w1, opening - 60)
        real = h.fk.order
        h.fk.order = lambda b: (real(b), h.fk.fills[-1].update(yes_price_dollars="0.8000"))[0]
        ok(h.serve(opening + 600)[0] == 3 and h.reason() == "FAULT", "a fill above the price its order asked")
        # an unexpected error is raised for systemd; Telegram's silence and the Boss's night
        h = Host(w1, opening - 60)
        h.fk.boom = True
        ok(fails(lambda: h.serve(opening + 600), IndexError) and h.events("error") and h.said("ошибка в работе"),
           "an unexpected error told and raised")
        h.fk.boom = False
        rc, u = h.serve(opening + 900)
        ok([o["status"] for o in u.orders.values()] == ["sent"] and u.taken(t, "yes") and u.money()["risk"] > 0,
           "its order's line stands: its side taken, looked up after the restart, not sent again")
        h = Host(w1, opening - 60)
        h.fk.tg_down = True
        ok(h.serve(opening + 600)[0] == 0 and len(h.events("tg")) > 5, "Telegram down: it goes on")
        ok(h.said("TE1") == [] and M.asleep(first + 20 * 3600) and not M.asleep(first + 8 * 3600), "no sound in his night")
        # ready and prove: the whole request path, a purchase, two minutes looked at; then its state served
        mid = opening + 2 * 3600
        h = Host(world, mid, served=False)
        with under("ready"):
            ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and not os.listdir(h.p.var) and not h.fk.sent
               and {x[0] for x in h.fk.log} == {"GET"}, "G-READY, 9 of 9, writing and saying nothing")
            keep, read = R.print_checks, []
            R.print_checks = lambda name, checks: (read.append([c[:2] for c, v in checks.items() if not v]), keep(
                name, checks))[1]
            for spoil, back, what in ((lambda: setattr(h.fk, "cash", Fr(19)), lambda: setattr(h.fk, "cash", Fr(49)), ["R3"]), (
                    lambda: h.fk.down.update(binance=first * 2), h.fk.down.clear, ["R7", "R8"]), (
                        lambda: h.fk.fee.update(fee_multiplier=2), h.fk.fee.clear, ["R5"])):
                spoil()
                ok(mode_ready(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4 and read[-1] == what,
                   "short of cash, of the metals, or on another fee: FAIL, and by its name")
                back()
        shut = Host(world, world.events[max(world.events)]["close"] + 60, served=False)
        with under("ready"):
            ok(mode_ready(shut.p, shut.net, shut.fk.telegram, shut.clk, shut.clk.sleep) == 4 and read[-1] == ["R6", "R8"],
               "no event open: FAIL")
        R.print_checks = keep
        HOOK_PATHS[0], Wire.host = h.p, h
        h.fk.push("Стоп")
        h.fk.busy = 3
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0, "G-PROVE")
        rec = R.load_json(h.p.var + "/prove-1.json")
        o, none = ([x for x in B.replay(R.read_text(h.p.orders).split("\n")).values() if x["kind"] == k__][0] for k__ in (
            "prove", "none"))
        ok((none["count"], none["price"], none["fill"]) == ("10", "1/100", "0"), "the unit's own size, met by nothing")
        ok(all(rec[g_] for g_ in GATES) and h.reason() is None and o["fill"] == "1/100" and o["confirmed"] and len(
            rec["look"]["minutes"]) == 2 and rec["look"]["sides"] == 30 and rec["warm"] and len(h.fk.orders) == 2 and
           h.fk.kid not in json.dumps(rec) and h.said("KM1 завершён"),
           "its record: a hundredth of a contract bought, two minutes looked at, nothing bought by the rule")
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and len(R.prove_paths(h.p)) == 1,
               "proved once for its code")
        t0 = h.clk()
        rc, u = h.serve(t0 + 1300)
        ok(rc == 0 and [x["kind"] for x in u.orders.values()][:2] == ["prove", "none"] and u.st["served"] and u.st["ceil"] ==
           "50" and h.reason() is None, "served from the state its prove began, the «Стоп» of before it not read")
        bindir = base + "/bin"
        os.makedirs(bindir, 0o700)
        R.write_private(bindir + "/systemctl", b"#!/bin/sh\nprintf 'ActiveState=active\\nSubState=running\\n'\necho x >&2\n")
        os.chmod(bindir + "/systemctl", 0o700)
        saved, os.environ["PATH"] = os.environ.get("PATH", ""), bindir + ":" + os.environ.get("PATH", "/usr/bin:/bin")
        try:
            with under("live"):
                ok(B.mode_live(int(t0), h.p, h.clk) == 0, "G-LIVE, 6 of 6, over the unit's own journal")
                ok(B.mode_live(int(t0) - 4000, h.p, h.clk) == 4, "and FAIL over a span with too few minutes")
            with under("unit"):
                ok(B.mode_unit("selftest") == 0, "systemd's read of the unit")
        finally:
            os.environ["PATH"] = saved
        with under("status"):
            ok(B.mode_status(h.p) == 0, "its status")
        h = Host(w1, opening + 600, served=False)
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 0 and len(h.fk.orders) == 2 and R.load_json(
                h.p.var + "/prove-1.json")["look"]["not"] == 1, "a purchase of the rule's met while it proves is not made")
        h = Host(world, mid, served=False)
        h.fk.left_orders.append({"order_id": "b0550001-0", "client_order_id": "km1-1", "ticker": t, "status": "resting",
                                 "_seen": 0})
        with under("prove"):
            ok(mode_prove(h.p, h.net, h.fk.telegram, h.clk, h.clk.sleep) == 4 and not h.fk.orders and not R.load_json(
                h.p.var + "/prove-1.json").get("G-ALONE"), "another's order resting there: FAIL, nothing bought")
        ok(max(e["s"] for e in h.events("minute") if "missed" not in e) < 2 if h.events("minute") else True, "in time")
        ok(len(wires) > 40 and not [x for w_ in wires for x in w_ if x[1] in ("refused", "dropped") or x == (
            K_HOST, "cold")], "every flow: no read asked of the trading host, no order of the read host, none on a "
           "connection its host had closed, each order on one opened before it")
        with under("host"):
            ok(len(assert_kalshi_host()[1]) == 5, "KH read under its own policy")
    finally:
        HOOK_PATHS[0] = P
        R.Link.__call__.__globals__["Conn4"] = link
        for d, _sub, files in os.walk(base, topdown=False):
            for x in files:
                os.remove(os.path.join(d, x))
            os.rmdir(d)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], R.peak_line()))
    return 0

# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("TE1 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    run = {"serve": mode_serve, "host": mode_host, "ready": mode_ready, "prove": mode_prove, "clear-stop": B.clear_stop,
           "status": B.mode_status, "selftest": mode_selftest, "unit": B.mode_unit, "live": B.mode_live}.get(mode)
    try:
        if run is None or len(argv) != (3 if mode in ("unit", "live") else 2):
            out("usage: te1-bot.py serve|host|ready|prove|clear-stop|status|unit LABEL|live SINCE|selftest")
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

## Appendix B — `deploy/systemd/te1-bot.service`, its unit file, byte for byte

```ini file=deploy/systemd/te1-bot.service
# btc-5m-twap: TE1's unit, Kalshi's daily market of Truflation's electric-vehicle index bought by the metals' public
# prices, up to ten contracts a purchase, from subaccount 1, from the Kalshi host in Stockholm (TZ-89, CANON PART II).
# Installed byte for byte as /etc/systemd/system/te1-bot.service on the Kalshi host alone. Its stop is systemctl disable
# --now: its orders are immediate or cancel, so none rests, and what it bought is held to settlement; the Boss's is
# «Стоп» in the Telegram chat that was KM1's; the last, the deletion of the key km1-stockholm in his Kalshi account.
# MemoryLow protects it from the reclaim the studio beside it would cause (map section 7 item 233).
[Unit]
Description=TE1 - Kalshi's market of Truflation's EV index by the metals' prices, from the Kalshi host
Wants=network-online.target
After=network-online.target time-sync.target
StartLimitIntervalSec=3600
StartLimitBurst=5

[Service]
Type=simple
WorkingDirectory=/root/te1-bot-svc
ExecStart=/usr/bin/python3 -B -u /root/te1-bot-svc/te1-bot.py serve
Environment=LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
Restart=on-failure
RestartSec=60
RestartPreventExitStatus=2 3
TimeoutStopSec=90
MemoryMax=128M
MemoryLow=64M
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/te1-bot
StandardOutput=append:/var/lib/te1-bot/service.log
StandardError=append:/var/lib/te1-bot/service.log

[Install]
WantedBy=multi-user.target
```

## Appendix C — `research/tz89-te1-unit.py`, the run's instrument, byte for byte

```python file=research/tz89-te1-unit.py
#!/usr/bin/env python3
"""TZ-89 - the run that puts TE1's unit on the Kalshi host in KM1's place: TZ-79's committed instrument, by its SHA-256,
pointed at this run. The unit's own modes prove it and read it live (engine/te1-bot.py); B-DEPLOY installs it.

On the capture host, from /root/tz89-work, over TZ-56a's committed instrument, which TZ-79's loads by its SHA-256:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-89
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
On the Kalshi host, from /root/tz89-work there, under /usr/bin/python3, standard library alone:
    studio          a report, exit 0 whatever it reads: the room on `/`, the memory, each unit's state, TE1's and WX2's
                    among them, and G-STUDIO by TZ-72's committed reader
On both:
    selftest        TZ-79's own checks, with this run's paths and units; on the capture host TZ-56a's after them

Written for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
"""

import hashlib
import os
import sys
import types

if not __debug__:
    sys.stderr.write("tz89: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz89-work"
T79 = ("tz79-gf1-unit.py", "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")
UA = "btc-5m-twap-tz89"
SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
       "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json", "RELEASE_NOTES": WORK +
       "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-89-te1-unit", "UA": UA, "HEADERS": {
           "User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}, "MAP_REVISION": "2026-12-25-b",
       "MAP_ROWS": {"frozen": 119, "tracked": 2, "reported": 1}, "NUMBER": "TZ-89-", "OWN_TZ":
       "CryptoTZ/TZ-89-te1-unit.md", "ST_ROOT": WORK + "/selftest-k0"}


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
    mod.WORK, mod.UNITS = WORK, mod.UNITS + ("te1-bot.service", "wx2-bot.service")
    mod.K0_SET = dict(mod.K0_SET, **SET)
    return mod


if __name__ == "__main__":
    t79 = pointed()
    try:
        sys.exit(t79.main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        t79.out("ASSERT %s" % exc)
        sys.exit(1)
```

## Appendix D — `b-deploy.sh`, B-DEPLOY, on the Kalshi host's work tree alone, byte for byte

```bash file=b-deploy.sh
#!/bin/bash
# TZ-89 B-DEPLOY - TE1's unit on the Kalshi host in KM1's place, one sequence, each step gated on the one before it: KH
# and the staged bytes; TE1 not served yet; its code, the seven frozen files it loads and its unit file installed byte
# for byte, nothing started; G-READY beside KM1, which runs on until it reads PASS; KM1 ended - disabled and stopped,
# which cancels every order it has resting, a stop record of its own kind keeping it down, the attestation's timer it
# alone needed with it; G-PROVE; TE1 enabled and started, G-UNIT read 20 s after its start line; then needrestart kept
# from the two units that trade. Started by the Executor or by the Boss with the same line, under systemd-run, so that no
# dropped connection ends it (TZ-89 section 3.2). Its log is /root/tz89-work/logs/60-deploy.log. It runs again from its
# beginning until TE1 has served. A FAIL after the start stops TE1, systemctl disable --now. KM1, once ended, stays so.
# Its last line is `B-DEPLOY END exit=N`: 0 started, 1 a FAIL, 6 served already.
exec >>/root/tz89-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz89-work
SVC=/root/te1-bot-svc
VAR=/var/lib/te1-bot
PY=/usr/bin/python3
UNIT=te1-bot.service
KM1=km1-bot.service
KM1_STOP=/var/lib/km1-bot/stop.json
NR=/etc/needrestart/conf.d/btc-5m-twap.conf
SUMS="b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e  te1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  km1-bot.py
8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf  gf1-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  tz78-gf0-gas-follow.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  tz88-te0-truev.py
dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897  te1-bot.service"
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$1" -p "$2" --value; }
props() { systemctl show "$1" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/te1-bot.py" "$@"); }
reason() { if [ -e "$1" ]; then "$PY" -I -B -c 'import json, sys
print(json.load(open(sys.argv[1])).get("reason"))' "$1"; else echo none; fi; }
served() { [ -e "$VAR/state.json" ] && "$PY" -I -B -c 'import json, sys
sys.exit(0 if json.load(open(sys.argv[1])).get("served") else 1)' "$VAR/state.json"; }
starts() { grep -c 'SERVE start: ' "$VAR/service.log" 2>/dev/null; }
down() { case "$(prop "$1" ActiveState)" in inactive|failed) return 0 ;; *) return 1 ;; esac; }
end() { say "END exit=$1"; exit "$1"; }
fail() {
    say "FAIL at $1"
    if [ "$STARTED" = 1 ]; then
        systemctl disable --now "$UNIT"
        say "TE1 stopped, disable --now exit=$?: $(props "$UNIT")"
        tail -n 5 "$VAR/service.log"
    fi
    say "KM1 now: $(props "$KM1")its stop record: $(reason "$KM1_STOP")"
    end 1
}

say "BEGIN pid $$"
(cd "$W/engine" && printf '%s\n' "$SUMS" | sha256sum -c -) || fail "the staged bytes"
(cd "$W/engine" && "$PY" -B "$W/engine/te1-bot.py" host) || fail "KH: not the Kalshi host"
say "GF1 before: $(props gf1-bot.service)"
say "KM1 before: $(props "$KM1")its stop record: $(reason "$KM1_STOP")"
served && { say "TE1 has served: $(props "$UNIT")its stop record: $(reason "$VAR/stop.json"); nothing touched"; end 6; }

# -- 1. TE1's code, the frozen files it loads and its unit file, byte for byte; nothing started -------------------------
install -d -m 0700 -o root -g root "$SVC" "$VAR" || fail "install: $SVC and $VAR"
while read -r _ f; do
    install -m 0600 -o root -g root "$W/engine/$f" "$SVC/$f" || fail "install: $f"
done <<< "$SUMS"
install -m 0644 -o root -g root "$SVC/$UNIT" "/etc/systemd/system/$UNIT" || fail "install: the unit file"
systemctl daemon-reload || fail "install: daemon-reload"
(cd "$SVC" && printf '%s\n' "$SUMS" | sha256sum -c -) || fail "install: the installed bytes"
cmp "$SVC/$UNIT" "/etc/systemd/system/$UNIT" || fail "install: the unit file's bytes"
if [ "$(prop "$UNIT" LoadState)" != loaded ] || [ "$(prop "$UNIT" UnitFileState)" != disabled ] || ! down "$UNIT"; then
    fail "install: the unit's state: $(props "$UNIT")"
fi

# -- 2. G-READY, by TE1's own reads, beside KM1, which runs on until it reads PASS ---------------------------------------
eng ready || fail "G-READY"

# -- 3. KM1 ended: its orders cancelled by its own stop, its stop record, the attestation's timer -------------------------
systemctl disable --now "$KM1" || fail "KM1's stop"
if ! down "$KM1" || [ "$(prop "$KM1" UnitFileState)" != disabled ]; then fail "KM1's stop, read: $(props "$KM1")"; fi
tail -n 2 /var/lib/km1-bot/service.log
[ -e "$KM1_STOP" ] || "$PY" -I -B -c 'import json, os, sys, time
fd = os.open(sys.argv[1], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
os.write(fd, (json.dumps({"detail": "TE1 trades on its subaccount", "reason": "ended by TZ-89", "t": time.time()},
                         sort_keys=True, indent=1) + "\n").encode())
os.fsync(fd)
os.close(fd)' "$KM1_STOP" || fail "KM1's stop record"
[ "$(reason "$KM1_STOP")" != none ] || fail "KM1's stop record, read"
systemctl disable --now kalshi-attest.timer
say "KM1 ended: $(props "$KM1")its stop record: $(reason "$KM1_STOP"); the attestation's timer \
$(prop kalshi-attest.timer ActiveState) $(prop kalshi-attest.timer UnitFileState)"

# -- 4. G-PROVE, once for this code --------------------------------------------------------------------------------------
say "G-PROVE: nothing resting on the subaccount; a hundredth of a contract bought, a bid nothing meets, two whole minutes \
looked at"
eng prove || fail "G-PROVE"
[ "$(reason "$VAR/stop.json")" = none ] || fail "a stop record stands: $(reason "$VAR/stop.json")"

# -- 5. G-UNIT: started; its start line waited for, six minutes at most, and the unit read 20 s after it ------------------
N=$(starts); N=${N:-0}
systemctl reset-failed "$UNIT" 2>/dev/null
STARTED=1
say "since=$(date -u +%s)"
systemctl enable --now "$UNIT" || fail "G-UNIT: enable --now"
for _ in $(seq 1 36); do
    sleep 10
    [ "$(starts)" -gt "$N" ] || [ "$(prop "$UNIT" ActiveState)" = failed ] && break
done
sleep 20
eng unit start
say "G-UNIT read: $(props "$UNIT")its stop record: $(reason "$VAR/stop.json"); its memory.low: \
$(cat /sys/fs/cgroup/system.slice/te1-bot.service/memory.low 2>/dev/null || echo unread)"
[ "$(starts)" -gt "$N" ] || fail "G-UNIT: the unit's start line"
[ "$(prop "$UNIT" ActiveState)" = active ] && [ "$(prop "$UNIT" SubState)" = running ] &&
    [ "$(prop "$UNIT" UnitFileState)" = enabled ] && [ "$(prop "$UNIT" NRestarts)" = 0 ] || fail "G-UNIT"
say "GF1 after: $(props gf1-bot.service)"
say "G-UNIT PASS: TE1 runs"

# -- 6. needrestart, which the package manager runs after an upgrade, kept from the two units that trade -----------------
rule() {                                 # what needrestart's own configuration, read as it reads it, says of a unit
    perl -e 'our %nrconf; our $LOGPREF = ""; $nrconf{verbosity} = 1; my $f = "/etc/needrestart/needrestart.conf";
eval do { local(@ARGV, $/) = $f; <> }; die $@ if $@;
for my $u (@ARGV) { my @r = grep { $u =~ /$_/ } keys %{$nrconf{override_rc}};
print "$u=", (@r ? join(",", map { $nrconf{override_rc}{$_} } @r) : "restarted"), " "; } print "\n";' "$@"; }
if [ -d /etc/needrestart/conf.d ]; then
    say "needrestart before: $(rule gf1-bot.service te1-bot.service ssh.service)"
    cat > "$NR.new" <<'EOF'
# btc-5m-twap (TZ-89): after an upgrade the robots that trade are not started again by the package manager, at an hour
# nobody chose; their next start by a TZ takes the new library. Its removal is this file's.
$nrconf{override_rc}->{qr(^(gf1|te1)-bot\.service$)} = 0;
EOF
    chmod 0644 "$NR.new" && mv "$NR.new" "$NR"
    now=$(rule gf1-bot.service te1-bot.service ssh.service)
    say "needrestart after: $now"
    case "$now" in "gf1-bot.service=0 te1-bot.service=0 "*) say "G-NEEDRESTART PASS" ;;
    *) rm -f "$NR"; say "G-NEEDRESTART FAIL: the drop-in removed; TE1 runs all the same" ;; esac
else
    say "G-NEEDRESTART PASS: no needrestart on this host"
fi
end 0
```

## Appendix E — `records.patch`, the change of `research/tz84-live-records.py`, applied in §3.1, byte for byte

```diff file=records.patch
diff --git a/research/tz84-live-records.py b/research/tz84-live-records.py
index f7eb264..456aec8 100644
--- a/research/tz84-live-records.py
+++ b/research/tz84-live-records.py
@@ -1,8 +1,8 @@
 #!/usr/bin/env python3
-"""TZ-84 - the live units' records, published once a day: what GF1, WX2 and KM1 wrote on the Kalshi host and what WX1's
-recorder wrote here, each day's in the month's Release, live-records-YYYY-MM, so that the Architect audits the robots
-from public bytes. A timer starts it on the capture host. On the Kalshi host nothing is installed, written or asked of a
-venue: this file goes there through ssh's standard input, reads, and answers with one tar stream.
+"""TZ-84 - the live units' records, published once a day: what GF1, TE1, WX2 and KM1 wrote on the Kalshi host and
+what WX1's recorder wrote here, each day's in the month's Release, live-records-YYYY-MM, so that the Architect audits
+the robots from public bytes. A timer starts it on the capture host. On the Kalshi host nothing is installed, written or
+asked of a venue: this file goes there through ssh's standard input, reads, and answers with one tar stream.
 
     run              the service's one mode: each source whose last whole UTC day is not published yet - its records
                      fetched, proved, uploaded and downloaded again with no credential, then a line in the ledger
@@ -19,7 +19,8 @@ venue: this file goes there through ssh's standard input, reads, and answers wit
                      standard input on the Kalshi host; selftest-k0, TZ-56a's checks
     fingerprint, number, scratch OWN, reclaim TREE...   TZ-56a's modes, under this TZ's names
 
-Written for CryptoTZ/TZ-84-live-records.md; the TZ is the specification. Standard library alone.
+Written for CryptoTZ/TZ-84-live-records.md, TE1 added for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
+Standard library alone.
 """
 
 import collections
@@ -54,13 +55,16 @@ K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac31978
 
 LIVE = {"gf1": {"var": "/var/lib/gf1-bot", "etc": "/etc/kalshi-bot", "after": "2026-12-20", "orders": "0",
                 "secrets": ("telegram-token", "chat-id", "key-id")},
+        "te1": {"var": "/var/lib/te1-bot", "etc": "/etc/kalshi-bot/km1", "after": "2026-12-23", "orders": "0",
+                "secrets": ("telegram-token", "chat-id", "key-id")},      # KM1's key, bot and chat (TZ-89)
         "wx2": {"var": "/var/lib/wx2-bot", "etc": "/etc/wx2-bot", "after": "2026-12-21", "orders": "0",
                 "secrets": ("telegram-token", "chat-id")},
         "km1": {"var": "/var/lib/km1-bot", "etc": "/etc/kalshi-bot/km1", "after": "2026-12-19", "orders": "L500866",
                 "secrets": ("telegram-token", "chat-id", "key-id")}}      # its orders to there are TZ-77's Release's
 WX1_VAR, WX1_AFTER = "/var/lib/wx1-paper", "2026-12-20"
-ORDER = ("gf1", "wx2", "km1", "wx1")
-UNITS = ("gf1-bot.service", "wx2-bot.service", "km1-bot.service", "k2-bot.service", "kalshi-attest.timer")
+ORDER = ("gf1", "te1", "wx2", "km1", "wx1")
+UNITS = ("gf1-bot.service", "te1-bot.service", "wx2-bot.service", "km1-bot.service", "k2-bot.service",
+         "kalshi-attest.timer")
 SHOWN = ("ActiveState", "SubState", "MainPID", "NRestarts", "ExecMainStartTimestamp", "MemoryCurrent", "MemoryPeak")
 SMALL = re.compile(r"state\.json|stop\.json|service\.log|prove-[0-9]+\.json|stops/[0-9]+-[A-Za-z0-9-]+\.json")
 SMALL_MAX = 2000000                        # bytes: a small file above it is named and left
@@ -494,7 +498,7 @@ class Env:
 
 
 NOTES = """What the live units wrote, a day at a time, made by `live-records.timer` on the capture host \
-(CryptoTZ/TZ-84-live-records.md, research/tz84-live-records.py): GF1's and KM1's journals, orders and states, WX2's, \
+(CryptoTZ/TZ-84-live-records.md, research/tz84-live-records.py): GF1's, TE1's and KM1's journals, orders and states, WX2's, \
 and WX1's record of the stations' reports, the odds, the books and the forecasts. `<source>--<date>.tar.gz` (WX1's \
 `.tar`) holds everything since the asset before it, up to the end of that UTC date, its last member MANIFEST.json; \
 `ledger--<date>.jsonl` names every asset by its SHA-256. Tokens, chat and key ids, addresses and private keys' forms are \
@@ -1044,14 +1048,15 @@ def mode_selftest_in(base):
     ok(code == 0 and all(x in said for x in ("P-SSH PASS", "P-TOKEN PASS", "P-DOWNLOAD PASS")), "the probe: " + said)
     env.free = 1
     code, said = quiet(run, env)
-    ok(code == 1 and said.count("no room") == 4 and not hub.data.keys() - {k for k, v in hub.data.items() if
+    ok(code == 1 and said.count("no room") == len(ORDER) and not hub.data.keys() - {k for k, v in hub.data.items() if
        v[1].startswith("ledger--")}, "without room nothing is fetched")
     env.free, env.down, hub.slow = 10 ** 11, 1, 2
     code, said = quiet(run, env)
     rows = env.ledger()
     fail = [r for r in rows if r["k"] == "fail"][-1]
     ok(code == 1 and fail["source"] == "gf1" and "exit 255" in fail["why"] and "203.0" not in fail["why"] and
-       [r["source"] for r in rows if r["k"] == "asset"] == ["wx2", "km1", "wx1"], "a source that fails, fails alone: " + said)
+       [r["source"] for r in rows if r["k"] == "asset"] == ["te1", "wx2", "km1", "wx1"],
+       "a source that fails, fails alone: " + said)
     ok("G-FIRST FAIL: not published: gf1" in quiet(first, env, 0)[1], "G-FIRST names the source not published")
     hub.break_next = 1
     code, said = quiet(run, env)
@@ -1065,7 +1070,7 @@ def mode_selftest_in(base):
     calls = hub.calls
     ok(quiet(run, env)[0] == 0 and hub.calls == calls and len(env.ledger()) == len(rows), "nothing due, nothing asked")
     code, said = quiet(first, env, int(env.t0) - 1)
-    ok(code == 0 and "G-FIRST PASS: 4 of 4" in said and "HOST km1" in said and "FAILED at" in said, "G-FIRST: " + said)
+    ok(code == 0 and "G-FIRST PASS: 5 of 5" in said and "HOST km1" in said and "FAILED at" in said, "G-FIRST: " + said)
     ok(quiet(first, env, int(env.t0) + 60)[0] == 3, "NOT YET before a run has ended")
     for hub.lost in ("km1--%s.tar.gz" % until, "ledger--%s.jsonl" % until):
         ok(quiet(first, env, 0)[0] == 1, "an asset that does not download fails it: " + hub.lost)
@@ -1084,7 +1089,7 @@ def mode_selftest_in(base):
     code = subprocess.run(["python3", "-c", """if 1:
         import gzip, sys
         root, day = sys.argv[1:]
-        for s in ("gf1", "km1", "wx2"):
+        for s in ("gf1", "te1", "km1", "wx2"):
             open("%s/var/lib/%s-bot/journal/%s.jsonl" % (root, s, day), "w").write('{"new": 1}\\n')
         open(root + "/var/lib/km1-bot/orders.jsonl", "a").write('ne"}\\n{"next": 2}\\n{"ha')
         open(root + "/var/lib/gf1-bot/orders.jsonl", "w").write('{"again": 1}\\n')
```
