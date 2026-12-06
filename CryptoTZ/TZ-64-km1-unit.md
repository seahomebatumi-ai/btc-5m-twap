# TZ-64 — KM1's unit: resting bids for the favourite on Kalshi, the maker's side, from subaccount 1 on the Kalshi host beside K2

**Canonical filename:** `TZ-64-km1-unit.md`. The committed file takes this name and no other.

**It opens KM1's live step** (map §9 O9; CANON PART II, the K track). KM0 read EARN on Kalshi's maker's side — `+2.72`
cents a contract over 5,000 members, with no fee (TZ-62; map §4) — and TZ-63 made KM1's account: subaccount `1`, holding
the Boss's `50.000000` USD on shard `0`, and KM1's key `km1-stockholm`, restricted to it, born on the Kalshi host (map
§7 item 224). **This TZ writes KM1's unit and starts it there, beside K2's, stopped:** resting post-only bids for the
favourite at `0.10` contract, priced from the market's order book, held to settlement, its own Telegram bot and «Стоп»,
its ceiling the smaller of `50` USD and subaccount `1`'s cash at its start, and its reading — K0's test on its own fills
— fixed before any fill. **K2 stopped by 2026-12-06** (the Boss's report that day; map §9 O2): **this run reads its
ground and publishes its records whole**, and the Architect's verdict on this TZ is K2's official reading.

**Executor model: Claude Opus 5.5.** A live unit's order path, its money, its gate arithmetic, two hosts and a second
unit beside a running one.

**Required System Map revision:** `2026-12-06-b`, which ships with this TZ — `SYSTEM-MAP.md` at the root and this file
in `CryptoTZ/`, one upload. It moves no row; this TZ's merge adds the `frozen` rows of `engine/km1-bot.py`,
`research/tz64-km1-unit.py` and `deploy/systemd/km1-bot.service`, which the revision attached to its verdict carries
(CANON hard rule 17). **It is written on revision `2026-12-06-a`, TZ-69's verdict's**, whose §7 item 233 sets the
studio's conditions on the Kalshi host; this TZ's first text, built on `2026-12-05-b`, was never uploaded. Where a
revision after `2026-12-06-b` lands first, §0.2 is BLOCKED and the Architect writes this TZ again on it.

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0, the fingerprint gate and
its table; §1, the repository and its refs; §3, the units, the trees on the host and the session directories; §4, KM0;
§5, the rows K2 and KM1; §6, its rows — each by its name, less the date and source that end some names — host; host
identity, for TZ host gates; language; git remote; egress; disk; disk floors and caps, as each code reads them; headroom
— measured on total free space, and conditional; the consumer; Kalshi host — Stockholm; Kalshi host identity, for TZ
host gates; Kalshi's Trade API for K2; Kalshi's subaccounts and keys; Kalshi's candlesticks and the listing's quotes;
Kalshi's order books in batch, and its Trade API for KM1; process supervision; memory; clock; sandbox limit — network;
sandbox limit — destructive actions; and harness — background output; §7 items 89, 98, 118, 124, 127, 132, 137, 138,
140, 144, 150, 156, 167, 174, 175, 177, 191, 212, 216, 218 to 229, 233 and 235 to 237; §9, the rows O2, O3, O5, O7, O9,
O14 and O15. **And TZ-59b and TZ-63a**, `CryptoTZ/TZ-59b-k2-unit.md` and `CryptoTZ/TZ-63a-k2-balance.md` — their §0, §3
and Appendix D and C, and TZ-63a's §3.5, which this TZ follows — **with TZ-62's report**, whose barred figures §1.2
reads.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**Host gates:** §0.3, the capture host, where the Executor runs and the branch is made, and of whose captures nothing is
touched; §0.6, the Kalshi host, reached as `kalshi-host`, read by KH and G-LOGINS before anything of KM1's exists there.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, to Kalshi's Trade API,
`https://external-api.kalshi.com/trade-api/v2`, every request signed by KM1's key `km1-stockholm` — and nothing else:

- **by KM1's code, `engine/km1-bot.py` at Appendix A's SHA-256, its modes `host`, `find-chat`, `ready`, `prove`,
  `clear-stop`, `status`, `unit` and `serve`:** the exchange's status; `GET /api_keys`, read once by `ready` and `prove`
  and hourly by `serve`, for the location attestation's end; the listing of subaccount balances; subaccount `1`'s
  resting orders, fills, settlements, positions and queue positions, **every read of the account naming subaccount
  `1`**; the series and the markets' listing; the markets' order books, up to 100 a read; **its bids — `POST
  /portfolio/events/orders`, post-only, good till cancelled, expiring at its market's window's end, naming subaccount
  `1`; each one's cancel by its id naming subaccount `1`; and the cancel of every resting order of subaccount `1`** at
  «Стоп», at a stop, at systemd's stop, on an unexpected error and where a prove fails; and KM1's bot on **Telegram's
  Bot API** — `getMe`, `getUpdates`, `sendMessage` to the pinned chat;
- **by K2's code, `engine/k2-bot.py` at `bbc0b7ef…`, its modes `logins` and `status` from the work tree's copy:** no
  request — they read the host and K2's own record;
- **by this run's instrument, `research/tz64-km1-unit.py`, its modes `studio` and `k2-records` there among them: none**
  — `studio` runs `systemctl` and `docker`, which read; `k2-records` reads K2's record and the four values it counts.

**No order placed, amended or cancelled but KM1's, from subaccount `1`; no money moved but KM1's orders, their fees and
Kalshi's settlements; no key made, changed or deleted; no subaccount made; no transfer; K2's key, its subaccount `0`,
its code and its records untouched — its records copied, masked, for their Release — and its unit given `MemoryLow`
alone, beside `system.slice`'s, by `systemctl set-property` (map §7 item 233); no other venue.** From the capture
host: `git` and `gh` — the branch, its pull request and the Release `tz-64-k2-records`; `curl` of that Release's
assets; `ssh` and `scp` with the Kalshi host.

**Before `EXECUTE TZ-64`:** the Boss uploads this file into `CryptoTZ/` and `SYSTEM-MAP.md` into the root, in one
upload, and nothing else. **No deposit, withdrawal, transfer or trade of his own on the Kalshi account** while KM1 runs
(map §7 items 216 and 237). **His hands-on steps sit inside the run** (map §7 item 132): **a second bot from BotFather,
its token typed by B-TOKEN** and **`/start` sent to it** (§3.4); and **«Стоп» in KM1's chat** (§3.5), when KM1's bot
asks, within 30 minutes. A block the session's classifier refuses is one paste more, at its own point (§3).

**When: begun at any hour but from 03:00:00 to 07:30:00 UTC on any day, and from 07:30:00 to 10:30:00 UTC on a
Thursday** — the capture host's package manager in the morning (map §6, process supervision), and Kalshi's weekly
maintenance, a trading pause every Thursday from 3:00 to 5:00 a.m. in New York, 08:00 to 10:00 UTC in winter, with half
an hour on each side (Kalshi's page Maintenance and Pauses, read by the Architect again on 2026-12-06; TZ-58's header).
§0.0 reads the clock and, inside either window, begins nothing and owes no report. About two and a half hours of the
session's wall clock beside the Boss's steps (§6).

**What this TZ is.** **(a)** It reads, before anything of KM1's exists on the Kalshi host, the host's identity and every
login it accepted since its boot (map §7 items 212 and 220), its sshd's methods from outside, and — G-STUDIO — the
studio's install against map §7 item 233's conditions wherever it stands. **(b)** It writes KM1's unit,
`engine/km1-bot.py`, new — the standard library alone, K2's rules, TZ-58's signing and client and K0's test loaded by
name from their frozen files by their SHA-256 (§1.8) — with its instrument and its unit file, on a branch with its pull
request. **(c)** B-TOKEN: the Boss's second bot's token, typed by him on the host. **(d)** B-DEPLOY: G-STUDIO again;
K2's unit, stop and journal read (G-K2); KM1's chat pinned from the Boss's `/start`; its files installed byte for byte;
MEMLOW; G-READY; G-PROVE — at most three bids placed and read resting, a cross refused, one cancelled, «Стоп» pressed by
the Boss — G-HOLD, G-UNIT and G-LIVE, and G-K2 again. **(e)** K2's records published whole, the Release
`tz-64-k2-records` (§3.6). Three files new on the branch, Appendices A to C; B-DEPLOY's script, Appendix D. **From then
KM1 quotes the favourite from subaccount `1`; K2 stays stopped until the Architect's verdict decides it.**

---

## 0. Gates

### 0.0 The instant and the readiness, then the work tree

After contract §1 steps 1 and 2, and before anything else, in the session — verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOF2'
import os, time
now = int(time.time()); s = now % 86400; thu = time.gmtime(now).tm_wday == 3
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="utf-8") as fh:
    mem = [int(ln.split()[1]) * 1024 for ln in fh if ln.startswith("MemAvailable:")][0]
ready = not (10800 <= s < 27000) and not (thu and 27000 <= s < 37800) and free >= 7845535636 and mem >= 134288000
print("ready=%d: second %d of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday %s); %d bytes free on /var/lib, 7845535636 needed; MemAvailable %d, 134288000 needed; at %d %s" % (ready, s, thu, free, mem, now, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOF2
```

**`ready=1` begins the run. `ready=0`, or a read that ends without its `ready=` line, begins nothing:** no directory is
made, nothing is written, committed or pushed and no report is written — this TZ has not executed (CANON hard rule 5) —
and the Executor gives the Boss the read's line as printed and, in one line, in Russian, the next instant to send
`EXECUTE TZ-64`: 07:30 UTC, or 10:30 UTC on a Thursday, where the clock stopped it, an hour later where memory or the
disk did. This is not BLOCKED and owes no report (contract §5). The read may run more than once before the work tree
exists; each run's line goes into `logs/00-ready.log` once it does. Then:

```
mkdir /root/tz64-work /root/tz64-work/logs /root/tz64-work/aux; echo "exit=$?"
```

`exit=0` proves none existed; anything else is BLOCKED. The readiness read is run again into `logs/00-ready.log`.
**From here every command's output goes to a log, one file per step, under the names §3's table fixes** — the capture
host's under `/root/tz64-work/logs/`, the Kalshi host's under its own `/root/tz64-work/logs/` until §3.6 copies them
(map §7 item 89). **A file the Executor writes to run a block of this text from a file, or a listing it compares, goes
under `/root/tz64-work/aux/`** and is reclaimed with the logs; nothing goes to the session's scratchpad but
B-RECLAIM-OWN's log, §9. **No block the session runs waits in the foreground** (map §7 item 228): a wait sits in
B-DEPLOY's script under `systemd-run`, or the block is run as a background command of the session, its output to its
log; a wait a band asks for stays in its block's own text (CANON hard rule 14).

Eight abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`, on the capture host.
- **`I0`** — `P /root/tz64-work/stage/research/tz64-km1-unit.py`, the staged instrument, for §0 alone.
- **`I`** — `P /root/tz64-work/wt/research/tz64-km1-unit.py`, the committed instrument, from §3.1 on.
- **`R`** — `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host`: a command on the Kalshi host,
  never asking for anything and never printing an error of its own, whose text would carry the host's address (§2 item
  6); its exit tells. **Every `R` is a new connection by the Executor's key.**
- **`L M NN`** — KM1's mode `M` on the Kalshi host, from the work tree's copy, into its log `NN`, with the session's
  tool timeout at its maximum, 600 s: `R 'cd /root/tz64-work/engine && { date -u +%FT%T.%NZ; /usr/bin/python3 -B
  /root/tz64-work/engine/km1-bot.py M; echo "exit=$?"; } >> /root/tz64-work/logs/NN.log 2>&1; tail -n 80
  /root/tz64-work/logs/NN.log'`. **`LK M NN`** — K2's code's mode `M` there the same way, `engine/k2-bot.py` in
  `km1-bot.py`'s place. **Each one's paste**, where the classifier refuses it, is the quoted part alone, run by the Boss
  in a terminal on the Kalshi host — reached by `ssh kalshi-host` as root on the capture host — and the Executor then
  reads that log with `R 'tail -n 80 /root/tz64-work/logs/NN.log'` and runs none of it again (map §7 item 144).
- **`LI M NN`** — the instrument's mode `M` on the Kalshi host, from the work tree's copy, the same way: `R 'cd
  /root/tz64-work && { date -u +%FT%T.%NZ; /usr/bin/python3 -I -B /root/tz64-work/research/tz64-km1-unit.py M; echo
  "exit=$?"; } >> /root/tz64-work/logs/NN.log 2>&1; tail -n 80 /root/tz64-work/logs/NN.log'`, its paste the quoted
  part alone.
- **`S`** — the scratchpad directory the session's system prompt names (map §7 item 98).

**Every mode of the instrument runs from `/root/tz64-work` — `main` asserts it** — and every mode of KM1's code from
`/root/tz64-work/engine` or `/root/km1-bot-svc` on the Kalshi host, or from the work tree's copy on the capture host
for its `selftest`. **Every mode of either prints, on every exit, its peak memory and the hook's refusals; KM1's its
lookups and requests.**

### 0.1 The files, staged

Extract Appendices A to D from this TZ as the primary checkout carries it after contract §1's pull, and copy beside them
the three frozen files KM1 loads, from the same checkout, with this script, verbatim, its one argument the destination,
its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz64-work/stage <<'EOF2'
import hashlib, os, sys
REPO = "/root/btc-5m-twap"
SRC = REPO + "/CryptoTZ/TZ-64-km1-unit.md"
DEST = sys.argv[1]
WANT = {"engine/km1-bot.py": "800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1",
        "research/tz64-km1-unit.py": "eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0",
        "deploy/systemd/km1-bot.service": "4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6",
        "b-deploy.sh": "a355b4638855c099677c50f48ee6da4031a246e3e4f5e7f69ffd41ba9662f78a"}
FROZEN = {"engine/k2-bot.py": "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906",
          "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
          "research/tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"}
RESEARCH = {"research/tz63a-k2-balance.py": "6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3"}
with open(SRC, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
files, i = {}, 0
while i < len(lines):
    if lines[i].startswith("```") and " file=" in lines[i]:
        head, j = lines[i], i + 1
        while lines[j] != "```":
            j += 1
        files[head.split(" file=", 1)[1].strip()] = ("\n".join(lines[i + 1:j]) + "\n").encode("utf-8")
        i = j
    i += 1
assert sorted(files) == sorted(WANT), sorted(files)
out = dict(files)
out["engine/km1-bot.service"] = files["deploy/systemd/km1-bot.service"]
want = dict(WANT, **{"engine/km1-bot.service": WANT["deploy/systemd/km1-bot.service"]})
for rel, sha in FROZEN.items():
    with open(os.path.join(REPO, rel), "rb") as fh:
        out["engine/" + os.path.basename(rel)] = fh.read()
    want["engine/" + os.path.basename(rel)] = sha
for rel, sha in RESEARCH.items():
    with open(os.path.join(REPO, rel), "rb") as fh:
        out[rel] = fh.read()
    want[rel] = sha
for name in sorted(out):
    data = out[name]
    assert hashlib.sha256(data).hexdigest() == want[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest(), "created")
EOF2
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `engine/km1-bot.py` | 2,735 | 151,800 | `800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1` |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `deploy/systemd/km1-bot.service` and its copy `engine/km1-bot.service` | 32 | 1,329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `b-deploy.sh` | 177 | 10,485 | `a355b4638855c099677c50f48ee6da4031a246e3e4f5e7f69ffd41ba9662f78a` |
| `engine/k2-bot.py`, from `engine/` | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/tz56-k0-favourite.py`, from `research/` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `engine/tz58-kalshi-host.py`, from `research/` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `research/tz63a-k2-balance.py`, TZ-63a's instrument, for `k2-records` | 793 | 40,440 | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` |

Nine files, `658,219` bytes. A failed assert or another hash is BLOCKED. The staged instrument runs §0.2's
`fingerprint`, §0.5's `number` and `refs` and §0.6's `methods`; the staged `engine/`, `b-deploy.sh` and the two files
of `research/` are what §0.6 sends to the Kalshi host. **The Architect ran this script, unchanged, on a clone of `main`
at `8fafb95` with this file and the map's revision added, on 2026-12-06: nine files, each hash as above** (§10, C2).

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log` (`mode_fingerprint`), performs contract §1 steps 3 and 4 inside the
instrument and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-12-06-b`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **85** rows each printed in lines, bytes and SHA-256 — **82** `frozen`
rows asserted equal to the map, `engine/k2-bot.py` at `bbc0b7ef…` and `research/tz63a-k2-balance.py` at `6fdd0661…`
among them, **2** `tracked`, **1** `reported`; and the map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS`
or stops at the first mismatch, which is BLOCKED — **as it is where a revision after `2026-12-06-b` lands before this
run** (the header).

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, output verbatim into `logs/03-host-gate.log`:

```
date -u; date -u +%s; uptime -s; nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
command -v ssh scp git gh
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-rewardbook /root/btc-forensics
find /var/lib/btc-rewardbook -name '*.stream.jsonl.gz' -printf '%s\n' | awk '{s += $1} END {print s + 0}'
find /root/btc-forensics -type f | wc -l
test -e /root/.ssh/kalshi-host; echo "/root/.ssh/kalshi-host exit=$?"
grep -c '^Host kalshi-host$' /root/.ssh/config
test -e /root/tz69-work; echo "/root/tz69-work exit=$?"
git -C /root/btc-5m-twap worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008` (map §6, disk); `grep -c` prints at least `1`. With H1
  this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`.
- **H4** — `command -v` prints four paths, one each for `ssh`, `scp`, `git` and `gh`.
- **H5** — the Executor's key and the alias: `/root/.ssh/kalshi-host exit=0` and `grep -c` prints `1` (TZ-58; map §6,
  Kalshi host identity).
- **Memory gate** — `MemAvailable` at least `134,288,000` bytes; a read below it is read again 60 s later, five reads at
  most, the first at or above it passing (§0.4; map §7 item 137).
- **Disk gate** — `avail` at least `7,845,535,636` bytes (§0.4).

These are eight checks — H2 two — and any one failing is BLOCKED. **The rest is printed and carries no threshold:** the
six units this TZ leaves alone, whose states §3.6 prints again; `telemetry-watch.service`'s state, on which map §6's
headroom is conditional; the reward book's store and the forensic store, and **the margin** — `avail` and the reward
book's stream files, the `find`'s sum, less `7,300,000,000` and `445,535,636` (map §7 item 175); **TZ-69's work tree**,
`/root/tz69-work`, which TZ-69's §9 removed (its report) — `exit=1` expected, and a tree standing is named in the
report and left; the worktrees, which map §3 registers as the primary checkout and `/root/btc-recorder-svc` (map §7
item 221); and the listing of the directory that holds the session's own (map §7 item 150).

### 0.4 Resource floors, in exact bytes

**The capture host's disk: `7,845,535,636` bytes available on `/var/lib`, at §0.0 and §0.3** — the reward book's
`STREAM_FLOOR`, `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190), plus `PEAK`, `445,535,636`, the most
its store holds between two runs of its archive (map §6, disk floors and caps), plus `100,000,000`, this session's
writes there at most: the worktree — `main`'s `241` files of `24,454,249` bytes at `8fafb95`, counted by the Architect
with `git ls-tree -r -l` on 2026-12-06, with this file, the map's change and the branch's three files, under
`25,200,000`; the stage, `658,219` bytes, §0.1's nine files; K2's records' copies and their download, under
`40,000,000`; the self-test's temporary tree, under `5,000,000`; and the Kalshi host's logs as copied, under
`5,000,000`. **The Kalshi host's disk: `2,247,483,648` bytes available on `/`** at the start of every mode of KM1's that
reads the venue (`DISK_FLOOR`), journald's `SystemKeepFree`, `2,147,483,648`, under which the journal writes nothing
(TZ-58 §1.4), and `100,000,000` of the modes' own — K2 ran under the same floor; map §6 records `16,658,993,152` bytes
of `/` available at TZ-59b's reads.

**Memory.** **The capture host: `MemAvailable` at least `134,288,000` bytes at §0.0 and §0.3** — twice `⌈56,000,000 ×
1.199⌉ = 67,144,000`, a bound above every peak of the code this run runs there in the Architect's runs on 2026-12-06 —
KM1's `selftest`, `51,208,192` under Python 3.12.3 and `50,003,968` under 3.13.18, and the instrument's `selftest`,
`24,244,224` at most — at the ratio TZ-37 measured between a host's peak and the Architect's for one code (map §6,
memory; §7 item 156). **The Kalshi host: at least `230,208,000` bytes at the start of KM1's `ready`, `prove` and
`serve`** (`MEM_FLOOR`, K2's own, in KM1's environment; `floors`); map §6 records `602,157,056` to `633,958,400` bytes
available across TZ-59b's reads, with K2 running and the studio not yet installed; G-LIVE prints it beside the studio's
(§1.10). A read below a floor is read again every 60 s, five reads at most, the first at or above it passing and five
below it BLOCKING (map §7 item 137). Every mode on the capture host runs under `nice -n 19`: it has one processor.

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (`mode_number`): **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-64-km1-unit.md` and no other file whose name begins with `TZ-64-`, and `CryptoReports/` none (CANON hard
rule 2; map §7 item 127); `NUMBER PASS - 2 of 2`, or BLOCKED. Then `I0 refs`, into `logs/05-refs.log` (`mode_refs`):
`HEAD` and `refs/heads/main`, and every other ref counted by kind, never every tag (map §7 item 177); **BLOCKED** where
`refs/heads/tz-64-km1-unit` exists. The upload of this file and the map adds a commit and the reward book's archive a
tag every three hours: a kind whose count differs from map §1 is named, not BLOCKING. Both modes run again in §3.1.

### 0.6 The Kalshi host — its access, its identity, its logins, and the copy

**Access, as TZ-63a left it.** Into `logs/06-access.log`:

```
R true; echo "exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh -G -T kalshi-host | grep -E '^(user|hostkeyalias|identityfile|identitiesonly|serveraliveinterval) '
ssh-keygen -lF kalshi-host
R 'hostname -s; id -un; test -e /root/tz64-work; echo "work tree exit=$?"; for f in key-id ed25519.key ed25519.pub telegram-token chat-id; do test -e /etc/kalshi-bot/km1/$f; echo "km1 $f exit=$?"; done; test -e /root/km1-bot-svc; echo "km1 code exit=$?"; test -e /var/lib/km1-bot; echo "km1 record exit=$?"; systemctl show km1-bot.service -p LoadState --value; systemctl show k2-bot.service -p ActiveState -p MainPID -p NRestarts --value | tr "\n" " "; echo; test -e /var/lib/k2-bot/stop.json; echo "K2 stop record exit=$?"; sha256sum /root/k2-bot-svc/k2-bot.py; df -B1 --output=avail /'
```

**`R true` must print `exit=0`; the Executor's key's fingerprint `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`;
the pinned keys exactly one `ED25519` key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types
beside it allowed; and the last read `root`, `work tree exit=1`, `km1 key-id exit=0`, `km1 ed25519.key exit=0`, `km1
ed25519.pub exit=0` — KM1's key, TZ-63's — `km1 telegram-token exit=1`, `km1 chat-id exit=1`, `km1 code exit=1`, `km1
record exit=1`, `not-found`, K2's code `bbc0b7ef…`, and `avail` at least `2,247,483,648`.** K2's unit's state and its
stop record are printed and carry no threshold here: B-DEPLOY's G-K2 reads them (§3.5). Anything else is BLOCKED (map
§6, Kalshi host identity). **The copy**, into `logs/07-copy.log`:

```
R 'mkdir /root/tz64-work /root/tz64-work/logs /root/tz64-work/research; echo "exit=$?"'
scp -q -r -o BatchMode=yes -o LogLevel=QUIET /root/tz64-work/stage/engine kalshi-host:/root/tz64-work/engine; echo "scp exit=$?"
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz64-work/stage/b-deploy.sh kalshi-host:/root/tz64-work/b-deploy.sh; echo "scp exit=$?"
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz64-work/stage/research/tz64-km1-unit.py /root/tz64-work/stage/research/tz63a-k2-balance.py kalshi-host:/root/tz64-work/research/; echo "scp exit=$?"
R 'cd /root/tz64-work && sha256sum engine/km1-bot.py engine/k2-bot.py engine/tz56-k0-favourite.py engine/tz58-kalshi-host.py engine/km1-bot.service b-deploy.sh research/tz64-km1-unit.py research/tz63a-k2-balance.py && wc -lc engine/km1-bot.py engine/km1-bot.service b-deploy.sh research/tz64-km1-unit.py'
```

`exit=0`, the three `scp exit=0`, and §0.1's lines, bytes and SHA-256 for the eight files — anything else is BLOCKED.

**KH — the host's identity:** `L host 40-host` (KM1's `mode_host`; `assert_kalshi_host`, K2's `kh_checks` in KM1's
environment): **KH1** Ubuntu 24.04, **KH2** Python 3.12, **KH3** neither `/var/lib/btc-recorder` nor
`/root/btc-5m-twap` present, **KH4** neither the live host's first label `vs-2348` nor its `ED25519` host key, **KH5**
the Kalshi host's own `ED25519` host key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, and
`/etc/kalshi-bot/km1` present. `KH PASS: 5 of 5` and `exit=0`, or BLOCKED.

**G-LOGINS — map §7 items 212 and 220, before anything of KM1's exists:** `LK logins 41-logins` (K2's `mode_logins`,
as TZ-59b, TZ-63 and TZ-63a ran it): **L1** the journal holds this boot from its first minute; **L2** every acceptance
root's from the capture host's address — by the Executor's key, or by root's password before 23:42:00 UTC on 2026-11-28
— but the Boss's own login by password at 15:07:03 UTC on 2026-11-28, admitted by its second; **L3** wtmp read and
every session of this boot the capture host's, a console's or the Boss's login's own; **L4** root's one authorized key
the Executor's; **L5** no other account holds a key. **`G-LOGINS PASS: 5 of 5`, `exit=0`, goes on. `exit=4` is
BLOCKED, and the run goes to §3.6's copy and §9 at once — nothing of KM1's made** — and **the report's §6 tells the
Boss, first in its verdict, which acceptance or session failed, by its instant and place, to delete the keys
`k1-stockholm` and `km1-stockholm` in his Kalshi account at once** — the account holds his money and either key can
trade it (map §7 item 212). Any other end of `logins` is BLOCKED and says nothing of the logins.

**G-SSH from outside**, into `logs/08-methods.log`: `cd /root/tz64-work && { date -u +%FT%T.%NZ; I0 methods after;
echo "exit=$?"; } >> /root/tz64-work/logs/08-methods.log 2>&1` (`mode_methods`): `publickey` alone is PASS, `exit=0`;
anything else `exit=4`, BLOCKED — the host takes passwords again.

**G-STUDIO — map §7 item 233, before the Boss's first step:** `LI studio 42-studio` (`mode_studio`). Where no
`studio-*` user, unit or tree stands and no Docker, `G-STUDIO PASS: the studio is not installed`; where the studio
stands, its fifteen conditions are judged — (1), (2) and (4) to (7), each line `STUDIO PASS` or `STUDIO FAIL` with what
it read — and (3), (8) and (9), which no state shows, printed. **`G-STUDIO PASS: 15 of 15 conditions hold`, or the
studio not installed, `exit=0`, goes on. `exit=4` is BLOCKED, and the run goes to §3.6's copy and §9 at once — nothing
of KM1's made — and the report's §6 names, first, each condition that failed and what it read, for the Boss to give the
studio's architect:** the remedy is the studio's, never our units' margin (map §7 item 233). Any other end of `studio`
is BLOCKED and says nothing of the studio.

---

## 1. KM1 — decided before any of its fills

Function names in this section are `engine/km1-bot.py`'s at Appendix A's SHA-256, or K2's at `bbc0b7ef…` where named
`R.` — the names KM1 loads from K2's file (§1.8).

### 1.1 What KM1 is, and what it must establish

**K2 buys the favourite at the ask and pays the taker's fee** (map §9 O2): its 593 settled positions of TZ-63a's
records kept `−2.61` cents a contract after the fee, and the 192 it bought when a market first qualified mid-window
`−6.21` (map §7 item 227). **KM0 measured the other side of K0's trades**, the maker whose resting bid the taker filled,
at the bid's price and on a `quadratic` series with no fee: EARN, `+2.72` cents a contract over 5,000 members of markets
closing 2026-11-22 to 2026-11-28 (TZ-62; map §4). **The Architect's exploration of the entry instant, in sample,
deciding no gate** (map §7 item 229): on TZ-56a's draws the maker's first fill `+1.38` cents (`0.62`), all fills `+3.87`
(`0.46`), the last `+5.85`; by the first fill's time before the close, no window apart from the rest; and **Kalshi's
listing quotes a market up to `15` s behind its book** (map §6). **So KM1 rests a bid for the favourite from a market's
first qualifying instant in its last day, priced from the order book, and holds what fills to settlement** (map §9 O9).

**What KM1 must establish is whether its own fills keep KM0's edge** — the queue it joins, the takers who fill it and
the instant they choose are the venue's, and no stored stream shows them (CANON §1.6, the W track's lesson). Its
reading (§1.5) answers that, fixed now, before any fill.

### 1.2 The rule — fixed before any fill

- **Population:** Kalshi's markets in the listing of markets closing within a week (`R.LOOKAHEAD_S`, `mve_filter`
  `exclude`), binary, active, on shard `0` (`R.market_ok`); **of series whose fee type is `quadratic`** (`FEE_TYPES`,
  `R.series_allowed`) — the maker pays no fee there [Kalshi's TypeScript SDK, read 2026-11-29; not measured — G-FEE
  measures it on the first fill, and the ledger counts whatever fee Kalshi takes]; a series of Sports, Elections or
  Entertainment only while the location attestation holds an hour ahead (`R.ATTESTED`, `R.ATTEST_MARGIN_S`) — **its end
  read by KM1's own `GET /api_keys`, hourly (`attest_cycle`); where that read is refused or names no end, those three
  categories are left out and the run prints Kalshi's answer** (map §7 item 225's rule: whether a restricted key may read
  `/api_keys` is not measured).
- **Window:** a market's last day, `R.in_window` — from its end less `86,400` s until `21,600` s past its end and `60` s
  before its close, its end its expected expiration where Kalshi gives one before its close (`R.market_end`); a bid is
  placed only with `30` s of its window left (`MIN_REST_S`) and **expires at its window's end** (`window_end`), so the
  venue itself cancels what KM1 does not.
- **Which books are read:** a market whose listed quote is two-sided with one side's bid at least `0.70` (`pre_ok`) —
  the listing chooses, never prices; its book is read from `GET /markets/orderbooks`, up to `100` tickers a read
  (`books`), at each pass of the scan, `300` s (`SCAN_S`), and every `5` s for every live bid of KM1's (`BOOK_S`,
  `book_cycle`).
- **The favourite and the bid** (`target`): from the book less KM1's own resting bid (`less_own`), the side whose best
  bid by others lies in `[0.80, 0.95)`, where the other side's best bid `q` puts the favourite's ask at `1 − q` **at most
  `0.05` above that bid and above it** (`SPREAD_MAX`), with at least `0.10` contract by others at that bid; **KM1's bid
  joins that best bid — never above it, and never alone at the top: where others leave its level, it follows them
  down.**
- **The order** (`order_body`): `POST /portfolio/events/orders`, `0.10` contract, `post_only` true, `time_in_force`
  `good_till_canceled`, `expiration_time` the window's end, `cancel_order_on_pause` true — Kalshi cancels its bids at a
  trading pause, its Thursday maintenance among them, and the next passes place them again —
  `self_trade_prevention_type` `taker_at_cross`, **`subaccount` `1`**; for a `yes` favourite a bid of `yes` at its
  price, for a `no` favourite an ask of `yes` at one less its price — Kalshi's one book. **A post-only order that would
  cross is refused, `400` `invalid_order`, `post only cross`** [Kalshi's page Order errors, read 2026-11-30; G-CROSS
  measures it]: answered `crossed`, the key left free. **A price moves by its cancel and a new post-only order, never by
  an amend**, which can cross the book [Kalshi's page Amend Order, read 2026-11-30]: where the target moves,
  `book_cycle` cancels the bid by its id and places what remained of it at the new price, on the same market and side.
- **One market a key, one side a market:** a key is K2's, the market's series and the UTC day of its end (`R.key_of`).
  A free key's first bid goes to its candidate first by SHA-256 of `TZ-64-KM1` and the ticker (`rank`); once a bid of
  the key fills, the key is that market's and that side's, and its next bid is the rest of `0.10` there (`key_state`,
  `place_pass`); filled to `0.10`, the key is done. **KM1 never holds both sides of a market.**
- **Held to settlement:** nothing is ever sold.
- **TZ-62's barred figures, read before this rule was fixed, as map §7 item 223 asks — here:** the money by day `+2.00`
  to `+5.29` cents, none below zero; on trades at least `300` s before the close `+1.87` — KM1's bids rest to `60` s
  before the close, as KM0's members' makers did; members whose makers bought both sides `−31.72`, 578 of 5,000, and one
  side `+7.22` — a split known only after the close, so no rule rests on it, and KM1 holds one side of a market by
  construction.

### 1.3 The money — the Boss's ceiling, and the stops that guard it

- **The ceiling:** the smaller of `50` USD and subaccount `1`'s cash on shard `0` at its start (`new_state`), the
  Boss's `50.000000` USD there since TZ-63. **No bid is placed where KM1's money out and not back — K2's `R.ledger` over
  KM1's own fills and settlements — with every open order at its most (`reserve`: an order on the book at its cost and
  the taker's fee model's, less what of it has filled; a closed one at its final fill until that fill is read) would pass
  it** (`place`, `at_risk`).
- **Its cash, from subaccount `1`'s own row of Kalshi's listing of subaccount balances** (`read_balance`, `R.sub_cash`;
  map §7 item 225): reconciled every minute against the start's less out plus back, within `0.01` USD and a centicent a
  record (`R.recon_reading`); **a read apart strikes only while Kalshi's records stand unchanged since the read before**
  — a settlement credited before it is listed clears itself, a deposit does not (map §7 item 226's rule, in KM1's own
  code) — and three strikes stop it `UNRECONCILED` (`reconcile`).
- **Every record of the account its own:** a fill or a settlement of subaccount `1` not of KM1's orders, or a resting
  order not its own, stops it `FOREIGN`; a fill of its own that took liquidity stops it `TAKER` — KM1 is a maker or
  nothing (`ingest`, `sweep`).
- **Every order final by the venue's record:** an order missing from the resting orders for `30` s (`LIST_GRACE_S`) is
  read by its id until its record names its final fill (`resolve`); a fill and the positions agreeing (`confirm`); either
  unread for `600` s stops it `UNCONFIRMED`. A restart reads its orders again by their client ids (`load_venue`).
- **The loss limit:** the realized loss — the settled markets' cost less their revenue — at `49` USD, the ceiling less
  one, stops it `LOSS` (`ledger_cycle`).
- **Its other stops:** Kalshi refusing the key three times running, `AUTH`; the host's clock more than `6` s from the
  `Date` of Kalshi's answers, three answers running, `CLOCK`; `/` below `2,247,483,648` bytes, `DISK`.

### 1.4 The size — `0.10` contract an order

Kalshi trades fractional contracts on these series; TZ-59b proved `0.10` filled and settled for K2 (map §5). At about
`0.88` USD a contract, a bid holds about `0.09` USD — so about five hundred bids or positions fit the ceiling at once,
and a unit's money is the Boss's to scale by a step of its own, after EARN (map §9 O7, step 9).

### 1.5 KM1's reading — fixed before any fill

**K0's test on KM1's own fills, K2's code computing it** (`check`, `R.check_reading`): **a unit is an event part and the
UTC day of its end** (`R.units_of`, `R.positions_of`, `R.event_part`) — a game's markets across series one unit —
**final once every position of it settled and `21,600` s passed its day's end, when no position can join it, an hour
before the check** (`R.LATE_S`, `R.SETTLE_LAG_S`); its `y` its revenue less its cost, fees included, a contract; `x = (y
+ 1) / 2`; two capitals by Ville's inequality, K0's `bet_log` (`R.x_of`): **EARN where the capital betting `E[y] > 0`
reaches `400`, NO EARN where the one betting `E[y] < 0.01` does**, read at every 100th final unit (`CHECK_EVERY`) — the
false-reading probability of each answer at most `1/400` over the whole sequence, however often it is read.

**Its decisions, fixed now:** **EARN** — reported in KM1's chat, the unit runs on, and a scale-up is a step of its own,
its size and limit the Boss's (map §9 O7, step 9); **NO EARN** — the unit stops itself `NO EARN`, and the maker's live
step on Kalshi closes; **UNDECIDABLE** — it runs on; **its official reading is a TZ of the Architect's**, once it reports
EARN or NO EARN or stops on any ground.

**Its power** [modelled, the Architect's simulation of 2026-12-06: a unit one position at a price drawn from the first
target of 298 markets of the Architect's book reads of 2026-11-30, won with probability that price plus the edge, 400
runs a point, K0's `bet_log` checked against TZ-56a's own to twelve digits]:

| a contract's true edge | EARN by 1,000 units | by 2,000 | by 4,000 | NO EARN by 2,000 | by 4,000 |
|---|---|---|---|---|---|
| `+2.72` cents, KM0's | `0.198` | `0.708` | `0.998` | `0` | `0` |
| `+2.00` | `0.065` | `0.315` | `0.735` | `0` | `0` |
| `+1.38`, the first maker fill's | `0.020` | `0.098` | `0.280` | `0` | `0` |
| `0` | `0` | `0` | `0` | `0.028` | `0.128` |
| `−1.00` | `0` | `0` | `0` | `0.290` | `0.772` |

**How many units a day KM1's fills make is not measured:** a resting bid fills when a taker chooses it. One instant's
listing of 2026-11-30 held 222 keys in the band by its quotes, and of its 300 markets in the band 294 to 297 qualified by
their books at each of 60 reads 5 s apart (map §6, Kalshi's order books in batch); K2, a taker, settled 593 positions in
its first day (map §7 item 227).

### 1.6 Telegram — KM1's own bot

A second bot, the Boss's, made with BotFather when the run asks (§3.4) — **one token serves one poller**, and K2's bot
stays K2's (CANON PART IV, control). Its token at `/etc/kalshi-bot/km1/telegram-token`, typed by the Boss on the host
(B-TOKEN); its chat at `/etc/kalshi-bot/km1/chat-id`, pinned by `find-chat` from his `/start`, by exclusive create. **It
reports** each start and stop, every fill and settlement in an hourly digest sent silent, the day's summary five minutes
into the UTC day, the attestation's end a day before it, and its reading at every 100th unit; every message begins
`KM1`. **«Статус»** reads and changes nothing. **«Стоп»** cancels every resting order of subaccount `1`, reads none
resting, writes the stop record and exits `3`; the record holds across restarts and boots until it is cleared on the
host (`clear-stop`). **Telegram never places, sizes, prices or moves an order, and never starts the unit.**

### 1.7 Its stops — no bid of KM1's left on the book unread

- **A stop — «Стоп», or any of §1.3's and §1.5's:** `DELETE /portfolio/events/orders` naming subaccount `1`, the resting
  orders read until none is listed, at most `30` reads a second apart (`resting_gone`), the stop record written with
  both, exit `3` — which the unit file does not restart (`stop`).
- **systemd's stop — `systemctl stop` or `disable --now`, and the host's shutdown:** its `SIGTERM` read at the next
  safe point — between two requests, never between an order's line and its answer (`term_check`) — every resting order
  of subaccount `1` cancelled and read gone, **no stop record**, exit `0` (`shutdown`); the unit file gives it `90` s.
- **An unexpected error:** every resting order of subaccount `1` cancelled before it is raised, and systemd starts the
  unit again a minute later, five times an hour at most (`mode_serve`).
- **A prove that fails:** every resting order of subaccount `1` cancelled and a stop record `prove` (`prove_flow`,
  `mode_prove`).
- **The last stop:** KM1's key's deletion in the Boss's Kalshi account.

**A stop never sells** (the Boss's decision of 2026-12-06; map §7 item 237): its resting bids, which cost nothing, are
cancelled; what it bought is held to settlement, within a day of its purchase; **its message and every «Статус» name
up to ten positions not yet settled** — market, side, contracts and mean price, the earliest end first — and the count
of the rest (`open_lines`), so that the Boss can watch them and sell a few by hand after a stop, telling the Architect.

### 1.8 What runs, and from where

**`engine/km1-bot.py`, the standard library alone, on the Kalshi host's `/usr/bin/python3`, 3.12.3** (KH2). It loads by
name, from the files beside it, each asserted by its SHA-256 before a line of it runs (`load_frozen`, `frozen`):
**TZ-58's Ed25519 signing and Kalshi's client** from `tz58-kalshi-host.py`, **K0's capital and reading** from
`tz56-k0-favourite.py`, and **73 of K2's names** from `k2-bot.py` at `bbc0b7ef…` — its journal, ledger, positions,
units, reading, rows of fills and settlements, fee model, market and window rules, series rule, subaccount cash,
reconciliation, Telegram, floors, host checks and stop record — **each run with KM1's agent, timeouts, counters,
directory, fee types, floors and reading constants**, the names K2's file leaves to its environment. **One
implementation of each rule** (CANON PART III): KM1 adds the maker's — the book's target, the order's body, the
reserve, the re-pricing and the cancel. **KM1 keeps its own copy of K2's file, pinned:** a later TZ that changes K2's
code names whether KM1's pin moves (map §7 item 236, this revision). **Its hook** — `sys.addaudithook`, a policy per
mode (`policy`) — refuses a lookup or a connection to anything but the names its mode needs, Kalshi's and Telegram's,
and any but IPv4; an open of K2's trees or files, or a listing of K2's trees, in every mode; KM1's private key outside
the modes that sign; a process but `unit`'s `systemctl`; and a write outside KM1's own tree (§2).

**Kalshi's Trade API 3.39.0, read by the Architect on 2026-12-06:** the endpoints and schemas KM1 calls are 3.38.0's,
unchanged; a settlement now carries `revenue_dollars` beside `revenue`, which is deprecated with no date of removal and
which K2's `R.settle_row` reads, as K2's records measured it [its changelog, entry of 2026-12-03; map §7 item 222].

### 1.9 What a PASS establishes

KM1's code, proved on the venue by its own code — its bids placed post-only and read resting, a cross refused by the
venue, one cancelled and its record final, a fill confirmed and its fee read where one occurs, «Стоп» pressed and every
bid cancelled — installed byte for byte, held down by its stop record, started by systemd and running 15 minutes with
at least two passes of the scan, protected by `MemoryLow` beside the studio, whose install G-STUDIO found within its
conditions or absent; K2's code, key and records unchanged, its stop's ground read and its records published. **It
establishes nothing of KM1's edge:** that is its reading's (§1.5) — **nor of K2's end:** that is the Architect's
verdict, from the Release (§1.10).

### 1.10 What this text adds — the studio, and K2's stop (map §7 items 233 and 237; §9 O2)

**The studio.** Revision `2026-12-06-a` put the Boss's second project on the Kalshi host at 1 GB and bound this TZ to
read its install and protect our units (map §7 item 233). **G-STUDIO** (`mode_studio`, `studio_facts`, `studio_judge`)
runs twice — at §0.6, before the Boss's first step, and at B-DEPLOY's first, the install's own instant — and judges the
fifteen conditions a state of the host can show: the slice's five limits; Docker and containerd in it; Docker's root and
`/var/lib/studio` on file systems other than `/`'s, and `/` at `6,000,000,000` bytes available or more; no `studio-*`
user in `docker`; Docker's socket `root:docker` `0660`; every container unprivileged, with `no-new-privileges`, outside
the host's network and PID namespaces, binding only the studio's paths and Docker's own; one container published beyond
loopback, on 80 and 443 alone; TCP listening beyond loopback on 22, 80 and 443 alone; the `studio-*` users system
accounts, `nologin`, keyless and without `sudo`; no `apt` upgrade since 2026-11-28 and nothing pip-installed into the
system Python; TZ-58's three drop-ins and K2's unit file byte for byte; the swap and `vm.swappiness`; time synchronized
and the automatic reboot unset. **(3), (8) and (9) — what the deploy timer installs, a reboot's author, the uninstall —
are behaviours no state shows: printed, judged by no gate** (CANON hard rule 13). **MEMLOW** gives K2's unit and KM1's
`MemoryLow` `100M` each under `system.slice`'s `200M`, because cgroup v2 caps a child's protection by its parent's, and
reads all four back; G-LIVE prints the host's memory beside the studio's.

**K2's stop.** The Boss reported every robot stopped on 2026-12-06; K2's ground is on the host alone. **G-K2 reads it
before anything of KM1's is installed** — its unit's state, its stop record's ground, detail and instant, its own
`status`, and its journal's last twelve events by instant and kind — and changes nothing of it. **§3.6 publishes its
records whole** by TZ-63a's `records_flow`, loaded from TZ-63a's frozen file by its SHA-256 (`load_tz63a`): every UUID
cut, every secret and its form counted and none in a copy, or nothing published (CANON hard rule 16). They hold every
fill and settlement as K2 read them from the account's own rows, its `orders.jsonl` and its journal — item 218's inputs.
**K2 stays stopped.** Its official reading (map §7 item 218) is the Architect's, at this TZ's verdict, from that
Release: its positions, its units and its reading by TZ-59's own rule — and with it the decision, K2 retired or
restarted with item 226's fix by a TZ of its own. K2's positions need nothing: each was bought within the day before its
market's end, and settles by itself.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/km1-bot.py`, `research/tz64-km1-unit.py` and `deploy/systemd/km1-bot.service`, new, byte for byte
   Appendices A, B and C — on branch `tz-64-km1-unit`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-64-km1-unit-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates or changes:** the branch and its pull request; **the Release `tz-64-k2-records`**, its tag
at the branch's commit, K2's records masked (§3.6). **At Kalshi, nothing but KM1's own requests** (the header's
authorization).

**The capture host.** *Written:* `/root/tz64-work/**` — the logs, `aux/`, the stage, the branch worktree, the
instrument's self-test tree, `kh/`, and K2's records' copies, `k2-records/` and `dl/` — removed by §9, the Release
holding the copies; copies into `/root/btc-forensics/` by `reclaim`'s exclusive create alone (§9); earlier session
directories under `/tmp/` by B-RECLAIM-SCRATCH (§3.3); KM1's self-test's temporary tree, made and removed by itself
(§3.2). *Read:* the primary checkout and `origin`'s refs; §0.3's reads; the directory that holds the session's own;
root's SSH files of the access, by `ssh`, `ssh -G` and `ssh-keygen`. **No unit of the capture host is started, stopped,
signalled, enabled, disabled or edited, no store of it is opened, and no line of either host's access is changed.**

**The Kalshi host.** *Written, and removed by §9:* `/root/tz64-work/**` — the logs, `engine/`, `research/`,
`b-deploy.sh` and `k2-records/`. *Written and kept — KM1's:* **`/root/km1-bot-svc/`**, `0700`, its five files `0600`,
and **`/etc/systemd/system/km1-bot.service`**, `0644`, by B-DEPLOY's install; **`/etc/kalshi-bot/km1/telegram-token`**,
`0600`, by the Boss's B-TOKEN; **`/etc/kalshi-bot/km1/chat-id`**, `0600`, by `find-chat`'s exclusive create; and
**`/var/lib/km1-bot/`**, `0700`, by KM1's own modes alone — `state.json`, `orders.jsonl`, `series.json`, `prove-N.json`,
the journal, `stops/`, `stop.json` while a stop stands, and `service.log` by systemd. *Read:* KM1's private key,
`/etc/kalshi-bot/km1/ed25519.key`, by KM1's signing modes alone — never printed, hashed or copied — and its `key-id`.
**The shell reads of K2's tree, and no others:** §0.6's — whether `/var/lib/k2-bot/stop.json` exists, the unit's state,
the SHA-256 of `/root/k2-bot-svc/k2-bot.py`; B-TOKEN's `cmp -s` of the typed token against
`/etc/kalshi-bot/telegram-token`, K2's bot's — equal or not, nothing printed; B-DEPLOY's G-K2 — §0.6's, `stop.json`'s
reason, detail and instant, K2's own `status` from the work tree's copy, and the last twelve lines of its journal's last
day by instant and kind alone; G-STUDIO's SHA-256 of `/etc/systemd/system/k2-bot.service`; §3.6's `k2-records` — K2's
record whole, read and copied with every UUID cut, and its four values — `telegram-token`, `chat-id`, `key-id` and
`km1/key-id` — read to be counted in the copies and never printed, by TZ-63a's `records_flow`; and §3.6's listing of
`/etc/kalshi-bot` and `/etc/kalshi-bot/km1` — names, modes and sizes. **G-STUDIO's reads** — `systemctl show` and
`docker info`, `ps` and `inspect`; `/etc/passwd`, `/etc/group`, `/etc/sudoers` and `/etc/sudoers.d/`; apt's history and
configuration; `/proc/net/tcp`, `tcp6`, `swaps`, `stat` and `sys/vm/swappiness`; `/usr/local/lib`'s Python trees;
TZ-58's three drop-ins by SHA-256; the size of `/swapfile`; the time-sync flag; the names in `/usr/local/libexec/studio`
and the studio's trees' existence — write nothing. *Units:* `km1-bot.service` installed, started with its stop record
standing (G-HOLD), its failed state reset, enabled and started (G-UNIT), and disabled and stopped on a FAIL after its
start; the transient `tz64-deploy.service` that runs B-DEPLOY (§3.5), gone when it ends; **`k2-bot.service` never
started, stopped, signalled, enabled or disabled, nor its unit file edited** — B-DEPLOY's `daemon-reload` reads every
unit file again and leaves every running unit as it runs — **but given `MemoryLow` `100M` by `systemctl set-property`,
and `system.slice` `200M` the same way**, each a drop-in under `/etc/systemd/system.control/` (MEMLOW; map §7 item 233).
*Read:* `/proc`, `/etc/os-release`, the SSH host keys' public halves, `/etc/passwd` and each account's `authorized_keys`
by fingerprint, the journal by `journalctl -b`, wtmp by `last`. *Written and removed by itself:* each self-test's
temporary tree. **On either host the null device, `/dev/null`, is opened by `subprocess` for a child's discarded
stream** — a sink.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written** on either host — the stores of
   map §3's table, `/var/lib/adv3-bot`, `/etc/adv3-bot`, `/var/lib/liq-guard`, `/etc/liq-guard`, `/var/lib/l1-bot` and
   `/etc/l1-bot`; **K2's — `/var/lib/k2-bot`, `/root/k2-bot-svc` and the five files of `/etc/kalshi-bot` that are
   K2's — only as the Kalshi host's list above says**: KM1's hook refuses, in every mode, every open of them and every
   listing of K2's two trees, and the instrument's every open and listing of each but `k2-records`' reads of K2's record
   and of the four values it counts; **only §0.3's `df`, `find`, `grep -c`
   and `du -sb` and §3.6's repeat of them read those roots** — and **the live host in Sofia is not reached.**
3. **Kalshi requests:** from the Kalshi host alone, over IPv4 alone, `https://external-api.kalshi.com/trade-api/v2`,
   by KM1's code alone, every request with `User-Agent` `btc-5m-twap-km1`, `Accept: application/json`,
   `Accept-Encoding: gzip`, `Content-Type: application/json` where it has a body, and `KALSHI-ACCESS-KEY`,
   `KALSHI-ACCESS-TIMESTAMP` and `KALSHI-ACCESS-SIGNATURE` by KM1's key — TZ-58's `Kalshi.call` — and only the requests
   the header's authorization names; **every read of the account and every cancel names subaccount `1`** (map §7 item
   224), but the listing of subaccount balances, which names none.
4. **Telegram:** from the Kalshi host, `https://api.telegram.org`, by KM1's bot's token in the request's path alone —
   `getMe`, `getUpdates` and `sendMessage` to the pinned chat, by KM1's modes alone; **K2's bot's token and chat never
   opened.** **GitHub:** from the capture host alone — `git` and `gh` for the branch, the pull request and the Release
`tz-64-k2-records`, and `curl` of that Release's assets. **No other
   request of either host's to any other host, and no Polymarket key, wallet or other venue touched.** These bind every
   request of the session, the Executor's own included.
5. **No process** on the Kalshi host but KM1's modes, K2's `logins` — and `journalctl` and `last` in it — and `status`,
   the instrument's `studio` — and `systemctl` and `docker` in it — and `k2-records`, `systemctl` in KM1's `unit`, KM1's
   self-test's stand-ins of `systemctl` — scripts in its own temporary tree, run by `/bin/sh` — B-DEPLOY's own commands
   and the shell's commands §0.6, §3 and §9 run there; on the capture host the instrument's `git`, `ssh` and `stat`,
   KM1's self-test's stand-ins, and the shell's commands §0, §3 and §9 name.
6. **Prints**, binding the Executor's own reads — no file of either work tree printed but by a command this TZ names
   (map §7 item 118): **no address of either host**; `ssh` and `scp` run with `LogLevel=QUIET`. **No private key, no bot
   token, no chat id**, by any command; **every Key ID and order id by its first eight characters**; every refusal of
   Kalshi's in its own words, each UUID and long hexadecimal string masked. **No line of KM1's `orders.jsonl` or journal
   is printed** but by KM1's `status` and `unit` modes, which print counts, its `prove`, whose `PROVE` line names
   markets, sides, prices, counts, statuses and fees and no id, and B-DEPLOY's failure path, which prints KM1's last
   `term` event — its two counts. **G-STUDIO prints ports, names, paths, sizes and states, and no address; G-K2 prints
   K2's stop record and its journal's events by instant and kind alone; K2's records leave the host only as
   `records_flow` masked them, every secret and each of its forms counted at `0`, or not at all.**
7. Nothing is pushed to `main` except the report of item 2; no dataset, archive or binary enters git history.
8. **No key, subaccount, transfer, deposit or withdrawal; no order but KM1's, from subaccount `1`; no step funds a
   shard, moves money between shards or accepts any terms.**

---

## 3. The work, in this order

Every command's output goes to its log, one file per step under the names below, and is quoted in the report; a step run
again appends to its own log under a `date -u` line. **After a BLOCK, §3.6's copy runs where the Kalshi host is
reachable and holds its work tree, then §9 — before §3.1 with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`.** **B-DEPLOY's FAIL after KM1's start stops KM1 itself, `systemctl disable --now`** (§1.7).

| step | the capture host's logs | the Kalshi host's logs |
|---|---|---|
| §0.0 to §0.5 | `00-ready.log`, `01-stage.log`, `02-fingerprint.log`, `03-host-gate.log`, `05-number.log`, `05-refs.log` | — |
| §0.6 | `06-access.log`, `07-copy.log`, `08-methods.log` | `40-host.log`, `41-logins.log`, `42-studio.log` |
| §3.1 | `10-number.log`, `10-refs.log`, `11-worktree.log`, `12-fingerprint.log`, `13-push.log`, `14-pr.log` | — |
| §3.2 | `20-selftest.log`, `21-unit-selftest.log` | `51-unit-selftest.log` |
| §3.3 | `30-scratch.log`, `32-reclaim-scratch.log` | — |
| §3.4 | `35-token-handover.log`, `35-token-reads.log` | `55-token.log` |
| §3.5 | `36-deploy-start.log`, `37-deploy-reads.log` | `60-deploy.log` |
| §3.6 | `81-k2rec-copy.log`, `82-k2rec-upload.log`, `83-k2rec-download.log`, `80-kh-copy.log`, `90-closing.log`, `99-selfcheck.log` | `70-status.log`, `71-unit.log`, `72-host-after.log`, `61-k2records.log` |
| §9 | `95-kh-reclaim.log`; B-RECLAIM-OWN's `S/reclaim.log` | — |

**Where the session's permission classifier refuses a command of a block named B-… or of a step on the Kalshi host**,
the Executor tries it once and hands the Boss its paste, unchanged, once, in plain words (CANON hard rule 14; map §6,
sandbox limit — destructive actions; §7 items 124, 138 and 144): every paste is one command line, every step after the
first gated on the one before it, its output appended to its log under a `date -u` line, so that the Executor verifies
it from that log and runs none of it again. **A block handed to the Boss holds back only the steps that read what it
changes** (map §7 item 140). **A command beyond this text that reads and changes nothing** — a re-read of a log, a
`git ls-remote` — **goes into the log of its step and is named in the report's §6**; anything else is not run.

### 3.1 The branch and its files

```
cd /root/tz64-work && I0 number >> /root/tz64-work/logs/10-number.log 2>&1; I0 refs >> /root/tz64-work/logs/10-refs.log 2>&1
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-64-km1-unit /root/tz64-work/wt origin/main
install -m 0644 /root/tz64-work/stage/engine/km1-bot.py /root/tz64-work/wt/engine/km1-bot.py
install -m 0644 /root/tz64-work/stage/research/tz64-km1-unit.py /root/tz64-work/wt/research/tz64-km1-unit.py
install -m 0644 /root/tz64-work/stage/deploy/systemd/km1-bot.service /root/tz64-work/wt/deploy/systemd/km1-bot.service
sha256sum /root/tz64-work/wt/engine/km1-bot.py /root/tz64-work/wt/research/tz64-km1-unit.py /root/tz64-work/wt/deploy/systemd/km1-bot.service
git -C /root/tz64-work/wt add -N engine/km1-bot.py research/tz64-km1-unit.py deploy/systemd/km1-bot.service
git -C /root/tz64-work/wt diff --stat origin/main
```

into `logs/11-worktree.log` — the three SHA-256 §0.1's, and `diff --stat` naming those three files alone — or BLOCKED;
then `cd /root/tz64-work && I fingerprint` into `logs/12-fingerprint.log`, `FINGERPRINT PASS`; then the commit — `git -C
/root/tz64-work/wt add engine/km1-bot.py research/tz64-km1-unit.py deploy/systemd/km1-bot.service && git -C
/root/tz64-work/wt commit -m "TZ-64: KM1's unit - resting bids for the favourite on Kalshi from subaccount 1;
engine/km1-bot.py, research/tz64-km1-unit.py, deploy/systemd/km1-bot.service"`, a trailer the session's attribution
rule adds allowed — and `git -C /root/tz64-work/wt push -u origin tz-64-km1-unit` into `logs/13-push.log`; a push the
URL's credential refuses goes again with `-c credential.helper='!gh auth git-credential'` (map §6, git remote); then
`git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-64-km1-unit` into the same log, the pushed commit. `gh pr
create --base main --head tz-64-km1-unit --title "TZ-64: KM1's unit" --body "TZ-64 - KM1's unit: resting post-only bids
for the favourite on Kalshi at 0.10 contract from subaccount 1, its instrument and its unit file. Not to be merged
before the Architect's verdict."` into `logs/14-pr.log`. **Nothing of B-DEPLOY runs before the push is read on
`origin`** — the code the host runs is the branch's.

### 3.2 The self-tests, on both hosts

`cd /root/tz64-work && I selftest` into `logs/20-selftest.log`: **`SELFTEST PASS: 34 checks, 34 passed`**. KM1's own on
the capture host, from the stage, where its three frozen files lie beside it — `cd /root/tz64-work/stage/engine && nice
-n 19 /root/tz04a-env/venv/bin/python -B km1-bot.py selftest >> /root/tz64-work/logs/21-unit-selftest.log 2>&1` —
**`SELFTEST PASS: 92 checks`**, about five minutes of the wall clock and fifteen seconds of the processor, run as
a background command of the session (map §7 item 228). On the Kalshi host, `L selftest 51-unit-selftest`, **92
checks**, run as a background command of the session too, so that no call's timeout ends it. Each test's temporary tree removed by itself; every flow under its own mode's
policy (map §7 item 219). A FAIL — or a traceback — is BLOCKED.

### 3.3 The directories beside this session

`cd /root/tz64-work && I scratch "$(dirname "$S")"` into `logs/30-scratch.log` — its argument the session's own
directory, so that it lists the directory holding it (map §7 item 150); then B-RECLAIM-SCRATCH: for every directory it
names `earlier`, `I reclaim <dir>` into `logs/32-reclaim-scratch.log` and, on its `RECLAIM PASS`, `rm -rf <dir>` and
`test -e <dir>; echo "exit=$?"`, `exit=1`.

### 3.4 B-TOKEN — KM1's bot's token, and the Boss's `/start`

**Only where G-LOGINS and G-SSH read PASS** (§0.6). The Executor hands the Boss, once, in Russian, in plain words, into
`logs/35-token-handover.log` with the instant, three acts and one rule:

1. **A second bot from BotFather** in Telegram — `/newbot`, any name, for example «KM1 Kalshi» — its token copied; **K2's
   bot stays K2's**.
2. **B-TOKEN**, one line in a terminal on the capture host — it asks for that token, hidden, refuses K2's bot's token,
   and writes it on the Kalshi host by exclusive create:

```
ssh -t -o LogLevel=QUIET kalshi-host 'umask 077; f=/etc/kalshi-bot/km1/telegram-token; { date -u +%FT%T.%NZ; } >> /root/tz64-work/logs/55-token.log; if test -e "$f"; then echo "TOKEN present already" | tee -a /root/tz64-work/logs/55-token.log; exit 0; fi; IFS= read -r -s -p "Токен бота KM1 от BotFather: " T; echo; case "$T" in [0-9]*:?*) printf "%s\n" "$T" > "$f.new" && chmod 0600 "$f.new" || exit 1; if cmp -s "$f.new" /etc/kalshi-bot/telegram-token; then rm -f "$f.new"; echo "TOKEN is K2s bot token, nothing written" | tee -a /root/tz64-work/logs/55-token.log; exit 1; fi; mv -n "$f.new" "$f" && test ! -e "$f.new" && echo "TOKEN written" | tee -a /root/tz64-work/logs/55-token.log;; *) rm -f "$f.new"; echo "TOKEN not a bot token, nothing written" | tee -a /root/tz64-work/logs/55-token.log; exit 1;; esac'
```

3. **`/start`** to that new bot in Telegram, from the chat he will read it in.
4. **The rule:** no deposit, withdrawal, transfer or trade of his own on the Kalshi account — both units stop on a
   balance they cannot explain (map §7 item 216).

The Executor reads `R 'tail -n 3 /root/tz64-work/logs/55-token.log; stat -c "%a %U %s"
/etc/kalshi-bot/km1/telegram-token'` every 30 s **by a background command of the session** (map §7 item 228), its output
into `logs/35-token-reads.log`, for at most 120 minutes from the handover, until `TOKEN written` or `TOKEN present
already` and `600 root` — the token's bytes never printed. **`TOKEN is K2s bot token` or `TOKEN not a bot token` has the
Executor tell the Boss once, in one line, to run B-TOKEN again with KM1's token; at the bound, BLOCKED.** B-TOKEN's
`cmp` is the one read of K2's token file, and prints nothing of either (§2).

### 3.5 B-DEPLOY — KM1's chat, its install, G-READY, G-PROVE with the Boss's «Стоп», G-HOLD, G-UNIT, G-LIVE and G-K2

**B-DEPLOY**, Appendix D, run on the Kalshi host by one line, the Executor's, into `logs/36-deploy-start.log`:

```
R 'systemd-run --unit=tz64-deploy --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz64-work/b-deploy.sh; echo "exit=$?"'
```

so that no dropped connection ends it. **Its steps, each gated on the one before it:** KH from the work tree's copy;
**G-STUDIO again**, at the install's own instant (§0.6); **G-K2 before** — K2's installed code `bbc0b7ef…`, its unit's
state, process and restarts, its stop record's ground, detail and instant, its own `status` line and its journal's last
twelve events by instant and kind, read and printed, nothing of it touched; **`find-chat`** — KM1's bot's updates read
every 30 s for at most 30 minutes, the one private chat that sent `/start` pinned; the install — KM1 found nowhere
first, then its five files `0600` in `/root/km1-bot-svc`, the unit file `0644` in `/etc/systemd/system`,
`daemon-reload`, every byte read back, the unit `loaded` and `disabled`; **MEMLOW** — `systemctl set-property` of
`MemoryLow=100M` on K2's unit and `MemoryLow=200M` on `system.slice`, then K2's unit's, `system.slice`'s, its cgroup's
`memory.low` and KM1's unit's read back as `104857600 209715200 209715200 104857600` (map §7 item 233); **G-READY**,
once (§4.1); **G-PROVE**, once (§4.2) — **the bot then asks the Boss in KM1's chat to press «Стоп» within 30 minutes**;
**G-HOLD** — started with the drill's record standing, read 45 s on: `ExecMainStatus` `3`, `NRestarts` `0`, not active,
the unit's own line `SERVE the stop record stands` and `lookups 0, requests 0`; the stop cleared by `clear-stop`;
**G-UNIT** — `enable --now`, read 60 s on: active, `NRestarts` `0`, enabled, its line `SERVE start: `, its cgroup's
`memory.low` `104857600`; **G-LIVE** — 900 s after its start: active, the same `MainPID`, `NRestarts` `0`, no stop
record, and at least two passes of the scan in its state, the host's `MemAvailable`, KM1's memory now and at its peak,
`system.slice`'s and the studio's slice's printed; **G-K2 after** — K2's code unchanged, and K2 as before, the same
process, or stopped by a record of its own whose reason is not `FOREIGN`. Its last line `B-DEPLOY END exit=0`, or `FAIL
at …` and `END exit=1` — **a FAIL after KM1 started stops it, `systemctl disable --now`, and prints its last `term`
event.**

**The Executor reads** `R 'tail -n 40 /root/tz64-work/logs/60-deploy.log'` every 60 s **by a background command of the
session** (map §7 item 228), its output into `logs/37-deploy-reads.log`, for at most 3 hours from its start — find-chat's
30 minutes, the drill's 30, G-LIVE's 15 and the prove's own — until its last line is `B-DEPLOY END exit=…`; at the
bound, BLOCKED, the unit's state read by `L "unit bound" 71-unit`. **Where the classifier refuses the line**, the Boss
runs it, unchanged, on the capture host. **Where it ends `FAIL at find-chat: no chat pinned`**, the Executor tells the
Boss once, in one line, «Отправьте /start новому боту KM1 в Telegram», and starts B-DEPLOY once more — nothing was
installed before it; a second such end is BLOCKED. **When G-PROVE writes `ASK the Boss in Telegram`**, the Executor
tells the Boss once, in Russian: «Бот KM1 просит нажать «Стоп» — нажмите в течение 30 минут в чате KM1, не K2».

### 3.6 The closing reads, K2's records published, and the Kalshi host's logs copied

`L status 70-status`; `L "unit closing" 71-unit`; `L host 72-host-after`.

**K2's records — G-K2REC, G-UPLOAD and G-DOWNLOAD, where §3.1's push was read on `origin`** (TZ-63a's §3.5, its paths
this TZ's; map §9 O2): `LI k2-records 61-k2records` (`mode_k2_records`) — **`G-K2REC PASS: N files, every count 0`**,
with its `K2 STOP` and `READING` lines, or `G-K2REC FAIL`, `exit=4`, the copies removed: nothing published, and the
report names each count that was not `0`, never the line that held it. **On PASS**, into `logs/81-k2rec-copy.log`:

```
R 'cd /root/tz64-work && tar -cf - k2-records' | tar -C /root/tz64-work -xf -; echo "tar exit=$?"
R 'cd /root/tz64-work && find k2-records -type f -exec sha256sum {} + | sort -k2' > /root/tz64-work/aux/k2rec-remote.sha; echo "exit=$?"
cd /root/tz64-work && find k2-records -type f -exec sha256sum {} + | sort -k2 > aux/k2rec-local.sha && cmp aux/k2rec-remote.sha aux/k2rec-local.sha && echo "records equal: $(wc -l < aux/k2rec-local.sha) files"
```

`tar exit=0`, `exit=0` and `records equal`, or G-K2REC reads FAIL and nothing is published. **B-UPLOAD — the Release,**
one paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz64-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-64-km1-unit | cut -f1)" = "$C" && gh release create tz-64-k2-records --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-64 K2's records" --notes-file k2-records/notes.md --latest=false >> logs/82-k2rec-upload.log 2>&1 && gh release upload tz-64-k2-records --repo seahomebatumi-ai/btc-5m-twap k2-records/k2-* >> logs/82-k2rec-upload.log 2>&1; echo "exit=$?" >> logs/82-k2rec-upload.log; date -u >> logs/82-k2rec-upload.log
```

`exit=0` and its date. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files,
one paste, and nothing else; the Release is never deleted. **G-UPLOAD and G-DOWNLOAD**, run as a background command of
the session (map §7 item 228), the block waiting 120 s itself after B-UPLOAD — an anonymous reply may be cached for 60 s
(map §6, GitHub Releases) — into `logs/83-k2rec-download.log`:

```
sleep 120 && cd /root/tz64-work && mkdir dl && for f in k2-records/k2-*; do n=${f#k2-records/}; if curl -sSfL --retry 3 -o "dl/$n" "https://github.com/seahomebatumi-ai/btc-5m-twap/releases/download/tz-64-k2-records/$n" && cmp -s "$f" "dl/$n"; then echo "G-DOWNLOAD $n equal"; else echo "G-DOWNLOAD $n FAIL"; fi; done >> logs/83-k2rec-download.log 2>&1; gh release view tz-64-k2-records --repo seahomebatumi-ai/btc-5m-twap --json assets,tagName,isDraft --jq '"assets " + (.assets | length | tostring) + "; tag " + .tagName + "; draft " + (.isDraft | tostring)' >> logs/83-k2rec-download.log 2>&1; echo "exit=$?" >> logs/83-k2rec-download.log
```

**G-UPLOAD PASS:** B-UPLOAD's `exit=0`, and the Release read with as many assets as `k2-records/` holds files named
`k2-*`, its tag `tz-64-k2-records`, `draft false`. **G-DOWNLOAD PASS:** every one of those files `equal`. **G-K2REC,
G-UPLOAD and G-DOWNLOAD judge K2's records alone: their FAIL changes nothing of KM1's or K2's**, and the report says
which failed; where §3.1's push was not read, none runs and the report says so.

**The Kalshi host's logs**, into `logs/80-kh-copy.log`: `R 'cd
/root/tz64-work && tar -cf - logs' | tar -C /root/tz64-work -xf - --one-top-level=kh` and `R 'cd /root/tz64-work &&
find logs -type f -exec sha256sum {} + | sort -k2' > /root/tz64-work/aux/kh-remote.sha` beside `cd /root/tz64-work/kh
&& find logs -type f -exec sha256sum {} + | sort -k2 > /root/tz64-work/aux/kh-local.sha`, and `cmp` of the two — equal,
or BLOCKED. Into `logs/90-closing.log`: §0.3's reads again; `R 'ls -la /etc/kalshi-bot /etc/kalshi-bot/km1; systemctl
show k2-bot.service km1-bot.service -p Id -p ActiveState -p MainPID -p NRestarts -p UnitFileState'` — names, modes,
sizes and states alone; and contract §4.2's separation self-check. **G-PRINT**, into `logs/99-selfcheck.log`, over every
log of both work trees:

```
cd /root/tz64-work && for f in logs/*.log kh/logs/*.log; do [ -f "$f" ] || continue; a=$(grep -E -o '([0-9]{1,3}\.){3}[0-9]{1,3}' "$f" | grep -v -E -x '0\.0\.0\.0|127\.0\.0\.1' | wc -l); b=$(grep -E -c '[0-9]{8,10}:[A-Za-z0-9_-]{35}' "$f"); c=$(grep -c -e '-----BEGIN [A-Z ]*PRIVATE KEY' "$f"); case "$f" in logs/03-host-gate.log|logs/30-scratch.log|logs/32-reclaim-scratch.log|logs/90-closing.log) d=-;; *) d=$(grep -E -c '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' "$f");; esac; echo "$f ipv4 $a token $b private-key $c uuid $d"; done >> logs/99-selfcheck.log 2>&1
```

**`0` of each form in every line, G-PRINT** — the four logs whose UUIDs are session directories' names, printed by this
TZ's own reads, `-` for the UUID (map §7 item 221) — or the report names the file and the form, and §9 copies nothing
printed whole.

---

## 4. The gates — fixed here, before any of their data exists

| gate | its checks | where |
|---|---|---|
| FINGERPRINT, NUMBER, refs | §0.2, §0.5 | `mode_fingerprint`, `mode_number`, `mode_refs` |
| H1 to H5, memory, disk | §0.3 | the shell |
| access, the copy | §0.6: the Executor's key, the pinned host key, the work tree absent, KM1's key present, its token, chat, code, record and unit absent, K2's code `bbc0b7ef…`, the room on `/`; the eight files at §0.1's SHA-256 | the shell |
| **KH** | `KH1` to `KH5`, `5 of 5` | KM1's `mode_host` |
| **G-LOGINS** | `L1` to `L5`, `5 of 5` | K2's `mode_logins` |
| **G-SSH** | `publickey` alone, from outside | the instrument's `mode_methods` |
| **G-STUDIO** | the studio not installed, or its `15 of 15` conditions hold (map §7 item 233) | the instrument's `mode_studio`, at §0.6 and B-DEPLOY step 0 |
| the branch | §3.1: three files, the push, the pull request | the shell |
| SELFTEST | `34 of 34`, and `92` on each host | §3.2 |
| B-TOKEN | `TOKEN written` or `TOKEN present already`, `600 root` | §3.4 |
| **G-K2 before** | K2's installed code `bbc0b7ef…`; its state, stop record, `status` and journal's last events printed | B-DEPLOY step 1 |
| find-chat | `CHAT pinned` | B-DEPLOY step 2 |
| the install | KM1 found nowhere; five files and the unit file byte for byte; `loaded`, `disabled` | B-DEPLOY step 3 |
| **MEMLOW** | `104857600 209715200 209715200 104857600` — K2's unit, `system.slice`, its cgroup, KM1's unit | B-DEPLOY step 3b |
| **G-READY** | `R1` to `R6`, `6 of 6` | `ready_flow` |
| **G-PROVE** | **G-POST**, **G-REST**, **G-CROSS**, **G-CANCEL**, **G-STOP**, **G-LEDGER**; **G-FILL** and **G-FEE** where a bid filled; `G-PROVE PASS` | `prove_flow` |
| **G-HOLD** | exit `3`, `NRestarts` `0`, not active, no request | B-DEPLOY step 6 |
| **G-UNIT** | active, `NRestarts` `0`, enabled, its start line, its cgroup's `memory.low` `104857600` | B-DEPLOY step 7 |
| **G-LIVE** | at 900 s: active, the same `MainPID`, `NRestarts` `0`, no stop record, two passes of the scan | B-DEPLOY step 8 |
| **G-K2 after** | K2's code unchanged; K2 as before, or stopped on a ground of its own, not `FOREIGN` | B-DEPLOY step 8 |
| **G-K2REC**, **G-UPLOAD**, **G-DOWNLOAD** | every count `0`; the Release's assets, tag and `draft false`; every asset equal | §3.6 |
| G-PRINT | `0` of each form | §3.6 |

### 4.1 G-READY — the account as KM1 starts on it

`ready_flow`, once, by B-DEPLOY's `eng ready` — and again inside `prove_flow` before its first order: **R1** the
exchange trading; **R2** this key restricted to subaccount `1` — Kalshi's listing of subaccount balances holds its rows
alone, as TZ-63 measured for this key; **R3** subaccount `1`'s cash on shard `0` at least `50` USD; **R4** no resting
order of subaccount `1`; **R5** no open position of subaccount `1`; **R6** the bot answers, its chat pinned. It prints
**`API KEYS read by this key`** — Kalshi's answer to KM1's `GET /api_keys`, its status, this key's listed name, scopes
and subaccount where it is listed, and the attestation's end or `unread` — deciding nothing (map §7 item 225's rule),
and the account's facts. `G-READY PASS: 6 of 6`, `exit=0`, goes on; any FAIL is B-DEPLOY's FAIL before anything of KM1's
runs.

### 4.2 G-PROVE — KM1's order path on the venue, by its own code

`prove_flow`, once for this code, by B-DEPLOY's `eng prove`: G-READY again; one message to KM1's chat; its state begun —
the ceiling the smaller of `50` USD and R3's cash; **one pass of the unit's own scan, placing at most three first bids**
(`PROVE_ORDERS`), each a key's, by its own `place`:

- **G-POST** — at least one bid placed and answered `live`;
- **G-REST** — every live bid listed among subaccount `1`'s resting orders, within `30` reads a second apart;
- **G-CROSS** — a post-only bid at the favourite's ask, on the first bid's market, refused by the venue, `post only
  cross` (`cross_try`): where it rests instead because the book moved, it is cancelled by its id at once and tried
  again, twice at most;
- **G-CANCEL** — the first bid cancelled by its id naming subaccount `1`, gone from the resting orders and its record
  final, its final fill the count less what the cancel reduced, each within `30` reads;
- **G-STOP** — **the ask of the Boss printed to the log, `ASK the Boss in Telegram: …`, before it is sent** (map §7
  item 221); the unit's own loop runs until his «Стоп», for at most `1,800` s — every resting bid cancelled naming
  subaccount `1`, none resting by a read, the stop record `drill` written;
- **G-LEDGER** — after the drill, within `30` reads `1.1` s apart: every order's record final, the fills and settlements
  read, each closed order's fill equal to its fills, the positions of markets not settled equal to the fills, and the
  cash of subaccount `1`'s row reconciled with the start's less out plus back (`final_reads`);
- **G-FILL** and **G-FEE**, where a bid filled before the drill's end: the fill confirmed by the order's record and the
  positions, and its fee at or under Kalshi's taker model and a centicent — `0` expected on a `quadratic` series, and
  measured here. **Where no bid filled, both read `none - no bid filled in the prove`, and PASS stands without them:** a
  maker's fill is the market's to give, not the prove's to force; every reading of a fill KM1 makes runs again in the
  unit's loop against the venue's lag — a fill read again until listed, an order missing `30` s before it is read by
  its id, a strike only while Kalshi's records stand still — which its self-test proves on a stand-in that serves each
  lag as measured (CANON PART VI's sixth rule; map §7 items 225 and 226).

**`G-PROVE PASS`** where G-POST to G-LEDGER pass and neither G-FILL nor G-FEE reads FAIL; its record
`/var/lib/km1-bot/prove-1.json`; `exit=0`. **Any other end:** every resting order of subaccount `1` cancelled and read
gone, a stop record `prove`, `exit=4` — B-DEPLOY's FAIL, KM1 never started (§1.7). **Where a step rests on a venue
behaviour not measured** (map §7 items 191 and 225) — a read of the account naming subaccount `1` by KM1's key, its
orders, the batch order books with a signed key, the words of a post-only refusal, the cancel by id naming subaccount
`1`, `GET /api_keys` by a restricted key — **its refusal reads FAIL at its own gate, and the run does exactly what this
section says for that gate**; the report quotes Kalshi's words.

### 4.3 What the readings decide — G-DEPLOY

**G-DEPLOY PASS** where every gate from FINGERPRINT to G-K2 after reads PASS: KM1 quotes the favourite from subaccount
`1` — **its reading, at every 100th unit, is the next step** (§1.5; map §9 O9), and **TZ-60 is written after this
report's verdict** (map §9 O3). **G-K2REC, G-UPLOAD and G-DOWNLOAD are not part of G-DEPLOY**: they decide whether K2's
official reading stands on public bytes at this report's verdict (§1.10; CANON hard rule 16), and a FAIL of theirs puts
K2's records into a later TZ. **BLOCKED** at the first that does not, as §0, §3 and B-DEPLOY say: before the install,
nothing of KM1's exists but its token and chat; after the install and before G-UNIT, KM1 stays installed and disabled,
its stop record standing where G-PROVE failed; after G-UNIT, KM1 stopped and disabled by `systemctl disable --now`, its
bids cancelled by its own `shutdown`, read from its last `term` event.

### 4.4 The stops — CANON hard rule 14

**KM1 stops itself** as §1.3, §1.5 and §1.7 fix — each a stop record, exit `3`, every resting order of subaccount `1`
cancelled and read gone. **The Boss's own stops:** «Стоп» in KM1's chat; `systemctl disable --now km1-bot.service` on
the host, which KM1 answers by cancelling every resting order of subaccount `1` before it exits; and KM1's key's
deletion in his Kalshi account. **B-DEPLOY's FAIL after KM1's start stops it, `systemctl disable --now`,** verified by
`systemctl show`, KM1's `status` and its last `term` event. **K2's stop record stands, untouched; nothing of this TZ
clears it.**

---

## 5. The files

**Appendix A — `engine/km1-bot.py`**, KM1's unit (§1): modes `serve`, `host`, `find-chat`, `ready`, `prove`,
`clear-stop`, `status`, `unit LABEL` and `selftest`; the standard library alone; TZ-58's, K0's and K2's files loaded by
name, each by its SHA-256; its own audit hook, a policy per mode. **Its `selftest`, 92 checks**, runs every flow
under its own mode's audit policy on a temporary tree (map §7 item 219) against a stand-in of Kalshi and Telegram that
serves what was measured — orders listed two reads after they are placed and a cancelled one still listed two more,
fills listed after their own lag, a settlement credited at once and listed reads later (map §7 item 226), a read naming
another subaccount refused `403` as TZ-63 measured, `GET /api_keys` refused or answered: the literals, the loader and
K2's names; `target`, the order's body, the reserve, the window's end and the crossing price; the hook's refusals in
every mode and the null device; `find-chat`, `ready` short of cash and funded, the prove with a fill during its drill
and «Стоп», G-HOLD and `clear-stop`; and `serve` — placement, a key topped up on its own market, a refusal, a `429`, a
cross, re-pricing up and down and out of the band, a partial and a whole fill, settlements, «Статус», the digest, **a
settlement six reads late with a fill listed between and no stop**, the stops `UNRECONCILED`, `FOREIGN` and `TAKER`, a
restart with one order found and one lost, the attestation's margin, «Стоп» naming subaccount `1`, the expiry,
**systemd's `SIGTERM` cancelling every bid with no stop record**, **an unexpected error cancelling every bid before it
is raised**, a losing run stopping `NO EARN` or `LOSS` inside the ceiling, **every request of the account naming
subaccount `1`**, **a prove with no «Стоп» in its wait cancelling its bids**, **a stop naming what it holds, not yet
settled**, and the modes `unit` and `host` each under its own policy, `systemctl` stood in by a script — `PASS` in the
Architect's runs, 2026-12-06, on Python 3.12.3 and 3.13.18. **The Architect put each of six defects back into this
text's code and ran it, 2026-12-06, Python 3.13.18 — each fails the test at its own check:** K2's strike rule, a strike
on every read apart, at "a settlement six reads late, a fill listed between: no stop"; `target` counting KM1's own bid,
at "alone at our level we leave it; beside others we stay"; a cancel by id naming no subaccount, at "every request of
the account's but its subaccounts' balances named subaccount 1"; `book_cycle` without its series check, at "its bid
cancelled an hour before the end"; `run` without its `SIGTERM` branch, at "SIGTERM: every bid of subaccount 1 cancelled
and read gone"; and `prove_flow` without its cancel on failure, at "a prove with no «Стоп» in its wait". **Appendix B —
`research/tz64-km1-unit.py`**, the instrument: TZ-63a's capture-host modes under this TZ's names — `fingerprint`,
`number`, `refs`, `methods`, `scratch`, `reclaim`; on the Kalshi host `studio`, G-STUDIO, and `k2-records`, TZ-63a's
`records_flow` loaded from TZ-63a's frozen file by its SHA-256; its `selftest`, **34 checks** — among them the hook's
rules for both new modes, the listeners and apt's history parsed, the fifteen conditions holding on a fit host and each
of seventeen breaches failing its own condition alone, the Release's notes, TZ-63a's file loaded and another refused,
and K2's records' copies left to the Release only where every one's download is equal. **Appendix C —
`deploy/systemd/km1-bot.service`**, KM1's unit file: `Restart=on-failure`, `RestartSec=60`, `RestartPreventExitStatus=2
3`, `TimeoutStopSec=90`, `MemoryMax=192M`, `MemoryLow=100M`, `ProtectSystem=strict` with `/var/lib/km1-bot` writable.
**Appendix D — `b-deploy.sh`**, B-DEPLOY, on the stage alone.

---

## 6. Cost

**Compute:** KM1's `selftest` about `276` s of wall clock and `14` s of the processor in the Architect's runs, most of
it the syncs of its journal's appends; the instrument's `selftest` under 2 s; `fingerprint` under 2 s over the 85 rows'
files; `studio` under 30 s, `docker inspect` of every container its longest call at 60 s; `k2-records` under 10 s over
K2's record — about `1,500,000` bytes a day of its run [estimate: TZ-63a's copy, 2026-11-30] — and G-DOWNLOAD's wait
`120` s with its downloads; `number`, `refs` and `scratch` under 5 s; `reclaim` under 5 s a tree; `methods` at most 60
s; `host` under 2 s; `logins` under 60 s at the journal's `512M` bound; `ready` six reads; `prove` — one pass of the
scan, the listing's pages `0.1` s apart and the books of its candidates `100` a read, about two minutes [estimate: 144
pages of the listing of 2026-11-30], three bids, at most `30` reads for each of G-REST and G-CANCEL, at most `30` ledger
reads `1.1` s apart and the drill's wait. **No check reaches `3,600` s of compute.** **Waits, not compute:** find-chat
at most 30 minutes; the drill at most 30; G-LIVE 15; B-TOKEN's reads at most 2 hours; B-DEPLOY's reads at most 3.
**Fail-fast bounds, each derived:** `READS` `30` × `READ_GAP_S` `1` s, G-REST's and G-CANCEL's; `READS` ×
`BALANCE_GAP_S` `1.1` s, G-LEDGER's; `DRILL_WAIT_S` `1,800`; find-chat's `1,800`; G-HOLD `45` s and G-UNIT `60` s,
TZ-59b's; G-LIVE `900` s, three of `SCAN_S` `300`; B-DEPLOY's read 3 hours = find-chat's 30 min + the drill's 30 +
G-LIVE's 15 + the steps' own and a margin. **The host, one processor:** KM1's pass of the listing parses about `280` MB
of JSON every `300` s, sent compressed (`Accept-Encoding: gzip`) [estimate: a page of 1,000 markets `1,947,118` bytes in
the Architect's read of 2026-11-30] — a few seconds of the processor a pass, K2 stopped beside it and the studio's slice
at `CPUWeight` `20` (map §7 item 233); its requests at most `20` a second against the account's `30` a second at
Kalshi's Advanced tier (map §6, Kalshi's subaccounts and keys).

---

## 7. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit; the report quotes each.

- **V1** `ready=1` and `exit=0` of §0.0; §0.1's nine `created` lines at their SHA-256.
- **V2** `FINGERPRINT PASS: revision 2026-12-06-b; anchors 6 of 6, 4 re-derived; rows 85: frozen 82 of 82 equal,
  tracked 2, reported 1`, at §0.2 and §3.1.
- **V3** H1 to H5, the memory and disk gates: eight checks of §0.3; TZ-69's tree printed.
- **V4** `NUMBER PASS - 2 of 2`; `refs/heads/tz-64-km1-unit absent`.
- **V5** §0.6: `exit=0`, the two fingerprints, `root`, `work tree exit=1`, KM1's key present and its token, chat, code,
  record and unit absent, K2's code `bbc0b7ef…`, the room on `/`; the copy's eight SHA-256 equal.
- **V6** `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`; `G-SSH publickey alone, from outside: PASS`; `G-STUDIO PASS` —
  the studio not installed, or `15 of 15 conditions hold` with each `STUDIO PASS` line.
- **V7** the branch's three files at §0.1's SHA-256, `diff --stat` naming them alone; the push and its commit on
  `origin`; the pull request.
- **V8** `SELFTEST PASS: 34 checks, 34 passed`; `SELFTEST PASS: 92 checks` on each host.
- **V9** B-TOKEN's `TOKEN written`, `600 root`.
- **V10** B-DEPLOY: `G-STUDIO PASS` again; `G-K2 before` with K2's state, its stop record's ground, detail and instant,
  its `status` line and its journal's last events; `CHAT pinned`; the install's `OK` lines, five for the staged bytes
  and five for the installed; `MEMLOW … 104857600 209715200 209715200 104857600`; `G-READY PASS: 6 of 6`
  with its `API KEYS` and `ACCOUNT` lines; every `PROVE` line and every gate line of G-PROVE, the ask's line with its
  instant, the drill's seconds, `G-PROVE PASS`; `G-HOLD PASS`; `CLEARED the stop record drill`; `G-UNIT PASS`; `G-LIVE
  PASS` with the passes of the scan and its memory line; `G-K2 PASS`; `B-DEPLOY END exit=0`.
- **V11** `G-K2REC PASS: N files, every count 0` with its `K2 STOP` and `READING` lines; `records equal`; B-UPLOAD's
  `exit=0`; the Release's assets, tag and `draft false`; every `G-DOWNLOAD … equal`; the Kalshi host's logs copied,
  `cmp` equal; G-PRINT `0` of each form; contract §4.2's separation self-check.
- **V12** §9: both work trees removed, `exit=1` each; `RECLAIM PASS`; the two worktrees map §3 registers.

---

## 8. The report

`CryptoReports/TZ-64-km1-unit-report.md`, contract §8's sections in their order. **§2 Measurements** gives, beside §7's
lines: **the Kalshi host** — `40-host.log`, `41-logins.log`, `42-studio.log` and `72-host-after.log` whole, and
`08-methods.log`; **K2** — `61-k2records.log` whole, with its stop and its reading, and the Release's tag and assets;
**KM1** — `60-deploy.log` whole: G-K2 before, find-chat, the install, G-READY, G-PROVE's every line, G-HOLD, the clear,
G-UNIT, G-LIVE and G-K2 after, with the relay's instant and the Boss's press; `70-status.log` and `71-unit.log`; **the
capture host** — §0.3's and §3.6's reads, the room and its margin; and **every free-space and `MemAvailable` read**,
with its instant and its bound. **§4 Gate** states the reading — G-DEPLOY PASS or BLOCKED — in its first line, **with
G-PROVE's bids — market, side, price and status — its cross, its cancel and its fills in the next, and Kalshi's answer
to KM1's `GET /api_keys` in the third, and K2's stop's ground, detail and instant and its reading, as its record holds
them, in the fourth.** **§6** names every departure, every command beyond this text, every refusal by the classifier
with the block, its words and who ran it, and every block run by the Boss with its instant — and, where G-LOGINS read
FAIL, first, the Boss's act: delete `k1-stockholm` and `km1-stockholm` in his Kalshi account. **The report prints no
address of either host, no private key, token, chat id or bot name, and no Key ID or order id beyond its first eight
characters** — G-PRINT asserts the logs it quotes carry none.

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

**The Kalshi host, after §3.6's copy — and not at all where `tz64-deploy` read `active` at the bound (§3.5), which the
report names for the next TZ to reclaim:** `R 'rm -rf /root/tz64-work; test -e /root/tz64-work; echo "exit=$?"'` into
`logs/95-kh-reclaim.log`, `exit=1`. **Nothing of K2's or KM1's is removed:** `/root/k2-bot-svc`, `/root/km1-bot-svc`,
both unit files, `/var/lib/k2-bot`, `/var/lib/km1-bot` and `/etc/kalshi-bot` stay. **The capture host:** B-RECLAIM-OWN,
once the report is drafted and before it is committed — `cd /root/tz64-work && I reclaim /root/tz64-work` into
`S/reclaim.log` — every file of the work tree but the worktree's and the self-test's copied into `/root/btc-forensics/`
by exclusive create, each by its SHA-256 — **K2's records' copies, `k2-records/` and `dl/`, left to the Release
`tz-64-k2-records` where every copy's anonymous download in `dl/` is equal to it, and copied otherwise** (map §7 item
167; `released`) — `RECLAIM PASS`; then `git -C /root/btc-5m-twap worktree remove /root/tz64-work/wt`, `cd / && rm -rf
/root/tz64-work`, `test -e /root/tz64-work; echo "exit=$?"`, `exit=1`, and `git -C /root/btc-5m-twap worktree list`
printing the primary checkout and `/root/btc-recorder-svc`, the two map §3 registers (map §7 item 221). The report
quotes `S/reclaim.log` and names every file §3.3 and B-RECLAIM-OWN copied and the forensic store's count before and
after; the session's own scratchpad directory is reclaimed by the next TZ (map §7 item 150).

---
## 10. Pre-send checks

Performed by the Architect on 2026-12-06 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI). This text replaces the first, built on revision `2026-12-05-b` and never uploaded.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-64-km1-unit.md` and `SYSTEM-MAP.md`, read; `engine/km1-bot.py`, `research/tz64-km1-unit.py`, `deploy/systemd/km1-bot.service`, new on the branch; `engine/k2-bot.py`, `research/tz56-k0-favourite.py`, `research/tz58-kalshi-host.py` and `research/tz63a-k2-balance.py`, read and staged; the four anchor files, read by `fingerprint`; `research/tz33-reward-book-capture.py`, cited; `CryptoTZ/TZ-59b-k2-unit.md`, `CryptoTZ/TZ-63a-k2-balance.md`, `CryptoReports/TZ-62-km0-maker-report.md`, read; `CryptoReports/TZ-64-km1-unit-report.md`, written; `engine/km1-bot.service`, `engine/tz56-k0-favourite.py` and `engine/tz58-kalshi-host.py` are the stage's copies, not repository paths. **Entry points:** the instrument's nine modes, `studio` and `k2-records` among them; KM1's nine; K2's `logins` and `status`; `b-deploy.sh`. **Outputs:** the two work trees, the stage and the worktree; KM1's files on the Kalshi host; two `MemoryLow` drop-ins under `/etc/systemd/system.control/`; the Release `tz-64-k2-records`; the forensic copies; the report. **Against §2's prohibitions, by path and by content class:** item 1 — three new files and the report, none modified; item 2 — every read of K2's trees the body makes is in §2's Kalshi-host list by name: §0.6's three, B-TOKEN's `cmp`, G-K2's stop record, `status` and journal events, G-STUDIO's hash of K2's unit file, §3.6's `k2-records` and listing — exempted in item 2 itself for `k2-records`; items 3 and 4 — every request is KM1's, Telegram's by KM1's token, GitHub's by `git`, `gh` and `curl` for the branch, the pull request and the Release, each named; item 5 — every process named in its list, `systemctl` and `docker` in `studio`; item 6 — the outputs that carry a price, a fill or an outcome: KM1's `PROVE` line, `status` and last `term` event, and K2's records, which leave the host only as `records_flow` masked them, each named in item 6 with what it prints; K2's fills and settlements are its own reading's alone (CANON §1.8), and publishing them is that reading's input (map §7 item 218); item 7 — the Release is assets, not git history. **No intersection left.** |
| **C2** | origin of every expectation | **§5:** `92` checks and `34` — the self-tests of Appendices A and B, the counts their own code asserts, quoted from those appendices and counted by the Architect's runs on their final bytes, each under Python 3.12.3 and 3.13.18; the unit file's values, `MemoryLow=100M` among them — quoted from Appendix C. **§7:** V1's nine SHA-256 and `658,219` bytes — computed by the Architect with `hashlib` over the appendices as extracted by §0.1's own script, run unchanged on a clone of `main` at `8fafb95` with this file and the map added, the four frozen files' quoted from map §0's rows; V2's revision and `85`, `82`, `2`, `1` — quoted from map §0, `2026-12-06-b`, and re-derived by the rehearsal's `fingerprint`; V5's `bbc0b7ef…` — map §0's row; `2,247,483,648` — Appendix A's `DISK_FLOOR`; V6's `15 of 15` — `studio_judge`'s own rows, asserted by the self-test; V10's MEMLOW line — computed: `100 × 1,048,576 = 104,857,600` and `200 × 1,048,576 = 209,715,200`, systemd's `M` of 1,024²; G-STUDIO's limits — item 233's `550M`, `600M`, `1.5G`, `20`, `20`, computed as `576,716,800`, `629,145,600` and `1,610,612,736`; `6,000,000,000` — item 233's 6 GB read as 10⁹ bytes each, stated in the code; TZ-58's three drop-ins' SHA-256 — quoted from `research/tz58-kalshi-host.py` at `8db15b71…`, its `SSHD_SHA256`, `JOURNALD_SHA256` and `SYSCTL_SHA256`; K2's unit file's and TZ-63a's file's — map §0's rows; the swap's `2,516,582,400` and `vm.swappiness` `10` — map §6, the Kalshi host. **No expectation depends on a quantity this TZ measures:** the bids, the fills, the passes of the scan, K2's state and stop, the records' count and size and the Release's assets stand as relations — at least one, at least two, as before or a ground of its own, as many assets as files — that hold for every admissible value. The floors re-derived: `2 × ⌈56,000,000 × 1.199⌉ = 134,288,000`; `7,300,000,000 + 445,535,636 + 100,000,000 = 7,845,535,636`; the session's writes `25,003,103 + 658,219 + 40,000,000 + 5,000,000 + 5,000,000 = 75,661,322`, under `100,000,000`, the worktree's `25,003,103` from `main`'s `24,454,249` less its map and plus this revision, this file and the three new files. |
| **C3** | shape of every diff | `engine/km1-bot.py`, `research/tz64-km1-unit.py` and `deploy/systemd/km1-bot.service` are new: no committed line replaced — none. The words "insertions only" appear nowhere in this file. |
| **C4** | cost of every check | §6, each at its population's upper bound: KM1's `selftest` `278` s of the wall clock at most in the Architect's runs, its own fixed population; the instrument's under 2 s; `fingerprint` under 2 s over 85 rows; `studio` under 30 s and at most `160` s by its calls' timeouts — three `systemctl` and two `docker` calls at `20` s, `docker inspect` at `60`; `k2-records` under 10 s over K2's record at about `1,500,000` bytes a day of its run [estimate: TZ-63a's copy of 2026-11-30], seven days at most; G-DOWNLOAD's wait `120` s; `logins` under 60 s at the journal's `512M`; **the prove's pass of the scan at its cap, `400` pages, every market of them a candidate — `4,400` requests at the pacing's `0.1` s and Kalshi's answer, under `0.7` s each, under `3,100` s**; G-REST and G-CANCEL `30` × `1` s each; G-LEDGER `30` × `1.1` s; the drill `1,800` s, a wait. **No check reaches `3,600` s of compute.** Each fail-fast bound in §6 is derived beside it. |
| **C5** | every count | Re-derived from the sets this file defines: §0.1 — nine files, eight rows of its table, one row two paths; `658,219` bytes their sum; §0.3 — eight checks, H2 two, and six units printed; §0.6 — eight files copied, five in `engine/`, `b-deploy.sh` and two in `research/`; eight abbreviations, `LK` and `LI` among them; §1.8 — 73 of K2's names, `K2_NAMES` counted; §1.10 and G-STUDIO — fifteen conditions, `studio_judge`'s rows, and seventeen breaches in the self-test, each counted in its code; §3.5 — five files installed; MEMLOW — four values; §4.2 — three first bids, `PROVE_ORDERS`; §5 — six defects, each run; G-PRINT's four exempt logs; §3's table — `42-studio.log`, `61-k2records.log`, `81-` to `83-` new; §7 — V1 to V12. **Every literal changed while this file was written again was searched across it** — the self-tests' counts, the map's revision, the rows, the stage's files and bytes, the copy's files, the abbreviations and the hashes, each filled from one source by the assembly. |
| **C6** | every population | The power table — units simulated from the first targets of the 298 markets of the Architect's book reads of 2026-11-30, 400 runs a point; KM0's `+2.72` — TZ-62's 5,000 members; item 229's figures — TZ-56a's 7,935 draws and their maker members; K2's `−2.61` and 593 — TZ-63a's records to 12:20 UTC on 2026-11-30; K2's records' size — TZ-63a's copy of one day; "222 keys", "294 to 297" and "about `1.7` a market an hour" — the Architect's reads of 2026-11-30, as §1 names them; the peaks — the Architect's runs of the named code on 2026-12-06; map §6's free bytes and memory — TZ-59b's reads, before the studio. |
| **C7** | every signature and every behaviour | Read at `origin/main`, `8fafb95`. **`research/tz63a-k2-balance.py` at `6fdd0661…`:** `def records_flow(var, etc, dest, clock=time.time)` — `keep, left = record_files(var)`, each of `SECRETS` read by `read_text` and an empty one listed `unread`, `os.mkdir(dest)`, every kept file read, `masked`, written by `"xb"`, `ok = not unread and set(RECORDS_NEED) <= set(keep) and all(v == 0 for v in counts.values())`, the manifest and `notes.md` written where `ok`, `shutil.rmtree(dest)` otherwise, `return ok, rows, counts, left, unread`; `SECRETS = ("telegram-token", "chat-id", "key-id", "km1/key-id")`; `MANIFEST = "k2-records-manifest.txt"`; `K2_VAR`, `K2_ETC`; its module installs `sys.addaudithook(_audit)`, a no-op while its `MODE[0]` is `None`, as `load_tz63a` leaves it. **`engine/k2-bot.py` at `bbc0b7ef…`:** `def mode_status(paths=P)` — its state, `replay_orders` and `out("STATUS started …; reading %s; stop %s")`, no request; `def write_stop(paths, rec)` — `write_private(paths.stop, …)` by exclusive create, `stop.json`, read by G-K2; `Journal.write` — `rec = {"t": round(t, 3), "k": kind}`, read by `k2tail`; `def stop(self, reason, detail="")` — its message "Открытые позиции держатся до расчёта"; `def positions_of(keys, fills, settles)` — `key`, `ticker`, `day`, `side`, `count`, `price`, `settled`, which `open_lines` reads; and, as the first text read them, `market_ok`, `market_end`, `in_window`, `key_of`, `series_allowed`, `ledger`, `recon_reading`, `sub_cash`, `units_of`, `x_of`, `check_reading`, `kh_checks`, `mode_logins` and `floors`. **`research/tz58-kalshi-host.py` at `8db15b71…`:** `def call(self, method, path, query=None, body=None, signed=True)`; `SSHD_SHA256`, `JOURNALD_SHA256`, `SYSCTL_SHA256` and their paths. **KM1's own functions,** Appendix A, read against every sentence of §1, §4 and §5 that names them, `open_lines` and `status_text` among them — `return "\n".join(lines + self.open_lines())`. **The instrument's,** Appendix B: `studio_facts`, `studio_judge`, `mode_studio`, `load_tz63a`, `k2_notes`, `mode_k2_records`, `released`, `mode_reclaim`, `policy` and `_write_ok`. Sentences rewritten in this pass: K2 stopped wherever the first text had it running beside KM1; the authorization's K2 modes and the instrument's; §2's reads of K2's tree; and the copy's eight files. |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-06-a` and as this revision moves it: 89, 98, 118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 167, 174, 175, 177, 191, 212, 216, 218 to 229, 233 and 235 to 237 — item 167 applied by `reclaim`'s `released`; item 189 read and left out — no mode of this run asks the Boss at a terminal: B-TOKEN asks by the shell's own `read`, as TZ-59b's did. **Duties discharged before this TZ (CANON PART VI's fifth rule):** item 233's, "TZ-64's host gate reads the host against (1) to (9)" — §0.6 and B-DEPLOY's G-STUDIO, (3), (8) and (9) printed as no state shows them, and `MemoryLow` set and read — re-scoped in item 233's note of this revision; item 223's barred figures — §1.2; item 221's ask printed before it is sent — §4.2; item 226's strike rule — KM1's code, and K2's at its restart; item 212's logins — G-LOGINS; item 218's inputs — §3.6. Map §0, §1, §3, §4, §5, §6's rows by name, §8 and §9's rows; the contract's §1 steps 1 to 4, §4.2, §5, §8 and §10; CANON hard rules 2, 5, 13 to 17, PART II, PART III, PART IV's control, PART VI's fourth, fifth and sixth rules, §1.6 and §1.8; TZ-58's header on Kalshi's maintenance and §1.4; TZ-59b's and TZ-63a's §0, §3 and appendices, TZ-63a's §3.5; TZ-62's report. **No word of the Boss's is quoted.** Every internal reference, §0 to §10, resolves to a heading of this file. |

**Unperformed checks:** none. **Measured beside them, deciding nothing:** KM1's self-test, `92` checks, PASS under Python
3.12.3 and 3.13.18 on Appendix A's bytes, and each of the six defects put back failing it at its own check; the
instrument's, `34` checks, PASS under both; §0.1's script, the instrument's `fingerprint`, `number` and `refs`,
rehearsed on a clone of `main` at `8fafb95` with this file and the map added — nine files at their hashes, `FINGERPRINT
PASS: revision 2026-12-06-b; anchors 6 of 6, 4 re-derived; rows 85: frozen 82 of 82 equal, tracked 2, reported 1`,
`NUMBER PASS - 2 of 2`, the branch absent; `studio` and `k2-records` run on a stand-in of the Kalshi host's files — the
records copied with every UUID cut and every count `0`, the hook refusing nothing.

## Appendix A — `engine/km1-bot.py`, KM1's unit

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
                   chat. It stops - every resting order of subaccount 1 cancelled and read gone, a stop record that
                   holds across restarts and boots, exit 3 - on «Стоп», on its realized loss reaching its stop, on KM1
                   reading NO EARN, on its money and the venue's cash apart RECON_STRIKES reads running with no record
                   of the venue's new since the read before, on a fill, settlement or resting order not its own, on a
                   fill of its that took liquidity, on a fill unconfirmed for PENDING_MAX_S, on its key refused, on the
                   clock and on the disk floor. systemd's SIGTERM is read at the next safe point: every resting order
                   of subaccount 1 cancelled and read gone, no stop record, exit 0; an unexpected error cancels them
                   before it is raised.
    host           KH: this host's identity - the Kalshi host and no other; exit 1 BLOCKED on FAIL
    find-chat      the bot's chat pinned: the one private chat that sent /start in its last day of updates
    ready          G-READY: the account and the bot read; exit 4 on FAIL
    prove          G-PROVE: the unit's own request path before it starts - the reads, Telegram, one scan placing at
                   most PROVE_ORDERS bids through the unit's own order path, each read resting; a post-only bid priced
                   at the favourite's ask refused by the venue; one bid cancelled by its id and read gone, its record
                   final; then the unit's own loop with the bids resting, and the stop's drill: the Boss's «Стоп»,
                   every resting order of subaccount 1 cancelled, the stop record written; then every order's record
                   final, the fills confirmed and the cash reconciled. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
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

Written for CryptoTZ/TZ-64-km1-unit.md. The TZ is the specification.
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

FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "tz56": ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
          "k2": ("k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906")}
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi", "mask",
              "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
TZ56_NAMES = ["C60", "ALPHA_INV", "dec60", "bet_log", "threshold", "reading"]
K2_NAMES = ["ATTESTED", "ATTEST_MARGIN_S", "CAPTURE_MARK", "CENTICENT", "CLOSE_GUARD_S", "Conn4", "HOST_KEY_DIR",
            "Journal", "KALSHI_HOST_KEY", "KEYBOARD", "LATE_S", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "LOOKAHEAD_S",
            "Link", "PRIMARY", "SETTLE_LAG_S", "SHARD", "TAKER", "Tg", "TgError", "WINDOW_S", "append_order",
            "chat_commands", "check_reading", "day_end", "day_text", "disk_available", "ensure_dir", "event_part",
            "fee_model", "file_state", "fill_row", "first_label", "floors", "fr", "fx", "host_keys", "in_window",
            "iso_epoch", "key_of", "kh_checks", "ledger", "load_json", "market_end", "market_ok", "mem_available",
            "meminfo", "peak_line", "positions_of", "private_file_ok", "prove_paths", "proved", "read_chat",
            "read_text", "read_token", "recon_reading", "resolve4", "series_allowed", "series_of", "settle_row",
            "start_chats", "stop_record", "sub_cash", "tg_command", "units_of", "usd", "usd_signed", "utc",
            "write_atomic", "write_private", "write_stop", "x_of"]


class Paths:
    """Every path the unit reads or writes; the self-tests build one over a temporary tree."""

    def __init__(self, etc=ETC, var=VAR, svc=SVC):
        self.etc, self.var, self.svc = etc, var, svc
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

# cadences and bounds
SCAN_S, BOOK_S, LEDGER_S, TG_POLL_S = 300, 5, 60, 5
ATTEST_S, HEALTH_S = 3600, 3600
DAILY_AT_S = 300                         # the day's summary five minutes into the UTC day
REMIND_S = 86400                         # the attestation's reminder a day before it ends
READS, READ_GAP_S = 30, 1.0              # the reads of an order, a fill and the cash after a write
LIST_GRACE_S = 30                        # an order younger than this missing from the resting orders is not yet gone
PENDING_MAX_S = 600                      # a fill unconfirmed this long stops the unit
RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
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
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST), "find-chat": (TG_HOST,),
       "clear-stop": (TG_HOST,)}
EXECS = {"unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove")
WRITERS = {"serve": "var", "prove": "var", "clear-stop": "var", "find-chat": "chat"}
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
                                  "CAP_E": CAP_E, "CAP_N": CAP_N, "RECON_TOL": RECON_TOL})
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
    if status in (0, 408) or status >= 500:
        return "unknown"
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

# ---- the unit ------------------------------------------------------------------------------------------------------


class Stop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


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
        self.orders = replay((R.read_text(paths.orders, "") or "").split("\n"))
        self.series = R.load_json(paths.series) or {}
        self.fills, self.settles, self.positions, self.resting = {}, {}, {}, {}
        self.balance = None
        self.due = collections.defaultdict(float)
        self.hour = collections.Counter()
        self.placed_now = 0
        self.strikes = collections.Counter()
        self.last_counts = None
        self.mismatch = {}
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

    def by_key(self, key):
        return [o for o in self.orders.values() if o.get("key") == key]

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
                raise Stop("AUTH", "Kalshi refused the key %d times running" % AUTH_STRIKES)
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
                raise Stop("CLOCK", "the host's clock %d s from Kalshi's" % round(self.clock() - t))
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
                    cands[self.R.key_of(m)].append((rank(m["ticker"]), m))
            self.between()
            cursor = r.doc.get("cursor") or ""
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
        for key, ms in cands.items():
            if key in skip:
                continue
            state, ticker, side, filled = key_state(self.by_key(key))
            if state == "occupied" or (state == "owned" and filled >= SIZE):
                n["held"] += 1
                continue
            ms = sorted((x for x in ms if x[1]["ticker"] not in refused and
                         (state == "free" or x[1]["ticker"] == ticker)), key=lambda x: x[0])
            if ms:
                plan.append((ms[0][0], key, state, side, filled, ms))
        bk = self.books([m["ticker"] for *_a, ms in plan for _r, m in ms])
        for _r0, key, state, side, filled, ms in sorted(plan, key=lambda x: x[0]):
            self.term_check()
            if state == "free" and self.max_orders is not None and self.placed_now >= self.max_orders:
                break
            for _r, m in ms:
                t = target(bk[m["ticker"]]) if m["ticker"] in bk else None
                if t is None or (state == "owned" and t[0] != side):
                    continue
                n["band"] += 1
                what = self.place(key, m["ticker"], m["event_ticker"], self.R.series_of(m), window_end(m), t[0], t[1],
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
        that order's."""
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
        for s in settles or ():
            if s["ticker"] in self.settles:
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

    def resolve(self, reads=1):
        """Every order of ours gone from the resting orders: its record read - closed with its fill where it rests no
        more, live where it rests; one gone PENDING_MAX_S with no record stops the unit."""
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
            elif self.clock() - o.get("gone_t", self.clock()) > PENDING_MAX_S:
                raise Stop("UNCONFIRMED", "the record of %s's order %s not found for %d s" % (
                    o["ticker"], self.K.mask(o["oid"]), PENDING_MAX_S))

    def agree(self, what, ok):
        """A disagreement between the venue's records held to PENDING_MAX_S, then a stop."""
        if ok:
            self.mismatch.pop(what, None)
            return
        since = self.mismatch.setdefault(what, self.clock())
        if self.clock() - since > PENDING_MAX_S:
            raise Stop("UNCONFIRMED", "%s: the venue's records apart for %d s" % (what, PENDING_MAX_S))

    def confirm(self, positions):
        """Each order's fill as the venue records it - a live order's in the resting orders, a closed one's final -
        against the fills of it ingested; each market's position against the fills on it."""
        ing = self.ingested()
        for c, o in self.orders.items():
            if not o.get("oid") or o.get("status") not in ("live", "closed"):
                continue
            venue = self.R.fx(o.get("fill") if o["status"] == "closed" else o.get("seen_fill")) or Fr(0)
            got = ing.get(o["oid"], (Fr(0), Fr(0)))[0]
            self.agree("order " + c, got == venue if o["status"] == "closed" else got >= venue)
        if positions is None:
            return
        net = collections.defaultdict(lambda: Fr(0))
        for f in self.fills.values():
            net[f["ticker"]] += f["count"] if f["side"] == "yes" else -f["count"]
        for t in set(net) | set(positions):
            if t not in self.settles:
                self.agree("position " + t, (positions.get(t) or Fr(0)) == net.get(t, Fr(0)))

    def reconcile(self):
        """The cash of subaccount SUB against B0 less OUT plus BACK, within the tolerance; a strike counts only while
        the venue's fills and settlements stand unchanged since the read before - a lag clears itself, a deposit does
        not (map section 7 item 226)."""
        if any(o.get("status") in ("sent", "unknown") for o in self.orders.values()):
            return
        self.balance = self.read_balance()
        ok, diff = self.R.recon_reading(self.balance, self.b0(), self.led(), len(self.fills) + len(self.settles))
        counts = (len(self.fills), len(self.settles))
        if ok is False:
            strike = counts == self.last_counts
            if strike:
                self.strikes["recon"] += 1
            self.j.write("recon", ok=False, diff=str(diff), strikes=self.strikes["recon"], lag=not strike)
            if self.strikes["recon"] >= RECON_STRIKES:
                raise Stop("UNRECONCILED", "the cash %s from the unit's money for %d reads" % (
                    self.R.usd(diff, 4), RECON_STRIKES))
        elif ok:
            self.strikes["recon"] = 0
        self.last_counts = counts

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
        start = self.st["start_ts"]
        fills = self.read_fills(max(start - 60, self.st.get("fills_ts", start) - 3600))
        settles = self.read_settles(max(start - 60, self.st.get("settles_ts", start) - 86400))
        positions = self.read_positions()
        resting = self.read_resting()
        if fills is None or settles is None or resting is None:
            self.j.write("ledger", read=False)
            return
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
        self.reconcile()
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
        """The location attestation's end as this key reads it: Sports, Elections and Entertainment while it holds
        ATTEST_MARGIN_S ahead; a key that cannot read it, or an account that never attested, leaves them out."""
        r = self.call("GET", "/api_keys")
        if r.status == 200 and isinstance(r.doc, dict):
            exp = r.doc.get("api_key_region_expiration_ts")
            self.st["attest_exp"] = exp if isinstance(exp, (int, float)) else None
        elif r.status in (401, 403, 404):
            self.st["attest_exp"] = None
        self.st["attest_read"] = r.status
        exp, now = self.st.get("attest_exp"), self.clock()
        rem = self.st.setdefault("reminded", [])
        if isinstance(exp, (int, float)):
            if exp - REMIND_S <= now < exp and str(exp) + "/day" not in rem:
                rem.append(str(exp) + "/day")
                self.report("KM1: подтверждение местоположения в Kalshi истекает %s UTC. Подтвердите его в приложении "
                            "Kalshi — иначе спорт, выборы и развлечения бот снимает и пропускает." %
                            self.R.utc(exp)[:16])
            if now >= exp - self.R.ATTEST_MARGIN_S and str(exp) + "/off" not in rem:
                rem.append(str(exp) + "/off")
                self.report("KM1: подтверждение местоположения истекает — заявки на спорт, выборы и развлечения "
                            "сняты и не ставятся, пока вы его не обновите.")
        self.j.write("attest", exp=exp, http=r.status)

    def health(self):
        avail = self.R.disk_available()
        if avail < DISK_FLOOR:
            raise Stop("DISK", "%d bytes available on /" % avail)

    def report(self, text, silent=False):
        try:
            self.tg.send(text, silent=silent)
        except self.R.TgError as exc:
            self.j.write("tg", error=str(exc)[:200])

    def status_text(self):
        R, led = self.R, self.led()
        ms = [p for p in self.positions_held() if p["settled"] is not None]
        won = sum(1 for p in ms if p["revenue"] > p["cost"])
        cnt = sum((p["count"] for p in ms), Fr(0))
        mean = ((sum((p["revenue"] for p in ms), Fr(0)) - sum((p["cost"] for p in ms), Fr(0))) / cnt) if cnt else None
        rd = self.st.get("reading", {"n": 0, "verdict": "UNDECIDABLE"})
        thr = format(self.T.threshold(), ".2f").replace(".", ",")
        exp = self.st.get("attest_exp")
        live = [o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"]
        on_book = sum((R.fx(o["count"]) * R.fx(o["price"]) for o in live), Fr(0))
        n_open = len([t for t in {o["ticker"] for o in self.orders.values() if o.get("oid") in self.ingested()}
                      if t not in self.settles])
        lines = ["KM1 · Kalshi · заявки на фаворита 0,80–0,95 по лучшей цене покупки, по 0,10 контракта",
                 "Остановлен: %s" % self.stop_reason if self.stop_reason else "Работает с %s UTC" %
                 R.utc(self.st.get("start_ts", 0))[:16].replace("T", " "),
                 "Заявок на книге: %d, в них до %s $" % (len(live), R.usd(on_book)),
                 "Открытых позиций: %d, в них %s $" % (n_open, R.usd(led["open"])),
                 "Рассчитано: %d — выиграли %d, проиграли %d" % (len(ms), won, len(ms) - won),
                 "Итог рассчитанных: %s $ · на контракт %s ¢ (KM0: +2,72 ¢)" % (
                     R.usd_signed(-led["realized"]), R.usd_signed(mean * 100) if mean is not None else "—"),
                 "Под риском: %s $ из лимита %s $" % (R.usd(self.at_risk()), R.usd(self.ceil(), 0)),
                 "Проверка: %s после %d единиц · EARN %s / NO EARN %s из %s" % (
                     rd.get("verdict"), rd.get("n", 0), (rd.get("earn") or "0")[:4].replace(".", ","),
                     (rd.get("no_earn") or "0")[:4].replace(".", ","), thr),
                 "Сверка с балансом: %s" % ("да" if self.strikes["recon"] == 0 else "расходится, %d чтения" %
                                           self.strikes["recon"]),
                 "Спорт, выборы, развлечения: %s" % (
                     "до %s UTC" % R.utc(exp - R.ATTEST_MARGIN_S)[:16].replace("T", " ")
                     if isinstance(exp, (int, float)) and self.clock() < exp - R.ATTEST_MARGIN_S else "пропускаются")]
        return "\n".join(lines + self.open_lines())

    def open_lines(self, limit=OPEN_SHOWN):
        """The positions not yet settled, for the Boss to watch at a stop and at «Статус» (his decision of
        2026-12-06): the first `limit` by the day of their end and their ticker - market, side, contracts, mean price -
        and the count of the rest; none where nothing is open. From the unit's own ledger; no request."""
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

    def digests(self):
        now = self.clock()
        h = int(now // 3600)
        if self.st.get("hour") is None:
            self.st["hour"] = h
        if h > self.st["hour"]:
            if self.hour:
                live = len([o for o in self.orders.values() if o.get("status") == "live" and o.get("kind") == "bid"])
                self.report("KM1 · %s–%s UTC: поставлено заявок %d, из них переставлено %d, снято %d; исполнений "
                            "%d, рассчитано %d; на книге %d; под риском %s $ из %s." % (
                                self.R.utc(self.st["hour"] * 3600)[11:16], self.R.utc(h * 3600)[11:16],
                                self.hour["placed"], self.hour["replaced"], self.hour["cancelled"],
                                self.hour["fills"], self.hour["settles"], live, self.R.usd(self.at_risk()),
                                self.R.usd(self.ceil(), 0)), silent=True)
            self.hour = collections.Counter()
            self.st["hour"] = h
        d = self.R.day_text(now - DAILY_AT_S)
        if self.st.get("daily") is None:
            self.st["daily"] = d
        if d != self.st["daily"]:
            self.report("KM1 · итог дня %s\n%s" % (self.st["daily"], self.status_text()))
            self.st["daily"] = d

    # -- Telegram: the Boss's commands ----------------------------------------------------------------------------

    def poll(self, wait):
        """The pinned chat's commands since the last read: «Стоп» sets the stop, «Статус» and /start answer."""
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
        label = {"drill": "проверка кнопки «Стоп» пройдена", "Стоп": "кнопка «Стоп»"}.get(reason, reason)
        self.report("KM1 остановлен: %s%s. Его заявки сняты; купленное держится до расчёта; новых заявок нет. Запуск "
                    "снова — только на хосте.\n\n%s" % (label, (" — " + detail) if detail and reason != "drill" else
                                                         "", self.status_text()))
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
        for c, o in list(self.orders.items()):
            if o.get("status") in ("sent", "unknown"):
                f = self.find_order(o["ticker"], coid=c)
                if f is None:
                    self.note(c, status="lost", why="sent before a restart and not found")
                else:
                    self.adopt(c, f)
        start = self.st["start_ts"]
        resting, fills, settles = self.read_resting(), self.read_fills(start - 60), self.read_settles(start - 60)
        assert fills is not None and settles is not None and resting is not None, "the venue's records did not read"
        self.ingest(fills, settles)
        if fills:
            self.st["fills_ts"] = max(f["t"] for f in fills)
        if settles:
            self.st["settles_ts"] = max(s["t"] for s in settles)
        self.resting = resting
        self.sweep(resting)
        self.resolve()

    def step(self):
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
            self.load_venue()
            self.j.write("start", b0=self.st["b0"], ceil=self.st["ceil"], orders=len(self.orders),
                         fills=len(self.fills), settles=len(self.settles), code_sha256=code_sha())
            out("SERVE start: %d orders, %d live, %d fills, %d settlements, at risk %s" % (
                len(self.orders), len([o for o in self.orders.values() if o.get("status") == "live"]),
                len(self.fills), len(self.settles), self.R.usd(self.at_risk())))
            self.report("KM1 запущен: ставит заявки на покупку фаворита по его лучшей цене покупки в 0,80–0,95, по "
                        "0,10 контракта, и держит купленное до расчёта. Лимит %s $. Кнопки: «Стоп», «Статус».\n\n%s"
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


def final_reads(u, rec):
    """After the drill: every order's record final, the fills and settlements ingested, the fills confirmed by the
    orders' records and the positions, and the cash reconciled - at most READS reads BALANCE_GAP_S apart."""
    R = u.R
    start, ok_n, diff = u.st["start_ts"], None, None
    for n in range(1, READS + 1):
        for c, o in list(u.orders.items()):
            if o.get("status") in ("live", "gone") and o.get("oid"):
                f = u.find_order(o["ticker"], oid=o["oid"], reads=1)
                if f is not None and f.get("status") != "resting":
                    u.note(c, status="closed", fill=str(R.fr(f.get("fill_count_fp")) or Fr(0)), closed_t=u.clock())
        fills, settles, positions = u.read_fills(start - 60), u.read_settles(start - 60), u.read_positions()
        u.ingest(fills or [], settles or [])
        ing = u.ingested()
        agree = fills is not None and settles is not None and positions is not None and all(
            ing.get(o["oid"], (Fr(0), Fr(0)))[0] == R.fx(o["fill"]) for o in u.orders.values()
            if o.get("status") == "closed" and o.get("oid"))
        net = collections.defaultdict(lambda: Fr(0))
        for f in u.fills.values():
            net[f["ticker"]] += f["count"] if f["side"] == "yes" else -f["count"]
        agree = agree and all((positions.get(t) or Fr(0)) == net.get(t, Fr(0)) for t in set(net) | set(positions)
                              if t not in u.settles)
        closed = not [o for o in u.orders.values() if o.get("status") in OPEN]
        okr, diff = R.recon_reading(u.read_balance(), u.b0(), u.led(), len(u.fills) + len(u.settles))
        if agree and closed and okr:
            ok_n = n
            break
        u.sleep(BALANCE_GAP_S)
    rec["final_reads"], rec["diff"] = ok_n, None if diff is None else str(diff)
    return ok_n is not None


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
        u.scan_pass()
        bids = [o for o in u.orders.values() if o.get("kind") == "bid" and o.get("status") in OPEN + ("closed",)]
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
    except Stop as s:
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


def mode_status(paths=P):
    R = k2()
    st = R.load_json(paths.state) or {}
    orders = replay((R.read_text(paths.orders, "") or "").split("\n"))
    status = collections.Counter(o.get("status") for o in orders.values())
    keys = collections.Counter(key_state([o for o in orders.values() if o.get("key") == key])[0]
                               for key in {o.get("key") for o in orders.values()})
    out("STATUS started %s; b0 %s; ceiling %s; orders %s; keys %s; scans %s; reading %s; attestation read %s; stop %s"
        % (R.utc(st["start_ts"]) if st.get("start_ts") else "never", st.get("b0"), st.get("ceil"), dict(status),
           dict(keys), st.get("scans"), st.get("reading"), st.get("attest_read"),
           (R.stop_record(paths) or {}).get("reason")))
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
    measured; and GET /api_keys refused or answered as `keys` says - unmeasured, both served."""

    def __init__(self, clock, K, pub, kid, cash=Fr(50), chat=777002, lag=1, olag=2, slag=2, keys="refused"):
        self.clock, self.K, self.pub, self.kid, self.chat = clock, K, pub, kid, chat
        self.cash, self.markets, self.series, self.books = cash, [], {}, {}
        self.orders, self.fills, self.settles, self.positions = [], [], [], {}
        self.k2_orders = [{"order_id": "k2-rest-0001", "ticker": "K2-E1-M", "status": "resting"}]
        self.lag, self.olag, self.slag, self.keys = lag, olag, slag, keys
        self.attest = int(clock()) + 7 * 86400
        self.trading, self.fail_next, self.refuse = True, None, {}
        self.reads = collections.Counter()
        self.log, self.on_poll, self.unnamed, self.boom = [], [], [], None
        self.updates, self.sent, self.uid = [], [], 100

    def reply(self, status, doc):
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(self.clock(), usegmt=True)}, data, None, 3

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
        if method == "GET" and p == "/markets":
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
    ok(len(K2_NAMES) == 73 and (R.WINDOW_S, R.LATE_S, R.CLOSE_GUARD_S, R.LOOKAHEAD_S, R.SHARD, R.ATTEST_MARGIN_S,
                                R.SETTLE_LAG_S, R.CENTICENT, R.TAKER) ==
       (86400, 21600, 60, 604800, 0, 3600, 3600, Fr(1, 10000), Fr(7, 100)) and
       R.ATTESTED == ("Sports", "Elections", "Entertainment"), "K2's rules and constants, 73 names")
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
    # the audit hook's policy
    tp = Paths(etc="/tmp/km1-selftest-etc", var="/tmp/km1-selftest-var")
    modes = ("serve", "host", "find-chat", "ready", "prove", "clear-stop", "status", "unit", "selftest")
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
    # the flows, on a temporary tree and the stand-in, each under its own mode's policy
    root = "/tmp/km1-selftest-%d" % os.getpid()
    paths = Paths(etc=root + "/etc", var=root + "/var", svc=here)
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
        ok(any("Рассчитано: " in t for t, _s in fk.sent) and any(s for _t, s in fk.sent), "«Статус» and a digest")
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
        fk.slag, fk.lag = 4, 2
        fk.slag, fk.lag = 2, 1
        # the cash moved by hand: three reads apart with nothing new listed - UNRECONCILED
        fk.cash += 5
        ok(serve(60) == 3 and stop_reason() == "UNRECONCILED", "UNRECONCILED stops it")
        fk.cash -= 5
        clear()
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
        ok(fk.log and not fk.unnamed, "every request of the account's but its subaccounts' balances named subaccount "
           "1 (map section 7 item 224): %d of %d named none" % (len(fk.unnamed), len(fk.log)))
        # a prove whose drill sees no «Стоп» within its wait: G-STOP FAIL, every bid of subaccount 1 cancelled and read
        # gone, a stop record - no bid of a failed prove left resting
        p2 = Paths(etc=root + "/etc", var=root + "/var2", svc=here)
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
        elif mode == "clear-stop":
            rc = clear_stop(P)
        elif mode == "status":
            rc = mode_status()
        elif mode == "unit" and len(argv) == 3:
            rc = mode_unit(argv[2])
        elif mode == "selftest":
            rc = mode_selftest()
        else:
            out("usage: km1-bot.py serve|host|find-chat|ready|prove|clear-stop|status|unit LABEL|selftest")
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

## Appendix B — `research/tz64-km1-unit.py`, the instrument

```python file=research/tz64-km1-unit.py
#!/usr/bin/env python3
"""TZ-64 - KM1's unit, resting bids for the favourite on Kalshi from subaccount 1: the capture host's instrument of
this run. KM1's own code does the run's work on the Kalshi host; this file reads the capture host and the repository,
and reads the Kalshi host's sshd from outside.

On the capture host, from /root/tz64-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-64, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz64-work, under its own /usr/bin/python3 -I:
    studio            G-STUDIO: map section 7 item 233's conditions read wherever the studio is installed; exit 4
                      on any breach
    k2-records        G-K2REC: K2's records copied for their Release by TZ-63a's records_flow, loaded from its
                      frozen file by its SHA-256; exit 4 where a secret or one of its forms is in a copy

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; methods runs
ssh, which offers no key and answers no prompt, and prints nothing of its text but the methods; studio runs systemctl
and docker, which read; k2-records reads K2's record and the four values it counts, never a key.

Written for CryptoTZ/TZ-64-km1-unit.md, from TZ-63a's instrument, its records loaded from TZ-63a's own file. The TZ is
the specification.
"""

import datetime
import gzip
import hashlib
import importlib.util
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time

if not __debug__:
    sys.stderr.write("tz64: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz64-km1-unit.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-06-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 82, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-64-"
OWN_TZ = "CryptoTZ/TZ-64-km1-unit.md"
BRANCH = "tz-64-km1-unit"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz64-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-69's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot", "/var/lib/km1-bot", "/root/km1-bot-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the Kalshi host's modes: K2's records (map section 9 O2) and the studio's conditions (map section 7 item 233)
K2_VAR = "/var/lib/k2-bot"
K2_ETC = "/etc/kalshi-bot"
K2_SECRETS = ("telegram-token", "chat-id", "key-id", "km1/key-id")   # TZ-63a's SECRETS: counted, never printed
TZ63A = WORK + "/research/tz63a-k2-balance.py"
TZ63A_SHA256 = "6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3"   # map section 0, its row
K2REC = WORK + "/k2-records"
STUDIO_SLICE = "studio-app.slice"
STUDIO_LIMITS = (("MemoryHigh", "576716800"), ("MemoryMax", "629145600"), ("MemorySwapMax", "1610612736"),
                 ("CPUWeight", "20"), ("IOWeight", "20"))     # 550M, 600M and 1.5G in systemd's units of 1,024 bytes
STUDIO_ROOTS = ("/srv/studio", "/etc/studio", "/var/lib/studio", "/usr/local/libexec/studio")
STUDIO_DATA = ("/var/lib/studio",)        # (2): the studio's data, beside Docker's root, off the root file system
ROOT_FREE_MIN = 6000000000                # (2): / keeps at least 6 GB, of 10^9 bytes, whatever the studio writes
LISTEN_OK = (22, 80, 443)                 # (4): sshd, and Caddy alone on 80 and 443
NOLOGIN = ("/usr/sbin/nologin", "/sbin/nologin", "/bin/false", "/usr/bin/false")
OURS = (("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf",
         "2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9"),           # TZ-58's SSHD_SHA256
        ("/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf",
         "ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97"),           # TZ-58's JOURNALD_SHA256
        ("/etc/sysctl.d/zz-btc-5m-twap-swap.conf",
         "fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37"),           # TZ-58's SYSCTL_SHA256
        ("/etc/systemd/system/k2-bot.service",
         "d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222"))           # map section 0, its row
SWAP_FILE, SWAP_BYTES, SWAPPINESS = "/swapfile", 2516582400, "10"   # map section 6, the Kalshi host
APT_SINCE = "2026-11-28"                  # TZ-58 prepared the host from 23:41 UTC that day

# ---- the audit hook: TZ-64 section 2 as a pure function, and the hook that applies it ----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
KALSHI_MODES = ("studio", "k2-records")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "selftest": (), "studio": ("systemctl", "docker"), "k2-records": ()}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS


class GuardError(RuntimeError):
    pass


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


def _exclusive(wmode, flags):
    if isinstance(wmode, str):
        return "x" in wmode
    return isinstance(flags, int) and bool(flags & os.O_EXCL)


def _write_ok(mode, p, excl):
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; k2-records, its copies
    alone; studio, nothing. Pure."""
    if mode == "k2-records":
        return _under(p, K2REC)
    if mode == "selftest":
        return _under(p, WORK) or "/tz64-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-64 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and mode == "k2-records" and _under(p, K2_VAR):
            return None                  # k2-records lists K2's record, and no other mode does
        return "a listing under a capture's or a unit's own tree" if p and any(_under(p, r) for r in PROTECTED) \
            else None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if any(_under(p, r) for r in PROTECTED):
            if mode == "k2-records" and not _writing(wmode, flags) and (
                    _under(p, K2_VAR) or p in [os.path.join(K2_ETC, x) for x in K2_SECRETS]):
                return None              # k2-records reads K2's record and the four values it counts, never a key
            return "an open under a capture's or a unit's own tree"
        if _writing(wmode, flags) and not _write_ok(mode, p, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers --------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 20):
    h, n = hashlib.sha256(), 0
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def fs_bytes(path):
    st = os.statvfs(path)
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def stat_of(path):
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def run(argv, timeout=20):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024

# ---- the readings: pure ---------------------------------------------------------------------------------------------


def number_reading(names, own):
    tz = [n for n in names if n.startswith("CryptoTZ/" + NUMBER)]
    rp = [n for n in names if n.startswith("CryptoReports/" + NUMBER)]
    return tz == [own] and not rp, tz, rp


def refs_reading(text):
    kinds, branch = {}, False
    for ln in text.split("\n"):
        if "\t" not in ln:
            continue
        ref = ln.split("\t", 1)[1].strip()
        branch = branch or ref == "refs/heads/" + BRANCH
        if ref in ("HEAD", "refs/heads/main"):
            k = ref
        elif ref.startswith("refs/heads/tz-"):
            k = "refs/heads/tz-*"
        elif ref.startswith("refs/pull/"):
            k = "refs/pull/*/" + ref.rsplit("/", 1)[1]
        elif ref.startswith("refs/tags/pairbook-streams-") or ref.startswith("refs/tags/rewardbook-streams-"):
            k = ref.split("-streams-", 1)[0] + "-streams-*" + ("^{}" if ref.endswith("^{}") else "")
        else:
            k = ref
        kinds[k] = kinds.get(k, 0) + 1
    return kinds, branch


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text)))


def map_reading(txt):
    """The map's revision, anchors and fingerprint rows as its text holds them. Pure."""
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", txt, re.M)
    return rev, dict(ANCHOR_ROW.findall(txt)), ROW.findall(txt)


# ---- the capture host's modes ---------------------------------------------------------------------------------------


def mode_fingerprint():
    assert is_capture_host(), "BLOCKED: fingerprint runs on the capture host"
    with open(os.path.join(PRIMARY, "SYSTEM-MAP.md"), "rb") as fh:
        raw = fh.read()
    rev, found, rows = map_reading(raw.decode("utf-8"))
    assert rev == [MAP_REVISION], "BLOCKED: map revision %r, required %s" % (rev, MAP_REVISION)
    assert found == ANCHORS, "BLOCKED: anchors %r" % found
    for k, rel in sorted(ANCHOR_FILES.items()):
        h = sha256_file(os.path.join(PRIMARY, rel))[0][:12]
        assert h == ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, ANCHORS[k])
        out("re-derived %s %s sha256[:12] %s equal" % (k, rel, h))
    states = {k: sum(1 for r in rows if r[3] == k) for k in MAP_ROWS}
    assert states == MAP_ROWS and len(rows) == sum(MAP_ROWS.values()), "BLOCKED: rows %r" % states
    for path, lines, nbytes, state, sha in rows:
        if state == "reported":
            continue
        with open(os.path.join(PRIMARY, path), "rb") as fh:
            blob = fh.read()
        got = (blob.count(b"\n"), len(blob), sha256_bytes(blob))
        if state == "frozen":
            want = (int(lines.replace(",", "")), int(nbytes.replace(",", "")), sha)
            assert got == want, "BLOCKED: frozen row %s: %r, the map %r" % (path, got, want)
        out("%-48s %6d lines %8d bytes %s %s%s" % (path, got[0], got[1], got[2], state,
                                                  " equal" if state == "frozen" else ""))
    out("SYSTEM-MAP.md %d lines %d bytes sha256 %s" % (raw.count(b"\n"), len(raw), sha256_bytes(raw)))
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, 4 re-derived; rows %d: frozen %d of %d equal, tracked %d, "
        "reported %d" % (MAP_REVISION, len(rows), states["frozen"], MAP_ROWS["frozen"], states["tracked"],
                         states["reported"]))
    return 0


def mode_number():
    assert is_capture_host(), "BLOCKED: number runs on the capture host"
    names = git("ls-tree", "--name-only", "origin/main", "--", "CryptoTZ/", "CryptoReports/").split("\n")
    ok, tz, rp = number_reading(names, OWN_TZ)
    out("origin/main %s: %d paths under CryptoTZ/ and CryptoReports/; of the number %s: %s and %s" % (
        git("rev-parse", "origin/main"), len(names), NUMBER, tz, rp))
    out("NUMBER %s" % ("PASS - 2 of 2" if ok else "FAIL"))
    assert ok, "BLOCKED: of the number %s, CryptoTZ/ holds %s and CryptoReports/ %s" % (NUMBER, tz, rp)
    return 0


def mode_refs():
    assert is_capture_host(), "BLOCKED: refs runs on the capture host"
    text = git("ls-remote", "origin")
    kinds, branch = refs_reading(text)
    for ln in text.split("\n"):
        if ln.endswith("\tHEAD") or ln.endswith("\trefs/heads/main"):
            out("REF %s" % ln)
    for k in sorted(kinds):
        out("REFS %-40s %d" % (k, kinds[k]))
    out("REFS %d lines; refs/heads/%s %s" % (sum(kinds.values()), BRANCH, "PRESENT" if branch else "absent"))
    assert not branch, "BLOCKED: refs/heads/%s exists on origin already" % BRANCH
    return 0


def mode_methods(label):
    """The authentication methods the Kalshi host's sshd offers root, read from outside by one connection that offers
    no key and can answer no prompt. Of ssh's text, which carries the address, nothing is printed but the methods."""
    assert label in ("before", "after"), "methods takes before or after"
    assert is_capture_host(), "BLOCKED: methods runs on the capture host"
    try:
        rc, so, se = run(["ssh", "-T", "-v", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o",
                          "PubkeyAuthentication=no", "-o", "PreferredAuthentications=password,keyboard-interactive",
                          "-o", "NumberOfPasswordPrompts=0", ALIAS, "true"], timeout=60)
    except subprocess.TimeoutExpired:
        rc, so, se = None, "", ""
    found = methods_of(so + "\n" + se)
    out("METHODS %s: the methods the Kalshi host's sshd offers root, from outside: %s; ssh exit %s" % (
        label, found, "none, past 60 s" if rc is None else rc))
    if label == "before":
        return 0
    ok = found == METHODS_ONLY
    out("G-SSH %s alone, from outside: %s" % (",".join(METHODS_ONLY), "PASS" if ok else "FAIL"))
    return 0 if ok else 4


def proc_start_times():
    with open("/proc/stat", encoding="utf-8") as fh:
        btime = int([ln for ln in fh.read().split("\n") if ln.startswith("btime ")][0].split()[1])
    hz = os.sysconf("SC_CLK_TCK")
    found = []
    for pid in sorted((p for p in os.listdir("/proc") if p.isdigit()), key=int):
        try:
            with open("/proc/%s/cmdline" % pid, "rb") as fh:
                argv = fh.read().split(b"\0")
            with open("/proc/%s/stat" % pid, encoding="utf-8") as fh:
                fields = fh.read().rsplit(")", 1)[1].split()
        except OSError:
            continue
        a0 = argv[0].decode("utf-8", "replace") if argv else ""
        if a0 == "claude" or a0.endswith("/claude.exe"):
            found.append((int(pid), btime + int(fields[19]) / hz, a0))
    return found


def birth(path):
    rc, so, se = run(["stat", "-c", "%W", path])
    assert rc == 0, se
    return int(so.strip())


def mode_scratch(own):
    assert is_capture_host(), "BLOCKED: scratch runs on the capture host"
    parent = os.path.dirname(own)
    procs = proc_start_times()
    for pid, t, a0 in procs:
        out("running %d started %s %s" % (pid, utc(t), a0))
    for name in sorted(os.listdir(parent)):
        path = os.path.join(parent, name)
        if path == own or not UUID.fullmatch(name) or not os.path.isdir(path):
            continue
        b = birth(path)
        owner = [pid for pid, t, _a in procs if t - 1 <= b <= t + LIVE_S]
        out("%s born %s: %s" % (name, utc(b), ("live, process %s" % owner) if owner else "earlier"))
    return 0


def reclaimable(tree):
    if tree in (WORK,) + EARLIER:
        return True
    return (tree.startswith("/tmp/") and os.path.isdir(tree) and not os.path.islink(tree)
            and UUID.fullmatch(os.path.basename(tree)) is not None
            and "btc-5m-twap" in os.path.basename(os.path.dirname(tree)))


def pristine(tree):
    rc, so, _se = run(["git", "-C", tree, "status", "--porcelain", "--ignored"])
    assert rc == 0 and so == "", "reclaim: %s holds %r" % (tree, so[:400])
    head, up = git("rev-parse", "HEAD", tree=tree), git("rev-parse", "@{u}", tree=tree)
    assert up == head, "reclaim: %s is at %s, its upstream at %s" % (tree, head, up)
    out("reclaim: %s skipped: no file but its HEAD's, and HEAD %s is its upstream's" % (tree, head))


def tree_count(root):
    return sum(len(f) for _d, _s, f in os.walk(root))


def copy_tree(tree, store, skip, floor, avail=lambda p: fs_bytes(p)[1]):
    """Every file under `tree` but those under `skip` into `store` by exclusive create, named by the tree's name and
    its path; each checked by its SHA-256. Returns (considered, copied, held)."""
    considered = copied = held = 0
    for dirpath, dirnames, filenames in os.walk(tree):
        dirnames[:] = sorted(d for d in dirnames if os.path.join(dirpath, d) not in skip)
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            considered += 1
            rel = os.path.relpath(path, tree)
            h = sha256_file(path)[0]
            dest = os.path.join(store, os.path.basename(tree) + "--" + rel.replace("/", "--"))
            if os.path.exists(dest):
                assert sha256_file(dest)[0] == h, "reclaim: %s exists with another sha256" % dest
                held += 1
                out("R held   %s %s" % (h, dest))
                continue
            size = os.path.getsize(path)
            assert avail(store) - size >= floor, "BLOCKED: reclaim: %d bytes available, %s is %d" % (
                avail(store), path, size)
            with open(path, "rb") as src, open(dest, "xb") as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
            assert sha256_file(dest)[0] == h, "reclaim: %s did not copy whole" % dest
            copied += 1
            out("R copied %s %s" % (h, dest))
    return considered, copied, held


def released(tree):
    """Whether G-DOWNLOAD proved that the Release tz-64-k2-records holds every copy of K2's records: each k2-* file of
    k2-records/ equal, by SHA-256, to its anonymous download in dl/ (map section 7 item 167)."""
    rec, dl = tree + "/k2-records", tree + "/dl"
    names = sorted(n for n in os.listdir(rec) if n.startswith("k2-")) if os.path.isdir(rec) else []
    return bool(names) and all(os.path.isfile(os.path.join(dl, n)) and
                               sha256_file(os.path.join(rec, n)) == sha256_file(os.path.join(dl, n)) for n in names)


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked - K2's records' copies and their download left to the Release that holds them where
    their download proved it (map section 7 item 167); an earlier session's directory checked reclaimable and not
    live."""
    assert is_capture_host(), "BLOCKED: reclaim runs on the capture host"
    assert trees and all(reclaimable(t) for t in trees), "reclaim: %r" % (trees,)
    procs = proc_start_times()
    for t in trees:
        if t not in (WORK,) + EARLIER:
            b = birth(t)
            owner = [p for p, s, _a in procs if s - 1 <= b <= s + LIVE_S]
            assert not owner, "reclaim: %s belongs to the running process %s" % (t, owner)
    before = tree_count(FORENSICS)
    considered = copied = held = 0
    for tree in trees:
        if tree not in (WORK,) + EARLIER:
            out("reclaim: %s, an earlier session's directory of %d files: nothing of it is kept" % (
                tree, tree_count(tree)))
            continue
        wt, tmp = tree + "/wt", tree + "/selftest-tmp"
        if os.path.isdir(wt):
            pristine(wt)
        rel = released(tree)
        out("reclaim: K2's records' copies %s" % ("held by the Release tz-64-k2-records, proved by their download - "
                                                 "left to it" if rel else "not proved held by a Release - copied"))
        skip = (wt, tmp) + ((tree + "/k2-records", tree + "/dl") if rel else ())
        c, k, h = copy_tree(tree, FORENSICS, skip, RECLAIM_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host: the studio's conditions (map section 7 item 233) ------------------------------------------


def listeners(text, v6=False):
    """The TCP sockets in LISTEN of /proc/net/tcp or tcp6: (port, loopback) each, sorted. Pure."""
    found = set()
    for line in text.splitlines()[1:]:
        cols = line.split()
        if len(cols) < 4 or cols[3] != "0A":
            continue
        addr, port = cols[1].split(":")
        if v6:
            lo = addr in ("00000000000000000000000001000000", "0000000000000000FFFF00000100007F")
        else:
            lo = addr[6:8] == "7F"       # the first octet, the last byte of the little-endian word: 127.0.0.0/8
        found.add((int(port, 16), lo))
    return sorted(found)


def apt_lines(text, since=APT_SINCE):
    """The `Commandline:` lines of apt's history whose `Start-Date:` is on or after `since`. Pure."""
    found, day = [], ""
    for line in text.splitlines():
        if line.startswith("Start-Date: "):
            day = line[12:22]
        elif line.startswith("Commandline: ") and day >= since:
            found.append(line[13:].strip())
    return found


UPGRADE_RE = re.compile(r"(?:^|/)apt(?:-get)?\s(?:.*\s)?(?:upgrade|full-upgrade|dist-upgrade)(?:\s|$)")
REBOOT_RE = re.compile(r'^\s*Unattended-Upgrade::Automatic-Reboot\s+"(?:true|1|yes)"', re.I | re.M)


def nnp(opts):
    """Whether a container's SecurityOpt holds no-new-privileges, set true. Pure."""
    return any(re.fullmatch(r"no-new-privileges(?:[:=]true)?", o or "") for o in opts or [])


def studio_judge(f):
    """Each of map section 7 item 233's conditions the host's state can show, judged: [(name, holds, detail)]; none
    where the studio is not installed. Pure."""
    if not f.get("installed"):
        return []
    rows = []
    sl = f.get("slice") or {}
    rows.append(("(1) studio-app.slice's limits", all(sl.get(k) == v for k, v in STUDIO_LIMITS),
                 " ".join("%s=%s" % (k, sl.get(k)) for k, _v in STUDIO_LIMITS)))
    sv = f.get("slices") or {}
    rows.append(("(1) Docker and containerd in it", sorted(sv) == ["containerd.service", "docker.service"] and
                 all(v == STUDIO_SLICE for v in sv.values()), " ".join("%s=%s" % kv for kv in sorted(sv.items()))))
    devs, dr = f.get("devs") or {}, f.get("docker_root")
    rows.append(("(2) Docker's root and the studio's data off /", bool(dr) and dr in devs and
                 all(d != f.get("dev_root") for d in devs.values()), " ".join(sorted(devs)) or "none read"))
    free = f.get("root_free", 0)
    rows.append(("(2) / keeps 6 GB", free >= ROOT_FREE_MIN, "%d bytes available" % free))
    users = f.get("users") or []
    grp = f.get("groups") or {}
    rows.append(("(4) no studio-* user in docker", not [u for u in grp.get("docker", []) if u.startswith("studio-")],
                 "docker: %s" % ",".join(grp.get("docker", [])) or "docker: none"))
    rows.append(("(4) Docker's socket root:docker 0660", not f.get("docker") or f.get("sock") == [0o660, 0, "docker"],
                 str(f.get("sock"))))
    bad, pub = [], {}
    roots = STUDIO_ROOTS + ((dr,) if dr else ())
    for c in f.get("containers") or []:
        n = c.get("name", "?")
        bad += [n + " privileged"] if c.get("privileged") else []
        bad += [] if nnp(c.get("secopt")) else [n + " without no-new-privileges"]
        bad += [n + " in the host's network"] if c.get("net") == "host" else []
        bad += [n + " in the host's PID namespace"] if c.get("pid") == "host" else []
        bad += [n + " mounts " + src for typ, src in c.get("mounts") or [] if typ == "bind" and
                not any(_under(src, r) for r in roots)]
        for binds in (c.get("ports") or {}).values():
            for b in binds or []:
                if b.get("HostIp") not in ("127.0.0.1", "::1"):
                    pub.setdefault(n, set()).add(int(b.get("HostPort") or 0))
    many = len(f.get("containers") or [])
    rows.append(("(4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount "
                 "outside the studio's paths", not bad, "; ".join(bad) or "%d containers" % many))
    rows.append(("(4) one container published, on 80 and 443 alone", len(pub) <= 1 and
                 all(ps <= {80, 443} for ps in pub.values()), " ".join("%s:%s" % (k, sorted(v)) for k, v in
                                                                      sorted(pub.items())) or "none"))
    wide = sorted({p for p, lo in f.get("listen") or [] if not lo})
    rows.append(("(4) listening beyond loopback: 22, 80 and 443 alone", all(p in LISTEN_OK for p in wide),
                 "ports %s" % wide))
    priv = set(grp.get("sudo", []) + grp.get("admin", []) + grp.get("wheel", []))
    ubad = [u["name"] for u in users if u.get("uid", 0) >= 1000 or u.get("shell") not in NOLOGIN or u.get("keys") or
            u["name"] in priv]
    rows.append(("(5) studio-* users: system, nologin, no SSH key, no sudo", not ubad and not f.get("sudoers"),
                 "users %d; breaching %s; sudoers naming them %s" % (len(users), ubad, f.get("sudoers"))))
    ups = [c for c in f.get("apt") or [] if UPGRADE_RE.search(c)]
    rows.append(("(6) no apt upgrade since " + APT_SINCE, not ups,
                 "%d commands, upgrades %s" % (len(f.get("apt") or []), ups)))
    py = f.get("pyuser") or []
    rows.append(("(6) nothing pip-installed into the system Python", not py, "%d entries %s" % (len(py), py[:3])))
    ours = f.get("ours") or {}
    rows.append(("(7) our drop-ins and K2's unit file byte for byte", all(ours.get(p) == h for p, h in OURS),
                 " ".join("%s %s" % (os.path.basename(p), "equal" if ours.get(p) == h else "CHANGED")
                          for p, h in OURS)))
    rows.append(("(7) the swap and vm.swappiness", f.get("swap") == [SWAP_FILE, SWAP_BYTES, True] and
                 f.get("swappiness") == SWAPPINESS, "%s swappiness %s" % (f.get("swap"), f.get("swappiness"))))
    rows.append(("(7) time synchronized, the automatic reboot unset", bool(f.get("ntp")) and not f.get("autoreboot"),
                 "synchronized %s, automatic reboot %s" % (f.get("ntp"), f.get("autoreboot"))))
    return rows


def show(unit, props):
    """systemctl show of one unit's properties: a dict."""
    rc, so, _se = run(["systemctl", "show", unit] + [x for p in props for x in ("-p", p)])
    return dict(line.split("=", 1) for line in so.splitlines() if "=" in line) if rc == 0 else {}


def studio_facts():
    """The host as map section 7 item 233's conditions read it: plain values alone. Reads files and /proc; runs
    systemctl and docker, which read."""
    f = {}
    pw = [x.split(":") for x in (read_text("/etc/passwd", "") or "").splitlines() if x.count(":") >= 6]
    f["users"] = [{"name": x[0], "uid": int(x[2]), "shell": x[6],
                   "keys": os.path.exists(os.path.join(x[5], ".ssh", "authorized_keys"))}
                  for x in pw if x[0].startswith("studio-")]
    gr = [x.split(":") for x in (read_text("/etc/group", "") or "").splitlines() if x.count(":") >= 3]
    f["groups"] = {x[0]: [m for m in x[3].split(",") if m] for x in gr if x[0] in ("docker", "sudo", "admin", "wheel")}
    sud = ["/etc/sudoers"] + (sorted(os.path.join("/etc/sudoers.d", n) for n in os.listdir("/etc/sudoers.d"))
                              if os.path.isdir("/etc/sudoers.d") else [])
    f["sudoers"] = [p for p in sud if "studio" in (read_text(p, "") or "")]
    f["units"] = sorted(n for n in os.listdir("/etc/systemd/system") if n.startswith("studio-"))
    f["roots"] = [r for r in STUDIO_ROOTS if os.path.exists(r)]
    f["docker"] = os.path.exists("/usr/bin/docker") or os.path.exists("/usr/bin/dockerd")
    f["installed"] = bool(f["users"] or f["units"] or f["roots"] or f["docker"])
    if not f["installed"]:
        return f
    f["slice"] = show(STUDIO_SLICE, [k for k, _v in STUDIO_LIMITS] + ["LoadState"])
    f["slices"] = {u: show(u, ["Slice"]).get("Slice") for u in ("docker.service", "containerd.service")}
    f["dev_root"] = os.stat("/").st_dev
    rc, so, _se = run(["docker", "info", "--format", "{{.DockerRootDir}}"]) if f["docker"] else (1, "", "")
    f["docker_root"] = so.strip() if rc == 0 and so.strip() else None
    f["devs"] = {p: os.stat(p).st_dev for p in ((f["docker_root"],) if f["docker_root"] else ()) + STUDIO_DATA
                 if os.path.exists(p)}
    f["root_free"] = fs_bytes("/")[1]
    st = None
    for sock in ("/run/docker.sock", "/var/run/docker.sock"):
        if os.path.exists(sock):
            x = os.stat(sock)
            names = {int(g[2]): g[0] for g in gr}
            st = [x.st_mode & 0o7777, x.st_uid, names.get(x.st_gid, str(x.st_gid))]
            break
    f["sock"] = st
    f["containers"] = []
    rc, so, _se = run(["docker", "ps", "-aq", "--no-trunc"]) if f["docker"] else (1, "", "")
    ids = so.split() if rc == 0 else []
    if ids:
        rc, so, _se = run(["docker", "inspect"] + ids, timeout=60)
        for c in (json.loads(so) if rc == 0 else []):
            hc = c.get("HostConfig") or {}
            f["containers"].append({"name": (c.get("Name") or "?").lstrip("/"),
                                    "privileged": bool(hc.get("Privileged")),
                                    "secopt": hc.get("SecurityOpt") or [], "net": hc.get("NetworkMode"),
                                    "pid": hc.get("PidMode"),
                                    "mounts": [[m.get("Type"), m.get("Source") or ""] for m in c.get("Mounts") or []],
                                    "ports": hc.get("PortBindings") or {}})
    f["listen"] = listeners(read_text("/proc/net/tcp", "") or "") + listeners(read_text("/proc/net/tcp6", "") or "",
                                                                              True)
    hist = []
    for n in sorted(os.listdir("/var/log/apt")) if os.path.isdir("/var/log/apt") else []:
        p = os.path.join("/var/log/apt", n)
        if n == "history.log":
            hist.append(read_text(p, "") or "")
        elif re.fullmatch(r"history\.log\.[0-9]+\.gz", n):
            with gzip.open(p, "rt", encoding="utf-8", errors="replace") as fh:
                hist.append(fh.read())
    f["apt"] = [c for t in hist for c in apt_lines(t)]
    py = []
    for base in ("/usr/local/lib",):
        for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for sub in ("dist-packages", "site-packages"):
                q = os.path.join(base, d, sub)
                if d.startswith("python3") and os.path.isdir(q):
                    py += [os.path.join(q, e) for e in sorted(os.listdir(q))]
    f["pyuser"] = py
    f["ours"] = {p: (sha256_file(p)[0] if os.path.isfile(p) else None) for p, _h in OURS}
    swaps = [x.split()[0] for x in (read_text("/proc/swaps", "") or "").splitlines()[1:] if x.split()]
    f["swap"] = [SWAP_FILE, os.stat(SWAP_FILE).st_size if os.path.exists(SWAP_FILE) else None, SWAP_FILE in swaps]
    f["swappiness"] = (read_text("/proc/sys/vm/swappiness", "") or "").strip()
    f["ntp"] = os.path.exists("/run/systemd/timesync/synchronized")
    conf = ["/etc/apt/apt.conf"] + (sorted(os.path.join("/etc/apt/apt.conf.d", n) for n in
                                           os.listdir("/etc/apt/apt.conf.d")) if os.path.isdir("/etc/apt/apt.conf.d")
                                    else [])
    f["autoreboot"] = [p for p in conf if REBOOT_RE.search(read_text(p, "") or "")]
    btime = [x for x in (read_text("/proc/stat", "") or "").splitlines() if x.startswith("btime ")]
    f["boot"] = utc(int(btime[0].split()[1])) if btime else None
    lib = "/usr/local/libexec/studio"
    f["uninstall"] = sorted(n for n in os.listdir(lib) if "uninstall" in n) if os.path.isdir(lib) else []
    return f


def mode_studio():
    """G-STUDIO: map section 7 item 233's conditions read on the Kalshi host wherever the studio is installed, before
    anything of KM1's is installed; exit 4 on any breach."""
    assert not is_capture_host() and os.path.isdir(K2_ETC), "BLOCKED: studio runs on the Kalshi host"
    f = studio_facts()
    out("STUDIO installed %s: studio-* users %d; units %s; trees %s; Docker %s" % (
        f["installed"], len(f["users"]), f["units"], f["roots"], f["docker"]))
    if not f["installed"]:
        out("G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker")
        return 0
    rows = studio_judge(f)
    for name, good, detail in rows:
        out("STUDIO %s %s: %s" % ("PASS" if good else "FAIL", name, detail))
    out("STUDIO read, not judged: boot %s; uninstall %s; the studio's units %s" % (f["boot"], f["uninstall"],
                                                                                  f["units"]))
    bad = [r for r in rows if not r[1]]
    out("G-STUDIO %s: %d of %d conditions hold" % ("PASS" if not bad else "FAIL", len(rows) - len(bad), len(rows)))
    return 0 if not bad else 4

# ---- the Kalshi host: K2's records, published (CANON hard rule 16; map section 9 O2) ------------------------------


def load_tz63a(path=TZ63A):
    """TZ-63a's instrument from its frozen file, by its SHA-256 (map section 0): its records_flow is the one copier of
    K2's records."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == TZ63A_SHA256, "BLOCKED: %s is not TZ-63a's frozen file" % path
    sys.dont_write_bytecode = True       # no cache written beside a frozen file
    spec = importlib.util.spec_from_file_location("tz63a_k2_balance", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def k2_notes(t, rows, counts, stop, reading):
    """The Release's notes, this TZ's: the instant, K2's stop and reading as its own record holds them, the files and
    the counts - names and numbers alone. Pure."""
    said = ("its stop record %s at %s" % (masked(stop.get("reason")), utc(stop["t"])) if stop and stop.get("t")
            else "no stop record")
    rd = reading or {}
    lines = ["K2's records on the Kalshi host, read at %s by TZ-64: %s; its reading %s at %s units. Its state, "
             "orders, series, prove and stop records, journal and service log, %d files." % (
                 utc(t), said, rd.get("verdict", "none"), rd.get("n", 0), len(rows)), "",
             "Every UUID is cut to its first eight characters. No file holds the bot's token, its chat's id, K2's or "
             "KM1's Key ID, nor a bot token's, a private key's, an IPv4 address's or a whole UUID's form: TZ-63a's "
             "records_flow counted each, %d in all." % sum(counts.values()), "",
             "Each file's SHA-256 is in k2-records-manifest.txt. Specification: CryptoTZ/TZ-64-km1-unit.md; the "
             "copier: research/tz63a-k2-balance.py; the unit: engine/k2-bot.py.", ""]
    lines += ["- `%s`, from `%s`: %d lines, %d bytes" % (r[0], r[1], r[4], r[5]) for r in rows]
    return "\n".join(lines) + "\n"


def mode_k2_records():
    """G-K2REC: K2's records copied for their Release by TZ-63a's records_flow, on the Kalshi host alone."""
    assert not is_capture_host() and os.path.isdir(K2_ETC) and os.path.isdir(K2_VAR), \
        "BLOCKED: k2-records runs on the Kalshi host"
    assert not os.path.exists(K2REC), "BLOCKED: %s exists" % K2REC
    m = load_tz63a()
    ok, rows, counts, left, unread = m.records_flow(K2_VAR, K2_ETC, K2REC)
    stop = json.loads(read_text(os.path.join(K2_VAR, "stop.json"), "null") or "null")
    reading = (json.loads(read_text(os.path.join(K2_VAR, "state.json"), "{}") or "{}") or {}).get("reading")
    if ok:
        os.remove(os.path.join(K2REC, "notes.md"))
        with open(os.path.join(K2REC, "notes.md"), "x", encoding="utf-8") as fh:
            fh.write(k2_notes(time.time(), rows, counts, stop, reading))
    for name, rel, l0, b0, l1, b1, h in rows:
        out("RECORD %s from %s: %d lines %d bytes; the copy %d lines %d bytes sha256 %s" % (name, rel, l0, b0, l1, b1,
                                                                                           h))
    for rel in left:
        out("LEFT %s: not a record of K2's" % rel)
    for rel in unread:
        out("UNREAD %s/%s: no value to count" % (K2_ETC, rel))
    for label in sorted(counts):
        out("COUNT %s in the copies: %d" % (label, counts[label]))
    out("K2 STOP %s; READING %s" % (masked(json.dumps(stop, sort_keys=True)) if stop else "none",
                                    json.dumps(reading, sort_keys=True)))
    out("G-K2REC %s: %d files%s" % ("PASS" if ok else "FAIL", len(rows), ", every count 0, %s kept" % K2REC
                                    if ok else "; the copies removed"))
    return 0 if ok else 4


# ---- the self-test: literals and temporary trees -------------------------------------------------------------------


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63a's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-63-km1-account.md", "CryptoReports/TZ-63a-k2-balance-report.md",
                       "CryptoTZ/TZ-69-liq-guard-v3-panel.md", "CryptoTZ/TZ-64a-km1-unit.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-64-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-64-km1-unit-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-63a-k2-balance.md"], OWN_TZ)[0],
       "NUMBER: TZ-63's, TZ-63a's, TZ-64a's and TZ-69's files are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-64-km1-unit\nd\trefs/pull/64/head\n"
                             "e\trefs/tags/rewardbook-streams-1796531420\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-63a-k2-balance\n")[1], "refs: TZ-63a's branch is not this TZ's")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz63a-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("methods", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/root/km1-bot-svc/km1-bot.py", "r", None)), "KM1's code tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("number", "open", ("/etc/kalshi-bot/x", "w", None)), "a write outside the work tree"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("methods", "subprocess.Popen", ("ssh", ["ssh"])) is None and
       policy("number", "subprocess.Popen", ("git", ["git"])) is None and
       policy("scratch", "open", (WORK + "/logs/x", "a", None)) is None, "the hook allows each mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR)) is None for m in CAPTURE_MODES + ("selftest",)) and
       policy("number", "open", ("/dev/sda", None, os.O_RDWR)) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the Kalshi host's modes: the hook
    ok(policy("studio", "subprocess.Popen", ("docker", ["docker"])) is None and
       policy("studio", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("studio", "subprocess.Popen", ("git", ["git"])) is not None and
       policy("studio", "open", (WORK + "/x", "w", None)) is not None and
       policy("studio", "open", (K2_ETC + "/chat-id", "r", None)) is not None,
       "studio runs systemctl and docker, writes nothing and reads no secret")
    ok(policy("k2-records", "open", (K2_VAR + "/state.json", "r", None)) is None and
       policy("k2-records", "open", (K2_ETC + "/chat-id", "r", None)) is None and
       policy("k2-records", "os.listdir", (K2_VAR + "/journal",)) is None and
       policy("k2-records", "open", (K2REC + "/k2--state.json", "xb", None)) is None and
       policy("k2-records", "open", (K2_ETC + "/ed25519.key", "rb", None)) is not None and
       policy("k2-records", "open", (K2_ETC + "/km1/ed25519.key", "rb", None)) is not None and
       policy("k2-records", "open", (K2_VAR + "/state.json", "w", None)) is not None and
       policy("k2-records", "open", (WORK + "/logs/x", "a", None)) is not None and
       policy("number", "os.listdir", (K2_VAR,)) is not None,
       "k2-records reads K2's record and the four values it counts, never a key, and writes its copies alone")
    # G-STUDIO's readings and its judge
    tcp = ("  sl  local_address rem_address   st\n   0: 00000000:0016 00000000:0000 0A 0\n"
           "   1: 3500007F:0035 00000000:0000 0A 0\n   2: 00000000:1538 00000000:0000 01 0\n")
    tcp6 = ("  sl  local_address rem_address st\n   0: 00000000000000000000000000000000:01BB 0:0 0A 0\n"
            "   1: 00000000000000000000000001000000:1F90 0:0 0A 0\n")
    ok(listeners(tcp) == [(22, False), (53, True)] and listeners(tcp6, True) == [(443, False), (8080, True)],
       "the listeners: their ports and loopback, those in LISTEN alone")
    hist = ("Start-Date: 2026-11-20  10:00:00\nCommandline: apt-get -y upgrade\n\n"
            "Start-Date: 2026-12-05  10:00:00\nCommandline: apt-get install -y docker-ce\n"
            "Start-Date: 2026-12-05  11:00:00\nCommandline: /usr/bin/unattended-upgrade\n")
    al = apt_lines(hist)
    ok(al == ["apt-get install -y docker-ce", "/usr/bin/unattended-upgrade"] and
       not [c for c in al if UPGRADE_RE.search(c)] and UPGRADE_RE.search("apt full-upgrade -y") and
       UPGRADE_RE.search("/usr/bin/apt-get -y dist-upgrade") and REBOOT_RE.search(
           'Unattended-Upgrade::Automatic-Reboot "true";') and not REBOOT_RE.search(
           '//Unattended-Upgrade::Automatic-Reboot "true";'), "apt's history since TZ-58 and the automatic reboot")
    good = {"installed": True, "slice": dict(STUDIO_LIMITS), "docker": True, "sock": [0o660, 0, "docker"],
            "slices": {"docker.service": STUDIO_SLICE, "containerd.service": STUDIO_SLICE}, "dev_root": 1,
            "docker_root": "/srv/studio-data/docker", "devs": {"/srv/studio-data/docker": 2, "/var/lib/studio": 2},
            "root_free": ROOT_FREE_MIN, "groups": {"docker": [], "sudo": ["ubuntu"]}, "sudoers": [],
            "users": [{"name": "studio-app", "uid": 998, "shell": "/usr/sbin/nologin", "keys": False}],
            "containers": [{"name": "caddy", "privileged": False, "secopt": ["no-new-privileges:true"], "net": "s",
                            "pid": "", "mounts": [["bind", "/etc/studio/Caddyfile"], ["volume", "/x/volumes/y"]],
                            "ports": {"80/tcp": [{"HostIp": "", "HostPort": "80"}],
                                      "443/udp": [{"HostIp": "0.0.0.0", "HostPort": "443"}]}},
                           {"name": "db", "privileged": False, "secopt": ["no-new-privileges"], "net": "s", "pid": "",
                            "mounts": [], "ports": {"5432/tcp": [{"HostIp": "127.0.0.1", "HostPort": "5432"}]}}],
            "listen": [(22, False), (80, False), (443, False), (5432, True), (53, True)], "pyuser": [],
            "apt": ["apt-get install -y docker-ce"], "ours": dict(OURS), "swap": [SWAP_FILE, SWAP_BYTES, True],
            "swappiness": "10", "ntp": True, "autoreboot": []}
    ok(studio_judge({"installed": False}) == [] and len(studio_judge(good)) == 15 and
       all(r[1] for r in studio_judge(good)), "G-STUDIO: none judged where the studio is not installed; 15 hold")

    def breach(i, edit):
        f = json.loads(json.dumps(good))
        f["listen"] = [tuple(x) for x in f["listen"]]
        edit(f)
        return [k for k, r in enumerate(studio_judge(f)) if not r[1]] == [i]

    edits = ((0, lambda f: f["slice"].update(MemoryMax="infinity")),
             (1, lambda f: f["slices"].update({"docker.service": "system.slice"})),
             (2, lambda f: f["devs"].update({"/var/lib/studio": 1})), (3, lambda f: f.update(root_free=5999999999)),
             (4, lambda f: f["groups"].update(docker=["studio-app"])),
             (5, lambda f: f.update(sock=[0o666, 0, "docker"])),
             (6, lambda f: f["containers"][0].update(privileged=True)),
             (6, lambda f: f["containers"][1].update(pid="host")),
             (6, lambda f: f["containers"][1].update(mounts=[["bind", "/root"]])),
             (7, lambda f: f["containers"][1]["ports"]["5432/tcp"][0].update(HostIp="")),
             (8, lambda f: f.update(listen=f["listen"] + [(5432, False)])),
             (9, lambda f: f["users"][0].update(shell="/bin/bash")), (10, lambda f: f.update(apt=["apt -y upgrade"])),
             (11, lambda f: f.update(pyuser=["/usr/local/lib/python3.12/dist-packages/x"])),
             (12, lambda f: f["ours"].update({OURS[3][0]: "0" * 64})), (13, lambda f: f.update(swappiness="60")),
             (14, lambda f: f.update(autoreboot=["/etc/apt/apt.conf.d/50unattended-upgrades"])))
    ok([i for i, e in edits if not breach(i, e)] == [], "G-STUDIO: each breach fails its own condition alone")
    # K2's records: the notes, and TZ-63a's frozen file loaded by its SHA-256 alone
    notes = k2_notes(1795996800, [("k2--state.json", "state.json", 1, 2, 1, 2, "0" * 64)], {"a": 0},
                     {"reason": "UNRECONCILED", "t": 1795996800}, {"verdict": "UNDECIDABLE", "n": 100})
    ok("by TZ-64: its stop record UNRECONCILED at 2026-11-30T00:00:00Z; its reading UNDECIDABLE at 100 units" in notes
       and "1 files" in notes and "- `k2--state.json`, from `state.json`: 1 lines, 2 bytes" in notes,
       "the Release's notes: the stop, the reading and each file")
    m = load_tz63a(os.path.join(PRIMARY, "research/tz63a-k2-balance.py"))
    ok(m.SECRETS == K2_SECRETS and m.MANIFEST == "k2-records-manifest.txt" and callable(m.records_flow) and
       m.K2_VAR == K2_VAR and m.K2_ETC == K2_ETC, "TZ-63a's records_flow loaded from its frozen file")
    # the capture host's copies into the store
    os.makedirs(TMP + "/tree/logs", exist_ok=True)
    os.makedirs(TMP + "/store", exist_ok=True)
    os.makedirs(TMP + "/tree/skip", exist_ok=True)
    for rel, data in (("logs/a.log", b"a\n"), ("rec.json", b"{}\n"), ("skip/x", b"x")):
        with open(os.path.join(TMP, "tree", rel), "xb") as fh:
            fh.write(data)
    c = copy_tree(TMP + "/tree", TMP + "/store", (TMP + "/tree/skip",), 0, avail=lambda p: 1 << 40)
    ok(c == (2, 2, 0) and sorted(os.listdir(TMP + "/store")) == ["tree--logs--a.log", "tree--rec.json"],
       "copied by exclusive create, the skipped tree left")
    ok(copy_tree(TMP + "/tree", TMP + "/store", (TMP + "/tree/skip",), 0, avail=lambda p: 1 << 40) == (2, 0, 2),
       "held the second time")
    try:
        copy_tree(TMP + "/tree", TMP + "/store2", (), 1 << 41, avail=lambda p: 1 << 40)
        ok(False, "the floor")
    except (AssertionError, FileNotFoundError):
        ok(True, "the floor")
    os.makedirs(TMP + "/rt/k2-records")
    os.makedirs(TMP + "/rt/dl")
    for d in ("k2-records", "dl"):
        for nm in ("k2--state.json", "k2-records-manifest.txt"):
            with open(os.path.join(TMP, "rt", d, nm), "xb") as fh:
                fh.write(nm.encode())
    with open(TMP + "/rt/k2-records/notes.md", "xb") as fh:
        fh.write(b"notes\n")
    proved = released(TMP + "/rt")
    os.remove(TMP + "/rt/dl/k2--state.json")
    ok(proved and not released(TMP + "/rt") and not released(TMP + "/none"),
       "K2's records left to the Release only where every copy's download is equal")
    with open(TMP + "/other.py", "xb") as fh:
        fh.write(b"pass\n")
    try:
        load_tz63a(TMP + "/other.py")
        ok(False, "another file refused")
    except AssertionError:
        ok(True, "another file refused")
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "selftest": (0, mode_selftest), "studio": (0, mode_studio), "k2-records": (0, mode_k2_records)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-64 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hook %d; lookups %d, requests %d; exit %s" % (
            peak(), len(REFUSED), COUNTS["lookups"], COUNTS["requests"], rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```

## Appendix C — `deploy/systemd/km1-bot.service`, KM1's unit file

```ini file=deploy/systemd/km1-bot.service
# btc-5m-twap: KM1's unit, resting bids for the favourite on Kalshi at 0.10 contract from subaccount 1, from the
# Kalshi host in Stockholm (TZ-64, CANON PART II). Installed byte for byte as /etc/systemd/system/km1-bot.service on
# the Kalshi host alone. Its stop is systemctl disable --now, which it answers by cancelling every resting order of
# subaccount 1 before it exits; the Boss's is «Стоп» in its own Telegram chat; the last, KM1's key's deletion in his
# Kalshi account. MemoryLow protects it from the reclaim the studio beside it would cause (map section 7 item 233).
[Unit]
Description=KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host
Wants=network-online.target
After=network-online.target time-sync.target
StartLimitIntervalSec=3600
StartLimitBurst=5

[Service]
Type=simple
WorkingDirectory=/root/km1-bot-svc
ExecStart=/usr/bin/python3 -B -u /root/km1-bot-svc/km1-bot.py serve
Environment=LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
Restart=on-failure
RestartSec=60
RestartPreventExitStatus=2 3
TimeoutStopSec=90
MemoryMax=192M
MemoryLow=100M
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/km1-bot
StandardOutput=append:/var/lib/km1-bot/service.log
StandardError=append:/var/lib/km1-bot/service.log

[Install]
WantedBy=multi-user.target
```

## Appendix D — `b-deploy.sh`, B-DEPLOY, on the stage alone

```bash file=b-deploy.sh
#!/bin/bash
# TZ-64 B-DEPLOY - KM1's unit on the Kalshi host beside K2's, one sequence, each step gated on the one before it: KH;
# G-STUDIO, map section 7 item 233's conditions where the studio is installed; G-K2, K2's code, unit and stop read,
# and its records never touched; KM1's chat pinned from the Boss's /start (find-chat); KM1's code, the three frozen
# files it loads and its unit file installed byte for byte; MEMLOW, MemoryLow on K2's unit and KM1's under
# system.slice's; G-READY; G-PROVE (its bids placed and read resting, a cross refused, one cancelled; the bot asks the
# Boss in KM1's own Telegram chat to press «Стоп»); G-HOLD; the drill's stop cleared; G-UNIT; and, 15 minutes after
# KM1's start, G-LIVE with the memory beside the studio's, and G-K2 again. Started by the Executor or by the
# Boss with the same line, under systemd-run, so that no dropped connection ends it (TZ-64 section 3.5). Its log is
# /root/tz64-work/logs/60-deploy.log. A FAIL after KM1 started stops it, systemctl disable --now, which KM1 answers by
# cancelling every resting order of subaccount 1 before it exits; nothing of K2's is touched.
exec >>/root/tz64-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz64-work
SVC=/root/km1-bot-svc
VAR=/var/lib/km1-bot
ETC=/etc/kalshi-bot/km1
PY=/usr/bin/python3
UNIT=km1-bot.service
K2UNIT=k2-bot.service
K2SUM="bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/k2-bot-svc/k2-bot.py"
SUMS="800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1  km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  km1-bot.service"
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
k2prop() { systemctl show "$K2UNIT" -p "$1" --value; }
k2props() { systemctl show "$K2UNIT" -p ActiveState -p SubState -p ExecMainStatus -p NRestarts -p MainPID \
            -p UnitFileState | tr '\n' ' '; echo; }
k2stop() { if [ -e /var/lib/k2-bot/stop.json ]; then "$PY" -I -B -c 'import json, sys
print(json.load(open(sys.argv[1])).get("reason"))' /var/lib/k2-bot/stop.json; else echo none; fi; }
k2why() { if [ -e /var/lib/k2-bot/stop.json ]; then "$PY" -I -B -c 'import json, re, sys, time
r = json.load(open(sys.argv[1]))
u = re.compile("[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
print(u.sub(lambda m: m.group(0)[:8] + "...", "%s at %s: %s" % (
    r.get("reason"), time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(r.get("t") or 0)), r.get("detail"))))
' /var/lib/k2-bot/stop.json; else echo none; fi; }
k2tail() { f=$(ls /var/lib/k2-bot/journal/*.jsonl 2>/dev/null | tail -n 1); if [ -n "$f" ]; then "$PY" -I -B -c '
import json, sys, time
rows = [json.loads(x) for x in open(sys.argv[1]).read().splitlines()[-12:] if x.strip()]
print("; ".join("%s %s" % (time.strftime("%m-%dT%H:%M:%SZ", time.gmtime(r.get("t") or 0)), r.get("k")) for r in rows))
' "$f"; else echo none; fi; }
mem() { cat "/sys/fs/cgroup/$1" 2>/dev/null || echo none; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/km1-bot.py" "$@"); }
stage() { (cd "$W/engine" && "$PY" -B "$W/engine/km1-bot.py" "$@"); }
fail() {
    say "FAIL at $1"
    if [ "$STARTED" = 1 ]; then
        systemctl disable --now "$UNIT"
        say "KM1 stopped, disable --now exit=$?: $(props)"
        eng status
        tail -n 5 "$VAR/service.log"
        say "KM1's last term event: $(grep -h '"k":"term"' "$VAR"/journal/*.jsonl 2>/dev/null | tail -n 1)"
    fi
    say "END exit=1"
    exit 1
}

say "BEGIN pid $$"
stage host || fail "KH: not the Kalshi host"

# -- 0. G-STUDIO again, at the install's own instant: map section 7 item 233's conditions where the studio is installed
(cd "$W" && "$PY" -I -B "$W/research/tz64-km1-unit.py" studio) || fail "G-STUDIO: map section 7 item 233"

# -- 1. G-K2 before: K2 read, never touched -------------------------------------------------------------------------
printf '%s\n' "$K2SUM" | sha256sum -c - || fail "G-K2: K2's installed code is not the bytes KM1 loads its rules from"
K2ACT=$(k2prop ActiveState)
K2PID=$(k2prop MainPID)
K2NR=$(k2prop NRestarts)
say "G-K2 before: $(k2props)its stop record: $(k2why)"
say "G-K2 before, its own status: $(cd "$W/engine" && "$PY" -B "$W/engine/k2-bot.py" status | grep 'STATUS ')"
say "G-K2 before, its journal's last events: $(k2tail)"

# -- 2. KM1's chat, pinned from the Boss's /start ---------------------------------------------------------------------
[ -f "$ETC/telegram-token" ] || fail "KM1's bot's token not written"
stage find-chat || fail "find-chat: no chat pinned"

# -- 3. KM1 not installed yet; its code, the three frozen files and its unit file, byte for byte ---------------------
[ ! -e "$SVC" ] && [ ! -e "$VAR" ] && [ "$(prop LoadState)" = not-found ] || fail "install: KM1 found installed"
(cd "$W/engine" && printf '%s\n' "$SUMS" | sha256sum -c -) || fail "install: the staged bytes"
install -d -m 0700 -o root -g root "$SVC" "$VAR" || fail "install: $SVC and $VAR"
for f in km1-bot.py k2-bot.py tz56-k0-favourite.py tz58-kalshi-host.py km1-bot.service; do
    install -m 0600 -o root -g root "$W/engine/$f" "$SVC/$f" || fail "install: $f"
done
install -m 0644 -o root -g root "$W/engine/km1-bot.service" "/etc/systemd/system/$UNIT" || fail "install: the unit"
systemctl daemon-reload || fail "install: daemon-reload"
(cd "$SVC" && printf '%s\n' "$SUMS" | sha256sum -c -) || fail "install: the installed bytes"
cmp "$SVC/km1-bot.service" "/etc/systemd/system/$UNIT" || fail "install: the unit file"
ls -la "$SVC" "/etc/systemd/system/$UNIT"
say "installed: $(props)"
[ "$(prop LoadState)" = loaded ] && [ "$(prop UnitFileState)" = disabled ] || fail "install: the unit's state"

# -- 3b. MEMLOW: K2's unit and KM1's protected under system.slice (map section 7 item 233) ---------------------------
systemctl set-property "$K2UNIT" MemoryLow=100M && systemctl set-property system.slice MemoryLow=200M ||
    fail "MEMLOW: set-property"
LOWS="$(k2prop MemoryLow) $(systemctl show system.slice -p MemoryLow --value)"
LOWS="$LOWS $(mem system.slice/memory.low) $(prop MemoryLow)"
say "MEMLOW K2's unit, system.slice, its cgroup and KM1's unit: $LOWS"
[ "$LOWS" = "104857600 209715200 209715200 104857600" ] || fail "MEMLOW: read back"

# -- 4. G-READY, once -----------------------------------------------------------------------------------------------
eng ready || fail "G-READY"

# -- 5. G-PROVE, once for this code ---------------------------------------------------------------------------------
say "G-PROVE: KM1's bids placed and read resting, a cross refused, one cancelled; the bot asks the Boss in KM1's chat to press «Стоп»"
eng prove || fail "G-PROVE"

# -- 6. G-HOLD: the drill's stop record keeps KM1 down, then the stop is cleared --------------------------------------
[ -f "$VAR/stop.json" ] && "$PY" -I -B -c 'import json, sys
sys.exit(0 if json.load(open(sys.argv[1])).get("reason") == "drill" else 1)' "$VAR/stop.json" ||
    fail "G-HOLD: no drill's stop record"
systemctl start "$UNIT"
say "started with the stop record standing, exit=$?; read in 45 s"
sleep 45
say "G-HOLD read: $(props)"
eng unit hold
tail -n 3 "$VAR/service.log"
[ "$(prop ExecMainStatus)" = 3 ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop ActiveState)" != active ] &&
    [ "$(prop ActiveState)" != activating ] || fail "G-HOLD"
tail -n 3 "$VAR/service.log" | grep -q 'SERVE the stop record stands' || fail "G-HOLD: the unit's own line"
tail -n 3 "$VAR/service.log" | grep -q 'lookups 0, requests 0$' || fail "G-HOLD: a request was made"
systemctl reset-failed "$UNIT"
say "G-HOLD PASS"
eng clear-stop || fail "the stop cleared"
[ ! -e "$VAR/stop.json" ] || fail "a stop record stands"

# -- 7. G-UNIT ------------------------------------------------------------------------------------------------------
STARTED=1
systemctl enable --now "$UNIT" || fail "G-UNIT: enable --now"
say "enabled and started; read in 60 s"
sleep 60
say "G-UNIT read: $(props)"
eng unit start
eng status
tail -n 20 "$VAR/service.log" | grep -q 'SERVE start: ' || fail "G-UNIT: the unit's start line"
[ "$(mem system.slice/km1-bot.service/memory.low)" = 104857600 ] || fail "G-UNIT: KM1's memory.low"
[ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop UnitFileState)" = enabled ] ||
    fail "G-UNIT"
say "G-UNIT PASS"

# -- 8. G-LIVE, 15 minutes after KM1's start: two passes of the scan at least, no stop; and G-K2 again ---------------
PID=$(prop MainPID)
T0=$(date -d "$(prop ActiveEnterTimestamp)" +%s)
WAIT=$(( T0 + 900 - $(date +%s) ))
[ "$WAIT" -gt 0 ] && { say "G-LIVE read in $WAIT s"; sleep "$WAIT"; }
say "G-LIVE read: $(props)"
eng unit live
eng status
SCANS=$("$PY" -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get("scans") or 0)' "$VAR/state.json")
say "G-LIVE the unit's passes of the scan: $SCANS"
say "G-LIVE memory: MemAvailable $(awk '/^MemAvailable:/ {print $2 * 1024}' /proc/meminfo); KM1 $(mem \
system.slice/km1-bot.service/memory.current) now, $(mem system.slice/km1-bot.service/memory.peak) at its peak; \
system.slice $(mem system.slice/memory.current); the studio $(mem studio.slice/studio-app.slice/memory.current)"
[ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop MainPID)" = "$PID" ] &&
    [ ! -e "$VAR/stop.json" ] && [ "$SCANS" -ge 2 ] || fail "G-LIVE"
say "G-LIVE PASS"
printf '%s\n' "$K2SUM" | sha256sum -c - || fail "G-K2 after: K2's installed code changed"
WHY=$(k2stop)
say "G-K2 after: $(k2props)its stop record: $WHY"
if [ "$K2ACT" != active ]; then
    say "G-K2 PASS: K2 was not running before this run"
elif [ "$(k2prop ActiveState)" = active ] && [ "$(k2prop MainPID)" = "$K2PID" ] && [ "$(k2prop NRestarts)" = "$K2NR" ]; then
    say "G-K2 PASS: K2 runs as before, the same process"
elif [ "$WHY" != none ] && [ "$WHY" != FOREIGN ]; then
    say "G-K2 PASS: K2 stopped itself meanwhile, on $WHY - a ground of its own, not a fill of KM1's"
else
    fail "G-K2 after"
fi
say "END exit=0"
exit 0
```
