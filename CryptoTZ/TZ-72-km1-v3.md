# TZ-72 — KM1's third version, its messages alone: its results three times a day, the attestation's reminders and its renewal, «Статус» without the list — on the Kalshi host, its rule, money, stops, reading and requests unchanged

**Canonical filename:** `TZ-72-km1-v3.md`. The committed file takes this name and no other.

**The Boss's specification of 2026-12-07, decided by the Architect (map §7 item 243; §9 O9):** the messages KM1 sends
as it trades he does not need, unless the system needs them; he wants its results — the balance, what it has earned,
how many trades won — a few times a day, clear and short; the location's reminder with a sound, and once KM1 sees the
attestation renewed, a message that all is well. **KM1 sends no message a fill**; the messages he means are its silent
hourly digest of bids placed, replaced and cancelled and its day's summary — this one **with a sound at 00:05 UTC,
04:05 in Batumi**. **This TZ writes KM1's third version, which changes its messages alone, and puts it on the Kalshi
host as TZ-71a put the second** — KM1 stopped by `systemctl`, its code replaced byte for byte, proved over its own state
by its own code (G-REPROVE) and started again; **its rule, size, ceiling, money, stops, reading and every request to
Kalshi unchanged** (map §7 item 222: a rule under measurement is never changed), its state, records and reading carried
on.

**What changes (§1):** **(1)** the hourly digest and the day's summary go — the hour's counts to KM1's journal; **(2)** a
results digest at 06:00, 12:00 and 18:00 UTC — 10:00, 16:00 and 22:00 in Batumi — without sound: subaccount `1`'s cash
as the reconciliation last read it, the positions held at their cost and their sum against the cash at the start, the
settled positions since the last digest and since the start — their count, won and lost, and their result — the sum at
risk against the ceiling, and the reading; **(3)** the location attestation's reminders with a sound a day and three
hours before its end — never in the Boss's night in Batumi, but at 21:00 before it — and at the cut-off, and one message
with a sound when KM1 reads a later end: confirmed until that end, all in order; **(4)** «Статус» without the list of
positions bought and not yet settled — their count and sum kept — and with the cash line; **(5)** with a sound, as now:
the start, the stop — which keeps that list, for the Boss to sell by hand after a stop (map §7 item 237 (2)) — the hold
and its end, and the reading at every 100th unit. **No message reads the venue:** each is made from KM1's own records
and the reconciliation's last read.

**Executor model: Claude Opus 5.5.** A live unit's code replaced under its money, two hosts.

**Required System Map revision:** `2026-12-07-d`, which ships with this TZ — `SYSTEM-MAP.md` at the root and this file in
`CryptoTZ/`, one upload. It moves no row; this TZ's merge moves the `frozen` row of `engine/km1-bot.py` and adds that of
`research/tz72-km1-v3.py`, which the revision attached to its verdict carries (CANON hard rule 17). Where a revision
after `2026-12-07-d` lands first, §0.2 is BLOCKED and the Architect writes this TZ again on it.

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0, the fingerprint gate and
its table; §1, the repository and its refs; §3, the units, the trees on the host and the session directories; §5, the
row KM1; §6, its rows — each by its name, less the date and source that end some names — host; host identity, for TZ
host gates; git remote; egress; disk; disk floors and caps, as each code reads them; the consumer; Kalshi host —
Stockholm; Kalshi host identity, for TZ host gates; Kalshi's public API; Kalshi's Trade API for keys and orders;
Kalshi's subaccounts and keys; Kalshi's order books in batch, and its Trade API for KM1; process supervision; memory;
clock; sandbox limit — network; sandbox limit — destructive actions; and harness — background output; §7 items 89, 98,
118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 174, 175, 177, 191, 212, 219 to 222, 224 to 228, 233 and 236 to 244; §9, the
rows O7, O9 and O14. **And TZ-71a**, `CryptoTZ/TZ-71a-km1-v2.md` — its §0, §2, §3, §4 and Appendix F, which this TZ
follows — **with its report.**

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
touched; §0.6, the Kalshi host, reached as `kalshi-host`, read by KH and G-LOGINS before anything of this TZ's is
installed there.

**Written authorization (contract §10).** From the Kalshi host, over IPv4 alone, to Kalshi's Trade API,
`https://external-api.kalshi.com/trade-api/v2` — and nothing else:

- **by KM1's third version, `engine/km1-bot.py` at Appendix A's SHA-256, its modes `host`, `reprove`, `clear-stop`,
  `status`, `unit` and `serve`, every request signed by KM1's key `km1-stockholm`:** what TZ-71a's header authorized for
  the second version's same modes, unchanged — the exchange's status; `GET /api_keys`, hourly by `serve`; the listing
  of subaccount balances; subaccount `1`'s resting orders, fills, settlements, positions and queue positions, **every
  read of the account naming subaccount `1`**; the series and the markets' listing; the markets' order books, up to 100
  a read; **its bids** — `POST /portfolio/events/orders`, post-only, good till cancelled, expiring at its market's
  window's end, naming subaccount `1`; each one's cancel by its id naming subaccount `1`; and the cancel of every
  resting order of subaccount `1` at «Стоп», at a stop, at a hold, at systemd's stop, on an unexpected error and where a
  reprove fails — and KM1's bot on **Telegram's Bot API**, `getMe`, `getUpdates`, `sendMessage` to the pinned chat. **By
  `reprove`:** the exchange's status, the listing of subaccount balances, one pass of the scan placing at most three
  bids, one post-only bid at the favourite's ask, one cancel by id, the cancel of every resting order of subaccount `1`,
  and the reads of its ledger; Telegram's `getMe` and its stop's message;
- **by KM1's second version, `361887d2…`, where B-DEPLOY's G-RESTORE runs:** what TZ-71a authorized for its `serve`,
  `clear-stop`, `status` and `unit`;
- **by K2's code, `engine/k2-bot.py` at `bbc0b7ef…`, its mode `logins` from the work tree's copy:** no request;
- **by this run's instrument, `research/tz72-km1-v3.py`, its mode `studio` there among them: none.**

**The attestation's reader runs by its own timer as TZ-71a installed and authorized it; this run starts, stops, signals
and writes nothing of it** — B-DEPLOY reads its files' SHA-256, its units' states and its record's fields. **No order
placed, amended or cancelled but KM1's, from subaccount `1`; no money moved but KM1's orders, their fees and Kalshi's
settlements; no key made, changed, deleted or opened but KM1's by KM1's signing modes; no subaccount made; no transfer;
K2's subaccount `0`, its code, its key and its records untouched; no other venue.** From the capture host: `git` and
`gh` — the branch and its pull request; `ssh` and `scp` with the Kalshi host.

**Before `EXECUTE TZ-72`:** the Boss uploads this file into `CryptoTZ/` and `SYSTEM-MAP.md` into the root, in one
upload, and nothing else. **Nothing he does in Kalshi's app reaches KM1:** the app shows and trades the account's main
balance alone — subaccounts are the API's (map §6, Kalshi's subaccounts and keys) — so his own trades, deposits and
withdrawals there are his, and no gate of this run reads them (map §7 item 241). **What would reach KM1 is not made while
it runs:** a transfer into or out of subaccount `1`, which the app cannot make, and a change to the account's API keys.
**His location attestation ends 2026-12-13T20:35:38Z** (TZ-71a's G-ATTEST): the third version reminds him a day and three
hours before, and tells him once it reads the renewal.

**When: begun at any hour but from 03:00:00 to 07:30:00 UTC on any day, and from 07:30:00 to 10:30:00 UTC on a
Thursday** — the capture host's package manager in the morning (map §6, process supervision), and Kalshi's weekly
maintenance, every Thursday from 3:00 to 5:00 a.m. in New York, 08:00 to 10:00 UTC in winter, with half an hour on each
side (TZ-64's header). §0.0 reads the clock and, inside either window, begins nothing and owes no report. About one hour
of the session's wall clock (§6); the Boss has no step inside the run.

**What this TZ is.** **(a)** It reads, before anything of this TZ's is installed on the Kalshi host, the host's identity
and every login it accepted since its boot (map §7 items 212 and 220) and — G-STUDIO — the studio's install against map
§7 item 233's conditions, reported. **(b)** It writes KM1's third version, `engine/km1-bot.py`, replacing the second —
the standard library alone, K2's rules, TZ-58's signing and client and K0's test loaded by name from their frozen files
by their SHA-256, as before — and this run's instrument, on a branch with its pull request; KM1's unit file stays TZ-64's,
byte for byte, and the attestation's reader TZ-71a's. **(c)** B-DEPLOY: G-STUDIO again; K2 read and left stopped (G-K2);
KM1 before — running its second version with no stop record, a hold of its own waited out; the reader read; KM1 stopped
by `systemctl`, its bids cancelled by its own shutdown (G-STOP1); its code replaced; G-REPROVE; KM1 started, its digest's
slot and mark in its state (G-UNIT), and read 15 minutes on (G-LIVE). **A FAIL after KM1 was stopped puts its second
version back and starts it** (G-RESTORE). Two files on the branch, Appendices A and B; B-DEPLOY's script, Appendix C.
**From then KM1 quotes the favourite from subaccount `1` by its third version.**

---

## 0. Gates

### 0.0 The instant and the readiness, then the work tree

After contract §1 steps 1 and 2, and before anything else, in the session — verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOF2'
import os, time
for n in range(1, 31):
    now = int(time.time()); s = now % 86400; thu = time.gmtime(now).tm_wday == 3
    v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
    with open("/proc/meminfo", encoding="utf-8") as fh:
        mem = [int(ln.split()[1]) * 1024 for ln in fh if ln.startswith("MemAvailable:")][0]
    clock = not (10800 <= s < 27000) and not (thu and 27000 <= s < 37800)
    ready = clock and free >= 7845535636 and mem >= 201432000
    print("ready=%d: read %d of 30; second %d of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday %s); %d bytes free on /var/lib, 7845535636 needed; MemAvailable %d, 201432000 needed; at %d %s" % (ready, n, s, thu, free, mem, now, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))), flush=True)
    if ready or not clock or n == 30:
        break
    time.sleep(60)
EOF2
```

**The read repeats itself every 60 s while the clock allows and memory or the disk is short, thirty reads at most**, as
TZ-71a's did; the block is run as a background command of the session, its output read once it ends. **Its last line
decides: `ready=1` begins the run. `ready=0`, or a read that ends without its `ready=` line, begins nothing:** no
directory is made, nothing is written, committed or pushed and no report is written — this TZ has not executed (CANON
hard rule 5) — and the Executor gives the Boss the read's line as printed and, in one line, in Russian, the next instant
to send `EXECUTE TZ-72`: 07:30 UTC, or 10:30 UTC on a Thursday, where the clock stopped it, an hour later where memory or
the disk did. This is not BLOCKED and owes no report (contract §5). Every line it printed goes into `logs/00-ready.log`
once the work tree exists. Then:

```
mkdir /root/tz72-work /root/tz72-work/logs /root/tz72-work/aux; echo "exit=$?"
```

`exit=0` proves none existed; anything else is BLOCKED. The readiness read is run again into `logs/00-ready.log`.
**From here every command's output goes to a log, one file per step, under the names §3's table fixes** — the capture
host's under `/root/tz72-work/logs/`, the Kalshi host's under its own `/root/tz72-work/logs/` until §3.5 copies them
(map §7 item 89). **A file the Executor writes to run a block of this text from a file, or a listing it compares, goes
under `/root/tz72-work/aux/`** and is reclaimed with the logs; nothing goes to the session's scratchpad but
B-RECLAIM-OWN's log, §9. **No block the session runs waits in the foreground** (map §7 item 228): a wait sits in
B-DEPLOY's script under `systemd-run`, or the block is run as a background command of the session, its output to its
log; a wait a band asks for stays in its block's own text (CANON hard rule 14).

Eight abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`, on the capture host.
- **`I0`** — `P /root/tz72-work/stage/research/tz72-km1-v3.py`, the staged instrument, for §0 alone.
- **`I`** — `P /root/tz72-work/wt/research/tz72-km1-v3.py`, the committed instrument, from §3.1 on.
- **`R`** — `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host`: a command on the Kalshi host,
  never asking for anything and never printing an error of its own, whose text would carry the host's address (§2 item
  6); its exit tells. **Every `R` is a new connection by the Executor's key.**
- **`L M NN`** — KM1's third version's mode `M` on the Kalshi host, from the work tree's copy, into its log `NN`, with
  the session's tool timeout at its maximum, 600 s: `R 'cd /root/tz72-work/engine && { date -u +%FT%T.%NZ;
  /usr/bin/python3 -B /root/tz72-work/engine/km1-bot.py M; echo "exit=$?"; } >> /root/tz72-work/logs/NN.log 2>&1; tail
  -n 80 /root/tz72-work/logs/NN.log'`. **`LK M NN`** — K2's code's mode `M` there the same way, `engine/k2-bot.py` in
  `km1-bot.py`'s place. **Each one's paste**, where the classifier refuses it, is the quoted part alone, run by the Boss
  in a terminal on the Kalshi host — reached by `ssh kalshi-host` as root on the capture host — and the Executor then
  reads that log with `R 'tail -n 80 /root/tz72-work/logs/NN.log'` and runs none of it again (map §7 item 144).
- **`LI M NN`** — the instrument's mode `M` on the Kalshi host, from the work tree's copy, the same way: `R 'cd
  /root/tz72-work && { date -u +%FT%T.%NZ; /usr/bin/python3 -I -B /root/tz72-work/research/tz72-km1-v3.py M; echo
  "exit=$?"; } >> /root/tz72-work/logs/NN.log 2>&1; tail -n 80 /root/tz72-work/logs/NN.log'`, its paste the quoted part
  alone.
- **`S`** — the scratchpad directory the session's system prompt names (map §7 item 98).

**Every mode of the instrument runs from `/root/tz72-work` — `main` asserts it** — every mode of KM1's code from
`/root/tz72-work/engine` or `/root/km1-bot-svc` on the Kalshi host, or from the stage on the capture host for its
`selftest`. **Every mode of each prints, on every exit, its peak memory and the hook's refusals; KM1's its lookups and
requests.**

### 0.1 The files, staged

Extract Appendices A to C from this TZ as the primary checkout carries it after contract §1's pull, and copy beside them
the three frozen files KM1 loads, KM1's unit file and KM1's second version, from the same checkout, with this script,
verbatim, its one argument the destination, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz72-work/stage <<'EOF2'
import hashlib, os, sys
REPO = "/root/btc-5m-twap"
SRC = REPO + "/CryptoTZ/TZ-72-km1-v3.md"
DEST = sys.argv[1]
WANT = {"engine/km1-bot.py": "83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499",
        "research/tz72-km1-v3.py": "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34",
        "b-deploy.sh": "63b5f880597739d859e251fa0f8483fb3d585c35d5c20caab45b191bed0b7a38"}
CHECKOUT = (("engine/k2-bot.py", "engine/k2-bot.py", "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906"),
            ("research/tz56-k0-favourite.py", "engine/tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"),
            ("research/tz58-kalshi-host.py", "engine/tz58-kalshi-host.py", "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"),
            ("deploy/systemd/km1-bot.service", "engine/km1-bot.service", "4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6"),
            ("engine/km1-bot.py", "v2/km1-bot.py", "361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24"))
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
out, want = dict(files), dict(WANT)
for rel, dest, sha in CHECKOUT:
    with open(os.path.join(REPO, rel), "rb") as fh:
        out[dest] = fh.read()
    want[dest] = sha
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

| path in the stage | from | lines | bytes | SHA-256 |
|---|---|---|---|---|
| `engine/km1-bot.py` | Appendix A | 3,595 | 210,313 | `83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499` |
| `research/tz72-km1-v3.py` | Appendix B | 1,063 | 59,536 | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` |
| `b-deploy.sh` | Appendix C | 228 | 13,279 | `63b5f880597739d859e251fa0f8483fb3d585c35d5c20caab45b191bed0b7a38` |
| `engine/k2-bot.py` | `engine/` | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/tz56-k0-favourite.py` | `research/` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `engine/tz58-kalshi-host.py` | `research/` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `engine/km1-bot.service` | `deploy/systemd/km1-bot.service` | 32 | 1,329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `v2/km1-bot.py`, KM1's second version, for G-RESTORE | `engine/km1-bot.py` on `main` | 3,237 | 183,942 | `361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24` |

Eight files, `864,016` bytes. A failed assert or another hash is BLOCKED. The staged instrument runs §0.2's
`fingerprint` and §0.5's `number` and `refs`; the staged `engine/`, `v2/`, `research/` and `b-deploy.sh` are what §0.6
sends to the Kalshi host. **The Architect ran this script, unchanged, on a clone of `main` at `46c1b80` with this file
and the map's revision added, on 2026-12-07: eight files, each hash as above** (§10, C2).

**The staged instrument's self-test, before its first use** (map §7 item 240): `cd /root/tz72-work && I0 selftest` into
`logs/01-selftest.log` — **`SELFTEST PASS: 37 checks, 37 passed`**; anything else is BLOCKED, before `fingerprint`, and
nothing of this TZ's leaves the capture host.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log` (`mode_fingerprint`), performs contract §1 steps 3 and 4 inside the
instrument and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-12-07-d`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **92** rows each printed in lines, bytes and SHA-256 — **89** `frozen`
rows asserted equal to the map, `engine/km1-bot.py` at `361887d2…` and `engine/k2-bot.py` at `bbc0b7ef…` among them,
**2** `tracked`, **1** `reported`; and the map's own lines, bytes and SHA-256. It prints `FINGERPRINT PASS` or stops at
the first mismatch, which is BLOCKED — **as it is where a revision after `2026-12-07-d` lands before this run** (the
header).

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
test -e /root/tz71a-work; echo "/root/tz71a-work exit=$?"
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
- **Memory gate** — `MemAvailable` at least `201,432,000` bytes; a read below it is read again 60 s later, five reads at
  most, the first at or above it passing (§0.4; map §7 item 137).
- **Disk gate** — `avail` at least `7,845,535,636` bytes (§0.4).

These are eight checks — H2 two — and any one failing is BLOCKED. **The rest is printed and carries no threshold:** the
six units this TZ leaves alone, whose states §3.5 prints again; `telemetry-watch.service`'s state, on which map §6's
headroom is conditional; the reward book's store and the forensic store, and **the margin** — `avail` and the reward
book's stream files, the `find`'s sum, less `7,300,000,000` and `445,535,636` (map §7 item 175) — `1,044,104,381` bytes
at TZ-71a's §3.5 (its report), above item 175's `1,000,000,000`; this run's writes there stay under `100,000,000`
bytes, which the disk gate already counts; **TZ-71a's work tree**, `/root/tz71a-work`, which TZ-71a's run removed (its
report) — `exit=1` expected, and a tree standing is named in the report and left; the worktrees, which map §3 registers
as the primary checkout and `/root/btc-recorder-svc` (map §7 item 221); and the listing of the directory that holds the
session's own (map §7 item 150).

### 0.4 Resource floors, in exact bytes

**The capture host's disk: `7,845,535,636` bytes available on `/var/lib`, at §0.0 and §0.3** — the reward book's
`STREAM_FLOOR`, `7,300,000,000` (`research/tz33-reward-book-capture.py` line 190), plus `PEAK`, `445,535,636`, the most
its store holds between two runs of its archive (map §6, disk floors and caps), plus `100,000,000`, this session's
writes there at most: the worktree — `main`'s files at `46c1b80`, `26,206,896` bytes counted by the Architect with `git
ls-tree -r -l` on 2026-12-07, with this file, the map's change and the branch's two files, under `27,000,000`; the
stage, `864,016` bytes, §0.1's eight files; the self-tests' temporary trees, under `20,000,000` at once — KM1's
synthetic `orders.jsonl` of its self-test, `10,890,848` bytes, the largest; and the Kalshi host's logs as copied, under
`5,000,000`. **The Kalshi host's disk: `2,247,483,648` bytes available on `/`** at the start of every mode of KM1's that
reads the venue (`DISK_FLOOR`), as TZ-64 fixed it.

**Memory.** **The capture host: `MemAvailable` at least `201,432,000` bytes at §0.0 and §0.3** — twice `⌈84,000,000 ×
1.199⌉ = 100,716,000`, a bound above every peak of the code this run runs there in the Architect's runs on 2026-12-07 —
KM1's `selftest`, `80,359,424` bytes under Python 3.12.3 and `81,485,824` under 3.13.18, and the instrument's
`23,453,696` at most, its `fingerprint`'s — at the ratio TZ-37 measured between a host's peak and the Architect's for
one code (map §6, memory; §7 item 156). **The Kalshi host:** at least `230,208,000` bytes at the start of KM1's
`reprove` and `serve` (`MEM_FLOOR`, K2's own, in KM1's environment; `floors`), as TZ-64 fixed it; **KM1's self-test
there runs in a scope of its own, `MemoryMax` `192M`** (§3.2), so that a peak above the Architect's ends the self-test
and nothing beside it. G-LIVE prints the host's memory beside the studio's. A read below a floor is read again every 60
s, five reads at most, the first at or above it passing and five below it BLOCKING (map §7 item 137). Every mode on the
capture host runs under `nice -n 19`: it has one processor.

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (`mode_number`): **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-72-km1-v3.md` and no other file whose name begins with `TZ-72-`, and `CryptoReports/` none (CANON hard
rule 2; map §7 item 127); `NUMBER PASS - 2 of 2`, or BLOCKED. Then `I0 refs`, into `logs/05-refs.log` (`mode_refs`):
`HEAD` and `refs/heads/main`, and every other ref counted by kind, never every tag (map §7 item 177); **BLOCKED** where
`refs/heads/tz-72-km1-v3` exists. The upload of this file and the map adds a commit and the reward book's archive a tag
every three hours: a kind whose count differs from map §1 is named, not BLOCKING. Both modes run again in §3.1.

### 0.6 The Kalshi host — its access, its identity, its logins, the copy and the studio

**Access, as TZ-71a left it.** Into `logs/06-access.log`:

```
R true; echo "exit=$?"
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh -G -T kalshi-host | grep -E '^(user|hostkeyalias|identityfile|identitiesonly|serveraliveinterval) '
ssh-keygen -lF kalshi-host
R 'hostname -s; id -un; test -e /root/tz72-work; echo "work tree exit=$?"; for f in key-id ed25519.key ed25519.pub telegram-token chat-id; do test -e /etc/kalshi-bot/km1/$f; echo "km1 $f exit=$?"; done; test -e /root/kalshi-attest-svc; echo "reader code exit=$?"; test -e /var/lib/kalshi-attest/attest.json; echo "reader record exit=$?"; systemctl show kalshi-attest.timer -p ActiveState -p UnitFileState --value | tr "\n" " "; echo; systemctl show km1-bot.service -p ActiveState -p MainPID -p NRestarts -p UnitFileState --value | tr "\n" " "; echo; sha256sum /root/km1-bot-svc/km1-bot.py /root/k2-bot-svc/k2-bot.py; test -e /var/lib/km1-bot/stop.json; echo "KM1 stop record exit=$?"; test -e /var/lib/km1-bot/stop.json && /usr/bin/python3 -I -B -c "import json; print(\"KM1 stop:\", json.load(open(\"/var/lib/km1-bot/stop.json\")).get(\"reason\"))"; systemctl show k2-bot.service -p ActiveState --value; test -e /var/lib/k2-bot/stop.json; echo "K2 stop record exit=$?"; df -B1 --output=avail /'
```

**`R true` must print `exit=0`; the Executor's key's fingerprint `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`;
the pinned keys exactly one `ED25519` key, `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, keys of other types
beside it allowed; and the last read `root`, `work tree exit=1`, the five `km1 … exit=0` — KM1's key, token and chat —
KM1's unit `active` and `enabled` — `systemctl show` prints MainPID, `NRestarts`, `ActiveState` and `UnitFileState` in
its own order (TZ-71a's report, departure 10) — its installed code `361887d2…` and `KM1 stop record exit=1`; K2's
`bbc0b7ef…`, K2's unit not `active` and `K2 stop record exit=0` — retired, its stop record standing (map §7 item 238) —
and `avail` at least `2,247,483,648`.** **A stop record of KM1's, of any ground, is BLOCKED, the record left standing
and named in the report** — the third version changes no rule of the reconciliation, so this run clears no stop (map
§7 item 244). The reader's code, record and timer are printed and carry no threshold here; KM1's process and restarts
too. Anything else is BLOCKED (map §6, Kalshi host identity). **The copy**, into `logs/07-copy.log`:

```
R 'mkdir /root/tz72-work /root/tz72-work/logs; echo "exit=$?"'
scp -q -r -o BatchMode=yes -o LogLevel=QUIET /root/tz72-work/stage/engine /root/tz72-work/stage/v2 /root/tz72-work/stage/research kalshi-host:/root/tz72-work/; echo "scp exit=$?"
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz72-work/stage/b-deploy.sh kalshi-host:/root/tz72-work/b-deploy.sh; echo "scp exit=$?"
R 'cd /root/tz72-work && sha256sum engine/km1-bot.py engine/k2-bot.py engine/tz56-k0-favourite.py engine/tz58-kalshi-host.py engine/km1-bot.service v2/km1-bot.py research/tz72-km1-v3.py b-deploy.sh && wc -lc engine/km1-bot.py research/tz72-km1-v3.py b-deploy.sh'
```

`exit=0`, the two `scp exit=0`, and §0.1's lines, bytes and SHA-256 for the eight files — anything else is BLOCKED.

**KH — the host's identity:** `L host 40-host` (the third version's `mode_host`; `assert_kalshi_host`, K2's `kh_checks`
in KM1's environment, as TZ-71a ran it): **KH1** Ubuntu 24.04, **KH2** Python 3.12, **KH3** neither
`/var/lib/btc-recorder` nor `/root/btc-5m-twap` present, **KH4** neither the live host's first label `vs-2348` nor its
`ED25519` host key, **KH5** the Kalshi host's own `ED25519` host key,
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, and `/etc/kalshi-bot/km1` present. `KH PASS: 5 of 5` and
`exit=0`, or BLOCKED.

**G-LOGINS — map §7 items 212 and 220, before anything of this TZ's is installed:** `LK logins 41-logins` (K2's
`mode_logins`, as TZ-71a ran it): **L1** the journal holds this boot from its first minute; **L2** every acceptance
root's from the capture host's address — by the Executor's key, or by root's password before 23:42:00 UTC on
2026-11-28 — but the Boss's own login by password at 15:07:03 UTC on 2026-11-28, admitted by its second; **L3** wtmp
read and every session of this boot the capture host's, a console's or the Boss's login's own; **L4** root's one
authorized key the Executor's; **L5** no other account holds a key. **`G-LOGINS PASS: 5 of 5`, `exit=0`, goes on.
`exit=4` is BLOCKED, and the run goes to §3.5's copy and §9 at once — nothing of this TZ's installed** — and **the
report's §6 tells the Boss, first in its verdict, which acceptance or session failed, by its instant and place, to
delete the keys `k1-stockholm` and `km1-stockholm` in his Kalshi account at once** — the account holds his money and
either key can trade it (map §7 item 212). Map §7 item 233 (5) admits root alone, by the Executor's key from the capture
host or at Vultr's console — a console's session L3 admits — and a login by any other key, the studio's included, reads
FAIL with item 212's remedy. Any other end of `logins` is BLOCKED and says nothing of the logins.

**G-STUDIO — map §7 item 233, revised: a report, before anything of this TZ's is installed:** `LI studio 42-studio`
(`mode_studio`; `studio_facts`, `studio_judge` and `studio_report`, TZ-71a's but (1)'s judge — §5, Appendix B). Where no
`studio-*` user, unit or tree stands and no Docker, `G-STUDIO PASS: the studio is not installed`; where the studio
stands, its fifteen conditions are judged — each line `STUDIO PASS` or `STUDIO FAIL` with what it read — a fact the
host does not yield named on a line `STUDIO unreadable:` and its condition failed, and (3), (8) and (9), which no state
shows, printed. **(1)'s five limits are judged at or under item 233's** — the slice at `400M` and `450M` holds, as
TZ-71a's audit accepted it (map §7 item 242) — so that its report names only what is still the studio's to remedy:
TZ-71a's read (2), Docker's root and the studio's data on `/`. **`exit=0` and `exit=4` both go on; any other end of
`studio` is BLOCKED**, nothing of this TZ's installed; **the report's §6 names, first, each condition that failed and
what it read, for the Boss to give the studio's architect** — the remedy is the studio's, never our units' margin (map
§7 item 233).

---

## 1. KM1's third version — decided before any of its data

Function names in this section are `engine/km1-bot.py`'s at Appendix A's SHA-256, or K2's at `bbc0b7ef…` where named
`R.` — the names KM1 loads from K2's file, unchanged (TZ-64 §1.8).

### 1.1 What changes, and what does not

**Its rule does not change** — TZ-64 §1.2, word for word: the population, the window, which books are read, the
favourite and the bid joining the best bid, the order, one market a key and one side a market, held to settlement — and
neither do its size, `0.10` contract, its ceiling and its money, its reconciliation and its hold (TZ-71a §1.2), its
stops, **its reading** — K0's test on its own fills, its units, its two capitals and its decisions, fixed before its
first fill, carried on over the same units — **and every request to Kalshi**: no request is added, removed or moved; no
message reads the venue. `state.json`, `orders.jsonl`, the journal and the prove records stay where they are, and the
third version reads them as the second wrote them. **Its messages change, each by the Boss's specification (map §7 item
243) or by a decision recorded in map §7 item 244, and each failing the self-test when put back (§5):**

| | what | why | where |
|---|---|---|---|
| 1 | the hourly digest and the day's summary go; the hour's counts go to KM1's journal as `hour` events | no control and no reading needs them — the journal and Kalshi's records hold every order and fill — and the day's summary rang at 04:05 in Batumi | `digests` |
| 2 | a results digest at each of `DIGEST_HOURS`, 06:00, 12:00 and 18:00 UTC, without sound, once a slot; a start digests no slot passed while KM1 was down; a digest Telegram refuses keeps its mark | the Boss's results three times a day; three and not four, since a position is held for hours to days and a fourth repeats the third (map §7 item 244 (9)) | §1.2 |
| 3 | the attestation's reminders a day and three hours before its end, never in Batumi's night but at 21:00 before it, and at the cut-off, each with a sound and once an end; a later end read told once with a sound | his act in Kalshi's app; the second version's reminders came only at its hourly read, so the cut-off's could come an hour late, and the end of 2026-12-13T20:35:38Z would have rung a day ahead at 00:35 in Batumi | §1.3 |
| 4 | «Статус» without the list of positions bought and not yet settled, their count and sum kept, with the cash line; the start's message the same | the Boss's request of 2026-12-07 (map §7 item 242) | §1.4 |
| 5 | the stop's message keeps that list | for the Boss to watch and to sell by hand after a stop (map §7 item 237 (2)) | §1.4 |
| 6 | every instant a message gives is UTC with Batumi's beside it | the Boss reads Batumi's clock | `clock_text` |

### 1.2 The results digest

**When:** at each of `DIGEST_HOURS` — 06:00, 12:00 and 18:00 UTC, 10:00, 16:00 and 22:00 in Batumi (`BATUMI_S`, UTC+4 the
year round) — at the first pass of the loop at or after it (`digests`, `slot_of`), **without sound**, once a slot; the
slot sent is kept in KM1's state (`digest_slot`). **A start takes the slot it starts in as sent** (`run`): no digest of
a slot passed while KM1 was down, and no digest beside the start's own message.

**What, line by line** (`digest_text`; every figure from KM1's own ledger, `tally`, and the reconciliation's last read —
no request):

1. `KM1 · сводка на 18:00 UTC (22:00 Батуми)` — the slot;
2. `Баланс на Kalshi: 49,93 $` — **subaccount `1`'s cash as Kalshi reports it**, its own row of Kalshi's listing of
   subaccount balances, read by the reconciliation's own request every `LEDGER_S` (`reconcile`, `R.sub_cash`) and kept
   in KM1's state with its instant (`cash`, `cash_t`); with that instant beside it once older than `CASH_FRESH_S`,
   `600` s (`cash_parts`); **dropped at each start** (`run`), so that a start's message never sets a cash read before it
   beside the positions read at it — the reconciliation's first read, seconds later, shows it again;
3. `Купленное ждёт расчёта: 1 поз. на 0,09 $ по цене покупки` — the positions held, their count and their cost;
4. `Всего: 50,01 $ (на старте 50,00 $)` — the cash and the positions at cost together, against the cash at the start,
   `B0`;
5. `С 14:50 UTC (18:50 Батуми): рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $` — the positions settled since the
   last digest's mark — their count, won and lost, and their result, revenue less cost and fee (`mark`, `digest_mark`):
   **the mark advances only where Telegram took the digest** (`report` returns it), so the next counts from the last the
   Boss received; the first mark is KM1's first start under this version;
6. `С запуска 04.12: рассчитано 1 — выиграли 1, проиграли 0; итог +0,01 $ · на контракт +14,00 ¢` — the same since KM1's
   start, `start_ts`, with its result a contract;
7. `Под риском: 0,16 $ из лимита 50 $` — `at_risk` against the ceiling;
8. `Проверка: …` — the reading (`reading_line`): its verdict where a check made one; else none yet, the units final now
   and the next check at the next 100th unit, with the last check's capitals where one was made;
9. **only while the attestation leaves Sports, Elections and Entertainment out:** that, and why — `подтвердите
   местоположение в приложении Kalshi`, or the end not read, with what was read (`attest_of`: the reader's record
   unread, stale or refused).

The examples are the self-test's own lines — their money exact, but the sum at risk, which counts every bid that may yet
fill at that instant (`at_risk`), and their instants illustrative (§5). **`tally`'s figures are the positions KM1's reading
counts** — `R.positions_of` over the keys whose markets hold a fill of KM1's orders (`positions_held`, `held`), as
`check` takes them — so that the digest, «Статус» and the reading count one set: the settled ones' revenue less cost and
fee, and the cost of those not settled.

### 1.3 The attestation's reminders and its renewal

**Kalshi's rule, as TZ-71a §1.5 read it:** past the account's location attestation, its keys trade no Sports, Elections
and Entertainment; KM1 leaves them out `R.ATTEST_MARGIN_S`, an hour, before the end (`R.series_allowed`), and reads the
end hourly — its own key's read, else the reader's record (`attest_cycle`, `attest_of`), unchanged.

**The reminders** (`remind`, at every pass of the loop, on the end last read; no request), each **with a sound** and
once an end (`reminded`):

- **a day before the end, and three hours before it** — each moved back out of the Boss's night in Batumi, `NIGHT_H`,
  23:00 to 08:00, to 21:00 in Batumi before it (`quiet`): earlier, never later, so that the warning comes while he is
  awake and with more time. Its text names the hours left, the end and the cut-off — for the end of
  2026-12-13T20:35:38Z, the first at 17:00 UTC on 2026-12-12, 21:00 in Batumi, in place of 00:35: `KM1 · через 28 ч,
  13.12 20:35 UTC (14.12 00:35 Батуми), истекает подтверждение местоположения в Kalshi. Подтвердите его в приложении
  Kalshi — иначе в 13.12 19:35 UTC (13.12 23:35 Батуми) бот снимет заявки на спорт, выборы и развлечения.`; the second
  at 17:35:38 UTC on 2026-12-13, 21:35 in Batumi, `через 3 ч`;
- **at the cut-off**, `R.ATTEST_MARGIN_S` before the end, when `book_cycle` cancels those bids and `place` skips them:
  `KM1 · подтверждение местоположения в Kalshi истекает 20:35 UTC (14.12 00:35 Батуми): заявки на спорт, выборы и
  развлечения сняты и не ставятся, пока вы не подтвердите его в приложении Kalshi.`;
- **the latest one due alone**, those before it counted told — a start three hours before the end sends that one, not
  the day's as well.

**The renewal** (`attest_cycle`): **an end later than every end read before it** (`attest_last`, carried from the
second version's `attest_exp`) is the Boss's renewal: one message with a sound, `KM1 · подтверждение местоположения
обновлено — действует до 20.12 20:35 UTC (21.12 00:35 Батуми). Всё в порядке.`; the same end read again tells nothing.
**What it waits on:** the reader's hourly read and KM1's hourly `attest_cycle`, so the renewal is told within about two
hours of the Boss's act, and Sports return at the same read.

### 1.4 «Статус», the start and the stop

**«Статус»** (`status_text`): the second version's lines but the list — `Открытых позиций: 2, в них 0,17 $` kept — and
the cash line `Баланс на Kalshi: 49,83 $ · с купленным 50,00 $ (на старте 50,00 $)`, its reading line `reading_line`.
**The start's message** carries «Статус», as before. **The stop's message** carries «Статус» and the list, `open_lines`,
as before: up to ten positions not yet settled — market, side, contracts, price — for the Boss to watch after a stop and
to sell by hand if he chooses (map §7 item 237 (2)).

### 1.5 With a sound, as before

The start; every stop, «Стоп» and systemd's among them; the hold and its end; the reading at every 100th unit — EARN
told, NO EARN a stop; an unexpected error; the prove's and the reprove's own messages. **Their own words are the
second version's; the «Статус» the start's and the stop's carry is §1.4's.**

### 1.6 What runs, and from where

**KM1:** `engine/km1-bot.py`, its third version, in `/root/km1-bot-svc/` beside the three frozen files it loads — TZ-58's
`tz58-kalshi-host.py` at `8db15b71…`, K0's `tz56-k0-favourite.py` at `7241a14a…` and K2's `k2-bot.py` at `bbc0b7ef…`,
each unchanged, **73 of K2's names** unchanged — on the Kalshi host's `/usr/bin/python3`, 3.12.3, by TZ-64's unit file
`km1-bot.service`, unchanged; its audit hook TZ-71a's, a policy per mode. **The attestation's reader:** TZ-71a's,
untouched, its timer hourly. **Kalshi's Trade API**, as TZ-71a §1.7 read it: no endpoint and no schema this version
calls is new.

### 1.7 What a PASS establishes

KM1's third version on the Kalshi host by its own code over its own state — G-REPROVE's bids placed post-only and read
resting, a cross refused by the venue, one cancelled, its own stop cancelling every bid, its ledger reconciled —
started by systemd with its digest's slot and mark in its state, and running 15 minutes with at least two passes of the
scan; KM1's unit file, K2's code, key and records and the reader unchanged; the studio's conditions read and reported.
**It establishes nothing of KM1's edge** — that is its reading's (TZ-64 §1.5) — **and the messages' timing live** only
as the Boss reads them in his chat: the next digest at the next of 06:00, 12:00 and 18:00 UTC.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `engine/km1-bot.py`, replaced, byte for byte Appendix A; `research/tz72-km1-v3.py`, new, byte for byte Appendix B —
   on branch `tz-72-km1-v3`, then a pull request. Not merged by the Executor.
2. `CryptoReports/TZ-72-km1-v3-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates or changes:** the branch and its pull request. **At Kalshi, nothing but KM1's own requests**
(the header's authorization).

**The capture host.** *Written:* `/root/tz72-work/**` — the logs, `aux/`, the stage, the branch worktree, the
instrument's self-test tree and `kh/` — removed by §9; copies into `/root/btc-forensics/` by `reclaim`'s exclusive
create alone (§9); earlier session directories under `/tmp/` by B-RECLAIM-SCRATCH (§3.3); KM1's self-test's temporary
trees, made and removed by itself (§3.2). *Read:* the primary checkout and `origin`'s refs; §0.3's reads; the directory
that holds the session's own; root's SSH files of the access, by `ssh`, `ssh -G` and `ssh-keygen`. **No unit of the
capture host is started, stopped, signalled, enabled, disabled or edited, no store of it is opened, and no line of
either host's access is changed.**

**The Kalshi host.** *Written, and removed by §9:* `/root/tz72-work/**` — the logs, `engine/`, `v2/`, `research/` and
`b-deploy.sh`. *Written and kept — KM1's:* **`/root/km1-bot-svc/km1-bot.py`**, replaced by B-DEPLOY `0600` — or put back
by G-RESTORE — and **`/var/lib/km1-bot/`**, by KM1's own modes alone: `state.json`, `orders.jsonl`, `series.json`,
`prove-N.json`, the journal, `stops/`, `stop.json` while a stop stands, and `service.log` by systemd. *Read:* KM1's
private key, `/etc/kalshi-bot/km1/ed25519.key`, by KM1's signing modes alone — never printed, hashed or copied — with its
`key-id` and public half. **The shell reads of K2's tree, and no others:** §0.6's — whether `/var/lib/k2-bot/stop.json`
exists, its unit's state, the SHA-256 of `/root/k2-bot-svc/k2-bot.py`; B-DEPLOY's G-K2 — the same, and `stop.json`'s
reason; and G-STUDIO's SHA-256 of `/etc/systemd/system/k2-bot.service`. **The shell reads of the reader's tree, and no
others:** §0.6's — whether `/root/kalshi-attest-svc` and `/var/lib/kalshi-attest/attest.json` exist, its timer's state;
B-DEPLOY's — the SHA-256 of its two files and its unit and timer files, its units' states, and its record's `http`,
`keys`, `exp` and `t`. **G-STUDIO's reads** are TZ-71a's, under a root and through a runner, and write nothing. *Units:*
`km1-bot.service` **stopped and started**, its failed state reset — by B-DEPLOY, and by G-RESTORE on a FAIL — **its unit
file never edited**; the transient `tz72-deploy.service` that runs B-DEPLOY (§3.4), gone when it ends; the transient
scope of §3.2's self-test; **`k2-bot.service`, `kalshi-attest.service` and `kalshi-attest.timer` never started, stopped,
signalled, enabled or disabled, nor their unit files edited.** *Read:* `/proc`, `/etc/os-release`, the SSH host keys'
public halves, `/etc/passwd` and each account's `authorized_keys` by fingerprint, the journal by `journalctl -b`, wtmp
by `last`. **On either host the null device, `/dev/null`, is opened by `subprocess` for a child's discarded stream** — a
sink.

**Prohibited, each absolutely:**

1. No committed file is modified but `engine/km1-bot.py` by item 1 of this section; every other `frozen` row of map §0
   is byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written** on either host — the stores of
   map §3's table, `/var/lib/adv3-bot`, `/etc/adv3-bot`, `/var/lib/liq-guard`, `/etc/liq-guard`, `/var/lib/l1-bot` and
   `/etc/l1-bot`; **K2's — `/var/lib/k2-bot`, `/root/k2-bot-svc` and the five files of `/etc/kalshi-bot` that are K2's
   — and the reader's — `/root/kalshi-attest-svc` and `/var/lib/kalshi-attest` — only as the Kalshi host's list above
   says**: KM1's hook refuses, in every mode, every open of K2's and every listing of K2's two trees, and reads the
   reader's record alone, in `serve`, as the second version did; the instrument's refuses every open and listing of
   them; **K2's key is opened by no process of this run**; **only §0.3's `df`, `find`, `grep -c` and `du -sb` and §3.5's
   repeat of them read the capture host's roots** — and **the live host in Sofia is not reached.**
3. **Kalshi requests:** from the Kalshi host alone, over IPv4 alone, `https://external-api.kalshi.com/trade-api/v2`, by
   KM1's code alone — every request with `User-Agent` `btc-5m-twap-km1` and signed by KM1's key, **every read of the
   account and every cancel naming subaccount `1`** (map §7 item 224) but the listing of subaccount balances, which names
   none — each with `Accept: application/json`, `Accept-Encoding: gzip` and `Content-Type: application/json` where it
   has a body, and `KALSHI-ACCESS-KEY`, `KALSHI-ACCESS-TIMESTAMP` and `KALSHI-ACCESS-SIGNATURE` — TZ-58's `Kalshi.call` —
   and only the requests the header's authorization names.
4. **Telegram:** from the Kalshi host, `https://api.telegram.org`, by KM1's bot's token in the request's path alone —
   `getMe`, `getUpdates` and `sendMessage` to the pinned chat, by KM1's modes alone; **K2's bot's token and chat never
   opened.** **GitHub:** from the capture host alone — `git` and `gh` for the branch and the pull request. **No other
   request of either host's to any other host, and no Polymarket key, wallet or other venue touched.** These bind every
   request of the session, the Executor's own included.
5. **No process** on the Kalshi host but KM1's modes — its third version's, and its second's where G-RESTORE runs — K2's
   `logins` — and `journalctl` and `last` in it — the instrument's `studio` — and `systemctl` and `docker` in it —
   `systemctl` in KM1's `unit`, KM1's self-test's stand-ins of `systemctl` — scripts in its own temporary tree, run by
   `/bin/sh` — `systemd-run` for B-DEPLOY and §3.2's scope, B-DEPLOY's own commands and the shell's commands §0.6, §3
   and §9 run there; on the capture host the instrument's `git` and `stat`, KM1's self-test's stand-ins, and the shell's
   commands §0, §3 and §9 name.
6. **Prints**, binding the Executor's own reads — no file of either work tree printed but by a command this TZ names
   (map §7 item 118): **no address of either host**; `ssh` and `scp` run with `LogLevel=QUIET`. **No private key, no bot
   token, no chat id**, by any command; **every Key ID and order id by its first eight characters**; every refusal of
   Kalshi's in its own words, each UUID and long hexadecimal string masked. **No line of KM1's `orders.jsonl` or journal
   is printed** but by KM1's `status` and `unit` modes, which print counts, its `reprove`, whose `REPROVE` line names
   markets, sides, prices, counts and statuses and no id, and B-DEPLOY's `term` event, its two counts, its count of
   Telegram's errors and its digest's slot and mark — the settled positions' count, those won and their result. **The
   reader's record leaves the host as B-DEPLOY prints it** — Kalshi's status, the keys' count and the attestation's end.
   G-STUDIO prints ports, names, paths, sizes and states, and no address.
7. Nothing is pushed to `main` except the report of item 2; no dataset, archive or binary enters git history.
8. **No key, subaccount, transfer, deposit or withdrawal; no order but KM1's, from subaccount `1`; no step funds a
   shard, moves money between shards or accepts any terms.**

---

## 3. The work, in this order

Every command's output goes to its log, one file per step under the names below, and is quoted in the report; a step run
again appends to its own log under a `date -u` line. **After a BLOCK, §3.5's copy runs where the Kalshi host is
reachable and holds its work tree, and G-PRINT over the logs that stand, then §9 — before §3.1 with `I0` in place of `I`
and B-RECLAIM-OWN without its `worktree remove`.** **A FAIL of B-DEPLOY after KM1 was stopped puts KM1's second version
back** — G-RESTORE, B-DEPLOY's own (§3.4).

| step | the capture host's logs | the Kalshi host's logs |
|---|---|---|
| §0.0 to §0.5 | `00-ready.log`, `01-stage.log`, `01-selftest.log`, `02-fingerprint.log`, `03-host-gate.log`, `05-number.log`, `05-refs.log` | — |
| §0.6 | `06-access.log`, `07-copy.log` | `40-host.log`, `41-logins.log`, `42-studio.log` |
| §3.1 | `10-number.log`, `10-refs.log`, `11-worktree.log`, `12-fingerprint.log`, `13-push.log`, `14-pr.log` | — |
| §3.2 | `20-selftest.log`, `21-unit-selftest.log` | `51-unit-selftest.log` |
| §3.3 | `30-scratch.log`, `32-reclaim-scratch.log` | — |
| §3.4 | `36-deploy-start.log`, `37-deploy-reads.log` | `60-deploy.log` |
| §3.5 | `80-kh-copy.log`, `90-closing.log`, `99-selfcheck.log` | `70-status.log`, `71-unit.log`, `72-host-after.log` |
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
cd /root/tz72-work && I0 number >> /root/tz72-work/logs/10-number.log 2>&1; I0 refs >> /root/tz72-work/logs/10-refs.log 2>&1
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-72-km1-v3 /root/tz72-work/wt origin/main
install -m 0644 /root/tz72-work/stage/engine/km1-bot.py /root/tz72-work/wt/engine/km1-bot.py
install -m 0644 /root/tz72-work/stage/research/tz72-km1-v3.py /root/tz72-work/wt/research/tz72-km1-v3.py
sha256sum /root/tz72-work/wt/engine/km1-bot.py /root/tz72-work/wt/research/tz72-km1-v3.py
git -C /root/tz72-work/wt add -N research/tz72-km1-v3.py
git -C /root/tz72-work/wt diff --stat origin/main
```

into `logs/11-worktree.log` — the two SHA-256 §0.1's, and `diff --stat` naming those two files alone — or BLOCKED; then
`cd /root/tz72-work && I fingerprint` into `logs/12-fingerprint.log`, `FINGERPRINT PASS`, `engine/km1-bot.py`'s `frozen`
row read from the primary checkout, not the worktree; then the commit — `git -C /root/tz72-work/wt add engine/km1-bot.py
research/tz72-km1-v3.py && git -C /root/tz72-work/wt commit -m "TZ-72: KM1's third version - its messages alone: the
results digest three times a day, the attestation's reminders and its renewal, «Статус» without the list;
engine/km1-bot.py, research/tz72-km1-v3.py"`, a trailer the session's attribution rule adds allowed — and `git -C
/root/tz72-work/wt push -u origin tz-72-km1-v3` into `logs/13-push.log`; a push the URL's credential refuses goes again
with `-c credential.helper='!gh auth git-credential'` (map §6, git remote); then `git -C /root/btc-5m-twap ls-remote
origin refs/heads/tz-72-km1-v3` into the same log, the pushed commit. `gh pr create --base main --head tz-72-km1-v3
--title "TZ-72: KM1's third version" --body "TZ-72 - KM1's third version, its messages alone: the results digest at
06:00, 12:00 and 18:00 UTC without sound, the attestation's reminders and its renewal with a sound, «Статус» without the
list; its rule, money, stops, reading and requests unchanged; the run's instrument. Not to be merged before the
Architect's verdict."` into `logs/14-pr.log`. **Nothing of B-DEPLOY runs before the push is read on `origin`** — the
code the host runs is the branch's.

### 3.2 The self-tests, on both hosts

`cd /root/tz72-work && I selftest` into `logs/20-selftest.log`: **`SELFTEST PASS: 37 checks, 37 passed`**. KM1's own on
the capture host, from the stage, where its three frozen files lie beside it — `cd /root/tz72-work/stage/engine && nice
-n 19 /root/tz04a-env/venv/bin/python -B km1-bot.py selftest >> /root/tz72-work/logs/21-unit-selftest.log 2>&1` —
**`SELFTEST PASS: 137 checks`**, about `420` s of the wall clock and `22` s of the processor in the Architect's timed
runs, run as a background command of the session (map §7 item 228). **On the Kalshi host, in a transient scope of its
own, `MemoryMax=192M`, so that a peak above the Architect's ends it and nothing beside it** (§0.4): `R 'cd
/root/tz72-work/engine && { date -u +%FT%T.%NZ; systemd-run --scope --quiet -p MemoryMax=192M -p MemorySwapMax=0 nice -n
19 /usr/bin/python3 -B /root/tz72-work/engine/km1-bot.py selftest; echo "exit=$?"; } >>
/root/tz72-work/logs/51-unit-selftest.log 2>&1; tail -n 5 /root/tz72-work/logs/51-unit-selftest.log'`, **137 checks**,
as a background command of the session, so that no call's timeout ends it. Each test's temporary tree removed by
itself; every flow under its own mode's policy (map §7 item 219). A FAIL — or a traceback, or a scope's end by its
memory — is BLOCKED, and nothing of this TZ's is installed.

### 3.3 The directories beside this session

`cd /root/tz72-work && I scratch "$(dirname "$S")"` into `logs/30-scratch.log` — its argument the session's own
directory, so that it lists the directory holding it (map §7 item 150); then B-RECLAIM-SCRATCH: for every directory it
names `earlier`, `I reclaim <dir>` into `logs/32-reclaim-scratch.log` and, on its `RECLAIM PASS`, `rm -rf <dir>` and
`test -e <dir>; echo "exit=$?"`, `exit=1`.

### 3.4 B-DEPLOY — G-STUDIO, G-K2, KM1 before, the reader read, KM1 stopped and replaced, G-REPROVE, G-UNIT, G-LIVE

**Only where §3.1's push was read on `origin` and §3.2's three self-tests read PASS.** **B-DEPLOY**, Appendix C, run on
the Kalshi host by one line, the Executor's, into `logs/36-deploy-start.log`:

```
R 'systemd-run --unit=tz72-deploy --collect --property=TimeoutStartSec=infinity /bin/bash /root/tz72-work/b-deploy.sh; echo "exit=$?"'
```

so that no dropped connection ends it. **Its steps, each gated on the one before it** (§4): KH from the work tree's
copy; **G-STUDIO again**, at the install's own instant, a report — its `exit=4` goes on, any other end a FAIL (§0.6);
**G-K2** — K2's installed code `bbc0b7ef…`, its unit not active and its stop record standing, read and printed, nothing
of it touched; **KM1 before** — its unit active with no stop record, its `status`, its installed code `361887d2…`, the
staged bytes of the third and the second versions at §0.1's SHA-256, KM1's unit file in its tree and in
`/etc/systemd/system` equal to the stage's `km1-bot.service`; **a hold of its own waited out** — `state.json`'s `hold`
read every `60` s, `31` reads at most, while no bid of KM1's rests and a reprove in it would place none: lifted, the run
goes on; KM1 stopping itself in it, or the hold standing at the last read, a FAIL before anything is touched; **the
reader read** — its four files' SHA-256 against TZ-71a's, its timer's and its service's states and its record, printed,
a report; **KM1 stopped** — `systemctl stop`, **G-STOP1** from its last `term` event; **its code replaced**,
`km1-bot.py` `0600`, the five files of its tree read back at the third version's SHA-256s — its three frozen files and
its unit file's copy unchanged; **G-REPROVE**, once; its stop record `reprove` read and cleared by `clear-stop`;
**G-UNIT** — `systemctl start`, read 60 s on, its digest's slot and mark in its state within 180 s; **G-LIVE** — 900 s
after its start, its Telegram's errors since its start printed; **G-K2 again**. Its last line `B-DEPLOY END exit=0`, or
`FAIL at …` and `END exit=1` — **and a FAIL after KM1 was stopped runs G-RESTORE**: the third version stopped where it
started, KM1's second version `361887d2…` installed again from the stage and read back, any stop record of this run's
cleared by the second version's `clear-stop`, KM1 started and read 60 s on — `G-RESTORE PASS` where its start line is
there and it is active.

**The Executor reads** `R 'tail -n 40 /root/tz72-work/logs/60-deploy.log'` every 60 s **by a background command of the
session** (map §7 item 228), its output into `logs/37-deploy-reads.log`, for at most 120 minutes from its start — the
hold's 31 at most, the reprove's at most 60, G-LIVE's 15 from KM1's start, G-UNIT's reads inside them, and the steps'
own — until its last line is `B-DEPLOY END exit=…`; at the bound, BLOCKED, the unit's state read by `L "unit bound"
71-unit`. **Where the classifier refuses the line**, the Boss runs it, unchanged, on the capture host. **The Boss has no
act inside B-DEPLOY.**

### 3.5 The closing reads and the Kalshi host's logs copied

`L status 70-status`; `L "unit closing" 71-unit`; `L host 72-host-after`.

**The Kalshi host's logs**, into `logs/80-kh-copy.log`: `R 'cd /root/tz72-work && tar -cf - logs' | tar -C
/root/tz72-work -xf - --one-top-level=kh` and `R 'cd /root/tz72-work && find logs -type f -exec sha256sum {} + | sort
-k2' > /root/tz72-work/aux/kh-remote.sha` beside `cd /root/tz72-work/kh && find logs -type f -exec sha256sum {} + |
sort -k2 > /root/tz72-work/aux/kh-local.sha`, and `cmp` of the two — equal, or BLOCKED. Into `logs/90-closing.log`:
§0.3's reads again; `R 'ls -la /etc/kalshi-bot /etc/kalshi-bot/km1 /root/km1-bot-svc /root/kalshi-attest-svc
/var/lib/kalshi-attest; systemctl show k2-bot.service km1-bot.service kalshi-attest.service kalshi-attest.timer -p Id -p
ActiveState -p MainPID -p NRestarts -p UnitFileState'` — names, modes, sizes and states alone; and contract §4.2's
separation self-check. **G-PRINT**, into `logs/99-selfcheck.log`, over every log of both work trees:

```
cd /root/tz72-work && for f in logs/*.log kh/logs/*.log; do [ -f "$f" ] || continue; a=$(grep -E -o '([0-9]{1,3}\.){3}[0-9]{1,3}' "$f" | grep -v -E -x '0\.0\.0\.0|127\.0\.0\.1' | wc -l); b=$(grep -E -c '[0-9]{8,10}:[A-Za-z0-9_-]{35}' "$f"); c=$(grep -c -e '-----BEGIN [A-Z ]*PRIVATE KEY' "$f"); case "$f" in logs/03-host-gate.log|logs/30-scratch.log|logs/32-reclaim-scratch.log|logs/90-closing.log) d=-;; *) d=$(grep -E -c '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' "$f");; esac; echo "$f ipv4 $a token $b private-key $c uuid $d"; done >> logs/99-selfcheck.log 2>&1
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
| access, the copy | §0.6: the Executor's key, the pinned host key, the work tree absent, KM1's key, token and chat present, KM1 active and enabled at its second version's code with no stop record, K2 stopped with its record, the room on `/`; the eight files at §0.1's SHA-256 | the shell |
| **KH** | `KH1` to `KH5`, `5 of 5` | KM1's `mode_host` |
| **G-LOGINS** | `L1` to `L5`, `5 of 5` | K2's `mode_logins` |
| **G-STUDIO**, a report | `exit=0` — the studio not installed, or its `15 of 15` conditions hold — or `exit=4`, each failed condition named; any other end BLOCKED (map §7 item 233, revised) | the instrument's `mode_studio`, at §0.6 and B-DEPLOY step 0 |
| the branch | §3.1: two files, the push, the pull request | the shell |
| SELFTEST | the instrument's `37 of 37`, at §0.1 before its first use and at §3.2; KM1's `137` on each host | §0.1, §3.2 |
| **G-K2** | K2's installed code `bbc0b7ef…`, its unit not active, its stop record standing — before and after | B-DEPLOY steps 1 and 8 |
| **KM1 before** | active with no stop record; its installed code `361887d2…`; the staged bytes; its unit file unchanged; no hold, or its hold lifted within `31` reads | B-DEPLOY step 2 |
| the reader, read | its four files' SHA-256, its units' states and its record printed — a report | B-DEPLOY step 3 |
| **G-STOP1** | KM1 inactive; its last `term` event `cancel_all` `204` and `resting_gone` not `null` | B-DEPLOY step 4 |
| the replacement | the five files of its tree at the third version's SHA-256s | B-DEPLOY step 5 |
| **G-REPROVE** | Q1 to Q6; **G-POST**, **G-REST**, **G-CROSS**, **G-CANCEL**, **G-STOP**, **G-LEDGER**; `G-REPROVE PASS`; its stop record `reprove`, cleared | `reprove_flow`, B-DEPLOY step 6 |
| **G-UNIT** | at 60 s: active, enabled, its start line, its cgroup's `memory.low` `104857600`; within 180 s, read at 60 s and then every 30 s, its state's `digest_slot` a number and `digest_mark` a record | B-DEPLOY step 7 |
| **G-LIVE** | at 900 s: active, the same `MainPID`, `NRestarts` as at G-UNIT, no stop record, two passes of the scan more than at its start | B-DEPLOY step 8 |
| **G-RESTORE** | after a FAIL with KM1 stopped: its second version `361887d2…` installed and read back; active with its start line | B-DEPLOY's `fail` |
| G-PRINT | `0` of each form | §3.5 |

### 4.1 G-STOP1 and G-REPROVE — KM1 replaced over its own state

**G-STOP1:** `systemctl stop km1-bot.service` — KM1's second version reads its `SIGTERM` at its next safe point, cancels
every resting order of subaccount `1` by one request naming it, reads them gone, writes its `term` event and exits `0`,
no stop record (TZ-64 §1.7) — then the unit `inactive` and its last `term` event with `"cancel_all":204` and
`"resting_gone"` a number. **G-REPROVE:** `reprove_flow`, once for this code, by B-DEPLOY's `eng reprove` (TZ-71a §1.6,
unchanged): `G-REPROVE Q PASS: 6 of 6`; every gate line; the `REPROVE` line — prior codes by their first twelve
characters, the bids, the cross, the cancel, the final reads, the cash less the unit's money and the ledger's counts —
`G-REPROVE PASS`, `exit=0`; then its stop record `reprove`, cleared. **Where a step rests on a venue behaviour not
measured** (map §7 items 191 and 225) — its refusal reads FAIL at its own gate, the run does what B-DEPLOY's `fail`
says, and the report quotes Kalshi's words.

### 4.2 G-UNIT's digest — the third version running its messages

Within 180 s of its start — read at 60 s and then every 30 s, five reads at most — `state.json` holds `digest_slot`, a
number — the slot it started in — and `digest_mark`, a record: the settled positions' count, those won and their result
at its first start under this version (`run`). KM1 writes its state at the end of its first ledger cycle, seconds after
its start, and else at the end of its first turn, after its first pass of the scan, about a minute on the listing of
2026-12-06 (`step`, `ledger_cycle`, `save`). The second version writes neither, so the read proves the code the unit
runs is the one whose messages this TZ specifies; B-DEPLOY prints the slot and the mark. **The digest's own lines are
the self-test's to prove** (§5), on the stand-in's money; the first live digest comes at the next of 06:00, 12:00 and
18:00 UTC, for the Boss to read.

### 4.3 What the readings decide — G-DEPLOY

**G-DEPLOY PASS** where every gate from FINGERPRINT to G-K2 after reads PASS but G-STUDIO and the reader's read, which
report: KM1 quotes the favourite from subaccount `1` by its third version, its reading carried on — **its reading, at
every 100th unit, stays the next step of its track** (TZ-64 §1.5; map §9 O9). **BLOCKED** at the first gate that does
not pass, as §0, §3 and B-DEPLOY say: before KM1's stop, nothing of KM1's changes; **after KM1's stop, G-RESTORE puts its
second version back** — KM1 quoting as before this run — and the report says whether `G-RESTORE PASS` read; where it did
not, KM1 stays down, its unit stopped, and the report's §6 says so first.

### 4.4 The stops — CANON hard rule 14

**KM1 stops itself** as TZ-64 §1.3, §1.5 and §1.7 and TZ-71a §1.2 fix — each a stop record, exit `3`, every resting order
of subaccount `1` cancelled and read gone; **its hold** cancels them too and places none while it stands. **The Boss's
own stops:** «Стоп» in KM1's chat; `systemctl disable --now km1-bot.service` on the host, which KM1 answers by
cancelling every resting order of subaccount `1` before it exits; and KM1's key's deletion in his Kalshi account. **The
reader's stop** stays TZ-71a's: `systemctl disable --now kalshi-attest.timer`. **K2's stop record stands, untouched;
nothing of this TZ clears it.**

---

## 5. The files

**Appendix A — `engine/km1-bot.py`**, KM1's third version (§1): modes `serve`, `host`, `find-chat`, `ready`, `prove`,
`reprove`, `clear-stop`, `status`, `unit LABEL` and `selftest`, as the second version's; the standard library alone;
TZ-58's, K0's and K2's files loaded by name, each by its SHA-256, as before; its own audit hook, TZ-71a's. **Its diff
against the second version, `361887d2…`**, read from `origin/main` at `46c1b80`: the module's text; `DAILY_AT_S` gone,
`DIGEST_HOURS`, `REMIND_LAST_S`, `BATUMI_S`, `NIGHT_H`, `EVENING_H` and `CASH_FRESH_S` new; `num`, `slot_of`, `quiet` and
`clock_text`, new and pure; `Unit.reconcile`, one line keeping the cash it read; `attest_cycle`, its reminders out and
the renewal in; `remind`, new; `report`, returning whether Telegram took the message; `tally`, `mark`, `cash_parts`,
`reading_line` and `digest_text`, new; `status_text`, from `tally`, its cash line in and its list out; `open_lines`' text;
`digests`; `stop`'s message, «Статус» and the list; `step`, calling `remind`; `run`, the digest's slot and mark and the
cash dropped at its start; the stand-in's Telegram, refusing while `tg_down`; and the self-test. **Its `selftest`, 137
checks** — TZ-71a's 113, one of them replaced, and twenty-four new — runs every flow under its own mode's audit policy on
a temporary tree against TZ-71a's stand-in of Kalshi and Telegram: **on literals** GNU date computed — the digest's
instants, an instant in UTC and Batumi's clock with its dates, and `quiet` at Batumi's night's edges; **in the main
world** — «Статус» with positions open, their count and sum and the cash, never their list, and one digest at 06:00
UTC, without sound; no hourly digest and no day's summary, the hour's counts in the journal; **in a world of their
own** — KM1 serving from a state of its own, two fills at `0.86`: «Статус», the start's message with no cash read before
it, a digest at its slot whose every line is the stand-in's own money, the next counting from the last, a digest
Telegram refused keeping its mark, a start after slots passed while KM1 was down sending none, the digest and «Статус»
reading nothing of the venue, the cash's instant beside it once old; the first end read, the reminders a day and three
hours before and at the cut-off each once with a sound, the renewal once, an end read three hours ahead its last
reminder alone, and an end whose day ahead falls in Batumi's night reminded at 21:00 in Batumi before it — `PASS` in the
Architect's runs, 2026-12-07, on Python 3.12.3 and 3.13.18. **The Architect put each of twenty-six defects back into
this text's code and ran it, 2026-12-07, Python 3.13.18 — each fails the test at the check named:**

| # | the defect put back | the check that fails |
|---|---|---|
| 71-01 | the first version's strike, records alone (TZ-64's) | "K2's three reads: the cash credited at each, nothing listed - no hold, no stop" |
| 71-02 | K2's rule, a strike at every read apart | "K2's three reads: the cash credited at each, nothing listed - no hold, no stop" |
| 71-03 | a hold without its cancel | "a hold: every bid of subaccount 1 cancelled" |
| 71-04 | the scan keeping each candidate's market document for its pass | "the scan's pass" |
| 71-05 | `replay_file` keeping every order | "orders.jsonl read line by line" |
| 71-06 | `attest_cycle` without the reader's record | "Sports bid by the reader's record" |
| 71-07 | the reprove without its own stop | "G-REPROVE PASS" |
| 71-08 | `target` counting KM1's own bid (TZ-64's) | "alone at our level we leave it; beside others we stay" |
| 71-09 | a cancel by id naming no subaccount (TZ-64's) | "every request of the account's but its subaccounts' balances named subaccount 1" |
| 71-10 | `book_cycle` without its series check (TZ-64's) | "its bid cancelled an hour before the end" |
| 71-11 | `run` without its `SIGTERM` branch (TZ-64's) | "SIGTERM: every bid of subaccount 1 cancelled and read gone, exit 0, no stop record" |
| 71-12 | `prove_flow` without its cancel on failure (TZ-64's) | "a prove with no «Стоп» in its wait" |
| 72-01 | the hourly digest kept, the second version's | "no hourly digest and no day's summary: the hour's counts in the journal alone" |
| 72-02 | the day's summary kept, the second version's | "the next digest counts from the last; no day's summary" |
| 72-03 | the results digest with a sound | "«Статус» with positions open: their count and sum and the cash, never their list; one results digest at 06:00 UTC, without sound (TZ-72)" |
| 72-04 | «Статус» listing the positions not yet settled, the second version's | "«Статус» with positions open: their count and sum and the cash, never their list; one results digest at 06:00 UTC, without sound (TZ-72)" |
| 72-05 | the stop's message without that list | "the stop names what it holds, not yet settled" |
| 72-06 | no reminder three hours before the end | "the reminders a day and three hours before the end and at the cut-off, each once, with a sound" |
| 72-07 | every reminder due told, not the latest alone | "an end read three hours ahead: its last reminder due alone" |
| 72-08 | the renewal told at every read of an end | "the first end read, a day and more ahead: no reminder, no renewal" |
| 72-09 | the digest counting from the start, its mark ignored | "the next digest counts from the last; no day's summary" |
| 72-10 | no slot taken as sent at a start | "a start after slots passed while it was down: no digest of them, no day's summary, no hourly digest" |
| 72-11 | the digest and «Статус» reading the cash themselves, a request each (`cash_parts`) | "a start shows no cash read before it beside the positions read at it" |
| 72-12 | a cash read before the start kept beside the positions read at it | "a start shows no cash read before it beside the positions read at it" |
| 72-13 | the mark advanced on a digest Telegram refused | "a digest Telegram refused: its slot passed, its mark kept - the next counts from the last the Boss received" |
| 72-14 | a reminder ahead of the end in Batumi's night, `quiet` gone | "an end whose day ahead falls in Batumi's night: its reminder at 21:00 in Batumi before it" |

**Appendix B — `research/tz72-km1-v3.py`**, the instrument: TZ-71a's under this TZ's names — `fingerprint`, `number`,
`refs`, `scratch` and `reclaim` on the capture host, and on the Kalshi host `studio`, G-STUDIO, TZ-71a's read under a
root and through a runner, each fact guarded, and its report — **with (1)'s five limits judged at or under item 233's**
(`limits_hold`, §0.6); its `selftest`, **37 checks** — TZ-71a's 36 and one of `limits_hold`: the slice at `400M` and
`450M` holding, above `550M` or `600M`, `infinity` or unread failing. **Appendix C — `b-deploy.sh`**, B-DEPLOY, on the
stage alone. **KM1's unit file, `deploy/systemd/km1-bot.service`, stays TZ-64's, `4a3da4cc…`**, `MemoryMax=192M`: the
third version's peaks are the second's (§0.4).

---

## 6. Cost

**Compute:** KM1's `selftest` about `420` s of the wall clock and `22` s of the processor in the Architect's timed runs,
most of the wall clock its stand-in's paced requests and its journal's syncs; the instrument's under 2 s; `fingerprint`
under 2 s over the 92 rows' files; `studio` under 30 s and at most `160` s by its calls' timeouts; `number`, `refs` and
`scratch` under 5 s; `reclaim` under 5 s a tree; `host` under 2 s; `logins` under 60 s at the journal's `512M` bound;
**`reprove` — one pass of the scan, at its cap `400` pages and every market a candidate, `4,400` requests at the
pacing's `0.1` s and Kalshi's answer, under `0.7` s each, under `3,100` s; on the listing of 2026-12-06, about a minute
[TZ-71a's reprove, 21:28:53 to 21:30:06 UTC, its report]** — three bids, at most `30` reads for each of G-REST and
G-CANCEL, the stop's `30` reads and G-LEDGER's `300` reads `1.1` s apart, `330` s. **No check reaches `3,600` s of
compute.** **Waits, not compute:** the hold at most `31` × `60` s; G-UNIT `60` to `180` s, inside G-LIVE's; G-LIVE `900` s from KM1's start;
G-RESTORE `60` s; B-DEPLOY's read at most 120 minutes = the hold's 31 + the reprove's at most 60 at its cap, about 2 on
the listing + G-LIVE's 15 from KM1's start, G-UNIT's reads inside them, + the steps' own and a margin. **Fail-fast bounds, each derived:** the hold `31`
× `60` s, past `HOLD_MAX_S`, `1,800` s, at which KM1 stops itself; `READS` `30` × `READ_GAP_S` `1` s, G-REST's and
G-CANCEL's; `REPROVE_READS` `300` × `BALANCE_GAP_S` `1.1` s, G-LEDGER's; G-LIVE `900` s, three of `SCAN_S` `300`. **KM1
down:** from G-STOP1 to G-UNIT about two minutes on TZ-71a's run — its bids cancelled, its positions held.

---

## 7. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit; the report quotes each.

- **V1** `ready=1` and `exit=0` of §0.0; §0.1's eight `created` lines at their SHA-256; the instrument's
  `SELFTEST PASS: 37 checks, 37 passed`, before its first use.
- **V2** `FINGERPRINT PASS: revision 2026-12-07-d; anchors 6 of 6, 4 re-derived; rows 92: frozen 89 of 89 equal,
  tracked 2, reported 1`, at §0.2 and §3.1.
- **V3** H1 to H5, the memory and disk gates: eight checks of §0.3; TZ-71a's tree printed.
- **V4** `NUMBER PASS - 2 of 2`; `refs/heads/tz-72-km1-v3 absent`.
- **V5** §0.6: `exit=0`, the two fingerprints, `root`, `work tree exit=1`, KM1's five files present, KM1 `active` and
  `enabled` at `361887d2…` with no stop record, K2 at `bbc0b7ef…` not active with its stop record, the room on `/`; the
  reader's code, record and timer printed; the copy's eight SHA-256 equal.
- **V6** `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`; G-STUDIO's report — `G-STUDIO PASS`, the studio not installed
  or `15 of 15 conditions hold`, or `G-STUDIO FAIL: k of 15 conditions hold`, `exit=4` — with each `STUDIO` line.
- **V7** the branch's two files at §0.1's SHA-256, `diff --stat` naming them alone; the push and its commit on
  `origin`; the pull request.
- **V8** `SELFTEST PASS: 37 checks, 37 passed`; `SELFTEST PASS: 137 checks` on each host, with KM1's `SCAN MEMORY` line.
- **V9** B-DEPLOY: `G-STUDIO read:` again; `G-K2 before`; `KM1 before` with its `status`; the staged bytes `OK`; `KM1
  before: running, no hold`, or its hold's reads and then that line; the reader's lines; `G-STOP1 PASS` with its `term`
  event; the replacement's five `OK` lines; every `REPROVE` and gate line of G-REPROVE, `G-REPROVE PASS`; `CLEARED the
  stop record reprove`; `G-UNIT its digest: slot …, mark …`; `G-UNIT PASS`; `G-LIVE PASS` with the passes of the scan,
  its memory line and its Telegram's line; `G-K2 PASS`; `B-DEPLOY END exit=0` — **or `FAIL at …`, and after KM1's stop
  `G-RESTORE PASS` or `G-RESTORE FAIL`, and `END exit=1`.**
- **V10** §3.5: KM1's `status` and `unit` lines; `KH PASS` after; the Kalshi host's logs copied, `cmp` equal; G-PRINT `0`
  of each form; contract §4.2's separation self-check.
- **V11** §9: both work trees removed, `exit=1` each; `RECLAIM PASS`; the two worktrees map §3 registers.

---

## 8. The report

`CryptoReports/TZ-72-km1-v3-report.md`, contract §8's sections in their order. **§2 Measurements** gives, beside §7's
lines: **the Kalshi host** — `40-host.log`, `41-logins.log`, `42-studio.log` and `72-host-after.log` whole; **KM1** —
`60-deploy.log` whole: G-K2, KM1 before, the reader's read, G-STOP1, the replacement, G-REPROVE's every line, the clear,
G-UNIT with its digest, G-LIVE and G-K2 after, or the FAIL and G-RESTORE; `70-status.log` and `71-unit.log`; **the
self-tests** — each `SELFTEST` line and KM1's `SCAN MEMORY` line, with each peak; **the capture host** — §0.3's and
§3.5's reads, the room and its margin; and **every free-space and `MemAvailable` read**, with its instant and its bound.
**§4 Gate** states the reading — G-DEPLOY PASS or BLOCKED — in its first line, **with G-REPROVE's bids — market, side,
price and status — its cross and its cancel in the next, the reader's record — Kalshi's status and the attestation's end
— in the third, and KM1's reading, its passes of the scan and its digest's slot and mark as B-DEPLOY prints them after
G-LIVE in the fourth.** **§6** names every departure, every command beyond this text, every refusal by the classifier
with the block, its words and who ran it, and every block run by the Boss with its instant — and, where G-LOGINS read
FAIL, first, the Boss's act: delete `k1-stockholm` and `km1-stockholm` in his Kalshi account; where G-RESTORE read FAIL,
first, that KM1 is down; where KM1 had a stop record at §0.6, first, its ground, instant and detail. **The report prints
no address of either host, no private key, token, chat id or bot name, and no Key ID or order id beyond its first eight
characters** — G-PRINT asserts the logs it quotes carry none. **Where G-STUDIO read `exit=4`, §6 names first each
condition that failed and what it read**, for the Boss to give the studio's architect (§0.6).

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

**The Kalshi host, after §3.5's copy — and not at all where `tz72-deploy` read `active` at the bound (§3.4), which the
report names for the next TZ to reclaim:** `R 'rm -rf /root/tz72-work; test -e /root/tz72-work; echo "exit=$?"'` into
`logs/95-kh-reclaim.log`, `exit=1`. **Nothing of K2's, KM1's or the reader's is removed:** `/root/k2-bot-svc`,
`/root/km1-bot-svc`, `/root/kalshi-attest-svc`, the unit and timer files, `/var/lib/k2-bot`, `/var/lib/km1-bot`,
`/var/lib/kalshi-attest` and `/etc/kalshi-bot` stay. **The capture host:** B-RECLAIM-OWN, once the report is drafted and
before it is committed — `cd /root/tz72-work && I reclaim /root/tz72-work` into `S/reclaim.log` — every file of the work
tree but the worktree's and the self-test's copied into `/root/btc-forensics/` by exclusive create, each by its SHA-256
— `RECLAIM PASS`; then `git -C /root/btc-5m-twap worktree remove /root/tz72-work/wt`, `cd / && rm -rf /root/tz72-work`,
`test -e /root/tz72-work; echo "exit=$?"`, `exit=1`, and `git -C /root/btc-5m-twap worktree list` printing the primary
checkout and `/root/btc-recorder-svc`, the two map §3 registers (map §7 item 221). The report quotes `S/reclaim.log` and
names every file §3.3 and B-RECLAIM-OWN copied and the forensic store's count before and after; the session's own
scratchpad directory is reclaimed by the next TZ (map §7 item 150).

---
## 10. Pre-send checks

Performed by the Architect on 2026-12-07 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-72-km1-v3.md` and `SYSTEM-MAP.md`, read; `CryptoTZ/TZ-71a-km1-v2.md`, `CryptoTZ/TZ-64-km1-unit.md` and `CryptoReports/TZ-71a-km1-v2-report.md`, cited; `engine/km1-bot.py`, replaced on the branch, and read at `361887d2…` from `main` for the stage's `v2/`; `research/tz72-km1-v3.py`, new on the branch; `engine/k2-bot.py`, `research/tz56-k0-favourite.py`, `research/tz58-kalshi-host.py` and `deploy/systemd/km1-bot.service`, read and staged; the four anchor files, read by `fingerprint`; `research/tz33-reward-book-capture.py`, cited; `engine/kalshi-attest.py`, `deploy/systemd/kalshi-attest.service` and `deploy/systemd/kalshi-attest.timer`, their installed copies' SHA-256 read on the Kalshi host against map §0's rows; `CryptoReports/TZ-72-km1-v3-report.md`, written. **Entry points:** the instrument's seven modes, `studio` among them; KM1's third version's `host`, `reprove`, `clear-stop`, `status`, `unit`, `serve` and `selftest`; its second version's `clear-stop`, `unit` and `serve` in G-RESTORE; K2's `logins`; `b-deploy.sh`. **Outputs:** the two work trees, the stage and the worktree; KM1's code replaced on the Kalshi host and its own records there; the forensic copies; the report. **Against §2's prohibitions, by path and by content class:** item 1 — `engine/km1-bot.py` is the one committed file modified, exempted in item 1 itself, and `research/tz72-km1-v3.py` is new; item 2 — every read of K2's tree and of the reader's the body makes is in §2's Kalshi-host lists by name: §0.6's existence reads, hashes and states, G-K2's, G-STUDIO's hash of K2's unit file, B-DEPLOY's reads of the reader's files, units and record, and KM1's `serve` reading the reader's record, exempted in item 2 itself; items 3 and 4 — every request is KM1's, Telegram's by KM1's token, GitHub's by `git` and `gh` for the branch and the pull request; item 5 — every process named in its list, `systemd-run` for B-DEPLOY and §3.2's scope among them; item 6 — the outputs that carry a price, a fill or an account's fact: KM1's `REPROVE` line, `status`, `term` event, its digest's slot and mark and its count of Telegram's errors, and the reader's record as B-DEPLOY prints it, each named in item 6 with what it prints; item 7 — no dataset. **No intersection left.** |
| **C2** | origin of every expectation | **§5 and §7:** `137` and `37` — the self-tests of Appendices A and B, the counts their own code asserts and prints, counted by the Architect's runs on their final bytes under Python 3.12.3 and 3.13.18 on 2026-12-07; the twenty-six defects and the check each fails — the Architect's runs, one copy each, Python 3.13.18, each failure line matching its row; the self-test's expected lines — the stand-in's money computed by hand, `50` less two fills of `0.10` at `0.86`, plus `0.10` for the one won, and the instants by `clock_text`, itself checked against literals GNU date computed (`date -u -d …`, and Batumi's by `TZ=Asia/Tbilisi`); KM1's unit file's values — `deploy/systemd/km1-bot.service` at `4a3da4cc…`. **§0.1:** the eight SHA-256 and `864,016` bytes — computed by the Architect with `hashlib` over the appendices as extracted by §0.1's own script, run unchanged on a clone of `main` at `46c1b80` with this file and the map added, the five checkout files' quoted from map §0's rows. **§0.2 and V2:** revision `2026-12-07-d`, `92`, `89`, `2`, `1` — quoted from map §0 of that revision and re-derived by the rehearsal's `fingerprint`. **§0.3:** `1,044,104,381` — TZ-71a's report, its §6 item 11. **§0.4:** `201,432,000` = `2 × ⌈84,000,000 × 1.199⌉`, `84,000,000` above KM1's self-test's `80,359,424` and `81,485,824` and the instrument's `23,453,696` at most, its `fingerprint`'s — the Architect's runs; `7,845,535,636` = `7,300,000,000 + 445,535,636 + 100,000,000`, the session's writes `27,000,000 + 864,016 + 20,000,000 + 5,000,000` under `100,000,000`, the worktree's bound from `main`'s `26,206,896` bytes at `46c1b80` with this file, the map and the two branch files; `2,247,483,648` and `230,208,000` — Appendix A's `DISK_FLOOR` and `MEM_FLOOR`, TZ-64's. **§1.2 and §1.3:** the digest's lines — the self-test's own; the instants of the reminders for the end of 2026-12-13T20:35:38Z — `quiet` and `clock_text` on `1797194138`, `quiet`'s value `1797094800`, 2026-12-12T17:00:00Z, GNU date's, a literal of the self-test. **§4, B-DEPLOY and Appendix C:** `104857600` — `100 × 1,048,576`, KM1's `MemoryLow`; `361887d2…`, `bbc0b7ef…`, `4a3da4cc…`, `7241a14a…`, `8db15b71…`, `2e2d7bee…`, `068ab659…` and `64cb3257…` — map §0's rows; `31` reads — `HOLD_MAX_S`, `1,800` s, plus one at `60` s apart. **§6:** `420` s and `22` s — the Architect's timed runs; the reprove's minute — TZ-71a's report, 21:28:53 to 21:30:06 UTC. **No expectation depends on a quantity this TZ measures:** the bids, the fills, the passes of the scan, the record's status and the attestation's end, KM1's state, its digest's slot and mark and its reading stand as relations — at least one, two more than at the start, a number, a record, as before — that hold for every admissible value. |
| **C3** | shape of every diff | **`engine/km1-bot.py` replaces committed lines**, read from `origin/main` at `46c1b80`, where it is TZ-71a's at `361887d2…`: `50` of its `3,237` lines, in its module text (one), its constants (`DAILY_AT_S` and `REMIND_S`, two), `attest_cycle` (its docstring's last line and its eleven lines of reminders), `status_text` (sixteen), `open_lines`' docstring (three), `digests` (thirteen — the hourly digest's report and the day's summary), `stop`'s message (one), the stand-in's `__init__` (one) and the self-test's check "«Статус» and a digest" (one); `408` lines inserted. `research/tz72-km1-v3.py` is new: none. The words "insertions only" appear nowhere in this file. |
| **C4** | cost of every check | §6, each at its population's upper bound: KM1's `selftest` `420` s of the wall clock and `22` s of the processor in the Architect's timed runs, its own fixed population — its scan's pass `24` pages, its orders' file `30,003` orders, its messages' world; the instrument's under 2 s, twice — at §0.1 before its first use and at §3.2; §0.0's read at most thirty reads `60` s apart, `1,740` s of waiting and no compute; `fingerprint` under 2 s over 92 rows; `studio` at most `160` s by its calls' timeouts; `logins` under 60 s at the journal's `512M`; **the reprove's pass of the scan at its cap, `400` pages, every market a candidate — `4,400` requests at the pacing's `0.1` s and Kalshi's answer, under `0.7` s each, under `3,100` s**; G-REST and G-CANCEL `30` × `1` s each; G-LEDGER `300` × `1.1` s; the hold `31` × `60` s and G-UNIT's digest `4` × `30` s of waiting. **No check reaches `3,600` s of compute.** Each fail-fast bound in §6 is derived beside it. |
| **C5** | every count | Re-derived from the sets this file defines: §0.1 — eight files, eight rows of its table; `864,016` bytes their sum; §0.3 — eight checks, H2 two, and six units printed; §0.6 — the copy's eight files — five in `engine/`, one in `v2/`, one in `research/` and `b-deploy.sh`; eight abbreviations, `L`, `LK` and `LI` among them; §1.1 — six changes; §1.2 — nine lines of the digest, the ninth only while the attestation leaves its categories out; §4.1 — six Q checks and six gates; §1.6 — 73 of K2's names, unchanged; G-STUDIO — fifteen conditions, TZ-71a's; §3.1 — two branch files; §3.2 — three self-tests, the instrument's and KM1's on each host; §5 — `137` = `113 − 1 + 1 + 24`: TZ-71a's 113, its "«Статус» and a digest" replaced by one, and twenty-four new — three on literals, one in the main world (no hourly digest, no day's summary) and twenty in the messages' world, seven of them "serve runs"; the instrument's `37` = `36 + 1`; twenty-six defects — fourteen of the messages', TZ-71a's twelve — each run; G-PRINT's four exempt logs; B-DEPLOY's twenty paths in the harness (C9); §7 — V1 to V11. **Every literal changed while this file was written was searched across it** — the self-tests' counts, the map's revision, the rows, the stage's files and bytes, the copy's files and the hashes, each filled from one source by the assembly. |
| **C6** | every population | KM0's `+2.72`, which «Статус» quotes — TZ-62's 5,000 members; the hour's counts — each hour of KM1's run; the self-test's figures — its synthetic worlds, built under its temporary tree; the peaks — the Architect's runs of the named code on 2026-12-07; the end of 2026-12-13T20:35:38Z — TZ-71a's G-ATTEST read; KM1's minutes down and the reprove's minute — TZ-71a's run; `26,206,896` bytes — `main` at `46c1b80`, `git ls-tree -r -l`; the margin's `1,044,104,381` — TZ-71a's §3.5 read; map §6's free bytes and memory — TZ-58's, TZ-64's and TZ-71a's reads. |
| **C7** | every signature and every behaviour | Read at `origin/main`, `46c1b80`. **`engine/k2-bot.py` at `bbc0b7ef…`:** `def positions_of(keys, fills, settles)` — each position's `"cost"` its fills' price and fee, `"revenue"` its settlement's where it settled, `"settled"` its instant or `None` — which `tally` sums over `held()`'s keys, those whose markets hold a fill of KM1's orders, the positions `check` takes, as §1.2 says; `def sub_cash(rows, sub, shard)` — `return fr(found[0].get("balance")) if len(found) == 1 else None`, the subaccount's one row, which `reconcile` keeps as the cash §1.2 shows; `def units_of(positions, now)` — the units final `SETTLE_LAG_S` before `now`, which `reading_line` counts as `check` does; `def series_allowed(s, now, attest_exp)` — a category of `ATTESTED` allowed only while `now < attest_exp - ATTEST_MARGIN_S`, `ATTEST_MARGIN_S = 3600`; `class Tg`, `def send(self, text, silent=False)` — `self.call("sendMessage", …, disable_notification=silent)`, and `def call(self, method, wait=0, **params)` — `raise TgError(…)` where the answer's `ok` is not `True`, so `report`'s `False` is a refused send; `def usd(x, places=2)` and `def usd_signed(x, places=2)`; `class Journal`, `def write(self, kind, **fields)` — `json.dumps(rec, sort_keys=True, separators=(",", ":"), …)` with `"k": kind`, so B-DEPLOY's `grep` of `"k":"term"` and its count of `"k":"tg"` read it. **KM1's second version, `361887d2…`:** `Unit.shutdown` — the cancel naming subaccount `1`, `resting_gone`, the `term` event `cancel_all` and `resting_gone`, no stop record, exit `0`, which G-STOP1 reads; `clear_stop` — `assert rec is not None`, `os.rename(paths.stop, dest)` into `stops/`, the record kept; `mode_serve` — a stop record standing, exit `3` before any request; `mode_status` — `state.json`'s fields and the orders' counts; `attest_cycle` — `self.st["attest_exp"]` the last end read, which the third version's `attest_last` starts from. **The third version's own functions,** Appendix A, read against every sentence of §1, §4.2 and §5 that names them — `num`, `slot_of`, `quiet`, `clock_text`, `reconcile`'s kept cash, `attest_cycle`, `remind`, `report`, `tally`, `mark`, `cash_parts`, `reading_line`, `digest_text`, `status_text`, `open_lines`, `digests`, `stop`, `step` and `run`; **the instrument's,** Appendix B — `def limits_hold(sl)`, every limit digits and at or under item 233's, which `studio_judge`'s row (1) reads; `studio_report` — `return lines, 0` where not installed, `return lines, (0 if not bad else 4)` otherwise; **B-DEPLOY's,** Appendix C — `digest`, exit `0` only where `digest_slot` is a number and `digest_mark` a record; `hold`; `fail`. Sentences rewritten in this pass: §0.4's instrument peak, from its self-test's to its `fingerprint`'s, the larger. |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-07-d`: 89, 98, 118, 124, 127, 132, 137, 138, 140, 144, 150, 156, 174, 175, 177, 191, 212, 219 to 222, 224 to 228, 233 and 236 to 244. **Duties discharged before this TZ (CANON PART VI's fifth rule):** item 243's scope — §1; item 242's "the Boss's request → TZ-72" — §1.4; item 236's "a later TZ that changes K2's code names whether KM1's pin moves" — K2's code does not change, and KM1's pin stays `bbc0b7ef…`; item 236's "every later unit whose orders rest cancels every one of them at systemd's stop" — the third version keeps `shutdown` and `mode_serve`'s cancel; item 240's rules (1) to (4) — C9; item 233's G-STUDIO again — §0.6 and B-DEPLOY's step 0, its (1) as item 242 accepted it; item 212's logins — G-LOGINS; item 241 (4) — the header. **CANON PART IV's control names "every fill … in an hourly digest, sent silent" for a unit whose fills are many; the Boss's specification of 2026-12-07 (item 243) is the later instruction, and map §7 item 244 (10) records it for the CANON's next revision, which §9 O7 carries.** Map §0, §1, §3, §5, §6's rows by name and §9's rows; the contract's §1 steps 1 to 4, §4.2, §5, §8 and §10; CANON hard rules 2, 5, 13 to 17, PART III, PART IV's keys and control, PART VI's rules; TZ-71a's header, §0, §2, §3, §4 and Appendix F; TZ-71a's report, its departures 9, 10 and 11 and its reprove's instants; TZ-64's §1. **The Boss's words are paraphrased in map §7 item 243, never quoted.** Every internal reference, §0 to §10, resolves to a heading of this file. |
| **C9** | names and paths — the class TZ-71 blocked on (map §7 item 240) | **Static:** `pyflakes` 4.1.0 over the two Python files this TZ ships — Appendices A and B — **no undefined name**; `shellcheck` 0.11.0 over Appendix C, `-S warning`: none. **Every mode of the instrument run:** `selftest` under Python 3.12.3 and 3.13.18, `37` checks; `fingerprint`, `number` and `refs` on the rehearsal's clone — `FINGERPRINT PASS`, `NUMBER PASS - 2 of 2`, `refs/heads/tz-72-km1-v3 absent`; `scratch` and `reclaim` on the Architect's host, a capture host's mark and a session tree of their own — an earlier session's directory named and kept nothing of, the work tree's files copied by exclusive create, `RECLAIM PASS`; `studio` as a real read on the Architect's own host — Docker's client present, no daemon, no studio — `G-STUDIO FAIL: 4 of 15 conditions hold`, `exit=4`, no traceback, and with a studio tree added. **B-DEPLOY run end to end** in a harness — `systemctl`, `sleep`, KM1's modes and the instrument's `studio` stood in, the stop record's, the `term` event's, the state's and `service.log`'s shapes KM1's, its paths under a root of its own, Appendix C otherwise as staged — **through twenty paths, each ending as §3.4 and §4.3 say, no shell error:** KM1 running, every gate passing — `END exit=0`, the third version installed and active; its hold lifting after two reads — on, `END exit=0`; its hold ending in its own stop, and standing past 31 reads — FAIL before anything; a stop record before; KM1 not running; its installed code not the second version; KH failing; K2 active — each FAIL before anything, nothing touched; G-STUDIO `exit=4` and `exit=0` — on, `END exit=0`; G-STUDIO crashing — FAIL before anything; its digest's slot and mark in its state only at G-UNIT's second read — on, `END exit=0`; G-STOP1's `resting_gone` `null`, G-REPROVE failing and crashing, G-UNIT with no digest's slot and mark, G-LIVE seeing a restart and no pass of the scan — each `G-RESTORE PASS`, the second version back and running; G-RESTORE with the second version not starting — `G-RESTORE FAIL`, `END exit=1`. |

**Unperformed checks:** none. **The studio's facts and KM1's state on the Kalshi host itself cannot be read from this
session;** every fact is guarded or read by B-DEPLOY's own gates. **Measured beside them, deciding nothing:** KM1's
self-test, `137` checks, PASS under Python 3.12.3 and 3.13.18 on Appendix A's bytes, its peaks `80,359,424` and
`81,485,824` bytes, and each of the twenty-six defects put back failing it at the check §5 names; the instrument's, `37`, PASS
under both; §0.1's script, the instrument's `selftest`, `fingerprint`, `number` and `refs`, rehearsed on a clone of
`main` at `46c1b80` with this file and the map added — `SELFTEST PASS: 37 checks, 37 passed`, `FINGERPRINT PASS: revision
2026-12-07-d; anchors 6 of 6, 4 re-derived; rows 92: frozen 89 of 89 equal, tracked 2, reported 1`, `NUMBER PASS - 2 of
2`, `refs/heads/tz-72-km1-v3 absent`, and §0.1's eight files, each at its SHA-256.

---

## Appendix A — `engine/km1-bot.py`, KM1's third version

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
                   chat. Its money and the venue's cash apart at RECON_STRIKES reads, since the last that reconciled,
                   with neither the venue's records nor the cash moved since the read before hold it - every resting
                   order of subaccount 1 cancelled, none placed - until a read reconciles. It stops - every resting order of subaccount 1
                   cancelled and read gone, a stop record that holds across restarts and boots, exit 3 - on «Стоп», on
                   its realized loss reaching its stop, on KM1 reading NO EARN, on a hold of HOLD_MAX_S, on a fill,
                   settlement or resting order not its own, on a fill of its that took liquidity, on a fill unconfirmed
                   for PENDING_MAX_S, on its key refused, on the clock and on the disk floor. systemd's SIGTERM is read
                   at the next safe point: every resting order of subaccount 1 cancelled and read gone, no stop record,
                   exit 0; an unexpected error cancels them before it is raised. The location attestation's end is
                   this key's read of it, or the attestation's reader's record where Kalshi refuses this key the read
                   (TZ-71). The orders that can matter no more leave its memory; orders.jsonl keeps every line.
                   Its messages (TZ-72): its results three times a day, at DIGEST_HOURS UTC, without sound - the cash
                   of subaccount 1 as its reconciliation last read it, the positions held at their cost, the settled
                   since the last digest and since its start, the sum at risk and the reading; the attestation's
                   reminders a day and three hours before its end - never in the Boss's night in Batumi, but before
                   it - and at the cut-off, and its renewal once read, each with a sound; with a sound as before, its
                   start, its stop, its hold and the hold's end, and the reading at every CHECK_EVERY units; «Статус»
                   on the Boss's ask. No message reads the venue.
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
CryptoTZ/TZ-72-km1-v3.md - its messages alone, its rule, money, stops, reading and requests unchanged. The TZ is the
specification.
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
PENDING_MAX_S = 600                      # a fill unconfirmed this long stops the unit
RECON_TOL, RECON_STRIKES = Fr(1, 100), 3
HOLD_MAX_S = 1800                        # a hold this long - its bids cancelled, none placed - stops it UNRECONCILED
ATTEST_FRESH_S = 7200                    # the attestation's reader's record older than this is not read
PRUNE_LOST_S = 86400                     # a lost order leaves memory this long after its window's end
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


def final_empty(o):
    """Whether an order of ours is final and took nothing: the venue never placed it, or it closed with no fill - no
    later line of the unit's ever changes such an order. Pure but for K2's fx."""
    st = o.get("status")
    return st in NOT_PLACED or (st == "closed" and k2().fx(o.get("fill")) == Fr(0))


def dead(o, now):
    """Whether an order of ours can matter no more: final and empty with its window ended PENDING_MAX_S before now, or
    lost - sent and never found - with its window ended PRUNE_LOST_S before now, when no fill of it can be listed. No
    fill, cancel, key, reserve or reading reads it again. Pure but for K2's fx."""
    w = o.get("wend")
    if not isinstance(w, (int, float)):
        return False
    if final_empty(o):
        return now > w + PENDING_MAX_S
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
        """The cash of subaccount SUB against B0 less OUT plus BACK, within the tolerance. A read apart strikes only
        while both the venue's fills and settlements and the cash stand where they stood at the read before - records
        or cash in motion are Kalshi's lag, which clears itself, as a deposit does not (map section 7 items 226 and
        238 (2)). RECON_STRIKES such reads since the last that reconciled hold the unit - every resting order of
        subaccount SUB cancelled, none placed - until a read reconciles; a hold of HOLD_MAX_S stops it UNRECONCILED
        (TZ-71)."""
        if any(o.get("status") in ("sent", "unknown") for o in self.orders.values()):
            return
        self.balance = self.read_balance()
        if self.balance is not None:             # the cash as Kalshi reports it, for the Boss's messages (TZ-72)
            self.st["cash"], self.st["cash_t"] = str(self.balance), self.clock()
        ok, diff = self.R.recon_reading(self.balance, self.b0(), self.led(), len(self.fills) + len(self.settles))
        counts = (len(self.fills), len(self.settles))
        if ok is False:
            still = counts == self.last_counts and self.balance == self.last_balance
            if still:
                self.strikes["recon"] += 1
            self.j.write("recon", ok=False, diff=str(diff), strikes=self.strikes["recon"], lag=not still)
            if self.strikes["recon"] >= RECON_STRIKES and self.st.get("hold") is None:
                self.hold(diff)
            h = self.st.get("hold")
            if h is not None and self.clock() - h["t"] >= HOLD_MAX_S:
                raise Stop("UNRECONCILED", "the cash %s from the unit's money, held %d s" % (
                    self.R.usd(diff, 4), round(self.clock() - h["t"])))
        elif ok:
            self.strikes["recon"] = 0
            if self.st.get("hold") is not None:
                self.unhold()
        self.last_counts, self.last_balance = counts, self.balance

    def hold(self, diff):
        """The hold: every resting order of subaccount SUB cancelled, the hold recorded in the state, the Boss told -
        no order is placed while it stands; the resting orders' records read as after a pause."""
        r = self.k.call("DELETE", "/portfolio/events/orders", query={"subaccount": SUB})
        self.st["hold"] = {"t": self.clock(), "diff": str(diff), "cancel_all": r.status}
        self.j.write("hold", diff=str(diff), cancel_all=r.status)
        self.save()
        self.report("KM1 · пауза: баланс Kalshi расходится с учётом бота на %s $, и Kalshi три чтения не показывал "
                    "ничего нового. Заявки сняты, новых нет; бот сверяется каждую минуту и продолжит сам, когда "
                    "сойдётся. Не сойдётся за %d минут — остановится." % (self.R.usd_signed(diff, 4), HOLD_MAX_S // 60))

    def unhold(self):
        h = self.st.pop("hold")
        self.j.write("unhold", s=round(self.clock() - h["t"], 1))
        self.save()
        self.report("KM1 · пауза снята: баланс сошёлся через %d с. Бот снова ставит заявки." % round(
            self.clock() - h["t"]))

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
        it counted told. No request."""
        exp, now = self.st.get("attest_exp"), self.clock()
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
        avail = self.R.disk_available()
        if avail < DISK_FLOOR:
            raise Stop("DISK", "%d bytes available on /" % avail)

    def report(self, text, silent=False):
        """One message to the Boss's pinned chat: True where Telegram took it; a refusal journalled, never raised."""
        try:
            self.tg.send(text, silent=silent)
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
        exp, src = self.st.get("attest_exp"), self.st.get("attest_src")
        if not (num(exp) and now < exp - R.ATTEST_MARGIN_S):
            lines.append("Спорт, выборы, развлечения пропускаются: %s" % (
                "подтвердите местоположение в приложении Kalshi" if num(exp) or src == "never attested" else
                "срок подтверждения местоположения не прочитан (%s)" % src))
        return "\n".join(lines)

    def status_text(self):
        """«Статус»: the positions not yet settled by their count and their sum, never their list - the Boss's request
        of 2026-12-07 - and the cash line beside them (TZ-72). No request."""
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
                     "пауза с %s UTC, заявки сняты" % R.utc(self.st["hold"]["t"])[11:16]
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
            self.load_venue()
            self.st["digest_slot"] = slot_of(self.clock())       # no digest of a slot passed while it was down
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


def final_reads(u, rec, reads=READS):
    """After the drill: every order's record final, the fills and settlements ingested, the fills confirmed by the
    orders' records and the positions, and the cash reconciled - at most `reads` reads BALANCE_GAP_S apart."""
    R = u.R
    start, ok_n, diff = u.st["start_ts"], None, None
    for n in range(1, reads + 1):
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
        order_path(u, rec, sleep)
        u.save()
        u.stop("reprove", "the reprove's own stop")
        sr = R.stop_record(paths) or {}
        rec["G-STOP"] = sr.get("reason") == "reprove" and sr.get("cancel_all") == 204 and sr.get(
            "resting_gone") is not None
        rec["G-LEDGER"] = rec["G-STOP"] and final_reads(u, rec, REPROVE_READS)
    except Stop as s_:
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
    keys = collections.Counter(key_state([o for o in orders.values() if o.get("key") == key])[0]
                               for key in {o.get("key") for o in orders.values()})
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
    measured; and GET /api_keys refused or answered as `keys` says - unmeasured, both served."""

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
    # the flows, on a temporary tree and the stand-in, each under its own mode's policy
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
        # cancelled and none placed; the cash put back - the hold lifted, bids placed again; moved again and left -
        # UNRECONCILED once the hold reaches HOLD_MAX_S (TZ-71)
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
        ok(serve(800) == 3 and stop_reason() == "UNRECONCILED", "a hold of HOLD_MAX_S stops it UNRECONCILED")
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
                clk.sleep(3600 + PENDING_MAX_S + 1)
                u4.prune()
        finally:
            HOOK_PATHS[0] = paths
        ok(n_kept == 2 and set(u4.orders) == {"km1-filled"} and u4.pruned == 30002 and
           "D|2026-12-09" not in u4.idx, "prune: the order whose window ended left memory, the filled one kept")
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

## Appendix B — `research/tz72-km1-v3.py`, the instrument

```python file=research/tz72-km1-v3.py
#!/usr/bin/env python3
"""TZ-72 - KM1's third version on the Kalshi host: the capture host's instrument of this run, and G-STUDIO on the
Kalshi host. KM1's own code does the run's work there; this file reads the capture host, the repository and the
studio's install.

On the capture host, from /root/tz72-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-72, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees

On the Kalshi host, from /root/tz72-work, under its own /usr/bin/python3 -I:
    studio            G-STUDIO: map section 7 item 233's conditions read wherever the studio is installed and
                      reported, each condition judged; exit 0 where all hold, 4 where any fails - a report, not a
                      gate of the run (map section 7 item 233, revised); a fact the host does not yield is named
                      unreadable and its condition fails, and the read never ends on it; (1)'s limits judged at or
                      under item 233's, as TZ-71a's audit accepted them (map section 7 item 242)

No mode opens a socket in its own process, reads a private key, or places, amends or cancels an order; studio runs
systemctl and docker, which read.

Written for CryptoTZ/TZ-71-km1-v2.md, from TZ-64's instrument; for CryptoTZ/TZ-71a-km1-v2.md, TZ-71's with gzip
imported - TZ-71 BLOCKED on its NameError - studio's facts read under a root and through a runner so that its
self-test reads a host of its own, each fact guarded, and studio a report; for CryptoTZ/TZ-72-km1-v3.md, TZ-71a's under
TZ-72's names, (1)'s limits judged at or under item 233's. The TZ is the specification.
"""

import datetime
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

if not __debug__:
    sys.stderr.write("tz72: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz72-km1-v3.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-07-d"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 89, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-72-"
OWN_TZ = "CryptoTZ/TZ-72-km1-v3.md"
BRANCH = "tz-72-km1-v3"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz72-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-71a's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot", "/var/lib/k2-bot",
             "/root/k2-bot-svc", "/etc/kalshi-bot", "/var/lib/km1-bot", "/root/km1-bot-svc", "/var/lib/kalshi-attest",
             "/root/kalshi-attest-svc")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
STREAM_FLOOR = 7300000000                  # research/tz33-reward-book-capture.py line 190
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the Kalshi host's mode: the studio's conditions (map section 7 item 233), TZ-64's judge but (1)'s limits
K2_VAR = "/var/lib/k2-bot"
K2_ETC = "/etc/kalshi-bot"
STUDIO_SLICE = "studio-app.slice"
STUDIO_LIMITS = (("MemoryHigh", "576716800"), ("MemoryMax", "629145600"), ("MemorySwapMax", "1610612736"),
                 ("CPUWeight", "20"), ("IOWeight", "20"))     # 550M, 600M and 1.5G in systemd's units of 1,024 bytes:
                                                               # each a ceiling, the studio held at or under it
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

# ---- the audit hook: TZ-72 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim")
KALSHI_MODES = ("studio",)
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "selftest": (),
         "studio": ("systemctl", "docker")}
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
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; studio, nothing.
    Pure."""
    if mode == "selftest":
        return _under(p, WORK) or "/tz72-selftest-" in p
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    return False


def policy(mode, event, args):
    """None where TZ-72 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event in ("socket.__new__", "socket.getaddrinfo", "socket.connect"):
        return "%s in mode %s: no mode of this file reaches the network itself" % (event, mode)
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
            if p is not None and not _write_ok(mode, p, event in ("os.mkdir", "os.chmod")):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if any(_under(p, r) for r in PROTECTED):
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
    create and its SHA-256 checked; an earlier session's directory checked reclaimable and not live."""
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
        skip = (wt, tmp)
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


def apt_dated(text, since=APT_SINCE):
    """apt_lines' commands with their Start-Date's day: [(day, command)], since on or after `since`. Pure."""
    found, day = [], ""
    for line in text.splitlines():
        if line.startswith("Start-Date: "):
            day = line[12:22]
        elif line.startswith("Commandline: ") and day >= since:
            found.append((day, line[13:].strip()))
    return found


UPGRADE_RE = re.compile(r"(?:^|/)apt(?:-get)?\s(?:.*\s)?(?:upgrade|full-upgrade|dist-upgrade)(?:\s|$)")
REBOOT_RE = re.compile(r'^\s*Unattended-Upgrade::Automatic-Reboot\s+"(?:true|1|yes)"', re.I | re.M)


ROW_FACTS = (("slice",), ("slices",), ("docker_root", "devs", "dev_root"), ("root_free",), ("groups",),
             ("docker", "sock"), ("containers", "docker_root"), ("containers",), ("listen",),
             ("users", "groups", "sudoers"), ("apt",), ("pyuser",), ("ours",), ("swap", "swappiness"),
             ("ntp", "autoreboot"))    # each of studio_judge's 15 rows, in its order: the facts it rests on


def nnp(opts):
    """Whether a container's SecurityOpt holds no-new-privileges, set true. Pure."""
    return any(re.fullmatch(r"no-new-privileges(?:[:=]true)?", o or "") for o in opts or [])


def limits_hold(sl):
    """(1)'s five limits of studio-app.slice as TZ-71a's audit accepted them: each a number at or under item 233's -
    the studio held to less than agreed is the safer side for our units (map section 7 item 242). Pure."""
    return all(re.fullmatch(r"[0-9]+", str(sl.get(k) or "")) is not None and int(sl.get(k)) <= int(v)
               for k, v in STUDIO_LIMITS)


def studio_judge(f):
    """Each of map section 7 item 233's conditions the host's state can show, judged: [(name, holds, detail)]; none
    where the studio is not installed. Pure."""
    if not f.get("installed"):
        return []
    rows = []
    sl = f.get("slice") or {}
    rows.append(("(1) studio-app.slice's limits, each at or under item 233's", limits_hold(sl),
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
    dated = [list(x) for x in f.get("apt_dated") or [] if UPGRADE_RE.search(x[1])]
    rows.append(("(6) no apt upgrade since " + APT_SINCE, not ups,
                 "%d commands, upgrades %s" % (len(f.get("apt") or []), dated or ups)))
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
    gone = f.get("unreadable") or {}
    for i, facts in enumerate(ROW_FACTS):
        lost = [x for x in facts if x in gone]
        if lost:
            rows[i] = (rows[i][0], False, "unreadable: " + "; ".join("%s %s" % (x, gone[x]) for x in lost))
    return rows


def studio_facts(root="/", runner=None):
    """The host as map section 7 item 233's conditions read it: plain values alone. Reads files and /proc under root;
    runs systemctl and docker through runner, which read. A fact the host does not yield is named in
    f["unreadable"] with its error and takes its default; the read goes on and never ends on it (TZ-71a section 1.9)."""
    rn = runner or run
    f = {"unreadable": {}}

    def P(p):
        return os.path.join(root, p.lstrip("/"))

    def grab(name, fn, default):
        try:
            return fn()
        except Exception as exc:          # a fact unread is named, and its condition fails; never the read's end
            f["unreadable"][name] = "%s: %s" % (type(exc).__name__, str(exc)[:160])
            return default

    def sshow(unit, props):
        rc, so, _se = rn(["systemctl", "show", unit] + [x for p_ in props for x in ("-p", p_)])
        return dict(line.split("=", 1) for line in so.splitlines() if "=" in line) if rc == 0 else {}

    pw = grab("users", lambda: [x.split(":") for x in (read_text(P("/etc/passwd"), "") or "").splitlines()
                                if x.count(":") >= 6], [])
    f["users"] = grab("users", lambda: [{"name": x[0], "uid": int(x[2]), "shell": x[6],
                                         "keys": os.path.exists(os.path.join(P(x[5]), ".ssh", "authorized_keys"))}
                                        for x in pw if x[0].startswith("studio-")], [])
    gr = grab("groups", lambda: [x.split(":") for x in (read_text(P("/etc/group"), "") or "").splitlines()
                                 if x.count(":") >= 3], [])
    f["groups"] = grab("groups", lambda: {x[0]: [m for m in x[3].split(",") if m] for x in gr
                                          if x[0] in ("docker", "sudo", "admin", "wheel")}, {})

    def sudoers():
        sud = [P("/etc/sudoers")] + (sorted(os.path.join(P("/etc/sudoers.d"), n) for n in
                                            os.listdir(P("/etc/sudoers.d"))) if os.path.isdir(P("/etc/sudoers.d"))
                                     else [])
        return ["/" + os.path.relpath(q, root) for q in sud if "studio" in (read_text(q, "") or "")]
    f["sudoers"] = grab("sudoers", sudoers, [])
    f["units"] = grab("units", lambda: sorted(n for n in os.listdir(P("/etc/systemd/system"))
                                              if n.startswith("studio-")), [])
    f["roots"] = grab("roots", lambda: [r for r in STUDIO_ROOTS if os.path.exists(P(r))], [])
    f["docker"] = grab("docker", lambda: os.path.exists(P("/usr/bin/docker")) or os.path.exists(P("/usr/bin/dockerd")),
                       False)
    f["installed"] = bool(f["users"] or f["units"] or f["roots"] or f["docker"]) or bool(
        set(f["unreadable"]) & {"users", "units", "roots", "docker"})
    if not f["installed"]:
        return f
    f["slice"] = grab("slice", lambda: sshow(STUDIO_SLICE, [k for k, _v in STUDIO_LIMITS] + ["LoadState"]), {})
    f["slices"] = grab("slices", lambda: {u: sshow(u, ["Slice"]).get("Slice")
                                          for u in ("docker.service", "containerd.service")}, {})
    f["dev_root"] = grab("dev_root", lambda: os.stat(P("/")).st_dev, None)

    def docker_root():
        rc, so, _se = rn(["docker", "info", "--format", "{{.DockerRootDir}}"]) if f["docker"] else (1, "", "")
        return so.strip() if rc == 0 and so.strip() else None
    f["docker_root"] = grab("docker_root", docker_root, None)
    f["devs"] = grab("devs", lambda: {p: os.stat(P(p)).st_dev for p in
                                      ((f["docker_root"],) if f["docker_root"] else ()) + STUDIO_DATA
                                      if os.path.exists(P(p))}, {})
    f["root_free"] = grab("root_free", lambda: fs_bytes(P("/"))[1], 0)

    def sock():
        names = {int(g[2]): g[0] for g in gr if len(g) > 2 and g[2].isdigit()}
        for q in ("/run/docker.sock", "/var/run/docker.sock"):
            if os.path.exists(P(q)):
                x = os.stat(P(q))
                return [x.st_mode & 0o7777, x.st_uid, names.get(x.st_gid, str(x.st_gid))]
        return None
    f["sock"] = grab("sock", sock, None)

    def containers():
        found = []
        rc, so, _se = rn(["docker", "ps", "-aq", "--no-trunc"]) if f["docker"] else (1, "", "")
        assert rc == 0 or not f["docker"], "docker ps exit %s" % rc
        ids = so.split() if rc == 0 else []
        if ids:
            rc, so, _se = rn(["docker", "inspect"] + ids, timeout=60)
            assert rc == 0, "docker inspect exit %s" % rc
            for c in json.loads(so):
                hc = c.get("HostConfig") or {}
                found.append({"name": (c.get("Name") or "?").lstrip("/"), "privileged": bool(hc.get("Privileged")),
                              "secopt": hc.get("SecurityOpt") or [], "net": hc.get("NetworkMode"),
                              "pid": hc.get("PidMode"),
                              "mounts": [[m.get("Type"), m.get("Source") or ""] for m in c.get("Mounts") or []],
                              "ports": hc.get("PortBindings") or {}})
        return found
    f["containers"] = grab("containers", containers, [])
    f["listen"] = grab("listen", lambda: listeners(read_text(P("/proc/net/tcp"), "") or "") + listeners(
        read_text(P("/proc/net/tcp6"), "") or "", True), [])

    def apt():
        hist = []
        d = P("/var/log/apt")
        for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            q = os.path.join(d, n)
            if n == "history.log":
                hist.append(read_text(q, "") or "")
            elif re.fullmatch(r"history\.log\.[0-9]+\.gz", n):
                with gzip.open(q, "rt", encoding="utf-8", errors="replace") as fh:
                    hist.append(fh.read())
        return [c for t in hist for c in apt_lines(t)], [x for t in hist for x in apt_dated(t)]
    f["apt"], f["apt_dated"] = grab("apt", apt, ([], []))

    def pyuser():
        py = []
        base = P("/usr/local/lib")
        for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for sub in ("dist-packages", "site-packages"):
                q = os.path.join(base, d, sub)
                if d.startswith("python3") and os.path.isdir(q):
                    py += ["/" + os.path.relpath(os.path.join(q, e), root) for e in sorted(os.listdir(q))]
        return py
    f["pyuser"] = grab("pyuser", pyuser, [])
    f["ours"] = grab("ours", lambda: {p: (sha256_file(P(p))[0] if os.path.isfile(P(p)) else None) for p, _h in OURS},
                     {})

    def swap():
        swaps = [x.split()[0] for x in (read_text(P("/proc/swaps"), "") or "").splitlines()[1:] if x.split()]
        return [SWAP_FILE, os.stat(P(SWAP_FILE)).st_size if os.path.exists(P(SWAP_FILE)) else None, SWAP_FILE in swaps]
    f["swap"] = grab("swap", swap, [SWAP_FILE, None, False])
    f["swappiness"] = grab("swappiness", lambda: (read_text(P("/proc/sys/vm/swappiness"), "") or "").strip(), "")
    f["ntp"] = grab("ntp", lambda: os.path.exists(P("/run/systemd/timesync/synchronized")), False)

    def autoreboot():
        conf = [P("/etc/apt/apt.conf")] + (sorted(os.path.join(P("/etc/apt/apt.conf.d"), n) for n in
                                                  os.listdir(P("/etc/apt/apt.conf.d")))
                                           if os.path.isdir(P("/etc/apt/apt.conf.d")) else [])
        return ["/" + os.path.relpath(q, root) for q in conf if REBOOT_RE.search(read_text(q, "") or "")]
    f["autoreboot"] = grab("autoreboot", autoreboot, [])

    def boot():
        btime = [x for x in (read_text(P("/proc/stat"), "") or "").splitlines() if x.startswith("btime ")]
        return utc(int(btime[0].split()[1])) if btime else None
    f["boot"] = grab("boot", boot, None)
    lib = P("/usr/local/libexec/studio")
    f["uninstall"] = grab("uninstall", lambda: sorted(n for n in os.listdir(lib) if "uninstall" in n)
                          if os.path.isdir(lib) else [], [])
    return f


def studio_report(f):
    """G-STUDIO's lines and its exit from the host's facts: 0 where the studio is not installed or every condition
    holds, 4 where any fails - a report, which the run goes on past (map section 7 item 233, revised). Pure."""
    lines = ["STUDIO installed %s: studio-* users %d; units %s; trees %s; Docker %s" % (
        f["installed"], len(f.get("users") or []), f.get("units"), f.get("roots"), f.get("docker"))]
    if f.get("unreadable"):
        lines.append("STUDIO unreadable: %s" % "; ".join("%s %s" % kv for kv in sorted(f["unreadable"].items())))
    if not f["installed"]:
        lines.append("G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker")
        return lines, 0
    rows = studio_judge(f)
    for name, good, detail in rows:
        lines.append("STUDIO %s %s: %s" % ("PASS" if good else "FAIL", name, detail))
    lines.append("STUDIO read, not judged: boot %s; uninstall %s; the studio's units %s" % (
        f.get("boot"), f.get("uninstall"), f.get("units")))
    bad = [r for r in rows if not r[1]]
    lines.append("G-STUDIO PASS: %d of %d conditions hold" % (len(rows), len(rows)) if not bad else
                 "G-STUDIO FAIL: %d of %d conditions hold - reported to the Boss, not a gate of this run (TZ-72 "
                 "section 0.6)" % (len(rows) - len(bad), len(rows)))
    return lines, (0 if not bad else 4)


def mode_studio():
    """G-STUDIO: map section 7 item 233's conditions read on the Kalshi host wherever the studio is installed, before
    anything of KM1's is replaced, and reported; exit 4 where any fails - a report the run goes on past (TZ-72
    section 0.6)."""
    assert not is_capture_host() and os.path.isdir(K2_ETC), "BLOCKED: studio runs on the Kalshi host"
    lines, rc = studio_report(studio_facts())
    for ln in lines:
        out(ln)
    return rc

def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-63a's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-71a-km1-v2.md", "CryptoReports/TZ-71a-km1-v2-report.md",
                       "CryptoTZ/TZ-71-km1-v2.md", "CryptoReports/TZ-71-km1-v2-report.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-72-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-72-km1-v3-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-71a-km1-v2.md"], OWN_TZ)[0],
       "NUMBER: TZ-71's and TZ-71a's files and reports are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-72-km1-v3\nd\trefs/pull/67/head\n"
                             "e\trefs/tags/rewardbook-streams-1796531420\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-71a-km1-v2\nd\trefs/heads/tz-72a-km1-v3\n")[1],
       "refs: TZ-71a's branch and a TZ-72a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(RECLAIM_FLOOR == 7400000000, "the store's floor")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz71a-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1795996800) == "2026-11-30T00:00:00Z", "a masked UUID, the instant")
    # the hook
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("refs", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/k2-bot/x", "r", None)), "K2's own tree"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/root/km1-bot-svc/km1-bot.py", "r", None)), "KM1's code tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("number", "open", ("/etc/kalshi-bot/x", "w", None)), "a write outside the work tree"),
                   (policy("selftest", "open", ("/var/lib/kalshi-attest/attest.json", "r", None)), "the reader's tree"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("refs", "subprocess.Popen", ("ssh", ["ssh"])) is not None and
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
    ok(limits_hold(dict(STUDIO_LIMITS, MemoryHigh="419430400", MemoryMax="471859200")) and
       not limits_hold(dict(STUDIO_LIMITS, MemoryMax="629145601")) and
       not limits_hold(dict(STUDIO_LIMITS, MemorySwapMax="infinity")) and not limits_hold(dict(STUDIO_LIMITS, CPUWeight=""))
       and breach(0, lambda f: f["slice"].update(MemoryHigh="576716801")) and
       not breach(0, lambda f: f["slice"].update(MemoryHigh="419430400", MemoryMax="471859200")),
       "(1) as TZ-71a's audit accepted it: the slice at 400M and 450M holds; above 550M or 600M, infinity or unread "
       "fails")
    # G-STUDIO's facts, read from hosts of the self-test's own under TMP through a runner of its own (TZ-71a): the
    # rotated apt history TZ-71 ended on, an unreadable one, and a host without the studio
    host = TMP + "/host"
    files = {"etc/passwd": "root:x:0:0:root:/root:/bin/bash\nstudio-app:x:998:998::/srv/studio:/usr/sbin/nologin\n",
             "etc/group": "sudo:x:27:ubuntu\ndocker:x:999:\nstudio-app:x:998:\n",
             "etc/sudoers": "root ALL=(ALL:ALL) ALL\n", "etc/sudoers.d/README": "#\n",
             "etc/systemd/system/studio-deploy.timer": "[Timer]\n", "srv/studio/.keep": "", "usr/bin/docker": "",
             "var/lib/studio/.keep": "", "usr/local/libexec/studio/uninstall": "#!/bin/sh\n",
             "proc/net/tcp": tcp.replace(":0035", ":0050").replace("3500007F", "00000000"),
             "proc/net/tcp6": tcp6.replace(":1F90", ":1538"),
             "var/log/apt/history.log": "Start-Date: 2026-12-06  12:03:59\nCommandline: apt-get install -y "
                                        "docker-ce containerd.io\nEnd-Date: 2026-12-06  12:04:13\n",
             "proc/swaps": "Filename Type Size Used Priority\n/swapfile file 2457596 0 -2\n",
             "proc/sys/vm/swappiness": "10\n", "run/systemd/timesync/synchronized": "",
             "etc/apt/apt.conf.d/50unattended-upgrades": '//Unattended-Upgrade::Automatic-Reboot "false";\n',
             "proc/stat": "cpu 1 2 3\nbtime 1796000000\n"}
    for rel, data in files.items():
        os.makedirs(os.path.dirname(os.path.join(host, rel)), exist_ok=True)
        with open(os.path.join(host, rel), "x", encoding="utf-8") as fh:
            fh.write(data)
    os.makedirs(host + "/usr/local/lib/python3.12/dist-packages")
    with open(host + "/swapfile", "xb") as fh:
        fh.write(b"\0" * 4096)               # its size read, not the host's: a 4,096-byte file, never a sparse one
    with gzip.open(host + "/var/log/apt/history.log.1.gz", "wt", encoding="utf-8") as fh:
        fh.write("Start-Date: 2026-11-20  10:00:00\nCommandline: apt-get -y upgrade\n\n"
                 "Start-Date: 2026-11-30  06:02:58\nCommandline: /usr/bin/unattended-upgrade\n")
    docs = [{"Name": "/caddy", "HostConfig": {"Privileged": False, "SecurityOpt": ["no-new-privileges:true"],
                                              "NetworkMode": "studio", "PidMode": "",
                                              "PortBindings": {"80/tcp": [{"HostIp": "", "HostPort": "80"}],
                                                               "443/tcp": [{"HostIp": "", "HostPort": "443"}]}},
             "Mounts": [{"Type": "bind", "Source": "/etc/studio/Caddyfile"}]},
            {"Name": "/db", "HostConfig": {"Privileged": False, "SecurityOpt": ["no-new-privileges"],
                                           "NetworkMode": "studio", "PidMode": "",
                                           "PortBindings": {"5432/tcp": [{"HostIp": "127.0.0.1", "HostPort": "5432"}]}},
             "Mounts": [{"Type": "volume", "Source": "/srv/studio-data/docker/volumes/db"}]}]
    calls = []

    def runner(argv, timeout=20):
        calls.append(" ".join(argv[:3]))
        if argv[:3] == ["systemctl", "show", STUDIO_SLICE]:
            return 0, "".join("%s=%s\n" % kv for kv in STUDIO_LIMITS) + "LoadState=loaded\n", ""
        if argv[:2] == ["systemctl", "show"]:
            return 0, "Slice=%s\n" % STUDIO_SLICE, ""
        if argv[:2] == ["docker", "info"]:
            return 0, "/srv/studio-data/docker\n", ""
        if argv[:2] == ["docker", "ps"]:
            return 0, "c1\nc2\n", ""
        if argv[:2] == ["docker", "inspect"]:
            return 0, json.dumps(docs), ""
        return 1, "", "unexpected"

    fa = studio_facts(host, runner)
    rows = studio_judge(fa)
    held = {r[0][:24]: r[1] for r in rows}
    ok(fa["installed"] and not fa["unreadable"] and len(fa["users"]) == 1 and fa["units"] == ["studio-deploy.timer"]
       and fa["roots"] == ["/srv/studio", "/var/lib/studio", "/usr/local/libexec/studio"] and fa["docker"] and
       len(calls) == 6, "G-STUDIO's facts read from the host of the test, through its runner, nothing unreadable")
    ok(sorted(fa["apt"]) == ["/usr/bin/unattended-upgrade", "apt-get install -y docker-ce containerd.io"] and
       sorted(fa["apt_dated"]) == [("2026-11-30", "/usr/bin/unattended-upgrade"),
                                   ("2026-12-06", "apt-get install -y docker-ce containerd.io")],
       "apt's history read from history.log and from its rotated history.log.1.gz, since " + APT_SINCE)
    room = fs_bytes(host)[1] >= ROOT_FREE_MIN       # / of the test tree is this host's own: as it stands
    want = [True, True, False, room, True, False, True, True, True, True, True, True, False, False, True]
    ok(len(rows) == 15 and [r[1] for r in rows] == want and
       fa["listen"] == [(22, False), (80, False), (443, False), (5432, True)] and fa["pyuser"] == [] and
       fa["swap"] == [SWAP_FILE, 4096, True] and fa["boot"] == utc(1796000000) and
       fa["uninstall"] == ["uninstall"],
       "G-STUDIO's 15 conditions judged on the host of the test: Docker's root absent from it, no socket, our "
       "files absent and its 4,096-byte swap fail; the rest hold, / as this host's own")
    lines, rc = studio_report(fa)
    ok(rc == 4 and lines[-1].startswith("G-STUDIO FAIL: %d of 15 conditions hold - reported to the Boss, not a "
                                        "gate" % sum(want)) and held,
       "G-STUDIO's report: its exit 4 where a condition fails, a report the run goes on past")
    with open(host + "/var/log/apt/history.log.2.gz", "xb") as fh:
        fh.write(b"not gzip")
    fb = studio_facts(host, runner)
    rb = studio_judge(fb)
    lines, rc = studio_report(fb)
    ok(list(fb["unreadable"]) == ["apt"] and not rb[10][1] and rb[10][2].startswith("unreadable: apt ") and
       rc == 4 and any(x.startswith("STUDIO unreadable: apt ") for x in lines),
       "an unreadable rotated history: apt named unreadable, its condition failed, the read not ended")
    bare = TMP + "/bare"
    os.makedirs(bare + "/etc/systemd/system")
    with open(bare + "/etc/passwd", "x", encoding="utf-8") as fh:
        fh.write("root:x:0:0:root:/root:/bin/bash\n")
    fc = studio_facts(bare, runner)
    lines, rc = studio_report(fc)
    ok(not fc["installed"] and rc == 0 and lines[-1].startswith("G-STUDIO PASS: the studio is not installed"),
       "a host without the studio: not installed, PASS, nothing judged")
    gone = {"installed": True, "unreadable": {"users": "OSError: x"}, "users": [], "units": [], "roots": [],
            "docker": False}
    ok(studio_facts.__defaults__ == ("/", None) and studio_report(gone)[1] == 4,
       "studio reads / through run on the host; facts it could not read never pass")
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
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "selftest": (0, mode_selftest),
         "studio": (0, mode_studio)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-72 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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

## Appendix C — `b-deploy.sh`, B-DEPLOY, on the stage alone

```bash file=b-deploy.sh
#!/bin/bash
# TZ-72 B-DEPLOY - KM1's third version on the Kalshi host, its messages alone, one sequence, each step gated on the one
# before it: KH; G-STUDIO, map section 7 item 233's conditions where the studio is installed, reported; G-K2, K2's code,
# unit and stop read and never touched; KM1 before - its unit running its second version with no stop record, its code
# and its state as they stand, a hold of its own waited out; the attestation's reader read and never touched; KM1
# stopped by systemctl, its resting bids cancelled by its own shutdown - G-STOP1; its code replaced byte for byte, its
# frozen files and its unit file unchanged; G-REPROVE, by its own code over its own state; its reprove's stop cleared;
# KM1 started - G-UNIT, its digest's slot and mark in its state; and 15 minutes after its start, G-LIVE with its memory
# beside the studio's, and G-K2 again. Started by the Executor or by the Boss with the same line, under systemd-run, so
# that no dropped connection ends it (TZ-72 section 3.4). Its log is /root/tz72-work/logs/60-deploy.log. A FAIL after
# KM1 was stopped puts KM1's second version back - G-RESTORE - started again; nothing of K2's or the reader's is touched.
exec >>/root/tz72-work/logs/60-deploy.log 2>&1
export LC_ALL=C.UTF-8 TZ=UTC PYTHONIOENCODING=utf-8
set -u
W=/root/tz72-work
SVC=/root/km1-bot-svc
VAR=/var/lib/km1-bot
AVAR=/var/lib/kalshi-attest
PY=/usr/bin/python3
UNIT=km1-bot.service
AUNIT=kalshi-attest.service
ATIMER=kalshi-attest.timer
K2UNIT=k2-bot.service
K2SUM="bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/k2-bot-svc/k2-bot.py"
V2SUM="361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24  km1-bot.py"
V3SUMS="83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  km1-bot.service"
ASUMS="2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1  /root/kalshi-attest-svc/kalshi-attest.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  /root/kalshi-attest-svc/tz58-kalshi-host.py
068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642  /etc/systemd/system/kalshi-attest.service
64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367  /etc/systemd/system/kalshi-attest.timer"
STOPPED=0
REPLACED=0
STARTED=0

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState | tr '\n' ' '; echo; }
aprops() { systemctl show "$1" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts \
           -p UnitFileState | tr '\n' ' '; echo; }
k2prop() { systemctl show "$K2UNIT" -p "$1" --value; }
k2stop() { if [ -e /var/lib/k2-bot/stop.json ]; then "$PY" -I -B -c 'import json, sys
print(json.load(open(sys.argv[1])).get("reason"))' /var/lib/k2-bot/stop.json; else echo none; fi; }
mem() { cat "/sys/fs/cgroup/$1" 2>/dev/null || echo none; }
km1stop() { "$PY" -I -B -c 'import json, re, sys, time
r = json.load(open(sys.argv[1]))
u = re.compile("[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
print(u.sub(lambda m: m.group(0)[:8] + "...", "%s at %s: %s; cancel_all %s, resting_gone %s" % (r.get("reason"),
      time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(r.get("t") or 0)), r.get("detail"), r.get("cancel_all"),
      r.get("resting_gone"))))' "$VAR/stop.json"; }
scans() { "$PY" -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get("scans") or 0)' "$VAR/state.json"; }
hold() { "$PY" -I -B -c 'import json, sys, time
h = json.load(open(sys.argv[1])).get("hold")
print("none" if h is None else time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(h.get("t") or 0)))' "$VAR/state.json"; }
digest() { "$PY" -I -B -c 'import json, sys, time
s = json.load(open(sys.argv[1]))
t, m = s.get("digest_slot"), s.get("digest_mark")
ok = isinstance(t, (int, float)) and not isinstance(t, bool) and isinstance(m, dict)
print("its digest: slot %s, mark %s" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t)) if ok else t,
      {k: m.get(k) for k in ("n", "won", "result")} if isinstance(m, dict) else m))
sys.exit(0 if ok else 1)' "$VAR/state.json"; }
tgerr() { "$PY" -I -B -c 'import glob, json, sys
n = 0
for f in glob.glob(sys.argv[1] + "/journal/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        if "\"k\":\"tg\"" in ln and json.loads(ln).get("t", 0) >= float(sys.argv[2]):
            n += 1
print(n)' "$VAR" "$1"; }
eng() { (cd "$SVC" && "$PY" -B "$SVC/km1-bot.py" "$@"); }
stage() { (cd "$W/engine" && "$PY" -B "$W/engine/km1-bot.py" "$@"); }
lastterm() { grep -h '"k":"term"' "$VAR"/journal/*.jsonl 2>/dev/null | tail -n 1; }
fail() {
    say "FAIL at $1"
    if [ "$STOPPED" = 1 ]; then
        if [ "$STARTED" = 1 ]; then
            systemctl stop "$UNIT"
            say "KM1's third version stopped, exit=$?: $(props)last term: $(lastterm)"
        fi
        if [ "$REPLACED" = 1 ]; then
            install -m 0600 -o root -g root "$W/v2/km1-bot.py" "$SVC/km1-bot.py"
            (cd "$SVC" && printf '%s\n' "$V2SUM" | sha256sum -c -) || { say "G-RESTORE FAIL: KM1's second version"; say "END exit=1"; exit 1; }
        fi
        if [ -e "$VAR/stop.json" ]; then
            say "a stop record stands: $(km1stop)"
            eng clear-stop
        fi
        systemctl reset-failed "$UNIT"
        systemctl start "$UNIT"
        say "KM1's second version started again, exit=$?; read in 60 s"
        sleep 60
        say "G-RESTORE read: $(props)"
        eng unit restore
        tail -n 20 "$VAR/service.log" | grep -q 'SERVE start: ' && [ "$(prop ActiveState)" = active ] &&
            say "G-RESTORE PASS: KM1's second version runs" || say "G-RESTORE FAIL"
    fi
    say "END exit=1"
    exit 1
}

say "BEGIN pid $$"
stage host || fail "KH: not the Kalshi host"

# -- 0. G-STUDIO again, at the install's own instant: map section 7 item 233's conditions where the studio is installed,
# reported - its exit 4 a report the run goes on past, any other end a FAIL before anything is touched (TZ-72 section 0.6)
(cd "$W" && "$PY" -I -B "$W/research/tz72-km1-v3.py" studio)
RC=$?
case "$RC" in
    0) say "G-STUDIO read: every condition holds, or the studio is not installed" ;;
    4) say "G-STUDIO read: a condition fails - reported, not a gate of this run" ;;
    *) fail "G-STUDIO: the read ended $RC" ;;
esac

# -- 1. G-K2: K2 read, never touched -------------------------------------------------------------------------------
printf '%s\n' "$K2SUM" | sha256sum -c - || fail "G-K2: K2's installed code is not the bytes KM1 loads its rules from"
K2ACT=$(k2prop ActiveState)
K2WHY=$(k2stop)
say "G-K2 before: $K2ACT, MainPID $(k2prop MainPID), its stop record: $K2WHY"
[ "$K2ACT" != active ] && [ "$K2WHY" != none ] || fail "G-K2: K2 retired with its stop record standing (map section 7 item 238)"

# -- 2. KM1 before: its second version running with no stop record; a hold of its own waited out ------------------------
say "KM1 before: $(props)"
eng status
[ ! -e "$VAR/stop.json" ] || fail "KM1 before: its stop record stands - $(km1stop)"
[ "$(prop ActiveState)" = active ] || fail "KM1 before: not running and no stop record"
(cd "$SVC" && printf '%s\n' "$V2SUM" | sha256sum -c -) || fail "KM1 before: its installed code is not its second version"
(cd "$W/engine" && printf '%s\n' "$V3SUMS" | sha256sum -c -) || fail "the staged bytes of KM1's third version"
(cd "$W/v2" && printf '%s\n' "$V2SUM" | sha256sum -c -) || fail "the staged bytes of KM1's second version"
cmp "$SVC/km1-bot.service" "$W/engine/km1-bot.service" && cmp "/etc/systemd/system/$UNIT" "$W/engine/km1-bot.service" ||
    fail "KM1's unit file is not the one this run keeps"
for _ in $(seq 1 31); do
    H=$(hold)
    [ "$H" = none ] && break
    say "KM1 before: its hold stands since $H - no bid of its rests, and a reprove in it places none; read again in 60 s"
    sleep 60
    [ ! -e "$VAR/stop.json" ] || fail "KM1 before: it stopped itself in its hold - $(km1stop)"
done
[ "$(hold)" = none ] || fail "KM1 before: its hold stands after 31 reads"
say "KM1 before: running, no hold"

# -- 3. The attestation's reader, read and never touched: its bytes, its timer and its record ---------------------------
printf '%s\n' "$ASUMS" | sha256sum -c - && say "the reader: its four files as TZ-71a installed them" ||
    say "the reader: its files differ from TZ-71a's - reported, not a gate of this run"
say "the reader: its timer $(aprops "$ATIMER")its service $(aprops "$AUNIT")"
AREC=$("$PY" -I -B -c 'import json, sys, time
r = json.load(open(sys.argv[1]))
e = r.get("exp")
print("http %s, keys %s, the attestation %s, written %s" % (r.get("http"), r.get("keys"), "absent" if e is None else
      time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(e)) + (" (past)" if e < time.time() else ""),
      time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(r.get("t") or 0))))' "$AVAR/attest.json" 2>&1)
say "the reader's record: $AREC"

# -- 4. KM1 stopped by systemctl: its own shutdown cancels its resting bids - G-STOP1 -----------------------------------
SCANS0=$(scans)
STOPPED=1
systemctl stop "$UNIT"
say "KM1 stopped, exit=$?: $(props)"
T=$(lastterm)
say "G-STOP1 its last term event: $T"
[ "$(prop ActiveState)" = inactive ] && printf '%s' "$T" | grep -q '"cancel_all":204' &&
    ! printf '%s' "$T" | grep -q '"resting_gone":null' || fail "G-STOP1"
say "G-STOP1 PASS: its bids cancelled and read gone by its own shutdown; its passes of the scan $SCANS0"

# -- 5. Its code replaced byte for byte; its frozen files and its unit file unchanged ---------------------------------
REPLACED=1
install -m 0600 -o root -g root "$W/engine/km1-bot.py" "$SVC/km1-bot.py" || fail "replace: km1-bot.py"
(cd "$SVC" && printf '%s\n' "$V3SUMS" | sha256sum -c -) || fail "replace: the installed bytes"
ls -la "$SVC"

# -- 6. G-REPROVE, once for this code, over KM1's own state --------------------------------------------------------
say "G-REPROVE: the order path by KM1's own code - at most three bids placed and read resting, a cross refused, one cancelled - its own stop, its ledger"
eng reprove || fail "G-REPROVE"
[ -f "$VAR/stop.json" ] && "$PY" -I -B -c 'import json, sys
sys.exit(0 if json.load(open(sys.argv[1])).get("reason") == "reprove" else 1)' "$VAR/stop.json" ||
    fail "G-REPROVE: no reprove's stop record"
eng clear-stop || fail "the reprove's stop cleared"
[ ! -e "$VAR/stop.json" ] || fail "a stop record stands"

# -- 7. G-UNIT: started, its start line, its memory.low, its digest's slot and mark in its state within 180 s ---------
SCANS1=$(scans)
STARTED=1
systemctl reset-failed "$UNIT"
systemctl start "$UNIT" || fail "G-UNIT: start"
say "started; read in 60 s"
sleep 60
NR=$(prop NRestarts)
T0=$(date -d "$(prop ActiveEnterTimestamp)" +%s)
say "G-UNIT read: $(props)"
eng unit start
eng status
tail -n 20 "$VAR/service.log" | grep -q 'SERVE start: ' || fail "G-UNIT: the unit's start line"
[ "$(mem system.slice/km1-bot.service/memory.low)" = 104857600 ] || fail "G-UNIT: KM1's memory.low"
[ "$(prop ActiveState)" = active ] && [ "$(prop UnitFileState)" = enabled ] || fail "G-UNIT"
for _ in 1 2 3 4; do
    DG=$(digest) && break
    say "G-UNIT its digest's slot and mark not yet in its state - $DG; read again in 30 s"
    sleep 30
done
DG=$(digest) || fail "G-UNIT: no digest's slot and mark in its state 180 s after its start - $DG"
say "G-UNIT $DG"
say "G-UNIT PASS"

# -- 8. G-LIVE, 15 minutes after its start: two passes of the scan at least, no stop, no restart; and G-K2 again --------
PID=$(prop MainPID)
WAIT=$(( T0 + 900 - $(date +%s) ))
[ "$WAIT" -gt 0 ] && { say "G-LIVE read in $WAIT s"; sleep "$WAIT"; }
say "G-LIVE read: $(props)"
eng unit live
eng status
SCANS=$(scans)
say "G-LIVE the unit's passes of the scan: $SCANS, $SCANS1 at its start"
say "G-LIVE memory: MemAvailable $(awk '/^MemAvailable:/ {print $2 * 1024}' /proc/meminfo); KM1 $(mem \
system.slice/km1-bot.service/memory.current) now, $(mem system.slice/km1-bot.service/memory.peak) at its peak; its \
anon $(awk '$1 == "anon" {print $2}' /sys/fs/cgroup/system.slice/km1-bot.service/memory.stat 2>/dev/null); \
system.slice $(mem system.slice/memory.current); the studio $(mem studio.slice/studio-app.slice/memory.current)"
say "G-LIVE its Telegram: $(tgerr "$T0") error(s) in its journal since its start - reported, not a gate of this run"
[ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = "$NR" ] && [ "$(prop MainPID)" = "$PID" ] &&
    [ ! -e "$VAR/stop.json" ] && [ "$SCANS" -ge $(( SCANS1 + 2 )) ] || fail "G-LIVE"
say "G-LIVE PASS"
printf '%s\n' "$K2SUM" | sha256sum -c - || fail "G-K2 after: K2's installed code changed"
[ "$(k2prop ActiveState)" != active ] && [ "$(k2stop)" = "$K2WHY" ] || fail "G-K2 after"
say "G-K2 PASS: K2 stopped as before, its stop record $K2WHY"
say "the reader's timer: $(aprops "$ATIMER")"
say "END exit=0"
exit 0
```
