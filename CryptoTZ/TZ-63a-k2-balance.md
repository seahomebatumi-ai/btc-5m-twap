# TZ-63a — K2 on its own subaccount's cash: its balance read from Kalshi's listing of subaccount balances, its new code proved over its state by its own code and started again; and K2's records published

**Canonical filename:** `TZ-63a-k2-balance.md`. The committed file takes this name and no other.

**It corrects TZ-63** (CANON hard rule 4). TZ-63 BLOCKED at G-FUND, F4: the Boss's deposit moved to subaccount `1`,
and K2's money did not reconcile on subaccount `0` after the move, because `GET /portfolio/balance`'s
`balance_breakdown`, read naming subaccount `0`, still counted subaccount `1`'s `50` USD (TZ-63's report §1; §1.1
below). TZ-63's code for K2, pull request #60, read its balance from that breakdown and never ran; K2 on `main`'s code
stopped itself `UNRECONCILED` at 10:44:32 UTC on 2026-11-30 and stands so. **This TZ replaces pull request #60:** K2's
code built from `main`'s by 24 edits — TZ-63's 23, seven of them rewritten, and one more — reads its subaccount's cash
from Kalshi's listing of subaccount balances; pull request #60 is closed unmerged; the code is proved over K2's state
and K2 starts again. **And it publishes K2's records** as a Release — map §9 O7's fourth step, its first snapshot.

**Executor model: Claude Opus 5.5.** A running unit's code replaced and proved over its state, its money reconciled on a
subaccount, two hosts, a Release.

**Required System Map revision:** `2026-11-30-c`, which ships with this TZ — `SYSTEM-MAP.md` at the root and this file
in `CryptoTZ/`, one upload. It moves no row; this TZ's merge replaces the `frozen` row of `engine/k2-bot.py` and adds
`research/tz63a-k2-balance.py`, which the revision attached to its verdict carries (CANON hard rule 17; no other
uploaded TZ waits to run).

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0, the fingerprint gate and
its table; §1, the repository and its refs; §3, the units, the trees on the host and the session directories; §5, the
rows K2 and KM1; §6, its rows — each by its name, less the date and source that end some names — host; host identity,
for TZ host gates; language; git remote; egress; disk; disk floors and caps, as each code reads them; headroom —
measured on total free space, and conditional; the consumer; Kalshi host — Stockholm; Kalshi host identity, for TZ host
gates; Kalshi's Trade API for K2; Kalshi's subaccounts and keys; process supervision; memory; clock; sandbox limit —
network; GitHub Releases — the archives' destination; sandbox limit — destructive actions; and harness — background
output; §7 items 89, 98, 118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 167, 174, 175, 177, 189, 191, 212, 216, 219,
220, 221, 222, 224 and 225; §9, the rows O2, O7 and O9. **And TZ-63**, `CryptoTZ/TZ-63-km1-account.md` — §0, §1.5,
§3.5, §3.6, §9 and Appendix C, which this TZ follows — with its report, whose finding it corrects.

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
touched; §0.6, the Kalshi host, reached as `kalshi-host`, read by KH and G-LOGINS before anything of K2's changes.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, to Kalshi's Trade API,
`https://external-api.kalshi.com/trade-api/v2`, every request signed by K2's key — and nothing else:

- **by K2's new code, `engine/k2-bot.py` at Appendix B's SHA-256, its modes `host`, `logins`, `reprove`, `clear-stop`,
  `status`, `unit` and `serve`:** what TZ-59b authorized, each read of the account and the cancel of every order naming
  subaccount `0`, as TZ-63 authorized them; **its subaccount's cash by `GET /portfolio/subaccounts/balances`**, in
  `serve` and `reprove`; `reprove`'s reads — the fills, settlements, positions and resting orders, each once naming
  subaccount `0` and once naming none, the listing of subaccount balances, and `GET /portfolio/balance` once naming
  none and once naming subaccount `0` and exchange index `0` — and its cancel of every resting order of subaccount `0`
  at the drill's stop; **K2's orders, `serve`'s alone, as TZ-59b authorized them;** and K2's bot on **Telegram's Bot
  API** — `getMe`, `getUpdates`, `sendMessage` to the pinned chat;
- **by this run's instrument, `research/tz63a-k2-balance.py`: none** — its mode `records` reads K2's files on the host.

**No order placed, amended or cancelled but K2's; no money moved but K2's orders, their fees and Kalshi's settlements;
no key made, changed or deleted; no subaccount made; no transfer; KM1's key and subaccount `1` untouched; no other
venue.** From the capture host: `git` and `gh` — the branch and its pull request, **pull request #60 closed unmerged
with a comment**, and **the Release `tz-63a-k2-records`** with its tag; `curl`, the Release's assets downloaded
anonymously; `ssh` and `scp` with the Kalshi host.

**Before `EXECUTE TZ-63a`:** the Boss uploads this file into `CryptoTZ/` and `SYSTEM-MAP.md` into the root, in one
upload, and nothing else. **No deposit, withdrawal, transfer or trade of his own on the Kalshi account, and K2 left as
it stands** — stopped, its stop record `UNRECONCILED` (§1.4; map §7 item 216). **His one hands-on step sits inside the run** (map §7
item 132): **«Стоп»** (§3.4), when K2's bot asks, within 30 minutes. A block the session's classifier refuses is one
paste more, at its own point (§3).

**When: begun at any hour but from 03:00:00 to 07:30:00 UTC on any day, and from 07:30:00 to 10:30:00 UTC on a
Thursday** — the capture host's package manager in the morning (map §6, process supervision), and Kalshi's weekly
maintenance, a trading pause every Thursday 08:00 to 10:00 UTC in winter, with half an hour on each side (TZ-58 §0.0).
§0.0 reads the clock and, inside either window, begins nothing and owes no report. About an hour of the session's wall
clock beside the Boss's press (§6).

**What this TZ is.** **(a)** It reads, before anything of K2's changes, the Kalshi host's identity and every login it
accepted since its boot (map §7 items 212 and 220) and its sshd's methods from outside. **(b)** It builds K2's new code
from `main`'s by Appendix B's 24 edits — every read of the account and the cancel of every order naming subaccount `0`,
as TZ-63's code did, **and the subaccount's cash read from its own row of Kalshi's listing of subaccount balances**,
nothing of K2's rule, money or reading changed — on a branch with its pull request, and closes pull request #60
unmerged. **(c)** B-K2FIX: with K2 as TZ-63 left it (G-K2), it installs the new code, clears the reconciliation's stop,
proves the code over K2's state by its own code with the Boss's «Стоп» (G-REPROVE), and starts K2 again (G-HOLD, G-UNIT,
G-LIVE); a FAIL after the install puts `main`'s code back and leaves K2 stopped. **(d)** G-RECORDS: it copies K2's
records with every UUID cut, counts in the copies the bot's token, its chat's id, K2's and KM1's Key IDs and their forms
— none — and publishes them as the Release `tz-63a-k2-records`, downloaded anonymously and compared byte for byte
(G-UPLOAD, G-DOWNLOAD). One file new and one replaced on the branch, Appendices A and B; B-K2FIX's script, Appendix C.
**From then K2 trades as before on subaccount `0`'s cash alone, and its records to this run are public.**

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
ready = not (10800 <= s < 27000) and not (thu and 27000 <= s < 37800) and free >= 7845535636 and mem >= 115104000
print("ready=%d: second %d of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday %s); %d bytes free on /var/lib, 7845535636 needed; MemAvailable %d, 115104000 needed; at %d %s" % (ready, s, thu, free, mem, now, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOF2
```

**`ready=1` begins the run. `ready=0`, or a read that ends without its `ready=` line, begins nothing:** no directory is
made, nothing is written, committed or pushed and no report is written — this TZ has not executed (CANON hard rule 5) —
and the Executor gives the Boss the read's line as printed and, in one line, in Russian, the next instant to send
`EXECUTE TZ-63a`: 07:30 UTC, or 10:30 UTC on a Thursday, where the clock stopped it, an hour later where memory or the
disk did. This is not BLOCKED and owes no report (contract §5). The read may run more than once before the work tree
exists; each run's line goes into `logs/00-ready.log` once it does (TZ-63's report §6 item 1). Then:

```
mkdir /root/tz63a-work /root/tz63a-work/logs /root/tz63a-work/aux; echo "exit=$?"
```

`exit=0` proves none existed; anything else is BLOCKED. The readiness read is run again into `logs/00-ready.log`.
**From here every command's output goes to a log, one file per step, under the names §3's table fixes** — the capture
host's under `/root/tz63a-work/logs/`, the Kalshi host's under its own `/root/tz63a-work/logs/` until §3.6 copies them
(map §7 item 89). **A file the Executor writes to run a block of this text from a file, or a listing it compares, goes
under `/root/tz63a-work/aux/`** and is reclaimed with the logs (TZ-63's report §6 items 3 and 4); nothing goes to the
session's scratchpad but B-RECLAIM-OWN's log, §9.

Six abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`, on the capture host.
- **`I0`** — `P /root/tz63a-work/stage/research/tz63a-k2-balance.py`, the staged instrument, for §0 alone.
- **`I`** — `P /root/tz63a-work/wt/research/tz63a-k2-balance.py`, the committed instrument, from §3.1 on.
- **`R`** — `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host`: a command on the Kalshi host,
  never asking for anything and never printing an error of its own, whose text would carry the host's address (§2 item
  6); its exit tells. **Every `R` is a new connection by the Executor's key.**
- **`L M NN`** — K2's new code's mode `M` on the Kalshi host, from the work tree's copy, into its log `NN`, with the
  session's tool timeout at its maximum, 600 s: `R 'cd /root/tz63a-work/engine && { date -u +%FT%T.%NZ;
  /usr/bin/python3 -B /root/tz63a-work/engine/k2-bot.py M; echo "exit=$?"; } >> /root/tz63a-work/logs/NN.log 2>&1;
  tail -n 80 /root/tz63a-work/logs/NN.log'`. **`LI M NN`** — the instrument's mode `M` there the same way: `R 'cd
  /root/tz63a-work && { date -u +%FT%T.%NZ; /usr/bin/python3 -B /root/tz63a-work/engine/tz63a-k2-balance.py M; echo
  "exit=$?"; } >> /root/tz63a-work/logs/NN.log 2>&1; tail -n 80 /root/tz63a-work/logs/NN.log'`. **Each one's paste**,
  where the classifier refuses it, is the quoted part alone, run by the Boss in a terminal on the Kalshi host — reached
  by `ssh kalshi-host` as root on the capture host — and the Executor then reads that log with `R 'tail -n 80
  /root/tz63a-work/logs/NN.log'` and runs none of it again (map §7 item 144).
- **`S`** — the scratchpad directory the session's system prompt names (map §7 item 98).

**Every mode of the instrument runs from `/root/tz63a-work`, on either host — `main` asserts it** — and every mode of
K2's new code from `/root/tz63a-work/engine` or `/root/k2-bot-svc` on the Kalshi host. **Every mode of either prints, on
every exit, its peak memory and the hook's refusals; K2's its lookups and requests.**

### 0.1 The files, staged

Extract Appendices A and C from this TZ as the primary checkout carries it after contract §1's pull; build K2's new
code from `main`'s `engine/k2-bot.py` by Appendix B's 24 edits, in order, each one's old text found exactly once; and
copy beside it `main`'s own `engine/k2-bot.py` — the code B-K2FIX's `putback` installs again — and the two frozen files
K2 loads, from the same checkout, with this script, verbatim, its one argument the destination, its output into
`logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz63a-work/stage <<'EOF2'
import hashlib, os, sys
REPO = "/root/btc-5m-twap"
SRC = REPO + "/CryptoTZ/TZ-63a-k2-balance.md"
DEST = sys.argv[1]
WANT = {"research/tz63a-k2-balance.py": "6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3",
        "b-k2fix.sh": "f4b09540c5499a3792c53e95dbb22907e2aa9d57b1bcd1b33a37e44db9ba94b9"}
K2_MAIN = "128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c"
K2_NEW = "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"
FROZEN = {"research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db",
          "research/tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"}
with open(SRC, encoding="utf-8") as fh:
    lines = fh.read().split("\n")
files, edits, i = {}, {}, 0
while i < len(lines):
    if lines[i].startswith("```") and (" file=" in lines[i] or " edit=" in lines[i]):
        head, j = lines[i], i + 1
        while lines[j] != "```":
            j += 1
        text = "\n".join(lines[i + 1:j]) + "\n"
        if " file=" in head:
            files[head.split(" file=", 1)[1].strip()] = text.encode("utf-8")
        else:
            path, kind = head.split(" edit=", 1)[1].split()
            assert path == "engine/k2-bot.py", head
            k, num = kind.split("=")
            edits.setdefault(int(num), {})[k] = text
        i = j
    i += 1
assert sorted(files) == sorted(WANT), sorted(files)
assert sorted(edits) == list(range(1, 25)) and all(sorted(e) == ["new", "old"] for e in edits.values()), sorted(edits)
with open(os.path.join(REPO, "engine/k2-bot.py"), "rb") as fh:
    main_k2 = fh.read()
assert hashlib.sha256(main_k2).hexdigest() == K2_MAIN, "main's engine/k2-bot.py"
text = main_k2.decode("utf-8")
for n in sorted(edits):
    assert text.count(edits[n]["old"]) == 1, "edit %d: its old text occurs %d times" % (n, text.count(edits[n]["old"]))
    text = text.replace(edits[n]["old"], edits[n]["new"])
out = {"research/tz63a-k2-balance.py": files["research/tz63a-k2-balance.py"],
       "engine/tz63a-k2-balance.py": files["research/tz63a-k2-balance.py"],
       "b-k2fix.sh": files["b-k2fix.sh"], "engine/k2-bot.py": text.encode("utf-8"), "engine/k2-bot-main.py": main_k2}
want = dict(WANT, **{"engine/tz63a-k2-balance.py": WANT["research/tz63a-k2-balance.py"], "engine/k2-bot.py": K2_NEW,
                     "engine/k2-bot-main.py": K2_MAIN})
for rel, sha in FROZEN.items():
    with open(os.path.join(REPO, rel), "rb") as fh:
        out["engine/" + os.path.basename(rel)] = fh.read()
    want["engine/" + os.path.basename(rel)] = sha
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
| `research/tz63a-k2-balance.py` and its copy `engine/tz63a-k2-balance.py` | 793 | 40,440 | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` |
| `engine/k2-bot.py`, `main`'s by Appendix B's 24 edits | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/k2-bot-main.py`, `main`'s `engine/k2-bot.py` | 2,777 | 143,294 | `128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c` |
| `b-k2fix.sh` | 129 | 6,775 | `f4b09540c5499a3792c53e95dbb22907e2aa9d57b1bcd1b33a37e44db9ba94b9` |
| `engine/tz56-k0-favourite.py`, from `research/` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `engine/tz58-kalshi-host.py`, from `research/` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |

Seven files, `626,566` bytes. A failed assert or another hash is BLOCKED. The staged instrument runs §0.2's
`fingerprint`, §0.5's `number` and `refs` and §0.6's `methods`; the staged `engine/` and `b-k2fix.sh` are what §0.6
sends to the Kalshi host.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log` (`mode_fingerprint`), performs contract §1 steps 3 and 4 inside the
instrument and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-11-30-c`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **81** rows each printed in lines, bytes and SHA-256 — **78** `frozen`
rows asserted equal to the map, `engine/k2-bot.py` at `128f337c…` among them, **2** `tracked`, **1** `reported`; and the
map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS` or stops at the first mismatch, which is BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, output verbatim into `logs/03-host-gate.log`:

```
date -u; date -u +%s; uptime -s; nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
command -v ssh scp git gh curl
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-rewardbook /root/btc-forensics
find /var/lib/btc-rewardbook -name '*.stream.jsonl.gz' -printf '%s\n' | awk '{s += $1} END {print s + 0}'
find /root/btc-forensics -type f | wc -l
test -e /root/.ssh/kalshi-host; echo "/root/.ssh/kalshi-host exit=$?"
grep -c '^Host kalshi-host$' /root/.ssh/config
test -e /root/tz63-work; echo "/root/tz63-work exit=$?"
git -C /root/btc-5m-twap worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008` (map §6, disk); `grep -c` prints at least `1`. With H1
  this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`.
- **H4** — `command -v` prints five paths, one each for `ssh`, `scp`, `git`, `gh` and `curl`.
- **H5** — the Executor's key and the alias: `/root/.ssh/kalshi-host exit=0` and `grep -c` prints `1` (TZ-58; map §6,
  Kalshi host identity).
- **Memory gate** — `MemAvailable` at least `115,104,000` bytes; a read below it is read again 60 s later, five reads at
  most, the first at or above it passing (§0.4; map §7 item 137).
- **Disk gate** — `avail` at least `7,845,535,636` bytes (§0.4).

These are eight checks — H2 two — and any one failing is BLOCKED. **The rest is printed and carries no threshold:** the
six units this TZ leaves alone, whose states §3.6 prints again; `telemetry-watch.service`'s state, on which map §6's
headroom is conditional; the reward book's store and the forensic store, and **the margin** — `avail` and the reward
book's stream files, the `find`'s sum, less `7,300,000,000` and `445,535,636` (map §7 item 175); **TZ-63's work tree**,
`/root/tz63-work`, which §3.3 reclaims where it stands — TZ-63's §9 removed it (TZ-63's report §3); the worktrees,
which map §3 registers as the primary checkout and `/root/btc-recorder-svc` (map §7 item 221); and the listing of the
directory that holds the session's own (map §7 item 150).

### 0.4 Resource floors, in exact bytes

**The capture host's disk: `7,845,535,636` bytes available on `/var/lib`, at §0.0 and §0.3** — the reward book's
`STREAM_FLOOR`, `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190), plus `PEAK`, `445,535,636`, the most
its store holds between two runs of its archive (map §6, disk floors and caps), plus `100,000,000`, this session's writes
there at most: the worktree — `main`'s `229` files of `22,173,708` bytes at `8c59dae`, counted by the Architect with
`git ls-tree -r -l` on 2026-11-30, with this file, the map's change and the branch's two files, under `22,700,000`; the
stage, `626,566` bytes, §0.1's seven files; the Kalshi host's logs as copied, under `5,000,000`; **K2's records, their
copy and their download, twice K2's tree at its bound, `40,000,000`** (§0.6); and the forensic copies of TZ-63's tree,
where it stands, under `5,000,000`. **The Kalshi host's disk: `2,247,483,648` bytes available on `/`** at the start of
every mode of K2's that reads the venue (`DISK_FLOOR`), journald's `SystemKeepFree`, `2,147,483,648`, under which the
journal writes nothing (TZ-58 §1.4), and `100,000,000` of the modes' own; **and `2,267,483,648` at §0.6**, that and the
records' copy, `20,000,000` at most; map §6 records `16,658,993,152` bytes of `/` available at TZ-59b's reads.

**Memory.** **The capture host: `MemAvailable` at least `115,104,000` bytes at §0.0 and §0.3** — twice
`⌈48,000,000 × 1.199⌉ = 57,552,000`, a bound above every peak of the code this run runs there in the Architect's runs
under Python 3.12.3 on 2026-11-30 — the instrument's heaviest mode, `fingerprint`, `19,980,288` to `20,119,552`
across three runs, and K2's new code's `selftest`, `45,903,872` and `46,084,096` in two — at the ratio TZ-37 measured between a host's peak and the Architect's for one code (map §6, memory; §7
item 156). **The Kalshi host: at least `230,208,000` bytes at the start of K2's `reprove` and `serve`** (`MEM_FLOOR` in
K2's code; `floors`); `records` holds at most K2's tree, `20,000,000` bytes, under the same bound; map §6 records
`602,157,056` to `633,958,400` bytes available across TZ-59b's reads, with K2 running. A read below a floor is read
again every 60 s, five reads at most, the first at or above it passing and five below it BLOCKING (map §7 item 137).
Every mode on the capture host runs under `nice -n 19`: it has one processor.

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (`mode_number`): **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-63a-k2-balance.md` and no other file whose name begins with `TZ-63a-`, and `CryptoReports/` none (CANON
hard rule 2; map §7 item 127) — TZ-63's files begin `TZ-63-`, another number; `NUMBER PASS - 2 of 2`, or BLOCKED. Then
`I0 refs`, into `logs/05-refs.log` (`mode_refs`): `HEAD` and `refs/heads/main`, and every other ref counted by kind,
never every tag (map §7 item 177); **BLOCKED** where `refs/heads/tz-63a-k2-balance` exists. The Architect read 301 ref
lines at 11:24 UTC on 2026-11-30 (map §1); the upload of this file and the map adds a commit and the reward book's
archive a tag every three hours: a kind whose count differs is named, not BLOCKING. Both modes run again in §3.1.

### 0.6 The Kalshi host — its access, its identity, its logins, and the copy

**Access, as TZ-63 left it.** Into `logs/06-access.log`:

```
R true; echo "exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh -G -T kalshi-host | grep -E '^(user|hostkeyalias|identityfile|identitiesonly|serveraliveinterval) '
ssh-keygen -lF kalshi-host
R 'hostname -s; id -un; test -e /root/tz63a-work; echo "work tree exit=$?"; test -e /etc/kalshi-bot/admin; echo "admin key exit=$?"; test -e /etc/kalshi-bot/km1/key-id; echo "km1 key exit=$?"; test -e /var/lib/k2-bot/stop.json; echo "K2 stop record exit=$?"; systemctl is-active k2-bot.service; echo "K2 unit exit=$?"; sha256sum /root/k2-bot-svc/k2-bot.py; du -sb /var/lib/k2-bot; df -B1 --output=avail /'
```

**`R true` must print `exit=0`; the Executor's key's fingerprint `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`;
the pinned keys exactly one `ED25519` key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types
beside it allowed; and the last read `root`, `work tree exit=1`, `admin key exit=1`, `km1 key exit=0` — KM1's Key ID,
which G-RECORDS counts — and `avail` at least `2,267,483,648`.** K2's stop record, its unit's state, its code's SHA-256
and its tree's size are printed — expected `exit=0`, `failed`, `128f337c…` and some megabytes — and carry no threshold
here: B-K2FIX's G-K2 reads the first three (§3.4), and **G-RECORDS runs only where the size is at most `20,000,000`
bytes** (§3.5). Anything else is BLOCKED (map §6, Kalshi host identity). **The copy**, into `logs/07-copy.log`:

```
R 'mkdir /root/tz63a-work /root/tz63a-work/logs; echo "exit=$?"'
scp -q -r -o BatchMode=yes -o LogLevel=QUIET /root/tz63a-work/stage/engine kalshi-host:/root/tz63a-work/engine; echo "scp exit=$?"
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz63a-work/stage/b-k2fix.sh kalshi-host:/root/tz63a-work/b-k2fix.sh; echo "scp exit=$?"
R 'cd /root/tz63a-work && sha256sum engine/tz63a-k2-balance.py engine/k2-bot.py engine/k2-bot-main.py engine/tz56-k0-favourite.py engine/tz58-kalshi-host.py b-k2fix.sh && wc -lc engine/tz63a-k2-balance.py engine/k2-bot.py b-k2fix.sh'
```

`exit=0`, both `scp exit=0`, and §0.1's lines, bytes and SHA-256 for the six files — anything else is BLOCKED.

**KH — the host's identity:** `L host 40-host` (K2's `mode_host`, `kh_checks`, `assert_kalshi_host`, unchanged by
Appendix B): **KH1** Ubuntu 24.04, **KH2** Python 3.12, **KH3** neither `/var/lib/btc-recorder` nor `/root/btc-5m-twap`
present, **KH4** neither the live host's first label `vs-2348` nor its `ED25519` host key, **KH5** the Kalshi host's own
`ED25519` host key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, and `/etc/kalshi-bot/` present. `KH PASS: 5
of 5` and `exit=0`, or BLOCKED.

**G-LOGINS — map §7 items 212 and 220, before anything of K2's changes:** `L logins 41-logins` (K2's `mode_logins`,
unchanged by Appendix B, as TZ-59b and TZ-63 ran it): **L1** the journal holds this boot from its first minute; **L2**
every acceptance root's from the capture host's address — by the Executor's key, or by root's password before 23:42:00
UTC on 2026-11-28 — but the Boss's own login by password at 15:07:03 UTC on 2026-11-28, admitted by its second; **L3**
wtmp read and every session of this boot the capture host's, a console's or the Boss's login's own; **L4** root's one
authorized key the Executor's; **L5** no other account holds a key. **`G-LOGINS PASS: 5 of 5`, `exit=0`, goes on.
`exit=4` is BLOCKED, and the run goes to §3.6's copy and §9 at once — nothing of K2's changed** — and **the report's §6
tells the Boss, first in its verdict, which acceptance or session failed, by its instant and place, to delete the keys
`k1-stockholm` and `km1-stockholm` in his Kalshi account at once** — the account holds his money and either key can
trade it (map §7 item 212). Any other end of `logins` is BLOCKED and says nothing of the logins.

**G-SSH from outside**, into `logs/08-methods.log`: `cd /root/tz63a-work && { date -u +%FT%T.%NZ; I0 methods after;
echo "exit=$?"; } >> /root/tz63a-work/logs/08-methods.log 2>&1` (`mode_methods`): `publickey` alone is PASS, `exit=0`;
anything else `exit=4`, BLOCKED — the host takes passwords again.

---

## 1. Why this TZ exists, and what it decides

Line numbers in this section are K2's new code's, `engine/k2-bot.py` at Appendix B's SHA-256, unless named otherwise.

### 1.1 What stopped TZ-63 — measured

At G-FUND, `fund` found the Boss's deposit applied — `5000` cents, fee `0` — and subaccount `0` at `78.146200` USD on
shard `0` against K2's money — `B0` `51.000000`, out `72.407200`, back `49.480000` — an excess of `50.073400`; it moved
`5000` cents to subaccount `1` by one transfer, answered `200` and listed once, and subaccount `1` then read
`50.000000` (F0 to F3 and F5 PASS). **F4 read FAIL: within 30 reads after the transfer K2's money never reconciled on
subaccount `0`, the excess `50.073400` after it as before it** (TZ-63's report §1 and §2.1). Both TZ-63's `sub0_shard0`
and K2's `read_balance` — `main`'s lines 1119 to 1127, named subaccount `0` by TZ-63's edit 6 — read `GET
/portfolio/balance` and took its `balance_breakdown`'s shard `0`. **So the breakdown counts subaccount `1`'s cash too,
read naming subaccount `0`** — measured: one transfer, and every read naming subaccount `0` after it. Kalshi's page calls
the breakdown "User balance breakdown per exchange instance" and says nothing of subaccounts, and calls the top-level
`balance` and `balance_dollars` the balance "for the requested account and exchange index" [docs.kalshi.com, Get
Balance, read by the Architect on 2026-11-30; the top-level fields not measured]; **its listing of subaccount balances,
`GET /portfolio/subaccounts/balances`, returns "balances for all subaccounts, including the primary account", one row a
subaccount and exchange index that exist** [its page Get All Subaccount Balances, read 2026-11-30] — **measured by
TZ-63's F3: subaccount `1`'s row on shard `0`, `exchange_index` `0`, `balance` `"50.000000"`.**

**The Architect's defect.** TZ-63's self-test stand-in served the breakdown as the named subaccount's alone — one
reading of a page that does not say — so the self-test passed a code that the venue would stop in three minutes. G-FUND
caught it before that code ran: B-ACCOUNT never reached its install, and its `restore` started `main`'s code, which
stopped itself `UNRECONCILED` at 10:44:32 UTC on the same breakdown (TZ-63's report §2.4). **The class is closed by a
rule (map §7 item 225): a stand-in serves what was measured; where the venue's pages leave a reading open and nothing has
measured it, the code does not rest on it, and the run reads the venue's answer and prints it.** A second defect of the
Architect's in TZ-63: its instrument's self-test count stood at `48` in §3.2 and §4 and at `51` in §7 (TZ-63's report §6
item 2) — **every literal a TZ changes is now searched across the whole file before it is sent** (§10, C5).

### 1.2 The fix — K2's cash from its own row of Kalshi's listing

**Appendix B's 24 edits to `main`'s `engine/k2-bot.py`:** TZ-63's 23 — every read of the account and the cancel of
every order naming subaccount `0`, and the mode `reprove` (TZ-63 §1.5; map §7 item 224) — **seven of them rewritten**: the file's words
(edits 1 and 3), `read_balance` (edit 6), G-READY's balance (edit 12), `reprove_flow` (edit 15), the stand-in's balance
(edit 17) and the self-test (edit 21); **and one more**, `sub_cash` (edit 24), the one parse of the listing. **`read_balance`
(line 1140) returns subaccount `0`'s cash on shard `0` from its one row of `GET /portfolio/subaccounts/balances`** —
`None` where the listing does not read or holds no such row, or more than one (`sub_cash`, line 343); the reconciliation
and its tolerance unchanged — `recon_reading` (line 857), `0.01` USD and a centicent a record, three reads a minute
apart (`ledger_cycle`, line 1236). **Nothing of K2's rule, money or reading changes:** the market, its window, its
favourite, the series, one position a key, `order_body` — K2's orders go where TZ-59b's prove sent them, unnamed, the
primary — the ceiling, the size, the units, K0's test and its checks, Telegram and every stop are TZ-59 §1's, word for
word (map §7 item 222).

**G-REPROVE** (`reprove_flow`, `mode_reprove`) is TZ-63's — Q1 to Q6; **G-READS**, the fills, settlements, positions and
resting orders each read naming subaccount `0` and naming none, equal while no other subaccount has traded; **G-LEDGER**,
the venue's records ingested by K2's own reads, every order of K2's confirmed and K2's money reconciled, at most `READS`
reads; **G-STOP**, the drill, the Boss's «Стоп» within 30 minutes, every resting order of subaccount `0` cancelled, `204`,
and read gone, the stop record written — **but for its balance:** G-READS's balance part gates on subaccount `0`'s row
listed once, and **prints beside it, deciding nothing, the other subaccounts' rows on shard `0`, the breakdown of a
read naming none, and the top-level `balance_dollars` of a read naming subaccount `0` and shard `0`** — the venue's
answer to what its pages leave open (§1.1's rule); and G-LEDGER reconciles with subaccount `0`'s row.

**The stand-in serves what TZ-63 measured** — the breakdown every subaccount's cash on the shard, read naming one or not
— and the listing, one row a subaccount on shard `0`; its top-level balance the named subaccount's, as Kalshi's page
says. **`SELFTEST PASS: 102 checks`** — TZ-63's 100, every one kept, and two more: the stand-in's breakdown counts
subaccount `1`'s cash, as measured; and the unit's balance is subaccount `0`'s own, subaccount `1`'s `50` USD not
counted. **The defect put back fails it** (map §7 items 189 and 219): the Architect ran Appendix B with edit 6's new
text replaced by `main`'s `read_balance` — the breakdown read — and the self-test failed at "the unit's balance its
subaccount's own", under Python 3.12.3 on 2026-11-30. On the new code: `SELFTEST PASS: 102 checks`, peak `45,903,872`
bytes, `211` s of wall clock.

### 1.3 Why K2 reconciles now

At TZ-63's read 13 — K2 stopped, its records read in the same seconds — the breakdown less the deposit Kalshi credited,
subaccount `0`'s own cash, was `78.146200 − 50.000000 = 28.146200` USD against K2's money `51.000000 − 72.407200 +
49.480000 = 28.072800`: a difference of `0.073400`, inside K2's tolerance — `0.01` and a centicent for each of K2's
fills and settlements, at least `0.0923` with its 823 fills alone (TZ-63's report, `keys 823`). The transfer left the
breakdown where it stood, since transfers net to zero across the account; subaccount `1`'s row took the `50.000000`
(F3), and subaccount `0`'s row is the cash K2 reconciles with [derived, not read by TZ-63]. **G-LEDGER judges K2's own
reconciliation at the run's own instant, whatever the difference then** — every settlement since K2's stop is read
again from the venue (`load_venue`, line 1588).

### 1.4 K2 now, and its pause

K2 stands as TZ-63 left it (TZ-63's report §2.4 and §3): `main`'s code; `k2-bot.service` enabled and `failed`,
`ExecMainStatus` `3`; its stop record `UNRECONCILED` since 10:44:32 UTC on 2026-11-30; its positions held at Kalshi and
settling there. It buys nothing while stopped. **B-K2FIX's G-K2 reads exactly this** — `main`'s bytes and the two frozen
files' and the unit file's copy at their SHA-256, the unit file byte for byte, K2's state and `prove-1.json` present, a
stop record of `UNRECONCILED` and the unit not active — **and anything else is BLOCKED with nothing changed.** K2 stays
down until G-UNIT, two minutes after the Boss's press. **A FAIL after the new code was installed
puts `main`'s code back and leaves K2 stopped and disabled** (`putback`): `main`'s code cannot reconcile subaccount `0`
while subaccount `1` holds cash, and would stop itself again three minutes after any start (§1.1). The report names the
fault; the next TZ fixes it.

### 1.5 K2's records, published — map §9 O7's fourth step, its first snapshot

K2's own records — its orders with the price, the instant, the market's end, its series and category, its fills and
settlements as it ingested them, its reading's state, its prove and stop records, its journal and its service log — are
on the Kalshi host alone; CANON hard rule 16 puts a reading's inputs in public bytes, and K2's official reading (map §9
O2) and the Architect's audit of K2's money read them. **The instrument's mode `records`** (`records_flow`) copies every
file of K2's tree whose name `RECORD_NAMES` admits into `/root/tz63a-work/records/`, every UUID cut to its first eight
characters (`masked`), each copy named flat (`asset_name`); **it keeps the copies only where it counts in them none of
the bot's token, its chat's id as a whole number, K2's Key ID or KM1's, and none of a bot token's, a private key's, an
IPv4 address's or a whole UUID's form** (`secret_counts`) — the four values read from `/etc/kalshi-bot/` to be counted
and never printed, no private key opened — and where `orders.jsonl` and `state.json` are among them; otherwise it
removes them. On PASS it writes the copies' manifest by SHA-256 and the Release's notes, names and numbers alone. The
copies cross to the capture host by `tar`, each file's SHA-256 compared, and leave as the Release `tz-63a-k2-records`,
its tag lightweight at the branch's commit, each asset downloaded anonymously and compared byte for byte (G-UPLOAD,
G-DOWNLOAD). **They are a snapshot, read while K2 runs — or stays down where B-K2FIX failed; the daily record is O7's
later step, a timer of its own.** The self-test reads `records` on a temporary tree: the files by name, a UUID cut, the
manifest, the chat's id counted as a whole number alone, the token, the chat's id, an unread value and no orders each
FAIL and remove the copies; the defect put back — the copies written uncut — fails it, at "records: PASS, each UUID
cut", under Python 3.12.3 on 2026-11-30.

### 1.6 What does not change

K2's rule, money, ceiling, size, reading and stops, its unit file, Telegram and its bot's token and chat (§1.2); K2's key
`k1-stockholm` and its files; **KM1's key `km1-stockholm`, its files, and subaccount `1` with the Boss's `50` USD** —
TZ-64's; the account's Advanced tier; the Kalshi host's access, journal, swap and sshd. **No unit of KM1's runs before
TZ-64**, written on this TZ's report (map §9 O9).

### 1.7 What a PASS establishes, and what it does not

**It establishes** that the host took no foreign login since its boot; that K2 runs a code reading its subaccount's own
cash, proved over its own state by its own code, its money reconciled on subaccount `0` while subaccount `1` holds cash,
and trades as before; and that K2's records to this run are public with no secret in them. **It does not establish that
K2 earns** — K2's own reading at every 100th unit and its official reading do (map §9 O2) — **nor anything of KM1's.**

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz63a-k2-balance.py`, new, byte for byte Appendix A's, and `engine/k2-bot.py`, `main`'s with Appendix B's
   24 edits — on branch `tz-63a-k2-balance`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-63a-k2-balance-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates or changes:** the branch and its pull request; **pull request #60 closed unmerged, with a
comment naming this TZ**, its branch kept; **the Release `tz-63a-k2-records`**, its lightweight tag at the branch's
commit, and its assets — K2's records as G-RECORDS copied them and their manifest. **At Kalshi, nothing but K2's own
requests** (the header's authorization).

**The capture host.** *Written:* `/root/tz63a-work/**` — the logs, `aux/`, the stage, the branch worktree, the
instrument's self-test tree, `kh/`, `records/` and `dl/` — removed by §9; copies into `/root/btc-forensics/` by
`reclaim`'s exclusive create alone (§3.3, §9); **`/root/tz63-work`, read by `reclaim` and removed, where TZ-63's run
left it**; earlier session directories under `/tmp/` by B-RECLAIM-SCRATCH (§3.3); K2's self-test's temporary tree,
made and removed by itself (§3.2). *Read:* the primary checkout and `origin`'s refs; §0.3's reads; the directory that
holds the session's own; root's SSH files of the access, by `ssh`, `ssh -G` and `ssh-keygen`. **No unit of the capture
host is started, stopped, signalled, enabled, disabled or edited, no store of it is opened, and no line of either
host's access is changed.**

**The Kalshi host.** *Written, and removed by §9:* `/root/tz63a-work/**` — the logs, `engine/`, `b-k2fix.sh`,
`records/` and the instrument's self-test tree. *Replaced, and kept — K2's:* **`/root/k2-bot-svc/k2-bot.py`**, `0600`,
by B-K2FIX's `install`, or by its `putback` back to `main`'s; the other three files of `/root/k2-bot-svc/` and
`/etc/systemd/system/k2-bot.service` read, never written. *Written by K2's own modes alone, and kept:*
**`/var/lib/k2-bot/`** — `prove-N.json` by `reprove`, `state.json`, the journal, `stops/`, and `stop.json` while a stop
stands — as TZ-59b's unit writes them. **Read by `records` alone, never written:** `/var/lib/k2-bot/`'s files whose
names `RECORD_NAMES` admits, and `/etc/kalshi-bot/telegram-token`, `chat-id`, `key-id` and `km1/key-id` — four values
counted, never printed; no private key. **The shell reads of K2's tree, and no others:** §0.6's — whether `stop.json`
exists, the unit's state, the SHA-256 of `/root/k2-bot-svc/k2-bot.py` and `du -sb` of `/var/lib/k2-bot`; B-K2FIX's —
the SHA-256 of `/root/k2-bot-svc/`'s four files, `cmp` of its unit file, whether `state.json`, `prove-1.json` and
`stop.json` exist, the `reason` of `stop.json`, the `scans` of `state.json` and the last lines of `service.log`; and
§3.6's listing of `/etc/kalshi-bot` and `/etc/kalshi-bot/km1` — names, modes and sizes. *Units:* `k2-bot.service`
disabled and stopped, started, enabled by B-K2FIX, and the transient `tz63a-k2fix.service` that runs it (§3.4), gone
when it ends; no other unit started, stopped, enabled, disabled or edited. *Read:* `/proc`, `/etc/os-release`, the SSH
host keys' public halves, `/etc/passwd` and each account's `authorized_keys` by fingerprint, the journal by `journalctl
-b`, wtmp by `last`; K2's private key by K2's signing modes alone — never printed, hashed or copied. *Written and removed
by itself:* each self-test's temporary tree. **On either host the null device, `/dev/null`, is opened by `subprocess`
for a child's discarded stream** — a sink.

**Prohibited, each absolutely:**

1. No committed file is modified but `engine/k2-bot.py` on the branch; every other `frozen` row of map §0 is
   byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written** on either host — the stores of
   map §3's table, `/var/lib/adv3-bot`, `/etc/adv3-bot`, `/var/lib/liq-guard`, `/etc/liq-guard`, `/var/lib/l1-bot` and
   `/etc/l1-bot`; **K2's tree and `/etc/kalshi-bot` only as the Kalshi host's list above says** — the instrument's hook
   refuses every other open and listing there; **only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.6's repeat of
   them read those roots** — and **the live host in Sofia is not reached.**
3. **Kalshi requests:** from the Kalshi host alone, over IPv4 alone, `https://external-api.kalshi.com/trade-api/v2`,
   by K2's code alone, every request with `User-Agent` `btc-5m-twap-k2`, `Accept: application/json`, `Accept-Encoding:
   gzip`, `Content-Type: application/json` where it has a body, and `KALSHI-ACCESS-KEY`, `KALSHI-ACCESS-TIMESTAMP` and
   `KALSHI-ACCESS-SIGNATURE` — TZ-58's `Kalshi.call` — and only the requests the header's authorization names.
4. **Telegram:** from the Kalshi host, `https://api.telegram.org`, by K2's bot's token in the request's path alone —
   `getMe`, `getUpdates` and `sendMessage` to the pinned chat, by K2's modes alone. **GitHub:** from the capture host
   alone — `git`, `gh` for the branch, the pull requests and the Release, and `curl` without a credential for the
   Release's assets. **No other request of either host's to any other host, and no Polymarket key, wallet or other
   venue touched.** These bind every request of the session, the Executor's own included.
5. **No process** on the Kalshi host but K2's modes, the instrument's `records` and `selftest`, `journalctl` and `last`
   in `logins`, `systemctl` in K2's `unit`, K2's self-test's stand-ins of the three — scripts in its own temporary tree,
   run by `/bin/sh` — B-K2FIX's own commands and the shell's commands §0.6, §3 and §9 run there; on the capture host the
   instrument's `git`, `ssh` and `stat`, K2's self-test's stand-ins, and the shell's commands §0, §3 and §9 name.
6. **Prints**, binding the Executor's own reads — no file of either work tree printed but by a command this TZ names (map
   §7 item 118): **no address of either host**; `ssh` and `scp` run with `LogLevel=QUIET`. **No private key, no bot
   token, no chat id**, by any command; **every Key ID and order id by its first eight characters**; every refusal of
   Kalshi's in its own words, each UUID and long hexadecimal string masked. **No line of K2's `orders.jsonl` or journal
   is printed** but by K2's `status` and `unit` modes, which print counts, and by `records`, which prints names, counts
   and hashes: **the lines leave the host as the Release's assets alone**, every UUID in them cut.
7. Nothing is pushed to `main` except the report of item 2; no dataset, archive or binary enters git history.
8. **No key, subaccount, transfer, deposit or withdrawal; no order but K2's; no step funds a shard, moves money between
   shards or accepts any terms.**

---

## 3. The work, in this order

Every command's output goes to its log, one file per step under the names below, and is quoted in the report; a step run
again appends to its own log under a `date -u` line. **After a BLOCK, §3.6's copy runs where the Kalshi host is
reachable and holds its work tree, then §9 — before §3.1 with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`.** **B-K2FIX's FAIL after the install puts `main`'s code back itself** (§1.4).

| step | the capture host's logs | the Kalshi host's logs |
|---|---|---|
| §0.0 to §0.5 | `00-ready.log`, `01-stage.log`, `02-fingerprint.log`, `03-host-gate.log`, `05-number.log`, `05-refs.log` | — |
| §0.6 | `06-access.log`, `07-copy.log`, `08-methods.log` | `40-host.log`, `41-logins.log` |
| §3.1 | `10-number.log`, `10-refs.log`, `11-worktree.log`, `12-fingerprint.log`, `13-push.log`, `14-pr.log`, `15-pr60.log` | — |
| §3.2 | `20-selftest.log`, `21-unit-selftest.log` | `50-selftest.log`, `51-unit-selftest.log` |
| §3.3 | `30-scratch.log`, `32-reclaim-scratch.log`, `33-reclaim-earlier.log` | — |
| §3.4 | `36-k2fix-start.log` | `60-k2fix.log` |
| §3.5 | `37-records-copy.log`, `38-upload.log`, `39-download.log` | `61-records.log` |
| §3.6 | `80-kh-copy.log`, `90-closing.log`, `99-selfcheck.log` | `70-status.log`, `71-unit.log`, `72-host-after.log` |
| §9 | `95-kh-reclaim.log`; B-RECLAIM-OWN's `S/reclaim.log` | — |

**Where the session's permission classifier refuses a command of a block named B-… or of a step on the Kalshi host**,
the Executor tries it once and hands the Boss its paste, unchanged, once, in plain words (CANON hard rule 14; map §6,
sandbox limit — destructive actions; §7 items 124, 138 and 144): every paste is one command line, every step after the
first gated on the one before it, its output appended to its log under a `date -u` line, so that the Executor verifies
it from that log and runs none of it again. **A block handed to the Boss holds back only the steps that read what it
changes** (map §7 item 140). **A command beyond this text that reads and changes nothing** — a re-read of a log, a
`git ls-remote` — **goes into the log of its step and is named in the report's §6**; anything else is not run.

### 3.1 The branch and its files, and pull request #60

```
cd /root/tz63a-work && I0 number >> /root/tz63a-work/logs/10-number.log 2>&1; I0 refs >> /root/tz63a-work/logs/10-refs.log 2>&1
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-63a-k2-balance /root/tz63a-work/wt origin/main
install -m 0644 /root/tz63a-work/stage/research/tz63a-k2-balance.py /root/tz63a-work/wt/research/tz63a-k2-balance.py
install -m 0644 /root/tz63a-work/stage/engine/k2-bot.py /root/tz63a-work/wt/engine/k2-bot.py
sha256sum /root/tz63a-work/wt/research/tz63a-k2-balance.py /root/tz63a-work/wt/engine/k2-bot.py
git -C /root/tz63a-work/wt add -N research/tz63a-k2-balance.py
git -C /root/tz63a-work/wt diff --stat origin/main
```

into `logs/11-worktree.log` — the two SHA-256 §0.1's, and `diff --stat` naming those two files alone — or BLOCKED; then
`cd /root/tz63a-work && I fingerprint` into `logs/12-fingerprint.log`, `FINGERPRINT PASS` — it reads the primary
checkout, where `main`'s `engine/k2-bot.py` stands; then the commit — `git -C /root/tz63a-work/wt add
research/tz63a-k2-balance.py engine/k2-bot.py && git -C /root/tz63a-work/wt commit -m "TZ-63a: K2 on its own
subaccount's cash - engine/k2-bot.py; K2's records - research/tz63a-k2-balance.py"`, a trailer the session's
attribution rule adds allowed (TZ-63's report §6 item 5) — and `git -C /root/tz63a-work/wt push -u origin
tz-63a-k2-balance` into `logs/13-push.log`; a push the URL's credential refuses goes again with `-c
credential.helper='!gh auth git-credential'` (map §6, git remote); then `git -C /root/btc-5m-twap ls-remote origin
refs/heads/tz-63a-k2-balance` into the same log, the pushed commit. `gh pr create --base main --head tz-63a-k2-balance
--title "TZ-63a: K2 on its own subaccount's cash" --body "TZ-63a - K2's balance from its own row of Kalshi's listing of
subaccount balances; replaces pull request #60. Not to be merged before the Architect's verdict."` into
`logs/14-pr.log`. **Then pull request #60**, into `logs/15-pr60.log`: `gh pr close 60 --repo
seahomebatumi-ai/btc-5m-twap --comment "Closed unmerged by TZ-63a (CryptoTZ/TZ-63a-k2-balance.md): its engine/k2-bot.py
read K2's cash from the balance_breakdown of GET /portfolio/balance, which counts every subaccount's cash on a shard
(TZ-63's report, G-FUND F4). TZ-63a's pull request replaces it; its branch is kept."` and `gh pr view 60 --repo
seahomebatumi-ai/btc-5m-twap --json state --jq .state`, `CLOSED`. **Nothing of B-K2FIX runs before the push is read on
`origin`** — the code the host runs is the branch's.

### 3.2 The self-tests, on both hosts

`cd /root/tz63a-work && I selftest` into `logs/20-selftest.log`: **`SELFTEST PASS: 31 checks, 31 passed`**. K2's new
code's own on the capture host, from the stage — `cd /root/tz63a-work/stage/engine && nice -n 19
/root/tz04a-env/venv/bin/python -B k2-bot.py selftest >> /root/tz63a-work/logs/21-unit-selftest.log 2>&1` —
**`SELFTEST PASS: 102 checks`**. On the Kalshi host, `LI selftest 50-selftest`, **31 checks**, and `L selftest
51-unit-selftest`, **102 checks**; each test's temporary tree removed by itself; every flow under its own mode's policy
(map §7 item 219). A FAIL — or a traceback — is BLOCKED.

### 3.3 The directories beside this session, and TZ-63's tree

`cd /root/tz63a-work && I scratch "$(dirname "$S")"` into `logs/30-scratch.log` — its argument the session's own
directory, so that it lists the directory holding it (map §7 item 150); then B-RECLAIM-SCRATCH: for every directory it
names `earlier`, `I reclaim <dir>` into `logs/32-reclaim-scratch.log` and, on its `RECLAIM PASS`, `rm -rf <dir>` and
`test -e <dir>; echo "exit=$?"`, `exit=1`. **Then, where §0.3 printed `/root/tz63-work exit=0`:** `I reclaim
/root/tz63-work` into `logs/33-reclaim-earlier.log` and, on its `RECLAIM PASS`, `rm -rf /root/tz63-work` and `test -e
/root/tz63-work; echo "exit=$?"`, `exit=1`; where it printed `exit=1`, the log says so in one line and nothing runs.

### 3.4 B-K2FIX — G-K2, K2's new code, G-REPROVE, G-HOLD, G-UNIT and G-LIVE

**B-K2FIX**, Appendix C, run on the Kalshi host by one line, the Executor's, into `logs/36-k2fix-start.log`:

```
R 'systemd-run --unit=tz63a-k2fix --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz63a-work/b-k2fix.sh; echo "exit=$?"'
```

so that no dropped connection ends it. **Its steps, each gated on the one before it:** KH; **G-K2** — K2 as TZ-63 left
it (§1.4), its passes of the scan read; **its unit disabled**, `systemctl disable --now`; **K2's new code installed**
byte for byte, the other three files and the unit file read unchanged; **the reconciliation's stop record cleared** —
moved into K2's stop history by K2's `clear-stop`; **G-REPROVE** — the bot asks the Boss in Telegram to press «Стоп»
within 30 minutes; **G-HOLD** — started with the drill's record standing, read 45 s on: `ExecMainStatus` `3`,
`NRestarts` `0`, not active, the unit's own line `SERVE the stop record stands` and `lookups 0, requests 0`; the stop
cleared; **G-UNIT** — `enable --now`, read 60 s on: active, `NRestarts` `0`, enabled, its line `SERVE start: `;
**G-LIVE** — 900 s after K2's start: active, the same `MainPID`, `NRestarts` `0`, no stop record, and at least two
passes of the scan more than G-K2 read. Its last line `B-K2FIX END exit=0`, or `FAIL at …` and `END exit=1` — with
`putback`'s reads where the new code had been installed.

**The Executor reads** `R 'tail -n 40 /root/tz63a-work/logs/60-k2fix.log'` every 60 s, in calls of at most 570 s each,
for at most 2 hours from its start — 30 minutes of the drill's, 15 of G-LIVE's, and the steps' own — until its last
line is `B-K2FIX END exit=…`; at the bound, BLOCKED, K2's state read by `L "unit bound" 71-unit` and `R 'systemctl
is-active tz63a-k2fix; echo "exit=$?"' >> /root/tz63a-work/logs/36-k2fix-start.log 2>&1` — **where it reads `active`,
B-K2FIX still runs, and nothing of the Kalshi host's is removed by this run** (§3.6, §9): its own bounds end it, and its
`putback` needs the work tree. **Where the classifier refuses the line**, the Boss runs it, unchanged, on the capture
host. **It relays to the Boss, once, in Russian, the moment the log shows the line `ASK the Boss in Telegram`:**
«Бот K2 просит нажать «Стоп» — нажмите в течение 30 минут. Это проверка кнопки после обновления кода; затем бот
запустится сам.»

### 3.5 G-RECORDS, G-UPLOAD and G-DOWNLOAD — K2's records, published

**Where §0.6 read K2's tree at most `20,000,000` bytes, and once `tz63a-k2fix` no longer reads active** — B-K2FIX
ended, whatever its exit: `LI records 61-records` (`mode_records`): **`G-RECORDS PASS: N files, every count 0`**, or
`G-RECORDS FAIL`, `exit=4`, the copies removed — nothing published, and the report names each count that was not `0`,
never the line that held it. **On PASS**, into `logs/37-records-copy.log`:

```
R 'cd /root/tz63a-work && tar -cf - records' | tar -C /root/tz63a-work -xf -; echo "tar exit=$?"
R 'cd /root/tz63a-work && find records -type f -exec sha256sum {} + | sort -k2' > /root/tz63a-work/aux/records-remote.sha; echo "exit=$?"
cd /root/tz63a-work && find records -type f -exec sha256sum {} + | sort -k2 > aux/records-local.sha && cmp aux/records-remote.sha aux/records-local.sha && echo "records equal: $(wc -l < aux/records-local.sha) files"
```

`tar exit=0`, `exit=0` and `records equal`, or G-RECORDS reads FAIL and nothing is published. **B-UPLOAD — the Release,**
one paste, the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz63a-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-63a-k2-balance | cut -f1)" = "$C" && gh release create tz-63a-k2-records --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-63a K2's records" --notes-file records/notes.md --latest=false >> logs/38-upload.log 2>&1 && gh release upload tz-63a-k2-records --repo seahomebatumi-ai/btc-5m-twap records/k2-* >> logs/38-upload.log 2>&1; echo "exit=$?" >> logs/38-upload.log; date -u >> logs/38-upload.log
```

`exit=0` and its date. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files,
one paste, and nothing else; the Release is never deleted. **G-UPLOAD and G-DOWNLOAD**, the block waiting 120 s itself
after B-UPLOAD — an anonymous reply may be cached for 60 s (map §6, GitHub Releases) — into `logs/39-download.log`:

```
sleep 120 && cd /root/tz63a-work && mkdir dl && for f in records/k2-*; do n=${f#records/}; if curl -sSfL --retry 3 -o "dl/$n" "https://github.com/seahomebatumi-ai/btc-5m-twap/releases/download/tz-63a-k2-records/$n" && cmp -s "$f" "dl/$n"; then echo "G-DOWNLOAD $n equal"; else echo "G-DOWNLOAD $n FAIL"; fi; done >> logs/39-download.log 2>&1; gh release view tz-63a-k2-records --repo seahomebatumi-ai/btc-5m-twap --json assets,tagName,isDraft --jq '"assets " + (.assets | length | tostring) + "; tag " + .tagName + "; draft " + (.isDraft | tostring)' >> logs/39-download.log 2>&1; echo "exit=$?" >> logs/39-download.log
```

**G-UPLOAD PASS:** B-UPLOAD's `exit=0`, and the Release read with as many assets as `records/` holds files named `k2-*`,
its tag `tz-63a-k2-records`, `draft false`. **G-DOWNLOAD PASS:** every one of those files `equal`. **G-RECORDS,
G-UPLOAD and G-DOWNLOAD judge the records alone: their FAIL changes nothing of K2's** (§4.1).

### 3.6 The closing reads, and the Kalshi host's logs copied

`L status 70-status`; `L "unit closing" 71-unit`; `L host 72-host-after`; then into `logs/80-kh-copy.log`: `R 'cd
/root/tz63a-work && tar -cf - logs' | tar -C /root/tz63a-work -xf - --one-top-level=kh` and `R 'cd /root/tz63a-work &&
find logs -type f -exec sha256sum {} + | sort -k2' > /root/tz63a-work/aux/kh-remote.sha` beside `cd /root/tz63a-work/kh
&& find logs -type f -exec sha256sum {} + | sort -k2 > /root/tz63a-work/aux/kh-local.sha`, and `cmp` of the two — equal,
or BLOCKED. Into `logs/90-closing.log`: §0.3's reads again; `R 'ls -la /etc/kalshi-bot /etc/kalshi-bot/km1; test -e
/etc/kalshi-bot/admin; echo "admin key exit=$?"'` — names, modes and sizes alone; and contract §4.2's separation
self-check. **G-PRINT**, into `logs/99-selfcheck.log`, over every log of both work trees and every copy of the records:

```
cd /root/tz63a-work && for f in logs/*.log kh/logs/*.log records/k2-*; do [ -f "$f" ] || continue; a=$(grep -E -o '([0-9]{1,3}\.){3}[0-9]{1,3}' "$f" | grep -v -E -x '0\.0\.0\.0|127\.0\.0\.1' | wc -l); b=$(grep -E -c '[0-9]{8,10}:[A-Za-z0-9_-]{35}' "$f"); c=$(grep -c -e '-----BEGIN [A-Z ]*PRIVATE KEY' "$f"); case "$f" in logs/03-host-gate.log|logs/30-scratch.log|logs/32-reclaim-scratch.log|logs/90-closing.log) d=-;; *) d=$(grep -E -c '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' "$f");; esac; echo "$f ipv4 $a token $b private-key $c uuid $d"; done >> logs/99-selfcheck.log 2>&1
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
| access, the copy | §0.6: the Executor's key, the pinned host key, the work tree and the admin key absent, KM1's Key ID present, the room on `/`; the six files at §0.1's SHA-256 | the shell |
| **KH** | `KH1` to `KH5`, `5 of 5` | K2's `mode_host` |
| **G-LOGINS** | `L1` to `L5`, `5 of 5` | K2's `mode_logins` |
| **G-SSH** | `publickey` alone, from outside | the instrument's `mode_methods` |
| the branch, pull request #60 | §3.1: two files, the push, the pull request; #60 `CLOSED` | the shell |
| SELFTEST | `31 of 31` and `102` on each host | §3.2 |
| **G-K2** | `main`'s bytes, the unit file, K2's state and prove, held by `UNRECONCILED` alone, not active | B-K2FIX step 1 |
| **G-REPROVE** | `Q1` to `Q6`, **G-READS**, **G-LEDGER**, **G-STOP**, `G-REPROVE PASS` | `reprove_flow` |
| **G-HOLD** | exit `3`, `NRestarts` `0`, not active, no request | B-K2FIX step 4 |
| **G-UNIT** | active, `NRestarts` `0`, enabled, its start line | B-K2FIX step 5 |
| **G-LIVE** | at 900 s: active, the same `MainPID`, `NRestarts` `0`, no stop record, two passes more | B-K2FIX step 6 |
| **G-RECORDS** | the records copied, every count `0`, `orders.jsonl` and `state.json` among them; the copy to the capture host equal | `records_flow`, §3.5 |
| **G-UPLOAD**, **G-DOWNLOAD** | the Release, its tag and its assets; each asset anonymously equal | §3.5 |
| G-PRINT | `0` of each form | §3.6 |

### 4.1 What the readings decide — G-K2FIX, and the records

**G-K2FIX PASS** where every gate from FINGERPRINT to G-LIVE reads PASS: K2 runs its new code on subaccount `0`'s cash
— **TZ-64, KM1's unit, is written on this report** (map §9 O9). **BLOCKED** at the first that does not, as §0, §3 and
B-K2FIX say: before G-K2, nothing of K2's changed; at G-K2, nothing changed; after the install, `main`'s code put back
and K2 left stopped and disabled (§1.4). **The records:** G-RECORDS, G-UPLOAD and G-DOWNLOAD PASS — the Release stands
and the Architect reads K2's records from it; **a FAIL of any of them, or G-RECORDS not run, changes nothing of K2's and
nothing of G-K2FIX** — the report names it, and the next TZ publishes them. **Where a step rests on a venue behaviour
not measured** (map §7 item 191) — subaccount `0`'s row in the listing, the reads naming subaccount `0`, the cancel
naming it — **its refusal reads FAIL at its own gate, and the run does exactly what this section says for that gate**;
the report quotes Kalshi's words.

### 4.2 The stops — CANON hard rule 14

**K2 stops itself** as TZ-59 §1.3 and §1.5 fixed — each a stop record, exit `3`, every resting order of its subaccount
cancelled — and the Boss's own stops stay: «Стоп» in K2's chat; `systemctl disable --now k2-bot.service` on the host;
and the key's deletion in his Kalshi account. **B-K2FIX's FAIL after the install puts `main`'s code back and leaves K2
disabled** (`putback`), verified by `systemctl show` and K2's `status`. **No unit of KM1's runs before TZ-64.**

---

## 5. The files

**Appendix A — `research/tz63a-k2-balance.py`**, the instrument: on the capture host TZ-63's checks under this TZ's names
— `fingerprint`, `number`, `refs`, `methods`, `scratch`, `reclaim`, which takes TZ-63's tree (`EARLIER`) — and on the
Kalshi host `records`; its `selftest`, **31 checks**: the readings of the number, the refs, the methods and the map, the
store's floor, the reclaimable trees, a masked UUID and an instant; the hook's refusals and allowances and the null
device in every mode; `copy_tree` by exclusive create, held the second time, and its floor; and `records` on a
temporary tree — the files by name, PASS with every UUID cut and the manifest, the chat's id as a whole number, the token,
the chat's id, an unread value and no orders each FAIL with the copies removed, the forms, and the hook allowing
`records` K2's record, the four values and its copies alone and refusing every other mode K2's tree. It loads no other
file and reaches no network. **Appendix B — the 24 edits to `engine/k2-bot.py`** (§1.2), each an old text and its new
one. **Appendix C — `b-k2fix.sh`**, B-K2FIX, on the stage alone.

---

## 6. Cost

**Compute:** K2's new code's `selftest` `211` s of wall clock in the Architect's run, most of it the syncs of about
two thousand appends; the instrument's `selftest` under 2 s; `fingerprint` under 2 s over the 81 rows' files; `number`,
`refs` and `scratch` under 5 s; `reclaim` under 5 s a tree; `methods` at most 60 s; `host` under 2 s; `logins` under
60 s at the journal's `512M` bound; `reprove` — four pairs of reads, the listing, two balance reads, at most `READS`
ledger reads `1.1` s apart and the drill's wait; `records` — K2's tree at most `20,000,000` bytes read and written
once, under 5 s; the copy, the upload — under `40,000,000` bytes at the host's `9,297,801` bytes a second — and the
downloads, each under 30 s. **No check reaches `3,600` s of compute.** **Waits, not compute:** the drill 30 minutes;
G-LIVE 15 minutes; B-K2FIX's read at most 2 hours; G-DOWNLOAD's 120 s. **Fail-fast bounds, each derived:** `READS`
`30` × `BALANCE_GAP_S` `1.1` s, G-LEDGER's reads; `DRILL_WAIT_S` `1,800`; G-HOLD `45` s and G-UNIT `60` s, TZ-59b's; G-LIVE
`900` s, three of `SCAN_S` `300`; B-K2FIX's read 2 hours = 30 min + 15 min + the steps' own and a margin; `curl`'s
three retries. **K2's pause:** from its stop at 10:44:32 UTC on 2026-11-30 to G-UNIT, the drill within it (§1.4).

---

## 7. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit; the report quotes each.

- **V1** `ready=1` and `exit=0` of §0.0; §0.1's seven `created` lines at their SHA-256.
- **V2** `FINGERPRINT PASS: revision 2026-11-30-c; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal,
  tracked 2, reported 1`, at §0.2 and §3.1.
- **V3** H1 to H5, the memory and disk gates: eight checks of §0.3; TZ-63's tree printed.
- **V4** `NUMBER PASS - 2 of 2`; `refs/heads/tz-63a-k2-balance absent`.
- **V5** §0.6: `exit=0`, the two fingerprints, `root`, `work tree exit=1`, `admin key exit=1`, `km1 key exit=0`, the
  room on `/`; the copy's six SHA-256 equal.
- **V6** `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`; `G-SSH publickey alone, from outside: PASS`.
- **V7** the branch's two files at §0.1's SHA-256, `diff --stat` naming them alone; the push and its commit on
  `origin`; the pull request; pull request #60 `CLOSED`.
- **V8** `SELFTEST PASS: 31 checks, 31 passed` on each host; `SELFTEST PASS: 102 checks` on each host.
- **V9** the earlier tree: `RECLAIM PASS` and `exit=1`, or §0.3's `exit=1` and nothing run.
- **V10** `G-K2 PASS` with K2's passes of the scan; the install's four `OK` lines.
- **V11** `G-REPROVE PASS`: Q1 to Q6, every `G-READS` line — the balance line with subaccount `0`'s row, the other
  subaccounts', the breakdown and the top-level `balance_dollars` — `G-LEDGER PASS` with its counts and the difference,
  `G-STOP` with the drill's seconds; the record `prove-2.json`.
- **V12** `G-HOLD PASS`; `CLEARED the stop record drill`; `G-UNIT PASS`; `G-LIVE PASS` with the passes of the scan;
  `B-K2FIX END exit=0`.
- **V13** `G-RECORDS PASS` with every `RECORD`, `LEFT` and `COUNT` line; `records equal`.
- **V14** B-UPLOAD's `exit=0`; `G-UPLOAD` — the Release's assets, tag and draft line; `G-DOWNLOAD` — every `equal` line.
- **V15** the Kalshi host's logs copied, `cmp` equal; G-PRINT `0` of each form; contract §4.2's separation self-check.
- **V16** §9: both work trees removed, `exit=1` each; `RECLAIM PASS`; the two worktrees map §3 registers.

---

## 8. The report

`CryptoReports/TZ-63a-k2-balance-report.md`, contract §8's sections in their order. **§2 Measurements** gives, beside
§7's lines: **the Kalshi host** — `40-host.log`, `41-logins.log` and `72-host-after.log` whole, and `08-methods.log`;
**K2** — `60-k2fix.log` whole: G-K2, the install, the clears, G-REPROVE's every line, G-HOLD, G-UNIT and G-LIVE, with the
relay's instant and the Boss's press; `70-status.log` and `71-unit.log`; **the records** — `61-records.log` whole,
`37-records-copy.log`, `38-upload.log` and `39-download.log`, and the Release's URL; **the capture host** — §0.3's and
§3.6's reads, the room and its margin, `33-reclaim-earlier.log`; and **every free-space and `MemAvailable` read**, with
its instant and its bound. **§4 Gate** states the reading — G-K2FIX PASS or BLOCKED — in its first line, **with
G-REPROVE's balance line — subaccount `0`'s row, the other subaccounts', the breakdown and the top-level
`balance_dollars` — and G-LEDGER's difference in the next, and the records' reading in the third.** **§6** names every
departure, every command beyond this text, every refusal by the classifier with the block, its words and who ran it,
and every block run by the Boss with its instant — and, where G-LOGINS read FAIL, first, the Boss's act: delete
`k1-stockholm` and `km1-stockholm` in his Kalshi account. **The report prints no address of either host, no private
key, token, chat id or bot name, and no Key ID or order id beyond its first eight characters** — G-PRINT asserts the logs
it quotes carry none.

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

**The Kalshi host, after §3.6's copy — and not at all where `tz63a-k2fix` read `active` at the bound (§3.4), which the
report names for the next TZ to reclaim:** `R 'rm -rf /root/tz63a-work; test -e /root/tz63a-work; echo "exit=$?"'`
into `logs/95-kh-reclaim.log`, `exit=1`. **Nothing of K2's or KM1's is removed:** `/root/k2-bot-svc`, the unit file,
`/var/lib/k2-bot` and `/etc/kalshi-bot` stay. **The capture host:** where G-DOWNLOAD read PASS, `rm -rf
/root/tz63a-work/records /root/tz63a-work/dl` first — the Release holds each copy by its SHA-256 and its manifest names
them (map §7 item 167); otherwise `rm -rf /root/tz63a-work/dl` alone, and the records go to the forensic store with the
logs. Then B-RECLAIM-OWN, once the report is drafted and before it is committed — `cd /root/tz63a-work && I reclaim
/root/tz63a-work` into `S/reclaim.log` — every file of the work tree but the worktree's and the self-test's copied into
`/root/btc-forensics/` by exclusive create, each by its SHA-256, `RECLAIM PASS`; then `git -C /root/btc-5m-twap worktree
remove /root/tz63a-work/wt`, `cd / && rm -rf /root/tz63a-work`, `test -e /root/tz63a-work; echo "exit=$?"`, `exit=1`,
and `git -C /root/btc-5m-twap worktree list` printing the primary checkout and `/root/btc-recorder-svc`, the two map §3
registers (map §7 item 221). The report quotes `S/reclaim.log` and names every file §3.3 and B-RECLAIM-OWN copied and
the forensic store's count before and after; the session's own scratchpad directory is reclaimed by the next TZ (map §7
item 150).

---
## 10. Pre-send checks

Performed by the Architect on this file as sent, after its last section was written, as a separate reading (CANON
PART VI).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names, 14, beside the 80 files of the map's §0 table:** written — `research/tz63a-k2-balance.py`, new, and `engine/k2-bot.py`, replaced by Appendix B's edits, on the branch (§2 item 1), and `CryptoReports/TZ-63a-k2-balance-report.md`, new, on `main` (§2 item 2); read by the run's code — `CryptoTZ/TZ-63a-k2-balance.md` (§0.1, `number`), `SYSTEM-MAP.md` and its table's files (`fingerprint`), `engine/k2-bot.py` as `main` holds it, `research/tz56-k0-favourite.py` and `research/tz58-kalshi-host.py` (§0.1's script); read by the Executor under contract §1 step 2 and opened by no code of the run — `CryptoTZ/TZ-63-km1-account.md` and its report `CryptoReports/TZ-63-km1-account-report.md`, and `BTC-EXECUTOR-INSTRUCTIONS.md`; cited and not opened — `research/tz33-reward-book-capture.py`, for its line 190, `CryptoTZ/TZ-58-kalshi-host.md`, for its §0.0 and §1.4, `CryptoTZ/TZ-59-k2-unit.md`, for its §1, and `CryptoTZ/TZ-59b-k2-unit.md`, for its prove; and the five names of the stage alone, never committed — `engine/tz63a-k2-balance.py`, `engine/k2-bot-main.py`, `engine/tz56-k0-favourite.py`, `engine/tz58-kalshi-host.py` and `b-k2fix.sh`; and, named by no sentence, `deploy/systemd/k2-bot.service`, read on the host alone, as `/root/k2-bot-svc/k2-bot.service`, by its SHA-256 in Appendix C. **Host paths**, each under §2's lists: the two work trees with `logs/`, `aux/`, the stage, `wt/`, `kh/`, `records/`, `dl/` and `selftest-tmp/`; `/root/tz63-work`, read and removed by §3.3 where it stands; `/root/btc-forensics`, `reclaim`'s exclusive copies; `/tmp/`'s session directories and K2's self-test's own tree; `/etc/kalshi-bot`'s `telegram-token`, `chat-id`, `key-id` and `km1/key-id`, read by `records`, `admin` by `test -e`, `km1/key-id` by `test -e` and `km1/` by `ls -la`, and its `ed25519.key` by K2's signing modes; `/root/k2-bot-svc/` and its four files; `/etc/systemd/system/k2-bot.service`; `/var/lib/k2-bot/` with `state.json`, `orders.jsonl`, `series.json`, `prove-N.json`, `stop.json`, `stops/`, `journal/` and `service.log`; the reads of `/proc`, `/etc/os-release`, `/etc/passwd`, the host keys' public halves, `/var/log/wtmp` and root's SSH files; the interpreters, `/bin/bash` and `/bin/sh`; `/dev/vda2`, §0.3's `df`; and `/dev/null`. **Intersections with §2, by path:** item 2's roots — `/var/lib/btc-recorder` by §0.3's `df`, `find -print -quit` and `grep -c`, `/var/lib/btc-rewardbook` and `/root/btc-forensics` by `du -sb` and `find` — the exemption in item 2 itself; **K2's tree and `/etc/kalshi-bot`**, read by §0.6, B-K2FIX, `records` and §3.6 — each named in §2's Kalshi host paragraph, "the shell reads of K2's tree, and no others" and "read by `records` alone", and the instrument's hook refuses every other open and listing there (`PROTECTED`, `policy`); item 5 against the processes the body starts — B-K2FIX's `install`, `cmp`, `sha256sum`, `systemctl` and interpreter one-liners, `records` and the self-tests' stand-ins — each named there; item 4 against GitHub — `gh` for the pull requests and the Release, `curl` without a credential for its assets — named there. **By content class:** the records carry the Boss's account's own orders, fills, settlements, prices, balances and K2's reading, and the logs its balances by subaccount; no prohibition of §2 and no reserved set of CANON PART II or map §5 names them — the reserves are Polymarket's reward book days and TZ-60's days; item 6 says how they leave, the Release's assets alone with every UUID cut, and item 7 keeps them out of git history |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** revision `2026-11-30-c`, the six anchors, 81 rows, 78, 2 and 1 — map §0, shipped with this file, its table unchanged since revision `2026-11-29-h`; `main`'s `engine/k2-bot.py`, 2,777 lines, 143,294 bytes, `128f337c…`, the two frozen files' lines, bytes and SHA-256, and the unit file's `d828b8f2…` — map §0's rows; the two SSH fingerprints — map §6, Kalshi host identity; `/dev/vda2` and `31612203008` — map §6, disk. **Computed by an implementation independent of the one under test:** Appendix A's, the new `engine/k2-bot.py`'s and Appendix C's SHA-256, lines and bytes — `sha256sum` and `wc` over the files, and **§0.1's own script run by the Architect, verbatim from this file's text, on a copy of `main` at `8c59dae` with this upload: seven `created` at those SHA-256**; `31` and `102` checks — the Architect's runs of Appendix A and of the new code under Python 3.12.3, properties of files fixed by those SHA-256; `FINGERPRINT PASS: revision 2026-11-30-c; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1`, `NUMBER PASS - 2 of 2` and `refs/heads/tz-63a-k2-balance absent` — the staged instrument run by the Architect against this map on that copy, 2026-11-30, `refs` over `origin`'s 301 lines; `records` run by the Architect under its own policy on a synthetic tree at `/var/lib/k2-bot` and `/etc/kalshi-bot`, `G-RECORDS PASS: 10 files, every count 0`, and G-PRINT's line run on its copies, `0` of each form. **Counts of this file's own sets** (C5). **The floors:** `7,845,535,636` = `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190) + `445,535,636` (map §6, disk floors and caps) + `100,000,000`, this session's writes — `22,700,000` + `626,566` + `5,000,000` + `40,000,000` + `5,000,000` = `73,326,566` under it; `115,104,000` = 2 × ⌈`48,000,000` × `1.199`⌉; `230,208,000` = 2 × ⌈`96,000,000` × `1.199`⌉, K2's `MEM_FLOOR`; `2,247,483,648` = `2,147,483,648` + `100,000,000`; `2,267,483,648` = `2,247,483,648` + `20,000,000`; `40,000,000` = 2 × `20,000,000`; the stage's `626,566` bytes, the sum of §0.1's seven files; the worktree's `22,173,708` bytes, `git ls-tree -r -l` at `8c59dae`. **No third kind:** every check on a quantity this run measures holds for every admissible value — G-LEDGER within K2's own tolerance, G-LIVE at least two passes more than its own read before, G-UPLOAD's assets as many as the run's own files, G-RECORDS's counts `0` whatever K2's records hold; §1.3's `0.073400` is TZ-63's, quoted, and no check uses it |
| **C3** | shape of every diff | `research/tz63a-k2-balance.py`: `git show origin/main:research/tz63a-k2-balance.py` answers that none exists at `8c59dae` — **replaced lines: none**. **`engine/k2-bot.py`, read at `8c59dae`: 41 lines replaced** — 18; 46; 189; 191 and 192; 1120 to 1127; 1130; 1142; 1154; 1409; 1526 to 1528; 1531; 1835 to 1840; 1842; 2178 to 2180; 2182 and 2183; 2187; 2191; 2193 and 2194; 2196; 2210; 2522; 2765 — and lines inserted after 30, 148, 328, 2047, 2141, 2176, 2517, 2651 and 2755: 2,777 lines become 3,012, by the Architect's line comparison of both files (`difflib`). No sentence of this file calls a change to `engine/k2-bot.py` additive or an insertion alone. The report is a new file |
| **C4** | cost of every check | At each population's upper bound, at the Architect's measured rates: `fingerprint` — 80 rows' files, `5,140,517` bytes, and the map's `301,066`, under 2 s; §0.1 — this file and seven hashes, under 1 s; `number`, `refs`, `scratch` under 5 s each; `reclaim` under 5 s a tree; `methods` at most 60 s; `host` under 2 s; `logins` under 60 s at the journal's `512M` bound; the instrument's `selftest` under 2 s; K2's new code's `211` s of wall clock, mostly syncs; `reprove` four pairs of reads, the listing and two balance reads, the ledger's reads at most `READS` `30`, `1.1` s apart, and the drill's `DRILL_WAIT_S` `1,800` s; `records` K2's tree at its bound, `20,000,000` bytes, read and written once, under 5 s; the copy to the capture host and the upload, at most `40,000,000` bytes at the host's `9,297,801` bytes a second, under 10 s; the downloads at its `13,000,000`, under 5 s. **Fail-fast bounds, each derived where it is written:** G-LEDGER `30` × `1.1` s; the drill `1,800` s; G-HOLD `45` s and G-UNIT `60` s, TZ-59b's; G-LIVE `900` s, three `SCAN_S`; B-K2FIX's read 2 hours = 30 min + 15 min + the steps' own and a margin; G-DOWNLOAD's own wait, 120 s after the upload, twice the 60 s cache. **No check reaches `3,600` s of compute**; the waits are the Boss's and the venue's |
| **C5** | every count | §7's: **seven** `created` — §0.1's two appendix files, the instrument's copy, the new code, `main`'s code and the two frozen files; **81**, **78**, **2**, **1** and **4 re-derived** — map §0's table and its anchors A2, A4, A5 and A6; **eight** — §0.3's H1, H2 (its `df` and its `grep -c`), H3, H4, H5, memory and disk; **2 of 2** — `CryptoTZ/`'s one `TZ-63a-` file and `CryptoReports/`'s none; §0.6's **three** — the work tree and the admin key `exit=1`, KM1's Key ID `exit=0` — beside the room on `/`, and **six** SHA-256 of the copy — `engine/`'s five files and `b-k2fix.sh`; **5 of 5** — KH1 to KH5 and L1 to L5; **31** — Appendix A's `ok` calls as run, eight of them one loop over a literal tuple of refusals, none over data; **102** — TZ-63's 100 and two of Appendix B's edit 21; **six** — Q1 to Q6; **eight** — G-RECORDS's counts, four values and four forms; **four** — G-PRINT's forms; **24** edits — **seven** rewritten, 1, 3, 6, 12, 15, 17 and 21, **one** new, 24, and **sixteen** TZ-63's byte for byte; **41** replaced lines (C3). **Every literal of this file that TZ-63's text carried and this one changed** — `48` and `51`, `100`, `23` — **was searched across the whole file**: `48` and `51` stand only in §1.1's account of TZ-63's defect, `100` as TZ-63's count beside `102`, `23` as TZ-63's edits beside `24` (§1.1's rule) |
| **C6** | every population | G-LOGINS — every `Accepted` line of `sshd` in the journal of the current boot, every entry of `wtmp`, every account whose shell lets it log in; G-K2 — `/root/k2-bot-svc/`'s four files, the unit file, `state.json`, `prove-1.json` and `stop.json`; G-REPROVE — K2's fills and settlements since its `start_ts` less 60 s, its positions and its resting orders, each read naming subaccount `0` and naming none, every page; the listing's rows; the two balance reads; G-LEDGER — K2's fills and settlements since its `start_ts` less 60 s, naming subaccount `0`; G-LIVE — `state.json`'s passes, against their count read by G-K2; G-RECORDS — the files of `/var/lib/k2-bot` whose names `RECORD_NAMES` admits, the four values, and every copy; G-UPLOAD — the Release's assets; G-DOWNLOAD — every `records/k2-*` file; G-PRINT — every log of both work trees and every copy of the records, the UUID form over every log but the four that print session directories' names; the floors — `/var/lib` on the capture host, `/` on the Kalshi host, `MemAvailable` on each |
| **C7** | every signature and every behaviour | **Read at `8c59dae`, `engine/k2-bot.py`:** line 1119, `def read_balance(self):`, its body lines 1120 to 1127 — `r = self.call("GET", "/portfolio/balance")` and `return fr(bd.get(SHARD))` of the breakdown; line 836, `def recon_reading(balance, b0, led, n):` — `diff = balance - (b0 - led["out"] + led["back"])`, `return abs(diff) <= RECON_TOL + CENTICENT * n, diff`; line 172, `RECON_TOL, RECON_STRIKES = Fr(1, 100), 3`; line 1217, `def ledger_cycle(self):`, line 1240, `raise Stop("UNRECONCILED", …)`; line 1569, `def load_venue(self):` — `self.read_fills(start - 60), self.read_settles(start - 60)`; line 2090, `def mode_serve(…)` — a stop record standing, `return 3` before any request — and line 2100, `assert proved(paths, code_sha()) or transport is not None, …`; line 2048, `def clear_stop(paths, tg_transport=None, clock=time.time):` — `os.rename(paths.stop, dest)` into `stops/`; line 2070, `def mode_status(paths=P):`; line 2080, `def mode_unit(label):`; line 1748, `def mode_host():`, and line 1757, `def mode_logins(kh=None, passwd="/etc/passwd"):`, unchanged; line 1639, `def kh_checks(label, osrel, pyver, capture_paths, keys, etc_present):`; line 785, `def order_body(ticker, coid, side, yes_text):`, unchanged; line 166, `SCAN_S, LEDGER_S, TG_POLL_S, TG_IDLE_S = 300, 60, 5, 20`; line 170, `READS, READ_GAP_S = 30, 1.0`; line 175, `DRILL_WAIT_S = 1800`; line 176, `DISK_FLOOR = 2147483648 + 100000000`; line 178, `MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)`. **On pull request #60's head `3124d59`, `research/tz63-km1-account.py`:** line 1059, `def sub0_shard0(c):` — `c.call("GET", "/portfolio/balance", query={"subaccount": 0})`, `return breakdown(r.doc)`. **`research/tz58-kalshi-host.py`** line 760, `def call(self, method, path, query=None, body=None, signed=True):`. **`research/tz33-reward-book-capture.py`** line 190, `STREAM_FLOOR = 7300000000`. **The new code's and Appendix A's behaviours** — each attributed by §1 to §3: `read_balance` line 1140, `sub_cash` line 343, `recon_reading` line 857, `ledger_cycle` line 1236, `load_venue` line 1588 of the new code — are pinned by a self-test check, and their refusals by the hook's checks; **the venue's** — the listing of subaccount balances, its rows and the primary among them, the breakdown and the top-level fields, the cancel naming a subaccount and its `204` — are docs.kalshi.com's pages Get All Subaccount Balances, Get Balance and Cancel All Orders, read again by the Architect on 2026-11-30, and TZ-63's measurements (map §6, Kalshi's subaccounts and keys); §4.1 says what the run does where Kalshi refuses each. **`gh`:** `release create` with `--target`, `--title`, `--notes-file` and `--latest=false`, and `release upload`, as TZ-57's B-UPLOAD ran them; `release view --json assets,tagName,isDraft`, `pr close --comment` and `pr view --json state`. Every sentence checked against these lines holds |
| **C8** | every cross-reference | **This file:** §0.0 to §0.6, §1.1 to §1.7, §2 items 1 to 8, §3.1 to §3.6, §4, §4.1 and §4.2, §5 to §9 — each resolved. **CANON** `2026-11-29-a`, in force at writing: hard rules 2, 4, 5, 11, 13, 14, 15, 16 and 17; PART II's K track; PART VI's rules. **The contract:** §1 steps 1 to 4, §4.2, §5, §8 and §10. **The map, revision `2026-11-30-c`:** §0, §1, §3, §5, §6's twenty rows named in the header, each present under its name; §7 items 89, 98, 118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 167, 174, 175, 177, 189, 191, 212, 216, 219 to 222, 224 and 225, and §9 O2, O7 and O9; each item read in full, its disposition column included (CANON PART VI's fifth rule): item 212's duty — the logins before anything changes — discharged by §0.6, with item 220's admission of the Boss's own login by K2's unchanged `mode_logins`; item 191's — what the run does where the venue refuses a step not measured — by §4.1; item 219's — every mode under its own policy, the defect put back — by §1.2, §1.5 and §3.2, and `records` run by the Architect under its own policy; item 221's — a prove's ask printed before it is sent, by `reprove_flow`; a reclaim's expectations naming every worktree §3 registers, by §9; G-PRINT's session names set apart, by §3.6; item 167's — no file a Release holds copied, by §9; item 150's `scratch` argument, by §3.3; item 189's rule of the defect put back, by §1.2 and §1.5 — no mode asks the Boss at a terminal; items 175 — the margin printed (§0.3); item 177 — refs by kind (§0.5); items 137 and 156 — the memory floors (§0.4); items 124, 132, 138, 140 and 144 — the Boss's step and pastes (header, §3); item 216 — no deposit of his (header); item 222 — a rule under measurement never changed (§1.2); item 224 — the subaccount route this TZ keeps (§1.2); item 225 — this TZ's decisions, carried by the revision. **TZ-63:** §0, §1.5, §3.5, §3.6, §9 and Appendix C, which this TZ follows; its report §1, §2.1, §2.4, §3 and §6 items 1 to 6. **TZ-58:** §0.0, Kalshi's Thursday maintenance; §1.4, `SystemKeepFree=2G`. **The Boss's words:** none quoted |

---

# Appendices

## Appendix A — `research/tz63a-k2-balance.py`, the instrument

```python file=research/tz63a-k2-balance.py
#!/usr/bin/env python3
"""TZ-63a - K2 on its own subaccount's cash: the capture host's instrument of this run. K2's own code does the run's
work on the Kalshi host; this file reads the capture host and the repository, and reads the Kalshi host's sshd from
outside.

On the capture host, from /root/tz63a-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-63a, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files, and TZ-63's tree where its run left it, into the forensic store; an
                      earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz63a-work, under /usr/bin/python3:
    records           K2's records - its state, orders, series, prove and stop records, journal and service log -
                      copied into /root/tz63a-work/records, every UUID cut to its first eight characters; the copies
                      kept only where no copy holds the bot's token, its chat's id, K2's or KM1's Key ID, nor a bot
                      token's, a private key's, an IPv4 address's or a whole UUID's form (G-RECORDS); exit 4 on FAIL
    selftest          as on the capture host

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; methods runs
ssh, which offers no key and answers no prompt, and prints nothing of its text but the methods; records reads the
token, the chat's id and the two Key IDs to count them in its copies, and prints none of them.

Written for CryptoTZ/TZ-63a-k2-balance.md, from TZ-63's instrument less its Kalshi-host modes, with records. The TZ
is the specification.
"""

import datetime
import hashlib
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time

if not __debug__:
    sys.stderr.write("tz63a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz63a-k2-balance.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-30-c"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 78, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-63a-"
OWN_TZ = "CryptoTZ/TZ-63a-k2-balance.md"
BRANCH = "tz-63a-k2-balance"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz63a-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ("/root/tz63-work",)             # TZ-63's tree on the capture host, where its run left it (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot")
K2_VAR = "/var/lib/k2-bot"                 # K2's record on the Kalshi host: records reads it, and no other mode
K2_ETC = "/etc/kalshi-bot"
SECRETS = ("telegram-token", "chat-id", "key-id", "km1/key-id")   # read by records to be counted, never printed
RECORDS = WORK + "/records"
RECORD_NAMES = re.compile(r"state\.json|orders\.jsonl|series\.json|stop\.json|service\.log|prove-[0-9]+\.json|"
                          r"stops/[0-9]+-[A-Za-z0-9-]+\.json|journal/[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl")
RECORDS_NEED = ("orders.jsonl", "state.json")
MANIFEST = "k2-records-manifest.txt"
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
FORMS = (("a bot token's form", re.compile(r"[0-9]{8,10}:[A-Za-z0-9_-]{35}")),
         ("a private key's form", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY")),
         ("an IPv4 address", re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")),   # G-PRINT's grep -E -o, the same
         ("a whole UUID", UUID_ANY_RE))
IPV4_NONE = ("0.0.0.0", "127.0.0.1")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- the audit hook: TZ-63a section 2 as a pure function, and the hook that applies it ----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "records": (), "selftest": ()}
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
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; records, its copies
    alone. Pure."""
    if mode == "records":
        return _under(p, RECORDS)
    if mode == "selftest":
        return _under(p, WORK) or "/tz63a-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-63a section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and mode == "records" and _under(p, K2_VAR):
            return None                  # records lists K2's record, and no other mode does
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
            if mode == "records" and not _writing(wmode, flags) and (
                    _under(p, K2_VAR) or p in [os.path.join(K2_ETC, x) for x in SECRETS]):
                return None              # records reads K2's record and the four values it counts, never a key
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


def record_files(var):
    """K2's record files under its tree by their paths from it, sorted - the names RECORD_NAMES admits - and every
    other entry, left."""
    keep, left = [], []
    for dirpath, dirnames, filenames in os.walk(var):
        dirnames.sort()
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, var)
            if not os.path.islink(path) and os.path.isfile(path) and RECORD_NAMES.fullmatch(rel):
                keep.append(rel)
            else:
                left.append(rel)
    return sorted(keep), sorted(left)


def asset_name(rel):
    """A record's name as its copy and its Release asset carry it, flat. Pure."""
    return "k2--" + rel.replace("/", "--")


def secret_counts(texts, secrets):
    """The occurrences, in the texts that would leave the host, of each secret's value - the chat's id as a whole
    number - and of each form a secret takes: a dict of counts alone; no value is returned. Pure."""
    counts = {}
    for label, value in sorted(secrets.items()):
        assert value, "a secret is empty"
        if label == "chat-id":
            pat = re.compile(r"(?<![0-9])%s(?![0-9])" % re.escape(value))
            counts[label] = sum(len(pat.findall(t)) for t in texts)
        else:
            counts[label] = sum(t.count(value) for t in texts)
    for label, pat in FORMS:
        found = [m for t in texts for m in pat.findall(t)]
        counts[label] = len([m for m in found if m not in IPV4_NONE])
    return counts


def records_notes(t, rows, counts):
    """The Release's notes: the instant, the files and the counts - names and numbers alone. Pure."""
    lines = ["K2's records on the Kalshi host, read at %s by TZ-63a after its restart on its own subaccount's cash: "
             "its state, orders, series, prove and stop records, journal and service log, %d files. Read while the "
             "unit runs: a file's last line may be partial." % (utc(t), len(rows)), "",
             "Every UUID is cut to its first eight characters. No file holds the bot's token, its chat's id, K2's or "
             "KM1's Key ID, nor a bot token's, a private key's, an IPv4 address's or a whole UUID's form: TZ-63a's "
             "G-RECORDS counted each, %d in all." % sum(counts.values()), "",
             "Each file's SHA-256 is in %s. Specification: CryptoTZ/TZ-63a-k2-balance.md; the unit: "
             "engine/k2-bot.py." % MANIFEST, ""]
    lines += ["- `%s`, from `%s`: %d lines, %d bytes" % (r[0], r[1], r[4], r[5]) for r in rows]
    return "\n".join(lines) + "\n"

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


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked - and TZ-63's the same way, where left; an earlier session's directory checked
    reclaimable and not live."""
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
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), RECLAIM_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host's mode -----------------------------------------------------------------------------------------


def records_flow(var, etc, dest, clock=time.time):
    """K2's records copied into `dest`, every UUID cut; kept, with their manifest and the Release's notes, only where
    the four secrets read and none of them, and none of the forms, is in any copy; otherwise `dest` removed. Returns
    (ok, rows, counts, left, unread)."""
    keep, left = record_files(var)
    secrets, unread = {}, []
    for rel in SECRETS:
        v = (read_text(os.path.join(etc, rel), "") or "").strip()
        if v:
            secrets[rel] = v
        else:
            unread.append(rel)
    os.mkdir(dest)
    texts, rows = [], []
    for rel in keep:
        with open(os.path.join(var, rel), "rb") as fh:
            raw = fh.read()
        text = masked(raw.decode("utf-8", "replace"))
        data = text.encode("utf-8")
        name = asset_name(rel)
        with open(os.path.join(dest, name), "xb") as fh:
            fh.write(data)
        texts.append(text)
        rows.append((name, rel, raw.count(b"\n"), len(raw), data.count(b"\n"), len(data), sha256_bytes(data)))
    counts = secret_counts(texts, secrets)
    ok = not unread and set(RECORDS_NEED) <= set(keep) and all(v == 0 for v in counts.values())
    if ok:
        with open(os.path.join(dest, MANIFEST), "x", encoding="utf-8") as fh:
            fh.write("".join("%s  %s\n" % (r[6], r[0]) for r in rows))
        with open(os.path.join(dest, "notes.md"), "x", encoding="utf-8") as fh:
            fh.write(records_notes(clock(), rows, counts))
    else:
        shutil.rmtree(dest)
    return ok, rows, counts, left, unread


def mode_records():
    """G-RECORDS: K2's records copied for their Release, on the Kalshi host alone."""
    assert not is_capture_host() and os.path.isdir(K2_ETC) and os.path.isdir(K2_VAR), \
        "BLOCKED: records runs on the Kalshi host"
    ok, rows, counts, left, unread = records_flow(K2_VAR, K2_ETC, RECORDS)
    for name, rel, l0, b0, l1, b1, h in rows:
        out("RECORD %s from %s: %d lines %d bytes; the copy %d lines %d bytes sha256 %s" % (name, rel, l0, b0, l1, b1,
                                                                                           h))
    for rel in left:
        out("LEFT %s: not a record of K2's" % rel)
    for rel in unread:
        out("UNREAD %s/%s: no value to count" % (K2_ETC, rel))
    for label in sorted(counts):
        out("COUNT %s in the copies: %d" % (label, counts[label]))
    out("G-RECORDS %s: %d files%s" % ("PASS" if ok else "FAIL", len(rows), ", every count 0, %s kept" % RECORDS
                                      if ok else "; the copies removed"))
    return 0 if ok else 4

# ---- the self-test: literals and temporary trees -------------------------------------------------------------------


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-63-km1-account.md", "CryptoReports/TZ-63-km1-account-report.md"],
                      OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-63a-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-63a-k2-balance-report.md"], OWN_TZ)[0],
       "NUMBER: TZ-63's files are another number's")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-63a-k2-balance\nd\trefs/pull/60/head\n"
                             "e\trefs/tags/rewardbook-streams-2026-11-30T00\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-63-km1-account\n")[1], "refs: TZ-63's branch is not this TZ's")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and all(reclaimable(t) for t in EARLIER) and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree and TZ-63's")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("methods", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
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
    # records: K2's record copied, every UUID cut, and kept only where no secret and no form is in a copy
    oid = "a6d6010d-6d5f-40a1-a7e7-5501386bb621"
    token, chat, kid, kid1 = "123456789:" + "A" * 35, "777001", "9238c066-1111-4111-8111-111111111111", \
        "cad5ba43-2222-4222-8222-222222222222"
    var, etc = TMP + "/var", TMP + "/etc"
    for rel, data in (("state.json", '{"b0": "51", "tg_offset": 17770012}\n'),
                      ("orders.jsonl", '{"coid": "k2-0011223344556677", "oid": "%s", "price": "0.9100"}\n' % oid),
                      ("journal/2026-11-30.jsonl", '{"e": "scan", "pages": 3}\n'),
                      ("stops/1-UNRECONCILED.json", '{"reason": "UNRECONCILED"}\n'), ("prove-1.json", "{}\n"),
                      ("notes.txt", "x\n"), ("series.json.tmp", "{}\n")):
        os.makedirs(os.path.dirname(os.path.join(var, rel)), exist_ok=True)
        with open(os.path.join(var, rel), "x", encoding="utf-8") as fh:
            fh.write(data)
    os.makedirs(etc + "/km1")
    for rel, v in (("telegram-token", token), ("chat-id", chat), ("key-id", kid), ("km1/key-id", kid1)):
        with open(os.path.join(etc, rel), "x", encoding="utf-8") as fh:
            fh.write(v + "\n")
    keep, left = record_files(var)
    ok(keep == ["journal/2026-11-30.jsonl", "orders.jsonl", "prove-1.json", "state.json",
                "stops/1-UNRECONCILED.json"] and left == ["notes.txt", "series.json.tmp"],
       "records: K2's record files by name, every other file left")
    good, rows, counts, _l, unread = records_flow(var, etc, TMP + "/rec1", clock=lambda: 1795996800)
    copy = read_text(TMP + "/rec1/k2--orders.jsonl", "")
    man = read_text(TMP + "/rec1/" + MANIFEST, "")
    ok(good and not unread and sorted(os.listdir(TMP + "/rec1")) == sorted(
        [asset_name(r) for r in keep] + [MANIFEST, "notes.md"]) and "a6d6010d..." in copy and oid not in copy and
       all(v == 0 for v in counts.values()) and man.count("\n") == 5 and
       all(sha256_file(TMP + "/rec1/" + r[0])[0] in man for r in rows),
       "records: PASS, each UUID cut, the counts 0, the manifest by SHA-256: %s" % counts)
    ok(counts.get("chat-id") == 0 and "17770012" in read_text(TMP + "/rec1/k2--state.json", ""),
       "records: the chat's id counted as a whole number alone")
    with open(var + "/journal/2026-11-30.jsonl", "a", encoding="utf-8") as fh:
        fh.write('{"e": "tg", "error": "%s"}\n' % token)
    bad = records_flow(var, etc, TMP + "/rec2")
    ok(not bad[0] and bad[2]["telegram-token"] == 1 and bad[2]["a bot token's form"] == 1 and
       not os.path.exists(TMP + "/rec2"), "records: the token in a copy - FAIL, the copies removed")
    os.remove(var + "/journal/2026-11-30.jsonl")
    with open(var + "/journal/2026-11-30.jsonl", "x", encoding="utf-8") as fh:
        fh.write('{"e": "command", "chat": %s}\n' % chat)
    bad = records_flow(var, etc, TMP + "/rec3")
    ok(not bad[0] and bad[2]["chat-id"] == 1 and not os.path.exists(TMP + "/rec3"), "records: the chat's id - FAIL")
    os.remove(var + "/journal/2026-11-30.jsonl")
    os.remove(etc + "/km1/key-id")
    bad = records_flow(var, etc, TMP + "/rec4")
    ok(not bad[0] and bad[4] == ["km1/key-id"] and not os.path.exists(TMP + "/rec4"),
       "records: a secret unread - FAIL")
    with open(etc + "/km1/key-id", "x", encoding="utf-8") as fh:
        fh.write(kid1 + "\n")
    os.remove(var + "/orders.jsonl")
    ok(not records_flow(var, etc, TMP + "/rec5")[0] and not os.path.exists(TMP + "/rec5"),
       "records: no orders - FAIL")
    ok(secret_counts(["at 0.0.0.0 and 127.0.0.1, 10.1.2.3; -----BEGIN PRIVATE KEY; version 3.12.3"], {}) == {
        "a bot token's form": 0, "a private key's form": 1, "an IPv4 address": 1, "a whole UUID": 0},
       "records: the forms; 0.0.0.0 and 127.0.0.1 are no address")
    ok(policy("records", "open", (K2_VAR + "/orders.jsonl", "rb", None)) is None and
       all(policy("records", "open", (os.path.join(K2_ETC, x), "r", None)) is None for x in SECRETS) and
       policy("records", "os.scandir", (K2_VAR,)) is None and
       policy("records", "open", (RECORDS + "/k2--state.json", "xb", None)) is None,
       "the hook allows records K2's record, the four values and its copies")
    ok(all(policy("records", *a) is not None for a in (
        ("open", (K2_ETC + "/ed25519.key", "rb", None)), ("open", (K2_ETC + "/km1/ed25519.key", "rb", None)),
        ("open", (K2_VAR + "/state.json", "w", None)), ("open", (WORK + "/logs/x", "a", None)),
        ("subprocess.Popen", ("ssh", ["ssh"])), ("socket.__new__", (None, socket.AF_INET)))) and
       policy("fingerprint", "open", (K2_VAR + "/orders.jsonl", "rb", None)) is not None and
       policy("number", "open", (K2_ETC + "/telegram-token", "r", None)) is not None and
       policy("refs", "os.scandir", (K2_VAR,)) is not None,
       "the hook refuses records a key, a write beside its copies, a process and a socket; every other mode K2's")
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "records": (0, mode_records), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-63a %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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

## Appendix B — the 24 edits to `engine/k2-bot.py`

Each edit is an old text, found exactly once in the file as the edits before it left it, and its new text; §0.1's script applies them in order to `main`'s `engine/k2-bot.py` at `128f337c…`, and the result is `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906`, 3,012 lines and 160,168 bytes. Edits 1, 3, 6, 12, 15, 17 and 21 are TZ-63's rewritten — the old texts of 6 and 12 widened to the whole of what they replace — edit 24 is new, and the other sixteen are TZ-63's Appendix B's, byte for byte.

### Edit 1 — the modes: reprove beside prove — rewritten

```python edit=engine/k2-bot.py old=1
                   resting order cancelled, the stop record written. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
```

```python edit=engine/k2-bot.py new=1
                   resting order cancelled, the stop record written. Its record is prove-N.json; exit 4 on FAIL
    reprove        G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it, its order path
                   TZ-59b's and proved there - every record of the account read naming subaccount SUB and read naming
                   none, the two equal while no other subaccount has traded; the venue's records ingested, every order
                   of the unit's confirmed and its subaccount's cash on shard 0, as Kalshi lists it, reconciled;
                   then the stop's drill. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
```

### Edit 2 — serve's stop: its subaccount's orders

```python edit=engine/k2-bot.py old=2
                   resting order of the account cancelled, a stop record that holds across restarts and boots,
```

```python edit=engine/k2-bot.py new=2
                   resting order of its subaccount cancelled, a stop record that holds across restarts and boots,
```

### Edit 3 — the file's history line — rewritten

```python edit=engine/k2-bot.py old=3
before the boot set apart. The TZ is the specification.
"""
```

```python edit=engine/k2-bot.py new=3
before the boot set apart; and by CryptoTZ/TZ-63-km1-account.md: K2's money lives on the account's primary
subaccount, SUB, and every read of the account and the cancel of every order name it - where none is named Kalshi
serves the fills, settlements and orders of every subaccount, and KM1 trades from a subaccount of its own - and the
mode reprove proves this code over the unit's own state before it serves it; and by CryptoTZ/TZ-63a-k2-balance.md:
SUB's cash is read from Kalshi's listing of subaccount balances, since the balance_breakdown of GET /portfolio/balance
counts every subaccount's cash on a shard, read naming one or not (TZ-63's report). The TZ is the specification.
"""
```

### Edit 4 — SUB, K2's subaccount

```python edit=engine/k2-bot.py old=4
SHARD = 0                                # the account's money is on shard 0 alone
```

```python edit=engine/k2-bot.py new=4
SHARD = 0                                # the account's money is on shard 0 alone
SUB = 0                                  # the account's primary subaccount, K2's (TZ-63): every read of the account
                                         # and the cancel of every order name it - unnamed, Kalshi serves them all
```

### Edit 5 — reprove's network, key and writes

```python edit=engine/k2-bot.py old=5
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST),
       "find-chat": (TG_HOST,), "clear-stop": (TG_HOST,)}
EXECS = {"logins": ("journalctl", "last"), "unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove")
WRITERS = {"serve": "var", "prove": "var", "clear-stop": "var", "find-chat": "chat"}
```

```python edit=engine/k2-bot.py new=5
NET = {"serve": (K_HOST, TG_HOST), "ready": (K_HOST, TG_HOST), "prove": (K_HOST, TG_HOST),
       "reprove": (K_HOST, TG_HOST), "find-chat": (TG_HOST,), "clear-stop": (TG_HOST,)}
EXECS = {"logins": ("journalctl", "last"), "unit": ("systemctl",)}
SIGNING = ("serve", "ready", "prove", "reprove")
WRITERS = {"serve": "var", "prove": "var", "reprove": "var", "clear-stop": "var", "find-chat": "chat"}
```

### Edit 6 — the balance: its subaccount's own row of Kalshi's listing — rewritten

```python edit=engine/k2-bot.py old=6
    def read_balance(self):
        r = self.call("GET", "/portfolio/balance")
        if r.status != 200 or not isinstance(r.doc, dict):
            return None
        bd = {x.get("exchange_index"): x.get("balance") for x in r.doc.get("balance_breakdown") or []
              if isinstance(x, dict)}
        if bd:
            return fr(bd.get(SHARD))
        return Fr(r.doc["balance"], 100) if isinstance(r.doc.get("balance"), int) else None
```

```python edit=engine/k2-bot.py new=6
    def read_balance(self):
        """Subaccount SUB's cash on shard SHARD, its own row of Kalshi's listing of subaccount balances: the
        balance_breakdown of GET /portfolio/balance counts every subaccount's cash on a shard, read naming one or not
        (TZ-63's report, F4). None where the listing does not read or holds no such row once."""
        return sub_cash(self.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances"), SUB, SHARD)
```

### Edit 7 — the fills name SUB

```python edit=engine/k2-bot.py old=7
        rows = self.pages("/portfolio/fills", {"min_ts": int(since), "limit": 1000}, "fills")
```

```python edit=engine/k2-bot.py new=7
        rows = self.pages("/portfolio/fills", {"min_ts": int(since), "limit": 1000, "subaccount": SUB}, "fills")
```

### Edit 8 — the settlements name SUB

```python edit=engine/k2-bot.py old=8
        rows = self.pages("/portfolio/settlements", {"min_ts": int(since), "limit": 1000}, "settlements")
```

```python edit=engine/k2-bot.py new=8
        rows = self.pages("/portfolio/settlements", {"min_ts": int(since), "limit": 1000, "subaccount": SUB},
                          "settlements")
```

### Edit 9 — the positions name SUB

```python edit=engine/k2-bot.py old=9
        rows = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000}, "market_positions")
```

```python edit=engine/k2-bot.py new=9
        rows = self.pages("/portfolio/positions", {"count_filter": "position", "limit": 1000, "subaccount": SUB},
                          "market_positions")
```

### Edit 10 — an order's lookup names SUB

```python edit=engine/k2-bot.py old=10
            r = self.call("GET", "/portfolio/orders", query={"ticker": ticker, "limit": 100})
```

```python edit=engine/k2-bot.py new=10
            r = self.call("GET", "/portfolio/orders", query={"ticker": ticker, "limit": 100, "subaccount": SUB})
```

### Edit 11 — the stop cancels SUB's orders and reads them gone

```python edit=engine/k2-bot.py old=11
        """Every resting order of the account cancelled and read gone, the stop record written, the Boss told.
        Returns 3, the exit systemd does not restart."""
        r = self.k.call("DELETE", "/portfolio/events/orders")
        gone = None
        for n in range(READS):
            q = self.k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
```

```python edit=engine/k2-bot.py new=11
        """Every resting order of its subaccount, SUB, cancelled and read gone, the stop record written, the Boss
        told. Returns 3, the exit systemd does not restart."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        gone = None
        for n in range(READS):
            q = self.k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
```

### Edit 12 — G-READY's balance: its subaccount's row — rewritten

```python edit=engine/k2-bot.py old=12
    bal = k.call("GET", "/portfolio/balance")
    bd = {x.get("exchange_index"): x.get("balance") for x in (bal.doc or {}).get("balance_breakdown") or []
          if isinstance(x, dict)} if bal.status == 200 and isinstance(bal.doc, dict) else {}
    f["breakdown"] = bd
    f["shard0"] = fr(bd.get(SHARD)) if bd else None
```

```python edit=engine/k2-bot.py new=12
    sb = k.call("GET", "/portfolio/subaccounts/balances")
    f["shard0"] = sub_cash((sb.doc or {}).get("subaccount_balances") if sb.status == 200 and isinstance(
        sb.doc, dict) else None, SUB, SHARD)
```

### Edit 13 — G-READY's resting orders name SUB

```python edit=engine/k2-bot.py old=13
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
```

```python edit=engine/k2-bot.py new=13
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100, "subaccount": SUB})
```

### Edit 14 — G-READY's positions name SUB

```python edit=engine/k2-bot.py old=14
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 1000})
```

```python edit=engine/k2-bot.py new=14
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 1000, "subaccount": SUB})
```

### Edit 15 — reprove_flow and mode_reprove — rewritten

```python edit=engine/k2-bot.py old=15


def clear_stop(paths, tg_transport=None, clock=time.time):
```

```python edit=engine/k2-bot.py new=15


def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it - its order path TZ-59b's,
    proved by TZ-59b's prove, and only its reads of the account and its cancel changed. Q1 to Q6 read; G-READS - every
    record of the account read naming subaccount SUB and read naming none, the two equal while no other subaccount
    has traded, and SUB's cash on shard 0 listed once by Kalshi's listing of subaccount balances; G-LEDGER - the
    venue's records ingested by the unit's own reads, every order of its confirmed and SUB's cash on shard 0
    reconciled with its money, at most READS reads; G-STOP - the drill: the Boss's «Стоп», every
    resting order of subaccount SUB cancelled, the stop record. Each ask of the Boss printed before it is sent.
    Returns the record."""
    rec = {"code_sha256": code_sha(), "t": clock(), "kind": "reprove"}
    st = load_json(paths.state) or {}
    prior = [r for r in (load_json(p) or {} for p in prove_paths(paths))
             if r.get("pass") is True and r.get("code_sha256") != rec["code_sha256"]]
    sx = k.call("GET", "/exchange/status")
    keys = k.call("GET", "/api_keys")
    mine = [x for x in (keys.doc or {}).get("api_keys", []) if isinstance(x, dict) and
            x.get("api_key_id") == k.key_id] if keys.status == 200 and isinstance(keys.doc, dict) else []
    scopes = sorted(mine[0].get("scopes") or []) if mine else None
    try:
        bot = bool(tg.call("getMe").get("is_bot"))
    except TgError:
        bot = False
    checks = {"Q1 the exchange trading": sx.status == 200 and isinstance(sx.doc, dict) and
              sx.doc.get("trading_active") is True,
              "Q2 this key listed, read and write::trade, bound to no other subaccount": bool(scopes) and
              "read" in scopes and ("write::trade" in scopes or "write" in scopes) and
              mine[0].get("subaccount") in (None, SUB),
              "Q3 the unit's state, its start and B0": isinstance(st.get("start_ts"), int) and bool(st.get("b0")),
              "Q4 a prove of an earlier code of the unit's read PASS": bool(prior),
              "Q5 no stop record stands": stop_record(paths) is None,
              "Q6 the bot answers, its chat pinned": bot}
    rec["checks"] = checks
    rec["prior"] = sorted({r.get("code_sha256") for r in prior})
    if not print_checks("G-REPROVE Q", checks):
        rec["pass"] = False
        return rec
    u = Unit(paths, k, tg, T, clock=clock, sleep=sleep)
    start = int(u.st["start_ts"])
    reads, equal = {}, True
    for name, path, query, key, ident in (
            ("fills", "/portfolio/fills", {"min_ts": start - 60, "limit": 1000}, "fills",
             lambda x: x.get("fill_id") or x.get("trade_id")),
            ("settlements", "/portfolio/settlements", {"min_ts": start - 60, "limit": 1000}, "settlements",
             lambda x: "%s|%s" % (x.get("ticker"), x.get("revenue"))),
            ("positions", "/portfolio/positions", {"count_filter": "position", "limit": 1000}, "market_positions",
             lambda x: "%s|%s" % (x.get("ticker"), x.get("position_fp"))),
            ("resting", "/portfolio/orders", {"status": "resting", "limit": 100}, "orders",
             lambda x: x.get("order_id"))):
        named = u.pages(path, dict(query, subaccount=SUB), key)
        bare = u.pages(path, query, key)
        a = None if named is None else sorted(str(ident(x)) for x in named)
        b = None if bare is None else sorted(str(ident(x)) for x in bare)
        same = a is not None and a == b
        equal = equal and same
        reads[name] = {"named": None if a is None else len(a), "bare": None if b is None else len(b), "equal": same}
        out("G-READS %s: %s naming subaccount %d, %s naming none: %s" % (
            name, reads[name]["named"], SUB, reads[name]["bare"], "equal" if same else "APART"))

    rows = u.pages("/portfolio/subaccounts/balances", {}, "subaccount_balances")
    mine = sub_cash(rows, SUB, SHARD)
    others = None if rows is None else sum((fr(x.get("balance")) or Fr(0) for x in rows
                                            if x.get("subaccount_number") != SUB and x.get("exchange_index") == SHARD),
                                           Fr(0))
    whole = k.call("GET", "/portfolio/balance")
    bd = {x.get("exchange_index"): x.get("balance") for x in (whole.doc or {}).get("balance_breakdown") or []
          if isinstance(x, dict)} if whole.status == 200 and isinstance(whole.doc, dict) else {}
    top = k.call("GET", "/portfolio/balance", query={"subaccount": SUB, "exchange_index": SHARD})
    topd = fr(top.doc.get("balance_dollars")) if top.status == 200 and isinstance(top.doc, dict) else None
    six = lambda x: None if x is None else usd(x, 6)
    reads["balance"] = {"subaccount": six(mine), "others": six(others), "breakdown": six(fr(bd.get(SHARD))),
                        "top-level": six(topd), "listed": mine is not None}
    equal = equal and mine is not None
    out("G-READS cash on shard %d: subaccount %d %s and the other subaccounts %s, as Kalshi lists them; the "
        "balance_breakdown %s; the top-level balance_dollars of a read naming subaccount %d and shard %d %s: %s" % (
            SHARD, SUB, six(mine), six(others), six(fr(bd.get(SHARD))), SUB, SHARD, six(topd),
            "listed" if mine is not None else "NOT LISTED"))
    rec["reads"], rec["G-READS"] = reads, equal
    led_reads, diff = None, None
    if equal:
        try:
            u.load_venue()
            for n in range(1, READS + 1):
                u.ledger_cycle_quiet()
                if not u.pending():
                    ok_, diff = recon_reading(u.read_balance(), u.b0(), u.led(), len(u.fills) + len(u.settles))
                    if ok_:
                        led_reads = n
                        break
                sleep(BALANCE_GAP_S)
        except Stop as s:
            rec["stop"] = "%s %s" % (s.reason, s.detail)
        u.save()
    led = u.led()
    rec["ledger"] = {"fills": len(u.fills), "settlements": len(u.settles), "keys": len(u.keys),
                     "out": str(led["out"]), "back": str(led["back"]), "at_risk": str(led["at_risk"]),
                     "diff": None if diff is None else str(diff), "reads": led_reads}
    rec["G-LEDGER"] = led_reads is not None
    out("G-LEDGER %s: fills %d, settlements %d, keys %d; at risk %s; the balance less the unit's money %s, at read %s"
        % ("PASS" if rec["G-LEDGER"] else "FAIL", len(u.fills), len(u.settles), len(u.keys), usd(led["at_risk"], 4),
           "unread" if diff is None else usd(diff, 6), led_reads))
    stop_ok = False
    if rec["G-READS"] and rec["G-LEDGER"]:
        ask = ("K2 · проверка кнопки «Стоп» после обновления кода: нажмите «Стоп» в течение 30 минут. Бот "
               "остановится и запишет остановку; затем его запустят снова на хосте.")
        out("ASK the Boss in Telegram: %s" % ask)
        tg.send(ask)
        t_ask = clock()
        while clock() - t_ask < drill_wait and not u.stop_reason:
            u.due["tg"] = 0
            u.poll(20)
        if u.stop_reason == "Стоп":
            u.stop("drill", "проверка кнопки")
            sr = stop_record(paths) or {}
            stop_ok = sr.get("reason") == "drill" and sr.get("cancel_all") == 204 and sr.get(
                "resting_gone") is not None
            rec["drill_s"] = round(sr.get("t", 0) - t_ask, 1)
    rec["G-STOP"] = stop_ok
    rec["pass"] = all(rec.get(g) for g in ("G-READS", "G-LEDGER", "G-STOP"))
    return rec


def mode_reprove(paths=P, transport=None, tg_transport=None, clock=time.time, sleep=time.sleep,
                 drill_wait=DRILL_WAIT_S):
    ok, checks = assert_kalshi_host() if transport is None else (True, {})
    assert ok, "BLOCKED: not the Kalshi host"
    floors() if transport is None else None
    K, T, k, tg = open_venue(paths, transport, tg_transport)
    if proved(paths, code_sha()):
        out("G-REPROVE read PASS for this code already: not run again")
        return 0
    rec = reprove_flow(paths, k, tg, K, T, clock=clock, sleep=sleep, drill_wait=drill_wait)
    n = len(prove_paths(paths)) + 1
    write_private(os.path.join(paths.var, "prove-%d.json" % n), (json.dumps(rec, sort_keys=True, indent=1,
                                                                             default=str) + "\n").encode())
    for g in ("G-READS", "G-LEDGER", "G-STOP"):
        out("%s %s" % (g, "PASS" if rec.get(g) else "FAIL"))
    out("REPROVE record prove-%d.json: prior %s; drill %s s" % (n, [s[:12] for s in rec.get("prior", [])],
                                                                rec.get("drill_s")))
    out("G-REPROVE %s" % ("PASS" if rec.get("pass") else "FAIL"))
    return 0 if rec.get("pass") else 4


def clear_stop(paths, tg_transport=None, clock=time.time):
```

### Edit 16 — the stand-in's other subaccounts

```python edit=engine/k2-bot.py old=16
        self.balance, self.markets, self.series = b0, [], {}
```

```python edit=engine/k2-bot.py new=16
        self.balance, self.markets, self.series = b0, [], {}
        self.subs = {}                   # the other subaccounts' balances on shard 0 (TZ-63)
```

### Edit 17 — the stand-in's reads by subaccount, its breakdown as measured and its listing — rewritten

```python edit=engine/k2-bot.py old=17
        if method == "GET" and p == "/portfolio/balance":
            return self.reply(200, {"balance": int(self.balance * 100), "balance_breakdown": [
                {"exchange_index": 0, "balance": "%.4f" % float(self.balance)},
                {"exchange_index": 2, "balance": "0.0000"}]})
        if method == "GET" and p == "/portfolio/orders":
            rows = [o for o in self.orders if (q.get("ticker") in (None, o["ticker"]))
                    and q.get("status") in (None, o["status"])]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/positions":
            rows = [{"ticker": t, "position_fp": "%.2f" % float(v), "exchange_index": 0}
                    for t, v in sorted(self.positions.items()) if v]
            return self.reply(200, {"market_positions": rows, "event_positions": [], "cursor": ""})
        if method == "GET" and p == "/portfolio/fills":
            self.reads["fills"] += 1
            rows = [f for f in self.fills if f["_seen"] <= self.reads["fills"] and
                    q.get("order_id") in (None, f["order_id"]) and f["ts"] >= int(q.get("min_ts", 0))]
            return self.reply(200, {"fills": [{k: v for k, v in f.items() if not k.startswith("_")} for f in rows],
                                    "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            rows = [s for s in self.settles if iso_epoch(s["settled_time"]) >= int(q.get("min_ts", 0))]
            return self.reply(200, {"settlements": rows, "cursor": ""})
```

```python edit=engine/k2-bot.py new=17
        sub = int(q["subaccount"]) if "subaccount" in q else None
        mine = lambda x: sub is None or x.get("_sub", 0) == sub
        bare = lambda x: {k: v for k, v in x.items() if not k.startswith("_")}
        if method == "GET" and p == "/portfolio/balance":
            # as TZ-63 measured Kalshi: the breakdown counts every subaccount's cash on a shard, named or not; the
            # top-level balance the named subaccount's, as Kalshi's page says
            bal = self.balance if not sub else self.subs.get(sub, Fr(0))
            whole = self.balance + sum(self.subs.values(), Fr(0))
            return self.reply(200, {"balance": int(bal * 100), "balance_dollars": "%.6f" % float(bal),
                                    "balance_breakdown": [{"exchange_index": 0, "balance": "%.4f" % float(whole)},
                                                          {"exchange_index": 2, "balance": "0.0000"}]})
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            rows = [{"subaccount_number": n, "exchange_index": 0, "balance": "%.6f" % float(v),
                     "updated_ts": int(self.clock())} for n, v in [(0, self.balance)] + sorted(self.subs.items())]
            return self.reply(200, {"subaccount_balances": rows})
        if method == "GET" and p == "/portfolio/orders":
            rows = [bare(o) for o in self.orders if (q.get("ticker") in (None, o["ticker"]))
                    and q.get("status") in (None, o["status"]) and mine(o)]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "GET" and p == "/portfolio/positions":
            rows = [{"ticker": t, "position_fp": "%.2f" % float(v), "exchange_index": 0}
                    for t, v in sorted(self.positions.items()) if v and not sub]
            return self.reply(200, {"market_positions": rows, "event_positions": [], "cursor": ""})
        if method == "GET" and p == "/portfolio/fills":
            self.reads["fills"] += 1
            rows = [f for f in self.fills if f["_seen"] <= self.reads["fills"] and mine(f) and
                    q.get("order_id") in (None, f["order_id"]) and f["ts"] >= int(q.get("min_ts", 0))]
            return self.reply(200, {"fills": [bare(f) for f in rows], "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            rows = [bare(s) for s in self.settles if iso_epoch(s["settled_time"]) >= int(q.get("min_ts", 0))
                    and mine(s)]
            return self.reply(200, {"settlements": rows, "cursor": ""})
```

### Edit 18 — the stand-in's cancel by subaccount

```python edit=engine/k2-bot.py old=18
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders:
                if o["status"] == "resting":
                    o["status"] = "canceled"
```

```python edit=engine/k2-bot.py new=18
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders:
                if o["status"] == "resting" and mine(o):
                    o["status"] = "canceled"
```

### Edit 19 — the hook's checks take reprove in

```python edit=engine/k2-bot.py old=19
       policy("status", "open", (tp.key, "r", None), tp) is not None and
```

```python edit=engine/k2-bot.py new=19
       policy("status", "open", (tp.key, "r", None), tp) is not None and
       policy("reprove", "open", (tp.key, "r", None), tp) is None and
       policy("reprove", "open", (tp.var + "/prove-2.json", "xb", None), tp) is None and
```

### Edit 20 — the null device in reprove

```python edit=engine/k2-bot.py old=20
           ("serve", "host", "logins", "find-chat", "ready", "prove", "clear-stop", "status", "unit", "selftest")) and
```

```python edit=engine/k2-bot.py new=20
           ("serve", "host", "logins", "find-chat", "ready", "prove", "reprove", "clear-stop", "status", "unit",
            "selftest")) and
```

### Edit 21 — TZ-63's flows in the self-test, and two checks of the balance — rewritten

```python edit=engine/k2-bot.py old=21
        with under("status"):
            ok(mode_status(paths) == 0, "status")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
```

```python edit=engine/k2-bot.py new=21
        with under("status"):
            ok(mode_status(paths) == 0, "status")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # TZ-63: KM1's fill, settlement and resting order on subaccount 1, and its balance, are not K2's - the unit
        # names subaccount SUB on every read and runs on; a read naming none lists them, as TZ-59b's code read
        km = dict(fk.fills[0], fill_id="f-km1", order_id="km1-order", ticker="KM-E1-M", _seen=0, _sub=1,
                  subaccount_number=1, is_taker=False, fee_cost="0.000000")
        fk.fills.append(km)
        fk.settles.append({"ticker": "KM-E1-N", "event_ticker": "KM-E1", "market_result": "yes", "revenue": 10,
                           "settled_time": iso(clk()), "fee_cost": "0.0000", "yes_count_fp": "0.10",
                           "no_count_fp": "0.00", "exchange_index": 0, "_sub": 1})
        fk.orders.append({"order_id": "km1-rest", "client_order_id": "km1-x", "ticker": "KM-E1-M", "status":
                          "resting", "fill_count_fp": "0.00", "_sub": 1})
        fk.subs[1] = Fr(50)
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        ok(rc == 0 and stop_record(paths) is None,
           "KM1's fill, settlement, resting order and balance on subaccount 1 leave K2 running")
        # TZ-63a: the breakdown counts subaccount 1's cash, as TZ-63 measured Kalshi; the unit's balance does not
        whole = json.loads(fk.kalshi("GET", K_HOST, K_PREFIX + "/portfolio/balance?subaccount=0", [])[2])
        ok(abs(fr(whole["balance_breakdown"][0]["balance"]) - fk.balance - Fr(50)) <= Fr(1, 10000),
           "the stand-in as TZ-63 measured Kalshi: the balance_breakdown counts every subaccount's cash on the shard")
        with under("reprove"):
            K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
            mine_ = Unit(paths, k_, tg_, T_, clock=clk, sleep=clk.sleep).read_balance()
        ok(mine_ is not None and abs(mine_ - fk.balance) <= Fr(1, 10 ** 6),
           "the unit's balance its subaccount's own, %s: subaccount 1's 50 USD not counted" % (
               usd(mine_, 4) if mine_ is not None else None))
        listed = json.loads(fk.kalshi("GET", K_HOST, K_PREFIX + "/portfolio/fills?min_ts=0", [])[2])["fills"]
        ok(any(f["fill_id"] == "f-km1" for f in listed), "a read naming no subaccount lists KM1's fill")
        fk.push("Стоп")
        with under("serve"):
            rc = mode_serve(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, max_loops=3)
        ok(rc == 3 and [o["status"] for o in fk.orders if o["order_id"] == "km1-rest"] == ["resting"] and
           stop_record(paths).get("resting_gone") is not None, "«Стоп» cancels its own subaccount's orders alone")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
        # G-REPROVE over the unit's state, after a prove of an earlier code - TZ-59b's in production, stood in here
        p1 = load_json(paths.var + "/prove-1.json")
        os.remove(paths.var + "/prove-1.json")
        write_private(paths.var + "/prove-1.json", (json.dumps(dict(p1, code_sha256="0" * 64)) + "\n").encode())
        K_, T_, k_, tg_ = open_venue(paths, fk.kalshi, fk.telegram)
        with under("reprove"):
            neg = reprove_flow(paths, k_, tg_, K_, T_, clock=clk, sleep=clk.sleep, drill_wait=60)
        ok(neg["G-READS"] is False and neg["pass"] is False and stop_record(paths) is None and
           not os.path.exists(paths.var + "/prove-2.json"),
           "G-REPROVE's reads FAIL while another subaccount has traded, and no drill is asked")
        fk.fills.remove(km)
        fk.settles = [s for s in fk.settles if s.get("_sub", 0) == 0]
        fk.orders = [o for o in fk.orders if o.get("_sub", 0) == 0]
        fk.push("Стоп")
        with under("reprove"):
            rc = mode_reprove(paths, fk.kalshi, fk.telegram, clock=clk, sleep=clk.sleep, drill_wait=120)
        rec2 = load_json(paths.var + "/prove-2.json") or {}
        ok(rc == 0 and rec2.get("pass") is True and rec2.get("code_sha256") == code_sha() and
           rec2.get("prior") == ["0" * 64] and proved(paths, code_sha()) is not None,
           "G-REPROVE PASS: %s" % {g: rec2.get(g) for g in ("G-READS", "G-LEDGER", "G-STOP")})
        ok((stop_record(paths) or {}).get("reason") == "drill" and rec2.get("G-STOP") is True,
           "the reprove's drill: the stop record")
        with under("clear-stop"):
            clear_stop(paths, fk.telegram)
```

### Edit 22 — main takes reprove

```python edit=engine/k2-bot.py old=22
        elif mode == "prove":
            rc = mode_prove()
        elif mode == "clear-stop":
```

```python edit=engine/k2-bot.py new=22
        elif mode == "prove":
            rc = mode_prove()
        elif mode == "reprove":
            rc = mode_reprove()
        elif mode == "clear-stop":
```

### Edit 23 — the usage line

```python edit=engine/k2-bot.py old=23
            out("usage: k2-bot.py serve|host|logins|find-chat|ready|prove|clear-stop|status|unit LABEL|selftest")
```

```python edit=engine/k2-bot.py new=23
            out("usage: k2-bot.py serve|host|logins|find-chat|ready|prove|reprove|clear-stop|status|unit LABEL|"
                "selftest")
```

### Edit 24 — sub_cash, the one parse of the listing — new

```python edit=engine/k2-bot.py old=24
def fx(s):
    """A Fraction from its own text, as this unit writes it. Pure."""
    return Fr(s) if isinstance(s, str) else None
```

```python edit=engine/k2-bot.py new=24
def fx(s):
    """A Fraction from its own text, as this unit writes it. Pure."""
    return Fr(s) if isinstance(s, str) else None


def sub_cash(rows, sub, shard):
    """A subaccount's cash on a shard from Kalshi's listing of subaccount balances, GET
    /portfolio/subaccounts/balances: the balance of its one row; None where the listing did not read or holds no such
    row, or more than one (TZ-63a). Pure."""
    found = [r for r in rows or [] if isinstance(r, dict) and r.get("subaccount_number") == sub and
             r.get("exchange_index") == shard]
    return fr(found[0].get("balance")) if len(found) == 1 else None
```

## Appendix C — `b-k2fix.sh`, B-K2FIX, on the stage alone

```bash file=b-k2fix.sh
#!/bin/bash
# TZ-63a B-K2FIX - K2 on its own subaccount's cash, one sequence, each step gated on the one before it: KH; G-K2, K2
# as TZ-63 left it - main's code, held by its reconciliation's stop; its unit disabled; K2's new code installed byte
# for byte; the reconciliation's stop cleared; G-REPROVE (the Boss presses «Стоп» in Telegram when K2's bot asks);
# G-HOLD; the drill's stop cleared; G-UNIT; and, 15 minutes after K2's start, G-LIVE. Started by the Executor or by
# the Boss with the same line, under systemd-run, so that no dropped connection ends it (TZ-63a section 3.4). Its log
# is /root/tz63a-work/logs/60-k2fix.log. A FAIL after the new code was installed puts main's code back and leaves K2
# stopped and disabled: main's code cannot reconcile subaccount 0 while subaccount 1 holds cash (TZ-63's report).
exec >>/root/tz63a-work/logs/60-k2fix.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz63a-work
SVC=/root/k2-bot-svc
VAR=/var/lib/k2-bot
PY=/usr/bin/python3
UNIT=k2-bot.service
NEW="bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py"
OLD="128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  k2-bot.py"
KEEP="7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222  k2-bot.service"
NEWCODE=0

say() { printf '%s B-K2FIX %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/k2-bot.py" "$@"); }
reason_is() { "$PY" -I -B -c 'import json, sys; sys.exit(0 if json.load(open(sys.argv[1])).get("reason") == sys.argv[2]
else 1)' "$VAR/stop.json" "$1"; }
scans() { "$PY" -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get("scans") or 0)' "$VAR/state.json"; }
putback() {
    systemctl disable --now "$UNIT"
    say "put back: K2 stopped and disabled, disable --now exit=$?"
    install -m 0600 -o root -g root "$W/engine/k2-bot-main.py" "$SVC/k2-bot.py" &&
        (cd "$SVC" && printf '%s\n' "$OLD" | sha256sum -c -) ||
        { say "put back: main's code NOT installed"; return 1; }
    systemctl reset-failed "$UNIT"
    say "put back: main's code installed; K2 left stopped and disabled: $(props)"
    eng status
}
fail() {
    say "FAIL at $1"
    if [ "$NEWCODE" = 1 ]; then
        putback
    fi
    say "END exit=1"
    exit 1
}

say "BEGIN pid $$"
(cd "$W/engine" && "$PY" -B "$W/engine/k2-bot.py" host) || fail "KH: not the Kalshi host"

# -- 1. G-K2: K2 as TZ-63 left it - main's code, its prove, its state, held by its reconciliation's stop alone ------
say "G-K2 read: $(props)"
(cd "$SVC" && printf '%s\n%s\n' "$OLD" "$KEEP" | sha256sum -c -) || fail "G-K2: the installed bytes are not main's"
cmp "$SVC/k2-bot.service" "/etc/systemd/system/$UNIT" || fail "G-K2: the unit file"
[ -f "$VAR/state.json" ] && [ -f "$VAR/prove-1.json" ] || fail "G-K2: no state or no prove of K2's"
eng status
[ -f "$VAR/stop.json" ] && reason_is UNRECONCILED || fail "G-K2: K2 not held by its reconciliation's stop"
[ "$(prop ActiveState)" != active ] && [ "$(prop ActiveState)" != activating ] || fail "G-K2: K2 running"
SCANS0=$(scans)
say "G-K2 PASS: held by its reconciliation's stop; its passes of the scan: $SCANS0"

# -- 2. its unit disabled; K2's new code, byte for byte; the unit file unchanged; the reconciliation's stop cleared --
systemctl disable --now "$UNIT"
say "K2's unit disabled, disable --now exit=$?"
(cd "$W/engine" && printf '%s\n' "$NEW" | sha256sum -c -) || fail "install: the staged bytes"
NEWCODE=1
install -m 0600 -o root -g root "$W/engine/k2-bot.py" "$SVC/k2-bot.py" || fail "install: k2-bot.py"
(cd "$SVC" && printf '%s\n%s\n' "$NEW" "$KEEP" | sha256sum -c -) || fail "install: the installed bytes"
cmp "$SVC/k2-bot.service" "/etc/systemd/system/$UNIT" || fail "install: the unit file"
ls -la "$SVC"
reason_is UNRECONCILED || fail "the reconciliation's stop record changed"
eng clear-stop || fail "the reconciliation's stop record cleared"
[ ! -e "$VAR/stop.json" ] || fail "a stop record stands before G-REPROVE"

# -- 3. G-REPROVE, once for this code: the reads, the ledger, the drill --------------------------------------------
say "G-REPROVE: K2's reads and ledger by its new code; the bot asks the Boss in Telegram to press «Стоп»"
eng reprove || fail "G-REPROVE"

# -- 4. G-HOLD: the drill's stop record keeps K2 down, then the stop is cleared -------------------------------------
[ -f "$VAR/stop.json" ] && reason_is drill || fail "G-HOLD: no drill's stop record"
systemctl reset-failed "$UNIT"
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

# -- 5. G-UNIT ------------------------------------------------------------------------------------------------------
systemctl enable --now "$UNIT" || fail "G-UNIT: enable --now"
say "enabled and started; read in 60 s"
sleep 60
say "G-UNIT read: $(props)"
eng unit start
eng status
tail -n 20 "$VAR/service.log" | grep -q 'SERVE start: ' || fail "G-UNIT: the unit's start line"
[ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop UnitFileState)" = enabled ] ||
    fail "G-UNIT"
say "G-UNIT PASS"

# -- 6. G-LIVE, 15 minutes after K2's start: two passes of the scan at least, no stop --------------------------------
PID=$(prop MainPID)
T0=$(date -d "$(prop ActiveEnterTimestamp)" +%s)
WAIT=$(( T0 + 900 - $(date +%s) ))
[ "$WAIT" -gt 0 ] && { say "G-LIVE read in $WAIT s"; sleep "$WAIT"; }
say "G-LIVE read: $(props)"
eng unit live
eng status
SCANS=$(scans)
say "G-LIVE the unit's passes of the scan: $SCANS, $SCANS0 before this run"
if [ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop MainPID)" = "$PID" ] &&
    [ ! -e "$VAR/stop.json" ] && [ "$SCANS" -ge $(( SCANS0 + 2 )) ]; then
    say "G-LIVE PASS"
else
    fail "G-LIVE"
fi
say "END exit=0"
exit 0
```
