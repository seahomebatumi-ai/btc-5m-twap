# TZ-63 — KM1's account on Kalshi: a subaccount of its own, funded with the Boss's deposit, KM1's key restricted to it and the admin key that made them deleted; K2 reading its own subaccount alone, its new code proved over its state by its own code and started again

**Canonical filename:** `TZ-63-km1-account.md`. The committed file takes this name and no other.

**It takes the first half of map §9 O9's TZ-63; KM1's unit is TZ-64, written once this TZ's report names what it
built** (CANON hard rule 11): a live unit needs this run's subaccount, its key and K2 reading its own subaccount alone,
and the Boss's deposit waits on the venue's clock between them. **Why the split, in one line:** writing O9's plan
showed that KM1 on K2's account stops K2 at its first fill and the deposit stops K2 in three minutes, whatever markets
KM1 trades (§1.1) — the Architect's defect in O9 and map §7 item 223, found writing this TZ — and the route that
closes it is an account step of its own (§1.2).

**Executor model: Claude Opus 5.5.** Keys made, a subaccount made, the Boss's money moved, a running unit's code replaced
and proved, two hosts.

**Required System Map revision:** `2026-11-30-b`, which ships with this TZ — `SYSTEM-MAP.md` at the root and this file
in `CryptoTZ/`, one upload. It moves no row; this TZ's merge replaces the `frozen` row of `engine/k2-bot.py` and adds
`research/tz63-km1-account.py`, which the revision attached to its verdict carries (CANON hard rule 17; no other
uploaded TZ waits to run).

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0, the fingerprint gate and
its table; §1, the repository and its refs; §3, the units, the trees on the host and the session directories; §5, the
rows K2 and KM0; §6, its rows — each by its name, less the date and source that end some names — host; host identity,
for TZ host gates; language; git remote; egress; disk; disk floors and caps, as each code reads them; headroom —
measured on total free space, and conditional; the consumer; Kalshi host — Stockholm; Kalshi host identity, for TZ host
gates; Kalshi's Trade API for keys and orders; Kalshi's Trade API for K2; Kalshi's subaccounts and keys; process
supervision; memory; clock; sandbox limit — destructive actions; and harness — background output; §7 items 89, 98,
118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 174, 175, 177, 189, 191, 209, 212, 213, 216, 219, 220, 221, 222, 223
and 224; §9, the rows O2 and O9. **And TZ-59b**, `CryptoTZ/TZ-59b-k2-unit.md` — §0 whole, §3.5 and Appendix D, whose
B-DEPLOY this TZ's B-ACCOUNT follows — with its report, whose unit this TZ updates; **TZ-58**,
`CryptoTZ/TZ-58-kalshi-host.md` — §3.5, B-KEY, whose key handover this TZ's follows.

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
touched; §0.6, the Kalshi host, reached as `kalshi-host`, read by KH and G-LOGINS before anything of this run is made
on it.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, to Kalshi's Trade API,
`https://external-api.kalshi.com/trade-api/v2`, every request signed — and nothing else:

- **by `research/tz63-km1-account.py`'s modes `keyid`, `account`, `fund` and `admin-delete`, signed by the admin key
  this run makes:** `GET /api_keys` — in `keyid`, under the Key ID the Boss sent, before it is written; **`POST
  /api_keys`, KM1's key alone** — name `km1-stockholm`, its public half, scopes `read` and `write::trade`, `subaccount`
  `1`; **`DELETE /api_keys/{id}`, of the admin key itself, and of KM1's key only where A5 or A6 reads FAIL** (§1.4);
  `GET /account/limits`; **`POST /account/api_usage_level/upgrade`, once, where the tier reads Basic**; `GET
  /portfolio/subaccounts/balances`; **`POST /portfolio/subaccounts`, once, where no numbered subaccount exists**; `GET
  /portfolio/subaccounts/netting`; `GET /portfolio/deposits`; `GET /portfolio/balance`, `/portfolio/fills` and
  `/portfolio/settlements` naming subaccount `0`; **`POST /portfolio/subaccounts/transfer`, one transfer** — from
  subaccount `0` to `1` on shard `0`, the credited sum of the Boss's deposits since 2026-11-30T00:00:00Z, its id written
  before it is sent and sent again only under that id (§1.6); `GET /portfolio/subaccounts/transfers`; **signed by KM1's
  key**, in `account` alone: `GET /portfolio/balance`, once naming subaccount `0` to be refused, and `GET
  /portfolio/subaccounts/balances`; **signed by K2's key**, in `admin-delete` alone: `GET /api_keys`;
- **by K2's new code, `engine/k2-bot.py` at Appendix B's SHA-256, its modes `host`, `logins`, `reprove`, `clear-stop`,
  `status`, `unit` and `serve`:** what TZ-59b authorized, each read of the account and the cancel of every order naming
  subaccount `0` (§1.5), and `reprove`'s reads — the same endpoints, each read once naming subaccount `0` and once
  naming none — and its cancel of every resting order of subaccount `0` at the drill's stop; **K2's orders, `serve`'s
  alone, as TZ-59b authorized them;** and K2's bot on **Telegram's Bot API** — `getMe`, `getUpdates`, `sendMessage` to
  the pinned chat.

**No order placed, amended or cancelled by this run's own code but K2's; no money moved but the one transfer and K2's
orders, fees and settlements; no key made, changed or deleted but the admin key and KM1's as above; no subaccount but
number 1; no target balance allocation, netting setting, exchange-index transfer or order group; no other venue.** From
the capture host: `git` and `gh` for the branch and the pull request; `ssh` and `scp` with the Kalshi host.

**Before `EXECUTE TZ-63`:** the Boss uploads this file into `CryptoTZ/` and `SYSTEM-MAP.md` into the root, in one
upload, and nothing else. **No deposit before the run:** a deposit while K2 runs stops it (map §7 item 216); his is asked
inside the run, at G-FUND, with K2 stopped (§1.6). **His hands-on steps sit inside the run, at the points that need them**
(map §7 item 132): **B-KEY** (§3.4) — he registers the admin key's public half in his Kalshi account, full access, and
sends its Key ID; **the deposit** (§3.5), when the Executor relays B-ACCOUNT's ask — `50` USDC, his own figure of
2026-11-30, on the network of his deposit of 2026-11-29; and **«Стоп»** (§3.5), when K2's bot asks, within 30 minutes. A
block the session's classifier refuses is one paste more, at its own point (§3).

**When: begun at any hour but from 03:00:00 to 07:30:00 UTC on any day, and from 07:30:00 to 10:30:00 UTC on a
Thursday** — the capture host's package manager in the morning (map §6, process supervision), and Kalshi's weekly
maintenance, a trading pause every Thursday 08:00 to 10:00 UTC in winter, with half an hour on each side (TZ-58 §0.0).
§0.0 reads the clock and, inside either window, begins nothing and owes no report. About an hour of the session's wall
clock beside the Boss's steps and the deposit's arrival (§6).

**What this TZ is.** **(a)** It reads, before anything is made, the Kalshi host's identity and every login it accepted
since its boot (map §7 items 212 and 220) and its sshd's methods from outside. **(b)** It makes on the host two keys —
the admin key and KM1's — and has the Boss register the admin key, full access. **(c)** With K2 running, the admin key
reads the account's usage tier and has Kalshi grant Advanced where it is Basic, makes subaccount 1, registers KM1's key
restricted to it — `read` and `write::trade` — and proves the restriction (G-ACCOUNT). **(d)** It stops K2, asks the
Boss's deposit, finds its credited sum as the excess of subaccount 0 over K2's own money by K2's own functions, and moves
it to subaccount 1 by one transfer (G-FUND). **(e)** It installs K2's new code — every read of the account and the cancel
of every order naming subaccount 0, and the mode `reprove`, nothing of K2's rule, money or reading changed — proves it
over K2's state by its own code, with the Boss's «Стоп» (G-REPROVE), and starts K2 again (G-HOLD, G-UNIT, G-LIVE).
**(f)** It deletes the admin key at Kalshi and from the host (G-ADMIN-GONE). One file new and one replaced on the
branch, Appendices A and B; B-ACCOUNT's script, Appendix C. **From then K2 trades as before and reads its own
subaccount alone, and subaccount 1 holds KM1's money for TZ-64's unit.**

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
ready = not (10800 <= s < 27000) and not (thu and 27000 <= s < 37800) and free >= 7795535636 and mem >= 115104000
print("ready=%d: second %d of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday %s); %d bytes free on /var/lib, 7795535636 needed; MemAvailable %d, 115104000 needed; at %d %s" % (ready, s, thu, free, mem, now, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOF2
```

**`ready=1` begins the run. `ready=0`, or a read that ends without its `ready=` line, begins nothing:** no directory is
made, nothing is written, committed or pushed and no report is written — this TZ has not executed (CANON hard rule 5) —
and the Executor gives the Boss the read's line as printed and, in one line, in Russian, the next instant to send
`EXECUTE TZ-63`: 07:30 UTC, or 10:30 UTC on a Thursday, where the clock stopped it, an hour later where memory or the
disk did. This is not BLOCKED and owes no report (contract §5). Then:

```
mkdir /root/tz63-work /root/tz63-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The readiness read is run again into `logs/00-ready.log`.
**From here every command's output goes to a log, one file per step, under the names §3's table fixes** — the capture
host's under `/root/tz63-work/logs/`, the Kalshi host's under its own `/root/tz63-work/logs/` until §3.6 copies them —
and nothing to the session's scratchpad; B-RECLAIM-OWN, §9, is the one exception (map §7 item 89).

Seven abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`, on the capture host.
- **`I0`** — `P /root/tz63-work/stage/research/tz63-km1-account.py`, the staged instrument, for §0 alone.
- **`I`** — `P /root/tz63-work/wt/research/tz63-km1-account.py`, the committed instrument, from §3.1 on.
- **`R`** — `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host`: a command on the Kalshi host,
  never asking for anything and never printing an error of its own, whose text would carry the host's address (§2 item
  6); its exit tells. **Every `R` is a new connection by the Executor's key.**
- **`L M NN`** — K2's new code's mode `M` on the Kalshi host, from the work tree's copy, into its log `NN`, with the
  session's tool timeout at its maximum, 600 s: `R 'cd /root/tz63-work/engine && { date -u +%FT%T.%NZ;
  /usr/bin/python3 -B /root/tz63-work/engine/k2-bot.py M; echo "exit=$?"; } >> /root/tz63-work/logs/NN.log 2>&1; tail
  -n 80 /root/tz63-work/logs/NN.log'`.
- **`LI M NN`** — the instrument's mode `M` on the Kalshi host the same way: `R 'cd /root/tz63-work/engine && { date -u
  +%FT%T.%NZ; /usr/bin/python3 -B /root/tz63-work/engine/tz63-km1-account.py M; echo "exit=$?"; } >>
  /root/tz63-work/logs/NN.log 2>&1; tail -n 80 /root/tz63-work/logs/NN.log'`. **Each one's paste**, where the
  classifier refuses it, is the quoted part alone, run by the Boss in a terminal on the Kalshi host — reached by `ssh
  kalshi-host` as root on the capture host — and the Executor then reads that log with `R 'tail -n 80
  /root/tz63-work/logs/NN.log'` and runs none of it again (map §7 item 144).
- **`S`** — the scratchpad directory the session's system prompt names (map §7 item 98).

Every mode of the instrument runs from `/root/tz63-work` on the capture host, or from `/root/tz63-work/engine` on the
Kalshi host — `main` asserts one of the two — and every mode of K2's new code from `/root/tz63-work/engine` or
`/root/k2-bot-svc` on the Kalshi host. **Every mode of either prints, on every exit, its peak memory and the hook's
refusals; the Kalshi-host modes their lookups and requests.**

### 0.1 The files, staged

Extract Appendices A and C from this TZ as the primary checkout carries it after contract §1's pull; build K2's new
code from `main`'s `engine/k2-bot.py` by Appendix B's 23 edits, in order, each one's old text found exactly once; and copy
beside it `main`'s own `engine/k2-bot.py` — the code B-ACCOUNT's `restore` starts again — and the two frozen files K2 and
the instrument load, from the same checkout, with this script, verbatim, its one argument the destination, its output
into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz63-work/stage <<'EOF2'
import hashlib, os, sys
REPO = "/root/btc-5m-twap"
SRC = REPO + "/CryptoTZ/TZ-63-km1-account.md"
DEST = sys.argv[1]
WANT = {"research/tz63-km1-account.py": "8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1",
        "b-account.sh": "33dc49d2ac9d905b40c43a00a2d36d5526c88c1c1664c2283e53e4ab8d512963"}
K2_MAIN = "128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c"
K2_NEW = "176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1"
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
assert sorted(edits) == list(range(1, 24)) and all(sorted(e) == ["new", "old"] for e in edits.values()), sorted(edits)
with open(os.path.join(REPO, "engine/k2-bot.py"), "rb") as fh:
    main_k2 = fh.read()
assert hashlib.sha256(main_k2).hexdigest() == K2_MAIN, "main's engine/k2-bot.py"
text = main_k2.decode("utf-8")
for n in sorted(edits):
    assert text.count(edits[n]["old"]) == 1, "edit %d: its old text occurs %d times" % (n, text.count(edits[n]["old"]))
    text = text.replace(edits[n]["old"], edits[n]["new"])
out = {"research/tz63-km1-account.py": files["research/tz63-km1-account.py"],
       "engine/tz63-km1-account.py": files["research/tz63-km1-account.py"],
       "b-account.sh": files["b-account.sh"], "engine/k2-bot.py": text.encode("utf-8"), "engine/k2-bot-main.py": main_k2}
want = dict(WANT, **{"engine/tz63-km1-account.py": WANT["research/tz63-km1-account.py"], "engine/k2-bot.py": K2_NEW,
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
| `research/tz63-km1-account.py` and its copy `engine/tz63-km1-account.py` | 1,798 | 96,792 | `8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1` |
| `engine/k2-bot.py`, `main`'s by Appendix B's 23 edits | 2,986 | 157,215 | `176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1` |
| `engine/k2-bot-main.py`, `main`'s `engine/k2-bot.py` | 2,777 | 143,294 | `128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c` |
| `b-account.sh` | 176 | 8,466 | `33dc49d2ac9d905b40c43a00a2d36d5526c88c1c1664c2283e53e4ab8d512963` |
| `engine/tz56-k0-favourite.py`, from `research/` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `engine/tz58-kalshi-host.py`, from `research/` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |

Seven files, `738,008` bytes. A failed assert or another hash is BLOCKED. The staged instrument runs §0.2's
`fingerprint`, §0.5's `number` and `refs` and §0.6's `methods`; the staged `engine/` and `b-account.sh` are what §0.6
sends to the Kalshi host.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log` (`mode_fingerprint`), performs contract §1 steps 3 and 4 inside the
instrument and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-11-30-b`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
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
command -v ssh scp git gh
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-rewardbook /root/btc-forensics
find /var/lib/btc-rewardbook -name '*.stream.jsonl.gz' -printf '%s\n' | awk '{s += $1} END {print s + 0}'
find /root/btc-forensics -type f | wc -l
test -e /root/.ssh/kalshi-host; echo "/root/.ssh/kalshi-host exit=$?"
grep -c '^Host kalshi-host$' /root/.ssh/config
test -e /root/tz62-work; echo "/root/tz62-work exit=$?"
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
- **Memory gate** — `MemAvailable` at least `115,104,000` bytes; a read below it is read again 60 s later, five reads at
  most, the first at or above it passing (§0.4; map §7 item 137).
- **Disk gate** — `avail` at least `7,795,535,636` bytes (§0.4).

These are eight checks — H2 two — and any one failing is BLOCKED. **The rest is printed and carries no threshold:** the
six units this TZ leaves alone, whose states §3.6 prints again; `telemetry-watch.service`'s state, on which map §6's
headroom is conditional; the reward book's store and the forensic store, and **the margin** — `avail` and the reward
book's stream files, the `find`'s sum, less `7,300,000,000` and `445,535,636` (map §7 items 175 and 214); **TZ-62's work
tree**, `/root/tz62-work`, which §3.3 reclaims where it stands; the worktrees, which map §3 registers as the primary
checkout and `/root/btc-recorder-svc` (map §7 item 221); and the listing of the directory that holds the session's own
(map §7 item 150).

### 0.4 Resource floors, in exact bytes

**The capture host's disk: `7,795,535,636` bytes available on `/var/lib`, at §0.0 and §0.3** — the reward book's
`STREAM_FLOOR`, `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190), plus `PEAK`, `445,535,636`, the most
its store holds between two runs of its archive (map §6, disk floors and caps), plus `50,000,000`, this session's writes
there at most: the worktree — `main`'s `227` files of `21,823,276` bytes at `78bff89`, counted by the Architect with
`git ls-tree -r -l` on 2026-11-30, with this file and the map's change, under `22,600,000`; the stage, `738,008`
bytes, §0.1's seven files; the Kalshi host's logs as copied, under `5,000,000`; and the forensic copies of TZ-62's tree,
where it stands, under `5,000,000`. **The Kalshi host's disk: `2,247,483,648` bytes available on `/`** at the start of
every Kalshi-host mode of K2's and of the instrument that reads the venue or makes a key (`DISK_FLOOR` in each file):
journald's `SystemKeepFree`, `2,147,483,648`, under which the journal writes nothing (TZ-58 §1.4), and `100,000,000` of
the modes' own; map §6 records `16,658,993,152` bytes of `/` available at TZ-59b's reads.

**Memory.** **The capture host: `MemAvailable` at least `115,104,000` bytes at §0.0 and §0.3** — twice
`⌈48,000,000 × 1.199⌉ = 57,552,000`, a bound above every peak of the code this run runs there in the Architect's runs
under Python 3.12.3 on 2026-11-30 — the instrument's `selftest` `47,058,944`, K2's new code's `selftest`
`45,957,120` — at the ratio TZ-37 measured between a host's peak and the Architect's for one code (map §6, memory; §7 item
156). **The Kalshi host: at least `230,208,000` bytes at the start of K2's `reprove` and `serve`** (`MEM_FLOOR` in K2's
code; `floors`) **and `115,104,000` at the start of the instrument's `keygen`, `account`, `fund` and
`admin-delete`** (`MEM_FLOOR` in the instrument, twice `⌈48,000,000 × 1.199⌉`); map §6 records `602,157,056` to
`633,958,400` bytes available across TZ-59b's reads, with K2 running. A read below a floor is read again every 60 s,
five reads at most, the first at or above it passing and five below it BLOCKING (map §7 item 137). Every mode on the
capture host runs under `nice -n 19`: it has one processor.

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (`mode_number`): **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-63-km1-account.md` and no other file whose name begins with `TZ-63-`, and `CryptoReports/` none (CANON hard
rule 2; map §7 item 127); `NUMBER PASS - 2 of 2`, or BLOCKED. Then `I0 refs`, into `logs/05-refs.log` (`mode_refs`):
`HEAD` and `refs/heads/main`, and every other ref counted by kind, never every tag (map §7 item 177); **BLOCKED** where
`refs/heads/tz-63-km1-account` exists. The Architect read 296 ref lines at 05:50 UTC on 2026-11-30 (map §1); the upload
of this file and the map adds a commit and the reward book's archive a tag every three hours: a kind whose count differs
is named, not BLOCKING. Both modes run again in §3.1.

### 0.6 The Kalshi host — its access, its identity, its logins, and the copy

**Access, as TZ-59b left it.** Into `logs/06-access.log`:

```
R true; echo "exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh -G -T kalshi-host | grep -E '^(user|hostkeyalias|identityfile|identitiesonly|serveraliveinterval) '
ssh-keygen -lF kalshi-host
R 'hostname -s; id -un; test -e /root/tz63-work; echo "work tree exit=$?"; test -e /etc/kalshi-bot/admin; echo "admin key exit=$?"; test -e /etc/kalshi-bot/km1; echo "km1 key exit=$?"; test -e /var/lib/k2-bot/stop.json; echo "K2 stop record exit=$?"; systemctl is-active k2-bot.service; echo "K2 unit exit=$?"; sha256sum /root/k2-bot-svc/k2-bot.py'
```

**`R true` must print `exit=0`; the Executor's key's fingerprint `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`;
the pinned keys exactly one `ED25519` key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types
beside it allowed; and the last read `root`, `work tree exit=1`, `admin key exit=1` and `km1 key exit=1`.** K2's stop
record, its unit's state and its code's SHA-256 are printed — expected `1`, `active` and `128f337c…` — and carry no
threshold here: B-ACCOUNT's G-K2 reads them (§3.5). Anything else is BLOCKED (map §6, Kalshi host identity; §7 item
211). **The copy**, into `logs/07-copy.log`:

```
R 'mkdir /root/tz63-work /root/tz63-work/logs; echo "exit=$?"'
scp -q -r -o BatchMode=yes -o LogLevel=QUIET /root/tz63-work/stage/engine kalshi-host:/root/tz63-work/engine; echo "scp exit=$?"
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz63-work/stage/b-account.sh kalshi-host:/root/tz63-work/b-account.sh; echo "scp exit=$?"
R 'cd /root/tz63-work && sha256sum engine/tz63-km1-account.py engine/k2-bot.py engine/k2-bot-main.py engine/tz56-k0-favourite.py engine/tz58-kalshi-host.py b-account.sh && wc -lc engine/tz63-km1-account.py engine/k2-bot.py b-account.sh'
```

`exit=0`, both `scp exit=0`, and §0.1's lines, bytes and SHA-256 for the six files — anything else is BLOCKED.

**KH — the host's identity:** `L host 40-host` (K2's `mode_host`, `kh_checks`, `assert_kalshi_host`, unchanged by
Appendix B): **KH1** Ubuntu 24.04, **KH2** Python 3.12, **KH3** neither `/var/lib/btc-recorder` nor `/root/btc-5m-twap`
present, **KH4** neither the live host's first label `vs-2348` nor its `ED25519` host key, **KH5** the Kalshi host's own
`ED25519` host key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, and `/etc/kalshi-bot/` present. `KH PASS: 5
of 5` and `exit=0`, or BLOCKED.

**G-LOGINS — map §7 items 212 and 220, before any key is made:** `L logins 41-logins` (K2's `mode_logins`, unchanged by
Appendix B, as TZ-59b ran it): **L1** the journal holds this boot from its first minute; **L2** every acceptance root's
from the capture host's address — by the Executor's key, or by root's password before 23:42:00 UTC on 2026-11-28 — but
the Boss's own login by password at 15:07:03 UTC on 2026-11-28, admitted by its second; **L3** wtmp read and every
session of this boot the capture host's, a console's or the Boss's login's own; **L4** root's one authorized key the
Executor's; **L5** no other account holds a key. **`G-LOGINS PASS: 5 of 5`, `exit=0`, goes on. `exit=4` is BLOCKED, and the
run goes to §3.6's copy and §9 at once — nothing made** — and **the report's §6 tells the Boss, first in its verdict,
which acceptance or session failed, by its instant and place, to delete the key `k1-stockholm` in his Kalshi account at
once** — the account holds his money and the key can trade it (map §7 item 212). Any other end of `logins` is BLOCKED and
says nothing of the logins.

**G-SSH from outside**, into `logs/08-methods.log`: `{ date -u +%FT%T.%NZ; I0 methods after; echo "exit=$?"; } >>
/root/tz63-work/logs/08-methods.log 2>&1` (`mode_methods`): `publickey` alone is PASS, `exit=0`; anything else `exit=4`,
BLOCKED — the host takes passwords again.

---

## 1. Why this TZ exists, and what it decides

Line numbers in this section are K2's new code's, `engine/k2-bot.py` at Appendix B's SHA-256, unless named otherwise.

### 1.1 What stops K2 — and why O9's plan did not hold

KM0 read EARN on the maker's side (TZ-62), and map §9 O9 put KM1's resting bids on the Kalshi host beside K2, **on
markets K2 does not hold, so that the venue's positions K2 reads stay K2's alone** (map §7 item 223). **That kept apart
the positions and nothing else.** K2 takes every fill and settlement the venue lists as its own or stops: `ingest` raises
`Stop("FOREIGN", "a fill on %s by an order not the unit's")` for a fill no order of its own made, and `Stop("FOREIGN", "a
settlement of %s, not a market of the unit's")` for a settlement of a market not its own; and `ledger_cycle` stops it
`UNRECONCILED` where the balance on shard `0` stands apart from its money three reads running, a minute apart (map §7
item 216). **And Kalshi lists every subaccount's records where none is named** — `GET /portfolio/fills`, `GET
/portfolio/settlements` and `GET /portfolio/orders` "If omitted, defaults to all subaccounts", and `DELETE
/portfolio/events/orders` cancels resting orders "from any subaccount" where it names none; `GET /portfolio/balance` and
`GET /portfolio/positions` default to subaccount `0` [Kalshi's TypeScript SDK 3.38.0, `docs/PortfolioApi.md` and
`docs/OrdersApi.md`, read by the Architect on 2026-11-30; not measured]. **So KM1's first fill would stop K2 on any
market, its first settlement the same, the Boss's deposit for it within three minutes, and K2's «Стоп» would cancel
KM1's bids.** The defect is the Architect's, in O9 and item 223, found writing this TZ; the class is closed by §1.2 and
by every read naming its subaccount (map §7 item 224).

### 1.2 The route: a subaccount of KM1's own

**Kalshi's subaccounts** [the same SDK, and its `getting_started/subaccounts` page, read 2026-11-30; not measured]:
subaccount `0` is the account's primary, `1` to `63` numbered ones; cash moves between them by `POST
/portfolio/subaccounts/transfer`, in cents, idempotent on a client's id — a second send of one id answers `409` — and
"never leaves the account"; a subaccount's balance is local to an exchange index; **an API key may be restricted to one
subaccount**: it "can read and trade" there, "cannot transfer funds between sub-accounts, or create sub-accounts", nor
manage keys, and a request naming another subaccount is rejected; self-trade prevention runs across all subaccounts.
**So KM1 gets subaccount 1** — its money, fills, positions, settlements and resting orders there alone — **and a key
restricted to it**, and **K2 names subaccount 0** on every read of the account and on its cancel of every order (§1.5).
KM1's records are then never K2's, and K2's «Стоп» never cancels KM1's bids, nor KM1's its.

**Discarded:** KM1 on K2's account with K2 changed to tell KM1's records apart — a coupling of two units' ledgers, the
balance shared, a settlement of a market both hold split between them; and KM1 on another shard of the same
subaccount — shards `1` to `3` hold combos, crypto and commodities, and three sports alone, not the markets KM0 measured,
and K2 would still read KM1's fills.

### 1.3 What the route takes

1. **Advanced, not Basic.** `POST /portfolio/subaccounts` "is available to all users on the Advanced API tier and above;
   on the Basic tier it returns 403 with code `subaccount_creation_requires_advanced_api_usage_level`"; the account's
   tier read `basic` (TZ-58 report; map §6). **Kalshi grants Advanced by one request**, `POST
   /account/api_usage_level/upgrade` — "a permanent Advanced API usage-level grant … Criteria: at least 1 of the user's
   last 100 Predictions orders was created via API", `201` granted, `403` where none was — and K2's every order since
   2026-11-29 came through the API [the same SDK, `docs/AccountApi.md`, and Kalshi's page Upgrade Account API Usage
   Level, read 2026-11-30; not measured]. Advanced changes no rule of K2's: K2 paces itself at most ten requests a
   second and its balance once a second whatever its tier allows.
2. **The broad `write` scope.** Making a subaccount, making a key — `POST /api_keys` answers `403` "where the calling
   API key lacks the `write` scope" — and moving cash need it; `k1-stockholm` holds `read` and `write::trade` (map §6,
   Kalshi host). **So a second key, the admin key `km1-admin`, is born on the host** by this run's `keygen`, its private
   half `0600` and never printed, its public half registered by the Boss with full access (B-KEY, §3.4), **read at
   Kalshi before its Key ID is written** — G-KEYID, §3.4: a parent scope grants its children and a child never its
   parent, so `write::trade` and `write::transfer` together are not `write`, and Kalshi's documentation does not say
   which scopes its web form gives a pasted key [its pages API Keys and Create API Key, read 2026-11-30] — **used by
   this run's `keyid`, `account`, `fund` and `admin-delete` alone, and deleted by this run at its end** (§1.8). No scope
   of any key withdraws money (map §6, Kalshi's Trade API for keys and orders).

### 1.4 KM1's key

**Born on the host beside the admin key** by `keygen` — `/etc/kalshi-bot/km1/ed25519.key` and `ed25519.pub`, `0600`, its
directory `0700` — **and registered by the admin key**, `POST /api_keys` with its public half, name `km1-stockholm`,
scopes `read` and `write::trade`, and `subaccount` `1` [`CreateApiKeyRequest.subaccount`: "restricts the API key to a
single sub-account … that you own. A restricted key may only read and trade on that sub-account"]; its Key ID into
`/etc/kalshi-bot/km1/key-id` by exclusive create. **G-ACCOUNT proves the restriction from both sides:** the account's
keys list it with `subaccount` `1` and those two scopes alone (A5), and KM1's key reads its own balance and the balances
of subaccount 1 alone, while a read of it naming subaccount `0` is refused (A6). **Where A5 or A6 reads FAIL, `account`
deletes KM1's key at Kalshi by the admin key at once** — a key that is not what it was made to be is never kept (map §7
item 191). TZ-64's unit trades with this key and no other.

### 1.5 K2's new code — 23 edits, its rule untouched

**Appendix B's 23 edits to `main`'s `engine/k2-bot.py`**, each old text found once (§0.1): the constant `SUB = 0`, the
account's primary subaccount, K2's (edit 4); **`subaccount` `SUB` named on every read of the account** — the unit's
balance, fills, settlements, positions and order lookups (edits 6 to 10) and G-READY's balance, resting orders and
positions (edits 12 to 14) — **and on the cancel of every order and its read of the resting orders gone** (edit 11);
**the mode `reprove`** (edits 1, 5, 15, 22 and 23); the self-test's stand-in serving subaccounts as Kalshi does — every
subaccount's fills, settlements and orders where none is named, the balance and positions of subaccount 0, the cancel of
one subaccount's orders where one is named (edits 16 to 18) — and its checks (edits 19 to 21); and the file's own words
(edits 2 and 3). **Nothing of K2's rule, money or reading changes:** the market, its window, its favourite, the series,
one position a key, `order_body` — K2's orders go where TZ-59b's prove sent them, unnamed, the primary — the ceiling,
the reconciliation and its tolerance, the size, the units, K0's test and its checks, Telegram and every stop are TZ-59
§1's, word for word (map §7 item 222: a rule under measurement is never changed; an engineering defect of a running unit
is fixed by a TZ at once).

**G-REPROVE** (`reprove_flow`, `mode_reprove`) **proves this code over K2's own state** before it serves it — TZ-59b's
`prove` begins a state and cannot run over one (`assert not os.path.exists(paths.state)`), and `serve` asserts a prove
of its own code (`proved(paths, code_sha())`). **Q1 to Q6:** the exchange trading; this key listed, `read` and
`write::trade`, bound to no other subaccount; K2's state, its start and `B0`; **a prove of an earlier code of K2's read
PASS** — TZ-59b's `prove-1.json`, which proved the order path this code keeps; no stop record; the bot answering.
**G-READS:** the fills, settlements, positions, resting orders and the balance on shard 0, each read naming subaccount 0
and read naming none — **equal**, as they must be while no other subaccount has traded; a read that does not read, or
two that differ, is FAIL. **G-LEDGER:** the venue's records ingested by K2's own reads — none foreign — every order of
K2's confirmed, and the balance on shard 0 reconciled with K2's money by `recon_reading`, at most `READS` reads.
**G-STOP:** the drill — each ask of the Boss printed to the log before it is sent (map §7 item 221) — his «Стоп» within
30 minutes, every resting order of subaccount 0 cancelled, `204`, and read gone, the stop record written. Its record
is `prove-N.json`, the code's SHA-256 in it, so that `serve` starts on it.

**The self-test reads it all on literals and its stand-in: `SELFTEST PASS: 100 checks`** — TZ-59b's 94, every one kept,
and six more: KM1's fill, settlement, resting order and balance on subaccount 1 leave K2 running; a read naming no
subaccount lists KM1's fill — the stand-in serves what Kalshi serves; «Стоп» cancels K2's own subaccount's orders alone;
G-REPROVE's reads FAIL while another subaccount has traded, and no drill is asked; G-REPROVE PASS over the unit's state
after a prove of an earlier code; and its drill's stop record. **The defect put back fails it** (map §7 items 189 and
219): the Architect ran Appendix B less edit 7, the fills read naming no subaccount, and the self-test failed at "KM1's
fill, settlement, resting order and balance on subaccount 1 leave K2 running"; less edit 8, the settlements read, at the
same check; less edit 11, the cancel, at "«Стоп» cancels its own subaccount's orders alone" — each under Python 3.12.3 on
2026-11-30. On the new code: `SELFTEST PASS: 100 checks`, peak `45,957,120` bytes, `212` s of wall clock.

### 1.6 The deposit — asked inside the run, with K2 stopped

**SINCE = 2026-11-30T00:00:00Z, `1795996800`.** The Boss's deposits of 2026-11-29 — `51` USDC, and TZ-58's `5.50` USD
before them — are in K2's `B0`, `51` USD on shard `0` at TZ-59b's G-READY (map §7 item 216); **a deposit created since is
KM1's.** **B-ACCOUNT stops K2 before it asks** (§3.5), so K2 neither stops on the deposit nor trades while it lands, and
`fund`:

1. **reads Kalshi's deposit records**, `GET /portfolio/deposits` — each `id`, `status` (`applied` "means funds are
   reflected in balance"), `type`, `amount_cents`, `fee_cents`, `created_ts`, `finalized_ts` [SDK 3.38.0,
   `docs/Deposit.md`; not measured] — every `30` s for at most three hours, and **prints `ASK the Boss: deposit now` at
   its first read with none applied since SINCE**, the line the Executor relays (§3.5);
2. **finds the credited sum as the excess of subaccount 0 over K2's own money** — on shard `0`, read naming subaccount 0,
   less `B0` from K2's `state.json` and K2's fills' cost and fees plus its settlements' revenue since its start, each
   read naming subaccount 0, **by K2's own `fill_row`, `settle_row`, `ledger` and `recon_reading`**, loaded by name from
   K2's new code at its SHA-256, K2's records read twice and equal around the balance. **Kalshi's deposit record carries
   both an amount and a fee and names neither as the credit**, so both readings are candidates — the amounts, and the
   amounts less the fees — and the one nearest the excess is the credited sum **where K2's own reconciliation reads
   subaccount 0 less it reconciled**, within its own tolerance, `0.01` USD and a centicent a record; neither, or two as
   near, is no match and `fund` reads again. **Where the deposit records do not read two reads running, the excess itself
   is the credited sum** — rounded to the cent, at least `10` USD, Kalshi's least deposit, the same at two reads 30 s
   apart, and reconciling as above (map §7 item 191: what the run does where the venue refuses a step);
3. **prints `DEPOSIT on shard N`** where the balance of another shard of subaccount 0 holds a candidate — the line the
   Executor relays, so that the Boss moves it to Default in Kalshi's Exchange Indexes settings (TZ-59b §1.3) — and reads
   on;
4. **moves the credited sum to subaccount 1 on shard 0 by one transfer**, `exchange_index` `0`, its client id — a new
   UUID — written to `fund/transfer-id` by exclusive create before it is sent; an answer lost is sent again under the
   same id, at most three sends, and `409` — "retrying with the same value returns 409" — reads as applied;
5. **reads until subaccount 1 holds the sum on shard 0 and K2's money reconciles on subaccount 0**, at most `READS`
   reads, and the transfer listed once among the account's transfers.

**A deposit made before the run** — against the ask of 2026-11-30 — **stops K2 `UNRECONCILED` within three minutes**;
G-K2 admits that stop record alone (§3.5), `fund` moves the deposit the same way, and B-ACCOUNT clears that record only
after `fund` has read K2's money reconciled. **KM1's ceiling is the Boss's, `50` USD** (his message of 2026-11-30):
TZ-64's unit never lets its money out and not back, with every resting bid at its most, pass the smaller of `50` USD and
subaccount 1's balance at its start.

### 1.7 K2's pause, and its restore

**K2 is stopped from B-ACCOUNT's step 3 to G-UNIT** — about 15 minutes of the run's own beside the deposit's arrival,
typically within 30 minutes (map §6, Kalshi's Trade API for K2), and the drill's wait; its positions are held at the
venue and settle there, and K2's next ledger cycle reads their settlements. **A FAIL after K2 stopped starts it again on
the code it ran before this run** — B-ACCOUNT's `restore`: `main`'s `engine/k2-bot.py`, `128f337c…`, the drill's stop
record cleared where one stands and any other kept, `enable --now`. That code reads every subaccount, and finds no
record of subaccount 1's until KM1 trades, which only TZ-64 makes; a deposit still on subaccount 0 stops it `UNRECONCILED`,
as it should. **A FAIL before K2 stopped leaves it running.**

### 1.8 The admin key's end

**`admin-delete`**, G-ADMIN-GONE: **D1** `DELETE /api_keys/{its own id}`, signed by itself, `204` — or `401` or `404`,
the key gone already; **D2** a request signed by it refused, `401`, at most `READS` reads; **D3** the account's keys as
K2's key lists them — K2's and KM1's as made, and no key of the admin key's id or of its name; **D4** its three files
removed from the host — **whatever Kalshi answered**: without its private half the key signs nothing. **It runs after
G-UNIT, with K2 running, on every FAIL of B-ACCOUNT where the admin key's Key ID was written, and in §3.6 where the run
ended with that Key ID written and B-ACCOUNT never reaching its own** — so that the admin key never outlives the run.
**Its FAIL leaves K2 running:** it judges the account, not the unit; where its D1 or D2 does not read PASS, the key may
stand at Kalshi, and the report's §6 has the Boss delete `km1-admin` in his Kalshi account (§8).

### 1.9 What does not change, and one decision for TZ-64

**Not changed:** K2's rule, money, ceiling, size, reading and stops, its unit file, Telegram and its bot's token and chat
(§1.5); K2's key `k1-stockholm` and its files; the Kalshi host's access, journal, swap and sshd. **Decided now, for
TZ-64:** item 223's "on markets K2 does not hold" is dropped — its reason, the venue's positions K2 reads kept K2's
alone, is met by the subaccount, and keeping it would have KM1 read K2's records, a coupling between two units that can
stop either; the Boss's exposure to one outcome through both units is two positions of `0.10` contract.

### 1.10 What a PASS establishes, and what it does not

**It establishes** that the host took no foreign login before any key of this run was made; that subaccount 1 exists,
funded with the Boss's deposit as Kalshi credited it, and KM1's key is restricted to it; that the admin key is gone from
Kalshi and from the host; that K2 runs its new code — every read naming subaccount 0 — proved over its own state by its
own code, its money reconciled after the move, and trades as before. **It does not establish that KM1 earns, nor that
its quotes fill:** that is TZ-64's unit and its own reading, fixed before its first fill.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz63-km1-account.py`, new, byte for byte Appendix A's, and `engine/k2-bot.py`, `main`'s with Appendix B's 23
   edits — on branch `tz-63-km1-account`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-63-km1-account-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates:** the branch and its pull request; **at Kalshi, the account's Advanced grant where it is
Basic, subaccount 1, KM1's key, the admin key's deletion and one transfer** (the header's authorization). No Release: the
run's records are logs, quoted in the report and kept in the forensic store (§9), and the venue keeps the account's own;
TZ-64 and K2's official reading read them again from the venue.

**The capture host.** *Written:* `/root/tz63-work/**` — logs, the stage, the branch worktree, the self-tests' trees and
`kh/`, the Kalshi host's logs as copied — removed by §9; copies into `/root/btc-forensics/` by `reclaim`'s exclusive
create alone (§3.3, §9); **`/root/tz62-work`, read by `reclaim` and removed, where TZ-62's run left it**; earlier session
directories under `/tmp/` by B-RECLAIM-SCRATCH (§3.3); K2's self-test's temporary tree `/tmp/k2-selftest-<pid>` and the
instrument's `/tmp/tz63-selftest-<pid>`, each made and removed by itself (§3.2). *Read:* the primary checkout and
`origin`'s refs; §0.3's reads; the directory that holds the session's own; root's SSH files of the access, by `ssh`,
`ssh -G` and `ssh-keygen`. **No unit of the capture host is started, stopped, signalled, enabled, disabled or edited, no
store of it is opened, and no line of either host's access is changed.**

**The Kalshi host.** *Written, and removed by §9:* `/root/tz63-work/**`. *Written by this run and removed by it:*
**`/etc/kalshi-bot/admin/`**, `0700`, holding `ed25519.key`, `ed25519.pub` and `key-id`, each `0600` by exclusive
create — by `keygen` and `keyid`, removed by `admin-delete` (§1.8), or by §9 where the run blocked before its Key ID was
written. *Written, and kept — KM1's:* **`/etc/kalshi-bot/km1/`**, `0700`, holding `ed25519.key` and `ed25519.pub` by
`keygen` and `key-id` by `account`, each `0600` by exclusive create, never rewritten. *Replaced, and kept — K2's:*
**`/root/k2-bot-svc/k2-bot.py`**, `0600`, by B-ACCOUNT's `install`, or by its `restore` back to `main`'s; the other three
files of `/root/k2-bot-svc/` and `/etc/systemd/system/k2-bot.service` read, never written. *Written by K2's own modes
alone, and kept:* **`/var/lib/k2-bot/`** — `prove-N.json` by `reprove`, `state.json`, the journal, `stops/`, and
`stop.json` while a stop stands — as TZ-59b's unit writes them; **`fund` reads its `state.json` alone, never writes
it.** **The shell reads of K2's tree, and no others:** §0.6's — whether `stop.json` exists, the unit's state and the
SHA-256 of `/root/k2-bot-svc/k2-bot.py`; B-ACCOUNT's — the SHA-256 of `/root/k2-bot-svc/`'s four files, `cmp` of its unit
file, whether `state.json` and `prove-1.json` exist, the `reason` of `stop.json`, the `scans` of `state.json` and the last
lines of `service.log`; and §3.6's listing of `/etc/kalshi-bot` and `/etc/kalshi-bot/km1` — names, modes and sizes.
*Units:* `k2-bot.service` disabled and stopped, started, enabled by B-ACCOUNT, and the transient
`tz63-account.service` that runs it (§3.5), gone when it ends; no other unit started, stopped, enabled, disabled or
edited. *Read:* `/proc`, `/etc/os-release`, the SSH host keys' public halves, `/etc/passwd` and each account's
`authorized_keys` by fingerprint, the journal by `journalctl -b`, wtmp by `last`; `/etc/kalshi-bot/` — K2's private key by
K2's signing modes and by `admin-delete` alone, the admin key by `keyid`, `account`, `fund` and `admin-delete`, KM1's by
`account` and `keygen` — never printed, hashed or copied. *Written and removed by itself:* each self-test's temporary tree.
**On either host the null device, `/dev/null`, is opened by `subprocess` for a child's discarded stream** — a sink.

**Prohibited, each absolutely:**

1. No committed file is modified but `engine/k2-bot.py` on the branch; every other `frozen` row of map §0 is
   byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written** on either host — the stores of
   map §3's table, `/var/lib/adv3-bot`, `/etc/adv3-bot`, `/var/lib/liq-guard`, `/etc/liq-guard`, `/var/lib/l1-bot` and
   `/etc/l1-bot`; **K2's tree only as the Kalshi host's list above says** — both files' hooks refuse every other open
   and listing there; **only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.6's repeat of them read those roots** —
   and **the live host in Sofia is not reached.**
3. **Kalshi requests:** from the Kalshi host alone, over IPv4 alone, `https://external-api.kalshi.com/trade-api/v2`,
   every request with `User-Agent` `btc-5m-twap-tz63` from the instrument and `btc-5m-twap-k2` from K2's code, `Accept:
   application/json`, `Accept-Encoding: gzip`, `Content-Type: application/json` where it has a body, and
   `KALSHI-ACCESS-KEY`, `KALSHI-ACCESS-TIMESTAMP` and `KALSHI-ACCESS-SIGNATURE` — TZ-58's `Kalshi.call` — and only the
   requests the header's authorization names, by the modes it names.
4. **Telegram:** from the Kalshi host, `https://api.telegram.org`, by K2's bot's token in the request's path alone —
   `getMe`, `getUpdates` and `sendMessage` to the pinned chat, by K2's modes alone. **No other request of either host's
   to any other host but GitHub's from the capture host, and no Polymarket key, wallet or other venue touched.** These
   bind every request of the session, the Executor's own included.
5. **No process** on the Kalshi host but the two files' modes, `journalctl` and `last` in `logins`, `systemctl` in K2's
   `unit` and in `fund`'s read of K2's unit's state, K2's self-test's stand-ins of the three — scripts in its own
   temporary tree, run by `/bin/sh` — B-ACCOUNT's own commands and the shell's commands §0.6, §3 and §9 run there; on
   the capture host the instrument's `git`, `ssh` and `stat`, K2's self-test's stand-ins, and the shell's commands §0,
   §3 and §9 name.
6. **Prints**, binding the Executor's own reads — no file of either work tree printed but by a command this TZ names (map
   §7 item 118): **no address of either host**; `ssh` and `scp` run with `LogLevel=QUIET`. **No private key, no bot
   token, no chat id**, by any command; **every Key ID, deposit id, transfer id and order id by its first eight
   characters** (`mask`, `masked`); every refusal of Kalshi's in its own words, each UUID and long hexadecimal string
   masked (`said`; map §7 item 191). **Printed:** the admin key's public half, for the Boss to register — a public key;
   both keys' public DER SHA-256; the account's tier and grants, its subaccounts and their balances, the netting
   settings, the deposits' amounts, fees, statuses and instants, the transfer's amount, K2's `B0`, money and the excess;
   K2's reads' counts. **No line of K2's `orders.jsonl` and no journal line is printed** but by K2's `status` and
   `unit` modes, which print counts.
7. Nothing is pushed to `main` except the report of item 2; no dataset, archive or binary enters git history.
8. **No key is made before G-LOGINS and G-SSH read PASS; no subaccount, key or transfer before G-ACCOUNT's own reads;
   no money moves but the one transfer and K2's orders, their fees and Kalshi's settlements; no step of this TZ funds a
   shard, moves money between shards or accepts any terms.** The Boss's deposit is his, made when B-ACCOUNT asks; a
   transfer between shards, where one is needed, is his, in Kalshi's app (§1.6 item 3).

---

## 3. The work, in this order

Every command's output goes to its log, one file per step under the names below, and is quoted in the report; a step run
again appends to its own log under a `date -u` line. **After a BLOCK, §3.6's `admin-delete` — where its condition holds
— and its copy run where the Kalshi host is reachable and holds its work tree, then §9 — before §3.1 with `I0` in place
of `I` and B-RECLAIM-OWN without its `worktree remove`.** **B-ACCOUNT's FAIL after K2 stopped restores K2 itself** (§1.7), and deletes the admin key where its Key ID was
written (§1.8).

| step | the capture host's logs | the Kalshi host's logs |
|---|---|---|
| §0.0 to §0.5 | `00-ready.log`, `01-stage.log`, `02-fingerprint.log`, `03-host-gate.log`, `05-number.log`, `05-refs.log` | — |
| §0.6 | `06-access.log`, `07-copy.log`, `08-methods.log` | `40-host.log`, `41-logins.log` |
| §3.1 | `10-number.log`, `10-refs.log`, `11-worktree.log`, `12-fingerprint.log`, `13-push.log`, `14-pr.log` | — |
| §3.2 | `20-selftest.log`, `21-unit-selftest.log` | `50-selftest.log`, `51-unit-selftest.log` |
| §3.3 | `30-scratch.log`, `32-reclaim-scratch.log`, `33-reclaim-earlier.log` | — |
| §3.4 | `35-key-handover.log` | `55-keygen.log`, `56-keyid.log` |
| §3.5 | `36-account-start.log` | `60-account.log` |
| §3.6 | `80-kh-copy.log`, `90-closing.log`, `99-selfcheck.log` | `70-status.log`, `71-unit.log`, `72-host-after.log`, and `57-admin-delete.log` where it runs |

**Where the session's permission classifier refuses a command of a block named B-… or of a step on the Kalshi host**,
the Executor tries it once and hands the Boss its paste, unchanged, once, in plain words (CANON hard rule 14; map §6,
sandbox limit — destructive actions; §7 items 124, 138 and 144): every paste is one command line, every step after the
first gated on the one before it, its output appended to its log under a `date -u` line, so that the Executor verifies
it from that log and runs none of it again. **A block handed to the Boss holds back only the steps that read what it
changes** (map §7 item 140).

### 3.1 The branch and its files

```
I0 number >> /root/tz63-work/logs/10-number.log 2>&1; I0 refs >> /root/tz63-work/logs/10-refs.log 2>&1
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-63-km1-account /root/tz63-work/wt origin/main
install -m 0644 /root/tz63-work/stage/research/tz63-km1-account.py /root/tz63-work/wt/research/tz63-km1-account.py
install -m 0644 /root/tz63-work/stage/engine/k2-bot.py /root/tz63-work/wt/engine/k2-bot.py
sha256sum /root/tz63-work/wt/research/tz63-km1-account.py /root/tz63-work/wt/engine/k2-bot.py
git -C /root/tz63-work/wt add -N research/tz63-km1-account.py
git -C /root/tz63-work/wt diff --stat origin/main
```

into `logs/11-worktree.log` — the two SHA-256 §0.1's, and `diff --stat` naming those two files alone — the new one
marked intent-to-add first, since `diff` names no untracked file — or BLOCKED; then
`I fingerprint` into `logs/12-fingerprint.log`, `FINGERPRINT PASS` — it reads the primary checkout, where `main`'s
`engine/k2-bot.py` stands; then the commit — `git -C /root/tz63-work/wt add research/tz63-km1-account.py
engine/k2-bot.py && git -C /root/tz63-work/wt commit -m "TZ-63: KM1's account - research/tz63-km1-account.py; K2 reads
its own subaccount - engine/k2-bot.py"` — and `git -C /root/tz63-work/wt push -u origin tz-63-km1-account` into
`logs/13-push.log`; a push the URL's credential refuses goes again with `-c credential.helper='!gh auth
git-credential'` (map §6, git remote). `gh pr create --base main --head tz-63-km1-account --title "TZ-63: KM1's account;
K2 reads its own subaccount" --body "TZ-63 - KM1's subaccount, key and deposit on Kalshi; K2's reads name subaccount 0
and its mode reprove. Not to be merged before the Architect's verdict."` into `logs/14-pr.log`. **Nothing of B-KEY or
B-ACCOUNT runs before the push is read on `origin`** — the code the host runs is the branch's.

### 3.2 The self-tests, on both hosts

`I selftest` into `logs/20-selftest.log`: **`SELFTEST PASS: 48 checks, 48 passed`** — it loads TZ-58's file from
`research/` and K2's new code from `engine/` of the worktree. K2's new code's own on the capture host, from the stage —
`cd /root/tz63-work/stage/engine && nice -n 19 /root/tz04a-env/venv/bin/python -B k2-bot.py selftest >>
/root/tz63-work/logs/21-unit-selftest.log 2>&1` — **`SELFTEST PASS: 100 checks`**. On the Kalshi host, `LI selftest
50-selftest`, **48 checks**, and `L selftest 51-unit-selftest`, **100 checks**, K2 running beside them; each test's
temporary tree removed by itself; every flow under its own mode's policy (map §7 item 219). A FAIL — or a traceback — is
BLOCKED.

### 3.3 The directories beside this session, and TZ-62's tree

`I scratch "$(dirname "$S")"` into `logs/30-scratch.log` — its argument the session's own directory, so that it lists the
directory holding it (map §7 item 150); then B-RECLAIM-SCRATCH: for every directory it names `earlier`, `I reclaim
<dir>` into `logs/32-reclaim-scratch.log` and, on its `RECLAIM PASS`, `rm -rf <dir>` and `test -e <dir>; echo
"exit=$?"`, `exit=1`. **Then, where §0.3 printed `/root/tz62-work exit=0`:** `I reclaim /root/tz62-work` into
`logs/33-reclaim-earlier.log` and, on its `RECLAIM PASS`, `rm -rf /root/tz62-work` and `test -e /root/tz62-work; echo
"exit=$?"`, `exit=1`; where it printed `exit=1`, the log says so in one line and nothing runs.

### 3.4 B-KEY — the two keys, and the Boss's registration of the admin key

**Only where G-LOGINS and G-SSH read PASS** (§0.6). `LI keygen 55-keygen`: **G-KEYGEN**, `6 of 6` — each key's directory
`0700` and both files `0600`, its private file read back to its public half, its signature verified and one bit changed
refused; `exit=1` is BLOCKED. Then `R 'cat /etc/kalshi-bot/admin/ed25519.pub'` — the admin key's public half, three
lines, which may be printed — and **B-KEY**: `date -u +%FT%T.%NZ >> /root/tz63-work/logs/35-key-handover.log`, and the
Executor sends the Boss this message, verbatim, the three lines in place of `<…>`, and ends its turn:

> **Шаг B-KEY — служебный ключ Kalshi на время этого прогона (3–5 минут).** На сервере в Стокгольме созданы два ключа:
> служебный `km1-admin` — он один раз включит субсчета, создаст субсчёт KM1 и ключ KM1 и переведёт туда ваш депозит, а
> в конце прогона удалит сам себя — и ключ KM1, который зарегистрирует служебный. Закрытые части с сервера не
> выходят. Зарегистрируйте открытую часть служебного:
> 1. Откройте kalshi.com/account/profile (Profile Settings) → «API Keys» → «Create New API Key».
> 2. Выберите регистрацию своего открытого ключа (Ed25519), как для `k1-stockholm`. Имя: `km1-admin`. Права —
>    **полный доступ**: если окно предлагает «Full access» или «Write» — выберите его; если только отдельные галочки
>    Read, Trade и Transfer — отметьте все три. Прогон сам проверит права у Kalshi и, если их не хватит, скажет, что
>    сделать.
> 3. В поле открытого ключа вставьте эти три строки целиком:
>    ```
>    <the three lines of /etc/kalshi-bot/admin/ed25519.pub>
>    ```
> 4. Создайте ключ. Kalshi покажет Key ID вида `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx` — пришлите его сюда одной строкой.
> 5. Ключ `k1-stockholm` не трогайте, и депозит пока не вносите: бот попросит его, когда K2 будет на паузе.

**The Boss's reply continues the run.** The Executor appends its instant to `35-key-handover.log` and takes from it the
one string of the form of a UUID — a reply with none, or more than one, is asked again once, and BLOCKED at the second;
**where the reply comes more than 24 hours after the handover's line, the run is BLOCKED at B-KEY** (TZ-58 §3.5). Then
`LI "keyid <the Key ID>" 56-keyid`: **G-KEYID**, `2 of 2` — the Key ID read at Kalshi before it is written: **I1** a
request signed under it is served and lists its key with `read` and the broad `write`, bound to no subaccount; **I2** no
other key is named `km1-admin` — and only then into `/etc/kalshi-bot/admin/key-id`, `0600`, printed by its first eight
characters. **Where G-KEYID reads FAIL**, nothing is written, and its line `ASK the Boss: register km1-admin again`
names what Kalshi answered: the Executor appends the instant to `35-key-handover.log`, sends the Boss this message once,
verbatim, `<…>` replaced by that line's answer, scopes and count, and ends its turn; his reply's one UUID is read by
`LI "keyid <the new Key ID>" 56-keyid` again, under the same 24-hour bound from the second handover line, and **a second
FAIL is BLOCKED at B-KEY**:

> **Шаг B-KEY, повтор (2–3 минуты).** Kalshi показывает у ключа `km1-admin`: `<…>`. Для этого шага нужен ключ с общим
> правом записи (write) — и один ключ с этим именем.
> 1. В Profile Settings → «API Keys» удалите каждый ключ с именем `km1-admin`.
> 2. Создайте его снова — те же три строки открытого ключа, имя `km1-admin`, — на этот раз **не отмечая ни одной
>    галочки прав**: по документации Kalshi ключ без указанных прав получает полный доступ. Если окно не даёт создать
>    ключ без прав — выберите вариант, где есть «Write» или «Full access».
> 3. Пришлите новый Key ID одной строкой.

### 3.5 B-ACCOUNT — G-K2, G-ACCOUNT, K2 stopped, G-FUND, K2's new code, G-REPROVE, G-HOLD, G-UNIT, G-ADMIN-GONE and G-LIVE

**B-ACCOUNT**, Appendix C, run on the Kalshi host by one line, the Executor's, into `logs/36-account-start.log`:

```
R 'systemd-run --unit=tz63-account --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz63-work/b-account.sh; echo "exit=$?"'
```

so that no dropped connection ends it. **Its steps, each gated on the one before it:** KH; **G-K2** — K2's installed
files at TZ-59b's SHA-256, its unit file byte for byte its copy, its state and `prove-1.json` present, and K2 running,
or held by a stop record of `UNRECONCILED` alone (§1.6); **G-ACCOUNT**, `7 of 7`, K2 running; **K2 stopped**, `systemctl
disable --now`, its passes of the scan read; **G-FUND**, `6 of 6`; **K2's new code installed** byte for byte, the
other three files and the unit file read unchanged, an `UNRECONCILED` record cleared only here; **G-REPROVE** — the
bot asks the Boss in Telegram to press «Стоп» within 30 minutes; **G-HOLD** — started with the drill's record standing,
read 45 s on: `ExecMainStatus` `3`, `NRestarts` `0`, not active, the unit's own line `SERVE the stop record stands`
and `lookups 0, requests 0`; the stop cleared; **G-UNIT** — `enable --now`, read 60 s on: active, `NRestarts` `0`,
enabled, its line `SERVE start: `; **G-ADMIN-GONE**, `4 of 4`; **G-LIVE** — 900 s after K2's start: active, the same
`MainPID`, `NRestarts` `0`, no stop record, and at least two passes of the scan more than before the run. Its last line
`B-ACCOUNT END exit=0`; `END exit=1: G-ADMIN-GONE FAIL, K2 running`; or `FAIL at …` and `END exit=1`, with `restore`'s
reads where K2 had stopped.

**The Executor reads** `R 'tail -n 40 /root/tz63-work/logs/60-account.log'` every 60 s, in calls of at most 570 s each,
for at most 6 hours from its start — three of G-FUND's waiting, 30 minutes of the drill's, 15 of G-LIVE's, and the
steps' own — until its last line is `B-ACCOUNT END exit=…`; at the bound, BLOCKED, K2's state read by `L "unit bound"
71-unit` and `R 'systemctl is-active tz63-account; echo "exit=$?"' >> /root/tz63-work/logs/36-account-start.log 2>&1` —
**where it reads `active`, B-ACCOUNT still runs, and nothing of the Kalshi host's is removed or deleted by this run**
(§3.6, §9): its own bounds end it, and its `restore` and `admin-delete` need the work tree. **Where the classifier
refuses the line**, the Boss runs it, unchanged, on the capture host. **It relays to the Boss, each once, in Russian,
the moment the log shows the line:**

- **`ASK the Boss: deposit now`** — «K2 на паузе. Внесите сейчас 50 USDC на счёт Kalshi: Add funds → Crypto → USDC, в той
  же сети, что 29 ноября. Бот ждёт зачисления до 3 часов и сам переведёт сумму на субсчёт KM1.»
- **`DEPOSIT on shard`** — «Депозит зачислен не на основной шард. В Kalshi: настройки → Exchange Indexes — переведите его
  на Default (index 0); бот ждёт.»
- **`ASK the Boss in Telegram`** — «Бот K2 просит нажать «Стоп» — нажмите в течение 30 минут.»

### 3.6 The closing reads, and the Kalshi host's logs copied

`L status 70-status`; `L "unit closing" 71-unit`; `L host 72-host-after`; **where `keyid` wrote the admin key's Key ID
in this run, `/etc/kalshi-bot/admin` still stands and `tz63-account` is not active** — the run ended before B-ACCOUNT's
own `admin-delete` — `LI admin-delete 57-admin-delete`: D1 and D2 delete the key at Kalshi by its own signature and read
it refused, D4 removes its files, and D3 reads PASS only where KM1's key was made; then into `logs/80-kh-copy.log`: `R 'cd
/root/tz63-work && tar -cf - logs' | tar -C /root/tz63-work -xf - --one-top-level=kh` and `R 'cd /root/tz63-work &&
find logs -type f -exec sha256sum {} + | sort -k2'` beside `cd /root/tz63-work/kh && find logs -type f -exec sha256sum
{} + | sort -k2` — equal line for line, or BLOCKED. Into `logs/90-closing.log`: §0.3's reads again; `R 'ls -la
/etc/kalshi-bot /etc/kalshi-bot/km1; test -e /etc/kalshi-bot/admin; echo "admin key exit=$?"'` — names, modes and
sizes alone; and contract §4.2's separation self-check. Into `logs/99-selfcheck.log`: `grep -E -c` over every log of
both work trees for an IPv4 address other than `0.0.0.0` and `127.0.0.1`, a bot token's form
`[0-9]{8,10}:[A-Za-z0-9_-]{35}` and a `-----BEGIN PRIVATE KEY` line, and over every log but `03-host-gate.log`,
`30-scratch.log`, `32-reclaim-scratch.log` and `90-closing.log` — whose UUIDs are session directories' names, printed by
this TZ's own reads (map §7 item 221) — for a whole UUID: **`0` each, G-PRINT**, or the report names the line and §9
copies nothing printed whole.

---

## 4. The gates — fixed here, before any of their data exists

| gate | its checks | where |
|---|---|---|
| FINGERPRINT, NUMBER, refs | §0.2, §0.5 | `mode_fingerprint`, `mode_number`, `mode_refs` |
| H1 to H5, memory, disk | §0.3 | the shell |
| access, the copy | §0.6: the Executor's key, the pinned host key, the work tree and both key directories absent; the six files at §0.1's SHA-256 | the shell |
| **KH** | `KH1` to `KH5`, `5 of 5` | K2's `mode_host` |
| **G-LOGINS** | `L1` to `L5`, `5 of 5` | K2's `mode_logins` |
| **G-SSH** | `publickey` alone, from outside | the instrument's `mode_methods` |
| SELFTEST | `48 of 48` and `100` on each host | §3.2 |
| **G-KEYGEN** | two keys, `6 of 6` | `keygen_flow` |
| B-KEY, **G-KEYID** | a Key ID within 24 hours; `I1`, `I2`, `2 of 2`, the Key ID written `0600` alone on PASS; one ask again, BLOCKED at the second FAIL | `keyid_flow`, §3.4 |
| **G-K2** | TZ-59b's bytes, its state and prove, K2 running or held by `UNRECONCILED` alone | B-ACCOUNT step 1 |
| **G-ACCOUNT** | `A1` to `A7`, `7 of 7` | `account_flow` |
| **G-FUND** | `F0` to `F5`, `6 of 6` | `fund_flow` |
| **G-REPROVE** | `Q1` to `Q6`, **G-READS**, **G-LEDGER**, **G-STOP**, `G-REPROVE PASS` | `reprove_flow` |
| **G-HOLD** | exit `3`, `NRestarts` `0`, not active, no request | B-ACCOUNT step 7 |
| **G-UNIT** | active, `NRestarts` `0`, enabled, its start line | B-ACCOUNT step 8 |
| **G-ADMIN-GONE** | `D1` to `D4`, `4 of 4` | `delete_flow` |
| **G-LIVE** | at 900 s: active, the same `MainPID`, `NRestarts` `0`, no stop record, two passes more | B-ACCOUNT step 10 |
| G-PRINT | `0` of each form | §3.6 |

### 4.1 What the readings decide — G-KM1-ACCOUNT

**G-KM1-ACCOUNT PASS** where every gate above reads PASS: subaccount 1 funded, KM1's key restricted to it, the admin key
gone, and K2 running its new code — **TZ-64 is written on this report.** **BLOCKED** at the first gate that does not, as
§0, §3 and B-ACCOUNT say: before G-K2, nothing of the account or of K2 changed but the keys made, the admin key deleted
where its Key ID was written (§3.6); at G-ACCOUNT, K2 untouched and the admin key deleted; after K2 stopped, K2 restored
on its earlier code (§1.7) and the admin key deleted (§1.8); **at G-ADMIN-GONE alone, K2 running, and the Boss deleting
`km1-admin` in his account where D1 or D2 did not read PASS.** **Where a step rests on a venue behaviour not measured**
(map §7 item 191) — the grant, the subaccount, KM1's key and its restriction, the deposit records, the transfer, the
reads naming a subaccount, the cancel naming one — **its refusal reads FAIL at its own gate, and the run does exactly
what this section says for that gate**; the report quotes Kalshi's words (`said`).

### 4.2 The stops — CANON hard rule 14

**Every FAIL of a gate that judges K2 after it stopped restores it** — B-ACCOUNT's `restore`, verified by `systemctl
show` and K2's `status` — and the Boss's own stops stay: «Стоп» in K2's chat; `systemctl disable --now k2-bot.service`
on the host; and the key's deletion in his Kalshi account. **K2 stops itself** as TZ-59 §1.3 and §1.5 fixed — each a stop
record, exit `3`, every resting order of its subaccount cancelled. **No unit of KM1's runs before TZ-64.**

---

## 5. The files

**Appendix A — `research/tz63-km1-account.py`**, the instrument: on the capture host TZ-59b's checks under this TZ's
names — `fingerprint`, `number`, `refs`, `methods`, `scratch`, `reclaim`, which takes TZ-62's tree (`EARLIER`) — and on
the Kalshi host `keygen`, `keyid`, `account`, `fund` and `admin-delete`; its `selftest`, **51 checks**: TZ-59b's readings,
the floors, the hook's refusals and allowances in every mode and the null device; the readings of A1, A5, D3, the
subaccounts, the deposits and their two credited readings, and the credited sum's match; and, on a temporary tree and an
in-process stand-in of Kalshi — every key's signature verified, a restricted key refused every subaccount but its own,
the tier granted, subaccounts, transfers idempotent on their id, deposits applied after reads — `keygen` and a key never
made over another, G-KEYID asking again for a key with child scopes alone and for a second key of the admin key's
name, each writing nothing, and writing the Key ID where both hold, G-ACCOUNT `7 of 7` and again making nothing twice,
a key registered without its
restriction deleted at once, an admin key without `write` and a tier not granted each stopping it before any subaccount,
G-FUND refused while K2 runs, `6 of 6` with the deposit at its third read, again moving nothing twice, a lost answer sent
again under its id and the net credit moved once, the excess itself where the deposits do not read, and G-ADMIN-GONE
`4 of 4`. It loads Ed25519 and Kalshi's client from `research/tz58-kalshi-host.py`, and K2's transport, `fill_row`,
`settle_row`, `ledger`, `recon_reading` and `kh_checks` from K2's new code, each by name and SHA-256 (`load_frozen`), and
writes none of either. **Appendix B — the 23 edits to `engine/k2-bot.py`** (§1.5), each an old text and its new one.
**Appendix C — `b-account.sh`**, B-ACCOUNT, on the stage alone.

---

## 6. Cost

**Compute:** K2's new code's `selftest` `212` s of wall clock in the Architect's run, most of it the syncs of about
two thousand appends; the instrument's `selftest` under 2 s; `fingerprint` under 2 s over the 81 rows' files; `number`,
`refs` and `scratch` under 5 s; `reclaim` under 5 s; `methods` at most 60 s; `host` under 2 s; `logins` under 60 s at the
journal's `512M` bound; `keygen` under 2 s — two Ed25519 keys and two signatures at `2.9` ms; `keyid` one request, under
5 s; `account` under
60 s of requests, at most `READS` reads of the subaccounts 1 s apart; `fund` three hours at most, its reads `30` s apart,
each at most about 20 requests — the deposits, K2's fills and settlements twice and the balance — and `READS` reads after
the transfer; `admin-delete` under 40 s; `reprove` five pairs of reads and at most `READS` ledger reads, and the drill.
**No check reaches `3,600` s of compute.** **Waits, not compute:** B-KEY's Key ID 24 hours; G-FUND three hours; the drill
30 minutes; G-LIVE 15 minutes; B-ACCOUNT's read at most 6 hours. **Fail-fast bounds, each derived:** `FUND_READS` `360` ×
`FUND_GAP_S` `30` = three hours, six times the half hour Kalshi gives a crypto deposit (map §6, Kalshi's Trade API for
K2); `READS` `30` × `READ_GAP_S` `1.0` s — fifteen times TZ-58's two reads; three sends of the transfer, its id kept;
the deposits unread `2` reads running before the excess alone is read, and the excess steady over `2` reads; `DRILL_WAIT_S`
`1,800`; G-HOLD `45` s and G-UNIT `60` s, TZ-59b's. **K2's pause:** from step 3 to G-UNIT — the deposit's arrival, the
drill and about 15 minutes of the steps' own (§1.7).

---

## 7. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit; the report quotes each.

- **V1** `ready=1` and `exit=0` of §0.0; §0.1's seven `created` lines at their SHA-256.
- **V2** `FINGERPRINT PASS: revision 2026-11-30-b; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal,
  tracked 2, reported 1`, at §0.2 and §3.1.
- **V3** H1 to H5, the memory and disk gates: eight checks of §0.3; TZ-62's tree printed.
- **V4** `NUMBER PASS - 2 of 2`; `refs/heads/tz-63-km1-account absent`.
- **V5** §0.6: `exit=0`, the two fingerprints, `root`, the work tree and both key directories `exit=1`; the copy's six
  SHA-256 equal.
- **V6** `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`; `G-SSH publickey alone, from outside: PASS`.
- **V7** `SELFTEST PASS: 51 checks, 51 passed` on each host; `SELFTEST PASS: 100 checks` on each host.
- **V8** the branch's two files at §0.1's SHA-256, `diff --stat` naming them alone; the push; the pull request.
- **V9** the earlier tree: `RECLAIM PASS` and `exit=1`, or §0.3's `exit=1` and nothing run.
- **V10** `G-KEYGEN PASS: 6 of 6`, the admin key's public half and both keys' DER SHA-256; the handover's and the reply's
  instants; `G-KEYID PASS: 2 of 2` with the key's scopes and its `written` fact, `/etc/kalshi-bot/admin/key-id 0o600` —
  and where a first `G-KEYID FAIL` asked again, its `ASK` line, the second handover's instant and the reply's.
- **V11** `G-K2 PASS`; `G-ACCOUNT PASS: 7 of 7` with its facts — the tier before and after, the grant, the subaccounts
  before and after, KM1's key's listing and reads, K2's key's listing, the netting.
- **V12** `G-FUND PASS: 6 of 6` with every `DEPOSIT` line, the matching `FUND read` line, the `TRANSFER` line and the
  balances after.
- **V13** `G-REPROVE PASS`: Q1 to Q6, every `G-READS` line, `G-LEDGER PASS` with its counts and the difference, `G-STOP`
  with the drill's seconds; the record `prove-2.json`.
- **V14** `G-HOLD PASS`; `CLEARED the stop record drill`; `G-UNIT PASS`; `G-ADMIN-GONE PASS: 4 of 4`; `G-LIVE PASS` with
  the passes of the scan.
- **V15** `B-ACCOUNT END exit=0`.
- **V16** the Kalshi host's logs copied, `sha256sum` equal line for line; G-PRINT `0` of each form; contract §4.2's
  separation self-check.

---

## 8. The report

`CryptoReports/TZ-63-km1-account-report.md`, contract §8's sections in their order. **§2 Measurements** gives, beside
§7's lines: **the Kalshi host** — `40-host.log`, `41-logins.log` and `72-host-after.log` whole, and `08-methods.log`;
**the keys** — `55-keygen.log` and `56-keyid.log` whole and `35-key-handover.log`'s instants; **the account** —
`60-account.log` whole: G-K2, G-ACCOUNT's every fact, G-FUND's every line, K2's install, G-REPROVE's every line, G-HOLD,
G-UNIT, G-ADMIN-GONE's every fact and G-LIVE, with each relay's instant and each of the Boss's acts; `70-status.log` and
`71-unit.log`, and `57-admin-delete.log` whole where it ran; **the capture host** — §0.3's and §3.6's reads, the room
and its margin, `33-reclaim-earlier.log`; and **every free-space and `MemAvailable` read**, with its instant and its
bound. **§4 Gate** states the reading — G-KM1-ACCOUNT PASS or BLOCKED — in its first line, **with the credited sum and
subaccount 1's balance in the next.** **§6** names every departure, every refusal by the classifier with the block, its
words and who ran it, every block run by the Boss with its instant, and — where the admin key may stand at Kalshi:
G-ADMIN-GONE's D1 or D2 not PASS, or §9's case of a key registered and no Key ID written — first, the Boss's act: delete
`km1-admin` in his Kalshi account. **The report prints no address of either host, no private key, token, chat id or bot
name, and no Key ID, deposit, transfer or order id beyond its first eight characters** — G-PRINT asserts the logs it
quotes carry none.

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

**The Kalshi host, after §3.6's copy — and not at all where `tz63-account` read `active` at the bound (§3.5), which the
report names for the next TZ to reclaim:** `R 'rm -rf /root/tz63-work; test -e /root/tz63-work; echo "exit=$?"'`,
`exit=1`. **Where `keygen` made the keys in this run and the run blocked before `keyid` wrote the admin key's Key ID**,
the keys are no one's yet: `R 'rm -rf /etc/kalshi-bot/admin /etc/kalshi-bot/km1; test -e /etc/kalshi-bot/admin; echo
"admin exit=$?"; test -e /etc/kalshi-bot/km1; echo "km1 exit=$?"'`, `exit=1` each — and where the Boss had registered
the admin key, the report has him delete `km1-admin`: without its Key ID the key cannot sign its own deletion. **Where
`/etc/kalshi-bot/admin` still stands after §3.6** — its D4 not PASS — the same removal of it alone. A directory this run
did not make is never removed. **Otherwise nothing of K2's or KM1's key is removed:** `/root/k2-bot-svc`, the unit file,
`/var/lib/k2-bot`, `/etc/kalshi-bot`'s own files and `/etc/kalshi-bot/km1` stay. **The capture host:** B-RECLAIM-OWN,
once the report is drafted and before it is committed — `I reclaim /root/tz63-work` into `S/reclaim.log` — every file of
the work tree but the worktree's and the self-test's copied into `/root/btc-forensics/` by exclusive create, each by its
SHA-256, `RECLAIM PASS`; then `git -C /root/btc-5m-twap worktree remove /root/tz63-work/wt`, `rm -rf /root/tz63-work`,
`test -e /root/tz63-work; echo "exit=$?"`, `exit=1`, and `git -C /root/btc-5m-twap worktree list` printing the primary
checkout and `/root/btc-recorder-svc`, the two map §3 registers (map §7 item 221). The report quotes `S/reclaim.log` and
names every file §3.3 and B-RECLAIM-OWN copied and the forensic store's count before and after; the session's own
scratchpad directory is reclaimed by the next TZ (map §7 item 150).

---

## 10. Pre-send checks

Performed by the Architect on this file as sent, after its last section was written, as a separate reading (CANON
PART VI).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names, 15:** written — `research/tz63-km1-account.py`, new, and `engine/k2-bot.py`, replaced by Appendix B's edits, on the branch (§2 item 1), and `CryptoReports/TZ-63-km1-account-report.md`, new, on `main` (§2 item 2); read — `CryptoTZ/TZ-63-km1-account.md` (§0.1, `number`), `SYSTEM-MAP.md` and the files of its §0 table (`fingerprint`), `engine/k2-bot.py` as `main` holds it and `research/tz56-k0-favourite.py` and `research/tz58-kalshi-host.py` (§0.1's script); read by the Executor under contract §1 step 2 and opened by no code of the run — `CryptoTZ/TZ-59b-k2-unit.md` and `CryptoTZ/TZ-58-kalshi-host.md` with their reports, and `BTC-EXECUTOR-INSTRUCTIONS.md`; cited and not opened — `research/tz33-reward-book-capture.py`, for its line 190, and `CryptoTZ/TZ-62-km0-maker.md`, for its §1; and five names of the stage alone, never committed — `engine/tz63-km1-account.py`, `engine/k2-bot-main.py`, `engine/tz56-k0-favourite.py`, `engine/tz58-kalshi-host.py` and `b-account.sh`. **Host paths**, each under §2's lists: the two work trees, the stage, `wt/`, `kh/`, `selftest-tmp/` and the logs; `/root/tz62-work`, read and removed by §3.3; `/root/btc-forensics`, `reclaim`'s exclusive copies; `/tmp/`, `/tmp/k2-selftest-<pid>` and `/tmp/tz63-selftest-<pid>`; `/etc/kalshi-bot/admin/` and its three files, made and removed; `/etc/kalshi-bot/km1/` and its three, made and kept; `/etc/kalshi-bot`'s own `ed25519.key`, `ed25519.pub` and `key-id`, read; `/root/k2-bot-svc/` and its four files, `/etc/systemd/system/k2-bot.service`, and `/var/lib/k2-bot/` with `state.json`, `prove-1.json`, `prove-N.json`, `stop.json`, `stops/` and `service.log`; the reads of `/proc`, `/etc/os-release`, `/etc/passwd`, the host keys' public halves, `/var/log/wtmp` and root's SSH files; the interpreters, `/bin/bash` and `/bin/sh`; `/dev/vda2`, §0.3's `df`; and `/dev/null`. **`keyid`'s one request and its open of the admin key** — new with G-KEYID — are named by the header's authorization and §2's Kalshi host paragraph. **Intersections with §2, by path:** item 2's roots — `/var/lib/btc-recorder` by §0.3's `df`, `find -print -quit` and `grep -c`, `/var/lib/btc-rewardbook` and `/root/btc-forensics` by `du -sb` and `find` — the exemption in item 2 itself; **K2's tree, read by §0.6's access read and by B-ACCOUNT's shell and listed by §3.6 — none of these named by §2's first draft: §2's Kalshi host paragraph now names each, "the shell reads of K2's tree, and no others"**; item 5 against the processes the body starts — `fund`'s `systemctl show`, B-ACCOUNT's `install`, `cmp`, `sha256sum`, `systemctl` and the interpreter's one-liners, and the self-tests' stand-ins — each named there. **By content class:** the logs carry the account's balances by subaccount and shard, the Boss's deposits' amounts, fees and instants, the transfer's amount, K2's money and its reads' counts — the bot's account, K2's and KM1's own; no prohibition of §2 and no reserved set of CANON PART II or map §5 names them (the reserves are Polymarket's reward book days and TZ-60's Polymarket days); item 6 names each as printed, and the admin key's public half as printed — a public key — while no private key, token or whole identifier is |
| **C2** | origin of every expectation | **Quoted from a committed artifact:** revision `2026-11-30-b`, the six anchors, 81 rows, 78, 2 and 1 — map §0, shipped with this file, its table unchanged since revision `2026-11-29-h`; `main`'s `engine/k2-bot.py`, 2,777 lines, 143,294 bytes, `128f337c…`, and the two frozen files' lines, bytes and SHA-256 — map §0's rows; the two SSH fingerprints — map §6, Kalshi host identity; `/dev/vda2` and `31612203008` — map §6, disk. **Computed by an implementation independent of the one under test:** Appendix A's, the new `engine/k2-bot.py`'s and Appendix C's SHA-256, lines and bytes — `sha256sum` and `wc` over the files, and **§0.1's own script run by the Architect, verbatim from this file's text, on a copy of `main` with this upload: seven `created` at those SHA-256**; `51` and `100` checks — the Architect's runs of Appendix A and of the new code under Python 3.12.3, properties of files fixed by those SHA-256; `FINGERPRINT PASS: revision 2026-11-30-b; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1`, `NUMBER PASS - 2 of 2` and `refs/heads/tz-63-km1-account absent` — the staged instrument run by the Architect against this map on that copy, 2026-11-30. **Counts of this file's own sets** (C5): seven `created`, eight host checks, `2 of 2` twice, `5 of 5`, `6 of 6`, `7 of 7`, `4 of 4`, six copies. **The floors:** `7,795,535,636` = `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190) + `445,535,636` (map §6, disk floors and caps) + `50,000,000`; `115,104,000` = 2 × ⌈`48,000,000` × `1.199`⌉; `230,208,000` = 2 × ⌈`96,000,000` × `1.199`⌉, K2's `MEM_FLOOR`; `2,247,483,648` = `2,147,483,648` + `100,000,000`; the stage's `738,008` bytes, the sum of §0.1's seven files. `SINCE_MIN` `1795996800` — 2026-11-30T00:00:00Z, converted by the Architect with `datetime`, and asserted by the self-test through `utc`. **No third kind:** every check on a quantity this run measures holds for every admissible value — F1 a candidate where K2's own reconciliation holds, F3 subaccount 1 equal to the transfer's own amount, F4 K2's reconciliation within its own tolerance, G-LEDGER the same, G-LIVE at least two passes more than its own read before; no literal of the credited sum appears in any check |
| **C3** | shape of every diff | `research/tz63-km1-account.py`: `git show origin/main:research/tz63-km1-account.py` answers that none exists at `78bff89` — **replaced lines: none**. **`engine/k2-bot.py`, read at `78bff89`: 29 lines replaced** — 18; 46; 189; 191 and 192; 1120; 1130; 1142; 1154; 1409; 1526 to 1528; 1531; 1835; 1840; 1842; 2178 and 2179; 2182 and 2183; 2187; 2191; 2193 and 2194; 2196; 2210; 2522; 2765 — and lines inserted after 30, 148, 2047, 2141, 2176, 2517, 2651 and 2755: 2,777 lines become 2,986, by the Architect's line comparison of both files. No sentence of this file calls a change to `engine/k2-bot.py` additive or an insertion alone. The report is a new file |
| **C4** | cost of every check | At each population's upper bound, at the Architect's measured rates: `fingerprint` — 81 rows, `5,140,517` bytes of their files and the map's `292,220`, under 2 s; §0.1 — this file and seven hashes, under 1 s; `number`, `refs`, `scratch` under 5 s each; `reclaim` under 5 s a tree; `methods` at most 60 s; `host` under 2 s; `logins` under 60 s at the journal's `512M` bound; the instrument's `selftest` `1.0` s; K2's new code's `212` s of wall clock, mostly syncs; `keygen` two keys and two signatures, under 2 s; `keyid` one request, under 5 s, and once more where it asks again; `account` at most about 20 requests and `READS` reads 1 s apart, under 60 s; `fund` at most `FUND_READS` `360` reads `FUND_GAP_S` `30` s apart — 10,800 s of waiting, each read at most about 20 requests at `GAP_S` `0.1` s and the balance at `1.1` s — and `READS` reads after the transfer; `admin-delete` under 40 s; `reprove` ten reads of the account, the ledger's reads at most `READS`, and the drill's `DRILL_WAIT_S` `1,800` s. **Fail-fast bounds, each derived where it is written:** G-FUND three hours, six times the half hour Kalshi gives a crypto deposit; `READS` `30` × `1.0` s; three sends of the transfer; two unread deposit reads before the excess alone, and two steady reads of it; B-KEY 24 hours, TZ-58's; B-ACCOUNT's read 6 hours = 3 h + 30 min + 15 min + the steps' own and margin. **No check reaches `3,600` s of compute**; the waits are the Boss's and the venue's |
| **C5** | every count | §7's: **seven** `created` — §0.1's two appendix files, the instrument's copy, the new code, `main`'s code and the two frozen files; **81**, **78**, **2**, **1** and **4 re-derived** — map §0's table and its anchors A2, A4, A5 and A6; **eight** — §0.3's H1, H2 (its `df` and its `grep -c`), H3, H4, H5, memory and disk; **2 of 2** — `CryptoTZ/`'s one `TZ-63-` file and `CryptoReports/`'s none; **three** directories `exit=1` — the work tree and both key directories — and **six** SHA-256 of the copy — `engine/`'s five files and `b-account.sh`; **5 of 5** — KH1 to KH5 and L1 to L5; **51** — Appendix A's `ok` calls as run, sixteen of them one loop over a literal tuple of refusals, none over data; **100** — TZ-59b's 94 and six of Appendix B's edit 21; **6 of 6** — G-KEYGEN's three checks for each of two keys; **2 of 2** — G-KEYID's I1 and I2; **7 of 7** — A1 to A7; **6 of 6** — F0 to F5; **six** — Q1 to Q6; **4 of 4** — D1 to D4; **23** edits; **29** replaced lines (C3) |
| **C6** | every population | G-LOGINS — every `Accepted` line of `sshd` in the journal of the current boot, every entry of `wtmp`, every account whose shell lets it log in; G-KEYID — the account's keys as `GET /api_keys` lists them under the Key ID the Boss sent; G-ACCOUNT — the account's keys as `GET /api_keys` lists them; the subaccounts and shards `GET /portfolio/subaccounts/balances` lists, at most one page; KM1's key's three reads; G-FUND — the deposits created at or after `SINCE`, every page, at most 50; K2's fills and settlements since its `start_ts` less 60 s, naming subaccount 0; subaccount 0's balance by shard; the transfers on their first page of 100; G-REPROVE — the same records of K2's, each read twice, naming subaccount 0 and naming none, its positions, its resting orders and the balance on shard 0; G-LIVE — `state.json`'s passes, against their count read when K2 stopped; G-PRINT — every log of both work trees, the UUID form over every log but the four that print session directories' names; the floors — `/var/lib` on the capture host, `/` on the Kalshi host, `MemAvailable` on each |
| **C7** | every signature and every behaviour | **Read at `78bff89`, `engine/k2-bot.py`:** line 1161, `def ingest(self, fills, settles):`, its raises at line 1179, `raise Stop("FOREIGN", "a fill on %s by an order not the unit's" % f["ticker"])`, and line 1188, `raise Stop("FOREIGN", "a settlement of %s, not a market of the unit's" % s["ticker"])`; line 1217, `def ledger_cycle(self):`, line 1240, `raise Stop("UNRECONCILED", …)` after `RECON_STRIKES` reads — line 172, `RECON_TOL, RECON_STRIKES = Fr(1, 100), 3`; lines 1120, 1130, 1142, 1154 and 1409, the reads naming no subaccount, and line 1528, `r = self.k.call("DELETE", "/portfolio/events/orders")`; line 1908, `def prove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):`, line 1923, `assert not os.path.exists(paths.state), "BLOCKED: a state stands already"`; line 2090, `def mode_serve(…)`, line 2100, `assert proved(paths, code_sha()) or transport is not None, …`; line 972, `def proved(paths, code_sha):`; line 785, `def order_body(ticker, coid, side, yes_text):`, unchanged; line 836, `def recon_reading(balance, b0, led, n):`; lines 795, 811 and 823, `fill_row`, `settle_row` and `ledger`; line 1639, `def kh_checks(label, osrel, pyver, capture_paths, keys, etc_present):`; line 1748, `def mode_host():`, and line 1757, `def mode_logins(kh=None, passwd="/etc/passwd"):`, unchanged; line 170, `READS, READ_GAP_S = 30, 1.0`; line 175, `DRILL_WAIT_S = 1800`; line 176, `DISK_FLOOR = 2147483648 + 100000000`; line 178, `MEM_FLOOR = 2 * math.ceil(PEAK_BOUND * 1.199)`. **`research/tz58-kalshi-host.py`** line 760, `def call(self, method, path, query=None, body=None, signed=True):` — the query appended and signed without it. **`research/tz33-reward-book-capture.py`** line 190, `STREAM_FLOOR = 7300000000`. **The new code's and Appendix A's behaviours** — each attributed by §1 and §3 — are pinned by a self-test check, and their refusals by the hook's checks; **the venue's** — subaccounts and their defaults, keys and their restriction, the grant, deposits, transfers, the cancel's `204` — are Kalshi's TypeScript SDK 3.38.0 and its documentation (map §6, Kalshi's subaccounts and keys), and docs.kalshi.com's pages Subaccounts, API Keys, Create API Key, Generate API Key, Upgrade Account API Usage Level, Rate Limits, Create Subaccount, Transfer Between Subaccounts, Get Fills, Cancel All Orders and Get Deposits, each read again by the Architect on 2026-11-30 and agreeing with every sentence of this file that cites it — Create API Key "available on every API usage tier", its own words; the scopes Kalshi's web form gives a pasted key are documented nowhere, whence G-KEYID; §4.1 says what the run does where Kalshi refuses each. Every sentence checked against these lines holds |
| **C8** | every cross-reference | **This file:** §0.0 to §0.6, §1.1 to §1.10, §2 items 1 to 8, §3.1 to §3.6, §4, §4.1 and §4.2, §5 to §9 — each resolved. **CANON** `2026-11-29-a`, in force at writing: hard rules 2, 5, 11, 13, 14, 15, 16 and 17; PART II's K track; PART IV; PART VI's rules. **The contract:** §1 steps 1 to 4, §2, §4.2, §5, §8 and §10. **The map, revision `2026-11-30-b`:** §0, §1, §3, §5, §6's nineteen rows named in the header, each present under its name — "Kalshi's subaccounts and keys" new with this revision — §7 items 89, 98, 118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 174, 175, 177, 189, 191, 209, 212, 213, 216, 219 to 224, and §9 O2 and O9; each item read in full, its disposition column included (CANON PART VI's fifth rule): item 212's duty — the logins before anything is made — discharged by §0.6, with item 220's admission of the Boss's own login by K2's unchanged `mode_logins`; item 191's — what the run does where the venue refuses a step not measured — by §1.4, §1.6 and §4.1; item 219's — every mode under its own policy, the defect put back — by §1.5 and §3.2; item 221's — a prove's ask printed before it is sent, by `reprove_flow`; a reclaim's expectations naming every worktree §3 registers, by §9; G-PRINT's session names set apart, by §3.6; item 150's `scratch` argument, by §3.3; item 189's pseudo-terminal rule binds no mode here — none asks the Boss at a terminal: `keyid` takes the Key ID as its argument from his chat reply — and its rule of the defect put back is applied (§1.5); items 175 and 214 — the margin printed (§0.3); item 177 — refs by kind (§0.5); items 137 and 156 — the memory floors (§0.4); items 124, 132, 138, 140 and 144 — the Boss's steps and pastes (header, §3); item 216 — the deposit stops K2 (§1.6); item 222 — a rule under measurement never changed (§1.5); item 223 — the plan this TZ corrects (§1.1); item 224 — this TZ's decisions, carried by the revision. **TZ-59b:** §0 whole, §3.5 and Appendix D, whose B-DEPLOY B-ACCOUNT follows. **TZ-58:** §0.0, Kalshi's Thursday maintenance; §1.4, `SystemKeepFree=2G`; §3.5, B-KEY and the 24 hours. **The Boss's words:** none quoted; his deposit of 2026-11-29, `51` USDC, and his figure of 2026-11-30, `50` USDC for KM1, are stated as facts of his |

---

# Appendices

## Appendix A — `research/tz63-km1-account.py`, the instrument

```python file=research/tz63-km1-account.py
#!/usr/bin/env python3
"""TZ-63 - KM1's account on Kalshi: a subaccount of its own funded with the Boss's deposit, KM1's key restricted to
it, the admin key that made them deleted, and K2 reading its own subaccount alone - the instrument of this run.

On the capture host, from /root/tz63-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-63, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside; after,
                      exit 4 unless publickey alone
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files, and TZ-62's tree where its run left it, into the forensic store; an
                      earlier session's directory checked
    selftest          every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi

On the Kalshi host, from /root/tz63-work/engine, under /usr/bin/python3:
    keygen            G-KEYGEN: the admin key and KM1's key, each born here by the kernel's 32 bytes, its private
                      half 0600 and never printed; the admin key's public half printed for the Boss to register
    keyid ID          G-KEYID: the Key ID the Boss sent, read at Kalshi first - I1 it signs as the admin key, read
                      and the broad write, bound to no subaccount; I2 no other key of its name - and only then
                      written into /etc/kalshi-bot/admin/key-id; exit 4 on FAIL, nothing written
    account           G-ACCOUNT, by the admin key: A1 the admin key read and write; A2 the account's usage tier
                      Advanced, by Kalshi's own grant where it is Basic; A3 subaccount 1, made where none is; A4 and
                      A5 KM1's key registered restricted to subaccount 1, read and write::trade; A6 KM1's key reads its
                      subaccount alone; A7 K2's key as it was; exit 4 on FAIL
    fund SINCE        G-FUND, by the admin key, with K2 stopped: the deposits applied since SINCE; their credited sum
                      found as the excess of subaccount 0 over K2's own money, by K2's own functions; that sum moved
                      to subaccount 1 on shard 0, once, by a transfer whose id is written first; subaccount 1 holding
                      it and K2's money reconciled on subaccount 0; exit 4 on FAIL
    admin-delete      G-ADMIN-GONE: the admin key deleted at Kalshi, refused there, absent from the account's keys as
                      K2's key lists them, then its files removed from this host; exit 4 on FAIL

Ed25519 and Kalshi's client are TZ-58's, the transport and K2's ledger, reconciliation and host checks K2's - each
taken by name from its file beside this one, by that file's SHA-256, nothing else of either running (load_frozen).
IPv4 alone on the Kalshi host. No mode prints a private key, an address, or more of a Key ID, a deposit's or a
transfer's id than its first eight characters. No mode places, amends or cancels an order.

Written for CryptoTZ/TZ-63-km1-account.md. The TZ is the specification.
"""

import ast
import base64
import builtins
import collections
import datetime
import hashlib
import http.client
import json
import os
import re
import resource
import shutil
import socket
import ssl
import subprocess
import sys
import time
import types
import urllib.parse
import uuid
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz63: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz63-km1-account.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-30-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 78, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-63-"
OWN_TZ = "CryptoTZ/TZ-63-km1-account.md"
BRANCH = "tz-63-km1-account"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz63-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ("/root/tz62-work",)             # TZ-62's tree on the capture host, where its run left it (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
METHODS_ONLY = ["publickey"]
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# ---- the Kalshi host: where the keys live, and the account's terms (TZ-63 section 1) -----------------------------

ETC = "/etc/kalshi-bot"                     # K2's key, its Key ID, its bot's token and chat - TZ-58's directory
K2_VAR = "/var/lib/k2-bot"                  # K2's records: of them this file reads state.json alone, in fund
K2_UNIT = "k2-bot.service"
FROZEN = {"tz58": ("tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
          "k2": ("k2-bot.py", "176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1")}
FROZEN_DIRS = {"tz58": "research", "k2": "engine"}   # beside this file on the Kalshi host; in the checkout, by folder
TZ58_NAMES = ["ED_P", "ED_L", "ED_D", "ED_I", "_ed_x", "ED_GY", "ED_GX", "ED_G", "_ed_add", "_ed_mul", "_ed_enc",
              "_ed_dec", "_ed_expand", "ed_public", "ed_sign", "ed_verify", "PKCS8_PREFIX", "SPKI_PREFIX", "pem",
              "unpem", "private_pem", "public_pem", "seed_of", "pre_sign", "Reply", "err_of", "json_of", "Kalshi",
              "mask", "said", "UUID_ANY", "HEX_LONG", "os_release", "key_fingerprints"]
K2_NAMES = ["iso_epoch", "fr", "fill_row", "settle_row", "ledger", "recon_reading", "kh_checks", "resolve4", "Conn4",
            "Link", "CENTICENT", "SHARD", "SUB", "LIVE_HOSTNAME", "LIVE_HOST_KEY", "KALSHI_HOST_KEY"]
RECON_TOL = Fr(1, 100)                      # K2's own, engine/k2-bot.py: RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
UA = "btc-5m-twap-tz63"
K_HOST = "external-api.kalshi.com"          # Kalshi's recommended production host (TZ-58 section 1.6)
K_PREFIX = "/trade-api/v2"
TIMEOUT_S = 15
GAP_S, BALANCE_GAP_S = 0.1, 1.1             # K2's pacing: at most 10 requests a second, the balance once a second
RETRY_429, RETRY_WAIT_S = 5, 2.0
ADMIN_NAME, KM1_NAME, K2_NAME = "km1-admin", "km1-stockholm", "k1-stockholm"
KM1_SUB = 1                                 # KM1's subaccount - the first numbered one, made by this run
KM1_SCOPES = ["read", "write::trade"]       # it reads and trades its subaccount; it cannot transfer or manage keys
TIERS_OK = ("advanced", "expert", "premier", "paragon", "prime", "prestige")
SINCE_MIN = 1795996800                      # 2026-11-30T00:00:00Z: a deposit created since is KM1's (TZ-63 section 1.6)
READS, READ_GAP_S = 30, 1.0                 # a read after a write, again until it agrees: K2's bound
DEPOSIT_MIN_CENTS = 1000                    # Kalshi's least deposit, 10 USD: an excess below it is no deposit
FUND_READS, FUND_GAP_S = 360, 30            # G-FUND waits three hours for the deposit, read every 30 s
PEAK_BOUND = 48000000                       # bytes: above every peak of this file's modes in the Architect's runs
MEM_FLOOR = 115104000                       # MemAvailable at a Kalshi-host mode's start: 2 x ceil(PEAK_BOUND x 1.199)
DISK_FLOOR = 2147483648 + 100000000         # journald keeps 2G free on the Kalshi host (TZ-58 section 1.4)
MEM_READS, MEM_WAIT_S = 5, 60

# ---- the audit hook: TZ-63 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "methods", "scratch", "reclaim")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "fund": ("systemctl",), "selftest": ()}
NET = {"keyid": (K_HOST,), "account": (K_HOST,), "fund": (K_HOST,), "admin-delete": (K_HOST,)}
KEYS_OPENED = {"account": ("admin", "km1"), "fund": ("admin",), "admin-delete": ("admin", "k2"),
               "keygen": ("admin", "km1"), "keyid": ("admin",)}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")


class GuardError(RuntimeError):
    pass


class KPaths:
    """Every path a Kalshi-host mode reads or writes; the self-test builds one over a temporary tree."""

    def __init__(self, etc=ETC, work=WORK, k2var=K2_VAR):
        self.etc, self.work, self.k2var = etc, work, k2var
        self.admin, self.km1 = etc + "/admin", etc + "/km1"
        self.state = k2var + "/state.json"
        self.fund = work + "/fund"

    def key(self, who):
        return {"admin": self.admin + "/ed25519.key", "km1": self.km1 + "/ed25519.key",
                "k2": self.etc + "/ed25519.key"}[who]

    def pub(self, who):
        return {"admin": self.admin + "/ed25519.pub", "km1": self.km1 + "/ed25519.pub",
                "k2": self.etc + "/ed25519.pub"}[who]

    def kid(self, who):
        return {"admin": self.admin + "/key-id", "km1": self.km1 + "/key-id", "k2": self.etc + "/key-id"}[who]


KP = KPaths()
HOOK_KP = [KP]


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


def _write_ok(mode, p, kp, excl):
    """Where a mode may write - by exclusive create where it makes a key's file. Pure."""
    if mode == "selftest":
        return _under(p, WORK) or "/tz63-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    if _under(p, kp.work):
        return True
    if mode == "keygen":
        return (p in (kp.admin, kp.km1) or _under(p, kp.admin) or _under(p, kp.km1)) and (excl or p in (
            kp.admin, kp.km1))
    if mode == "keyid":
        return p == kp.kid("admin") and excl
    if mode == "account":
        return p == kp.kid("km1") and excl
    if mode == "admin-delete":
        return p in (kp.admin, kp.key("admin"), kp.pub("admin"), kp.kid("admin"))
    return False


def policy(mode, event, args, kp=None):
    """None where TZ-63 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    kp = kp or KP
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in ("fund",):
            return None
        if mode not in NET:
            return "a socket in mode %s" % mode
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if isinstance(addr, (str, bytes)) and mode in ("fund",):
            return None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if mode in NET and isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        return "a listing under a capture's or a unit's own tree" if p and any(_under(p, r) for r in PROTECTED) \
            else None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, kp, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        writing = _writing(wmode, flags)
        if p == kp.state and mode in ("fund", "selftest") and not writing:
            return None                  # K2's state, read by fund for its start and B0 alone
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or a unit's own tree"
        for who in ("admin", "km1", "k2"):
            if p == kp.key(who) and not writing and mode != "selftest" and who not in KEYS_OPENED.get(mode, ()):
                return "the %s key opened in mode %s" % (who, mode)
        if writing and not _write_ok(mode, p, kp, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args, HOOK_KP[0])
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


def load_json(path):
    t = read_text(path)
    try:
        return json.loads(t) if t is not None else None
    except ValueError:
        return None


def write_excl(path, data, mode=0o600):
    """A new file of `data`, created exclusively at `mode`, flushed to the disk."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)


def stat_of(path):
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def private_file_ok(path):
    s = stat_of(path)
    return s is not None and s[0] and s[2] & 0o077 == 0 and s[3] == os.getuid()


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def dollars(x):
    """A Fraction of dollars as a fixed-point text, six places. Pure."""
    q = abs(x)
    whole, rest = divmod(q.numerator * 1000000 // q.denominator, 1000000)
    return "%s%d.%06d" % ("-" if x < 0 else "", whole, rest)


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


def meminfo(text):
    found = {}
    for line in text.split("\n"):
        f = line.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            found[f[0][:-1]] = int(f[1]) * (1024 if len(f) > 2 and f[2] == "kB" else 1)
    return found


def floors(sleep=time.sleep):
    """At a Kalshi-host mode's start: MemAvailable read up to MEM_READS times MEM_WAIT_S apart, the first at or above
    MEM_FLOOR passing; the available bytes of / at or above DISK_FLOOR."""
    for k in range(1, MEM_READS + 1):
        m = meminfo(read_text("/proc/meminfo", "")).get("MemAvailable", 0)
        out("MemAvailable read %d: %d bytes, floor %d" % (k, m, MEM_FLOOR))
        if m >= MEM_FLOOR:
            break
        assert k < MEM_READS, "BLOCKED: MemAvailable below %d at %d reads" % (MEM_FLOOR, MEM_READS)
        sleep(MEM_WAIT_S)
    avail = fs_bytes("/")[1]
    out("available on /: %d bytes, floor %d" % (avail, DISK_FLOOR))
    assert avail >= DISK_FLOOR, "BLOCKED: %d bytes available on /, below %d" % (avail, DISK_FLOOR)

# ---- the frozen files: TZ-58's Ed25519 and client; K2's transport, ledger, reconciliation and host checks --------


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
    """The named top-level functions, classes and constants of a frozen file, compiled alone from its source after its
    bytes are asserted at `sha`; every name they read is one of them or of `env`. Nothing else of the file runs."""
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


def frozen_path(here, key):
    """A frozen file beside this one - the Kalshi host's stage - or in its own folder of the checkout. Pure."""
    name = FROZEN[key][0]
    beside = os.path.join(here, name)
    return beside if os.path.isfile(beside) else os.path.join(os.path.dirname(here), FROZEN_DIRS[key], name)


def frozen(here=None):
    """TZ-58's signing and client, and K2's transport, money and host checks, loaded once from their files."""
    if not RULES:
        here = here or os.path.dirname(os.path.abspath(__file__))
        RULES["k"] = load_frozen(frozen_path(here, "tz58"), FROZEN["tz58"][1], TZ58_NAMES,
                                 {"base64": base64, "hashlib": hashlib, "http": http, "json": json, "os": os,
                                  "re": re, "ssl": ssl, "time": time, "urllib": urllib, "UA": UA, "K_HOST": K_HOST,
                                  "K_PREFIX": K_PREFIX, "GAP_S": GAP_S, "BALANCE_GAP_S": BALANCE_GAP_S,
                                  "RETRY_429": RETRY_429, "RETRY_WAIT_S": RETRY_WAIT_S})
        RULES["2"] = load_frozen(frozen_path(here, "k2"), FROZEN["k2"][1], K2_NAMES,
                                 {"collections": collections, "datetime": datetime, "re": re, "Fr": Fr,
                                  "socket": socket, "ssl": ssl, "http": http, "time": time, "RESOLVED": RESOLVED,
                                  "COUNTS": COUNTS, "TIMEOUT_S": TIMEOUT_S, "RECON_TOL": RECON_TOL, "ETC": ETC})
    return RULES["k"], RULES["2"]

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


def key_of(keys, kid):
    """The one listed key of this id, or None. Pure."""
    found = [x for x in keys or [] if isinstance(x, dict) and x.get("api_key_id") == kid]
    return found[0] if len(found) == 1 else None


def admin_ok(k):
    """A1: the admin key listed, read and write, bound to no subaccount. Pure."""
    return k is not None and {"read", "write"} <= set(k.get("scopes") or []) and k.get("subaccount") is None


def km1_ok(k):
    """A5: KM1's key listed, restricted to subaccount KM1_SUB, read and write::trade alone, Ed25519. Pure."""
    return (k is not None and k.get("subaccount") == KM1_SUB and sorted(k.get("scopes") or []) == sorted(KM1_SCOPES)
            and k.get("key_type") in ("ed25519", None) and k.get("name") == KM1_NAME)


def k2_ok(k):
    """A7: K2's key as TZ-58 made it - read and write::trade, bound to no subaccount. Pure."""
    return (k is not None and k.get("subaccount") is None and "read" in (k.get("scopes") or []) and
            ("write::trade" in (k.get("scopes") or []) or "write" in (k.get("scopes") or [])))


def numbered_subs(rows):
    """The numbered subaccounts a balances read lists, sorted; None where it did not read. Pure."""
    if rows is None:
        return None
    return sorted({r.get("subaccount_number") for r in rows if isinstance(r, dict) and
                   isinstance(r.get("subaccount_number"), int) and r.get("subaccount_number") != 0})


def sub_balance(rows, sub, shard=0):
    """A subaccount's balance on a shard from a balances read, a Fraction; None where it is not listed. Pure."""
    found = [r for r in rows or [] if isinstance(r, dict) and r.get("subaccount_number") == sub and
             r.get("exchange_index") == shard]
    if len(found) != 1 or not isinstance(found[0].get("balance"), str):
        return None
    t = found[0]["balance"]
    return Fr(t) if re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", t) else None


def breakdown(doc):
    """A balance read's breakdown by shard, Fractions. Pure."""
    found = {}
    for x in (doc or {}).get("balance_breakdown") or []:
        if isinstance(x, dict) and isinstance(x.get("balance"), str) and \
                re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", x["balance"]):
            found[x.get("exchange_index")] = Fr(x["balance"])
    return found


def deposits_since(deps, since):
    """(applied, pending) of the deposits created at or after `since`, each in order of its creation. Pure."""
    mine = sorted((d for d in deps or [] if isinstance(d, dict) and isinstance(d.get("created_ts"), (int, float))
                   and d["created_ts"] >= since), key=lambda d: d["created_ts"])
    return [d for d in mine if d.get("status") == "applied"], [d for d in mine if d.get("status") != "applied"]


def credited(applied):
    """The two readings of what the applied deposits credited, in cents: their amounts, and their amounts less their
    fees - Kalshi's Deposit carries both and names neither as the credit. Pure."""
    gross = sum(int(d.get("amount_cents") or 0) for d in applied)
    net = sum(int(d.get("amount_cents") or 0) - int(d.get("fee_cents") or 0) for d in applied)
    return sorted({gross, net})


def fund_match(bal0, b0, led, n, cands, recon):
    """The credited sum the excess of subaccount 0 over K2's money is: the candidate closest to it, where K2's own
    reconciliation reads subaccount 0 less it reconciled; None otherwise, or where two candidates are as close.
    Pure but for K2's recon_reading."""
    if bal0 is None or not cands:
        return None
    excess = bal0 - (b0 - led["out"] + led["back"])
    ranked = sorted(cands, key=lambda c: abs(excess - Fr(c, 100)))
    if len(ranked) > 1 and abs(excess - Fr(ranked[0], 100)) == abs(excess - Fr(ranked[1], 100)):
        return None
    best = ranked[0]
    return best if best > 0 and recon(bal0 - Fr(best, 100), b0, led, n)[0] else None


def keys_after(keys, akid, k2kid, kkid):
    """D3: the admin key absent; K2's and KM1's listed as made. Pure."""
    return key_of(keys, akid) is None and k2_ok(key_of(keys, k2kid)) and km1_ok(key_of(keys, kkid))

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
    create and its SHA-256 checked - and TZ-62's the same way, where left; an earlier session's directory checked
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

# ---- the Kalshi host: identity, keys and a client ---------------------------------------------------------------


def host_keys(directory="/etc/ssh"):
    K, _T = frozen()
    found = []
    for name in sorted(os.listdir(directory) if os.path.isdir(directory) else ()):
        if name.startswith("ssh_host_") and name.endswith("_key.pub"):
            found += K.key_fingerprints(read_text(os.path.join(directory, name), ""))
    return found


def assert_kalshi_host():
    """KH by K2's own kh_checks: the Kalshi host and no other."""
    K, T = frozen()
    checks = T.kh_checks(socket.gethostname().strip().split(".")[0], K.os_release(read_text("/etc/os-release", "")),
                         sys.version.split()[0], [os.path.exists(CAPTURE_MARK), os.path.exists(PRIMARY)],
                         host_keys(), os.path.isdir(ETC))
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    assert all(checks.values()), "BLOCKED: not the Kalshi host: %s" % [c for c, v in checks.items() if not v]


def load_key(kp, who):
    """(Key ID, seed) of a key of this host's: its id a UUID, its private file 0600, its two halves agreeing."""
    K, _T = frozen()
    kid = (read_text(kp.kid(who), "") or "").strip()
    assert K.UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % kp.kid(who)
    assert private_file_ok(kp.key(who)), "BLOCKED: %s: %s" % (kp.key(who), stat_of(kp.key(who)))
    seed = K.seed_of(read_text(kp.key(who)))
    assert K.public_pem(K.ed_public(seed)) == read_text(kp.pub(who)), "BLOCKED: the %s key's halves differ" % who
    return kid, seed


def client(kp, who, link, clock=time.time, sleep=time.sleep):
    K, _T = frozen()
    kid, seed = load_key(kp, who)
    return K.Kalshi(link, kid, seed, clock=clock, sleep=sleep), kid


def pages(c, path, query, key, cap=50):
    """Every item of a cursored read, at most `cap` pages; None where a page does not read."""
    found, cursor = [], ""
    for _n in range(cap):
        q = dict(query)
        if cursor:
            q["cursor"] = cursor
        r = c.call("GET", path, query=q)
        if r.status != 200 or not isinstance(r.doc, dict):
            return None
        found += [x for x in r.doc.get(key) or [] if isinstance(x, dict)]
        cursor = r.doc.get("cursor") or ""
        if not cursor:
            return found
    return None


def said_of(r):
    K, _T = frozen()
    return K.said(r.doc) if r.doc is not None else (r.err or "")


def print_checks(name, checks):
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    ok = all(checks.values())
    out("%s %s: %d of %d" % (name, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    return ok

# ---- the Kalshi host's flows ----------------------------------------------------------------------------------------


def keygen_flow(kp, urandom=os.urandom):
    """G-KEYGEN: the admin key and KM1's, each born here by the kernel's 32 bytes - its directory 0700, its two files
    0600 by exclusive create, its private file read back to the same public half, its signature verified and one bit
    changed refused. Returns (checks, the admin key's public PEM, the two keys' public DER SHA-256)."""
    K, _T = frozen()
    for d in (kp.admin, kp.km1):
        assert not os.path.exists(d), "BLOCKED: %s exists: no key is ever made over another" % d
    checks, pems, ders = collections.OrderedDict(), {}, {}
    for who, d in (("admin", kp.admin), ("km1", kp.km1)):
        os.mkdir(d, 0o700)
        os.chmod(d, 0o700)
        seed = urandom(32)
        pub = K.ed_public(seed)
        write_excl(kp.key(who), K.private_pem(seed).encode("ascii"))
        write_excl(kp.pub(who), K.public_pem(pub).encode("ascii"))
        st, me = os.stat(d), os.getuid()
        checks["%s a its directory 0700 and both files 0600, this user's" % who] = (
            (st.st_mode & 0o7777, st.st_uid) == (0o700, me) and stat_of(kp.key(who))[2:] == (0o600, me)
            and stat_of(kp.pub(who))[2:] == (0o600, me))
        back = K.seed_of(read_text(kp.key(who)))
        checks["%s b its private file read back to the same public half" % who] = (
            back == seed and K.public_pem(K.ed_public(back)) == read_text(kp.pub(who)))
        msg = b"TZ-63 G-KEYGEN " + who.encode("ascii")
        sig = K.ed_sign(seed, msg)
        checks["%s c its signature verified, one bit changed refused" % who] = (
            K.ed_verify(pub, msg, sig) and not K.ed_verify(pub, msg, bytes([sig[0] ^ 1]) + sig[1:]))
        pems[who] = K.public_pem(pub)
        ders[who] = sha256_bytes(K.SPKI_PREFIX + pub)
    return checks, pems["admin"], ders


def account_flow(kp, link, clock=time.time, sleep=time.sleep):
    """G-ACCOUNT, A1 to A7, by the admin key - each step reading first what it would make, so that a second run
    makes nothing twice. Returns (checks, facts)."""
    K, _T = frozen()
    a, akid = client(kp, "admin", link, clock, sleep)
    checks, facts = collections.OrderedDict(), {}
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    me = key_of(keys, akid)
    facts["admin"] = {"status": r.status, "scopes": sorted(me.get("scopes") or []) if me else None,
                      "subaccount": me.get("subaccount") if me else "absent"}
    checks["A1 the admin key listed, read and write, bound to no subaccount"] = admin_ok(me)
    if not checks["A1 the admin key listed, read and write, bound to no subaccount"]:
        return checks, facts
    # A2 the usage tier: Advanced or above, by Kalshi's own permanent grant where it is Basic
    lim = a.call("GET", "/account/limits")
    tier0 = lim.doc.get("usage_tier") if lim.status == 200 and isinstance(lim.doc, dict) else None
    up = None
    if tier0 not in TIERS_OK:
        u = a.call("POST", "/account/api_usage_level/upgrade", body={})
        up = (u.status, said_of(u) if u.status != 201 else "")
        lim = a.call("GET", "/account/limits")
    tier = lim.doc.get("usage_tier") if lim.status == 200 and isinstance(lim.doc, dict) else None
    facts["tier"] = {"before": tier0, "upgrade": up, "after": tier,
                     "grants": (lim.doc or {}).get("grants") if isinstance(lim.doc, dict) else None}
    checks["A2 the account's usage tier Advanced or above"] = tier in TIERS_OK
    if not checks["A2 the account's usage tier Advanced or above"]:
        return checks, facts
    # A3 subaccount 1: made where no numbered subaccount is
    rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
    before = numbered_subs(rows)
    made = None
    if before == []:
        c = a.call("POST", "/portfolio/subaccounts", body={})
        made = (c.status, (c.doc or {}).get("subaccount_number") if isinstance(c.doc, dict) else said_of(c))
    after = before
    for _n in range(READS):
        rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
        after = numbered_subs(rows)
        if after == [KM1_SUB]:
            break
        sleep(READ_GAP_S)
    facts["subaccounts"] = {"before": before, "made": made, "after": after,
                            "km1 balance": None if rows is None else str(sub_balance(rows, KM1_SUB))}
    checks["A3 subaccount 1 exists, and no other numbered subaccount"] = (
        (after == [KM1_SUB] and (made is None or made == (201, KM1_SUB))) or
        (after == [] and made == (201, KM1_SUB)))        # a pair Kalshi lists only once it is funded
    if not checks["A3 subaccount 1 exists, and no other numbered subaccount"]:
        return checks, facts
    # A4 KM1's key: registered by its public half, restricted to subaccount 1, read and write::trade
    kkid, how = (read_text(kp.kid("km1"), "") or "").strip() or None, "kept"
    if kkid is None:
        c = a.call("POST", "/api_keys", body={"name": KM1_NAME, "public_key": read_text(kp.pub("km1")),
                                              "scopes": KM1_SCOPES, "subaccount": KM1_SUB})
        how = "%s %s" % (c.status, "" if c.status == 201 else said_of(c))
        if c.status == 201 and isinstance(c.doc, dict):
            kkid = c.doc.get("api_key_id")
        elif c.status == 0 or c.status >= 500:
            r = a.call("GET", "/api_keys")
            named = [x for x in (r.doc or {}).get("api_keys") or [] if isinstance(x, dict) and
                     x.get("name") == KM1_NAME and x.get("subaccount") == KM1_SUB] if r.status == 200 else []
            kkid = named[0].get("api_key_id") if len(named) == 1 else None
            how += "; looked up by its name: %d found" % len(named)
        if isinstance(kkid, str) and K.UUID_ANY.fullmatch(kkid):
            write_excl(kp.kid("km1"), (kkid + "\n").encode("ascii"))
        else:
            kkid = None
    facts["km1 key"] = {"id": K.mask(kkid), "how": how}
    checks["A4 KM1's key registered, its Key ID written"] = kkid is not None and os.path.isfile(kp.kid("km1"))
    if kkid is None:
        return checks, facts
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    kx = key_of(keys, kkid)
    facts["km1 listed"] = None if kx is None else {x: kx.get(x) for x in ("name", "scopes", "subaccount", "key_type")}
    checks["A5 KM1's key listed: subaccount 1, read and write::trade alone, Ed25519"] = km1_ok(kx)
    # A6 KM1's key reads its own subaccount and no other
    m, _kid = client(kp, "km1", link, clock, sleep)
    b1 = m.call("GET", "/portfolio/balance")
    s1 = m.call("GET", "/portfolio/subaccounts/balances")
    b0 = m.call("GET", "/portfolio/balance", query={"subaccount": 0})
    s1subs = sorted({x.get("subaccount_number") for x in (s1.doc or {}).get("subaccount_balances") or []
                     if isinstance(x, dict)}) if s1.status == 200 and isinstance(s1.doc, dict) else None
    facts["km1 reads"] = {"balance": (b1.status, {k: str(v) for k, v in breakdown(b1.doc).items()}
                                      if b1.status == 200 else said_of(b1)),
                          "subaccounts": (s1.status, s1subs), "subaccount 0": (b0.status, said_of(b0))}
    a6 = "A6 KM1's key reads its subaccount alone: its balance, no subaccount's balances but 1's, subaccount 0 refused"
    checks[a6] = (b1.status == 200 and s1subs is not None and set(s1subs) <= {KM1_SUB} and 400 <= b0.status < 500 and
                  b0.status != 429)
    if not (km1_ok(kx) and checks[a6]):
        d = a.call("DELETE", "/api_keys/" + kkid)
        facts["km1 deleted"] = (d.status, "" if d.status in (200, 204) else said_of(d))
        out("KM1's key not as made: deleted at Kalshi by the admin key, %s" % (facts["km1 deleted"],))
    # A7 K2's key, as it was
    k2kid = (read_text(kp.kid("k2"), "") or "").strip()
    kk = key_of(keys, k2kid)
    facts["k2 listed"] = None if kk is None else {x: kk.get(x) for x in ("name", "scopes", "subaccount", "key_type")}
    checks["A7 K2's key listed as TZ-58 made it, bound to no subaccount"] = k2_ok(kk)
    net = a.call("GET", "/portfolio/subaccounts/netting")
    facts["netting"] = (net.status, (net.doc if net.status == 200 else said_of(net)))
    return checks, facts


def k2_money(c, kp):
    """K2's money on subaccount 0 by K2's own functions over the venue's records read naming subaccount 0: (B0, its
    fills, its settlements, its ledger, the record count); None where a read did not read."""
    _K, T = frozen()
    st = load_json(kp.state) or {}
    assert isinstance(st.get("start_ts"), int) and isinstance(st.get("b0"), str), "BLOCKED: no state of K2's"
    start = st["start_ts"]
    fs = pages(c, "/portfolio/fills", {"min_ts": start - 60, "limit": 1000, "subaccount": T.SUB}, "fills")
    ss = pages(c, "/portfolio/settlements", {"min_ts": start - 60, "limit": 1000, "subaccount": T.SUB}, "settlements")
    if fs is None or ss is None:
        return None
    fills, settles = {}, {}
    for f in fs:
        row = T.fill_row(f)
        assert row is not None, "BLOCKED: a fill on subaccount 0 K2's rules cannot read"
        fills[row["id"]] = row
    for s in ss:
        row = T.settle_row(s)
        assert row is not None, "BLOCKED: a settlement on subaccount 0 K2's rules cannot read"
        settles[row["ticker"]] = row
    return Fr(st["b0"]), fills, settles, T.ledger(fills, settles), len(fills) + len(settles)


def sub0_shard0(c):
    r = c.call("GET", "/portfolio/balance", query={"subaccount": 0})
    return breakdown(r.doc) if r.status == 200 and isinstance(r.doc, dict) else None


def k2_active():
    rc, so, _se = run(["systemctl", "show", K2_UNIT, "-p", "ActiveState", "--value"])
    return so.strip()


def fund_flow(kp, link, since, clock=time.time, sleep=time.sleep, reads=FUND_READS, gap=FUND_GAP_S,
              k2_state=k2_active):
    """G-FUND, F0 to F6, by the admin key. Returns (checks, facts)."""
    K, T = frozen()
    a, _akid = client(kp, "admin", link, clock, sleep)
    checks, facts = collections.OrderedDict(), {}
    state = k2_state()
    facts["k2 unit"] = state
    checks["F0 K2's unit not active"] = state not in ("active", "activating", "reloading", "deactivating")
    if not checks["F0 K2's unit not active"]:
        return checks, facts
    target, asked, last, unread, steady = None, False, {}, 0, None
    for i in range(1, reads + 1):
        deps = pages(a, "/portfolio/deposits", {"limit": 100}, "deposits")
        unread = unread + 1 if deps is None else 0
        applied, pending = deposits_since(deps, since)
        for d in applied + pending:
            line = "%s %s %s %s cents, fee %s, created %s, finalized %s" % (
                K.mask(d.get("id")), d.get("status"), d.get("type"), d.get("amount_cents"), d.get("fee_cents"),
                utc(d["created_ts"]), utc(d["finalized_ts"]) if isinstance(d.get("finalized_ts"), (int, float))
                else "-")
            if line != last.get(d.get("id")):
                out("DEPOSIT %s" % line)
                last[d.get("id")] = line
        if deps is None and unread >= 2:
            m = k2_money(a, kp)
            bd = sub0_shard0(a)
            if m is not None and bd is not None and bd.get(0) is not None:
                b0, _f, _s, led, n = m
                excess = bd[0] - (b0 - led["out"] + led["back"])
                cents = round(excess * 100) if excess > 0 else 0
                out("FUND read %d: the deposits do not read, %d reads running; the excess on shard 0 %s" % (
                    i, unread, dollars(excess)))
                if not asked:
                    out("ASK the Boss: deposit now - USDC, on the network he used on 2026-11-29; read every %d s for "
                        "%d s" % (gap, gap * reads))
                    asked = True
                if cents >= DEPOSIT_MIN_CENTS and steady == cents and T.recon_reading(
                        bd[0] - Fr(cents, 100), b0, led, n)[0]:
                    target = cents
                    facts["match"] = {"applied": None, "credited": None, "excess": dollars(excess), "read": i}
                    out("FUND the excess itself, %d cents, steady over two reads: the credited sum" % cents)
                    break
                steady = cents
        elif deps is None:
            out("FUND read %d: the deposits did not read" % i)
        elif not applied:
            if not asked:
                out("ASK the Boss: deposit now - USDC, on the network he used on 2026-11-29; read every %d s for %d "
                    "s" % (gap, gap * reads))
                asked = True
        else:
            m1 = k2_money(a, kp)
            bd = sub0_shard0(a)
            m2 = k2_money(a, kp)
            if m1 is None or m2 is None or bd is None or (m1[1], m1[2]) != (m2[1], m2[2]):
                out("FUND read %d: K2's records moved, or did not read, between two reads; read again" % i)
            else:
                b0, _f, _s, led, n = m2
                cands = credited(applied)
                bal0 = bd.get(0)
                t = fund_match(bal0, b0, led, n, cands, T.recon_reading)
                excess = None if bal0 is None else bal0 - (b0 - led["out"] + led["back"])
                out("FUND read %d: %d applied since %s, credited %s cents; subaccount 0 by shard %s; K2's money "
                    "B0 %s out %s back %s; the excess on shard 0 %s; %s" % (
                        i, len(applied), utc(since), cands, {k: dollars(v) for k, v in sorted(bd.items())},
                        dollars(b0), dollars(led["out"]), dollars(led["back"]),
                        "unread" if excess is None else dollars(excess),
                        "the credited sum %d cents" % t if t else "no candidate reconciles"))
                other = [k for k, v in bd.items() if k != 0 and any(abs(v - Fr(c, 100)) <= RECON_TOL for c in cands)]
                if other:
                    out("DEPOSIT on shard %s, not shard 0: the Boss moves it to Default (index 0) in Kalshi's Exchange "
                        "Indexes settings" % other)
                facts["match"] = {"applied": len(applied), "credited": cands, "excess": None if excess is None
                                  else dollars(excess), "read": i}
                if t:
                    target = t
                    break
        if i < reads:
            sleep(gap)
    checks["F1 a deposit applied since %s, its credited sum the excess of subaccount 0 over K2's money" %
           utc(since)] = target is not None
    if target is None:
        return checks, facts
    # the transfer, once: its id written before it is sent, the same id sent again where its answer was lost
    os.makedirs(kp.fund, mode=0o700, exist_ok=True)
    tid_path = kp.fund + "/transfer-id"
    if os.path.exists(tid_path):
        tid = (read_text(tid_path) or "").strip()
    else:
        tid = str(uuid.uuid4())
        write_excl(tid_path, (tid + "\n").encode("ascii"))
    body = {"client_transfer_id": tid, "from_subaccount": 0, "to_subaccount": KM1_SUB, "amount_cents": target,
            "exchange_index": 0}
    answers = []
    for _n in range(3):
        r = a.call("POST", "/portfolio/subaccounts/transfer", body=body)
        answers.append(r.status)
        if r.status in (200, 201, 409):
            break
        if r.status != 0 and r.status < 500:
            break
        sleep(READ_GAP_S)
    facts["transfer"] = {"id": K.mask(tid), "cents": target, "answers": answers}
    out("TRANSFER %s cents from subaccount 0 to %d on shard 0, id %s: answers %s" % (target, KM1_SUB, K.mask(tid),
                                                                                    answers))
    checks["F2 the transfer answered 200, or 409 for this id sent before"] = bool(answers) and answers[-1] in (
        200, 201, 409)
    # the balances read until subaccount 1 holds the sum and K2's money reconciles on subaccount 0
    s1, rec, nread = None, None, None
    for n in range(1, READS + 1):
        rows = pages(a, "/portfolio/subaccounts/balances", {}, "subaccount_balances", cap=1)
        s1 = sub_balance(rows, KM1_SUB)
        m = k2_money(a, kp)
        bd = sub0_shard0(a)
        if m is not None and bd is not None:
            b0, _f, _s, led, cnt = m
            rec = T.recon_reading(bd.get(0), b0, led, cnt)
        if s1 == Fr(target, 100) and rec is not None and rec[0]:
            nread = n
            break
        sleep(READ_GAP_S)
    facts["after"] = {"subaccount 1": None if s1 is None else dollars(s1),
                      "k2 diff": None if rec is None or rec[1] is None else dollars(rec[1]), "read": nread}
    checks["F3 subaccount 1 holds the credited sum on shard 0"] = s1 == Fr(target, 100)
    checks["F4 K2's money reconciles on subaccount 0, by K2's own reconciliation"] = rec is not None and rec[0] is True
    tr = pages(a, "/portfolio/subaccounts/transfers", {"limit": 100}, "transfers", cap=1)
    mine = [x for x in tr or [] if x.get("from_subaccount") == 0 and x.get("to_subaccount") == KM1_SUB and
            x.get("amount_cents") == target and (x.get("created_ts") or 0) >= since]
    facts["transfers listed"] = None if tr is None else len(mine)
    checks["F5 the transfer listed once among the account's transfers"] = len(mine) == 1
    return checks, facts


def delete_flow(kp, link, clock=time.time, sleep=time.sleep):
    """G-ADMIN-GONE, D1 to D4: the admin key deleted at Kalshi and refused there, absent from the account's keys as
    K2's key lists them, then its three files removed. Returns (checks, facts)."""
    K, _T = frozen()
    checks, facts = collections.OrderedDict(), {}
    a, akid = client(kp, "admin", link, clock, sleep)
    d = a.call("DELETE", "/api_keys/" + akid)
    facts["delete"] = (d.status, "" if d.status in (200, 204) else said_of(d))
    checks["D1 the admin key's deletion answered 204, or the key gone already"] = d.status in (200, 204, 401, 404)
    gone = None
    for n in range(1, READS + 1):
        r = a.call("GET", "/api_keys")
        if r.status == 401:
            gone = n
            break
        sleep(READ_GAP_S)
    facts["refused at read"] = gone
    checks["D2 a request signed by the admin key refused, 401"] = gone is not None
    k2, k2kid = client(kp, "k2", link, clock, sleep)
    r = k2.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    kkid = (read_text(kp.kid("km1"), "") or "").strip()
    facts["keys"] = None if keys is None else [
        {"id": K.mask(x.get("api_key_id")), "name": x.get("name"), "scopes": x.get("scopes"),
         "subaccount": x.get("subaccount")} for x in keys]
    checks["D3 the account's keys as K2's key lists them: K2's and KM1's as made, none of the admin's id, name"] = (
        keys is not None and keys_after(keys, akid, k2kid, kkid) and
        not [x for x in keys if isinstance(x, dict) and x.get("name") == ADMIN_NAME])
    for p in (kp.key("admin"), kp.pub("admin"), kp.kid("admin")):
        if os.path.exists(p):
            os.remove(p)
    if os.path.isdir(kp.admin):
        os.rmdir(kp.admin)
    checks["D4 the admin key's files removed from this host"] = not os.path.exists(kp.admin)
    return checks, facts

# ---- the Kalshi host's modes ----------------------------------------------------------------------------------------


def mode_keygen(kp=KP, urandom=os.urandom):
    if kp is KP:
        assert_kalshi_host()
        floors()
    checks, pem_admin, ders = keygen_flow(kp, urandom)
    ok = print_checks("G-KEYGEN", checks)
    out("PUBLIC KEY of %s, to register in the Boss's Kalshi account - its private half stays in %s:" % (
        ADMIN_NAME, kp.key("admin")))
    for ln in pem_admin.rstrip("\n").split("\n"):
        out("  " + ln)
    out("the public keys' SHA-256, of their DER: %s %s, %s %s" % (ADMIN_NAME, ders["admin"], KM1_NAME, ders["km1"]))
    assert ok, "BLOCKED: G-KEYGEN %d of %d" % (sum(checks.values()), len(checks))
    return 0


def keyid_flow(kp, link, kid, clock=time.time, sleep=time.sleep):
    """G-KEYID: the Key ID the Boss sent, read at Kalshi before it is written - I1 the key it names signs as the
    admin key, holds read and the broad write, and is bound to no subaccount; I2 no other key is named km1-admin.
    Kalshi's web form may register a pasted key with child scopes alone, and a child scope never grants its parent,
    so the file is written only where both hold - a registration without the broad write is asked again before
    anything else runs. Returns (checks, facts)."""
    K, _T = frozen()
    assert K.UUID_ANY.fullmatch(kid or ""), "keyid takes the Key ID Kalshi showed, a UUID"
    assert private_file_ok(kp.key("admin")), "BLOCKED: %s: %s" % (kp.key("admin"), stat_of(kp.key("admin")))
    seed = K.seed_of(read_text(kp.key("admin")))
    assert K.public_pem(K.ed_public(seed)) == read_text(kp.pub("admin")), "BLOCKED: the admin key's halves differ"
    assert not os.path.exists(kp.kid("admin")), "BLOCKED: %s exists" % kp.kid("admin")
    a = K.Kalshi(link, kid, seed, clock=clock, sleep=sleep)
    r = a.call("GET", "/api_keys")
    keys = r.doc.get("api_keys") if r.status == 200 and isinstance(r.doc, dict) else None
    me = key_of(keys, kid)
    named = sorted(str(x.get("api_key_id")) for x in keys or [] if isinstance(x, dict) and x.get("name") == ADMIN_NAME)
    facts = {"status": r.status, "said": "" if r.status == 200 else said_of(r),
             "scopes": sorted(me.get("scopes") or []) if me else None,
             "subaccount": me.get("subaccount") if me else "absent", "keys named km1-admin": len(named)}
    checks = collections.OrderedDict()
    checks["I1 the Key ID signs as the admin key: read and write, bound to no subaccount"] = admin_ok(me)
    checks["I2 no other key named km1-admin"] = keys is not None and named == [kid]
    if all(checks.values()):
        write_excl(kp.kid("admin"), (kid + "\n").encode("ascii"))
        facts["written"] = "%s %s" % (kp.kid("admin"), oct(stat_of(kp.kid("admin"))[2]))
    else:
        out("ASK the Boss: register km1-admin again - Kalshi answered %s; its scopes %s; keys named km1-admin %d" % (
            r.status, facts["scopes"], len(named)))
    return checks, facts


def mode_keyid(kid, kp=KP, transport=None, **kw):
    return venue_mode("G-KEYID", keyid_flow, kp, transport, args=(kid,), **kw)


def venue_mode(name, flow, kp, transport, args=(), **kw):
    """A Kalshi-host mode that reads the venue: the host, the floors, its flow, its checks printed."""
    _K, T = frozen()
    if transport is None:
        assert_kalshi_host()
        floors()
        transport = T.Link(K_HOST)
    checks, facts = flow(kp, transport, *args, **kw)
    for k, v in facts.items():
        out("%s %s" % (name.upper(), masked(json.dumps({k: v}, sort_keys=True, default=str))))
    return 0 if print_checks(name, checks) else 4


def mode_account(kp=KP, transport=None, **kw):
    return venue_mode("G-ACCOUNT", account_flow, kp, transport, **kw)


def mode_fund(since, kp=KP, transport=None, **kw):
    s = int(since)
    assert s >= SINCE_MIN, "fund takes an instant at or after %d, 2026-11-30T00:00:00Z" % SINCE_MIN
    return venue_mode("G-FUND", fund_flow, kp, transport, args=(s,), **kw)


def mode_delete(kp=KP, transport=None, **kw):
    return venue_mode("G-ADMIN-GONE", delete_flow, kp, transport, **kw)

# ---- the self-test: literals, temporary trees and an in-process stand-in of Kalshi -------------------------------


class FakeKalshi:
    """Kalshi's Trade API as this file's flows use it, in process: each key's Ed25519 signature verified, keys with
    scopes and subaccounts - a restricted key refused every subaccount but its own and every key's endpoint - the
    usage tier and its grant, subaccounts and their balances on shard 0, transfers idempotent on their id, deposits
    applied after a number of reads, and K2's fills and settlements on subaccount 0."""

    def __init__(self, K, clock, tier="basic"):
        self.K, self.clock, self.tier = K, clock, tier
        self.keys, self.subs, self.other = {}, {0: Fr(0)}, {}
        self.deposits, self.transfers, self.fills, self.settles = [], [], [], []
        self.tids, self.log, self.lose_next, self.apply_at = set(), [], None, None
        self.dep_reads, self.upgrade_ok, self.n, self.dep_broken, self.ignore_sub = 0, True, 0, False, False

    def add_key(self, kid, pub, name, scopes, subaccount=None):
        self.keys[kid] = {"pub": pub, "name": name, "scopes": list(scopes), "subaccount": subaccount}

    def reply(self, status, doc):
        return status, {"date": "x"}, b"" if doc is None else json.dumps(doc).encode("utf-8"), None, 2

    def err(self, status, code):
        return self.reply(status, {"error": {"code": code, "message": code, "details": ""}})

    def rows(self, only=None):
        return [{"subaccount_number": s, "exchange_index": 0, "balance": "%.4f" % float(b), "updated_ts": 1}
                for s, b in sorted(self.subs.items()) if only is None or s == only]

    def __call__(self, method, host, path_qs, headers, body=None, timeout=None):
        h = dict(headers)
        path, _q, qs = path_qs.partition("?")
        q = dict(urllib.parse.parse_qsl(qs))
        p = path[len(K_PREFIX):]
        self.log.append((method, p))
        kid = h.get("KALSHI-ACCESS-KEY")
        k = self.keys.get(kid)
        if k is None or not self.K.ed_verify(k["pub"], self.K.pre_sign(h["KALSHI-ACCESS-TIMESTAMP"], method, path_qs),
                                             base64.b64decode(h["KALSHI-ACCESS-SIGNATURE"])):
            return self.err(401, "authentication_error")
        doc = json.loads(body.decode("utf-8")) if body else {}
        locked, write = k["subaccount"], "write" in k["scopes"]
        if locked is not None:
            if "subaccount" in q and int(q["subaccount"]) != locked:
                return self.err(400, "subaccount_not_allowed")
            if p.startswith("/api_keys") or (method == "POST" and p.startswith("/portfolio/subaccounts")) or \
                    p.startswith("/account/api_usage_level"):
                return self.err(403, "forbidden_for_restricted_key")
        sub = int(q["subaccount"]) if "subaccount" in q else locked
        rv = self.serve(method, p, q, doc, kid, locked, write, k, sub)
        if self.lose_next == (method, p):
            self.lose_next = None
            raise OSError(104, "connection reset")
        return rv

    def serve(self, method, p, q, doc, kid, locked, write, k, sub):
        if method == "GET" and p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": i, "name": x["name"], "scopes": x["scopes"],
                                                  "subaccount": x["subaccount"], "key_type": "ed25519"}
                                                 for i, x in sorted(self.keys.items())],
                                    "api_key_region_expiration_ts": 1796556033})
        if method == "POST" and p == "/api_keys":
            if not write:
                return self.err(403, "missing_write_scope")
            self.n += 1
            nk = "%08x-1111-4111-8111-%012x" % (self.n, self.n)
            der = self.K.unpem(doc["public_key"], "PUBLIC KEY")
            self.add_key(nk, der[len(self.K.SPKI_PREFIX):], doc["name"], doc.get("scopes") or ["read", "write"],
                         None if self.ignore_sub else doc.get("subaccount"))
            return self.reply(201, {"api_key_id": nk})
        if method == "DELETE" and p.startswith("/api_keys/"):
            t = p.rsplit("/", 1)[1]
            if not write:
                return self.err(403, "missing_write_scope")
            if t not in self.keys:
                return self.err(404, "not_found")
            del self.keys[t]
            return self.reply(204, None)
        if method == "GET" and p == "/account/limits":
            g = [{"exchange_instance": "event_contract", "level": "advanced", "source": "manual"}] \
                if self.tier != "basic" else []
            return self.reply(200, {"usage_tier": self.tier, "read": {"refill_rate": 200, "bucket_capacity": 200},
                                    "write": {"refill_rate": 100, "bucket_capacity": 100}, "grants": g})
        if method == "POST" and p == "/account/api_usage_level/upgrade":
            if not self.upgrade_ok:
                return self.err(403, "no_api_order_found")
            self.tier = "advanced"
            return self.reply(201, None)
        if method == "GET" and p == "/portfolio/subaccounts/balances":
            return self.reply(200, {"subaccount_balances": self.rows(locked)})
        if method == "POST" and p == "/portfolio/subaccounts":
            if not write:
                return self.err(403, "missing_write_scope")
            if self.tier == "basic":
                return self.err(403, "subaccount_creation_requires_advanced_api_usage_level")
            n = max(self.subs) + 1
            self.subs[n] = Fr(0)
            return self.reply(201, {"subaccount_number": n})
        if method == "POST" and p == "/portfolio/subaccounts/transfer":
            if not (write or "write::transfer" in k["scopes"]):
                return self.err(403, "missing_transfer_scope")
            if doc["client_transfer_id"] in self.tids:
                return self.err(409, "duplicate_client_transfer_id")
            amt = Fr(doc["amount_cents"], 100)
            f, t = doc["from_subaccount"], doc["to_subaccount"]
            if self.subs.get(f, Fr(0)) < amt or t not in self.subs:
                return self.err(400, "insufficient_balance")
            self.subs[f] -= amt
            self.subs[t] += amt
            self.tids.add(doc["client_transfer_id"])
            self.transfers.append({"transfer_id": "t-%d" % len(self.transfers), "from_subaccount": f,
                                   "to_subaccount": t, "amount_cents": doc["amount_cents"], "exchange_index": 0,
                                   "created_ts": int(self.clock())})
            return self.reply(200, {})
        if method == "GET" and p == "/portfolio/subaccounts/transfers":
            return self.reply(200, {"transfers": list(self.transfers), "cursor": ""})
        if method == "GET" and p == "/portfolio/subaccounts/netting":
            return self.reply(200, {"netting_configs": [{"subaccount_number": s, "enabled": False,
                                                         "exchange_index": 0} for s in sorted(self.subs)]})
        if method == "GET" and p == "/portfolio/deposits":
            if self.dep_broken:
                return self.err(500, "internal_error")
            self.dep_reads += 1
            for d in self.deposits:
                if d["status"] == "pending" and self.apply_at is not None and self.dep_reads >= self.apply_at:
                    d["status"], d["finalized_ts"] = "applied", int(self.clock())
                    self.subs[0] += Fr(d["amount_cents"] - d["fee_cents"], 100)
            return self.reply(200, {"deposits": [dict(d) for d in self.deposits], "cursor": ""})
        if method == "GET" and p == "/portfolio/balance":
            s = sub or 0
            bd = [{"exchange_index": 0, "balance": "%.4f" % float(self.subs.get(s, Fr(0)))}]
            bd += [{"exchange_index": e, "balance": "%.4f" % float(v)} for e, v in sorted(self.other.items())
                   if s == 0]
            return self.reply(200, {"balance": int(self.subs.get(s, Fr(0)) * 100), "balance_breakdown": bd})
        if method == "GET" and p == "/portfolio/fills":
            return self.reply(200, {"fills": [dict(f) for f in self.fills if not sub], "cursor": ""})
        if method == "GET" and p == "/portfolio/settlements":
            return self.reply(200, {"settlements": [dict(s) for s in self.settles if not sub], "cursor": ""})
        return self.err(404, "not_found")


def iso_of(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Clock:
    def __init__(self, t):
        self.t = float(t)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    class under:
        """A flow under its own mode's audit policy, as its host runs it (map section 7 item 219)."""

        def __init__(self, mode):
            self.mode = mode

        def __enter__(self):
            MODE[0] = self.mode

        def __exit__(self, *exc):
            MODE[0] = "selftest"

    # the capture host's readings, TZ-59b's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-62-km0-maker.md", "CryptoReports/TZ-62-km0-maker-report.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-63-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-63-km1-account-report.md"], OWN_TZ)[0], "NUMBER")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-63-km1-account\nd\trefs/pull/59/head\n"
                             "e\trefs/tags/rewardbook-streams-2026-11-30T00\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(methods_of("debug1: Authentications that can continue: publickey\nx\ndebug1: Authentications that can "
                  "continue: publickey\n") == ["publickey"], "the methods, each once")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000 and MEM_FLOOR == 2 * -(-PEAK_BOUND * 1199 // 1000) and DISK_FLOOR == 2247483648,
       "the floors")
    ok(reclaimable(WORK) and all(reclaimable(t) for t in EARLIER) and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree and TZ-62's")
    ok(utc(SINCE_MIN) == "2026-11-30T00:00:00Z" and masked("a 9238c066-0000-4000-8000-000000000001 b") ==
       "a 9238c066... b" and dollars(Fr(-1, 3)) == "-0.333333" and dollars(Fr(5000, 100)) == "50.000000",
       "the instant, a masked UUID, dollars")
    # the hook
    kp_t = KPaths(etc="/tmp/tz63-selftest-x/etc", work="/tmp/tz63-selftest-x/work", k2var="/tmp/tz63-selftest-x/k2")
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET), kp_t), "a socket in fingerprint"),
                   (policy("account", "socket.__new__", (None, socket.AF_INET6), kp_t), "IPv6"),
                   (policy("account", "socket.getaddrinfo", ("evil.example", 443, socket.AF_INET), kp_t),
                    "a lookup of another host"),
                   (policy("keygen", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t), "keygen's network"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"]), kp_t), "ssh in number"),
                   (policy("account", "subprocess.Popen", ("systemctl", ["systemctl"]), kp_t), "a process in account"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None), kp_t), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/l1-bot/x", "r", None), kp_t), "another unit's tree"),
                   (policy("fund", "open", (kp_t.state, "w", None), kp_t), "K2's state written"),
                   (policy("account", "open", ("/var/lib/k2-bot/orders.jsonl", "r", None), kp_t), "K2's records"),
                   (policy("fund", "open", (kp_t.key("km1"), "r", None), kp_t), "KM1's key in fund"),
                   (policy("account", "open", (kp_t.key("k2"), "r", None), kp_t), "K2's key in account"),
                   (policy("keyid", "open", (kp_t.kid("admin"), "w", None), kp_t), "a Key ID not by exclusive create"),
                   (policy("keyid", "open", (kp_t.key("km1"), "r", None), kp_t), "KM1's key in keyid"),
                   (policy("account", "open", (kp_t.kid("admin"), "xb", None), kp_t), "the admin Key ID in account"),
                   (policy("keygen", "open", (kp_t.etc + "/ed25519.key", "xb", None), kp_t), "K2's key made over")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("account", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t) is None and
       policy("fund", "open", (kp_t.state, "r", None), kp_t) is None and
       policy("keygen", "open", (kp_t.key("admin"), "xb", None), kp_t) is None and
       policy("keyid", "open", (kp_t.kid("admin"), "xb", None), kp_t) is None and
       policy("keyid", "socket.getaddrinfo", (K_HOST, 443, socket.AF_INET), kp_t) is None and
       policy("keyid", "open", (kp_t.key("admin"), "r", None), kp_t) is None and
       policy("account", "open", (kp_t.kid("km1"), "xb", None), kp_t) is None and
       policy("admin-delete", "os.remove", (kp_t.key("admin"),), kp_t) is None and
       policy("admin-delete", "open", (kp_t.key("k2"), "r", None), kp_t) is None and
       policy("reclaim", "open", (FORENSICS + "/x", "xb", None), kp_t) is None and
       policy("methods", "subprocess.Popen", ("ssh", ["ssh"]), kp_t) is None,
       "the hook allows each mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR), kp_t) is None for m in
           CAPTURE_MODES + ("keygen", "keyid", "account", "fund", "admin-delete", "selftest")) and
       policy("fund", "open", ("/dev/sda", None, os.O_RDWR), kp_t) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the pure readings of the Kalshi host's flows
    _K, T = frozen()
    ok(admin_ok({"scopes": ["read", "write"], "subaccount": None}) and
       not admin_ok({"scopes": ["read", "write::trade"], "subaccount": None}) and
       not admin_ok({"scopes": ["read", "write"], "subaccount": 1}) and not admin_ok(None), "A1's reading")
    ok(km1_ok({"name": KM1_NAME, "scopes": ["write::trade", "read"], "subaccount": 1, "key_type": "ed25519"}) and
       not km1_ok({"name": KM1_NAME, "scopes": ["read", "write"], "subaccount": 1}) and
       not km1_ok({"name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": None}), "A5's reading")
    ok(numbered_subs([{"subaccount_number": 0}, {"subaccount_number": 1}, {"subaccount_number": 1}]) == [1] and
       numbered_subs([]) == [] and numbered_subs(None) is None and
       sub_balance([{"subaccount_number": 1, "exchange_index": 0, "balance": "50.0000"}], 1) == Fr(50),
       "the subaccounts and a balance")
    deps = [{"id": "d1", "status": "applied", "amount_cents": 5100, "fee_cents": 0, "created_ts": SINCE_MIN - 1},
            {"id": "d2", "status": "applied", "amount_cents": 5000, "fee_cents": 30, "created_ts": SINCE_MIN + 5},
            {"id": "d3", "status": "pending", "amount_cents": 100, "fee_cents": 0, "created_ts": SINCE_MIN + 9}]
    app, pend = deposits_since(deps, SINCE_MIN)
    ok([d["id"] for d in app] == ["d2"] and [d["id"] for d in pend] == ["d3"] and credited(app) == [4970, 5000],
       "deposits since 2026-11-30, their two credited readings")
    led = {"out": Fr(30), "back": Fr(10)}
    ok(fund_match(Fr(31) + Fr(4970, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) == 4970 and
       fund_match(Fr(31) + Fr(5000, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) == 5000 and
       fund_match(Fr(31) + Fr(4985, 100), Fr(51), led, 100, [4970, 5000], T.recon_reading) is None and
       fund_match(Fr(31), Fr(51), led, 100, [4970, 5000], T.recon_reading) is None,
       "the credited sum: net or gross as the balance reads, neither where it reconciles neither, none where nothing "
       "came")
    ok(keys_after([{"api_key_id": "k2", "scopes": ["read", "write::trade"], "subaccount": None},
                   {"api_key_id": "km", "name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": 1}],
                  "ad", "k2", "km") and
       not keys_after([{"api_key_id": "ad", "scopes": ["read", "write"]},
                       {"api_key_id": "k2", "scopes": ["read", "write::trade"]},
                       {"api_key_id": "km", "name": KM1_NAME, "scopes": ["read", "write::trade"], "subaccount": 1}],
                      "ad", "k2", "km"), "D3's reading")
    # the flows, on a temporary tree and the stand-in
    root = "/tmp/tz63-selftest-%d" % os.getpid()
    kp = KPaths(etc=root + "/etc", work=root + "/work", k2var=root + "/k2")
    HOOK_KP[0] = kp
    K, T = frozen()
    clk = Clock(SINCE_MIN + 3600)
    try:
        for d in (kp.etc, kp.work, kp.k2var):
            os.makedirs(d, mode=0o700)
        k2seed = hashlib.sha256(b"btc-5m-twap TZ-63 selftest k2").digest()
        write_excl(kp.key("k2"), K.private_pem(k2seed).encode("ascii"))
        write_excl(kp.pub("k2"), K.public_pem(K.ed_public(k2seed)).encode("ascii"))
        k2kid = "9238c066-0000-4000-8000-000000000001"
        write_excl(kp.kid("k2"), (k2kid + "\n").encode("ascii"))
        seeds = iter(hashlib.sha256(b"btc-5m-twap TZ-63 selftest %d" % i).digest() for i in range(9))
        with under("keygen"):
            checks, pem_admin, ders = keygen_flow(kp, urandom=lambda _n: next(seeds))
        ok(all(checks.values()) and len(checks) == 6 and pem_admin.startswith("-----BEGIN PUBLIC KEY-----\n"),
           "G-KEYGEN: 6 of 6 - two keys, each 0700 and 0600, read back, signing")
        try:
            with under("keygen"):
                keygen_flow(kp, urandom=lambda _n: next(seeds))
            ok(False, "a key made over another")
        except AssertionError:
            ok(True, "a key never made over another")
        fk = FakeKalshi(K, clk)
        admin_kid = "aaaaaaaa-0000-4000-8000-00000000000a"
        admin_pub = K.ed_public(K.seed_of(read_text(kp.key("admin"))))
        child, twice = FakeKalshi(K, clk), FakeKalshi(K, clk)
        child.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write::trade", "write::transfer"])
        twice.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write"])
        twice.add_key("bbbbbbbb-0000-4000-8000-00000000000b", admin_pub, ADMIN_NAME, ["read", "write::trade"])
        with under("keyid"):
            r_child = mode_keyid(admin_kid, kp, transport=child, clock=clk, sleep=clk.sleep)
            r_twice = mode_keyid(admin_kid, kp, transport=twice, clock=clk, sleep=clk.sleep)
        ok(r_child == 4 and not os.path.exists(kp.kid("admin")),
           "G-KEYID: a key registered with child scopes alone asked again, its Key ID not written")
        ok(r_twice == 4 and not os.path.exists(kp.kid("admin")),
           "G-KEYID: a second key of the admin key's name asked again, its Key ID not written")
        fk.add_key(admin_kid, admin_pub, ADMIN_NAME, ["read", "write"])
        fk.add_key(k2kid, K.ed_public(k2seed), K2_NAME, ["read", "write::trade"])
        with under("keyid"):
            ok(mode_keyid(admin_kid, kp, transport=fk, clock=clk, sleep=clk.sleep) == 0 and
               (read_text(kp.kid("admin")) or "").strip() == admin_kid, "G-KEYID: the admin key's Key ID written")
        # K2's money on subaccount 0: two fills, one settled; its state; the balance its own exactly
        start = int(clk()) - 86400
        write_excl(kp.state, json.dumps({"start_ts": start, "b0": "51"}).encode("utf-8"))
        for i, (t, side, yp) in enumerate((("S1-E1-M", "yes", "0.8800"), ("S2-E2-M", "no", "0.0600"))):
            fk.fills.append({"fill_id": "f-%d" % i, "trade_id": "x", "order_id": "o-%d" % i, "ticker": t,
                             "outcome_side": side, "count_fp": "0.10", "yes_price_dollars": yp,
                             "no_price_dollars": "%.4f" % (1 - float(yp)), "fee_cost": "0.000740",
                             "created_time": iso_of(start + 100 + i), "ts": start + 100 + i, "exchange_index": 0})
        fk.settles.append({"ticker": "S1-E1-M", "revenue": 10, "settled_time": iso_of(start + 900),
                           "market_result": "yes", "fee_cost": "0.0000"})
        fills = {f["fill_id"]: T.fill_row(f) for f in fk.fills}
        lg = T.ledger(fills, {"S1-E1-M": T.settle_row(fk.settles[0])})
        fk.subs[0] = Fr(51) - lg["out"] + lg["back"]
        # G-ACCOUNT: the tier granted, subaccount 1 made, KM1's key registered and read
        with under("account"):
            checks, facts = account_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(checks.values()) and len(checks) == 7 and facts["tier"]["before"] == "basic" and
           facts["tier"]["after"] == "advanced" and facts["subaccounts"]["made"] == (201, 1),
           "G-ACCOUNT: 7 of 7 - the tier granted, subaccount 1 made: %s" % {c[:3]: v for c, v in checks.items()})
        kkid = (read_text(kp.kid("km1")) or "").strip()
        ok(fk.keys[kkid]["subaccount"] == 1 and fk.keys[kkid]["scopes"] == KM1_SCOPES and
           facts["km1 reads"]["subaccount 0"][0] == 400, "KM1's key restricted to subaccount 1, subaccount 0 refused")
        n_log = len(fk.log)
        with under("account"):
            checks2, facts2 = account_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(checks2.values()) and facts2["subaccounts"]["made"] is None and facts2["km1 key"]["how"] == "kept" and
           facts2["tier"]["upgrade"] is None and not [x for x in fk.log[n_log:] if x[0] == "POST"],
           "G-ACCOUNT a second time: nothing made twice")
        loose = FakeKalshi(K, clk, tier="advanced")
        loose.subs[1], loose.ignore_sub = Fr(0), True
        for kid_ in (admin_kid, k2kid):
            loose.add_key(kid_, fk.keys[kid_]["pub"], fk.keys[kid_]["name"], fk.keys[kid_]["scopes"])
        os.remove(kp.kid("km1"))
        with under("account"):
            c_l, f_l = account_flow(kp, loose, clock=clk, sleep=clk.sleep)
        lkid = (read_text(kp.kid("km1")) or "").strip()
        ok(c_l["A5 KM1's key listed: subaccount 1, read and write::trade alone, Ed25519"] is False and
           f_l.get("km1 deleted", (None,))[0] == 204 and lkid not in loose.keys,
           "KM1's key registered without its restriction is deleted at Kalshi at once")
        os.remove(kp.kid("km1"))
        write_excl(kp.kid("km1"), (kkid + "\n").encode("ascii"))
        bad = FakeKalshi(K, clk)
        bad.add_key(admin_kid, fk.keys[admin_kid]["pub"], ADMIN_NAME, ["read", "write::trade"])
        with under("account"):
            c3, _f3 = account_flow(kp, bad, clock=clk, sleep=clk.sleep)
        bad2 = FakeKalshi(K, clk)
        bad2.upgrade_ok = False
        bad2.add_key(admin_kid, fk.keys[admin_kid]["pub"], ADMIN_NAME, ["read", "write"])
        with under("account"):
            c4, _f4 = account_flow(kp, bad2, clock=clk, sleep=clk.sleep)
        ok(list(c3.values()) == [False] and list(c4.values()) == [True, False] and not bad2.subs.get(1),
           "an admin key without write, and a tier Kalshi does not grant, each stop G-ACCOUNT before any subaccount")
        # G-FUND: K2 stopped; the deposit pending two reads, then applied; its sum moved to subaccount 1, once
        fk.deposits.append({"id": "dep-0001-x", "status": "pending", "type": "crypto", "amount_cents": 5000,
                            "fee_cents": 0, "created_ts": SINCE_MIN + 7200})
        fk.apply_at = 3
        with under("fund"):
            c5, f5 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=4, gap=30,
                               k2_state=lambda: "active")
        ok(list(c5.values()) == [False] and fk.dep_reads == 0, "F0: no fund while K2's unit runs")
        with under("fund"):
            c6, f6 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=10, gap=30,
                               k2_state=lambda: "inactive")
        ok(all(c6.values()) and len(c6) == 6 and fk.subs[1] == Fr(50) and
           fk.subs[0] == Fr(51) - lg["out"] + lg["back"] and f6["match"]["read"] == 3,
           "G-FUND: 6 of 6 - the deposit found at its third read, 50.00 moved, K2's money its own: %s" % (
               {c[:3]: v for c, v in c6.items()},))
        with under("fund"):
            c7, _f7 = fund_flow(kp, fk, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=3, gap=30,
                                k2_state=lambda: "inactive")
        ok(c7.get("F1 a deposit applied since %s, its credited sum the excess of subaccount 0 over K2's money" %
                  utc(SINCE_MIN)) is False and fk.subs[1] == Fr(50) and len(fk.transfers) == 1,
           "G-FUND a second time: the excess gone, nothing moved twice")
        # a lost answer: the same id sent again, refused 409, the money moved once
        fk2 = FakeKalshi(K, clk, tier="advanced")
        for kid_, x in fk.keys.items():
            fk2.add_key(kid_, x["pub"], x["name"], x["scopes"], x["subaccount"])
        fk2.subs = {0: Fr(51) - lg["out"] + lg["back"] + Fr(4970, 100), 1: Fr(0)}
        fk2.fills, fk2.settles = list(fk.fills), list(fk.settles)
        fk2.deposits = [{"id": "dep-0002-y", "status": "applied", "type": "crypto", "amount_cents": 5000,
                         "fee_cents": 30, "created_ts": SINCE_MIN + 60, "finalized_ts": SINCE_MIN + 900}]
        fk2.lose_next = ("POST", "/portfolio/subaccounts/transfer")
        os.remove(kp.fund + "/transfer-id")
        with under("fund"):
            c8, f8 = fund_flow(kp, fk2, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=2, gap=30,
                               k2_state=lambda: "inactive")
        ok(all(c8.values()) and f8["transfer"]["answers"] == [0, 409] and fk2.subs[1] == Fr(4970, 100) and
           len(fk2.transfers) == 1, "a lost answer: the id sent again, 409, 49.70 - the net credit - moved once")
        # the deposits unread twice running: the excess itself, steady over two reads, moved
        fk3 = FakeKalshi(K, clk, tier="advanced")
        for kid_, x in fk.keys.items():
            fk3.add_key(kid_, x["pub"], x["name"], x["scopes"], x["subaccount"])
        fk3.subs = {0: Fr(51) - lg["out"] + lg["back"] + Fr(50), 1: Fr(0)}
        fk3.fills, fk3.settles, fk3.dep_broken = list(fk.fills), list(fk.settles), True
        os.remove(kp.fund + "/transfer-id")
        with under("fund"):
            c_x, f_x = fund_flow(kp, fk3, SINCE_MIN, clock=clk, sleep=clk.sleep, reads=5, gap=30,
                                 k2_state=lambda: "inactive")
        ok(all(c_x.values()) and fk3.subs[1] == Fr(50) and f_x["match"]["read"] == 3 and len(fk3.transfers) == 1,
           "the deposits unread: the excess itself, 50.00, steady over two reads, moved once")
        # G-ADMIN-GONE
        with under("admin-delete"):
            c9, f9 = delete_flow(kp, fk, clock=clk, sleep=clk.sleep)
        ok(all(c9.values()) and len(c9) == 4 and admin_kid not in fk.keys and not os.path.exists(kp.admin),
           "G-ADMIN-GONE: 4 of 4 - deleted, refused, absent, its files removed")
        ok(sorted(x["name"] for x in fk.keys.values()) == [K2_NAME, KM1_NAME] and os.path.isfile(kp.key("km1")) and
           os.path.isfile(kp.key("k2")), "K2's and KM1's keys kept, on Kalshi and on the host")
    finally:
        HOOK_KP[0] = KP
        for d, sub, files in os.walk(root, topdown=False):
            for f in files:
                os.remove(os.path.join(d, f))
            for s in sub:
                os.rmdir(os.path.join(d, s))
        os.rmdir(root)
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
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "keygen": (0, mode_keygen), "keyid": (1, mode_keyid), "account": (0, mode_account), "fund": (1, mode_fund),
         "admin-delete": (0, mode_delete), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() in (WORK, WORK + "/engine"), "run from %s or %s/engine" % (WORK, WORK)
    out("TZ-63 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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

## Appendix B — the 23 edits to `engine/k2-bot.py`

Each edit is an old text, found exactly once in the file as the edits before it left it, and its new text; §0.1's script applies them in order to `main`'s `engine/k2-bot.py` at `128f337c…`, and the result is `176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1`, 2,986 lines and 157,215 bytes.

### Edit 1 — the modes: reprove beside prove

```python edit=engine/k2-bot.py old=1
                   resting order cancelled, the stop record written. Its record is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
```

```python edit=engine/k2-bot.py new=1
                   resting order cancelled, the stop record written. Its record is prove-N.json; exit 4 on FAIL
    reprove        G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it, its order path
                   TZ-59b's and proved there - every record of the account read naming subaccount SUB and read naming
                   none, the two equal while no other subaccount has traded; the venue's records ingested, every order
                   of the unit's confirmed and the balance on shard 0 reconciled; then the stop's drill. Its record
                   is prove-N.json; exit 4 on FAIL
    clear-stop     the stop record moved into the stop history, the chat's pending commands consumed: the one way
```

### Edit 2 — serve's stop: its subaccount's orders

```python edit=engine/k2-bot.py old=2
                   resting order of the account cancelled, a stop record that holds across restarts and boots,
```

```python edit=engine/k2-bot.py new=2
                   resting order of its subaccount cancelled, a stop record that holds across restarts and boots,
```

### Edit 3 — the file's history line

```python edit=engine/k2-bot.py old=3
before the boot set apart. The TZ is the specification.
"""
```

```python edit=engine/k2-bot.py new=3
before the boot set apart; and by CryptoTZ/TZ-63-km1-account.md: K2's money lives on the account's primary
subaccount, SUB, and every read of the account and the cancel of every order name it - where none is named Kalshi
serves the fills, settlements and orders of every subaccount, and KM1 trades from a subaccount of its own - and the
mode reprove proves this code over the unit's own state before it serves it. The TZ is the specification.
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

### Edit 6 — the balance names SUB

```python edit=engine/k2-bot.py old=6
        r = self.call("GET", "/portfolio/balance")
```

```python edit=engine/k2-bot.py new=6
        r = self.call("GET", "/portfolio/balance", query={"subaccount": SUB})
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

### Edit 12 — G-READY's balance names SUB

```python edit=engine/k2-bot.py old=12
    bal = k.call("GET", "/portfolio/balance")
```

```python edit=engine/k2-bot.py new=12
    bal = k.call("GET", "/portfolio/balance", query={"subaccount": SUB})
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

### Edit 15 — reprove_flow and mode_reprove

```python edit=engine/k2-bot.py old=15


def clear_stop(paths, tg_transport=None, clock=time.time):
```

```python edit=engine/k2-bot.py new=15


def reprove_flow(paths, k, tg, K, T, clock=time.time, sleep=time.sleep, drill_wait=DRILL_WAIT_S):
    """G-REPROVE (TZ-63): this code proved over the unit's own state before it serves it - its order path TZ-59b's,
    proved by TZ-59b's prove, and only its reads of the account and its cancel changed. Q1 to Q6 read; G-READS - every
    record of the account read naming subaccount SUB and read naming none, the two equal while no other subaccount
    has traded; G-LEDGER - the venue's records ingested by the unit's own reads, every order of its confirmed and the
    balance on shard 0 reconciled with its money, at most READS reads; G-STOP - the drill: the Boss's «Стоп», every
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

    def shard0(r):
        if r.status != 200 or not isinstance(r.doc, dict):
            return None
        bd = {x.get("exchange_index"): x.get("balance") for x in r.doc.get("balance_breakdown") or []
              if isinstance(x, dict)}
        return fr(bd.get(SHARD)) if bd else None

    a, b = shard0(k.call("GET", "/portfolio/balance", query={"subaccount": SUB})), shard0(
        k.call("GET", "/portfolio/balance"))
    same = a is not None and a == b
    equal = equal and same
    reads["balance"] = {"named": None if a is None else usd(a, 6), "bare": None if b is None else usd(b, 6),
                        "equal": same}
    out("G-READS balance on shard 0: %s naming subaccount %d, %s naming none: %s" % (
        reads["balance"]["named"], SUB, reads["balance"]["bare"], "equal" if same else "APART"))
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

### Edit 17 — the stand-in's reads by subaccount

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
            bal = self.balance if not sub else self.subs.get(sub, Fr(0))
            return self.reply(200, {"balance": int(bal * 100), "balance_breakdown": [
                {"exchange_index": 0, "balance": "%.4f" % float(bal)},
                {"exchange_index": 2, "balance": "0.0000"}]})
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

### Edit 21 — TZ-63's flows in the self-test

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

## Appendix C — `b-account.sh`, B-ACCOUNT, on the stage alone

```bash file=b-account.sh
#!/bin/bash
# TZ-63 B-ACCOUNT - KM1's account on the Kalshi host, one sequence, each step gated on the one before it: KH; G-K2,
# K2 as TZ-59b left it; G-ACCOUNT by the admin key, K2 running; K2 stopped; G-FUND, the Boss's deposit moved to
# subaccount 1; K2's new code installed byte for byte; G-REPROVE (the Boss presses «Стоп» in Telegram when K2's bot
# asks); G-HOLD; the stop cleared; G-UNIT; G-ADMIN-GONE; and, 15 minutes after K2's start, G-LIVE. Started by the
# Executor or by the Boss with the same line, under systemd-run, so that no dropped connection ends it (TZ-63 section
# 3.5). Its log is /root/tz63-work/logs/60-account.log. A FAIL after K2 was stopped starts K2 again on the code it ran
# before this run, its drill's stop record cleared and any other kept (restore).
exec >>/root/tz63-work/logs/60-account.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz63-work
SVC=/root/k2-bot-svc
VAR=/var/lib/k2-bot
PY=/usr/bin/python3
UNIT=k2-bot.service
SINCE=1795996800
NEW="176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1  k2-bot.py"
OLD="128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  k2-bot.py"
KEEP="7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222  k2-bot.service"
STOPPED=0
NEWCODE=0
ADMIN=1

say() { printf '%s B-ACCOUNT %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/k2-bot.py" "$@"); }
ins() { (cd "$W/engine" && "$PY" -B "$W/engine/tz63-km1-account.py" "$@"); }
reason_is() { "$PY" -I -B -c 'import json, sys; sys.exit(0 if json.load(open(sys.argv[1])).get("reason") == sys.argv[2]
else 1)' "$VAR/stop.json" "$1"; }
restore() {
    systemctl disable --now "$UNIT"
    say "restore: K2 stopped, disable --now exit=$?"
    if [ "$NEWCODE" = 1 ]; then
        install -m 0600 -o root -g root "$W/engine/k2-bot-main.py" "$SVC/k2-bot.py" &&
            (cd "$SVC" && printf '%s\n' "$OLD" | sha256sum -c -) ||
            { say "restore: the earlier code NOT installed"; return 1; }
        say "restore: the earlier code installed"
    fi
    if [ -f "$VAR/stop.json" ] && reason_is drill; then
        eng clear-stop
    fi
    systemctl reset-failed "$UNIT"
    systemctl enable --now "$UNIT"
    say "restore: enable --now exit=$?; read in 60 s"
    sleep 60
    say "restore read: $(props)"
    eng status
}
fail() {
    say "FAIL at $1"
    if [ "$STOPPED" = 1 ]; then
        restore
    fi
    if [ "$ADMIN" = 1 ] && [ -e /etc/kalshi-bot/admin/key-id ]; then
        ins admin-delete
        say "the admin key deleted on this FAIL: admin-delete exit=$?"
    fi
    say "END exit=1"
    exit 1
}

say "BEGIN pid $$"
(cd "$W/engine" && "$PY" -B "$W/engine/k2-bot.py" host) || fail "KH: not the Kalshi host"

# -- 1. G-K2: K2 as TZ-59b left it - its code, its prove, its state; running, or held by the reconciliation alone ---
EARLY=0
say "G-K2 read: $(props)"
(cd "$SVC" && printf '%s\n%s\n' "$OLD" "$KEEP" | sha256sum -c -) || fail "G-K2: the installed bytes are not TZ-59b's"
cmp "$SVC/k2-bot.service" "/etc/systemd/system/$UNIT" || fail "G-K2: the unit file"
[ -f "$VAR/state.json" ] && [ -f "$VAR/prove-1.json" ] || fail "G-K2: no state or no prove of K2's"
eng status
if [ -f "$VAR/stop.json" ]; then
    reason_is UNRECONCILED || fail "G-K2: a stop record of another reason than the reconciliation stands"
    EARLY=1
    say "G-K2: K2 held by its reconciliation - a deposit came before this run; G-FUND moves it"
else
    [ "$(prop ActiveState)" = active ] && [ "$(prop UnitFileState)" = enabled ] || fail "G-K2: K2 not running"
fi
say "G-K2 PASS"

# -- 2. G-ACCOUNT, by the admin key, K2 running ------------------------------------------------------------------------
ins account || fail "G-ACCOUNT"

# -- 3. K2 stopped: nothing of its own is removed; its state and records stay --------------------------------------
STOPPED=1
systemctl disable --now "$UNIT"
say "K2 stopped, disable --now exit=$?; read in 5 s"
sleep 5
say "K2 read: $(props)"
[ "$(prop ActiveState)" != active ] && [ "$(prop ActiveState)" != deactivating ] || fail "K2 did not stop"
SCANS0=$("$PY" -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get("scans") or 0)' "$VAR/state.json")
say "K2's passes of the scan before this run: $SCANS0"

# -- 4. G-FUND: the Boss's deposit, asked where none is applied yet, moved to subaccount 1 -------------------------
ins fund "$SINCE" || fail "G-FUND"

# -- 5. K2's new code, byte for byte; the unit file unchanged -------------------------------------------------------
(cd "$W/engine" && printf '%s\n' "$NEW" | sha256sum -c -) || fail "install: the staged bytes"
NEWCODE=1
install -m 0600 -o root -g root "$W/engine/k2-bot.py" "$SVC/k2-bot.py" || fail "install: k2-bot.py"
(cd "$SVC" && printf '%s\n%s\n' "$NEW" "$KEEP" | sha256sum -c -) || fail "install: the installed bytes"
cmp "$SVC/k2-bot.service" "/etc/systemd/system/$UNIT" || fail "install: the unit file"
ls -la "$SVC"
if [ "$EARLY" = 1 ]; then
    reason_is UNRECONCILED || fail "the early deposit's stop record changed"
    eng clear-stop || fail "the early deposit's stop record cleared"
fi
[ ! -e "$VAR/stop.json" ] || fail "a stop record stands before G-REPROVE"

# -- 6. G-REPROVE, once for this code: the reads, the ledger, the drill --------------------------------------------
say "G-REPROVE: K2's reads and ledger by its new code; the bot asks the Boss in Telegram to press «Стоп»"
eng reprove || fail "G-REPROVE"

# -- 7. G-HOLD: the drill's stop record keeps K2 down, then the stop is cleared -------------------------------------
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

# -- 8. G-UNIT ------------------------------------------------------------------------------------------------------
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
STOPPED=2

# -- 9. G-ADMIN-GONE: the admin key deleted at Kalshi and from this host - its FAIL leaves K2 running --------------
if ins admin-delete; then
    ADMIN=0
else
    say "G-ADMIN-GONE FAIL: K2 runs on; the Boss deletes the key km1-admin in his Kalshi account"
fi

# -- 10. G-LIVE, 15 minutes after K2's start: two passes of the scan at least, no stop --------------------------------
PID=$(prop MainPID)
T0=$(date -d "$(prop ActiveEnterTimestamp)" +%s)
WAIT=$(( T0 + 900 - $(date +%s) ))
[ "$WAIT" -gt 0 ] && { say "G-LIVE read in $WAIT s"; sleep "$WAIT"; }
say "G-LIVE read: $(props)"
eng unit live
eng status
SCANS=$("$PY" -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get("scans") or 0)' "$VAR/state.json")
say "G-LIVE the unit's passes of the scan: $SCANS, $SCANS0 before this run"
if [ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop MainPID)" = "$PID" ] &&
    [ ! -e "$VAR/stop.json" ] && [ "$SCANS" -ge $(( SCANS0 + 2 )) ]; then
    say "G-LIVE PASS"
else
    STOPPED=1
    fail "G-LIVE"
fi
[ "$ADMIN" = 0 ] || { say "END exit=1: G-ADMIN-GONE FAIL, K2 running"; exit 1; }
say "END exit=0"
exit 0
```
