# TZ-77 — KM1's fourth version: a state that ends by itself holds the bot and never stops it, and its trades shown to the Boss on his ask; its stop of 2026-12-19 read, its records and Kalshi's own rows of subaccount 1 published, and KM1 started again on the new code, only where the checks fixed here allow it and that code's own start and ledger, run dry over Kalshi's records of that minute, find nothing apart

**Canonical filename:** `TZ-77-km1-v4.md`. The committed file takes this name and no other.

**Written 2026-12-20, in the place of TZ-76**, which never reached the repository: it was to read why KM1 had stopped and
to start it again on the code that stopped. The Boss's message of that day, 11:45 in Batumi, carried KM1's own words of
its stop, and they name a defect of the Architect's that the old code would meet again — so the reading, the repair and
the start are one run. Of the stop the Architect has read that message alone: its record, KM1's journal and its orders
are this run's to read.

**Executor model: Claude Opus 5.5.** An order path replaced under a live unit's money, its start judged, two hosts.

**Required System Map revision:** `2026-12-20-b`, which ships with this TZ in one upload. It carries TZ-70a's verdict, so
**pull request #74 is merged before `EXECUTE TZ-77`** — §0.0 reads that it is. This TZ replaces `engine/km1-bot.py`, a
`frozen` row: its merge lands with its verdict and the map revision that carries it, and until then the host's code is
ahead of `main` (CANON hard rule 17).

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
table's rows of `engine/km1-bot.py`, `engine/k2-bot.py`, `research/tz56-k0-favourite.py`, `research/tz58-kalshi-host.py`
and `research/tz72-km1-v3.py`, the units and the trees on the host; §6, its rows of the capture host, of the Kalshi
host, of Kalshi's Trade API and of its subaccounts and keys, and `git remote`, `GitHub Releases`, `disk`, `disk floors
and caps, as each code reads them`, `memory`, `process supervision`, `sandbox limit — destructive actions` and `harness
— background output`; §7 items 77, 82, 84, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 156, 167, 174, 191, 212, 219,
220, 221, 224, 225, 226, 228, 233, 238, 239, 240, 242, 245, 250, 254, 262, 263 and 264; §9, the rows O7, O9 and O14.

**Host gates:** §0.3, the capture host, where the Executor runs; §0.6, the Kalshi host, reached as `kalshi-host`.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, to Kalshi's Trade API,
`https://external-api.kalshi.com/trade-api/v2`, every request signed by KM1's key and naming subaccount `1` but the
listing of subaccount balances, which names none:

- **by this TZ's instrument, its modes `records` and `decide`: reads alone** — `GET` of subaccount `1`'s fills,
  settlements, positions, resting orders and the orders of its markets, and of the listing of subaccount balances; any
  other request is refused by the instrument itself (`GetOnly`);
- **by KM1's third version as installed, `83ad1562…`, its mode `clear-stop` alone:** KM1's bot on Telegram's Bot API;
- **by KM1's fourth version, Appendix A, its modes `reprove`, `clear-stop` and `serve`, the last by systemd** — its
  `host`, `selftest` and `unit` ask nothing: what TZ-72's header authorized for the same modes — its post-only bids of
  `0.10` contract from subaccount `1`, one post-only bid priced at the favourite's ask, which Kalshi must refuse, their
  cancels, its reads, and KM1's bot on Telegram's Bot API — **and one read more:** `GET /markets` by ticker, the
  markets' names in its «Сделки» (§1.2).

**KM1's `clear-stop`, `reprove` and `serve` only where §1.4's `decide` prints `DECIDE START`.**

From the capture host: `git` and `gh` — the branch, its pull request and the Release — `ssh` with the Kalshi host,
and GitHub's public API and downloads by `verify`. Nothing else, of either host.

**Money.** Only KM1's own bids from subaccount `1`, under its own ceiling and stops, unchanged. **No transfer,
no deposit, no key made, changed or deleted, no order but KM1's, and nothing of subaccount `0`'s read, printed or
touched.**

**When:** any day and hour but a Thursday from 07:30:00 to 10:30:00 UTC, Kalshi's weekly maintenance with half an hour
on each side (TZ-72's header); §0.0 reads the clock. About two hours of the session's wall clock, most of it waits; the
Boss has no step inside it but where §1.6 names one.

**What this TZ is.** The next step of map §9 O9. **(a)** It reads why KM1 stopped — its stop record, its unit, its
journal, its host's room, memory and largest directories, the studio beside it, and Kalshi's record of the order the
stop names. **(b)** It copies KM1's records as its stop left them, and Kalshi's own rows of subaccount `1` since KM1's
start, and publishes them, every identifier cut, so that the Architect re-derives every trade and every cent from public
bytes (CANON hard rule 16; the first half of map §9 O7's step 9). **(c)** It puts KM1's fourth version in the place of
the third — **an engineering defect of a running unit fixed at once; its rule, its size, its money and its reading
unchanged** (CANON, the mission: a rule under measurement is never changed) — proves it over KM1's own state by its own
`reprove`, and starts it, only under §1.4; where §1.4 does not allow it, KM1 stays stopped on its third version and the
report says why.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOF'
import os, re, time
now = int(time.time()); s = now % 86400; repo = "/root/btc-5m-twap/"
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open(repo + "SYSTEM-MAP.md", encoding="utf-8") as fh:
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", fh.read(), re.M)
why = []
if not os.path.exists(repo + "research/tz70a-capture-host-ssh.py"):
    why.append("MERGE")
if rev != ["2026-12-20-b"]:
    why.append("MAP")
if time.gmtime(now).tm_wday == 3 and 27000 <= s < 37800:
    why.append("CLOCK")
if free < 5661691000 or mem < 157499106:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 157499106 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOF
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed and
no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed line
and, for each word in it, this one, in Russian: `MERGE` — «Слейте pull request #74 на GitHub и снова отправьте EXECUTE
TZ-77.»; `MAP` — «На GitHub другая версия SYSTEM-MAP.md: загрузите в корень ту, что пришла с ТЗ-77, и снова отправьте
EXECUTE TZ-77.»; `CLOCK` — «Идут еженедельные работы Kalshi: отправьте EXECUTE TZ-77 после 14:30 в Батуми.»; `ROOM` — «На
сервере сейчас мало места или памяти: отправьте EXECUTE TZ-77 через час.» Then:

```
mkdir /root/tz77-work /root/tz77-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz77-work/logs/`, one file per step**, and nothing to the session's scratchpad but
B-RECLAIM-OWN's own output, §9. **No block waits in the foreground** (map §7 item 228): a block this text calls a
background command is run as one, with the harness's longest limit, its log read until its last line.

### 0.1 The three appendices and the files beside them, staged, and the self-test

Extract Appendices A, B and C from this TZ as the primary checkout carries it, and copy beside them the committed files
they load, with this script, verbatim, its one argument the destination, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz77-work/stage <<'EOF'
import hashlib, os, sys
REPO = "/root/btc-5m-twap/"
DEST = sys.argv[1]
OWN = {"engine/km1-bot.py": "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2",
       "research/tz77-km1-v4.py": "16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a",
       "b-deploy.sh": "3bdf7a23631491a77b24e974bf617171603af5bf9e33d07c28c11bfee16039af"}
K2 = "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"
T56 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"
T58 = "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"
UNIT = "4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6"
V3 = "83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499"
T72 = "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34"
COPY = {"research/tz56-k0-favourite.py": ("research/tz56-k0-favourite.py", T56),
        "research/tz72-km1-v3.py": ("research/tz72-km1-v3.py", T72), "v3/km1-bot.py": ("engine/km1-bot.py", V3)}
for d in ("engine/", "v3/"):
    COPY.update({d + "k2-bot.py": ("engine/k2-bot.py", K2), d + "tz56-k0-favourite.py": ("research/tz56-k0-favourite.py", T56),
                 d + "tz58-kalshi-host.py": ("research/tz58-kalshi-host.py", T58),
                 d + "km1-bot.service": ("deploy/systemd/km1-bot.service", UNIT)})
with open(REPO + "CryptoTZ/TZ-77-km1-v4.md", encoding="utf-8") as fh:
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
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest())
EOF
```

| path | appendix | lines | bytes | SHA-256 |
|---|---|---|---|---|
| `engine/km1-bot.py` | A | 4,127 | 249,043 | `184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2` |
| `research/tz77-km1-v4.py` | B | 1,463 | 80,399 | `16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a` |
| `b-deploy.sh` | C | 112 | 6,404 | `3bdf7a23631491a77b24e974bf617171603af5bf9e33d07c28c11bfee16039af` |

**This table is the one place the three files' lines, bytes and hashes are written**, beside the script that checks them
and the two of them that name KM1's fourth version; the others are map §0's rows. `engine/` is KM1's fourth version and
the four files beside it, `v3/` its third and the same four. Fourteen lines, or BLOCKED. Two abbreviations, each written
out in full in every block the Boss may be handed:

- **`I0`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz77-work/stage/research/tz77-km1-v4.py`, and
  **`I`**, the same of `/root/tz77-work/wt/`, the committed instrument, from §3.1 on; each run from `/root/tz77-work`,
  which every mode asserts;
- **`K M`** — the instrument's mode `M` on the Kalshi host: `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o
  ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz77-work && nice -n 19 /usr/bin/python3 -I -B
  tz77-km1-v4.py M'`.

**The self-tests, before the first use on each host** (CANON PART VI, its eighth rule), each a background command: here,
`I0 selftest /root/tz77-work/stage/v3 /root/tz77-work/stage/engine` into `logs/01-selftest.log` — **`SELFTEST PASS: 61
of 61 checks`**, then TZ-56a's **`SELFTEST PASS: 67 of 67 checks`**, then **`SELFTEST PASS: the capture host's 4 of 4
checks`** — and KM1's fourth version's own, `cd /root/tz77-work/stage/engine && nice -n 19
/root/tz04a-env/venv/bin/python -B km1-bot.py selftest` into `logs/01-km1-selftest.log` — **`SELFTEST PASS: 180
checks`** — or BLOCKED.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-20-b`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **100** rows — **97** `frozen`, each asserted equal in lines, bytes and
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
TZ=UTC systemctl show adv3-bot.service liq-guard.service ssh.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
test -e /root/tz70a-work; echo "tz70a-work exit=$?"
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `157,499,106` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold.

### 0.4 Resource floors, in exact bytes

**The capture host's memory: `157,499,106` bytes available** — TZ-56a's floor, `2 × ⌈65,679,360 × 1.199⌉` (map §6,
memory): every mode of the instrument peaked under `65,679,360` bytes in the Architect's runs under Python 3.12.3 on
2026-12-20, `65,531,904` at most, its self-test's with TZ-56a's; KM1's own self-test, alone, at `82,767,872`. **Its
disk: `4,361,691,000` bytes free while the instrument writes and `5,661,691,000` at the start** — the host's
`2,000,000,000` and a day of the fastest drain map §6 records there, `2,361,691,000`, then this run's bound,
`1,300,000,000`: KM1's records, at most about `400,000,000` bytes — two weeks at some fifteen thousand orders a day, as
TZ-72's report counted `15,607` in KM1's first twenty-five hours, make `142,587,126` bytes of `orders.jsonl` in the
Architect's model of them, and the journal as much again or more — their stream and their gzipped copies, a tenth of
them each; the worktree, about `29,000,000`; and §9's forensic copies of what no Release holds.

**The Kalshi host.** This run writes there the files §0.6 copies, under `1,100,000` bytes, its logs and the self-tests'
trees, under `10,000,000` while they run: KM1's records leave it as a stream, so a short `/` stops no part of the read.
**KM1's own floors at a start** are §1.4's D5 and D6: `3,247,483,648` bytes available on `/` — KM1's own,
`2,247,483,648` (`DISK_FLOOR`), under which it holds, and `1,000,000,000` over it — and `230,208,000` bytes of
`MemAvailable` (`MEM_FLOOR`). **KM1's memory at a start** is the orders it replays, two weeks of them: under
`100,000,000` bytes at its peak in the Architect's model of `210,000` orders and `4,100` fills, against its unit's
`MemoryMax` of `192M`.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED where
it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-77*' 'refs/tags/tz-77*'; echo "refs exit=$?"
```

### 0.6 The Kalshi host — its access, its identity, its logins, and this run's files on it

Into `logs/06-access.log`:

```
K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; }
K true; echo "access exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh-keygen -lF kalshi-host
K 'hostname -s; id -un; test -e /root/tz77-work; echo "work tree exit=$?"; sha256sum /root/km1-bot-svc/km1-bot.py /root/km1-bot-svc/k2-bot.py /root/km1-bot-svc/tz56-k0-favourite.py /root/km1-bot-svc/tz58-kalshi-host.py /root/km1-bot-svc/km1-bot.service; test -e /var/lib/km1-bot/stop.json; echo "stop record exit=$?"; systemctl show km1-bot.service k2-bot.service kalshi-attest.timer -p Id -p ActiveState -p UnitFileState; df -B1 --output=avail /'
K 'mkdir -p -m 0700 /root/tz77-work/logs'; echo "mkdir exit=$?"
(cd /root/tz77-work/stage && tar -cf - engine v3/km1-bot.py b-deploy.sh -C research tz77-km1-v4.py tz72-km1-v3.py) | K 'tar -C /root/tz77-work -xf -'; echo "copy exit=$?"
K 'cd /root/tz77-work && sha256sum engine/* v3/* b-deploy.sh tz77-km1-v4.py tz72-km1-v3.py'
K 'cd /root/tz77-work/engine && /usr/bin/python3 -B km1-bot.py host'; echo "KH exit=$?"
```

**`access exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned host key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types beside it allowed; `root`; `work tree exit=1`;
KM1's five files at §0.1's SHA-256 of `v3/`; `mkdir exit=0`, `copy exit=0` and the nine files at §0.1's SHA-256; `KH
PASS: 5 of 5` and `KH exit=0`** — KM1's own read of the host's identity (`mode_host`). Anything else is BLOCKED; KM1's
stop record, the units' states and the room are read here and judged by §1.4 alone. Where the host does not answer at
all — `access exit=255` — the report says so first: **the host is down or out of reach, and KM1 with it**, and the
Boss's step is the server's restart in Vultr's panel. Where `mkdir` or the copy says `No space left on device`, it says
first that `/` there is full, and gives the Boss §3.4's words for the studio's architect, the bytes `df` printed in
them.

**G-LOGINS** (map §7 item 212), into `logs/06-logins.log`, a background command:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/km1-bot-svc && nice -n 19 /usr/bin/python3 -B k2-bot.py logins' >> /root/tz77-work/logs/06-logins.log 2>&1; echo "logins exit=$?" >> /root/tz77-work/logs/06-logins.log; echo "sessions of another address but the Boss's own of 2026-11-28: $(grep 'ANOTHER ADDRESS$' /root/tz77-work/logs/06-logins.log | grep -c -v 'SESSION root on pts/0 at 2026-11-28T15:07:04Z: ANOTHER ADDRESS$')" >> /root/tz77-work/logs/06-logins.log
```

K2's `mode_logins`, from the copy of K2's file KM1 loads, its hash read above. **`L2`, `L3`, `L4` and `L5`, each `PASS`,
go on**: every login the journal holds since the host's boot was root's, from this host and by the Executor's key — or
one of 2026-11-28's two kinds TZ-72 §0.6 names — every network session likewise, and no other key is authorized. `L1` —
the journal still holding the boot's first minute — decides nothing here: the host booted on 2026-11-28 and its journal
is bounded. **Where `L1` reads `FAIL`, `L3` may read `FAIL` with it and the run goes on, only where the last line counts
`0`:** journald drops its oldest days, the sooner where `/` is short, and with that day's the acceptance by which
`mode_logins` knows the one session of the Boss's own, root's at 15:07:04 UTC on 2026-11-28, which every G-LOGINS since
TZ-59b has read (map §7 item 220). **Any other `FAIL` of the four is BLOCKED**, KM1 is not started, and the report tells
the Boss first of all to delete the keys `k1-stockholm` and `km1-stockholm` in his Kalshi account at once, and which
login failed, by its instant.

**The self-tests there**, background commands: `K 'selftest /root/km1-bot-svc /root/tz77-work/engine'` into
`logs/06-selftest.log` — **`SELFTEST PASS: 61 of 61 checks`**: KM1's installed third version stopped on its own
stand-in of Kalshi as on 2026-12-19, and the fourth over the tree it left — and KM1's fourth version's own, in a scope
whose memory is its unit's, so that a peak above it ends the test and nothing beside it, into `logs/06-km1-selftest.log`:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz77-work/engine && systemd-run --scope --quiet -p MemoryMax=192M -p MemorySwapMax=0 nice -n 19 /usr/bin/python3 -B km1-bot.py selftest' >> /root/tz77-work/logs/06-km1-selftest.log 2>&1; echo "km1 selftest exit=$?" >> /root/tz77-work/logs/06-km1-selftest.log
```

**`SELFTEST PASS: 180 checks`** and `km1 selftest exit=0`, or BLOCKED. Each runs in a tree of its own, which it removes;
no request leaves the host.

---

## 1. What is known, what the fourth version changes, and what this run decides

Function names are Appendix A's, or Appendix B's where the instrument is meant.

### 1.1 What stopped KM1

**Its own message** [read 2026-12-20, as the Boss sent it]: `UNCONFIRMED — the record of
KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s`; its cash reconciled; `3,716` positions
settled, `3,216` won, `−1.27` USD, `−0.34` cents a contract; `118` open at a cost of `10.40` USD; `185` bids resting;
`1,297` units final, its reading at `1,200` EARN `−4.4` and NO EARN `1.75` against `5.99`.

**The market's public trades** [read by the Architect the same day]: at 21:32:37 UTC on 2026-12-19 one taker of Yes at
`0.15` filled every bid for No at `0.85` — `43.28`, `44.00`, `7.00` and last `0.10` contracts, the one trade of that
size on the market and KM1's price. Kalshi listed the fill and moved the cash; its listing of the market's orders still
did not hold the order ten minutes later. The market settled No: the position won.

**The rule in the code, a defect of the Architect's:** an order gone from the resting orders whose record Kalshi does not
list for `PENDING_MAX_S`, ten minutes, stops KM1 for good (`resolve`, third version). On KM1's own stand-in of Kalshi, a
record listed `120`, `540` and `660` s late costs nothing, and one listed `1,500` s late or never stops it `681` s after
the fill [measured there, 2026-12-20]. **It has siblings in the same code:** a settlement listed more than ten minutes
after its position is gone (`confirm`, `660` s on the stand-in); the cash apart for thirty minutes, which stopped K2
(map §7 item 238); the key refused three times running; the host's clock; the room on `/`. Each is a state that ends by
itself, each was a stop that nothing but a hand on the host undoes, and CANON PART IV had the rule — a balance in motion
is a hold and never a stop — which TZ-71 gave to the cash alone.

### 1.2 KM1's fourth version — every change, and nothing beside them

**The stops that stay**, each final, its bids cancelled, nothing sold: «Стоп»; its loss limit, `LOSS`; its reading, `NO
EARN`; a fill, settlement or resting order not its own, `FOREIGN`; a fill of its that took liquidity, `TAKER`. **No state
that ends by itself stops it:**

| the state | the third version | the fourth |
|---|---|---|
| an order gone from the resting orders, its record not listed | a stop after `600` s | its fills fill it whole — closed by them (`whole`); else it waits: its key takes no bid, its money is counted at its most, nothing else halts; a day after its window's end it is closed with the fills it has (`resolve`) |
| Kalshi's records apart — an order's fill, a position | a stop after `600` s | nothing for a day, `LAG_MAX_S`, where Kalshi's own lag explains it — a fill its order's record counts already, a position gone whole with its settlement unlisted, a market where an order of ours is open — and a hold past it; a hold after `600` s where nothing explains it (`confirm`) |
| the cash apart at three still reads | a hold, a stop after `1,800` s | a hold, however long; none where the rows Kalshi owes could explain it, `0.10` USD a market at most (`reconcile`, `owes`) |
| the key refused three times running; the clock off; the account unread for `600` s; `/` under its floor | a stop — the unread account passed over | a hold (`Wait`, `step`, `health`) |
| a start while Kalshi does not serve the account | an error, and systemd's restart, five an hour at most | it waits in a hold and reads again every `60` s, «Стоп» and «Статус» answered (`begin`) |

**The hold** (`hold`, `unhold`): every resting order of subaccount `1` cancelled, none placed, no listing read; the
ledger read every `60` s; a bid still on the book while it stands cancelled again; **lifted by the first whole read of
the account that agrees, reconciles and finds the clock and the room held** — `500,000,000` bytes over the floor where
the room made it — its bids placed again at once. The Boss is told once, and once more after thirty minutes, each time
without a sound and that nothing is asked of him.

**What it reads more carefully:** Kalshi's fills back to the placement of the oldest order whose rows it still owes, not
an hour alone; a settlement listed before the fill of its market waits for it and is no stranger's; a final, empty order
leaves memory an hour after its window, not ten minutes; from 2026-12-24 Kalshi's `409` `order_in_progress` is looked up,
not taken for a refusal (`ledger_cycle`, `ingest`, `dead`, `create_kind`). **The reprove's last reads** ask of its own
orders what they asked of every order, and of the rest what the unit asks: nothing apart but by Kalshi's lag
(`final_reads`). `status` reads two weeks of orders in seconds.

**«Сделки», a third button** (`trades_text`): the trades themselves — the last day's count, won, lost and sum; the last
fifteen settled and the last eight bought, newest first, each with Kalshi's own name of its market, its side, price and
result, to a hundredth of a cent. It reads KM1's own ledger and the names, and changes nothing: **Telegram still places,
sizes, prices, moves and starts nothing** (CANON PART IV). **No message sounds from 23:00 to 08:00 in Batumi**
(`asleep`), a stop's among them: the rule of 2026-12-07, which the third version kept for its reminders alone.

**Unchanged:** the rule — the band, the best bid joined, one bid a key, `0.10` contract, held to settlement; the ceiling
and the loss limit; the reading and its units, its record carried on; the cadences; the digest three times a day, the
attestation's reminders, «Стоп» and «Статус»; the unit's file, its key, its subaccount; every order's request.

### 1.3 What is read, and kept

`why` reads the host and writes nothing. `records` sends KM1's record files — its state, orders, series, prove and stop
records, journal and service log — and Kalshi's own rows of subaccount `1` since KM1's start — every fill, settlement,
position and resting order — and KM1's trades as one table, in one gzip stream to the capture host: every UUID cut to its
first eight characters; KM1's token, its chat's id, its Key ID and every form a secret or an address takes masked and
counted (`Scrub`); each file closed by a line with its lines, bytes and SHA-256, to which `unpack` holds it. **KM1's
results are printed from Kalshi's rows by KM1's own ledger** — every position settled, by day, by price and by category,
its cost, its fees and its result to the cent, and its reading at every 100th unit made again (`results`) — **and the
order its stop names, as Kalshi lists it now**, its instants with it (`stopped_order`). Of all of it, this run's one
decision reads §1.4's checks alone.

### 1.4 Whether the fourth version starts — the table and the six checks

| KM1's stop | class | what follows |
|---|---|---|
| `UNCONFIRMED`, `UNRECONCILED`, `DISK`, `CLOCK`, `AUTH` | `CLEAR` | a state that ends by itself, read again now — the ground the Boss's message names is the first |
| «Стоп» | `CLEAR` | the Boss's button: his `EXECUTE TZ-77` is his word to start it again — the message that delivers this TZ says so |
| `NO EARN`, `LOSS` | `FINAL` | its own measurement, or its loss limit: it stays stopped, and the verdict says what becomes of the maker's live step |
| `FOREIGN`, `TAKER`, any other ground | `READ` | it stays stopped: the Architect reads its records first |
| no stop record, systemd running it | `RUNNING` | nothing is touched: it runs |
| no stop record, not running | `CLEAR` | turned off on the host, ended by the kernel, or restarted too often by systemd |

**On `CLEAR`, the fourth version is installed only where all six hold** (`decide_checks`): **D1** the class; **D2**
KM1's third version, its three frozen files and its unit file as TZ-72 installed them, the unit enabled, and that
version's prove record read PASS; **D3 the fourth version's own start and ledger, run dry on Kalshi's records of that
minute** — `load_venue` and three passes of `ledger_cycle`, its every write, message, order, cancel, hold and stop
refused — raise no stop and no hold, find nothing apart but by Kalshi's own lag, reconcile the cash to KM1's own
tolerance or to the rows Kalshi owes, hold the clock and see no order resting; run again every `60` s while they do not,
ten runs at most; **D4** its reading, carried on over every position settled since, not `NO EARN`; **D5** and **D6**,
the room and the memory, §0.4. **`DECIDE START: 6 of 6`, or `DECIDE HOLD:` and the checks that failed.** After `START`,
B-DEPLOY (§3.4) clears the stop record by the third version's own `clear-stop`, puts the fourth in its place, proves it
by its own `reprove` and starts it.

### 1.5 What this run does not decide

**Whether KM1 earns: its reading does, at every 100th unit, as TZ-64 §1.5 fixed it.** Over `3,716` settled positions it
has kept `−0.34` cents a contract where KM0 measured `+2.72` of every maker's fills: the Architect writes the better
rule, KM2, on this run's records, with a gate and a reading of its own, beside KM1 and not in its place (map §9 O9).
**Nor is KM1 moved to the main account**, where Kalshi's app would show it: the place is KM2's, and until then the
trades are the Boss's to see by «Сделки» and, of everything to this run's instant, in the table its Release carries.

### 1.6 The outcomes, fixed before the run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing of KM1's touched, KM1 as it was |
| G-STREAM or G-RECORDS FAILs twice | B-DEPLOY and G-LIVE are not run: KM1 stays stopped, its records not whole off its host. Where the last `unpack` printed its `G-RECORDS FAIL` line with `forms found 0` — every file that came is whole, KM1's own among them, Kalshi's rows wanting — §3.6 publishes what came; where it printed none, §3.6 is not run. The report says which file is wanting and why |
| `B-DEPLOY END exit=0` | KM1's fourth version runs; G-LIVE 20 minutes after its start |
| `exit=5`, `DECIDE HOLD: D5`, and no other check | the room is the studio's to give back (map §7 items 233 (2) and 250 (3)): §3.5 and §3.6 first, then §3.4's words to the Boss, and B-DEPLOY again on his word «готово», three times at most; on «позже», or with no word, the next row but one |
| `exit=5`, `DECIDE HOLD: D6`, and no other check | memory in use passes: B-DEPLOY again ten minutes on, `sleep 600 &&` before the same block, three times at most, then the next row |
| `exit=5`, any other | KM1 stays stopped on its third version, its stop record standing; the report names each check that failed |
| `exit=6`, `DECIDE RUNNING` | nothing is touched, and G-LIVE is not judged |
| `exit=1`, the FAIL at G-REPROVE with `G-POST FAIL` and `bids []` | no market gave KM1 a bid at that minute: B-DEPLOY once more, `sleep 1800 &&` before the same block, then the next row |
| `exit=1`, any other | G-RESTORE's line: KM1's third version back, KM1 stopped, its stop record standing; the report quotes the FAIL and the lines before it |
| G-LIVE FAILs | the report names the check; KM1 is left as it runs, its own holds and stops guarding its money, and the verdict decides |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/km1-bot.py`, replaced, byte for byte Appendix A's, and `research/tz77-km1-v4.py`, new, byte for byte Appendix
   B's, on branch `tz-77-km1-v4`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-77-km1-v4-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and the
   exemption to item 7 below.**

**Remote objects it creates:** the branch, its pull request, and the Release `tz-77-km1-records`.

**The capture host.** *Written:* `/root/tz77-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. *Removed, under
§3.6 and §9 alone:* `/root/tz77-work/` with its worktree, and the directories `I scratch` names earlier.

**The Kalshi host.** *Written and removed by §9:* `/root/tz77-work/**`; KM1's self-test's trees, under `/tmp`, by
itself. *Changed, by B-DEPLOY alone and only on `DECIDE START`:* **`/root/km1-bot-svc/km1-bot.py`**, replaced `0600` —
or put back by G-RESTORE; **`/var/lib/km1-bot/`**, by KM1's own modes — its stop record moved into its history and its
chat read past by `clear-stop`, a prove record and its own records by `reprove` — and its stop record put back by
G-RESTORE; `km1-bot.service`'s failed state reset and the unit started, stopped by G-RESTORE alone. From then KM1 writes
its own records as it runs. *Units:* the transient `tz77-deploy-<second>.service`, which runs B-DEPLOY, and the
transient scope of §0.6's self-test. *Read:* §0.6's; KM1's tree, its record and, by `records`, `decide` and KM1's own
signing modes alone, its credentials; the attestation's record; its own systemd and kernel journals; `/proc`; the sizes
of the host's directories by `du`; Docker's own account of its room; and G-STUDIO's reads, TZ-72's.

**Prohibited, each absolutely:**

1. No committed file is modified but `engine/km1-bot.py`, on the branch alone; on `main` every `frozen` row of map §0 is
   byte-identical at run end.
2. **No file of KM1's is written, moved or removed by anything but B-DEPLOY's replacement, G-RESTORE and KM1's own
   modes:** the instrument's hook refuses every write on the Kalshi host in every mode of its own (`policy`), and KM1's
   hook, under its mode `ready`, beside it.
3. **No other unit's tree or credential is opened** on either host — K2's record, code, key, token and chat, the
   attestation's reader's code, root's SSH files, `/etc/shadow`; on the capture host every store and unit's tree of map
   §3. **Named exemptions, shell reads alone:** §0.3's `df`, `find` and `grep -c` of the recorder's store; §0.6's states
   of `k2-bot.service` and `kalshi-attest.timer`, and K2's own `logins`, which reads the host's login records and each
   account's authorized keys by fingerprint.
4. **No unit is started, stopped, signalled, enabled or disabled but `km1-bot.service`, started by B-DEPLOY and stopped
   by its G-RESTORE**, and the two transient ones above; no unit file is edited. No key, token, account, file system,
   package or setting of either host is changed; nothing of the studio's is touched, whatever G-STUDIO and `du` read.
5. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77).
6. **No process** of the instrument's but `systemctl`, `journalctl`, `du` and `docker` in `why`, and `docker` there for
   `system df`, `info`, `ps` and `inspect` alone; `systemctl` in `decide` and `live`; `git` and `stat` on the capture
   host; KM1's own modes as the header names them, `systemctl` in its `unit`, its self-test's stand-ins of it; and the
   shell's own commands as §0, §3, §9 and Appendix C name them.
7. Nothing is pushed to `main` except the report of item 2 above; no dataset, archive or binary enters git history.
8. **No address, private key, token, chat's id, whole Key ID or whole order id is printed, copied or published**: every
   text of the host's that `why`, `decide` and `live` print passes `cut`, every line `records` sends passes `Scrub`, and
   G-PRINT reads every log (§3.8). This binds the Executor's own reads (map §7 item 118): no file of `/etc/kalshi-bot`,
   `/var/lib/km1-bot` or `/root/.ssh` is printed by any command but this TZ's.
9. **Nothing of subaccount `0`, nor of any account but subaccount `1`, is asked for, printed or published**: KM1's key
   reads its own subaccount alone (map §6, Kalshi's subaccounts and keys).

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **Where the session's container restarts and loses a background command**, the same block is run
again; each appends under a new `date -u` line. **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and
B-RECLAIM-OWN without its `worktree remove`; after it, the run goes to §3.8 and §9.

### 3.1 The branch and its two files

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-77-km1-v4 /root/tz77-work/wt origin/main
install -m 0644 /root/tz77-work/stage/engine/km1-bot.py /root/tz77-work/wt/engine/km1-bot.py
install -m 0644 /root/tz77-work/stage/research/tz77-km1-v4.py /root/tz77-work/wt/research/tz77-km1-v4.py
sha256sum /root/tz77-work/wt/engine/km1-bot.py /root/tz77-work/wt/research/tz77-km1-v4.py /root/tz77-work/wt/research/tz56-k0-favourite.py
git -C /root/tz77-work/wt add engine/km1-bot.py research/tz77-km1-v4.py
git -C /root/tz77-work/wt commit -m "TZ-77: KM1's fourth version - a state that ends by itself a hold and never a stop, «Сделки»; the run's instrument - engine/km1-bot.py, research/tz77-km1-v4.py"
git -C /root/tz77-work/wt diff --numstat origin/main HEAD
git -C /root/tz77-work/wt push -u origin tz-77-km1-v4; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-77-km1-v4
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's three hashes; `--numstat` two lines, `655` and `123` with
`engine/km1-bot.py`, §0.1's line count and `0` with the instrument's path; `ls-remote` the commit the worktree's `HEAD`
names. Where `git push` fails on the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6,
git remote). Then `gh pr create --base main --head tz-77-km1-v4 --fill` into `logs/31-pr.log`. **B-DEPLOY is not run
before the push is read on `origin`:** the code the host runs is the branch's.

### 3.2 `why` — the stop and its host

A background command, some minutes at most — `du` walks the whole of `/`:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz77-work && nice -n 19 /usr/bin/python3 -I -B tz77-km1-v4.py why' >> /root/tz77-work/logs/32-why.log 2>&1; echo "why exit=$?" >> /root/tz77-work/logs/32-why.log
```

Its last line but two is `G-WHY READ: class <FINAL, CLEAR, READ or RUNNING>; …`; `exit=4` — the stop record or the
unit's state did not read — is BLOCKED. **G-STUDIO is a report here, as in TZ-72** (map §7 item 233, revised): each
condition that fails, and the directories that take `/`'s room, go into the report's §6 for the Boss to give the
studio's architect.

### 3.3 `records` and `unpack` — G-RECORDS

A background command:

```
cd /root/tz77-work && rm -rf records && date -u >> logs/33-records.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host 'cd /root/tz77-work && nice -n 19 /usr/bin/python3 -I -B tz77-km1-v4.py records' > stream.gz 2>> logs/33-records.log; echo "records exit=$?" >> logs/33-records.log; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz77-km1-v4.py unpack stream.gz >> logs/33-unpack.log 2>&1; echo "unpack exit=$?" >> logs/33-unpack.log
```

**`G-STREAM PASS` and `records exit=0`, then `G-RECORDS PASS: …` and `unpack exit=0`.** The block is run once more where
either FAILs — a dropped connection cuts a stream, and `unpack` says so; where Kalshi's rows do not read, `records` sends
KM1's own files whole, names Kalshi's last answer and ends `G-STREAM FAIL`, `exit=4` — and after a second FAIL §1.6's row
says what is run. `logs/33-records.log` holds KM1's results and the order its stop names as Kalshi lists it now.

### 3.4 B-DEPLOY — the table, the six checks, the fourth version in the third's place, its reprove and its start

**It is run only after §3.1's push, §0.6's self-tests, G-LOGINS, G-WHY and G-RECORDS PASS.** Appendix C, on the Kalshi
host under `systemd-run`, so that no dropped connection ends it; one paste, a background command, the Executor's attempt
first and the Boss's where it is refused:

```
cd /root/tz77-work && K() { ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "$1"; } && E() { K 'grep -c "B-DEPLOY END exit=" /root/tz77-work/logs/60-deploy.log 2>/dev/null'; } && n=$(E; true) && { date -u; K 'systemd-run --unit=tz77-deploy-$(date -u +%s) --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz77-work/b-deploy.sh'; echo "run exit=$?"; } >> logs/34-start.log 2>&1; for _ in $(seq 1 170); do tail -n 1 logs/34-start.log | grep -qx 'run exit=0' || break; sleep 30; e=$(E); [ "${e:-0}" -gt "${n:-0}" ] && break; done; K 'cat /root/tz77-work/logs/60-deploy.log' > logs/34-deploy.log; tail -n 40 logs/34-deploy.log
```

`run exit=0` — anything else has started nothing, and the block is run once more — then its log whole in
`logs/34-deploy.log`, every run of it under its own `BEGIN`, its last line **`B-DEPLOY END exit=N`**: `0` KM1's fourth
version runs; `5` HOLD; `6` RUNNING; `1` a FAIL, named above it. **Its steps, each gated on the one before it:** KH; the
staged bytes; `decide`, §1.4 — `START`, or nothing is touched; KM1's stop record kept aside in the work tree and cleared
by the third version's own `clear-stop`; `km1-bot.py` replaced `0600`, its five files read back; **G-REPROVE** — KM1's
own over its own state (`reprove_flow`): at most three bids of its own rule placed and read resting, a post-only bid at
the ask refused, one bid cancelled, its own stop, every record of these final, the cash reconciled — and its stop
cleared; `since=` and the start; **G-UNIT**, 20 s after the unit's start line, which is waited for five minutes at most
— active, running, enabled, not restarted, its memory's protection printed. **A FAIL after the replacement runs
G-RESTORE:** the unit stopped where it started, its bids cancelled by its own shutdown; the stop record the run found
put back; the third version's bytes put back and read; KM1 stopped. **KM1's own messages of its reprove's stop and of
its start reach the Boss's chat then.** The loop's bound, 85 minutes, is `decide`'s twenty at most, the reprove's forty
and the rest; past it the report says where the log stands. §1.6 says when the block is run again.

**Where `DECIDE HOLD: D5` stands alone**, the Executor gives the Boss these words in Russian once §3.6 has ended, each
`<…>` filled from a line of `logs/34-deploy.log` or `logs/32-why.log`, and waits for his answer in the session:

> Бот не запущен: на диске его сервера мало места. Перешлите архитектору студии: «На диске `/` сервера в Стокгольме
> свободно <D5's bytes> байт, нужно не меньше 3 300 000 000. Больше всего занимают: <the five largest `WHY room taken`
> lines but `/`'s own>. Docker: <the `WHY Docker` lines>. Освободите место студии — неиспользуемые образы и кэш Docker,
> готовые рендеры, старые журналы — и перенесите её данные на отдельную файловую систему фиксированного размера, как
> условлено 5 декабря.» Когда место освободится, напишите здесь «готово» — бот запустится, если все проверки пройдут.
> Если сегодня не получится — «позже».

Nothing of the studio's is freed, moved or stopped by this run. Where none of those five lines is the studio's — under
`/srv` or `/var/lib` — the words are not given: the report says what takes the room, and KM1 stays stopped.

### 3.5 The directories beside this session

`I scratch "$(dirname "$S")"` into `logs/35-scratch.log` — its argument the session's own directory, one level above `$S`
— names each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the
earlier ones alone, one paste:

```
cd /root/tz77-work && date -u >> logs/35-reclaim-scratch.log && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz77-work/wt/research/tz77-km1-v4.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/35-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/35-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.6 The pack, B-UPLOAD, and G-TAG, G-UPLOAD and G-DOWNLOAD

`I pack` into `logs/36-pack.log`, twice: every unpacked file as one gzip member under `release/`, each name, bytes and
SHA-256 printed, `release-set.json` and `release-notes.md` written by the first run and asserted byte for byte by the
second. **B-UPLOAD**, one paste:

```
cd /root/tz77-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-77-km1-v4 | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-77-km1-records --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-77 KM1 records" --notes-file release-notes.md --latest=false >> logs/36-upload.log 2>&1 && gh release upload tz-77-km1-records --repo seahomebatumi-ai/btc-5m-twap release/*.gz >> logs/36-upload.log 2>&1; echo "exit=$?" >> logs/36-upload.log; date -u >> logs/36-upload.log
```

`exit=0` and its date. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files
and nothing else; the Release is never deleted. At least `120` s after that date (map §6, GitHub Releases), by a
background command, `I verify` into `logs/36-verify.log` (TZ-56a's `mode_verify`): **`G-UPLOAD PASS: n of n … G-DOWNLOAD
PASS: n of n … G-TAG PASS`**, `n` the pack's assets.

### 3.7 G-LIVE — KM1 since its start, where B-DEPLOY started it

A background command, which waits until `1,200` s after the start — twice `PENDING_MAX_S` — and reads:

```
cd /root/tz77-work && N=$(grep -o 'since=[0-9]*' logs/34-deploy.log | tail -n 1 | cut -d= -f2) && w=$(( N + 1200 - $(date -u +%s) )) && { [ "$w" -le 0 ] || sleep "$w"; } && date -u >> logs/37-live.log && ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=QUIET kalshi-host "cd /root/tz77-work && nice -n 19 /usr/bin/python3 -I -B tz77-km1-v4.py live $N" >> logs/37-live.log 2>&1; echo "live exit=$?" >> logs/37-live.log
```

**`G-LIVE PASS: 5 of 5`** (`live_checks`): the unit active and running; no stop record; one start since, the fourth
version's by its own journal, no error and no stop; two complete passes of the scan at least; bids placed and resting
since. A hold since, its ground and its end are printed and decide nothing but by the passes it took away.

### 3.8 The closing reads, and G-PRINT

§0.3's commands again into `logs/38-host.log`; `git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-77*'
'refs/tags/tz-77*'` into `logs/38-refs.log`. Then, into `logs/38-print.log`:

```
cd /root/tz77-work && grep -H -c -E '(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)' logs/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '[0-9]{8,10}:[A-Za-z0-9_-]{35}|PRIVATE KEY|ghp_|github_pat_' logs/* | grep -v ':0$'; echo "G-PRINT secret grep exit=$?"; grep -H -c -E '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' logs/* | grep -v -E '^logs/(03-host-gate|35-scratch|35-reclaim-scratch|38-host)\.log:|:0$'; echo "G-PRINT UUID grep exit=$?"
```

**G-PRINT** — no log holds an IPv4 address, a token's or a private key's form, or a whole UUID but the session
directories' names the four logs named print: all three `grep`s list no file, each `exit=1`. Where it FAILs, the report
names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's fourteen lines; the four self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it | `logs/00-` to `06-` |
| **G-WHY** | `G-WHY READ: class …` (`mode_why`) | `logs/32-why.log` |
| **G-STREAM, G-RECORDS** | `G-STREAM PASS`; `G-RECORDS PASS` — every file as sent, the seven needed, no form found (`unpack_flow`) | `logs/33-records.log`, `logs/33-unpack.log` |
| **B-DEPLOY** | `DECIDE START: 6 of 6`; the five files at the fourth version's SHA-256; `G-REPROVE PASS`, each of its six gates; `G-UNIT PASS`; `END exit=0` — or `DECIDE HOLD`, `exit=5`, and `DECIDE RUNNING`, `exit=6`: each an answer | `logs/34-deploy.log` |
| **G-RESTORE**, where B-DEPLOY FAILs after the replacement | `G-RESTORE PASS`: the third version's bytes read back, KM1 stopped with a stop record | `logs/34-deploy.log` |
| **G-LIVE** | `5 of 5`, where B-DEPLOY started KM1 | `logs/37-live.log` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `n of n` each, `n` the pack's assets | `logs/36-verify.log` |
| **G-PRINT** | three `exit=1` | `logs/38-print.log` |

**§0 alone BLOCKs, with `why`'s `exit=4`.** The verdict this TZ exists for is **KM1 running on its fourth version, or the
check that keeps it stopped; why it stopped; and its records public**.

---

## 5. The code, and what proves it

**KM1's fourth version**, Appendix A, is the third's bytes with the changes §1.2 names and no other; its frozen files —
K2's rules, TZ-58's signing and client, K0's test — load as before by their SHA-256, K2's two names that hold the chat's
buttons and commands now its own (`KEYBOARD`, `tg_command`). **Its self-test, `180` checks,** keeps the third's and adds
a world for every state that ends by itself, KM1 serving its own stand-in of Kalshi and Telegram, each turn of its loop
a minute: the order of 2026-12-19 filled whole with its record nowhere; an order gone with no record; a settlement
listed late, a deposit beside it; a fill listed over an hour late, its market settled before it; records apart with
nothing to explain them; the key refused, its bids left on the book kept or cancelled; the clock; the account unread;
the room; a start Kalshi does not serve; «Стоп», «Статус» and «Сделки» in each; the reprove beside all of these, and
failing on an order of its own with no record; the trades' lines to a hundredth of a cent; his night. **Each of `46`
defects put back one at a time fails it**, the five old stops among them. **On the stand-in the stop of 2026-12-19 is
repeated:** the third version stops `681` s after the fill, the fourth trades on.

**The instrument**, Appendix B, is TZ-76's, which was tested and never run, over two versions: standard library alone.
On the capture host it runs TZ-56a's committed instrument, loaded from beside it by its SHA-256 and pointed at this TZ's
paths and identity (`capture`, `K0_SET`) — `fingerprint`, `number`, `scratch`, `verify` and `reclaim`, as TZ-74 and
TZ-75 ran them. On the Kalshi host it loads KM1's fourth version from the work tree by the SHA-256 of its five files
(`load_km1`) and runs it only as `Reader`, a unit of KM1's own class whose every path that writes, sends, orders,
cancels, holds or stops is overridden in memory or refused, over `GetOnly`, KM1's own client with every request but a
`GET` refused; **two audit hooks beside each other refuse every write there whatever asks for it.** G-STUDIO is TZ-72's
committed reader, loaded by its SHA-256. **Nothing of KM1's rule, fees, ledger, reconciliation or reading is written
again**: `results`, `trades_of` and `dry_run` call KM1's.

**Its self-test, `61` checks on each host, runs every mode under that mode's own policies** (map §7 item 219) over both
versions of KM1 and the host's processes stood in by scripts on `PATH`: KM1 trading on its third version and **stopped
by it as on 2026-12-19**; `why` over it, with no secret printed; `decide` by the fourth — `START` with the order's
record still unlisted, an account unread waited out by dry runs, a settlement listed late; the records sent, unpacked
and equal, every secret planted in them masked and counted; the trades and the results to the cent; the order the stop
names, listed and not; a stream cut short, changed, run on or short of a file refused; every ground of the table; each
of the six checks failing alone; a fill and an order not KM1's; the third version's `clear-stop`, the fourth's `reprove`
over the tree the third left, its start, and G-LIVE with each of its checks failing alone; and, over all that reads,
**KM1's tree byte for byte as it was and Kalshi asked for nothing but reads.**

**Measured by the Architect on 2026-12-20, deciding nothing on a host.** Both self-tests under Python 3.12.3 — the
instrument's `61 of 61`, TZ-56a's `67 of 67` and the capture host's `4 of 4`; KM1's `180`. **`69` defects of the
instrument and `46` of KM1's put back one at a time, each failing its self-test.** **Every block of §0 to §9, verbatim
from this file, on two booted doubles** — each an Ubuntu 24.04 under its own systemd, joined by their own `sshd`; the
Kalshi host's with KM1's five installed files, its unit file and its own stand-in of Kalshi and Telegram over TLS at
their names; the two pinned key fingerprints, and the hashes that follow from them, the doubles' own — `114` checks in
nine runs: **KM1 stopped `UNCONFIRMED` by its third version as on 2026-12-19, the order's record in no listing to the
end: its records published, `DECIDE START`, the fourth version installed, proved and started, G-LIVE `5 of 5` twenty
minutes on, «Сделки» answered in its chat, both hosts left clean, `35`;** no market with a bid to give — G-REPROVE
FAILs, G-RESTORE puts back the third version and the stop it found, no bid resting, and the same block run again starts
the fourth, `11`; its stop `NO EARN`, and a fill not its own, `FOREIGN` — `DECIDE HOLD`, nothing touched, its tree byte
for byte as it was, its records published, `15` and `15`; KM1 turned off with no stop record — started, and its stop on
the host cancels its bids, `9`; KM1 running — `DECIDE RUNNING`, the same process on, `8`; its key refused by Kalshi —
its own files published, G-STREAM and G-RECORDS FAIL, `14`; pull request #74 not merged — nothing begun, `2`; the boot's
first days lost from the journal — §0.6's rule, and one session more BLOCKED, `5`.

---

## 6. Cost

The self-tests: the instrument's `10` s, KM1's `53` s in the Architect's runs, a few times that on either host's one
processor. `fingerprint`, `number`, `scratch`: seconds. `why`: `du` over `/`, minutes at most, bounded at `900` s; its
other reads seconds each, the kernel's journal bounded at `300` s; KM1's journal's two weeks read once, seconds.
**`records`: two weeks' orders scrubbed in `21` s at the Architect's model of them, `840,000` lines**, the journal as
much again, several times that on the host; Kalshi's rows some tens of requests; KM1's `resolve` one request for each
bid its stop cancelled, about `190`, at ten a second. `unpack` and `pack`: the same lines again, some minutes.
**B-DEPLOY:** `decide` — a dry run about the same requests and `10` s of pauses, ten runs `60` s apart at most, under
`1,200` s, its fail-fast the tenth run; the reprove — a scan, its order path, and at most `300` reads of the ledger
`1.1` s apart, some twelve requests each, under `1,800` s, its fail-fast the last of them; G-UNIT's `320` s at most; the
reading loop's bound, `170` reads `30` s apart, `5,100` s of waiting and no compute. G-LIVE a wait of `1,200` s;
`verify` one download of each asset. **No check reaches `3,600` s of compute.**

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; fourteen lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 | the script's asserts |
| V2 | the self-tests on each host | the instrument's `SELFTEST PASS: 61 of 61 checks`, here also `67 of 67` and `the capture host's 4 of 4`; KM1's `SELFTEST PASS: 180 checks` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-20-b; anchors 6 of 6, 4 re-derived; rows 100: frozen 97 of 97 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §0.6 | the access, the hashes, `KH PASS: 5 of 5`; G-LOGINS, as §0.6 reads it | yes |
| V6 | §3.1 | §0.1's three hashes; two files on the branch, `655` and `123` lines of `engine/km1-bot.py`; the pull request opened | yes |
| V7 | `why` | its facts; `G-WHY READ: class …` | read |
| V8 | `records`, `unpack` | KM1's results; the order its stop names; `G-STREAM PASS`; `G-RECORDS PASS` | the two gates, yes |
| V9 | B-DEPLOY | `DECIDE …`; after `START`, `G-REPROVE PASS`, `G-UNIT PASS`, `END exit=0` | read |
| V10 | `live` | `G-LIVE PASS: 5 of 5`, or the FAIL it reads | read, where run |
| V11 | `pack` twice, B-UPLOAD, `verify` | one set of bytes; `exit=0`; `n of n` three times | yes |
| V12 | §3.5, §3.8 | each earlier directory removed, `exit=1`; G-PRINT three `exit=1` | yes |
| V13 | every mode of the instrument's | `refused by the hooks 0`; `PEAK` under `65,679,360` | recorded |
| V14 | §9 | `RECLAIM PASS`; `tz77-work exit=1` on both hosts; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`, each log whole: `why`'s, `records`' — KM1's results — `unpack`'s,
B-DEPLOY's and `live`'s; §0.3's, §0.6's and §3.8's reads; the pack's and the upload's lines. In `## 4. Gate`: §4's table
filled from the logs, and **§1.6's row the run took**. **First in the report, four plain lines for the Boss:** why KM1
stopped, and when; its result since 2026-12-06 — positions settled, won, the money — from `RESULT all`; whether its
fourth version runs, or the check that keeps it stopped; and his next action. Every figure is quoted from a line the
instrument or a block printed (map §7 item 82). The report names by SHA-256 `release-set.json`, `verify.json` and every
log it quotes.

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

In this order, once §3.7 and §3.8 have ended:

1. **The Kalshi host**, into `logs/9-kalshi.log`, one line, the Executor's attempt first:

```
ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'rm -rf /root/tz77-work; test -e /root/tz77-work; echo "kalshi tz77-work exit=$?"' >> /root/tz77-work/logs/9-kalshi.log 2>&1
```

   `exit=1`. Nothing of KM1's, K2's, the reader's or the studio's is removed.
2. **The raw copies of what the Release holds**, only where `verify` read G-DOWNLOAD PASS — each file of `records/` is
   the content of the asset of its name and `.gz`, which G-DOWNLOAD read back by its SHA-256; where it did not, both
   stay for `reclaim` to copy:

```
cd /root/tz77-work && grep -q 'G-DOWNLOAD PASS' logs/36-verify.log && rm -rf records stream.gz; ls /root/tz77-work >> /root/tz77-work/logs/9-records.log
```

3. **The report's draft**, `CryptoReports/TZ-77-km1-v4-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
4. **`I reclaim /root/tz77-work`** into `logs/9-reclaim.log` (TZ-56a's `mode_reclaim`): every file the reports name by
   hash or that it keeps by name — `state.json`, `release-set.json`, `verify.json`, `release-notes.md` and every file
   under `logs/` — copied into `/root/btc-forensics/` as `tz77-work--<path with / as -->` by exclusive create, its hash
   checked, but a file the Release holds by that hash, left to it (map §7 item 167); the worktree asserted to hold no
   file but its `HEAD`'s, at its upstream's. **No `reclaim`'s output is filtered** (map §7 item 119): `RECLAIM PASS`.
5. **B-RECLAIM-OWN**, one paste, its output into the scratchpad and quoted whole in the report:

```
cd /root && git -C /root/btc-5m-twap worktree remove /root/tz77-work/wt && rm -rf /root/tz77-work && test -e /root/tz77-work; echo "tz77-work exit=$?"; git -C /root/btc-5m-twap worktree list
```

   `tz77-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
6. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-20 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-13-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-77-km1-v4.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; the `99` files of map §0's rows but the `reported` one, read by `fingerprint`; the six committed files §0.1 copies; `research/tz70a-capture-host-ssh.py`, its presence alone, by §0.0; `engine/km1-bot.py`, replaced, and `research/tz77-km1-v4.py`, new, on the branch; `CryptoReports/TZ-77-km1-v4-report.md`, new on `main`. **Entry points:** §0.0's read and §0.1's script; the instrument's twelve modes — seven on the capture host, four on the Kalshi host, `selftest` on both; KM1's third version's `clear-stop`; its fourth's `host`, `selftest`, `reprove`, `clear-stop`, `unit` and, by systemd, `serve`; K2's `logins`; Appendix C; the shell blocks of §0, §3 and §9. **Outputs:** the `31` logs, and B-DEPLOY's on the Kalshi host; `stream.gz` and `records/`; `release/`, `release-set.json`, `release-notes.md`, `verify.json` and `state.json`; the stage; the worktree; the forensic copies; the branch, its pull request, the Release and the report; on the Kalshi host `/root/tz77-work`, `/root/km1-bot-svc/km1-bot.py`, KM1's record by its own modes and its stop record by G-RESTORE, the unit started. **Intersections by path:** §2 item 1 — `engine/km1-bot.py`, on the branch alone, named in it; item 2 — B-DEPLOY's replacement, G-RESTORE and KM1's own modes, named; item 3 — §0.3's `df`, `find` and `grep -c`, §0.6's unit states and K2's `logins`, named; item 4 — B-DEPLOY's start, G-RESTORE's stop and the two transient units, named; item 6 — `why`'s four processes and KM1's own, named; item 7 — the report alone on `main`, named. **By content class:** KM1's records, its log and Kalshi's rows carry order and fill ids, and may carry a token's, a chat's or an address's form — every line through `Scrub`, each file counted again by `unpack` and by `pack`, which makes no asset of one that holds a form; fills, settlements and results are subaccount `1`'s alone, published by this TZ's own purpose — item 9 bars subaccount `0`'s, which no request names but the listing of balances, whose answer to KM1's restricted key is its own row; a host's text that `why`, `decide`, `live` and Appendix C's `km1stop` print has every UUID cut, KM1's own modes mask each id they print (`mask`): item 8, which G-PRINT reads over `logs/` |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over each appendix as §0.1's own script extracts it from the assembled file; §3.1's two line counts — `git diff --no-index --numstat` of KM1's two versions; §0.4's floors — `2 × ⌈65,679,360 × 1.199⌉ = 157,499,106`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000`, `+ 1,300,000,000 = 5,661,691,000`, `2,247,483,648 + 1,000,000,000 = 3,247,483,648`. **Quoted from committed artifacts:** the revision, `100`, `97`, `2`, `1`, the six anchors and the copied files' hashes — map §0; `31612203008` and `e3975b5d…` — map §6; `2,247,483,648`, `230,208,000`, `PENDING_MAX_S` and the hold's thirty minutes — `engine/km1-bot.py`; the two key fingerprints — `engine/k2-bot.py`; `SESSION root on pts/0 at 2026-11-28T15:07:04Z` and `15,607` orders, `10,681` and `4,926` — TZ-72's report; `67 of 67` — TZ-56a's instrument. **§1.1's figures of the stop** — KM1's own message, as the Boss sent it, and Kalshi's public trades of the market. **The appendices' own:** `61 of 61`, `180`, `4 of 4`, `5 of 5`, `6 of 6`, the classes, the verdicts and their exits — their counts and format strings, read off their runs on their final bytes; `exit=` lines — the blocks' own text. **No expectation depends on a quantity this TZ measures:** the class, `DECIDE`, the reprove and G-LIVE are verdicts over the run's own reads, and no figure of KM1's results is expected |
| **C3** | shape of every diff | `engine/km1-bot.py` — replaced whole by Appendix A: §3.1 states the lines added and the lines gone; by a script over the two files' syntax trees, **changed** are `K2_NAMES`, `frozen`, `create_kind`, `dead`, `final_reads`, `prove_flow`, `reprove_flow`, `mode_status` and, of the unit, `__init__`, `call`, `clock_check`, `scan_pass`, `ingest`, `resolve`, `confirm`, `reconcile`, `hold`, `unhold`, `ledger_cycle`, `remind`, `health`, `report`, `digest_text`, `status_text`, `poll`, `load_venue`, `step` and `run`; **gone** is `agree`; **new** are `tg_command`, `asleep`, `Wait`, `HELD`, four constants' lines, `KEYBOARD`, and, of the unit, `whole`, `unanswered`, `owes`, `room`, `names`, `trades_text`, `idle`, `begin` and `turn`; beside them the file's own description and its self-test with the stand-in. `research/tz77-km1-v4.py` and the report — new, each absent at `e9d4cd8` (`git cat-file -e`, exit `128`): replaced lines none. The phrase C3 bars stands nowhere in this file |
| **C4** | cost of every check | Each at its population's upper bound (§6): the self-tests their own fixed populations; `fingerprint` the `99` files of its rows and the map; `number` and `scratch` one `git` or `stat` call each; `why` the whole of `/` by `du`, bounded at `900` s, the kernel's journal at `300` s, KM1's journal and log once; `records`, `unpack` and `pack` two weeks' lines at TZ-72's own rate, `840,000` of the orders' and the journal's beside them, once each, and Kalshi's listings at fifty pages each at most; `decide` **its fail-fast the tenth dry run** — ten runs of at most about `60` s and nine pauses of `60` s, under `1,200` s; the reprove **its fail-fast the three-hundredth read**, under `1,800` s; B-DEPLOY once, once more where G-POST found no bid, or three times more where D5 or D6 alone FAILs; `live` KM1's journal since the start; `reclaim` the stage, the logs and the state. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file where it names them: `100` rows, `99` files; `19` blocks in §0 to §9; `31` logs; §0.1's fourteen files — three appendices and eleven copies of six committed files, two in `research/`, four in `engine/` and five in `v3/`; §0.3's six conditions — H1 to H4, the disk and the memory; §1.2's five stops — the four grounds of `raise Stop("…")` in Appendix A before its self-test and its «Стоп» — and the five grounds of the third version's that are gone from it, by the instrument's self-test over both files; §1.4's table, six rows, and its six checks; §1.6's ten rows, §4's eight, §7's fourteen; the self-tests' `61` and `180` checks; `69` and `46` defects; the doubles' `114` — `35`, `11`, `15`, `9`, `15`, `8`, `14`, `2` and `5`. **The three appendices' lines, bytes and hashes** stand in §0.1's table and its script alone, and in Appendices B and C, which name KM1's fourth version: this file was searched for them (map §7 item 249 (1)) |
| **C6** | every population | `PEAK` — each mode's own process; `MemAvailable` and free space — the host named beside them; the forensic store's count — `find /root/btc-forensics -type f`, before and after; KM1's results and its reading — every position of `positions_held` over Kalshi's rows since KM1's start, the settled apart from the open; «Сделки»'s last day — every position settled in the `86,400` s before it; the fills', settlements' and positions' counts — subaccount `1`'s; the forms — every line of every unpacked file; G-LOGINS — the journal's acceptances since the boot and `wtmp`'s sessions; the largest directories — `/` alone, three levels deep; G-LIVE — KM1's journal from the start's second; G-PRINT — every file of `logs/`; the self-tests' figures — their own trees; the doubles' — their own hosts |
| **C7** | every signature and every behaviour | **`engine/km1-bot.py` at `e9d4cd8`, by line:** `def resolve(self, reads=1)` (1287) — `raise Stop("UNCONFIRMED", "the record of %s's order %s not found for %d s" …)` (1301): the defect §1.1 states; `def agree(self, what, ok)` (1304) — `raise Stop("UNCONFIRMED", "%s: the venue's records apart for %d s" …)` (1311); `def confirm(self, positions)` (1313); `def reconcile(self)` (1332) — `if h is not None and self.clock() - h["t"] >= HOLD_MAX_S:` (1354); `def clear_stop(paths, tg_transport=None)` (2227) — `assert rec is not None, "no stop record stands"`, which Appendix C's `[ -e "$VAR/stop.json" ]` stands before, then `os.rename(paths.stop, dest)` and the chat read past. **Appendix A, by line:** `def whole(self)` (1339); `def resolve(self, reads=1)` (1354); `def confirm(self, positions)` (1391); `def reconcile(self)` (1438); `def owes(self, diff)` (1466); `def hold(self, reason, detail="", said="")` (1472); `def unhold(self)` (1488); `def ledger_cycle(self)` (1518); `def health(self)` (1638); `def trades_text(self)` (1796); `def step(self)` (1944); `def begin(self)` (1961); `def final_reads(u, rec, reads=READS)` (2208); `def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep)` (2383) — `Q1` to `Q6`, then its six gates; `def mode_serve(…)` (2532) — exit `3` where a stop record stands, and `BLOCKED: no prove of this code read PASS`. **`engine/k2-bot.py`:** `def recon_reading(balance, b0, led, n)` (857); `def units_of(positions, now)` (900); `def check_reading(T, ys, n)` (928); `def proved(paths, code_sha)` (993); `def boss_login(accepted)` (1714) — the journal's acceptances alone: §0.6's rule; `def logins_reading(…)` (1736) — `L1` to `L5`; `def mode_logins(kh=None, passwd="/etc/passwd")` (1776). **`research/tz56-k0-favourite.py`:** `def gz_file_once(src, dest)` (348); `def mode_fingerprint()` (1286); `def mode_number()` (1324); `def mode_scratch(own)` (1383); `def mode_verify()` (1687); `def mode_reclaim(trees)` (1779) — `if h in released and not is_kept:` left to the Release, whose assets are the gzipped files: so §9 removes the raw ones first. **`research/tz72-km1-v3.py`:** `def studio_facts(root="/", runner=None)` (626); `def studio_report(f)` (765). **Appendix B:** `main` asserts `os.getcwd() == WORK` in every mode and refuses a mode on the other host |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-19-f` and as this TZ's revision carries it; every §6 row by its name; §0, §3's rows and trees, §9's O7, O9 and O14; contract §1, §8 and §10; CANON hard rules 2, 5, 13 to 17, the mission, PART IV and PART VI; TZ-64 §1.5; TZ-72's header, its §0.6, §3.4 and §4. **Duties discharged before this TZ (CANON PART VI's fifth rule):** item 222 — the rule under measurement unchanged: §1.2's last paragraph; item 226 — the Architect reads the stopped unit's journal before anything is cleared: its ground is known from its own message, §1.4's table and its dry run stand in for the rest, and the record is whole off the host before B-DEPLOY; items 191 and 225 — a step that rests on a venue behaviour not measured reads FAIL at its own gate: G-REPROVE, and G-RESTORE after it; item 238 — Kalshi's lag a hold: §1.2; items 233 and 245 (1) — `/` on the Kalshi host read again: D5, `why`'s largest directories and G-STUDIO; item 212 — G-LOGINS: §0.6; item 221 — the two worktrees named: §9; item 150 — `"$(dirname "$S")"` passed: §3.5. **The Boss's own words** are quoted nowhere; KM1's message is, its UUID cut as KM1 cuts it |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendices A and B, §0.0's read and §0.1's script — no finding; `shellcheck` 0.12.0 over Appendix C, `-S warning` — none; `bash -n` over all nineteen blocks. **Every mode run** — by the self-tests under that mode's own policies, and on the doubles — **and every block of §0 to §9 verbatim from this file** (§5). **Found and repaired in writing it:** the reprove asked of every order in KM1's memory what it must ask of its own, so one record Kalshi does not list, or one answer lost in the last day, would have failed it; a failed reprove left its own stop record, a ground §1.4 does not know, and no second run could have passed — G-RESTORE puts back the stop it found; the start line was read at `60` s from the log's last lines, where the third version's own still stood, while two weeks of orders are replayed first — its count is read before the start and a new one waited for; `memory.low`, which this run does not change, was a gate — a report now; the cash beside any late row passed over — now by no more than `0.10` USD a row; a fill listed late was read back an hour alone; a hold could have been lifted and begun again at every read; KM1's `status` read every order once for each key, hours at two weeks of them — repaired, and called by nothing here; the records' size taken at half TZ-72's own count. **In the withdrawn TZ-76's reading, and kept:** the Boss's session of 2026-11-28 known by its instant; a route where `/` is short; K2's `logins` run from KM1's hash-checked copy |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that KM1's stop record says what its message said — `why`, and §1.4's table over it; **(2)** that both
hosts stand as map §6 names them — §0.3 and §0.6; **(3)** whether Kalshi's records agree with KM1's now — D3; **(4)**
that the fourth version's order path meets Kalshi as the third's did — G-REPROVE; **(5)** whether the journal there
still holds the boot's first day — §0.6's rule; **(6)** whether the session's classifier lets the Executor run B-DEPLOY
— §3's paste.

---

## Appendix A — `engine/km1-bot.py`, KM1's fourth version, byte for byte

```python file=engine/km1-bot.py
#!/usr/bin/env python3
"""KM1's unit - resting bids for the favourite at its best bid in [0.80, 0.95) within the day before a market's end,
held to settlement, live at 0.10 contract on Kalshi from subaccount 1, from the Kalshi host in Stockholm (CANON PART II,
the K track; KM0, TZ-62; TZ-64).

The key Kalshi reads was born on this host (TZ-63): /etc/kalshi-bot/km1 holds its private half, which no mode prints,
and its Key ID; Kalshi restricts it to subaccount 1, where it reads and trades alone - it cannot transfer, make
subaccounts or manage keys. Subaccount 1 holds what the Boss entrusts to KM1, and this unit never lets its money out
and not back - its fills' cost and fees less its settlements' revenue, the venue's own records - with every order of its
that may yet fill counted at its most, pass the smaller of LIMIT and subaccount 1's cash at its start, so that it cannot
lose more even were every resting bid to fill and every position to lose at once.

    serve          the unit, as systemd runs it: every SCAN_S Kalshi's markets ending within LOOKAHEAD_S, page by
                   page; of each series and day of a market's end - a key - one market in its last day, the first of
                   its candidates by rank whose book holds the favourite's best bid in [LO, HI) with others' orders
                   behind it; there one post-only bid of SIZE contract at that best bid, its expiry the end of the
                   market's window, under the ceiling. Every BOOK_S each resting bid's book is read again: a bid off the
                   best bid of others' orders is cancelled and placed again there, one whose market no longer qualifies
                   is cancelled. Every LEDGER_S the venue's fills, settlements, positions, resting orders and the cash
                   of subaccount 1, each fill known by the venue's record of its order and the subaccount's positions
                   read again until they agree; positions settled, grouped into KM1's units, and KM1's reading at every
                   CHECK_EVERY units; reports and the one command that acts, «Стоп», in the Boss's pinned Telegram
                   chat. A state that ends by itself holds it and never stops it (TZ-77): its money and the venue's
                   cash apart at RECON_STRIKES reads, since the last that reconciled, with neither the venue's records
                   nor the cash moved since the read before; the venue's records apart for PENDING_MAX_S with no lag
                   of Kalshi's to explain them, for LAG_MAX_S with one; its account unread for PENDING_MAX_S; its key
                   refused; the host's clock; the room on `/` under DISK_FLOOR - every resting order of subaccount 1
                   cancelled, none placed, until a whole read of the account agrees, reconciles and finds the clock and
                   the room held. An order gone from the resting orders whose record Kalshi does not list is closed by
                   its fills where they fill it whole, and waits otherwise, its key taking no bid and its money counted
                   at its most: it holds and stops nothing. It stops - every resting order of subaccount 1
                   cancelled and read gone, a stop record that holds across restarts and boots, exit 3 - on «Стоп», on
                   its realized loss reaching its stop, on KM1 reading NO EARN, on a fill, settlement or resting
                   order not its own and on a fill of its that took liquidity. systemd's SIGTERM is read
                   at the next safe point: every resting order of subaccount 1 cancelled and read gone, no stop record,
                   exit 0; an unexpected error cancels them before it is raised. The location attestation's end is
                   this key's read of it, or the attestation's reader's record where Kalshi refuses this key the read
                   (TZ-71). The orders that can matter no more leave its memory; orders.jsonl keeps every line.
                   Its messages (TZ-72): its results three times a day, at DIGEST_HOURS UTC, without sound - the cash
                   of subaccount 1 as its reconciliation last read it, the positions held at their cost, the settled
                   since the last digest and since its start, the sum at risk and the reading; the attestation's
                   reminders a day and three hours before its end - never in the Boss's night in Batumi, but before
                   it - and at the cut-off, and its renewal once read, each with a sound; with a sound as before, its
                   start, its stop and the reading at every CHECK_EVERY units - but no sound in his night, and none at
                   a hold or its end (TZ-77); «Статус» and «Сделки», the trades themselves (TZ-77), on the Boss's ask.
                   No message reads the venue but «Сделки», the markets' names, once.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    find-chat      the bot's chat pinned: the one private chat that sent /start in its last day of updates
    ready          G-READY: the account and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts - the reads, Telegram, one scan placing at
                   most PROVE_ORDERS bids through the unit's own order path, each read resting; a post-only bid priced
                   at the favourite's ask refused by the venue; one bid cancelled by its id and read gone, its record
                   final; then the unit's own loop with the bids resting, and the stop's drill: the Boss's «Стоп»,
                   every resting order of subaccount 1 cancelled, the stop record written; then every order's record
                   final, the fills confirmed and the cash reconciled. Its record is prove-N.json; exit 4 on FAIL
    reprove        G-REPROVE (TZ-71): this code proved over KM1's own state before it serves it - Q1 to Q6 read; one
                   scan placing at most PROVE_ORDERS bids through the unit's own order path, each read resting; a
                   post-only bid at the favourite's ask refused; one bid cancelled by its id and read gone; the unit's
                   own stop, every resting order of subaccount 1 cancelled and read gone, its stop record written;
                   then every order's record final, the fills confirmed and the cash reconciled, at most
                   REPROVE_READS reads. Its record is prove-N.json; exit 4 on FAIL
    clear-stop    the stop record moved into the stop history, the chat's pending commands consumed: the one way
                   the unit starts again after a stop
    status         the unit's own records, counts and instants alone
    unit LABEL     the unit as systemd holds it: its file, its state, its exits
    selftest       every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi
                   and Telegram, every flow under its own mode's audit policy

Ed25519 and Kalshi's client are TZ-58's, the test's capital and reading K0's, and K2's rules K2's - a market's end,
window and key, its series and the attestation, the fee, the fills and settlements, the ledger, the reconciliation,
the positions, the units and the reading at every 100th unit, Telegram and the records: each taken by name from its
frozen file beside this one, by that file's SHA-256 - nothing else of any of them runs (load_frozen). IPv4 alone:
every lookup asks AF_INET, every socket is AF_INET, the audit hook refusing any other. Every read of the account and
every cancel names subaccount 1 (map section 7 item 224). No mode prints the private key, the bot's token, an
address, the chat's id, or more of the Key ID or an order's id than its first eight characters.

Written for CryptoTZ/TZ-64-km1-unit.md; its second version for CryptoTZ/TZ-71-km1-v2.md - the reconciliation's lag,
the hold, the scan's memory, the orders' memory, the attestation's reader and the reprove; its third for
CryptoTZ/TZ-72-km1-v3.md - its messages alone, its rule, money, stops, reading and requests unchanged; its fourth for
CryptoTZ/TZ-77-km1-v4.md - a state that ends by itself a hold and never a stop, its rule, size, money and reading
unchanged. The TZ is the specification.
"""

import ast
import base64
import builtins
import collections
import contextlib
import datetime
import decimal
import email.utils
import hashlib
import http.client
import io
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
import tracemalloc
import types
import urllib.parse
from decimal import Decimal as D
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("km1-bot: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "km1-bot.py"

# ---- where it lives -----------------------------------------------------------------------------------------------

SVC = "/root/km1-bot-svc"                # this file and the three frozen files it takes rules from
ETC = "/etc/kalshi-bot/km1"              # KM1's key, its Key ID, its bot's token and the pinned chat
VAR = "/var/lib/km1-bot"                 # the unit's state, orders, journal, prove records and stop
UNIT = "km1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
K2_ETC = ("/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/ed25519.pub", "/etc/kalshi-bot/key-id",
          "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id")   # K2's key and bot: never opened here
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-rewardbook", "/var/lib/l1-bot", "/etc/l1-bot",
             "/var/lib/adv3-bot", "/etc/adv3-bot", "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot",
             "/root/k2-bot-svc")
ATTEST_FILE = "/var/lib/kalshi-attest/attest.json"   # the attestation's reader's record, read alone (TZ-71)

FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask",
              "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["C60", "ALPHA_INV", "dec60", "bet_log", "threshold", "reading"]
K2_NAMES = ["ATTESTED", "ATTEST_MARGIN_S", "CAPTURE_MARK", "CENTICENT", "CLOSE_GUARD_S", "Conn4", "HOST_KEY_DIR",
            "Journal", "KALSHI_HOST_KEY", "LATE_S", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "LOOKAHEAD_S",
            "Link", "PRIMARY", "SETTLE_LAG_S", "SHARD", "TAKER", "Tg", "TgError", "WINDOW_S", "append_order",
            "chat_commands", "check_reading", "day_end", "day_text", "disk_available", "ensure_dir", "event_part",
            "fee_model", "file_state", "fill_row", "first_label", "floors", "fr", "fx", "host_keys", "in_window",
            "iso_epoch", "key_of", "kh_checks", "ledger", "load_json", "market_end", "market_ok", "mem_available",
            "meminfo", "peak_line", "positions_of", "private_file_ok", "prove_paths", "proved", "read_chat",
            "read_text", "read_token", "recon_reading", "resolve4", "series_allowed", "series_of", "settle_row",
            "start_chats", "stop_record", "sub_cash", "units_of", "usd", "usd_signed", "utc",
            "write_atomic", "write_private", "write_stop", "x_of"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR, svc=SVC, attest=ATTEST_FILE):
        self.etc, self.var, self.svc, self.attest = etc, var, svc, attest
        self.key, self.pub, self.keyid = etc + "/ed25519.key", etc + "/ed25519.pub", etc + "/key-id"
        self.token, self.chat = etc + "/telegram-token", etc + "/chat-id"
        self.state = var + "/state.json"
        self.orders = var + "/orders.jsonl"
        self.series = var + "/series.json"
        self.stop = var + "/stop.json"
        self.stops = var + "/stops"
        self.journal = var + "/journal"


P = Paths()

# ---- the venues -----------------------------------------------------------------------------------------------------

UA = "btc-5m-twap-km1"
K_HOST = "external-api.kalshi.com"       # Kalshi's recommended production host (TZ-58 section 1.6)
K_PREFIX = "/trade-api/v2"
TG_HOST = "api.telegram.org"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1          # at most 10 requests a second, beside K2's 10, of the Advanced tier's 30
RETRY_429, RETRY_WAIT_S = 5, 2.0

# ---- KM1's terms: TZ-64 section 1 ----------------------------------------------------------------------------------

LO, HI = Fr(4, 5), Fr(19, 20)            # K0's band: a bid at a price p with 0.80 <= p < 0.95
SPREAD_MAX = Fr(1, 20)                   # the favourite's ask - 1 less the other side's best bid - within 0.05
SIZE, SIZE_TEXT = Fr(1, 10), "0.10"      # contracts a key
LIMIT = Fr(50)                           # USD: the ceiling is the smaller of it and subaccount 1's cash at the start
SUB = 1                                  # KM1's subaccount (TZ-63): every read of the account and every cancel name it
FEE_TYPES = ("quadratic",)               # KM0's series: a maker pays no fee on them (TZ-62)
PRE_LO = Fr(7, 10)                       # the listing's quotes choose the books read: a two-sided quote, one side's
                                         # bid at least 0.70 - the book alone prices a bid (map section 6)
MIN_REST_S = 30                          # a bid placed only where its window has this long left
SALT = "TZ-64-KM1"
BOOK_BATCH = 100                         # Kalshi's most tickers in one read of order books
OPEN = ("sent", "live", "gone", "unknown", "lost")   # an order whose final fill is not yet the venue's record
NOT_PLACED = ("crossed", "refused", "none")         # an order the venue did not take

# KM1's reading: Ville's inequality on two betting capitals over its units, K0's bet_log and reading through K2's
# check_reading - K2's constants, the same test
DELTA = Fr(1, 100)                       # NO EARN's null: at least one cent a contract
M_E, M_N = Fr(1, 2), (1 + DELTA) / 2     # x = (y + 1) / 2: EARN's null mean x at most 1/2, NO EARN's at least
D_E, D_N = Fr(1, 100), Fr(1, 100)        # the alternatives: +2 cents (EARN) and -1 cent (NO EARN) a contract
CAP_E, CAP_N = Fr(1, 2) / M_E, Fr(1, 2) / (1 - M_N)   # 1 and 100/99: every factor at least 1/2
CHECK_EVERY = 100                        # the reading is made at every 100th unit
OPEN_SHOWN = 10                          # the positions not yet settled a stop or «Статус» names, at most
TRADES_DONE, TRADES_OPEN, NAME_MAX = 15, 8, 80   # «Сделки» (TZ-77): the last settled and the last bought it names, and
                                         # the letters of a market's name
KEYBOARD = {"keyboard": [[{"text": "Стоп"}, {"text": "Статус"}, {"text": "Сделки"}]], "resize_keyboard": True,
            "is_persistent": True}       # K2's buttons and «Сделки»

# cadences and bounds
SCAN_S, BOOK_S, LEDGER_S, TG_POLL_S = 300, 5, 60, 5
ATTEST_S, HEALTH_S = 3600, 3600
DIGEST_HOURS = (6, 12, 18)               # the results digest at 06:00, 12:00 and 18:00 UTC, without sound (TZ-72)
REMIND_S, REMIND_LAST_S = 86400, 10800   # the attestation's reminders a day and three hours before it ends
BATUMI_S = 14400                         # the Boss's clock, Batumi's, UTC+4 the year round, beside UTC in a message
NIGHT_H, EVENING_H = (23, 8), 21         # a reminder ahead of the end never in Batumi's night, 23:00 to 08:00, but at
                                         # 21:00 in Batumi before it - earlier, never later
CASH_FRESH_S = 600                       # the cash a message shows read longer ago than this carries its instant
READS, READ_GAP_S = 30, 1.0              # the reads of an order, a fill and the cash after a write
LIST_GRACE_S = 30                        # an order younger than this missing from the resting orders is not yet gone
PENDING_MAX_S = 600                      # the venue's records apart this long, no lag of Kalshi's explaining them,
                                         # or its account unread this long, hold the unit (TZ-77)
LAG_MAX_S = 86400                        # apart by Kalshi's own lag - a fill, a settlement or an order's record not yet
                                         # listed - they hold it only after this long
RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
HOLD_MAX_S = 1800                        # a hold still standing after this long: the Boss told once more, no stop
ROOM_OVER, ROOM_WARN = 500000000, 1000000000   # bytes over DISK_FLOOR: a hold for the room ends at the first, and the
                                         # Boss is told once a day under the second
ATTEST_FRESH_S = 7200                    # the attestation's reader's record older than this is not read
PRUNE_LOST_S = 86400                     # a lost order leaves memory this long after its window's end
PRUNE_EMPTY_S = 3600                     # a final, empty one this long: the resting orders may list it late (TZ-77)
REPROVE_READS = 300                      # the reprove's reads of the ledger, BALANCE_GAP_S apart: Kalshi's settlement lag
SCAN_PAGES, PAGE_MARKETS, PAGE_BYTES = 144, 1000, 1947118   # the listing of 2026-11-30 (map section 6): its pages
SCAN_TEST_PAGES = 24                     # the self-test's pass: its candidates' share of memory, measured
SCAN_PEAK_BOUND = 96000000               # bytes: the scan's pass over SCAN_PAGES with every market a candidate
AUTH_STRIKES, CLOCK_STRIKES, CLOCK_SKEW_S = 3, 3, 5
PROVE_ORDERS = 3                         # the prove's bids, each on a key of its own
DRILL_WAIT_S = 1800                      # the Boss presses «Стоп» within 30 minutes
DISK_FLOOR = 2147483648 + 100000000      # journald keeps 2G free; the unit's own room beside it
PEAK_BOUND = 96000000                    # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)     # 230,208,000: twice the bound at TZ-37's ratio
MEM_READS, MEM_WAIT_S = 5, 60

# ---- the audit hook: TZ-64 section 2 as a pure function, and the hook that applies it -----------------------------

IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST),
       "reprove": (K_HOST, TG_HOST), "find-chat": (TG_HOST,), "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove", "reprove")
WRITERS = {"serve": "var", "prove": "var", "reprove": "var", "clear-stop": "var", "find-chat": "chat"}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS


class GuardError(RuntimeError):
    pass


TERM = [False]                           # systemd's SIGTERM, read at the unit's next safe point


def _term(signum, frame):
    TERM[0] = True


def _under(p, root):
    return p == root or p.startswith(root + "/")


def _path(p):
    if isinstance(p, bytes):
        p = os.fsdecode(p)
    return os.path.abspath(p) if isinstance(p, str) else None


def _writing(wmode, flags):
    if isinstance(wmode, str):
        return bool(set(wmode) & set("wax+"))
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def _write_ok(mode, p, paths):
    if mode == "selftest":
        return _under(p, paths.var) or _under(p, paths.etc) or "/km1-selftest-" in p
    where = WRITERS.get(mode)
    if where == "var":
        return _under(p, paths.var)
    return where == "chat" and p in (paths.chat, paths.chat + ".new")


def _k2s(p):
    """Whether a path is K2's - its record, its code, or its key's and its bot's files. Pure."""
    return any(_under(p, r) for r in PROTECTED) or p in K2_ETC


def policy(mode, event, args, paths=None):
    """None where TZ-64 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    paths = paths or P
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in EXECS:
            return None
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if isinstance(addr, (str, bytes)) and mode in EXECS:
            return None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        return "a listing under another unit's tree" if p and _k2s(p) else None
    if event in CHANGE_EVENTS:
        paths_ = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths_ = paths_[:1]
        for p in paths_:
            if p is not None and not _write_ok(mode, p, paths):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        if _k2s(p):
            return "an open under another unit's tree or of K2's key"
        if p == paths.key and mode not in SIGNING + ("selftest",):
            return "the private key opened in mode %s" % mode
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if _writing(wmode, flags) and not _write_ok(mode, p, paths):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args, HOOK_PATHS[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


HOOK_PATHS = [P]
sys.addaudithook(_audit)

# ---- small helpers -------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def code_sha():
    with open(os.path.abspath(__file__), "rb") as fh:
        return sha256_bytes(fh.read())

# ---- the frozen files: TZ-58's Ed25519 and Kalshi's client, K0's capital and reading, K2's rules -------------------


def _bound_names(tree):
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


def free_names(tree):
    """The names a module's code reads and never binds, builtins aside. Pure."""
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return used - _bound_names(tree) - set(dir(builtins))


def load_frozen(path, sha, names, env):
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source - its
    own lines, under its own name - after its bytes are asserted at `sha`; every name they read is one of them or of
    `env`. Nothing else of the file runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == sha, "BLOCKED: %s is not the frozen file %s" % (path, sha[:12])
    tree = ast.parse(data, filename=path)
    keep, found = [], []
    for node in tree.body:
        name = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
        if name in names:
            keep.append(node)
            found.append(name)
    assert sorted(found) == sorted(names), "BLOCKED: %s lacks %s" % (path, sorted(set(names) - set(found)))
    mod = ast.Module(body=keep, type_ignores=[])
    free = free_names(mod) - set(env)
    assert not free, "BLOCKED: %s's rules read %s" % (path, sorted(free))
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in names})


RULES = {}


def frozen(svc=None):
    """TZ-58's signing and client, K0's test and K2's rules, loaded once from the files beside this one. K2's rules
    run with this unit's agent, timeouts, counters, resolved addresses, directory, fee types, floors and reading
    constants - the names its own file leaves to its environment."""
    if not RULES:
        here = svc or os.path.dirname(os.path.abspath(__file__))
        RULES["k"] = load_frozen(os.path.join(here, FROZEN["tz58"][0]), FROZEN["tz58"][1], TZ58_NAMES,
                                 {"base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os,
                                  "re": re, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA, "K_HOST": K_HOST,
                                  "K_PREFIX": K_PREFIX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                                  "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
        RULES["t"] = load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], TZ56_NAMES,
                                 {"decimal": decimal, "D": D, "Fr": Fr})
        RULES["r"] = load_frozen(os.path.join(here, FROZEN["k2"][0]), FROZEN["k2"][1], K2_NAMES,
                                 {"collections": collections, "datetime": datetime, "decimal": decimal, "http": http,
                                  "json": json, "math": math, "os": os, "re": re, "socket": socket, "ssl": ssl,
                                  "time": time, "D": D, "Fr": Fr, "UA": UA, "TG_HOST": TG_HOST,
                                  "TIMEOUT_S": TIMEOUT_S, "COUNTS": COUNTS, "RESOLVED": RESOLVED, "ETC": ETC,
                                  "FEE_TYPES": FEE_TYPES, "MEM_FLOOR": MEM_FLOOR, "DISK_FLOOR": DISK_FLOOR,
                                  "MEM_READS": MEM_READS, "MEM_WAIT_S": MEM_WAIT_S, "REFUSED": REFUSED, "out": out,
                                  "frozen": lambda: frozen()[:2], "M_E": M_E, "M_N": M_N, "D_E": D_E, "D_N": D_N,
                                  "CAP_E": CAP_E, "CAP_N": CAP_N, "RECON_TOL": RECON_TOL,
                                  "KEYBOARD": KEYBOARD, "tg_command": tg_command})
    return RULES["k"], RULES["t"], RULES["r"]


def k2():
    """K2's rules, as this unit runs them."""
    return frozen()[2]

# ---- KM1's rule: the book, its bid, the order, the ceiling - pure --------------------------------------------------


def book_of(doc):
    """A market's book from Kalshi's `orderbook_fp`: (Yes bids, No bids), each {price: contracts} of Fractions; None
    where it does not read. Kalshi lists bids alone - a Yes bid at p is a No ask at 1 - p. Pure."""
    if not isinstance(doc, dict):
        return None
    sides = []
    for name in ("yes_dollars", "no_dollars"):
        rows = doc.get(name)
        if not isinstance(rows, list):
            return None
        lv = {}
        for row in rows:
            if not (isinstance(row, list) and len(row) == 2):
                return None
            p, s = k2().fr(row[0]), k2().fr(row[1])
            if p is None or s is None or not (0 < p < 1) or s < 0:
                return None
            lv[p] = lv.get(p, Fr(0)) + s
        sides.append(lv)
    return sides[0], sides[1]


def less_own(levels, price, size):
    """A side's levels less our own resting contracts at their price. Pure."""
    lv = dict(levels)
    if price is not None and size:
        left = lv.get(price, Fr(0)) - size
        if left > 0:
            lv[price] = left
        else:
            lv.pop(price, None)
    return lv


def target(book, own=None):
    """KM1's bid from a market's book of others' orders - our own resting order, (side, price, contracts), taken out:
    the favourite's best bid where it lies in [LO, HI), the other side's best bid standing behind it, the spread - the
    favourite's ask, 1 less that bid, less its best bid - above 0 and at most SPREAD_MAX, and at least SIZE contract of
    others' at the price. (side, price) or None. Never a price of our own making: alone at a level, we leave it. Pure."""
    yes, no = book
    if own is not None:
        side, price, size = own
        if side == "yes":
            yes = less_own(yes, price, size)
        else:
            no = less_own(no, price, size)
    by, bn = (max(yes) if yes else None), (max(no) if no else None)
    if by is None or bn is None:
        return None
    for side, p, q, lv in (("yes", by, bn, yes), ("no", bn, by, no)):
        if LO <= p < HI:
            return (side, p) if 0 < (1 - q) - p <= SPREAD_MAX and lv[p] >= SIZE else None
    return None


def decimal_text(x, places):
    """A Fraction as fixed-point text of `places` decimals, exactly; it must have no more. Pure."""
    q = D(x.numerator) / D(x.denominator)
    t = q.quantize(D(1).scaleb(-places), rounding=decimal.ROUND_HALF_EVEN)
    assert Fr(t) == x, "%s has more than %d decimals" % (x, places)
    return format(t, "f")


def yes_price(side, p):
    """The order's Yes price: the favourite's bid itself for Yes; for No, an ask on Yes at 1 less it. Pure."""
    return p if side == "yes" else 1 - p


def order_body(ticker, coid, side, p, count, wend):
    """KM1's order: `count` contracts resting at the favourite's best bid p - a bid on Yes at p, or for No an ask on
    Yes at 1 - p - post-only, good till its expiry at the end of the market's window, cancelled by the venue on a pause,
    on subaccount SUB. Pure."""
    return {"ticker": ticker, "client_order_id": coid, "side": "bid" if side == "yes" else "ask",
            "count": decimal_text(count, 2), "price": decimal_text(yes_price(side, p), 4),
            "time_in_force": "good_till_canceled", "expiration_time": int(wend), "post_only": True,
            "cancel_order_on_pause": True, "self_trade_prevention_type": "taker_at_cross", "subaccount": SUB}


def cross_price(side, book):
    """The favourite's ask, as the price of a bid that would cross: for Yes, 1 less the best No bid; for No, the best
    Yes bid on the order's Yes side. None where that side is empty. Pure."""
    yes, no = book
    if side == "yes":
        return (1 - max(no)) if no else None
    return (1 - max(yes)) if yes else None


def cap_of(p, count, mult):
    """The most an order of `count` at p takes from the account: its price, Kalshi's taker fee as a bound on any fee,
    and a centicent of the balance's rounding. Pure but for K2's fee model."""
    return count * p + k2().fee_model(p, count, mult) + k2().CENTICENT


def rank(ticker):
    """A market's place among its key's candidates: SHA-256 of KM1's salt and its ticker. Pure."""
    return hashlib.sha256(("%s|%s" % (SALT, ticker)).encode("utf-8")).hexdigest()


def window_end(m):
    """The end of a market's window: LATE_S past its end, and CLOSE_GUARD_S before its close - K2's in_window's
    bound, and the expiry of every bid of KM1's there. Pure but for K2's rules."""
    R = k2()
    return min(R.market_end(m) + R.LATE_S, R.iso_epoch(m["close_time"]) - R.CLOSE_GUARD_S)


def cand_of(m):
    """What place_pass reads of a candidate market, and all the scan keeps of it until its pass ends: its ticker, its
    event, its series and its window's end - never the market's whole document (TZ-71; map section 7 item 238 (3)).
    Pure but for K2's rules."""
    return (m["ticker"], m["event_ticker"], sys.intern(k2().series_of(m)), window_end(m))


def pre_ok(m):
    """The listing's quote a reason to read the market's book: two-sided, one side's bid at least PRE_LO. Pure."""
    R = k2()
    yb, ya = R.fr(m.get("yes_bid_dollars")), R.fr(m.get("yes_ask_dollars"))
    if yb is None or ya is None:
        return False
    nb = 1 - ya
    return yb > 0 and nb > 0 and max(yb, nb) >= PRE_LO


def err_parts(doc):
    """A refusal's code and details: under `error`, or at the top level of the body. Pure."""
    if not isinstance(doc, dict):
        return "", ""
    e = doc.get("error") if isinstance(doc.get("error"), dict) else doc
    return str(e.get("code") or ""), str(e.get("details") or "")


def create_kind(status, doc):
    """What a create's answer makes of an order: placed; crossed, the venue's refusal of a post-only bid that would
    cross; none, a refusal that leaves the market free; unknown, no answer that says; refused for the market's
    series and day where the venue names the location or a permission, else for the market. Pure."""
    code, details = err_parts(doc)
    if status == 201:
        return "placed"
    if status == 400 and code == "invalid_order" and "post only cross" in details.lower():
        return "crossed"
    if status == 429 or (status == 409 and code in ("market_inactive", "trading_is_paused", "exchange_is_paused")):
        return "none"
    if status in (0, 408) or status >= 500 or code == "order_in_progress":
        return "unknown"                 # the last from 2026-12-24: a create Kalshi holds already, looked up (TZ-77)
    return "refused-series-day" if status == 403 else "refused-market"

# ---- the unit's orders and keys - pure ------------------------------------------------------------------------------


def replay(lines):
    """The unit's orders from its order lines, in order: an order's later line replaces its fields. Pure."""
    orders = {}
    for ln in lines:
        if ln.strip():
            r = json.loads(ln)
            orders.setdefault(r["coid"], {}).update(r)
    return orders


def final_empty(o):
    """Whether an order of ours is final and took nothing: the venue never placed it, or it closed with no fill - no
    later line of the unit's ever changes such an order. Pure but for K2's fx."""
    st = o.get("status")
    return st in NOT_PLACED or (st == "closed" and k2().fx(o.get("fill")) == Fr(0))


def dead(o, now):
    """Whether an order of ours can matter no more: final and empty with its window ended PRUNE_EMPTY_S before now, or
    lost - sent and never found - with its window ended PRUNE_LOST_S before now, when no fill of it can be listed. No
    fill, cancel, key, reserve or reading reads it again. Pure but for K2's fx."""
    w = o.get("wend")
    if not isinstance(w, (int, float)):
        return False
    if final_empty(o):
        return now > w + PRUNE_EMPTY_S
    return o.get("status") == "lost" and now > w + PRUNE_LOST_S


def replay_file(path, now, every=5000):
    """The unit's orders from orders.jsonl, read line by line: an order's later line replaces its fields; every
    `every` lines and at the end the orders that can matter no more (dead) leave memory - a final, empty order once
    seen dead, and every later line of it skipped, since none follows; a lost order only at the end, since a later line
    may find it. Returns (orders, dropped). The memory it takes is the orders kept, not the file (TZ-71)."""
    orders, gone, n = {}, set(), 0
    if not os.path.exists(path):
        return orders, 0
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if not ln.strip():
                continue
            r = json.loads(ln)
            c = r["coid"]
            if c in gone:
                continue
            orders.setdefault(c, {}).update(r)
            n += 1
            if n % every == 0:
                for c2 in [c2 for c2, o in orders.items() if final_empty(o) and dead(o, now)]:
                    gone.add(c2)
                    del orders[c2]
    for c2 in [c2 for c2, o in orders.items() if dead(o, now)]:
        gone.add(c2)
        del orders[c2]
    return orders, len(gone)


def attest_of(doc, now):
    """The location attestation's end from the attestation's reader's record (TZ-71): (end or None, what was read).
    Its record written within ATTEST_FRESH_S, Kalshi's answer 200, its end a number - absent where the account never
    attested. Pure."""
    if not isinstance(doc, dict):
        return None, "reader unread"
    t = doc.get("t")
    if not isinstance(t, (int, float)) or isinstance(t, bool) or not (0 <= now - t <= ATTEST_FRESH_S):
        return None, "reader stale"
    if doc.get("http") != 200:
        return None, "reader refused %s" % doc.get("http")
    exp = doc.get("exp")
    if exp is None:
        return None, "never attested"
    if not isinstance(exp, (int, float)) or isinstance(exp, bool):
        return None, "reader unread"
    return exp, "reader"


def key_state(orders):
    """A key's state from its orders: 'occupied' where one is open; else 'owned' - its market and the contracts its
    closed orders filled, the venue's records - where they filled any; else 'free'. (state, ticker, side, filled).
    Pure."""
    if any(o.get("status") in OPEN for o in orders):
        live = [o for o in orders if o.get("status") in OPEN]
        return "occupied", live[0]["ticker"], live[0]["side"], None
    done = [o for o in orders if o.get("status") == "closed" and k2().fx(o.get("fill")) not in (None, Fr(0))]
    if done:
        filled = sum((k2().fx(o["fill"]) for o in done), Fr(0))
        return "owned", done[0]["ticker"], done[0]["side"], filled
    return "free", None, None, Fr(0)


def reserve(o, cost_in, count_in):
    """What an order of ours may yet take from the account beyond the fills of it the unit has ingested: an open order
    its most less those fills; a closed one its final fill at its most less them, nothing once every contract it
    filled is ingested. Pure but for K2's fee model."""
    st = o.get("status")
    if st in NOT_PLACED or st == "closed" and k2().fx(o.get("fill")) == Fr(0):
        return Fr(0)
    p, mult = k2().fx(o["price"]), k2().fx(o["mult"])
    if st == "closed":
        f = k2().fx(o["fill"])
        return Fr(0) if count_in >= f else max(Fr(0), cap_of(p, f, mult) - cost_in)
    return max(Fr(0), k2().fx(o["cap"]) - cost_in)

# ---- the Boss's messages: the digest's instant and an instant as he reads it - pure (TZ-72) -----------------------


def num(x):
    """Whether a value is a number - an instant or an end - and not a bool. Pure."""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def tg_command(text):
    """A message's command: stop, status, trades, start, or other - K2's commands and «Сделки» (TZ-77). Pure."""
    t = " ".join((text or "").split()).casefold()
    if t.startswith("/start"):
        return "start"
    return {"стоп": "stop", "/stop": "stop", "stop": "stop", "статус": "status", "/status": "status",
            "status": "status", "сделки": "trades", "/trades": "trades", "trades": "trades"}.get(t, "other")


def slot_of(now):
    """The results digest's instant at or before `now`: the last of DIGEST_HOURS UTC passed, today's or the day
    before's, epoch seconds. Pure."""
    day = int(now // 86400) * 86400
    past = [day + 3600 * h for h in DIGEST_HOURS if day + 3600 * h <= now]
    return past[-1] if past else day - 86400 + 3600 * DIGEST_HOURS[-1]


def quiet(t):
    """A reminder's instant kept out of the Boss's night in Batumi, NIGHT_H: an instant in it moved back to EVENING_H
    in Batumi before it - earlier, so that the warning comes while he is awake and with more time, never later. Pure."""
    local = t + BATUMI_S
    h = (local % 86400) / 3600
    if NIGHT_H[1] <= h < NIGHT_H[0]:
        return t
    eve = local - local % 86400 + EVENING_H * 3600 - BATUMI_S
    return eve if eve <= t else eve - 86400


def asleep(t):
    """Whether an instant lies in the Boss's night in Batumi, NIGHT_H, when no message sounds (TZ-77). Pure."""
    return not NIGHT_H[1] <= (t + BATUMI_S) % 86400 / 3600 < NIGHT_H[0]


def clock_text(t, now):
    """An instant as the Boss reads it: HH:MM UTC with Batumi's beside it, each with its date where that is not its
    own today at `now`. Pure."""
    u, n = (datetime.datetime.fromtimestamp(float(x), datetime.timezone.utc) for x in (t, now))
    b, nb = (x + datetime.timedelta(seconds=BATUMI_S) for x in (u, n))
    return "%s%s UTC (%s%s Батуми)" % ("" if u.date() == n.date() else u.strftime("%d.%m "), u.strftime("%H:%M"),
                                       "" if b.date() == nb.date() else b.strftime("%d.%m "), b.strftime("%H:%M"))

# ---- the unit ------------------------------------------------------------------------------------------------------


class Stop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


class Wait(Exception):
    """A state that ends by itself - Kalshi's refusal of the key, its account unread, the host's clock (TZ-77): the
    unit holds, and never stops for it."""

    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


HELD = {"UNRECONCILED": "баланс Kalshi расходится с учётом бота",        # a hold's ground as the Boss reads it
        "UNCONFIRMED": "записи Kalshi не сходятся между собой", "AUTH": "Kalshi не принимает ключ бота",
        "CLOCK": "часы сервера расходятся с часами Kalshi", "READ": "Kalshi не отвечает на чтение счёта",
        "DISK": "на диске сервера бота мало места"}


class Term(Exception):
    """systemd's stop: its SIGTERM read at a safe point - between two requests, never between an order's line and
    its answer."""


def journal_of(paths, clock):
    """K2's journal, its synced events KM1's own beside K2's."""
    R = k2()

    class KJournal(R.Journal):
        SYNC = R.Journal.SYNC + ("cancel", "closed", "term", "cancel_all")

    return KJournal(paths, clock)


class Unit:
    """KM1 live: its own orders from orders.jsonl, the venue's records read again from the venue, its small state in
    state.json."""

    def __init__(self, paths, k, tg, T, clock=time.time, sleep=time.sleep, journal=None, max_orders=None):
        R = k2()
        self.R, self.paths, self.k, self.tg, self.T = R, paths, k, tg, T
        self.clock, self.sleep = clock, sleep
        self.j = journal or journal_of(paths, clock)
        self.max_orders = max_orders
        self.st = R.load_json(paths.state) or {}
        self.orders, self.pruned = replay_file(paths.orders, clock())
        self.idx = collections.defaultdict(dict)         # a key's orders by client id, in order: key_state's (TZ-71)
        for c, o in self.orders.items():
            if o.get("key"):
                self.idx[o["key"]][c] = None
        self.series = R.load_json(paths.series) or {}
        self.fills, self.settles, self.positions, self.resting = {}, {}, {}, {}
        self.balance = None
        self.due = collections.defaultdict(float)
        self.hour = collections.Counter()
        self.placed_now = 0
        self.strikes = collections.Counter()
        self.last_counts, self.last_balance = None, None
        self.mismatch, self.late, self.lag = {}, [], {}
        self.read_t, self.loaded = clock(), False
        self.stop_reason = None
        self.series_dirty = False
        self.last_coid = None
        self._ing, self._led = (None, None), (None, None)

    # -- state -----------------------------------------------------------------------------------------------------

    def save(self):
        self.R.write_atomic(self.paths.state, (json.dumps(self.st, sort_keys=True, indent=1) + "\n").encode("utf-8"))

    def save_series(self):
        self.R.write_atomic(self.paths.series, json.dumps(self.series, sort_keys=True).encode("utf-8"))

    def b0(self):
        return self.R.fx(self.st["b0"])

    def ceil(self):
        return self.R.fx(self.st["ceil"])

    def note(self, coid, **fields):
        rec = {"coid": coid}
        rec.update(fields)
        self.R.append_order(self.paths, rec)
        self.orders.setdefault(coid, {}).update(rec)
        if fields.get("key"):
            self.idx[fields["key"]][coid] = None

    def by_key(self, key):
        return [self.orders[c] for c in self.idx.get(key, ()) if c in self.orders]

    def prune(self):
        """The orders that can matter no more (dead) leave memory - orders.jsonl keeps every line (TZ-71)."""
        now = self.clock()
        gone = [c for c, o in self.orders.items() if dead(o, now)]
        for c in gone:
            o = self.orders.pop(c)
            s = self.idx.get(o.get("key"))
            if s is not None:
                s.pop(c, None)
                if not s:
                    del self.idx[o["key"]]
        if gone:
            self.pruned += len(gone)
            self.j.write("prune", n=len(gone), kept=len(self.orders))

    def ingested(self):
        """The fills ingested, by their order's id: [contracts, cost and fee] - computed again only once the fills,
        which only grow, have grown."""
        if self._ing[0] != len(self.fills):
            by = {}
            for f in self.fills.values():
                v = by.setdefault(f["oid"], [Fr(0), Fr(0)])
                v[0] += f["count"]
                v[1] += f["count"] * f["price"] + f["fee"]
            self._ing = (len(self.fills), by)
        return self._ing[1]

    def held(self):
        """Every key whose market holds a fill of ours, the venue's records ingested: its market and side - the keys
        K2's positions take."""
        ing, found = self.ingested(), {}
        for o in self.orders.values():
            if o.get("oid") in ing:
                found.setdefault(o["key"], {"ticker": o["ticker"], "side": o["side"]})
        return found

    def led(self):
        key = (len(self.fills), len(self.settles))
        if self._led[0] != key:
            self._led = (key, self.R.ledger(self.fills, self.settles))
        return self._led[1]

    def at_risk(self):
        """Money out and not back, the venue's records - plus every order of ours that may yet fill, at its most."""
        ing, extra = self.ingested(), Fr(0)
        for o in self.orders.values():
            st = o.get("status")
            if "cap" not in o or st in NOT_PLACED or st == "closed" and o.get("fill") == "0":
                continue                 # nothing it can take: the venue took it not, or it closed unfilled
            count_in, cost_in = ing.get(o.get("oid"), (Fr(0), Fr(0)))
            extra += reserve(o, cost_in, count_in)
        return self.led()["at_risk"] + extra

    def open_orders(self):
        return [o for o in self.orders.values() if o.get("status") in OPEN]

    def term_check(self):
        if TERM[0]:
            raise Term()

    # -- the venue's reads -------------------------------------------------------------------------------------------

    def call(self, method, path, query=None, body=None):
        r = self.k.call(method, path, query=query, body=body)
        if r.status == 401:
            self.strikes["auth"] += 1
            self.j.write("refused", path=path, status=401, said=self.K.said(r.doc) if r.doc else r.err)
            if self.strikes["auth"] >= AUTH_STRIKES:
                raise Wait("AUTH", "Kalshi refused the key %d times running" % self.strikes["auth"])
        elif r.status in (200, 201, 204):
            self.strikes["auth"] = 0
            self.clock_check(r.headers)
        return r

    def clock_check(self, headers):
        d = (headers or {}).get("date")
        try:
            t = email.utils.parsedate_to_datetime(d).timestamp() if d else None
        except (TypeError, ValueError):
            t = None
        if t is None:
            return
        if abs(self.clock() - t) > CLOCK_SKEW_S + 1:
            self.strikes["clock"] += 1
            if self.strikes["clock"] >= CLOCK_STRIKES:
                raise Wait("CLOCK", "the host's clock %d s from Kalshi's" % round(self.clock() - t))
        else:
            self.strikes["clock"] = 0

    def pages(self, path, query, key, cap=50):
        """Every page of a cursored read, at most `cap`: the items under `key`; None where a page does not read."""
        found, cursor = [], ""
        for _n in range(cap):
            q = dict(query)
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", path, query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                return None
            found += [x for x in r.doc.get(key) or [] if isinstance(x, dict)]
            cursor = r.doc.get("cursor") or ""
            if not cursor:
                return found
        return None

    def read_balance(self):
        """Subaccount SUB's cash on shard 0, its own row of Kalshi's listing of subaccount balances (TZ-63a)."""
        return self.R.sub_cash(self.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances"), SUB,
                               self.R.SHARD)

    def read_fills(self, since):
        rows = self.pages("/portfolio/fills", {"min_ts": int(since), "limit": 1000, "subaccount": SUB}, "fills")
        if rows is None:
            return None
        found = []
        for f in rows:
            row = self.R.fill_row(f)
            if row is None:
                raise Stop("FOREIGN", "a fill the unit cannot read")
            found.append(dict(row, taker=f.get("is_taker")))
        return found

    def read_settles(self, since):
        rows = self.pages("/portfolio/settlements", {"min_ts": int(since), "limit": 1000, "subaccount": SUB},
                          "settlements")
        if rows is None:
            return None
        found = []
        for s in rows:
            row = self.R.settle_row(s)
            if row is None:
                raise Stop("FOREIGN", "a settlement the unit cannot read")
            found.append(row)
        return found

    def read_positions(self):
        rows = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                          "market_positions")
        if rows is None:
            return None
        return {p["ticker"]: self.R.fr(p.get("position_fp")) for p in rows if isinstance(p.get("ticker"), str)}

    def read_resting(self):
        rows = self.pages("/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": SUB}, "orders")
        return None if rows is None else {o["order_id"]: o for o in rows if isinstance(o.get("order_id"), str)}

    def find_order(self, ticker, coid=None, oid=None, reads=READS):
        """An order of ours in its market's orders, by its id or its client id, at most `reads` reads READ_GAP_S
        apart; None where it is not found."""
        for n in range(reads):
            for o in self.pages("/portfolio/orders", {"ticker": ticker, "limit": 100, "subaccount": SUB}, "orders") \
                    or []:
                if (oid and o.get("order_id") == oid) or (coid and o.get("client_order_id") == coid):
                    return o
            if n + 1 < reads:
                self.sleep(READ_GAP_S)
        return None

    def books(self, tickers):
        """The order books of markets, BOOK_BATCH a read: {ticker: (Yes bids, No bids)}; a market not read is
        absent."""
        found, ts = {}, sorted(set(tickers))
        for i in range(0, len(ts), BOOK_BATCH):
            chunk = ts[i:i + BOOK_BATCH]
            r = self.call("GET", "/markets/orderbooks", query=[("tickers", t) for t in chunk])
            if r.status != 200 or not isinstance(r.doc, dict):
                self.hour["book_errors"] += 1
                continue
            for ob in r.doc.get("orderbooks") or []:
                if isinstance(ob, dict) and ob.get("ticker") in chunk:
                    b = book_of(ob.get("orderbook_fp"))
                    if b is not None:
                        found[ob["ticker"]] = b
        return found

    def trading(self):
        r = self.call("GET", "/exchange/status")
        if r.status != 200 or not isinstance(r.doc, dict):
            return False
        shard = [x for x in r.doc.get("exchange_index_statuses") or [] if isinstance(x, dict)
                 and x.get("exchange_index") == self.R.SHARD]
        return r.doc.get("trading_active") is True and (not shard or shard[0].get("trading_active") is True)

    def series_doc(self, s):
        rec = self.series.get(s)
        if rec and self.clock() - rec.get("read", 0) < 86400:
            return rec.get("doc")
        r = self.call("GET", "/series/" + urllib.parse.quote(s, safe=""))
        doc = r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
        if isinstance(doc, dict):
            doc = {k: doc.get(k) for k in ("ticker", "category", "fee_type", "fee_multiplier")}
            self.series[s] = {"read": self.clock(), "doc": doc}
            self.series_dirty = True
        return doc

    # -- the orders: placed, answered, cancelled ---------------------------------------------------------------------

    def place(self, key, ticker, event, series, wend, side, p, count, kind="bid", price=None):
        """One order: its series allowed, its window long enough, the ceiling - then its line written before it is
        sent, and its answer recorded before anything else. Returns what became of it."""
        if self.st.get("hold") is not None:
            return "hold"
        doc = self.series_doc(series)
        ok, why = self.R.series_allowed(doc, self.clock(), self.st.get("attest_exp"))
        if not ok:
            return "series:" + why
        if wend - self.clock() < MIN_REST_S:
            return "late"
        mult = Fr(str(doc.get("fee_multiplier", 1)))
        px = p if price is None else price
        cap = cap_of(px, count, mult)
        if self.at_risk() + cap > self.ceil():
            return "ceiling"
        coid = "km1-" + os.urandom(8).hex()
        self.last_coid = coid
        self.note(coid, key=key, ticker=ticker, event=event, side=side, price=str(px), count=str(count), cap=str(cap),
                  mult=str(mult), t=self.clock(), wend=wend, series=series, category=doc.get("category"), kind=kind,
                  status="sent")
        r = self.call("POST", "/portfolio/events/orders", body=order_body(ticker, coid, side, px, count, wend))
        return self.answer(coid, r)

    def answer(self, coid, r):
        o = self.orders[coid]
        kind = create_kind(r.status, r.doc)
        words = (self.K.said(r.doc) if r.doc else str(r.err))[:300]
        rem = self.R.fr(r.doc.get("remaining_count")) if isinstance(r.doc, dict) else None
        if kind == "placed" and rem is not None and isinstance(r.doc.get("order_id"), str):
            fill = self.R.fr(r.doc.get("fill_count")) or Fr(0)
            status = "live" if rem > 0 else "closed"
            fields = {"oid": r.doc["order_id"], "seen_fill": str(fill), "status": status}
            if status == "closed":
                fields.update(fill=str(fill), closed_t=self.clock())
            self.note(coid, **fields)
            self.j.write("result", coid=coid, ticker=o["ticker"], side=o["side"], price=o["price"], status=status,
                         fill=str(fill), oid=self.K.mask(r.doc["order_id"]), ms=r.ms)
            self.hour["placed"] += 1
            return status
        if kind in ("placed", "unknown"):
            f = self.find_order(o["ticker"], coid=coid)
            if f is None:
                self.note(coid, status="lost", why=(r.err or str(r.status))[:300])
                self.j.write("result", coid=coid, ticker=o["ticker"], status="lost", http=r.status)
                return "lost"
            return self.adopt(coid, f)
        if kind in ("crossed", "none"):
            self.note(coid, status=kind, why="%s %s" % (r.status, words))
            self.j.write("result", coid=coid, ticker=o["ticker"], status=kind, http=r.status, said=words)
            return kind
        scope = "series-day" if kind == "refused-series-day" else "market"
        self.note(coid, status="refused", why="%s %s" % (r.status, words), scope=scope)
        self.j.write("result", coid=coid, ticker=o["ticker"], status="refused", http=r.status, said=words)
        return "refused"

    def adopt(self, coid, f):
        """An order of ours found in the venue's records: live where it rests, else closed with its fill."""
        fill = self.R.fr(f.get("fill_count_fp")) or Fr(0)
        if f.get("status") == "resting":
            self.note(coid, oid=f.get("order_id"), status="live", seen_fill=str(fill), found=True)
        else:
            self.note(coid, oid=f.get("order_id"), status="closed", fill=str(fill), closed_t=self.clock(), found=True)
        self.j.write("result", coid=coid, ticker=self.orders[coid]["ticker"], status=self.orders[coid]["status"],
                     found=True)
        return self.orders[coid]["status"]

    def cancel(self, o, why):
        """One order of ours cancelled by its id, naming its market and subaccount SUB: the contracts the answer
        reduced it by, its final fill the rest; where the venue answers that it rests no more, its record is read
        later. Returns the contracts cancelled, or None."""
        r = self.call("DELETE", "/portfolio/events/orders/" + urllib.parse.quote(o["oid"], safe=""),
                      query={"market_ticker": o["ticker"], "subaccount": SUB})
        red = self.R.fr(r.doc.get("reduced_by")) if r.status == 200 and isinstance(r.doc, dict) else None
        if red is not None:
            fill = self.R.fx(o["count"]) - red
            self.note(o["coid"], status="closed", fill=str(fill), reduced=str(red), why=why, closed_t=self.clock())
            self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, reduced=str(red), fill=str(fill))
            self.hour["cancelled"] += 1
            return red
        if r.status == 404:
            self.note(o["coid"], status="gone", why=why, gone_t=self.clock())
            self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, http=404)
            return None
        self.j.write("cancel", coid=o["coid"], ticker=o["ticker"], why=why, http=r.status,
                     said=(self.K.said(r.doc) if r.doc else str(r.err))[:200])
        return None

    # -- the book cycle: every resting bid at the best bid of others' orders, or cancelled ---------------------------

    def book_cycle(self):
        if self.st.get("hold") is not None:
            return                       # a hold places nothing: its bids were cancelled at its start
        live = [o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"]
        if not live:
            return
        bk = self.books([o["ticker"] for o in live])
        for o in live:
            self.term_check()
            now = self.clock()
            if self.orders[o["coid"]].get("status") != "live" or now >= o["wend"]:
                continue                 # its expiry at the window's end ends it
            doc = self.series_doc(o["series"])
            ok, why = self.R.series_allowed(doc, now, self.st.get("attest_exp")) if doc is not None else (True, None)
            if not ok:
                self.cancel(o, "series:" + why)
                continue
            b = bk.get(o["ticker"])
            if b is None:
                continue
            p = self.R.fx(o["price"])
            left = self.R.fx(o["count"]) - (self.R.fx(o.get("seen_fill")) or Fr(0))
            t = target(b, own=(o["side"], p, left))
            if t == (o["side"], p):
                continue
            red = self.cancel(o, "book" if t is None else "side" if t[0] != o["side"] else "price")
            if t is None or t[0] != o["side"] or not red:
                continue
            what = self.place(o["key"], o["ticker"], o["event"], o["series"], o["wend"], t[0], t[1], red)
            self.hour["replaced"] += 1
            self.j.write("replace", key=o["key"], ticker=o["ticker"], old=o["price"], new=str(t[1]), what=what)

    # -- the scan: a pass over the markets ending within LOOKAHEAD_S, then one bid a key ----------------------------

    def scan_pass(self):
        if self.st.get("hold") is not None:
            return                       # a hold places nothing: no listing is read for it (TZ-77)
        if not self.trading():
            self.j.write("scan", trading=False)
            return
        t0 = self.clock()
        n, pages, cursor, complete = collections.Counter(), 0, "", False
        cands = collections.defaultdict(list)
        while pages < 400:
            q = {"min_close_ts": int(t0), "max_close_ts": int(t0) + self.R.LOOKAHEAD_S, "mve_filter": "exclude",
                 "limit": 1000}
            if cursor:
                q["cursor"] = cursor
            r = self.call("GET", "/markets", query=q)
            if r.status != 200 or not isinstance(r.doc, dict):
                n["page_errors"] += 1
                break
            pages += 1
            for m in r.doc.get("markets") or []:
                n["markets"] += 1
                if not self.R.market_ok(m):
                    continue
                n["active"] += 1
                if not self.R.in_window(m, self.clock()):
                    continue
                n["window"] += 1
                if pre_ok(m):
                    n["pre"] += 1
                    cands[self.R.key_of(m)].append(cand_of(m))
            cursor = r.doc.get("cursor") or ""
            r = m = None                 # the page leaves memory before the next is read (TZ-71)
            self.between()
            if not cursor:
                complete = True
                break
        self.place_pass(cands, n)
        self.j.write("scan", pages=pages, complete=complete, s=round(self.clock() - t0, 1), **dict(n))
        self.st["scans"] = self.st.get("scans", 0) + 1

    def place_pass(self, cands, n):
        """Of every key neither occupied nor done, its first candidate by rank whose book gives KM1's bid: there one
        bid - SIZE for a key free, the rest of SIZE on its own market and side for a key owned."""
        refused = {o["ticker"] for o in self.orders.values() if o.get("status") == "refused" and
                   o.get("scope") == "market"}
        skip = {o["key"] for o in self.orders.values() if o.get("status") == "refused" and
                o.get("scope") == "series-day"}
        plan = []
        for key, cs in cands.items():
            if key in skip:
                continue
            state, ticker, side, filled = key_state(self.by_key(key))
            if state == "occupied" or (state == "owned" and filled >= SIZE):
                n["held"] += 1
                continue
            cs = sorted(((rank(c[0]),) + c for c in cs if c[0] not in refused and
                         (state == "free" or c[0] == ticker)), key=lambda x: x[0])
            if cs:
                plan.append((cs[0][0], key, state, side, filled, cs))
        bk = self.books([c[1] for *_a, cs in plan for c in cs])
        for _r0, key, state, side, filled, cs in sorted(plan, key=lambda x: x[0]):
            self.term_check()
            if state == "free" and self.max_orders is not None and self.placed_now >= self.max_orders:
                break
            for _r, ticker_, event, series, wend in cs:
                t = target(bk[ticker_]) if ticker_ in bk else None
                if t is None or (state == "owned" and t[0] != side):
                    continue
                n["band"] += 1
                what = self.place(key, ticker_, event, series, wend, t[0], t[1],
                                  SIZE if state == "free" else SIZE - filled)
                n["order:" + what.split(":")[0]] += 1
                if state == "free" and what in ("live", "closed", "lost"):
                    self.placed_now += 1
                break

    def between(self):
        """Between two pages: the series read saved, the Boss's commands, the ledger and the books when due."""
        if self.series_dirty:
            self.save_series()
            self.series_dirty = False
        self.poll(0)
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        if self.clock() >= self.due["ledger"]:
            self.due["ledger"] = self.clock() + LEDGER_S
            self.ledger_cycle()
        if self.clock() >= self.due["book"]:
            self.due["book"] = self.clock() + BOOK_S
            self.book_cycle()

    # -- the ledger: fills known, positions agreeing, settlements, the cash reconciled ------------------------------

    def ingest(self, fills, settles):
        """The venue's new fills and settlements: each one of ours or the unit stops; a fill of ours that took
        liquidity stops it. A fill of an order of ours whose create's answer was lost is its own where its market is
        that order's. A settlement of a market where an order of ours stands, listed before the fill of it, waits for
        that fill: it is read again at every cycle (TZ-77)."""
        oids = {o["oid"]: c for c, o in self.orders.items() if o.get("oid")}
        for f in fills or ():
            if f["id"] in self.fills:
                continue
            coid = oids.get(f["oid"])
            if coid is None:
                lost = [c for c, o in self.orders.items() if o.get("ticker") == f["ticker"] and
                        o.get("status") in ("sent", "unknown", "lost") and not o.get("oid")]
                if not lost:
                    raise Stop("FOREIGN", "a fill on %s by an order not the unit's" % f["ticker"])
                coid = lost[0]
                self.note(coid, oid=f["oid"], status="gone", gone_t=self.clock())
                oids[f["oid"]] = coid
            if f.get("taker") is not False:
                raise Stop("TAKER", "a fill of the unit's on %s took liquidity" % f["ticker"])
            self.fills[f["id"]] = f
            self.j.write("fill", ticker=f["ticker"], side=f["side"], count=str(f["count"]), price=str(f["price"]),
                         fee=str(f["fee"]), oid=self.K.mask(f["oid"]))
            self.hour["fills"] += 1
        held = {o["ticker"] for o in self.orders.values() if o.get("oid") in self.ingested()}
        ours = {o.get("ticker") for o in self.orders.values()}
        for s in settles or ():
            if s["ticker"] in self.settles or s["ticker"] in ours and s["ticker"] not in held:
                continue
            if s["ticker"] not in held:
                raise Stop("FOREIGN", "a settlement of %s, not a market the unit holds" % s["ticker"])
            self.settles[s["ticker"]] = s
            self.j.write("settle", ticker=s["ticker"], revenue=str(s["revenue"]), result=s["result"])
            self.hour["settles"] += 1

    def sweep(self, resting):
        """The resting orders of subaccount SUB against the unit's own: each one of the unit's or the unit stops; the
        fills the venue records on each; and an order of ours missing from them, older than LIST_GRACE_S, gone - its
        record to read."""
        now, mine = self.clock(), {o["oid"]: c for c, o in self.orders.items() if o.get("oid")}
        for oid, ro in resting.items():
            c = mine.get(oid)
            if c is None:
                c = ro.get("client_order_id")
                if c not in self.orders or self.orders[c].get("status") not in ("sent", "unknown", "lost"):
                    raise Stop("FOREIGN", "a resting order on %s not the unit's" % ro.get("ticker"))
                self.note(c, oid=oid, status="live", found=True)
            o = self.orders[c]
            if o.get("status") in ("gone", "unknown", "lost"):
                self.note(c, status="live")
            seen = self.R.fr(ro.get("fill_count_fp"))
            if seen is not None and seen != self.R.fx(o.get("seen_fill")):
                self.note(c, seen_fill=str(seen))
        for c, o in list(self.orders.items()):
            if o.get("status") == "live" and o.get("oid") not in resting and now - o.get("t", now) > LIST_GRACE_S:
                self.note(c, status="gone", gone_t=now)

    def whole(self):
        """Every order of ours gone from the resting orders, or not yet seen gone, whose fills fill it whole: closed by
        them. Kalshi may list an order's record long after its fill and the cash - more than ten minutes, 2026-12-19 -
        and an order filled whole has nothing more for its record to say; a closed order whose fills are more than its
        record said is closed by its fills too (TZ-77)."""
        ing = self.ingested()
        for c, o in list(self.orders.items()):
            st = o.get("status")
            if st not in ("live", "gone", "closed") or o.get("oid") not in ing:
                continue
            got = ing[o["oid"]][0]
            if got > (self.R.fx(o.get("fill")) or Fr(0)) if st == "closed" else got >= self.R.fx(o["count"]):
                self.note(c, status="closed", fill=str(got), closed_t=self.clock(), by="fills")
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(got), status="by its fills")

    def resolve(self, reads=1):
        """Every order of ours gone from the resting orders: closed by its fills where they fill it whole (whole); else
        its record read - closed with its fill where it rests no more, live where it rests. One with no record waits:
        its key takes no bid and its money is counted at its most (at_risk), and it holds and stops nothing; its
        window ended PRUNE_LOST_S before, no fill of it can be listed any more, and it is closed with the fills it has
        (TZ-77)."""
        self.whole()
        for c, o in list(self.orders.items()):
            if o.get("status") != "gone" or not o.get("oid"):
                continue
            f = self.find_order(o["ticker"], oid=o["oid"], reads=reads)
            if f is not None and f.get("status") != "resting":
                fill = self.R.fr(f.get("fill_count_fp")) or Fr(0)
                self.note(c, status="closed", fill=str(fill), closed_t=self.clock())
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(fill), status=f.get("status"))
            elif f is not None:
                self.note(c, status="live")
            elif self.clock() > o.get("wend", self.clock()) + PRUNE_LOST_S:
                got = self.ingested().get(o["oid"], (Fr(0), Fr(0)))[0]
                self.note(c, status="closed", fill=str(got), closed_t=self.clock(), by="window")
                self.j.write("closed", coid=c, ticker=o["ticker"], fill=str(got), status="no record")
            elif self.clock() - o.get("gone_t", self.clock()) > PENDING_MAX_S and "norec" not in o:
                self.note(c, norec=self.clock())
                self.j.write("norecord", coid=c, ticker=o["ticker"], oid=self.K.mask(o["oid"]),
                             s=round(self.clock() - o["gone_t"]))

    def unanswered(self):
        """Every order sent whose answer was lost - its request met a refusal or a restart: looked up by its client id,
        and lost where it is not found."""
        for c, o in list(self.orders.items()):
            if o.get("status") in ("sent", "unknown"):
                f = self.find_order(o["ticker"], coid=c)
                if f is None:
                    self.note(c, status="lost", why="sent, its answer lost, and not found")
                else:
                    self.adopt(c, f)

    def confirm(self, positions):
        """Each order's fill as the venue records it - a live order's in the resting orders, a closed one's final -
        against the fills of it ingested; each market's position against the fills on it. What stands apart, and since
        when, is `mismatch`; `late` what has stood so past PENDING_MAX_S - past LAG_MAX_S where Kalshi's own lag
        explains it: a fill its order's record already counts, a position gone whole with its settlement not yet
        listed, a position on a market where an order of ours is open or its fills not all listed; `lag` the markets
        whose rows Kalshi still owes - these, and every order gone with no record - beside which the cash may stand
        apart, each with the instant its missing rows may be as old as: the order's own (TZ-77)."""
        ing, now, apart, moving, owed = self.ingested(), self.clock(), {}, set(), {}

        def agree(what, ok, lag):
            if not ok:
                apart[what] = (self.mismatch[what][0] if what in self.mismatch else now, lag)

        def owe(o):
            owed[o["ticker"]] = min(owed.get(o["ticker"], now), o.get("t", now))

        for c, o in self.orders.items():
            if o.get("status") in OPEN:
                moving.add(o["ticker"])
            if o.get("status") == "gone":
                owe(o)
            if not o.get("oid") or o.get("status") not in ("live", "closed") or o.get("by"):
                continue
            venue = self.R.fx(o.get("fill") if o["status"] == "closed" else o.get("seen_fill")) or Fr(0)
            got = ing.get(o["oid"], (Fr(0), Fr(0)))[0]
            if got < venue:
                moving.add(o["ticker"])
                owe(o)
            agree("order " + c, got == venue if o["status"] == "closed" else got >= venue, got < venue)
        if positions is None:
            apart.update({w: v for w, v in self.mismatch.items() if w.startswith("position ")})
        else:
            net = collections.defaultdict(lambda: Fr(0))
            for f in self.fills.values():
                net[f["ticker"]] += f["count"] if f["side"] == "yes" else -f["count"]
            for t in set(net) | set(positions):
                if t not in self.settles:
                    p = positions.get(t) or Fr(0)
                    agree("position " + t, p == net.get(t, Fr(0)), p == 0 or t in moving)
        for w, (since, lag) in apart.items():
            if lag and w.startswith("position "):
                owed.setdefault(w[9:], since)
        self.mismatch, self.lag = apart, owed
        self.late = sorted(w for w, (since, lag) in apart.items()
                           if now - since > (LAG_MAX_S if lag else PENDING_MAX_S))

    def reconcile(self):
        """The cash of subaccount SUB against B0 less OUT plus BACK, within the tolerance. A read apart strikes only
        while both the venue's fills and settlements and the cash stand where they stood at the read before and
        Kalshi owes no row that could explain it (lag, SIZE a market at most; TZ-77) - records or cash in motion are
        its lag, which clears itself, as a deposit does not (map section 7 items 226 and 238 (2)). RECON_STRIKES such
        reads since the last that reconciled hold the unit, until a read reconciles (TZ-71), however long (TZ-77).
        Returns whether this read reconciled, or stood apart by no more than those rows: None where the cash was not
        read or an order's answer is unknown."""
        if any(o.get("status") in ("sent", "unknown") for o in self.orders.values()):
            return None
        self.balance = self.read_balance()
        if self.balance is not None:             # the cash as Kalshi reports it, for the Boss's messages (TZ-72)
            self.st["cash"], self.st["cash_t"] = str(self.balance), self.clock()
        ok, diff = self.R.recon_reading(self.balance, self.b0(), self.led(), len(self.fills) + len(self.settles))
        counts = (len(self.fills), len(self.settles))
        if ok is False:
            ok = self.owes(diff)
            still = counts == self.last_counts and self.balance == self.last_balance and not ok
            if still:
                self.strikes["recon"] += 1
            self.j.write("recon", ok=False, diff=str(diff), strikes=self.strikes["recon"], lag=not still)
            if still and self.strikes["recon"] >= RECON_STRIKES:
                self.hold("UNRECONCILED", str(diff), "на %s $" % self.R.usd_signed(diff, 4))
        elif ok:
            self.strikes["recon"] = 0
        self.last_counts, self.last_balance = counts, self.balance
        return ok

    def owes(self, diff):
        """Whether the rows Kalshi still owes (lag) could explain the cash apart by `diff`: SIZE a market at most, over
        the tolerance (TZ-77)."""
        return bool(self.lag) and abs(diff) <= SIZE * len(self.lag) + RECON_TOL + self.R.CENTICENT * (
            len(self.fills) + len(self.settles))

    def hold(self, reason, detail="", said=""):
        """The hold: every resting order of subaccount SUB cancelled, the hold and its ground recorded in the state, the
        Boss told once, without a sound - it asks nothing of him; `said` his words for the detail. No order is placed
        and no listing read while it stands; a ledger read whole ends it (ledger_cycle). One hold at a time: its first
        ground is the one told."""
        if self.st.get("hold") is not None:
            return
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        self.st["hold"] = {"t": self.clock(), "reason": reason, "detail": detail, "cancel_all": r.status}
        self.j.write("hold", reason=reason, detail=detail, cancel_all=r.status)
        self.save()
        self.report("KM1 · пауза: %s%s. %s, новых нет; купленное держится. Бот сверяется каждую минуту и продолжит "
                    "сам — от вас ничего не нужно." % (
                        HELD.get(reason, reason), " " + said if said else "", "Заявки сняты" if r.status == 204 else
                        "Снять заявки пока не удалось, бот повторит"), silent=True)

    def unhold(self):
        h = self.st.pop("hold")
        self.j.write("unhold", reason=h.get("reason"), s=round(self.clock() - h["t"], 1))
        self.due["scan"] = 0                 # its bids are placed again at once
        self.save()
        self.report("KM1 · пауза снята через %d мин: всё сошлось. Бот снова ставит заявки." % math.ceil(
            (self.clock() - h["t"]) / 60), silent=True)

    def room(self):
        """Whether `/` has the room to go on: over DISK_FLOOR, and ROOM_OVER more to end a hold made for it."""
        over = ROOM_OVER if (self.st.get("hold") or {}).get("reason") == "DISK" else 0
        return self.R.disk_available() >= DISK_FLOOR + over

    def queue(self, resting):
        """The queue position of each resting order of ours, read once, at the first ledger read that lists it -
        recorded, deciding nothing."""
        want = [c for c, o in self.orders.items() if o.get("status") == "live" and o.get("oid") in resting and
                "q0" not in o]
        if not want:
            return
        r = self.call("GET", "/portfolio/orders/queue_positions", query={"subaccount": SUB})
        rows = r.doc.get("queue_positions") if r.status == 200 and isinstance(r.doc, dict) else None
        if not isinstance(rows, list):
            self.j.write("queue", http=r.status)
            return
        q = {x.get("order_id"): self.R.fr(x.get("queue_position_fp")) for x in rows if isinstance(x, dict)}
        for c in want:
            if q.get(self.orders[c]["oid"]) is not None:
                self.note(c, q0=str(q[self.orders[c]["oid"]]), q0_t=self.clock())

    def ledger_cycle(self):
        """The venue's records of the account read whole, ingested and confirmed, the cash reconciled. Unread for
        PENDING_MAX_S, or apart too long (late), they hold the unit; read whole with nothing late, the cash
        reconciled, the clock and the room held, they end a hold; while one stands, every bid still on the book is
        cancelled again. The fills are read back to the oldest order whose rows Kalshi still owes (lag; TZ-77)."""
        start = self.st["start_ts"]
        fills = self.read_fills(max(start - 60, min([self.st.get("fills_ts", start), *self.lag.values()]) - 3600))
        settles = self.read_settles(max(start - 60, self.st.get("settles_ts", start) - 86400))
        positions = self.read_positions()
        resting = self.read_resting()
        if fills is None or settles is None or resting is None:
            self.j.write("ledger", read=False)
            if self.clock() - self.read_t > PENDING_MAX_S:
                raise Wait("READ", "")
            return
        self.read_t, was = self.clock(), self.st.get("hold")
        self.unanswered()
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(self.st.get("fills_ts", start), max(f["t"] for f in fills))
        if settles:
            self.st["settles_ts"] = max(self.st.get("settles_ts", start), max(s["t"] for s in settles))
        self.resting = resting
        self.sweep(resting)
        self.resolve()
        self.confirm(positions)
        self.positions = positions if positions is not None else self.positions
        self.queue(resting)
        ok = self.reconcile()
        if self.late:
            self.hold("UNCONFIRMED", self.late[0])
        elif ok is True and self.st.get("hold") is not None and not self.strikes["clock"] and self.room():
            self.unhold()
        if resting and was is not None and self.st.get("hold") is was:       # its cancel not taken before: again
            r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
            self.j.write("cancel_all", http=r.status, resting=len(resting))
        self.prune()
        led = self.led()
        if led["realized"] >= self.ceil() - 1:
            raise Stop("LOSS", "the realized loss %s USD at its stop %s" % (self.R.usd(led["realized"]),
                                                                           self.R.usd(self.ceil() - 1)))
        self.check()
        self.save()

    def positions_held(self):
        return self.R.positions_of(self.held(), self.fills, self.settles)

    def check(self):
        """KM1's reading at every CHECK_EVERY units final an hour before now: EARN reported once, NO EARN stops the
        unit."""
        ys = [u[3] for u in self.R.units_of(self.positions_held(), self.clock())]
        rd = self.st.setdefault("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        while len(ys) >= rd["n"] + CHECK_EVERY and rd["verdict"] == "UNDECIDABLE":
            n = rd["n"] + CHECK_EVERY
            le, ln, verdict = self.R.check_reading(self.T, ys, n)
            rd.update({"n": n, "earn": format(le, "f"), "no_earn": format(ln, "f"), "verdict": verdict,
                       "at": self.clock()})
            self.j.write("reading", n=n, earn=rd["earn"], no_earn=rd["no_earn"], verdict=verdict)
            self.save()
            if verdict == "EARN":
                self.report("KM1 · проверка после %d единиц: EARN — бот зарабатывает на своих исполнениях (ошибка не "
                            "больше 1 из 400). Бот продолжает; следующий шаг — за Архитектором." % n)
            elif verdict == "NO EARN":
                raise Stop("NO EARN", "KM1 read NO EARN at %d units" % n)

    # -- the attestation, the floor and the reports ----------------------------------------------------------------

    def attest_cycle(self):
        """The location attestation's end - the account's, which every key of it shares (Kalshi's changelog,
        2026-08-16): as this key reads it where Kalshi answers, else as the attestation's reader wrote it within
        ATTEST_FRESH_S (attest_of; TZ-71) - Sports, Elections and Entertainment while it holds ATTEST_MARGIN_S ahead;
        neither read, or an account that never attested, and they are left out. An end later than every end read
        before it is the Boss's renewal, told him once with a sound; the reminders before an end are remind's
        (TZ-72)."""
        prev = self.st.get("attest_last", self.st.get("attest_exp"))
        r = self.call("GET", "/api_keys")
        if r.status == 200 and isinstance(r.doc, dict):
            exp = r.doc.get("api_key_region_expiration_ts")
            self.st["attest_exp"] = exp if isinstance(exp, (int, float)) and not isinstance(exp, bool) else None
            self.st["attest_src"] = "key"
        else:
            self.st["attest_exp"], self.st["attest_src"] = attest_of(self.R.load_json(self.paths.attest), self.clock())
        self.st["attest_read"] = r.status
        exp = self.st.get("attest_exp")
        if num(exp):
            if num(prev) and exp > prev:
                self.report("KM1 · подтверждение местоположения обновлено — действует до %s. Всё в порядке." %
                            clock_text(exp, self.clock()))
            self.st["attest_last"] = max(exp, prev) if num(prev) else exp
        self.j.write("attest", exp=exp, http=r.status, src=self.st.get("attest_src"))

    def remind(self):
        """The location attestation's reminders, each with a sound and once an end (TZ-72): a day and three hours
        before it ends - each moved back out of Batumi's night (quiet) - and at the cut-off, ATTEST_MARGIN_S before
        it, when Sports, Elections and Entertainment are cancelled and skipped; the latest one due alone, those before
        it counted told. And a hold still standing HOLD_MAX_S after it began, told once more, without a sound (TZ-77).
        No request."""
        exp, now, h = self.st.get("attest_exp"), self.clock(), self.st.get("hold")
        if h is not None and not h.get("told") and now - h["t"] >= HOLD_MAX_S:
            h["told"] = True
            self.report("KM1 · пауза длится уже %d мин: %s. Бот ждёт дальше и продолжит сам — от вас ничего не нужно." % (
                (now - h["t"]) // 60, HELD.get(h.get("reason"), HELD["UNRECONCILED"])), silent=True)
        if not num(exp):
            return
        due = [s for s, at in (("day", quiet(exp - REMIND_S)), ("3h", quiet(exp - REMIND_LAST_S)),
                               ("off", exp - self.R.ATTEST_MARGIN_S)) if now >= at]
        rem = self.st.setdefault("reminded", [])
        if not due or "%s/%s" % (exp, due[-1]) in rem:
            return
        rem.extend("%s/%s" % (exp, s) for s in due if "%s/%s" % (exp, s) not in rem)
        end, cut = clock_text(exp, now), clock_text(exp - self.R.ATTEST_MARGIN_S, now)
        if due[-1] == "off":
            self.report("KM1 · подтверждение местоположения в Kalshi %s %s: заявки на спорт, выборы и развлечения "
                        "сняты и не ставятся, пока вы не подтвердите его в приложении Kalshi." % (
                            "истекло" if now >= exp else "истекает", end))
        else:
            self.report("KM1 · через %d ч, %s, истекает подтверждение местоположения в Kalshi. Подтвердите его в "
                        "приложении Kalshi — иначе в %s бот снимет заявки на спорт, выборы и развлечения." % (
                            int((exp - now + 1800) // 3600), end, cut))

    def health(self):
        """The room on `/`: under DISK_FLOOR a hold; under ROOM_WARN over it the Boss told, once a day (TZ-77)."""
        avail, day = self.R.disk_available(), int(self.clock() // 86400)
        if avail < DISK_FLOOR:
            self.hold("DISK", "%d bytes available on /" % avail, "— %s ГБ" % self.R.usd(Fr(avail, 10 ** 9)))
        elif avail < DISK_FLOOR + ROOM_WARN and self.st.get("room_day") != day:
            self.st["room_day"] = day
            self.report("KM1 · на диске сервера бота осталось %s ГБ. Ниже %s ГБ бот встанет на паузу. Попросите "
                        "архитектора студии освободить место." % (self.R.usd(Fr(avail, 10 ** 9)),
                                                                  self.R.usd(Fr(DISK_FLOOR, 10 ** 9))))

    def report(self, text, silent=False):
        """One message to the Boss's pinned chat, without a sound where `silent` or in his night: True where Telegram
        took it; a refusal journalled, never raised."""
        try:
            self.tg.send(text, silent=silent or asleep(self.clock()))
            return True
        except self.R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            return False

    def tally(self):
        """KM1's positions from its own ledger (positions_held), no request: the settled - their count, those won and
        their result, revenue less cost and fee, with their contracts - and the open, their count and their cost
        (TZ-72)."""
        ps = self.positions_held()
        done = [p for p in ps if p["settled"] is not None]
        return {"n": len(done), "won": sum(1 for p in done if p["revenue"] > p["cost"]),
                "result": sum((p["revenue"] - p["cost"] for p in done), Fr(0)),
                "count": sum((p["count"] for p in done), Fr(0)), "open_n": len(ps) - len(done),
                "open": sum((p["cost"] for p in ps if p["settled"] is None), Fr(0))}

    def mark(self, t):
        """A digest's mark, from which the next digest counts: the instant `t` and the settled positions' count,
        those won and their result as they stand (TZ-72)."""
        x = self.tally()
        return {"t": t, "n": x["n"], "won": x["won"], "result": str(x["result"])}

    def cash_parts(self, x):
        """Subaccount SUB's cash as Kalshi reported it at the reconciliation's last read - with that read's instant
        where it is older than CASH_FRESH_S - and its sum with the positions held at their cost, each as text; (None,
        None) before the first read (TZ-72). No request."""
        cash, at, now = self.R.fx(self.st.get("cash")), self.st.get("cash_t"), self.clock()
        if cash is None or not num(at):
            return None, None
        old = "" if now - at <= CASH_FRESH_S else " — прочитан %s" % clock_text(at, now)
        return "%s $%s" % (self.R.usd(cash), old), "%s $" % self.R.usd(cash + x["open"])

    def reading_line(self):
        """KM1's reading in words: the verdict of its last check; or none yet, the units final now and the next
        check, with the last check's capitals where one was made (TZ-72). No request."""
        rd = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        n, v = rd.get("n", 0), rd.get("verdict")
        if v == "EARN":
            return "Проверка: EARN после %d единиц — заработок доказан (ошибка не больше 1 из 400)" % n
        if v == "NO EARN":
            return "Проверка: NO EARN после %d единиц — бот остановлен" % n
        units = len(self.R.units_of(self.positions_held(), self.clock()))
        thr = format(self.T.threshold(), ".2f").replace(".", ",")
        return "Проверка: решения пока нет; единиц готово %d, следующая проверка — на %d%s" % (
            units, n + CHECK_EVERY, " · после %d: EARN %s / NO EARN %s из %s" % (
                n, (rd.get("earn") or "0")[:4].replace(".", ","), (rd.get("no_earn") or "0")[:4].replace(".", ","),
                thr) if n else "")

    def digest_text(self, slot):
        """The results digest (TZ-72): the cash, the positions held at their cost and their sum against the cash at
        the start; the settled since the last digest's mark and since the start - their count, won and lost, and their
        result; the sum at risk against the ceiling; the reading; and, while the attestation leaves them out, that.
        From the unit's own records; no request."""
        R, now, x = self.R, self.clock(), self.tally()
        m = self.st.get("digest_mark") if isinstance(self.st.get("digest_mark"), dict) else {}
        dn, dw, r0 = x["n"] - m.get("n", 0), x["won"] - m.get("won", 0), R.fx(m.get("result")) or Fr(0)
        cash, total = self.cash_parts(x)
        start = self.st.get("start_ts", 0)
        lines = ["KM1 · сводка на %s" % clock_text(slot, now),
                 "Баланс на Kalshi: %s" % (cash or "ещё не прочитан"),
                 "Купленное ждёт расчёта: %d поз. на %s $ по цене покупки" % (x["open_n"], R.usd(x["open"])),
                 "Всего: %s (на старте %s $)" % (total or "—", R.usd(self.b0())),
                 "С %s: рассчитано %d — выиграли %d, проиграли %d; итог %s $" % (
                     clock_text(m.get("t", start), now), dn, dw, dn - dw, R.usd_signed(x["result"] - r0)),
                 "С запуска %s: рассчитано %d — выиграли %d, проиграли %d; итог %s $%s" % (
                     R.utc(start)[8:10] + "." + R.utc(start)[5:7], x["n"], x["won"], x["n"] - x["won"],
                     R.usd_signed(x["result"]), " · на контракт %s ¢" % R.usd_signed(x["result"] / x["count"] * 100)
                     if x["count"] else ""),
                 "Под риском: %s $ из лимита %s $" % (R.usd(self.at_risk()), R.usd(self.ceil(), 0)),
                 self.reading_line()]
        if self.st.get("hold") is not None:
            lines.append("Пауза с %s: %s" % (clock_text(self.st["hold"]["t"], now), HELD.get(
                self.st["hold"].get("reason"), HELD["UNRECONCILED"])))
        exp, src = self.st.get("attest_exp"), self.st.get("attest_src")
        if not (num(exp) and now < exp - R.ATTEST_MARGIN_S):
            lines.append("Спорт, выборы, развлечения пропускаются: %s" % (
                "подтвердите местоположение в приложении Kalshi" if num(exp) or src == "never attested" else
                "срок подтверждения местоположения не прочитан (%s)" % src))
        return "\n".join(lines)

    def status_text(self):
        """«Статус»: the positions not yet settled by their count and their sum, never their list - the Boss's request
        of 2026-12-07 - and the cash line beside them (TZ-72). No request."""
        if not self.loaded:              # a start whose reads Kalshi has not served: no figure to give yet (TZ-77)
            return "KM1 · Kalshi · счёт ещё не прочитан: Kalshi не отвечает. Бот ждёт и начнёт сам."
        R, x = self.R, self.tally()
        exp = self.st.get("attest_exp")
        live = [o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"]
        on_book = sum((R.fx(o["count"]) * R.fx(o["price"]) for o in live), Fr(0))
        cash, total = self.cash_parts(x)
        mean = x["result"] / x["count"] if x["count"] else None
        lines = ["KM1 · Kalshi · заявки на фаворита 0,80–0,95 по лучшей цене покупки, по 0,10 контракта",
                 "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
                 R.utc(self.st.get("start_ts", 0))[:16].replace("T", " "),
                 "Баланс на Kalshi: %s" % ("%s · с купленным %s (на старте %s $)" % (cash, total, R.usd(self.b0()))
                                           if cash else "ещё не прочитан"),
                 "Заявок на книге: %d, в них до %s $" % (len(live), R.usd(on_book)),
                 "Открытых позиций: %d, в них %s $" % (x["open_n"], R.usd(x["open"])),
                 "Рассчитано: %d — выиграли %d, проиграли %d" % (x["n"], x["won"], x["n"] - x["won"]),
                 "Итог рассчитанных: %s $ · на контракт %s ¢ (KM0: +2,72 ¢)" % (
                     R.usd_signed(x["result"]), R.usd_signed(mean * 100) if mean is not None else "—"),
                 "Под риском: %s $ из лимита %s $" % (R.usd(self.at_risk()), R.usd(self.ceil(), 0)),
                 self.reading_line(),
                 "Сверка с балансом: %s" % (
                     "пауза с %s: %s" % (clock_text(self.st["hold"]["t"], self.clock()), HELD.get(
                         self.st["hold"].get("reason"), HELD["UNRECONCILED"]))
                     if self.st.get("hold") is not None else "да" if self.strikes["recon"] == 0 else
                     "расходится, %d чтения" % self.strikes["recon"]),
                 "Спорт, выборы, развлечения: %s" % (
                     "до %s UTC" % R.utc(exp - R.ATTEST_MARGIN_S)[:16].replace("T", " ")
                     if isinstance(exp, (int, float)) and self.clock() < exp - R.ATTEST_MARGIN_S else "пропускаются")]
        return "\n".join(lines)

    def open_lines(self, limit=OPEN_SHOWN):
        """The positions not yet settled, for the Boss to watch at a stop (his decision of 2026-12-06; «Статус» names
        their count and sum alone since TZ-72): the first `limit` by the day of their end and their ticker - market,
        side, contracts, mean price - and the count of the rest; none where nothing is open. From the unit's own
        ledger; no request."""
        ps = sorted((p for p in self.positions_held() if p["settled"] is None), key=lambda p: (p["day"], p["ticker"]))
        if not ps:
            return []
        R = self.R
        found = ["", "Купленное, ещё не рассчитано (%d) — держится до расчёта:" % len(ps)]
        side = {"yes": "да", "no": "нет"}
        found += ["%s · %s · %s контр. по %s $" % (p["ticker"], side.get(p["side"], str(p["side"])), R.usd(p["count"]),
                                                  R.usd(p["price"])) for p in ps[:limit]]
        if len(ps) > limit:
            found.append("… и ещё %d" % (len(ps) - limit))
        return found

    def names(self, tickers):
        """The markets' names as Kalshi's own pages show them, one read, at most NAME_MAX letters each, with the part of
        the event that names the game or the day: {ticker: name}; a market not read is absent."""
        r = self.k.call("GET", "/markets", query={"tickers": ",".join(tickers), "limit": 100})
        found, rows = {}, r.doc.get("markets") if r.status == 200 and isinstance(r.doc, dict) else None
        for m in rows if isinstance(rows, list) else ():
            title, sub = (" ".join(str(m.get(k) or "").replace("**", "").split()) for k in ("title", "yes_sub_title"))
            if title and isinstance(m.get("ticker"), str):
                found[m["ticker"]] = "%s [%s]" % ((title if not sub or sub in title else "%s · %s" % (title, sub))[
                    :NAME_MAX], self.R.event_part(m["ticker"]))
        return found

    def trades_text(self):
        """«Сделки»: the trades themselves, for the Boss, whose app shows no numbered subaccount (TZ-77) - the last
        day's settled, their count, won, lost and sum; the last TRADES_DONE settled and the last TRADES_OPEN bought
        and waiting, newest first: the instant, the market's name, the side and its price, the result. From the
        unit's own ledger, and one read of the names; it changes nothing."""
        if not self.loaded:
            return self.status_text()
        R, now, ps, bought = self.R, self.clock(), self.positions_held(), {}
        for f in self.fills.values():
            bought[f["ticker"]] = max(bought.get(f["ticker"], 0), f["t"])
        done = sorted((p for p in ps if p["settled"] is not None), key=lambda p: -p["settled"])
        wait = sorted((p for p in ps if p["settled"] is None), key=lambda p: -bought[p["ticker"]])
        day = [p["revenue"] - p["cost"] for p in done if p["settled"] > now - 86400]
        shown = [p["ticker"] for p in done[:TRADES_DONE] + wait[:TRADES_OPEN]]
        name = self.names(shown) if shown else {}

        def line(t, p, tail=""):
            u, b = (datetime.datetime.fromtimestamp(float(t) + x, datetime.timezone.utc) for x in (0, BATUMI_S))
            return "%s (%s) %s — «%s» по %s $%s" % (
                u.strftime("%d.%m %H:%M"), b.strftime("%H:%M"), name.get(p["ticker"], p["ticker"]),
                {"yes": "да", "no": "нет"}.get(p["side"], p["side"]), R.usd(p["price"]), tail)

        won = sum(1 for x in day if x > 0)
        lines = ["KM1 · сделки, по 0,10 контракта · время UTC, в скобках Батуми",
                 "За 24 часа рассчитано %d: выиграли %d, проиграли %d, итог %s $" % (
                     len(day), won, len(day) - won, R.usd_signed(sum(day, Fr(0)))), "",
                 "Рассчитано — последние %d из %d:" % (min(len(done), TRADES_DONE), len(done))]
        lines += [line(p["settled"], p, " → %s %s $" % (
            "выиграла" if p["revenue"] > p["cost"] else "проиграла", R.usd_signed(p["revenue"] - p["cost"], 4)))
            for p in done[:TRADES_DONE]]
        lines += ["", "Куплено, ждёт расчёта — последние %d из %d:" % (min(len(wait), TRADES_OPEN), len(wait))]
        lines += [line(bought[p["ticker"]], p) for p in wait[:TRADES_OPEN]]
        return "\n".join(lines)

    def digests(self):
        """The hour's counts into the journal, no message - the hourly digest and the day's summary gone; the results
        digest at each of DIGEST_HOURS UTC, without sound, once a slot, the next counting from the last Telegram
        took (TZ-72). No request."""
        now = self.clock()
        h = int(now // 3600)
        if self.st.get("hour") is None:
            self.st["hour"] = h
        if h > self.st["hour"]:
            if self.hour:
                self.j.write("hour", t0=self.st["hour"] * 3600, **dict(self.hour))
            self.hour = collections.Counter()
            self.st["hour"] = h
        slot = slot_of(now)
        if not num(self.st.get("digest_slot")):
            self.st["digest_slot"] = slot
        if slot > self.st["digest_slot"]:
            if self.report(self.digest_text(slot), silent=True):
                self.st["digest_mark"] = self.mark(slot)     # the next counts from the last the Boss received
            self.st["digest_slot"] = slot

    # -- Telegram: the Boss's commands ----------------------------------------------------------------------------

    def poll(self, wait):
        """The pinned chat's commands since the last read: «Стоп» sets the stop, «Статус», /start and «Сделки»
        answer."""
        if wait == 0 and self.clock() < self.due["tg"]:
            return
        self.due["tg"] = self.clock() + TG_POLL_S
        try:
            ups = self.tg.updates(self.st.get("tg_offset"), wait)
        except self.R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])
            if wait:
                self.sleep(min(wait, 5))
            return
        if not ups:
            return
        self.st["tg_offset"] = max(u.get("update_id", 0) for u in ups if isinstance(u, dict)) + 1
        for _uid, cmd in self.R.chat_commands(ups, self.tg.chat):
            self.j.write("command", cmd=cmd)
            if cmd == "stop":
                self.stop_reason = "Стоп"
            elif cmd in ("status", "start"):
                self.report(self.status_text())
            elif cmd == "trades":
                self.report(self.trades_text())
        self.save()

    # -- the stop --------------------------------------------------------------------------------------------------

    def stop(self, reason, detail=""):
        """Every resting order of subaccount SUB cancelled and read gone, the stop record written, the Boss told.
        Returns 3, the exit systemd does not restart."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = self.resting_gone()
        rec = {"reason": reason, "detail": detail, "t": self.clock(), "cancel_all": r.status, "resting_gone": gone,
               "code_sha256": code_sha()}
        self.R.write_stop(self.paths, rec)
        self.j.write("stop", **rec)
        self.stop_reason = reason
        self.save()
        label = {"drill": "проверка кнопки «Стоп» пройдена", "Стоп": "кнопка «Стоп»",
                 "reprove": "проверка новой версии кода"}.get(reason, reason)
        self.report("KM1 остановлен: %s%s. Его заявки сняты; купленное держится до расчёта; новых заявок нет. Запуск "
                    "снова — только на хосте.\n\n%s" % (label, (" — " + detail) if detail and reason not in (
                        "drill", "reprove") else "", "\n".join([self.status_text()] + self.open_lines())))
        return 3

    def resting_gone(self):
        """The resting orders of subaccount SUB read until none is listed, at most READS reads READ_GAP_S apart: the
        read that listed none, or None."""
        for n in range(READS):
            q = self.k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
            if q.status == 200 and isinstance(q.doc, dict) and not q.doc.get("orders"):
                return n + 1
            self.sleep(READ_GAP_S)
        return None

    def shutdown(self):
        """systemd's stop: every resting order of subaccount SUB cancelled and read gone, and no stop record - the
        unit starts again where systemd starts it. Returns 0."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = self.resting_gone()
        self.j.write("term", cancel_all=r.status, resting_gone=gone)
        self.save()
        self.report("KM1 выключен на хосте: его заявки %s; купленное держится до расчёта." % (
            "сняты" if gone else "сняты не подтверждённо — Kalshi ещё показывает их"))
        return 0

    # -- the run ---------------------------------------------------------------------------------------------------

    @property
    def K(self):
        return RULES["k"]

    def load_venue(self):
        """The venue's records since the unit's start, read whole: every order sent with no answer looked up by its
        client id, the resting orders swept, the fills and settlements ingested, every order gone resolved."""
        self.unanswered()
        start = self.st["start_ts"]
        resting, fills, settles = self.read_resting(), self.read_fills(start - 60), self.read_settles(start - 60)
        if fills is None or settles is None or resting is None:
            raise Wait("READ", "")
        self.read_t = self.clock()
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(f["t"] for f in fills)
        if settles:
            self.st["settles_ts"] = max(s["t"] for s in settles)
        self.resting = resting
        self.sweep(resting)
        self.resolve()

    def step(self):
        """One turn of the loop; a state met in it that ends by itself holds the unit (Wait), its reports and the
        Boss's commands going on (TZ-77)."""
        try:
            self.turn()
        except Wait as w:
            self.hold(w.reason, w.detail)
            self.idle()

    def idle(self):
        """A turn with nothing read of the venue: the reports, the state, the Boss's commands, a short poll."""
        self.digests()
        self.remind()
        self.save()
        self.due["tg"] = 0
        self.poll(TG_POLL_S)

    def begin(self):
        """The venue's records read at the start (load_venue): while Kalshi does not serve them, refuses the key or the
        clock is off, the unit holds and reads them again every LEDGER_S, the Boss's commands and systemd's stop read
        between (TZ-77)."""
        while True:
            try:
                self.load_venue()
                self.loaded = True
                return
            except Wait as w:
                self.hold(w.reason, w.detail)
            t = self.clock()
            while self.clock() - t < LEDGER_S:
                self.remind()
                self.save()
                self.due["tg"] = 0
                self.poll(TG_POLL_S)
                if self.stop_reason:
                    raise Stop(self.stop_reason)
                self.term_check()

    def turn(self):
        """One turn of the loop: the commands, the ledger, the books, the scan, the attestation, the floor and the
        reports when each is due; then a short poll of the chat until the next is due."""
        now = self.clock()
        if self.stop_reason:
            raise Stop(self.stop_reason)
        self.term_check()
        if now >= self.due["ledger"]:
            self.due["ledger"] = now + LEDGER_S
            self.ledger_cycle()
        if self.clock() >= self.due["book"]:
            self.due["book"] = self.clock() + BOOK_S
            self.book_cycle()
        if self.clock() >= self.due["scan"]:
            self.due["scan"] = self.clock() + SCAN_S
            self.scan_pass()
        if self.clock() >= self.due["attest"]:
            self.due["attest"] = self.clock() + ATTEST_S
            self.attest_cycle()
        if self.clock() >= self.due["health"]:
            self.due["health"] = self.clock() + HEALTH_S
            self.health()
        if self.series_dirty:
            self.save_series()
            self.series_dirty = False
        self.digests()
        self.remind()
        self.save()
        wait = min(self.due["ledger"], self.due["book"], self.due["scan"]) - self.clock()
        if wait >= 1:
            self.due["tg"] = 0
            self.poll(int(min(wait, TG_POLL_S)))
        elif wait > 0:
            self.sleep(wait)

    def run(self, max_loops=None):
        """The unit's loop until a stop. Returns 3 after a stop."""
        try:
            self.st["digest_slot"] = slot_of(self.clock())       # no digest of a slot passed while it was down
            self.begin()
            if not isinstance(self.st.get("digest_mark"), dict):
                self.st["digest_mark"] = self.mark(self.clock())
            self.st.pop("cash", None)            # a cash read before this start is not shown beside the positions
            self.st.pop("cash_t", None)          # read now: the reconciliation's first read shows it
            self.j.write("start", b0=self.st["b0"], ceil=self.st["ceil"], orders=len(self.orders),
                         fills=len(self.fills), settles=len(self.settles), code_sha256=code_sha())
            out("SERVE start: %d orders, %d live, %d fills, %d settlements, at risk %s" % (
                len(self.orders), len([o for o in self.orders.values() if o.get("status") == "live"]),
                len(self.fills), len(self.settles), self.R.usd(self.at_risk())))
            self.report("KM1 запущен: ставит заявки на покупку фаворита по его лучшей цене покупки в 0,80–0,95, по "
                        "0,10 контракта, и держит купленное до расчёта. Лимит %s $. Кнопки: «Стоп», «Статус», «Сделки».\n\n%s"
                        % (self.R.usd(self.ceil(), 0), self.status_text()))
            loops = 0
            while max_loops is None or loops < max_loops:
                loops += 1
                self.step()
            return 0
        except Term:
            return self.shutdown()
        except Stop as s:
            return self.stop(s.reason, s.detail)

# ---- the host: its identity, KH - K2's reading of it ---------------------------------------------------------------


def assert_kalshi_host():
    K, _T, R = frozen()
    keys = R.host_keys()
    checks = R.kh_checks(R.first_label(socket.gethostname()), K.os_release(R.read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(R.CAPTURE_MARK), os.path.exists(R.PRIMARY)], keys,
                         os.path.isdir(ETC))
    return all(checks.values()), checks

# ---- the modes -----------------------------------------------------------------------------------------------------


def run_cmd(argv, timeout=60):
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout,
                        env=dict(os.environ, TZ="UTC", LC_ALL="C", SYSTEMD_COLORS="0", SYSTEMD_PAGER=""))
    return cp.returncode, cp.stdout, cp.stderr


def print_checks(name, checks):
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("%s %s: %d of %d" % (name, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return ok


def mode_host():
    ok, checks = assert_kalshi_host()
    print_checks("KH", checks)
    assert ok, "BLOCKED: KH %d of %d" % (sum(checks.values()), len(checks))
    return 0


def load_key(paths):
    K, _T, R = frozen()
    kid = (R.read_text(paths.keyid, "") or "").strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % paths.keyid
    assert R.private_file_ok(paths.key), "BLOCKED: %s: %s" % (paths.key, R.file_state(paths.key))
    with open(paths.key, encoding="ascii") as fh:
        seed = K.seed_of(fh.read())
    assert K.public_pem(K.ed_public(seed)) == R.read_text(paths.pub), "BLOCKED: the key's two halves differ"
    return kid, seed


def open_venue(paths, transport=None, tg_transport=None, need_tg=True):
    K, T, R = frozen(paths.svc if os.path.isdir(paths.svc) else None)
    kid, seed = load_key(paths)
    k = K.Kalshi(transport or R.Link(K_HOST), kid, seed)
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths)) if need_tg else None
    return K, T, k, tg


def ready_flow(paths, k, tg, K):
    """G-READY's reads and checks. Returns (ok, checks, facts)."""
    R, f = k2(), {}
    st = k.call("GET", "/exchange/status")
    f["trading"] = st.status == 200 and isinstance(st.doc, dict) and st.doc.get("trading_active") is True
    keys = k.call("GET", "/api_keys")
    f["api_keys"] = keys.status
    if keys.status == 200 and isinstance(keys.doc, dict):
        mine = [x for x in keys.doc.get("api_keys") or [] if isinstance(x, dict) and x.get("api_key_id") == k.key_id]
        f["key"] = {x: mine[0].get(x) for x in ("name", "scopes", "subaccount")} if mine else None
        exp = keys.doc.get("api_key_region_expiration_ts")
        f["attest_exp"] = exp if isinstance(exp, (int, float)) else None
    else:
        f["key"], f["attest_exp"] = None, None
        f["api_keys_said"] = (K.said(keys.doc) if keys.doc else str(keys.err))[:200]
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    rows = sb.doc.get("subaccount_balances") if sb.status == 200 and isinstance(sb.doc, dict) else None
    f["subaccounts"] = sorted({x.get("subaccount_number") for x in rows if isinstance(x, dict)}) if isinstance(
        rows, list) else None
    f["cash"] = R.sub_cash(rows, SUB, R.SHARD)
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
    f["resting"] = len(rest.doc.get("orders") or []) if rest.status == 200 and isinstance(rest.doc, dict) else None
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 1000, "subaccount": SUB})
    f["positions"] = len(pos.doc.get("market_positions") or []) if pos.status == 200 and isinstance(
        pos.doc, dict) else None
    try:
        f["bot"] = bool(tg.call("getMe").get("is_bot"))
    except R.TgError as exc:
        f["bot"], f["tg_error"] = False, str(exc)[:200]
    checks = {"R1 the exchange trading": f["trading"],
              "R2 this key restricted to subaccount %d: Kalshi's listing of subaccount balances holds its rows alone"
              % SUB: f["subaccounts"] == [SUB],
              "R3 subaccount %d's cash on shard 0 at least %s USD" % (SUB, R.usd(LIMIT, 0)): f["cash"] is not None
              and f["cash"] >= LIMIT,
              "R4 no resting order of subaccount %d" % SUB: f["resting"] == 0,
              "R5 no open position of subaccount %d" % SUB: f["positions"] == 0,
              "R6 the bot answers, its chat pinned": f["bot"]}
    return all(checks.values()), checks, f


def facts_line(f):
    return {x: (str(v) if isinstance(v, Fr) else v) for x, v in f.items()}


def mode_ready(paths=P, transport=None, tg_transport=None):
    if transport is None:
        k2().floors()
    K, _T, k, tg = open_venue(paths, transport, tg_transport)
    ok, checks, f = ready_flow(paths, k, tg, K)
    out("API KEYS read by this key: status %s%s; the attestation %s" % (
        f["api_keys"], (", this key listed %s" % f["key"]) if f.get("key") else (
            ", %s" % f.get("api_keys_said", "this key not listed")),
        k2().utc(f["attest_exp"]) if f.get("attest_exp") else "unread: Sports, Elections and Entertainment left out"))
    out("ACCOUNT %s" % facts_line(f))
    return 0 if print_checks("G-READY", checks) else 4


def mode_find_chat(paths=P, tg_transport=None, wait_s=1800, sleep=time.sleep, clock=time.time):
    """The one private chat that sent /start among the bot's updates, read every 30 s for at most wait_s: pinned
    into chat-id by exclusive create, and told so."""
    R = k2()
    if os.path.exists(paths.chat):
        out("CHAT pinned already: %s" % R.file_state(paths.chat))
        return 0
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), None)
    me = tg.call("getMe")
    out("BOT is_bot %s" % me.get("is_bot"))
    t_end = clock() + wait_s
    while True:
        chats = R.start_chats(tg.call("getUpdates", allowed_updates=["message"]))
        if len(chats) == 1:
            R.write_private(paths.chat, ("%d\n" % chats[0]).encode())
            tg.chat = chats[0]
            tg.send("KM1 подключён к этому чату. Отсюда — отчёты и кнопки «Стоп» и «Статус».")
            out("CHAT pinned: one private chat sent /start; %s" % R.file_state(paths.chat))
            return 0
        assert len(chats) < 2, "BLOCKED: %d private chats sent /start; none pinned" % len(chats)
        if clock() >= t_end:
            out("CHAT none sent /start within %d s" % wait_s)
            return 4
        sleep(30)


def new_state(b0, clock):
    return {"v": 1, "start_ts": int(clock()), "b0": str(b0), "ceil": str(min(LIMIT, b0)), "limit": str(LIMIT),
            "size": SIZE_TEXT, "code_sha256": code_sha(), "reading": {"n": 0, "verdict": "UNDECIDABLE"}}


def cross_try(u, o, tries=2):
    """G-CROSS: a post-only bid of SIZE at the favourite's ask on the market of a bid of ours, by the unit's own order
    path - the venue must refuse it, and nothing fill. Where it rests instead - the book moved - it is cancelled by its
    id at once and tried again, at most `tries` times. Returns (pass, what each try became)."""
    seen = []
    for _n in range(tries):
        b = u.books([o["ticker"]]).get(o["ticker"])
        px = cross_price(o["side"], b) if b is not None else None
        if px is None or not (0 < px < 1):
            seen.append("no ask")
            continue
        what = u.place(o["key"], o["ticker"], o["event"], o["series"], o["wend"], o["side"], px, SIZE, kind="cross")
        seen.append(what)
        if what == "crossed":
            return True, seen
        if what == "live":
            u.cancel(u.orders[u.last_coid], "prove cross")
            continue
        return False, seen
    return False, seen


def final_reads(u, rec, reads=READS):
    """After the run's own stop: every order of this run's final by its record, the fills and settlements ingested, its
    fills confirmed by the orders' records and the positions, nothing else apart but by Kalshi's own lag (confirm), and
    the cash reconciled, or apart by no more than the rows Kalshi owes (owes; TZ-77) - at most `reads` reads
    BALANCE_GAP_S apart. An order of before this run's whose record Kalshi does not list, or whose answer was lost,
    waits, as the unit lets it."""
    R = u.R
    start, ok_n, diff = u.st["start_ts"], None, None
    mine = {w for c, o in u.orders.items() if o.get("t", 0) >= rec["t"] for w in (
        "order " + c, "position " + o["ticker"])}
    for n in range(1, reads + 1):
        for c, o in list(u.orders.items()):
            if o.get("status") in ("live", "gone") and o.get("oid"):
                f = u.find_order(o["ticker"], oid=o["oid"], reads=1)
                if f is not None and f.get("status") != "resting":
                    u.note(c, status="closed", fill=str(R.fr(f.get("fill_count_fp")) or Fr(0)), closed_t=u.clock())
        fills, settles, positions = u.read_fills(start - 60), u.read_settles(start - 60), u.read_positions()
        u.ingest(fills or [], settles or [])
        u.whole()
        u.confirm(positions)
        agree = None not in (fills, settles, positions) and not [w for w, (_since, lag) in u.mismatch.items()
                                                                 if not lag or w in mine]
        closed = not [o for c, o in u.orders.items() if o.get("status") in OPEN and (
            "order " + c in mine or o["status"] not in ("gone", "lost"))]
        okr, diff = R.recon_reading(u.read_balance(), u.b0(), u.led(), len(u.fills) + len(u.settles))
        if agree and closed and (okr or okr is False and u.owes(diff)):
            ok_n = n
            break
        u.sleep(BALANCE_GAP_S)
    rec["final_reads"], rec["diff"] = ok_n, None if diff is None else str(diff)
    return ok_n is not None


def order_path(u, rec, sleep):
    """The order path, by the unit's own code: one pass of the scan placing at most PROVE_ORDERS bids on free keys -
    G-POST; each read resting - G-REST; a post-only bid at the favourite's ask refused - G-CROSS; one bid cancelled by
    its id and read gone, its record final - G-CANCEL. The prove's and the reprove's, one implementation."""
    R = u.R
    n0 = set(u.orders)
    u.scan_pass()
    bids = [o for c, o in u.orders.items() if c not in n0 and o.get("kind") == "bid" and
            o.get("status") in OPEN + ("closed",)]
    live = [o for o in bids if o["status"] == "live"]
    rec["bids"] = [{x: o.get(x) for x in ("ticker", "side", "price", "count", "status", "series", "category")}
                   for o in bids]
    rec["G-POST"] = bool(live)
    for o in bids:
        out("PROVE bid on %s %s at %s: %s" % (o["ticker"], o["side"], o["price"], o["status"]))
    listed = None
    if live:
        for n in range(1, READS + 1):
            resting = u.read_resting() or {}
            if all(o["oid"] in resting for o in live):
                listed = n
                break
            sleep(READ_GAP_S)
    rec["rest_reads"], rec["G-REST"] = listed, listed is not None
    if rec["G-REST"]:
        rec["G-CROSS"], rec["cross"] = cross_try(u, live[0])
        o = live[0]
        red = u.cancel(o, "prove") if u.orders[o["coid"]]["status"] == "live" else None
        gone = final = None
        if red is not None:
            for n in range(1, READS + 1):
                if o["oid"] not in (u.read_resting() or {o["oid"]: 1}):
                    gone = n
                    break
                sleep(READ_GAP_S)
            for n in range(1, READS + 1):
                fo = u.find_order(o["ticker"], oid=o["oid"], reads=1)
                if fo is not None and fo.get("status") != "resting" and R.fr(fo.get("fill_count_fp")) == \
                        R.fx(o["count"]) - red:
                    final = n
                    break
                sleep(READ_GAP_S)
        rec["cancel"] = {"reduced": None if red is None else str(red), "gone_reads": gone, "final_reads": final}
        rec["G-CANCEL"] = red is not None and gone is not None and final is not None


def prove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-PROVE: G-READY; Telegram; the state begun; one scan by the unit's own code placing at most PROVE_ORDERS bids
    - G-POST; each read resting - G-REST; a post-only bid at the favourite's ask refused - G-CROSS; one bid cancelled
    by its id and read gone, its record final - G-CANCEL; the unit's own loop until the Boss's «Стоп» - G-STOP; every
    order's record final, the fills confirmed and the cash reconciled - G-LEDGER; where a bid filled meanwhile, its
    fill confirmed - G-FILL - and its fee at or under Kalshi's taker model - G-FEE. Each ask of the Boss printed
    before it is sent. Returns the record."""
    R = k2()
    rec = {"code_sha256": code_sha(), "t": clock()}
    ok, checks, f = ready_flow(paths, k, tg, K)
    rec["ready"], rec["facts"] = dict(checks), facts_line(f)
    print_checks("G-READY", checks)
    if not ok:
        rec["pass"] = False
        return rec
    tg.send("KM1 · проверка связи: бот на хосте в Стокгольме говорит с этим чатом.")
    assert not os.path.exists(paths.state), "BLOCKED: a state stands already"
    st = new_state(f["cash"], clock)
    st["attest_exp"] = f.get("attest_exp")
    R.write_private(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep, max_orders=PROVE_ORDERS)
    u.st["tg_offset"] = None
    try:
        u.load_venue()
        order_path(u, rec, sleep)
        u.save()
        stop_ok, t_ask, asked = False, clock(), False
        if all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL")):
            asked = True
            ask = ("KM1 · проверка кнопки «Стоп»: нажмите «Стоп» в течение 30 минут. Бот снимет свои заявки, "
                   "остановится и запишет остановку; затем его запустят снова на хосте.")
            out("ASK the Boss in Telegram: %s" % ask)
            tg.send(ask)
            t_ask = clock()
            u.due["scan"] = clock() + SCAN_S
            while clock() - t_ask < drill_wait and not u.stop_reason:
                u.step()
        if u.stop_reason == "Стоп":
            u.stop("drill", "проверка кнопки")
            sr = R.stop_record(paths) or {}
            stop_ok = sr.get("reason") == "drill" and sr.get("cancel_all") == 204 and sr.get(
                "resting_gone") is not None
            rec["drill_s"] = round(sr.get("t", 0) - t_ask, 1)
        else:                            # no bid of the prove's left resting where it fails
            u.stop("prove", "no «Стоп» within the drill's wait" if asked else "a check before the drill failed")
        rec["G-STOP"] = stop_ok
        rec["G-LEDGER"] = stop_ok and final_reads(u, rec)
    except (Stop, Wait) as s:
        rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.stop(s.reason, s.detail)
        rec["G-STOP"], rec["G-LEDGER"] = False, False
    fs = list(u.fills.values())
    mults = {o["oid"]: R.fx(o["mult"]) for o in u.orders.values() if o.get("oid")}
    rec["fills"] = [{"ticker": x["ticker"], "side": x["side"], "count": str(x["count"]), "price": str(x["price"]),
                     "fee": str(x["fee"]), "model": str(R.fee_model(x["price"], x["count"], mults.get(x["oid"], 1)))}
                    for x in fs]
    rec["G-FILL"] = None if not fs else bool(rec.get("G-LEDGER"))
    rec["G-FEE"] = None if not fs else all(Fr(0) <= x["fee"] <= R.fee_model(x["price"], x["count"],
                                                                           mults.get(x["oid"], 1)) + R.CENTICENT
                                           for x in fs)
    u.save()
    rec["pass"] = all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER")) and \
        rec["G-FILL"] is not False and rec["G-FEE"] is not False
    return rec


def mode_prove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep,
               drill_wait=DRILL_WAIT_S):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    R = k2()
    R.floors() if transport is None else None
    R.ensure_dir(paths.var)
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if R.proved(paths, code_sha()):
        out("G-PROVE read PASS for this code already: not run again")
        return 0
    try:
        rec = prove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep, drill_wait=drill_wait)
    except Exception:                    # no bid of the prove's left resting on an error
        k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        raise
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                               default=str) + "\n").encode())
    for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER", "G-FILL", "G-FEE"):
        v = rec.get(g)
        out("%s %s" % (g, "PASS" if v else "none - no bid filled in the prove" if v is None and g in (
            "G-FILL", "G-FEE") else "FAIL"))
    out("PROVE record prove-%d.json: bids %s; cross %s; cancel %s; fills %s; final reads %s, the cash less the "
        "unit's money %s; drill %s s" % (n, rec.get("bids"), rec.get("cross"), rec.get("cancel"), rec.get("fills"),
                                         rec.get("final_reads"), rec.get("diff"), rec.get("drill_s")))
    out("G-PROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep):
    """G-REPROVE (TZ-71): this code proved over KM1's own state before it serves it, the state, its orders and its
    reading carried on. Q1 to Q6 read; the order path by the unit's own code - G-POST, G-REST, G-CROSS, G-CANCEL
    (order_path); the unit's own stop - every resting order of subaccount SUB cancelled and read gone, its stop record
    written - G-STOP; then every order's record final, the fills confirmed and the cash reconciled, at most
    REPROVE_READS reads BALANCE_GAP_S apart - G-LEDGER. Its stop is the same code «Стоп» runs, which TZ-64's drill
    proved on the Boss's press; its trigger, the chat's poll, this code leaves unchanged. Returns the record."""
    R = k2()
    rec = {"code_sha256": code_sha(), "t": clock(), "kind": "reprove"}
    st = R.load_json(paths.state) or {}
    prior = [r for r in (R.load_json(p_) or {} for p_ in R.prove_paths(paths))
             if r.get("pass") is True and r.get("code_sha256") != rec["code_sha256"]]
    sx = k.call("GET", "/exchange/status")
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    rows = sb.doc.get("subaccount_balances") if sb.status == 200 and isinstance(sb.doc, dict) else None
    subs = sorted({x.get("subaccount_number") for x in rows if isinstance(x, dict)}) if isinstance(rows, list) else None
    try:
        bot = bool(tg.call("getMe").get("is_bot"))
    except R.TgError:
        bot = False
    checks = {"Q1 the exchange trading": sx.status == 200 and isinstance(sx.doc, dict) and
              sx.doc.get("trading_active") is True,
              "Q2 this key restricted to subaccount %d: Kalshi's listing of subaccount balances holds its rows alone"
              % SUB: subs == [SUB],
              "Q3 the unit's state: its start, B0 and ceiling": isinstance(st.get("start_ts"), int) and
              bool(st.get("b0")) and bool(st.get("ceil")),
              "Q4 a prove of an earlier code of KM1's read PASS": bool(prior),
              "Q5 no stop record stands": R.stop_record(paths) is None,
              "Q6 the bot answers, its chat pinned": bot}
    rec["checks"], rec["prior"] = dict(checks), sorted({r.get("code_sha256") for r in prior})
    if not print_checks("G-REPROVE Q", checks):
        rec["pass"] = False
        return rec
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep, max_orders=PROVE_ORDERS)
    try:
        u.load_venue()
        if u.st.get("hold") is not None:     # a hold the code before this one left, ended where a whole read agrees
            u.ledger_cycle()
        order_path(u, rec, sleep)
        u.save()
        u.stop("reprove", "the reprove's own stop")
        sr = R.stop_record(paths) or {}
        rec["G-STOP"] = sr.get("reason") == "reprove" and sr.get("cancel_all") == 204 and sr.get(
            "resting_gone") is not None
        rec["G-LEDGER"] = rec["G-STOP"] and final_reads(u, rec, REPROVE_READS)
    except (Stop, Wait) as s_:
        rec["stop"] = "%s %s" % (s_.reason, s_.detail)
        u.stop(s_.reason, s_.detail)
        rec["G-STOP"], rec["G-LEDGER"] = False, False
    u.save()
    rec["ledger"] = {"orders": len(u.orders), "pruned": u.pruned, "fills": len(u.fills),
                     "settlements": len(u.settles), "at_risk": str(u.at_risk())}
    rec["pass"] = all(rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER"))
    return rec


def mode_reprove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    R = k2()
    R.floors() if transport is None else None
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if R.proved(paths, code_sha()):
        out("G-REPROVE read PASS for this code already: not run again")
        return 0
    try:
        rec = reprove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep)
    except Exception:                    # no bid of the reprove's left resting on an error
        k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        raise
    n = len(R.prove_paths(paths)) + 1
    R.write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                               default=str) + "\n").encode())
    for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER"):
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("REPROVE record prove-%d.json: prior %s; bids %s; cross %s; cancel %s; final reads %s, the cash less the "
        "unit's money %s; ledger %s" % (n, [x[:12] for x in rec.get("prior", [])], rec.get("bids"), rec.get("cross"),
                                        rec.get("cancel"), rec.get("final_reads"), rec.get("diff"),
                                        rec.get("ledger")))
    out("G-REPROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def clear_stop(paths, tg_transport=None):
    """The stop record moved into the stop history, and the chat's updates read past, so that the «Стоп» that made it
    is never read again."""
    R = k2()
    rec = R.stop_record(paths)
    assert rec is not None, "no stop record stands"
    R.ensure_dir(paths.stops)
    n = len([x for x in os.listdir(paths.stops) if x.endswith(".json")]) + 1
    name = {"Стоп": "stop"}.get(rec.get("reason")) or re.sub(r"[^A-Za-z0-9]+", "-", str(rec.get("reason"))).strip("-")
    dest = os.path.join(paths.stops, "%d-%s.json" % (n, name or "stop"))
    os.rename(paths.stop, dest)
    tg = R.Tg(tg_transport or R.Link(TG_HOST), R.read_token(paths), R.read_chat(paths))
    ups = tg.updates(None, 0)
    st = R.load_json(paths.state) or {}
    if ups:
        st["tg_offset"] = max(u["update_id"] for u in ups if isinstance(u, dict)) + 1
        tg.updates(st["tg_offset"], 0)
    R.write_atomic(paths.state, (json.dumps(st, sort_keys=True, indent=1) + "\n").encode())
    out("CLEARED the stop record %s into %s; the chat read past %s update(s)" % (rec.get("reason"), dest,
                                                                                 len(ups or [])))
    return 0


def order_states(path):
    """Each order's status, key, market, side and fill from orders.jsonl, read line by line - status's counts, every
    order of the unit's record counted, its memory a few fields an order. Pure but for the file read."""
    found = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                if ln.strip():
                    r = json.loads(ln)
                    d = found.setdefault(r["coid"], {})
                    d.update({x: r[x] for x in ("status", "key", "ticker", "side", "fill") if x in r})
    return found


def mode_status(paths=P):
    R = k2()
    st = R.load_json(paths.state) or {}
    orders = order_states(paths.orders)
    status = collections.Counter(o.get("status") for o in orders.values())
    by = collections.defaultdict(list)
    for o in orders.values():
        by[o.get("key")].append(o)
    keys = collections.Counter(key_state(os_)[0] for os_ in by.values())
    out("STATUS started %s; b0 %s; ceiling %s; orders %s; keys %s; scans %s; reading %s; attestation read %s, %s, "
        "ends %s; hold %s; stop %s" % (R.utc(st["start_ts"]) if st.get("start_ts") else "never", st.get("b0"),
                                      st.get("ceil"), dict(status), dict(keys), st.get("scans"), st.get("reading"),
                                      st.get("attest_read"), st.get("attest_src"),
                                      R.utc(st["attest_exp"]) if isinstance(st.get("attest_exp"), (int, float))
                                      else None, st.get("hold"), (R.stop_record(paths) or {}).get("reason")))
    return 0


def mode_unit(label):
    rc, so, se = run_cmd(["systemctl", "show", UNIT, "-p", "LoadState", "-p", "ActiveState", "-p", "SubState",
                          "-p", "Result", "-p", "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p",
                          "UnitFileState", "-p", "MemoryPeak", "-p", "ActiveEnterTimestamp"])
    out("UNIT %s %s" % (label, " ".join(so.split())))
    R = k2()
    same = os.path.exists(UNIT_FILE) and R.read_text(UNIT_FILE) == R.read_text(os.path.join(SVC, UNIT))
    out("UNIT FILE %s byte for byte the service's copy: %s" % (UNIT_FILE, same))
    return 0


def mode_serve(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep, max_loops=None):
    """The unit as systemd runs it. A stop record standing: exit 3 before any request."""
    R = k2()
    rec = R.stop_record(paths)
    if rec is not None:
        out("SERVE the stop record stands: %s at %s; %s" % (rec.get("reason"), R.utc(rec.get("t", 0)), R.peak_line()))
        return 3
    if transport is None:
        ok, checks = assert_kalshi_host()
        assert ok, "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]
        R.floors()
        signal.signal(signal.SIGTERM, _term)
    assert R.proved(paths, code_sha()) or transport is not None, "BLOCKED: no prove of this code read PASS"
    st = R.load_json(paths.state)
    assert isinstance(st, dict) and st.get("start_ts") and st.get("b0") and st.get("ceil"), \
        "BLOCKED: no state of the unit's"
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep)
    try:
        rc = u.run(max_loops=max_loops)
    except Exception:
        u.j.write("error", trace=traceback.format_exc()[-2000:])
        try:                             # its bids are not left on the book while no code of its reads them
            r = u.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
            cancelled = r.status == 204
            u.j.write("cancel_all", http=r.status)
        except Exception as exc:
            cancelled = False
            u.j.write("cancel_all", error=str(exc)[:200])
        u.report("KM1: ошибка в работе — его заявки %s; systemd перезапустит его через минуту." % (
            "сняты" if cancelled else "снять не удалось, он прочтёт их после перезапуска"))
        raise
    out("SERVE exit %d; %s" % (rc, R.peak_line()))
    return rc

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi and Telegram --------------------


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


def two(x):
    return "%.2f" % float(x)


class KFake:
    """Kalshi's Trade API as KM1's restricted key meets it, and Telegram's Bot API, in process: Ed25519 signatures
    verified; the key locked to subaccount 1 - a read naming another refused 403, the listing of subaccount balances
    its rows alone, as TZ-63 measured; the order books others' orders and ours; a post-only bid that would cross
    refused, as Kalshi's order-errors page says; a resting order listed only after `olag` reads of the orders, and one
    cancelled still listed resting for as many, as TZ-58 read; a fill of ours moving the cash at once and listed
    after `lag` reads of the fills; a settlement credited at once and listed after `slag` reads, as map item 226
    measured; and GET /api_keys refused or answered as `keys` says - unmeasured, both served. For TZ-77: the record of
    an order in `norec` listed nowhere once it rests no more, as Kalshi did for more than ten minutes on 2026-12-19;
    the account's reads in `down` answered 503; Kalshi's clock `skew` s from the host's."""

    def __init__(self, clock, K, pub, kid, cash=Fr(50), chat=777002, lag=1, olag=2, slag=2, keys="refused"):
        self.clock, self.K, self.pub, self.kid, self.chat = clock, K, pub, kid, chat
        self.cash, self.markets, self.series, self.books = cash, [], {}, {}
        self.orders, self.fills, self.settles, self.positions = [], [], [], {}
        self.k2_orders = [{"order_id": "k2-rest-0001", "ticker": "K2-E1-M", "status": "resting"}]
        self.lag, self.olag, self.slag, self.keys = lag, olag, slag, keys
        self.attest = int(clock()) + 7 * 86400
        self.trading, self.fail_next, self.refuse = True, None, {}
        self.on_balance, self.listing = [], None    # TZ-71: a credit at a read of the cash; a listing made page by page
        self.reads = collections.Counter()
        self.log, self.on_poll, self.unnamed, self.boom = [], [], [], None
        self.updates, self.sent, self.uid, self.tg_down = [], [], 100, False
        self.norec, self.down, self.skew = set(), set(), 0

    def reply(self, status, doc):
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(self.clock() + self.skew, usegmt=True)}, data, None, 3

    def err(self, status, code, details=""):
        return self.reply(status, {"error": {"code": code, "message": code.replace("_", " "), "details": details}})

    def expire(self):
        for o in self.orders:
            if o["status"] == "resting" and self.clock() >= o["_exp"]:
                o["status"] = "canceled"
                o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))

    def shown(self, o):
        """An order as the orders' listing shows it at this read: absent before `olag` reads, a change seen late."""
        st = None
        if o["order_id"] in self.norec and o["status"] != "resting":
            return None
        for at, s in o["_hist"]:
            if at <= self.reads["orders"]:
                st = s
        if st is None:
            return None
        d = {k: v for k, v in o.items() if not k.startswith("_")}
        d["status"] = st
        d["fill_count_fp"], d["remaining_count_fp"] = two(o["_fill"]), two(o["_rem"] if st == "resting" else 0)
        return d

    def levels(self, ticker):
        """A market's book: others' bids and ours on each side."""
        b = self.books.get(ticker, {"yes": {}, "no": {}})
        yes, no = dict(b["yes"]), dict(b["no"])
        for o in self.orders:
            if o["ticker"] == ticker and o["status"] == "resting":
                side, p = (yes, o["_y"]) if o["side"] == "bid" else (no, 1 - o["_y"])
                side[p] = side.get(p, Fr(0)) + o["_rem"]
        return yes, no

    def kalshi(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        ql = urllib.parse.parse_qs(qs)
        q = {k: v[-1] for k, v in ql.items()}
        p = path[len(K_PREFIX):]
        self.log.append((method, p, qs))
        self.reads["signed"] += 1
        if h.get("KALSHI-ACCESS-KEY") != self.kid:
            return self.err(401, "authentication_error")
        if self.reads["signed"] <= 60 and not self.K.ed_verify(self.pub, self.K.pre_sign(
                h.get("KALSHI-ACCESS-TIMESTAMP", ""), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", ""))):
            return self.err(401, "authentication_error")
        if self.fail_next == (method, p):
            self.fail_next = None
            raise OSError(104, "connection reset")
        if self.boom == (method, p):
            self.boom = None
            raise ValueError("a fault of the stand-in's, which no code of the unit's catches")
        self.expire()
        if method == "GET" and p in self.down:
            return self.err(503, "service_unavailable")
        doc = json.loads(body.decode("utf-8")) if body else {}
        if p.startswith("/portfolio/") and p != "/portfolio/subaccounts/balances" and "subaccount" not in q and \
                "subaccount" not in doc:
            self.unnamed.append((method, p))     # served all the same: a restricted key defaults to its subaccount
        if "subaccount" in q and q["subaccount"] != "1" or "subaccount" in doc and doc["subaccount"] != 1:
            return self.err(403, "subaccount_is_restricted_by_API_key")
        if method == "GET" and p == "/exchange/status":
            return self.reply(200, {"trading_active": self.trading, "exchange_index_statuses": [
                {"exchange_index": 0, "trading_active": self.trading}]})
        if method == "GET" and p == "/api_keys":
            if self.keys == "refused":
                return self.err(403, "permission_denied", "this API key is restricted to a single sub-account")
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "name": "km1-stockholm", "subaccount": 1,
                                                  "scopes": ["read", "write::trade"]}],
                                    "api_key_region_expiration_ts": self.attest})
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            if self.on_balance:
                self.on_balance.pop(0)()
            return self.reply(200, {"subaccount_balances": [{"subaccount_number": 1, "exchange_index": 0,
                                                             "balance": "%.6f" % float(self.cash)}]})
        if method == "GET" and p == "/portfolio/orders":
            self.reads["orders"] += 1
            rows = [d for d in (self.shown(o) for o in self.orders) if d and q.get("ticker") in (None, d["ticker"])
                    and q.get("status") in (None, d["status"])]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/orders/queue_positions":
            return self.reply(200, {"queue_positions": [{"order_id": o["order_id"], "market_ticker": o["ticker"],
                                                         "queue_position_fp": two(o["_q"])}
                                                        for o in self.orders if o["status"] == "resting"]})
        if method == "GET" and p == "/portfolio/positions":
            return self.reply(200, {"market_positions": [{"ticker": t, "position_fp": two(v)} for t, v in
                                                         sorted(self.positions.items()) if v], "cursor": ""})
        if method == "GET" and p == "/portfolio/fills":
            self.reads["fills"] += 1
            rows = [{k: v for k, v in f.items() if not k.startswith("_")} for f in self.fills
                    if f["_seen"] <= self.reads["fills"] and f["ts"] >= int(q.get("min_ts", 0))]
            return self.reply(200, {"fills": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            self.reads["settles"] += 1
            rows = [{k: v for k, v in s.items() if not k.startswith("_")} for s in self.settles
                    if s["_seen"] <= self.reads["settles"]]
            return self.reply(200, {"settlements": rows, "cursor": ""})
        if method == "GET" and p == "/markets" and self.listing is not None:
            pages, make = self.listing
            i = int(q.get("cursor") or 0)
            return self.reply(200, {"markets": make(i), "cursor": str(i + 1) if i + 1 < pages else ""})
        if method == "GET" and p == "/markets":
            if "tickers" in q:           # the markets by name, settled ones among them (TZ-77)
                return self.reply(200, {"cursor": "", "markets": [m for m in self.markets
                                                                  if m["ticker"] in q["tickers"].split(",")]})
            start = int(q.get("cursor") or 0)
            page = self.markets[start:start + int(q.get("limit", 1000))]
            nxt = start + len(page)
            return self.reply(200, {"markets": page, "cursor": str(nxt) if nxt < len(self.markets) else ""})
        if method == "GET" and p == "/markets/orderbooks":
            obs = []
            for t in ql.get("tickers", []):
                yes, no = self.levels(t)
                obs.append({"ticker": t, "orderbook_fp": {
                    "yes_dollars": [["%.4f" % float(x), two(s)] for x, s in sorted(yes.items()) if s > 0],
                    "no_dollars": [["%.4f" % float(x), two(s)] for x, s in sorted(no.items()) if s > 0]}})
            return self.reply(200, {"orderbooks": obs})
        if method == "GET" and p.startswith("/series/"):
            s = urllib.parse.unquote(p[len("/series/"):])
            return self.reply(200, {"series": self.series[s]}) if s in self.series else self.err(404, "not_found")
        if method == "POST" and p == "/portfolio/events/orders":
            return self.order(doc)
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders:
                if o["status"] == "resting":
                    o["status"] = "canceled"
                    o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))
            return self.reply(204, None)
        if method == "DELETE" and p.startswith("/portfolio/events/orders/"):
            oid = urllib.parse.unquote(p.rsplit("/", 1)[1])
            hit = [o for o in self.orders if o["order_id"] == oid and o["status"] == "resting"
                   and q.get("market_ticker") == o["ticker"]]
            if not hit:
                return self.err(404, "not_found")
            o = hit[0]
            o["status"] = "canceled"
            o["_hist"].append((self.reads["orders"] + self.olag, "canceled"))
            return self.reply(200, {"order_id": oid, "client_order_id": o["client_order_id"],
                                    "reduced_by": two(o["_rem"]), "ts_ms": 1})
        return self.err(404, "not_found", p)

    def order(self, b):
        t = b["ticker"]
        if t in self.refuse:
            st, code, det = self.refuse[t]
            return self.err(st, code, det)
        assert b["time_in_force"] == "good_till_canceled" and b["post_only"] is True and b["subaccount"] == 1 and \
            b["cancel_order_on_pause"] is True and isinstance(b["expiration_time"], int) and \
            b["expiration_time"] > self.clock(), b
        if any(o["client_order_id"] == b["client_order_id"] and o["status"] == "resting" for o in self.orders):
            return self.err(409, "order_already_exists")
        yes, no = self.levels(t)
        y, count = Fr(b["price"]), Fr(b["count"])
        if (b["side"] == "bid" and no and y >= 1 - max(no)) or (b["side"] == "ask" and yes and y <= max(yes)):
            return self.err(400, "invalid_order", "post only cross")
        n = len(self.orders) + 1
        oid = "%08x-0000-4000-8000-%012x" % (0xcad5ba00 + n, n)
        side_lv, px = (yes, y) if b["side"] == "bid" else (no, 1 - y)
        self.orders.append({"order_id": oid, "client_order_id": b["client_order_id"], "ticker": t,
                            "side": b["side"], "book_side": b["side"], "outcome_side": "yes" if b["side"] == "bid"
                            else "no", "yes_price_dollars": "%.4f" % float(y), "status": "resting",
                            "initial_count_fp": two(count), "subaccount_number": 1, "_y": y, "_fill": Fr(0),
                            "_rem": count, "_exp": b["expiration_time"], "_q": side_lv.get(px, Fr(0)),
                            "_hist": [(self.reads["orders"] + self.olag, "resting")]})
        return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": "0.00",
                                "remaining_count": two(count), "ts_ms": 1})

    def hit(self, ticker, count, taker=False):
        """A taker sells the favourite into a resting bid of ours on `ticker`: it fills at its own price, the cash
        moves at once, the fill listed after `lag` reads; no fee on a maker's fill of a quadratic series."""
        o = [x for x in self.orders if x["ticker"] == ticker and x["status"] == "resting"][-1]
        c = min(count, o["_rem"])
        o["_fill"] += c
        o["_rem"] -= c
        if o["_rem"] == 0:
            o["status"] = "executed"
            o["_hist"].append((self.reads["orders"], "executed"))
        side = "yes" if o["side"] == "bid" else "no"
        px = o["_y"] if side == "yes" else 1 - o["_y"]
        self.cash -= c * px
        self.positions[ticker] = self.positions.get(ticker, Fr(0)) + (c if side == "yes" else -c)
        self.fills.append({"fill_id": "f-%d" % (len(self.fills) + 1), "trade_id": "x", "order_id": o["order_id"],
                           "ticker": ticker, "market_ticker": ticker, "outcome_side": side, "book_side": o["side"],
                           "count_fp": two(c), "yes_price_dollars": "%.4f" % float(o["_y"]),
                           "no_price_dollars": "%.4f" % float(1 - o["_y"]), "is_taker": taker,
                           "fee_cost": "0.000000", "created_time": iso(self.clock()), "ts": int(self.clock()),
                           "exchange_index": 0, "subaccount_number": 1, "_seen": self.reads["fills"] + self.lag})
        return c

    def settle(self, ticker, result):
        pos = self.positions.pop(ticker, Fr(0))
        won = (pos > 0 and result == "yes") or (pos < 0 and result == "no")
        rev = int(abs(pos) * 100) if won else 0
        self.cash += Fr(rev, 100)
        self.settles.append({"ticker": ticker, "event_ticker": ticker.rsplit("-", 1)[0], "market_result": result,
                             "revenue": rev, "settled_time": iso(self.clock()), "fee_cost": "0.0000",
                             "exchange_index": 0, "_seen": self.reads["settles"] + self.slag})

    def telegram(self, method, host, path_qs, headers, body=None, timeout=None):
        name = path_qs.rsplit("/", 1)[1]
        params = json.loads(body.decode("utf-8")) if body else {}
        if name == "getMe":
            return self.tg_ok({"id": 2, "is_bot": True, "first_name": "KM1"})
        if name == "getUpdates":
            if params.get("timeout") and self.on_poll:
                self.on_poll.pop(0)()
            off = params.get("offset")
            rows = [u for u in self.updates if off is None or u["update_id"] >= off]
            if off is not None:
                self.updates = [u for u in self.updates if u["update_id"] >= off]
            if not rows and params.get("timeout"):
                self.clock.sleep(params["timeout"])
            return self.tg_ok(rows)
        if name == "sendMessage" and self.tg_down:     # TZ-72: Telegram refusing, as its Bot API answers a 502
            return 200, {}, b'{"ok": false, "error_code": 502, "description": "Bad Gateway"}', None, 1
        if name == "sendMessage":
            assert params["chat_id"] == self.chat
            self.sent.append((params["text"], params.get("disable_notification")))
            return self.tg_ok({"message_id": len(self.sent)})
        return 404, {}, b'{"ok": false, "error_code": 404}', None, 1

    def tg_ok(self, result):
        return 200, {}, json.dumps({"ok": True, "result": result}).encode("utf-8"), None, 1

    def push(self, text, chat=None, kind="private"):
        self.uid += 1
        self.updates.append({"update_id": self.uid, "message": {"text": text, "chat": {
            "id": self.chat if chat is None else chat, "type": kind}}})


def syn(ticker, now, yb, ya, end_in=7200, close_in=None, early=False, shard=0, status="active"):
    """A listing's market: its quote, its close, and for a game its expected end before its close."""
    m = {"ticker": ticker, "event_ticker": ticker.rsplit("-", 1)[0], "market_type": "binary", "status": status,
         "exchange_index": shard, "close_time": iso(now + (close_in if close_in is not None else end_in)),
         "yes_bid_dollars": yb, "yes_ask_dollars": ya}
    if early:
        m["expected_expiration_time"] = iso(now + end_in)
    return m


def remove_tree(root):
    for d, sub, files in os.walk(root, topdown=False):
        for f in files:
            os.remove(os.path.join(d, f))
        for s in sub:
            os.rmdir(os.path.join(d, s))
    os.rmdir(root)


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
        """A flow under its own mode's audit policy, as its host runs it - never under the selftest's, which writes
        wherever its temporary tree lies (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    here = os.path.dirname(os.path.abspath(__file__))
    K, T, R = frozen(here)
    # the frozen files: TZ-58's Ed25519 against RFC 8032's first vector, the loader, K2's constants
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    ok(K.ed_public(seed).hex() == "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a" and
       K.ed_sign(seed, b"").hex() == "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
       "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b", "RFC 8032 vector 1")
    ok(K.pre_sign("1796000000123", "GET", "/trade-api/v2/portfolio/fills?min_ts=1") ==
       b"1796000000123GET/trade-api/v2/portfolio/fills", "the pre-sign text drops the query")
    ok(load_frozen(os.path.join(here, FROZEN["tz56"][0]), FROZEN["tz56"][1], ["ALPHA_INV"], {}).ALPHA_INV == 400,
       "a frozen constant by name")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["k2"][0]), "0" * 64, ["WINDOW_S"], {})),
       "a frozen file at another hash refused")
    ok(fails(lambda: load_frozen(os.path.join(here, FROZEN["k2"][0]), FROZEN["k2"][1], ["ledger"], {})),
       "a frozen rule whose names its environment lacks refused")
    ok(len(K2_NAMES) == 71 and (R.WINDOW_S, R.LATE_S, R.CLOSE_GUARD_S, R.LOOKAHEAD_S, R.SHARD, R.ATTEST_MARGIN_S,
                                R.SETTLE_LAG_S, R.CENTICENT, R.TAKER) ==
       (86400, 21600, 60, 604800, 0, 3600, 3600, Fr(1, 10000), Fr(7, 100)) and
       R.ATTESTED == ("Sports", "Elections", "Entertainment"), "K2's rules and constants, 71 names")
    # KM1's terms
    ok((LO, HI, SPREAD_MAX, SIZE, LIMIT, SUB, FEE_TYPES, PRE_LO) ==
       (Fr(4, 5), Fr(19, 20), Fr(1, 20), Fr(1, 10), Fr(50), 1, ("quadratic",), Fr(7, 10)), "the terms")
    ok((M_E, M_N, D_E, D_N, CAP_E, CAP_N, CHECK_EVERY) ==
       (Fr(1, 2), Fr(101, 200), Fr(1, 100), Fr(1, 100), Fr(1), Fr(100, 99), 100), "the reading's constants, K2's")
    ok(MEM_FLOOR == 230208000 and DISK_FLOOR == 2247483648 and (SCAN_S, BOOK_S, LEDGER_S, READS) == (300, 5, 60, 30),
       "the floors and the cadences")
    # the book and KM1's bid
    now = 1796100000

    def bk(yes, no):
        return book_of({"yes_dollars": [[a, b] for a, b in yes], "no_dollars": [[a, b] for a, b in no]})
    b1 = bk([("0.8500", "40.00"), ("0.8600", "12.00")], [("0.1100", "30.00"), ("0.1200", "8.00")])
    ok(b1 == ({Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)}, {Fr(11, 100): Fr(30), Fr(12, 100): Fr(8)}), "the book read")
    ok(book_of({"yes_dollars": [["x", "1"]], "no_dollars": []}) is None and book_of({"yes_dollars": []}) is None and
       book_of(None) is None, "an unreadable book")
    ok(target(b1) == ("yes", Fr(86, 100)), "Yes at its best bid")
    ok(target(bk([("0.0700", "20.00")], [("0.9000", "5.00")])) == ("no", Fr(9, 10)), "No at its best bid")
    ok(target(bk([("0.8400", "9.00")], [("0.1000", "9.00")])) is None, "a spread above 0.05")
    ok(target(bk([("0.8500", "9.00")], [("0.1500", "9.00")])) is None and
       target(bk([("0.8600", "9.00")], [("0.1500", "9.00")])) is None, "a locked or crossed book")
    ok(target(bk([("0.8600", "0.05")], [("0.1200", "9.00")])) is None, "under SIZE of others' at the price")
    ok(target(bk([("0.8600", "9.00")], [])) is None, "a one-sided book")
    ok(target(bk([("0.9500", "9.00")], [("0.0400", "9.00")])) is None and
       target(bk([("0.8000", "9.00")], [("0.1800", "9.00")])) == ("yes", Fr(4, 5)), "0.95 is out, 0.80 is in")
    alone = bk([("0.8500", "40.00"), ("0.8600", "0.10")], [("0.1200", "8.00")])
    ok(target(alone, own=("yes", Fr(86, 100), SIZE)) == ("yes", Fr(85, 100)) and
       target(bk([("0.8600", "12.10")], [("0.1200", "8.00")]), own=("yes", Fr(86, 100), SIZE)) == ("yes",
                                                                                                Fr(86, 100)),
       "alone at our level we leave it; beside others we stay")
    ok(target(bk([("0.0700", "9.00")], [("0.8900", "5.00"), ("0.9000", "0.10")]), own=("no", Fr(9, 10), SIZE)) ==
       ("no", Fr(89, 100)), "our No bid taken out of the No side")
    body = order_body("T-1-A", "km1-x", "yes", Fr(86, 100), SIZE, 1796103600.7)
    ok(body == {"ticker": "T-1-A", "client_order_id": "km1-x", "side": "bid", "count": "0.10", "price": "0.8600",
                "time_in_force": "good_till_canceled", "expiration_time": 1796103600, "post_only": True,
                "cancel_order_on_pause": True, "self_trade_prevention_type": "taker_at_cross", "subaccount": 1},
       "a Yes bid: post-only, good till the window's end, cancelled on a pause, subaccount 1")
    ok(order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["side"] == "ask" and
       order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["price"] == "0.1000" and
       order_body("T-1-A", "km1-y", "no", Fr(9, 10), Fr(7, 100), 1796103600)["count"] == "0.07",
       "a No bid: an ask on Yes at 1 less its price")
    ok(fails(lambda: decimal_text(Fr(1, 3), 4)) and decimal_text(Fr(9, 10), 4) == "0.9000", "prices exactly")
    ok(cross_price("yes", b1) == Fr(88, 100) and cross_price("no", bk([("0.0700", "9")], [("0.9000", "5")])) ==
       Fr(93, 100) and cross_price("yes", bk([("0.8600", "9")], [])) is None, "the favourite's ask")
    ok(cap_of(Fr(86, 100), SIZE, 1) == SIZE * Fr(86, 100) + R.fee_model(Fr(86, 100), SIZE, 1) + Fr(1, 10000),
       "an order's most")
    g = syn("KXNFLGAME-26DEC07DALSEA-SEA", now, "0.8500", "0.8700", end_in=7200, close_in=200000, early=True)
    ok(window_end(g) == now + 7200 + 21600 and R.in_window(g, now) and R.key_of(g) == "KXNFLGAME|%s" % R.day_text(
        now + 7200), "a game's window and key, K2's")
    w = syn("KXHIGHNY-26DEC01-B40", now, "0.8500", "0.8700", end_in=5000)
    ok(window_end(w) == now + 5000 - 60, "a market's window ends its last minute before its close")
    ok(pre_ok(syn("A-B-C", now, "0.7000", "0.7200")) and pre_ok(syn("A-B-C", now, "0.0500", "0.0900")) and
       not pre_ok(syn("A-B-C", now, "0.0000", "0.8000")) and not pre_ok(syn("A-B-C", now, "0.5000", "0.5200")) and
       not pre_ok(syn("A-B-C", now, "0.9000", "1.0000")), "the listing's quote: two-sided, a side's bid at 0.70")
    ok([create_kind(201, {}), create_kind(400, {"error": {"code": "invalid_order", "details": "post only cross"}}),
        create_kind(400, {"error": {"code": "invalid_order_size"}}), create_kind(403, {"error": {"code": "x"}}),
        create_kind(409, {"error": {"code": "trading_is_paused"}}), create_kind(429, {}), create_kind(0, None),
        create_kind(503, {}), create_kind(400, {"code": "bad_request"})] ==
       ["placed", "crossed", "refused-market", "refused-series-day", "none", "none", "unknown", "unknown",
        "refused-market"], "what a create's answer makes of an order")
    ok(create_kind(409, {"error": {"code": "order_in_progress"}}) == "unknown" and
       create_kind(409, {"error": {"code": "x"}}) == "refused-market", "a create Kalshi holds already is looked up")
    ok(key_state([]) == ("free", None, None, Fr(0)) and
       key_state([{"status": "closed", "fill": "0", "ticker": "A"}]) == ("free", None, None, Fr(0)) and
       key_state([{"status": "live", "ticker": "A", "side": "yes"}])[0] == "occupied" and
       key_state([{"status": "closed", "fill": "3/100", "ticker": "A", "side": "yes"},
                  {"status": "crossed", "ticker": "B"}]) == ("owned", "A", "yes", Fr(3, 100)),
       "a key free, occupied or owned")
    o_open = {"status": "live", "price": "43/50", "mult": "1", "cap": str(cap_of(Fr(86, 100), SIZE, 1))}
    o_closed = dict(o_open, status="closed", fill="1/25")
    ok(reserve(o_open, Fr(0), Fr(0)) == cap_of(Fr(86, 100), SIZE, 1) and
       reserve(o_closed, Fr(0), Fr(0)) == cap_of(Fr(86, 100), Fr(1, 25), 1) and
       reserve(o_closed, Fr(1, 25) * Fr(86, 100), Fr(1, 25)) == 0 and
       reserve(dict(o_open, status="crossed"), Fr(0), Fr(0)) == 0, "what an order may yet take")
    sp = {"fee_type": "quadratic", "category": "Sports"}
    ok(R.series_allowed(sp, now, now + 7200) == (True, None) and R.series_allowed(sp, now, None)[0] is False and
       R.series_allowed(sp, now, now + 3000)[0] is False and
       R.series_allowed({"fee_type": "quadratic_with_maker_fees", "category": "Economics"}, now, None) ==
       (False, "fee type quadratic_with_maker_fees"), "KM0's series alone, the attestation gating Sports")
    ys = [Fr(12, 100) if i % 8 else Fr(-88, 100) for i in range(300)]
    le, ln_, verdict = R.check_reading(T, ys, 300)
    xs = [(y + 1) / 2 for y in ys]
    ok((le, ln_) == (T.bet_log(xs, M_E, D_E, CAP_E, True), T.bet_log(xs, M_N, D_N, CAP_N, False)) and
       verdict == T.reading(le, ln_) and R.check_reading(T, [Fr(-88, 100)] * 200, 200)[2] == "NO EARN",
       "K2's reading through K0's bet_log, and a losing run read NO EARN")
    # the Boss's messages (TZ-72), on literals GNU date computed: the digest's instants, and an instant in UTC and in
    # Batumi's clock, each with its date where it is not its own today
    ok([slot_of(t) for t in (1796100000, 1796104799, 1796104800, 1796126401, 1796169599)] ==
       [1796061600, 1796061600, 1796104800, 1796126400, 1796148000] and DIGEST_HOURS == (6, 12, 18),
       "the digest's instants: 06:00, 12:00 and 18:00 UTC, the last passed")
    ok(clock_text(1796104800, 1796104830) == "06:00 UTC (10:00 Батуми)" and
       clock_text(1797194138, 1797109200) == "13.12 20:35 UTC (14.12 00:35 Батуми)" and
       clock_text(1797194138, 1797184800) == "20:35 UTC (14.12 00:35 Батуми)" and
       clock_text(1796592606, 1796623230) == "06.12 21:30 UTC (01:30 Батуми)" and num(5) and num(5.5) and
       not num(True) and not num(None) and not num("5"), "an instant as the Boss reads it, UTC and Batumi's")
    ok(quiet(1797107738) == 1797094800 and quiet(1797183338) == 1797183338 and quiet(1796616000) == 1796616000 and
       quiet(1796615999) == 1796576400 and quiet(1796670000) == 1796662800 and quiet(1796669999) == 1796669999 and
       NIGHT_H == (23, 8) and EVENING_H == 21, "a reminder kept out of Batumi's night: at 21:00 in Batumi before it")
    ok([asleep(t) for t in (1796615999, 1796616000, 1796669999, 1796670000)] == [True, False, False, True],
       "his night: 23:00 to 08:00 in Batumi")
    ok([dead({"status": s_, "fill": f_, "wend": 1000}, 1000 + d_) for s_, f_, d_ in (
        ("closed", "0", 3600), ("closed", "0", 3601), ("refused", None, 3601), ("closed", "1/10", 10 ** 6),
        ("lost", None, 86400), ("lost", None, 86401), ("gone", None, 10 ** 6))] ==
       [False, True, True, False, False, True, False], "an order's memory: empty an hour, lost a day, filled or open kept")
    # the audit hook's policy
    tp = Paths(etc="/tmp/km1-selftest-etc", var="/tmp/km1-selftest-var")
    modes = ("serve", "host", "find-chat", "ready", "prove", "reprove", "clear-stop", "status", "unit", "selftest")
    ok(policy("serve", "socket.__new__", (None, socket.AF_INET6), tp) is not None and
       policy("serve", "socket.__new__", (None, socket.AF_INET), tp) is None, "IPv4 alone")
    ok(policy("serve", "socket.getaddrinfo", ("evil.example", 443, socket.AF_INET), tp) is not None and
       policy("prove", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is None and
       policy("find-chat", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), tp) is not None and
       policy("status", "socket.getaddrinfo", (TG_HOST, 443, socket.AF_INET), tp) is not None, "the hosts by mode")
    ok(policy("serve", "open", (tp.var + "/state.json", "w", None), tp) is None and
       policy("serve", "open", ("/etc/passwd", "w", None), tp) is not None and
       policy("status", "open", (tp.var + "/state.json", "w", None), tp) is not None and
       policy("find-chat", "open", (tp.chat, "xb", None), tp) is None, "the writes by mode")
    ok(policy("status", "open", (tp.key, "r", None), tp) is not None and
       policy("clear-stop", "open", (tp.key, "r", None), tp) is not None and
       all(policy(m, "open", (tp.key, "r", None), tp) is None for m in SIGNING), "the key opened in signing modes")
    ok(all(policy(m, "open", (f, "r", None), tp) is not None for m in modes for f in K2_ETC + (
        "/var/lib/k2-bot/state.json", "/root/k2-bot-svc/k2-bot.py", "/var/lib/l1-bot/x")) and
       all(policy(m, "os.listdir", ("/var/lib/k2-bot",), tp) is not None for m in modes),
       "K2's record, code, key and bot, and other units' trees, refused in every mode")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR), tp) is None for m in modes) and
       policy("serve", "open", ("/dev/sda", None, os.O_RDWR), tp) is not None, "the null device in every mode")
    ok(policy("serve", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is not None and
       policy("unit", "subprocess.Popen", ("systemctl", ["systemctl"]), tp) is None, "processes by mode")
    # the flows, on a temporary tree and the stand-in, each under its own mode's policy; TZ-58's pause between two
    # requests, real seconds its own self-test keeps, left out of them
    K.Kalshi._pace = lambda self, path: None
    root = "/tmp/km1-selftest-%d" % os.getpid()
    paths = Paths(etc=root + "/etc", var=root + "/var", svc=here, attest=root + "/attest/attest.json")
    HOOK_PATHS[0] = paths

    def orders():
        return replay((R.read_text(paths.orders, "") or "").split("\n"))

    def live():
        return [o for o in orders().values() if o.get("status") == "live" and o.get("kind") == "bid"]

    def serve(n):
        with under("serve"):
            return mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=n)

    def stop_reason():
        return (R.stop_record(paths) or {}).get("reason")

    def clear(push="x"):
        fk.push(push)
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)

    try:
        os.makedirs(paths.etc, mode=0o700)
        os.makedirs(paths.var, mode=0o700)
        kseed = hashlib.sha256(b"btc-5m-twap TZ-64 selftest").digest()
        R.write_private(paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + kseed).encode())
        R.write_private(paths.pub, K.public_pem(K.ed_public(kseed)).encode())
        kid = "cad5ba43-0000-4000-8000-000000000001"
        R.write_private(paths.keyid, (kid + "\n").encode())
        R.write_private(paths.token, b"987654321:" + b"B" * 35 + b"\n")
        clk = Clock(now)
        fk = KFake(clk, K, K.ed_public(kseed), kid)
        with under("find-chat"):
            ok(mode_find_chat(paths, fk.telegram, wait_s=60, sleep=clk.sleep, clock=clk) == 4, "no /start: exit 4")
            fk.push("/start")
            ok(mode_find_chat(paths, fk.telegram, sleep=clk.sleep, clock=clk) == 0 and R.read_chat(paths) == fk.chat,
               "the chat pinned")
        # the world: eight series of one market each, a series of two markets, one with makers' fees, one of Sports
        cat = {1: "Climate and Weather", 2: "Economics", 3: "Financials", 4: "Economics", 5: "Climate and Weather",
               6: "Economics", 7: "Financials", 8: "Economics", 9: "Economics", 10: "Sports"}
        fk.series = {"S%d" % i: {"ticker": "S%d" % i, "category": cat[i], "fee_multiplier": 1,
                                 "fee_type": "quadratic_with_maker_fees" if i == 9 else "quadratic"}
                     for i in range(1, 11)}

        def add(ticker, yb, ya, end_in, yes, no):
            fk.markets.append(syn(ticker, clk(), yb, ya, end_in=end_in))
            fk.books[ticker] = {"yes": {Fr(a): Fr(b) for a, b in yes}, "no": {Fr(a): Fr(b) for a, b in no}}

        for i in range(1, 11):
            if i != 2:
                add("S%d-E%d-M" % (i, i), "0.8600", "0.8800", 3600 * (i + 10), [("0.85", "40"), ("0.86", "12")],
                    [("0.10", "30"), ("0.12", "8")])
        pair = sorted(("S2-E2-A", "S2-E2-B"), key=rank)
        add(pair[0], "0.8600", "0.8800", 7200, [("0.86", "12")], [("0.06", "8")])      # its spread 0.08: no bid
        add(pair[1], "0.0700", "0.1000", 7200, [("0.07", "20")], [("0.90", "5")])      # No at 0.90
        add("S1-E11-N", "0.4000", "0.4200", 3600, [("0.40", "9")], [("0.58", "9")])    # out of the band
        with under("ready"):
            fk.cash = Fr(550, 100)
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 4, "G-READY FAIL under 50 USD")
            fk.cash = Fr(50)
            ok(mode_ready(paths, fk.kalshi, fk.telegram) == 0, "G-READY PASS, the attestation unread by this key")
        # the prove: three bids, each read resting after two reads; the cross refused; one cancelled by its id; a
        # taker fills 0.04 of another while the unit's own loop runs; the Boss's «Стоп»; every record final
        fk.on_poll = [lambda: fk.hit([o for o in fk.orders if o["status"] == "resting"][-1]["ticker"], Fr(4, 100))] + \
            [lambda: None] * 20 + [lambda: fk.push("Стоп")]
        with under("prove"):
            rc = mode_prove(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, drill_wait=600)
        rec = R.load_json(paths.var + "/prove-1.json") or {}
        ok(rc == 0 and rec.get("pass") is True and len(rec["bids"]) == PROVE_ORDERS and rec["rest_reads"] >= 2,
           "G-PROVE PASS: %s" % {g: rec.get(g) for g in ("G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP",
                                                           "G-LEDGER", "G-FILL", "G-FEE")})
        ok(rec["cross"] == ["crossed"] and rec["cancel"]["reduced"] == "1/10" and rec["cancel"]["gone_reads"] >= 2 and
           rec["G-FILL"] is True and rec["G-FEE"] is True and rec["fills"][0]["count"] == "1/25" and
           rec["fills"][0]["fee"] == "0", "the cross refused, the cancel read gone, the fill confirmed, no fee")
        ok(stop_reason() == "drill" and not [o for o in fk.orders if o["status"] == "resting"] and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log, "the drill: every bid of subaccount 1 "
           "cancelled by a cancel naming it")
        ok(not [o for o in orders().values() if o.get("ticker") == pair[0] or o.get("series") in ("S9", "S10")],
           "no bid where the book is wide, the series takes makers' fees, or the attestation is unread")
        ok(any(o.get("ticker") == pair[1] and o.get("side") == "no" and o.get("price") == "9/10"
               for o in orders().values()) or len([o for o in orders().values() if o.get("kind") == "bid"]) == 3,
           "the key's first candidate by rank whose book gives a bid")
        with under("serve"):
            n_log = len(fk.log)
            ok(mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep) == 3 and len(fk.log) == n_log,
               "G-HOLD: exit 3, no request")
        clear("Стоп")
        ok(stop_reason() is None, "the stop cleared")
        # serve: one bid a key at the best bid of others' orders; the key owned by the prove's fill topped up on its
        # own market; a refusal for good; a 429 and a crossed bid leave their keys free
        held = [o for o in orders().values() if o.get("status") == "closed" and o.get("fill") == "1/25"][0]
        fk.refuse["S6-E6-M"] = (400, "invalid_order_size", "")
        fk.refuse["S7-E7-M"] = (429, "too_many_requests", "")
        fk.refuse["S8-E8-M"] = (400, "invalid_order", "post only cross")
        ok(serve(3) == 0, "serve runs")
        lv = live()
        keys = collections.Counter(o["key"] for o in lv)
        ok(len(lv) >= 5 and max(keys.values()) == 1, "one live bid a key: %d" % len(lv))
        top = [o for o in lv if o["key"] == held["key"]]
        ok(len(top) == 1 and top[0]["ticker"] == held["ticker"] and top[0]["count"] == "3/50",
           "the owned key topped up on its own market: %s" % (top[0]["count"] if top else None))
        st_ = {o["ticker"]: o["status"] for o in orders().values() if o.get("ticker") in fk.refuse}
        ok(st_ == {"S6-E6-M": "refused", "S7-E7-M": "none", "S8-E8-M": "crossed"}, "refused, 429, crossed: %s" % st_)
        for t in ("S7-E7-M", "S8-E8-M"):
            del fk.refuse[t]
        clk.sleep(SCAN_S)
        ok(serve(2) == 0 and {o["ticker"] for o in live()} >= {"S7-E7-M", "S8-E8-M"} and
           len([o for o in orders().values() if o.get("ticker") == "S6-E6-M"]) == 1,
           "the 429 and the crossed bid placed at the next pass; the market refused for good never again")
        # the book moves: up - cancelled and placed again there; others leave our level - down to theirs; out of
        # the band - cancelled
        fk.books["S1-E1-M"]["yes"][Fr(87, 100)] = Fr(10)
        fk.books["S3-E3-M"]["yes"].pop(Fr(86, 100))
        fk.books["S4-E4-M"]["yes"] = {Fr(96, 100): Fr(10)}
        fk.books["S4-E4-M"]["no"] = {Fr(3, 100): Fr(10)}
        ok(serve(2) == 0, "serve runs")
        lv = {o["ticker"]: o for o in live()}
        ok(lv["S1-E1-M"]["price"] == "87/100" and lv["S1-E1-M"]["count"] == "1/10" and
           lv["S3-E3-M"]["price"] == "17/20" and "S4-E4-M" not in lv,
           "up to the new best bid, down where we stood alone, cancelled out of the band")
        ok(any(o.get("ticker") == "S1-E1-M" and o.get("status") == "closed" and o.get("why") == "price"
               for o in orders().values()), "the old bid closed by its cancel")
        # a partial fill, then the book moves: the rest placed again; a whole fill: the key done
        fk.hit("S8-E8-M", Fr(3, 100))
        clk.sleep(LEDGER_S)
        ok(serve(3) == 0, "serve runs")
        fk.books["S8-E8-M"]["yes"][Fr(87, 100)] = Fr(10)
        fk.hit("S7-E7-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(4) == 0, "serve runs")
        lv = {o["ticker"]: o for o in live()}
        ok(lv["S8-E8-M"]["count"] == "7/100" and lv["S8-E8-M"]["price"] == "87/100",
           "the rest of a partial fill placed again at the new best bid")
        ok(key_state([o for o in orders().values() if o.get("ticker") == "S7-E7-M"])[0] == "owned" and
           "S7-E7-M" not in lv, "a whole fill: the key owned and done")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and "S7-E7-M" not in {o["ticker"] for o in live()}, "a done key bid no more")
        # settlements, one credited two reads before it is listed: «Статус», a silent digest, no strike
        fk.settle("S7-E7-M", "yes")
        fk.settle(held["ticker"], "no")
        fk.push("Статус")
        clk.sleep(3700)
        ok(serve(40) == 0 and stop_reason() is None, "settlements listed late leave the unit running")
        reply = [t for t, _s in fk.sent if t.startswith("KM1 · Kalshi · ")]
        ok(reply and "Рассчитано: " in reply[-1] and "Открытых позиций: " in reply[-1] and
           "Открытых позиций: 0," not in reply[-1] and "Купленное, ещё не рассчитано" not in reply[-1] and
           re.search(r"^Баланс на Kalshi: [0-9]+,[0-9]{2} \$ · с купленным [0-9]+,[0-9]{2} \$ \(на старте 50,00 \$\)$",
                     reply[-1], re.M) and [s for t, s in fk.sent if t.startswith("KM1 · сводка на ")] == [True],
           "«Статус» with positions open: their count and sum and the cash, never their list; one results digest at "
           "06:00 UTC, without sound (TZ-72)")
        led = R.ledger({f["fill_id"]: dict(R.fill_row(f), taker=False) for f in fk.fills},
                       {s["ticker"]: R.settle_row(s) for s in fk.settles})
        ok(led["back"] == Fr(1, 10) and abs(fk.cash - (Fr(50) - led["out"] + led["back"])) < Fr(1, 10 ** 6),
           "the stand-in's cash is the start's less every fill plus every settlement")
        # map item 226: a settlement listed six reads late while a fill is listed between - a lag, no stop; K2's rule,
        # a strike on every read apart, stops at the third
        fk.slag = 6
        fk.hit("S1-E1-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        fk.settle("S1-E1-M", "yes")
        fk.lag = 3
        fk.hit("S3-E3-M", Fr(1, 100))
        clk.sleep(1)
        ok(serve(80) == 0 and stop_reason() is None, "a settlement six reads late, a fill listed between: no stop")
        fk.slag, fk.lag = 2, 1

        def hold():
            return (R.load_json(paths.state) or {}).get("hold")

        def resting_now():
            return [o for o in fk.orders if o["status"] == "resting"]

        # map item 238 (2), K2's three reads (TZ-71): three settlements, each credited at a read of the cash and listed
        # four reads of the settlements later - the cash in motion while nothing new is listed is a lag, no strike that
        # holds; KM1's first rule, a strike at every read with nothing new listed, holds at the third
        for i in (40, 41):                               # two markets more, each a key of its own
            fk.series["S%d" % i] = dict(fk.series["S1"], ticker="S%d" % i)
            add("S%d-E%d-M" % (i, i), "0.8600", "0.8800", 86000, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and {"S40-E40-M", "S41-E41-M"} <= {o["ticker"] for o in live()}, "serve runs")
        settled = {s_["ticker"] for s_ in fk.settles}    # a market settles once
        fk.hit("S40-E40-M", Fr(1, 10))
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        three = [t for t in sorted(fk.positions) if fk.positions[t] and t not in settled][:3]
        n_settled = len(fk.settles)

        def holds():
            return sum(open(paths.var + "/journal/" + f_, encoding="utf-8").read().count('"k":"hold"')
                       for f_ in os.listdir(paths.var + "/journal"))

        holds0 = holds()
        fk.slag = 4
        fk.on_balance = [lambda t=t: fk.settle(t, "yes" if fk.positions[t] > 0 else "no") for t in three]
        clk.sleep(LEDGER_S)
        rc3 = serve(120) if len(three) == 3 else None
        ok(len(three) == 3 and rc3 == 0 and stop_reason() is None and holds() == holds0 and not fk.on_balance and
           len(fk.settles) == n_settled + 3, "K2's three reads: the cash credited at each, nothing listed - no hold, "
                                             "no stop: %s" % ((three, rc3, stop_reason(), holds() - holds0,
                                                               len(fk.on_balance), len(fk.settles) - n_settled),))
        fk.slag = 2
        fk.hit("S41-E41-M", Fr(1, 10))                   # a position left open, for the stop to name
        clk.sleep(LEDGER_S)
        ok(serve(14) == 0 and stop_reason() is None, "serve runs")
        # the cash moved by hand and left: three reads apart with nothing moved - a hold, every bid of subaccount 1
        # cancelled and none placed; the cash put back - the hold lifted, bids placed again (TZ-71); moved again and
        # left past HOLD_MAX_S - the hold stands, told once more, and stops nothing (TZ-77)
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting_now(), "serve runs: %d bids resting" % len(resting_now()))
        fk.cash += 5
        ok(serve(80) == 0 and stop_reason() is None and hold() is not None and not resting_now() and
           any(t.startswith("KM1 · пауза: ") for t, _s in fk.sent), "a hold: every bid of subaccount 1 cancelled")
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is not None and not resting_now() and
           not [o for o in orders().values() if o.get("status") == "live"], "none placed while the hold stands")
        fk.cash -= 5
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is None and resting_now() and
           any(t.startswith("KM1 · пауза снята") for t, _s in fk.sent), "the cash put back: the hold lifted, bids "
                                                                         "placed again")
        fk.cash += 5
        ok(serve(800) == 0 and stop_reason() is None and hold()["reason"] == "UNRECONCILED" and
           len([t for t, _s in fk.sent if t.startswith("KM1 · пауза длится уже ")]) == 1 and not resting_now(),
           "a hold past HOLD_MAX_S stands, told once more, and stops nothing")
        fk.cash -= 5
        clk.sleep(SCAN_S)
        ok(serve(40) == 0 and hold() is None, "the cash put back: the hold lifted")
        # a resting order of subaccount 1 not the unit's - FOREIGN; a fill of the unit's that took - TAKER
        fk.orders.append({"order_id": "f0f0f0f0-0000-4000-8000-000000000999", "client_order_id": "other",
                          "ticker": "S5-E5-M", "side": "bid", "status": "resting", "_y": Fr(1, 100), "_fill": Fr(0),
                          "_rem": Fr(1), "_exp": int(clk()) + 9999, "_q": Fr(0), "_hist": [(0, "resting")]})
        ok(serve(20) == 3 and stop_reason() == "FOREIGN", "FOREIGN stops it")
        fk.orders.pop()
        clear()
        clk.sleep(SCAN_S)
        ok(serve(3) == 0, "serve runs")
        fk.hit([o["ticker"] for o in live()][0], Fr(1, 100), taker=True)
        clk.sleep(LEDGER_S)
        ok(serve(20) == 3 and stop_reason() == "TAKER", "a fill that took liquidity stops it")
        fk.fills.pop()
        clear()
        # orders sent before a restart with no answer: one the venue took - found by its client id; one it never
        # took - lost, its key held
        for i, coid in ((21, "km1-restart-a"), (22, "km1-restart-b")):
            t = "S%d-E%d-M" % (i, i)
            fk.series["S%d" % i] = dict(fk.series["S1"], ticker="S%d" % i)
            add(t, "0.8600", "0.8800", 7200, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
            with under("serve"):
                R.append_order(paths, {"coid": coid, "key": R.key_of(fk.markets[-1]), "ticker": t,
                                       "event": t.rsplit("-", 1)[0], "side": "yes", "price": "43/50", "count": "1/10",
                                       "cap": str(cap_of(Fr(86, 100), SIZE, 1)), "mult": "1", "t": clk(),
                                       "wend": window_end(fk.markets[-1]), "series": "S%d" % i,
                                       "category": "Climate and Weather", "kind": "bid", "status": "sent"})
        fk.order(order_body("S21-E21-M", "km1-restart-a", "yes", Fr(86, 100), SIZE, window_end(fk.markets[-2])))
        clk.sleep(SCAN_S)
        ok(serve(2) == 0, "serve runs")
        after = orders()
        ok(after["km1-restart-a"]["status"] == "live" and after["km1-restart-b"]["status"] == "lost" and
           not [o for o in after.values() if o.get("ticker") == "S22-E22-M" and o["coid"] != "km1-restart-b"],
           "orders sent before a restart: %s, %s" % (after["km1-restart-a"]["status"],
                                                     after["km1-restart-b"]["status"]))
        # the attestation read by this key: Sports bid while it holds, cancelled an hour before it ends
        fk.keys = "listed"
        clk.sleep(ATTEST_S)
        ok(serve(80) == 0 and any(o["ticker"] == "S10-E10-M" for o in live()), "Sports bid while the attestation "
                                                                                 "holds")
        fk.attest = int(clk()) + ATTEST_S // 2
        clk.sleep(ATTEST_S)
        ok(serve(4) == 0 and not any(o["ticker"] == "S10-E10-M" for o in live()) and
           any("подтверждение местоположения" in t for t, _s in fk.sent), "its bid cancelled an hour before the end")
        # the attestation's reader (TZ-71): this key refused GET /api_keys, the reader's record fresh - the account's
        # end, Sports bid while it holds; the record stale - Sports cancelled and skipped
        fk.series["S30"] = dict(fk.series["S10"], ticker="S30")
        add("S30-E30-M", "0.8600", "0.8800", 86000, [("0.85", "40"), ("0.86", "12")], [("0.12", "8")])
        fk.keys, fk.attest = "refused", int(clk()) + 7 * 86400
        os.makedirs(os.path.dirname(paths.attest), mode=0o700)
        R.write_atomic(paths.attest, json.dumps({"t": clk(), "http": 200, "exp": fk.attest}).encode())
        clk.sleep(ATTEST_S)
        ok(serve(80) == 0 and any(o["ticker"] == "S30-E30-M" for o in live()) and
           (R.load_json(paths.state) or {}).get("attest_src") == "reader", "Sports bid by the reader's record")
        clk.sleep(ATTEST_FRESH_S)
        ok(serve(4) == 0 and not any(o["ticker"] == "S30-E30-M" for o in live()) and
           (R.load_json(paths.state) or {}).get("attest_src") == "reader stale",
           "the reader's record stale: Sports cancelled and skipped")
        ok(attest_of({"t": clk(), "http": 200, "exp": None}, clk()) == (None, "never attested") and
           attest_of({"t": clk(), "http": 403}, clk()) == (None, "reader refused 403") and
           attest_of(None, clk()) == (None, "reader unread") and
           attest_of({"t": clk() + 60, "http": 200, "exp": 5}, clk()) == (None, "reader stale") and
           attest_of({"t": clk(), "http": 200, "exp": True}, clk()) == (None, "reader unread") and
           attest_of({"t": clk(), "http": 200, "exp": 1796000000}, clk()) == (1796000000, "reader"),
           "the reader's record read")
        # «Стоп»: every bid of subaccount 1 cancelled by a cancel naming it, the report
        fk.push("Стоп")
        ok(serve(4) == 3 and stop_reason() == "Стоп" and not [o for o in fk.orders if o["status"] == "resting"] and
           any("KM1 остановлен" in t for t, _s in fk.sent), "«Стоп» stops it")
        said = [t for t, _s in fk.sent if "KM1 остановлен" in t][-1]
        shown = re.findall(r"^(\S+) · (?:да|нет) · \S+ контр\. по \S+ \$$", said, re.M)
        ok("Купленное, ещё не рассчитано (" in said and shown and set(shown) <= {f["ticker"] for f in fk.fills} and
           "S7-E7-M" not in shown, "the stop names what it holds, not yet settled: %s" % shown)
        with under("status"):
            ok(mode_status(paths) == 0, "status")
        clear()
        # a window's end: the bid's expiry is the venue's; gone, then closed with its record
        exp = {o["client_order_id"]: o["_exp"] for o in fk.orders}
        ok(all(exp[c] == int(o["wend"]) for c, o in orders().items() if c in exp),
           "every bid's expiry the end of its market's window")
        # systemd's stop, SIGTERM, read at a safe point: every bid of subaccount 1 cancelled and read gone, exit 0 and
        # no stop record; an unexpected error cancels them before it is raised, for systemd to start the unit again
        clk.sleep(SCAN_S)

        def resting():
            return [o for o in fk.orders if o["status"] == "resting"]

        ok(serve(3) == 0 and resting(), "serve runs: %d bids resting" % len(resting()))
        n_log = len(fk.log)
        TERM[0] = True
        try:
            rc = serve(3)
        except Exception as exc:         # a defect put back raises here: the check below names it
            rc = "raised %s" % type(exc).__name__
        finally:
            TERM[0] = False
        ok(rc == 0 and stop_reason() is None and not resting() and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log[n_log:] and
           any("KM1 выключен на хосте: его заявки сняты" in t for t, _s in fk.sent),
           "SIGTERM: every bid of subaccount 1 cancelled and read gone, exit 0, no stop record")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting(), "started again: its records read, its bids placed again: %d" %
           len(resting()))
        n_log = len(fk.log)
        fk.boom = ("GET", "/markets/orderbooks")
        clk.sleep(BOOK_S)
        ok(fails(lambda: serve(3), ValueError) and not resting() and stop_reason() is None and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk.log[n_log:],
           "an unexpected error: every bid of subaccount 1 cancelled, the error raised, no stop record")
        clk.sleep(SCAN_S)
        ok(serve(3) == 0 and resting(), "started again after the error")
        # a losing run: every bid filled and lost - the unit stops on its loss or on NO EARN; the ceiling held
        for i in range(1, 600):
            s = "L%d" % i
            fk.series[s] = {"ticker": s, "category": "Economics", "fee_type": "quadratic", "fee_multiplier": 1}
            add("L%d-E%d-M" % (i, i), "0.8900", "0.9100", 7200, [("0.89", "10")], [("0.09", "10")])
        fk.keys, stopped = "refused", None
        for _r in range(40):
            clk.sleep(SCAN_S)
            rc = serve(3)
            for t in sorted({o["ticker"] for o in fk.orders if o["status"] == "resting"}):
                fk.hit(t, Fr(1, 10))
            clk.sleep(LEDGER_S)
            rc = serve(14) if rc == 0 else rc
            for t in list(fk.positions):
                fk.settle(t, "no")
            if rc == 3:
                stopped = stop_reason()
                break
        ok(stopped in ("NO EARN", "LOSS"), "a losing run stops: %s" % stopped)
        with under("serve"):
            K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
            u = Unit(paths, k_, tg_, T_, clock=clk, sleep=clk.sleep)
            u.load_venue()
            ok(u.at_risk() <= u.ceil() == LIMIT, "the ceiling held, every order that might fill counted: %s" %
               u.at_risk())
            clk.sleep(3 * 86400)
            n_units = len(R.units_of(u.positions_held(), clk()))
            u.st["reading"] = {"n": 0, "verdict": "UNDECIDABLE"}
            try:
                u.check()
                reason = None
            except Stop as st_:
                reason = st_.reason
        ok(n_units >= 100 and reason == "NO EARN" and u.st["reading"]["n"] == CHECK_EVERY,
           "the units of a losing run read NO EARN at the first check: %d units, %s" % (n_units, reason))
        pruned = [json.loads(ln) for f_ in sorted(os.listdir(paths.var + "/journal"))
                  for ln in open(paths.var + "/journal/" + f_, encoding="utf-8").read().splitlines()
                  if '"k":"prune"' in ln]
        ok(pruned and sum(x["n"] for x in pruned) > 0, "the running unit's ledger prunes: %d orders in %d passes" % (
            sum(x["n"] for x in pruned), len(pruned)))
        hours = sum(open(paths.var + "/journal/" + f_, encoding="utf-8").read().count('"k":"hour"')
                    for f_ in os.listdir(paths.var + "/journal"))
        ok(hours > 0 and not [t for t, _s in fk.sent if "поставлено заявок" in t or "итог дня" in t],
           "no hourly digest and no day's summary: the hour's counts in the journal alone, %d hours (TZ-72)" % hours)
        ok(fk.log and not fk.unnamed, "every request of the account's but its subaccounts' balances named subaccount "
           "1 (map section 7 item 224): %d of %d named none" % (len(fk.unnamed), len(fk.log)))
        # a prove whose drill sees no «Стоп» within its wait: G-STOP FAIL, every bid of subaccount 1 cancelled and read
        # gone, a stop record - no bid of a failed prove left resting
        p2 = Paths(etc=root + "/etc", var=root + "/var2", svc=here, attest=root + "/attest/attest.json")
        fk2 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 4):
            fk2.series["T%d" % i] = {"ticker": "T%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk2.markets.append(syn("T%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=7200))
            fk2.books["T%d-E%d-M" % (i, i)] = {"yes": {Fr(86, 100): Fr(12)}, "no": {Fr(12, 100): Fr(8)}}
        HOOK_PATHS[0] = p2
        try:
            with under("prove"):
                rc = mode_prove(p2, fk2.kalshi, fk2.telegram, clock=clk, sleep=clk.sleep, drill_wait=60)
        finally:
            HOOK_PATHS[0] = paths
        ok(rc == 4 and (R.stop_record(p2) or {}).get("reason") == "prove" and len(fk2.orders) == PROVE_ORDERS and
           not [o for o in fk2.orders if o["status"] == "resting"] and
           ("DELETE", "/portfolio/events/orders", "subaccount=1") in fk2.log,
           "a prove with no «Стоп» in its wait: G-PROVE FAIL, every bid cancelled and read gone, a stop record")
        # the reprove (TZ-71), in a world of its own: KM1 proved and serving, a fill and a settlement in its records;
        # its prove set aside as an earlier code's; a stop record standing - Q5 FAIL, no order; then G-REPROVE PASS
        # over its own state - the order path, the unit's own stop, the ledger - its state and reading carried on
        p5 = Paths(etc=root + "/etc", var=root + "/var5", svc=here, attest=root + "/attest/attest.json")
        fk5 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 9):
            fk5.series["R%d" % i] = {"ticker": "R%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk5.markets.append(syn("R%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=7200 + 600 * i))
            fk5.books["R%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}
        fk5.on_poll = [lambda: None] * 3 + [lambda: fk5.push("Стоп")]
        fk5.push("/start")
        HOOK_PATHS[0] = p5
        try:
            os.makedirs(p5.var, mode=0o700)
            with under("prove"):
                rc5 = mode_prove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, drill_wait=600)
            with under("clear-stop"):
                clear_stop(p5, fk5.telegram)
            with under("serve"):
                ok(rc5 == 0 and mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=3) == 0,
                   "the reprove's world: proved and serving")
            t5 = [o["ticker"] for o in fk5.orders if o["status"] == "resting"][0]
            fk5.hit(t5, Fr(1, 10))
            clk.sleep(LEDGER_S)
            with under("serve"):
                mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=14)
            fk5.settle(t5, "yes")
            clk.sleep(LEDGER_S)
            with under("serve"):
                mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=40)
            TERM[0] = True                               # systemd's stop before the code is replaced
            try:
                with under("serve"):
                    rc_t = mode_serve(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
            finally:
                TERM[0] = False
            ok(rc_t == 0 and not [o for o in fk5.orders if o["status"] == "resting"],
               "systemd's stop before the reprove: every bid of subaccount 1 cancelled")
            pv = R.load_json(p5.var + "/prove-1.json")
            pv["code_sha256"] = "0" * 64
            R.write_atomic(p5.var + "/prove-1.json", (json.dumps(pv, sort_keys=True, indent=1) + "\n").encode())
            st0 = R.load_json(p5.state) or {}
            R.write_stop(p5, {"reason": "selftest", "t": clk()})
            n_orders = len(fk5.orders)
            with under("reprove"):
                ok(mode_reprove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep) == 4 and
                   len(fk5.orders) == n_orders, "G-REPROVE FAIL with a stop record standing: Q5, no order")
            fk5.push("x")
            with under("clear-stop"):
                clear_stop(p5, fk5.telegram)
            clk.sleep(SCAN_S)
            with under("reprove"):
                rc = mode_reprove(p5, fk5.kalshi, fk5.telegram, clock=clk, sleep=clk.sleep)
            rp = R.load_json(R.prove_paths(p5)[-1]) or {}
            st1 = R.load_json(p5.state) or {}
        finally:
            HOOK_PATHS[0] = paths
        ok(rc == 0 and rp.get("pass") is True and rp.get("kind") == "reprove" and rp.get("prior") == ["0" * 64] and
           (R.stop_record(p5) or {}).get("reason") == "reprove" and
           not [o for o in fk5.orders if o["status"] == "resting"] and R.proved(p5, code_sha()) is not None and
           len(fk5.orders) > n_orders and rp.get("ledger", {}).get("fills") == 1 and
           rp.get("ledger", {}).get("settlements") == 1, "G-REPROVE PASS: %s" % {g: rp.get(g) for g in (
               "G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER", "ledger", "diff")})
        ok(all(st1.get(x) == st0.get(x) for x in ("start_ts", "b0", "ceil")) and
           st1.get("reading") == st0.get("reading"), "the state and its reading carried on")
        # the scan's memory (TZ-71; map section 7 item 238 (3)): a pass over SCAN_TEST_PAGES pages of PAGE_MARKETS
        # markets, a page about PAGE_BYTES of JSON as the listing of 2026-11-30 measured, every market in its window,
        # two-sided and its own key - the population's upper bound - traced: what its candidates hold at the pass's end,
        # a candidate's share of it, and what the pass held beside them at its peak; that share times SCAN_PAGES pages'
        # markets, with the same beside it, under SCAN_PEAK_BOUND. A candidate is cand_of's four fields; a market's
        # document kept for the pass would be some three kilobytes a candidate more
        p3 = Paths(etc=root + "/etc", var=root + "/var3", svc=here, attest=root + "/attest/attest.json")
        os.makedirs(p3.var, mode=0o700)
        pad = PAGE_BYTES // PAGE_MARKETS - len(json.dumps(syn("SC000000-E000-M", clk(), "0.8600", "0.8800")))

        def page(i):
            return [dict(syn("SC%06d-E%03d-M" % (i * PAGE_MARKETS + j, i), clk(), "0.8600", "0.8800", end_in=7200),
                         rules_primary="r" * (pad - 20)) for j in range(PAGE_MARKETS)]

        fk3, got = KFake(clk, K, K.ed_public(kseed), kid), {}
        fk3.listing = (SCAN_TEST_PAGES, page)
        HOOK_PATHS[0] = p3
        try:
            with under("serve"):
                K_, T_, k3, tg3 = open_venue(p3, fk3.kalshi, fk3.telegram)
                R.write_private(p3.state, (json.dumps(new_state(Fr(50), clk)) + "\n").encode())
                u3 = Unit(p3, k3, tg3, T_, clock=clk, sleep=clk.sleep)
                u3.between = lambda: None
                u3.place_pass = lambda cands, n: got.update(keys=len(cands), cands=sum(
                    len(v) for v in cands.values()), shape=next(iter(cands.values()))[0],
                    held=tracemalloc.get_traced_memory()[0])
                tracemalloc.start()
                try:
                    u3.scan_pass()
                    got["peak"] = tracemalloc.get_traced_memory()[1]
                finally:
                    tracemalloc.stop()
        finally:
            HOOK_PATHS[0] = paths
        share = got["held"] / got["cands"]
        whole = share * SCAN_PAGES * PAGE_MARKETS + (got["peak"] - got["held"])
        size = len(json.dumps({"markets": page(0), "cursor": "1"}))
        out("SCAN MEMORY %d pages of %d markets, %d bytes a page: %d candidates held %d bytes, %.1f a candidate, the "
            "pass's peak %d; at %d pages %d bytes, its bound %d" % (SCAN_TEST_PAGES, PAGE_MARKETS, size, got["cands"],
                                                                  got["held"], share, got["peak"], SCAN_PAGES, whole,
                                                                  SCAN_PEAK_BOUND))
        ok(got.get("cands") == got.get("keys") == SCAN_TEST_PAGES * PAGE_MARKETS and len(got["shape"]) == 4 and
           abs(size - PAGE_BYTES) * 100 < PAGE_BYTES and got["peak"] >= got["held"] and whole < SCAN_PEAK_BOUND,
           "the scan's pass: %.1f bytes a candidate, %d at %d pages, under %d" % (share, whole, SCAN_PAGES,
                                                                                 SCAN_PEAK_BOUND))
        # the orders' memory (TZ-71): orders.jsonl of 30,000 orders final and empty whose windows ended, and a lost
        # order a day past its window - read line by line, none kept, its traced peak under the file's size; an order
        # filled and one whose window is open kept; prune drops what dies while the unit runs
        p4 = Paths(etc=root + "/etc", var=root + "/var4", svc=here, attest=root + "/attest/attest.json")
        os.makedirs(p4.var, mode=0o700)
        base = {"key": "D|2026-12-01", "ticker": "D-E-M", "event": "D-E", "side": "yes", "price": "43/50",
                "count": "1/10", "cap": "1/10", "mult": "1", "series": "D", "category": "Economics", "kind": "bid"}
        with open(p4.orders, "w", encoding="utf-8") as fh:
            for i in range(30000):
                c = "km1-dead-%05d" % i
                fh.write(json.dumps(dict(base, coid=c, t=clk() - 9000, wend=clk() - 7200, status="sent")) + "\n")
                fh.write(json.dumps({"coid": c, "status": "closed", "fill": "0", "closed_t": clk() - 8000}) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-lost", t=clk() - 200000, wend=clk() - 2 * 86400,
                                     status="lost")) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-open", key="D|2026-12-09", t=clk(), wend=clk() + 3600,
                                     status="closed", fill="0")) + "\n")
            fh.write(json.dumps(dict(base, coid="km1-filled", t=clk() - 9000, wend=clk() - 7200, status="closed",
                                     fill="1/10")) + "\n")
        fsize = os.path.getsize(p4.orders)
        tracemalloc.start()
        try:
            kept, dropped = replay_file(p4.orders, clk())
            rpeak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
        ok(set(kept) == {"km1-open", "km1-filled"} and dropped == 30001 and rpeak < fsize,
           "orders.jsonl read line by line: %d dropped, %d kept, traced peak %d bytes of a %d-byte file" % (
               dropped, len(kept), rpeak, fsize))
        HOOK_PATHS[0] = p4
        try:
            with under("serve"):
                fk4 = KFake(clk, K, K.ed_public(kseed), kid)
                K_, T_, k4, tg4 = open_venue(p4, fk4.kalshi, fk4.telegram)
                u4 = Unit(p4, k4, tg4, T_, clock=clk, sleep=clk.sleep)
                n_kept = len(u4.orders)
                ok(key_state(u4.by_key("D|2026-12-01")) == ("owned", "D-E-M", "yes", Fr(1, 10)) and
                   key_state(u4.by_key("D|2026-12-09"))[0] == "free", "the keys read as before")
                clk.sleep(3600 + PRUNE_EMPTY_S + 1)
                u4.prune()
        finally:
            HOOK_PATHS[0] = paths
        ok(n_kept == 2 and set(u4.orders) == {"km1-filled"} and u4.pruned == 30002 and
           "D|2026-12-09" not in u4.idx, "prune: the order whose window ended left memory, the filled one kept")
        # a state that ends by itself holds KM1 and stops it never (TZ-77), in a world of its own: KM1 serving the
        # stand-in, each turn of its loop a minute - every poll of the chat moves the clock on
        p7 = Paths(etc=root + "/etc", var=root + "/var7", svc=here, attest=root + "/attest/attest.json")
        fk7 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 6):
            fk7.series["N%d" % i] = {"ticker": "N%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk7.markets.append(syn("N%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=86000 - 600 * i))
            fk7.books["N%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}

        def serve7(minutes, acts=None):
            """KM1 for `minutes` turns of a minute, `acts` by the turn before which each runs."""
            fk7.on_poll = [lambda i=i: ((acts or {}).get(i, lambda: None)(), clk.sleep(LEDGER_S - TG_POLL_S))
                           for i in range(minutes)]
            with under("serve"):
                return mode_serve(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep, max_loops=minutes)

        def st7():
            return R.load_json(p7.state) or {}

        def orders7(i):
            return [o for o in replay((R.read_text(p7.orders, "") or "").split("\n")).values()
                    if o.get("ticker") == "N%d-E%d-M" % (i, i)]

        def rest7():
            return sorted(o["ticker"][1] for o in fk7.orders if o["status"] == "resting")

        def said7(word):
            return len([t for t, _s in fk7.sent if word in t])

        def rec7():
            return (R.stop_record(p7) or {}).get("reason")

        was_room, room7 = R.disk_available, [10 ** 11]
        R.disk_available = lambda path="/": room7[0]
        HOOK_PATHS[0] = p7
        try:
            os.makedirs(p7.var, mode=0o700)
            R.write_private(p7.state, (json.dumps(new_state(Fr(50), clk), sort_keys=True, indent=1) + "\n").encode())
            ok(serve7(3) == 0 and rest7() == ["1", "2", "3", "4", "5"], "the holds' world: five bids resting")
            # 2026-12-19: a bid filled whole, its fill and the cash listed, its order's record nowhere for 25 minutes
            oid1 = [o["order_id"] for o in fk7.orders if o["ticker"] == "N1-E1-M"][0]
            fk7.norec.add(oid1)
            fk7.hit("N1-E1-M", Fr(1, 10))
            ok(serve7(25) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4", "5"] and
               [(o["status"], o.get("by"), o["fill"]) for o in orders7(1)] == [("closed", "fills", "1/10")],
               "a whole fill whose order's record is not listed closes it by its fills: no stop, no hold: %s" % (
                   [rec7(), st7().get("hold"), rest7(), orders7(1)],))
            # a bid Kalshi cancelled itself, its record nowhere: it waits, its key takes no bid, the others stay; its
            # record listed, it closes and the key is bid again
            o2 = [o for o in fk7.orders if o["ticker"] == "N2-E2-M"][0]
            fk7.norec.add(o2["order_id"])
            o2["status"] = "canceled"
            o2["_hist"].append((0, "canceled"))
            ok(serve7(25) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["3", "4", "5"] and
               [(o["status"], "norec" in o) for o in orders7(2)] == [("gone", True)],
               "an order gone with no record waits: no stop, no hold, no second bid on its key: %s" % (
                   [rec7(), st7().get("hold"), rest7(), orders7(2)],))
            fk7.norec.clear()
            ok(serve7(8) == 0 and rest7() == ["2", "3", "4", "5"] and
               sorted(o["status"] for o in orders7(2)) == ["closed", "live"], "its record listed: closed, its key bid "
                                                                              "again")
            # a position settled, won, its settlement listed 40 minutes late: the position gone, the cash ahead by it
            fk7.settle("N1-E1-M", "yes")
            fk7.settles[-1]["_seen"] = 10 ** 9
            ok(serve7(40) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4", "5"],
               "a settlement listed late: no stop, no hold: %s" % ([rec7(), st7().get("hold"), rest7()],))
            # beside the row Kalshi owes, the cash apart by more than it could move: a hold all the same; back - lifted
            fk7.cash += 5
            ok(serve7(8) == 0 and st7()["hold"]["reason"] == "UNRECONCILED", "a deposit beside a late settlement holds it")
            fk7.cash -= 5
            fk7.settles[-1]["_seen"] = 0
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["2", "3", "4", "5"], "both put right: lifted")
            # a fill listed over an hour late, its order's record and its market's settlement before it: the same
            fk7.hit("N5-E5-M", Fr(1, 10))
            fk7.fills[-1]["_seen"] = 10 ** 9
            ok(serve7(6) == 0 and rec7() is None and "hold" not in st7(), "a fill listed late: no stop, no hold")
            fk7.settle("N5-E5-M", "no")
            fk7.settles[-1]["_seen"] = 0
            ok(serve7(75) == 0 and rec7() is None and "hold" not in st7() and rest7() == ["2", "3", "4"],
               "a settlement listed before its fill waits for it: no stop, no hold: %s" % (
                   [rec7(), st7().get("hold"), rest7()],))
            late7 = fk7.fills[-1]
            fk7.hit("N2-E2-M", Fr(1, 10))        # another market's fill, listed at once: the last one read, hours later
            fk7.fills[-1].update(ts=int(clk()) + 5400, _seen=0)
            ok(serve7(4) == 0 and rest7() == ["3", "4"] and len(st7()) and "hold" not in st7(), "another fill ingested")
            late7["_seen"] = 0
            ok(serve7(3) == 0 and rec7() is None and "hold" not in st7(), "the late fill listed: no stop, no hold")
            with under("serve"):
                K_, T_, k7, tg7 = open_venue(p7, fk7.kalshi, fk7.telegram)
                u7 = Unit(p7, k7, tg7, T_, clock=clk, sleep=clk.sleep)
                u7.st["fills_ts"], u7.lag = int(clk()) + 5400, {}
                was7, fk7.fills[-1]["_seen"] = late7["_seen"], 0
                late7["_seen"] = 10 ** 9
                u7.load_venue()
                u7.loaded = True
                u7.ledger_cycle()
                n1 = len(u7.fills)
                late7["_seen"] = was7
                u7.ledger_cycle()
                x7, n2 = u7.tally(), len(u7.fills)
            ok((n1, n2, sorted(u7.lag)) == (2, 3, []) and
               (x7["n"], x7["won"], x7["open_n"], x7["result"]) == (2, 1, 1, Fr(14, 1000) - Fr(86, 1000)),
               "a fill listed long after others is read back to, and both settled, to the cent: %s" % (
                   [n1, n2, u7.lag, x7],))
            # «Сделки»: the trades by name and by result, newest first; a name not read - its ticker; nothing changed
            fk7.markets[0].update(title="Smith: 110+  **yards**", yes_sub_title="Smith: 110+")
            fk7.markets[4].update(title="Highest temperature in NYC", yes_sub_title="58 to 59 " + "x" * 60)
            n7, lines7 = len(fk7.orders), u7.trades_text().split("\n")
            t7 = {s_["ticker"][1]: R.iso_epoch(s_["settled_time"])
                  for s_ in fk7.settles}

            def at7(t_):
                return time.strftime("%d.%m %H:%M", time.gmtime(t_)) + time.strftime(" (%H:%M)", time.gmtime(t_ + 14400))

            ok(lines7 == ["KM1 · сделки, по 0,10 контракта · время UTC, в скобках Батуми",
                          "За 24 часа рассчитано 2: выиграли 1, проиграли 1, итог -0,07 $", "",
                          "Рассчитано — последние 2 из 2:",
                          "%s Highest temperature in NYC · 58 to 59 %s [E5] — «да» по 0,86 $ → проиграла -0,0860 $" % (
                              at7(t7["5"]), "x" * 42),
                          "%s Smith: 110+ yards [E1] — «да» по 0,86 $ → выиграла +0,0140 $" % at7(t7["1"]), "",
                          "Куплено, ждёт расчёта — последние 1 из 1:",
                          "%s N2-E2-M — «да» по 0,86 $" % at7(R.iso_epoch(fk7.fills[-1]["created_time"]))] and len(fk7.orders) == n7,
               "«Сделки»: the trades by name, newest first, and the last day's sum: %s" % lines7)
            with under("serve"):
                was7, u7.k = u7.k, types.SimpleNamespace(call=lambda *a_, **k_: types.SimpleNamespace(status=503,
                                                                                                     doc=None))
                last7 = u7.trades_text().split("\n")[-1]
                u7.k = was7
            ok(last7 == lines7[-1] and [tg_command(x_) for x_ in ("Сделки", " /Trades ", "Стоп", "/start x", "a")] ==
               ["trades", "trades", "stop", "start", "other"], "the names unread: the tickers; the commands")
            c7 = [o["coid"] for o in u7.orders.values() if o["ticker"] == "N2-E2-M" and o["status"] == "closed"][-1]
            with under("serve"):
                u7.note(c7, fill="0", by=None)
                u7.whole()
                u7.confirm(u7.positions)
            ok((u7.orders[c7]["fill"], u7.orders[c7]["by"], u7.mismatch) == ("1/10", "fills", {}),
               "a closed order whose fills are more than its record said: its fills")
            with under("serve"):
                for t_, text in ((1796669999, "day"), (1796670000, "night")):
                    u7.clock = lambda t_=t_: t_
                    u7.report(text)
            ok(fk7.sent[-2:] == [("day", False), ("night", True)], "no message sounds in his night: %s" % fk7.sent[-2:])
            # a position no order of the unit's explains, ten minutes and more: a hold; gone - lifted, bids again
            fk7.positions["ALIEN-E-M"] = Fr(1)
            ok(serve7(14) == 0 and rec7() is None and st7()["hold"]["reason"] == "UNCONFIRMED" and rest7() == [] and
               "position ALIEN-E-M" in st7()["hold"]["detail"], "records apart with no lag to explain them: a hold")
            del fk7.positions["ALIEN-E-M"]
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "agreeing again: lifted, "
                                                                                           "its bids placed again")
            # the key refused ten minutes in its run: a hold, «Статус» answered in it; taken again, everything agreeing -
            # lifted, the bids Kalshi never cancelled kept with their places
            n7, kid7 = said7("Сверка с балансом: пауза с "), fk7.kid
            ids7 = [o["order_id"] for o in fk7.orders if o["status"] == "resting"]
            ok(serve7(26, {2: lambda: setattr(fk7, "kid", "another"), 8: lambda: fk7.push("Статус"),
                           12: lambda: setattr(fk7, "kid", kid7)}) == 0 and rec7() is None and "hold" not in st7() and
               said7("KM1 · пауза: Kalshi не принимает ключ бота. Снять заявки пока не удалось, бот повторит") == 1 and
               said7("Сверка с балансом: пауза с ") == n7 + 1 and rest7() == ["3", "4"],
               "the key refused: a hold, its chat answered, and on again: %s" % ([rec7(), st7().get("hold"), rest7()],))
            ok([o["order_id"] for o in fk7.orders if o["status"] == "resting"] == ids7, "its bids kept their places")
            # refused again, the cash moved meanwhile: taken again, the hold stands and the bids left on the book are
            # cancelled; the cash put back - lifted, its bids placed again
            ok(serve7(16, {2: lambda: setattr(fk7, "kid", "another"), 8: lambda: setattr(fk7, "cash", fk7.cash + 5),
                           10: lambda: setattr(fk7, "kid", kid7)}) == 0 and rec7() is None and
               st7()["hold"]["reason"] == "AUTH" and rest7() == [], "a hold that stands cancels the bids left to it")
            fk7.cash -= 5
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "lifted, its bids placed again")
            # Kalshi's clock thirty seconds from the host's, ten minutes: the same
            ok(serve7(26, {2: lambda: setattr(fk7, "skew", 30), 5: lambda: fk7.push("Сделки"),
                           12: lambda: setattr(fk7, "skew", 0)}) == 0 and said7("KM1 · сделки, по 0,10") == 1 and
               rec7() is None and "hold" not in st7() and said7("KM1 · пауза: часы сервера") == 1 and
               rest7() == ["3", "4"], "the clock off: a hold, and on again")
            # the account unread a quarter of an hour: the same
            ok(serve7(30, {2: lambda: fk7.down.add("/portfolio/fills"), 17: fk7.down.clear}) == 0 and rec7() is None and
               "hold" not in st7() and said7("KM1 · пауза: Kalshi не отвечает на чтение счёта") == 1 and
               rest7() == ["3", "4"], "the account unread: a hold, and on again")
            # the room on `/` under the floor: a hold; over it by less than ROOM_OVER - the hold stands; by more - lifted;
            # within ROOM_WARN of it - the Boss told, once a day
            room7[0] = DISK_FLOOR - 1
            ok(serve7(3) == 0 and st7()["hold"]["reason"] == "DISK" and rest7() == [], "no room on `/`: a hold")
            room7[0] = DISK_FLOOR + ROOM_OVER - 1
            ok(serve7(3) == 0 and st7()["hold"]["reason"] == "DISK", "room by less than ROOM_OVER: the hold stands")
            room7[0] = DISK_FLOOR + ROOM_OVER
            ok(serve7(8) == 0 and serve7(2) == 0 and "hold" not in st7() and rest7() == ["3", "4"] and
               said7("осталось") >= 1 and said7("осталось") == len({st7()["room_day"], (clk() - 13 * 60) // 86400}),
               "room again: lifted; the Boss told of it once a day: %d" % said7("осталось"))
            room7[0] = 10 ** 11
            # a start while Kalshi does not serve the account: it waits in a hold, the Boss's commands read, and starts;
            # «Стоп» and systemd's stop end the wait
            fk7.down.add("/portfolio/fills")
            ok(serve7(12, {4: lambda: fk7.push("Статус"), 6: fk7.down.clear}) == 0 and "hold" not in st7() and
               said7("счёт ещё не прочитан") == 1 and rest7() == ["3", "4"], "a start with the account unread "
                                                                                     "waits, and goes on")
            fk7.down.add("/portfolio/fills")
            ok(serve7(12, {3: lambda: fk7.push("Стоп")}) == 3 and rec7() == "Стоп", "«Стоп» ends the wait at a start")
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            rc7 = serve7(12, {3: lambda: TERM.__setitem__(0, True)})
            TERM[0] = False
            ok(rc7 == 0 and rec7() is None, "systemd's stop ends it too, with no stop record")
            fk7.down.clear()
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "started again")
            # «Стоп» in a hold; an order whose answer was lost in one: looked up, lost, and the cash reconciled again
            fk7.cash += 5
            ok(serve7(12, {8: lambda: fk7.push("Стоп")}) == 3 and rec7() == "Стоп" and rest7() == [], "«Стоп» in a hold")
            fk7.cash -= 5
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            with under("serve"):
                K_, T_, k7, tg7 = open_venue(p7, fk7.kalshi, fk7.telegram)
                u7 = Unit(p7, k7, tg7, T_, clock=clk, sleep=clk.sleep)
                u7.load_venue()
                o3 = dict(orders7(3)[0], coid="km1-noanswer", key="N9|x", status="sent", t=clk() - 5000)
                u7.note(o3.pop("coid"), **{k_: v_ for k_, v_ in o3.items() if k_ not in ("oid", "fill", "seen_fill")})
                u7.ledger_cycle()
                u7.note("km1-own", **dict({k_: v_ for k_, v_ in o3.items() if k_ not in ("fill", "seen_fill")},
                                          oid="nowhere", key="N8|x", status="gone", gone_t=clk(), t=clk()))
                own7 = [final_reads(u7, {"t": t_}, 2) for t_ in (clk() - 1, clk() + 10)]
                u7.note("km1-own", status="closed", fill="0")
                dig7 = [u7.hold("READ"), u7.digest_text(slot_of(clk()))][1]
            ok(u7.orders["km1-noanswer"]["status"] == "lost" and u7.reconcile() is True and
               "Пауза с " in dig7 and "Kalshi не отвечает на чтение счёта" in dig7, "an order whose answer was lost "
               "looked up and lost; a hold named in the digest")
            ok(own7 == [False, True], "a proof waits for the record of its own orders, not of those before it")
            ok(all(s_ is True for t_, s_ in fk7.sent if t_.startswith("KM1 · пауза")), "a hold told without a sound")
            # a reprove over a tree that holds an order whose answer was lost, another gone with no record, and beside
            # a settlement listed late: none of them its own, it passes; an order of its own with no record - it fails
            ok(serve7(8) == 0 and "hold" not in st7() and rest7() == ["3", "4"], "bids resting again")
            o4 = [o for o in fk7.orders if o["ticker"] == "N4-E4-M"][-1]
            fk7.norec.add(o4["order_id"])
            o4["status"] = "canceled"
            o4["_hist"].append((0, "canceled"))
            ok(serve7(2) == 0 and "hold" not in st7(), "an order gone with no record")
            for i in range(6, 12):
                fk7.series["N%d" % i] = dict(fk7.series["N1"], ticker="N%d" % i)
                fk7.markets.append(syn("N%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=40000 + 600 * i))
                fk7.books["N%d-E%d-M" % (i, i)] = {"yes": {Fr(86, 100): Fr(12)}, "no": {Fr(12, 100): Fr(8)}}
            fk7.settle("N2-E2-M", "yes")
            fk7.settles[-1]["_seen"] = 10 ** 9
            R.write_private(p7.var + "/prove-1.json", json.dumps({"code_sha256": "0", "pass": True}).encode())
            R.write_atomic(p7.state, json.dumps(dict(st7(), hold={"t": clk() - 60, "reason": "READ"})).encode())
            with under("reprove"):
                rc7 = mode_reprove(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep)
            states = sorted(o["status"] for c_, o in replay((R.read_text(p7.orders) or "").split("\n")).items()
                            if c_ == "km1-noanswer" or o.get("oid") == o4["order_id"])
            ok(rc7 == 0 and rec7() == "reprove" and states == ["gone", "lost"], "a reprove beside Kalshi's lag, an order "
               "lost and one with no record: %s" % ([rc7, rec7(), states],))
            fk7.push("x")
            with under("clear-stop"):
                clear_stop(p7, fk7.telegram)
            os.rename(p7.var + "/prove-2.json", p7.var + "/prove-2.was")
            was_shown, old7, n0 = fk7.shown, {o["order_id"] for o in fk7.orders}, len(fk7.log)
            fk7.shown = lambda o: None if o["status"] == "canceled" and o["order_id"] not in old7 and any(
                m_ == "DELETE" and p_ == "/portfolio/events/orders" for m_, p_, _q in fk7.log[n0:]) else was_shown(o)
            with under("reprove"):
                rc7 = mode_reprove(p7, fk7.kalshi, fk7.telegram, clock=clk, sleep=clk.sleep)
            del fk7.shown
            ok(rc7 == 4 and rec7() == "reprove" and {g_: R.load_json(p7.var + "/prove-2.json")[g_] for g_ in (
                "G-POST", "G-REST", "G-CROSS", "G-CANCEL", "G-STOP", "G-LEDGER")} == {
                    "G-POST": True, "G-REST": True, "G-CROSS": True, "G-CANCEL": True, "G-STOP": True, "G-LEDGER": False},
               "an order of its own with no record: the reprove fails: %s" % rc7)
        finally:
            TERM[0] = False
            R.disk_available = was_room
            HOOK_PATHS[0] = paths
        # the Boss's messages (TZ-72), in a world of their own: KM1 serving the stand-in from a state of its own - three
        # bids, two filled at 0.86; «Статус» with both open; one settled won, then a results digest; the other settled
        # lost, then a digest counting from the last; a start after slots passed while it was down; the digest and
        # «Статус» reading nothing of the venue; the attestation's reminders, its renewal and a reminder late. Every
        # line expected is the stand-in's own money: 50 less two fills of 0.10 at 0.86, plus 0.10 for the one won
        p6 = Paths(etc=root + "/etc", var=root + "/var6", svc=here, attest=root + "/attest6/attest.json")
        fk6 = KFake(clk, K, K.ed_public(kseed), kid)
        for i in range(1, 4):
            fk6.series["M%d" % i] = {"ticker": "M%d" % i, "category": "Economics", "fee_type": "quadratic",
                                     "fee_multiplier": 1}
            fk6.markets.append(syn("M%d-E%d-M" % (i, i), clk(), "0.8600", "0.8800", end_in=86000 - 600 * i))
            fk6.books["M%d-E%d-M" % (i, i)] = {"yes": {Fr(85, 100): Fr(40), Fr(86, 100): Fr(12)},
                                              "no": {Fr(12, 100): Fr(8)}}

        def serve6(n):
            with under("serve"):
                return mode_serve(p6, fk6.kalshi, fk6.telegram, clock=clk, sleep=clk.sleep, max_loops=n)

        def news(since, word):
            return [(t_, s_) for t_, s_ in fk6.sent[since:] if word in t_]

        def next_slot():
            return min(x_ for x_ in (slot_of(clk() + 3600 * h_) for h_ in range(1, 13)) if x_ > clk())

        def attest6(exp_):
            R.write_atomic(p6.attest, json.dumps({"t": clk(), "http": 200, "exp": exp_}).encode())

        HOOK_PATHS[0] = p6
        try:
            os.makedirs(p6.var, mode=0o700)
            os.makedirs(os.path.dirname(p6.attest), mode=0o700)
            R.write_private(p6.state, (json.dumps(new_state(Fr(50), clk), sort_keys=True, indent=1) + "\n").encode())
            t6 = clk()
            d6 = time.strftime("%d.%m", time.gmtime(int(t6)))
            ok(serve6(3) == 0 and len([o for o in fk6.orders if o["status"] == "resting"]) == 3,
               "the messages' world: three bids resting")
            fk6.hit("M1-E1-M", Fr(1, 10))
            fk6.hit("M2-E2-M", Fr(1, 10))
            clk.sleep(LEDGER_S)
            ok(serve6(14) == 0, "serve runs")
            n6 = len(fk6.sent)
            fk6.push("Статус")
            ok(serve6(4) == 0, "serve runs")
            said = [t_ for t_, _s in fk6.sent[n6:] if t_.startswith("KM1 · Kalshi · ")]
            ok(len(said) == 1 and "Открытых позиций: 2, в них 0,17 $" in said[0].split("\n") and
               "Баланс на Kalshi: 49,83 $ · с купленным 50,00 $ (на старте 50,00 $)" in said[0].split("\n") and
               "Купленное, ещё не рассчитано" not in said[0] and "M1-E1-M" not in said[0],
               "«Статус» with two positions open: their count, their sum and the cash, never their list: %s" % said)
            fk6.settle("M1-E1-M", "yes")
            clk.sleep(LEDGER_S)
            ok(serve6(40) == 0 and [t_ for t_, _s in fk6.sent if t_.startswith("KM1 запущен")][-1].count(
                "\nБаланс на Kalshi: ещё не прочитан\n") == 1, "a start shows no cash read before it beside the "
                                                                "positions read at it")
            s1 = next_slot()
            clk.sleep(s1 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines1 = dig[0][0].split("\n") if len(dig) == 1 else []
            want1 = ["KM1 · сводка на %s" % clock_text(s1, s1), "Баланс на Kalshi: 49,93 $",
                     "Купленное ждёт расчёта: 1 поз. на 0,09 $ по цене покупки", "Всего: 50,01 $ (на старте 50,00 $)",
                     "С %s: рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $" % clock_text(t6, s1),
                     "С запуска %s: рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $ · на контракт +14,00 ¢" % d6]
            ok(len(dig) == 1 and dig[0][1] is True and lines1[:6] == want1 and len(lines1) == 9 and
               re.fullmatch(r"Под риском: [0-9]+,[0-9]{2} \$ из лимита 50 \$", lines1[6]) and
               lines1[7] == "Проверка: решения пока нет; единиц готово 0, следующая проверка — на 100" and
               lines1[8] == "Спорт, выборы, развлечения пропускаются: срок подтверждения местоположения не прочитан "
                            "(reader unread)" and R.fx((R.load_json(p6.state) or {}).get("cash")) == fk6.cash,
               "one results digest at its slot, without sound, its lines the stand-in's money: %s" % lines1)
            fk6.settle("M2-E2-M", "no")
            clk.sleep(LEDGER_S)
            ok(serve6(40) == 0, "serve runs")
            s2 = next_slot()
            clk.sleep(s2 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines2 = dig[0][0].split("\n") if len(dig) == 1 else []
            want2 = ["KM1 · сводка на %s" % clock_text(s2, s2), "Баланс на Kalshi: 49,93 $",
                     "Купленное ждёт расчёта: 0 поз. на 0,00 $ по цене покупки", "Всего: 49,93 $ (на старте 50,00 $)",
                     "С %s: рассчитано 1 — выиграли 0, проиграли 1; итог -0,09 $" % clock_text(s1, s2),
                     "С запуска %s: рассчитано 2 — выиграли 1, проиграли 1; итог -0,07 $ · на контракт -36,00 ¢" % d6]
            ok(len(dig) == 1 and dig[0][1] is True and lines2[:6] == want2 and not news(0, "итог дня"),
               "the next digest counts from the last; no day's summary: %s" % lines2)
            fk6.tg_down = True                           # the next slot's digest refused by Telegram
            s3 = next_slot()
            clk.sleep(s3 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            refused = (len(fk6.sent) == n6, (R.load_json(p6.state) or {}).get("digest_mark", {}).get("t"),
                       (R.load_json(p6.state) or {}).get("digest_slot"))
            fk6.tg_down = False
            s4 = next_slot()
            clk.sleep(s4 - 20 - clk())
            n6 = len(fk6.sent)
            ok(serve6(12) == 0, "serve runs")
            dig = news(n6, "KM1 · сводка на ")
            lines4 = dig[0][0].split("\n") if len(dig) == 1 else []
            ok(refused == (True, s2, s3) and len(dig) == 1 and lines4[:2] == ["KM1 · сводка на %s" % clock_text(
                s4, s4), "Баланс на Kalshi: 49,93 $"] and lines4[4] == "С %s: рассчитано 0 — выиграли 0, проиграли 0; "
                                                                     "итог +0,00 $" % clock_text(s2, s4),
               "a digest Telegram refused: its slot passed, its mark kept - the next counts from the last the Boss "
               "received: %s %s" % (refused, lines4))
            clk.sleep(13 * 3600)
            n6 = len(fk6.sent)
            ok(serve6(2) == 0 and not news(n6, "KM1 · сводка на ") and not news(0, "итог дня") and
               not news(0, "поставлено заявок"), "a start after slots passed while it was down: no digest of them, no "
                                                "day's summary, no hourly digest")
            with under("serve"):
                K6, T6, k6, tg6 = open_venue(p6, fk6.kalshi, fk6.telegram)
                u6 = Unit(p6, k6, tg6, T6, clock=clk, sleep=clk.sleep)
                u6.load_venue()
                n_log = len(fk6.log)
                txt6 = u6.digest_text(slot_of(clk())) + "\n" + u6.status_text()
                u6.st["cash_t"] = clk() - CASH_FRESH_S - 1
                stale = u6.cash_parts(u6.tally())
            ok(len(fk6.log) == n_log and "Баланс на Kalshi: 49,93 $" in txt6.split("\n") and
               stale == ("49,93 $ — прочитан %s" % clock_text(clk() - CASH_FRESH_S - 1, clk()), "49,93 $"),
               "the digest and «Статус» read nothing of the venue: the cash as the reconciliation read it, its instant "
               "beside it once older than CASH_FRESH_S")
            # the attestation's end read from the reader's record, kept fresh, at instants of Batumi's day: no reminder
            # a day and more ahead; a day before, three hours before and at the cut-off, each once, with a sound; a
            # later end - the renewal, once; an end read three hours or less ahead - its last reminder alone; an end
            # whose day ahead falls in Batumi's night - its reminder at 21:00 in Batumi before it, never in the night
            def pre(exp_, t_):
                return ("KM1 · через %d ч, %s, истекает подтверждение местоположения в Kalshi. Подтвердите его в "
                        "приложении Kalshi — иначе в %s бот снимет заявки на спорт, выборы и развлечения." % (
                            (exp_ - t_ + 1800) // 3600, clock_text(exp_, t_), clock_text(exp_ - 3600, t_)), False)

            t_day = (int(clk()) // 86400 + 1) * 86400 + 8 * 3600     # the next 08:00 UTC, 12:00 in Batumi
            clk.sleep(t_day - clk())
            exp6 = t_day + 25 * 3600                                 # 09:00 UTC the day after, 13:00 in Batumi
            attest6(exp6)
            n6 = len(fk6.sent)
            ok(serve6(3) == 0 and not news(n6, "подтверждение местоположения") and
               (R.load_json(p6.state) or {}).get("attest_last") == exp6,
               "the first end read, a day and more ahead: no reminder, no renewal")
            told = []
            for at_, kind in ((exp6 - 86400 + 30, "pre"), (None, None), (exp6 - 3 * 3600 + 30, "pre"),
                              (exp6 - 3600 + 30, "off")):
                if at_ is not None:
                    clk.sleep(at_ - clk())
                attest6(exp6)
                t_r, n6 = clk(), len(fk6.sent)
                serve6(3)
                got = news(n6, "подтверждение местоположения")
                if kind is None:
                    told.append(got == [])
                elif kind == "off":
                    told.append(got == [("KM1 · подтверждение местоположения в Kalshi истекает %s: заявки на спорт, "
                                         "выборы и развлечения сняты и не ставятся, пока вы не подтвердите его в "
                                         "приложении Kalshi." % clock_text(exp6, t_r), False)])
                else:
                    told.append(got == [pre(exp6, t_r)])
            ok(told == [True, True, True, True], "the reminders a day and three hours before the end and at the "
                                                 "cut-off, each once, with a sound: %s" % told)
            exp_r = exp6 + 7 * 86400
            attest6(exp_r)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            renew = news(n6, "подтверждение местоположения")
            n6 = len(fk6.sent)
            serve6(3)
            ok(renew == [("KM1 · подтверждение местоположения обновлено — действует до %s. Всё в порядке." %
                          clock_text(exp_r, t_r), False)] and not news(n6, "подтверждение местоположения"),
               "a later end: the renewal told once, with a sound; the same end again - nothing: %s" % renew)
            exp_l = int(clk()) + 2 * 3600
            attest6(exp_l)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            late = news(n6, "подтверждение местоположения")
            ok(late == [pre(exp_l, t_r)], "an end read three hours ahead: its last reminder due alone: %s" % late)
            exp_n = (int(clk()) // 86400 + 3) * 86400 + 21 * 3600    # 21:00 UTC: its day ahead 01:00 in Batumi
            clk.sleep(exp_n - 28 * 3600 - 60 - clk())                # a minute before 21:00 in Batumi the day before
            attest6(exp_n)
            n6 = len(fk6.sent)
            serve6(3)
            before = news(n6, "подтверждение местоположения")
            clk.sleep(90)
            attest6(exp_n)
            t_r, n6 = clk(), len(fk6.sent)
            serve6(3)
            night = news(n6, "подтверждение местоположения")
            ok(before == [] and night == [pre(exp_n, t_r)] and night[0][0].startswith("KM1 · через 28 ч, "),
               "an end whose day ahead falls in Batumi's night: its reminder at 21:00 in Batumi before it: %s" % night)
        finally:
            HOOK_PATHS[0] = paths
        # the unit's read of systemd and KH, each under its own policy; systemctl stood in by a script on PATH that
        # writes to its stderr, which subprocess discards to the null device
        bindir = root + "/bin"
        os.makedirs(bindir, mode=0o700)
        R.write_private(bindir + "/systemctl", b"#!/bin/sh\nprintf 'LoadState=not-found\\nActiveState=inactive\\n'\n"
                                               b"echo 'a warning' >&2\n")
        os.chmod(bindir + "/systemctl", 0o700)
        saved = os.environ.get("PATH")
        os.environ["PATH"] = bindir + ":" + (saved or "/usr/bin:/bin")
        buf, n_refused = io.StringIO(), len(REFUSED)
        try:
            with under("unit"), contextlib.redirect_stdout(buf):
                rc_u = mode_unit("selftest")
            with under("host"):
                kh = assert_kalshi_host()
        finally:
            os.environ["PATH"] = saved if saved is not None else "/usr/bin:/bin"
        sys.stdout.write(buf.getvalue())
        ok(rc_u == 0 and "UNIT selftest LoadState=not-found ActiveState=inactive" in buf.getvalue() and len(kh) == 2
           and len(kh[1]) == 5 and len(REFUSED) == n_refused, "systemd's read and KH under their own policies")
    finally:
        HOOK_PATHS[0] = P
        remove_tree(root)
    out("SELFTEST PASS: %d checks; %s" % (passed[0], R.peak_line()))
    return 0

# ---- main ----------------------------------------------------------------------------------------------------------


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    MODE[0] = mode
    out("KM1 %s %s, python %s" % (PYFILE, " ".join(argv[1:]), sys.version.split()[0]))
    try:
        if mode == "serve":
            rc = mode_serve()
        elif mode == "host":
            rc = mode_host()
        elif mode == "find-chat":
            rc = mode_find_chat()
        elif mode == "ready":
            rc = mode_ready()
        elif mode == "prove":
            rc = mode_prove()
        elif mode == "reprove":
            rc = mode_reprove()
        elif mode == "clear-stop":
            rc = clear_stop(P)
        elif mode == "status":
            rc = mode_status()
        elif mode == "unit" and len(argv) == 3:
            rc = mode_unit(argv[2])
        elif mode == "selftest":
            rc = mode_selftest()
        else:
            out("usage: km1-bot.py serve|host|find-chat|ready|prove|reprove|clear-stop|status|unit LABEL|selftest")
            rc = 2
    finally:
        out("END %s; %s" % (mode, RULES["r"].peak_line() if RULES else "frozen files not loaded"))
    return rc


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```

## Appendix B — `research/tz77-km1-v4.py`, the instrument, byte for byte

```python file=research/tz77-km1-v4.py
#!/usr/bin/env python3
"""TZ-77 - KM1's fourth version put in the place of the third, which stopped itself on 2026-12-19: the stop and its
host read, KM1's own records and Kalshi's of subaccount 1 copied for a Release, the start of the fourth version decided
by checks fixed before any of it was read - its own start and ledger run dry over Kalshi's records of that minute among
them - and KM1 read twenty minutes after it.

On the capture host, from /root/tz77-work, under /root/tz04a-env, over TZ-56a's committed instrument loaded by its
SHA-256 from this file's directory:
    fingerprint     contract section 1 steps 3 and 4, asserted (TZ-56a's code)
    number          CANON hard rule 2, of the number TZ-77 (TZ-56a's code)
    scratch OWN     the UUID directories beside this session's, each named live or earlier (TZ-56a's code)
    unpack STREAM   the Kalshi host's stream split into its files, each held to its own trailer (G-RECORDS)
    pack            the Release's set: its assets, their bytes and SHA-256, its notes
    verify          G-TAG, G-UPLOAD and G-DOWNLOAD, with no credential (TZ-56a's code)
    reclaim TREE... CANON hard rule 15 (TZ-56a's code)
On the Kalshi host, from /root/tz77-work there, under /usr/bin/python3, standard library alone:
    why             KM1's stop record, its unit, its state, its log's and journal's ends, the host's room, memory and
                    largest directories, the attestation's record; G-STUDIO by TZ-72's committed reader
    records         to standard output one gzip stream: KM1's record files, Kalshi's own rows of subaccount 1 - fills,
                    settlements, positions, resting orders - and KM1's trades as a table, every UUID cut to eight
                    characters and no secret in any line; its log, the results and the order its stop names among it,
                    to standard error
    decide          TZ-77 section 1.4's table and checks, the last of them the fourth version's own start and ledger
                    run dry: exit 0 START, 5 HOLD, 6 RUNNING
    live SINCE      G-LIVE: KM1 as it runs since the epoch second SINCE; exit 4 on FAIL
On both:
    selftest WAS NEW   this file's own checks over KM1's third version in the directory WAS, stopped on its own
                    stand-in of Kalshi as on 2026-12-19, and the fourth's in NEW over the tree it left, every mode
                    under its own policy; on the capture host TZ-56a's 67 after them

The fourth version's code is loaded from /root/tz77-work/engine by the SHA-256 of its files and runs here unable to
write, to send a message or to make any request but GET: Reader overrides every path of it that would, GetOnly refuses
the rest, and two audit hooks, KM1's own under its mode `ready` and this file's, refuse every write on the Kalshi host
whatever asks for it. No mode prints or copies a private key, a token, a chat's id, a whole Key ID or order id, or an
address.

Written for CryptoTZ/TZ-77-km1-v4.md. The TZ is the specification.
"""

import collections
import contextlib
import gzip
import hashlib
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time
import types
import zlib
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz77: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz77-km1-v4.py"

# ---- this TZ's constants: none of them is measured by this run -------------------------------------------------------

MAP_REVISION = "2026-12-20-b"
MAP_ROWS = {"frozen": 97, "tracked": 2, "reported": 1}
NUMBER = "TZ-77-"
OWN_TZ = "CryptoTZ/TZ-77-km1-v4.md"
BRANCH = "tz-77-km1-v4"
TAG = "tz-77-km1-records"
UA = "btc-5m-twap-tz77"
WORK = "/root/tz77-work"
STAGED = WORK + "/engine"                # the fourth version and its files, on the Kalshi host
RECORDS = WORK + "/records"               # unpack's files on the capture host, whole
RELEASE_DIR = WORK + "/release"
RELEASE_SET = WORK + "/release-set.json"
RELEASE_NOTES = WORK + "/release-notes.md"
VERIFY_FILE = WORK + "/verify.json"
ST_ROOT = WORK + "/selftest"
DISK_FLOOR = 4361691000                   # free bytes while writing: the capture host's 2,000,000,000 and a day's drain
DISK_GATE = 5661691000                    # the floor and this run's bound, 1,300,000,000

K0_NAME = "tz56-k0-favourite.py"          # TZ-56a's instrument: map section 0, a frozen row
K0_SHA256 = "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"
T72_NAME = "tz72-km1-v3.py"               # TZ-72's instrument, its G-STUDIO alone: a frozen row
T72_SHA256 = "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34"

# KM1 on the Kalshi host: its fourth version, this TZ's, and the third as TZ-72 installed it, the files beside both
UNIT = "km1-bot.service"
UNIT_FILE = "/etc/systemd/system/" + UNIT
SVC = "/root/km1-bot-svc"
VAR = "/var/lib/km1-bot"
ETC = "/etc/kalshi-bot/km1"
ATTEST = "/var/lib/kalshi-attest/attest.json"
KM1_FILES = {"km1-bot.py": "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2",
             "k2-bot.py": "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906",
             "tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
             "tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07",
             "km1-bot.service": "4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6"}
WAS_FILES = dict(KM1_FILES, **{"km1-bot.py": "83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499"})
OTHERS = ("/var/lib/k2-bot", "/root/k2-bot-svc", "/root/kalshi-attest-svc", "/etc/shadow", "/root/.ssh",
          "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/ed25519.pub", "/etc/kalshi-bot/key-id",
          "/etc/kalshi-bot/telegram-token", "/etc/kalshi-bot/chat-id")      # never opened by this file on that host
K_HOST = "external-api.kalshi.com"

# TZ-77 section 1.4: what KM1's stop allows, fixed before its record was read
CLEAR = ("UNCONFIRMED", "UNRECONCILED", "DISK", "CLOCK", "AUTH", "Стоп")
FINAL = ("NO EARN", "LOSS")
KM1_DISK_FLOOR = 2247483648               # KM1's own (its DISK_FLOOR): under it KM1 holds
ROOM = KM1_DISK_FLOOR + 1000000000        # `/` at a start: KM1's floor and a billion bytes over it
MEM_FLOOR = 230208000                     # KM1's own (its MEM_FLOOR), at the start of its serve
CYCLES, CYCLE_GAP_S = 3, 5                # the dry run's passes of KM1's ledger, and the pause between two
TRIES, TRY_GAP_S = 10, 60                 # the dry run again while Kalshi's records are apart: its lag clears itself
SCANS = 2                                 # G-LIVE's complete passes of the scan, at least

RECORD_NAMES = re.compile(r"state\.json|orders\.jsonl|series\.json|stop\.json|service\.log|prove-[0-9]+\.json|"
                          r"stops/[0-9]+-[A-Za-z0-9-]+\.json|journal/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl")
NEED = ("km1--orders.jsonl", "km1--state.json", "km1--trades.csv", "venue--fills.jsonl", "venue--settlements.jsonl",
        "venue--positions.jsonl", "venue--resting.jsonl")
MARK = b"\x1e"                            # a line of the stream's own, never of a file's
UUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
FORMS = (("a bot token's form", re.compile(r"[0-9]{8,10}:[A-Za-z0-9_-]{35}")),
         ("a private key's form", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY")),
         ("an IPv4 address", re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")))
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- this file's audit hook: TZ-77 section 2's reads, writes, requests and processes --------------------------------

MODE, ROOT = [None], [""]                 # ROOT: the self-test's tree stands for the Kalshi host's root
REFUSED = []
CAPTURE = {"fingerprint": "fingerprint", "number": "number", "scratch": "scratch", "unpack": "pack", "pack": "pack",
           "verify": "verify", "reclaim": "reclaim"}        # the mode TZ-56a's own hook runs each under
KALSHI = ("why", "records", "decide", "live")
EXECS = {"why": ("systemctl", "journalctl", "du", "docker"), "decide": ("systemctl",), "live": ("systemctl",)}
NET = ("records", "decide")
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGES = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown", "os.utime",
           "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "os.listdir", "os.scandir", "socket.__new__", "socket.getaddrinfo", "subprocess.Popen",
          "urllib.Request") + CHANGES


class GuardError(RuntimeError):
    pass


def under(p, root):
    return p == root or p.startswith(root + "/")


def path_of(p):
    p = os.fsdecode(p) if isinstance(p, bytes) else p
    return os.path.abspath(p) if isinstance(p, str) else None


def writing(wmode, flags):
    if isinstance(wmode, str):
        return bool(set(wmode) & set("wax+"))
    return isinstance(flags, int) and bool(flags & WRITE_FLAGS)


def policy(mode, event, args, root=""):
    """None where TZ-77 section 2 allows the event in a mode of the Kalshi host's; otherwise the reason it is refused:
    no write anywhere, no other unit's file, KM1's credentials in the two modes that sign alone, Kalshi's name alone
    looked up, and the processes each mode names. The capture host's modes are TZ-56a's hook's to govern. Pure."""
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event == "socket.__new__":
        return None if mode in NET and len(args) > 1 and args[1] == socket.AF_INET else "a socket in mode %s" % mode
    if event == "socket.getaddrinfo":
        host = args[0].decode("ascii", "replace") if isinstance(args[0], bytes) else args[0]
        return None if mode in NET and host == K_HOST else "a lookup of %r in mode %s" % (host, mode)
    if event == "urllib.Request":
        return "a request by urllib in mode %s" % mode
    if event in CHANGES:
        return "%s in mode %s" % (event, mode)
    p = path_of(args[0]) if args else None
    if p is None or p == os.devnull:
        return None
    if any(under(p, root + o) for o in OTHERS):
        return "another unit's or a credential's path in mode %s" % mode
    if under(p, root + ETC) and mode not in NET:
        return "KM1's credentials in mode %s" % mode
    if event == "open" and writing(args[1] if len(args) > 1 else None, args[2] if len(args) > 2 else None):
        return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] not in KALSHI:
        return
    why = policy(MODE[0], event, args, ROOT[0])
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers -------------------------------------------------------------------------------------------------

LOG = [sys.stdout]                        # records' standard output is its stream: its log goes to standard error


def out(msg):
    LOG[0].write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    LOG[0].flush()


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(float(t)))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def tail_of(path, lines, most=1 << 16):
    """The last `lines` lines of a file, from its last `most` bytes."""
    with open(path, "rb") as fh:
        fh.seek(0, os.SEEK_END)
        fh.seek(max(0, fh.tell() - most))
        return fh.read().decode("utf-8", "replace").split("\n")[:-1][-lines:]


def run(argv, timeout=60):
    cp = subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def cut(text):
    """A text with every UUID cut to its first eight characters and every form a secret or an address takes masked.
    Pure."""
    text = UUID_RE.sub(lambda m: m.group(0)[:8] + "...", text)
    for label, pat in FORMS:
        text = pat.sub("<%s>" % label, text)
    return text


def load_file(path, sha, name):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(name)
    mod.__file__ = path
    sys.modules[name] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


def is_kalshi_host():
    return os.path.isdir("/etc/kalshi-bot") and not os.path.exists("/var/lib/btc-recorder")


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024


def money(x, places=4):
    """A dollar figure for print, signed; every comparison is made on the exact Fraction."""
    n = round(abs(x) * 10 ** places)
    return "%s%d.%0*d" % ("-" if x < 0 and n else "+", n // 10 ** places, places, n % 10 ** places)


def plain(x, places=4):
    return money(abs(x), places)[1:]


def exact(x):
    """A Fraction as its exact text: a decimal number of at most six decimals, else the fraction itself. Pure."""
    n = x * 10 ** 6
    if n.denominator != 1:
        return str(x)
    s = "%s%d.%06d" % ("-" if n < 0 else "", abs(n) // 10 ** 6, abs(n) % 10 ** 6)
    return s.rstrip("0").rstrip(".")

# ---- why: KM1's stop and its host, read ------------------------------------------------------------------------------


def class_of(stop, props):
    """TZ-77 section 1.4's table: FINAL, the stop KM1's own measurement made; CLEAR, one that a start may follow; READ,
    one the Architect reads first - an order, a fill or a settlement not KM1's, a fill that took liquidity, or any
    other ground; RUNNING, no stop record and systemd running KM1; with no stop record and KM1 not running, CLEAR.
    Pure."""
    if stop is not None:
        r = stop.get("reason")
        return "FINAL" if r in FINAL else "CLEAR" if r in CLEAR else "READ"
    return "RUNNING" if props.get("ActiveState") in ("active", "activating", "reloading") else "CLEAR"


def unit_props():
    rc, so, _se = run(["systemctl", "show", UNIT, "-p", "ActiveState", "-p", "SubState", "-p", "Result", "-p",
                       "ExecMainStatus", "-p", "NRestarts", "-p", "MainPID", "-p", "UnitFileState", "-p",
                       "ExecMainStartTimestamp", "-p", "ExecMainExitTimestamp", "-p", "MemoryPeak"])
    assert rc == 0, "systemctl show: exit %s" % rc
    return dict(ln.split("=", 1) for ln in so.splitlines() if "=" in ln)


def load_json(path):
    text = read_text(path)
    return json.loads(text) if text else None


def meminfo():
    text = read_text(ROOT[0] + "/proc/meminfo", "")
    return {m.group(1): int(m.group(2)) * 1024 for m in re.finditer(r"^(\w+):\s+(\d+) kB$", text, re.M)}


STATVFS = [os.statvfs]                    # the self-test's own in its place


def free_bytes():
    st = STATVFS[0](ROOT[0] or "/")
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def journal_days(var):
    d = var + "/journal"
    return sorted(n for n in os.listdir(d) if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl", n))


def mode_why():
    """KM1's stop and its host, each fact under a guard of its own: one the host does not yield is named and the read
    goes on (CANON PART VI, its eighth rule)."""
    r, unread = ROOT[0], []

    def fact(name, fn):
        try:
            return fn()
        except Exception as exc:
            unread.append(name)
            out("WHY unread %s: %s: %s" % (name, type(exc).__name__, cut(str(exc))[:200]))
            return None

    stop = fact("the stop record", lambda: load_json(r + VAR + "/stop.json"))
    props = fact("the unit", unit_props) or {}
    out("WHY the stop record: %s" % (cut(json.dumps(stop, sort_keys=True, ensure_ascii=False)) if stop else "none"))
    if stop and isinstance(stop.get("t"), (int, float)):
        out("WHY stopped at %s" % utc(stop["t"]))
    out("WHY the unit: %s" % " ".join("%s=%s" % kv for kv in sorted(props.items())))
    out("WHY the stop history: %s" % (fact("the stop history", lambda: " ".join(sorted(
        os.listdir(r + VAR + "/stops")))) or "none"))
    st = fact("the state", lambda: load_json(r + VAR + "/state.json")) or {}
    out("WHY the state: %s" % json.dumps({k: st.get(k) for k in (
        "start_ts", "b0", "ceil", "scans", "reading", "hold", "cash", "cash_t", "attest_exp", "attest_read",
        "attest_src", "digest_mark", "fills_ts", "settles_ts")}, sort_keys=True))
    out("WHY its files: %s" % (fact("its files", lambda: " ".join("%s:%d" % (
        os.path.relpath(os.path.join(d, n), r + VAR), os.path.getsize(os.path.join(d, n)))
        for d, _s, ns in sorted(os.walk(r + VAR)) for n in sorted(ns))) or "unread"))

    def journal():
        days, last = journal_days(r + VAR), []
        for n in days:
            c = collections.Counter()
            with open(r + VAR + "/journal/" + n, encoding="utf-8", errors="replace") as fh:
                for ln in fh:
                    m = re.search(r'"k":"([a-z_]+)"', ln)
                    k = m.group(1) if m else "unread"
                    c[k] += 1
                    if k in ("start", "stop", "term", "hold", "unhold", "error", "reading"):
                        last.append(cut(ln.strip())[:600])
            out("WHY the journal of %s: %s" % (n[:10], " ".join("%s:%d" % kv for kv in sorted(c.items()))))
        for ln in last[-60:]:
            out("WHY event: %s" % ln)
        for ln in tail_of(r + VAR + "/journal/" + days[-1], 40):
            out("WHY the journal's end: %s" % cut(ln)[:400])
    fact("the journal", journal)
    for ln in fact("the service log", lambda: tail_of(r + VAR + "/service.log", 40)) or []:
        out("WHY the log's end: %s" % cut(ln)[:400])
    for ln in (fact("systemd's lines of KM1", lambda: run(["journalctl", "-u", UNIT, "-o", "short-iso", "-n", "40",
                                                           "-q", "--no-pager"])[1]) or "").splitlines():
        out("WHY systemd: %s" % cut(ln)[:300])
    oom = fact("the kernel's lines", lambda: run(["journalctl", "-k", "-o", "short-iso", "-q", "--no-pager"],
                                                 timeout=300)[1]) or ""
    oom = [ln for ln in oom.splitlines() if "Out of memory" in ln or "oom-kill" in ln]
    out("WHY the kernel out of memory: %d lines%s" % (len(oom), "".join("; " + cut(ln)[:200] for ln in oom[-3:])))
    mem, (size, avail) = fact("the memory", meminfo) or {}, fact("the room", free_bytes) or (0, 0)
    out("WHY `/`: %d bytes, %d available; KM1 holds below %d; a start needs %d" % (size, avail, KM1_DISK_FLOOR,
                                                                                        ROOM))
    out("WHY the memory: %s" % " ".join("%s=%s" % (k, mem.get(k)) for k in ("MemTotal", "MemAvailable", "SwapTotal",
                                                                           "SwapFree")))
    boot = re.search(r"^btime (\d+)$", read_text(r + "/proc/stat", ""), re.M)
    out("WHY booted %s" % (utc(int(boot.group(1))) if boot else "unread"))

    def largest():
        rows = [ln.split("\t", 1) for ln in run(["du", "-x", "-B1", "-d", "3", r or "/"], timeout=900)[1].splitlines()]
        rows = sorted(((int(a), p) for a, p in rows if a.isdigit()), reverse=True)
        for a, p in [x for x in rows if x[0] >= 100000000][:30]:
            out("WHY room taken: %14d %s" % (a, p))
    fact("the largest directories", largest)
    for ln in (fact("Docker's room", lambda: run(["docker", "system", "df", "--format",
                                                  "{{.Type}}: {{.Size}}, {{.Reclaimable}} to free"])[1]) or
               "").splitlines():
        out("WHY Docker: %s" % ln[:200])
    at = fact("the attestation's record", lambda: load_json(r + ATTEST)) or {}
    out("WHY the attestation: %s" % json.dumps({k: at.get(k) for k in ("http", "keys", "exp", "t")}, sort_keys=True))
    if isinstance(at.get("exp"), (int, float)):
        out("WHY the attestation ends %s" % utc(at["exp"]))

    def studio():
        t72 = load_file(os.path.join(HERE, T72_NAME), T72_SHA256, "tz72")
        t72.MODE[0] = "studio"
        try:
            lines, _rc = t72.studio_report(t72.studio_facts(root=r or "/"))
        finally:
            t72.MODE[0] = None
        for ln in lines:
            out(ln)
    fact("G-STUDIO", studio)
    cls = class_of(stop, props)
    out("G-WHY %s: class %s; %s" % ("READ" if not {"the stop record", "the unit"} & set(unread) else "UNREAD", cls,
                                    "nothing unread" if not unread else "unread: " + ", ".join(unread)))
    return 0 if not {"the stop record", "the unit"} & set(unread) else 4

# ---- KM1's own code over Kalshi's records, unable to write, to send or to order ------------------------------------


class GetOnly:
    """KM1's client of Kalshi with every request but a GET refused, its last answer that was no 200 kept in words."""

    def __init__(self, k):
        self.k, self.n, self.last = k, 0, "none"

    def call(self, method, path, query=None, body=None):
        assert method == "GET" and body is None, "refused: %s %s, a request other than a read" % (method, path)
        self.n += 1
        r = self.k.call(method, path, query=query)
        if r.status != 200:
            self.last = cut("%s: HTTP %s %s" % (path, r.status, json.dumps(r.doc) if r.doc else r.err))[:300]
        return r


class Quiet:
    """KM1's journal with no file: its events kept in memory, counted."""

    def __init__(self):
        self.kinds = collections.Counter()

    def write(self, kind, **_fields):
        self.kinds[kind] += 1


def reader_class(km1):
    class Reader(km1.Unit):
        """KM1's unit over its own records: every order's line, state, report, order, cancel, hold and stop of it
        kept in memory or refused."""

        def note(self, coid, **fields):
            self.orders.setdefault(coid, {}).update(dict(fields, coid=coid))
            if fields.get("key"):
                self.idx[fields["key"]][coid] = None

        def save(self):
            return None

        save_series = save

        def report(self, text, silent=False):
            return True

        def hold(self, reason, detail="", said=""):
            raise km1.Wait(reason, detail)

        def refuse(self, *_a, **_k):
            raise AssertionError("refused: an order, a cancel or a stop by a reader")

        place = cancel = stop = shutdown = scan_pass = book_cycle = step = turn = begin = idle = run = refuse

    return Reader


def load_km1(svc):
    """KM1's code and the files it loads, each at its SHA-256, the code executed from the bytes read."""
    return load_version(svc, KM1_FILES, "km1_bot")


def load_version(svc, files, name):
    for n, sha in sorted(files.items()):
        got = sha256_file(os.path.join(svc, n))
        assert got == sha, "BLOCKED: %s/%s sha256 %s, required %s" % (svc, n, got, sha)
    return load_file(os.path.join(svc, "km1-bot.py"), files["km1-bot.py"], name)


@contextlib.contextmanager
def km1_ready(km1, paths):
    """KM1's own hook beside this file's, under its mode `ready`: its two hosts' names alone, no write, no process."""
    was = km1.MODE[0], km1.HOOK_PATHS[0]
    km1.MODE[0], km1.HOOK_PATHS[0] = "ready", paths
    try:
        yield
    finally:
        km1.MODE[0], km1.HOOK_PATHS[0] = was


def open_reader(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    _K, T, k, _tg = km1.open_venue(paths, transport=transport, need_tg=False)
    return reader_class(km1)(paths, GetOnly(k), None, T, clock=clock, sleep=sleep, journal=Quiet()), T


def dry_holds(rec):
    """Whether a dry run stands: no stop of KM1's own code, nothing apart, the cash reconciled at the last pass, the
    clock held, no order resting and no hold of KM1's left. Pure."""
    return (rec["stop"] is None and not rec["apart"] and rec["cash reconciled"] is True and not rec["clock strikes"] and
            not rec["resting"] and rec["hold"] is None)


def dry_run(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    """KM1's own start and CYCLES passes of its own ledger over Kalshi's records now: (the reader, T, what it read).
    It stands where KM1's code raised no stop and no hold, every record of Kalshi's agreed with every other and with
    KM1's but where its own lag explains it (confirm), the cash reconciled at the last pass, the clock held and no
    order of subaccount 1 rests."""
    u, T = open_reader(km1, paths, transport, clock, sleep)
    said = None
    try:
        u.load_venue()
        for n in range(CYCLES):
            if n:
                sleep(CYCLE_GAP_S)
            u.ledger_cycle()
    except (km1.Stop, km1.Wait) as s:
        said = "%s: %s" % (s.reason, cut(str(s.detail)))
    except AssertionError as exc:
        said = "an assert of KM1's: %s" % cut(str(exc))
    ok, diff = u.R.recon_reading(u.balance, u.b0(), u.led(), len(u.fills) + len(u.settles))
    rec = {"stop": said, "apart": sorted(w for w, (_since, lag) in u.mismatch.items() if not lag),
           "lagging": sorted(u.lag), "with no record": sum(1 for o in u.orders.values() if o.get("status") == "gone"),
           "cash less KM1's money": None if diff is None else str(diff),
           "cash reconciled": ok is True or ok is False and u.owes(diff),
           "clock strikes": u.strikes["clock"], "resting": len(u.resting),
           "hold": u.st.get("hold"), "reading": (u.st.get("reading") or {}).get("verdict"), "requests": u.k.n,
           "fills": len(u.fills), "settlements": len(u.settles)}
    rec["holds"] = dry_holds(rec)
    return u, T, rec

# ---- KM1's trades and its results ------------------------------------------------------------------------------------

CSV = "day,ticker,category,side,contracts,price,cost,first_fill,settled,result,revenue,profit"


def trades_of(u):
    """KM1's positions by its own ledger (positions_held), each with its category, its first fill and its market's
    result: dicts, the settled first in the order they settled, then the open by day."""
    cats = {o["ticker"]: o.get("category") for o in u.orders.values() if o.get("ticker")}
    first = {}
    for f in u.fills.values():
        first[f["ticker"]] = min(f["t"], first.get(f["ticker"], f["t"]))
    rows = [dict(p, category=cats.get(p["ticker"]) or "-", first=first[p["ticker"]],
                 result=(u.settles.get(p["ticker"]) or {}).get("result")) for p in u.positions_held()]
    return sorted(rows, key=lambda p: (p["settled"] is None, p["settled"] or 0, p["day"], p["ticker"]))


def csv_line(p):
    done = p["settled"] is not None
    return ",".join([p["day"], p["ticker"], p["category"].replace(",", " "), str(p["side"]), exact(p["count"]),
                     "%.6f" % float(p["price"]), exact(p["cost"]), utc(p["first"]), utc(p["settled"]) if done else "",
                     str(p["result"]) if done else "", exact(p["revenue"]) if done else "",
                     exact(p["revenue"] - p["cost"]) if done else ""])


def band(p):
    return "0.80-0.85" if p < Fr(17, 20) else "0.85-0.90" if p < Fr(9, 10) else "0.90-0.95"


def result_line(label, rows):
    n, won = len(rows), sum(1 for p in rows if p["revenue"] > p["cost"])
    c, cost = sum((p["count"] for p in rows), Fr(0)), sum((p["cost"] for p in rows), Fr(0))
    r = sum((p["revenue"] - p["cost"] for p in rows), Fr(0))
    return "RESULT %s: settled %d, won %d, lost %d; contracts %s; cost %s; result %s USD%s" % (
        label, n, won, n - won, plain(c, 2), plain(cost), money(r), "; %s cents a contract; won %s%%, needed %s%%" % (
            money(r / c * 100, 3), plain(Fr(100 * won, n), 2), plain(cost / c * 100, 2)) if c else "")


def results(km1, u, T, now):
    """KM1's results from Kalshi's records through KM1's own ledger, and its reading at every 100th unit made again
    from them."""
    R, rows = km1.k2(), trades_of(u)
    done = [p for p in rows if p["settled"] is not None]
    lines = [result_line("all", done)]
    for label, key in (("settled on", lambda p: utc(p["settled"])[:10]), ("price", lambda p: band(p["price"])),
                       ("category", lambda p: p["category"])):
        groups = collections.defaultdict(list)
        for p in done:
            groups[key(p)].append(p)
        lines += [result_line("%s %s" % (label, g), groups[g]) for g in sorted(groups)]
    held = [p for p in rows if p["settled"] is None]
    led = u.led()
    lines.append("RESULT not settled: %d positions, contracts %s, cost %s USD" % (
        len(held), plain(sum((p["count"] for p in held), Fr(0)), 2), plain(sum((p["cost"] for p in held), Fr(0)))))
    lines.append("RESULT the cash of subaccount 1 %s; KM1's start %s less out %s plus back %s; fees %s; fills %d, "
                 "settlements %d" % ("unread" if u.balance is None else plain(u.balance), plain(u.b0()),
                                     plain(led["out"]), plain(led["back"]),
                                     plain(sum((f["fee"] for f in u.fills.values()), Fr(0))), len(u.fills),
                                     len(u.settles)))
    ys = [x[3] for x in R.units_of(u.positions_held(), now)]
    lines.append("READING KM1's own record: %s" % json.dumps(u.st.get("reading"), sort_keys=True))
    for n in range(km1.CHECK_EVERY, len(ys) + 1, km1.CHECK_EVERY):
        le, ln, verdict = R.check_reading(T, ys, n)
        lines.append("READING at %d units from Kalshi's records: EARN %.3f, NO EARN %.3f, threshold %.3f: %s" % (
            n, le, ln, T.threshold(), verdict))
    mean = sum(ys, Fr(0)) / len(ys) if ys else Fr(0)
    lines.append("READING units final %d; their mean %s cents a contract" % (len(ys), money(mean * 100, 3)))
    return rows, lines

# ---- records: one stream, its lines scrubbed, each file held to its own trailer ------------------------------------


class Scrub:
    """A line with every UUID cut and every secret of KM1's, and every form one takes, masked and counted."""

    def __init__(self, secrets):
        assert all(secrets.values()), "a secret of KM1's is empty"
        self.secrets, self.counts = secrets, collections.Counter()

    def line(self, raw):
        text = raw.decode("utf-8", "replace")
        text, n = UUID_RE.subn(lambda m: m.group(0)[:8] + "...", text)
        self.counts["uuids cut"] += n
        for label, value in self.secrets.items():
            pat = r"(?<![0-9])%s(?![0-9])" if label == "chat-id" else "%s"
            text, n = re.subn(pat % re.escape(value), "<%s>" % label, text)
            self.counts[label] += n
        for label, pat in FORMS:
            text, n = pat.subn("<%s>" % label, text)
            self.counts[label] += n
        return text.encode("utf-8")


class Stream:
    """Files one after another in one gzip stream: a line of the stream's own names each, another closes it with its
    lines, its bytes and its SHA-256 as written."""

    def __init__(self, raw):
        self.raw, self.z, self.files = raw, zlib.compressobj(6, zlib.DEFLATED, 31), 0

    def put(self, data):
        c = self.z.compress(data)
        if c:
            self.raw.write(c)

    def mark(self, kind, doc):
        self.put(MARK + kind.encode() + b" " + json.dumps(doc, sort_keys=True).encode("utf-8") + b"\n")

    def file(self, name, lines):
        self.mark("FILE", {"name": name})
        h, n, size, last = hashlib.sha256(), 0, 0, b"\n"
        for ln in lines:
            assert not ln.startswith(MARK), "%s holds the stream's own mark" % name
            self.put(ln)
            h.update(ln)
            n, size, last = n + 1, size + len(ln), ln[-1:]
        if last != b"\n":
            self.put(b"\n")
        doc = {"name": name, "lines": n, "bytes": size, "sha256": h.hexdigest(), "whole": last == b"\n"}
        self.mark("END", doc)
        self.files += 1
        return doc

    def close(self):
        self.mark("DONE", {"files": self.files})
        self.raw.write(self.z.flush())
        self.raw.flush()


def file_lines(path, scrub):
    with open(path, "rb") as fh:
        for ln in fh:
            yield scrub.line(ln)


def row_lines(rows, scrub):
    for x in rows:
        yield scrub.line((json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode())


def record_files(var):
    keep, left = [], []
    for d, sub, names in os.walk(var):
        sub.sort()
        for n in sorted(names):
            p = os.path.join(d, n)
            rel = os.path.relpath(p, var)
            (keep if RECORD_NAMES.fullmatch(rel) and not os.path.islink(p) else left).append(rel)
    return sorted(keep), sorted(left)


def records_flow(km1, paths, raw, transport=None, clock=time.time, sleep=time.sleep):
    """KM1's record files, Kalshi's own rows of subaccount 1 and KM1's trades, in one stream; its results in the log.
    Nothing is asked of Kalshi but what KM1 reads of its own account. Where Kalshi's rows do not read, KM1's own files
    leave all the same, the stream closed whole, and the exit is 4."""
    secrets = {n: (read_text(paths.etc + "/" + n, "") or "").strip() for n in ("telegram-token", "chat-id", "key-id")}
    scrub, st = Scrub(secrets), Stream(raw)
    keep, left = record_files(paths.var)
    for rel in keep:
        doc = st.file("km1--" + rel.replace("/", "--"), file_lines(os.path.join(paths.var, rel), scrub))
        out("RECORD %s: %d lines, %d bytes, sha256 %s" % (doc["name"], doc["lines"], doc["bytes"], doc["sha256"]))
    for rel in left:
        out("LEFT %s: not a record of KM1's" % cut(rel))
    u = None
    try:
        u, T = open_reader(km1, paths, transport, clock, sleep)
        venue_files(km1, u, st, scrub)
        for ln in stopped_order(km1, u):
            out(ln)
    except (km1.Stop, km1.Wait, AssertionError) as exc:
        st.close()
        out("G-STREAM FAIL: Kalshi's rows did not read: %s; the last answer that was no 200 %s; KM1's own files sent, "
            "%d in all" % (cut(str(getattr(exc, "detail", exc))), u.k.last if u else "none", st.files))
        return 4
    said = None
    try:
        u.load_venue()
        u.reconcile()
    except (km1.Stop, km1.Wait) as s:     # what KM1's own code makes of them: its trades as far as it read
        said = "%s: %s" % (s.reason, cut(str(s.detail)))
    out("LEDGER KM1's own code over them: %s" % (said or "no stop"))
    rows, lines = results(km1, u, T, clock())
    doc = st.file("km1--trades.csv", (scrub.line((ln + "\n").encode()) for ln in [CSV] + [csv_line(p) for p in rows]))
    out("TRADES %s: %d lines, %d bytes, sha256 %s" % (doc["name"], doc["lines"], doc["bytes"], doc["sha256"]))
    for ln in lines:
        out(ln)
    st.close()
    out("SCRUBBED %s" % " ".join("%s:%d" % kv for kv in sorted(scrub.counts.items())))
    out("G-STREAM PASS: %d files; %d requests, every one a read" % (st.files, u.k.n))
    return 0


def stopped_order(km1, u):
    """The order KM1's stop names, as Kalshi lists its record now: a line each, its identifier cut."""
    m = re.search(r"the record of (\S+)'s order ([0-9a-f]{8})", str((load_json(u.paths.stop) or {}).get("detail")))
    if not m:
        return ["STOPPED ORDER none named by the stop"]
    rows = u.pages("/portfolio/orders", {"ticker": m.group(1), "limit": 100, "subaccount": km1.SUB}, "orders")
    found = [x for x in rows or [] if str(x.get("order_id")).startswith(m.group(2))]
    return ["STOPPED ORDER %s on %s: %s" % (m.group(2), m.group(1), cut(json.dumps({k: x.get(k) for k in (
        "status", "fill_count_fp", "initial_count_fp", "created_time", "last_update_time", "expiration_time")},
        sort_keys=True))) for x in found] or ["STOPPED ORDER %s on %s: not listed by Kalshi; orders of its market "
                                              "%s" % (m.group(2), m.group(1), "unread" if rows is None else len(rows))]


def venue_files(km1, u, st, scrub):
    """Kalshi's own rows of subaccount 1 since KM1's start, each listing whole, a file of the stream each."""
    start = u.st["start_ts"] - 60
    for name, path, query, key in (
            ("fills", "/portfolio/fills", {"min_ts": start, "limit": 1000, "subaccount": km1.SUB}, "fills"),
            ("settlements", "/portfolio/settlements", {"min_ts": start, "limit": 1000, "subaccount": km1.SUB},
             "settlements"),
            ("positions", "/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": km1.SUB},
             "market_positions"),
            ("resting", "/portfolio/orders", {"status": "resting", "limit": 100, "subaccount": km1.SUB}, "orders")):
        rows = u.pages(path, query, key)
        assert rows is not None, "Kalshi's %s of subaccount %d did not read" % (name, km1.SUB)
        doc = st.file("venue--%s.jsonl" % name, row_lines(rows, scrub))
        out("VENUE %s: %d rows, %d bytes, sha256 %s" % (name, doc["lines"], doc["bytes"], doc["sha256"]))


def unpack_flow(src, dest):
    """The stream split into its files under `dest`, each against its own trailer, the last line the stream's own;
    then no form of a secret, of an address or of a whole UUID in any of them. (ok, docs, counts)."""
    os.mkdir(dest)
    docs, counts, cur, fh, held, done = [], collections.Counter(), None, None, None, None
    h, n, size = hashlib.sha256(), 0, 0
    with gzip.open(src, "rb") as gz:
        for ln in gz:
            assert done is None, "a line after the stream's end"
            if not ln.startswith(MARK):
                assert fh is not None, "a line outside a file"
                if held is not None:
                    fh.write(held)
                    h.update(held)
                held = ln
                n, size = n + 1, size + len(ln)
                text = ln.decode("utf-8")
                for label, pat in FORMS + (("a whole UUID", UUID_RE),):
                    counts[label] += len(pat.findall(text))
                continue
            kind, doc = ln[1:].split(b" ", 1)
            doc = json.loads(doc)
            if kind == b"FILE":
                assert fh is None and re.fullmatch(r"(km1|venue)--[A-Za-z0-9._-]+", doc["name"]), doc
                cur, h, n, size, held = doc["name"], hashlib.sha256(), 0, 0, None
                fh = open(os.path.join(dest, cur), "xb")
            elif kind == b"END":
                if held is not None:
                    held = held if doc["whole"] else held[:-1]
                    size -= 0 if doc["whole"] else 1
                    fh.write(held)
                    h.update(held)
                fh.close()
                got = {"name": cur, "lines": n, "bytes": size, "sha256": h.hexdigest(), "whole": doc["whole"]}
                assert got == doc, "%s as unpacked %s, as sent %s" % (cur, got, doc)
                docs.append(doc)
                fh = held = None
            else:
                assert kind == b"DONE" and fh is None, kind
                done = doc["files"]
    assert done == len(docs), "the stream ended after %d files, %s said" % (len(docs), done)
    names = {d["name"] for d in docs}
    return set(NEED) <= names and not sum(counts.values()), docs, counts


def mode_unpack(src):
    ok, docs, counts = unpack_flow(src, RECORDS)
    for d in docs:
        out("UNPACKED %s: %d lines, %d bytes, sha256 %s" % (d["name"], d["lines"], d["bytes"], d["sha256"]))
    for label, n in sorted(counts.items()):
        out("COUNT %s: %d" % (label, n))
    out("G-RECORDS %s: %d files, each as sent; %d of %d needed; forms found %d" % (
        "PASS" if ok else "FAIL", len(docs), len(set(NEED) & {d["name"] for d in docs}), len(NEED),
        sum(counts.values())))
    return 0 if ok else 4

# ---- decide: the table and the checks ------------------------------------------------------------------------------


def decide_checks(cls, stop, props, files, same_unit, proved, avail, mem, dry):
    """TZ-77 section 1.4's checks, every one needed for a start. Pure."""
    return {"D1 the table allows a start: class %s, the stop %s" % (cls, (stop or {}).get("reason")): cls == "CLEAR",
            "D2 KM1's third version, its files and its unit file as TZ-72 installed them, the unit enabled, its prove "
            "on record": files == WAS_FILES and same_unit and props.get("UnitFileState") == "enabled" and proved,
            "D3 the fourth version's own start and ledger, run dry on Kalshi's records now: no stop, nothing apart "
            "but by Kalshi's lag, the cash reconciled, no order resting": dry is not None and dry["holds"],
            "D4 its reading not NO EARN": dry is not None and dry["reading"] in ("UNDECIDABLE", "EARN"),
            "D5 `/` at least %d bytes available: %d" % (ROOM, avail): avail >= ROOM,
            "D6 MemAvailable at least %d bytes: %d" % (MEM_FLOOR, mem): mem >= MEM_FLOOR}


def decide_flow(km1, paths, transport=None, clock=time.time, sleep=time.sleep):
    r = ROOT[0]
    stop, props = load_json(paths.stop), unit_props()
    cls = class_of(stop, props)
    if cls == "RUNNING":
        out("DECIDE RUNNING: no stop record, the unit %s" % props.get("ActiveState"))
        return 6
    files = {n: sha256_file(os.path.join(paths.svc, n)) for n in KM1_FILES}
    same = read_text(r + UNIT_FILE) == read_text(os.path.join(paths.svc, UNIT))
    proved = km1.k2().proved(paths, WAS_FILES["km1-bot.py"]) is not None
    dry = None
    with km1_ready(km1, paths):
        for n in range(1, TRIES + 1):
            if cls != "CLEAR":
                break
            _u, _T, dry = dry_run(km1, paths, transport, clock, sleep)
            out("DRY RUN %d of %d at most: %s" % (n, TRIES, json.dumps(dry, sort_keys=True, default=str)))
            if dry["holds"] or dry["reading"] == "NO EARN" or n == TRIES:
                break
            sleep(TRY_GAP_S)
    checks = decide_checks(cls, stop, props, files, same, proved, free_bytes()[1], meminfo().get("MemAvailable", 0),
                           dry)
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    bad = [c.split(" ", 1)[0] for c, v in checks.items() if not v]
    out("DECIDE %s" % ("START: %d of %d" % (len(checks), len(checks)) if not bad else "HOLD: %s" % " ".join(bad)))
    return 0 if not bad else 5

# ---- live: KM1 since its start ---------------------------------------------------------------------------------------


def events_since(var, since):
    """KM1's journal's events at or after `since`: their dicts, from the day files that can hold one."""
    found = []
    for n in journal_days(var):
        if n[:10] >= utc(since)[:10]:
            with open(var + "/journal/" + n, encoding="utf-8") as fh:
                found += [e for e in (json.loads(ln) for ln in fh if ln.endswith("\n")) if e.get("t", 0) >= since]
    return found


def live_checks(props, stop, events):
    c = collections.Counter(e.get("k") for e in events)
    scans = [e for e in events if e.get("k") == "scan" and e.get("complete") is True]
    live = sum(1 for e in events if e.get("k") == "result" and e.get("status") == "live")
    checks = {"L1 the unit active and running": props.get("ActiveState") == "active" and
              props.get("SubState") == "running",
              "L2 no stop record": stop is None,
              "L3 one start since, the fourth version's, no error, no stop: starts %d, errors %d" % (
                  c["start"], c["error"]): [e.get("code_sha256") for e in events if e.get("k") == "start"] == [
                      KM1_FILES["km1-bot.py"]] and c["error"] == c["stop"] == 0,
              "L4 at least %d complete passes of the scan: %d" % (SCANS, len(scans)): len(scans) >= SCANS,
              "L5 bids placed and resting since: %d" % live: live > 0}
    return checks, c


def mode_live(since):
    r = ROOT[0]
    props, stop = unit_props(), load_json(r + VAR + "/stop.json")
    events = events_since(r + VAR, int(since))
    checks, c = live_checks(props, stop, events)
    out("LIVE the unit: %s" % " ".join("%s=%s" % kv for kv in sorted(props.items())))
    out("LIVE events since %s: %s" % (utc(int(since)), " ".join("%s:%d" % kv for kv in sorted(c.items()))))
    for e in events:
        if e.get("k") in ("start", "hold", "unhold", "stop", "error", "reading", "norecord", "command"):
            out("LIVE event: %s" % cut(json.dumps(e, sort_keys=True, ensure_ascii=False))[:600])
    out("LIVE `/` %d bytes available; MemAvailable %s" % (free_bytes()[1], meminfo().get("MemAvailable")))
    for name, v in checks.items():
        out("%s %s" % (name, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("G-LIVE %s: %d of %d" % ("PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return 0 if ok else 4

# ---- the capture host: TZ-56a's instrument pointed at this TZ, and the Release's set --------------------------------

K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RELEASE_DIR": RELEASE_DIR, "RELEASE_SET": RELEASE_SET, "RELEASE_NOTES": RELEASE_NOTES,
          "VERIFY_FILE": VERIFY_FILE, "BRANCH": BRANCH, "TAG": TAG, "UA": UA,
          "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": MAP_REVISION, "MAP_ROWS": MAP_ROWS, "NUMBER": NUMBER, "OWN_TZ": OWN_TZ,
          "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR, "DISK_GATE": DISK_GATE}


def capture():
    """TZ-56a's instrument from its committed bytes, its paths and its identity this TZ's."""
    k0 = load_file(os.path.join(HERE, K0_NAME), K0_SHA256, "tz56")
    for name, value in K0_SET.items():
        setattr(k0, name, value)
    return k0


def release_assets(k0, records, dest):
    """Every unpacked file as one gzip member under `dest`: the Release's assets, their bytes and SHA-256. A file that
    holds a form of a secret, of an address or of a whole UUID stops the pack before any is made."""
    names, forms = sorted(os.listdir(records)), FORMS + (("a whole UUID", UUID_RE),)
    for name in names:
        with open(os.path.join(records, name), encoding="utf-8") as fh:
            n = sum(len(pat.findall(ln)) for ln in fh for _label, pat in forms)
        assert not n, "%s holds %d forms of a secret, of an address or of a whole UUID: not packed" % (name, n)
    os.makedirs(dest, exist_ok=True)
    assets = []
    for name in names:
        path = os.path.join(dest, name + ".gz")
        k0.gz_file_once(os.path.join(records, name), path)
        assets.append({"asset": name + ".gz", "bytes": os.path.getsize(path), "sha256": sha256_file(path)})
    return assets


def mode_pack(k0):
    st, wt = k0.load_state(), K0_SET["WT"]
    commit = k0.git("rev-parse", "HEAD", tree=wt)
    remote = [ln.split("\t")[0] for ln in k0.git("ls-remote", "origin", "refs/heads/" + BRANCH,
                                                 tree=k0.PRIMARY).split("\n") if "\t" in ln]
    assert remote == [commit], "BLOCKED: the branch's commit %s is not on origin: %s" % (commit, remote)
    assets = release_assets(k0, RECORDS, RELEASE_DIR)
    for a in assets:
        out("asset %-40s %11d bytes sha256 %s" % (a["asset"], a["bytes"], a["sha256"]))
    doc = {"tag": TAG, "commit": commit, "repo": k0.REPO, "assets": assets, "assets_n": len(assets),
           "bytes_total": sum(a["bytes"] for a in assets)}
    k0.write_once(RELEASE_SET, json.dumps(doc, sort_keys=True, indent=1).encode("utf-8") + b"\n")
    k0.write_once(RELEASE_NOTES, (
        "TZ-77: KM1's records on the Kalshi host as its stop left them - its state, orders, series, prove and stop "
        "records, journal and service log - and Kalshi's own rows of subaccount 1 since KM1's start: fills, "
        "settlements, positions and resting orders; and KM1's trades, km1--trades.csv, made of them by KM1's own "
        "ledger. Every UUID is cut to its first eight characters; no file holds a token, a chat's id, a Key ID or an "
        "address. Specification: CryptoTZ/TZ-77-km1-v4.md; instrument: research/tz77-km1-v4.py at %s; the unit that "
        "made them: engine/km1-bot.py, its third version, 83ad1562.\n" % commit).encode("utf-8"))
    st["pack"] = {"set_sha256": sha256_file(RELEASE_SET), "commit": commit, "assets_n": len(assets),
                  "bytes_total": doc["bytes_total"]}
    k0.save_state(st)
    out("PACK: %d assets, %d bytes, at commit %s; set sha256 %s" % (len(assets), doc["bytes_total"], commit,
                                                                    st["pack"]["set_sha256"]))
    return 0

# ---- the self-test: literals, and KM1's own code and stand-in of Kalshi on a tree of its own -----------------------


class World:
    """A Kalshi host under a root of its own: KM1's tree as its third version, `was`, writes it, over the stand-in of
    Kalshi and Telegram of the fourth, `km1` (KFake), the host's processes stood in by scripts on PATH."""

    def __init__(self, was, km1, svc, root, now=1796100000, markets=4):
        self.was, self.km1, self.svc, self.root, self.clk = was, km1, svc, root, km1.Clock(now)
        K, T, R = was.frozen(svc)
        self.K, self.T, self.R = K, T, R
        self.paths = km1.Paths(etc=root + ETC, var=root + VAR, svc=svc, attest=root + ATTEST)
        for d in (self.paths.etc, self.paths.var, root + "/proc", root + "/etc/systemd/system", root + "/bin",
                  os.path.dirname(root + ATTEST)):
            os.makedirs(d)
        seed, self.kid = hashlib.sha256(b"tz77").digest(), "cad5ba43-0000-4000-8000-000000000001"
        R.write_private(self.paths.key, K.pem("PRIVATE KEY", K.PKCS8_PREFIX + seed).encode())
        R.write_private(self.paths.pub, K.public_pem(K.ed_public(seed)).encode())
        self.token = "987654321:" + "B" * 35
        for path, text in ((self.paths.keyid, self.kid), (self.paths.token, self.token), (self.paths.chat, "777002")):
            R.write_private(path, (text + "\n").encode())
        self.fk = km1.KFake(self.clk, K, K.ed_public(seed), self.kid)
        for i in range(1, markets + 1):
            t = "S%d-26DEC%02dX-A" % (i, i)
            self.fk.series["S%d" % i] = {"ticker": "S%d" % i, "category": "Economics", "fee_multiplier": 1,
                                         "fee_type": "quadratic"}
            self.fk.markets.append(km1.syn(t, now, "0.8600", "0.8800", end_in=40000))
            self.fk.books[t] = {"yes": {Fr(86, 100): Fr(40)}, "no": {Fr(12, 100): Fr(30)}}
        R.write_atomic(self.paths.state, json.dumps(km1.new_state(Fr(50), self.clk)).encode())
        os.mkdir(self.paths.stops)
        self.put(VAR + "/stops/1-reprove.json", "{}")
        self.put(VAR + "/prove-1.json", json.dumps({"code_sha256": WAS_FILES["km1-bot.py"], "pass": True}))
        self.put(UNIT_FILE, read_text(os.path.join(svc, UNIT)))
        self.put(ATTEST, json.dumps({"http": 200, "keys": 2, "exp": now + 300000, "t": now}))
        self.put("/proc/meminfo", "MemTotal:  1000000 kB\nMemAvailable:  400000 kB\nSwapTotal:  9 kB\nSwapFree:  9 kB\n")
        self.put("/proc/stat", "cpu 1\nbtime %d\n" % (now - 900000))
        self.props()
        for name, body in (("systemctl", 'case "$2" in km1-bot.service) cat "%s/props";; *) exit 1;; esac' % root),
                           ("journalctl", 'echo "2026-12-20T01:02:03+0000 h k[1]: Out of memory 0bad0bad-1111-4111-8111-'
                                          '222222222222 at 10.1.2.3"'),
                           ("du", 'printf "900000000\\t/var\\n5\\t/x\\n2000000000\\t/\\n"'),
                           ("docker", 'echo "Images: 1GB, 1GB to free"')):
            self.put("/bin/" + name, "#!/bin/sh\n%s\n" % body)
            os.chmod(root + "/bin/" + name, 0o755)

    def put(self, path, text, mode="w"):
        with open(self.root + path, mode, encoding="utf-8") as fh:
            fh.write(text)

    def props(self, **kw):
        d = dict({"ActiveState": "failed", "SubState": "failed", "Result": "exit-code", "ExecMainStatus": "3",
                  "NRestarts": "0", "MainPID": "0", "UnitFileState": "enabled"}, **kw)
        self.put("/props", "".join("%s=%s\n" % kv for kv in sorted(d.items())))

    def drive(self, km1, seconds, acts=()):
        """KM1's own loop, the version's given, for `seconds` of its clock, each act at its own second; its stop, as its
        run makes it."""
        K, R, p = self.K, self.R, self.paths
        u = km1.Unit(p, K.Kalshi(self.fk.kalshi, self.kid, K.seed_of(read_text(p.key))),
                          R.Tg(self.fk.telegram, R.read_token(p), R.read_chat(p)), self.T, clock=self.clk,
                          sleep=self.clk.sleep)
        u.load_venue()
        u.loaded = True
        u.st["digest_slot"], u.st["digest_mark"] = km1.slot_of(self.clk()), u.mark(self.clk())
        u.j.write("start", orders=len(u.orders), code_sha256=(KM1_FILES if km1 is self.km1 else WAS_FILES)["km1-bot.py"])
        t0, acts = self.clk(), sorted(acts, key=lambda a: a[0])
        try:
            while self.clk() - t0 < seconds:
                while acts and self.clk() - t0 >= acts[0][0]:
                    acts.pop(0)[1]()
                u.step()
        except km1.Stop as s:
            u.stop(s.reason, s.detail)
            return s.reason
        u.j.write("term", cancel_all=204, resting_gone=1)
        u.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": 1})
        u.save()
        return None

    def settle(self, i, result):
        t = "S%d-26DEC%02dX-A" % (i, i)
        self.fk.settle(t, result)
        self.fk.markets = [m for m in self.fk.markets if m["ticker"] != t]
        self.fk.books.pop(t, None)

    def stopped(self, reason, detail="x"):
        if os.path.exists(self.paths.stop):
            os.remove(self.paths.stop)
        if reason is not None:
            self.put(VAR + "/stop.json", json.dumps({"reason": reason, "detail": detail, "t": self.clk()}))

    def tree(self):
        return {os.path.join(d, n): sha256_file(os.path.join(d, n)) for d, _s, ns in os.walk(self.root) for n in ns}


def mode_selftest(was_svc, svc):
    import io
    checks = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: %s" % what
        checks[0] += 1

    def fails(fn, exc=AssertionError, has=""):
        try:
            fn()
        except exc as e:
            return has in str(e)
        return False

    @contextlib.contextmanager
    def host(w, mode):
        """A mode as the Kalshi host runs it: its own policy, the world's root and the world's processes; its log."""
        was, log = (MODE[0], ROOT[0], LOG[0], STATVFS[0], os.environ.get("PATH", "")), io.StringIO()
        os.environ["PATH"] = w.root + "/bin:" + was[4]
        MODE[0], ROOT[0], LOG[0] = mode, w.root, log
        STATVFS[0] = lambda _p: types.SimpleNamespace(f_blocks=9 * 10 ** 6, f_bavail=w.free, f_frsize=1000)
        try:
            yield log
        finally:
            MODE[0], ROOT[0], LOG[0], STATVFS[0] = was[:4]
            os.environ["PATH"] = was[4]

    def decide(w, sleep=None):
        with host(w, "decide") as log:
            rc = decide_flow(km1, w.paths, transport=w.fk.kalshi, clock=w.clk, sleep=sleep or w.clk.sleep)
        return rc, log.getvalue()

    was, km1 = load_version(was_svc, WAS_FILES, "km1_was"), load_km1(svc)
    for m, d in ((was, was_svc), (km1, svc)):
        m.frozen(d)[0].Kalshi._pace = lambda _self, _path: None      # the stand-in's requests need no pause
    if os.path.exists(ST_ROOT):
        shutil.rmtree(ST_ROOT)
    os.makedirs(ST_ROOT)
    # this file's own policy, the table, the texts
    r = "/r"
    ok(all(policy(m, "open", (p, "r", 0), r) for m in KALSHI for p in (r + o for o in OTHERS)),
       "another unit's and a credential's files refused in every mode")
    ok(all(policy(m, "open", (r + p, "r", 0), r) for m in KALSHI for p in (
        "/etc/kalshi-bot/ed25519.key", "/etc/kalshi-bot/telegram-token", "/var/lib/k2-bot/state.json", "/etc/shadow",
        "/root/k2-bot-svc/k2-bot.py", "/root/.ssh/id", "/root/kalshi-attest-svc/x")), "K2's key and the rest by name")
    good = {"stop": None, "apart": [], "cash reconciled": True, "clock strikes": 0, "resting": 0, "hold": None}
    ok(dry_holds(good) and not any(dry_holds(dict(good, **{k: v})) for k, v in (
        ("stop", "NO EARN: x"), ("apart", ["position T"]), ("cash reconciled", False), ("clock strikes", 1),
        ("resting", 1), ("hold", {"t": 1}))), "a dry run stands on every one of its readings")
    ok(policy("why", "open", (r + ETC + "/chat-id", "r", 0), r) and policy("live", "open", (r + ETC + "/key-id", "r", 0), r)
       and policy("records", "open", (r + ETC + "/chat-id", "r", 0), r) is None, "KM1's credentials where it signs alone")
    ok(all(policy(m, "open", (r + VAR + "/state.json", "a", 0), r) and
           policy(m, "open", (r + VAR + "/orders.jsonl", None, os.O_WRONLY | os.O_APPEND), r) and
           policy(m, "open", (r + VAR + "/state.json", "r", 0), r) is None and
           policy(m, "open", (os.devnull, "w", 0), r) is None and
           all(policy(m, e, (r + VAR + "/x",), r) for e in CHANGES) for m in KALSHI), "no write in any mode")
    ok(policy("why", "subprocess.Popen", ("du", ["du"]), r) is None and policy("records", "subprocess.Popen",
                                                                              ("systemctl", ["systemctl"]), r) and
       policy("decide", "subprocess.Popen", (None, ["systemctl", "show"]), r) is None and
       policy("decide", "subprocess.Popen", (None, ["bash"]), r), "the processes each mode names")
    ok(policy("records", "socket.getaddrinfo", (K_HOST, 443, 2), r) is None and
       policy("records", "socket.getaddrinfo", ("api.telegram.org", 443, 2), r) and
       policy("why", "socket.getaddrinfo", (K_HOST, 443, 2), r) and
       policy("decide", "socket.__new__", (None, socket.AF_INET, 1, 0), r) is None and
       policy("decide", "socket.__new__", (None, socket.AF_INET6, 1, 0), r) and
       policy("live", "socket.__new__", (None, socket.AF_INET, 1, 0), r) and
       policy("records", "urllib.Request", ("https://" + K_HOST,), r), "Kalshi's name alone, over IPv4")
    run_, off = {"ActiveState": "active"}, {"ActiveState": "failed"}
    ok([class_of({"reason": x}, off) for x in ("NO EARN", "LOSS", "FOREIGN", "TAKER", "drill", "new")] ==
       ["FINAL", "FINAL", "READ", "READ", "READ", "READ"] and
       all(class_of({"reason": x}, off) == "CLEAR" for x in CLEAR) and class_of(None, run_) == "RUNNING" and
       class_of(None, {"ActiveState": "activating"}) == "RUNNING" and class_of(None, off) == "CLEAR" and
       class_of({"reason": "NO EARN"}, run_) == "FINAL", "the table")
    stops = [set(re.findall(r'(?:Stop|stop)\("([^"]+)"', read_text(os.path.join(d, "km1-bot.py")).split(
        "def mode_selftest")[0])) for d in (was_svc, svc)]
    ok(set(CLEAR + FINAL) | {"FOREIGN", "TAKER", "drill", "prove", "reprove"} == stops[0] | {"Стоп"} and
       stops[0] - stops[1] == {"UNCONFIRMED", "UNRECONCILED", "DISK", "CLOCK", "AUTH"} and stops[1] < stops[0],
       "every ground the third version stops on is in the table; the fourth stops on none of the five that end by "
       "themselves")
    ok(cut("x 0bad0bad-1111-4111-8111-222222222222 10.1.2.3 987654321:" + "B" * 35) ==
       "x 0bad0bad... <an IPv4 address> <a bot token's form>" and cut("v1.2.3.4.5 1.2.3") == "v1.2.3.4.5 1.2.3", "cut")
    ok((money(Fr(-5, 10 ** 6)), money(Fr(-1, 2)), money(Fr(14, 1000)), plain(Fr(86, 1000)), plain(Fr(7), 2)) ==
       ("+0.0000", "-0.5000", "+0.0140", "0.0860", "7.00") and exact(Fr(86, 1000)) == "0.086" and
       exact(Fr(-1, 2)) == "-0.5" and exact(Fr(3)) == "3" and exact(Fr(0)) == "0", "figures")
    ok([band(Fr(x, 100)) for x in (80, 84, 85, 89, 90, 94)] == ["0.80-0.85"] * 2 + ["0.85-0.90"] * 2 + ["0.90-0.95"] * 2,
       "the price bands")
    ok(ROOM == km1.DISK_FLOOR + 10 ** 9 and KM1_DISK_FLOOR == km1.DISK_FLOOR and MEM_FLOOR == km1.MEM_FLOOR and
       K_HOST == km1.K_HOST and {v[0]: v[1] for v in km1.FROZEN.values()} ==
       {v[0]: v[1] for v in was.FROZEN.values()} == {k: v for k, v in KM1_FILES.items() if k not in (
           "km1-bot.py", UNIT)} and WAS_FILES["km1-bot.py"] != KM1_FILES["km1-bot.py"],
       "KM1's own floors, host and files")
    with open(os.path.join(ST_ROOT, "km1-bot.py"), "w") as fh:
        fh.write("x = 1\n")
    ok(fails(lambda: load_file(os.path.join(ST_ROOT, "km1-bot.py"), KM1_FILES["km1-bot.py"], "x"), has="BLOCKED"),
       "a file at another SHA-256 is not executed")
    # KM1's third version stopped by its own code as on 2026-12-19: a bid filled whole, its fill and the cash listed,
    # its order's record in no listing
    w = World(was, km1, was_svc, ST_ROOT + "/was", markets=8)
    w.free = 8 * 10 ** 6
    hit = [(400, lambda i=i: w.fk.hit("S%d-26DEC%02dX-A" % (i, i), Fr(1, 10))) for i in (1, 2, 3)]

    def unlisted():
        w.fk.norec.add([o["order_id"] for o in w.fk.orders if o["ticker"] == "S4-26DEC04X-A"][-1])
        w.fk.hit("S4-26DEC04X-A", Fr(1, 10))
    got = w.drive(was, 4000, hit + [(700, lambda: w.settle(2, "no")), (900, lambda: w.settle(1, "yes")),
                                    (1000, unlisted)])
    stop = load_json(w.paths.stop)
    ok(got == stop["reason"] == "UNCONFIRMED" and 1600 <= w.clk() - 1796100000 <= 1800 and
       re.fullmatch(r"the record of S4-26DEC04X-A's order [0-9a-f]{8}\.\.\. not found for 600 s", stop["detail"]),
       "the third version stops itself as on 2026-12-19: %s" % stop)
    with open(w.paths.var + "/service.log", "w", encoding="utf-8") as fh:
        fh.write("a %s b 777002 c %s d 0bad0bad-1111-4111-8111-222222222222 e 10.1.2.3 f 1777002\n"
                 "-----BEGIN PRIVATE KEY-----\nthe end, no newline" % (w.token, w.kid))
    before, asked = w.tree(), len(w.fk.log)
    with host(w, "why") as log:
        rc = mode_why()
    txt = log.getvalue()
    ok(rc == 0 and "G-WHY READ: class CLEAR; nothing unread" in txt and '"reason": "UNCONFIRMED"' in txt and
       "WHY stopped at " in txt and "WHY event: " in txt and "WHY the kernel out of memory: 1 lines" in txt and
       "WHY room taken:     2000000000 /\n" in txt and "G-STUDIO PASS: the studio is not installed" in txt and
       "WHY the attestation ends " in txt and "WHY Docker: Images: 1GB" in txt and " fill:4" in txt, "why's lines")
    ok(not any(x in txt for x in (w.token, w.kid, "0bad0bad-1111", "10.1.2.3")) and "cad5ba43..." in txt and
       w.tree() == before and len(w.fk.log) == asked and not REFUSED, "why prints no secret, writes and asks nothing")
    rc, txt = decide(w)
    ok(rc == 0 and txt.count("DRY RUN ") == 1 and "DECIDE START: 6 of 6" in txt and '"apart": []' in txt and
       '"with no record": 0' in txt and txt.count(" PASS\n") == 6, "the fourth version reads the order's record still "
                                                                   "unlisted and starts")
    w.fk.down.add("/portfolio/fills")
    rc, txt = decide(w, sleep=lambda x: (w.clk.sleep(x), w.fk.down.clear()))
    ok(rc == 0 and txt.count("DRY RUN ") == 2 and '"stop": "READ: "' in txt and "DECIDE START: 6 of 6" in txt,
       "an account unread waited out by dry runs, then START")
    w.settle(3, "no")
    w.fk.settles[-1]["_seen"] = 10 ** 9
    rc, txt = decide(w)
    ok(rc == 0 and '"lagging": ["S3-26DEC03X-A"]' in txt and '"apart": []' in txt, "a settlement listed late: START")
    w.fk.settles.pop()
    w.fk.positions["S3-26DEC03X-A"] = Fr(1, 10)
    ok(w.tree() == before and {m for m, _p, _q in w.fk.log[asked:]} == {"GET"} and not REFUSED,
       "decide writes nothing and asks Kalshi for reads alone")
    # its records, streamed, unpacked and read back
    raw = io.BytesIO()
    with host(w, "records") as log, km1_ready(km1, w.paths):
        rc = records_flow(km1, w.paths, raw, transport=w.fk.kalshi, clock=w.clk, sleep=w.clk.sleep)
    txt = log.getvalue()
    ok(rc == 0 and w.tree() == before and {m for m, _p, _q in w.fk.log[asked:]} == {"GET"} and not REFUSED,
       "records writes nothing and asks Kalshi for reads alone")
    src = ST_ROOT + "/stream.gz"
    with open(src, "wb") as fh:
        fh.write(raw.getvalue())
    good, docs, counts = unpack_flow(src, ST_ROOT + "/out")
    names = [d["name"] for d in docs]
    ok(good and set(NEED) <= set(names) and "km1--stop.json" in names and "km1--prove-1.json" in names and
       any(n.startswith("km1--journal--2026-12-0") for n in names) and not sum(counts.values()), "the stream unpacked")
    log_copy = read_text(ST_ROOT + "/out/km1--service.log")
    ok(log_copy == "a <telegram-token> b <chat-id> c cad5ba43... d 0bad0bad... e <an IPv4 address> f 1777002\n"
       "<a private key's form>-----\nthe end, no newline" and "SCRUBBED a bot token's form:0 a private key's form:1 an "
       "IPv4 address:1 chat-id:1 key-id:0 telegram-token:1" in txt, "every secret and form masked, counted")
    ok(read_text(ST_ROOT + "/out/km1--state.json") == read_text(w.paths.state) and
       len(read_text(ST_ROOT + "/out/venue--fills.jsonl").splitlines()) == 4 and
       len(read_text(ST_ROOT + "/out/venue--settlements.jsonl").splitlines()) == 2, "a file with nothing to cut whole")
    rows = read_text(ST_ROOT + "/out/km1--trades.csv").splitlines()
    ok(rows[0] == CSV and [x.split(",")[1:7] + x.split(",")[9:] for x in rows[1:]] ==
       [["S2-26DEC02X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "no", "0", "-0.086"],
        ["S1-26DEC01X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "yes", "0.1", "0.014"],
        ["S3-26DEC03X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "", "", ""],
        ["S4-26DEC04X-A", "Economics", "yes", "0.1", "0.860000", "0.086", "", "", ""]], "the trades, to the cent")
    ok("RESULT all: settled 2, won 1, lost 1; contracts 0.20; cost 0.1720; result -0.0720 USD; -36.000 cents a "
       "contract; won 50.00%, needed 86.00%" in txt and "RESULT not settled: 2 positions, contracts 0.20, cost 0.1720 "
       "USD" in txt and "RESULT price 0.85-0.90: settled 2" in txt and "LEDGER KM1's own code over them: no stop" in txt
       and "fills 4, settlements 2" in txt and "READING units final 0" in txt, "the results")
    ok("STOPPED ORDER " + stop["detail"].split("order ")[1][:8] + " on S4-26DEC04X-A: not listed by Kalshi; orders of "
       "its market 0" in txt, "the order the stop names, not listed")
    with host(w, "records"), km1_ready(km1, w.paths):
        u, _T = open_reader(km1, w.paths, w.fk.kalshi, w.clk, w.clk.sleep)
        norec, w.fk.norec = w.fk.norec, set()
        listed = stopped_order(km1, u)
        w.fk.norec = norec
    text = read_text(w.paths.stop)
    w.stopped("DISK")
    none = stopped_order(km1, u)
    w.put(VAR + "/stop.json", text)
    ok(len(listed) == 1 and '"status": "executed"' in listed[0] and '"fill_count_fp": "0.10"' in listed[0] and
       none == ["STOPPED ORDER none named by the stop"], "its record once listed; a stop that names none")
    # a stream cut short, changed or lacking a file
    blob = gzip.decompress(raw.getvalue())

    def bad(data, has, name):
        with open(src, "wb") as fh:
            fh.write(gzip.compress(data))
        return fails(lambda: unpack_flow(src, ST_ROOT + "/" + name), has=has)
    ok(bad(blob[:blob.rindex(MARK)], "the stream ended", "b1") and
       bad(blob.replace(b"0.860000", b"0.870000", 1), "as sent", "b2") and
       bad(blob + b"x\n", "after the stream's end", "b3"), "a stream cut short, changed or run on is refused")
    i, j = blob.index(MARK + b'FILE {"name": "venue--resting'), blob.index(MARK + b'FILE {"name": "km1--trades')
    with open(src, "wb") as fh:
        fh.write(gzip.compress(blob[:i] + blob[j:].replace(b'DONE {"files": %d}' % len(docs), b'DONE {"files": %d}' % (
            len(docs) - 1))))
    ok(unpack_flow(src, ST_ROOT + "/b4")[0] is False, "a stream that lacks a needed file fails G-RECORDS")
    raw, kid, w.fk.kid = io.BytesIO(), w.fk.kid, "another"
    with host(w, "records") as log, km1_ready(km1, w.paths):
        rc = records_flow(km1, w.paths, raw, transport=w.fk.kalshi, clock=w.clk, sleep=w.clk.sleep)
    w.fk.kid = kid
    with open(src, "wb") as fh:
        fh.write(raw.getvalue())
    good, docs, _counts = unpack_flow(src, ST_ROOT + "/b5")
    ok(rc == 4 and "G-STREAM FAIL: Kalshi's rows did not read: Kalshi's fills of subaccount 1 did not read; the last "
       "answer that was no 200 /portfolio/fills: HTTP 401" in log.getvalue() and not good and
       {"km1--stop.json", "km1--orders.jsonl"} <= {d["name"] for d in docs} and w.tree() == before,
       "KM1's key refused: its own files sent whole all the same, and no PASS")
    # the reader refuses what KM1 would do, and both hooks refuse a write whatever asks for it
    with host(w, "decide"), km1_ready(km1, w.paths):
        u, _T = open_reader(km1, w.paths, w.fk.kalshi, w.clk, w.clk.sleep)
        ok(all(fails(lambda f=f: getattr(u, f)(), has="refused") for f in (
            "place", "cancel", "stop", "shutdown", "scan_pass", "book_cycle", "step", "turn", "begin", "idle",
            "run")) and
           fails(lambda: u.k.call("POST", "/portfolio/events/orders", body={}), has="refused") and
           fails(lambda: u.k.call("DELETE", "/portfolio/events/orders"), has="refused") and
           fails(lambda: u.hold("UNRECONCILED", "1"), km1.Wait), "no order, cancel, stop or hold by a reader")
        u.note("km1-x", key="k", status="sent")
        ok(u.orders["km1-x"]["status"] == "sent" and u.save() is None and u.report("x") is True and
           w.tree() == before, "a reader's notes stay in memory")
        ok(fails(lambda: w.R.append_order(w.paths, {"coid": "x"}), (GuardError, km1.GuardError)) and
           fails(lambda: w.R.write_atomic(w.paths.state, b"x"), (GuardError, km1.GuardError)) and
           fails(lambda: open(w.paths.state, "a"), (GuardError, km1.GuardError)) and w.tree() == before,
           "a write by KM1's own functions refused")
    n_refused = len(REFUSED) + len(km1.REFUSED)
    ok(n_refused >= 3, "the refusals counted")
    REFUSED.clear()
    km1.REFUSED.clear()
    # the table and the checks over the same world: each ground, each condition
    for reason, want in (("NO EARN", 5), ("LOSS", 5), ("FOREIGN", 5), ("TAKER", 5), ("DISK", 0), ("Стоп", 0),
                         ("UNRECONCILED", 0), (None, 0)):
        w.stopped(reason)
        rc, txt = decide(w)
        ok(rc == want and ("DECIDE START" in txt) == (want == 0) and (want == 0 or "HOLD: D1 D3 D4" in txt),
           "the ground %s: %s" % (reason, want))
    w.props(ActiveState="active", SubState="running")
    ok(decide(w)[0] == 6, "no stop record and KM1 running: RUNNING")
    w.stopped("DISK")
    for change, undo, d in (
            (lambda: setattr(w, "free", ROOM // 1000), lambda: setattr(w, "free", 8 * 10 ** 6), "HOLD: D5"),
            (lambda: w.put("/proc/meminfo", "MemAvailable:  224812 kB\n"),
             lambda: w.put("/proc/meminfo", "MemAvailable:  400000 kB\n"), "HOLD: D6"),
            (lambda: w.props(UnitFileState="disabled"), lambda: w.props(), "HOLD: D2"),
            (lambda: w.put(UNIT_FILE, "\n", "a"), lambda: w.put(UNIT_FILE, read_text(os.path.join(was_svc, UNIT))),
             "HOLD: D2"),
            (lambda: w.put(VAR + "/prove-1.json", "{}"), lambda: w.put(VAR + "/prove-1.json", json.dumps(
                {"code_sha256": WAS_FILES["km1-bot.py"], "pass": True})), "HOLD: D2"),
            (lambda: setattr(w.fk, "cash", w.fk.cash + 5), lambda: setattr(w.fk, "cash", w.fk.cash - 5), "HOLD: D3"),
            (lambda: w.fk.positions.update({"S3-26DEC03X-A": Fr(2, 10)}),
             lambda: w.fk.positions.update({"S3-26DEC03X-A": Fr(1, 10)}), "HOLD: D3")):
        change()
        rc, txt = decide(w)
        undo()
        ok(rc == 5 and d + "\n" in txt and decide(w)[0] == 0, "a condition unmet: %s" % d)
    ok("%d" % ROOM in txt and not decide_checks("CLEAR", {}, {"UnitFileState": "enabled"}, KM1_FILES, True, True, ROOM,
                                                MEM_FLOOR, {"holds": True, "reading": "EARN"})[
            "D2 KM1's third version, its files and its unit file as TZ-72 installed them, the unit enabled, its prove "
            "on record"] and
       all(decide_checks("CLEAR", {}, {"UnitFileState": "enabled"}, WAS_FILES, True, True, ROOM, MEM_FLOOR,
                         {"holds": True, "reading": "EARN"}).values()), "D2's files, and the bounds themselves")
    foreign = {"fill_id": "f-x", "order_id": "another", "ticker": "S9-X-A", "outcome_side": "yes", "count_fp": "1.00",
               "yes_price_dollars": "0.8600", "fee_cost": "0.00", "is_taker": False, "ts": 1796100001, "_seen": 0}
    w.fk.fills.append(foreign)
    rc, txt = decide(w)
    ok(rc == 5 and "FOREIGN: a fill on S9-X-A" in txt and "HOLD: D3" in txt, "a fill not KM1's: HOLD")
    w.fk.fills.pop()
    rest = {"order_id": "0bad0bad-9", "client_order_id": "zz", "ticker": "S9-X-A", "side": "bid", "status": "resting",
            "_hist": [(0, "resting")], "_exp": w.clk() + 10 ** 6, "_fill": Fr(0), "_rem": Fr(1), "_y": Fr(1, 2)}
    w.fk.orders.append(rest)
    ok(decide(w)[0] == 5, "an order resting on subaccount 1: HOLD")
    w.fk.orders.pop()
    # the third version's stop cleared by its own code; the fourth proved over its tree by its own reprove, its stop
    # cleared, started - and G-LIVE
    w.put(VAR + "/stop.json", json.dumps(stop))
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        rcs = [was.clear_stop(w.paths, tg_transport=w.fk.telegram),
               km1.mode_reprove(w.paths, w.fk.kalshi, w.fk.telegram, clock=w.clk, sleep=w.clk.sleep),
               km1.clear_stop(w.paths, tg_transport=w.fk.telegram)]
    ok(rcs == [0, 0, 0] and "G-REPROVE PASS" in said.getvalue() and not os.path.exists(w.paths.stop) and
       sorted(n for n in os.listdir(w.paths.stops)) == ["1-reprove.json", "2-UNCONFIRMED.json", "3-reprove.json"] and
       load_json(w.paths.var + "/prove-2.json")["code_sha256"] == KM1_FILES["km1-bot.py"],
       "the fourth version proved over the third's tree: %s" % said.getvalue()[-900:])
    w.clk.sleep(60)
    since = w.clk()
    ok(w.drive(km1, 900) is None, "the fourth version runs on after its start")
    w.props(ActiveState="active", SubState="running", Result="success")
    with host(w, "live") as log:
        rc = mode_live(str(int(since)))
    txt = log.getvalue()
    ok(rc == 0 and "G-LIVE PASS: 5 of 5" in txt and w.kid not in txt, "G-LIVE")
    ev = events_since(w.root + VAR, since)
    p = {"ActiveState": "active", "SubState": "running"}
    ok([all(live_checks(*x)[0].values()) for x in (
        (p, None, ev), (dict(p, ActiveState="failed"), None, ev), (p, {"reason": "x"}, ev),
        (p, None, ev + [{"k": "error"}]), (p, None, ev + [{"k": "start"}]), (p, None, ev + [{"k": "stop"}]),
        (p, None, [e for e in ev if e["k"] != "scan"]), (p, None, [e for e in ev if e["k"] != "result"]),
        (p, None, [dict(e, code_sha256="0") if e["k"] == "start" else e for e in ev]))] ==
       [True] + [False] * 8, "G-LIVE's checks, each failing alone")
    # why where a fact does not read
    w.put(VAR + "/stop.json", "{")
    with host(w, "why") as log:
        rc = mode_why()
    ok(rc == 4 and "WHY unread the stop record" in log.getvalue() and "G-WHY UNREAD" in log.getvalue() and
       "G-STUDIO" in log.getvalue(), "an unreadable stop record named, the read gone on")
    ok(not REFUSED and not km1.REFUSED and not was.REFUSED, "nothing else refused")
    shutil.rmtree(ST_ROOT)
    out("SELFTEST PASS: %d of %d checks" % (checks[0], checks[0]))
    return 0



def selftest_capture(k0):
    """What the capture host adds: TZ-56a's code pointed here, and the Release's assets made twice to the same bytes."""
    os.makedirs(ST_ROOT + "/records")
    for name, data in (("km1--state.json", b"{}\n"), ("venue--fills.jsonl", b"a\n" * 999)):
        with open(ST_ROOT + "/records/" + name, "wb") as fh:
            fh.write(data)
    a, b = (release_assets(k0, ST_ROOT + "/records", ST_ROOT + "/release") for _n in range(2))
    assert a == b and [x["asset"] for x in a] == ["km1--state.json.gz", "venue--fills.jsonl.gz"], "SELFTEST FAIL: pack"
    with gzip.open(ST_ROOT + "/release/venue--fills.jsonl.gz", "rb") as fh:
        assert fh.read() == b"a\n" * 999, "SELFTEST FAIL: an asset's bytes"
    assert all(getattr(k0, n) == v for n, v in K0_SET.items()) and set(CAPTURE) | set(KALSHI) == {
        "fingerprint", "number", "scratch", "unpack", "pack", "verify", "reclaim", "why", "records", "decide", "live"}
    with open(ST_ROOT + "/records/km1--x.json", "w", encoding="utf-8") as fh:
        fh.write("{}\nat 10.1.2.3\n")
    try:
        release_assets(k0, ST_ROOT + "/records", ST_ROOT + "/release")
        said = ""
    except AssertionError as exc:
        said = str(exc)
    assert "km1--x.json holds 1 forms" in said and not os.path.exists(ST_ROOT + "/release/km1--x.json.gz"), \
        "SELFTEST FAIL: a file that holds an address packed"
    shutil.rmtree(ST_ROOT)
    out("SELFTEST PASS: the capture host's 4 of 4 checks")

# ---- main -----------------------------------------------------------------------------------------------------------


def main(argv):
    assert argv, "modes: %s" % " ".join(sorted(CAPTURE) + sorted(KALSHI) + ["selftest"])
    mode, rest = argv[0], argv[1:]
    n = {"scratch": 1, "unpack": 1, "live": 1, "selftest": 2, "reclaim": -1}.get(mode, 0)
    assert (mode in CAPTURE or mode in KALSHI or mode == "selftest") and (len(rest) == n or n < 0 and rest), argv
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode == "selftest" or (mode in KALSHI) == is_kalshi_host(), "BLOCKED: %s on the other host" % mode
    k0, rc = None, 1
    LOG[0] = sys.stderr if mode == "records" else sys.stdout
    try:
        if mode in CAPTURE:
            k0 = capture()
            k0.MODE[0] = CAPTURE[mode]
            fn = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "verify": k0.mode_verify,
                  "scratch": k0.mode_scratch, "unpack": mode_unpack, "pack": lambda: mode_pack(k0),
                  "reclaim": lambda *t: k0.mode_reclaim(list(t))}[mode]
            rc = fn(*rest) or 0
            return rc
        if mode == "selftest":
            rc = mode_selftest(*rest)     # before TZ-56a's file: its hook refuses the Kalshi host's processes
            if not is_kalshi_host():
                k0 = capture()
                k0.MODE[0] = "selftest"
                k0.mode_selftest()
                k0.MODE[0] = "pack"
                selftest_capture(k0)
            return rc
        MODE[0] = mode
        if mode in ("why", "live"):
            rc = mode_why() if mode == "why" else mode_live(rest[0])
            return rc
        km1 = load_km1(STAGED)
        if mode == "decide":
            rc = decide_flow(km1, km1.P)
        else:
            with km1_ready(km1, km1.P):
                rc = records_flow(km1, km1.P, sys.stdout.buffer)
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hooks %d; exit %s" % (
            peak(), len(REFUSED) + (len(k0.REFUSED) if k0 else 0), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        out("ASSERT %s" % cut(str(exc)))
        sys.exit(1)
```

## Appendix C — `b-deploy.sh`, B-DEPLOY, on the Kalshi host's work tree alone, byte for byte

```bash file=b-deploy.sh
#!/bin/bash
# TZ-77 B-DEPLOY - KM1's fourth version in the place of its third, stopped since 2026-12-19, on the Kalshi host: one
# sequence, each step gated on the one before it. KH; the staged bytes; `decide` - TZ-77 section 1.4's table and checks,
# the fourth version's own start and ledger run dry over Kalshi's records of that minute - and only on its START: the
# stop record kept aside and cleared by the third version's own clear-stop; KM1's code replaced byte for byte, its frozen
# files and its unit file unchanged; G-REPROVE, by the fourth version's own code over KM1's own state; its stop cleared;
# KM1 started - G-UNIT, read 20 s after its start line. Started by the Executor or by the Boss with the same line, under systemd-run, so
# that no dropped connection ends it (TZ-77 section 3.4). Its log is /root/tz77-work/logs/60-deploy.log. A FAIL after
# the replacement puts the third version's bytes and its stop record back - G-RESTORE - and leaves KM1 stopped. Its
# last line is `B-DEPLOY END exit=N`: 0 started, 1 a FAIL, 5 HOLD, 6 RUNNING.
exec >>/root/tz77-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz77-work
SVC=/root/km1-bot-svc
VAR=/var/lib/km1-bot
PY=/usr/bin/python3
UNIT=km1-bot.service
V3SUM="83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  km1-bot.py"
V4SUMS="184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  km1-bot.service"
REPLACED=0
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/km1-bot.py" "$@"); }
stage() { (cd "$W/engine" && "$PY" -B "$W/engine/km1-bot.py" "$@"); }
km1stop() { if [ -e "$VAR/stop.json" ]; then "$PY" -I -B -c 'import json, re, sys, time
r = json.load(open(sys.argv[1]))
u = re.compile("[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
print(u.sub(lambda m: m.group(0)[:8] + "...", "%s at %s: %s" % (r.get("reason"), time.strftime("%Y-%m-%dT%H:%M:%SZ",
      time.gmtime(r.get("t") or 0)), r.get("detail"))))' "$VAR/stop.json"; else echo none; fi; }
end() { say "END exit=$1"; exit "$1"; }
fail() {
    say "FAIL at $1"
    if [ "$REPLACED" = 1 ]; then
        if [ "$STARTED" = 1 ]; then
            systemctl stop "$UNIT"
            say "KM1's fourth version stopped, exit=$?: $(props)"
        fi
        case "$(km1stop)" in                 # this run's own stop record, or none: the one it found stands again
            none|reprove\ at\ *) [ ! -e "$W/stop-before.json" ] ||
                install -m 0600 -o root -g root "$W/stop-before.json" "$VAR/stop.json" ;;
        esac
        install -m 0600 -o root -g root "$W/v3/km1-bot.py" "$SVC/km1-bot.py"
        (cd "$SVC" && printf '%s\n' "$V3SUM" | sha256sum -c -) && say "G-RESTORE PASS: KM1's third version back, KM1 \
stopped: $(props)its stop record: $(km1stop)" || say "G-RESTORE FAIL: KM1's third version"
    fi
    end 1
}

say "BEGIN pid $$"
stage host || fail "KH: not the Kalshi host"
(cd "$W/engine" && printf '%s\n' "$V4SUMS" | sha256sum -c -) || fail "the staged bytes of KM1's fourth version"
(cd "$W/v3" && printf '%s\n' "$V3SUM" | sha256sum -c -) || fail "the staged bytes of KM1's third version"
say "KM1 before: $(props)its stop record: $(km1stop)"

# -- 1. The table and the six checks: TZ-77 section 1.4 -----------------------------------------------------------------
(cd "$W" && "$PY" -I -B "$W/tz77-km1-v4.py" decide)
RC=$?
case "$RC" in
    0) say "decide: START" ;;
    5) say "decide: HOLD - nothing touched"; end 5 ;;
    6) say "decide: RUNNING - nothing touched"; end 6 ;;
    *) fail "decide ended $RC" ;;
esac

# -- 2. The stop record kept aside, then cleared by the code that wrote it; the code replaced byte for byte -------------
REPLACED=1
if [ -e "$VAR/stop.json" ]; then
    install -m 0600 -o root -g root "$VAR/stop.json" "$W/stop-before.json" || fail "the stop record kept aside"
    eng clear-stop || fail "the third version's clear-stop"
fi
install -m 0600 -o root -g root "$W/engine/km1-bot.py" "$SVC/km1-bot.py" || fail "replace: km1-bot.py"
(cd "$SVC" && printf '%s\n' "$V4SUMS" | sha256sum -c -) || fail "replace: the installed bytes"
cmp "/etc/systemd/system/$UNIT" "$SVC/km1-bot.service" || fail "replace: KM1's unit file"

# -- 3. G-REPROVE, once for this code, over KM1's own state -------------------------------------------------------------
say "G-REPROVE: the order path by KM1's own code - at most three bids placed and read resting, a cross refused, one \
cancelled - its own stop, its ledger"
eng reprove || fail "G-REPROVE"
case "$(km1stop)" in reprove\ at\ *) ;; *) fail "G-REPROVE: no reprove's stop record" ;; esac
eng clear-stop || fail "the reprove's stop cleared"
[ ! -e "$VAR/stop.json" ] || fail "a stop record stands"

# -- 4. G-UNIT: started; its start line waited for, five minutes at most - it replays two weeks of orders first - and
# the unit read 20 s after it ---------------------------------------------------------------------------------------
STARTS=$(grep -c 'SERVE start: ' "$VAR/service.log")
STARTED=1
systemctl reset-failed "$UNIT"
say "since=$(date -u +%s)"
systemctl start "$UNIT" || fail "G-UNIT: start"
for _ in $(seq 1 30); do
    sleep 10
    [ "$(grep -c 'SERVE start: ' "$VAR/service.log")" -gt "$STARTS" ] && break
done
sleep 20
say "G-UNIT read: $(props)its stop record: $(km1stop)"
eng unit start
say "G-UNIT its memory.low, of its unchanged unit file: $(cat /sys/fs/cgroup/system.slice/km1-bot.service/memory.low \
2>/dev/null || echo unread)"
[ "$(grep -c 'SERVE start: ' "$VAR/service.log")" -gt "$STARTS" ] || fail "G-UNIT: the unit's start line"
[ "$(prop ActiveState)" = active ] && [ "$(prop SubState)" = running ] && [ "$(prop UnitFileState)" = enabled ] &&
    [ "$(prop NRestarts)" = 0 ] || fail "G-UNIT"
say "G-UNIT PASS: KM1's fourth version runs"
end 0
```
