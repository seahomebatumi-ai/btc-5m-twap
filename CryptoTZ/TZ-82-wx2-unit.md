# TZ-82 — WX2's unit: Polymarket's lowest-temperature markets bought live by the stations' own reports, ten shares a purchase, from the bot's own wallet, on the Kalshi host beside KM1 and GF1

**Canonical filename:** `TZ-82-wx2-unit.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.6** — a new order path, a key and two hosts. **Where the host's Claude Code does not yet
offer it — it needs `2.1.354` or later, which `claude update` brings — or a safeguard hands the session to Claude Opus
5.5, the run goes on under Claude Opus 5.5 and its report says so:** the model is never the reason for a BLOCK.

**Required System Map revision:** `2026-12-23-a`, which ships with this TZ in one upload.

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
table's rows of `research/wx1-paper.py`, `research/wx1-model.txt`, `engine/l1-bot.py`, `research/tz53-l1-account.py`,
`engine/k2-bot.py`, `engine/km1-bot.py` and `research/tz79-gf1-unit.py`, the units on the Kalshi host and the trees
there; §6, its rows of the capture host, of the Kalshi host and its identity, of Polymarket's order path and of `git
remote`, `disk`, `memory`, `process supervision`, `sandbox limit — destructive actions` and `harness — background
output`; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 174, 181, 189, 212, 219 to 221, 228, 233, 248,
250, 252, 254, 258, 264, 270 to 276 and 280 to 282; §9, the rows O4, O7, O9, O14 and O18.

**Host gates:** §0.3, the capture host, where the Executor runs; §0.6, the Kalshi host, reached as `kalshi-host`.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone:

- **`files.pythonhosted.org`**, by B-ENV: the `35` wheels of §0.1's list, each by its size and SHA-256;
- **Polymarket**, by Appendix A's modes `owner`, `revoke`, `ready`, `prove` and `serve`, the last by systemd:
  `polymarket.com`'s geoblock; the CLOB, `clob.polymarket.com`, signed by the session key this run makes — its
  credentials, closed-only mode, the wallet's open orders and trades, the refresh of its view of the wallet's cash, the
  books and the clock, **the orders of §1.2, and the cancel of the prove's one resting order**; `gamma-api.polymarket.com`,
  the events' documents; the relayer, `relayer-v2.polymarket.com`, the wallet's deployment read and, by the Boss's
  signature alone, **the session key's authorization, scope `CLOB`, which trades and cannot withdraw**, or its revocation;
- **`polygon.drpc.org`**, `eth_call` alone: the wallet's pUSD, its shares, its allowance and its redeemer's approval;
- **`aviationweather.gov` and `tgftp.nws.noaa.gov`**: the stations' public reports;
- **Telegram's Bot API**, the bot the Boss names by its token, in the one chat he pins by `/start`: `getMe`,
  `getUpdates`, `sendMessage`.

From the capture host: `git` and `gh` for the branch and its pull request, and `ssh` with the Kalshi host. Nothing else,
of either host.

**Money.** The bot's own Deposit Wallet, `47.74` pUSD at its last read, its whole balance the ceiling (the Boss,
2026-12-19; map §7 item 258): one to three dollars at each run of the prove, three runs at most, and from the unit's start
ten shares a purchase under §1.3's loss limit. **No deposit, no withdrawal, no transfer; no order but WX2's own.**

**When:** at any hour but the venue's announced maintenance, 2026-12-29 13:30 to 16:30 UTC — §0.0 reads the clock. About
an hour and a half of the session's wall clock, most of it waits. **Two steps are the Boss's, inside the run (map §7
item 132):** some twenty minutes in, one line in Termius — his bot's token, his Relayer API key, `/start`, one signature
in MetaMask (§3.3) — and some ten minutes after it, «Стоп» pressed once in Telegram (§3.4).

**What this TZ is.** WX0 read EARN on `88` units of past days no one had read (TZ-81a), and the decision fixed before that
reading is this TZ: the same rule and the same model on the venue at ten shares a purchase, so that its own orders
answer what past fills cannot — how much stands at a robot's own instant, and for how long. It installs one new unit,
makes its key, proves its whole request path, starts it, and reads it twenty minutes later. **KM1 and GF1 run on beside
it, untouched, and so does WX1's paper unit on the capture host: its count ends at WX2's first order (CANON PART II), its
record goes on.**

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import calendar, os, re, time
now = time.time(); shut = [calendar.timegm(time.strptime(x, "%Y-%m-%d %H:%M")) for x in ("2026-12-29 13:30", "2026-12-29 16:30")]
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
if os.path.exists("/root/tz83-work"):
    why.append("TZ-83")
if shut[0] <= now < shut[1]:
    why.append("CLOCK")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень
ту, что пришла с ТЗ-82, и снова отправьте EXECUTE TZ-82.»; `MERGE` — «Сначала слейте на GitHub pull request #80, затем
снова отправьте EXECUTE TZ-82.»; `TZ-83` — «Сначала должно закончиться ТЗ-83: отправьте EXECUTE TZ-82 после его отчёта.»;
`CLOCK` — «У Polymarket обслуживание: отправьте EXECUTE TZ-82 после 20:30 по Батуми.»; `ROOM` — «На сервере сейчас мало
места или памяти: отправьте EXECUTE TZ-82 через час.» Then:

```
mkdir /root/tz82-work /root/tz82-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz82-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): a block this text calls a background command is run
as one, with the harness's longest limit, `7,200,000` ms, its log read until its last line.

### 0.1 The six appendices and the files beside them, staged

Extract Appendices A to F from this TZ as the primary checkout carries it, and copy beside them the committed files they
load, with this script, verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz82-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
OWN = {"engine/wx2-bot.py": "14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f",
       "deploy/systemd/wx2-bot.service": "38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad",
       "research/tz82-wx2-unit.py": "0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e",
       "b-env.sh": "8650f569436520b49b6fe63b586cf073c02310fd99b1d61e1e01ff1bd1eac645",
       "b-owner.sh": "cefa421cda4122728e566e13e1d59442b994b47321c51518ebd0d0a4ef6a8561",
       "b-deploy.sh": "82e52e69b916fba35b9943e04872e2ff4e292327aaadd3c6efc593b4abbe7bd9"}
COPY = {"research/wx1-paper.py": "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578",
        "research/wx1-model.txt": "73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e",
        "engine/l1-bot.py": "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214",
        "research/tz53-l1-account.py": "e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94",
        "engine/k2-bot.py": "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906",
        "engine/km1-bot.py": "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2",
        "research/tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"}
BESIDE = {"research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
          "research/tz72-km1-v3.py": "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34",
          "research/tz79-gf1-unit.py": "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9"}
with open(REPO + "CryptoTZ/TZ-82-wx2-unit.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
found, want, i = {}, dict(OWN), 0
while i < len(lines):
    if lines[i].startswith("```") and " file=" in lines[i]:
        name, j = lines[i].split(" file=", 1)[1].strip(), i + 1
        while lines[j] != "```":
            j += 1
        found[name] = ("\n".join(lines[i + 1:j]) + "\n").encode("utf-8")
        i = j
    i += 1
assert sorted(found) == sorted(OWN), sorted(found)
found["engine/wx2-bot.service"] = found["deploy/systemd/wx2-bot.service"]
want["engine/wx2-bot.service"] = OWN["deploy/systemd/wx2-bot.service"]
for src, sha in list(COPY.items()) + list(BESIDE.items()):
    name = src if src in BESIDE else "engine/" + os.path.basename(src)
    with open(REPO + src, "rb") as fh:
        found[name], want[name] = fh.read(), sha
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
| `engine/wx2-bot.py` | A | 2,648 | 157,419 | `14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f` |
| `deploy/systemd/wx2-bot.service` | B | 33 | 1,444 | `38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad` |
| `research/tz82-wx2-unit.py` | C | 61 | 2,950 | `0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e` |
| `b-env.sh` | D | 90 | 5,317 | `8650f569436520b49b6fe63b586cf073c02310fd99b1d61e1e01ff1bd1eac645` |
| `b-owner.sh` | E | 8 | 936 | `cefa421cda4122728e566e13e1d59442b994b47321c51518ebd0d0a4ef6a8561` |
| `b-deploy.sh` | F | 104 | 5,666 | `82e52e69b916fba35b9943e04872e2ff4e292327aaadd3c6efc593b4abbe7bd9` |

Seventeen lines, or BLOCKED. **This table is the one place the six files' lines, bytes and hashes are written**, beside
the script that checks them and Appendices D and F, which name the first two; the others are map §0's rows. **`I0`** is
`nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz82-work/stage/research/tz82-wx2-unit.py`, and **`I`** the same of
`/root/tz82-work/wt/`, the committed instrument, from §3.1 on; each run from `/root/tz82-work`, which every mode
asserts.

**The instrument's self-test, before its first use here** (CANON PART VI, its eighth rule): `I0 selftest` into
`logs/01-selftest.log` — **`SELFTEST PASS: 4 checks`**, TZ-79's own, then TZ-56a's **`SELFTEST PASS: 67 of 67 checks`** —
or BLOCKED; `fingerprint` and `number` wait for it.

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
tmux -V; test -e /tmp/tmux-0/btc-l1; echo "btc-l1 socket exit=$?"
git worktree list
echo "$S" | tee /root/tz82-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login. **H5** — `tmux -V`
  prints a version: B-OWNER runs in a tmux server of its own (§3.3).
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these seven failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

**The capture host.** Memory: `157,499,106` bytes available — TZ-56a's floor, `2 × ⌈65,679,360 × 1.199⌉` (map §6,
memory). Disk: `4,361,691,000` bytes free while the instrument writes — the host's `2,000,000,000` and a day of the
fastest drain map §6 records there, `2,361,691,000` — and `1,300,000,000` more at the start, `5,661,691,000`; this run
writes under `40,000,000`.

**The Kalshi host, where WX2 runs**, by its own floors at the start of `owner`, `ready`, `prove`, `serve`, `key` and
`clear-stop` (`at_home`, K2's `floors`):

- **memory: `179,850,000` bytes available** — `⌈150,000,000 × 1.199⌉`, `150,000,000` above every mode's peak in the
  Architect's runs: the self-test's `143,806,464`, the unit's own process `105,713,664` over half an hour of
  the venue's live books, `74,000,000` of it the venue's client and its dependencies. **Once and not twice, which map §6's
  rule would make it:** twice is `359,700,000`, and the host held `367,472,640` available with KM1 and GF1 running
  (TZ-79's G-LIVE), so the rule would refuse a unit that leaves the host `250,000,000`. The unit file gives it
  `MemoryMax=224M` and protects `36M`, what `system.slice`'s `200M` leaves beside KM1's `100M` and GF1's `64M` (map §7
  item 233), so that neither's protection shrinks;
- **the room on `/`: `2,247,483,648` bytes** — KM1's and GF1's own floor, `7,340,072,960` available at TZ-79's G-LIVE;
  under it a running WX2 holds. B-ENV writes `42,400,000` bytes for good and `14,427,952` of wheels §9 removes; the unit
  under `20,000,000` bytes a day before its record is packed, hour by hour.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-82*' 'refs/tags/tz-82*'; echo "refs exit=$?"
```

### 0.6 The Kalshi host — its access, its identity, its logins, and this run's files on it

Into `logs/06-access.log`:

```
K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; }
K true; echo "access exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh-keygen -lF kalshi-host
K 'hostname -s; id -un; for d in /root/tz82-work /root/wx2-env /root/wx2-bot-svc /var/lib/wx2-bot /etc/wx2-bot /etc/systemd/system/wx2-bot.service; do test -e $d; echo "$d exit=$?"; done; command -v curl file systemd-run; echo "tools exit=$?"; sha256sum /root/km1-bot-svc/km1-bot.py /root/km1-bot-svc/k2-bot.py /root/gf1-bot-svc/gf1-bot.py; systemctl show km1-bot.service gf1-bot.service -p Id -p ActiveState -p UnitFileState -p NRestarts -p MainPID'
K 'mkdir -p -m 0700 /root/tz82-work/logs'; echo "mkdir exit=$?"
(cd /root/tz82-work/stage && tar -cf - engine b-env.sh b-deploy.sh -C research tz82-wx2-unit.py tz79-gf1-unit.py tz72-km1-v3.py) | K 'tar -C /root/tz82-work -xf -'; echo "copy exit=$?"
K 'cd /root/tz82-work && sha256sum engine/* b-env.sh b-deploy.sh tz82-wx2-unit.py tz79-gf1-unit.py tz72-km1-v3.py'
K 'cd /root/tz82-work/engine && /usr/bin/python3 -B wx2-bot.py host'; echo "KH exit=$?"
```

**`access exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned host key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types beside it allowed; `root`; the six paths
`exit=1` each; `tools exit=0`; KM1's two files at §0.1's hashes of `engine/km1-bot.py` and `engine/k2-bot.py`, GF1's at
`00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc`; `mkdir exit=0`, `copy exit=0` and the fourteen files
at §0.1's hashes; `KH PASS: 5 of 5` and `KH exit=0`** — WX2's own read of the host's identity (`mode_host`). Anything
else is BLOCKED. KM1's and GF1's states are read here and gate nothing. Where the host does not answer at all — `access
exit=255` — the report says so first: the host is down or out of reach, KM1 and GF1 with it, and the Boss's step is the
server's restart in Vultr's panel.

**G-LOGINS** (map §7 items 212 and 220), into `logs/06-logins.log`, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/km1-bot-svc && nice -n 19 /usr/bin/python3 -B k2-bot.py logins' >> /root/tz82-work/logs/06-logins.log 2>&1; echo "logins exit=$?" >> /root/tz82-work/logs/06-logins.log; echo "sessions of another address but the Boss's own of 2026-11-28: $(grep 'ANOTHER ADDRESS$' /root/tz82-work/logs/06-logins.log | grep -c -v 'SESSION root on pts/0 at 2026-11-28T15:07:04Z: ANOTHER ADDRESS$')" >> /root/tz82-work/logs/06-logins.log
```

K2's `mode_logins`, from the copy of K2's file KM1 loads. **`L2`, `L3`, `L4` and `L5`, each `PASS`, go on**; `L1` — the
journal still holding the boot's first minute — decides nothing. **Where `L1` reads `FAIL`, `L3` may read `FAIL` with it
and the run goes on, only where the last line counts `0`** (map §7 item 264 (5)). **Any other `FAIL` of the four is
BLOCKED:** no key of this run's is made, and the report tells the Boss first of all to delete the keys `k1-stockholm` and
`km1-stockholm` in his Kalshi account at once, and which login failed, by its instant.

**The host read**, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz82-work && /usr/bin/python3 -I -B tz82-wx2-unit.py selftest && /usr/bin/python3 -I -B tz82-wx2-unit.py studio' >> /root/tz82-work/logs/06-studio.log 2>&1; echo "studio exit=$?" >> /root/tz82-work/logs/06-studio.log
```

**`SELFTEST PASS: 4 checks` and `studio exit=0`**, or BLOCKED. `studio` reads the room, the memory, the units' states and
G-STUDIO — map §7 item 233's conditions, a report: each condition that fails goes into the report's §6 for the Boss to
give the studio's architect.

---
## 1. What is fixed, and what this run decides

Function names are Appendix A's; `W.` names are `research/wx1-paper.py`'s, the paper run's own, frozen by TZ-80.

### 1.1 Fixed before this TZ, and unchanged by it

**The rule and the model are WX0's and WX1's** (CANON §1.10): from 16:00 to 24:00 of a station's local day, a side of
one range of `<city>-daily-lowest-temperature` whose best ask stands at five cents or more, and of which five shares or
more stand ten cents or more under the odds of the station's last routine report, is bought once, ten shares at most,
and held to settlement; the odds are the frozen model's, `research/wx1-model.txt`. **WX0 read EARN on dates no one had
read** — `88` units, a mean of `+0.0725` a share, t `4.795` against `2.880`, the autumn's `16` units `+0.1084` (TZ-81a;
map §7 item 280) — and the decision fixed before that reading is this TZ, without waiting for WX1's first look (CANON
PART II). **Its account:** the bot's own Deposit Wallet, its whole balance the ceiling (map §7 item 258); its host, the
Kalshi host in Stockholm (item 250); its loss limit, `20` pUSD of settled purchases.

### 1.2 How the unit follows it

| step | what the unit does |
|---|---|
| **reports** (`Eyes.turn`, `W.Unit.readings`), every `5` s | the weather centre's reports of every station in its window every `10` s, a station's own file at the weather service every `15` s where a report is due; WX1's code, its paces of `30` s apart |
| **odds** (`W.Unit.price`) | at each new routine report, WX1's own, the frozen model's |
| **books** (`Eyes.books`), once a second | the order books of every event in its window, of the sides whose odds let the rule buy |
| **the rule** (`decide`) | WX1's own `Rule`, at the read that shows the ask |
| **an order** (`buy`, `Venue.buy`) | one fill-and-kill buy, its line written before it is sent; its shares standing at the limit recorded with it, for a scale-up's size |
| **the ledger** (`ledger_cycle`), every `60` s | its purchases by the shares of their token on chain, its markets' answers by WX1's own reader, its winnings paid, the wallet's cash; its loss limit; its reading by dates |

**Where it departs from the paper run, by necessity:** the paper run buys at the read after the one that shows an ask,
five seconds on, because it cannot send an order; the unit sends at once, and what meets the order is the answer. A read
each second for the paper run's five, and the reports at a third of its paces, are the robot's speed and no term of the
rule.

**The venue's two least sizes, and what they do to ten shares [read from the client and its refusals; the prove meets
both].** A marketable buy under one dollar is refused, and one under five shares at its price is refused. So an order is
in dollars, whole cents (`order_of`): **the cost of ten shares at the asks read, or one dollar where ten shares cost
less** — an ask at `0.06` is bought for a dollar, some sixteen shares; and its price is the rule's limit, or, where five
shares at that limit would cost more than those dollars, the highest price at which they do not, so that an order never
buys past ten shares because a dearer ask stands behind a cheap one. Over WX0's days and the read days, `205` of `1,366`
purchases cost under a dollar and earned `12` to `18%` of the money [the Architect, 2026-12-22]: leaving them out would
cost more than rounding them up.

**What an answer leaves** (`Venue.buy`, `answer`): **filled** — its shares and cost by the venue's answer, confirmed by the
shares on chain, a fill dearer than its terms a stop; **none** — nothing matched: the side again at the next read, then
after `2`, `5`, `15` and `60` s; **an answer lost** — the side taken and the money counted at its most until the chain
shows its shares, or, ten minutes on, shows none; **a trade that failed** — read from the wallet's own trades where its
shares are not on chain in ten minutes, and taken off its books; **refused** — that market left for fifteen minutes. **A
position is known by the shares on chain, never by an answer alone** (CANON PART VI, the sixth rule).

**Measured by the Architect for this TZ, on public data (map §7 item 282):** `balanceOf` of the Protocol V2 positions'
contract reads a taker's shares to the last millionth — eight of eight buyers of one market, their shares by their
trades — **so the taker's fee is not taken in shares; it is charged in pUSD on top** (the client's own arithmetic, and
G-FEE's); the venue's book of `264` sides is read in `0.2` to `0.4` s; at every hour of the day two or more of the
events stand in their windows.

### 1.3 Its money, and its loss limit

**The ceiling is the wallet's cash:** no order is sent for more than it holds with the fee on top (`order_of`). WX0's days
laid out `26` to `48` pUSD at ten shares, so a wallet of about `47` buys nearly all of the rule's purchases; what it cuts
is told to the Boss once a day. **The loss limit is `20` pUSD of settled purchases**, the prove's among them (`money`,
`ledger_cycle`): at it the unit stops itself. What it can cost: the settled loss can pass `20` by the purchases then
open; the wallet bounds it all.

**Winnings are paid by the venue's own redeemer** where the wallet has it on — polymarket.com, Settings, Trading, «Auto
redeem your wins», a setting of the Boss's: a session key cannot redeem. G-READY prints whether it is on; the unit sees
each won position leave the wallet, and where one stands a day unpaid it reminds him, with a sound.

### 1.4 Its reading — the looks fixed now, before its first order

**A unit is a date, or dates taken in order until they hold five purchases by the rule**, every one settled (`units`): the
money of its purchases — what they pay, less their cost and the fee — over their shares; up to the first date not over at
every station, or with a purchase unsettled or an order of no known end; a market answered half to each side counts in
none, and the prove's purchase in none. **At `14`, `21`, `28` and `42` units, once each**, WX1's own `reading_of`:
**EARN** where the units' t against `0` is at or above the look's critical value; **NO EARN** where the t against one cent
is at or below its negative; else UNDECIDABLE. Each look is one-sided at `1/1600`, the four together at most `1/400`, in
the t-test's own model:

| units | critical t | power of EARN by then, the units' mean over their deviation `0.51`, all WX0's | `0.72`, its autumn's | `1.0` |
|---|---|---|---|---|
| `14` | `4.1013404820893139696` | `0.05` | `0.15` | `0.41` |
| `21` | `3.7538822509973952966` | `0.13` | `0.38` | `0.78` |
| `28` | `3.6036779515531635381` | `0.25` | `0.61` | `0.94` |
| `42` | `3.4667910673433067` | `0.48` | `0.88` | `1.00` |

[modelled: 400,000 draws of normal unit means]. The first look is about 2027-01-07. **EARN** — told to the Boss, the unit
runs on, and the next step is a scale-up, sized from the shares recorded at every purchase, its size the Boss's; the
scale-up's TZ first publishes WX2's records and the Architect re-derives the reading. **NO EARN** — the unit stops itself
and the stations' reports close as a route on the lowest temperatures. **UNDECIDABLE at `42`** — it runs on, no more
looks, and the Architect decides on its records.

**The robot and WX0 are not one measurement.** WX0 held what others bought at the rule's terms on past days; the robot
meets the asks left to it, second by second, beside whoever else reads the same reports. The difference is what this TZ
measures; every order's record keeps the asks read with it and what became of it.

### 1.5 What stops it, and what holds it

| | the ground | what follows |
|---|---|---|
| **a stop** — its record holds across restarts and boots until it is cleared on the host; exit `3`, not restarted | «Стоп» in its chat; the settled loss at `20` pUSD, `LOSS`; `NO EARN`; a geoblock read of `blocked`, `GEO`; a fill dearer than its order's terms, `FAULT` | no new purchase; what it bought is held to settlement |
| **a hold** — a state that ends by itself (map §7 item 264) | the key refused three times running, `AUTH`; the venue in maintenance or for resting orders alone, `VENUE`, fifteen minutes; orders refused in three markets running, `REFUSED`, fifteen minutes; closed-only mode, `CLOSED`; the books in a window or the wallet unread for ten minutes, `READ`; the host's clock five seconds from the venue's, `CLOCK`; `/` under its floor, `DISK`; a purchase not on chain for an hour, `UNCONFIRMED` | no new purchase; its reads and the Boss's commands go on; lifted by the first whole read that finds the ground gone, the Boss told once at each end, without a sound |
| **neither** | the weather centre silent for five minutes; the wallet not yet read; the cash short; a market of another kind or a dearer fee; an order that met nothing | that purchase is not made; the cash short is told once a day |

**The Boss's messages:** the results at 06:00, 12:00 and 18:00 UTC — 10:00, 16:00 and 22:00 in Batumi — without a sound;
each start, stop and reading; «Статус» and «Сделки» on his ask; a reminder that needs his hand with a sound, never in his
night. **«Стоп» alone acts**, and no message places, sizes, prices or starts anything (CANON PART IV). **The last stop of
the order path is the session key's revocation**: his Relayer API key typed again and one signature, at any time after this
run — no block of it — from the server in Warsaw, under root:

```
ssh -t kalshi-host 'LC_ALL=C.UTF-8 /root/wx2-env/bin/python -B /root/wx2-bot-svc/wx2-bot.py revoke'
```

### 1.6 The outcomes of this run, fixed before it

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing installed |
| `B-ENV END exit=1` | the block again, twice at most — a download cut short is its likeliest ground, and it keeps what it has; then **BLOCKED**, the report quoting the FAIL |
| B-OWNER ends on another exit than `0` | the Executor reads its log, names the line that stopped it, and gives the Boss the same line again with one sentence in Russian on what to do differently, twice at most; what he gave stays given |
| no answer of the Boss's within B-WAIT's bound, four runs of it | the run ends at §3.6 with what it installed left as it stands, nothing started; the report says that a new TZ goes on from there |
| `B-DEPLOY END exit=0` | WX2 runs; G-LIVE twenty minutes after its start |
| `exit=1` at G-READY, `R4` or `R5` its one FAIL | the wallet's cash or allowance: the report's first line and the Boss's next action |
| `exit=1` at G-PROVE, `G-STOP FAIL` the one FAIL of its six | the Boss did not press in time: the Executor gives him §3.4's second line, and on his «готово» runs the block again, twice at most |
| `exit=1` at G-PROVE, `bought None` in its record's line, or `stop VENUE` | no market near enough, or the venue in maintenance: the block again, `sleep 1800 &&` before it, twice at most |
| `exit=1`, any other, before the start | WX2 is not started; what was installed stays, its unit disabled, its purchase held; the report quotes the FAIL and the lines before it |
| `exit=1` after the start | B-DEPLOY has stopped WX2, `disable --now`; its purchases are held; the report the same |
| `exit=6` | WX2 has served already: nothing touched, the report says what stands |
| G-LIVE FAILs, but `L5` alone | **B-STOP** (§3.6): WX2 stopped and disabled, its purchases held; the report names the check |
| G-LIVE FAILs, `L5` alone | a hold, a state that ends by itself: WX2 is left as it runs, and the report names its ground |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/wx2-bot.py`, `deploy/systemd/wx2-bot.service` and `research/tz82-wx2-unit.py`, new, byte for byte Appendices
   A, B and C, on branch `tz-82-wx2-unit`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-82-wx2-unit-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and the
   exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request.

**The capture host.** *Written:* `/root/tz82-work/**`; the tmux socket `/tmp/tmux-0/btc-l1`, by B-OWNER; `/root/btc-forensics/`,
by exclusive create only (§9); in the primary checkout, its `.git` for the branch and the worktree and its
`CryptoReports/` for the report. *Removed, under §3.5 and §9 alone:* `/root/tz82-work/` with its worktree, the socket, and
the directories `I scratch` names earlier.

**The Kalshi host.** *Written and removed by §9:* `/root/tz82-work/**`; the self-tests' trees, by themselves. *Made by
B-ENV:* `/root/wx2-env/`, the client's environment; `/root/wx2-bot-svc/`, `0700`, its nine files `0600`;
`/var/lib/wx2-bot/`, `0700`; `/etc/systemd/system/wx2-bot.service`, `0644`; `/etc/wx2-bot/`, `0700`, and in it
`session-key`. *By the Boss's hand, through `owner`:* `/etc/wx2-bot/telegram-token` and `chat-id`, each `0600`;
`/var/lib/wx2-bot/account.json`; and `/etc/wx2-bot/relayer-key`, removed once his signature is confirmed. *From its
prove on,* WX2 writes its own record in `/var/lib/wx2-bot/`. *Units:* `wx2-bot.service` enabled and started; the
transient `tz82-env-<second>.service`, `tz82-deploy-<second>.service` and the self-test's scope. *Read:* §0.6's; WX2's
own files; `/proc`; and G-STUDIO's reads, TZ-72's.

**Prohibited, each absolutely:**

1. No committed file is modified, on any branch; on `main` every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing of KM1's, of GF1's, of K2's, of the attestation's reader's or of the studio's is written, moved, removed or
   restarted.** WX2's own hook refuses it a path of any of them (`PROTECTED`), and every write outside its own record.
3. **No other unit's tree or credential is opened** on either host. **Named exemptions, shell reads alone:** §0.3's `df`,
   `find` and `grep -c` of the recorder's store; §0.6's `sha256sum` of KM1's and GF1's code and K2's own `logins`; the
   units' states by `systemctl show`. **Nothing under `/var/lib/wx1-paper/` is opened or printed.**
4. **No unit is started, stopped, enabled or disabled but `wx2-bot.service` and the transient ones above.** No system
   package, account, file system or setting of either host is changed.
5. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
6. **No process** of the unit's but `file`, which its client's import asks of the interpreter, and `systemctl` in its
   `unit` and `live`; of the instrument's but `git` and `stat` on the capture host, and `systemctl` and `docker` in
   `studio`, TZ-72's reads of them alone; and the shell's own commands as §0, §3, §9 and Appendices D to F name them.
7. Nothing is pushed to `main` except the report of item 2 above; no dataset, archive or binary enters git history.
8. **No key, token, chat's id, address, signature, transaction's hash or whole order's id is printed, copied or
   published**: WX2 prints no more of an order's id than its first eight characters, what the Boss checks before he signs
   goes to his terminal alone, and G-PRINT reads every log (§3.7). This binds the Executor's own reads (map §7 item 118):
   no file of `/etc/wx2-bot`, `/var/lib/wx2-bot`, `/etc/kalshi-bot`, `/var/lib/gf1-bot`, `/var/lib/km1-bot`,
   `/var/lib/k2-bot` or `/root/.ssh` is printed by any command but this TZ's, and nothing the Boss is asked for in his
   terminal is asked of him in the chat.
9. **No order is placed, sized, cancelled or looked up by any hand or tool but WX2's own modes**, and none of the L1
   positions that may still stand in the wallet is touched or printed.

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **Where the session's container restarts and loses a background command**, the same block is
run again; each appends under a new `date -u` line. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and
B-RECLAIM-OWN without its `worktree remove`; after it, the run goes to §3.7 and §9.

### 3.1 The branch and its three files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-82-wx2-unit /root/tz82-work/wt origin/main
for f in engine/wx2-bot.py deploy/systemd/wx2-bot.service research/tz82-wx2-unit.py; do install -m 0644 "/root/tz82-work/stage/$f" "/root/tz82-work/wt/$f"; git -C /root/tz82-work/wt add "$f"; done
(cd /root/tz82-work/wt && sha256sum engine/wx2-bot.py deploy/systemd/wx2-bot.service research/tz82-wx2-unit.py)
git -C /root/tz82-work/wt commit -m "TZ-82: WX2's unit - Polymarket's lowest-temperature markets bought by the stations' own reports, ten shares a purchase, from the bot's wallet - engine/wx2-bot.py, deploy/systemd/wx2-bot.service; the run's instrument, research/tz82-wx2-unit.py"
git -C /root/tz82-work/wt diff --numstat origin/main HEAD
git -C /root/tz82-work/wt push -u origin tz-82-wx2-unit; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-82-wx2-unit
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` three lines, §0.1's line counts and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then `gh pr create --base main --head tz-82-wx2-unit
--fill` into `logs/31-pr.log`. **B-ENV is not run before the push is read on `origin`:** the code the host runs is the
branch's.

### 3.2 B-ENV — the client, the self-test, the code and the key

Appendix D, on the Kalshi host under `systemd-run`, so that no dropped connection ends it; one paste, a background
command, the Executor's attempt first and the Boss's where it is refused:

```
cd /root/tz82-work && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; } && E() { K 'grep -c "B-ENV END exit=" /root/tz82-work/logs/40-env.log 2>/dev/null'; } && n=$(E; true) && { date -u; K 'systemd-run --unit=tz82-env-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz82-work/b-env.sh'; echo "run exit=$?"; } >> logs/32-start.log 2>&1; for _ in $(seq 1 150); do tail -n 1 logs/32-start.log | grep -qx 'run exit=0' || break; sleep 30; e=$(E); [ "${e:-0}" -gt "${n:-0}" ] && break; done; K 'cat /root/tz82-work/logs/40-env.log' > logs/32-env.log; tail -n 40 logs/32-env.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log whole in
`logs/32-env.log`, its last line **`B-ENV END exit=0`**. **Its steps, each gated on the one before it:** the staged bytes
and KH; **G-ENV** — the `35` wheels fetched, each kept only at its size and SHA-256, `/root/wx2-env` made and its `34`
distributions installed from those files alone, then read against the pins and their own records, and the client's
contracts, hosts and terms against this file's (`mode_env`), **`G-ENV PASS: 4 of 4`**; **the unit's self-test**, no
request leaving the host, in a scope whose memory is its unit's, **`SELFTEST PASS: 94 checks`** — two minutes in
the Architect's runs, several there; the code, the frozen files it loads and its unit file installed and read back, the
unit `loaded` and `disabled`; **G-KEY** — the session key made once, `0600`, root's, and its address re-derived.

### 3.3 The Boss's part — B-WAIT and B-OWNER

**First B-WAIT**, a background command: it reads B-OWNER's log on the Kalshi host every `20` s, for `6,900` s at most,
until a run of B-OWNER ends, and then prints it whole:

```
cd /root/tz82-work && date -u >> logs/33-wait.log && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host "$1"; } && C() { K 'f=/root/tz82-work/logs/50-owner.log; test -e $f && grep -c -E "^exit=[0-9]+$" $f; true'; } && L() { K 'f=/root/tz82-work/logs/50-owner.log; test -e $f && tail -n 1 $f; true'; } && n=$(C) && for _ in $(seq 1 345); do [ "$(L)" = "exit=0" ] && break; e=$(C); [ "${e:-0}" -gt "${n:-0}" ] && break; sleep 20; done; K 'cat /root/tz82-work/logs/50-owner.log' > logs/33-owner.log 2>/dev/null; echo "runs of B-OWNER ended: $(C); the last: $(L)" >> logs/33-wait.log; tail -n 1 logs/33-wait.log; tail -n 12 logs/33-owner.log
```

**Then the Executor gives the Boss this text, in Russian, and the line under it in a code block of its own:**

> **Нужны вы — минут на пять.** Приготовьте в телефоне: **1)** Telegram → BotFather → `/mybots` → бот, который раньше был
> роботом L1 → **API Token** — скопируйте токен (или сделайте нового бота: `/newbot`); **2)** polymarket.com в аккаунте
> бота → Settings → «API-ключи» → **создайте ключ релеера** и не закрывайте окно: понадобятся ключ и «Адрес
> подписанта»; там же, Settings → Trading, включите **«Auto redeem your wins»**; **3)** MetaMask, аккаунт бота.
>
> Откройте Termius, сервер в Варшаве (под root), вставьте строку ниже и нажмите Enter. Она спросит токен бота и ключ
> релеера — ввод скрыт, — затем «Адрес подписанта» и попросит отправить боту `/start`. Потом нажмите Enter — появится
> ссылка: откройте её **во встроенном браузере MetaMask**, проверьте, что это разрешение сессионного ключа, подпишите,
> скопируйте подпись и вставьте её в Termius. **На подпись есть полторы минуты**; не успели — появится новая ссылка. Если
> Termius отключился, вставьте ту же строку ещё раз: вопрос ждёт вас. В конце будет «Готово: бот получил право
> торговать. Вывести деньги этим ключом нельзя.»

```
tmux -L btc-l1 -f /dev/null -u new-session -A -s wx2 'bash /root/tz82-work/stage/b-owner.sh'
```

**B-OWNER** — Appendix E, `owner` on the Kalshi host in TZ-51's own tmux server, `btc-l1`, which leaves the question
standing where the phone drops the connection (map §7 item 189). **Its steps, each kept once done** (`mode_owner`): the
bot's token, read answering as a bot; the owner's Relayer API key and its address; the one private chat that sends
`/start`, pinned; **G-AUTH** — the owner's Deposit Wallet derived and read deployed, the session key's authorization
built by the client's own code, its link to the signing page `docs/l1-sign.html`, his signature recovered to the owner,
submitted, its transaction confirmed, and the key read acting for the wallet, **`G-AUTH authorize PASS`** — and the relayer
key removed. A signature the relayer finds too near its deadline is given another link; a key or an address it does not know
is asked again (`owner_signs`). **B-WAIT ends at `exit=0`, and B-DEPLOY is run at once**, so that his two steps are one sitting. Another
exit, or B-WAIT at its bound: §1.6's row, B-WAIT run again first.

### 3.4 B-DEPLOY — proved, started

**It is run only after `B-ENV END exit=0` and B-OWNER's `exit=0`.** As it starts, the Executor gives the Boss this line in
Russian: «Через пять–десять минут бот в Telegram попросит нажать «Стоп». Нажмите в течение 30 минут: это проверка
кнопки, после неё бот начнёт работать.» Appendix F, on the Kalshi host under `systemd-run`; one paste, a background
command, the Executor's attempt first and the Boss's where it is refused:

```
cd /root/tz82-work && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; } && E() { K 'grep -c "B-DEPLOY END exit=" /root/tz82-work/logs/60-deploy.log 2>/dev/null'; } && n=$(E; true) && { date -u; K 'systemd-run --unit=tz82-deploy-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz82-work/b-deploy.sh'; echo "run exit=$?"; } >> logs/34-start.log 2>&1; for _ in $(seq 1 170); do tail -n 1 logs/34-start.log | grep -qx 'run exit=0' || break; sleep 30; e=$(E); [ "${e:-0}" -gt "${n:-0}" ] && break; done; K 'cat /root/tz82-work/logs/60-deploy.log' > logs/34-deploy.log; tail -n 40 logs/34-deploy.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log whole in
`logs/34-deploy.log`, every run of it under its own `BEGIN`, its last line **`B-DEPLOY END exit=N`**. **Its steps, each
gated on the one before it:** the installed bytes and KH; WX2 not served before; **G-READY**, `8 of 8` (`ready_flow`) — the
address not blocked, a session key's Deposit Wallet outside closed-only mode, the key's days, `20` pUSD at least, the V2
exchange's allowance the maximum, nothing resting, ten events it can trade, the bot and its chat; and, no gate, whether
the redeemer is on; **G-PROVE**, each of its six gates, over the unit's own request path (`prove_flow`) — **G-TRIP**, a
post-only order on a negative-risk market of Protocol V2 placed, read in the wallet's open orders, cancelled and read
gone, its money back, L1's own `round_trip`; **G-NONE**, a dollar bid at the lowest price, which meets nothing and rests
nowhere; **G-BUY** and **G-FEE**, five shares, a dollar at least, bought in the market that settles first of those whose
ask stands within five cents of its bid, between `0.10` and `0.60`, its shares read on chain and the wallet's money
less by its cost and no more than its fee; **G-STOP**, the unit's own loop, buying nothing, until the Boss's «Стоп»; and
**G-EYES**, as that loop ends, three minutes on at least, the odds in force of four fifths or more of the events in their
window; **G-HOLD**, systemd's start with that record standing: exit `3`, no lookup and no request; the stop cleared;
`since=` and the start; **G-UNIT**, `20` s after the unit's start line: active, running, enabled, not restarted. A FAIL
after the start stops WX2, `systemctl disable --now`. §1.6 says when the block is run again; its second line for the
Boss, where G-STOP alone FAILed: «Кнопка не была нажата за 30 минут, бот не запущен. Когда будете у телефона, напишите
здесь «готово» — бот через несколько минут снова попросит нажать «Стоп».»

### 3.5 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz82-work/scratchpad.path)")"` into `logs/35-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz82-work && date -u >> logs/35-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/35-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/35-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz82-wx2-unit.py reclaim "${D[@]/#/$P/}" >> logs/35-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/35-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.6 G-LIVE — WX2 twenty minutes after its start, and B-STOP

A background command, run where B-DEPLOY started WX2:

```
cd /root/tz82-work && N=$(grep -o 'since=[0-9]*' logs/34-deploy.log | tail -n 1 | cut -d= -f2) && w=$(( N + 1200 - $(date -u +%s) )) && { [ "$w" -le 0 ] || sleep "$w"; } && date -u >> logs/36-live.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "cd /root/wx2-bot-svc && nice -n 19 /root/wx2-env/bin/python -B wx2-bot.py live $N; echo live exit=\$?; nice -n 19 /root/wx2-env/bin/python -B wx2-bot.py status; cd /root/tz82-work && /usr/bin/python3 -I -B tz82-wx2-unit.py studio" >> logs/36-live.log 2>&1; echo "read exit=$?" >> logs/36-live.log
```

**`G-LIVE PASS: 5 of 5` and `live exit=0`** (`live_checks`, over the unit's own journal and record): the unit active and
running; no stop record; one start since, this code's, no error and no stop; a read of the books in every four seconds
or oftener, half of them done within a second; no hold. After it, `status`, and the host's room, memory and units again.
**B-STOP**, where §1.6 asks for it, one paste, its log `logs/36-stop.log`:

```
cd /root/tz82-work && date -u >> logs/36-stop.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'systemctl disable --now wx2-bot.service; echo "stop exit=$?"; systemctl show wx2-bot.service -p ActiveState -p UnitFileState' >> logs/36-stop.log 2>&1
```

`stop exit=0`, `ActiveState=inactive`, `UnitFileState=disabled`.

### 3.7 The closing reads, and G-PRINT

§0.3's commands again, but its last line, into `logs/37-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-82*' 'refs/tags/tz-82*'` into `logs/37-refs.log`. Then, into `logs/37-print.log`:

```
cd /root/tz82-work && grep -H -c -E '(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)' logs/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '[0-9]{8,10}:[A-Za-z0-9_-]{35}|PRIVATE KEY|ghp_|github_pat_' logs/* | grep -v ':0$'; echo "G-PRINT secret grep exit=$?"; grep -H -c -E '0x[0-9a-fA-F]{40}' logs/* | grep -v ':0$'; echo "G-PRINT address and hash grep exit=$?"
```

**G-PRINT** — no log holds an IPv4 address, a token's or a private key's form, or a `0x` followed by forty hexadecimal
digits or more, which an address, a key, a hash, a signature and an order's id all are: all three `grep`s list no file,
each `exit=1`. Where it FAILs, the report names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's seventeen lines; the self-tests; `FINGERPRINT PASS`; H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it | `logs/00-` to `06-` |
| **B-ENV** | `G-ENV PASS: 4 of 4`; `SELFTEST PASS: 94 checks`; `INSTALL PASS`; `G-KEY PASS`; `END exit=0` | `logs/32-env.log` |
| **B-OWNER** | `G-AUTH authorize PASS`; `exit=0` | `logs/33-owner.log` |
| **B-DEPLOY** | `G-READY PASS: 8 of 8`; `G-PROVE PASS`, each of its six gates; `G-HOLD PASS`; `G-UNIT PASS`; `END exit=0` | `logs/34-deploy.log` |
| **G-LIVE** | `5 of 5`, where B-DEPLOY started WX2 | `logs/36-live.log` |
| **G-PRINT** | three `exit=1` | `logs/37-print.log` |

**§0 alone BLOCKs.** The verdict this TZ exists for is **WX2 running on the bot's own wallet by the bytes of Appendix A, or
the gate that keeps it off**. Its own reading, §1.4, is made by the unit as its dates settle, and by a later TZ's
re-derivation from its records; this run judges none of its results.

---
## 5. The code, and what proves it

**The unit**, Appendix A, is a new file; under `serve` it runs in `/root/wx2-env`, the venue's client at its pins. What
earlier TZs gated or proved live is not written again: WX1's model, odds, rule, reports, listing, answers and reading,
L1's order path, round trip and reads of the chain, TZ-53's flow of the owner's signature, K2's records, Telegram and
floors and KM1's commands, night and audit policy are taken by name from the committed files, each by its SHA-256, and
nothing else of any of them runs (`load_frozen`). An audit hook refuses every write outside its own record, every host
but its eight, IPv6, and every other unit's file, mode by mode (`policy`, KM1's).

**The client moves from `0.20.0` to `0.24.0`,** of 2026-12-15 — the first written for the venue's matching engine of
2026-12-14; its contracts are `0.20.0`'s, compared line by line, and the other `34` wheels are TZ-50's (map §7 item 282).

**Its self-test, `94` checks**, runs against stand-ins of the venue over loopback, met by the venue's own client,
over WX1's own world of London and New York, each order matched against the asks that stand and seen on chain seconds
later: a day and a half with a start in the middle, sources refused and asks whose fate is known, every purchase, its
money and what the Boss is told; an order's every answer — filled, partly filled, met nothing, lost and taken, lost and
not taken, delayed, failed on chain, refused in one market and in three, the venue restarting, the key refused, a fill
dearer than asked, the cash short, the venue's view of the cash behind the chain, the unit ended between an order and
its answer; each hold begun and ended by itself; each stop, and not a word while its record stands; the loss limit and
the reading over records whose arithmetic is done by hand; the prove with the button, without it and under a poor
wallet; **the Boss's own step at a real pseudo-terminal**, a wrong token, a wrong relayer key, a wrong address and a
signature too late among it, and the revocation; the hook's yes and no; G-LIVE and each of its five refused; every mode
under its own policy (CANON PART VI, its seventh rule). **Each of
`49` defects put back one at a time fails it.**

**Twelve real days read already, by this code** [the Architect, 2026-12-23, deciding nothing] — CANON PART IV asks it of
a unit that runs for weeks. The unit's own loop on a clock of its own over the events dated 2026-12-03 to 2026-12-14, the
stations' own reports, the venue's own documents and asks made of the fills others made, with outages of each source,
a chain that goes silent, answers lost, delayed, failed and refused, and a restart every few hours, `22` in all;
then every state it keeps against the same computed at once by other code: **`145` of `145` sides the rule buys over
the unit's own record bought at the rule's own read and limit**; no side the rule does not buy; every answer the venue's;
its money the wallet's to `0.00003` pUSD; its reading's units those recounted from its order lines.

**On the venue's live public data**, the account, its orders and Telegram stood in, on the events dated 2026-12-22 alone:
thirty minutes, a read of the books a second, `0.22` s long at the median and `0.27` at the ninety-ninth
of a hundred; a turn that reads the reports too `3.2` s at the ninety-ninth, on the Architect's own network;
`105,713,664` bytes at its peak.

**The run's instrument**, Appendix C, is TZ-79's committed one pointed at this run, its checks the same. **Every block of
§0 to §9, verbatim from this file, on a double of both hosts** [the Architect, 2026-12-23] — one machine, the Kalshi host
in file systems of its own, its `systemctl` and `ssh` stood in, the unit's code, environment and service real; the
venue, the chain's reads and Telegram stood in over TLS at their own names on the real clock, the events, the books and
the reports the venue's and the stations' own; the Boss's terminal a real tmux: **the whole run, `45` of `45` steps as this text expects them, in `27` minutes — the prove's orders, WX2 started, read twenty minutes on, B-DEPLOY run once more, WX2 stopped, every tree reclaimed; one run more, `44` of `44` — no wheel served, then all; a signature too late; a wallet of `19` pUSD; the button not pressed; the address blocked as WX2 started; and the block run again after each, every end §1.6's; and §0.0 to §0.5 again on this file's last words, the start refused before pull request #80's merge, beside TZ-83 and on another map.**

---

## 6. Cost

The self-tests: the instrument's `10` s, WX2's `125` s in the Architect's runs, a few times that on the host's one
processor. `fingerprint`, `number`, `scratch`, `studio`: seconds. **B-ENV:** `14,427,952` bytes fetched, the install and
G-ENV under two minutes, the self-test: the reading loop's bound `150` reads `30` s apart, `4,500` s of waiting. **The
Boss's part:** B-WAIT, `6,900` s at most a run, four runs. **B-DEPLOY:** `ready` some ten requests; the prove — the open
events' books in three requests, its orders, `60` reads of its purchase two seconds apart at most, the Boss's press,
`1,800` s at most and `180` at least; G-HOLD `30` s; the unit's start line `360` s at most and `20` s more: under `2,700`
s in all with a wait for memory at each mode's start; its loop's bound, `170` reads `30` s apart, `5,100` s. G-LIVE a
wait of `1,200` s. **No check reaches `3,600` s of compute.** The unit asks the venue one read of the books a second while
an event stands in its window, the weather centre six reads a minute and the weather service's files up to seventy, the
chain a few a minute, Telegram twelve.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; seventeen lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 | the script's asserts |
| V2 | the self-tests | the instrument's `SELFTEST PASS: 4 checks` on each host, here also `67 of 67`; WX2's `SELFTEST PASS: 94 checks` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-23-a; anchors 6 of 6, 4 re-derived; rows 110: frozen 107 of 107 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §0.6 | the access, the hashes, `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it; `studio exit=0` | yes |
| V6 | §3.1 | §0.1's three hashes; three files on the branch, each its line count and `0`; the pull request opened | yes |
| V7 | B-ENV | `G-ENV PASS: 4 of 4`, `INSTALL PASS`, `G-KEY PASS`, `END exit=0` | yes |
| V8 | B-OWNER | `G-AUTH authorize PASS`, `exit=0` | read |
| V9 | B-DEPLOY | `G-READY PASS`, `G-PROVE PASS`, `G-HOLD PASS`, `G-UNIT PASS`, `END exit=0` | read |
| V10 | `live` | `G-LIVE PASS: 5 of 5`, or the FAIL it reads | read, where run |
| V11 | §3.5, §3.7 | each earlier directory removed, `exit=1`; G-PRINT three `exit=1` | yes |
| V12 | every mode of the instrument's | `refused by the hook 0`; `PEAK` under `65,679,360` | recorded |
| V13 | §9 | `RECLAIM PASS`; `tz82-work exit=1` on both hosts; the tmux socket gone; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`: B-ENV's, B-OWNER's and B-DEPLOY's logs and `live`'s, whole; §0.3's,
§0.6's and §3.7's reads — of G-LOGINS its lines `L1` to `L5`, its `ACCOUNT` lines and its last two alone. In `## 4.
Gate`: §4's table filled from the logs, and **§1.6's row the run took**. **First in the report, three plain lines for the
Boss:** whether WX2 runs, since when, and on how much money; what its first twenty minutes read; his next action — and
where G-READY read `AUTO-REDEEM OFF`, that setting is it. Every figure is quoted from a line the unit, the instrument or
a block printed (map §7 item 82).

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

In this order, once §3.6 and §3.7 have ended:

1. **B-TMUX**, one paste — the Boss's tmux server read gone, or ended, and its socket removed (map §7 item 189) — then
   **the Kalshi host**, one line, the Executor's attempt first for each:

```
cd /root/tz82-work && { date -u; if tmux -L btc-l1 has-session 2>/dev/null; then echo "a server stands"; tmux -L btc-l1 kill-server; echo "kill-server exit=$?"; else echo "no server"; fi; rm -f /tmp/tmux-0/btc-l1; test -e /tmp/tmux-0/btc-l1; echo "socket exit=$?"; } >> logs/9-tmux.log 2>&1; tail -n 1 logs/9-tmux.log
```

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'rm -rf /root/tz82-work; test -e /root/tz82-work; echo "kalshi tz82-work exit=$?"' >> /root/tz82-work/logs/9-kalshi.log 2>&1; cat /root/tz82-work/logs/9-kalshi.log
```

   `socket exit=1`; `kalshi tz82-work exit=1`. WX2's environment, code, record and credentials, and KM1's, GF1's, K2's, the
   reader's and the studio's, stay.
2. **The report's draft**, `CryptoReports/TZ-82-wx2-unit-report.md` in the primary checkout, uncommitted, naming by SHA-256
   every file it cites.
3. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz82-work/scratchpad.path) && mkdir -p "${S:?}" && cd /root/tz82-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz82-wx2-unit.py reclaim /root/tz82-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the reports name by hash and every file under `logs/` copied into
   `/root/btc-forensics/` as `tz82-work--<path with / as -->` by exclusive create, its hash checked; the worktree asserted
   to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map §7 item 119): it is quoted
   whole in the report.
4. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz82-work/scratchpad.path) && cd /root && { git -C /root/btc-5m-twap worktree remove /root/tz82-work/wt && rm -rf /root/tz82-work && test -e /root/tz82-work; echo "tz82-work exit=$?"; git -C /root/btc-5m-twap worktree list; } > "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz82-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's
   two.
5. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-23 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-82-wx2-unit.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the files of map §0's `110` rows, read by `fingerprint`, one of them, `research/tz81a-wx1-past.py`, looked for by §0.0; the ten committed files §0.1 copies; the three new ones, on the branch; `docs/l1-sign.html`, opened by the Boss from GitHub Pages; `CryptoReports/TZ-82-wx2-unit-report.md`, new on `main`. **Entry points:** §0.0's read and §0.1's script; the instrument's `fingerprint`, `number`, `scratch`, `reclaim`, `studio` and `selftest`; WX2's `host`, `wheels`, `requirements`, `env`, `key`, `owner`, `ready`, `prove`, `clear-stop`, `status`, `unit`, `live`, `selftest` and, by systemd, `serve`; its `revoke`, named for a later day and run by no block; K2's `logins`; Appendices D, E and F; the shell blocks. **Outputs:** the `30` logs, three of them on the Kalshi host, and §9's two in the scratchpad; the stage, the worktree and the forensic copies; the branch, its pull request and the report; on the Kalshi host §2's list. **Intersections by path:** items 2 and 3 of §2 — §0.6's `sha256sum`, `test -e` and `logins`, named; KM1's and GF1's states by `systemctl show`, named; item 4 — `wx2-bot.service` and the transient units, named; item 7 — the report alone on `main`, named; the tmux socket `btc-l1`, TZ-51's name for the Boss's terminal, no unit's — named. **By content class:** the wallet's cash is printed by `ready` and `prove`, as L1's was; its address, the key's, his signature and a transaction's hash by none, an order's id cut to eight characters (`mask`): item 8, which G-PRINT reads over `logs/`; the L1 positions that may stand in the wallet — read by none but by their token, which WX2 asks of its own alone (`confirm`) |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over each appendix as §0.1's own script extracts it from the assembled file; §1.4's critical t — WX1's own `LOOKS`, `mpmath` 1.4.1 at 50 digits, whose tails times `1,600` read `1` to twelve digits; its powers — a simulation of its own; §0.4's floors — `⌈150,000,000 × 1.199⌉ = 179,850,000`, `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, `2,000,000,000 + 2,361,691,000 + 1,300,000,000 = 5,661,691,000`, `2,147,483,648 + 100,000,000 = 2,247,483,648`. **Quoted from committed artifacts:** the revision, `110`, `107`, `2`, `1`, the six anchors and the copied files' hashes — map §0; `31612203008` and `e3975b5d…` — map §6; `88`, `+0.0725`, `4.795`, `2.880`, `16` and `+0.1084` — TZ-81a's report; `367,472,640` and `7,340,072,960` — TZ-79's report; `47.74` — TZ-73's; the three key fingerprints — `engine/k2-bot.py` and TZ-79 §0.6; `67 of 67` — TZ-56a's instrument. **`205` of `1,366`, and `12` to `18%`** — the Architect's replay of the read days and of the Release `tz-81a-wx1-past-inputs`. **The appendices' own:** `94`, `4`, `8 of 8`, `5 of 5`, `4 of 4`, the six gates, `nine files`, `35` wheels and `34` distributions, `14,427,952` bytes and the exits — their counts and format strings, read off their runs on their final bytes. **No expectation depends on a quantity this TZ measures:** the gates are verdicts over the run's own reads, G-FEE an inequality that holds at every fill, and no result of WX2's is expected |
| **C3** | shape of every diff | `engine/wx2-bot.py`, `deploy/systemd/wx2-bot.service`, `research/tz82-wx2-unit.py` and the report — new, each absent at `08dfe11` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | Each at its population's upper bound (§6): the self-tests their own fixed populations; `fingerprint` the `107` files of its rows and the map; `number` and `scratch` one `git` or `stat` call each; `ready` the listing's pages; the prove the open events' books, `60` reads of its purchase two seconds apart and the Boss's `1,800` s; G-UNIT's start line `36` reads `10` s apart; the three reading loops' bounds, `4,500`, `6,900` and `5,100` s, each above the sum of what it waits for; `live` the unit's journal since its start. **Peak memory** — the self-test's `143,806,464` bytes, on its fixed world; the unit's `105,713,664` over half an hour of live books: both under `150,000,000`, §0.4's bound. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file: `110` rows; `22` blocks in §0 to §9; `30` logs; §0.1's seventeen files — six appendices, the unit file's second copy and ten committed files; §0.6's fourteen — nine in `engine/`, two scripts, the instrument, TZ-79's and TZ-72's; §0.3's seven conditions; §1.2's six rows; §1.4's four looks; §1.5's five stops — the four grounds of `raise Stop(` in Appendix A outside its self-test, and «Стоп» — and eight holds, `HELD`'s keys; §1.6's thirteen rows, §4's six, §7's thirteen; G-READY's eight reads, the prove's six gates, G-LIVE's five; `94` checks and `49` defects. **The six appendices' lines, bytes and hashes** stand in §0.1's table and its script, and the first two's in Appendices D and F: this file was searched for them |
| **C6** | every population | The peaks — each mode's own process; `MemAvailable` and free space — the host named beside them; the settled loss — every purchase of WX2's own, the prove's among them; the ceiling — the wallet's whole cash; the reading — the rule's purchases alone, by the date of their event; G-EYES — the events standing in their window as the drill ends; `quotes` — every open event it can trade with half an hour or more to go; G-LIVE — the unit's journal and record from the start's second; §5's sides — those the rule buys over the unit's own record of the read December dates; its live reads — the events dated 2026-12-22 alone; G-LOGINS — the journal's acceptances since the boot and `wtmp`'s sessions; G-PRINT — every file of `logs/`; the double's — its own hosts |
| **C7** | every signature and every behaviour | **Read at `08dfe11`:** `research/wx1-paper.py` — `def settled(doc)` (363); `def ladder(book)` (378); `def attempt(self, what, every, fn, *args)` (501) — a failure waited out, `min(60, 5 * 2 ** min(n - 1, 4))`; `def side(self, e, key, t, reading, odds, asks)` (778) — `good = [(p, z) for p, z in asks if odds - p >= self.edge]`, `if sum(z for _p, z in good) >= LEAST * ONE:`, and at once where `if self.wait == 0:`; `def reading_of(days)` (886) — `"EARN" if up >= crit else "NO EARN" if down <= -crit`. `engine/l1-bot.py` — `async def geo_read(net)` (836); `def client()` (1081); `async def closed_only(self)` (1253); `async def round_trip(unit, m)` (2198) — `rt["pass"] = all(checks.values())` over its six checks. `research/tz53-l1-account.py` — `async def registered(k, env, key_hex, wallet, session, want, …)` (1827); `async def authorize_kept(k, env, key_hex, acct)` (1852); `async def owner_flow(k, op, env, tty, key_hex, relayer_key, owner, …)` (1893) — `deadline = str(int(now()) + DEADLINE_S)`. `engine/km1-bot.py` — `def policy(mode, event, args, paths=None)` (302); `def slot_of(now)` (740); `def asleep(t)` (759). `engine/k2-bot.py` — `def floors(read=mem_available, …, mem_floor=MEM_FLOOR, disk_floor=DISK_FLOOR)` (448), which waits `60` s and reads five times before it BLOCKs; `def chat_commands(updates, chat)` (617); `def write_stop(paths, rec)` (976) — `except FileExistsError: return False`; `def proved(paths, code_sha)` (993); `def kh_checks(…)` (1658); `def logins_reading(…)` (1736); `def mode_logins(kh=None, passwd="/etc/passwd")` (1776). `research/tz79-gf1-unit.py` — `def host_lines(root="", runner=run)` (92), `def main(argv)` (182). `research/tz56-k0-favourite.py` — `mode_fingerprint` (1286), `mode_number` (1324), `def mode_scratch(own)` (1383) — `parent = os.path.dirname(own)`: §3.5's argument; `def mode_reclaim(trees)` (1779). **Appendix A, by line:** `def decide(` (379) — `W.Rule("live", size=Fr(left, ONE), wait=0)`; `def order_of(` (387) — `usd = min(max(-int(-cost * ONE // CENT) * CENT, DOLLAR), most)`; `def books(self)` (482); `async def buy(` (548); `def left_of(self, key)` (670); `def units(self)` (689); `def look(self)` (708); `def buy(` (734) — `self.note(coid, …, status="sent")` before `self.v.buy(`; `def answer(self, coid, r)` (755) — `raise Stop("FAULT"`; `def confirm(self, now)` (795); `def ledger_cycle(self)` (840) — `if lost >= LOSS_LIMIT * ONE:`; `def slow(self)` (875) — `if geo == "BLOCKED":`; `def check(self)` (907); `def holds(self, h, now)` (934); `def owner_signs(` (1279); `def ready_flow(u, paths)` (1474); `def prove_flow(` (1575); `def live_checks(` (1691); `def mode_serve(` (1722) — exit `3` where a stop record stands, `BLOCKED: no prove of this code read PASS` |
| **C8** | every cross-reference | Every map item the header names, and items 141, 184, 219, 225, 234, 238, 249 and 251, read in full, their disposition column included, on revision `2026-12-22-c`, and items 280 to 282 as this TZ's revision carries them; every §6 row by its name; §0, §3's rows and trees, §9's O4, O7, O9, O14 and O18; contract §1, §5, §8 to §10; CANON hard rules 2, 5, 10 and 13 to 17, the mission, OWNER, §1.1 and §1.10, PART II's WX track, PART IV and PART VI. **Duties discharged before this TZ (CANON PART VI's fifth rule):** CANON PART II, what WX2's TZ owes before its first order — the session key made on the host and signed for by the Boss: §3.2 and §3.3; the maximum allowance: `R5`; a V2 negative-risk order's round trip on NEX: G-TRIP; the size met at its limit recorded: `there`, §1.2; item 276 (2) — its terms: §1; items 181 and 184 — IPv4 alone and the geoblock at every start and half-hour: `slow`; item 189 — the Boss's terminal in the self-test, a real pseudo-terminal: §5; items 191 and 225 — a step that rests on a venue behaviour not measured since NEX reads FAIL at its own gate: G-PROVE; items 212 and 220 — G-LOGINS: §0.6; item 219 — every mode under its own policy in the self-test: §5; item 221 — the ask printed before it is sent, the two worktrees named: §3.4 and §9; item 233's condition that no Polymarket unit stand on this host — replaced by the Boss's decision, item 250 (2) and (5); its memory: §0.4; items 238 and 264 — the venue's lag a wait or a hold, every stop named final: §1.5; item 258 — the whole balance the ceiling, a fill its order did not ask a stop: §1.3 and §1.5; O14 — the memory and `/` on the host read by this TZ. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendices A and C, §0.0's read and §0.1's script — no finding; `shellcheck` 0.12.0 over Appendices D, E and F — its note on `A && B \|\| C`, meant so, and nothing else; `bash -n` over all `22` blocks. **Every mode run** — by the self-test under that mode's own policy, and on the double — **and every block of §0 to §9 verbatim from this file** (§5), but the revocation's line, its mode run by the self-test. **Found and repaired in writing it:** an order in dollars that would have bought past ten shares where a dearer ask stood behind a cheap one; a loop without its second's rest while a hold stood over an unread book; odds kept past a gap in the reports; the venue's own view of the cash left behind the chain after a refusal; a signature a second too late ending the Boss's step; the prove's purchase looked for in the events of the hour alone, where late in a day no side can be bought; requests of the reports that kept the books waiting for up to seventeen seconds, now four; **`ready` refused by its own policy the record it keeps — found by the double, no mode but the self-test's having been run under its own policy: item 219's defect again, and now each is**; the Relayer API key kept on the host after his signature, and a revocation that could not go on without it — removed at once now, and typed again |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that both hosts stand as map §6 names them — §0.3 and §0.6; **(2)** whether PyPI's files answer the Kalshi host
over IPv4, and the client installs there — B-ENV; **(3)** what the wallet holds, its allowance, and the account's mode —
G-READY's `R2` to `R6`; **(4)** the relayer's and the venue's own answers to a signature and to a signed order since NEX —
G-AUTH and G-PROVE; **(5)** its second's reads beside KM1, GF1 and the studio on one processor — G-LIVE's `L4`; **(6)** whether
the session's classifier lets the Executor run B-ENV and B-DEPLOY — §3's pastes.

---

## Appendix A — `engine/wx2-bot.py`, WX2's unit, byte for byte

```python file=engine/wx2-bot.py
#!/usr/bin/env python3
"""WX2's unit - Polymarket's lowest-temperature markets bought live, ten shares a purchase, by the odds the stations'
own reports give, and held to settlement, from the bot's Deposit Wallet, on the Kalshi host in Stockholm (CANON PART II,
the WX track; TZ-82).

The rule is WX0's and WX1's, and WX1's own code decides every purchase: from 16:00 to 24:00 of a station's local day a
side whose best ask is five cents or more, and of which five shares or more stand ten cents or more under the odds of
the last report read, is bought once - ten shares, best asks first - at the read that shows it. This file reads the
books once a second, sends what the rule answers as one fill-and-kill order in dollars, and keeps the money.

    serve          the unit, as systemd runs it: the reports, the odds and the listing by WX1's unit; the books of the
                   events in their window; an order where the rule buys; every LEDGER_S its positions on chain, its
                   markets' answers, the wallet's cash, its loss limit and its reading by days; its reports and the one
                   command that acts, «Стоп», in the Boss's pinned chat. A state that ends by itself holds it: no
                   order until it ends. It stops - a stop record that holds across restarts and boots, exit 3 - on
                   «Стоп», on its settled loss at LOSS_LIMIT, on its reading NO EARN, on a geoblock read of blocked
                   and on a fill that is not what its order asked. What it bought is held to settlement.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    env            G-ENV: the venue's client installed at its pins, every file at its RECORD's hash; exit 4 on FAIL
    key            G-KEY: the session key made once on this host, never printed
    owner          the Boss, at his terminal: the bot's token, the owner's Relayer API key and address, his chat
                   pinned, and his one signature in MetaMask that authorizes the key; exit 4 on FAIL. The relayer key
                   is removed once that signature is confirmed
    revoke         the Boss, at his terminal: his Relayer API key and its address, and the same signature, revoking
                   the key - the last stop of every order path
    ready          G-READY: the host's address, the account, the markets and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts: a post-only order's round trip on a
                   negative-risk market of Protocol V2; an order that meets nothing left nowhere; one real purchase of
                   about a dollar, its shares and its fee read on chain; the Boss's «Стоп». Its record is
                   prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way the
                   unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it
    live SINCE     G-LIVE: the unit since that epoch second, from its own records; exit 4 on FAIL
    selftest       this file's checks: literals, temporary trees, WX1's own world of London and New York and a
                   loopback stand-in of the venue behind the venue's own client, each flow under its mode's policy

The session key signs the CLOB's orders for the wallet and cannot withdraw; the owner's key is in the Boss's MetaMask
and never on this host. A purchase is known by the shares on chain, never by the answer alone. Nothing of the model,
the rule, the venue's client, its order path, Telegram or the owner's signature is written again: each is taken by name
from its frozen file beside this one, by its SHA-256, and nothing else of any of them runs (load_frozen). IPv4 alone.
No mode prints a key, a token, an address, a transaction's hash or the chat's id, or more of an order's id than its
first eight characters; what the Boss checks before he signs goes to his terminal alone.

Written for CryptoTZ/TZ-82-wx2-unit.md. The TZ is the specification.
"""

import ast
import asyncio
import base64
import bisect
import builtins
import calendar
import collections
import datetime
import decimal
import getpass
import gzip
import hashlib
import http.client
import json
import lzma
import math
import os
import re
import signal
import socket
import ssl
import struct
import subprocess
import sys
import time
import traceback
import types
from decimal import Decimal as D
from fractions import Fraction as Fr
from zoneinfo import ZoneInfo

if not __debug__:
    sys.stderr.write("wx2-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- where it lives --------------------------------------------------------------------------------------------------

ETC = "/etc/wx2-bot"                     # the session key, the bot's token, its pinned chat; a relayer key while it signs
VAR = "/var/lib/wx2-bot"                 # the account, the unit's state, orders, journal, reports, prove records, stop
ENV = "/root/wx2-env"                    # the venue's client at its pins
KALSHI_ETC = "/etc/kalshi-bot"           # present on the Kalshi host alone: its identity, never opened
UNIT = "wx2-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/adv3-bot", "/etc/adv3-bot", "/var/lib/liq-guard", "/etc/liq-guard",
             "/var/lib/wx1-paper", KALSHI_ETC, "/var/lib/k2-bot", "/root/k2-bot-svc", "/var/lib/km1-bot",
             "/root/km1-bot-svc", "/var/lib/gf1-bot", "/root/gf1-bot-svc", "/var/lib/kalshi-attest",
             "/root/kalshi-attest-svc", "/root/.ssh")
FROZEN = {"wx1": ("wx1-paper.py", "1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578"),
          "l1": ("l1-bot.py", "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214"),
          "acc": ("tz53-l1-account.py", "e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
          "km1": ("km1-bot.py", "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2"),
          "tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07")}
WX1_NAMES = ["ALTIMETER", "CAP", "CLOUD", "DELTA", "EDGE", "FORECAST_S", "H0", "HISTORY_H", "HOSTS", "KEEP_P",
             "LEAST", "LEVELS", "LIST_S", "LOOKS", "MODEL", "MONTHS", "Model", "NAN", "NEXT_S", "OKTAS", "ONE", "P_MIN",
             "QNH", "RANGE", "Refused", "Rule", "SETTLE_S", "SLUG", "SOURCE", "STALE_S", "STATIONS", "Station", "Store",
             "TAF_S", "TICK_S", "T_BODY", "T_GROUP", "Unit", "WIND", "Web", "World", "at_most", "bounds", "degree",
             "event_of", "file_sha", "ladder", "micro", "odds_of", "parse", "range_of", "read_record", "reading_of",
             "settled", "sun", "t_of", "undercut", "utc", "whole"]
L1_NAMES = ["CHAIN_ID", "CLOB_HOST", "CTF", "Chain", "D", "EXCHANGES", "GAMMA_HOST", "GEO_HOST", "GEO_PATH", "MAX_READ",
            "Net", "ORIGINS", "POSITIONS", "PUSD", "RELAYER_HOST", "RPC_HOST", "SDK_DIST", "SEL", "TG_HOST", "TIMEOUT_S",
            "UNITS", "V2_RESERVED", "Venue", "WS_HOST", "_GAI", "_word", "client", "file_state", "gai4", "geo_read",
            "geo_reading", "json_of", "load_session_key", "price_text", "private_file_ok", "prove_order", "read_text",
            "round_trip", "said", "scrub", "seen_reading", "size_text", "wait_seen"]
ACC_NAMES = ["ADDRESS", "ALLOWANCE_OF", "APPROVE_SEL", "CHAIN_ID", "CLOB_HOST", "DEADLINE_S", "EXCHANGES", "GAMMA_HOST",
             "LIFETIME_S", "LINKS", "PAGES_HOST", "PAGE_PATH", "PAGE_URL", "PIP_WHEEL", "PUSD", "READY_GAP_S",
             "READY_TRIES", "RELAYER_HOST", "RELAYER_KEY_RE", "RPC_HOST", "SCOPES", "SDK_DIST", "SELECTORS",
             "SIGNATURE_TRIES", "TOKEN_RE", "Tty", "V2_RESERVED", "WHEEL_SET", "ZERO_ADDRESS", "ask_signature", "ask_until",
             "authorize_kept", "client", "first_items", "installed_reading", "owner_flow", "private_starts",
             "record_claims", "record_reading", "registered", "relayer_key_ok", "resolve_wallet", "said", "sign_link",
             "token_ok", "utc", "valid_address", "wheel_name"]
KM1_NAMES = ["IPV4", "WRITE_FLAGS", "CHANGE_EVENTS", "HOOKED", "_under", "_path", "_writing", "policy", "tg_command",
             "KEYBOARD", "DIGEST_HOURS", "BATUMI_S", "NIGHT_H", "EVENING_H", "slot_of", "asleep", "clock_text", "Stop",
             "Wait", "Term"]
K2_NAMES = ["CAPTURE_MARK", "Conn4", "HOST_KEY_DIR", "Journal", "KALSHI_HOST_KEY", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "Link",
            "PRIMARY", "Tg", "TgError", "append_order", "chat_commands", "day_text", "disk_available", "ensure_dir",
            "file_state", "first_label", "floors", "fx", "host_keys", "kh_checks", "load_json", "mem_available", "meminfo",
            "peak_line", "print_checks", "private_file_ok", "prove_paths", "proved", "read_chat", "read_text", "read_token",
            "resolve4", "stop_record", "usd", "usd_signed", "utc", "write_atomic", "write_private", "write_stop"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR):
        self.etc, self.var = etc, var
        self.key, self.relayer = etc + "/session-key", etc + "/relayer-key"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.account, self.state, self.orders = var + "/account.json", var + "/state.json", var + "/orders.jsonl"
        self.stop, self.stops, self.journal = var + "/stop.json", var + "/stops", var + "/journal"
        self.eyes = var + "/eyes"        # WX1's own record: the reports, the odds, the books of the window


P = Paths()

# ---- the terms: TZ-82 section 1; the rule's own are WX1's file's -----------------------------------------------------

UA = "btc-5m-twap-wx2 (github.com/seahomebatumi-ai/btc-5m-twap)"
SDK_VERSION = "0.24.0"
SDK_WHEEL = ("polymarket_client-0.24.0-py3-none-any.whl", 433554,
             "b0cccf68c91b278f14c1b915e478a8691af8883bd094c3fbef918bcacd64df0d",
             "/packages/7f/9a/f672e72a302be618f705732d91c3ffdc28236ea61c6a4c91e7cce1fcac64/polymarket_client-0.24.0-py3-none-"
             "any.whl")
AUTO_REDEEMER = "0xa1200000d0002264C9a1698e001292D00E1b00af"      # the venue's own, which pays a won position by itself
BALANCE_OF = "00fdd58e"                  # balanceOf(address,uint256) of the V2 positions' contract
DOLLAR = 1000000                         # a marketable buy of less is refused by the venue
CENT = 10000                             # an order's dollars are whole cents
RATE_MAX = Fr(1, 100)                    # the taker's fee the rule was measured under: a market above it is not traded
LOSS_LIMIT = Fr(20)                      # pUSD: the settled loss that stops it
READY_CASH = Fr(20)                      # pUSD on the wallet at a first start, at least
KEY_DAYS_MIN = 30                        # the key's authorization at a start; under KEY_WARN days the Boss is reminded
KEY_WARN = 14
EVENTS_MIN = 10                          # events it can trade in the listing at a first start, at least
UNIT_BUYS = 5                            # purchases a unit of its reading holds at least

BOOK_S = 1.0                             # the books of the events in their window, one read a second
NEAR = 50000                             # its record keeps a side's asks while the best stands this far under its odds
EYES_S = 5.0                             # the reports and the listing, WX1's own pace; of the reports a read of the
CENTRE_S, GATEWAY_S = 10, 15             # weather centre each 10 s, and of a station's own file, where one is due, 15
LEDGER_S, TG_POLL_S, SLOW_S = 60, 5, 1800
BLIND_S = 300                            # no reading of the weather centre this long: nothing is bought
MISS_WAIT_S = (0, 2, 5, 15, 60)          # a side whose order met nothing, before the next one
MARKET_REFUSED_S = 900                   # a market that refused an order, before the next one there
REFUSED_N, REFUSED_S = 3, 900            # orders refused in this many markets running hold it this long
READ_MAX_S = 600                         # the books in a window, or the account, unread this long: a hold
LOST_S = 600                             # an order whose answer was lost and whose shares are not on chain by then met nothing
LAG_MAX_S = 3600                         # a purchase whose shares are not on chain this long holds it
CLOCK_SKEW_S = 5
DUST = 1000                              # millionths of a share the chain may differ by
UNPAID_S = 86400                         # a won position not paid this long: the Boss is reminded, with a sound
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
READS, READ_GAP_S = 60, 2.0              # the prove's reads of a purchase's shares and money on chain
ROOM_OVER = 500000000                    # bytes over DISK_FLOOR that end a hold for the room
DISK_FLOOR = 2147483648 + 100000000      # KM1's and GF1's: journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 150000000                   # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = math.ceil(PEAK_BOUND * 1.199)     # 179,850,000: the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60
TRADES_DONE, TRADES_OPEN = 12, 12        # «Сделки»: the last settled and the last bought it names
DONE = ("sent", "lost")                  # an order of no known end: its side is taken, its money counted at its most

CITY = {"CYYZ": "Торонто", "EDDM": "Мюнхен", "EFHK": "Хельсинки", "EGLC": "Лондон", "EHAM": "Амстердам", "EPWA": "Варшава",
        "FACT": "Кейптаун", "KATL": "Атланта", "KAUS": "Остин", "KBKF": "Денвер", "KDAL": "Даллас", "KDEN": "Денвер",
        "KHOU": "Хьюстон", "KLAX": "Лос-Анджелес", "KLGA": "Нью-Йорк", "KMIA": "Майами", "KORD": "Чикаго",
        "KSEA": "Сиэтл", "KSFO": "Сан-Франциско", "LEMD": "Мадрид", "LFPB": "Париж", "LIMC": "Милан", "LLBG": "Тель-Авив",
        "LTAC": "Анкара", "LTFM": "Стамбул", "MMMX": "Мехико", "MPMG": "Панама", "NZWN": "Веллингтон", "OEJN": "Джидда",
        "OPKC": "Карачи", "RCSS": "Тайбэй", "RJTT": "Токио", "RKPK": "Пусан", "RKSI": "Сеул", "RPLL": "Манила",
        "SAEZ": "Буэнос-Айрес", "SBGR": "Сан-Паулу", "UUWW": "Москва", "VILK": "Лакхнау", "WMKK": "Куала-Лумпур",
        "WSSS": "Сингапур", "ZBAA": "Пекин", "ZGGG": "Гуанчжоу", "ZGSZ": "Шэньчжэнь", "ZHHH": "Ухань", "ZSPD": "Шанхай",
        "ZSQD": "Циндао", "ZUCK": "Чунцин", "ZUUU": "Чэнду"}
HELD = {"AUTH": "Polymarket не принимает ключ бота", "VENUE": "Polymarket на обслуживании и не принимает заявки",
        "REFUSED": "Polymarket отказывает в заявках", "READ": "Polymarket или сеть Polygon не отвечает",
        "CLOCK": "часы сервера расходятся с часами Polymarket", "DISK": "на диске сервера бота мало места",
        "CLOSED": "Polymarket разрешает счёту только закрывать позиции",
        "UNCONFIRMED": "купленные акции час не видны в сети Polygon"}
ENDS = {"Стоп": "кнопка «Стоп»", "LOSS": "предел убытка — рассчитанные сделки потеряли 20 $",
        "NO EARN": "проверка по дням — правило не зарабатывает",
        "GEO": "Polymarket считает адрес сервера запрещённым",
        "FAULT": "Polymarket исполнил заявку не так, как просил бот — Архитектор разберёт",
        "drill": "проверка кнопки «Стоп» пройдена, бота запустят снова на хосте",
        "prove": "проверка на хосте не пройдена — Архитектор разберёт"}

# ---- the audit hook: TZ-82 section 2, by KM1's own pure policy over this unit's hosts, paths and modes ---------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
VENUE_HOSTS = ("polymarket.com", "clob.polymarket.com", "gamma-api.polymarket.com", "relayer-v2.polymarket.com",
               "polygon.drpc.org", "aviationweather.gov", "tgftp.nws.noaa.gov", "api.telegram.org")
NET = {"serve": VENUE_HOSTS, "ready": VENUE_HOSTS, "prove": VENUE_HOSTS, "clear-stop": ("api.telegram.org",),
       "owner": ("relayer-v2.polymarket.com", "clob.polymarket.com", "api.telegram.org"),
       "revoke": ("relayer-v2.polymarket.com", "clob.polymarket.com"), "selftest": ("127.0.0.1",)}
EXECS = {m: ("file",) for m in ("serve", "ready", "prove", "owner", "revoke", "env", "key", "selftest")}
#                                          pycryptodome's import runs platform.architecture(), which runs `file`
EXECS.update({"unit": ("systemctl",), "live": ("systemctl",)})
SIGNING = ("serve", "ready", "prove", "owner", "revoke", "key")
WRITERS = ("serve", "ready", "prove", "clear-stop", "owner", "revoke")


class GuardError(RuntimeError):
    pass


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def others(p):
    """Whether a path is another unit's - its record, its code or its credentials. Pure."""
    return any(p == r or p.startswith(r + "/") for r in PROTECTED)


def write_ok(mode, p, paths):
    """Whether a mode may write a path: the unit's own record in its writing modes; its credentials where they are
    made or typed; in the self-test its own trees. Pure."""
    if mode == "selftest":
        return "/wx2-selftest-" in p
    return mode in WRITERS and (p == paths.var or p.startswith(paths.var + "/")) or \
        mode in ("key", "owner", "revoke") and (p == paths.etc or p.startswith(paths.etc + "/")) or \
        mode in ("owner", "revoke") and p == "/dev/tty"


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()

# ---- the frozen files, each by its SHA-256, nothing of any of them run but the names taken ---------------------------


def _bound(tree):
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            names.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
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
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        return [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
    return []


def load_frozen(key, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at its SHA-256; every name they read is one of them, a builtin or `env`'s, and a name of `env`
    stands in place of the file's own in a statement that gives several. Nothing else of the file runs."""
    path, sha = os.path.join(HERE, FROZEN[key][0]), FROZEN[key][1]
    with open(path, "rb") as fh:
        data = fh.read()
    assert hashlib.sha256(data).hexdigest() == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    keep = [n for n in ast.parse(data, filename=path).body if set(_targets(n)) & set(names)]
    found = {t for n in keep for t in _targets(n)} - set(env)
    assert found == set(names), "BLOCKED: %s gives %s" % (path, sorted(set(names) ^ found))
    mod = ast.Module(body=keep, type_ignores=[])
    used = {n.id for n in ast.walk(mod) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    free = used - _bound(mod) - set(dir(builtins)) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    for n in keep:
        exec(compile(ast.Module(body=[n], type_ignores=[]), path, "exec"), ns)
        ns.update({t: env[t] for t in _targets(n) if t in env})
    return types.SimpleNamespace(**{n: ns[n] for n in names}, _ns=ns)


def load_rules():
    """WX1's model, rule and unit; L1's order path and client; TZ-53's flow of the owner's signature; KM1's and K2's
    control: each run with this unit's own agent, floors, counters, paths and pinned client."""
    std = {"asyncio": asyncio, "base64": base64, "bisect": bisect, "calendar": calendar, "collections": collections,
           "datetime": datetime, "decimal": decimal, "getpass": getpass, "gzip": gzip, "hashlib": hashlib, "http": http,
           "json": json, "lzma": lzma, "math": math, "os": os, "re": re, "socket": socket, "ssl": ssl, "struct": struct,
           "sys": sys, "time": time, "types": types, "D": D, "Fr": Fr, "UA": UA, "out": out, "RESOLVED": RESOLVED,
           "COUNTS": COUNTS, "GuardError": GuardError}
    w = load_frozen("wx1", WX1_NAMES, dict(
        std, datetime=datetime.datetime, date=datetime.date, timedelta=datetime.timedelta, Fraction=Fr, ZoneInfo=ZoneInfo,
        __file__=os.path.join(HERE, FROZEN["wx1"][0]), DISK_FLOOR=0, BOOK_H0=16, AWC_S=CENTRE_S, TG_S=GATEWAY_S,
        WAIT_S={"clob": 3, "tg": 2, "awc": 4, "gamma": 5}))
    lx = load_frozen("l1", L1_NAMES, dict({k: v for k, v in std.items() if k != "D"}, SDK_VERSION=SDK_VERSION, P=P))
    a = load_frozen("acc", ACC_NAMES, dict(
        std, SDK_VERSION=SDK_VERSION, gai4=lx.gai4, SESSION_KEY_FILE=P.key, RELAYER_FILE=P.relayer, ACCOUNT_FILE=P.account,
        json_of=lx.json_of))
    k = load_frozen("tz58", ["os_release", "key_fingerprints", "mask"], std)
    m = load_frozen("km1", KM1_NAMES, dict(std, P=P, EXECS=EXECS, NET=NET, SIGNING=SIGNING, _k2s=others, _write_ok=write_ok))
    r = load_frozen("k2", K2_NAMES, dict(
        std, P=P, TG_HOST=lx.TG_HOST, TIMEOUT_S=15, ETC=KALSHI_ETC, MEM_FLOOR=MEM_FLOOR, DISK_FLOOR=DISK_FLOOR,
        MEM_READS=MEM_READS, MEM_WAIT_S=MEM_WAIT_S, REFUSED=REFUSED, frozen=lambda: (k, None), KEYBOARD=m.KEYBOARD,
        tg_command=m.tg_command))
    return w, lx, a, k, m, r


W, L, A, K, M, R = load_rules()
socket.getaddrinfo = L.gai4              # every lookup of this process in AF_INET, by L1's own
Stop, Wait, Term = M.Stop, M.Wait, M.Term
ONE = W.ONE                              # odds, prices, shares and dollars are integers, in millionths
HOOK_PATHS = [P]


def _audit(event, args):
    if event not in M.HOOKED or MODE[0] is None:
        return
    if event == "open" and args and args[0] == "/dev/tty" and MODE[0] in ("owner", "revoke", "selftest"):
        return
    why = M.policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)


def code_sha():
    return W.file_sha(os.path.abspath(__file__))

# ---- the markets, the order's dollars and the purchase - pure --------------------------------------------------------


def is_v2(tok):
    """Whether a token is a Protocol V2 position's id: its reserved bits all zero (L1's V2_RESERVED). Pure."""
    return tok.isdigit() and int(tok) & L.V2_RESERVED == 0


def tradable(e):
    """Whether an event is of the kind the prove proves - Protocol V2's - at the taker's fee the rule was measured
    under, or a lower one. Pure."""
    return Fr(e["rate"]) <= RATE_MAX and all(is_v2(t) for m in e["m"] for t in m[2:4])


def dec(v):
    """Millionths as the client's decimal text. Pure."""
    return format(D(v) / ONE, "f")


def decide(e, key, t, ob, odds, asks, left):
    """What WX1's own rule buys of one side at one read, at once: its purchase - the limit, the asks taken, their cost
    and what stood - or None. `left` is what the side may still take, in millionths of a share. Pure."""
    rule = W.Rule("live", size=Fr(left, ONE), wait=0)
    rule.side(e, key, t, ob, odds, [(W.micro(p), W.micro(z)) for p, z in asks])
    return rule.bought.get(key)


def order_of(cost, limit, best, cash, rate, tick):
    """An order's dollars, whole cents, and its price, both in millionths: the shares' cost at the asks read, a dollar
    at least, the venue's least, and no more than the wallet holds with the fee on top; the rule's limit, or, where
    five shares at it - the venue's other least - would cost more than those dollars, the highest price at which they
    do not. None where the wallet does not hold that much. Pure."""
    most = int(Fr(cash) / (1 + rate)) // CENT * CENT
    usd = min(max(-int(-cost * ONE // CENT) * CENT, DOLLAR), most)
    step = W.micro(tick)
    px = min(limit, usd // W.LEAST // step * step)
    return (usd, px) if usd >= DOLLAR and px >= best else None


def fee_of(o):
    """The taker's fee of a purchase, on its mean price: the most its fills can be charged. Pure."""
    m = Fr(o["cost"], o["fill"])
    return Fr(o["rate"]) * o["fill"] * m * (1 - m)


def paid_for(o):
    """What an order took from the wallet: its cost and fee, or, where its end is not known, its dollars and the most
    their fee can be. Pure."""
    return o["cost"] + fee_of(o) if o.get("fill") else o["usd"] * (1 + Fr(o["rate"]))


def back_of(o):
    """What a settled purchase pays back. Pure."""
    return o["fill"] * Fr(o["value"])


def replay(lines):
    """The unit's orders from its order lines, an order's later line replacing its fields. Pure."""
    orders = {}
    for ln in lines:
        if ln.strip():
            r = json.loads(ln)
            orders.setdefault(r["coid"], {}).update(r)
    return orders


ZONES = sorted({z[0] for z in W.STATIONS.values()})


def day_over(day, known={}):
    """The second a date is over at every station of the table. Pure."""
    if day not in known:
        known[day] = max(W.bounds(z, datetime.date.fromisoformat(day))[1] for z in ZONES)
    return known[day]


def name_of(o):
    """A purchase as the Boss reads it: the city, the day, the range it is about and the side bought. Pure."""
    unit = "°F" if o["f"] else "°C"
    lo, hi = (None if x is None else str(x).replace("-", "−") for x in (o["lo"], o["hi"]))
    what = "%s%s или ниже" % (hi, unit) if lo is None else "%s%s или выше" % (lo, unit) if hi is None else \
        "%s%s" % (lo, unit) if lo == hi else "%s…%s%s" % (lo, hi, unit)
    return "%s %s.%s, минимум %s — «%s»" % (CITY[o["s"]], o["day"][8:], o["day"][5:7], what, ("да", "нет")[o["o"]])


def usd(v, places=2):
    return R.usd(Fr(v) / ONE, places)


def signed(v):
    return R.usd_signed(Fr(v) / ONE)

# ---- the eyes: WX1's unit, its reports, its odds, its listing and its answers ----------------------------------------


class Eyes(W.Unit):
    """WX1's unit as this one's eyes, its record kept in its own form under the unit's: the reports, the odds, the listing
    and the markets' answers by its own code; the books of the events in their window alone and, of those, of the sides
    whose odds let the rule buy at its least price; a side's asks written down where they change while the best stands
    NEAR or more under its odds, and once as it no longer does."""

    def __init__(self, root, web, clock=time.time, sleep=time.sleep, model=None):
        super().__init__(root, web, clock, sleep, model)
        self.answers, self.read_t = {}, clock()

    def note(self, **doc):
        if "st" in doc:
            self.answers[doc["e"]] = doc["y"]
        super().note(**doc)

    def metars(self, names, hours):
        super().metars(names, hours)
        if not self.stations:
            self.odds.clear()             # more was missed than the reply holds: no odds until the histories are read

    def window(self, t):
        return [e for e in self.events.values() if e["a"] + W.H0 * 3600 <= t < e["b"]]

    def blind(self, t):
        """Whether the weather centre has not been read for BLIND_S: the market may know a report this unit does not."""
        return self.fresh is None or t - self.fresh > BLIND_S

    def books(self):
        """One read of the books: [(event, range, side, its odds, the report's second, its asks, tick, condition)]."""
        t, ask = self.clock(), {}
        for e in self.window(t):
            if e["id"] not in self.odds:
                self.price(e)
            q = self.odds.get(e["id"])
            if q is None or t - q[0] > W.STALE_S or not tradable(e):
                continue
            for i, m in enumerate(e["m"]):
                yes = W.odds_of(q[1], q[2], m[0], m[1])
                ask.update({m[2 + o]: (e, i, o, p, q[0]) for o, p in ((0, yes), (1, ONE - yes)) if p >= W.P_MIN + W.EDGE})
        ids, got, rows = list(ask), {}, []
        for k in range(0, len(ids), 400):
            for b in json.loads(self.web.ask("clob", "/books", json.dumps([{"token_id": x} for x in ids[k:k + 400]]))):
                if b.get("asset_id") in ask:
                    got[b["asset_id"]] = b
        now = round(self.clock(), 1)
        for x in ids:
            if x in got:
                e, i, o, p, ob = ask[x]
                asks = W.ladder(got[x])
                was, near = self.last.get((e["id"], i, o)), bool(asks) and p - W.micro(asks[0][0]) >= NEAR
                if (near or was and was[0]) and was != (near, asks):
                    self.note(b=now, e=e["id"], i=i, o=o, a=asks)
                    self.last[e["id"], i, o] = (near, asks)
                rows.append((e, i, o, p, ob, asks, str(got[x].get("tick_size")), str(got[x].get("market"))))
        self.read_t = now
        if ids:
            lost = {ask[x][0]["id"] for x in ids if x not in got}
            self.note(r=now, d=round(now - t, 1), n=len(got), k=sorted({ask[x][0]["id"] for x in ids} - lost))
        return rows

    def slow(self):
        """One answer of an event that is over, or one page of the listing, where either is due."""
        t = self.clock()
        for e in sorted(self.events.values(), key=lambda e: self.due.get("settle %d" % e["id"], 0)):
            if t > e["b"] + 600 and t >= self.due.get("settle %d" % e["id"], 0):
                self.attempt("settle %d" % e["id"], W.SETTLE_S, self.settle, e)
                return
        if t >= self.due.get("listing", 0) and self.attempt("listing", W.LIST_S, self.listing) is False:
            self.due["listing"] = t

    def turn(self):
        self.readings()
        self.slow()
        if self.attempt("prune", 3600, lambda: True):
            self.prune()

# ---- the wallet on chain and the venue's client ----------------------------------------------------------------------


class Chain(L.Chain):
    """L1's reads of the wallet on chain, and a position's shares and the redeemer's approval beside them."""

    async def position(self, tok):
        """The shares of a Protocol V2 position the wallet holds, in millionths; None where not read."""
        return await self.call(L.POSITIONS, "0x" + BALANCE_OF + L._word(self.wallet) + "%064x" % int(tok))


NOTHING = ("fak_not_filled", "unmatched", "canceled")


class Venue(L.Venue):
    """L1's session client, and one order more: the fill-and-kill buy."""

    async def buy(self, tok, cid, toks, tick, usd_, limit, perf=time.perf_counter_ns):
        """`usd_` dollars at most at `limit` or better, both in millionths, filled at once or not at all and never left
        resting. The market's tick is the one the book just read names, put where the client looks for it, so that
        nothing is asked between the read and the order. What came of it: filled, none, cash, venue, auth, refused, or
        unknown where the order may have been taken and no answer says so."""
        meta = self.c._ctx.order_metadata
        meta._conditions.set(tok, cid)
        meta._markets.set(cid, self.k.MarketInfo(fee_info=self.k.PlatformFeeInfo(rate=D(0), exponent=D(1)), neg_risk=True,
                                                 tick_size=D(tick).normalize(), token_ids=frozenset(toks)))
        t0 = perf()

        def what(kind, why=None, **more):
            return dict(more, kind=kind, why=why, ms=int((perf() - t0) // 1000000))
        try:
            signed_ = await self.c.create_market_order(asset_id=tok, side="BUY", amount=dec(usd_), max_price=dec(limit),
                                                       order_type="FAK")
        except (self.k.E.PolymarketError, ValueError, ArithmeticError) as exc:
            return what("refused", "not sent: %s: %s" % (type(exc).__name__, L.said(exc)))
        try:
            r = await self.c.post_order(signed_)
        except self.k.E.RateLimitError as exc:
            return what("venue", "429 %s" % L.said(exc))
        except self.k.E.RequestRejectedError as exc:
            words = "%d %s" % (exc.status, L.said(exc))
            if exc.restriction:
                return what("venue", words)
            if "no orders found to match" in str(exc):
                return what("none", words)
            if "not enough balance" in str(exc):
                return what("cash", words)
            return what("auth" if exc.status in (401, 403) else "refused" if exc.status < 500 else "unknown", words)
        except (self.k.E.PolymarketError, ValueError) as exc:
            return what("unknown", "%s: %s" % (type(exc).__name__, L.said(exc)))
        if r.ok:
            if r.status == "matched" and r.taking_amount > 0:
                return what("filled", oid=r.order_id, fill=int(r.taking_amount * ONE), cost=int(r.making_amount * ONE))
            return what("unknown", "accepted %s" % r.status, oid=r.order_id)
        kind = "none" if r.code in NOTHING else "cash" if r.code == "not_enough_balance" else \
            "venue" if r.code in ("post_only_mode", "market_not_ready") else "refused"
        return what(kind, "%s: %s" % (r.code, L.said(r.message)))

    async def refresh(self):
        """The venue's own view of the wallet's cash read again from chain, as its client asks for it; a venue without
        that path answers 404."""
        path, params = self.k.build_update_balance_allowance_request(
            asset_type="COLLATERAL", signature_type=self.k.signature_type_for(self.c._ctx.wallet_type))
        try:
            await self.c._ctx.secure_clob.get_bytes(path, params=params)
        except self.k.E.RequestRejectedError as exc:
            if exc.status != 404:
                raise
        return True

    async def bought_of(self, cid, after_s, oid):
        """What the wallet's own trades of a market since `after_s` say an order took, by its id: (shares that stand,
        shares whose trade failed), in millionths."""
        good = bad = 0
        async for t in self.c.list_account_trades(market=cid, after=str(int(after_s))).iter_items():
            if t.taker_order_id == oid:
                if t.status == "FAILED":
                    bad += int(t.size * ONE)
                else:
                    good += int(t.size * ONE)
        return good, bad


def client():
    """The venue's client by L1's own function at this file's pin, the terms of a market it caches and its read of the
    wallet's cash."""
    k = L.client()
    from polymarket._internal.actions.account import build_update_balance_allowance_request
    from polymarket._internal.actions.orders.market_data import MarketInfo, PlatformFeeInfo
    from polymarket._internal.wallet import signature_type_for
    k.MarketInfo, k.PlatformFeeInfo, k.signature_type_for = MarketInfo, PlatformFeeInfo, signature_type_for
    k.build_update_balance_allowance_request = build_update_balance_allowance_request
    return k

# ---- the unit --------------------------------------------------------------------------------------------------------


class Unit:
    """WX2 live: its orders in orders.jsonl, each carried to its end - sent, filled, its shares seen on chain, its market
    answered, its winnings paid - and nothing read again for one that ended."""

    def __init__(self, paths, eyes, venue, chain, net, tg, do, clock=time.time, sleep=time.sleep, dry=False):
        self.paths, self.eyes, self.v, self.chain, self.net, self.tg, self.do = paths, eyes, venue, chain, net, tg, do
        self.clock, self.sleep, self.dry = clock, sleep, dry
        self.j = R.Journal(paths, clock)
        self.st = R.load_json(paths.state) or {}
        self.orders = replay((R.read_text(paths.orders, "") or "").split("\n"))
        self.wait, self.miss, self.due = {}, collections.Counter(), collections.defaultdict(float)
        self.hour, self.strikes, self.refused = collections.Counter(), collections.Counter(), []
        self.cash, self.read_t, self.stop_reason, self.skew, self.closed = None, clock(), None, 0, False
        for o in self.orders.values():       # an event answered before its purchase was closed is asked again
            if o.get("fill") and "value" not in o and str(o["e"]) in self.st.get("held", {}):
                eyes.events.setdefault(o["e"], self.st["held"][str(o["e"])])

    # -- its records ---------------------------------------------------------------------------------------------------

    def save(self):
        R.write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def note(self, coid, **fields):
        rec = dict(fields, coid=coid)
        R.append_order(self.paths, rec)
        self.orders.setdefault(coid, {}).update(rec)

    def ask(self, what, coro):
        """A read of the venue or the chain: its answer, or None with the failure counted and journalled."""
        try:
            return self.do(coro)
        except (self.v.k.E.PolymarketError, ValueError, OSError) as exc:
            self.hour["unread:" + what] += 1
            self.j.write("unread", what=what, why="%s: %s" % (type(exc).__name__, L.said(exc)))
            if getattr(exc, "status", None) in (401, 403):
                self.strikes["auth"] += 1
            return None

    def bought(self, kind="rule"):
        """Its purchases, the rule's or the prove's, in the order they were made."""
        return [o for o in self.orders.values() if o.get("fill") and o.get("kind") == kind]

    def left_of(self, key):
        """What a side may still take: ten shares less what the rule bought of it while under five, else nothing."""
        mine = [o for o in self.orders.values() if (o["e"], o["i"], o["o"]) == key and o.get("kind") == "rule"]
        have = sum(o.get("fill", 0) for o in mine)
        return 0 if have >= W.LEAST * ONE or any(o["status"] in DONE for o in mine) else W.CAP * ONE - have

    def money(self):
        """Its money from its own orders alone, in millionths: `lost`, the settled purchases' cost less what they pay;
        `open`, the cost of those not settled with every order of no known end at its most; `unpaid`, winnings settled
        and not seen paid."""
        lost = open_ = unpaid = Fr(0)
        for o in self.orders.values():
            if o.get("fill") and "value" in o:
                lost += paid_for(o) - back_of(o)
                unpaid += 0 if o.get("paid") else back_of(o)
            elif o.get("fill") or o["status"] in DONE:
                open_ += paid_for(o)
        return {"lost": lost, "open": open_, "unpaid": unpaid}

    def units(self):
        """The units of its reading: dates taken in order until they hold UNIT_BUYS purchases by the rule - (the last
        date, the purchases' money a share) - up to the first date not over everywhere or with a purchase not settled,
        so that a look's first units are the first dates. A market answered half to each side counts nowhere."""
        days, found, cur = collections.defaultdict(list), [], []
        for o in self.orders.values():
            if o.get("kind") == "rule" and (o.get("fill") or o["status"] in DONE):
                days[o["day"]].append(o)
        for d in sorted(days):
            if self.clock() < day_over(d) or any("value" not in o for o in days[d]):
                break
            cur += [o for o in days[d] if o["value"] != "1/2"]
            if len({(o["e"], o["i"], o["o"]) for o in cur}) >= UNIT_BUYS:
                found.append((d, sum((back_of(o) - paid_for(o) for o in cur), Fr(0)) / sum(o["fill"] for o in cur)))
                cur = []
        return found

    # -- the rule at one read of the books -----------------------------------------------------------------------------

    def look(self):
        """One read of the books of the events in their window; where WX1's rule buys, an order at once."""
        t = self.clock()
        if not self.eyes.window(t):
            self.eyes.read_t = t
            return
        rows = self.eyes.attempt("books", 0, self.eyes.books)
        if rows is None:
            if t - self.eyes.read_t > READ_MAX_S and not self.st.get("hold"):
                raise Wait("READ", "the books unread for %d s" % (t - self.eyes.read_t))
            return
        self.hour["reads"] += 1
        why = "hold" if self.st.get("hold") else "blind" if self.eyes.blind(t) else "wallet" if self.cash is None else None
        if why:
            self.hour[why] += 1
            return
        for e, i, o, odds, ob, asks, tick, cid in rows:
            key = (e["id"], i, o)
            if self.wait.get(key, 0) > t or self.wait.get(cid, 0) > t:
                continue
            left = self.left_of(key) if asks else 0
            b = decide(e, key, t, ob, odds, asks, left) if left else None
            if b is not None:
                self.term_check()
                self.buy(e, i, o, b, asks, tick, cid)

    def buy(self, e, i, o, b, asks, tick, cid, kind="rule"):
        """One order, under the wallet's cash; its line written before it is sent and its answer before anything else.
        Returns what became of it."""
        key, m, now = (e["id"], i, o), e["m"][i], self.clock()
        got = order_of(b["cost"], b["limit"], W.micro(asks[0][0]), self.cash or 0, Fr(e["rate"]), tick)
        why = "dry" if self.dry and kind == "rule" else "cash" if got is None else None
        if why:
            self.wait[key] = now + 60
            self.hour["not:" + why] += 1
            self.j.write("not", e=e["slug"], i=i, o=o, limit=b["limit"], why=why)
            if why == "cash":
                self.daily("cash")
            return why
        coid = "wx2-" + os.urandom(6).hex()
        self.st.setdefault("held", {})[str(e["id"])] = e
        self.save()
        self.note(coid, kind=kind, e=e["id"], slug=e["slug"], day=e["day"], s=e["s"], f=e["f"], lo=m[0], hi=m[1], i=i, o=o,
                  tok=m[2 + o], cid=cid, rate=e["rate"], limit=b["limit"], usd=got[0], px=got[1], there=int(b["there"] * ONE),
                  want=int(b["shares"] * ONE), offer=asks, odds=b["odds"], ob=b["ob"], t=now, status="sent")
        return self.answer(coid, self.do(self.v.buy(m[2 + o], cid, m[2:4], tick, *got)))

    def answer(self, coid, r):
        """An order's answer, written down; what it leaves of its side, its market or the unit."""
        o, now, kind = self.orders[coid], self.clock(), r["kind"]
        key = (o["e"], o["i"], o["o"])
        got = {k: r[k] for k in ("oid", "fill", "cost", "why", "ms") if r.get(k) is not None}
        self.note(coid, status={"filled": "filled", "unknown": "lost"}.get(kind, "none"), what=kind, **got)
        self.hour[kind] += 1
        self.j.write("result", coid=coid, e=o["slug"], i=o["i"], o=o["o"], px=o["px"], usd=o["usd"], what=kind,
                     s=round(now - o["t"], 2), oid=K.mask(o.get("oid")), **{k: v for k, v in got.items() if k != "oid"})
        if kind != "venue" and kind != "auth":
            self.strikes["auth"] = 0
        if kind != "refused":
            self.refused = []
        if kind == "filled":
            if o["cost"] > o["usd"] + CENT or o["cost"] * ONE > o["fill"] * (o["px"] + 100):
                raise Stop("FAULT", "%s: %s shares for %s where %s at %s was asked" % (
                    K.mask(o.get("oid")), dec(o["fill"]), dec(o["cost"]), dec(o["usd"]), dec(o["px"])))
            self.cash -= int(paid_for(o))
        elif kind == "none":
            self.miss[key] += 1
            self.wait[key] = now + MISS_WAIT_S[min(self.miss[key], len(MISS_WAIT_S)) - 1]
        elif kind == "cash":              # short, or the venue's own view of the wallet behind the chain
            self.wait[key], self.due["ledger"] = now + 60, 0
            self.ask("refresh", self.v.refresh())
            self.daily("cash")
        elif kind == "refused":
            self.wait[o["cid"]] = now + MARKET_REFUSED_S
            self.refused = [c for c in self.refused if c != o["cid"]] + [o["cid"]]
            if len(self.refused) >= REFUSED_N:
                raise Wait("REFUSED", r.get("why") or "")
        elif kind == "venue":
            raise Wait("VENUE", r.get("why") or "")
        elif kind == "auth":
            self.strikes["auth"] += 1
            if self.strikes["auth"] >= REFUSED_N:
                raise Wait("AUTH", r.get("why") or "")
        return kind

    # -- the ledger: its orders carried to their ends ------------------------------------------------------------------

    def confirm(self, now):
        """Its purchases read on chain, by the shares of their token: seen whole, confirmed; an order whose answer was
        lost given the shares over the known ones, or, LOST_S on with none, nothing; a purchase short of its shares
        asked of the wallet's trades, a failed trade's taken off it."""
        by = collections.defaultdict(list)
        for c, o in self.orders.items():
            if o["status"] in DONE or o.get("fill"):
                by[o["tok"]].append(c)
        for tok, cs in by.items():
            open_ = [c for c in cs if not self.orders[c].get("confirmed")]
            if not open_:
                continue
            pos = self.ask("position", self.chain.position(tok))
            if pos is None:
                continue
            known = sum(self.orders[c].get("fill", 0) for c in cs)
            lost = [c for c in open_ if self.orders[c]["status"] in DONE]
            if lost and pos > known + DUST:
                o = self.orders[lost[0]]
                n = min(pos - known, o["usd"] * ONE // W.P_MIN)
                self.note(lost[0], status="filled", fill=n, cost=min(o["usd"], n * o["px"] // ONE), found=True)
                self.j.write("found", coid=lost[0], fill=n)
                known += n
                lost = lost[1:]
            for c in lost:
                if now - self.orders[c]["t"] > LOST_S:
                    self.note(c, status="none", why="no shares on chain")
            for c in open_:
                o = self.orders[c]
                if not o.get("fill"):
                    continue
                if pos >= known - DUST or "value" in o:
                    self.note(c, confirmed=True)
                    self.j.write("fill", coid=c, fill=o["fill"], cost=o["cost"], pos=pos)
                elif o.get("oid") and now - o["t"] > LOST_S:
                    got = self.ask("trades", self.v.bought_of(o["cid"], o["t"] - 60, o["oid"]))
                    if got and got[1] and got[0] + got[1] >= o["fill"] - DUST:
                        self.j.write("failed", coid=c, fill=o["fill"], good=got[0], bad=got[1])
                        self.note(c, fill=got[0], cost=o["cost"] * got[0] // o["fill"], **(
                            {} if got[0] else {"status": "none", "why": "its trade failed"}))

    def late(self, now):
        """The purchases whose shares are not on chain LAG_MAX_S after their order."""
        return [o for o in self.orders.values() if o.get("fill") and not o.get("confirmed") and now - o["t"] > LAG_MAX_S]

    def ledger_cycle(self):
        """Purchases confirmed on chain, markets answered, winnings seen paid, the cash read; then the loss limit, the
        reading, and a hold begun or ended."""
        now = self.clock()
        self.due["ledger"] = now + LEDGER_S
        self.confirm(now)
        for c, o in list(self.orders.items()):
            if o.get("fill") and "value" not in o and o["e"] in self.eyes.answers:
                y = self.eyes.answers[o["e"]]
                value = "1/2" if y is None else "1" if (y == o["i"]) == (o["o"] == 0) else "0"
                self.note(c, value=value, settled=now, **({} if value != "0" else {"paid": True}))
                self.hour["settled"] += 1
                self.j.write("settle", coid=c, value=value, money=str(back_of(o) - paid_for(o)))
                self.st.get("held", {}).pop(str(o["e"]), None)
        for c, o in list(self.orders.items()):
            if "value" in o and not o.get("paid") and o.get("fill") and now >= self.due["paid " + c]:
                self.due["paid " + c] = now + min(1800, 60 + (now - o["settled"]) / 10)
                if self.ask("position", self.chain.position(o["tok"])) == 0:
                    self.note(c, paid=True, paid_t=now)
        cash = self.ask("cash", self.chain.cash())
        if cash is not None:
            self.read_t, self.cash = now, cash
        elif now - self.read_t > READ_MAX_S and not self.st.get("hold"):
            raise Wait("READ", "the wallet unread for %d s" % (now - self.read_t))
        lost = self.money()["lost"]
        if lost >= LOSS_LIMIT * ONE:
            raise Stop("LOSS", "the settled loss %s pUSD at its limit %s" % (usd(lost), R.usd(LOSS_LIMIT)))
        self.check()
        old = self.late(now)
        if old and not self.st.get("hold"):
            raise Wait("UNCONFIRMED", K.mask(old[0].get("oid")) or "")
        if self.st.get("hold") and not self.holds(self.st["hold"], now):
            self.unhold()
        self.save()

    def slow(self):
        """Every SLOW_S: the host's address as the venue sees it, the account's closed-only mode, the host's clock
        against the venue's, the key's days and the room."""
        now = self.clock()
        self.due["slow"] = now + SLOW_S
        geo, country, _s = self.do(L.geo_read(self.net))
        if geo == "BLOCKED":
            raise Stop("GEO", "the venue reads this host's address blocked, %s" % country)
        self.closed = self.ask("closed", self.v.closed_only())
        t0 = self.clock()
        status, body, _r = self.do(self.net.call("GET", "clob", "/time"))
        t1 = self.clock()
        if status == 200 and body.strip().isdigit():
            self.skew = (t0 + t1) / 2 - int(body) - 0.5
        self.j.write("slow", geo=geo, closed=self.closed, skew=round(self.skew, 1))
        if self.key_days(now) < KEY_WARN:
            self.daily("key")
        if self.st.get("hold"):
            return
        if self.strikes["auth"] >= REFUSED_N:
            raise Wait("AUTH", "the key refused %d times running" % self.strikes["auth"])
        if abs(self.skew) > CLOCK_SKEW_S:
            raise Wait("CLOCK", "%d s" % round(self.skew))
        if self.closed:
            raise Wait("CLOSED")
        if not self.room():
            raise Wait("DISK", "%d bytes available on /" % R.disk_available())

    def key_days(self, now):
        until = (R.load_json(self.paths.account) or {}).get("valid_until")
        return (until - now) / 86400 if until else 999

    def check(self):
        """The reading at each of WX1's LOOKS, once, over its first units, by WX1's own reading_of: EARN is told and ends
        the reading; NO EARN stops the unit."""
        us, rd = self.units(), self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        means, looks = W.reading_of([{"money": y, "shares": 1, "unit": True} for _d, y in us])
        for n, up, down, verdict in looks:
            if n <= rd["n"]:
                continue
            rd.update({"n": n, "verdict": verdict, "mean": float(sum(means[:n]) / n), "t": up, "t_cent": down,
                       "days": [d for d, _y in us[:n]], "at": self.clock()})
            self.j.write("reading", **rd)
            self.save()
            if verdict == "NO EARN":
                raise Stop("NO EARN", "WX2 read NO EARN at %d units" % n)
            self.report("WX2 · проверка после %d дней: %s. В среднем %s ¢ на акцию, t %s при пороге %s. %s" % (
                n, "EARN — бот зарабатывает на своих сделках (ошибка не больше 1 из 400)" if verdict == "EARN" else
                "решения пока нет", R.usd_signed(sum(means[:n], Fr(0)) / n * 100), ("%.2f" % up).replace(".", ","),
                ("%.2f" % W.LOOKS[n]).replace(".", ","), "Следующий шаг — увеличение размера, за Архитектором."
                if verdict == "EARN" else "Бот продолжает." if n < max(W.LOOKS) else
                "Проверок больше нет; бот продолжает, решение за Архитектором."))

    # -- the holds, the room and the reports ---------------------------------------------------------------------------

    def room(self):
        over = ROOM_OVER if (self.st.get("hold") or {}).get("reason") == "DISK" else 0
        return R.disk_available() >= DISK_FLOOR + over

    def holds(self, h, now):
        """Whether a hold's ground still stands."""
        r = h["reason"]
        if r in ("VENUE", "REFUSED"):
            return now - h["t"] < REFUSED_S
        if r in ("AUTH", "CLOSED", "CLOCK") and now >= self.due["again"]:
            self.due["again"], self.due["slow"] = now + REFUSED_S, 0
            self.strikes["auth"] = 0
            self.slow()
            return self.closed is not False or abs(self.skew) > CLOCK_SKEW_S
        return {"READ": now - self.read_t > READ_MAX_S or now - self.eyes.read_t > READ_MAX_S, "DISK": not self.room(),
                "UNCONFIRMED": bool(self.late(now))}.get(r, True)

    def hold(self, reason, detail=""):
        """No order from now until its ground is gone: recorded, the Boss told once, without a sound."""
        if self.st.get("hold"):
            return
        now = self.clock()
        self.st["hold"], self.due["again"] = {"t": now, "reason": reason, "detail": detail}, now + REFUSED_S
        self.j.write("hold", reason=reason, detail=detail)
        self.save()
        self.report("WX2 · пауза: %s. Новых покупок нет, купленное держится до расчёта. Бот продолжит сам — от вас ничего "
                    "не нужно.%s" % (HELD[reason], " Ответ Polymarket: %s" % detail if reason in ("REFUSED", "VENUE", "AUTH")
                                     else ""), silent=True)

    def unhold(self):
        h = self.st.pop("hold")
        self.refused, self.strikes["auth"] = [], 0
        self.j.write("unhold", reason=h["reason"], s=round(self.clock() - h["t"], 1))
        self.save()
        self.report("WX2 · пауза снята через %d мин. Бот снова покупает по правилу." % math.ceil(
            (self.clock() - h["t"]) / 60), silent=True)

    def daily(self, why):
        """What the Boss should know once a UTC day; where only he can end it, with a sound and never in his night."""
        day, told = int(self.clock() // 86400), self.st.setdefault("told", {})
        if told.get(why) != day and (why == "cash" or not M.asleep(self.clock())):
            told[why] = day
            self.report("WX2 · " + {
                "cash": "на кошельке бота не хватает денег на следующую покупку — бот её пропустил; деньги вернутся с "
                        "расчётом купленного.",
                "key": "разрешение ключа бота кончается через %d дн. Скажите Архитектору — нужна новая подпись." % max(
                    0, int(self.key_days(self.clock()))),
                "unpaid": "выигрыш %s $ больше суток не зачислен. Откройте polymarket.com аккаунтом бота: Settings → Trading "
                          "→ «Auto redeem», а сейчас — Portfolio → Claim." % usd(self.money()["unpaid"])}[why],
                silent=why == "cash")

    def report(self, text, silent=False):
        """One message to the pinned chat, no sound where `silent` or in the Boss's night; a refusal journalled."""
        try:
            self.tg.send(text, silent=silent or M.asleep(self.clock()))
            return True
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            return False

    def tally(self):
        """The rule's purchases: settled - their count, won, shares and result - and open - their count and cost."""
        done, wait = [o for o in self.bought() if "value" in o], [o for o in self.bought() if "value" not in o]
        return {"n": len(done), "won": sum(1 for o in done if back_of(o) > paid_for(o)),
                "shares": sum(o["fill"] for o in done), "result": sum((back_of(o) - paid_for(o) for o in done), Fr(0)),
                "open_n": len(wait), "open": sum((paid_for(o) for o in wait), Fr(0)),
                "back": sum(o["fill"] for o in wait)}

    def lines(self, x):
        """What every report says: the cash, the open purchases, the loss against its limit, the reading."""
        rd, n, m = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"}), len(self.units()), self.money()
        nxt = [k for k in W.LOOKS if k > rd["n"]]
        read = "EARN после %d — заработок доказан" % rd["n"] if rd["verdict"] == "EARN" else \
            "NO EARN после %d" % rd["n"] if rd["verdict"] == "NO EARN" else \
            "решения нет; готово дней: %d, %s" % (n, "следующая — после %d" % nxt[0] if nxt else "проверок больше нет")
        got = ["Деньги на кошельке бота: %s" % ("%s $" % usd(self.cash) if self.cash is not None else "ещё не прочитаны")]
        got.append("Ждут расчёта: %d, куплены за %s $; если выиграют все, вернётся %s $" % (
            x["open_n"], usd(x["open"]), usd(x["back"])) if x["open_n"] else "Ждут расчёта: 0")
        if m["unpaid"]:
            got.append("Выиграно и ещё не зачислено: %s $" % usd(m["unpaid"]))
        got += ["Бот остановится сам, когда рассчитанные сделки потеряют %s $; сейчас их итог %s $" % (
            R.usd(LOSS_LIMIT, 0), signed(-m["lost"])), "Проверка по дням: " + read]
        h = self.st.get("hold")
        if h:
            got.append("Пауза с %s: %s" % (M.clock_text(h["t"], self.clock()), HELD[h["reason"]]))
        return got

    def digest_text(self, slot):
        """The results digest: the settled since the last one and since the start, then what every report says."""
        x, m, now = self.tally(), self.st.get("digest_mark") or {}, self.clock()
        dn, dw, dr = x["n"] - m.get("n", 0), x["won"] - m.get("won", 0), x["result"] - Fr(m.get("result", 0))
        return "\n".join([
            "WX2 · сводка на %s" % M.clock_text(slot, now),
            "С прошлой сводки рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (dn, dw, dn - dw, signed(dr))
            if dn else "С прошлой сводки расчётов не было",
            "С запуска рассчитано %d: выиграли %d, проиграли %d, итог %s $%s" % (
                x["n"], x["won"], x["n"] - x["won"], signed(x["result"]),
                " · %s ¢ на акцию" % R.usd_signed(x["result"] / x["shares"] * 100) if x["shares"] else "")] + self.lines(x))

    def status_text(self):
        """«Статус»: the rule in one line, the results and what every report says. No request."""
        x, start, now = self.tally(), self.st.get("start_ts", 0), self.clock()
        act = self.eyes.window(now)
        got = ["WX2 · Polymarket, самая низкая температура дня · покупает то, что на 10 ¢ и больше дешевле, чем говорят "
               "сводки метеостанций, — до 10 акций",
               "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
               R.utc(start)[:16].replace("T", " "),
               "Рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (x["n"], x["won"], x["n"] - x["won"],
                                                                        signed(x["result"]))] + self.lines(x)
        got.append("Сейчас следит за городами: %s" % (", ".join(sorted(CITY[e["s"]] for e in act)) if act else
                                                       "ни одного — рынки открываются для бота в 16:00 местного времени"))
        if act and self.eyes.blind(now):
            got.append("Сводки метеостанций сейчас не читаются: покупок нет, пока они не вернутся")
        return "\n".join(got)

    def trades_text(self):
        """«Сделки»: the last settled and the last bought, newest first. No request."""
        now, mine = self.clock(), sorted(self.bought(), key=lambda o: -o["t"])
        done = sorted((o for o in mine if "value" in o), key=lambda o: (-o["settled"], -o["t"]))
        wait = [o for o in mine if "value" not in o]
        day = [back_of(o) - paid_for(o) for o in done if o["settled"] > now - 86400]

        def line(o, tail=""):
            return "%s: %s шт. по %s $%s" % (name_of(o), usd(o["fill"], 1).replace(",0", ""), R.usd(
                Fr(o["cost"], o["fill"])), tail)
        won = sum(1 for y in day if y > 0)
        return "\n".join(
            ["WX2 · сделки", "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                len(day), won, len(day) - won, signed(sum(day, Fr(0)))), "",
             "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))] +
            [line(o, " → %s $" % signed(back_of(o) - paid_for(o))) for o in done[:TRADES_DONE]] +
            ["", "Ждут расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))] +
            [line(o) for o in wait[:TRADES_OPEN]])

    def mark(self, t):
        x = self.tally()
        return {"t": t, "n": x["n"], "won": x["won"], "result": str(x["result"])}

    def digests(self):
        """The hour's counts into the journal; the results digest at KM1's hours, without a sound, the next counting
        from the last Telegram took; winnings a day unpaid."""
        now = self.clock()
        h, slot = int(now // 3600), M.slot_of(now)
        if h > self.st.setdefault("hour", h):
            self.j.write("hour", t0=self.st["hour"] * 3600, **dict(self.hour))
            self.hour, self.st["hour"] = collections.Counter(), h
            if any(o.get("fill") and "value" in o and not o.get("paid") and now - o["settled"] > UNPAID_S
                   for o in self.orders.values()):
                self.daily("unpaid")
        if slot > self.st.setdefault("digest_slot", slot):
            if self.report(self.digest_text(slot), silent=True):
                self.st["digest_mark"] = self.mark(slot)
            self.st["digest_slot"] = slot

    def poll(self, wait=0):
        """The pinned chat's commands: «Стоп» sets the stop; «Статус», /start and «Сделки» answer."""
        self.due["tg"] = self.clock() + TG_POLL_S
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            self.due["tg"] = self.clock() + 6 * TG_POLL_S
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

    def term_check(self):
        if TERM[0]:
            raise Term()

    def turn(self):
        """One turn: the books first; then whichever is due of the reports, the ledger, the half-hour's reads and the
        chat; then what is left of the second."""
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        t0 = self.clock()
        if not self.st.get("hold") or self.st["hold"]["reason"] != "DISK":
            self.look()
            if t0 >= self.due["eyes"]:
                self.due["eyes"] = t0 + EYES_S
                self.eyes.turn()
        if t0 >= self.due["ledger"]:
            self.ledger_cycle()
        elif t0 >= self.due["slow"]:
            self.slow()
        elif t0 >= self.due["tg"]:
            self.poll()
        self.digests()
        self.sleep(max(t0 + BOOK_S - self.clock(), 0.01))

    def step(self):
        """One turn; a state met in it that ends by itself holds the unit, its reads and the Boss's commands going on."""
        try:
            self.turn()
        except Wait as w:
            self.hold(w.reason, w.detail)
            self.sleep(BOOK_S)

    def run(self, until=None):
        """The loop until a stop. Returns 3 after a stop, 0 on systemd's."""
        try:
            self.st["digest_slot"], self.st["served"] = M.slot_of(self.clock()), True
            self.st.setdefault("digest_mark", self.mark(self.clock()))
            self.eyes.note(start=round(self.clock(), 1), code=code_sha(), model=W.MODEL[1], open=len(self.eyes.events))
            self.j.write("start", orders=len(self.orders), bought=len(self.bought()), code_sha256=code_sha())
            out("SERVE start: %d orders, %d bought" % (len(self.orders), len(self.bought())))
            self.report("WX2 запущен: покупает на Polymarket исходы рынков «самая низкая температура дня», когда они на "
                        "10 ¢ и больше дешевле, чем говорят сводки метеостанций, — до 10 акций — и держит до расчёта на "
                        "следующий день. Кнопки: «Стоп», «Статус», «Сделки».")
            while until is None or self.clock() < until:
                self.step()
            return 0
        except Term:
            self.j.write("term")
            self.save()
            self.report("WX2 выключен на хосте: новых покупок нет, купленное держится до расчёта.")
            return 0
        except Stop as s:
            return self.stop(s.reason, s.detail)

    def none_resting(self):
        """The key's open orders - none, its orders being fill-and-kill - every one found cancelled: how many were
        left, or None where not read."""
        left = self.ask("orders", self.v.open_orders())
        if left:
            self.ask("cancel", self.v.cancel_all())
            left = self.ask("orders", self.v.open_orders())
        return None if left is None else len(left)

    def stop(self, reason, detail=""):
        """The stop record written, nothing of the key's left resting, the Boss told: exit 3, not restarted."""
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "resting": self.none_resting(),
               "code_sha256": code_sha()}
        R.write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = ENDS.get(reason, reason)
        self.save()
        self.report("WX2 остановлен: %s. Новых покупок нет; купленное держится до расчёта. Запуск снова — только на "
                    "хосте.\n\n%s" % (self.stop_reason, self.status_text()))
        return 3

# ---- the modes -------------------------------------------------------------------------------------------------------


def kalshi_host():
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)],
                         R.host_keys(), os.path.isdir(KALSHI_ETC))
    return all(checks.values()), checks


def mode_host():
    ok, checks = kalshi_host()
    R.print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def at_home():
    ok, checks = kalshi_host()
    assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
    R.floors()


def wheel_set():
    """TZ-50's pinned wheels, each by its size and SHA-256, the venue's client's at this file's version. Pure."""
    return tuple(SDK_WHEEL if w[0].startswith("polymarket_client-") else w for w in A.WHEEL_SET)


def requirements():
    """The hash-pinned requirements of the client's distributions, pip's own left out. Pure."""
    return "".join(sorted("%s==%s --hash=sha256:%s\n" % (*A.wheel_name(w[0]), w[2]) for w in wheel_set() if
                          w[0] != A.PIP_WHEEL))


def mode_wheels():
    """The wheels' addresses and hashes as curl's and sha256sum's own lists: `b-env.sh` reads them."""
    for name, size, sha, path in wheel_set():
        sys.stdout.write("%s %d %s https://files.pythonhosted.org%s\n" % (name, size, sha, path))
    return 0


def mode_requirements():
    sys.stdout.write(requirements())
    return 0


def mode_env():
    """G-ENV: this interpreter's distributions the pins, none missing, extra or at another version; every file their
    RECORDs name at its hash; the client's terms this file's."""
    import importlib.metadata as md
    found = {re.sub(r"[-_.]+", "-", d.metadata["Name"]).lower(): d.version for d in md.distributions()}
    want = dict(A.wheel_name(w[0]) for w in wheel_set() if w[0] != A.PIP_WHEEL)
    ok, missing, extra, wrong = A.installed_reading(found, want)
    files, entries, paths, _multi, absent, other = A.record_reading(*A.record_claims(md))
    client()
    A.client()
    checks = {"E1 the interpreter of %s" % ENV: os.path.realpath(sys.prefix) == ENV,
              "E2 %d distributions at their pins: missing %s, extra %s, another version %s" % (
                  len(want), missing, extra, wrong): ok,
              "E3 %d files at their RECORDs' hashes: absent %d, another hash %d" % (paths, len(absent), len(other)):
                  files and entries > 0,
              "E4 the client %s, its contracts, hosts and terms this file's" % SDK_VERSION: True}
    return 0 if R.print_checks("G-ENV", checks) else 4


def mode_key(paths=P):
    """G-KEY: a fresh key of eth_account's from os.urandom, once, into its own file by exclusive create, 0600, root's;
    read back, its address re-derived. A key in place is kept. Nothing of it is printed."""
    from eth_account import Account
    R.ensure_dir(paths.etc)
    if not os.path.exists(paths.key):
        made = Account.create()
        R.write_private(paths.key, ("0x%s\n" % made.key.hex().removeprefix("0x")).encode())
        assert Account.from_key(L.load_session_key(paths)).address == made.address, "the key read back is another"
        out("G-KEY PASS: made; %s" % R.file_state(paths.key))
        return 0
    Account.from_key(L.load_session_key(paths))
    out("G-KEY PASS: kept; %s" % R.file_state(paths.key))
    return 0


def account_of(paths):
    a = R.load_json(paths.account) or {}
    assert A.valid_address(a.get("wallet")) and a.get("session_key") and a.get("authorized_at") and not a.get("revoked_at"), \
        "BLOCKED: %s names no authorized session key" % paths.account
    return a


def relayer_of(paths):
    assert R.private_file_ok(paths.relayer), "BLOCKED: %s: %s" % (paths.relayer, R.file_state(paths.relayer))
    d = R.load_json(paths.relayer) or {}
    assert A.relayer_key_ok(d.get("key")) and A.valid_address(d.get("address")), "BLOCKED: no relayer key in its file"
    return d["key"], d["address"]


def owner_signs(op, paths, k, env, tty, page_url, gap=None):
    """The owner's one signature by TZ-53's own flow, and the key read acting for the wallet, or refused after a
    revocation, the relayer key then forgotten; a relayer that accepted and whose transaction was not seen confirmed in
    time is read by the key; one that finds the signature too near its deadline is given another, twice; one that
    refuses the typed key, or knows no wallet of the typed address, has them forgotten, to be typed again, and so has
    another owner's address than the account's."""
    key_hex, (relayer_key, owner) = L.load_session_key(paths), relayer_of(paths)
    acct = R.load_json(paths.account) or {"owner": owner}
    if acct["owner"] != owner:
        out("OWNER %s: the typed address is not the account's owner; the relayer key and its address forgotten" % op)
        tty.say("Это адрес другого аккаунта. Введите ключ и адрес ещё раз.")
        os.remove(paths.relayer)
        return False
    session, until = k.Account.from_key(key_hex).address, int(time.time()) + A.LIFETIME_S

    async def flow(left=2):
        try:
            got = await A.owner_flow(k, op, env, tty, key_hex, relayer_key, owner, page_url)
            return got and (got[0], got[2])
        except TimedOut:
            out("OWNER %s: accepted by the relayer, its transaction not seen confirmed in time" % op)
            rt = k.AsyncTransport(base_url=env._config.relayer_url, header_resolver=k.make_relayer_header_resolver(
                k.RelayerApiKey(key=relayer_key, address=k.to_checksum_address(owner))))
            try:
                return (await A.resolve_wallet(k, k.to_checksum_address(owner), rt, env._config))[0], until
            finally:
                await rt.close()
        except (k.RequestRejectedError, AssertionError) as exc:
            if "deadline" in str(exc) and left:
                out("OWNER %s: refused: %s; another link" % (op, A.said(exc)))
                tty.say("Подпись пришла слишком поздно: на неё есть полторы минуты. Вот новая ссылка.")
                return await flow(left - 1)
            if getattr(exc, "status", 401) not in (401, 403):
                raise
            out("OWNER %s: refused: %s; the relayer key and its address forgotten" % (op, A.said(exc)))
            tty.say("Polymarket не принял ключ релеера или не знает кошелька этого адреса. Введите их ещё раз.")
            os.remove(paths.relayer)
    from polymarket.errors import TimeoutError as TimedOut
    got = asyncio.run(flow())
    if got is None:
        out("G-AUTH %s FAIL: no signature of the owner's" % op)
        return False
    acts = asyncio.run(A.registered(k, env, key_hex, got[0], session, want=op == "authorize", **(
        {} if gap is None else {"gap": gap})))
    good = acts is (op == "authorize")
    acct.update({"wallet": got[0].lower(), "session_key": session.lower(), "scopes": list(A.SCOPES)})
    if good:
        acct.update({"valid_until": got[1], "authorized_at": int(time.time()), "revoked_at": None} if op == "authorize" else
                    {"revoked_at": int(time.time())})
    R.write_atomic(paths.account, (json.dumps(acct, sort_keys=True, indent=1) + "\n").encode())
    if good:
        os.remove(paths.relayer)
    out("G-AUTH %s %s: the key %s for the wallet; the relayer key %s" % (
        op, "PASS" if good else "FAIL", "acts" if acts else "does not act", R.file_state(paths.relayer)))
    return good


def ask_relayer(paths, tty):
    """The owner's Relayer API key and its address, asked where none stands; they stand until his signature is confirmed
    and no longer. Whether they are in place."""
    if not os.path.exists(paths.relayer):
        key = A.ask_until(tty, "2/3. Ключ API релеера (polymarket.com, вкладка «API-ключи», ввод скрыт): ",
                          A.relayer_key_ok, hidden=True, refusal="Это не похоже на ключ. Ещё раз.")
        owner = key and A.ask_until(tty, "     Адрес подписанта того же ключа, 0x…: ", A.valid_address,
                                    refusal="Нужен адрес вида 0x и 40 знаков. Ещё раз.")
        if not owner:
            return False
        R.write_private(paths.relayer, (json.dumps({"key": key, "address": A.valid_address(owner)}) + "\n").encode())
    return True


def ask_token(paths, tty, tg_of):
    """The bot's token, asked until it is of its form and answers as a bot, three times at most, written once and kept.
    Whether it is in place."""
    if not os.path.exists(paths.token):
        for _n in range(3):
            v = A.ask_until(tty, "1/3. Токен Telegram-бота от BotFather (ввод скрыт): ", A.token_ok, hidden=True,
                            refusal="Это не токен бота (вида 123456789:AA…). Ещё раз.")
            try:
                name = tg_of(v).call("getMe").get("username") if v else None
            except R.TgError:
                name = None
            if name:
                R.write_private(paths.token, (v + "\n").encode())
                tty.say("Бот найден: @%s" % name)
                break
            tty.say("Telegram не узнаёт этот токен. Ещё раз.")
        else:
            return False
    return True


def pin_chat(paths, tty, tg_of, wait_s=1200, clock=time.time, sleep=time.sleep):
    """The one private chat that sends the bot /start, pinned by exclusive create."""
    if os.path.exists(paths.chat):
        return True
    tty.say("3/3. Откройте этого бота в Telegram и отправьте ему /start — жду.")
    tg, end = tg_of(R.read_token(paths)), clock() + wait_s
    while clock() < end:
        try:
            chats = A.private_starts(tg.call("getUpdates", allowed_updates=["message"]))
        except R.TgError:
            chats = []
        if len(chats) > 1:
            tty.say("Боту написали %d разных чата — остановка, скажите исполнителю." % len(chats))
            return False
        if chats:
            R.write_private(paths.chat, ("%d\n" % chats[0]).encode())
            tty.say("Чат закреплён: бот будет писать только вам.")
            return True
        sleep(3)
    return False


def mode_owner(paths=P, tty=None, tg_of=None, k=None, env=None, page_url=None, gap=None):
    """The Boss's part, at his terminal, each step kept once done: his bot, his chat, his signature. Where an earlier run's
    authorization stands and the key acts for the wallet, no relayer key is asked for and nothing is signed."""
    if tty is None:
        at_home()
        k, tty = A.client(), A.Tty()
    env = env or k.PRODUCTION
    tg_of = tg_of or (lambda token: R.Tg(R.Link(L.TG_HOST), token, None))
    R.ensure_dir(paths.etc)
    R.ensure_dir(paths.var)
    tty.say("WX2 · ТЗ-82: доступ бота погоды. Введённое не показывается и не попадает в журнал.")
    ok = asyncio.run(A.authorize_kept(k, env, L.load_session_key(paths), R.load_json(paths.account) or {}))
    for _n in range(3):
        if not (ask_token(paths, tty, tg_of) and (ok or ask_relayer(paths, tty))):
            out("OWNER FAIL: an entry not given")
            return 4
        if not pin_chat(paths, tty, tg_of):
            out("OWNER FAIL: no one chat to pin")
            return 4
        out("OWNER the token and the chat in place: %s; %s" % (R.file_state(paths.token), R.file_state(paths.chat)))
        if ok:
            out("G-AUTH authorize PASS: kept - the key acts for the wallet; nothing signed")
            break
        tty.ask("Осталась одна подпись. Откройте в телефоне MetaMask на аккаунте бота, затем вернитесь сюда и "
                "нажмите Enter — появится ссылка. Подпишите её за полторы минуты: ")
        ok = owner_signs("authorize", paths, k, env, tty, page_url or A.PAGE_URL, gap)
        if ok or os.path.exists(paths.relayer):
            break
    tty.say("Готово: бот получил право торговать. Вывести деньги этим ключом нельзя." if ok else
            "Не получилось — исполнитель увидит причину в журнале.")
    return 0 if ok else 4


def mode_revoke(paths=P, tty=None, k=None, env=None, page_url=None, gap=None):
    """The last stop of every order path: his Relayer API key and its address typed, his one signature."""
    if tty is None:
        at_home()
        k, tty = A.client(), A.Tty()
    ok = False
    for _n in range(3):
        ok = ask_relayer(paths, tty) and owner_signs("revoke", paths, k, env or k.PRODUCTION, tty, page_url or A.PAGE_URL, gap)
        if ok or os.path.exists(paths.relayer):
            break
    tty.say("Готово: ключ бота отозван." if ok else "Не получилось — исполнитель увидит причину в журнале.")
    return 0 if ok else 4


class Reach:
    """What the unit's modes open: the venue's client on one event loop, the chain, WX1's eyes over the web, Telegram -
    or the self-test's stand-ins of each."""

    def __init__(self, paths, clock=time.time, sleep=time.sleep):
        self.loop = asyncio.new_event_loop()
        self.do = self.loop.run_until_complete
        k, acct = client(), account_of(paths)
        self.net = L.Net()
        self.venue = self.do(Venue.open(k, k.PRODUCTION, L.load_session_key(paths), acct))
        self.chain = Chain(self.net, acct["wallet"])
        self.eyes = Eyes(paths.eyes, W.Web(lambda host, timeout: R.Conn4(host, timeout=timeout)), clock, sleep,
                         W.Model(os.path.join(HERE, W.MODEL[0]), W.MODEL[1]))
        self.tg = R.Tg(R.Link(L.TG_HOST), R.read_token(paths), R.read_chat(paths))

    def unit(self, paths, clock=time.time, sleep=time.sleep, dry=False):
        return Unit(paths, self.eyes, self.venue, self.chain, self.net, self.tg, self.do, clock, sleep, dry)

    def close(self):
        self.do(self.venue.close())
        self.do(self.net.close())
        self.loop.close()


def listed(u):
    """Every page of the open events, each asked again twice; how many are followed and tradable."""
    for _n in range(60):
        last = u.eyes.attempt("listing", 0, u.eyes.listing)
        if last:
            break
        u.sleep(max(0.2, u.eyes.due.get("listing", 0) - u.clock()))
    return sum(1 for e in u.eyes.events.values() if tradable(e))


def ready_flow(u, paths):
    """G-READY's reads: (checks, facts)."""
    f, ask = {}, u.ask
    geo, f["country"], _s = u.do(L.geo_read(u.net))
    f["session"], f["closed_only"] = u.v.is_session(), ask("closed", u.v.closed_only())
    f["cash"], f["resting"] = ask("cash", u.chain.cash()), u.none_resting()
    f["allowance"] = ask("allowance", u.chain.allowance(L.EXCHANGES["v"]))
    f["redeemer"] = ask("redeemer", u.chain.approved(L.POSITIONS, AUTO_REDEEMER))
    f["days"], f["events"] = round(u.key_days(u.clock())), listed(u)
    try:
        f["bot"] = bool(u.tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    f["allowance"] = "max" if isinstance(f["allowance"], int) and f["allowance"] >= L.MAX_READ else f["allowance"]
    return {"R1 the venue reads this host's address not blocked: %s" % f["country"]: geo == "PASS",
            "R2 a Deposit Wallet signed for by the session key, outside closed-only mode": f["session"] and
            f["closed_only"] is False,
            "R3 the key authorized %d days ahead at least: %d" % (KEY_DAYS_MIN, f["days"]): f["days"] >= KEY_DAYS_MIN,
            "R4 the wallet's pUSD on chain at least %s: %s" % (R.usd(READY_CASH, 0), usd(f["cash"] or 0)): bool(f["cash"]) and
            f["cash"] >= READY_CASH * ONE,
            "R5 the V2 exchange's pUSD allowance the maximum": f["allowance"] == "max",
            "R6 nothing of the key's resting": f["resting"] == 0,
            "R7 at least %d events tradable: %d" % (EVENTS_MIN, f["events"]): f["events"] >= EVENTS_MIN,
            "R8 the bot answers, its chat pinned": f["bot"]}, f


def mode_ready(paths=P, world=None):
    if world is None:
        at_home()
        R.ensure_dir(paths.var)
        world = Reach(paths)
    u = world.unit(paths, dry=True)
    checks, f = ready_flow(u, paths)
    out("ACCOUNT %s" % f)
    out("AUTO-REDEEM %s" % ("on: the venue pays a won position by itself" if f["redeemer"] else
                            "OFF: a won position waits for the Boss's own Claim - Settings, Trading, Auto redeem"))
    ok = R.print_checks("G-READY", checks)
    world.close()
    return 0 if ok else 4


def quotes(u):
    """The whole books of every event it can trade with half an hour or more to go: [(event, range, side, best bid, best
    ask, shares at it, tick, condition)], a side without an ask left out."""
    now, rows = u.clock(), []
    ask = {m[2 + o]: (e, i, o) for e in u.eyes.events.values() if tradable(e) and now < e["b"] - 1800
           for i, m in enumerate(e["m"]) for o in (0, 1)}
    ids = list(ask)
    for k in range(0, len(ids), 400):
        for b in json.loads(u.eyes.web.ask("clob", "/books", json.dumps([{"token_id": x} for x in ids[k:k + 400]]))):
            if b.get("asset_id") in ask and b.get("asks"):
                p, z = min((W.micro(x["price"]), W.micro(x["size"])) for x in b["asks"])
                bid = max((W.micro(x["price"]) for x in b.get("bids") or []), default=0)
                rows.append(ask[b["asset_id"]] + (bid, p, z, str(b["tick_size"]), str(b["market"])))
    return rows


def prove_orders(u, rec):
    """G-TRIP, L1's own round trip of a post-only order on a V2 negative-risk market; G-NONE, a dollar bid at the lowest
    price, which meets nothing and rests nowhere; G-BUY and G-FEE, one purchase of five shares, a dollar at least, by the
    unit's own path in the market that settles first, its shares and its money read on chain."""
    rows = quotes(u)
    far = sorted((x for x in rows if x[4] >= 50000), key=lambda x: -x[4])
    e, i, o, _bid, _ask, _z, tick, cid = far[0]
    m, step = e["m"][i], round(float(tick) * 1000)
    rt = u.do(L.round_trip(types.SimpleNamespace(
        v=u.v, chain=u.chain, clock=u.clock, counts=collections.Counter(), c=types.SimpleNamespace(
            seen_reads=10, seen_gap_s=1.0)), types.SimpleNamespace(
                min_order=500, book=types.SimpleNamespace(tick=step), toks=[m[2 + o], m[3 - o]], slug=e["slug"], kind="v",
                cid=cid)))
    rec["trip"], rec["G-TRIP"] = {x: rt[x] for x in ("market", "placements", "seen_reads", "cancel", "gone_reads",
                                                     "balance", "checks") if x in rt}, rt["pass"]
    r = u.do(u.v.buy(m[2 + o], cid, m[2:4], tick, DOLLAR, step * 1000))
    rec["none"], rec["G-NONE"] = r, r["kind"] == "none" and u.none_resting() == 0
    near = sorted((x for x in rows if 100000 <= x[4] <= 600000 and x[5] >= 10 * ONE and x[4] - x[3] <= 50000),
                  key=lambda x: (x[0]["b"], x[4] - x[3], x[4]))
    rec["near"], bought = len(near), None
    for e, i, o, _bid, a, z, tick, cid in near[:5]:
        cash0 = u.cash = u.ask("cash", u.chain.cash())
        b = {"limit": a, "cost": Fr(W.LEAST * a, ONE), "shares": Fr(W.LEAST), "there": Fr(z, ONE), "odds": 0, "ob": 0}
        if cash0 is not None and u.buy(e, i, o, b, [[dec(a), dec(z)]], tick, cid, "prove") == "filled":
            bought = u.bought("prove")[-1]
            break
    if bought is None:
        return
    for _n in range(READS):
        u.confirm(u.clock())
        cash1 = u.ask("cash", u.chain.cash())
        if bought.get("confirmed") and cash1 is not None and cash1 <= cash0 - bought["cost"]:
            break
        u.sleep(READ_GAP_S)
    fee = None if cash1 is None else cash0 - cash1 - bought["cost"]
    rec["buy"] = {x: bought.get(x) for x in ("slug", "limit", "usd", "fill", "cost", "ms", "confirmed")}
    rec["buy"].update(fee=fee, fee_most=float(fee_of(bought)))
    rec["G-BUY"] = bool(bought.get("confirmed")) and bought["fill"] >= W.LEAST * ONE - DUST
    rec["G-FEE"] = fee is not None and 0 <= fee <= fee_of(bought) + 100


GATES = ("G-TRIP", "G-NONE", "G-BUY", "G-FEE", "G-EYES", "G-STOP")


def prove_flow(paths, world, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE over the unit's own code: G-READY; its state begun; prove_orders'; then the unit's own loop, buying
    nothing by the rule, until the Boss's «Стоп» - G-STOP - its reports and odds in force as it ends - G-EYES."""
    rec = {"code_sha256": code_sha(), "t": clock()}
    assert not (R.load_json(paths.state) or {}).get("served"), "BLOCKED: the unit has served: its state is its own"
    u = world.unit(paths, clock, sleep, dry=True)
    checks, f = ready_flow(u, paths)
    rec["ready"], rec["facts"] = checks, f
    if not R.print_checks("G-READY", checks):
        rec["pass"] = False
        return rec
    u.st = {"v": 1, "start_ts": int(clock()), "b0": f["cash"], "code_sha256": code_sha(), "held": u.st.get("held", {}),
            "reading": {"n": 0, "verdict": "UNDECIDABLE"}}
    ups = u.tg.updates(None, 0)          # a command the chat still holds from before this run is not this run's
    u.st["tg_offset"] = max(x["update_id"] for x in ups) + 1 if ups else None
    u.tg.send("WX2 · проверка связи: робот погоды пишет в этот чат. Идёт проверка, несколько минут; он купит один раз "
              "на 1–3 $.")
    u.save()
    try:
        prove_orders(u, rec)
        if all(rec.get(g) for g in GATES[:4]):
            ask = ("WX2 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят "
                   "снова — уже работать.")
            out("ASK the Boss in Telegram: %s" % ask)
            u.tg.send(ask)
            t0 = clock()
            while clock() - t0 < drill_wait and (not u.stop_reason or clock() - t0 < 180):
                pressed, u.stop_reason = u.stop_reason, None      # three minutes at least: the reports are read meanwhile
                u.step()
                u.stop_reason = u.stop_reason or pressed
            act, now = u.eyes.window(clock()), clock()
            fresh = [e for e in act if e["id"] in u.eyes.odds and now - u.eyes.odds[e["id"]][0] <= W.STALE_S]
            rec["eyes"] = {"window": len(act), "odds": len(fresh), "reads": u.hour["reads"], "blind": u.eyes.blind(now)}
            rec["G-EYES"] = bool(act) and len(fresh) * 10 >= len(act) * 8 and not rec["eyes"]["blind"]
            rec["drill_s"], ok = round(clock() - t0, 1), u.stop_reason == "Стоп"
            u.stop("drill" if ok else "prove", "" if ok else "no «Стоп» within the drill's wait")
            sr = R.stop_record(paths) or {}
            rec["G-STOP"] = sr.get("reason") == "drill" and sr.get("resting") == 0
        else:
            u.stop("prove", "a check before the drill failed")
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.stop(s.reason, s.detail)
    rec["pass"] = all(rec.get(g) for g in GATES)
    return rec


def mode_prove(paths=P, world=None, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    if world is None:
        at_home()
        R.ensure_dir(paths.var)
        if R.proved(paths, code_sha()):
            out("G-PROVE read PASS for this code already: not run again")
            return 0
        world = Reach(paths)
    rec = prove_flow(paths, world, clock, sleep, drill_wait)
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(
        rec, sort_keys=True, indent=1, default=str) + "\n").encode())
    for g in GATES:
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("PROVE record prove-%d.json: the round trip %s" % (n, L.scrub(json.dumps(rec.get("trip"), default=str))))
    out("PROVE a dollar bid nothing meets: %s; markets near a dollar %s; bought %s; the eyes %s; drill %s s; stop %s" % (
        rec.get("none"), rec.get("near"), rec.get("buy"), rec.get("eyes"), rec.get("drill_s"), rec.get("stop")))
    out("G-PROVE %s" % ("PASS" if rec["pass"] else "FAIL"))
    world.close()
    return 0 if rec["pass"] else 4


def clear_stop(paths=P, tg=None):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    rec = R.stop_record(paths)
    assert rec is not None, "no stop record stands"
    tg = tg or R.Tg(R.Link(L.TG_HOST), R.read_token(paths), R.read_chat(paths))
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
    c = collections.Counter("%s/%s" % (o.get("kind"), o.get("what", o.get("status"))) for o in orders)
    done = [o for o in orders if o.get("fill") and "value" in o and o.get("kind") == "rule"]
    out("STATUS started %s; orders %s; settled %d, money %s pUSD; reading %s; hold %s; stop %s" % (
        R.utc(st["start_ts"]) if st.get("start_ts") else "never", dict(sorted(c.items())), len(done),
        signed(sum((back_of(o) - paid_for(o) for o in done), Fr(0))), st.get("reading"), st.get("hold"),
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


def live_checks(props, stop, events, facts, span):
    """G-LIVE over the unit's journal and its eyes' record of the last `span` seconds: (checks, counts). Pure."""
    c, reads = collections.Counter(e["k"] for e in events), [f for f in facts if "r" in f]
    late = sorted(f["d"] for f in reads)
    return {"L1 the unit active and running": props.get("ActiveState") == "active" and props.get("SubState") == "running",
            "L2 no stop record": stop is None,
            "L3 one start, this code's; no error, no stop: starts %d, errors %d" % (c["start"], c["error"]):
                [e.get("code_sha256") for e in events if e["k"] == "start"] == [code_sha()] and not c["error"] + c["stop"],
            "L4 at least %d reads of the books, half of them within a second: %d, %s s at the median" % (
                span // 4, len(reads), late[len(late) // 2] if late else None): len(reads) >= span // 4 and
                late[len(late) // 2] <= 1,
            "L5 no hold: %d" % c["hold"]: c["hold"] == 0}, c


def mode_live(since, paths=P, clock=time.time):
    since, events = int(since), []
    for n in sorted(os.listdir(paths.journal)):
        if n[:10] >= R.day_text(since):
            events += [e for e in map(json.loads, (R.read_text(os.path.join(paths.journal, n)) or "").splitlines())
                       if e.get("t", 0) >= since]
    facts = [f for f in W.read_record(paths.eyes) if f.get("r", f.get("err", 0)) >= since]
    checks, c = live_checks(unit_props(), R.stop_record(paths), events, facts, int(clock()) - since)
    out("LIVE events since %s: %s" % (R.utc(since), " ".join("%s:%d" % kv for kv in sorted(c.items()))))
    for e in events:
        if e["k"] in ("start", "hold", "unhold", "stop", "error", "result", "fill", "settle", "reading", "command", "slow"):
            out("LIVE event %s" % L.scrub(json.dumps(e, sort_keys=True, ensure_ascii=False))[:500])
    out("LIVE failures of its eyes by source: %s" % dict(collections.Counter(f["src"].split()[0] for f in facts if
                                                                             "err" in f)))
    return 0 if R.print_checks("G-LIVE", checks) else 4


def mode_serve(paths=P, world=None, clock=time.time, sleep=time.sleep, until=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if world is None:
        at_home()
        signal.signal(signal.SIGTERM, _term)
        assert R.proved(paths, code_sha()), "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts"), "BLOCKED: no state of the unit's"
    u = (world or Reach(paths)).unit(paths, clock, sleep)
    try:
        rc = u.run(until)
    except Exception:
        u.j.write("error", trace=L.scrub(traceback.format_exc()[-2000:]))
        u.report("WX2: ошибка в работе — systemd запустит его снова через минуту; купленное держится.")
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: WX1's own world, the venue behind it over loopback, the Boss at a real terminal ------------------

T_NAMES = ["APPROVE_METADATA", "APPROVE_UNITS", "FakeTty", "on_terminal", "_Fake", "fake_server", "_relayer",
           "_tx_handler", "test_env"]


class Sky(W.World):
    """WX1's world - London and New York on 2026-12-24, their reports, their documents and a script's asks - and the
    venue behind it: the CLOB as its client meets it over loopback, orders matched against the script's asks and
    seen on chain four seconds later; the geoblock, the chain's reads, the redeemer; Telegram in process. `fate`
    holds what becomes of the next orders: lost, failed, over, delayed, thin - three
    shares left of what the book showed - or a refusal's (status, words)."""

    def __init__(self, t, session, wallet, cash=60 * ONE, chat=777003):
        super().__init__(t)
        self.session, self.wallet, self.chat, self.cash, self.chain_cash = session.lower(), wallet, chat, cash, cash
        self.pos, self.taken, self.later, self.fate = collections.Counter(), collections.Counter(), [], []
        self.orders, self.trades, self.creds, self.bids, self.names = {}, [], {}, {}, {}
        self.posted, self.sent, self.updates, self.on_send = [], [], [], []
        self.blocked = self.closed_only = self.deaf = self.dead_chain = self.tg_down = False
        self.redeems, self.max_, self.skew, self.tick, self.mine_s, self.agents = True, True, 0, "0.01", 4, set()
        self.paths, self.view = collections.Counter(), None      # the CLOB's requests; its view of the cash, where stale

    # the market's side: numeric V2 ids for WX1's names, the script's asks less what was taken

    def tok(self, name):
        city, i, o = name.split("-")
        n = str((2 << 248) | ((1 if city == "london" else 2) << 200) | (int(i) << 120) | int(o))
        self.names[n] = name
        return n

    @staticmethod
    def cid(tok):
        return "0x%062x00" % (int(tok) >> 8)

    def document(self, city):
        d = super().document(city)
        for m in d["markets"]:
            ids = [self.tok(x) for x in json.loads(m["clobTokenIds"])]
            m.update(clobTokenIds=json.dumps(ids), positionIds=ids, version="v2", conditionId=self.cid(ids[0]), negRisk=True)
        return d

    def asks_of(self, tok):
        rows = [("0.95", "100")]
        for who, t0, t1, a in self.script:
            if who == self.names.get(tok) and t0 <= self.t < t1:
                rows = list(map(tuple, a)) + rows
        left = [(W.micro(p), W.micro(z) - self.taken[tok, W.micro(p)]) for p, z in rows]
        return sorted((p, z) for p, z in left if z > 0)

    def ask(self, host, path, body=None):
        if host != "clob" or any(h == host and a <= self.t < b for h, a, b, _w in self.down):
            return super().ask(host, path, body)
        self.asked.append((self.t, host, path))
        self.mine()
        rows = []
        for x in json.loads(body):
            tok = x["token_id"]
            rows.append({"asset_id": tok, "market": self.cid(tok), "tick_size": self.tick, "min_order_size": "5",
                         "neg_risk": True, "hash": "", "bids": [{"price": p, "size": "50"} for p in
                                                                self.bids.get(self.names.get(tok), [])],
                         "asks": [{"price": dec(p), "size": dec(z)} for p, z in self.asks_of(tok)[::-1]]})
        return json.dumps(rows).encode()

    # the chain

    def mine(self):
        """What was matched mine_s ago reaches the chain; a market closed half an hour pays what it owes."""
        for item in [x for x in self.later if x[0] <= self.t]:
            self.later.remove(item)
            self.pos[item[1]] += item[2]
            self.chain_cash -= item[3]
        if self.redeems:
            for tok in [x for x, n in self.pos.items() if n > 0]:
                city, i, o = self.names[tok].split("-")
                over = utc_of("2026-12-25 00:00:00") if city == "london" else utc_of("2026-12-25 05:00:00")
                if self.t >= over + 5400:
                    won = (int(i) == (3 if city == "london" else 0)) == (o == "0")
                    self.cash += self.pos[tok] * won
                    self.chain_cash += self.pos[tok] * won
                    self.pos[tok] = 0

    def h_rpc(self, _st, _method, _path, _q, body, _h):
        self.mine()
        d, sel = body["params"][0]["data"], body["params"][0]["data"][2:10]
        if self.dead_chain:
            return 200, {"jsonrpc": "2.0", "id": 1, "error": {"code": -32000, "message": "no"}}
        v = {L.SEL["balanceOf"]: self.chain_cash, L.SEL["allowance"]: 2 ** 256 - 1 if self.max_ else 5 * ONE,
             L.SEL["isApprovedForAll"]: int(self.redeems)}.get(sel)
        if sel == BALANCE_OF:
            v = self.pos[str(int(d[74:138], 16))]
        return 200, {"jsonrpc": "2.0", "id": 1, "result": "0x%064x" % v}

    def h_geo(self, *_a):
        return 200, {"blocked": self.blocked, "country": "PL" if self.blocked else "SE", "ip": "203.0.113.9", "region": "AB"}

    def h_relayer(self, _st, _method, _path, q, _body, _h):
        return 200, {"deployed": q.get("address", "").lower() == self.wallet.lower()}

    # the CLOB

    def h_clob(self, st, method, path, q, body, h):
        self.mine()
        self.agents.add(h.get("User-Agent"))
        self.paths[path.split("/")[1]] += 1
        if path == "/time":
            return 200, int(self.t + self.skew)
        if path in ("/auth/api-key", "/auth/derive-api-key"):
            addr = (h.get("POLY_ADDRESS") or "").lower()
            self.creds.setdefault(addr, {"apiKey": "k-%d" % len(self.creds), "passphrase": "pp", "secret":
                                         base64.urlsafe_b64encode(os.urandom(32)).decode()})
            return 200, self.creds[addr]
        if path.startswith("/markets-by-token/"):
            return 200, {"condition_id": self.cid(path.rsplit("/", 1)[1])}
        if path.startswith("/clob-markets/"):
            tok = int(path.rsplit("/", 1)[1][2:64], 16) << 8
            return 200, {"nr": True, "mts": self.tick, "fd": {"r": 0.01, "e": 1}, "t": [{"t": str(tok)}, {"t": str(tok + 1)}]}
        cred = self.creds.get((h.get("POLY_ADDRESS") or "").lower())
        if self.deaf or not cred or h.get("POLY_API_KEY") != cred["apiKey"] or h["POLY_ADDRESS"].lower() != self.session:
            return 401, {"error": "Unauthorized/Invalid api key"}
        if path == "/auth/api-keys":
            return 200, {"apiKeys": [cred["apiKey"]]}
        if path == "/balance-allowance/update":
            self.view = None
            return 200, b""
        if path == "/auth/ban-status/closed-only":
            return 200, {"closed_only": self.closed_only}
        if path == "/order" and method == "POST":
            return self.order(body, cred)
        if method == "DELETE":
            mine = [x for x, o in self.orders.items() if o["status"] == "LIVE"]
            done = mine if path == "/cancel-all" else [x for x in [body["orderID"]] if x in mine]
            for x in done:
                self.orders[x]["status"] = "CANCELED"
            return 200, {"canceled": done, "not_canceled": {}}
        if path == "/data/wallet-open-orders":
            return 200, {"data": [{"id": x, "market": self.cid(o["tok"]), "asset_id": o["tok"], "owner": cred["apiKey"],
                                   "maker_address": self.wallet, "signer_address": self.session, "side": "BUY",
                                   "price": o["price"], "original_size": o["size"], "size_matched": "0", "outcome": "Yes",
                                   "order_type": "GTC", "status": "LIVE", "created_at": int(self.t), "expiration": "0"}
                                  for x, o in self.orders.items() if o["status"] == "LIVE"], "next_cursor": ""}
        if path == "/data/trades":
            return 200, {"data": [t for t in self.trades if t["market"] == q.get("market") and t["match_time"] >= int(
                q.get("after") or 0)], "next_cursor": "LTE="}
        return 404, {"error": "no such path %s %s" % (method, path)}

    def order(self, body, cred):
        """An order as the venue takes it: its form, its minima, the wallet's money, then the book of its instant."""
        o, tok = body["order"], body["order"]["tokenId"]
        assert body["owner"] == cred["apiKey"] and o["maker"] == self.wallet == o["signer"] and o["signatureType"] == 3 and \
            o["side"] == "BUY" and tok in self.names and len(o["signature"]) > 132, o
        ma, ta, oid = int(o["makerAmount"]), int(o["takerAmount"]), "0x%064x" % (len(self.orders) + 1)
        self.posted.append((self.t, self.names[tok], body["orderType"], ma, ta))
        if body["orderType"] == "GTC":
            assert body.get("postOnly") is True
            if self.asks_of(tok) and ma * ONE // ta >= self.asks_of(tok)[0][0]:
                return 400, {"error": "invalid post-only order: order crosses book"}
            self.orders[oid] = {"tok": tok, "price": dec(ma * ONE // ta), "size": dec(ta), "status": "LIVE"}
            return 200, {"success": True, "errorMsg": "", "orderID": oid, "status": "live", "makingAmount": "",
                         "takingAmount": "", "tradeIDs": [], "transactionsHashes": []}
        fate = self.fate.pop(0) if self.fate else None
        if isinstance(fate, tuple):
            return fate[0], fate[1]
        if ma < DOLLAR:
            return 400, {"error": "invalid amount for a marketable BUY order ($%s), min size: $1" % dec(ma)}
        if ma % CENT or ta % 10:
            return 400, {"error": "invalid amounts, the market buy orders maker amount supports a max accuracy of 2 decimals"}
        if ta < 5 * ONE:
            return 400, {"error": "order is invalid. Size (%s) lower than the minimum: 5" % dec(ta)}
        if ma > (self.cash if self.view is None else self.view):
            return 400, {"error": "not enough balance / allowance: the balance is not enough"}
        spent = got = 0
        for p, z in [(p, min(z, 3 * ONE)) for p, z in self.asks_of(tok)[:1]] if fate == "thin" else self.asks_of(tok):
            n = min(z, (ma - spent) * ONE // p)
            if p * ta > ma * ONE + ta or n <= 0:      # dearer than the order's own price
                break
            self.taken[tok, p] += n
            spent, got = spent + n * p // ONE, got + n
        if not got:
            return 400, {"error": "no orders found to match with FAK order. FAK orders are partially filled or killed if no "
                                  "match is found."}
        m = Fr(spent, got)
        fee = int(Fr(str(self.fee)) * got * m * (1 - m))
        self.orders[oid] = {"tok": tok, "status": "MATCHED"}
        self.trades.append({"id": "t%d" % len(self.trades), "market": self.cid(tok), "asset_id": tok, "owner": cred["apiKey"],
                            "maker_address": self.wallet, "taker_order_id": oid, "side": "BUY", "trader_side": "TAKER",
                            "price": dec(int(m)), "size": dec(got), "outcome": "Yes", "status": "FAILED" if fate == "failed"
                            else "MATCHED", "fee_rate_bps": "0", "bucket_index": 0, "transaction_hash": "0x" + "7" * 64,
                            "maker_orders": [], "match_time": int(self.t), "last_update": int(self.t)})
        if fate != "failed":
            self.cash -= spent + fee
            self.later.append((self.t + self.mine_s, tok, got, spent + fee))
        if fate == "lost":
            return 500, {"error": "could not run the execution"}
        return 200, {"success": True, "errorMsg": "", "orderID": oid, "status": "delayed" if fate == "delayed" else "matched",
                     "makingAmount": "" if fate == "delayed" else dec(spent * 2 if fate == "over" else spent),
                     "takingAmount": "" if fate == "delayed" else dec(got), "tradeIDs": ["t"], "transactionsHashes": []}

    # Telegram

    def telegram(self, _method, _host, path, _headers, body, timeout=None):
        q, name = json.loads(body), path.rsplit("/", 1)[1]
        if self.tg_down:
            raise OSError("down")
        got = True
        if name == "getMe":
            got = {"id": 7, "is_bot": True, "username": "wx2_test_bot"}
        elif name == "sendMessage":
            assert q["chat_id"] == self.chat and q["reply_markup"] == M.KEYBOARD and 0 < len(q["text"]) <= 4000
            self.sent.append((self.t, q["text"], q["disable_notification"]))
            for rule in [x for x in self.on_send if x[0] in q["text"]]:
                self.on_send.remove(rule)
                self.press(rule[1])
        else:
            got = [u for u in self.updates if u["update_id"] >= (q.get("offset") or 0)]
        return 200, {}, json.dumps({"ok": True, "result": got}).encode(), None, 1

    def press(self, text, chat=None):
        self.updates.append({"update_id": 100 + len(self.updates), "message": {"chat": {
            "id": chat or self.chat, "type": "private"}, "text": text}})


utc_of = W.utc


class Stage(Reach):
    """The modes' reach over a stand-in: the venue's own client on loopback, WX1's eyes and Telegram in process."""

    def __init__(self, paths, sky, k, key_hex, acct, base, model):
        self.loop = asyncio.new_event_loop()
        self.do = self.loop.run_until_complete
        cfg = k.dataclasses.replace(k.PRODUCTION._config, clob_url=base + "/clob", relayer_url=base + "/relayer",
                                    rpc_url=base + "/rpc")
        env = k._create_environment(name="wx2-selftest", config=cfg)
        self.net = L.Net({x: base + "/" + x for x in ("geo", "clob", "rpc")})
        self.venue = self.do(Venue.open(k, env, key_hex, acct))
        self.chain = Chain(self.net, acct["wallet"])
        self.eyes = Eyes(paths.eyes, sky, sky.clock, sky.sleep, model)
        self.tg = R.Tg(sky.telegram, "123456789:" + "A" * 35, sky.chat)
        self.again = lambda p: Stage(p, sky, k, key_hex, acct, base, model)


def test_paths(root):
    p = Paths(root + "/etc", root + "/var")
    for d in (root, p.etc, p.var):
        os.makedirs(d, mode=0o700, exist_ok=True)
    return p


def at(text):
    return utc_of("2026-12-" + text)


def script_of(rows):
    return [(n, at(a), at(b), x) for n, a, b, x in rows]


SCRIPT = [                               # WX1's own script of asks, each one's fate known
    ("london-9-1", "24 15:00:00", "24 16:30:00", [("0.6", "10")]),         # stands as the window opens
    ("london-3-0", "24 17:00:02", "24 17:03:02", [("0.7", "4"), ("0.72", "20"), ("0.9", "50")]),
    ("london-7-1", "24 17:10:00", "24 17:20:00", [("0.5", "4.9")]),        # under five shares
    ("london-8-1", "24 17:30:00", "24 17:40:00", [("0.02", "30"), ("0.5", "30")]),     # under the least price
    ("london-1-0", "24 17:50:00", "24 17:55:00", [("0.5", "10")]),         # over its odds
    ("london-5-1", "24 18:00:02", "24 18:00:07", [("0.4", "50")]),         # gone a read later
    ("london-4-1", "24 19:00:02", "24 19:30:00", [("0.55", "10")]),        # the books refused then
    ("london-6-1", "24 20:59:00", "24 21:02:00", [("0.6", "10")]),
    ("london-2-1", "24 23:59:52", "25 00:10:00", [("0.3", "10")]),         # the day all but over
    ("nyc-3-0", "24 23:30:02", "24 23:40:00", [("0.8", "10")]),            # lost to the last reading
    ("nyc-0-0", "24 23:00:00", "25 05:00:00", [("0.09", "50")])]           # bought on it, a dollar's worth


def test_day(build, ok):
    """The unit's own loop from 14:50 UTC on 2026-12-24 to 12:02 the next day, a start in the middle, over asks whose fate
    is known, the venue's own client on loopback: what it buys, what it writes, what it says and what it earns."""
    paths, sky, stage = build("day", "24 14:50:00")
    sky.script = script_of(SCRIPT)
    sky.down = [("clob", at("24 19:00:07"), at("24 19:00:40"), "HTTP 429"),
                ("awc", at("24 20:00:00"), at("24 20:20:00"), "HTTP 502"),
                ("awc", at("25 01:00:00"), at("25 04:00:00"), "HTTP 502"),
                ("tg", at("25 01:00:00"), at("25 04:00:00"), "HTTP 503")]
    ok(mode_serve(paths, stage, sky.clock, sky.sleep, until=at("24 21:00:00")) == 0, "a run ended by its clock")
    sky.t += 30
    stage.eyes = Eyes(paths.eyes, sky, sky.clock, sky.sleep, stage.eyes.model)
    sky.press("Статус")
    sky.press("Стоп", chat=5)                          # another chat's
    u = stage.unit(paths, sky.clock, sky.sleep)
    ok(len(u.orders) == 5 and sorted(u.eyes.events) == [11, 12], "a start takes up its orders and its events")
    rc = u.run(until=at("25 12:02:00"))
    got = {"%s-%d-%d" % ("london" if o["s"] == "EGLC" else "nyc", o["i"], o["o"]): o for o in u.bought()}
    ok(rc == 0 and sorted(got) == ["london-2-1", "london-3-0", "london-4-1", "london-5-1", "london-6-1", "london-9-1",
                                   "nyc-0-0", "nyc-3-0"], "what it buys: the rule's, each at the read that shows it")
    ok([got[x]["t"] for x in ("london-9-1", "london-3-0", "london-5-1", "london-4-1", "london-6-1", "nyc-3-0",
                              "london-2-1")] == [at(x) for x in ("24 16:00:00", "24 17:00:05", "24 18:00:05",
                                                                 "24 19:00:05", "24 20:59:00", "24 23:30:05",
                                                                 "24 23:59:55")], "and when")
    x = got["london-3-0"]
    ok((x["limit"], x["usd"], x["fill"], x["cost"], x["there"], x["what"]) == (
        720000, 7120000, 10 * ONE, 7120000, 24 * ONE, "filled") and x["offer"] == [["0.7", "4"], ["0.72", "20"], ["0.9", "50"]],
       "ten shares through two asks at their cost, what stood written beside it")
    x = got["nyc-0-0"]
    ok((x["usd"], x["cost"]) == (1000000, 999999) and x["fill"] == 11111111 and x["t"] >= at("25 04:51:00") + 260,
       "a dollar's worth where ten shares cost less, on the reading that made it")
    ok(all(o.get("confirmed") and "value" in o and o.get("paid") for o in u.bought()) and
       [got[k]["value"] for k in sorted(got)] == ["1", "1", "1", "1", "1", "1", "1", "0"],
       "each seen on chain, answered and paid")
    earned = sum(back_of(o) - paid_for(o) for o in u.bought())
    ok(abs(sky.chain_cash - 60 * ONE - earned) < 20 and u.cash == sky.chain_cash and u.money()["open"] == 0,
       "its own books are the wallet's, to a hundred-thousandth: %s" % signed(earned))
    texts = [x for _t, x, _s in sky.sent]
    ok(sum(x.startswith("WX2 запущен") for x in texts) == 2 and sum("сводка на" in x for x in texts) == 3 and
       all(s for _t, x, s in sky.sent if "сводка на" in x), "a start told, three digests a day without a sound")
    ok(any("Сейчас следит за городами: Лондон, Нью-Йорк" in x for x in texts) and not u.stop_reason,
       "«Статус» answered, a stranger's «Стоп» not")
    ok("Лондон 24.12, минимум 3°C — «да»: 10 шт. по 0,71 $ → +2,86 $" in u.trades_text() and
       "рассчитано 8: выиграли 7, проиграли 1" in u.trades_text(), "«Сделки» names a purchase as he reads it")
    st = u.status_text()
    ok("Рассчитано 8: выиграли 7, проиграли 1, итог %s $" % signed(earned) in st and "Ждут расчёта: 0" in st and
       "готово дней: 1, следующая — после 14" in st, "«Статус»: the money, the open and the reading")
    facts = list(W.read_record(paths.eyes))
    ok(sum("r" in f for f in facts) > 1000 and {f["src"].split()[0] for f in facts if "err" in f} == {
        "books", "awc", "tg", "history"}, "its eyes' record in WX1's own form, every failure in it")
    ok(sky.agents == {UA} and not {"markets-by-token", "clob-markets", "tick-size", "neg-risk", "fee-rate"} & set(
        sky.paths), "every request of the client under this unit's agent; none between the books and the order")
    ok(mode_status(paths) == 0, "its record told in counts")
    ok(all((R.load_json(paths.state) or {}).get(x) is not None for x in ("start_ts", "tg_offset", "digest_slot", "reading"))
       and not (R.load_json(paths.state) or {}).get("held"), "its state: nothing held once all is answered")


ASK = "london-3-0"                       # one ask that stands from 17:00:02 to 18:30, ten times under its odds


def test_orders(build, ok):
    """An order's every answer, one a scene, a read a second: what becomes of the side, the market and the unit."""
    def scene(name, fate, to, rows=((ASK, "0.5", "50"),), t="24 16:58:00", **kw):
        paths, sky, stage = build("o-" + name, t, **kw)
        sky.script, sky.fate = [(n, at("24 17:00:02"), at("24 20:30:00"), [(p, z)]) for n, p, z in rows], list(fate)
        u = stage.unit(paths, sky.clock, sky.sleep)
        return u, sky, u.run(until=at(to)), [o for o in u.orders.values()]

    def whats(orders):
        return [(o.get("what"), o["status"], o.get("fill", 0) // ONE) for o in orders]
    u, sky, rc, os_ = scene("lost", ["lost"], "24 17:05:00")
    ok(whats(os_) == [("unknown", "filled", 10)] and os_[0]["cost"] == 5 * ONE and os_[0]["confirmed"] and len(sky.posted) == 1,
       "an answer lost and the order taken: its shares found on chain, the side never bought again")
    u, sky, rc, os_ = scene("gone", [(500, {"error": "x"})], "24 17:20:00")
    ok(whats(os_) == [("unknown", "none", 0), ("filled", "filled", 10)] and os_[1]["t"] - os_[0]["t"] > LOST_S,
       "an answer lost and the order not taken: nothing on chain, and the side bought once that is known")
    u, sky, rc, os_ = scene("late", ["delayed"], "24 17:05:00")
    ok(whats(os_) == [("unknown", "filled", 10)] and len(sky.posted) == 1, "a delayed answer read by the shares on chain")
    u, sky, rc, os_ = scene("failed", ["failed"], "24 17:20:00")
    ok(whats(os_) == [("filled", "none", 0), ("filled", "filled", 10)] and u.money()["open"] == paid_for(os_[1]),
       "a purchase whose trade failed taken off its books, the side bought after")
    u, sky, rc, os_ = scene("thin", ["thin"], "24 17:05:00")
    ok([o["fill"] for o in os_] == [3 * ONE, 7 * ONE] and [o["want"] for o in os_] == [10 * ONE, 7 * ONE],
       "three shares where ten were asked: the seven others at the next read, ten a side in all")
    paths, sky, stage = build("o-once", "24 16:58:00")
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "6")]), (ASK, at("24 17:02:00"), at("24 20:30:00"),
                                                                             [("0.6", "50")])]
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 17:05:00"))
    ok([o["fill"] for o in u.bought()] == [6 * ONE] and not u.hour["not:cash"],
       "a side of which five shares or more are bought is not bought again")
    u, sky, rc, os_ = scene("none", [(400, {"error": "no orders found to match with FAK order. FAK orders are partially "
                                            "filled or killed if no match is found."})] * 3, "24 17:05:00")
    ok([o["what"] for o in os_] == ["none"] * 3 + ["filled"] and [round(b["t"] - a["t"]) for a, b in zip(os_, os_[1:])] ==
       [1, 2, 5], "an order that met nothing sent again at the next read, then after 2 and 5 s")
    u, sky, rc, os_ = scene("venue", [(425, {"error": "service restarting"}), (503, {"error": "x", "code": "post_only_mode"})],
                            "24 17:40:00")
    holds = [x for _t, x, _s in sky.sent if "пауза" in x]
    ok([o["what"] for o in os_] == ["venue", "venue", "filled"] and len(holds) == 4 and all(
        REFUSED_S <= b["t"] - a["t"] <= REFUSED_S + LEDGER_S + 5 for a, b in zip(os_, os_[1:])) and all(
        s for _t, x, s in sky.sent if "пауза" in x) and HELD["VENUE"] in holds[0] and "снята" in holds[1],
       "the venue restarting or for resting orders alone: a hold of fifteen minutes each, told without a sound")
    four = [("london-%d-1" % i, "0.5", "50") for i in (4, 5, 6, 7)]
    u, sky, rc, os_ = scene("refused", [(400, {"error": "a new rule"})] * 3, "24 17:30:00", four)
    ok([o["what"] for o in os_] == ["refused"] * 3 + ["filled"] * 4 and os_[3]["t"] - os_[2]["t"] >= REFUSED_S and any(
        "a new rule" in x and HELD["REFUSED"] in x for _t, x, _s in sky.sent),
       "refused in three markets running: a hold of fifteen minutes, its words told, then all four bought")
    u, sky, rc, os_ = scene("market", [(400, {"error": "a new rule"})], "24 17:16:00", four[:1])
    ok([o["what"] for o in os_] == ["refused", "filled"] and os_[1]["t"] - os_[0]["t"] >= MARKET_REFUSED_S and not any(
        "пауза" in x for _t, x, _s in sky.sent), "refused in one market: that market waits, the unit does not")
    u, sky, rc, os_ = scene("auth", [(401, {"error": "Unauthorized/Invalid api key"})] * 3, "24 17:20:00")
    ok([o["what"] for o in os_] == ["auth"] * 3 + ["filled"] and any(HELD["AUTH"] in x for _t, x, _s in sky.sent) and
       os_[3]["t"] - os_[2]["t"] >= REFUSED_S, "the key refused three times running: a hold, ended by a read it answers")
    u, sky, rc, os_ = scene("over", ["over"], "24 17:20:00")
    ok(rc == 3 and u.stop_reason == ENDS["FAULT"] and len(sky.posted) == 1 and R.stop_record(u.paths)["reason"] == "FAULT",
       "a fill dearer than its order's own terms: a stop")
    u, sky, rc, os_ = scene("cash", [], "24 17:10:00", four, cash=int(8.1 * ONE))
    ok([(o["usd"], o["fill"]) for o in os_] == [(5 * ONE, 10 * ONE), (3040000, 6080000)] and u.hour["not:cash"] > 5 and
       sum("не хватает денег" in x for _t, x, _s in sky.sent) == 1 and not u.st.get("hold"),
       "a wallet of 8.10: ten shares, then what the rest buys with its fee, then nothing, told once a day")
    paths, sky, stage = build("o-view", "24 16:58:00")
    sky.script, sky.view = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])], ONE
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 17:05:00"))
    ok([(o["what"], round(o["t"] - at("24 17:00:02"))) for o in u.orders.values()] == [("cash", 0), ("filled", 60)],
       "the venue's view of the cash behind the chain: read again, and the side bought a minute on")
    u, sky, rc, os_ = scene("cents", [], "24 17:10:00", [(ASK, "0.06", "5"), ("london-4-1", "0.07", "400")])
    ok([(o["usd"], o["fill"] // 1000) for o in os_] == [(ONE, 5000), (ONE, 14285)] and os_[0]["cost"] == 300000 and
       rc == 0, "a dollar asked where ten shares cost less: five shares that stand, or a dollar's worth")
    paths, sky, stage = build("o-crash", "24 16:58:00")
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])]
    u = stage.unit(paths, sky.clock, sky.sleep)
    u.run(until=at("24 16:59:00"))
    say, u.answer = u.answer, lambda *_a: 1 / 0
    try:
        u.run(until=at("24 17:01:00"))
    except ZeroDivisionError:
        pass
    u = stage.unit(paths, sky.clock, sky.sleep)
    ok([o["status"] for o in u.orders.values()] == ["sent"], "ended between an order and its answer: the order is on file")
    u.run(until=at("24 17:05:00"))
    ok([(o["status"], o["fill"]) for o in u.orders.values()] == [("filled", 10 * ONE)] and len(sky.posted) == 1 and say,
       "and the next start finds its shares, and buys no more")


def test_states(build, ok):
    """Each state that ends by itself begun and ended, each stop, and the two readings, over a purchase that waits."""
    def scene(name, t="24 16:58:00", ask=True, **kw):
        paths, sky, stage = build("s-" + name, t, **kw)
        sky.script = [(ASK, at("24 18:00:02"), at("24 20:30:00"), [("0.5", "50")])] if ask else []
        return paths, sky, stage.unit(paths, sky.clock, sky.sleep), stage

    def texts(sky, x):
        return [v for _t, v, _s in sky.sent if x in v]

    def held(u, sky, reason, end, buys=1):
        """The hold told once and lifted once; nothing bought in it."""
        ok(len(texts(sky, "пауза: " + HELD[reason])) == 1 and len(texts(sky, "пауза снята")) == 1 and not u.st.get("hold") and
           len(u.bought()) == buys and all(o["t"] >= at(end) for o in u.bought()), "a hold begun and ended: " + reason)
    p, sky, u, _s = scene("closed")
    sky.closed_only = True
    u.run(until=at("24 18:10:00"))
    ok(u.st["hold"]["reason"] == "CLOSED" and not u.bought(), "closed-only: held through its ask")
    sky.closed_only = False
    u.run(until=at("24 18:40:00"))
    held(u, sky, "CLOSED", "24 18:10:00")
    p, sky, u, _s = scene("clock")
    sky.skew = 30
    u.run(until=at("24 18:10:00"))
    sky.skew = 0
    u.run(until=at("24 18:40:00"))
    held(u, sky, "CLOCK", "24 18:10:00")
    p, sky, u, _s = scene("chain")
    u.run(until=at("24 17:00:00"))
    sky.dead_chain = True
    u.run(until=at("24 18:10:00"))
    sky.dead_chain = False
    u.run(until=at("24 18:20:00"))
    held(u, sky, "READ", "24 18:10:00")
    p, sky, u, _s = scene("unread")
    sky.dead_chain = True
    u.run(until=at("24 17:05:00"))
    sky.dead_chain = False
    sky.script = [(ASK, at("24 16:58:00"), at("24 20:30:00"), [("0.5", "50")])]
    st = _s.again(p)
    sky.dead_chain, u = True, st.unit(p, sky.clock, sky.sleep)
    u.run(until=at("24 17:09:00"))
    ok(not sky.posted and u.hour["wallet"] > 100 and not texts(sky, "не хватает денег"),
       "a wallet not read since the start: nothing bought, and not told as a wallet without money")
    p, sky, u, _s = scene("books")
    sky.down = [("clob", at("24 17:00:00"), at("24 18:10:00"), "HTTP 429")]
    u.run(until=at("24 17:30:00"))
    sky.press("Статус")
    u.run(until=at("24 18:05:00"))
    ok(len(texts(sky, "Пауза с ")) >= 1 and sky.t - u.read_t <= LEDGER_S + 1 and sky.t - u.eyes.fresh <= CENTRE_S + EYES_S,
       "held, it goes on reading the wallet, the reports and his commands")
    u.run(until=at("24 18:20:00"))
    held(u, sky, "READ", "24 18:10:00")
    ok(sum(x[1] == "clob" for x in sky.asked) < 900, "the venue's refusals waited out, a minute at most: %d requests" %
       sum(x[1] == "clob" for x in sky.asked))
    p, sky, u, _s = scene("disk")
    was, globals()["DISK_FLOOR"] = DISK_FLOOR, 1 << 60
    u.run(until=at("24 18:10:00"))
    n = len(sky.asked)
    globals()["DISK_FLOOR"] = was
    u.run(until=at("24 18:20:00"))
    held(u, sky, "DISK", "24 18:10:00")
    ok(n < 40, "without room it reads and writes nothing of the markets")
    p, sky, u, _s = scene("blind")
    sky.down = [(h, at("24 17:30:00"), at("24 18:20:00"), "HTTP 502") for h in ("awc", "tg")]
    u.run(until=at("24 18:30:00"))
    ok([o["t"] >= at("24 18:20:00") for o in u.bought()] == [True] and not texts(sky, "пауза"),
       "the weather centre silent: nothing bought until it is read again, and no hold")
    p, sky, u, _s = scene("gap")
    sky.down = [(h, at("24 17:00:00"), at("24 18:41:00"), "HTTP 502") for h in ("awc", "tg")]
    u.run(until=at("24 18:45:00"))
    ok([(o["ob"], o["t"] <= at("24 18:42:30")) for o in u.bought()] == [(at("24 18:20:00"), True)],
       "after a gap longer than a reply holds, nothing on the odds of before it: the histories first")
    p, sky, u, _s = scene("lag")
    sky.mine_s = 4500
    u.run(until=at("24 19:05:00"))
    ok(u.st["hold"]["reason"] == "UNCONFIRMED" and len(u.bought()) == 1 and not u.bought()[0].get("confirmed"),
       "shares not on chain an hour after: held")
    u.run(until=at("24 19:20:00"))
    ok(not u.st.get("hold") and u.bought()[0].get("confirmed") and len(sky.posted) == 1, "and lifted once they are")
    p, sky, u, st = scene("geo")
    sky.blocked = True
    ok(u.run(until=at("24 18:10:00")) == 3 and R.stop_record(p)["reason"] == "GEO" and texts(sky, ENDS["GEO"]) and
       not sky.posted, "a geoblock read of blocked: a stop before any order")
    ok(mode_serve(p, st, sky.clock, sky.sleep) == 3, "and the next start refused at once")
    p, sky, u, st = scene("button")
    u.run(until=at("24 18:05:00"))
    sky.press("Стоп")
    rc = u.run(until=at("24 18:10:00"))
    rec = R.stop_record(p)
    ok(rc == 3 and (rec["reason"], rec["resting"]) == ("Стоп", 0) and sky.t < at("24 18:05:30") and texts(sky, "остановлен") and
       "Ждут расчёта: 1" in texts(sky, "остановлен")[0], "«Стоп»: within the poll's seconds, what waits named")
    sky.press("Стоп")                    # pressed twice
    n = len(sky.sent)
    ok(mode_serve(p, st, sky.clock, sky.sleep) == 3 and len(sky.sent) == n, "a start under its record: exit 3, not a word")
    ok(clear_stop(p, u.tg) == 0 and R.stop_record(p) is None and os.listdir(p.stops) == ["1-stop.json"], "the stop cleared")
    u = st.unit(p, sky.clock, sky.sleep)
    ok(u.run(until=at("25 12:10:00")) == 0 and [o["value"] for o in u.bought()] == ["1"] and not u.stop_reason,
       "and the button that made it is not read again; the purchase held to its end")
    p, sky, u, _s = scene("term")
    u.run(until=at("24 17:00:00"))
    TERM[0] = True
    ok(u.run(until=at("24 18:10:00")) == 0 and texts(sky, "выключен на хосте"), "systemd's stop: told, exit 0")
    TERM[0] = False
    p, sky, u, _s = scene("mute")
    sky.tg_down = True
    ok(u.run(until=at("24 18:10:00")) == 0 and len(u.bought()) == 1 and not sky.sent, "Telegram silent: it trades on")
    p, sky, u, _s = scene("spin")
    n = [0]

    def raising():
        n[0] += 1
        assert n[0] < 99, "SELFTEST FAIL: a state met at every turn spins the loop"
        raise Wait("READ")
    u.turn = raising
    u.run(until=sky.t + 10)
    ok(n[0] == 10, "a state met at every turn: a turn a second all the same")
    p, sky, u, _s = scene("fee")
    sky.fee = 0.05
    ok(u.run(until=at("24 18:10:00")) == 0 and not sky.posted, "a market above the fee the rule was measured under: none")
    p, sky, u, _s = scene("unpaid")
    sky.redeems, globals()["BOOK_S"] = False, 5.0
    u.run(until=at("27 05:00:00"))
    globals()["BOOK_S"] = 1.0
    told = [(R.utc(t)[:13], s) for t, x, s in sky.sent if "Auto redeem" in x]
    ok(told == [("2026-12-26T04", False), ("2026-12-27T04", False)] and u.money()["unpaid"] == 10 * ONE and
       "ещё не зачислено: 10,00 $" in u.status_text(), "a won position unpaid a day: a reminder a morning, with a sound")
    p, sky, u, _s = scene("key")
    R.write_atomic(p.account, json.dumps(dict(R.load_json(p.account), valid_until=int(sky.t) + 9 * 86400 + 3600)).encode())
    u.run(until=at("24 18:10:00"))
    ok(len(texts(sky, "кончается через 9 дн")) == 1, "the key's last days told once a day")


def past(n, price, value, day0=datetime.date(2026, 12, 1), buys=5, size=10, odd=0, name="p"):
    """A record of n dates, `buys` settled purchases each, bought at `price`, the last `odd` of a date's at the other
    value: the lines of orders.jsonl."""
    rows = []
    for k in range(n):
        d = day0 + datetime.timedelta(k)
        for j in range(buys):
            v = value if j < buys - odd else {"1": "0", "0": "1"}[value]
            rows.append({"coid": "%s%d-%d" % (name, k, j), "kind": "rule", "e": 100 + k, "i": j, "o": 0, "s": "EGLC", "f": False,
                         "lo": j, "hi": j, "day": d.isoformat(), "slug": "x", "tok": "1", "cid": "c", "rate": "0.01",
                         "limit": price, "px": price, "usd": price * size, "fill": size * ONE, "cost": price * size, "t": 1.0, "what":
                         "filled", "status": "filled", "confirmed": True, "value": v, "settled": 2.0, "paid": True})
    return rows


def test_reading(build, ok):
    """The loss limit and the reading by days, over records whose arithmetic is done by hand."""
    def scene(name, rows, t="24 16:58:00"):
        paths, sky, stage = build("r-" + name, t)
        with open(paths.orders, "w", encoding="utf-8") as fh:
            fh.write("".join(json.dumps(x) + "\n" for x in rows))
        return paths, sky, stage.unit(paths, sky.clock, sky.sleep)
    #   ten shares at 0.40 that lose cost 4.024 with the fee: five of them 20.12, four and one that wins 10.12
    p, sky, u = scene("loss", past(1, 400000, "0"))
    ok(u.run(until=at("24 17:10:00")) == 3 and R.stop_record(p)["reason"] == "LOSS" and u.money()["lost"] == Fr(20120000) and
       "предел убытка" in sky.sent[-1][1], "the settled loss of 20.12 at the limit of 20: a stop")
    p, sky, u = scene("near", past(1, 400000, "0", odd=1))
    ok(u.run(until=at("24 17:10:00")) == 0 and u.money()["lost"] == Fr(10120000), "10.12 is not")
    rows = past(14, 600000, "1") + past(1, 600000, "1", datetime.date(2026, 12, 15), buys=4, name="q")
    for k in range(14):                  # the dates' means apart, or their t is not defined
        rows[5 * k].update(cost=6000000 + 10000 * k)
    p, sky, u = scene("earn", rows)
    us = u.units()
    ok(len(us) == 14 and us[0][1] == (Fr(50) - 30 - Fr(5 * 24, 1000)) / 50, "a unit's mean, by hand: 0.3976 a share")
    ok(u.run(until=at("24 17:10:00")) == 0 and u.st["reading"]["verdict"] == "EARN" and u.st["reading"]["n"] == 14 and
       sum("проверка после 14 дней: EARN" in x for _t, x, _s in sky.sent) == 1, "fourteen dates earning: told once")
    u.orders.update((x["coid"], x) for x in past(8, 600000, "0", datetime.date(2026, 12, 15), name="z"))
    u.check()
    ok(sum("проверка после" in x for _t, x, _s in sky.sent) == 1 and u.st["reading"]["n"] == 14,
       "and a reading that answered is final, whatever the next dates bring")
    rows = [dict(x, cost=x["cost"] + 1000 * (x["e"] - 100)) for x in past(14, 100000, "0", buys=5, size=2)]
    p, sky, u = scene("noearn", rows)
    ok(u.money()["lost"] < 20 * ONE and u.run(until=at("24 17:10:00")) == 3 and R.stop_record(p)["reason"] == "NO EARN",
       "fourteen dates losing under the loss limit: NO EARN, a stop")
    rows = past(14, 500000, "1", odd=2)
    for k in range(14):
        rows[5 * k].update(value="01"[k % 2])
    p, sky, u = scene("open", rows)
    ok(u.run(until=at("24 17:10:00")) == 0 and u.st["reading"]["verdict"] == "UNDECIDABLE" and u.st["reading"]["n"] == 14 and
       any("решения пока нет" in x for _t, x, _s in sky.sent), "fourteen dates apart: no answer, told, and it goes on")
    rows = past(3, 600000, "1", buys=3)
    p, sky, u = scene("pool", rows)
    ok([d for d, _y in u.units()] == ["2026-12-02"], "dates pooled until they hold five purchases, a rest left waiting")
    u.orders["p0-0"].update(kind="prove", value="0")
    ok(u.units() == [("2026-12-02", Fr(3976, 10000))], "a prove's purchase in no unit")
    u.orders["p0-0"].update(kind="rule", value="1")
    u.orders["p1-0"].pop("value")
    ok(u.units() == [], "and none counted past a purchase not settled")
    u.orders["p1-0"]["value"] = "1/2"
    ok(u.units() == [("2026-12-02", Fr(3976, 10000))] and back_of(u.orders["p1-0"]) == 5 * ONE,
       "a market answered half to each side: five shares back of ten, counted in no unit")
    p, sky, u = scene("days", past(2, 600000, "1", datetime.date(2026, 12, 23)), "24 07:59:59")
    ok(u.units() == [] and day_over("2026-12-23") == at("24 08:00:00"), "a date is not over while its last station's is not")
    sky.t += 1
    ok([d for d, _y in u.units()] == ["2026-12-23"], "and is with it: Los Angeles's midnight")


def test_prove(build, ok):
    """G-PROVE with the Boss's button and without; G-READY's refusals; what a prove leaves to the unit."""
    def scene(name, t="24 16:30:00", **kw):
        paths, sky, stage = build("p-" + name, t, **kw)
        sky.script = [("london-4-1", at("24 15:00:00"), at("24 20:30:00"), [("0.45", "50")])]
        sky.bids = {"london-4-1": ["0.43"]}
        return paths, sky, stage
    p, sky, stage = scene("ready")
    ok(mode_ready(p, stage) == 4 and not sky.posted, "two events where ten are asked: G-READY FAIL")
    globals()["EVENTS_MIN"] = 2          # the stand-in's world has two
    p, sky, stage = scene("good")
    os.remove(p.state)
    sky.press("Стоп")                    # one from before this run
    sky.on_send = [("проверка кнопки", "Стоп")]
    n = mode_prove(p, stage, sky.clock, sky.sleep, drill_wait=600)
    rec = R.load_json(p.var + "/prove-1.json")
    ok(n == 0 and all(rec[g] for g in GATES) and rec["pass"], "G-PROVE PASS: %s" % {g: rec.get(g) for g in GATES})
    ok([x[2] for x in sky.posted] == ["GTC", "FAK", "FAK"] and sky.posted[1][3:] == (ONE, 100 * ONE) and
       (rec["buy"]["usd"], rec["buy"]["fill"]) == (2250000, 5 * ONE), "a post-only round trip, a dollar at one cent, five "
       "shares at 0.45")
    ok(rec["buy"]["fee"] == 12375 and rec["eyes"]["odds"] == rec["eyes"]["window"] == 1 and rec["drill_s"] >= 180,
       "its fee on chain, the reports in force as the drill ends")
    st, stop = R.load_json(p.state), R.stop_record(p)
    ok(stop["reason"] == "drill" and st["b0"] == 60 * ONE and R.proved(p, code_sha()) and not R.proved(p, "another"),
       "its record, its stop and this code alone proved")
    stage.tg = R.Tg(sky.telegram, "123456789:" + "A" * 35, sky.chat)
    clear_stop(p, stage.tg)
    sky.script = [(ASK, at("24 17:00:02"), at("24 20:30:00"), [("0.5", "50")])]
    stage = stage.again(p)
    u = stage.unit(p, sky.clock, sky.sleep)
    ok(u.run(until=at("25 12:10:00")) == 0 and len(u.bought()) == 1 and len(u.bought("prove")) == 1 and
       u.tally()["n"] == 1 and u.units() == [] and u.money()["lost"] == sum(
           paid_for(o) - back_of(o) for o in u.orders.values() if o.get("fill")),
       "the unit after it: the prove's purchase settled, in the loss limit's money and in no unit of the reading")
    p, sky, stage = scene("mute")
    os.remove(p.state)
    sky.press("Стоп")
    n = mode_prove(p, stage, sky.clock, sky.sleep, drill_wait=400)
    rec = R.load_json(p.var + "/prove-1.json")
    ok(n == 4 and rec["G-EYES"] and not rec.get("G-STOP") and R.stop_record(p)["reason"] == "prove" and
       not R.proved(p, code_sha()), "no button: G-STOP FAIL, a stop record, nothing proved")
    p, sky, stage = scene("poor", cash=19 * ONE)
    sky.redeems, sky.max_ = False, False
    ok(mode_ready(p, stage) == 4 and not sky.posted, "19 on the wallet and an allowance not the maximum: G-READY FAIL")


def test_owner(root, k, a, ok):
    """The Boss's part at a real terminal - his entries hidden, his chat, his one signature - run again, kept; then the
    revocation. The child runs under `owner`'s own policy but for its loopback hosts."""
    owner = a.Account.create()
    paths = test_paths(root + "/owner")
    HOOK_PATHS[0] = paths
    mode_key(paths)
    key_hex = L.load_session_key(paths)
    session = a.Account.from_key(key_hex).address
    wallet = a.W.derive_beacon_deposit_wallet_address(owner.address, a.PRODUCTION._config.wallet_derivation)
    token, rkey, other = "123456789:" + "B" * 35, "rk-0123456789abcdef", "0x" + "34" * 20
    page = "https://x.test/l1-sign.html"

    def sign(text):
        f = dict(p.split("=", 1) for p in re.findall(r"https://x\.test/l1-sign\.html#(\S+)", text)[-1].split("&"))
        call = a.C.authorize_session_signer_call(wallet_address=f["w"], session_signer=f["k"], valid_until=int(f["u"])) if \
            f["op"] == "authorize" else a.C.revoke_session_signer_call(wallet_address=f["w"], session_signer=f["k"])
        td = a.build_deposit_wallet_typed_data(wallet=f["w"], calls=[call], nonce=f["n"], deadline=f["d"], chain_id=L.CHAIN_ID)
        return "0x" + owner.sign_message(a.encode_typed_data(full_message=td)).signature.hex().removeprefix("0x")

    class Bot:
        def __init__(self, tok):
            self.ok = tok == token

        def call(self, method, **_kw):
            if not self.ok:
                raise R.TgError("401")
            return {"username": "wx2_test_bot"} if method == "getMe" else [
                {"message": {"text": "/start", "chat": {"type": "private", "id": 777003}}}]

    def stand(authorized):
        srv = T.fake_server({"relayer": T._relayer(a), "clob": None})
        sky = Sky(0, session, wallet)
        srv.st.update(owner=owner.address, wallet=wallet, relayer_key=rkey, nonce=7, authorized=set(authorized), polls={},
                      batches=[], allowances={})

        def clob(*args):
            sky.deaf = session.lower() not in srv.st["authorized"]
            return sky.h_clob(*args)
        srv.st["handlers"]["clob"] = clob
        relay, late = srv.st["handlers"]["relayer"], [not authorized]

        def relayer(st, method, path, q, body, h):
            if h.get("RELAYER_API_KEY") not in (None, rkey):
                return 401, {"error": "invalid api key"}
            if method == "POST" and late[0]:
                late[0] = False
                return 400, {"error": "deadline too soon"}
            return relay(st, method, path, q, body, h)
        srv.st["handlers"]["relayer"] = relayer
        return srv, T.test_env(a, "http://127.0.0.1:%d" % srv.server_address[1])

    def child():
        tty = A.Tty()
        _srv, env = stand(())
        rc1 = mode_owner(paths, tty, Bot, a, env, page, gap=0)
        rc2 = mode_owner(paths, tty, Bot, a, env, page, gap=0)
        out("CHILD %d %d" % (rc1, rc2))
        return rc1 or rc2
    rc, screen, log, left = T.on_terminal(child, [
        ("1/3", "not a token"), ("1/3", token), ("2/3", "another-relayer-key-1"), ("Адрес подписанта", owner.address),
        ("нажмите Enter", ""), ("2/3", rkey), ("Адрес подписанта", other), ("нажмите Enter", ""), ("2/3", rkey),
        ("Адрес подписанта", owner.address), ("нажмите Enter", ""), ("Подпись из MetaMask", sign), ("Подпись из MetaMask", sign)],
        timeout=120)
    sys.stdout.write(log)
    ok(rc == 0 and not left and "CHILD 0 0" in log and "PASS: kept" in log and screen.count("l1-sign.html#") == 2,
       "the Boss's part at a real terminal: a wrong token, another relayer key and another address refused and asked again, a "
       "signature too late given another link, a second run asks nothing")
    ok(not any(x in log or x in screen for x in (token, rkey, key_hex)) and not re.search(r"0x[0-9a-fA-F]{40}", log) and
       "777003" not in log + screen, "nothing typed hidden shown; no address, key or chat in the log")
    acct = R.load_json(paths.account)
    ok(acct["wallet"] == wallet.lower() and acct["authorized_at"] and all(R.private_file_ok(x) for x in (
        paths.key, paths.token, paths.chat)) and not os.path.exists(paths.relayer),
       "the account's record; each credential 0600, root's, the relayer key kept no longer than his signature")
    _srv, env = stand((session.lower(),))
    ok(mode_revoke(paths, T.FakeTty([rkey, other, rkey, owner.address, lambda said: sign("\n".join(said))]), a, env, page,
                   gap=0) == 0 and R.load_json(paths.account)["revoked_at"] and not os.path.exists(paths.relayer),
       "the revocation: another owner's address asked again, one signature, the key read refused, the relayer key gone")
    try:
        account_of(paths)
        ok(False, "a revoked account")
    except AssertionError as exc:
        ok("BLOCKED" in str(exc), "and no mode opens the account after it")


def test_pure(ok):
    """The dollars, the names, the guards and the gates, by hand."""
    ok([order_of(Fr(c), p, a, n * ONE, Fr(1, 100), tick) for c, p, a, n, tick in (
        ("7.12", 720000, 700000, 60, "0.01"), ("0.5", 90000, 50000, 60, "0.01"), ("9.5", 950000, 950000, 6, "0.01"),
        ("3", 300000, 300000, 1, "0.01"), ("2.755", 551000, 551000, 60, "0.001"), ("4.5", 900000, 900000, 4, "0.01"),
        ("2", 540000, 200000, 60, "0.01"), ("0.3", 700000, 60000, 60, "0.01"))] == [
            (7120000, 720000), (ONE, 90000), (5940000, 950000), None, (2760000, 551000), None, (2 * ONE, 400000), (ONE, 200000)],
       "an order's dollars and price: the cost, a dollar, the wallet, whole cents, five shares at the price")
    o = {"cost": 7120000, "fill": 10 * ONE, "usd": 7120000, "rate": "0.01", "value": "1/2"}
    ok(fee_of(o) == Fr(712, 1000) * Fr(288, 1000) * 100000 and paid_for({"usd": 5 * ONE, "rate": "0.01", "status": "lost"}) ==
       5050000 and back_of(o) == 5 * ONE, "a fee, an order of no known end at its most, a half")
    ok([name_of({"s": "KLGA", "day": "2026-12-24", "f": f, "lo": a, "hi": b, "o": o}) for f, a, b, o in (
        (True, 34, 35, 0), (False, None, -5, 1), (True, 44, None, 0))] == [
            "Нью-Йорк 24.12, минимум 34…35°F — «да»", "Нью-Йорк 24.12, минимум −5°C или ниже — «нет»",
            "Нью-Йорк 24.12, минимум 44°F или выше — «да»"], "a purchase's name")
    ok(set(CITY) == set(W.STATIONS), "a city's name for each of WX1's stations")
    ok(is_v2(str(2 << 248 | 1)) and not is_v2(str((2 << 248) + (1 << 60))) and not is_v2("x"), "a Protocol V2 id")
    p = Paths("/tmp/wx2-selftest-x/etc", "/tmp/wx2-selftest-x/var")

    def no(mode, event, *args):
        return M.policy(mode, event, args, p) is not None
    look, six = "socket.getaddrinfo", socket.AF_INET6
    ok([no(*x) for x in (
        ("serve", look, "clob.polymarket.com", 443, socket.AF_INET), ("serve", look, "example.com", 443, socket.AF_INET),
        ("serve", look, "clob.polymarket.com", 443, six), ("clear-stop", look, "clob.polymarket.com", 443, socket.AF_INET),
        ("status", look, "api.telegram.org", 443, socket.AF_INET), ("env", "socket.__new__", None, six),
        ("serve", "subprocess.Popen", "/usr/bin/file"), ("serve", "subprocess.Popen", "/bin/sh"),
        ("live", "subprocess.Popen", "systemctl"), ("serve", "open", p.key, "r", 0), ("status", "open", p.key, "r", 0),
        ("live", "open", p.key, "r", 0), ("serve", "open", p.orders, "a", 0), ("status", "open", p.orders, "w", 0),
        ("serve", "open", p.key, "w", 0), ("key", "open", p.key, "w", 0), ("serve", "open", "/etc/passwd", "w", 0),
        ("serve", "open", "/etc/kalshi-bot/ed25519.key", "r", 0), ("serve", "open", "/var/lib/wx1-paper/state.json", "r", 0),
        ("serve", "os.listdir", "/var/lib/gf1-bot"), ("serve", "os.remove", "/root/x"), ("serve", "open", os.devnull, "w", 0),
        ("serve", "socket.connect", None, ("203.0.113.1", 443)))] == [
            False, True, True, True, True, True, False, True, False, False, True, True, False, True, True, False, True, True, True,
            True, True, False, True], "the hook's yes and no")
    was = FROZEN["k2"]
    FROZEN["k2"] = (was[0], "0" * 64)
    try:
        load_frozen("k2", ["day_text"], {})
        ok(False, "another file")
    except AssertionError as exc:
        ok("BLOCKED" in str(exc), "a frozen file at another hash: BLOCKED")
    finally:
        FROZEN["k2"] = was
    ev = [{"k": "start", "code_sha256": code_sha()}, {"k": "result"}]
    facts = [{"r": 1.0 * n, "d": 0.4} for n in range(300)]
    good = live_checks({"ActiveState": "active", "SubState": "running"}, None, ev, facts, 600)[0]
    bad = [live_checks(*x)[0] for x in (
        ({"ActiveState": "failed"}, None, ev, facts, 600), ({"ActiveState": "active", "SubState": "running"}, {}, ev, facts, 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev * 2, facts, 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev, facts[:100], 600),
        ({"ActiveState": "active", "SubState": "running"}, None, ev + [{"k": "hold"}], facts, 600))]
    ok(all(good.values()) and [sum(b.values()) for b in bad] == [4] * 5, "G-LIVE and each of its five refused")
    ok(len(wheel_set()) == 35 and requirements().count("\n") == 34 and "polymarket-client==0.24.0" in requirements(),
       "35 wheels, 34 requirements")


def main_test():
    """What `selftest` runs; the count of its checks."""
    global T
    import http.server
    import threading
    import urllib.parse
    T = load_frozen("acc", ACC_NAMES + T_NAMES, {
        "asyncio": asyncio, "base64": base64, "datetime": datetime, "decimal": decimal, "getpass": getpass, "hashlib": hashlib,
        "json": json, "os": os, "re": re, "socket": socket, "ssl": ssl, "sys": sys, "time": time, "types": types, "D": D,
        "SDK_VERSION": SDK_VERSION, "UA": UA, "out": out, "gai4": L.gai4, "GuardError": GuardError, "RESOLVED": RESOLVED,
        "COUNTS": COUNTS, "json_of": L.json_of, "threading": threading, "urllib": urllib, "http": http, "SESSION_KEY_FILE": "",
        "RELAYER_FILE": "", "ACCOUNT_FILE": ""})
    T._Fake.disable_nagle_algorithm = True
    n, slow = [0], os.environ.get("WX2_TESTS", "")

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1
    keep = {x: globals()[x] for x in ("BOOK_S", "DISK_FLOOR", "EVENTS_MIN")}
    root = "%s/wx2-selftest-%d" % (os.environ.get("TMPDIR", "/tmp"), os.getpid())
    os.makedirs(root)
    globals()["DISK_FLOOR"] = 0

    def under(mode, fn):
        """A mode's function under that mode's own policy (CANON PART VI, its seventh rule)."""
        def call(*args, **kw):
            was, MODE[0] = MODE[0], mode
            try:
                return fn(*args, **kw)
            finally:
                MODE[0] = was
        return call
    own = {"mode_serve": "serve", "mode_ready": "ready", "mode_prove": "prove", "clear_stop": "clear-stop", "mode_owner":
           "owner", "mode_revoke": "revoke", "mode_key": "key", "mode_status": "status"}
    keep.update({x: globals()[x] for x in own})
    globals().update({x: under(m, globals()[x]) for x, m in own.items()})
    run, Unit.run = Unit.run, under("serve", Unit.run)
    try:
        a = A.client()
        RESOLVED.add("127.0.0.1")        # a literal, which no lookup names
        test_owner(root, None, a, ok)
        k, model = client(), W.Model(os.path.join(HERE, W.MODEL[0]), W.MODEL[1])
        key_hex, wallet = "0x" + "4f" * 32, a.to_checksum_address("0x" + "ab" * 20)
        session, opened = k.Account.from_key(key_hex).address, []

        def build(name, t, **kw):
            while opened:                # a scene ends as the next begins: its server, its client, its loop
                srv, stage = opened.pop()
                srv.shutdown()
                srv.server_close()
                if not stage.loop.is_closed():
                    stage.close()
            paths, sky = test_paths(root + "/" + name), Sky(at(t), session, wallet, **kw)
            srv = T.fake_server({x: lambda *v, x=x: getattr(sky, "h_" + x)(*v) for x in ("clob", "relayer", "rpc", "geo")})
            acct = {"owner": "0x" + "12" * 20, "wallet": wallet, "session_key": session.lower(), "authorized_at": 1,
                    "valid_until": int(sky.t) + 180 * 86400}
            R.write_atomic(paths.account, json.dumps(acct).encode())
            R.write_atomic(paths.state, json.dumps({"v": 1, "start_ts": int(sky.t)}).encode())
            HOOK_PATHS[0] = paths
            opened.append((srv, Stage(paths, sky, k, key_hex, acct, "http://127.0.0.1:%d" % srv.server_address[1], model)))
            return paths, sky, opened[-1][1]
        test_pure(ok)
        for name, fn in (("day", test_day), ("orders", test_orders), ("states", test_states), ("reading", test_reading),
                         ("prove", test_prove)):
            if not slow or name in slow:
                globals()["BOOK_S"] = 5.0 if name == "day" else 1.0
                t0 = time.time()
                fn(build, ok)
                out("SELFTEST %s: %d checks so far, %.1f s" % (name, n[0], time.time() - t0))
    finally:
        globals().update(keep)
        Unit.run = run
        MODE[0] = None                   # the tree is this run's own: no hook over its removal
        __import__("shutil").rmtree(root, ignore_errors=True)
    return n[0]


def mode_selftest():
    n = main_test()
    out("SELFTEST PASS: %d checks; %s" % (n, R.peak_line()))
    return 0


MODES = {"serve": mode_serve, "host": mode_host, "wheels": mode_wheels, "requirements": mode_requirements, "env": mode_env,
         "key": lambda: at_home() or mode_key(), "owner": mode_owner, "revoke": mode_revoke, "ready": mode_ready,
         "prove": mode_prove, "clear-stop": lambda: at_home() or clear_stop(), "status": mode_status, "unit": mode_unit,
         "live": mode_live, "selftest": mode_selftest}
WITH_ONE = ("unit", "live")               # the modes that take a word


def main(argv):
    if not argv or argv[0] not in MODES or len(argv) != 1 + (argv[0] in WITH_ONE):
        sys.stderr.write("usage: wx2-bot.py %s\n" % " | ".join(m + (" WORD" if m in WITH_ONE else "") for m in MODES))
        return 2
    os.umask(0o077)
    MODE[0] = argv[0]
    return MODES[argv[0]](*argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Appendix B — `deploy/systemd/wx2-bot.service`, its unit file, byte for byte

```ini file=deploy/systemd/wx2-bot.service
# btc-5m-twap: WX2's unit, buying Polymarket's lowest-temperature markets where they stand ten cents or more under the
# odds of the stations' own reports, ten shares a purchase, from the bot's Deposit Wallet, on the Kalshi host in
# Stockholm (TZ-82, CANON PART II). Installed byte for byte as /etc/systemd/system/wx2-bot.service on that host alone.
# Its stop is systemctl disable --now: its orders are fill-and-kill, so none rests, and what it bought is held to
# settlement; the Boss's is «Стоп» in its Telegram chat; the last, the session key's revocation by his signature.
# MemoryLow is what system.slice's 200M leaves beside KM1's 100M and GF1's 64M (map section 7 item 233).
[Unit]
Description=WX2 - Polymarket's lowest temperatures by the stations' own reports, from the Kalshi host
Wants=network-online.target
After=network-online.target time-sync.target
StartLimitIntervalSec=3600
StartLimitBurst=5

[Service]
Type=simple
WorkingDirectory=/root/wx2-bot-svc
ExecStart=/root/wx2-env/bin/python -B -u /root/wx2-bot-svc/wx2-bot.py serve
Environment=LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
Restart=on-failure
RestartSec=60
RestartPreventExitStatus=2 3
TimeoutStopSec=90
MemoryMax=224M
MemoryLow=36M
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/wx2-bot
StandardOutput=append:/var/lib/wx2-bot/service.log
StandardError=append:/var/lib/wx2-bot/service.log

[Install]
WantedBy=multi-user.target
```

## Appendix C — `research/tz82-wx2-unit.py`, the run's instrument, byte for byte

```python file=research/tz82-wx2-unit.py
#!/usr/bin/env python3
"""TZ-82 - the run that puts WX2's unit on the Kalshi host: TZ-79's committed instrument, by its SHA-256, pointed at this
run. The unit's own modes prove it and read it live (engine/wx2-bot.py); B-ENV and B-DEPLOY install it.

On the capture host, from /root/tz82-work, over TZ-56a's committed instrument, which TZ-79's loads by its SHA-256:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-82
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
On the Kalshi host, from /root/tz82-work there, under /usr/bin/python3, standard library alone:
    studio          a report, exit 0 whatever it reads: the room on `/`, the memory, each unit's state, WX2's among
                    them, and G-STUDIO by TZ-72's committed reader
On both:
    selftest        TZ-79's own checks, with this run's paths and units; on the capture host TZ-56a's after them

Written for CryptoTZ/TZ-82-wx2-unit.md. The TZ is the specification.
"""

import hashlib
import os
import sys
import types

if not __debug__:
    sys.stderr.write("tz82: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz82-work"
T79 = ("tz79-gf1-unit.py", "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")
UA = "btc-5m-twap-tz82"
SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
       "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json", "RELEASE_NOTES": WORK +
       "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-82-wx2-unit", "UA": UA, "HEADERS": {
           "User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}, "MAP_REVISION": "2026-12-23-a",
       "MAP_ROWS": {"frozen": 107, "tracked": 2, "reported": 1}, "NUMBER": "TZ-82-", "OWN_TZ":
       "CryptoTZ/TZ-82-wx2-unit.md", "ST_ROOT": WORK + "/selftest-k0"}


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

## Appendix D — `b-env.sh`, B-ENV, on the Kalshi host, byte for byte

```bash file=b-env.sh
#!/bin/bash
# TZ-82 B-ENV - WX2's code, its environment and its session key on the Kalshi host, before the Boss's part, one sequence,
# each step gated on the one before it: the staged bytes and KH; the venue's client at its pins in /root/wx2-env, every
# wheel fetched from files.pythonhosted.org over IPv4 and kept only at its size and SHA-256, installed by pip from those
# files alone, and G-ENV; the unit's self-test under that interpreter; its code, the frozen files it loads and its unit
# file installed byte for byte, the unit neither enabled nor started; G-KEY, the session key made once and never
# printed. Started under systemd-run (TZ-82 section 3.2); its log is /root/tz82-work/logs/40-env.log; every step keeps
# what an earlier run of it did. Its last line is `B-ENV END exit=N`: 0 done, 1 a FAIL, 6 WX2 has served already.
exec >>/root/tz82-work/logs/40-env.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz82-work
SVC=/root/wx2-bot-svc
VAR=/var/lib/wx2-bot
ENV=/root/wx2-env
PY=/usr/bin/python3
UNIT=wx2-bot.service
SUMS="14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f  wx2-bot.py
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  wx1-model.txt
98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214  l1-bot.py
e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94  tz53-l1-account.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  km1-bot.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad  wx2-bot.service"

say() { printf '%s B-ENV %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
end() { say "END exit=$1"; exit "$1"; }
fail() { say "FAIL at $1"; end 1; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
bot() { "$ENV/bin/python" -B wx2-bot.py "$@"; }
whole() { [ -f "$1" ] && [ "$(stat -c %s "$1")" = "$2" ] && [ "$(sha256sum < "$1" | cut -d' ' -f1)" = "$3" ]; }

say "BEGIN pid $$"
cd "$W/engine" || fail "the stage"
printf '%s\n' "$SUMS" | sha256sum -c - || fail "the staged bytes"
"$PY" -B wx2-bot.py host || fail "KH: not the Kalshi host"
if [ -e "$VAR/state.json" ] && grep -q '"served": true' "$VAR/state.json"; then
    say "WX2 has served: $(systemctl show "$UNIT" -p ActiveState -p UnitFileState | tr '\n' ' '); nothing touched"
    end 6
fi

# -- 1. the venue's client at its pins --------------------------------------------------------------------------------------
if [ -x "$ENV/bin/python" ] && bot env; then
    say "the environment stands as an earlier run made it"
else
    rm -rf "$ENV"                       # half made, or none
    install -d -m 0700 "$W/wheels" || fail "the wheels' directory"
    "$PY" -B wx2-bot.py wheels > "$W/wheels.txt" && "$PY" -B wx2-bot.py requirements > "$W/requirements.txt" ||
        fail "the wheels' list"
    while read -r name size sha url; do
        for k in 1 2 3; do
            whole "$W/wheels/$name" "$size" "$sha" && break
            [ "$k" = 1 ] || sleep 20
            curl -4 -sS --fail --max-time 120 -A btc-5m-twap-tz82 -o "$W/wheels/$name" "$url"
        done
        whole "$W/wheels/$name" "$size" "$sha" || fail "the wheel $name"
    done < "$W/wheels.txt"
    say "$(wc -l < "$W/wheels.txt") wheels, $(du -cb "$W"/wheels/*.whl | tail -n 1 | cut -f1) bytes"
    "$PY" -m venv --without-pip "$ENV" || fail "the environment"
    nice -n 19 "$ENV/bin/python" "$W/wheels/pip-24.0-py3-none-any.whl/pip" install --quiet --no-index --no-deps \
        --require-hashes --no-cache-dir --disable-pip-version-check --find-links "$W/wheels" -r "$W/requirements.txt" ||
        fail "the install"
    bot env || fail "G-ENV"
fi
say "G-ENV PASS: $(du -sb "$ENV" | cut -f1) bytes"

# -- 2. the unit's self-test here, in a scope whose memory is its unit's, no request leaving the host ------------------------
if ! grep -q " SELFTEST PASS: 94 checks;" "$W/logs/40-env.log"; then
    systemd-run --scope --quiet -p MemoryMax=224M -p MemorySwapMax=0 nice -n 19 "$ENV/bin/python" -B wx2-bot.py \
        selftest || fail "the self-test"
fi

# -- 3. its code, the frozen files it loads and its unit file, byte for byte; neither enabled nor started --------------------
install -d -m 0700 -o root -g root "$SVC" "$VAR" || fail "install: $SVC and $VAR"
while read -r _ f; do
    install -m 0600 -o root -g root "$W/engine/$f" "$SVC/$f" || fail "install: $f"
done <<< "$SUMS"
install -m 0644 -o root -g root "$SVC/$UNIT" "/etc/systemd/system/$UNIT" && systemctl daemon-reload ||
    fail "install: the unit file"
(cd "$SVC" && printf '%s\n' "$SUMS" | sha256sum -c --quiet -) && cmp "$SVC/$UNIT" "/etc/systemd/system/$UNIT" ||
    fail "install: the installed bytes"
[ "$(prop LoadState)" = loaded ] && [ "$(prop UnitFileState)" = disabled ] && [ "$(prop ActiveState)" != active ] ||
    fail "install: the unit's state"
say "INSTALL PASS: $(printf '%s\n' "$SUMS" | wc -l) files in $SVC, the unit loaded and disabled"

# -- 4. the session key ------------------------------------------------------------------------------------------------------
cd "$SVC" && bot key || fail "G-KEY"
end 0
```

## Appendix E — `b-owner.sh`, B-OWNER, the Boss's, byte for byte

```bash file=b-owner.sh
#!/bin/bash
# TZ-82 B-OWNER, the Boss's: WX2's `owner` on the Kalshi host, asked at his terminal, inside a tmux server of its own on
# the capture host, so that a dropped connection leaves it waiting at its question and the same line attaches again
# (map section 7 item 189). It ends with his last answer, or at timeout's 7,200 s. What it asks and shows goes to his
# terminal alone; its log, /root/tz82-work/logs/50-owner.log on the Kalshi host, holds no key, address or token.
timeout --foreground 7200 ssh -t -o LogLevel=QUIET kalshi-host 'export LC_ALL=C.UTF-8; cd /root/wx2-bot-svc && { date -u +%FT%T.%NZ; /root/wx2-env/bin/python -B wx2-bot.py owner; echo "exit=$?"; } >> /root/tz82-work/logs/50-owner.log 2>&1'
echo "Связь с сервером бота закрыта, код $?."
read -r -t 120 -p "Enter закроет это окно; иначе оно закроется само через 2 минуты. " _ || true
```

## Appendix F — `b-deploy.sh`, B-DEPLOY, on the Kalshi host, byte for byte

```bash file=b-deploy.sh
#!/bin/bash
# TZ-82 B-DEPLOY - WX2's unit proved and started on the Kalshi host, after B-ENV and the Boss's part, one sequence, each
# step gated on the one before it: the installed bytes and KH; G-READY; G-PROVE - an order placed and cancelled, an order
# that meets nothing, one purchase of one to three dollars, then the bot asks the Boss in Telegram to press «Стоп»;
# G-HOLD, that stop's record keeping WX2 down; the stop cleared; WX2 enabled and started, G-UNIT read 20 s after its
# start line. Started under systemd-run (TZ-82 section 3.4); its log is /root/tz82-work/logs/60-deploy.log. It runs again
# from its beginning until WX2 has served. A FAIL after the start stops WX2, systemctl disable --now. Its last line is
# `B-DEPLOY END exit=N`: 0 started, 1 a FAIL, 6 served already.
exec >>/root/tz82-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz82-work
SVC=/root/wx2-bot-svc
VAR=/var/lib/wx2-bot
PY=/usr/bin/python3
UNIT=wx2-bot.service
SUMS="14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f  wx2-bot.py
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  wx1-model.txt
98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214  l1-bot.py
e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94  tz53-l1-account.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  km1-bot.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad  wx2-bot.service"
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$1" -p "$2" --value; }
props() { systemctl show "$1" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
eng() { (cd "$SVC" && /root/wx2-env/bin/python -B "$SVC/wx2-bot.py" "$@"); }
reason() { if [ -e "$VAR/stop.json" ]; then "$PY" -I -B -c 'import json, sys
print(json.load(open(sys.argv[1])).get("reason"))' "$VAR/stop.json"; else echo none; fi; }
served() { [ -e "$VAR/state.json" ] && "$PY" -I -B -c 'import json, sys
sys.exit(0 if json.load(open(sys.argv[1])).get("served") else 1)' "$VAR/state.json"; }
lines() { local n; n=$(grep -c "$1" "$VAR/service.log" 2>/dev/null); echo "${n:-0}"; }
end() { say "END exit=$1"; exit "$1"; }
fail() {
    say "FAIL at $1"
    if [ "$STARTED" = 1 ]; then
        systemctl disable --now "$UNIT"
        say "WX2 stopped, disable --now exit=$?: $(props "$UNIT")"
        tail -n 5 "$VAR/service.log"
    fi
    end 1
}

say "BEGIN pid $$"
(cd "$SVC" && printf '%s\n' "$SUMS" | sha256sum -c -) && cmp "$SVC/$UNIT" "/etc/systemd/system/$UNIT" ||
    fail "the installed bytes"
eng host || fail "KH: not the Kalshi host"
say "KM1 before: $(props km1-bot.service)"
say "GF1 before: $(props gf1-bot.service)"
served && { say "WX2 has served: $(props "$UNIT")its stop record: $(reason); nothing touched"; end 6; }
case "$(prop "$UNIT" ActiveState)" in active|activating|reloading|deactivating) fail "WX2 runs, and has not served" ;; esac

# -- 1. G-READY, then G-PROVE, once for this code; an earlier run's stop that is not the drill's cleared first ------------
case "$(reason)" in none|drill) ;; *) eng clear-stop || fail "an earlier prove's stop cleared" ;; esac
eng ready || fail "G-READY"
say "G-PROVE: an order placed and cancelled, one purchase of one to three dollars; then the bot asks the Boss in \
Telegram to press «Стоп»"
eng prove || fail "G-PROVE"

# -- 2. G-HOLD: the drill's stop record keeps WX2 down and asks nothing of anyone; then it is cleared ---------------------
if [ "$(reason)" = none ] && grep -q ' B-DEPLOY G-HOLD PASS$' "$W/logs/60-deploy.log"; then
    say "G-HOLD read PASS by an earlier run of this TZ, and its stop cleared"
else
    [ "$(reason)" = drill ] || fail "G-HOLD: no drill's stop record"
    systemctl reset-failed "$UNIT" 2>/dev/null
    systemctl start "$UNIT"
    sleep 30
    say "G-HOLD read: $(props "$UNIT")"
    tail -n 2 "$VAR/service.log"
    [ "$(prop "$UNIT" ExecMainStatus)" = 3 ] && [ "$(prop "$UNIT" ActiveState)" = failed ] &&
        [ "$(prop "$UNIT" NRestarts)" = 0 ] || fail "G-HOLD"
    tail -n 2 "$VAR/service.log" | grep -q 'SERVE the stop record stands: drill .*lookups 0, requests 0$' ||
        fail "G-HOLD: the unit's own line"
    say "G-HOLD PASS"
    eng clear-stop || fail "the stop cleared"
    [ ! -e "$VAR/stop.json" ] || fail "a stop record stands"
fi

# -- 3. G-UNIT: started; its start line waited for, six minutes at most, and the unit read 20 s after it ------------------
N=$(lines 'SERVE start: ')
systemctl reset-failed "$UNIT" 2>/dev/null
STARTED=1
say "since=$(date -u +%s)"
systemctl enable --now "$UNIT" || fail "G-UNIT: enable --now"
for _ in $(seq 1 36); do
    sleep 10
    [ "$(lines 'SERVE start: ')" -gt "$N" ] && break
done
sleep 20
eng unit start
say "G-UNIT read: $(props "$UNIT")its stop record: $(reason); its memory.low: \
$(cat /sys/fs/cgroup/system.slice/wx2-bot.service/memory.low 2>/dev/null || echo unread)"
[ "$(lines 'SERVE start: ')" -gt "$N" ] || fail "G-UNIT: the unit's start line"
[ "$(prop "$UNIT" ActiveState)" = active ] && [ "$(prop "$UNIT" SubState)" = running ] &&
    [ "$(prop "$UNIT" UnitFileState)" = enabled ] && [ "$(prop "$UNIT" NRestarts)" = 0 ] || fail "G-UNIT"
say "KM1 after: $(props km1-bot.service)"
say "GF1 after: $(props gf1-bot.service)"
say "G-UNIT PASS: WX2 runs"
end 0
```
