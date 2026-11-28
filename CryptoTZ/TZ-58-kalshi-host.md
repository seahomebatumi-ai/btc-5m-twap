# TZ-58 — K1, the Kalshi host: the Vultr server in Stockholm prepared from the capture host, root by key alone first; Polymarket's and Kalshi's answers read from its address before any key exists; an Ed25519 key born on the host and registered by the Boss in his Kalshi account; Kalshi's authenticated reads; and one order's round trip at no cost, beside a sports market's answer and the stop's own path

**Canonical filename:** `TZ-58-kalshi-host.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** A new host reached over SSH, its SSH configuration changed under a guard, a trading
key born on it, and the first signed requests and orders of a venue.

**Required System Map revision:** `2026-11-28-e`, which ships with this TZ — `SYSTEM-MAP.md` at the root and this file
in `CryptoTZ/`, one upload. Its merge adds one `frozen` row, `research/tz58-kalshi-host.py`, which the revision attached
to its verdict carries; it replaces no row (CANON hard rule 17).

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0, the fingerprint gate and
its table; §1, the repository and its refs; §3, the units, the trees on the host and the session directories; §6, its
rows — each by its name, less the date and source that end some names — host; host identity, for TZ host gates;
language; git remote; egress; venue edge — the `User-Agent`; venue geoblock — measured from the host; live host; live
host identity, for TZ host gates; Kalshi host — Stockholm; disk; disk floors and caps, as each code reads them; headroom — measured on total free space, and
conditional; the consumer; Kalshi's public API; Kalshi's Trade API for keys and orders; process supervision; memory;
clock; sandbox limit — destructive actions; and harness — background output; §7 items 84, 89, 91, 95, 98, 118, 119, 124, 127, 132, 137, 138, 140, 143,
144, 150, 156, 163, 167, 174, 175, 177, 180, 181, 182, 183, 184, 185, 191, 192, 200, 202, 205, 207 and 209; §9, the rows
O1, O2 and O4.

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
touched; §0.6, the Kalshi host, reached as `kalshi-host`.

**Before `EXECUTE TZ-58`:** the Boss uploads this file into `CryptoTZ/` and `SYSTEM-MAP.md` into the root, in one upload,
and nothing else. **His two hands-on steps sit inside the run, at the points that need them** (map §7 item 132): B-ACCESS
(§0.6), one paste on the capture host in which he types the Kalshi host's IPv4 address and its root password; and B-KEY
(§3.5), on his phone or computer, in which he registers the public key the host printed in his Kalshi account and sends
the Executor the Key ID Kalshi shows. Any block the session's classifier refuses is one paste more, at its own point (§3).

**When: begun at any hour but from 03:00:00 to 07:30:00 UTC on any day, and from 07:30:00 to 10:30:00 UTC on a
Thursday** — the capture host's package manager in the morning (map §6, process supervision; §7 item 143), and Kalshi's
weekly maintenance, a trading pause every Thursday from 3 to 5 a.m. in New York, 08:00 to 10:00 UTC in winter, with half
an hour on each side [its page Maintenance and Pauses, read by the Architect, 2026-11-28; not measured] — about three hours being the run's length at its handovers' bounds.
§0.0 reads the clock and, inside either window, begins nothing and owes no report. About one hour of the session's wall
clock beside the two handovers (§6).

**What this TZ is.** K1, the K track's second step (CANON PART II): **K0 read EARN on Kalshi** — the favourite, bought at
a traded price in `[0.80, 0.95)` and held to settlement, `+3.80` cents a contract after the taker's fee (TZ-56a; map §7
item 205) — **and the Boss's Kalshi account was approved on 2026-11-28, `5.50` USD deposited; the Vultr server in
Stockholm was created by him the same day** (map §6, the Kalshi host; §7 item 207; §9 O1). This TZ **(a)** gives the
Executor its access to the host — a key of its own on the capture host, under the alias `kalshi-host` — and reads the
host's identity, first, pinning nothing it did not read; **(b)** reads from the host's address, over IPv4 alone and before
any key exists, the country Polymarket's geoblock reads it in, Kalshi's public API's answer and the host's clock against
both venues; **(c)** turns root's password login off, under a guard; **(d)** bounds its journal, turns rsyslog off and
adopts its swap, or makes one where it has none; **(e)** makes an Ed25519 key on the host whose private half never leaves
it, and hands its public half to the Boss to register in his Kalshi account; **(f)** reads, signed by that key, Kalshi's
answers for the key, the account and its balance; **(g)** proves one order's round trip from the host's address at no
cost — one contract, a bid of `0.01` on a market whose best bid is at least `0.10`, post-only, expiring by itself after
`600` s, read back resting, cancelled by its id and read gone, the balance as it was — then the same on a sports market,
recorded, and once more cancelled with every resting order of the account at once, the stop's own path. One instrument,
`research/tz58-kalshi-host.py`: Appendix A. **No unit is installed, no other venue's key is created, no money moves but
what an order of one contract at `0.01` could cost were it filled, and nothing of the live host in Sofia or of any
capture is touched.**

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
`EXECUTE TZ-58`: 07:30 UTC, or 10:30 UTC on a Thursday, where the clock stopped it, an hour later where memory or the
disk did. This is not BLOCKED and owes no report (contract §5). Then:

```
mkdir /root/tz58-work /root/tz58-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The readiness read is run again into `logs/00-ready.log`.
**From here every command's output goes to a log, one file per step, under the names §3's table fixes** — the capture
host's under `/root/tz58-work/logs/`, the Kalshi host's under its own `/root/tz58-work/logs/` until §3.7 copies them —
and nothing to the session's scratchpad; B-RECLAIM-OWN, §9, is the one exception (map §7 item 89).

Six abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`, on the capture host.
- **`I0`** — `P /root/tz58-work/stage/research/tz58-kalshi-host.py`, the staged copy, for §0 alone.
- **`I`** — `P /root/tz58-work/wt/research/tz58-kalshi-host.py`, the committed copy, from §3.1 on.
- **`R`** — `ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host`: a command on the Kalshi host,
  never asking for anything — a terminal included — and never printing an error of its own, whose text would carry the
  host's address (§2 item 6); its exit tells. **Every `R` is a new connection by the Executor's key.**
- **`L M NN`** — the Kalshi host's mode `M` into its log `NN`, with the session's tool timeout at its maximum, 600 s:
  `R 'cd /root/tz58-work && { date -u +%FT%T.%NZ; /usr/bin/python3 -B /root/tz58-work/tz58-kalshi-host.py M; echo
  "exit=$?"; } >> /root/tz58-work/logs/NN.log 2>&1; tail -n 80 /root/tz58-work/logs/NN.log'`. **Its paste**, where the
  classifier refuses it, is the quoted part alone, run by the Boss in a terminal on the Kalshi host — reached by `ssh
  kalshi-host` as root on the capture host — and the Executor then reads that log with `R 'tail -n 80
  /root/tz58-work/logs/NN.log'` and runs none of it again (map §7 item 144).
- **`S`** — the scratchpad directory the session's system prompt names (map §7 item 98).

Every mode of the instrument runs from `/root/tz58-work` on its host — `main` asserts it (lines 2336 to 2351). **Every mode
prints, on every exit, its peak memory, the hook's refusals and its counts of lookups and requests.**

### 0.1 The instrument, staged

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, with this script, verbatim,
its one argument the destination, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz58-work/stage <<'EOF2'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-58-kalshi-host.md"
DEST = sys.argv[1]
WANT = {"research/tz58-kalshi-host.py": "8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07"}
with open(SRC, encoding="utf-8") as fh:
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
assert sorted(found) == sorted(WANT), sorted(found)
for name in sorted(found):
    data = found[name]
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest(), "created")
EOF2
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |

A failed assert or another hash is BLOCKED. The staged copy runs §0.2's `fingerprint`, §0.5's `number` and `refs`, §0.7's
`methods`, and is the copy §0.6 sends to the Kalshi host.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log` (lines 1182 to 1211), performs contract §1 steps 3 and 4 inside the
instrument and asserts them, against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout
`/root/btc-5m-twap`: revision `2026-11-28-e`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first 12 hex
characters of their files' SHA-256; the table's **76** rows each printed in lines, bytes and SHA-256 — **73** `frozen`
rows asserted equal to the map, **2** `tracked`, **1** `reported`; and the map's own lines, bytes and SHA-256. It prints
`FINGERPRINT PASS` or stops at the first mismatch, which is BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, output verbatim into `logs/03-host-gate.log`:

```
date -u; date -u +%s; uptime -s; nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
command -v ssh ssh-keygen ssh-copy-id scp openssl
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-rewardbook /root/btc-forensics
find /var/lib/btc-rewardbook -name '*.stream.jsonl.gz' -printf '%s\n' | awk '{s += $1} END {print s + 0}'
find /root/btc-forensics -type f | wc -l
test -e /root/.ssh/kalshi-host; echo "/root/.ssh/kalshi-host exit=$?"
grep -c '^Host kalshi-host$' /root/.ssh/config
git -C /root/btc-5m-twap worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008` (map §6, disk); `grep -c` prints at least `1`. With H1
  this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`.
- **H4** — `command -v` prints five paths, one each for `ssh`, `ssh-keygen`, `ssh-copy-id`, `scp` and `openssl`: the
  access's tools and the self-test's.
- **Memory gate** — `MemAvailable` at least `115,104,000` bytes; a read below it is read again 60 s later, five reads at
  most, the first at or above it passing (§0.4; map §7 item 137).
- **Disk gate** — `avail` at least `7,795,535,636` bytes (§0.4).

These are seven checks — H2 two — and any one failing is BLOCKED. **The rest is printed and carries no threshold:** the
six units this TZ leaves alone, whose states §3.7 prints again; `telemetry-watch.service`'s state, on which map §6's
headroom is conditional; the reward book's store and the forensic store, and **the margin** — `avail` and the reward
book's stream files, the `find`'s sum, less `7,300,000,000` and `445,535,636` (map §7 item 175); the Executor's key and
the alias, expected absent and `0`; the worktrees; and the listing of the directory that holds the session's own (map §7
item 150).

### 0.4 Resource floors, in exact bytes

**The capture host's disk: `7,795,535,636` bytes available on `/var/lib`, at §0.0 and §0.3** (`CAPTURE_FLOOR`,
line 266): the reward book's `STREAM_FLOOR`, `7,300,000,000` (`research/tz33-reward-book-capture.py` line
190), plus `PEAK`, `445,535,636`, the most its store holds between two runs of its archive (map §6, disk floors and caps),
plus `50,000,000`, this session's writes there at most — the worktree, `main`'s `212` files of `20,024,415` bytes at
`2a1c075`, counted by the Architect on 2026-11-28 with `git ls-tree -r -l`, with this file and the map's change, under
`20,500,000`; the stage, `118,906`; the Kalshi host's logs as copied and the round trip's record, under `5,000,000`.
**The Kalshi host's disk: `3,321,225,472` bytes available on `/` at the start of `host`, `venues`, `files`, `keygen`,
`auth` and `roundtrip`** (`KH_FLOOR`, line 269): journald's
`SystemKeepFree`, `2,147,483,648`, under which the journal writes nothing (§1.4); a swap file of `1,073,741,824` bytes,
where B-CONFIGURE makes one; and the work tree, `100,000,000` at most.

**Memory, on both hosts: `MemAvailable` at least `115,104,000` bytes** — at §0.0, at §0.3 and at the start of every
Kalshi host mode that reads a disk floor above (`MEM_FLOOR`, line 271; `floors`, lines 453 to 466): twice
`⌈48,000,000 × 1.199⌉ = 57,552,000`, `PEAK_BOUND` at the ratio TZ-37 measured between a host's peak and the Architect's
for one code (map §6, memory; §7 item 156), an identity the self-test asserts. **`PEAK_BOUND`, `48,000,000`, is above
every peak of this file's modes in the Architect's runs under Python 3.12.3 on 2026-11-28:** `selftest` `28,332,032`, `fingerprint` `28,987,392` over the 76 rows' files, `number` `27,934,720`, `refs` `27,922,432`,
`scratch` `28,000,256`, `reclaim` `27,897,856`, `host` `28,160,000`, `sshd` `27,922,432` and `verify` `28,094,464` over
stand-ins of the commands they run, `files` `27,787,264`, `keygen` `27,758,592`, `keyid` `27,803,648`, `venues`
`30,539,776` against both venues, `auth` `30,564,352` against Kalshi with its key unregistered — every signed read
answered `401` `authentication_error`, `NOT_FOUND` — and **`roundtrip`'s selection, its `select_w` and `select_s`
against Kalshi, `34,058,240`, and at both their bounds `43,921,408`, the largest**; `methods` was not run, the
Architect's session holding no SSH client, and `roundtrip` not whole, no key of his being registered. A read below
the floor is read again every 60 s, five reads at most, the first at or above it passing and five below it BLOCKING (map
§7 item 137). Map §6 records the capture host: `1,002,127,360` bytes in all, `MemAvailable` from `218,279,936` to
`246,616,064` at TZ-54's to TZ-56's reads; the Kalshi host's is read by §0.6's `host before` for the first time. Every
mode on the capture host runs under `nice -n 19`: it has one processor.

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log` (lines 1214 to 1222): **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-58-kalshi-host.md` and no other file whose name begins with `TZ-58-`, and `CryptoReports/` none (CANON
hard rule 2; map §7 item 127); `NUMBER PASS - 2 of 2`, or BLOCKED. `CryptoTZ/` ends at TZ-57's file and TZ-56a's, so
this TZ's number is 58. Then `I0 refs`, into `logs/05-refs.log` (lines 1225 to 1236): `HEAD` and `refs/heads/main`, and
every other ref counted by kind, never every tag (map §7 item 177); **BLOCKED** where `refs/heads/tz-58-kalshi-host`
exists. The Architect read 276 ref lines at 13:24 UTC on 2026-11-28 (map §1); the upload of this file and the map adds
a commit and the reward book's archive a tag every three hours: a kind whose count differs is named, not BLOCKING. Both
modes run again in §3.1.

### 0.6 The Kalshi host — access, its gate, and both venues' answers

**Access.** Into `logs/06-access.log`, `R true; echo "exit=$?"`. **`exit=0`** — an access made before, which map §3
records none of — goes to the reads below. **Otherwise** the Executor runs `test -e /root/.ssh/kalshi-host || ssh-keygen
-q -t ed25519 -N '' -C 'btc-5m-twap executor, capture host to kalshi host' -f /root/.ssh/kalshi-host` itself — the key
of its own; where the classifier refuses it, B-ACCESS makes it — and hands the Boss **B-ACCESS** once, in plain words,
in Russian: run in a terminal on the capture host, it asks for the Kalshi host's IPv4 address — the one the Vultr panel
shows — and then for its root password, each typed once:

```
install -d -m 0700 /root/.ssh && { test -e /root/.ssh/kalshi-host || ssh-keygen -q -t ed25519 -N '' -C 'btc-5m-twap executor, capture host to kalshi host' -f /root/.ssh/kalshi-host; } && { grep -qx 'Host kalshi-host' /root/.ssh/config 2>/dev/null || { read -r -p 'Kalshi host IPv4 address: ' A && [ -n "$A" ] && printf '\nHost kalshi-host\n  HostName %s\n  HostKeyAlias kalshi-host\n  User root\n  IdentityFile /root/.ssh/kalshi-host\n  IdentitiesOnly yes\n  ServerAliveInterval 15\n  ServerAliveCountMax 4\n' "$A" >> /root/.ssh/config; }; } && chmod 0600 /root/.ssh/config && ssh-copy-id -o StrictHostKeyChecking=accept-new -o LogLevel=ERROR -i /root/.ssh/kalshi-host.pub kalshi-host && ssh -o BatchMode=yes kalshi-host hostname -s
```

With it, and only for the case where its `ssh-copy-id` answers `Permission denied (publickey)` — the host refusing root's
password — **B-ACCESS-KEY**, run by the Boss in the Vultr panel's console on the Kalshi host, the Executor writing in the
one line `/root/.ssh/kalshi-host.pub` holds, once the key exists:

```
install -d -m 0700 /root/.ssh && printf '%s\n' '<the line of /root/.ssh/kalshi-host.pub>' >> /root/.ssh/authorized_keys && chmod 0600 /root/.ssh/authorized_keys && echo authorized
```

The Executor then reads `R true` every 30 s, in calls of at most 570 s each, for at most 120 minutes from the handover,
each read with its instant into `logs/06-access.log`; the first `exit=0` ends the wait, and **at the bound the run is
BLOCKED** (map §7 item 132). **Then, into the same log:**

```
ssh-keygen -lf /root/.ssh/kalshi-host.pub
ssh -G -T kalshi-host | grep -E '^(user|hostkeyalias|identityfile|identitiesonly|serveraliveinterval) '
ssh-keygen -lF kalshi-host
R 'hostname -s; id -un; test -e /root/tz58-work; echo "work tree exit=$?"; locale 2>&1 | head -n 3'
```

They print the Executor's key's fingerprint, the alias's settings without its `hostname` line — the address, which no
file of this run writes into a log (§2 item 6) — the host keys pinned under the alias at the first connection, the host
name's first label, the user, the work tree's absence and the host's locale (map §7 item 185). **The last read must
print `root` and `work tree exit=1`, and the pinned keys must hold exactly one `ED25519` key, keys of other types beside
it allowed; anything else is BLOCKED.** Its
`SHA256:` fingerprint is written **`FP`** from here, and KH5 asks the host itself to hold it (§4). **The copy**, into
`logs/07-copy.log`:

```
R 'mkdir /root/tz58-work /root/tz58-work/logs; echo "exit=$?"'
scp -q -o BatchMode=yes -o LogLevel=QUIET /root/tz58-work/stage/research/tz58-kalshi-host.py kalshi-host:/root/tz58-work/tz58-kalshi-host.py; echo "scp exit=$?"
R 'sha256sum /root/tz58-work/tz58-kalshi-host.py; wc -lc /root/tz58-work/tz58-kalshi-host.py'
```

`exit=0`, `scp exit=0`, and §0.1's lines, bytes and SHA-256 — anything else is BLOCKED. **The host's gate:** `L "host
before FP" 40-host-before` (lines 1395 to 1470) — the host's facts (§1.4) and **KH1 to KH5** (lines 840 to 847): **KH1**
Ubuntu 24.04 by `/etc/os-release`, **KH2** Python 3.12, **KH3** neither `/var/lib/btc-recorder` nor `/root/btc-5m-twap`
present, so not the capture host, **KH4** neither the live host's first label `vs-2348` nor its `ED25519` host key
`SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw`, so not the live host in Sofia (map §6, live host identity; a host
name by its first label, map §7 item 180), **KH5**
`FP` among the host's own SSH host keys, each read by type and fingerprint from `/etc/ssh/ssh_host_*_key.pub` and all of
them printed; then **G-SPEC** (§4). KH reading FAIL is `exit=1`, BLOCKED; G-SPEC reading FAIL is `exit=4`, BLOCKED here
too — a host other than the one decided is the Architect's to weigh before anything is configured on it. **Both venues'
answers, before anything else changes** (map §7 item 163): `L venues 41-venues` (lines 1493 to 1527): **G-PLACE**, **G-KALSHI** and
**G-CLOCK** (§4), over IPv4 alone, IPv6's state printed beside them; `exit=0` PASS, **`exit=1` BLOCKED** — and the run
goes to §3.7's copy and §9 as §3 says, nothing having been changed on the Kalshi host but its work tree and root's
`authorized_keys`.

### 0.7 Root by key alone — before anything else on the Kalshi host is configured

**Only where `host before` read KH and G-SPEC PASS and `venues` PASS** (map §7 item 183). Five steps, in this order: the
first and the last read and change nothing, and the second writes the work tree alone.

1. **The methods before**, into `logs/08-methods.log`: `{ date -u +%FT%T.%NZ; I0 methods before; echo "exit=$?"; } >>
   /root/tz58-work/logs/08-methods.log 2>&1` (lines 1239 to 1258): one connection from the capture host that offers no
   key and can answer no prompt, of whose text the mode prints the authentication methods the Kalshi host's sshd offers
   root and nothing else. Printed, no threshold.
2. **The files:** `L files 42-files` (lines 1530 to 1544): the sshd drop-in, the journald file, the sysctl file and both
   scripts, **B-SSH, `b-ssh.sh`, and B-CONFIGURE, `b-configure.sh`**, into the host's `files/`, from the instrument's
   constants, each asserted to its SHA-256 before and after its write, after §0.4's floors.
3. **B-SSH**, the Executor's first: `R 'bash /root/tz58-work/files/b-ssh.sh'`, the script `files` wrote — `BSSH_TEXT`
   (lines 159 to 194), 35 lines, `1,769` bytes, SHA-256 `1fd890f1b1fd1043379dcae85825e639c8f8cd9526dc4d32b6d23b985c6907fb` — **TZ-49's B-SSH under this
   TZ's names** (map §7 item 183): it prints `sshd_config.d`'s listing and the lines of `sshd_config` that set an
   `Include` or one of the three keywords, with their numbers; asserts the drop-in absent and `files/sshd.conf` at its
   SHA-256, `2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9`; **arms the guard** — `systemd-run --on-active=300`, a transient timer of systemd's,
   `tz58-ssh-revert.timer`, that 300 s later removes the drop-in and reloads sshd, so that it outlives this session and
   any other — installs the drop-in, `0644`; runs `sshd -t`; reloads `ssh.service` where it runs; and asserts `sshd -T`
   prints `passwordauthentication no`, `kbdinteractiveauthentication no` and `pubkeyauthentication yes`. **Any failure
   after the guard is armed removes the drop-in, reloads sshd and stops the guard at once**; a failure before it changes
   nothing. Its last line is `B-SSH exit=0` or another exit.
4. **The confirmation, by a new connection — C-SSH**, the Executor's own, into `logs/09-B-SSH-confirm.log`, one line on
   the capture host:

```
{ date -u +%FT%T.%NZ; ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'cd /root/tz58-work; l=$(tail -n 1 logs/43-B-SSH.log 2>/dev/null); g=$(systemctl is-active tz58-ssh-revert.timer); d=absent; test -e /etc/ssh/sshd_config.d/00-btc-5m-twap.conf && d=present; case "$l" in "B-SSH exit=0") if [ "$g" = active ]; then systemctl stop tz58-ssh-revert.timer; echo "CONFIRMED: a new connection by the key reached the host after the reload; the guard stopped, exit=$?; the drop-in $d"; elif [ "$d" = present ]; then echo "KEPT: the guard stopped already, the drop-in present"; else echo "RESTORED: the guard fired, the drop-in absent"; fi;; "B-SSH exit="*) echo "FAILED: B-SSH last line [$l], the guard $g, the drop-in $d";; *) echo "WAITING: B-SSH last line [$l], the guard $g, the drop-in $d";; esac'; echo "R exit=$?"; } >> /root/tz58-work/logs/09-B-SSH-confirm.log 2>&1; tail -n 2 /root/tz58-work/logs/09-B-SSH-confirm.log
```

   One verdict a read: **`CONFIRMED`** — B-SSH's last line `B-SSH exit=0` and the guard armed: this connection, new and by
   the Executor's key, reached the host after the reload and stopped the guard; **`KEPT`** — the guard stopped already
   and the drop-in present, after a `CONFIRMED`; **`RESTORED`** — B-SSH's last line `B-SSH exit=0`, the guard gone and
   the drop-in absent: no new connection by the key came in 300 s, and the guard restored the configuration it found;
   **`FAILED`** — B-SSH's last line another exit: B-SSH restored what it found, or changed nothing; **`WAITING`** — B-SSH
   has not ended. **The Executor runs it at once after B-SSH's `R` returns, then every 30 s
   while it reads `WAITING` or its `R` fails, in calls of at most 570 s, for at most 30 minutes.** `CONFIRMED` or `KEPT`
   is **B-SSH kept**; `RESTORED` or `FAILED` is **B-SSH not kept**. **Where the classifier refuses B-SSH or C-SSH**, the
   Boss is handed **B-SSH's paste**, one line in a terminal on the capture host — it waits, at most ten minutes, until
   neither the drop-in nor a guard is on the host, so that a B-SSH the Executor ran and could not confirm is first
   restored by its own guard, then runs B-SSH, and C-SSH at once from the same terminal:

```
for k in $(seq 1 60); do ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'test ! -e /etc/ssh/sshd_config.d/00-btc-5m-twap.conf && ! systemctl is-active --quiet tz58-ssh-revert.timer' && break; sleep 10; done; ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'bash /root/tz58-work/files/b-ssh.sh'; { date -u +%FT%T.%NZ; ssh -T -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=QUIET kalshi-host 'cd /root/tz58-work; l=$(tail -n 1 logs/43-B-SSH.log 2>/dev/null); g=$(systemctl is-active tz58-ssh-revert.timer); d=absent; test -e /etc/ssh/sshd_config.d/00-btc-5m-twap.conf && d=present; case "$l" in "B-SSH exit=0") if [ "$g" = active ]; then systemctl stop tz58-ssh-revert.timer; echo "CONFIRMED: a new connection by the key reached the host after the reload; the guard stopped, exit=$?; the drop-in $d"; elif [ "$d" = present ]; then echo "KEPT: the guard stopped already, the drop-in present"; else echo "RESTORED: the guard fired, the drop-in absent"; fi;; "B-SSH exit="*) echo "FAILED: B-SSH last line [$l], the guard $g, the drop-in $d";; *) echo "WAITING: B-SSH last line [$l], the guard $g, the drop-in $d";; esac'; echo "R exit=$?"; } >> /root/tz58-work/logs/09-B-SSH-confirm.log 2>&1; tail -n 2 /root/tz58-work/logs/09-B-SSH-confirm.log
```

   The Executor then reads `09-B-SSH-confirm.log` every 15 s, in calls of at most 570 s, for at most 120 minutes from the
   handover, until a verdict other than `WAITING`. **Where `R` has not answered for 15 minutes after a guard's 300 s, the
   run is BLOCKED** — the host then answers none of the Executor's keys — and the Boss is handed **B-SSH-UNDO**, in the
   Vultr panel's console: `rm -f /etc/ssh/sshd_config.d/00-btc-5m-twap.conf; systemctl reload ssh.service; echo "undo
   exit=$?"`.
5. **G-SSH:** `L sshd 44-sshd` (lines 1547 to 1557) — K1 to K5 on the host — then `{ date -u +%FT%T.%NZ; I0 methods after;
   echo "exit=$?"; } >> /root/tz58-work/logs/08-methods.log 2>&1` — K6 from outside (§4). Both run whatever B-SSH's
   outcome: they read and change nothing.

**B-SSH kept** goes on to §3 with the whole of it. **B-SSH not kept** goes on to §3 without §3.4, §3.5 and §3.6: no key
is made on a host that takes a password, and G-SSH reads FAIL. **From `CONFIRMED` on, every `R` of this run is itself a
new connection by the key under the new configuration**, and the Boss reaches the host by `ssh kalshi-host` as root on
the capture host, or by the Vultr panel's console, where his root password still works.

---

## 1. Why this TZ exists, and what it decides

Line numbers in this section are Appendix A's.

### 1.1 K1, and what it must establish

CANON PART II gives K1 its question — "Can the Boss hold a Kalshi account, and from where does its bot trade?" — and its
work: "K1's TZ prepares the host, reads both venues' answers from its address, installs the Boss's Kalshi API key, which
never leaves the host, and proves an order's round trip at no cost — placed far from the price and cancelled". The
account is approved; the host is decided — Stockholm, Sweden being on neither venue's list, where Bulgaria and Poland,
the two hosts' countries, are on Kalshi's (map §7 item 207). **What K2 then needs from this run is a fact, not a
plan:** that an order of ours, signed by a key the host holds, is taken from this address, read back, cancelled and
read gone, and what Kalshi's rules leave K2 to trade (§1.7).

### 1.2 Access: the Executor stays on the capture host — TZ-48's decision, kept

The Executor runs on the capture host, spawned by the remote-control session there (map §6, harness — background output),
and reaches the Kalshi host over SSH with a key of its own, as it reaches the live host (map §6, live host identity).
**Claude Code is not installed on the Kalshi host**, so that the host which holds the trading key holds no agent's login,
no GitHub credential and no checkout of the repository. The key is Ed25519, `/root/.ssh/kalshi-host`; the alias
`kalshi-host` in root's `~/.ssh/config` carries the address, which **no file of the repository and no log of this run
holds** (map §6, the Kalshi host). The host's key is pinned under the alias at B-ACCESS's first connection — read, not
assumed, and the host asked to hold it (KH5) — and every connection after is `BatchMode=yes`: it fails rather than asks.

### 1.3 IPv4 alone, carried by the process — map §7 item 181, as on the live host

Every socket the instrument opens is `AF_INET`, every name it resolves is resolved in `AF_INET` alone (`resolve4`,
lines 678 to 683; `Conn4`, lines 686 to 701), and its audit hook refuses, in every mode, a socket of any other family, a lookup in
any other family or of a host its mode does not name, and a connection to an address it did not resolve (`policy`,
lines 335 to 381). So the address Polymarket's geoblock reads is the address Kalshi's orders come from. IPv6's state is
printed beside G-PLACE from the kernel's tables, never an address (`v6_state`, lines 1009 to 1016).

### 1.4 The host's hardening — TZ-49's rules, for a host of Vultr's

**Root by key alone, first** (§0.7; map §7 item 183): a drop-in, `/etc/ssh/sshd_config.d/00-btc-5m-twap.conf`, sorts
before every other — Ubuntu's cloud images ship `50-cloud-init.conf`, often with `PasswordAuthentication yes` [read by the
Architect, 2026-11-28; not read on this host] — and `sshd` keeps the first value it obtains of a keyword; B-SSH asserts
the two password methods off and the key on, and K4 reads `PermitRootLogin` apart. **The journal, the one log store,
bounded** — TZ-49's numbers: `Storage=persistent`, `SystemMaxUse=512M`, `SystemKeepFree=2G`, `SystemMaxFileSize=64M`,
`RuntimeMaxUse=64M`, `ForwardToSyslog=no`, from a drop-in sorted last, `zz-btc-5m-twap-limits.conf`; rsyslog, where
installed, disabled and stopped with its socket. **The swap, the host's own** (map §7 item 182): B-CONFIGURE prints
`/proc/swaps` and the `fstab` lines of swap before anything else; **where a swap is active it is adopted** — a swap file
made `0600` and root's only where it is not — **and where none is, `/swapfile` of `1,073,741,824` bytes is made, `0600`,
with its `fstab` line** [Vultr's guide reads swap present by default on Ubuntu 24.04, small; not read on this host];
`vm.swappiness` `10` from `zz-btc-5m-twap-swap.conf`. The host's facts — memory, disk, its units, its clock, its keys,
its listening ports by class, IPv6 by counts, the package manager's reboot setting, the firewall's status line — are
printed by `host` before and after, the facts K2's TZ starts from.

### 1.5 The key, born on the host — the Architect's decision, replacing revision `2026-11-28-d`'s O1: "the Boss's Kalshi API key placed on the host by him"

**Kalshi registers a public key a member makes himself**: pasted, in PEM, at Profile Settings, API Keys, "Create New API
Key" — Ed25519 or RSA — "the private key never leaves your system"; and its changelog records Ed25519 keys registered by
pasting their public key in the web app [its `api_keys` page and changelog, read 2026-11-28; map §6, Kalshi's Trade API].
**So the private half is made on the Kalshi host and exists nowhere else** — not on the Boss's phone, in a chat, a
download or a terminal — which that route, a key Kalshi makes and the Boss carries to the host, could not give. **CANON
PART III's row of Kalshi's key has the Boss type or place it on the host; its revision with TZ-58's verdict records the
key made on the host and its public half registered by him** (map §9 O1).
`keygen` (lines 1609 to 1640) draws 32 bytes from the kernel's generator, writes the PKCS#8 private key `0600` and its
public key `0600` into `/etc/kalshi-bot/`, `0700`, root's, never over an existing key; **G-KEYGEN** asks OpenSSL, an
implementation apart from this file's, to derive the same public key from the private file and to verify this file's
signature under the public one (`openssl_reading`, lines 1591 to 1606). **Ed25519 over RSA-PSS:** its signatures are
deterministic, so the self-test compares them byte for byte with RFC 8032's vectors and with `cryptography`'s, where an
RSA-PSS signature is random; Kalshi's web app makes Ed25519 by default. **The signing is this file's own, the standard
library alone** — RFC 8032's algorithm, `ed_sign` and `ed_verify` (lines 619 to 625; lines 628 to 637) — so the host
installs nothing; every request's pre-sign text is the timestamp in milliseconds, the method and the path without its
query, `/trade-api/v2` included (`pre_sign`, lines 670 to 673). **The Key ID** Kalshi shows is an identifier — it signs
nothing without the private half — so the Boss sends it to the Executor in the session, and every print of it, of an
order's id and of the account's user id is its first eight characters (`mask`, lines 527 to 530). **The key's scopes:** where
Kalshi's dialog offers them, the Boss grants reading and trading and not transfers; where it does not, its default is
read and write. No endpoint of Kalshi's API withdraws money (map §6, Kalshi's Trade API); `G-AUTH` prints the scopes
granted. **The key's stop:** the Boss deletes it at Profile Settings, API Keys, and every request it signs is refused
from then.

### 1.6 The order: Kalshi's V2 endpoints, at no cost — the Architect's decisions

**V2 alone:** Kalshi removed its legacy order writes — `POST /portfolio/orders` answers `410`
`deprecated_v1_order_endpoint`, measured from the Architect's session on 2026-11-28 — so every order is
`POST /portfolio/events/orders`, every cancel `DELETE /portfolio/events/orders/{order_id}` with `market_ticker`, routed by
the market's shard, and the stop `DELETE /portfolio/events/orders` (map §6, Kalshi's Trade API). **Each order is the
same** (`order_body`, lines 1736 to 1739): one contract, `side` `bid` — buying Yes — at `price` `0.0100`,
`time_in_force` `good_till_canceled` with `expiration_time` 600 s ahead, so that it expires by itself whatever happens to
this run; `post_only`, so that it never takes; `cancel_order_on_pause`; `self_trade_prevention_type` `taker_at_cross`;
`client_order_id` `tz58-` and 16 hexadecimal digits of the kernel's, new for every order. **Its market**, read
anonymously (`market_ok`, lines 1066 to 1073; `series_class`, lines 1076 to 1083): binary, `active`, on exchange shard `0`,
`0.01` on its tick grid, **its best bid at least `0.10` under a higher best ask**, closing at least two hours ahead; its
series `quadratic`, with no maker fee. **Class W** (`select_w`, lines 1094 to 1111; `ranked_w`, lines 1086 to 1091): category by
category — Climate and Weather, Economics, Financials — the category's series of the class from Kalshi's list of them,
ranked by the volume traded in them as a number, largest first, then series by series its open markets in Kalshi's
order, the first that qualifies; the markets of at most 100 series read. **Class S** (`select_s`, lines 1114 to 1134): the
listing of markets closing from two hours to three days ahead, by close time, latest first, at most 5 pages of 1,000,
each qualifying market's series read, at most 300, the first of Sports. **Why W is ranked and S listed — the
Architect's measurement, 2026-11-28:** the listing's latest-closing markets are mostly of Sports; at 17:51 UTC its first
page held a market of class W, and at about 18:10 UTC its five pages, 5,000 markets of which 2,590 qualified, held none
within 23 series read; the ranked list found class W at the first series of its first category, two requests, in both
of the Architect's runs of this file's own `select_w` after it; Sports' list of series is about `7,100,000` bytes, so
class S keeps the listing, which found it on its first page in both, two requests. **At the bounds**, every market
refused by a stand-in of `market_ok`, class W read one list and 100 series' markets in 26.2 s and class S five pages in
1.4 s — 106 requests `0.25` s apart, none answered `429`, the process's peak `43,921,408` bytes. A bid of `0.01` under a
best bid of at least `0.10` is filled only after every bid above it, at least nine ticks of the book — **the worst any
order of this run can cost is `0.01` USD, with no fee, and the run places three at most.**

**Its proof — G-RT, the order path from this address** (`roundtrip_flow`, lines 1863 to 1942; `leg`, lines 1765 to 1793;
`cancel`, lines 1796 to 1809): the account read to hold no resting order of its own, so that nothing of the Boss's is touched;
the balance read; the order placed on the W market — `201`, nothing filled, one remaining; **read back** in the account's
resting orders, by its id, resting, a bid of `0.01` for one contract, within 30 reads 1 s apart — **an order's reads are
asynchronous after its write, and a read that comes back before Kalshi has recorded it is read again, never taken as the
answer once** (CANON PART VI; map §7 items 192 and 200); the balance read while it rests; **cancelled by its id** —
`200`, reduced by one — and **read gone** within 30 reads; then, after the other two legs, the balance read until it is
the value before, within 30 reads, and the account's fills and positions on the markets ordered read none. **G-SPORT,
recorded:** the same leg on the S market — accepted and cancelled, or refused in Kalshi's words. **G-STOP, the stop's own
path:** the same leg once more on the W market, **cancelled with every resting order of the account at once** —
`DELETE /portfolio/events/orders`, `204` — and read gone; no order is placed after it, Kalshi warning that one placed in
the minute after may be cancelled too. **Every order placed and not read gone is cancelled by its id in a `finally`**; an
order whose create's outcome is unknown — a `5xx`, a `408` or a dropped connection — is looked up by its client id
before anything else, and never sent again.

### 1.7 What this run reads for K2 — map §7 item 209

Kalshi's rules leave three things open that K2's TZ decides on before its days, and this run reads each: **the location
attestation** — past it, API keys cannot trade Sports, Elections and Entertainment, and K0's members on Kalshi were
`71.1%` Sports — read as `api_key_region_expiration_ts` by `auth`, and **G-SPORT**, a sports market's answer to the same
order; **the exchange shards** — an API order is funded from its market's shard alone — read as the balance by shard;
and **the key's scopes**. Beside them the reads' own lags — how many reads an order took to be listed, to be gone, and
the balance to return — which K2's unit takes as its bounds. **The Boss is asked to confirm his location in the Kalshi
app, where it asks, during B-KEY** (§3.5), so that G-SPORT reads the attestation in force rather than its absence.

### 1.8 What K2 inherits — fixed here

1. **The key** in `/etc/kalshi-bot/`, its private half `0600`, root's, which no command prints, hashes or copies; its
   Key ID beside it; its stop, its deletion in the Boss's Kalshi account (§1.5).
2. **«Стоп»:** every resting order of the account cancelled at once, the path G-STOP proves; an order known by the
   account's resting orders and its fills by the venue's fills and positions, each read again until it agrees (CANON
   PART IV; map §7 item 200).
3. **IPv4 alone**, in the unit's process (§1.3).
4. **The clock NTP-synchronized**, read by G-CLOCK against both venues.
5. **The Telegram control panel — the Boss's question of 2026-11-28, decided:** K2's unit takes L1's control as it is —
   the same code, the buttons «Стоп» and «Статус», the reports, the stop record and the loss limit — **through a Telegram
   bot of its own**: one token serves one poller (map §7 item 184), L1's bot stays with Polymarket's next unit on the
   live host (map §9 O4), and a token is never copied between hosts. The Boss creates the bot in @BotFather at K2's step
   and types its token on the Kalshi host; in his Telegram it is a second chat with the same buttons.
6. **The markets and shards K2 trades**, decided on §1.7's reads (map §7 item 209).
7. **Ubuntu 24.04 kept**, its Python 3.12 (CANON PART IV); `do-release-upgrade` never run on it.

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz58-kalshi-host.py` — new, byte for byte Appendix A's, on branch `tz-58-kalshi-host`, then a pull request.
   Not merged by the Executor.
2. `CryptoReports/TZ-58-kalshi-host-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates:** the branch and its pull request. No Release: the run's records are logs, quoted in the
report and kept in the forensic store (§9), and its readings are entered as measured from them (CANON hard rule 16).

**The capture host.** *Written:* `/root/tz58-work/**` — logs, the stage, the branch worktree, the self-test's tree and
`kh/`, the Kalshi host's logs and record as copied — removed by §9; **the Executor's access, kept:** `/root/.ssh/kalshi-host`
and its `.pub`, the `Host kalshi-host` block appended to `/root/.ssh/config` and the lines `ssh-copy-id` pins in
`/root/.ssh/known_hosts`, by the Executor's `ssh-keygen` or B-ACCESS — which also sets `/root/.ssh` `0700` and
`/root/.ssh/config` `0600`, the modes `ssh` asks of them; copies into `/root/btc-forensics/` by `reclaim`'s exclusive
create alone (§9); earlier session directories under `/tmp/` by B-RECLAIM-SCRATCH (§3.3). *Read:* the primary checkout
and `origin`'s refs; §0.3's reads; the directory that holds the session's own; root's SSH files of the access, by `ssh`,
`ssh -G` and `ssh-keygen`. **No unit of the capture host is started, stopped, signalled, enabled, disabled or edited, no
store of it is opened, and no line of the live host's access is changed:** `/root/.ssh/live-host` and its `.pub` are not
opened, and the `Host live-host` block of `/root/.ssh/config` and its pinned key in `/root/.ssh/known_hosts` are read by
`ssh` as it reads those files and left as they are, B-ACCESS appending its own lines after them.

**The Kalshi host.** *Written:* one line of `/root/.ssh/authorized_keys`, by B-ACCESS or B-ACCESS-KEY; `/root/tz58-work/**`,
removed by §9; **kept:** `/etc/ssh/sshd_config.d/00-btc-5m-twap.conf`, by B-SSH;
`/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf` and `/etc/sysctl.d/zz-btc-5m-twap-swap.conf`, by B-CONFIGURE;
an active swap file's mode and owner only where they are not `0600` and root's, or `/swapfile` and its `fstab` line only
where no swap is active, by B-CONFIGURE; **`/etc/kalshi-bot/`, `0700`, and in it `ed25519.key`, `ed25519.pub` and
`key-id`, each `0600`, root's**, by `keygen` and `keyid`. *Units:* `ssh.service` reloaded, by B-SSH and its guard; the
transient `tz58-ssh-revert.timer` and its service, made by B-SSH and stopped by C-SSH or run once by themselves; the
transient `tz58-auth.service` and `tz58-roundtrip.service`, made by §3.5's and §3.6's `systemd-run --wait --collect`, each
gone when its run ends; `systemd-journald.service` restarted, and `rsyslog.service` disabled and stopped and
`syslog.socket` stopped where rsyslog is installed, by B-CONFIGURE; no other unit started, stopped, enabled, disabled or
edited, and **`/etc/ssh/sshd_config`, the provider's and cloud-init's drop-ins, the firewall, the routes and every IPv6
setting not touched**. *Kernel:* `vm.swappiness` set, by B-CONFIGURE.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** on either host — the stores of map
   §3's table, `/var/lib/adv3-bot`, `/etc/adv3-bot`, `/var/lib/liq-guard`, `/etc/liq-guard`, `/var/lib/l1-bot` and
   `/etc/l1-bot`: the hook refuses every open and listing there (`PROTECTED`, lines 95 to 97); **only §0.3's `df`,
   `find`, `grep -c` and `du -sb` and §3.7's repeat of them read those roots**, and no command of this TZ names the
   units' code trees — and **the live host in Sofia is not reached**: no `ssh live-host`, its key not opened and no line
   of its access changed.
3. **Kalshi requests:** from the Kalshi host alone, over IPv4 alone, `https://external-api.kalshi.com/trade-api/v2` with
   `User-Agent: btc-5m-twap-tz58`, `Accept: application/json` and `Accept-Encoding: gzip`, each `429` asked again at most
   three times 2 s apart, at least `0.25` s between requests and `1.1` s between reads of the balance (`Kalshi.call`,
   lines 740 to 783): in `venues`, `GET /exchange/status` and `GET /markets?limit=1&status=open`, anonymous, at most three
   reads each; in `auth`, run twice — §3.5 and after §3.6 — `GET /exchange/status` anonymous, at most 30 reads 60 s
   apart, and signed `GET /api_keys`,
   `/account/limits`, `/portfolio/balance`, `/portfolio/orders?status=resting` and `/portfolio/positions`, one each; in
   `roundtrip`, anonymous: `GET /exchange/status`, at most 30 reads; `GET /series?category=…&include_volume=true`, at
   most 3; `GET /markets?series_ticker=…&status=open&mve_filter=exclude&limit=1000`, at most 100; the listing,
   `GET /markets?min_close_ts=…&max_close_ts=…&mve_filter=exclude&limit=1000`, at most 5 pages; and
   `GET /series/{ticker}`, at most 300; and signed: the resting orders once before the first order,
   **`POST /portfolio/events/orders` at most three times**, `GET /portfolio/orders?ticker=…&status=resting` at most 30
   reads for each order's listing, each cancel's and each create's unknown outcome,
   **`DELETE /portfolio/events/orders/{order_id}` at most twice and once more an order in the `finally`,
   `DELETE /portfolio/events/orders` once**, `GET /portfolio/balance` at most 32 times, `GET /portfolio/fills` and
   `GET /portfolio/positions` once each. **No other Kalshi request: no transfer, no key or subaccount made, changed or
   deleted, no order group, no amend, no order of any other body than `order_body`'s.**
4. **Other requests:** from the Kalshi host, `https://polymarket.com/api/geoblock`, anonymously, at most three reads, with
   the same agent and `Accept`; from the capture host, `git` against `origin`, `gh` for the pull request and git's
   credential, and `ssh` and `scp` with the Kalshi host — `methods`' two connections among them. **No Polymarket key, no
   Telegram token, no wallet and no other venue is touched.** These bind every request of the session, the Executor's own
   included.
5. **No process** on either host but those `EXECS` names for the running mode (`policy`); the shell's own commands as §0,
   §3 and §9 name them.
6. **Prints**, binding the Executor's own reads — no file of either work tree printed, whole or in part, but by a
   command this TZ names (map §7 item 118): no address of either host, and of the Kalshi host's name its first label
   alone: Polymarket's `ip` is compared with the connection's own source address and never printed, written or
   published (`geo_fields`,
   lines 856 to 862); the alias's `hostname` line is never printed; `ssh` and `scp` run with `LogLevel=QUIET`, and of
   `methods`' `ssh -v` text the methods alone are printed; IPv6 by counts, never an address. **No private key**, by any
   command — `/etc/kalshi-bot/ed25519.key` is opened by `keygen`, `auth` and `roundtrip` alone (`SIGNING`,
   line 291) and by OpenSSL in `keygen`, and no command of the Executor's reads it; the public key in full; **the
   Key ID, every order's id and the account's user id by their first eight characters** (`mask`); every refusal of
   Kalshi's in its own words, each UUID and long hexadecimal string masked (`said`, lines 533 to 542; map §7 item 191). **The
   markets ordered on are printed** — ticker, series, category, fee type, shard, best bid and ask, close and tick grid:
   open markets of Kalshi's, of which no gate has reserved a set (CANON PART II, the K track; CANON §1.8). The account's balance, its breakdown by
   shard and its counts of keys, orders and positions are printed: the bot's account, as L1's was.
7. Nothing is pushed to `main` except the report of item 2; no dataset, archive or binary enters git history.
8. **No order is placed before G-AUTH reads PASS, and none after G-STOP's cancel**; no order of any market but the two
   §1.6 selects; no step of this TZ funds a shard, transfers money or accepts any terms.

---

## 3. The work, in this order

Every command's output goes to its log, one file per step under the names below, and is quoted in the report; a step run
again appends to its own log under a `date -u` line. **After a BLOCK, §3.7's copy runs where the Kalshi host is
reachable and holds its work tree, then §9 — before §3.1 with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`.** **B-SSH not kept skips §3.4 to §3.6**; **G-KEYGEN, the Key ID's bound and G-AUTH each BLOCK what
follows them**; **G-SWAP and G-LOG reading FAIL skip nothing** — the key's safety rests on G-SSH, not on them — and are
named in the report's verdict.

| step | the capture host's logs | the Kalshi host's logs |
|---|---|---|
| §0.0 to §0.5 | `00-ready.log`, `01-stage.log`, `02-fingerprint.log`, `03-host-gate.log`, `05-number.log`, `05-refs.log` | — |
| §0.6 | `06-access.log`, `07-copy.log` | `40-host-before.log`, `41-venues.log` |
| §0.7 | `08-methods.log`, `09-B-SSH-confirm.log` | `42-files.log`, `43-B-SSH.log`, `44-sshd.log` |
| §3.1 | `10-number.log`, `10-refs.log`, `11-worktree.log`, `12-fingerprint.log`, `13-push.log`, `14-pr.log` | — |
| §3.2 | `20-selftest.log` | `50-selftest.log` |
| §3.3 | `30-scratch.log`, `32-reclaim-scratch.log` | — |
| §3.4 | — | `60-B-CONFIGURE.log`, `61-verify.log`, `62-host-after.log` |
| §3.5 | `35-key-handover.log` | `70-keygen.log`, `71-keyid.log`, `72-auth.log` |
| §3.6 | — | `73-roundtrip.log`, `rt/record.json`, `74-auth-after.log` |
| §3.7 | `80-kh-copy.log`, `90-closing.log`, `99-selfcheck.log` | — |

**Where the session's permission classifier refuses a command of a block named B-… or of a step on the Kalshi host**,
the Executor tries it once and hands the Boss its paste, unchanged, once, in plain words (CANON hard rule 14; map §6,
sandbox limit — destructive actions; §7 items 124, 138 and 144): every paste is one command line, every step after the
first gated on the one before it, its output appended to its log under a `date -u` line, so that the Executor verifies
it from that log and runs none of it again. **A block handed to the Boss holds back only the steps that read what it
changes** (map §7 item 140).

### 3.1 The branch and its file

```
I0 number >> /root/tz58-work/logs/10-number.log 2>&1; I0 refs >> /root/tz58-work/logs/10-refs.log 2>&1
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-58-kalshi-host /root/tz58-work/wt origin/main
install -m 0644 /root/tz58-work/stage/research/tz58-kalshi-host.py /root/tz58-work/wt/research/tz58-kalshi-host.py
sha256sum /root/tz58-work/wt/research/tz58-kalshi-host.py
git -C /root/tz58-work/wt add research/tz58-kalshi-host.py
git -C /root/tz58-work/wt diff --cached --numstat
git -C /root/tz58-work/wt commit -m "TZ-58: K1, the Kalshi host - research/tz58-kalshi-host.py"
git -C /root/tz58-work/wt push -u origin tz-58-kalshi-host
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-58-kalshi-host
```

`number` and `refs` as at §0.5; `sha256sum` prints §0.1's hash; `--numstat` prints `2359 0
research/tz58-kalshi-host.py`; `ls-remote` prints the commit the worktree's `HEAD` names; then `I fingerprint` into
`logs/12-fingerprint.log`. The instrument is committed and pushed before any run whose output a Validation row compares
(map §7 item 84). Where `git push` fails on the URL's credential, push through `credential.helper=!gh auth
git-credential` (map §6, git remote). Then open the pull request with `gh pr create --base main --head
tz-58-kalshi-host`, its title the commit's, into `logs/14-pr.log`.

### 3.2 The self-test, on both hosts

`{ date -u +%FT%T.%NZ; I selftest; echo "exit=$?"; } >> /root/tz58-work/logs/20-selftest.log 2>&1`, then `L selftest
50-selftest` (`mode_selftest`, lines 2110 to 2324): **`SELFTEST PASS: 51 checks, 51 passed; refused by
the hook: 6`** on each host — the six refusals its own, asserted — no request; OpenSSL run on each host's own copy.

### 3.3 The directories beside this session

`I scratch "$(dirname "$S")"` into `logs/30-scratch.log` (lines 1286 to 1299) names each UUID directory beside the
session's own live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones alone, one
paste:

```
cd /root/tz58-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz58-work/wt/research/tz58-kalshi-host.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/32-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 B-CONFIGURE, G-SWAP and G-LOG, and the host after

**B-CONFIGURE**, the Executor's first: `R 'bash /root/tz58-work/files/b-configure.sh'`, the script `files` wrote —
`BCONF_TEXT` (lines 195 to 253), 58 lines, `2,317` bytes, SHA-256 `ccf95200cab74590ef95a50abaffe734c294ae27d7148ccf377c73d5e0446c12`. **Each step
gated on the one before it** (map §7 item 182): it lists the journald and sysctl drop-in directories, prints
`/proc/swaps` and the `fstab` lines of swap; asserts both files at their SHA-256 — `ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97` and
`fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37` — and both drop-ins absent; installs them, `0644`; restarts journald and loads the sysctl file —
`files exit=`; disables and stops rsyslog and its socket where rsyslog is installed — `rsyslog exit=`; **adopts the
active swap, or makes `/swapfile`** (§1.4) — `swap exit=`; and ends `B-CONFIGURE exit=0` where all three are `0`. Then
`L verify 61-verify` (lines 1560 to 1588) — **G-SWAP** and **G-LOG** (§4) — and `L "host after FP" 62-host-after`.

### 3.5 The key: G-KEYGEN, B-KEY, the Key ID and G-AUTH

**Only where G-SSH read PASS.** `L keygen 70-keygen`: **G-KEYGEN** (§4); `exit=1` is BLOCKED. Then `R 'cat
/etc/kalshi-bot/ed25519.pub'` — the public key, three lines, which may be printed — and **B-KEY**: `date -u
+%FT%T.%NZ >> /root/tz58-work/logs/35-key-handover.log`, and the Executor sends the Boss this message, verbatim, the three
lines of the public key in place of `<…>`, and ends its turn:

> **Шаг B-KEY — ключ для Kalshi (3–5 минут, с телефона или компьютера).** Ключ создан на сервере в Стокгольме; его
> закрытая часть оттуда никогда не выходит. Нужно зарегистрировать открытую часть в вашем аккаунте Kalshi:
> 1. Откройте kalshi.com/account/profile (Profile Settings) → раздел «API Keys» → «Create New API Key».
> 2. Выберите регистрацию своего открытого ключа (Ed25519) — поле, куда вставляют открытый ключ. Не создавайте ключ
>    на сайте: если сайт предлагает скачать закрытый ключ — это не тот вариант. Имя ключа: `k1-stockholm`. Если окно
>    предлагает права — отметьте чтение и торговлю (Read, Trade), переводы (Transfer) не отмечайте; если не
>    предлагает — оставьте как есть.
> 3. В поле открытого ключа вставьте эти три строки целиком:
>    ```
>    <the three lines of /etc/kalshi-bot/ed25519.pub>
>    ```
> 4. Создайте ключ. Kalshi покажет Key ID вида `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx` — пришлите его сюда одной строкой.
>    Это лишь имя ключа: без закрытой части, которая есть только на сервере, оно ничего не подписывает. Если поля для
>    своего открытого ключа нет — пришлите «нет поля».
> 5. Если приложение Kalshi предлагает подтвердить местоположение (Verify location) — подтвердите: без этого ключ не
>    торгует спортом, выборами и развлечениями; на остальное это не влияет.
> 6. Если у вас на Kalshi стоят свои заявки — снимите их до отправки Key ID, и до конца прогона не ставьте новых:
>    проверка остановится, увидев чужую заявку, а в конце снимет все заявки аккаунта.

**The Boss's reply continues the run.** The Executor appends its instant to `35-key-handover.log`, takes from it the one
string of the form `UUID_ANY` (line 104) — a reply with none, or more than one, is asked again once, and BLOCKED at
the second; «нет поля» is BLOCKED at once, Kalshi's page offering no way to register a key born elsewhere — and **where
the reply comes more than 24 hours after the handover's line, the run is BLOCKED at B-KEY**. Then `L "keyid <the Key ID>"
71-keyid` (lines 1643 to 1650): the Key ID into `/etc/kalshi-bot/key-id`, `0600`, printed by its first eight characters.
Then **G-AUTH**, under a transient unit of systemd's, so that a dropped connection does not end it:

```
R 'cd /root/tz58-work && date -u +%FT%T.%NZ >> logs/72-auth.log && systemd-run --quiet --wait --collect --unit=tz58-auth -p WorkingDirectory=/root/tz58-work -p StandardOutput=append:/root/tz58-work/logs/72-auth.log -p StandardError=append:/root/tz58-work/logs/72-auth.log /usr/bin/python3 -B /root/tz58-work/tz58-kalshi-host.py auth; echo "exit=$?" >> logs/72-auth.log; tail -n 40 logs/72-auth.log'
```

`exit=0` PASS; anything else is BLOCKED (§4). Where the call outlives the tool's 600 s, the Executor reads `R
'systemctl is-active tz58-auth.service; tail -n 40 /root/tz58-work/logs/72-auth.log'` every 60 s until the log's `exit=`
line, at most 40 minutes — the exchange's wait for trading at its bound, 30 reads 60 s apart, and the reads after it.

### 3.6 The round trip: G-RT, G-SPORT and G-STOP

**Only where G-AUTH read PASS**, the same way:

```
R 'cd /root/tz58-work && date -u +%FT%T.%NZ >> logs/73-roundtrip.log && systemd-run --quiet --wait --collect --unit=tz58-roundtrip -p WorkingDirectory=/root/tz58-work -p StandardOutput=append:/root/tz58-work/logs/73-roundtrip.log -p StandardError=append:/root/tz58-work/logs/73-roundtrip.log /usr/bin/python3 -B /root/tz58-work/tz58-kalshi-host.py roundtrip; echo "exit=$?" >> logs/73-roundtrip.log; tail -n 80 logs/73-roundtrip.log'
```

`roundtrip` (lines 1955 to 1979) prints each class's selection counts, `SELECT W` and `SELECT S`, the two markets,
every order's create, its read-back, its cancel and its read-gone with their statuses, times and reads, the balance before, while resting and after, the
fills and positions, the `finally`'s cancels, and **G-RT**, **G-SPORT** and **G-STOP** (§4); it writes
`rt/record.json`, once, `0600`, its SHA-256 printed. `exit=0` where G-RT and G-STOP read PASS, `exit=4` where either
reads FAIL, `exit=1` a BLOCK named. Where the call outlives the tool's 600 s, the Executor reads `R 'systemctl is-active
tz58-roundtrip.service; tail -n 80 /root/tz58-work/logs/73-roundtrip.log'` every 60 s until the log's `exit=` line, at
most 60 minutes. **Then, at once, the account's resting orders are read once more by `L auth 74-auth-after`**, whose A4
must read `no resting order` — the proof that nothing of this run rests — and whose exit is printed, not BLOCKING.

### 3.7 The closing reads, and the Kalshi host's logs copied

Into `logs/90-closing.log`: on the Kalshi host, `R 'systemctl is-active tz58-ssh-revert.timer tz58-auth.service
tz58-roundtrip.service; ls -la /etc/kalshi-bot; stat -c "%a %U %s %n" /etc/kalshi-bot/*; sshd -T | grep -E
"^(passwordauthentication|kbdinteractiveauthentication|permitrootlogin|pubkeyauthentication) "; free -b; df -B1
--output=size,avail /'` — every transient unit `inactive`, three files `600 root` — and on the capture host §0.3's reads
again, the six units as at §0.3 or the cause of a change named from their journal. **The copy**, into
`logs/80-kh-copy.log`:

```
mkdir /root/tz58-work/kh && scp -q -r -o BatchMode=yes -o LogLevel=QUIET kalshi-host:/root/tz58-work/logs kalshi-host:/root/tz58-work/rt /root/tz58-work/kh/; echo "scp exit=$?"
R 'cd /root/tz58-work && find logs rt -type f -exec sha256sum {} + | sort -k 2' > /root/tz58-work/kh/remote.sha256; (cd /root/tz58-work/kh && sha256sum -c --strict remote.sha256); echo "diff exit=$?"
```

`scp exit=0` and `diff exit=0`. Where `rt/` does not exist — the run stopped before §3.6 — the copy names `logs` alone.
Then contract §4.2's self-check into `logs/99-selfcheck.log`.

---

## 4. The gates — fixed here, before any of their data exists

| gate | population | PASS | false failure | power, against |
|---|---|---|---|---|
| **KH** | the Kalshi host, by its own reads | KH1 to KH5, 5 of 5 | `0`: exact reads | `1`: another host than the one B-ACCESS pinned |
| **G-SPEC** | its `MemTotal` and its root file system's size | at least `900,000,000` and `20,000,000,000` bytes | `0`: exact reads | `1`: a host under nine tenths of the 1 GB and four fifths of the 25 GB decided |
| **G-PLACE** | Polymarket's geoblock reads of the host, over IPv4 | status 200, `blocked` a boolean, `country` `SE`, and the address the venue saw the connection's own | `0`: the venue's own reading of the address | `1`: an address read in another country or behind another address; three unreadable reads BLOCK as well |
| **G-KALSHI** | Kalshi's `/exchange/status` and one page of `/markets` | both `200` of their shape, at one of three reads 30 s apart | a fault of the venue lasting a minute [not measured] | `1`: an address Kalshi's edge refuses |
| **G-CLOCK** | the host's NTP state and the skews against three `Date` headers | `NTPSynchronized` `yes` and every skew at most 3 s | `0` within the headers' one-second resolution | `1`: a clock off by more than 3 s |
| **G-SSH** | sshd on the host and the methods it offers from outside | K1 to K6, 6 of 6 | `0`: exact reads | `1`: any one of the six |
| **G-SWAP** | the host after B-CONFIGURE | S1 to S6, 6 of 6 | `0` | `1`: any one of the six |
| **G-LOG** | the host after B-CONFIGURE | G1 to G5, 5 of 5 | `0` | `1`: any one of the five |
| **G-KEYGEN** | the key `keygen` made | a to d, 4 of 4 | `0` | `1`: a key OpenSSL does not read as this file does |
| **G-AUTH** | Kalshi's signed answers to the key | A1 to A4, 4 of 4 | a fault lasting the reads [not measured] | `1`: a key Kalshi does not take, an empty shard `0`, a resting order of the Boss's |
| **G-RT** | the W leg and the account after the run | 8 of 8 | an answer later than 30 reads [not measured; the reads' counts are printed] | `1`: an order path that does not place, list, cancel or restore |
| **G-STOP** | the stop's leg | 4 of 4 | as G-RT | `1`: a cancel of every order that does not cancel this one |
| **G-SPORT** | the S leg | recorded: `ACCEPTED`, `REFUSED`, `SKIPPED` or `OTHER` | — | decides nothing of K1 |

**KH** (lines 840 to 847): KH1 to KH5 of §0.6. **G-SPEC** (`spec_reading`, lines 850 to 853): `MemTotal` from
`/proc/meminfo` and the root file system's `f_blocks × f_frsize`, in `host before` and `host after`, against the plan
decided — 1 vCPU, 1 GB of memory and 25 GB of storage for `5` USD a month [Vultr's pricing page, read by the Architect,
2026-11-28; not read on this host].

**G-PLACE** (`geo_read`, lines 1473 to 1490; `geo_reading`, lines 865 to 875): `GET https://polymarket.com/api/geoblock`,
read at most three times 30 s apart while UNREAD — not status 200, not a JSON object, `blocked` not a boolean or
`country` not two capital letters. **PASS** where the country is `SE` and the address the venue saw is the connection's
own; **ELSEWHERE** another country; **OTHER ADDRESS** another address than the connection's own; **UNREAD**. Every one
but PASS is BLOCKED: the place decided for K's bot is Sweden (map §7 item 207). `blocked` is printed and decides
nothing: the host serves Kalshi, and Polymarket's orders come from Sofia (map §9 O4).

**G-KALSHI** (`kalshi_public_reading`, lines 878 to 887): `GET /exchange/status` `200` with `exchange_active`
and `trading_active` booleans, and `GET /markets?limit=1&status=open` `200` with a list of markets — at one of three reads
30 s apart — map §7 item 202's rule for Kalshi's public data, kept on this host: a probe first, a refusal BLOCKING. **G-CLOCK** (`clock_reading`, lines 902 to 906; `date_skew`,
lines 890 to 899): `timedatectl`'s `NTPSynchronized` `yes`, and the host's clock less the `Date` header of Polymarket's
reply and of Kalshi's two, each at most 3 s either way. All three in `venues`, `exit=1` BLOCKED on any FAIL.

**G-SSH** — **on the host**, `sshd` (lines 1547 to 1557) over `ssh_reading` (lines 918 to 923): **K1** the drop-in's
SHA-256 `2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9`, mode `0644`; and by `sshd -T`: **K2** `passwordauthentication no`, **K3**
`kbdinteractiveauthentication no`, **K4** `permitrootlogin without-password` — `prohibit-password` as `sshd -T` prints
it — **K5** `pubkeyauthentication yes`; **from the capture host**, `methods after` (lines 1239 to 1258): **K6** the
methods offered root to a connection that offers no key, `publickey` alone. PASS where both print PASS.

**G-SWAP** (`swap_reading`, lines 945 to 956): **S1** at least one active swap; **S2** every swap file a regular file,
`0600`, root's; **S3** every swap file one `fstab` line of swap; **S4** `SwapTotal` the swaps' sum; **S5**
`vm.swappiness` `10`; **S6** the sysctl file at `fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37`, `0644`. **G-LOG** (`log_reading`,
lines 993 to 1006): **G1** the journald file at `ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97`, `0644`; **G2** the running journald's usage message
— of its own process — stamped at or after the file's last change; **G3** that message's `MAX_USE` `536,870,912` and
`DISK_KEEP_FREE` `2,147,483,648`; **G4** rsyslog not installed, or `inactive` and `disabled` or `masked`, and its socket
not installed or `inactive`; **G5** every key of the journald file in force from it, by `systemd-analyze cat-config`.
`verify` exits `4` where either reads FAIL.

**G-KEYGEN** (lines 1609 to 1640): **a** `/etc/kalshi-bot` `0700` and both files `0600`, root's; **b** `openssl pkey -in
… -pubout` prints this file's public key, byte for byte; **c** `openssl pkeyutl -verify -rawin` verifies this file's
signature of a fixed message under the public file; **d** this file verifies its own signature and refuses it with one
bit changed. `exit=1` BLOCKED on FAIL.

**G-AUTH** (`auth_flow`, lines 1675 to 1718): **A1** the exchange trading — `trading_active` read at most 30 times 60 s
apart; **A2** `GET /api_keys` `200` listing this Key ID once, `key_type` `ed25519` or absent; **A3** `GET
/portfolio/balance` `200`, at least `0.01` on exchange shard `0`; **A4** `GET /portfolio/orders?status=resting` `200`
and empty. Printed beside them, deciding nothing: the key's name, type and scopes, **the location attestation's expiry**
— `absent`, or its instant and `past` or `future` — the usage tier and its buckets, the balance, its value and its
breakdown by shard, and the positions' count. `exit=1` BLOCKED on FAIL.

**G-RT** (`readings_of`, lines 1945 to 1952; `leg_reading`, lines 1144 to 1156; `rt_reading`, lines 1159 to 1166): **P**
placed — `201`, filled `0`, remaining `1`; **L** read back resting within 30 reads, a bid of `0.01` for one contract,
this client id, this market; **C** cancelled by its id — `200`, reduced by `1`; **G** read gone within 30 reads; the
leg's four as one check; **B** the balance back to its value before the first order; **F** no fill and **Q** no
position on the markets ordered — eight. **G-STOP**: P, L, **C** cancelled with every order — `204` — and G, four.
**G-SPORT** (`sport_reading`, lines 1169 to 1177): `ACCEPTED` where the S leg's four hold; `REFUSED` where Kalshi
answered its create with a `4xx`, printed in its words; `SKIPPED` where no market of class S was found within the bounds
— a page of the listing that does not read ends it, printed, and BLOCKS nothing; `OTHER` otherwise.

### 4.1 What the readings decide — K1 READY

**The Architect's rule, fixed before any of its data exists:** **K1 READY** where KH, G-SPEC, G-PLACE, G-KALSHI,
G-CLOCK, G-SSH, G-SWAP, G-LOG, G-KEYGEN, G-AUTH, G-RT and G-STOP read PASS — K2's TZ is written next (map §9 O2).
**K1 NOT READY** otherwise, each gate that did not read PASS named in the report's first line: the next TZ repairs what
it names — a host gate or a configuration by a TZ on this host, the order path by a TZ that reads Kalshi's words. **G-SPORT
decides nothing of K1**: it is the fact K2's TZ chooses its markets by (§1.7).

### 4.2 What a PASS establishes, and what it does not

**Established:** the host is the one B-ACCESS pinned, in Sweden as Polymarket reads its address, Kalshi's API answers
it, and its clock agrees with both venues; root logs in by key alone; its journal is bounded and its swap its own; a key
born on it, which OpenSSL reads as this file does, is registered in the Boss's account and taken by Kalshi; an order of
ours is placed from this address, read back, cancelled and read gone, at no cost, and every order of the account is
cancelled at once by the stop's path. **Not established:** that the favourite earns for our own fills — K2's measurement
against K0's (CANON PART II); that a sports market can be traded where G-SPORT reads anything but `ACCEPTED`, or for
longer than the attestation lasts; a shard other than `0`; the latency of an order; anything of Kalshi's terms beyond
what its API answered at the run's instant.

### 4.3 The stops — CANON hard rule 14

**This TZ starts no long-lived process and deploys no unit.** B-SSH's guard is a transient timer of at most 300 s,
stopped by C-SSH or run once by itself; `tz58-auth` and `tz58-roundtrip` are transient services that end with their run,
`--collect` removing them; §3.7 reads all three `inactive`. **No revert is authorized but B-SSH's own and B-SSH-UNDO,
the Boss's** (§0.7). **The orders' stops are in the run itself:** each order expires by itself 600 s after it is sent;
every order not read gone is cancelled by its id in the `finally`; G-STOP cancels every resting order of the account; and
**the key's stop is its deletion in the Boss's Kalshi account**, which this run never needs.

---

## 5. The instrument

`research/tz58-kalshi-host.py`, Appendix A, fixed by the Architect as this TZ's Validation and written byte for byte.
**The standard library alone**, and OpenSSL's command line in `keygen` and `selftest`; run on the capture host under
`/root/tz04a-env` — Python 3.12.3 — and on the Kalshi host under its system `/usr/bin/python3`, Python 3.12 (KH2). **It
loads no other instrument:** TZ-49's file, frozen for the live host it prepared, carries that host's constants and installs
its own hook when loaded; this file writes the Kalshi host's readings for this host, under TZ-49's rules. **Its hook**,
`policy` (lines 335 to 381), applied by `_audit` from module load: writes inside the work tree alone, inside `/etc/kalshi-bot`
in `keygen` and `keyid` alone, and into the forensic store by `reclaim`'s exclusive create alone; the private key opened
in `keygen`, `auth` and `roundtrip` alone; nothing of a capture's store or a unit's record or credentials opened or
listed; **IPv4 alone**; a lookup only of
a host the mode names; a process only where the mode's list names it. **Its code:** the TZ's constants
(lines 67 to 278); the hook (lines 280 to 395); helpers (lines 397 to 542); Ed25519 and PEM (lines 544 to 673); the network and
Kalshi's client (lines 675 to 783); the readings as pure functions (lines 785 to 1177); the capture host's modes
(lines 1179 to 1369); the Kalshi host's modes and flows (lines 1371 to 1979); the self-test and its stand-in of Kalshi
(lines 1981 to 2324); and `main` (lines 2336 to 2351). **Exits:** `0` every assert held; `1` a failed assert or a BLOCK, named;
`2` run with `-O`; `4` a reading's FAIL that BLOCKS nothing by itself — G-SPEC, G-SSH, G-SWAP, G-LOG, G-RT, G-STOP.

**Its self-test** (51 checks): RFC 8032 §7.1's tests 1 to 3, keys and signatures; a pre-sign text's signature
and both PEM files of the self-test's own key — its seed the SHA-256 of `btc-5m-twap TZ-58 selftest`, a test vector
written in this file and no account's — against `cryptography` 50.0.1's, written in as constants by the Architect;
verification refusing a change; OpenSSL reading this file's key and signature on the host itself; an SSH key's
fingerprint against GitHub's published one; every reading on literals — KH, G-SPEC, G-PLACE, G-KALSHI, the skew, G-CLOCK,
G-SSH, the methods, G-SWAP, G-LOG, the listening classes, IPv6, the masks and Kalshi's error envelope, NUMBER, the refs,
the floors' identities and the tick grid; the selection — class W ranked by the volume traded as a number, where text
would rank it otherwise, a maker fee excluded, class S in the listing's order, and none of a class within the bounds;
**five whole round trips against `FakeKalshi`** (lines 1984 to 2107) — an in-process stand-in of Kalshi's API that
verifies every signed request's Ed25519 signature, serves a category's series and a series' open markets, lists an order
two reads late and drops it two reads late, refuses a market with `403` in Kalshi's error envelope, and answers the
legacy endpoint `410`: the path PASS with the sports market refused and with it accepted; an order never read back,
FAIL; an order filled at once, FAIL; a create answered `500` after placing, found by its client id, cancelled, FAIL; and
the hook's six refusals — a socket of IPv6, a lookup in any family, a lookup of Kalshi's host in a mode that names
none, a write outside the work tree, a listing under a capture's store and the private key opened in a mode that does
not sign. **No request leaves the process in the self-test.**

---

## 6. Cost

At the populations' upper bounds (§10 C4), from the Architect's runs under Python 3.12.3 on 2026-11-28:

| step | requests | compute | at its bound |
|---|---|---|---|
| `selftest` | 0 | about 3 s on each host | its round trips' sleeps are the stand-in's clock, not the wall's |
| `fingerprint`, `number`, `refs`, `scratch` | git | under 1 s each — `fingerprint` 0.14 s in the Architect's session | 76 rows' files and the map, `20,024,415` bytes at `2a1c075` with this file's upload to come |
| `methods` | one `ssh` | under 1 s | 60 s by its bound |
| `host` | 0 | about 1 s | its 6 commands at 20 s each, 120 s |
| `venues` | 3 to 9 | about 1 s | three geoblock reads at two 10 s timeouts and two 30 s waits, 120 s; Kalshi's two endpoints three times with two waits, 180 s more; `timedatectl`, 20 s |
| `files`, `sshd`, `verify`, `keygen`, `keyid` | 0 | under 1 s each | `verify`'s 5 commands at 20 s, 100 s; `keygen`'s two of OpenSSL's, 40 s |
| B-SSH, B-CONFIGURE | 0 | under 10 s each | the guard 300 s |
| `auth`, twice | 6 to 35 each | under 2 s | 30 status reads 60 s apart while trading is paused, 1,740 s, then five reads |
| `roundtrip` | about 25 to 752, each `429` asked again at most three times | under 10 s, an Ed25519 signature `2.9` ms in the Architect's session and at most 314 of them | class W's 3 lists and 100 series' markets and class S's 5 pages and 300 series at `0.25` s, about 130 s with their answers — 106 of them took 27.6 s at the bounds (§1.6); three legs of 1 create, 30 reads, 1 cancel and 30 reads, and 30 more where a create's outcome is unknown, at most 270 s at 1 s a read; 32 balance reads at `1.1` s, 35 s; 30 status reads while paused, 1,740 s |
| `reclaim` | 0 | under 2 s | about `10,000,000` bytes |

**Waits, not compute:** B-ACCESS at most 120 minutes; C-SSH at most 30 minutes, or 120 after B-SSH's paste is handed
over; B-KEY at most 24 hours. **No check reaches `3,600` s of compute.**

---

## 7. Validation

Every check is an assert of the mode or the command named, quoted from its log.

| # | step | read | must print |
|---|---|---|---|
| **V1** | §0.2, §3.1 | `I0 fingerprint`, `I fingerprint` | `FINGERPRINT PASS: revision 2026-11-28-e; anchors 6 of 6, 4 re-derived; rows 76: frozen 73 of 73 equal, tracked 2, reported 1` |
| **V2** | §0.5, §3.1 | `number`, `refs` | `NUMBER PASS - 2 of 2`; the refs by kind; `refs/heads/tz-58-kalshi-host absent` before the push |
| **V3** | §0.1, §0.6 | the stage, the copy | one file `created` at §0.1's lines, bytes and SHA-256; the Kalshi host's copy at the same |
| **V4** | §3.1 | the branch | `--numstat` `2359 0`; the commit on `origin` the worktree's `HEAD` |
| **V5** | §0.3 | the host gate | H1 to H4, the memory and the disk gate, seven checks; the margin printed |
| **V6** | §0.6 | the access | `R true` `exit=0`, every read with its instant; the key's fingerprint; the alias's settings without its address; one `ED25519` key pinned, `FP`; `root`, `work tree exit=1`; the host's first label and locale |
| **V7** | §0.6, §3.4 | `host before`, `host after` | `KH PASS: 5 of 5`; `G-SPEC PASS: 2 of 2` |
| **V8** | §0.6 | `venues` | `G-PLACE PASS`, `G-KALSHI PASS`, `G-CLOCK PASS` and `VENUES PASS: 3 of 3`, each read's line, IPv6's state |
| **V9** | §3.2 | `selftest` on both hosts | `SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 6` |
| **V10** | §3.3 | `scratch`, B-RECLAIM-SCRATCH | the listing; `RECLAIM PASS` where it named any directory earlier, each `test -e` `exit=1` |
| **V11** | §0.7 | the methods, `files`, B-SSH, C-SSH, `sshd` | the methods before; five `FILE` lines at their SHA-256; `B-SSH exit=0`; the verdict that ended C-SSH's wait; `G-SSH on the Kalshi host PASS: 5 of 5` and `G-SSH K6 publickey alone, from outside: PASS` |
| **V12** | §3.4 | B-CONFIGURE, `verify` | `files exit=0`, `rsyslog exit=0`, `swap exit=0`, `B-CONFIGURE exit=0`; `G-SWAP PASS: 6 of 6`; `G-LOG PASS: 5 of 5` |
| **V13** | §3.5 | `keygen` | four `PASS` lines, the public key's three lines and its SHA-256, `G-KEYGEN PASS: 4 of 4` |
| **V14** | §3.5 | B-KEY, `keyid` | the handover's and the reply's instants; `KEY-ID <eight characters>... written to /etc/kalshi-bot/key-id, 0o600` |
| **V15** | §3.5 | `auth` | four `PASS` lines and `G-AUTH PASS: 4 of 4`; the key's facts, the attestation, the tier, the balance by shard, the positions |
| **V16** | §3.6 | `roundtrip`, `auth` after | `SELECT W`, `SELECT S`, both `MARKET` lines; every `ORDER`, `LISTED`, `CANCEL` and `ACCOUNT` line; `G-RT PASS: 8 of 8`; `G-STOP PASS: 4 of 4`; `G-SPORT` and its words; `RECORD FILE rt/record.json` and its SHA-256; the `auth` after, `A4 … PASS` |
| **V17** | §3.7 | the closing reads, the copy | three transient units `inactive`; `/etc/kalshi-bot` three files `600 root`; `scp exit=0`, `diff exit=0`; the capture host's units as at §0.3; contract §4.2's self-check: `0`, one path, nothing |
| **V18** | every mode | its last line | `PEAK <n> bytes`, under `48,000,000`; every floor's read with its instant — recorded, not asserted |
| **V19** | §9 | `reclaim`, B-RECLAIM-KH, B-RECLAIM-OWN | `RECLAIM PASS`; `/root/tz58-work` gone on both hosts, `exit=1` each; the worktrees; the forensic store's count |

---

## 8. The report

`CryptoReports/TZ-58-kalshi-host-report.md`, contract §8's sections in their order. **Its §4 Gate states §4.1's
decision — K1 READY, or K1 NOT READY and each gate that did not read PASS — in its first line**, then every gate of §4's
table with its count. **§2 Measurements** gives, beside §7's lines: **the host** — `host before` and `host after` whole,
side by side where they differ; **both venues' answers** — `41-venues.log` whole; **root by key alone** —
`08-methods.log`, `42-files.log`, `43-B-SSH.log`, `09-B-SSH-confirm.log` and `44-sshd.log` whole, who ran B-SSH and
when; **B-CONFIGURE's log whole and `verify`'s every line**; **the key** — `70-keygen.log` whole, the public key in
full, `35-key-handover.log`, `71-keyid.log`; **Kalshi's answers** — `72-auth.log` whole; **the round trip** —
`73-roundtrip.log` whole and `rt/record.json` whole, its SHA-256 beside it; then a table of the three legs: the market,
each status, the create's and the cancel's milliseconds, the reads until listed and until gone, the balance's reads;
**what K2 needs** (§1.7) in one table — the attestation's expiry, G-SPORT and Kalshi's words, the scopes, the balance by
shard and the lags; **the access** — `06-access.log` whole, the handover instants and who ran B-ACCESS; **the capture
host** — §0.3's and §3.7's reads and the margin; and **every free-space and `MemAvailable` read and every peak**.
**§6** names every departure, every refusal by the classifier with the block, its words and who ran it, and every block
run by the Boss with its instant. **The report prints no address of either host, no password, no private key, and of the
Key ID, an order's id and the user id their first eight characters alone.**

---

## 9. Reclaim — both hosts left clean (CANON hard rule 15)

**B-RECLAIM-KH**, after §3.7's copy read `diff exit=0` — or, after a BLOCK, after the copy where the host is reachable —
the Executor's first:

```
R 'rm -rf /root/tz58-work; test -e /root/tz58-work; echo "exit=$?"; ls -la /etc/kalshi-bot 2>&1 | tail -n 3'
```

It must print `exit=1`. **Its paste**, run by the Boss in a terminal on the Kalshi host: `rm -rf /root/tz58-work; test
-e /root/tz58-work; echo "exit=$?"`. Nothing of the host's work tree is kept there: its logs and record are on the capture
host byte for byte (§3.7), its copy of the instrument is the stage's by SHA-256, its `files/` are this file's
constants by their SHA-256, the three installed ones read by G-SSH, G-SWAP and G-LOG, and `keygen`'s two scratch files
are a fixed message and this file's signature of it, judged by OpenSSL in `70-keygen.log`. **Kept on the Kalshi host:** the
sshd drop-in, the journald and sysctl files, the swap's state, root's authorized key — the Executor's — and
**`/etc/kalshi-bot/` with its three files**: this TZ's deployment, K2's to use.

**What the capture host keeps:** `I reclaim /root/tz58-work` (lines 1322 to 1369) copies every regular file of
`/root/tz58-work` but the branch worktree's and the self-test's tree's — the logs, the Kalshi host's logs and record
under `kh/`, the stage's instrument — into `/root/btc-forensics/` as `tz58-work--<path with / as -->`, by exclusive
create, its hash verified; a name already there with the same hash is counted as held, and with another hash is a failed
assert; after each copy free space stays at or above `7,400,000,000` bytes or it BLOCKS (`RECLAIM_FLOOR`,
line 267). **No file of this run is held by a Release** (map §7 item 167). The worktree is not copied:
`reclaim` asserts that it holds no file but its `HEAD`'s and that its `HEAD` is its upstream's (`pristine`,
lines 1310 to 1315), so `git worktree remove` needs no `--force` (map §7 item 89). **No `reclaim`'s output is filtered**
(map §7 item 119).

**B-RECLAIM-OWN**, last, after B-RECLAIM-KH and with the report drafted. **Its output is written to no file; the report
quotes it verbatim from the session:**

```
(cd /root/tz58-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz58-work/wt/research/tz58-kalshi-host.py reclaim /root/tz58-work); echo "reclaim exit=$?"
cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz58-work/wt; echo "exit=$?"
rm -rf /root/tz58-work; echo "exit=$?"
test -e /root/tz58-work; echo "exit=$?"
git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list
find /root/btc-forensics -type f | wc -l
df -B1 --output=source,size,avail /var/lib/btc-recorder
```

`reclaim` must print `RECLAIM PASS` before the removals. **Its paste**, where the classifier refuses any line of it — the
removals reached only after `RECLAIM PASS`:

```
(cd /root/tz58-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz58-work/wt/research/tz58-kalshi-host.py reclaim /root/tz58-work) && cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz58-work/wt && rm -rf /root/tz58-work; test -e /root/tz58-work; echo "exit=$?"; git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list; find /root/btc-forensics -type f | wc -l
```

Where the Boss ran it, the Executor verifies it by its own reads — `test -e /root/tz58-work; echo "exit=$?"`, the
worktree list, the forensic store's count and `sha256sum /root/btc-forensics/tz58-work--*` against the report's hashes.
The branch `tz-58-kalshi-host` stays on `origin` and as a local ref. **Kept on the capture host:** the Executor's key, the
alias and the pinned host keys — the access, K2's — and the forensic store; nothing of any capture was touched.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it. Line
numbers are Appendix A's unless a file is named.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* `research/tz58-kalshi-host.py` on the branch `tz-58-kalshi-host` and its pull request, the report on `main` — §2 items 1 and 2. *Read:* this file by §0.1's script; `SYSTEM-MAP.md` and its table's 76 rows' files by `fingerprint`; the names under `CryptoTZ/` and `CryptoReports/` by `number`; the refs by `refs` and `ls-remote`; `research/tz33-reward-book-capture.py` and `research/tz49-live-host.py`, cited, read by no step of the run. *Remote:* the branch and its pull request — §2's remote objects; no Release. *Capture host, written:* `/root/tz58-work/**` — `logs`, `stage`, `wt`, the self-test's tree, made and removed by it, and `kh` with the Kalshi host's logs, its record and `remote.sha256`; `/root/.ssh/kalshi-host` and its `.pub`, the `Host kalshi-host` block of `/root/.ssh/config`, the pinned lines of `/root/.ssh/known_hosts`, the modes of `/root/.ssh` and of `/root/.ssh/config`; `/root/btc-forensics/` by exclusive create; the earlier session directories, removed — §2's capture host paragraph and §9. *Read:* `/proc`, `df`, `du`, `find`, `grep -c`, six units by `systemctl show`, `telemetry-watch.service` by `is-enabled`, the worktrees and the directory that holds the session's own; root's SSH files by `ssh`, `ssh -G` and `ssh-keygen`. *Kalshi host, written:* one line of `/root/.ssh/authorized_keys`; `/root/tz58-work/**` — `logs`, `files` with its five files, `rt/record.json`, `keygen`'s two scratch files and the self-test's tree, made and removed by it — removed by B-RECLAIM-KH; the sshd drop-in, the journald and sysctl files, the swap file's mode and owner or `/swapfile` and its `fstab` line, `/etc/kalshi-bot/` and its three files; the units §2's Kalshi host paragraph names and `vm.swappiness`. *Read:* `/proc`, `/etc/os-release`, `/etc/ssh/ssh_host_*_key.pub`, `/root/.ssh/authorized_keys`, `/etc/fstab`, `/proc/swaps`, `/sys/class/dmi/id/`, the journal by `journalctl`, `systemd-analyze cat-config`, `sshd -T`, `ss`, `apt-config`, `ufw status` and `timedatectl`. *Network:* §2 items 3 and 4. **Intersections found and resolved:** §0.3's and §3.7's `find`, `grep -c`, `df` and `du -sb` of the recorder's and the reward book's roots against item 2: item 2's named exemption; B-ACCESS's lines appended to `/root/.ssh/config` and `/root/.ssh/known_hosts`, files that also hold the live host's block and key, and its modes of `/root/.ssh` and of that file, against item 2's "no line of its access changed": named in §2's capture host paragraph, appended after those lines and leaving them as they are; `ssh`'s reads of those files against "its key not opened": `/root/.ssh/live-host` is named by no command, and `IdentitiesOnly yes` with the alias's own `IdentityFile` keeps `ssh` from offering any other key; `openssl pkey -in /etc/kalshi-bot/ed25519.key` in `keygen` against item 6's "no private key": named there, OpenSSL printing the public key alone; B-CONFIGURE's restart of journald and stop of rsyslog against item 5: named in §2's Kalshi host paragraph; the markets ordered on, a price and a size, against the reserved sets: named in item 6 — Kalshi's open markets, closing at least two hours after the run's instant, where CANON §1.8 reserves none of Kalshi's. **By content class:** an output carrying a price, a balance or an id — `72-auth.log`, `73-roundtrip.log`, `74-auth-after.log` and `rt/record.json` — under `/root/tz58-work/`, every id masked to eight characters; an address — written by no command, G-PLACE comparing Polymarket's `ip` with the connection's own in memory; a credential — the private key opened by `keygen`, `auth`, `roundtrip` and OpenSSL alone, its files read by §3.7's `stat` and `ls`, by mode, owner, size and type. **No other intersection.** |
| **C2** | origin of every expectation | **Quoted from a committed or published artifact:** V1's revision `2026-11-28-e` and `76`, `73`, `2`, `1` — map §0 of that revision, which ships with this file; §0.3's `/dev/vda2`, `31612203008` and `e3975b5…` — map §6, host identity; KH4's `vs-2348` and `SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw` — map §6, live host identity; `STREAM_FLOOR` `7,300,000,000` — `research/tz33-reward-book-capture.py` line 190 at `2a1c075`; `PEAK` `445,535,636` and `100,000,000` a slot — map §6, disk floors and caps; `1.199` — map §7 item 156; `JOURNAL_MAX_USE`, `JOURNAL_KEEP_FREE`, `USAGE_ID`, `SSHD_IN_FORCE` and `METHODS_ONLY` — equal to `research/tz49-live-host.py`'s lines 194, 209, 195, 190 and 193 at `2a1c075`; RFC 8032 §7.1's three tests — the RFC, and checked again by `cryptography` 50.0.1 on 2026-11-28, 3 of 3 public keys and signatures equal; GitHub's `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU` — GitHub's published fingerprint of its Ed25519 host key; G-SPEC's 1 GB and 25 GB — Vultr's pricing page; Kalshi's maintenance hours — its page Maintenance and Pauses. **Computed by an implementation independent of the one under test:** §0.1's lines, bytes and SHA-256 — `wc` and `sha256sum` over the bytes §0.1's script extracts from this file, the script run against it on 2026-11-28; the SHA-256 of the five texts `files` writes — coreutils `sha256sum` over each text read out of the file's syntax tree, 5 of 5 equal to its constant; the self-test key's two PEM files and its signature — `cryptography` 50.0.1 when written, and OpenSSL 3.0.13 on 2026-11-28: `openssl pkey -text` reads the seed `9d97e858…`, the SHA-256 of `btc-5m-twap TZ-58 selftest`, `-pubout` prints the public PEM, and `pkeyutl -sign -rawin` prints the signature `d3941947…052ae00b` byte for byte; `51` checks — a tracer counting `ok`'s calls outside the self-test's own counter. **Integer arithmetic on constants:** `CAPTURE_FLOOR` `7,300,000,000 + 445,535,636 + 50,000,000 = 7,795,535,636`, `KH_FLOOR` `2,147,483,648 + 1,073,741,824 + 100,000,000 = 3,321,225,472` and `MEM_FLOOR` `2 × ⌈48,000,000 × 1.199⌉ = 115,104,000`, asserted by the self-test at line 2236; `RECLAIM_FLOOR`, `STREAM_FLOOR + 100,000,000`, written as that sum at line 267; G-LOG's `536,870,912 = 512 × 1,048,576` and `2,147,483,648 = 2 × 1,073,741,824`. **The Architect's constants, fixed before any data:** `PEAK_BOUND` `48,000,000`, above every peak §0.4 lists; G-SPEC's `900,000,000` and `20,000,000,000`; G-CLOCK's 3 s; `SE`; `BID_MIN` `0.10`; the order's `0.0100`, `1` and `600` s; `READS` and `TRADING_READS` `30`; `W_SERIES_MAX` `100`, `LIST_PAGES_MAX` `5` and `SERIES_MAX` `300`. **Measured by the Architect, not expectations:** §0.4's peaks, §1.6's selection runs and §6's times, asserted by nothing; V18 records the hosts' peaks. **No expectation depends on a quantity this TZ measures:** G-RT's balance is compared with its own value before the first order, each skew with a bound and each count of reads with a bound. |
| **C3** | shape of every diff | `research/tz58-kalshi-host.py` is new: `main`'s tree at `2a1c075` holds no path under `research/` that begins `tz58`, so no committed line is replaced. No other file of the repository changes; the report is new. |
| **C4** | cost of every check | §6, at the populations' upper bounds: `selftest` `2.0` s in the Architect's session, about 3 s on a host's one processor, no request; `fingerprint` `0.14` s over the 76 rows' files and the map, `20,024,415` bytes at `2a1c075`; `number`, `refs` and `scratch` under 1 s; `reclaim` under 2 s over about `10,000,000` bytes; `host` about 1 s, at most 120 s by its 6 commands' 20 s each; `venues` about 1 s, at most 320 s by its tries and waits; `files`, `sshd`, `verify`, `keygen` and `keyid` under 1 s, `verify` at most 100 s and `keygen` 40 s by their commands' bounds; `methods` at most 60 s; `auth` under 2 s of compute, at most 1,740 s waiting for trading, twice; `roundtrip` under 10 s of compute — an Ed25519 signature `2.9` ms in the Architect's session, at most 314 of them — and at most 752 requests, each `429` asked again at most three times: 438 anonymous at `0.25` s, about 130 s with their answers, the Architect's 106 at both selections' bounds taking 27.6 s; 314 signed; at most 1,740 s waiting for trading, 270 s of reads 1 s apart and 35 s of balance reads — about 2,200 s at every bound. **The fail-fast bounds, each derived where its step is written:** B-ACCESS 120 minutes and C-SSH 30, or 120 after B-SSH's paste is handed over (§0.6, §0.7); B-SSH's guard 300 s; the Key ID 24 hours (§3.5); `auth`'s wait 40 minutes — 29 waits of 60 s and its reads — and `roundtrip`'s 60 minutes — the same wait and its requests above (§3.5, §3.6). **No check reaches `3,600` s of compute**; the wall clock is the handovers and the venue's waits. |
| **C5** | every count | **Each re-derived from the set it counts:** `51` checks — `ok`'s calls in the self-test, by the tracer; `6` refusals — the six entries of the hook's loop in the self-test; `76` rows, `73` `frozen`, `2` `tracked`, `1` `reported` — map §0's table at revision `2026-11-28-e` and `MAP_ROWS`; `5` `FILE` lines — `mode_files`' five texts, lines 1534 to 1536; `3` files in `/etc/kalshi-bot` — `KEYFILE`, `PUBFILE` and `IDFILE`; `3` transient units — the guard's timer, `tz58-auth` and `tz58-roundtrip`; `13` gates in §4's table and `12` in §4.1's rule, all but G-SPORT; KH `5`; G-SPEC `2`; G-SSH `6` — K1, `SSHD_IN_FORCE`'s four and K6; G-SWAP `6`; G-LOG `5`; G-KEYGEN `4`; G-AUTH `4`; G-RT `8` — the leg's four, their sum, B, F and Q; G-STOP `4`; `VENUES` `3`; `NUMBER` `2`; V5's `7` — H1, H2's two, H3, H4, the memory and the disk gate; `3` categories of class W — `W_CATEGORIES`; `3` orders at most — the three legs; `752` requests at most in `roundtrip` — `438` anonymous, `30 + 3 + 100 + 5 + 300`, and `314` signed, `1 + 3 + 270 + 5 + 1 + 32 + 1 + 1`, its `270` the three legs' 90 reads each — listed, gone and an unknown create's — and its `5` two cancels by id and three in the `finally`; `19` V-rows; `8` prohibitions and `2` repository paths in §2; `6` abbreviations in §0.0; `35` §7 items, `21` §6 rows and `3` §9 rows in the header; B-SSH's `35` lines and `1,769` bytes and B-CONFIGURE's `58` lines and `2,317` bytes — their texts' newlines and bytes. |
| **C6** | every population | **Each statistic and its population:** KH — the Kalshi host's own reads at `host before` and at `host after`; G-SPEC — its `MemTotal` and its root file system's size at the same reads; G-PLACE — Polymarket's geoblock answers to the host's IPv4 address, at most three; G-KALSHI — Kalshi's two public answers, at most three reads each; G-CLOCK — the host's NTP state and the skews against those answers' `Date` headers; G-SSH — sshd's effective configuration on the host after B-SSH, and the methods it offers the capture host; G-SWAP and G-LOG — the host after B-CONFIGURE; G-KEYGEN — the one key `keygen` made; G-AUTH — Kalshi's signed answers to that key at `auth`'s instant; G-RT — the W leg, and the account's balance, fills and positions on the markets ordered; G-STOP — the stop's leg; G-SPORT — the S leg; the selection's counts — Kalshi's lists of series and open markets of class W and the listing's pages of class S, at `roundtrip`'s instant; the peaks — each mode's process; the floors — each read at a mode's start; the margin — §0.3's `avail` and the reward book's stream files at that read. |
| **C7** | every signature and every behaviour | **Committed, read at `2a1c075`:** `research/tz33-reward-book-capture.py` line 190, `STREAM_FLOOR = 7300000000    # free bytes below which no stream opens for a slot`; `research/tz49-live-host.py` line 328, `sys.addaudithook(_audit)` at module level — the hook §5 says it installs when loaded — and its constants at lines 190, 193, 194, 195 and 209, equal to this file's. **Appendix A's own, by its syntax tree:** `policy` 335–381 — an `AF_INET` socket alone at line 339, a lookup in `AF_INET` alone at 343 and of a host the mode names at 345, a connection only to an address it resolved at 349, a process of `EXECS` alone at 355, a listing under `PROTECTED` refused at 359 and an open there at 375, the private key outside `SIGNING` at 377, a write outside `_write_ok` at 379; `_write_ok` 327–332 — the work tree at 328, the key's directory in `keygen` and `keyid` at 330, the forensic store by exclusive create in `reclaim` at 332; `_audit` 384–392, installed at 395; `floors` 453–466 — five reads at 456, the BLOCK at 461; `mask` 527–530, eight characters at 530; `said` 533–542 — UUIDs at 534 and 541, long hexadecimal strings at 542; `ed_sign` 619–625; `ed_verify` 628–637; `pre_sign` 670–673, the query dropped at 673; `resolve4` 678–683, `AF_INET` at 679 and 680; `Conn4` 686–701; `Kalshi` 740–783 — `GAP_S` at 751 and 752, `BALANCE_GAP_S` at 755 and 756, a transport error read as status `0` at 779, a `429` asked again at 780; `kh_gate` 840–847 — the capture host's paths at 844, the live host's label and key at 845; `spec_reading` 850–853, its two thresholds at 851; `geo_fields` 856–862; `geo_reading` 865–875, `SE` at 875; `kalshi_public_reading` 878–887; `date_skew` 890–899; `clock_reading` 902–906, 3 s at 904 and 905; `ssh_reading` 918–923 over `SSHD_IN_FORCE`, lines 256 and 257; `swap_reading` 945–956, `vm.swappiness` at 954; `log_reading` 993–1006, `MAX_USE` and `DISK_KEEP_FREE` at 1001 and 1002; `v6_state` 1009–1016; `market_ok` 1066–1073 — shard `0` at 1070, the bid, the ask and the close at 1072; `series_class` 1076–1083, the fee type at 1079; `ranked_w` 1086–1091, the volume as a number at 1091; `select_w` 1094–1111 — its bound at 1104, the first market that qualifies at 1110; `select_s` 1114–1134 — its bound at 1128, class S at 1132; `listed_ok` 1137–1141; `leg_reading` 1144–1156; `rt_reading` 1159–1166; `sport_reading` 1169–1177; `mode_fingerprint` 1182–1211, a `frozen` row asserted at 1202; `number_reading` 788–791 and `mode_number` 1214–1222; `mode_refs` 1225–1236; `mode_methods` 1239–1258 — no key offered and no prompt answered at 1245 to 1247, 60 s at 1247, K6 at 1257, exit 4 at 1258; `mode_scratch` 1286–1299, live at 1298; `pristine` 1310–1315; `mode_reclaim` 1322–1369 — the floor at 1358, `RECLAIM PASS` at 1367; `mode_host` 1395–1470, exit 4 at 1470; `geo_read` 1473–1490, three tries at 1474, 1476 and 1488; `mode_venues` 1493–1527, the BLOCK at 1525; `mode_files` 1530–1544, each file's SHA-256 asserted at 1538 and 1541; `mode_sshd` 1547–1557, exit 4 at 1557; `mode_verify` 1560–1588, exit 4 at 1588; `openssl_reading` 1591–1606 — `pkey -pubout` at 1594, `pkeyutl -verify -rawin` at 1603; `mode_keygen` 1609–1640 — no key over another at 1612, the kernel's 32 bytes at 1615, the BLOCK at 1639; `mode_keyid` 1643–1650 — a UUID at 1645, no Key ID over another at 1647; `wait_trading` 1662–1672, `trading_active` at 1666; `auth_flow` 1675–1718, A2 to A4 at 1715 to 1717; `mode_auth` 1721–1733, the BLOCK at 1732; `order_body` 1736–1739, post-only at 1738; `wait_listed` 1752–1762, 1 s apart at 1761; `leg` 1765–1793 — the client id at 1768, an unknown outcome at 1776, looked up by its client id at 1778; `cancel` 1796–1809 — by id with `market_ticker` at 1798, every order at 1801; `listing` 1812–1829, a page that does not read ending it at 1824; `series_lister` 1839–1846, BLOCKED at 1843; `markets_reader` 1849–1855; `roundtrip_flow` 1863–1942 — no resting order asserted at 1869, the two selections at 1873 and 1875, BLOCKED without class W at 1890, the balance back at 1919, the `finally` at 1933 and its cancel by id at 1937; `readings_of` 1945–1952; `mode_roundtrip` 1955–1979 — the record written once at 1965, exit 4 at 1979; `FakeKalshi` 1984–2107; `mode_selftest` 2110–2324; `main` 2336–2351, the work tree asserted at 2342; `-O` refused at line 61. **Each behaviour §1, §3 and §5 attribute to Appendix A is pinned by a self-test check** or a reading's literals; **the venue's behaviours** — the V2 bodies, the cancels, the shards, the scopes, the attestation's field and the series and markets queries — are Kalshi's OpenAPI 3.38.0 and its documentation, read 2026-11-28 (map §6, Kalshi's Trade API), the legacy `410`, an unregistered key's `401` and the two selections measured from the Architect's session. |
| **C8** | every cross-reference | **This file:** §0.0 to §0.7, §1.1 to §1.8, §2 items 1 to 8, §3.1 to §3.7, §4 and §4.1 to §4.3, §5, §6, §7's V1 to V19, §8, §9 and §10 — each reference resolved to the heading or item it names. **CANON `2026-11-28-a`:** PART II's K track — K1's question and work, quoted character for character from its row, and its decision points; PART III's hard rules 2, 5, 14, 15, 16 and 17, and its canonical locations' row of Kalshi's bot, whose "typed or placed by him" §1.5 names and map §9 O1 schedules for revision; PART IV — a fill and a position read again until they agree, IPv4 alone, Python 3.12; PART VI's sixth rule, a read against the venue's lag; §1.8's sets read and reserved. **The map, revision `2026-11-28-e`:** §0 with its note, §1's files and refs, §3's units and trees, the 21 §6 rows and the 35 §7 items the header names — each read in full, its disposition included — every item the body cites among them and item 174 cited by the header alone; §9's O1, O2 and O4; revision `2026-11-28-d`'s O1, on `main`, quoted character for character in §1.5's heading. **The contract:** §1 steps 1 to 4, §4.2's self-check, §5 and §8's sections. **TZ-49:** its B-SSH, C-SSH, B-SSH's paste and B-CONFIGURE, adapted under this TZ's names. **Kalshi's documentation, read 2026-11-28:** API Keys — "Create New API Key", a public key of the member's own pasted, its private key never leaving his system; Maintenance and Pauses — a trading pause every Thursday 3:00 to 5:00 AM ET; Order Errors — a `post_only` order that would cross refused, `insufficient_balance` by shard; the changelog of 2026-08-16 and 2026-09-24. **Vultr's pricing page:** the plan's 1 GB of memory and 25 GB of storage for `5` USD. **The Boss's words:** none is quoted; his question of 2026-11-28 on the control panel is answered in §1.8 item 5. |

---

## Appendix A — `research/tz58-kalshi-host.py`, byte for byte

Extracted by §0.1's script; the block's content is the file.

```python file=research/tz58-kalshi-host.py
#!/usr/bin/env python3
"""TZ-58 - K1, the Kalshi host: the Vultr server in Stockholm reached from the capture host over SSH, root by key
alone under a guard, its journal bounded and its swap its own; Polymarket's and Kalshi's answers read from its address
over IPv4 alone before any key exists; an Ed25519 key born on the host, whose private half never leaves it, registered
by the Boss in his Kalshi account; Kalshi's authenticated reads; and one order's round trip at no cost - one contract
bid at 0.01, post-only, far under the market's best bid, read back and cancelled - beside a sports market's probe and
the stop's own path, every resting order of the account cancelled at once.

On the capture host, from /root/tz58-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-58, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    methods LABEL     the authentication methods the Kalshi host's sshd offers root, read from outside, before or
                      after B-SSH; after it G-SSH's K6, exit 4 on FAIL
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   section 9: the work tree's files into the forensic store; an earlier session's directory checked
On the Kalshi host, from /root/tz58-work, under its system python3:
    host LABEL FP     the host's facts, KH1 to KH5 and G-SPEC, before or after B-CONFIGURE; FP the ED25519 key the
                      capture host pinned under the alias; exit 1 BLOCKED on KH, 4 on G-SPEC's FAIL
    venues            G-PLACE, G-KALSHI and G-CLOCK, anonymously; exit 1 BLOCKED on any of them FAIL
    files             B-SSH's and B-CONFIGURE's files and both scripts into files/, from this file's constants
    sshd              G-SSH's K1 to K5 after B-SSH; exit 4 on FAIL
    verify            G-SWAP and G-LOG after B-CONFIGURE; exit 4 on FAIL
    keygen            G-KEYGEN: the Ed25519 key born in /etc/kalshi-bot, its public half printed, OpenSSL's reading of
                      both halves; exit 1 BLOCKED on FAIL
    keyid ID          the Key ID Kalshi gave the public half, into /etc/kalshi-bot/key-id
    auth              G-AUTH: Kalshi's authenticated reads; exit 1 BLOCKED on FAIL
    roundtrip         G-RT, G-SPORT and G-STOP; exit 4 where G-RT or G-STOP reads FAIL
On either host:
    selftest          every rule of this file on literals, temporary trees and an in-process stand-in of Kalshi

IPv4 alone, in this process: every socket it opens is AF_INET, every name is resolved in AF_INET alone, and its audit
hook refuses an AF_INET6 socket and a lookup in any other family; it refuses as well every open and listing under a
capture's store or a unit's record or credentials. No mode prints an address of either host, the private
key, or more of the Key ID, an order's id or the account's user id than their first eight characters. Every order is
one contract, a bid of 0.01 on a market whose best bid is at least 0.10, post-only, good till cancelled and expiring by
itself 600 s after it is sent. The standard library alone, and OpenSSL's command line in keygen and selftest.

Written for CryptoTZ/TZ-58-kalshi-host.md. The TZ is the specification.
"""

import base64
import datetime
import email.utils
import gzip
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
import urllib.parse
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz58: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz58-kalshi-host.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-11-28-e"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 73, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-58-"
OWN_TZ = "CryptoTZ/TZ-58-kalshi-host.md"
BRANCH = "tz-58-kalshi-host"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz58-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
FILES = WORK + "/files"
RT_DIR = WORK + "/rt"
FORENSICS = "/root/btc-forensics"
KEYDIR = "/etc/kalshi-bot"
KEYFILE = KEYDIR + "/ed25519.key"
PUBFILE = KEYDIR + "/ed25519.pub"
IDFILE = KEYDIR + "/key-id"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/l1-bot", "/etc/l1-bot")
LIVE_HOSTNAME = "vs-2348"                  # the live host in Sofia, by its host name's first label (map section 6)
LIVE_HOST_KEY = ("ssh-ed25519", "SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw")
ALIAS = "kalshi-host"                       # root's ~/.ssh/config alias on the capture host; it alone holds the address
HOST_KEY_DIR = "/etc/ssh"
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
HEX_LONG = re.compile(r"(?:0x)?[0-9a-fA-F]{16,}")

UA = "btc-5m-twap-tz58"
GEO_HOST, GEO_PATH = "polymarket.com", "/api/geoblock"
K_HOST = "external-api.kalshi.com"          # Kalshi's recommended production host (its api_environments page)
K_PREFIX = "/trade-api/v2"
TIMEOUT_S, READ_MAX, BODY_MAX = 10, 16777216, 67108864
TRIES, TRY_GAP_S = 3, 30
PLACE_COUNTRY = "SE"                         # the place decided for K's bot (map section 7 item 207)
CLOCK_SKEW_MAX_S = 3
SPEC_MEM_MIN = 900000000                     # G-SPEC: nine tenths of the 1 GB sold
SPEC_DISK_MIN = 20000000000                  # ... and four fifths of the 25 GB

GAP_S, BALANCE_GAP_S = 0.25, 1.1             # at most 4 requests a second; the balance's own bucket, 1 a second
READS, READ_GAP_S = 30, 1.0                  # an order read back, or read gone: at most 30 reads 1 s apart
TRADING_READS, TRADING_WAIT_S = 30, 60
RETRY_429, RETRY_WAIT_S = 3, 2.0
LIST_PAGES_MAX, LIST_LIMIT, SERIES_MAX = 5, 1000, 300   # class S: the listing's pages, and the series read
W_SERIES_MAX = 100                           # class W: the series whose open markets are read, at most
CLOSE_MIN_S, CLOSE_MAX_S = 7200, 259200      # markets closing from 2 h on; class S's listing to 3 days ahead
BID_MIN = Fr(1, 10)
ORDER_PRICE, ORDER_COUNT, ORDER_TTL_S = "0.0100", "1", 600
W_CATEGORIES = ("Climate and Weather", "Economics", "Financials")
S_CATEGORY = "Sports"
FEE_TYPE = "quadratic"                       # no maker fee: a fill of the order would cost 0.01 and no fee
KEY_NAME = "k1-stockholm"

SWAPPINESS = 10
SWAP_NEW, SWAP_NEW_BYTES = "/swapfile", 1073741824
JOURNALD_DROPIN = "/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf"
SYSCTL_DROPIN = "/etc/sysctl.d/zz-btc-5m-twap-swap.conf"
SSHD_DROPIN = "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"
JOURNALD_TEXT = ("# btc-5m-twap, TZ-58: the Kalshi host's system journal, bounded. Installed byte for byte as\n"
                 "# /etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf from research/tz58-kalshi-host.py;\n"
                 "# named to sort after every other drop-in, so its values win. Sizes in units of 1,024 bytes.\n"
                 "[Journal]\n"
                 "Storage=persistent\n"
                 "SystemMaxUse=512M\n"
                 "SystemKeepFree=2G\n"
                 "SystemMaxFileSize=64M\n"
                 "RuntimeMaxUse=64M\n"
                 "ForwardToSyslog=no\n")
SYSCTL_TEXT = ("# btc-5m-twap, TZ-58: the Kalshi host swaps only under memory pressure. Installed byte for byte as\n"
               "# /etc/sysctl.d/zz-btc-5m-twap-swap.conf from research/tz58-kalshi-host.py; named to sort last.\n"
               "vm.swappiness = 10\n")
SSHD_TEXT = ("# btc-5m-twap, TZ-58: root by key alone on the Kalshi host. Installed byte for byte as\n"
             "# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz58-kalshi-host.py; named to sort\n"
             "# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n"
             "PasswordAuthentication no\n"
             "KbdInteractiveAuthentication no\n"
             "PermitRootLogin prohibit-password\n")
JOURNALD_SHA256 = "ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97"
SYSCTL_SHA256 = "fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37"
SSHD_SHA256 = "2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9"
BSSH_TEXT = r"""# B-SSH, TZ-58 section 0.7: root by key alone on the Kalshi host, under a guard.
# Written by research/tz58-kalshi-host.py files; run on the Kalshi host as bash /root/tz58-work/files/b-ssh.sh.
# Every step is gated on the one before it.
cd /root/tz58-work || exit 1
{
  date -u +%FT%T.%NZ
  D=/etc/ssh/sshd_config.d/00-btc-5m-twap.conf
  ls -la /etc/ssh/sshd_config.d
  grep -nE '^[[:space:]]*(Include|PermitRootLogin|PasswordAuthentication|KbdInteractiveAuthentication)[[:space:]]' \
    /etc/ssh/sshd_config
  test ! -e "$D" &&
    printf '%s  %s\n' 2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9 files/sshd.conf |
      sha256sum -c --strict - &&
    systemd-run --quiet --collect --unit=tz58-ssh-revert --on-active=300 --timer-property=AccuracySec=1s \
      /bin/sh -c "rm -f $D; systemctl reload ssh.service" &&
    echo "guard armed: 300 s from now the drop-in is removed and sshd reloaded, unless a new connection stops it" &&
    install -m 0644 files/sshd.conf "$D" &&
    sshd -t &&
    { ! systemctl is-active --quiet ssh.service || systemctl reload ssh.service; } &&
    sshd -T > sshd-T.txt &&
    grep -E '^(port|permitrootlogin|pubkeyauthentication|passwordauthentication|kbdinteractiveauthentication) ' \
      sshd-T.txt &&
    grep -qx 'passwordauthentication no' sshd-T.txt &&
    grep -qx 'kbdinteractiveauthentication no' sshd-T.txt &&
    grep -qx 'pubkeyauthentication yes' sshd-T.txt
  r=$?
  if [ "$r" != 0 ] && systemctl is-active --quiet tz58-ssh-revert.timer; then
    rm -f "$D"
    systemctl reload ssh.service
    systemctl stop tz58-ssh-revert.timer
    echo "reverted at once: the drop-in removed, sshd reloaded, the guard stopped"
  fi
  echo "B-SSH exit=$r"
} >> logs/43-B-SSH.log 2>&1
tail -n 30 logs/43-B-SSH.log
"""
BCONF_TEXT = r"""# B-CONFIGURE, TZ-58 section 3.4: the journal bounded, rsyslog off, the host's own swap, swappiness 10.
# Written by research/tz58-kalshi-host.py files; run on the Kalshi host: bash /root/tz58-work/files/b-configure.sh.
# Every step is gated on the one before it; what the host carries is printed before anything is added.
cd /root/tz58-work || exit 1
{
  date -u +%FT%T.%NZ
  J=/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf
  C=/etc/sysctl.d/zz-btc-5m-twap-swap.conf
  ls -la /etc/systemd/journald.conf.d /etc/sysctl.d 2>&1
  cat /proc/swaps
  grep -nE '^[[:space:]]*[^#[:space:]]+[[:space:]]+[^[:space:]]+[[:space:]]+swap[[:space:]]' /etc/fstab
  { printf '%s  %s\n' ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97 files/journald.conf
    printf '%s  %s\n' fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37 files/sysctl.conf
  } | sha256sum -c --strict - &&
    test ! -e "$J" && test ! -e "$C" &&
    install -d -m 0755 /etc/systemd/journald.conf.d &&
    install -m 0644 files/journald.conf "$J" &&
    install -m 0644 files/sysctl.conf "$C" &&
    systemctl restart systemd-journald.service &&
    sysctl -p "$C"
  r1=$?
  echo "files exit=$r1"
  r2=1
  if [ "$r1" = 0 ]; then
    if [ "$(systemctl show -p LoadState --value rsyslog.service)" = loaded ]; then
      systemctl disable --now rsyslog.service && systemctl stop syslog.socket
      r2=$?
    else
      echo "rsyslog not installed"
      r2=0
    fi
  fi
  echo "rsyslog exit=$r2"
  r3=1
  if [ "$r2" = 0 ]; then
    n=$(awk 'NR > 1' /proc/swaps | wc -l)
    if [ "$n" -ge 1 ]; then
      r3=0
      for f in $(awk 'NR > 1 && $2 == "file" {print $1}' /proc/swaps); do
        ls -l "$f"
        { [ "$(stat -c %a:%u "$f")" = 600:0 ] || { chown root:root "$f" && chmod 0600 "$f"; }; } || r3=1
        ls -l "$f"
      done
      echo "swap adopted: $n active"
    else
      test ! -e /swapfile &&
        fallocate -l 1073741824 /swapfile && chmod 0600 /swapfile && mkswap /swapfile && swapon /swapfile &&
        printf '/swapfile none swap sw 0 0\n' >> /etc/fstab && ls -l /swapfile
      r3=$?
      echo "swap made: /swapfile"
    fi
    cat /proc/swaps
  fi
  echo "swap exit=$r3"
  [ "$r1$r2$r3" = 000 ]
  echo "B-CONFIGURE exit=$?"
} >> logs/60-B-CONFIGURE.log 2>&1
tail -n 40 logs/60-B-CONFIGURE.log
"""
BSSH_SHA256 = "1fd890f1b1fd1043379dcae85825e639c8f8cd9526dc4d32b6d23b985c6907fb"
BCONF_SHA256 = "ccf95200cab74590ef95a50abaffe734c294ae27d7148ccf377c73d5e0446c12"
SSHD_IN_FORCE = (("passwordauthentication", "no"), ("kbdinteractiveauthentication", "no"),
                 ("permitrootlogin", "without-password"), ("pubkeyauthentication", "yes"))
#   sshd -T prints prohibit-password as without-password: the first name OpenSSH 9.6's table holds for the value
METHODS_ONLY = ["publickey"]
JOURNAL_MAX_USE = 536870912                 # SystemMaxUse=512M, as journald's own MAX_USE field carries it
JOURNAL_KEEP_FREE = 2147483648              # SystemKeepFree=2G, DISK_KEEP_FREE
USAGE_ID = "ec387f577b844b8fa948f33cad9a75e6"   # journald's usage message, SD_MESSAGE_JOURNAL_USAGE in systemd 255

STREAM_FLOOR = 7300000000    # research/tz33-reward-book-capture.py line 190
PEAK = 445535636             # fourteen slots of 31,823,974 bytes (TZ-46; map section 6)
CAPTURE_FLOOR = STREAM_FLOOR + PEAK + 50000000                     # 7,795,535,636 bytes available on /var/lib
RECLAIM_FLOOR = STREAM_FLOOR + 100000000
KH_WORK_MAX = 100000000
KH_FLOOR = JOURNAL_KEEP_FREE + SWAP_NEW_BYTES + KH_WORK_MAX        # 3,321,225,472 bytes available on /
PEAK_BOUND = 48000000        # bytes: above every peak of this file's modes in the Architect's runs (TZ-58 section 0.4)
MEM_FLOOR = 115104000        # MemAvailable at a mode's start: 2 x ceil(PEAK_BOUND x 1.199)
MEM_READS, MEM_WAIT_S = 5, 60
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}
SETTING_RE = re.compile(r"([A-Za-z]+)=(.*)")
HEADER_RE = re.compile(r"# (/[^ ]+)")
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_-]+)")
RTF_UP, RTF_REJECT = 0x0001, 0x0200

# ---- the audit hook: TZ-58 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
RESOLVED = set()
COUNTS = {"lookups": 0, "requests": 0}
NET = {"venues": (GEO_HOST, K_HOST), "auth": (K_HOST,), "roundtrip": (K_HOST,)}
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "methods": ("ssh",),
         "host": ("systemctl", "timedatectl", "sshd", "systemd-analyze", "ss", "apt-config", "ufw"),
         "venues": ("timedatectl",), "sshd": ("sshd",), "verify": ("systemctl", "systemd-analyze", "journalctl"),
         "keygen": ("openssl",), "selftest": ("openssl",)}
SIGNING = ("keygen", "auth", "roundtrip")
KEY_WRITERS = ("keygen", "keyid")
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
LISTINGS = ("os.listdir", "os.scandir")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen") + CHANGE_EVENTS \
    + LISTINGS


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


def _write_ok(mode, p, exclusive):
    if _under(p, WORK):
        return True
    if mode in KEY_WRITERS and _under(p, KEYDIR):
        return True
    return mode == "reclaim" and _under(p, FORENSICS) and exclusive


def policy(mode, event, args):
    """None where TZ-58 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        return None if fam == socket.AF_INET else "a socket of family %r" % (fam,)
    if event == "socket.getaddrinfo":
        host, fam = args[0], (args[2] if len(args) > 2 else None)
        host = host.decode("ascii", "replace") if isinstance(host, bytes) else host
        if fam != socket.AF_INET:
            return "a lookup in family %r" % (fam,)
        return None if host in NET.get(mode, ()) else "a lookup of %r in mode %s" % (host, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        ip = addr[0] if isinstance(addr, tuple) and addr else addr
        if isinstance(ip, str) and IPV4.fullmatch(ip) and ip in RESOLVED:
            return None
        return "a connection to an address this process did not resolve from an allowed name"
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in LISTINGS:
        p = _path(args[0]) if args else None
        if p is not None and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or a unit's own tree"
        return None
    if event in CHANGE_EVENTS:
        paths = [_path(a) for a in args[:2] if isinstance(a, (str, bytes))]
        if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                     "shutil.rmtree"):
            paths = paths[:1]
        for p in paths:
            if p is not None and not _write_ok(mode, p, False):
                return "%s of %s" % (event, p)
        return None
    if event == "open":
        p = _path(args[0]) if args else None
        if p is None:
            return None
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or a unit's own tree"
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        if p == KEYFILE and mode not in SIGNING:
            return "the private key opened in mode %s" % mode
        if _writing(wmode, flags) and not _write_ok(mode, p, _exclusive(wmode, flags)):
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED:
        return
    if event == "socket.getaddrinfo":
        COUNTS["lookups"] += 1
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0]) if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- small helpers --------------------------------------------------------------------------------------------------


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def utc(t):
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def record(kind, obj):
    out("RECORD %s %s" % (kind, json.dumps(obj, sort_keys=True, separators=(",", ":"))))


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 20):
    h, n = hashlib.sha256(), 0
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def read_text(path, default=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return default


def meminfo(text):
    """The fields of /proc/meminfo in bytes. Pure."""
    found = {}
    for line in text.split("\n"):
        f = line.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            found[f[0][:-1]] = int(f[1]) * (1024 if len(f) > 2 and f[2] == "kB" else 1)
    return found


def mem_available():
    return meminfo(read_text("/proc/meminfo", ""))["MemAvailable"]


def fs_bytes(path):
    st = os.statvfs(path)
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def floors(disk, disk_floor, read=mem_available, sleep=time.sleep, statf=fs_bytes):
    """At a mode's start: MemAvailable read up to five times 60 s apart, the first at or above MEM_FLOOR passing;
    the available bytes of `disk` at or above disk_floor."""
    for k in range(1, MEM_READS + 1):
        m = read()
        out("MemAvailable read %d: %d bytes, floor %d" % (k, m, MEM_FLOOR))
        if m >= MEM_FLOOR:
            break
        assert k < MEM_READS, "BLOCKED: MemAvailable below %d at %d reads" % (MEM_FLOOR, MEM_READS)
        sleep(MEM_WAIT_S)
    avail = statf(disk)[1]
    out("available on %s: %d bytes, floor %d" % (disk, avail, disk_floor))
    assert avail >= disk_floor, "BLOCKED: %d bytes available on %s, below %d" % (avail, disk, disk_floor)
    return avail


def run(argv, timeout=20, stdin=None):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, input=stdin,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def try_run(argv, timeout=20):
    """run, with (None, "", the error) where the command is not installed."""
    try:
        return run(argv, timeout)
    except FileNotFoundError as exc:
        return None, "", str(exc)


def show(unit, props):
    args = ["systemctl", "show", unit]
    for p in props:
        args += ["-p", p]
    rc, so, se = run(args)
    assert rc == 0, "systemctl show %s: %s" % (unit, se.strip())
    return dict(ln.split("=", 1) for ln in so.split("\n") if "=" in ln)


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def first_label(name):
    return (name or "").strip().split(".")[0]


def write_excl(path, data, perm):
    """A new file of `data`, created exclusively with `perm`, flushed to disk."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, perm)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(path, perm)


def stat_of(path):
    """(regular, size, mode, uid) of a file, or None. Pure of the file system's answer."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (os.path.isfile(path) and not os.path.islink(path), st.st_size, st.st_mode & 0o7777, st.st_uid)


def mask(s):
    """An identifier's first eight characters - never more of a Key ID, an order's id or a user's id. Pure."""
    s = "" if s is None else str(s)
    return s[:8] + "..." if len(s) > 8 else s


def said(doc):
    """The venue's own words in an error reply - its code, message and details - each UUID and long hexadecimal
    string masked to its first eight characters. Pure."""
    if isinstance(doc, dict) and isinstance(doc.get("error"), dict):
        doc = doc["error"]
    if not isinstance(doc, dict):
        return json.dumps(str(doc)[:300])
    text = json.dumps({k: doc.get(k) for k in ("code", "message", "details") if k in doc}, sort_keys=True)
    text = UUID_ANY.sub(lambda m: m.group(0)[:8] + "...", text)
    return HEX_LONG.sub(lambda m: m.group(0)[:8] + "...", text)

# ---- Ed25519, RFC 8032 section 5.1: the one implementation this file signs with -------------------------------------

ED_P = 2 ** 255 - 19
ED_L = 2 ** 252 + 27742317777372353535851937790883648493
ED_D = -121665 * pow(121666, ED_P - 2, ED_P) % ED_P
ED_I = pow(2, (ED_P - 1) // 4, ED_P)


def _ed_x(y, sign):
    if y >= ED_P:
        return None
    x2 = (y * y - 1) * pow(ED_D * y * y + 1, ED_P - 2, ED_P) % ED_P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (ED_P + 3) // 8, ED_P)
    if (x * x - x2) % ED_P:
        x = x * ED_I % ED_P
    if (x * x - x2) % ED_P:
        return None
    return ED_P - x if (x & 1) != sign else x


ED_GY = 4 * pow(5, ED_P - 2, ED_P) % ED_P
ED_GX = _ed_x(ED_GY, 0)
ED_G = (ED_GX, ED_GY, 1, ED_GX * ED_GY % ED_P)


def _ed_add(a, b):
    p = ED_P
    t1 = (a[1] - a[0]) * (b[1] - b[0]) % p
    t2 = (a[1] + a[0]) * (b[1] + b[0]) % p
    t3 = 2 * a[3] * b[3] * ED_D % p
    t4 = 2 * a[2] * b[2] % p
    e, f, g, h = t2 - t1, t4 - t3, t4 + t3, t2 + t1
    return (e * f % p, g * h % p, f * g % p, e * h % p)


def _ed_mul(s, pt):
    q = (0, 1, 1, 0)
    while s > 0:
        if s & 1:
            q = _ed_add(q, pt)
        pt = _ed_add(pt, pt)
        s >>= 1
    return q


def _ed_enc(pt):
    zi = pow(pt[2], ED_P - 2, ED_P)
    x, y = pt[0] * zi % ED_P, pt[1] * zi % ED_P
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def _ed_dec(s):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, "little")
    sign, y = y >> 255, y & ((1 << 255) - 1)
    x = _ed_x(y, sign)
    return None if x is None else (x, y, 1, x * y % ED_P)


def _ed_expand(seed):
    assert isinstance(seed, bytes) and len(seed) == 32, "an Ed25519 seed is 32 bytes"
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed_public(seed):
    return _ed_enc(_ed_mul(_ed_expand(seed)[0], ED_G))


def ed_sign(seed, msg):
    a, prefix = _ed_expand(seed)
    pub = _ed_enc(_ed_mul(a, ED_G))
    r = int.from_bytes(hashlib.sha512(prefix + msg).digest(), "little") % ED_L
    rs = _ed_enc(_ed_mul(r, ED_G))
    k = int.from_bytes(hashlib.sha512(rs + pub + msg).digest(), "little") % ED_L
    return rs + ((r + k * a) % ED_L).to_bytes(32, "little")


def ed_verify(pub, msg, sig):
    if len(sig) != 64:
        return False
    a, r = _ed_dec(pub), _ed_dec(sig[:32])
    s = int.from_bytes(sig[32:], "little")
    if a is None or r is None or s >= ED_L:
        return False
    k = int.from_bytes(hashlib.sha512(sig[:32] + pub + msg).digest(), "little") % ED_L
    lhs, rhs = _ed_mul(s, ED_G), _ed_add(r, _ed_mul(k, a))
    return (lhs[0] * rhs[2] - rhs[0] * lhs[2]) % ED_P == 0 and (lhs[1] * rhs[2] - rhs[1] * lhs[2]) % ED_P == 0


PKCS8_PREFIX = bytes.fromhex("302e020100300506032b657004220420")   # RFC 8410: an Ed25519 private key, PKCS#8
SPKI_PREFIX = bytes.fromhex("302a300506032b6570032100")            # RFC 8410: its public key, SubjectPublicKeyInfo


def pem(label, der):
    b = base64.b64encode(der).decode("ascii")
    return "-----BEGIN %s-----\n%s\n-----END %s-----\n" % (label, "\n".join(b[i:i + 64] for i in range(0, len(b), 64)),
                                                         label)


def unpem(text, label):
    lines = text.strip().split("\n")
    assert lines[0] == "-----BEGIN %s-----" % label and lines[-1] == "-----END %s-----" % label, "not a %s" % label
    return base64.b64decode("".join(lines[1:-1]), validate=True)


def private_pem(seed):
    return pem("PRIVATE KEY", PKCS8_PREFIX + seed)


def public_pem(pub):
    return pem("PUBLIC KEY", SPKI_PREFIX + pub)


def seed_of(text):
    der = unpem(text, "PRIVATE KEY")
    assert len(der) == 48 and der[:16] == PKCS8_PREFIX, "not an Ed25519 private key"
    return der[16:]


def pre_sign(ts_ms, method, path_qs):
    """Kalshi's pre-sign text: the timestamp in milliseconds, the method and the path without its query - the full
    path, /trade-api/v2 included (its api_keys page). Pure."""
    return ("%s%s%s" % (ts_ms, method, path_qs.split("?", 1)[0])).encode("ascii")

# ---- the network: IPv4 alone, every request with this TZ's agent ----------------------------------------------------


def resolve4(host):
    infos = socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)
    addrs = [i[4][0] for i in infos if i[0] == socket.AF_INET]
    assert addrs, "no IPv4 address for %s" % host
    RESOLVED.update(addrs)
    return addrs[0]


class Conn4(http.client.HTTPSConnection):
    """An HTTPS connection over a socket of AF_INET this process opens itself to an address it resolved."""

    source = None

    def connect(self):
        addr = resolve4(self.host)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        try:
            sock.connect((addr, self.port))
            self.source = sock.getsockname()[0]
            self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
        except BaseException:
            sock.close()
            raise


def https(method, host, path_qs, headers, body=None, timeout=TIMEOUT_S):
    """One request over a new IPv4 connection: (status, headers, body, the connection's source address, ms)."""
    COUNTS["requests"] += 1
    conn = Conn4(host, 443, timeout=timeout, context=ssl.create_default_context())
    t0 = time.perf_counter_ns()
    try:
        conn.request(method, path_qs, body=body, headers=dict(headers))
        resp = conn.getresponse()
        data = resp.read(READ_MAX + 1)
        assert len(data) <= READ_MAX, "a reply above %d bytes" % READ_MAX
        hdrs = {k.lower(): v for k, v in resp.getheaders()}
        if hdrs.get("content-encoding") == "gzip":
            data = gzip.decompress(data)
            assert len(data) <= BODY_MAX, "a reply above %d bytes uncompressed" % BODY_MAX
        return resp.status, hdrs, data, conn.source, (time.perf_counter_ns() - t0) // 1000000
    finally:
        conn.close()


def err_of(exc):
    e = getattr(exc, "errno", None)
    return "%s errno %s: %s" % (type(exc).__name__, e, os.strerror(e) if isinstance(e, int) else str(exc)[:200])


def json_of(data):
    try:
        return json.loads(data.decode("utf-8")) if data else None
    except (UnicodeDecodeError, ValueError):
        return None


class Reply:
    def __init__(self, status, headers, doc, ms, err=None):
        self.status, self.headers, self.doc, self.ms, self.err = status, headers, doc, ms, err


class Kalshi:
    """Kalshi's Trade API through `transport`: requests paced at least GAP_S apart and the balance BALANCE_GAP_S
    apart, signed with the Ed25519 key where `signed`, a refusal of 429 retried, never a write's unknown outcome."""

    def __init__(self, transport, key_id=None, seed=None, clock=time.time, sleep=time.sleep, mono=time.monotonic):
        self.transport, self.key_id, self.seed = transport, key_id, seed
        self.clock, self.sleep, self.mono = clock, sleep, mono
        self.last, self.last_balance, self.n = None, None, 0

    def _pace(self, path):
        now = self.mono()
        if self.last is not None and now - self.last < GAP_S:
            self.sleep(GAP_S - (now - self.last))
        if path == "/portfolio/balance":
            now = self.mono()
            if self.last_balance is not None and now - self.last_balance < BALANCE_GAP_S:
                self.sleep(BALANCE_GAP_S - (now - self.last_balance))
            self.last_balance = self.mono()
        self.last = self.mono()

    def call(self, method, path, query=None, body=None, signed=True):
        full = K_PREFIX + path
        qs = full + ("?" + urllib.parse.urlencode(query) if query else "")
        raw = None if body is None else json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        for k in range(1, RETRY_429 + 2):
            self._pace(path)
            hdrs = [("User-Agent", UA), ("Accept", "application/json"), ("Accept-Encoding", "gzip")]
            if raw is not None:
                hdrs.append(("Content-Type", "application/json"))
            if signed:
                assert self.key_id and self.seed, "a signed call without a key"
                ts = str(int(self.clock() * 1000))
                sig = base64.b64encode(ed_sign(self.seed, pre_sign(ts, method, qs))).decode("ascii")
                hdrs += [("KALSHI-ACCESS-KEY", self.key_id), ("KALSHI-ACCESS-TIMESTAMP", ts),
                         ("KALSHI-ACCESS-SIGNATURE", sig)]
            self.n += 1
            try:
                status, h, data, _src, ms = self.transport(method, K_HOST, qs, hdrs, raw)
            except (OSError, http.client.HTTPException, ssl.SSLError) as exc:
                return Reply(0, {}, None, None, err_of(exc))
            if status != 429 or k > RETRY_429:
                return Reply(status, h, json_of(data), ms)
            self.sleep(RETRY_WAIT_S)
        raise AssertionError("unreachable")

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


def os_release(text):
    found = {}
    for ln in text.split("\n"):
        if "=" in ln and not ln.startswith("#"):
            k, v = ln.split("=", 1)
            found[k.strip()] = v.strip().strip('"')
    return found


def key_fingerprints(text):
    """(type, SHA256 fingerprint in ssh-keygen's form) of every key line of an authorized_keys or *.pub text. Pure."""
    found = []
    for ln in text.split("\n"):
        f = ln.split()
        for i, w in enumerate(f[:-1]):
            if w.startswith("ssh-") or w.startswith("ecdsa-") or w.startswith("sk-"):
                try:
                    blob = base64.b64decode(f[i + 1], validate=True)
                except ValueError:
                    break
                found.append((w, "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")))
                break
    return found


def kh_gate(label, osrel, pyver, capture_paths, keys, pinned):
    """KH1 to KH5: the Kalshi host by what a read of it prints. Pure."""
    checks = {"KH1 Ubuntu 24.04": osrel.get("ID") == "ubuntu" and osrel.get("VERSION_ID") == "24.04",
              "KH2 Python 3.12": pyver.startswith("3.12."),
              "KH3 not the capture host": not any(capture_paths),
              "KH4 not the live host in Sofia": label != LIVE_HOSTNAME and LIVE_HOST_KEY not in keys,
              "KH5 the key pinned under %s is this host's own" % ALIAS: ("ssh-ed25519", pinned) in keys}
    return all(checks.values()), checks


def spec_reading(mem_total, disk_total):
    checks = {"memory at least %d" % SPEC_MEM_MIN: mem_total >= SPEC_MEM_MIN,
              "root file system at least %d" % SPEC_DISK_MIN: disk_total >= SPEC_DISK_MIN}
    return all(checks.values()), checks


def geo_fields(doc, own):
    """What may be printed of Polymarket's geoblock reply: blocked, country, region, its keys' names and whether the
    address it saw is this connection's own - never the address. Pure."""
    if not isinstance(doc, dict):
        return None
    return {"blocked": doc.get("blocked"), "country": doc.get("country"), "region": doc.get("region"),
            "keys": sorted(str(k) for k in doc), "own address": own is not None and doc.get("ip") == own}


def geo_reading(status, doc, own):
    """G-PLACE's reading of one geoblock read: UNREAD unless a 200 whose blocked is a boolean and whose country is
    two capital letters; OTHER ADDRESS where the venue saw another address than the connection's own; PASS where
    the country is Sweden; ELSEWHERE otherwise. Pure."""
    f = geo_fields(doc, own)
    if status != 200 or f is None or not isinstance(f["blocked"], bool) \
            or not (isinstance(f["country"], str) and re.fullmatch(r"[A-Z]{2}", f["country"])):
        return "UNREAD"
    if not f["own address"]:
        return "OTHER ADDRESS"
    return "PASS" if f["country"] == PLACE_COUNTRY else "ELSEWHERE"


def kalshi_public_reading(status_reply, markets_reply):
    """G-KALSHI: the exchange's status and one page of its markets, each a 200 of the shape Kalshi's OpenAPI gives.
    Pure."""
    s, m = status_reply, markets_reply
    checks = {"exchange status 200, exchange_active and trading_active booleans":
                  s.status == 200 and isinstance(s.doc, dict) and isinstance(s.doc.get("exchange_active"), bool)
                  and isinstance(s.doc.get("trading_active"), bool),
              "markets 200, a list of markets": m.status == 200 and isinstance(m.doc, dict)
                  and isinstance(m.doc.get("markets"), list)}
    return all(checks.values()), checks


def date_skew(date_header, t_recv):
    """The host's clock less the venue's Date header at receipt, in seconds; None where the header is unreadable.
    The header has a resolution of one second. Pure."""
    try:
        dt = email.utils.parsedate_to_datetime(date_header)
    except (TypeError, ValueError, IndexError):
        return None
    if dt is None or dt.tzinfo is None:
        return None
    return t_recv - dt.timestamp()


def clock_reading(ntp_sync, skews):
    checks = {"NTPSynchronized yes": ntp_sync == "yes",
              "every skew read, each at most %d s" % CLOCK_SKEW_MAX_S:
                  bool(skews) and all(s is not None and abs(s) <= CLOCK_SKEW_MAX_S for s in skews)}
    return all(checks.values()), checks


def sshd_effective(text):
    found = {}
    for ln in text.split("\n"):
        f = ln.strip().split(None, 1)
        if len(f) == 2:
            found[f[0].lower()] = f[1].strip()
    return found


def ssh_reading(dropin, effective):
    """G-SSH's K1 to K5 on the Kalshi host: `dropin` the drop-in's (SHA-256, mode) or None. Pure."""
    checks = {"K1 the sshd drop-in": dropin == (SSHD_SHA256, 0o644)}
    for i, (k, v) in enumerate(SSHD_IN_FORCE, 2):
        checks["K%d %s %s" % (i, k, v)] = effective.get(k) == v
    return all(checks.values()), checks


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text)))


def proc_swaps(text):
    rows = []
    for ln in text.split("\n")[1:]:
        f = ln.split()
        if len(f) >= 5 and f[2].isdigit() and f[3].isdigit():
            rows.append((f[0], f[1], int(f[2]), int(f[3])))
    return rows


def fstab_active(text):
    return [tuple(ln.split()) for ln in text.split("\n") if ln.strip() and not ln.lstrip().startswith("#")]


def swap_reading(swaps, stats, fstab_rows, swap_total, swappiness, sysctl):
    """G-SWAP's six checks on the swap the host carries, adopted or made: `stats` each swap file's stat_of. Pure."""
    files = [s for s in swaps if s[1] == "file"]
    checks = {"S1 at least one active swap": len(swaps) >= 1,
              "S2 every swap file regular, 0600, root's": all(
                  stats.get(s[0]) is not None and stats[s[0]][0] and stats[s[0]][2:] == (0o600, 0) for s in files),
              "S3 every swap file one fstab line of swap": all(
                  len([r for r in fstab_rows if r[:1] == (s[0],) and r[2:3] == ("swap",)]) == 1 for s in files),
              "S4 SwapTotal their sum": swap_total == sum(s[2] for s in swaps) * 1024,
              "S5 vm.swappiness %d" % SWAPPINESS: swappiness == SWAPPINESS,
              "S6 the sysctl file": sysctl == (SYSCTL_SHA256, 0o644)}
    return all(checks.values()), checks


def journal_usage(text, pid):
    found = None
    for ln in text.split("\n"):
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        if isinstance(e, dict) and e.get("MESSAGE_ID") == USAGE_ID and e.get("JOURNAL_NAME") == "System Journal" \
                and e.get("_PID") == str(pid):
            try:
                found = {"realtime_us": int(e["__REALTIME_TIMESTAMP"]), "max_use": int(e["MAX_USE"]),
                         "keep_free": int(e["DISK_KEEP_FREE"]), "message": e.get("MESSAGE")}
            except (KeyError, TypeError, ValueError):
                continue
    return found


def settings(text):
    return [tuple(m.groups()) for m in (SETTING_RE.fullmatch(ln.strip()) for ln in text.split("\n")) if m]


def effective_config(text):
    found, current = {}, None
    for ln in text.split("\n"):
        m = HEADER_RE.fullmatch(ln.rstrip())
        if m:
            current = m.group(1)
            continue
        m = SETTING_RE.fullmatch(ln.strip())
        if m:
            found[m.group(1)] = (m.group(2), current)
    return found


def log_reading(dropin, dropin_mtime_us, usage, rsyslog, sock, effective):
    """G-LOG's five checks. Pure."""
    off = (rsyslog.get("LoadState") == "not-found" or (
        rsyslog.get("ActiveState") == "inactive" and rsyslog.get("UnitFileState") in ("disabled", "masked"))) \
        and (sock.get("LoadState") == "not-found" or sock.get("ActiveState") == "inactive")
    checks = {"G1 the journald file": dropin == (JOURNALD_SHA256, 0o644),
              "G2 the running journald started after it": usage is not None and dropin_mtime_us is not None
                  and usage["realtime_us"] >= dropin_mtime_us,
              "G3 journald's own MAX_USE %d and DISK_KEEP_FREE %d" % (JOURNAL_MAX_USE, JOURNAL_KEEP_FREE):
                  usage is not None and usage["max_use"] == JOURNAL_MAX_USE and usage["keep_free"] == JOURNAL_KEEP_FREE,
              "G4 rsyslog and its socket off": off,
              "G5 every key of the journald file in force from it": all(
                  effective.get(k) == (v, JOURNALD_DROPIN) for k, v in settings(JOURNALD_TEXT))}
    return all(checks.values()), checks


def v6_state(if_inet6, routes):
    """IPv6's state from the kernel's own tables, never an address: global addresses by count, default routes by
    count and those usable. Pure."""
    glob = [f for f in (ln.split() for ln in if_inet6.split("\n")) if len(f) >= 6 and f[3] == "00"]
    dflt = [f for f in (ln.split() for ln in routes.split("\n"))
            if len(f) >= 10 and f[0] == "0" * 32 and f[1] == "00" and re.fullmatch(r"[0-9a-fA-F]{8}", f[8])]
    usable = [f for f in dflt if int(f[8], 16) & RTF_UP and not int(f[8], 16) & RTF_REJECT]
    return {"global addresses": len(glob), "default routes": len(dflt), "usable": len(usable)}


def addr_class(a):
    """The class of a listening address as `ss` prints it: any, loopback or other - never the address. Pure."""
    a = a.strip("[]")
    if a in ("*", "0.0.0.0", "::"):
        return "any"
    if a.startswith("127.") or a == "::1" or a.startswith("::ffff:127."):
        return "loopback"
    return "other"


def listening(text):
    """`ss -H -ltnup`: (proto, class, port, process) of every listening socket. Pure."""
    rows = []
    for ln in text.split("\n"):
        f = ln.split()
        if len(f) < 5 or ":" not in f[4]:
            continue
        a, port = f[4].rsplit(":", 1)
        a = a.split("%", 1)[0]
        proc = re.search(r'users:\(\("([^"]+)"', ln)
        rows.append((f[0], addr_class(a), port, proc.group(1) if proc else "-"))
    return sorted(set(rows))


def fr(x):
    """A fixed-point dollar or count string as a Fraction; None where it is not one. Pure."""
    if not isinstance(x, str) or not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", x):
        return None
    return Fr(x)


def iso_epoch(s):
    try:
        return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except (AttributeError, ValueError):
        return None


def admits(ranges, price):
    """Whether a market's price_ranges hold `price` on their tick grid. Pure."""
    for r in ranges or ():
        a, b, step = fr(r.get("start")), fr(r.get("end")), fr(r.get("step"))
        if None not in (a, b, step) and step > 0 and a <= price <= b and (price - a) % step == 0:
            return True
    return False


def market_ok(m, now):
    """A market an order of this TZ may rest on: binary, active, on exchange index 0, 0.01 on its tick grid, its best
    bid at least 0.10 under a higher best ask, and closing at least two hours from now. Pure."""
    bid, ask, close = fr(m.get("yes_bid_dollars")), fr(m.get("yes_ask_dollars")), iso_epoch(m.get("close_time"))
    return (m.get("market_type") == "binary" and m.get("status") == "active" and m.get("exchange_index") == 0
            and admits(m.get("price_ranges"), Fr(ORDER_PRICE)) and bid is not None and ask is not None
            and bid >= BID_MIN and ask > bid and close is not None and close >= now + CLOSE_MIN_S
            and isinstance(m.get("event_ticker"), str) and isinstance(m.get("ticker"), str))


def series_class(s):
    """W: a series of weather, economics or finance with no maker fee - no location attestation, exchange index 0;
    S: a sports series with no maker fee; None otherwise. Pure."""
    if not isinstance(s, dict) or s.get("fee_type") != FEE_TYPE:
        return None
    if s.get("category") in W_CATEGORIES:
        return "W"
    return "S" if s.get("category") == S_CATEGORY else None


def ranked_w(series, category):
    """The series of class W whose primary category is `category`, by the volume traded in them as a number, largest
    first, then by ticker. Pure."""
    keep = [s for s in series or () if isinstance(s, dict) and s.get("category") == category
            and series_class(s) == "W" and isinstance(s.get("ticker"), str)]
    return sorted(keep, key=lambda s: (-(fr(s.get("volume_fp")) or 0), s["ticker"]))


def select_w(series_of_category, markets_of, now):
    """The first market of class W: category by category in W_CATEGORIES' order, series by series as ranked_w ranks
    them, market by market in Kalshi's order of a series' open markets; the markets of at most W_SERIES_MAX series
    read. Pure but for its two arguments."""
    counts = {"categories": 0, "series": 0, "read": 0, "markets": 0}
    for category in W_CATEGORIES:
        counts["categories"] += 1
        ranked = ranked_w(series_of_category(category), category)
        counts["series"] += len(ranked)
        for s in ranked:
            if counts["read"] >= W_SERIES_MAX:
                return None, counts
            counts["read"] += 1
            for m in markets_of(s["ticker"]):
                counts["markets"] += 1
                if market_ok(m, now):
                    return (m, s), counts
    return None, counts


def select_s(pages, series_of, now):
    """The first market of class S in the listing's order: `pages` yields the listing's pages, at most LIST_PAGES_MAX;
    `series_of` reads a series, at most SERIES_MAX of them. Pure but for its two arguments."""
    seen, counts = {}, {"pages": 0, "markets": 0, "candidates": 0, "series": 0}
    for page in pages:
        counts["pages"] += 1
        assert counts["pages"] <= LIST_PAGES_MAX, "select_s: past %d pages" % LIST_PAGES_MAX
        for m in page:
            counts["markets"] += 1
            if not market_ok(m, now):
                continue
            counts["candidates"] += 1
            s = m["event_ticker"].split("-", 1)[0]
            if s not in seen:
                if len(seen) >= SERIES_MAX:
                    return None, counts
                seen[s] = series_of(s)
                counts["series"] = len(seen)
            if series_class(seen[s]) == "S":
                return (m, seen[s]), counts
    return None, counts


def listed_ok(o, ticker, coid):
    """The order as Kalshi's open orders list it: resting, this market, a bid of 0.01 for one contract. Pure."""
    return (isinstance(o, dict) and o.get("status") == "resting" and o.get("ticker") == ticker
            and o.get("client_order_id") == coid and o.get("book_side", "bid") == "bid"
            and fr(o.get("yes_price_dollars")) == Fr(ORDER_PRICE) and fr(o.get("remaining_count_fp")) == 1)


def leg_reading(rec, how):
    """One leg's checks: placed with nothing filled, read back resting, cancelled - by its id, or with every resting
    order of the account - and read gone. Pure."""
    cancel = ("C cancelled by its id: 200, reduced by 1" if how == "one" else "C cancelled with every order: 204")
    cancelled = (rec.get("cancel_status") == 200 and rec.get("reduced") == 1) if how == "one" \
        else rec.get("cancel_status") == 204
    checks = {"P placed: 201, filled 0, remaining 1": rec.get("create_status") == 201 and rec.get("fill") == 0
                  and rec.get("remaining") == 1,
              "L read back resting within %d reads" % READS: rec.get("listed_after") is not None
                  and rec.get("listed_ok") is True,
              cancel: cancelled,
              "G read gone within %d reads" % READS: rec.get("gone_after") is not None}
    return all(checks.values()), checks


def rt_reading(leg_ok, before, after, fills, positions):
    """G-RT: the leg's four checks and the account as it was - its balance back to the value before, no fill and no
    position on the markets ordered. Pure."""
    checks = {"the leg's four checks": leg_ok,
              "B the balance back to %s" % before: before is not None and after == before,
              "F no fill": fills == 0,
              "Q no position": positions == 0}
    return all(checks.values()), checks


def sport_reading(rec):
    """G-SPORT, recorded: ACCEPTED where the sports leg's four checks hold; REFUSED where Kalshi refused the order with
    a 4xx; SKIPPED where no market of class S was found; OTHER otherwise. Pure."""
    if rec is None:
        return "SKIPPED"
    if leg_reading(rec, "one")[0]:
        return "ACCEPTED"
    s = rec.get("create_status")
    return "REFUSED" if isinstance(s, int) and 400 <= s < 500 else "OTHER"

# ---- the capture host's modes ---------------------------------------------------------------------------------------


def mode_fingerprint():
    assert is_capture_host(), "BLOCKED: fingerprint runs on the capture host"
    with open(os.path.join(PRIMARY, "SYSTEM-MAP.md"), "rb") as fh:
        raw = fh.read()
    txt = raw.decode("utf-8")
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", txt, re.M)
    assert rev == [MAP_REVISION], "BLOCKED: map revision %r, required %s" % (rev, MAP_REVISION)
    found = dict(ANCHOR_ROW.findall(txt))
    assert found == ANCHORS, "BLOCKED: anchors %r" % found
    for k, rel in sorted(ANCHOR_FILES.items()):
        h = sha256_file(os.path.join(PRIMARY, rel))[0][:12]
        assert h == ANCHORS[k], "BLOCKED: re-derived %s %s, the map %s" % (k, h, ANCHORS[k])
        out("re-derived %s %s sha256[:12] %s equal" % (k, rel, h))
    rows = ROW.findall(txt)
    states = {k: sum(1 for r in rows if r[3] == k) for k in MAP_ROWS}
    assert states == MAP_ROWS and len(rows) == sum(MAP_ROWS.values()), "BLOCKED: rows %r" % states
    for path, lines, nbytes, state, sha in rows:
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
    out("METHODS %s B-SSH: the methods the Kalshi host's sshd offers root, from outside: %s; ssh exit %s" % (
        label, found, "none, past 60 s" if rc is None else rc))
    record("methods-" + label, {"exit": rc, "methods": found})
    if label == "before":
        return 0
    ok = found == METHODS_ONLY
    out("G-SSH K6 %s alone, from outside: %s" % (",".join(METHODS_ONLY), "PASS" if ok else "FAIL"))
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
    if tree == WORK:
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


def mode_reclaim(trees):
    """The work tree's every file but the worktree's and the self-test's into the forensic store, each by exclusive
    create and its SHA-256 checked; an earlier session's directory checked reclaimable and not live."""
    assert is_capture_host(), "BLOCKED: reclaim runs on the capture host"
    assert trees and all(reclaimable(t) for t in trees), "reclaim: %r" % (trees,)
    procs = proc_start_times()
    for t in trees:
        if t != WORK:
            b = birth(t)
            owner = [p for p, s, _a in procs if s - 1 <= b <= s + LIVE_S]
            assert not owner, "reclaim: %s belongs to the running process %s" % (t, owner)
    before = tree_count(FORENSICS)
    considered = copied = held = 0
    for tree in trees:
        if tree != WORK:
            out("reclaim: %s, an earlier session's directory of %d files: nothing of it is kept" % (
                tree, tree_count(tree)))
            continue
        if os.path.isdir(WT):
            pristine(WT)
        for dirpath, dirnames, filenames in os.walk(tree):
            dirnames[:] = sorted(d for d in dirnames if os.path.join(dirpath, d) not in (WT, TMP))
            for name in sorted(filenames):
                path = os.path.join(dirpath, name)
                if os.path.islink(path) or not os.path.isfile(path):
                    continue
                considered += 1
                rel = os.path.relpath(path, tree)
                h = sha256_file(path)[0]
                dest = os.path.join(FORENSICS, os.path.basename(tree) + "--" + rel.replace("/", "--"))
                if os.path.exists(dest):
                    assert sha256_file(dest)[0] == h, "reclaim: %s exists with another sha256" % dest
                    held += 1
                    out("R held   %s %s" % (h, dest))
                    continue
                size, avail = os.path.getsize(path), fs_bytes(FORENSICS)[1]
                assert avail - size >= RECLAIM_FLOOR, "BLOCKED: reclaim: %d bytes available, %s is %d" % (
                    avail, path, size)
                with open(path, "rb") as src, open(dest, "xb") as dst:
                    shutil.copyfileobj(src, dst, 1 << 20)
                assert sha256_file(dest)[0] == h, "reclaim: %s did not copy whole" % dest
                copied += 1
                out("R copied %s %s" % (h, dest))
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the Kalshi host's modes ----------------------------------------------------------------------------------------


def host_keys():
    found = []
    for name in sorted(os.listdir(HOST_KEY_DIR) if os.path.isdir(HOST_KEY_DIR) else ()):
        if name.startswith("ssh_host_") and name.endswith("_key.pub"):
            found += key_fingerprints(read_text(os.path.join(HOST_KEY_DIR, name), ""))
    return found


def assert_kalshi_host():
    assert not is_capture_host() and not os.path.isdir(PRIMARY), "BLOCKED: this mode runs on the Kalshi host"
    assert first_label(socket.gethostname()) != LIVE_HOSTNAME and LIVE_HOST_KEY not in host_keys(), \
        "BLOCKED: this is the live host in Sofia"


def unit_states(units):
    for u in units:
        kv = show(u, ("Id", "LoadState", "ActiveState", "UnitFileState", "SubState"))
        out("UNIT %s load %s active %s/%s file %s" % (u, kv.get("LoadState"), kv.get("ActiveState"),
                                                      kv.get("SubState"), kv.get("UnitFileState")))


def mode_host(label, pinned):
    assert label in ("before", "after"), "host takes before or after"
    assert re.fullmatch(r"SHA256:[A-Za-z0-9+/]{43}", pinned or ""), "host takes the pinned key's SHA256 fingerprint"
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    osrel = os_release(read_text("/etc/os-release", ""))
    mem = meminfo(read_text("/proc/meminfo", ""))
    disk_total, disk_avail = fs_bytes("/")
    st = os.statvfs("/")
    keys = host_keys()
    label_ = first_label(socket.gethostname())
    out("HOST %s B-CONFIGURE: name %s (first label); %s; kernel %s %s; processors %d" % (
        label, label_, osrel.get("PRETTY_NAME"), os.uname().release, os.uname().machine, os.cpu_count()))
    for f in ("sys_vendor", "product_name", "chassis_vendor"):
        out("DMI %s %s" % (f, (read_text("/sys/class/dmi/id/" + f, "unreadable") or "").strip()))
    btime = [ln for ln in read_text("/proc/stat", "").split("\n") if ln.startswith("btime ")]
    out("booted %s" % (utc(int(btime[0].split()[1])) if btime else "unread"))
    for k in ("MemTotal", "MemAvailable", "MemFree", "Buffers", "Cached", "SwapTotal", "SwapFree"):
        out("MEM %s %d" % (k, mem.get(k, -1)))
    out("ROOTFS total %d avail %d inodes %d free inodes %d" % (disk_total, disk_avail, st.f_files, st.f_ffree))
    for t, fp in keys:
        out("HOSTKEY %s %s" % (t, fp))
    for t, fp in key_fingerprints(read_text("/root/.ssh/authorized_keys", "")):
        out("AUTHORIZED %s %s" % (t, fp))
    rc, so, se = try_run(["sshd", "-T"])
    eff = sshd_effective(so)
    for k in ("port", "permitrootlogin", "passwordauthentication", "kbdinteractiveauthentication",
              "pubkeyauthentication"):
        out("SSHD %s %s" % (k, eff.get(k, "unread, sshd -T exit %s" % rc)))
    out(("SSHD_CONFIG_D %s" % sorted(os.listdir("/etc/ssh/sshd_config.d")))
        if os.path.isdir("/etc/ssh/sshd_config.d") else "SSHD_CONFIG_D absent")
    for i, ln in enumerate(read_text("/etc/ssh/sshd_config", "").split("\n"), 1):
        if re.match(r"\s*(Include|PermitRootLogin|PasswordAuthentication|KbdInteractiveAuthentication)\s", ln):
            out("SSHD_CONFIG line %d: %s" % (i, ln.strip()))
    swaps = proc_swaps(read_text("/proc/swaps", ""))
    for s in swaps:
        out("SWAP %s type %s size %d KiB used %d KiB; file %s" % (s[0], s[1], s[2], s[3], stat_of(s[0])))
    for r in fstab_active(read_text("/etc/fstab", "")):
        if r[2:3] == ("swap",):
            out("FSTAB swap %s" % " ".join(r))
    out("vm.swappiness %s" % (read_text("/proc/sys/vm/swappiness", "") or "").strip())
    rc, so, _se = try_run(["systemd-analyze", "cat-config", "systemd/journald.conf"])
    eff = effective_config(so)
    for k in ("Storage", "SystemMaxUse", "SystemKeepFree", "SystemMaxFileSize", "RuntimeMaxUse", "ForwardToSyslog"):
        out("JOURNALD %s %s" % (k, eff.get(k, ("default", None))))
    unit_states(("systemd-journald.service", "rsyslog.service", "syslog.socket", "systemd-timesyncd.service",
                 "chrony.service", "ssh.service", "ssh.socket", "unattended-upgrades.service", "ufw.service"))
    rc, so, _se = try_run(["timedatectl", "show"])
    td = dict(ln.split("=", 1) for ln in so.split("\n") if "=" in ln)
    out("CLOCK NTP %s NTPSynchronized %s Timezone %s" % (td.get("NTP"), td.get("NTPSynchronized"), td.get("Timezone")))
    rc, so, _se = try_run(["apt-config", "dump", "Unattended-Upgrade::Automatic-Reboot"])
    out("APT %s" % (so.strip() or "Unattended-Upgrade::Automatic-Reboot unset"))
    rc, so, _se = try_run(["ss", "-H", "-ltnup"])
    for row in listening(so):
        out("LISTEN %s %s port %s %s" % row)
    if os.path.exists("/usr/sbin/ufw"):
        rc, so, _se = run(["ufw", "status"])
        lines = [ln for ln in so.split("\n") if ln.strip()]
        out("UFW %s; %d lines" % (lines[0] if lines else "unread", len(lines)))
    else:
        out("UFW not installed")
    out("IPV6 %s" % v6_state(read_text("/proc/net/if_inet6", ""), read_text("/proc/net/ipv6_route", "")))
    out("BTMP %s" % (os.path.getsize("/var/log/btmp") if os.path.exists("/var/log/btmp") else "absent"))
    ok, checks = kh_gate(label_, osrel, sys.version.split()[0],
                         [os.path.exists(CAPTURE_MARK), os.path.exists(PRIMARY)], keys, pinned)
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    assert ok, "BLOCKED: the Kalshi host's gate, %d of 5" % sum(checks.values())
    out("KH PASS: 5 of 5")
    sok, schecks = spec_reading(mem.get("MemTotal", 0), disk_total)
    for k, v in schecks.items():
        out("G-SPEC %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SPEC %s: %d of 2" % ("PASS" if sok else "FAIL", sum(schecks.values())))
    record("host-" + label, {"label": label_, "mem_total": mem.get("MemTotal"), "disk_total": disk_total,
                             "keys": keys, "swaps": swaps})
    return 0 if sok else 4


def geo_read(sleep=time.sleep):
    """G-PLACE: Polymarket's geoblock from this address, at most TRIES reads TRY_GAP_S apart while UNREAD."""
    last, skew = "UNREAD", None
    for k in range(1, TRIES + 1):
        try:
            status, h, data, src, ms = https("GET", GEO_HOST, GEO_PATH, (("User-Agent", UA),
                                                                         ("Accept", "application/json")))
            doc = json_of(data)
            last = geo_reading(status, doc, src)
            skew = date_skew(h.get("date"), time.time())
            out("GEO read %d: status %d, %s, %d ms, the reading %s" % (k, status, geo_fields(doc, src), ms, last))
        except (OSError, http.client.HTTPException, ssl.SSLError) as exc:
            out("GEO read %d: %s" % (k, err_of(exc)))
        if last != "UNREAD":
            break
        if k < TRIES:
            sleep(TRY_GAP_S)
    return last, skew


def mode_venues(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    out("IPV6 %s" % v6_state(read_text("/proc/net/if_inet6", ""), read_text("/proc/net/ipv6_route", "")))
    geo, gskew = geo_read(sleep)
    out("G-PLACE %s: the country Polymarket reads this address in, against %s, decided for K's bot" % (
        "PASS" if geo == "PASS" else "FAIL - " + geo, PLACE_COUNTRY))
    k = Kalshi(https)
    kok, skews = False, [gskew]
    for t in range(1, TRIES + 1):
        s = k.call("GET", "/exchange/status", signed=False)
        s_skew = date_skew(s.headers.get("date"), time.time()) if s.headers else None
        m = k.call("GET", "/markets", query={"limit": 1, "status": "open"}, signed=False)
        m_skew = date_skew(m.headers.get("date"), time.time()) if m.headers else None
        kok, checks = kalshi_public_reading(s, m)
        out("KALSHI read %d: exchange/status %s %s ms %s; markets %s %s ms, %s market(s); %s" % (
            t, s.status, s.ms, s.doc if s.status == 200 else (said(s.doc) if s.doc else s.err), m.status, m.ms,
            len(m.doc.get("markets", [])) if isinstance(m.doc, dict) else "-",
            {c: ("PASS" if v else "FAIL") for c, v in checks.items()}))
        if kok:
            skews += [s_skew, m_skew]
            break
        if t < TRIES:
            sleep(TRY_GAP_S)
    out("G-KALSHI %s: Kalshi's public API answers this address" % ("PASS" if kok else "FAIL"))
    rc, so, _se = run(["timedatectl", "show", "-p", "NTPSynchronized", "--value"])
    ntp = so.strip()
    cok, cchecks = clock_reading(ntp, skews)
    out("CLOCK NTPSynchronized %s; skews against the venues' Date headers %s s" % (
        ntp, ["%.3f" % s if s is not None else None for s in skews]))
    out("G-CLOCK %s: %s" % ("PASS" if cok else "FAIL", {c: ("PASS" if v else "FAIL") for c, v in cchecks.items()}))
    record("venues", {"place": geo, "kalshi": kok, "clock": cok, "ntp": ntp})
    assert geo == "PASS" and kok and cok, "BLOCKED: G-PLACE %s, G-KALSHI %s, G-CLOCK %s" % (geo, kok, cok)
    out("VENUES PASS: 3 of 3")
    return 0


def mode_files():
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    os.makedirs(FILES, exist_ok=True)
    for name, text, sha in (("sshd.conf", SSHD_TEXT, SSHD_SHA256), ("journald.conf", JOURNALD_TEXT, JOURNALD_SHA256),
                            ("sysctl.conf", SYSCTL_TEXT, SYSCTL_SHA256), ("b-ssh.sh", BSSH_TEXT, BSSH_SHA256),
                            ("b-configure.sh", BCONF_TEXT, BCONF_SHA256)):
        data = text.encode("utf-8")
        assert sha256_bytes(data) == sha, "files: %s's constant is not its SHA-256" % name
        path = os.path.join(FILES, name)
        write_excl(path, data, 0o644)
        got = sha256_file(path)
        assert got == (sha, len(data)), "files: %s did not write whole" % name
        out("FILE %s %d lines %d bytes sha256 %s" % (path, data.count(b"\n"), len(data), sha))
    return 0


def mode_sshd():
    assert_kalshi_host()
    st = stat_of(SSHD_DROPIN)
    dropin = (sha256_file(SSHD_DROPIN)[0], st[2]) if st else None
    rc, so, se = run(["sshd", "-T"])
    assert rc == 0, "sshd -T: %s" % se.strip()[:300]
    ok, checks = ssh_reading(dropin, sshd_effective(so))
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH on the Kalshi host %s: %d of 5" % ("PASS" if ok else "FAIL", sum(checks.values())))
    return 0 if ok else 4


def mode_verify():
    assert_kalshi_host()
    swaps = proc_swaps(read_text("/proc/swaps", ""))
    stats = {s[0]: stat_of(s[0]) for s in swaps if s[1] == "file"}
    sysst = stat_of(SYSCTL_DROPIN)
    sysctl = (sha256_file(SYSCTL_DROPIN)[0], sysst[2]) if sysst else None
    swappiness = int((read_text("/proc/sys/vm/swappiness", "-1") or "-1").strip())
    sok, schecks = swap_reading(swaps, stats, fstab_active(read_text("/etc/fstab", "")),
                                meminfo(read_text("/proc/meminfo", "")).get("SwapTotal"), swappiness, sysctl)
    for s in swaps:
        out("SWAP %s type %s size %d KiB; file %s" % (s[0], s[1], s[2], stats.get(s[0])))
    for k, v in schecks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-SWAP %s: %d of 6" % ("PASS" if sok else "FAIL", sum(schecks.values())))
    jst = stat_of(JOURNALD_DROPIN)
    dropin = (sha256_file(JOURNALD_DROPIN)[0], jst[2]) if jst else None
    mtime_us = os.stat(JOURNALD_DROPIN).st_mtime_ns // 1000 if jst else None
    pid = show("systemd-journald.service", ("MainPID",)).get("MainPID")
    rc, so, _se = run(["journalctl", "-o", "json", "--no-pager", "-b", "MESSAGE_ID=" + USAGE_ID, "_PID=%s" % pid])
    usage = journal_usage(so, pid)
    out("JOURNALD usage of pid %s: %s" % (pid, {k: v for k, v in (usage or {}).items() if k != "message"}))
    rsys = show("rsyslog.service", ("LoadState", "ActiveState", "UnitFileState"))
    sock = show("syslog.socket", ("LoadState", "ActiveState", "UnitFileState"))
    rc, so, _se = run(["systemd-analyze", "cat-config", "systemd/journald.conf"])
    lok, lchecks = log_reading(dropin, mtime_us, usage, rsys, sock, effective_config(so))
    for k, v in lchecks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("G-LOG %s: %d of 5" % ("PASS" if lok else "FAIL", sum(lchecks.values())))
    return 0 if sok and lok else 4


def openssl_reading(pub_pem_text, seed):
    """G-KEYGEN's b and c: OpenSSL derives the same public key from the private file, and verifies this file's
    signature of a fixed message under the public file."""
    rc, so, se = run(["openssl", "pkey", "-in", KEYFILE, "-pubout"])
    b = rc == 0 and so == pub_pem_text
    msg = b"btc-5m-twap TZ-58 keygen: OpenSSL verifies this signature"
    sig = ed_sign(seed, msg)
    mpath, spath = os.path.join(WORK, "keygen-msg.bin"), os.path.join(WORK, "keygen-sig.bin")
    for p, d in ((mpath, msg), (spath, sig)):
        if os.path.exists(p):
            os.remove(p)
        write_excl(p, d, 0o644)
    rc2, so2, se2 = run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", PUBFILE, "-rawin", "-in", mpath,
                         "-sigfile", spath])
    c = rc2 == 0 and "Signature Verified Successfully" in so2
    return b, c, (rc, se.strip()[:200], rc2, (so2 + se2).strip()[:200]), msg, sig


def mode_keygen():
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    assert not os.path.exists(KEYDIR), "BLOCKED: %s exists: no key is ever made over another" % KEYDIR
    os.mkdir(KEYDIR, 0o700)
    os.chmod(KEYDIR, 0o700)
    seed = os.urandom(32)
    pub = ed_public(seed)
    pub_text = public_pem(pub)
    write_excl(KEYFILE, private_pem(seed).encode("ascii"), 0o600)
    write_excl(PUBFILE, pub_text.encode("ascii"), 0o600)
    d = os.stat(KEYDIR)
    a = (d.st_mode & 0o7777, d.st_uid) == (0o700, 0) and stat_of(KEYFILE)[2:] == (0o600, 0) \
        and stat_of(PUBFILE)[2:] == (0o600, 0)
    b, c, detail, msg, sig = openssl_reading(pub_text, seed)
    flipped = bytes([sig[0] ^ 1]) + sig[1:]
    dd = ed_verify(pub, msg, sig) and not ed_verify(pub, msg, flipped)
    checks = {"a the directory 0700 and both files 0600, root's": a,
              "b OpenSSL derives the same public key from the private file": b,
              "c OpenSSL verifies this file's signature under the public file": c,
              "d this file verifies its own signature and refuses one bit changed": dd}
    for k, v in checks.items():
        out("%s %s" % (k, "PASS" if v else "FAIL"))
    out("OPENSSL %s" % (detail,))
    out("PUBLIC KEY, to register in the Boss's Kalshi account - its private half stays in %s:" % KEYFILE)
    for ln in pub_text.rstrip("\n").split("\n"):
        out("  " + ln)
    out("the public key's SHA-256, of its DER: %s" % sha256_bytes(SPKI_PREFIX + pub))
    ok = all(checks.values())
    out("G-KEYGEN %s: %d of 4" % ("PASS" if ok else "FAIL", sum(checks.values())))
    assert ok, "BLOCKED: G-KEYGEN %d of 4" % sum(checks.values())
    return 0


def mode_keyid(kid):
    assert_kalshi_host()
    assert UUID_ANY.fullmatch(kid or ""), "keyid takes the Key ID Kalshi showed, a UUID"
    assert os.path.isfile(KEYFILE) and os.path.isfile(PUBFILE), "BLOCKED: no key in %s" % KEYDIR
    assert not os.path.exists(IDFILE), "BLOCKED: %s exists" % IDFILE
    write_excl(IDFILE, (kid + "\n").encode("ascii"), 0o600)
    out("KEY-ID %s written to %s, %s" % (mask(kid), IDFILE, oct(stat_of(IDFILE)[2])))
    return 0


def load_key():
    kid = read_text(IDFILE, "").strip()
    assert UUID_ANY.fullmatch(kid), "BLOCKED: no Key ID in %s" % IDFILE
    with open(KEYFILE, encoding="ascii") as fh:
        seed = seed_of(fh.read())
    assert public_pem(ed_public(seed)) == read_text(PUBFILE), "BLOCKED: the key's two halves differ"
    return kid, seed


def wait_trading(k, sleep):
    """The exchange's status read until trading_active, at most TRADING_READS reads TRADING_WAIT_S apart."""
    for t in range(1, TRADING_READS + 1):
        r = k.call("GET", "/exchange/status", signed=False)
        ok = r.status == 200 and isinstance(r.doc, dict) and r.doc.get("trading_active") is True
        out("EXCHANGE read %d: %s %s" % (t, r.status, r.doc if r.status == 200 else (said(r.doc) or r.err)))
        if ok:
            return True
        if t < TRADING_READS:
            sleep(TRADING_WAIT_S)
    return False


def auth_flow(k, sleep):
    """G-AUTH's reads. Returns (ok, checks, facts)."""
    facts = {}
    trading = wait_trading(k, sleep)
    keys = k.call("GET", "/api_keys")
    mine = [x for x in (keys.doc or {}).get("api_keys", []) if isinstance(x, dict)
            and x.get("api_key_id") == k.key_id] if keys.status == 200 and isinstance(keys.doc, dict) else []
    if keys.status == 200 and isinstance(keys.doc, dict):
        exp = keys.doc.get("api_key_region_expiration_ts")
        facts["attestation"] = ("absent" if exp is None else ("%s, %s" % (utc(exp), "past" if exp < time.time()
                                                                          else "future")))
        facts["keys"] = len(keys.doc.get("api_keys", []))
    facts["this key"] = [{"name": x.get("name"), "key_type": x.get("key_type"), "scopes": x.get("scopes"),
                          "subaccount": x.get("subaccount")} for x in mine]
    out("API_KEYS %s: %s key(s); this key %s; location attestation %s" % (
        keys.status, facts.get("keys"), facts["this key"], facts.get("attestation")) if keys.status == 200
        else "API_KEYS %s %s" % (keys.status, said(keys.doc) if keys.doc else keys.err))
    lim = k.call("GET", "/account/limits")
    out("LIMITS %s %s" % (lim.status, {x: lim.doc.get(x) for x in ("usage_tier", "read", "write")}
                          if lim.status == 200 and isinstance(lim.doc, dict) else (said(lim.doc) or lim.err)))
    bal = k.call("GET", "/portfolio/balance")
    shard0 = None
    if bal.status == 200 and isinstance(bal.doc, dict):
        bd = {x.get("exchange_index"): x.get("balance") for x in bal.doc.get("balance_breakdown") or []
              if isinstance(x, dict)}
        shard0 = fr(bd.get(0)) if bd else (Fr(bal.doc.get("balance", 0), 100) if isinstance(
            bal.doc.get("balance"), int) else None)
        facts["balance"] = {"balance": bal.doc.get("balance"), "balance_dollars": bal.doc.get("balance_dollars"),
                            "portfolio_value": bal.doc.get("portfolio_value"), "breakdown": bd}
        out("BALANCE %s %s" % (bal.status, facts["balance"]))
    else:
        out("BALANCE %s %s" % (bal.status, said(bal.doc) if bal.doc else bal.err))
    rest = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
    n_rest = len(rest.doc.get("orders", [])) if rest.status == 200 and isinstance(rest.doc, dict) else None
    out("RESTING %s %s order(s)" % (rest.status, n_rest))
    pos = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 100})
    n_pos = len(pos.doc.get("market_positions", [])) if pos.status == 200 and isinstance(pos.doc, dict) else None
    out("POSITIONS %s %s market position(s)" % (pos.status, n_pos))
    checks = {"A1 the exchange trading": trading,
              "A2 the API keys read, this key listed once, Ed25519": keys.status == 200 and len(mine) == 1
                  and mine[0].get("key_type") in ("ed25519", None),
              "A3 the balance read, at least 0.01 on exchange index 0": shard0 is not None and shard0 >= Fr(1, 100),
              "A4 no resting order of the account's own": n_rest == 0}
    return all(checks.values()), checks, facts


def mode_auth(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    kid, seed = load_key()
    out("KEY %s, Ed25519, its public half's SHA-256 %s" % (mask(kid), sha256_bytes(SPKI_PREFIX + ed_public(seed))))
    k = Kalshi(https, kid, seed)
    ok, checks, facts = auth_flow(k, sleep)
    for c, v in checks.items():
        out("%s %s" % (c, "PASS" if v else "FAIL"))
    out("G-AUTH %s: %d of 4" % ("PASS" if ok else "FAIL", sum(checks.values())))
    record("auth", facts)
    assert ok, "BLOCKED: G-AUTH %d of 4" % sum(checks.values())
    return 0


def order_body(ticker, coid, now):
    return {"ticker": ticker, "client_order_id": coid, "side": "bid", "count": ORDER_COUNT, "price": ORDER_PRICE,
            "time_in_force": "good_till_canceled", "expiration_time": int(now) + ORDER_TTL_S, "post_only": True,
            "self_trade_prevention_type": "taker_at_cross", "cancel_order_on_pause": True}


def find_resting(k, ticker, oid, coid):
    r = k.call("GET", "/portfolio/orders", query={"ticker": ticker, "status": "resting", "limit": 100})
    if r.status != 200 or not isinstance(r.doc, dict):
        return r.status, None
    for o in r.doc.get("orders", []):
        if isinstance(o, dict) and (o.get("order_id") == oid if oid else o.get("client_order_id") == coid):
            return 200, o
    return 200, None


def wait_listed(k, ticker, oid, coid, present, sleep):
    """The open orders read until the order is there (present) or gone: (reads taken, the order) or (None, last)."""
    last = None
    for n in range(1, READS + 1):
        status, o = find_resting(k, ticker, oid, coid)
        last = o
        if status == 200 and (o is not None) == present:
            return n, o
        if n < READS:
            sleep(READ_GAP_S)
    return None, last


def leg(k, market, how, sleep, clock, placed):
    """One order's round trip on `market`: placed, read back, cancelled by its id or with every order, read gone."""
    t = market["ticker"]
    coid = "tz58-" + os.urandom(8).hex()
    rec = {"ticker": t, "how": how, "client_order_id": coid}
    r = k.call("POST", "/portfolio/events/orders", body=order_body(t, coid, clock()))
    rec["create_status"], rec["create_ms"] = r.status, r.ms
    oid = None
    if r.status == 201 and isinstance(r.doc, dict):
        oid = r.doc.get("order_id")
        rec["fill"], rec["remaining"] = fr(r.doc.get("fill_count")), fr(r.doc.get("remaining_count"))
    elif r.status == 0 or r.status == 408 or r.status >= 500:
        rec["unknown"] = said(r.doc) if r.doc else r.err
        n, o = wait_listed(k, t, None, coid, True, sleep)
        oid = o.get("order_id") if o else None
        rec["found_by_client_id"] = n
    else:
        rec["said"] = said(r.doc)
    out("ORDER %s %s: create %s in %s ms, %s" % (how, t, r.status, r.ms, rec.get("said") or {
        "order_id": mask(oid), "fill": str(rec.get("fill")), "remaining": str(rec.get("remaining"))}))
    if oid is None:
        return rec
    placed.append((oid, t))
    rec["order_id"] = mask(oid)
    n, o = wait_listed(k, t, oid, coid, True, sleep)
    rec["listed_after"], rec["listed_ok"] = n, listed_ok(o, t, coid)
    out("LISTED after %s read(s): %s" % (n, {x: (o or {}).get(x) for x in (
        "status", "book_side", "outcome_side", "yes_price_dollars", "remaining_count_fp", "fill_count_fp")}))
    return rec


def cancel(k, rec, how, sleep, t, oid, coid):
    if how == "one":
        r = k.call("DELETE", "/portfolio/events/orders/" + oid, query={"market_ticker": t})
        rec["reduced"] = fr(r.doc.get("reduced_by")) if r.status == 200 and isinstance(r.doc, dict) else None
    else:
        r = k.call("DELETE", "/portfolio/events/orders")
    rec["cancel_status"], rec["cancel_ms"] = r.status, r.ms
    if r.status not in (200, 204):
        rec["cancel_said"] = said(r.doc) if r.doc else r.err
    n, _o = wait_listed(k, t, oid, coid, False, sleep)
    rec["gone_after"] = n
    out("CANCEL %s %s: %s in %s ms, reduced %s; gone after %s read(s)" % (
        how, t, r.status, r.ms, rec.get("reduced"), n))
    return n is not None


def listing(k, now):
    """Kalshi's markets closing from CLOSE_MIN_S to CLOSE_MAX_S after `now`, by close time, latest first, one page
    of LIST_LIMIT at a time, at most LIST_PAGES_MAX pages; any status, combos excluded (its GetMarkets). A page that
    does not read ends the listing, printed: class S alone reads it, and G-SPORT decides nothing."""
    cursor = ""
    for page in range(1, LIST_PAGES_MAX + 1):
        q = {"min_close_ts": now + CLOSE_MIN_S, "max_close_ts": now + CLOSE_MAX_S, "mve_filter": "exclude",
             "limit": LIST_LIMIT}
        if cursor:
            q["cursor"] = cursor
        r = k.call("GET", "/markets", query=q, signed=False)
        if r.status != 200 or not isinstance(r.doc, dict):
            out("LISTING page %d did not read: %s %s" % (page, r.status, said(r.doc) if r.doc else r.err))
            return
        yield r.doc.get("markets") or []
        cursor = r.doc.get("cursor") or ""
        if not cursor:
            return


def series_reader(k):
    def series_of(s):
        r = k.call("GET", "/series/" + urllib.parse.quote(s, safe=""), signed=False)
        return r.doc.get("series") if r.status == 200 and isinstance(r.doc, dict) else None
    return series_of


def series_lister(k):
    """A category's series with the volume traded in each (its GetSeriesList); BLOCKED where it does not read."""
    def series_of_category(category):
        r = k.call("GET", "/series", query={"category": category, "include_volume": "true"}, signed=False)
        assert r.status == 200 and isinstance(r.doc, dict), "BLOCKED: the series of %s did not read: %s %s" % (
            category, r.status, said(r.doc) if r.doc else r.err)
        return r.doc.get("series") or []
    return series_of_category


def markets_reader(k):
    """A series' open markets, combos excluded, one page of LIST_LIMIT (its GetMarkets); none where it does not read."""
    def markets_of(series_ticker):
        r = k.call("GET", "/markets", query={"series_ticker": series_ticker, "status": "open",
                                             "mve_filter": "exclude", "limit": LIST_LIMIT}, signed=False)
        return (r.doc.get("markets") or []) if r.status == 200 and isinstance(r.doc, dict) else []
    return markets_of


def balance_of(k):
    r = k.call("GET", "/portfolio/balance")
    return r.doc.get("balance") if r.status == 200 and isinstance(r.doc, dict) else None


def roundtrip_flow(k, sleep=time.sleep, clock=time.time, write=None):
    """G-RT, G-SPORT and G-STOP, in that order, with every order of this run cancelled in a finally where it was not
    read gone. Returns the record."""
    rec = {"start": int(clock())}
    assert wait_trading(k, sleep), "BLOCKED: the exchange did not trade within %d reads" % TRADING_READS
    r0 = k.call("GET", "/portfolio/orders", query={"status": "resting", "limit": 100})
    assert r0.status == 200 and isinstance(r0.doc, dict) and r0.doc.get("orders") == [], \
        "BLOCKED: the account holds a resting order of its own, or its orders did not read"

    now = int(clock())
    w_found, w_counts = select_w(series_lister(k), markets_reader(k), now)
    out("SELECT W %s" % w_counts)
    s_found, s_counts = select_s(listing(k, now), series_reader(k), now)
    out("SELECT S %s" % s_counts)
    found = {c: x for c, x in (("W", w_found), ("S", s_found)) if x is not None}
    rec["select_W"], rec["select_S"] = w_counts, s_counts
    for c in ("W", "S"):
        if c in found:
            m, s = found[c]
            facts = {"ticker": m["ticker"], "series": s.get("ticker"), "category": s.get("category"),
                     "fee_type": s.get("fee_type"), "exchange_index": m.get("exchange_index"),
                     "yes_bid": m.get("yes_bid_dollars"), "yes_ask": m.get("yes_ask_dollars"),
                     "close_time": m.get("close_time"), "price_ranges": m.get("price_ranges")}
            rec["market_" + c] = facts
            out("MARKET %s %s" % (c, facts))
        else:
            out("MARKET %s none within the bounds" % c)
    assert "W" in found, "BLOCKED: G-RT UNREAD - no market of class W within %d series" % W_SERIES_MAX
    placed, gone = [], set()
    try:
        before = balance_of(k)
        rec["balance_before"] = before
        w = leg(k, found["W"][0], "one", sleep, clock, placed)
        if w.get("listed_after") is not None:
            rec["balance_resting"] = balance_of(k)
        if placed and placed[-1][1] == w["ticker"] and w.get("order_id"):
            if cancel(k, w, "one", sleep, w["ticker"], placed[-1][0], w["client_order_id"]):
                gone.add(placed[-1][0])
        rec["rt"] = w
        s = None
        if "S" in found:
            n_before = len(placed)
            s = leg(k, found["S"][0], "one", sleep, clock, placed)
            if len(placed) > n_before:
                if cancel(k, s, "one", sleep, s["ticker"], placed[-1][0], s["client_order_id"]):
                    gone.add(placed[-1][0])
        rec["sport"] = s
        n_before = len(placed)
        st = leg(k, found["W"][0], "all", sleep, clock, placed)
        if len(placed) > n_before:
            if cancel(k, st, "all", sleep, st["ticker"], placed[-1][0], st["client_order_id"]):
                gone.add(placed[-1][0])
        rec["stop"] = st
        after, reads = None, 0
        for reads in range(1, READS + 1):
            after = balance_of(k)
            if after == before:
                break
            sleep(READ_GAP_S)
        rec["balance_after"], rec["balance_reads"] = after, reads
        tickers = sorted({w["ticker"]} | ({s["ticker"]} if s else set()))
        f = k.call("GET", "/portfolio/fills", query={"ticker": ",".join(tickers), "min_ts": rec["start"] - 60,
                                                     "limit": 100})
        rec["fills"] = len(f.doc.get("fills", [])) if f.status == 200 and isinstance(f.doc, dict) else None
        p = k.call("GET", "/portfolio/positions", query={"count_filter": "position", "limit": 100})
        rec["positions"] = len([x for x in (p.doc or {}).get("market_positions", []) if isinstance(x, dict)
                                and x.get("ticker") in tickers]) if p.status == 200 and isinstance(p.doc, dict) \
            else None
        out("ACCOUNT balance before %s, while resting %s, after %s (%d read(s)); fills %s; positions %s" % (
            before, rec.get("balance_resting"), after, reads, rec["fills"], rec["positions"]))
    finally:
        left = [(oid, t) for oid, t in placed if oid not in gone]
        rec["left"] = []
        for oid, t in left:
            r = k.call("DELETE", "/portfolio/events/orders/" + oid, query={"market_ticker": t})
            rec["left"].append({"order_id": mask(oid), "ticker": t, "cancel": r.status})
            out("FINALLY cancel %s on %s: %s %s" % (mask(oid), t, r.status, said(r.doc) if r.doc else r.err))
        if write:
            write(rec)
    return rec


def readings_of(rec):
    """G-RT, G-SPORT and G-STOP from a round trip's record. Pure."""
    w_ok, w_checks = leg_reading(rec["rt"], "one")
    rt_ok, rt_checks = rt_reading(w_ok, rec.get("balance_before"), rec.get("balance_after"), rec.get("fills"),
                                  rec.get("positions"))
    stop_ok, stop_checks = leg_reading(rec["stop"], "all")
    return {"G-RT": (rt_ok, dict(w_checks, **rt_checks)), "G-SPORT": sport_reading(rec.get("sport")),
            "G-STOP": (stop_ok, stop_checks)}


def mode_roundtrip(sleep=time.sleep):
    assert_kalshi_host()
    floors("/", KH_FLOOR)
    kid, seed = load_key()
    k = Kalshi(https, kid, seed)
    os.makedirs(RT_DIR, exist_ok=True)
    path = os.path.join(RT_DIR, "record.json")

    def write(rec):
        data = json.dumps(rec, sort_keys=True, indent=1, default=str).encode("utf-8")
        write_excl(path, data, 0o600)
        out("RECORD FILE %s %d bytes sha256 %s" % (path, len(data), sha256_bytes(data)))

    rec = roundtrip_flow(k, sleep, time.time, write)
    rd = readings_of(rec)
    for g in ("G-RT", "G-STOP"):
        ok, checks = rd[g]
        for c, v in checks.items():
            out("%s %s %s" % (g, c, "PASS" if v else "FAIL"))
        out("%s %s: %d of %d" % (g, "PASS" if ok else "FAIL", sum(checks.values()), len(checks)))
    sp = rec.get("sport")
    out("G-SPORT %s%s" % (rd["G-SPORT"], (": create %s %s" % (sp.get("create_status"), sp.get("said") or ""))
                         if sp else ""))
    record("roundtrip", {g: (rd[g] if isinstance(rd[g], str) else rd[g][0]) for g in rd})
    return 0 if rd["G-RT"][0] and rd["G-STOP"][0] else 4

# ---- the self-test: literals, temporary trees under the work tree and an in-process stand-in of Kalshi -------------


class FakeKalshi:
    """Kalshi's Trade API as its OpenAPI 3.38.0 gives it, in this process: every signed request verified against the
    registered public key; orders listed `lag_in` reads after they are placed and gone `lag_out` reads after they
    are cancelled; a market in `refuse` answered 403; `fill_on_create` fills an order at once; `fail_create` answers
    a create with 500 after placing it; the legacy write endpoints 410."""

    def __init__(self, pub, kid, markets, series, lag_in=2, lag_out=2, refuse=(), fill_on_create=False,
                 fail_create=False, never_list=False, balance=550):
        self.pub, self.kid, self.markets, self.series = pub, kid, markets, series
        self.lag_in, self.lag_out, self.refuse = lag_in, lag_out, set(refuse)
        self.fill_on_create, self.fail_create, self.never_list = fill_on_create, fail_create, never_list
        self.balance, self.orders, self.n, self.bad_sig, self.v1 = balance, {}, 0, 0, 0

    def __call__(self, method, host, path_qs, headers, body):
        self.n += 1
        h = dict(headers)
        assert host == K_HOST and h.get("User-Agent") == UA
        path, _, q = path_qs.partition("?")
        query = dict(urllib.parse.parse_qsl(q))
        assert path.startswith(K_PREFIX)
        p = path[len(K_PREFIX):]
        public = p in ("/exchange/status", "/markets", "/series") or p.startswith("/series/")
        if not public:
            ok = h.get("KALSHI-ACCESS-KEY") == self.kid and ed_verify(
                self.pub, pre_sign(h.get("KALSHI-ACCESS-TIMESTAMP"), method, path_qs),
                base64.b64decode(h.get("KALSHI-ACCESS-SIGNATURE", "")))
            if not ok:
                self.bad_sig += 1
                return self.reply(401, {"code": "unauthorized", "message": "bad signature"})
        for o in self.orders.values():
            if o["state"] == "placed":
                o["seen"] += 1
                if o["seen"] > self.lag_in and not self.never_list:
                    o["state"] = "resting"
            elif o["state"] == "cancelling":
                o["seen"] += 1
                if o["seen"] > self.lag_out:
                    o["state"] = "canceled"
        if method == "POST" and p == "/portfolio/orders":
            self.v1 += 1
            return self.reply(410, {"code": "deprecated_v1_order_endpoint", "message": "gone"})
        if method == "GET" and p == "/exchange/status":
            return self.reply(200, {"exchange_active": True, "trading_active": True})
        if method == "GET" and p == "/series":
            assert query.get("include_volume") == "true"
            return self.reply(200, {"series": [s for s in self.series.values()
                                               if s.get("category") == query.get("category")]})
        if method == "GET" and p == "/markets" and "series_ticker" in query:
            assert query.get("status") == "open" and query.get("mve_filter") == "exclude"
            return self.reply(200, {"markets": [m for page in self.markets for m in page
                                                if m["event_ticker"].split("-", 1)[0] == query["series_ticker"]],
                                    "cursor": ""})
        if method == "GET" and p == "/markets":
            if "cursor" in query:
                return self.reply(200, {"markets": self.markets[1], "cursor": ""})
            return self.reply(200, {"markets": self.markets[0], "cursor": "c1"})
        if method == "GET" and p.startswith("/series/"):
            s = self.series.get(urllib.parse.unquote(p.split("/", 2)[2]))
            return self.reply(200, {"series": s}) if s else self.reply(404, {"code": "not_found", "message": "-"})
        if method == "GET" and p == "/api_keys":
            return self.reply(200, {"api_keys": [{"api_key_id": self.kid, "name": KEY_NAME, "key_type": "ed25519",
                                                  "scopes": ["read", "write"]}],
                                    "api_key_region_expiration_ts": 1796000000})
        if method == "GET" and p == "/account/limits":
            return self.reply(200, {"usage_tier": "basic", "read": {}, "write": {}, "grants": []})
        if method == "GET" and p == "/portfolio/balance":
            held = sum(1 for o in self.orders.values() if o["state"] in ("placed", "resting", "cancelling"))
            b = self.balance - held
            return self.reply(200, {"balance": b, "balance_dollars": "%.4f" % (b / 100), "portfolio_value": 0,
                                    "updated_ts": 0, "balance_breakdown": [{"exchange_index": 0,
                                                                            "balance": "%.4f" % (b / 100)}]})
        if method == "GET" and p == "/portfolio/orders":
            rows = [dict(o["doc"], status="resting") for o in self.orders.values()
                    if (o["state"] == "resting" or (o["state"] == "cancelling" and o.get("was_resting")))
                    and query.get("ticker") in (None, o["doc"]["ticker"])]
            return self.reply(200, {"orders": rows, "cursor": ""})
        if method == "POST" and p == "/portfolio/events/orders":
            b = json.loads(body)
            if b["ticker"] in self.refuse:
                return self.reply(403, {"code": "Trading_is_restricted_in_your_location", "message":
                                        "order 0123456789abcdef0123 refused"})
            oid = "%08x-0000-4000-8000-%012x" % (self.n, self.n)
            fill = "1.00" if self.fill_on_create else "0.00"
            self.orders[oid] = {"state": "placed", "seen": 0, "doc": {
                "order_id": oid, "user_id": "u-0000", "client_order_id": b["client_order_id"], "ticker": b["ticker"],
                "outcome_side": "yes", "book_side": "bid", "type": "limit", "yes_price_dollars": "0.0100",
                "no_price_dollars": "0.9900", "fill_count_fp": fill, "remaining_count_fp": "1.00",
                "initial_count_fp": "1.00"}}
            if self.fill_on_create:
                self.orders[oid]["state"] = "filled"
            if self.fail_create:
                return self.reply(500, {"code": "internal_server_error", "message": "timeout"})
            return self.reply(201, {"order_id": oid, "client_order_id": b["client_order_id"], "fill_count": fill,
                                    "remaining_count": "0.00" if self.fill_on_create else "1.00", "ts_ms": 1})
        if method == "DELETE" and p.startswith("/portfolio/events/orders/"):
            oid = p.rsplit("/", 1)[1]
            o = self.orders.get(oid)
            if o is None or o["state"] not in ("placed", "resting") or query.get("market_ticker") != o["doc"]["ticker"]:
                return self.reply(404, {"code": "not_found", "message": "no such open order"})
            o["was_resting"] = o["state"] == "resting"
            o["state"], o["seen"] = "cancelling", 0
            return self.reply(200, {"order_id": oid, "client_order_id": o["doc"]["client_order_id"],
                                    "reduced_by": "1.00", "ts_ms": 2})
        if method == "DELETE" and p == "/portfolio/events/orders":
            for o in self.orders.values():
                if o["state"] in ("placed", "resting"):
                    o["was_resting"] = o["state"] == "resting"
                    o["state"], o["seen"] = "cancelling", 0
            return self.reply(204, None)
        if method == "GET" and p == "/portfolio/fills":
            f = [{"order_id": oid} for oid, o in self.orders.items() if o["state"] == "filled"]
            return self.reply(200, {"fills": f, "cursor": ""})
        if method == "GET" and p == "/portfolio/positions":
            mp = [{"ticker": o["doc"]["ticker"], "position_fp": "1.00"} for o in self.orders.values()
                  if o["state"] == "filled"]
            return self.reply(200, {"market_positions": mp, "event_positions": [], "cursor": ""})
        return self.reply(404, {"code": "not_found", "message": "-"})

    @staticmethod
    def reply(status, doc):
        if status >= 400:
            doc = {"error": doc}
        data = b"" if doc is None else json.dumps(doc).encode("utf-8")
        return status, {"date": email.utils.formatdate(usegmt=True)}, data, "127.0.0.1", 1


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if cond:
            n[1] += 1
        out("%s %s" % ("ok  " if cond else "FAIL", what))

    if os.path.exists(TMP):
        shutil.rmtree(TMP)
    os.makedirs(TMP)
    # Ed25519: RFC 8032 section 7.1, tests 1 to 3
    for sk, pk, m, sg in (
            ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60",
             "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "",
             "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5"
             "f0595bbe24655141438e7a100b"),
            ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb",
             "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72",
             "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eae"
             "b4302aeeb00d291612bb0c00"),
            ("c5aa8df43f9f837bedb7442f31dcb7b166d38535076f094b85ce3a2e0b4458f7",
             "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025", "af82",
             "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac18ff9b538d16f290ae67f760984dc6594a7c15e9"
             "716ed28dc027beceea1ec40a")):
        seed = bytes.fromhex(sk)
        ok(ed_public(seed).hex() == pk, "RFC 8032 public key %s..." % pk[:8])
        ok(ed_sign(seed, bytes.fromhex(m)).hex() == sg, "RFC 8032 signature %s..." % sg[:8])
    seed = hashlib.sha256(b"btc-5m-twap TZ-58 selftest").digest()
    pub = ed_public(seed)
    msg = pre_sign("1796000000123", "GET", "/trade-api/v2/portfolio/balance?subaccount=0")
    ok(msg == b"1796000000123GET/trade-api/v2/portfolio/balance", "the pre-sign text drops the query")
    sig = ed_sign(seed, msg)
    ok(sig.hex() == "d3941947012dd2f47fb127359f5ae73de6c2ec2b40e9148693d436fe922a1af7"
                     "1b644dca5fb7ba3f37267e8234009772edd238e6af8b91f54736bf73052ae00b",
       "the signature of a pre-sign text, OpenSSL's by cryptography")
    ok(ed_verify(pub, msg, sig) and not ed_verify(pub, msg, bytes([sig[0] ^ 1]) + sig[1:])
       and not ed_verify(pub, msg + b"x", sig), "verify accepts its own signature and refuses a change")
    ok(private_pem(seed) == ("-----BEGIN PRIVATE KEY-----\n"
                          "MC4CAQAwBQYDK2VwBCIEIJ2X6FiKL8817S2Nofbx1qviTr7Z7z2jF9DvF/0j1ZXB\n"
                          "-----END PRIVATE KEY-----\n"),
       "the PKCS#8 PEM of the private key, cryptography's")
    ok(public_pem(pub) == ("-----BEGIN PUBLIC KEY-----\n"
                         "MCowBQYDK2VwAyEAwjNrLcC1efnnZZ9W25PRNUSavVKpcLwO3MhGCALFIv8=\n"
                         "-----END PUBLIC KEY-----\n"),
       "the SubjectPublicKeyInfo PEM of the public key, cryptography's")
    ok(seed_of(private_pem(seed)) == seed, "the seed read back from its PEM")
    kp, pp = os.path.join(TMP, "k.pem"), os.path.join(TMP, "p.pem")
    write_excl(kp, private_pem(seed).encode(), 0o600)
    write_excl(pp, public_pem(pub).encode(), 0o600)
    mp, spth = os.path.join(TMP, "m.bin"), os.path.join(TMP, "s.bin")
    write_excl(mp, msg, 0o600)
    write_excl(spth, sig, 0o600)
    rc, so, _se = run(["openssl", "pkey", "-in", kp, "-pubout"])
    ok(rc == 0 and so == public_pem(pub), "OpenSSL derives the same public key from this file's PEM")
    rc, so, _se = run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", pp, "-rawin", "-in", mp, "-sigfile", spth])
    ok(rc == 0 and "Signature Verified Successfully" in so, "OpenSSL verifies this file's signature")
    # readings
    gh = "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl\n"
    ok(key_fingerprints(gh) == [("ssh-ed25519", "SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU")],
       "an SSH key's fingerprint, GitHub's published one")
    keys = [("ssh-ed25519", "SHA256:" + "A" * 43)]
    good = kh_gate("kalshi", {"ID": "ubuntu", "VERSION_ID": "24.04"}, "3.12.3", [False, False], keys,
                   "SHA256:" + "A" * 43)
    ok(good[0], "KH: 5 of 5 on a host that is what it should be")
    bad = kh_gate(LIVE_HOSTNAME, {"ID": "ubuntu", "VERSION_ID": "24.04"}, "3.12.3", [False, False],
                  keys + [LIVE_HOST_KEY], "SHA256:" + "B" * 43)
    ok(not bad[0] and not bad[1]["KH4 not the live host in Sofia"]
       and not bad[1]["KH5 the key pinned under %s is this host's own" % ALIAS], "KH: the live host and a key not "
       "pinned each fail")
    ok(spec_reading(950000000, 25000000000)[0] and not spec_reading(899999999, 25000000000)[0], "G-SPEC")
    own = "203.0.113.7"
    ok(geo_reading(200, {"blocked": False, "country": "SE", "region": "AB", "ip": own}, own) == "PASS"
       and geo_reading(200, {"blocked": False, "country": "DE", "ip": own}, own) == "ELSEWHERE"
       and geo_reading(200, {"blocked": False, "country": "SE", "ip": "198.51.100.1"}, own) == "OTHER ADDRESS"
       and geo_reading(403, None, own) == "UNREAD" and geo_reading(200, {"blocked": "no", "country": "SE"},
                                                                   own) == "UNREAD", "G-PLACE's readings")
    ok(own not in json.dumps(geo_fields({"blocked": False, "country": "SE", "ip": own}, own)),
       "geo_fields prints no address")
    ok(kalshi_public_reading(Reply(200, {}, {"exchange_active": True, "trading_active": True}, 1),
                             Reply(200, {}, {"markets": []}, 1))[0]
       and not kalshi_public_reading(Reply(403, {}, None, 1), Reply(200, {}, {"markets": []}, 1))[0], "G-KALSHI")
    t = 1796000000.4
    ok(abs(date_skew(email.utils.formatdate(1796000000, usegmt=True), t) - 0.4) < 1e-6
       and date_skew("nonsense", t) is None, "the skew against a Date header")
    ok(clock_reading("yes", [0.4, -1.2])[0] and not clock_reading("no", [0.1])[0]
       and not clock_reading("yes", [3.5])[0] and not clock_reading("yes", [None])[0], "G-CLOCK")
    ok(ssh_reading((SSHD_SHA256, 0o644), sshd_effective(
        "port 22\npermitrootlogin without-password\npasswordauthentication no\nkbdinteractiveauthentication no\n"
        "pubkeyauthentication yes\n"))[0] and not ssh_reading((SSHD_SHA256, 0o644), sshd_effective(
            "passwordauthentication yes\n"))[0], "G-SSH's K1 to K5")
    ok(methods_of("debug1: Authentications that can continue: publickey,password\nfoo 203.0.113.7\n")
       == ["publickey,password"], "the methods, and nothing else of ssh's text")
    swaps = proc_swaps("Filename Type Size Used Priority\n/swapfile file 1048572 0 -2\n")
    stats = {"/swapfile": (True, 1073741824, 0o600, 0)}
    fst = fstab_active("# c\nUUID=x / ext4 defaults 0 1\n/swapfile none swap sw 0 0\n")
    ok(swap_reading(swaps, stats, fst, 1048572 * 1024, 10, (SYSCTL_SHA256, 0o644))[0], "G-SWAP on a swap file made")
    ok(not swap_reading(swaps, {"/swapfile": (True, 1073741824, 0o644, 0)}, fst, 1048572 * 1024, 10,
                        (SYSCTL_SHA256, 0o644))[0] and not swap_reading([], {}, fst, 0, 10, (SYSCTL_SHA256, 0o644))[0],
       "G-SWAP fails a swap file others can read, and no swap")
    usage = journal_usage(json.dumps({"MESSAGE_ID": USAGE_ID, "JOURNAL_NAME": "System Journal", "_PID": "42",
                                      "__REALTIME_TIMESTAMP": "2000", "MAX_USE": str(JOURNAL_MAX_USE),
                                      "DISK_KEEP_FREE": str(JOURNAL_KEEP_FREE)}), 42)
    eff = effective_config("# /usr/lib/systemd/journald.conf.d/syslog.conf\nForwardToSyslog=yes\n# %s\n%s" % (
        JOURNALD_DROPIN, JOURNALD_TEXT))
    off = {"LoadState": "not-found"}
    ok(log_reading((JOURNALD_SHA256, 0o644), 1000, usage, off, off, eff)[0], "G-LOG on literals")
    ok(not log_reading((JOURNALD_SHA256, 0o644), 3000, usage, off, off, eff)[0]
       and not log_reading((JOURNALD_SHA256, 0o644), 1000, usage, {"LoadState": "loaded", "ActiveState": "active",
                                                                   "UnitFileState": "enabled"}, off, eff)[0],
       "G-LOG fails a journald that did not restart, and rsyslog running")
    ok(listening("tcp LISTEN 0 4096 0.0.0.0:22 0.0.0.0:* users:((\"sshd\",pid=1,fd=3))\n"
                 "udp UNCONN 0 0 127.0.0.53%lo:53 0.0.0.0:* users:((\"systemd-resolve\",pid=2,fd=13))\n")
       == [("tcp", "any", "22", "sshd"), ("udp", "loopback", "53", "systemd-resolve")], "listening, by class")
    ok(v6_state("", "") == {"global addresses": 0, "default routes": 0, "usable": 0}, "IPv6's state")
    ok(mask("a952bcbe-ec3b-4b5b-b8f9-11dae589608c") == "a952bcbe..." and "11dae589608c" not in said(
        {"code": "x", "message": "key a952bcbe-ec3b-4b5b-b8f9-11dae589608c and 0x0123456789abcdef01"})
       and "0123456789abcdef01" not in said({"message": "0x0123456789abcdef01"})
       and said({"error": {"code": "authentication_error", "details": "NOT_FOUND"}})
       == '{"code": "authentication_error", "details": "NOT_FOUND"}', "masks, and Kalshi's error envelope")
    ok(number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoTZ/TZ-57-k0-poly-second-look.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoTZ/TZ-58-other.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-58-kalshi-host.md", "CryptoReports/TZ-58-kalshi-host-report.md"],
                              OWN_TZ)[0], "NUMBER")
    ok(refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-58-kalshi-host\n")[1], "refs: this TZ's branch")
    ok(2 * -(-PEAK_BOUND * 1199 // 1000) == MEM_FLOOR and KH_FLOOR == 3321225472 and CAPTURE_FLOOR == 7795535636,
       "the floors' identities")
    ok(admits([{"start": "0.0000", "end": "1.0000", "step": "0.0100"}], Fr(1, 100))
       and admits([{"start": "0.0000", "end": "0.1000", "step": "0.0010"}], Fr(1, 100))
       and not admits([{"start": "0.0500", "end": "0.9500", "step": "0.0100"}], Fr(1, 100)), "admits")
    # the stand-in: G-RT, G-SPORT and G-STOP
    now = 1796000000.0
    lin = [{"start": "0.0000", "end": "1.0000", "step": "0.0100"}]

    def mk(t, ev, bid="0.2000", ask="0.2500", idx=0, close=now + 86400):
        return {"ticker": t, "event_ticker": ev, "market_type": "binary", "status": "active", "exchange_index": idx,
                "price_ranges": lin, "yes_bid_dollars": bid, "yes_ask_dollars": ask, "close_time": utc(close)}

    markets = ([mk("KXCRYPTO-A-1", "KXCRYPTO-A", idx=2), mk("KXMAKER-A-1", "KXMAKER-A"),
                mk("KXHIGHT-A-1", "KXHIGHT-A", bid="0.0500"), mk("KXHIGHZ-A-1", "KXHIGHZ-A", ask="0.2000"),
                mk("KXSOON-A-1", "KXSOON-A", close=now + 600)],
               [mk("KXHIGHT-B-1", "KXHIGHT-B"), mk("KXPOL-A-1", "KXPOL-A"), mk("KXSOCCER-A-1", "KXSOCCER-A")])

    def ser(t, category, volume="0.00", fee="quadratic"):
        return {"ticker": t, "category": category, "fee_type": fee, "volume_fp": volume}

    series = {"KXSOCCER": ser("KXSOCCER", "Sports"), "KXCRYPTO": ser("KXCRYPTO", "Crypto"),
              "KXHIGHT": ser("KXHIGHT", "Climate and Weather", "500.00"),
              "KXHIGHZ": ser("KXHIGHZ", "Climate and Weather", "900.00"),
              "KXSOON": ser("KXSOON", "Climate and Weather", "1000.00"),
              "KXMAKER": ser("KXMAKER", "Climate and Weather", "9999.00", "quadratic_with_maker_fees"),
              "KXPOL": ser("KXPOL", "Politics")}
    w, wc = select_w(lambda c: [x for x in series.values() if x["category"] == c],
                     lambda t: [m for page in markets for m in page if m["event_ticker"].split("-", 1)[0] == t], now)
    s, sc = select_s(iter(markets), lambda t: series.get(t), now)
    ok(w[0]["ticker"] == "KXHIGHT-B-1" and wc == {"categories": 1, "series": 3, "read": 3, "markets": 4}
       and s[0]["ticker"] == "KXSOCCER-A-1" and sc == {"pages": 2, "markets": 8, "candidates": 4, "series": 4},
       "select: class W by the volume traded as a number, a maker fee excluded; class S in the listing's order")
    ok(select_w(lambda c: [], lambda t: [], now) == (None, {"categories": 3, "series": 0, "read": 0, "markets": 0})
       and select_s(iter([[mk("KXPOL-B-1", "KXPOL-B")]]), lambda t: series.get(t), now)[0] is None,
       "select: none of a class within the bounds")
    kid = "a952bcbe-ec3b-4b5b-b8f9-11dae589608c"
    clock = [now]

    def sleep(s):
        clock[0] += s

    def run_case(**kw):
        fake = FakeKalshi(pub, kid, markets, series, **kw)
        k = Kalshi(fake, kid, seed, clock=lambda: clock[0], sleep=sleep, mono=lambda: clock[0])
        rec = roundtrip_flow(k, sleep, lambda: clock[0])
        return fake, rec, readings_of(rec)

    fake, rec, rd = run_case(refuse=("KXSOCCER-A-1",))
    ok(rd["G-RT"][0] and rd["G-STOP"][0] and rd["G-SPORT"] == "REFUSED" and fake.bad_sig == 0 and fake.v1 == 0
       and rec["rt"]["listed_after"] == 3 and rec["rt"]["gone_after"] == 3 and rec["left"] == []
       and rec["balance_resting"] == rec["balance_before"] - 1, "the round trip: G-RT and G-STOP PASS, the sports "
       "probe REFUSED, every request's signature verified, the lags read")
    ok("0123456789abcdef0123" not in json.dumps(rec, default=str) and kid not in json.dumps(rec, default=str),
       "the record carries no id whole")
    fake, rec, rd = run_case()
    ok(rd["G-SPORT"] == "ACCEPTED" and rd["G-RT"][0] and rd["G-STOP"][0], "the sports probe ACCEPTED")
    fake, rec, rd = run_case(never_list=True)
    ok(not rd["G-RT"][0] and not rd["G-STOP"][0] and rec["rt"]["listed_after"] is None
       and rec["stop"]["listed_after"] is None and rec["left"] == [], "an order never read back: G-RT and G-STOP "
       "FAIL, every order cancelled")
    fake, rec, rd = run_case(fill_on_create=True)
    ok(not rd["G-RT"][0] and rec["fills"] >= 1 and rec["positions"] >= 1, "an order filled: G-RT FAIL")
    fake, rec, rd = run_case(fail_create=True, lag_in=0)
    ok(rec["rt"].get("found_by_client_id") == 1 and rd["G-RT"][0] is False
       and rec["rt"]["create_status"] == 500 and rec["left"] == [], "a create's unknown outcome found by its "
       "client order id, cancelled, and G-RT FAIL")
    k = Kalshi(FakeKalshi(pub, kid, markets, series), kid, seed, clock=lambda: clock[0], sleep=sleep,
               mono=lambda: clock[0])
    ok(k.call("POST", "/portfolio/orders", body={}).status == 410, "the legacy write endpoint answers 410")
    # the hook
    for what, fn in (("an AF_INET6 socket", lambda: socket.socket(socket.AF_INET6, socket.SOCK_STREAM)),
                     ("a lookup in any family", lambda: socket.getaddrinfo(K_HOST, 443)),
                     ("a lookup of Kalshi's host in this mode", lambda: socket.getaddrinfo(K_HOST, 443,
                                                                                           socket.AF_INET)),
                     ("a write outside the work tree", lambda: open("/etc/tz58-selftest", "w")),
                     ("a listing under a capture's store", lambda: os.listdir(CAPTURE_MARK)),
                     ("the private key read in this mode", lambda: MODE.__setitem__(0, "host") or open(KEYFILE))):
        try:
            fn()
            ok(False, "the hook refuses %s" % what)
        except GuardError:
            ok(True, "the hook refuses %s" % what)
        finally:
            MODE[0] = "selftest"
    shutil.rmtree(TMP)
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "methods": (1, mode_methods), "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim),
         "host": (2, mode_host), "venues": (0, mode_venues), "files": (0, mode_files), "sshd": (0, mode_sshd),
         "verify": (0, mode_verify), "keygen": (0, mode_keygen), "keyid": (1, mode_keyid), "auth": (0, mode_auth),
         "roundtrip": (0, mode_roundtrip), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-58 %s %s, %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        out("PEAK %d bytes; refused by the hook %d; lookups %d; requests %d; exit %s" % (
            peak, len(REFUSED), COUNTS["lookups"], COUNTS["requests"], rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```
