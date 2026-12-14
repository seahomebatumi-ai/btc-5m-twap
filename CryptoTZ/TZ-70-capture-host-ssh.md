# TZ-70 — The capture host's SSH by key alone, and the recorder retired: the recorder's unit disabled and stopped, its store kept as data; root's login on the capture host read — sshd's configuration in force, every login account's keys and password state, the logins the journal accepted; and where root takes a password, the Boss's own key from Termius added and proved by his login, then root by key alone by a drop-in sorted first, under a guard that his next login by that key confirms

**Canonical filename:** `TZ-70-capture-host-ssh.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** sshd's configuration changed under a guard on the host the session itself runs on,
the Boss's key added to root's, and a unit stopped.

**Required System Map revision:** `2026-12-14-b`, which ships with this TZ: the Boss uploads `SYSTEM-MAP.md` and this
file in one upload onto `main` at `b3dabbb`, which carries revision `2026-12-14-a`. The revision moves no row and no
anchor (CANON hard rule 17).

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), read in full: §0 and its table, with its
notes on `research/recorder/` and the unit files; §1; §2.3; §3, the units — `btc-recorder.service` — and the trees on
the host, the Executor's access to the Kalshi host among them; §6, its rows — each by its name — host; host identity,
for TZ host gates; language; git remote; egress; disk; disk floors and caps, as each code reads them; memory; process
supervision; sandbox limit — network; sandbox limit — destructive actions; and harness — background output; §7 items 77,
82, 84, 91, 95, 118, 119, 124, 131, 137, 138, 144, 150, 156, 167, 174, 175, 183, 188, 189, 212, 219, 228, 235, 237,
240, 247, 249 and 253; §9, the rows O4 and O15.

**Host gate:** §0.3 — the capture host, by map §6's host identity, with its interpreter, `gh`, the tools B-SSH runs and
the date. It reads nothing of any capture but §0.3's counts and the recorder's manifests, which carry counts alone
(map §2.3).

**Written authorization (contract §10).** **No request of any venue**, and no request of any kind from the instrument:
its hook refuses every socket. On the capture host: **`systemctl disable --now btc-recorder.service`** (B-RECORDER);
**root's `authorized_keys` appended with the Boss's public key, and the drop-in
`/etc/ssh/sshd_config.d/00-btc-5m-twap.conf` installed, `ssh.service` reloaded and a transient timer of systemd's,
`tz70-ssh-revert.timer`, armed and stopped** — each by B-SSH, the Boss's own paste, and undone by it or by that timer
where his next login does not confirm it (§1.4); `ssh` to this host's own sshd by the probe alone, offering no key and
answering no prompt; `git` and `gh` as §3 names them. Nothing on the Kalshi host and no connection to it.

**Money.** None. Nothing trades, nothing moves.

**Before EXECUTE:** the Boss has his phone at hand — **Termius** — for about 10 minutes within the run's first two
hours.

**When:** any day and hour: this run touches no venue, so no window of the venue's binds it. About 90 minutes, the
Boss's part about 10, most of the rest the journal's read (§6).

**What this TZ is.** **Two steps on the capture host that map §9 O15 holds, in one run.** **The recorder retires**: it
has captured nothing since about 13:55 UTC on 2026-11-30, when the venue's price feed began to ask for a Chainlink key
it does not send, and no open track reads it (map §7 items 188 and 247 (6)) — its unit disabled and stopped, its store
kept as data. **And root's login on the capture host becomes key-only**: the studio's architect reported that the
capture host takes root's password (map §7 item 235), and this host holds the Executor's keys to the Kalshi host —
**a root password guessed here is root on every host of the project.** No TZ has read this host's `sshd`; this one
reads it first, and **changes it only where root takes a password, only after the Boss's own key — made in Termius,
its private half never leaving his phone — is added and proved by his own login, and only under a guard** that
restores the last state within ten minutes unless his next login by that key confirms the change (map §7 item 183's
rule). **Vultr's console stays his way in by password**: it is not `sshd`.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz70-work /root/tz70-work/logs /root/tz70-work/state; echo "exit=$?"
```

`exit=0` proves none existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz70-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument, staged

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, with this script,
verbatim, its one argument the destination, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz70-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-70-capture-host-ssh.md"
DEST = sys.argv[1]
WANT = {"research/tz70-capture-host-ssh.py": "e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07"}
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
assert sorted(found) == ["research/tz70-capture-host-ssh.py"], sorted(found)
for name in sorted(found):
    data = found[name]
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    path = os.path.join(DEST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "xb") as fh:
        fh.write(data)
    print(path, data.count(b"\n"), len(data), hashlib.sha256(data).hexdigest())
EOF
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz70-capture-host-ssh.py` | 2,256 | 117,502 | `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` |

**This table is the one place the instrument's lines, bytes and hash are written**; every other section names it
(map §7 item 249 (1)). The staged instrument runs §0.2's `fingerprint` and §0.5's `number` and `refs`, written
**`I0`**: `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/stage/research/tz70-capture-host-ssh.py`, run
from `/root/tz70-work` — every mode but `selftest` asserts that its current directory is the work tree (`main`). It
needs the standard library alone. **Its self-test runs first, before any other mode** (map §7 item 240): `I0 selftest`
into `logs/01-selftest.log`, **`SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`**; anything else is
BLOCKED. It makes its own tree, `/root/tz70-work/selftest-tmp`, and removes it.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log`, performs contract §1 steps 3 and 4 against `SYSTEM-MAP.md` and the
files of its §0 table in the primary checkout `/root/btc-5m-twap`: revision `2026-12-14-b`; the six anchors, `A2`, `A4`,
`A5` and `A6` re-derived as the first 12 hex characters of their files' SHA-256; the table's **96** rows each printed in
lines, bytes and SHA-256 — **93** `frozen` rows asserted equal to the map, **2** `tracked`, **1** `reported`; the map's
own lines, bytes and SHA-256; and **two literals** — `RECORDER_UNIT_SHA` against the `frozen` row of
`deploy/systemd/btc-recorder.service`, and `SSHD_SHA256` against the drop-in's own text, `SSHD_TEXT`
(`literal_reading`). It prints `FINGERPRINT PASS: revision 2026-12-14-b; anchors 6 of 6, 4 re-derived; rows 96: frozen
93 of 93 equal, tracked 2, reported 1; literals 2 of 2 equal` or stops at the first mismatch, which is BLOCKED.

### 0.3 Host gate — the capture host

From `/root/btc-5m-twap`, with `S` first set to the scratchpad directory the session's system prompt names, output
verbatim into `logs/03-host-gate.log`:

```
date -u; date -u +%s
nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
uptime -s
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service ssh.service ssh.socket -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp -p Result
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-recorder /root/btc-forensics
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
command -v sshd ssh tmux journalctl systemd-run timeout
tmux -V; sshd -V 2>&1 | head -n 1
test -e /tmp/tmux-0/btc-tz70; echo "btc-tz70 socket exit=$?"
test -e /etc/ssh/sshd_config.d/00-btc-5m-twap.conf; echo "drop-in exit=$?"
grep -c '^Host kalshi-host$' /root/.ssh/config
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c` prints at least `1`. With H1 this is map §6's
  host identity.
- **H3** — the interpreter prints `3.12.` (map §6, language).
- **H4** — `gh auth status` counts at least `1` login: the pull request's route (map §6, git remote).
- **H5** — `command -v` prints six paths, one for each of `sshd`, `ssh`, `tmux`, `journalctl`, `systemd-run` and
  `timeout`, and `tmux -V` prints a version: B-SSH runs them (§1.4).
- **H6** — `btc-tz70 socket exit=1`: no tmux server of this TZ stands; and `drop-in exit=1`: no file at the drop-in's
  path.
- **Memory gate** — `MemAvailable` at least `119,900,000` bytes (§0.4) at the first read above or, where it is below, at
  one of four more reads 60 s apart, the last deciding, run as a background command of the session (map §7 items 137 and
  228) and appended to the same log:

```
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 119900000 ] && break; done >> /root/tz70-work/logs/03-host-gate.log
```

- **Disk gate** — `avail` at least `4,461,691,000` bytes (§0.4).

Any of these eight failing is BLOCKED. **The rest is printed and carries no threshold:** the seven units — the
recorder's state is §3.4's to read, and a recorder already disabled is §1.6's row; `telemetry-watch`'s state, on which
map §6's headroom is conditional; the recorder's store and the forensic store beside `df`; **free space over the
recorder's floor** — `avail` − `2,000,000,000` (map §7 item 175); sshd's version; `^Host kalshi-host$`'s count, which
nothing of this run touches; the worktrees; and the listing of the directory that holds the session's own, whose UUID
directories `I scratch` names live or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`119,900,000`** bytes: twice `PEAK_BOUND`, `50,000,000`, at the host's ratio
TZ-37 measured, `1.199` — `2 × ⌈50,000,000 × 1.199⌉ = 119,900,000` (map §6 memory; §7 items 131 and 156).
`PEAK_BOUND` bounds every peak this file's modes reached in the Architect's runs under Python 3.12.3 on 2026-12-14 —
`selftest` `25,042,944` to `25,231,360` bytes, every other mode in the harness `24,432,640` to `24,805,376` — and the host's last measured peaks of the capture modes this file takes from TZ-73's,
`29,298,688` to `45,985,792` (TZ-73's §0.4). TZ-73 read `MemAvailable` `204,356` kB at its §0.3 and `171,076` kB at its
close (its report).

**Disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while `reclaim` copies (`DISK_FLOOR`), and
at least **`4,461,691,000`** at §0.3. **The floor:** the recorder's, `2,000,000,000` free, below which it stops itself,
not restarted (map §2.3, §6 disk floors), and one day of the fastest drain map §6 records on this host, the consumer's
`2,361,691,000` bytes a day — TZ-73's floor. **The gate:** the floor and this run's bound, `100,000,000` — the stage,
117,502 bytes; the worktree's checkout, about `28,000,000`; the logs and the state, under `5,000,000`; and §9's forensic
copies of them. TZ-73 read `8,551,788,544` bytes free at its close (its report).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log`: **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-70-capture-host-ssh.md` and no other file whose name begins with `TZ-70-`, and `CryptoReports/` none (CANON
hard rule 2); `FAIL` is BLOCKED. Then `I0 refs`, into `logs/05-refs.log`: `origin`'s refs by kind — map §1 read `385`
lines on 2026-12-14 — and **BLOCKED** where `refs/heads/tz-70-capture-host-ssh` already exists.

---

## 1. Why this TZ exists, and what it decides

### 1.1 The state

**The recorder** — `btc-recorder.service`, enabled and running since 2026-11-14, `MemoryMax` `512M`, its code
`/root/btc-recorder-svc` at `e3975b5`, its store `/var/lib/btc-recorder/` (map §2.3; §3, the units). **From 2026-11-30
00:00 UTC the venue's price feed asks every subscription to name its provider and a Chainlink key** (CANON §1.1; map §7
item 188), and the recorder sends neither: of the `2,337` intervals with a manifest since that instant, `167` hold any
message, none since about 13:55 UTC that day (TZ-60's read; map §7 item 247 (6)). **Every track it served is closed**
(CANON PART II), and the Architect decided on 2026-12-08 that it retires — TZ-70, the next TZ on the capture host,
disables and stops its unit and keeps its store as data (map §7 items 188 and 247 (6); §9 O15).

**The capture host's `sshd`** — never read by any TZ (map §7 item 235). The studio's architect, relaying through the
Boss on 2026-12-05, reports that it takes root's login by password. **Vultr's Ubuntu image offers root `publickey,
password`**: the Kalshi host did — `50-cloud-init.conf` with `PasswordAuthentication yes`, `sshd_config` with
`Include /etc/ssh/sshd_config.d/*.conf` at its line 12 and `PermitRootLogin yes` at its line 132 (TZ-58's report) —
until TZ-58's B-SSH, and took `1,385` failed attempts in its first ten hours (map §7 item 212). **This host holds the
Executor's key to the Kalshi host** (map §3, the trees on the host), so a password guessed here is root there too, and
on the trading key KM1 signs with. **The Boss reaches this host from Termius on his phone** — every paste of his in
this project's TZs runs "in Termius on the server in Warsaw, under root" — by a password, as far as any record shows;
TZ-51 offered him a key of Termius's own for the live host (its §1.8), and no TZ has read whether he made one. Until this
run, the capture host's root password is given to no one (map §7 item 237 (3)).

### 1.2 The recorder retired — decided

**B-RECORDER is the recorder's own stop, K-20R, `systemctl disable --now btc-recorder.service`** (map §2.3), the
Executor's attempt first and, refused by the session's classifier, the Boss's paste (§3's rule). Before it, `recorder
before` reads and prints the unit's state, the processes on its command line — `/root/tz04a-env/venv/bin/python -B -u
recorder.py`, whole — its unit file against map §0's row, and **the feed since 2026-11-30 00:00 UTC from the
manifests alone** — intervals, those holding any message, by stream, and the last holding one — which carry counts and
no price, size or outcome (map §2.3, the manifest exception). After it, **G-RECORDER**, `recorder after`: the unit
inactive and disabled, `MainPID` `0`, no process on its command line, its unit file kept byte for byte — **5 of 5**.
**Kept, as data:** its store `/var/lib/btc-recorder/`, which map §6's host identity reads, its worktree
`/root/btc-recorder-svc`, its unit file under `/etc/systemd/system/` and its interpreter. The recorder runs nothing
but its capture, so no other unit depends on it; its stop frees up to its `MemoryMax`, `512M`, on a host of `1` GB.

### 1.3 sshd read first — `ssh before` and G-PRE — decided

`ssh before`, the Executor's, changes nothing. It reads and prints, never an address, a password hash, a private key or
a key's comment:

1. **What is in force**: `sshd -t`; `sshd -T -C user=root,host=tz70.invalid,addr=192.0.2.70` — a connection from an
   address of TEST-NET-1, which no host has, so that a `Match` on the Boss's own address could not hide behind it —
   its port, `permitrootlogin`, `pubkeyauthentication`, `passwordauthentication`, `kbdinteractiveauthentication`,
   `authenticationmethods`, `usepam`, `permitemptypasswords`, `authorizedkeysfile` and `maxauthtries`; and the same for
   every other account with a login shell, its password methods.
2. **Where it comes from**: `sshd_config`'s `Include` lines and every line that sets an authentication keyword, with
   their numbers; every `Match` line in sshd's files, counted; every drop-in by name, state, SHA-256 and the
   authentication keywords it sets; `ssh.service` and `ssh.socket`.
3. **What is offered**: the methods sshd offers root, read by a connection from this host to its own sshd — loopback
   first, then each global address of the host, never printed — that offers no key and answers no prompt (TZ-58's
   method, map §7 item 183).
4. **Who may log in**: every account with a login shell, its uid, shell and **its password's class alone** — `P` a
   usable hash, `L` locked, `NP` empty — read from `/etc/shadow`, whose field is printed nowhere; and **every key of
   root's and every login account's `authorized_keys` and `authorized_keys2`**, by type, bits and fingerprint, and
   whether it carries options or a comment — never the comment.
5. **Who did log in**: `/var/log/btmp`'s failed records, by its size; and **every login sshd accepted in the journal**,
   from its first entry — by account and method: the count, the count of distinct addresses, the first and the last;
   and by key, of the logins by key — never an address.

**G-PRE** reads those facts (`pre_verdict`): **`KEYONLY`** — `sshd -t` passing, and root and every login account
refused a password and keyboard-interactive, root's `permitrootlogin` not `yes`, and neither method offered: **nothing
to change**; **`OPEN`** — B-SSH may run; **`HOLD`**, with every reason — `sshd -t` failing; `sshd -T` unreadable; **no
`Include` of `/etc/ssh/sshd_config.d/*.conf` before every line of `sshd_config` that sets a password keyword**, so that
the drop-in would not win; **a `Match` line in sshd's files**, which could undo the drop-in for some connections; the
drop-in standing already; the guard not inactive; the journal unreadable; **an account other than root that logged in
by a password or keyboard-interactive** — someone the change would lock out, whom this run cannot ask; the methods
unreadable; the drop-ins' directory unreadable.

### 1.4 B-SSH — the Boss's key first, proved by his login, then root by key alone under a guard — decided

**B-SSH is the Boss's by its nature**: his key's public line and his own two logins are its inputs, and no other hand
can give them. **His key is made in Termius on his phone**, so its private half never leaves it — a key made by the
Executor would put a private key on a server and in the session's text (TZ-51 §1.8). He pastes one line in Termius on
this host, under root; it runs the instrument's `boss` **in a tmux server of its own**, `tmux -L btc-tz70`, so that
leaving Termius for its key list or for a new connection leaves the run and its question standing, and the same line
attaches again — **bounded by `timeout --foreground 3600`** (map §7 item 189). In this order, every step gated on the
one before it:

1. **Its preconditions read again** — G-PRE's `OPEN` from `ssh before`'s record; `sshd -t`; the drop-in and its
   temporary file absent; the guard inactive; the `Include` first and no `Match` — any one moved is **`REFUSED`**,
   nothing changed.
2. **His public key**, asked at his terminal, three tries: **one line, a key of type ED25519, ECDSA or RSA of `3,072`
   bits or more, no options, its blob naming its type** (`pubkey_line`) — a private key's line, two lines or another
   type refused with its reason, and what a refused paste left on the terminal discarded. **Appended to root's
   `authorized_keys`** — the file replaced by exclusive create, `fsync` and rename at `0600`, every line it held kept,
   the line written as its type, its key and the comment `boss-termius-tz70`, never his own comment — unless the key is
   there already.
3. **His login by that key, proved** — he opens a new connection in Termius; the journal is read every `3` s for
   sshd's acceptance of root **by publickey with that key's fingerprint**, from the instant the key was added, for at
   most `900` s; a login by password in the meantime is told him once — Termius uses the key only where the host's
   entry names it. **None within `900` s is `NOKEY`, and nothing has changed but his public key added.**
4. **The guard armed before the drop-in** — `systemd-run --collect --unit=tz70-ssh-revert --on-active=600`, a
   transient timer of systemd's that `600` s later removes the drop-in and reloads sshd, so that it outlives the paste,
   the session and Termius; read `active` before anything else; not armed is **`FAILED`**, nothing installed.
5. **The drop-in installed** — `00-btc-5m-twap.conf`, `0644`, from `SSHD_TEXT` at `SSHD_SHA256`, written under its
   temporary name and renamed into place: `PasswordAuthentication no`, `KbdInteractiveAuthentication no`,
   `PermitRootLogin prohibit-password` — TZ-58's three lines (map §7 item 183), sorted before `50-cloud-init.conf`
   because sshd keeps the first value it reads of a keyword; then **`sshd -t`**, then **`ssh.service` reloaded where it
   runs**; then `sshd -T -C` for root from TEST-NET-1 asserted to read `passwordauthentication no`,
   `kbdinteractiveauthentication no`, `permitrootlogin without-password` and `pubkeyauthentication yes`, and the
   methods offered asserted `publickey` alone. **Any of them failing undoes every change at once** — the drop-in
   removed, sshd reloaded, the guard stopped — **`FAILED`**.
6. **His next login by that key, confirming** — he opens one more new connection in Termius; the journal is read for
   an acceptance of root by publickey with that fingerprint **after the reload and after his first login**, for at
   most `540` s, inside the guard's `600`. **Seen: the guard stopped and read inactive, the drop-in read at its
   SHA-256 — `CONFIRMED`.** **Not seen: every change undone at once — `RESTORED`** — and were the paste gone, the guard
   undoes it at its `600` s. **An interruption after the guard is armed undoes every change — `ABORTED`.**

Its last log line is **`B-SSH <VERDICT> exit=<n>`**: `CONFIRMED` `0`, `NOKEY` `4`, `RESTORED` `5`, `FAILED` `6`,
`ABORTED` `7`, `REFUSED` `8`. **Nothing but `CONFIRMED` leaves a change but his public key**, which grants nothing a
password did not. Its log, `logs/35-B-SSH.log`, holds no key's text, no address and no line he typed; its record,
`state/ssh-boss.json`, the key's fingerprint and the instants. **What stays the same whatever it reads:** root's
password — Vultr's console takes it, and it is not `sshd`; every session already open — a reload ends none; the
Executor's own session, which is no SSH login; this host's access to the Kalshi host, which is outgoing; GitHub over
HTTPS; the remote-control `claude` processes; the advisor and the liquidation guard.

### 1.5 G-SSH — after

`ssh after`, the Executor's, reads 1 to 4 of §1.3 again — the journal's full read is `before`'s alone — and judges,
**where B-SSH ran, G-SSH, 6 of 6**: **K1** the drop-in at `SSHD_SHA256`, `0644`, root's; **K2** for root from an
address outside, the four values B-SSH asserted; **K3** every login account refused a password and
keyboard-interactive; **K4** `publickey` alone offered; **K5** the guard inactive and `sshd -t` passing; **K6** the
Boss's key among root's and **his login by it after the reload** in the journal. **Where G-PRE read `KEYONLY`**, it
judges **G-SSH KEYONLY**: the same refusal of a password, as before.

### 1.6 The outcomes, fixed before the run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing on the host has changed; the Architect writes TZ-70a |
| the recorder disabled already at §3.4 | B-RECORDER is not run; `recorder after` judges G-RECORDER all the same |
| **G-RECORDER FAIL** | the report names each condition that failed; the run goes on to §3.5; the verdict decides |
| **G-PRE `KEYONLY`** | **nothing changes in sshd**; B-SSH is not handed; §3.7's `ssh after` judges G-SSH KEYONLY |
| **G-PRE `HOLD`** | **B-SSH is not handed**; nothing changes; the report names every reason; the verdict decides — TZ-70a, its remedy named |
| **G-PRE `OPEN`, B-SSH `CONFIRMED`, G-SSH PASS** | **root by key alone, kept** |
| B-SSH `NOKEY`, `RESTORED`, `FAILED` or `ABORTED` | nothing changed but his public key added; the Executor asks the Boss once whether to run it again — at most three runs in all (§3.6); after the third, or his «нет», §3.7 reads the state and the verdict decides |
| B-SSH `REFUSED` | its preconditions moved since `ssh before`; not handed again; the verdict decides |
| B-WAIT's bound — `120` minutes from a hand-over, no run ended | B-SSH not run, or still standing: §9's B-TMUX ends a server that stands, whose guard, where armed, restores sshd by itself; the report says so |
| B-SSH `CONFIRMED`, G-SSH FAIL | the report names each K that failed; the drop-in stays in force; the verdict decides |

### 1.7 What runs

On the capture host, the instrument's `selftest`, `fingerprint`, `number`, `refs`, `scratch`, `recorder before`,
`recorder after`, `ssh before`, `ssh after` and `reclaim` — the Executor's; **`boss`, in B-SSH — the Boss's**; and any
block the session's permission classifier refuses, verbatim (§3's rule).

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz70-capture-host-ssh.py` — new, byte for byte Appendix A's, on branch `tz-70-capture-host-ssh`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-70-capture-host-ssh-report.md` — straight to `main`, in one commit. **The one path pushed to
   `main`.**

**Remote objects it creates:** the branch and its pull request.

**Host paths it may write — the capture host alone:** `/root/tz70-work/**`; `/root/btc-forensics/`, by exclusive create
only (§9); in the primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its
`CryptoReports/` for the report; **by B-RECORDER, the recorder's unit's enablement** — `systemctl disable --now` removes
its link under `/etc/systemd/system/multi-user.target.wants/`; **by B-SSH alone: `/root/.ssh/authorized_keys`**, replaced
through `/root/.ssh/authorized_keys.tz70`, and `/root/.ssh` made `0700` where it is absent; **`/etc/ssh/sshd_config.d/
00-btc-5m-twap.conf`**, written through `00-btc-5m-twap.conf.tz70` and removed by B-SSH's undo or by its guard;
`ssh.service` reloaded; the transient `tz70-ssh-revert.timer` and its service; **the Boss's tmux server `btc-tz70`** and
its socket `/tmp/tmux-0/btc-tz70`, removed by §9.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written by the instrument** — the
   chain book's, the pair book's and the reward book's stores, both archives' state, the advisor's and the liquidation
   guard's trees and credentials, the recorder's worktree, **the Kalshi host's access key and its pair** (`PROTECTED`),
   its hook refusing each; **of the recorder's store, `recorder` lists `/var/lib/btc-recorder/btc-updown-5m` and opens
   each interval's `manifest.json` to read, and nothing else** — no quote, stream, document or `runtime.jsonl`. **Of
   root's SSH files the instrument opens `authorized_keys` and `authorized_keys2` alone** — never `config`,
   `known_hosts` or a key — and lists none; **no host's private key is opened**; `/etc/shadow` is opened by `ssh`
   alone and only its password field's class printed. **Named exemptions, shell reads alone:** §0.3's `df`, `find`,
   `grep -c` and `du -sb` of the recorder's store, and its `grep -c` of root's SSH configuration and `test -e` of the
   drop-in.
3. **No unit is signalled, started, stopped, enabled, disabled or changed but these:** `btc-recorder.service`,
   disabled and stopped by B-RECORDER; `ssh.service`, reloaded by B-SSH and by its guard; the transient
   `tz70-ssh-revert.timer` and its service, made by B-SSH and stopped by it, or run once by themselves. The advisor,
   the liquidation guard, the reward book's archive's timer and every other unit are not touched; **the remote-control
   `claude` processes and their tmux session `crypto-rc` are no TZ's** (map §3, the trees on the host).
4. `/etc/ssh/sshd_config` and every drop-in but `00-btc-5m-twap.conf` are not modified; **root's `authorized_keys` is
   changed by B-SSH alone, one line added and every line it held kept**; no other account's files are touched; **root's
   password is not changed**. `/root/tz04a-env/`, `/root/tz01-env/`, the recorder's store and every tree of map §3 are
   not modified; `/root/btc-forensics/` only by §9's exclusive create.
5. **Requests:** none from the instrument — its hook refuses every socket, lookup and connection in every mode; `ssh`
   from this host to its own sshd by the probe alone, as §1.3 says; `git` against `origin`, `gh` for the pull request
   and §0.3's `gh auth status`. **No other request** — no venue, no Telegram, no Kalshi, no connection to the Kalshi
   host — and these bind every request of the session, the Executor's own included (map §7 item 77).
6. **No process** but those the instrument's hook allows its mode — `git` and `stat` in the capture modes as TZ-73's;
   `systemctl` in `recorder`; `sshd`, `ssh`, `systemctl`, `journalctl` and `ip` in `ssh`, and `systemd-run` beside
   them in `boss`; in `selftest`, its own stand-ins of `sshd`, `ssh`, `systemctl`, `journalctl`, `systemd-run` and
   `ip` — scripts of its temporary tree on `PATH`, run under the policy of the mode that runs them; the shell's own
   commands as §0, §3 and §9 name them; and **the Boss's B-SSH line**: `tmux`, `timeout`, the interpreter and `read`.
7. Nothing is pushed to `main` except the report, the first list's item 2.
8. **No price, size or outcome of any market is printed or written** — the manifests the instrument reads carry counts.
9. **No address, password hash, private key, key comment or token is printed or written**: every text of the host's a
   mode prints passes `mask`, which masks every IPv4 address; G-PRINT reads every log (§3.8). **This binds the
   Executor's own reads** (map §7 item 118): no file of the store, of `/etc/ssh`, of `/root/.ssh` or of the journal is
   printed by any command but the instrument's modes and §0.3's.
10. No dataset, archive or binary enters git history; nothing goes to a Release (map §7 item 167): the logs and the
    state go to the forensic store.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/wt/research/tz70-capture-host-ssh.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz70-work`. Every command's output goes to `logs/`, one file per
step, and is quoted in the report. **On a BLOCK before §3.1**, §9 runs B-RECLAIM-OWN without its `worktree remove`; **on
a BLOCK or a FAIL after it**, the run goes to §1.6's row, then §3.8 and §9, skipping every step that needs a PASS it
lacks.

**Where the session's permission classifier refuses a command of a block named B-…**, the Executor prints the block
unchanged with one line in Russian — «Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите
Enter.» — the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it through the logs
it appends — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and 144). **No block waits
in the session's foreground** (map §7 item 228): a block whose text waits, or whose read may outlast the session's
command bound, runs as a background command of the session, its output to its logs. **Where the session's container
restarts and loses a background command** (map §6, harness — background output), the Executor runs the same block
again: `ssh before` and B-WAIT each append under a new `date -u` line.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-70-capture-host-ssh /root/tz70-work/wt origin/main
install -m 0644 /root/tz70-work/stage/research/tz70-capture-host-ssh.py /root/tz70-work/wt/research/tz70-capture-host-ssh.py
sha256sum /root/tz70-work/wt/research/tz70-capture-host-ssh.py /root/tz70-work/stage/research/tz70-capture-host-ssh.py
git -C /root/tz70-work/wt add research/tz70-capture-host-ssh.py
git -C /root/tz70-work/wt commit -m "TZ-70: the capture host's SSH by key alone, and the recorder retired - research/tz70-capture-host-ssh.py"
git -C /root/tz70-work/wt diff --numstat origin/main HEAD
git -C /root/tz70-work/wt push -u origin tz-70-capture-host-ssh; echo "push exit=$?"; date -u
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-70-capture-host-ssh
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's table's hash twice; `--numstat` prints one line — the table's line
count, `0` and the instrument's path; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the
pull request with `gh pr create --base main --head tz-70-capture-host-ssh`, its title the commit's, into
`logs/31-pr.log`.

### 3.2 The self-test, from the worktree

`I selftest` into `logs/32-selftest.log`: **`SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`** — the
capture modes' readings as TZ-73's; the Boss's key line, every refusal and ssh-keygen's fingerprints; sshd's files read
as Vultr's image ships them; `sshd -T`'s text; the acceptances, the addresses counted and never kept; G-PRE on every
reason; G-RECORDER and G-SSH on every condition; the hook on forty-one events; **then every mode the host runs, under
its own audit policy, on trees of its own, `sshd`, `ssh`, `systemctl`, `journalctl`, `systemd-run` and `ip` stood in by
scripts on `PATH`** (map §7 items 219 and 240) — `recorder` before and after; `ssh before` reading `OPEN` on Vultr's
files, `HOLD` on a `Match`, on another account's password, on `sshd -t` failing and on no methods offered, and
`KEYONLY` on a host already key-only; **`boss` through `CONFIRMED`, `NOKEY` — a login by another key not his among
them — `RESTORED`, `FAILED` on `sshd -t` and on the guard not armed, `ABORTED` on an interruption after the guard and
on three lines refused, and `REFUSED` on every `HOLD` and once the drop-in stands**; **`boss` at a real
pseudo-terminal** — a child whose controlling terminal is a new pseudo-terminal, the key typed once its screen asks,
his two logins made once it tells him — `CONFIRMED` (map §7 item 189); `ssh after` on each; and the methods read from
the host's global address where loopback is closed, the address printed nowhere.

### 3.3 The directories beside this session

`I scratch "$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above
`$S` — names each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for
the earlier ones alone, one paste:

```
cd /root/tz70-work && date -u >> logs/33-reclaim-scratch.log && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/wt/research/tz70-capture-host-ssh.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 The recorder — `recorder before`, B-RECORDER and G-RECORDER

`I recorder before` into `logs/34-recorder-before.log` (§1.2). **Where it prints `UnitFileState=disabled` and
`ActiveState=inactive`**, B-RECORDER is not run, and `I recorder after` runs alone into `logs/34-recorder-after.log`
(§1.6). **Otherwise B-RECORDER**, the Executor's attempt first and, refused, the Boss's paste:

```
cd /root/tz70-work && { date -u +%FT%T.%NZ; systemctl disable --now btc-recorder.service; echo "disable exit=$?"; } >> logs/34-B-RECORDER.log 2>&1; nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/wt/research/tz70-capture-host-ssh.py recorder after >> logs/34-recorder-after.log 2>&1; echo "recorder after exit=$?" >> logs/34-recorder-after.log; tail -n 9 logs/34-recorder-after.log
```

**G-RECORDER PASS: 5 of 5**, `recorder after exit=0` (§4.3). `systemctl disable --now` returns once the unit has
stopped; the recorder closes its open interval as it stops, so the store's count may grow by one before it is still.

### 3.5 `ssh before` and G-PRE

`I ssh before`, run as a background command of the session — the journal's read may take minutes (§6):

```
cd /root/tz70-work && date -u >> logs/35-ssh-before.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/wt/research/tz70-capture-host-ssh.py ssh before >> logs/35-ssh-before.log 2>&1; echo "ssh before exit=$?" >> logs/35-ssh-before.log
```

The Executor reads the log until `ssh before exit=` is its last line — in calls of at most 570 s — then reads **`G-PRE
OPEN`**, **`G-PRE KEYONLY`** or **`G-PRE HOLD`** with its reasons, and takes §1.6's row. **Only `OPEN` hands B-SSH.**

### 3.6 B-SSH — the Boss's — and B-WAIT

**First B-WAIT**, run by the Executor as a background command of the session, **`N` written in its text before it is
run: the run it waits for — `1` at the first hand-over, `2` and `3` at a second and a third**. It counts B-SSH's runs
that ended — its log's final lines — once a minute, at most 121 times, until there are `N`, then appends those final
lines to its own log. It prints no other line of B-SSH's log:

```
cd /root/tz70-work && N=1 && date -u >> logs/36-wait.log && echo "waiting for run $N of B-SSH to end" >> logs/36-wait.log && k=0 && while :; do n=$(grep -c -E 'B-SSH [A-Z]+ exit=[0-9]+$' logs/35-B-SSH.log 2>/dev/null); n=${n:-0}; echo "read $k $(date -u +%T): runs ended $n" >> logs/36-wait.log; [ "$n" -ge "$N" ] && break; [ "$k" -ge 120 ] && break; k=$((k + 1)); sleep 60; done; grep -E 'B-SSH [A-Z]+ exit=[0-9]+$' logs/35-B-SSH.log >> logs/36-wait.log; tail -n 3 logs/36-wait.log
```

**Then B-SSH**, handed to the Boss with this text, in Russian, and the line under it, which he runs in Termius on the
capture host under root:

> **Вход на сервер в Варшаве — только по ключу. Около 10 минут, нужен Termius.**
> 1. В Termius: **Keychain → + → Generate Key**, тип **ED25519** → Save. Если ключ уже есть — возьмите его.
> 2. **Hosts → сервер в Варшаве → Edit → Key**: выберите этот ключ. Пароль не трогайте.
> 3. На сервере в Варшаве (Termius, под root) вставьте строку ниже целиком и нажмите Enter. Окно попросит
>    **публичный** ключ: в Keychain у этого ключа нажмите **Copy public key**, вставьте и нажмите Enter.
> 4. Окно скажет открыть **новое подключение** к серверу в Варшаве — откройте его (Hosts → сервер в Варшаве), затем
>    вернитесь в первое окно. Потом оно попросит **ещё одно** новое подключение — откройте и его.
> 5. В конце будет «Подтверждено…». Если Termius отключился — вставьте ту же строку снова: окно продолжит с того же
>    места. Консоль Vultr с паролем root работает как прежде. Напишите «готово».

```
tmux -L btc-tz70 -f /dev/null -u new-session -A -s ssh -c /root/tz70-work "timeout --foreground 3600 /root/tz04a-env/venv/bin/python -B /root/tz70-work/stage/research/tz70-capture-host-ssh.py boss; read -r -t 120 -p 'Enter закроет это окно. ' _"
```

**Its server is this run's alone** — socket `/tmp/tmux-0/btc-tz70`, none of tmux's configuration read, so its mouse
stays off and his touch selects text; `-u` draws Russian whatever his locale; `-c` starts it in the work tree, which
`boss` asserts; a dropped connection leaves the session and its question standing, and the same line attaches again
(`-A`). It runs the stage's copy of the instrument, byte-identical to the worktree's (§3.1). **Where a run ends other
than `CONFIRMED` or `REFUSED`** and fewer than three have run, the Executor asks the Boss once, in Russian, «Не
получилось: <причина> — ничего не изменено, пароль работает. Повторить? Если да — та же строка ещё раз.», the reason
`входа по ключу не было` for `NOKEY`, `второго входа по ключу не было` for `RESTORED`, `ошибка на сервере` for
`FAILED`, `прервано` for `ABORTED`; where the window shows «Enter закроет это окно.», he presses Enter first; the
Executor writes `N` one higher into B-WAIT, runs it, and hands the line again with its text. **His «нет», the third
run, `REFUSED` or B-WAIT's bound** is §1.6's row.

### 3.7 `ssh after` and G-SSH

`I ssh after` into `logs/37-ssh-after.log`: §1.5 — **`G-SSH PASS: 6 of 6`** where B-SSH ran; **`G-SSH KEYONLY PASS`**
where G-PRE read `KEYONLY`; run whatever B-SSH read, and where G-PRE read `HOLD`, printed and judged FAIL, a read of
the state left unchanged.

### 3.8 The closing reads, and G-PRINT

§0.3's commands again into `logs/38-host.log` — the recorder's unit now `inactive`, `disabled`, where B-RECORDER ran;
`drop-in exit=0` where B-SSH confirmed; `btc-tz70 socket exit=` printed, §9's to remove — and `git -C /root/btc-5m-twap
ls-remote origin` into `logs/38-refs.log`, printed, the branch now among them; `I refs` is not run again, its assert
being the branch's absence. Then, into `logs/38-print.log`:

```
cd /root/tz70-work && grep -H -c -E '([0-9]{1,3}\.){3}[0-9]{1,3}' logs/* state/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '\$(1|2[abxy]|5|6|7|y|gy)\$' logs/* state/* | grep -v ':0$'; echo "G-PRINT hash grep exit=$?"; grep -H -c -E 'PRIVATE KEY|ghp_|github_pat_' logs/* state/* | grep -v ':0$'; echo "G-PRINT key grep exit=$?"
```

**G-PRINT** — no log and no state file holds four dotted groups of digits, a password hash's prefix, a private key's
header or a GitHub token: all three `grep`s list no file, each `exit=1`. **Where G-PRINT FAILs**, the report names each
file and its count and quotes no line of it; §9 copies the files all the same, and the verdict says what becomes of
them.

---

## 4. The gates — fixed here, before any of their data exists

### 4.1 Before the work — §0

`FINGERPRINT PASS` as §0.2 prints it; H1 to H6 and the memory and disk gates (§0.3); `NUMBER PASS - 2 of 2` and the
branch absent (§0.5). Any FAIL is BLOCKED.

### 4.2 The self-tests

`SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`, from the stage before any other mode and from the
worktree (§0.1, §3.2).

### 4.3 The recorder

| gate | PASS | its exit |
|---|---|---|
| **G-RECORDER** | `5 of 5`: R1 `ActiveState` `inactive`; R2 `UnitFileState` `disabled`; R3 `MainPID` `0`; R4 no process whose command line is the recorder's `ExecStart`, whole; R5 its unit file at map §0's SHA-256 (`recorder_reading`) | `recorder after` `0`, `4` on FAIL |

### 4.4 sshd

| gate | PASS | read from |
|---|---|---|
| **G-PRE** | `OPEN` or `KEYONLY`; `HOLD` is not a FAIL of the run — it is §1.6's row (`pre_verdict`) | `logs/35-ssh-before.log` |
| **B-SSH** | `B-SSH CONFIRMED exit=0` in some run (`final_reading`) | `logs/35-B-SSH.log`, `logs/36-wait.log` |
| **G-SSH** | `6 of 6`, K1 to K6 (`ssh_reading`), or **`G-SSH KEYONLY PASS`** where G-PRE read `KEYONLY` | `logs/37-ssh-after.log` |

**A gate of this table that does not PASS reads as it reads, and the run goes on as §1.6 says**: it is a measurement of
the host and of the Boss's logins, not a BLOCK.

### 4.5 After

**G-PRINT** (§3.8); §9's `socket exit=1` and `RECLAIM PASS`.

---

## 5. The instrument

`research/tz70-capture-host-ssh.py` — its lines, bytes and SHA-256 in §0.1's table — standard library alone. **Its
capture-host modes are TZ-73's instrument's under TZ-70's names** — `fingerprint`, `number`, `refs`, `scratch` and
`reclaim` with their readings, `number_reading`, `refs_reading`, `map_reading` and `copy_tree` — the reclaim's floor
`DISK_FLOOR` (§0.4), its earlier trees none; `fingerprint` reads **`literal_reading`**, its two literals (§0.2). **Its
own rules, each pure and each in its self-test:** `policy`, §2 as a function, every path under a root and a change by a
relative path refused; `pubkey_line`, `key_of` and `fingerprint`, the Boss's key — OpenSSH's SHA256 fingerprint of the
key's blob; `keys_lines`, an `authorized_keys` text by type, bits, fingerprint, options and comment, never the comment;
`effective_of`, `sshd -T`'s text; `config_lines` and `include_first`, sshd's files; `shadow_class` and `accounts_of`;
`accepted_of`, `accept_summary` and `password_users`, the journal's acceptances, the addresses counted and never kept;
`methods_of`; `keyonly` and `pre_verdict`, G-PRE; `ssh_reading`, G-SSH; `recorder_reading` and `feed_counts`,
G-RECORDER and the feed; `final_reading`, B-SSH's final lines; `mask`. **Its reads of the host take a root, and every
fact is guarded** (map §7 item 240): `ssh_facts`, `recorder_procs` and `feed_rows` read under `ROOT` — the host's own,
`""`, or the self-test's tree — through `read_text`, `names_in`, `sha_of`, `file_state` and `run_read`, a fact the host
does not yield failing its condition and never ending the read; a refusal by the hook is not caught. **Its changes, in
`boss` alone:** `add_key`, root's `authorized_keys` replaced by exclusive create, `fsync` and rename at `0600`, every
line kept; the drop-in written under its temporary name and renamed into place; `undo`, every change of the second step
undone; `reload_sshd`, `ssh.service` reloaded where it runs. **`remove_tree`**, the self-test's tree removed bottom-up by
absolute paths — never `shutil.rmtree`, whose removals name a path relative to a directory's descriptor, which the hook
cannot read. **Its self-test runs every mode the host runs under that mode's own audit policy** (map §7 item 219), and
`boss` at a real pseudo-terminal (map §7 item 189), §3.2.

**Measured by the Architect, 2026-12-14:** the self-test under Python 3.12.3 and 3.13.18, `144` checks, nothing
refused, peaks `24,977,408` to `25,231,360` bytes; **32 defects put back, each failing it** — a key of RSA `2048` bits accepted; a private key's line not refused; `add_key` dropping the lines it held, and adding a key twice; `include_first` blind to the lines before it; G-PRE blind to a `Match` and to another account's password; KEYONLY blind to keyboard-interactive; `config_lines` blind to `Match`; a login by any key taken for his; his next login not required after his first; the guard never armed, and armed after the drop-in; `undo` not removing the drop-in, not reloading sshd, not stopping the guard; the guard read once after its stop; G-SSH's K1 blind to the mode; G-RECORDER blind to a process; the hook letting `recorder` read `/etc/shadow`, letting `sshd_config` be written and letting any file of the store be read; a journal message in bytes ignored; logins counted as addresses; no mask; B-SSH's preconditions blind to the drop-in; the probe trusting loopback alone; the password's class read in the wrong order; NOKEY's wait cut short; his login by password not told him; his own comment kept; and **TZ-50's defect, the terminal opened `"r+"`, failing `boss` at a real pseudo-terminal** (map §7 item 189); **every block of §0 to §9 run
verbatim from this file in a harness** (§10, C9) — the Boss's paste in a real tmux, a real OpenSSH `9.6p1` sshd
configured as Vultr's image ships it, his key made by `ssh-keygen` and his logins made by `ssh`; and `pyflakes`, no
finding.

---

## 6. Cost

`selftest`: `144` checks, about `30` s in the Architect's runs, a few times that on the host's one processor [the host's own rate not measured] — its `boss` cases poll their stand-ins every `3` s of a clock of their own, and
its pseudo-terminal case runs in real time. `fingerprint`: the 95 files of its rows and the map, under 1 s. `number`,
`refs`, `scratch`: one `git` or `stat` call each, seconds. `recorder`: one `systemctl show`, `/proc`'s command lines,
one file hashed and the manifests of the intervals opening since 2026-11-30 — at most `288` a day, `4,320` to
2026-12-15 and `288` more for each later day — each one file read, under 30 s. **`ssh before`: the journal's
acceptances** — `journalctl -g '^Accepted '` over every entry of `sshd` from the journal's first, whose count no TZ has
read: the journal holds `2.9G` (map §6, disk), and a host taking password logins since August holds sshd's lines of
every failed attempt among them [the rate not measured on this host]; **its bound is `1,800` s** (`run_read`), past which
the journal reads unreadable and G-PRE `HOLD`; beside it `sshd -T` once an account, one probe of at most five tries,
under 60 s. `ssh after`: the same without the journal, under 60 s. **B-SSH: the Boss's time** — at most `900` s for his
first login and `540` for his next, polled every `3` s, one `journalctl` read a poll from the instant it names, bounded
by `timeout` at `3,600` s a run, three runs at most. **B-WAIT: idle**, `120` reads `60` s apart, `7,200` s a hand-over.
`reclaim`: the stage, the logs and the state, under 30 s. **No check reaches `3,600` s of compute.**

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.1's script | one line, its path, lines, bytes and SHA-256 as §0.1's table | the script's asserts |
| V2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-14-b; anchors 6 of 6, 4 re-derived; rows 96: frozen 93 of 93 equal, tracked 2, reported 1; literals 2 of 2 equal` | yes |
| V3 | §0.3 | H1 to H6, the memory and the disk gates; free space over the recorder's floor printed | yes |
| V4 | `I0 number`, `I0 refs` | `NUMBER PASS - 2 of 2`; the branch absent | yes |
| V5 | §3.1 | one file on the branch, `--numstat` §0.1's table's line count and `0`; the pull request opened | yes |
| V6 | `I0 selftest` (§0.1), `I selftest` (§3.2) | `SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`, both | yes |
| V7 | `I scratch`, B-RECLAIM-SCRATCH | each directory named; each removed `exit=1` where run | yes, where run |
| V8 | `recorder before`, B-RECORDER, `recorder after` | the feed's counts printed; `disable exit=0`; `G-RECORDER PASS: 5 of 5`; `recorder after exit=0` | yes, where run |
| V9 | `ssh before` | its facts printed; `G-PRE OPEN`, `KEYONLY` or `HOLD` with its reasons; `ssh before exit=` read | read |
| V10 | B-WAIT, B-SSH | its reads; every final line `B-SSH <VERDICT> exit=<n>` | read, where handed |
| V11 | `ssh after` | `G-SSH PASS: 6 of 6`, or `G-SSH KEYONLY PASS`, or the FAIL it reads | read |
| V12 | G-PRINT | `G-PRINT IPv4 grep exit=1`, `G-PRINT hash grep exit=1`, `G-PRINT key grep exit=1` | yes |
| V13 | §3.8 | §0.3's reads again; `origin`'s refs, the branch among them | recorded |
| V14 | every mode's `PEAK` line | under `50,000,000` | recorded |
| V15 | §9 | `socket exit=1`; `RECLAIM PASS`; `tz70-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`, each log whole: `recorder before`'s and `after`'s and B-RECORDER's;
**`ssh before`'s every line**, which is the record of how this host took logins before this run; B-WAIT's; **B-SSH's
log, whole** — it holds no key's text and no address; `ssh after`'s; §0.3's and §3.8's reads, free space over the
recorder's floor at both; §9's `logs/91-tmux.log` and `<S>/reclaim.log`. In `## 4. Gate`: §4.3's and §4.4's tables
filled from the logs, each gate's reading, and **§1.6's row the run took**. **A plain line for the Boss:** the recorder
retired or not; root by key alone or not, and his next action — none, or a word for the verdict. Every figure is quoted
from a line the instrument or a block printed (map §7 item 82). The report names by SHA-256 every log it quotes.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.8 has run:

1. **The report's draft**, `CryptoReports/TZ-70-capture-host-ssh-report.md` in the primary checkout, uncommitted,
   naming by SHA-256 every file it cites.
2. **B-TMUX**, one paste — the Boss's tmux server read gone, or ended, and its socket removed (map §7 item 189):

```
cd /root/tz70-work && { date -u +%FT%T.%NZ; if tmux -L btc-tz70 has-session 2>/dev/null; then echo "a server stands"; tmux -L btc-tz70 kill-server; echo "kill-server exit=$?"; else echo "no server"; fi; rm -f /tmp/tmux-0/btc-tz70; test -e /tmp/tmux-0/btc-tz70; echo "socket exit=$?"; } >> logs/91-tmux.log 2>&1; tail -n 3 logs/91-tmux.log
```

   `no server` — the Boss's window closed itself, or B-SSH was not handed — and `socket exit=1`. `a server stands` is a
   window not closed, or a run of B-SSH past B-WAIT's bound, which the report names; the server is ended all the same,
   and where its run had armed the guard, the guard restores sshd within its `600` s by itself.
3. **B-RECLAIM-OWN**, one paste, its output into `<S>/reclaim.log` — the one exception of §0.0, outside the tree it
   reclaims; the Executor fills `<S>` with §0.3's `S` before it tries the block, and hands over the filled block
   unchanged. `reclaim /root/tz70-work` copies every file of the work tree but the worktree's and the self-test's —
   the stage, every log and the state — into `/root/btc-forensics/` as `tz70-work--<path with / as -->` by exclusive
   create, each checked by its SHA-256, and asserts that the worktree holds no file but its `HEAD`'s, at its
   upstream's; then the worktree is removed, the work tree removed and read absent, and the worktrees listed:

```
cd /root/tz70-work && date -u >> <S>/reclaim.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70-work/stage/research/tz70-capture-host-ssh.py reclaim /root/tz70-work >> <S>/reclaim.log 2>&1 && git -C /root/btc-5m-twap worktree remove /root/tz70-work/wt >> <S>/reclaim.log 2>&1 && cd / && rm -rf /root/tz70-work && test -e /root/tz70-work; echo "tz70-work exit=$?" >> <S>/reclaim.log; git -C /root/btc-5m-twap worktree list >> <S>/reclaim.log; cat <S>/reclaim.log
```

   It runs the stage's copy of the instrument, byte-identical to the worktree's (§3.1). `RECLAIM PASS`; `tz70-work
   exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two registers.
   **No `reclaim`'s output is filtered** (map §7 item 119): the report quotes `<S>/reclaim.log` whole and the forensic
   store's count before and after. No file of this run is held by a Release (map §7 item 167). **On a BLOCK before
   §3.1** the block runs without its `git -C /root/btc-5m-twap worktree remove /root/tz70-work/wt >> <S>/reclaim.log
   2>&1 &&`. The session's own scratchpad directory is reclaimed by the next TZ (map §7 item 150).
4. **The report**, finished from the logs' forensic copies and `<S>/reclaim.log`, committed and pushed to `main`.

**Kept on the host, and why:** the recorder's store, worktree and unit file, as data (§1.2); where B-SSH confirmed, the
drop-in and the Boss's key — the state this TZ exists to leave.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-14 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-13-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-70-capture-host-ssh.md` and `SYSTEM-MAP.md`, read by §0.1's script, `number` and `fingerprint`; the 95 files of map §0's table, read by `fingerprint`, `deploy/systemd/btc-recorder.service` among them for its literal; `research/tz70-capture-host-ssh.py`, new on the branch; `CryptoReports/TZ-70-capture-host-ssh-report.md`, new on `main`; `research/recorder/manifest.py` and `research/recorder/config.py`, cited for the manifest's counts. **Entry points:** §0.1's script; the instrument's nine modes, `recorder` and `ssh` each with `before` and `after`; the shell blocks of §0.0, §0.3, §3.1, §3.3, §3.4, §3.5, §3.6, §3.8 and §9. **Outputs:** the logs `01-stage`, `01-selftest`, `02-fingerprint`, `03-host-gate`, `05-number`, `05-refs`, `31-branch`, `31-pr`, `32-selftest`, `33-scratch`, `33-reclaim-scratch`, `34-recorder-before`, `34-B-RECORDER`, `34-recorder-after`, `35-ssh-before`, `35-B-SSH`, `36-wait`, `37-ssh-after`, `38-host`, `38-refs`, `38-print` and `91-tmux`; the state files `recorder-before.json`, `recorder-after.json`, `ssh-before.json`, `ssh-after.json` and `ssh-boss.json`; the stage; the worktree; the forensic copies; `<S>/reclaim.log`; the branch, its pull request and the report; on the host the recorder's unit disabled and stopped, root's `authorized_keys`, the drop-in, `ssh.service` reloaded, the guard's timer and the Boss's tmux server. **Intersections by path:** §2 item 2 — `recorder`'s manifests and listing, `ssh`'s `authorized_keys`, `authorized_keys2` and `/etc/shadow`, §0.3's `df`, `find`, `grep -c` and `du -sb` of the store, its `grep -c` of root's SSH configuration and `test -e` of the drop-in: each named in it, **the last two added in this reading**; item 3 — B-RECORDER's `disable --now`, B-SSH's reload and its guard: named; item 4 — `authorized_keys` and the drop-in by B-SSH, the forensic store by §9: named; items 5 and 6 — the probe's `ssh`, `git`, `gh`, B-SSH's `tmux`, `timeout`, interpreter and `read`: named; item 7 — the report alone on `main`. **By content class:** the manifests carry counts and no price, size or outcome (map §2.3's exception) — item 8; **the journal's acceptances carry the addresses logins came from** — counted by `accept_summary` and never printed or written, `ssh-before.json` holding the counts alone; `/etc/shadow` carries password hashes — its field's class alone; `authorized_keys` carries comments — never printed; a host's text a mode prints passes `mask` — item 9, which G-PRINT reads over `logs/` and `state/` |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over Appendix A as §0.1's own script extracts it from this file, run by the Architect on the assembled file; V5's line count — the same table; §0.4's floors — `2 × ⌈50,000,000 × 1.199⌉ = 119,900,000`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000`, `+ 100,000,000 = 4,461,691,000`; `FEED_FROM` `1795996800` — `calendar.timegm` of 2026-11-30 00:00:00 UTC; `SSHD_SHA256` — `hashlib` over `SSHD_TEXT`; the four keys' fingerprints and bits in the self-test — `ssh-keygen -lf` of the keys the Architect made for it, OpenSSH's own implementation; the stage's bytes — the file's size. **Quoted from committed artifacts:** the revision, `96`, `93`, `2`, `1` and the six anchors — map §0; `31612203008` and `e3975b5d…` — map §6; `3cd713fb…` — map §0's row of `deploy/systemd/btc-recorder.service`; the recorder's command line — that file's `WorkingDirectory` and `ExecStart`; `385` — map §1; `204,356` kB, `171,076` kB and `8,551,788,544` — TZ-73's report; `2,337`, `167` and 13:55 UTC — map §7 item 247 (6); line 12, line 132 and `50-cloud-init.conf` — TZ-58's report; `1,385` — item 212; TZ-73's peaks `29,298,688` to `45,985,792` — its §0.4; `144`, `5 of 5`, `6 of 6` and every verdict line — Appendix A's own counts and format strings, read off its runs on its final bytes; `exit=` lines — the blocks' own text. **No expectation depends on a quantity this TZ measures:** G-RECORDER, G-PRE and G-SSH are booleans over the run's own reads, and G-PRINT three `grep`s |
| **C3** | shape of every diff | `research/tz70-capture-host-ssh.py` — new, absent at `b3dabbb` (`git cat-file -e`, exit `128`): replaced lines none; `CryptoReports/TZ-70-capture-host-ssh-report.md` — new, absent at `b3dabbb`, exit `128`: none. No committed file is modified; "insertions only" appears nowhere in this file |
| **C4** | cost of every check | Each at its population's upper bound: `selftest` its own fixed population, `30` s in the Architect's run, twice on the host — its `boss` cases polling stand-ins every `3` s of their own clocks, its pseudo-terminal case in real time; `fingerprint` the 95 files of its rows, `6,577,952` bytes by the table, and the map, under 1 s; `number`, `refs` and `scratch` one `git` or `stat` call each; `recorder` the manifests of every interval opening from 2026-11-30 — `288` a day, `4,320` to 2026-12-15 and `288` more a later day — one file each, under 30 s; `ssh before` the journal's acceptances, bounded at `1,800` s by `run_read`, and `sshd -T` once a login account and the probe — at most five tries over loopback and the host's global addresses, `ConnectTimeout=10` a connection — under 120 s; `ssh after` the same without the journal; `reclaim` the stage, the logs and the state. **Fail-fast bounds, idle:** §0.3's memory reads, four at `60` s apart, `240` s; B-SSH's waits, `900` and `540` s, polled every `3` s, a run bounded by `timeout` at `3,600` s, three runs at most; B-WAIT, `121` reads `60` s apart, `7,200` s a hand-over. Nothing reaches `3,600` s of compute; the journal's read is a bound, not a measurement, on a host no TZ has read it on |
| **C5** | every count | Re-derived from the sets this file defines: `96` rows — `93` frozen, `2` tracked, `1` reported, map §0's table, `95` files besides the map; two literals; thirteen shell blocks in §0 to §9; G-RECORDER's five conditions R1 to R5; G-SSH's six, K1 to K6; G-PRE's three verdicts and ten reasons; B-SSH's six verdicts and their exits `0`, `4`, `5`, `6`, `7` and `8`; the self-test's `144` checks, forty-one of them the hook's events; `32` defects; the harness's `46` checks; twenty-two logs and five state files; three runs of B-SSH at most. **The instrument's lines, bytes and hash** are written in §0.1's table and its script's `WANT` alone: this file was searched for every figure the instrument has had in the Architect's builds and holds them nowhere but there (map §7 item 249 (1)) |
| **C6** | every population | `PEAK` — each mode's own process; free space over the recorder's floor — `df` of `/dev/vda2` at §0.3 and §3.8; the forensic store's count — `find /root/btc-forensics -type f`, before and after; refs by kind — `origin`'s refs at §0.5; the feed — the manifests of the intervals opening from 2026-11-30 00:00 UTC under `/var/lib/btc-recorder/btc-updown-5m`; the acceptances — every entry of `sshd` the journal holds from its first; the keys — `authorized_keys` and `authorized_keys2` of root and of every account with a login shell; the accounts — `/etc/passwd`'s with a login shell; the methods — the probe's connections; G-SSH's K6 — the journal's acceptances from the reload's instant; G-PRINT — every file of `logs/` and `state/`; the self-test's figures — its own trees; the harness's — its own host |
| **C7** | every signature and every behaviour | **`research/recorder/manifest.py` at `b3dabbb`:** `return {"messages": 0, "first_recv_ns": None, "last_recv_ns": None,` (line 60) and `"messages": len(ordered),` (line 66) in `_stream_stats`; `streams = {s: _stream_stats(dirpath, s) for s in config.STREAM_FILES}` (line 179); `"streams": streams,` (line 220) — so a manifest's `streams.<stream>.messages` is its count; **`research/recorder/config.py`:** `STREAM_FILES = ["twap60", "twap30", "chainlink", "binance"]` (line 70) — `STREAMS`. **`deploy/systemd/btc-recorder.service`:** `WorkingDirectory=/root/btc-recorder-svc/research/recorder` and `ExecStart=/root/tz04a-env/venv/bin/python -B -u recorder.py` — `RECORDER_ARGV`, read whole from `/proc`. **`research/tz58-kalshi-host.py`:** `SSHD_TEXT`'s three directives, lines 153 to 155 — `SSHD_TEXT`'s here, its comment this TZ's own; `SSHD_IN_FORCE`, lines 256 and 257, and its note that `sshd -T` prints `prohibit-password` as `without-password`, line 258 — read again on a sandbox `sshd` `9.6p1`; `METHODS_RE`, line 277; `mode_methods`'s `ssh` options, lines 1245 to 1247. **Appendix A:** `def mode_scratch(own)` — `parent = os.path.dirname(own)`, its own directory skipped: §3.3 passes `"$(dirname "$S")"` (map §7 item 150); `def mode_recorder(label, want=RECORDER_UNIT_SHA)` and `def mode_ssh(label)` — `main` passes the label alone; `def mode_boss(ask=None, say=None, now=None, sleep=None)` — `main` passes none, so `input()`, the screen and the real clock. **Rewritten in this reading:** the guard read once after its stop — now up to five times; the self-test's tree made with `os.mkdir` under the work tree, never its parent |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-14-a` and as this TZ's revision carries it: 77, 82, 84, 91, 95, 118, 119, 124, 131, 137, 138, 144, 150, 156, 167, 174, 175, 183, 188, 189, 212, 219, 228, 235, 237, 240, 247, 249 and 253; every §6 row by its name; §0, §1, §2.3, §3's units and trees, §9's O4 and O15; contract §1 steps 1 to 4, §8 and §10; CANON hard rules 2, 13, 14, 15, 16 and 17 and PART VI; TZ-58 §0.7 and its report; TZ-51 §1.8; TZ-73 §0 to §9 and its report. **Duties discharged before this TZ (CANON PART VI's fifth rule):** item 235 — `sshd -T` and `sshd_config.d` read, the Boss's key from Termius first, appended and proved by his login, then key-only by a drop-in sorted first, armed against itself, Vultr's console his way in: §1.3 and §1.4; items 188 and 247 (6) — the recorder's unit disabled and stopped, its store kept as data: §1.2; item 189 — a tmux server of its own, `timeout --foreground`, its socket removed by §9, and `boss` run by the self-test at a real pseudo-terminal, `TZ-50`'s defect put back failing it; items 219 and 240 — every mode under its own policy in the self-test, every fact guarded, the self-test before its first use; item 183 — the guard armed before the change; item 237 (3) — the root password given to no one. The Boss's own words are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A and over §0.1's script — no finding. **Every mode run:** the self-test under Python 3.12.3 and 3.13.18, `144` checks, nothing refused; `32` defects put back, each failing it (§5); **every block of §0 to §9 verbatim from this file, in a harness, `46 of 46`** — the capture host this machine as root, a rehearsal origin holding `b3dabbb` and this upload and its clone the primary checkout, `/root/tz04a-env/venv/bin/python` Python 3.12.3, the recorder a process on its own command line with a store of twelve intervals and its unit file at map §0's bytes; **a real OpenSSH `9.6p1` sshd configured as Vultr's image ships it** — `Include` at line 12, `PermitRootLogin yes` last, `50-cloud-init.conf` with `PasswordAuthentication yes` — root with a password and the panel's key; `systemctl`, `systemd-run`, `journalctl`, `df` and `gh` stood in by scripts on `PATH`, `journalctl` serving sshd's own log; **the Boss's paste in a real tmux at a pseudo-terminal**, his key made by `ssh-keygen`, a private key's first line typed and refused, his login by password told him, his two logins by key by `ssh`; G-PRE `OPEN`, `B-SSH CONFIRMED exit=0`, a login by password refused after it, `ssh` exit `255`, `G-SSH PASS: 6 of 6`, G-PRINT's three `exit=1`, `RECLAIM PASS` and `tz70-work exit=1`; then `bash -n` over every block, thirteen of thirteen. **Found and repaired in this reading:** in the harness, the guard read `active` in the instant after its stop and B-SSH undid a confirmed change — the guard now read up to five times; in the self-test, the second login matched the first where both fell in one second — now strictly after it; and three defects the self-test let through — a login by another key, the probe trusting loopback alone, the password told by a substring of another message — each now caught |

**Unperformed checks:** none. **Measured beside them, deciding nothing:** the self-test's peaks `24,977,408` to `25,231,360` bytes; every other
mode's in the harness `24,432,640` to `24,805,376` bytes.

---

## Appendix A — `research/tz70-capture-host-ssh.py`, byte for byte

```python file=research/tz70-capture-host-ssh.py
#!/usr/bin/env python3
"""TZ-70 - the capture host's SSH by key alone, and the recorder retired: the recorder's unit disabled and stopped,
its store kept as data; root's login on the capture host read - sshd's configuration in force, every login account's
keys and password state, the logins the journal accepted - and, where root takes a password, the Boss's own key from
Termius added and proved by his login, then root by key alone by a drop-in sorted first, under a guard that restores
the last state unless his next login by that key confirms it.

On the capture host, from /root/tz70-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-70, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store
    recorder LABEL    the recorder's unit, process, unit file and feed - counts alone; LABEL after: G-RECORDER
    ssh LABEL         sshd's configuration in force for root and every login account, the drop-ins, root's and every
                      login account's keys by fingerprint and password state by class, the logins the journal
                      accepted by account and method, the methods sshd offers; LABEL before: G-PRE; after: G-SSH
    boss              B-SSH, in the Boss's own terminal: his public key added and proved by his login, then root by
                      key alone under a guard, confirmed by his next login - or every change undone
    selftest          every rule of this file on literals and temporary trees; each mode on a tree of its own, under
                      that mode's own audit policy, the host's processes stood in by scripts on PATH

No mode prints an address, a password hash, a private key, a key's comment or a token; the host's address is printed
nowhere. Of the recorder's store it opens the manifests alone, which carry no price, size or outcome.

Written for CryptoTZ/TZ-70-capture-host-ssh.md, its capture-host modes TZ-73's instrument's under TZ-70's names. The
TZ is the specification.
"""

import base64
import datetime
import hashlib
import io
import json
import os
import pty
import re
import resource
import select
import shutil
import socket
import struct
import subprocess
import sys
import termios
import time

if not __debug__:
    sys.stderr.write("tz70: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz70-capture-host-ssh.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-14-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 93, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-70-"
OWN_TZ = "CryptoTZ/TZ-70-capture-host-ssh.md"
BRANCH = "tz-70-capture-host-ssh"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz70-work"
W = [WORK]                                # the work tree every mode writes under: WORK on the host, its own in a test
EARLIER = ()                              # no earlier TZ's tree stands: TZ-73's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"    # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/root/btc-recorder-svc", "/root/.ssh/kalshi-host",
             "/root/.ssh/kalshi-host.pub")
DISK_FLOOR = 4361691000                   # the capture host, while reclaim copies: the recorder's floor, 2,000,000,000
#                                           free, and one day of the consumer's drain, 2,361,691,000 (map section 6)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": "", "SYSTEMD_LESS": ""}
ROOT = [""]                               # the root every host path is read and written under: "" on the host
SLEEP = [time.sleep]                      # the probe's pause between its tries: the self-test's own in its run

# the recorder (map section 2.3; section 3, the units)
RECORDER = CAPTURE_MARK
RECORDER_5M = RECORDER + "/btc-updown-5m"
STREAMS = ("twap60", "twap30", "chainlink", "binance")
FEED_FROM = 1795996800                    # 2026-11-30 00:00:00 UTC: the venue asks a Chainlink key from it (item 188)
RECORDER_UNIT = "btc-recorder.service"
RECORDER_UNIT_FILE = "/etc/systemd/system/" + RECORDER_UNIT
RECORDER_UNIT_SHA = "3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1"   # map section 0's row
RECORDER_ARGV = ("/root/tz04a-env/venv/bin/python", "-B", "-u", "recorder.py")       # its ExecStart, whole

# sshd on the capture host (map section 7 items 183, 212 and 235; TZ-58's B-SSH)
SSHD_CONFIG = "/etc/ssh/sshd_config"
SSHD_D = "/etc/ssh/sshd_config.d"
INCLUDE_GLOB = SSHD_D + "/*.conf"
DROPIN = SSHD_D + "/00-btc-5m-twap.conf"
TMP_SUFFIX = ".tz70"
SSHD_TEXT = ("# btc-5m-twap, TZ-70: root by key alone on the capture host. Installed byte for byte as\n"
             "# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz70-capture-host-ssh.py; named to sort\n"
             "# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n"
             "PasswordAuthentication no\n"
             "KbdInteractiveAuthentication no\n"
             "PermitRootLogin prohibit-password\n")
SSHD_SHA256 = "f3ad5696e2155fb053b6a6556fcb995892114e4daa939bab2317790e06fbca4b"
SSHD_IN_FORCE = (("passwordauthentication", "no"), ("kbdinteractiveauthentication", "no"),
                 ("permitrootlogin", "without-password"), ("pubkeyauthentication", "yes"))
#   sshd -T prints prohibit-password as without-password: the first name OpenSSH 9.6's table holds for the value
NO_ROOT_PASSWORD = ("without-password", "prohibit-password", "no", "forced-commands-only")
AUTH_KEYWORDS = ("passwordauthentication", "kbdinteractiveauthentication", "challengeresponseauthentication",
                 "permitrootlogin", "pubkeyauthentication", "authenticationmethods", "usepam",
                 "permitemptypasswords", "match")
SHOWN = ("port", "permitrootlogin", "pubkeyauthentication", "passwordauthentication", "kbdinteractiveauthentication",
         "authenticationmethods", "usepam", "permitemptypasswords", "authorizedkeysfile", "maxauthtries")
METHODS_ONLY = ["publickey"]
METHODS_RE = re.compile(r"Authentications that can continue: ([A-Za-z0-9@.,_/-]+)")
PROBE_HOST = "tz70.invalid"               # sshd -T's connection: a name no resolver answers
PROBE_ADDR = "192.0.2.70"                 # and an address of TEST-NET-1 (RFC 5737), never printed
AUTH_KEYS = "/root/.ssh/authorized_keys"
SSH_DIR = "/root/.ssh"
KEY_COMMENT = "boss-termius-tz70"
KEY_TYPES = ("ssh-ed25519", "ecdsa-sha2-nistp256", "ecdsa-sha2-nistp384", "ecdsa-sha2-nistp521", "ssh-rsa")
RSA_MIN_BITS = 3072
NOLOGIN = ("/usr/sbin/nologin", "/sbin/nologin", "/bin/false", "/usr/bin/false", "/bin/sync")
GUARD = "tz70-ssh-revert"
GUARD_S = 600                             # the guard: 600 s after it is armed the drop-in is removed and sshd reloaded
FIRST_WAIT_S = 900                        # the Boss's first login by his key, after it is added
SECOND_WAIT_S = 540                       # his next login, after root by key alone - inside the guard's 600 s
POLL_S = 3
ASK_TRIES = 3
ACCEPT_RE = re.compile(r"^Accepted (\S+) for (\S+) from (\S+) port ([0-9]+)")
FP_RE = re.compile(r"(SHA256:[A-Za-z0-9+/]{43})(?![A-Za-z0-9+/])")
FINAL_RE = re.compile(r"B-SSH (CONFIRMED|NOKEY|RESTORED|FAILED|ABORTED|REFUSED) exit=([0-9]+)$")
BOSS_EXIT = {"CONFIRMED": 0, "NOKEY": 4, "RESTORED": 5, "FAILED": 6, "ABORTED": 7, "REFUSED": 8}

# ---- the audit hook: TZ-70 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
SELF_TMP = [None]                         # the self-test's own tree, set by selftest alone
REFUSED = []
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim", "recorder", "ssh", "boss")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"),
         "recorder": ("systemctl",), "ssh": ("sshd", "ssh", "systemctl", "journalctl", "ip"),
         "boss": ("sshd", "ssh", "systemctl", "journalctl", "ip", "systemd-run"), "selftest": ()}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile", "shutil.copytree")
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


def _manifest(p, root):
    """Whether `p` is an interval's manifest of the recorder's store: the one file of it a mode opens. Pure."""
    base = root + RECORDER_5M + "/"
    if not p.startswith(base):
        return False
    parts = p[len(base):].split("/")
    return len(parts) == 2 and parts[0].isdigit() and parts[1] == "manifest.json"


def _keys_file(p, root):
    """Whether `p` is an account's authorized keys file - <home>/.ssh/authorized_keys or authorized_keys2. Pure."""
    return os.path.basename(p) in ("authorized_keys", "authorized_keys2") and \
        os.path.basename(os.path.dirname(p)) == ".ssh"


def _host_private_key(p, root):
    d, b = os.path.dirname(p), os.path.basename(p)
    return d == root + "/etc/ssh" and b.startswith("ssh_host_") and b.endswith("_key")


def _change_ok(mode, event, p, root):
    """Where a mode may remove, rename, make or chmod: the self-test its own tree; a capture mode its work tree; boss
    the drop-in and root's authorized keys by their temporary names, and root's SSH directory where it is absent. Pure."""
    if mode == "selftest":
        return SELF_TMP[0] is not None and _under(p, SELF_TMP[0])
    if mode == "boss":
        if _under(p, W[0]):
            return True
        if event == "os.rename":
            return p in (root + DROPIN + TMP_SUFFIX, root + DROPIN, root + AUTH_KEYS + TMP_SUFFIX, root + AUTH_KEYS)
        if event == "os.remove":
            return p in (root + DROPIN, root + DROPIN + TMP_SUFFIX, root + AUTH_KEYS + TMP_SUFFIX)
        if event == "os.chmod":
            return p in (root + DROPIN + TMP_SUFFIX, root + AUTH_KEYS + TMP_SUFFIX, root + SSH_DIR)
        if event == "os.mkdir":
            return p == root + SSH_DIR
        return False
    if mode in CAPTURE_MODES:
        return _under(p, W[0])
    return False


def policy(mode, event, args, root=""):
    """None where TZ-70 section 2 allows the event in this mode; otherwise the reason it is refused. Every host path is
    taken under `root` - "" on the host, a self-test's tree in its run. Pure."""
    if event == "socket.__new__":
        return "a socket of family %r in mode %s: no mode of this file makes a request" % (
            args[1] if len(args) > 1 else None, mode)
    if event == "socket.getaddrinfo":
        return "a lookup in mode %s" % mode
    if event == "socket.connect":
        return "a connection in mode %s" % mode
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p and mode == "selftest" and SELF_TMP[0] is not None and _under(p, SELF_TMP[0]):
            return None
        if p and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or another unit's own tree"
        if p and _under(p, root + RECORDER):
            return None if (mode == "recorder" and p == root + RECORDER_5M) else \
                "a listing of the recorder's store in mode %s" % mode
        if p and _under(p, root + SSH_DIR):
            return "a listing of root's SSH files"
        if p and _under(p, root + SSHD_D) and mode not in ("ssh", "boss", "selftest"):
            return "a listing of sshd's drop-ins in mode %s" % mode
        return None
    if event in CHANGE_EVENTS:
        n = 1 if event in ("os.chmod", "os.chown", "os.utime", "os.truncate", "os.remove", "os.rmdir", "os.mkdir",
                           "shutil.rmtree") else 2
        raw = [os.fsdecode(a) for a in args[:n] if isinstance(a, (str, bytes))]
        for a in raw:
            if not a.startswith("/"):
                return "%s of a relative path, %r: every change names an absolute path" % (event, a)
        for p in (os.path.normpath(a) for a in raw):
            if any(_under(p, r) for r in PROTECTED) or _under(p, root + RECORDER):
                return "%s of %s: a capture's or another unit's own tree" % (event, p)
            if not _change_ok(mode, event, p, root):
                return "%s of %s in mode %s" % (event, p, mode)
        return None
    if event == "open":
        p = _path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p is None or p == os.devnull:
            return None                  # the null device, a sink: subprocess opens it for a child's discarded stream
        wmode, flags = (args[1] if len(args) > 1 else None), (args[2] if len(args) > 2 else None)
        writing = _writing(wmode, flags)
        if mode == "selftest" and SELF_TMP[0] is not None and _under(p, SELF_TMP[0]):
            return None                  # the self-test's own tree: its fixtures read and written by the self-test
        if any(_under(p, r) for r in PROTECTED):
            return "an open under a capture's or another unit's own tree"
        if _under(p, root + RECORDER):
            if mode == "recorder" and _manifest(p, root) and not writing:
                return None
            return "an open of %s in mode %s: the recorder's manifests alone, read by recorder alone" % (p, mode)
        if _host_private_key(p, root):
            return "an open of a host's private key"
        if p == root + "/etc/shadow":
            return None if (mode == "ssh" and not writing) else "an open of /etc/shadow in mode %s" % mode
        if _under(p, root + SSH_DIR):
            if p == root + AUTH_KEYS and not writing and mode in ("ssh", "boss"):
                return None
            if p == root + AUTH_KEYS + "2" and not writing and mode == "ssh":
                return None
            if p == root + AUTH_KEYS + TMP_SUFFIX and mode == "boss" and _exclusive(wmode, flags):
                return None
            return "an open of %s in mode %s: root's authorized keys alone" % (p, mode)
        if _keys_file(p, root) and not writing and mode == "ssh":
            return None
        if _under(p, root + "/etc/ssh"):
            if writing:
                return None if (mode == "boss" and p == root + DROPIN + TMP_SUFFIX and _exclusive(wmode, flags)) \
                    else "a write to %s in mode %s" % (p, mode)
            return None if mode in ("ssh", "boss", "selftest") else "an open of sshd's files in mode %s" % mode
        if writing:
            if mode == "selftest":
                return None if SELF_TMP[0] is not None and _under(p, SELF_TMP[0]) else "a write to %s" % p
            if mode in CAPTURE_MODES and _under(p, W[0]):
                return None
            if mode == "reclaim" and _under(p, FORENSICS) and _exclusive(wmode, flags):
                return None
            return "a write to %s in mode %s" % (p, mode)
    return None


def _audit(event, args):
    if event not in HOOKED or MODE[0] is None:
        return
    why = policy(MODE[0], event, args, ROOT[0])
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


def file_state(path):
    """A path's kind, mode, owner and size - never its content."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return "absent"
    except OSError as exc:
        return "unreadable: %s" % type(exc).__name__
    kind = "link" if os.path.islink(path) else ("dir" if os.path.isdir(path) else (
        "file" if os.path.isfile(path) else "other"))
    return "%s mode %04o uid %d bytes %d" % (kind, st.st_mode & 0o7777, st.st_uid, st.st_size)


def names_in(path):
    """A directory's names, sorted, or None where the host does not yield them."""
    try:
        return sorted(os.listdir(path))
    except OSError:
        return None


def sha_of(path):
    """A regular file's SHA-256, or None where the host does not yield it."""
    try:
        return sha256_file(path)[0] if os.path.isfile(path) and not os.path.islink(path) else None
    except OSError:
        return None


def run(argv, timeout=20, stdin=None):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=stdin,
                        env=dict(os.environ, **SHOW_ENV), errors="replace")
    return cp.returncode, cp.stdout, cp.stderr


def run_read(argv, timeout=20):
    """`run`, guarded: a command the host does not run, or that outlasts its bound, is a fact unreadable -
    (None, '', why) - never the end of the read (map section 7 item 240). A refusal by the hook is not caught."""
    try:
        return run(argv, timeout=timeout, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "", "unreadable: past %d s" % timeout
    except (OSError, subprocess.SubprocessError) as exc:
        return None, "", "unreadable: %s" % type(exc).__name__


def git(*args, tree=PRIMARY):
    rc, so, se = run(["git", "-C", tree] + list(args), timeout=120)
    assert rc == 0, "git %s: %s" % (" ".join(args), se.strip()[:300])
    return so.strip()


def is_capture_host():
    return os.path.isdir(CAPTURE_MARK)


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024


def props_of(text):
    return dict(ln.split("=", 1) for ln in text.strip().split("\n") if "=" in ln)


def mask(text):
    """A host's text as this file prints it: every IPv4 address masked. Pure."""
    return IPV4.sub("<ipv4>", str(text))


def remove_tree(top):
    """A tree removed bottom-up by absolute paths, a link never followed - never shutil.rmtree, whose removals name a
    path relative to a directory's descriptor, which the hook cannot read."""
    for dirpath, dirnames, filenames in os.walk(top, topdown=False):
        for name in filenames + [d for d in dirnames if os.path.islink(os.path.join(dirpath, d))]:
            os.remove(os.path.join(dirpath, name))
        for name in dirnames:
            p = os.path.join(dirpath, name)
            if not os.path.islink(p):
                os.rmdir(p)
    os.rmdir(top)


def write_json(path, doc):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(doc, sort_keys=True, indent=1) + "\n")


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


def literal_reading(sha_by):
    """This file's one literal of a committed artifact against map section 0's frozen row it quotes. Pure."""
    return {"RECORDER_UNIT_SHA deploy/systemd/btc-recorder.service":
            sha_by.get("deploy/systemd/btc-recorder.service") == RECORDER_UNIT_SHA,
            "SSHD_SHA256 SSHD_TEXT": sha256_bytes(SSHD_TEXT.encode("utf-8")) == SSHD_SHA256}


def _ssh_string(blob, off):
    assert off + 4 <= len(blob), "the key's blob ends inside a length"
    n = struct.unpack(">I", blob[off:off + 4])[0]
    assert off + 4 + n <= len(blob), "the key's blob ends inside a field"
    return blob[off + 4:off + 4 + n], off + 4 + n


def fingerprint(blob):
    """OpenSSH's SHA256 fingerprint of a key's blob. Pure."""
    return "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode("ascii").rstrip("=")


def key_of(ktype, b64):
    """(type, blob, fingerprint, bits) of a key given as its type and base64, or ValueError. Pure."""
    if ktype not in KEY_TYPES:
        raise ValueError("a key of type %r: ED25519, ECDSA or RSA of %d bits or more alone" % (ktype[:40],
                                                                                              RSA_MIN_BITS))
    try:
        blob = base64.b64decode(b64, validate=True)
        inner, off = _ssh_string(blob, 0)
        assert inner.decode("ascii") == ktype, "the blob names another type"
        if ktype == "ssh-ed25519":
            pk, off = _ssh_string(blob, off)
            assert len(pk) == 32, "an ED25519 key of %d bytes" % len(pk)
            bits = 256
        elif ktype.startswith("ecdsa-"):
            curve, off = _ssh_string(blob, off)
            assert curve.decode("ascii") == ktype.rsplit("-", 1)[1], "the curve differs"
            pt, off = _ssh_string(blob, off)
            bits = {"nistp256": 256, "nistp384": 384, "nistp521": 521}[curve.decode("ascii")]
        else:
            e, off = _ssh_string(blob, off)
            n, off = _ssh_string(blob, off)
            bits = int.from_bytes(n, "big").bit_length()
            assert bits >= RSA_MIN_BITS, "an RSA key of %d bits: %d or more" % (bits, RSA_MIN_BITS)
        assert off == len(blob), "bytes after the key"
    except (ValueError, AssertionError, UnicodeDecodeError, KeyError, struct.error) as exc:
        raise ValueError(str(exc) or type(exc).__name__)
    return ktype, blob, fingerprint(blob), bits


def pubkey_line(line):
    """The Boss's one public key line, read strictly: one line, no private key, no options, a known type whose blob
    names it - (type, blob, fingerprint, bits) or ValueError with the reason. Pure."""
    if not isinstance(line, str):
        raise ValueError("no line")
    s = line.strip()
    if "PRIVATE KEY" in s.upper() or s.startswith("-----"):
        raise ValueError("a private key: the PUBLIC line alone")
    if not s or "\n" in s or "\r" in s:
        raise ValueError("one line alone")
    f = s.split()
    if len(f) < 2:
        raise ValueError("a type and the key")
    return key_of(f[0], f[1])


def keys_lines(text):
    """Each key line of an authorized_keys text: its type, bits and fingerprint, whether it carries options and a
    comment - never the comment or the options themselves. Pure."""
    rows = []
    for ln in (text or "").split("\n"):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        f = s.split()
        i = next((k for k, w in enumerate(f) if w in KEY_TYPES or w.startswith("sk-") or w.startswith("ssh-")
                  or w.startswith("ecdsa-")), None)
        if i is None or i + 1 >= len(f):
            rows.append({"parsed": False})
            continue
        try:
            t, _blob, fp, bits = key_of(f[i], f[i + 1])
        except ValueError:
            try:
                blob = base64.b64decode(f[i + 1], validate=True)
                t, fp, bits = f[i], fingerprint(blob), None
            except ValueError:
                rows.append({"parsed": False})
                continue
        rows.append({"parsed": True, "type": t, "bits": bits, "fp": fp, "options": i > 0, "comment": len(f) > i + 2})
    return rows


def effective_of(text):
    """sshd -T's text as keyword -> its first value, and keyword -> its count. Pure."""
    first, count = {}, {}
    for ln in (text or "").split("\n"):
        f = ln.strip().split(None, 1)
        if not f:
            continue
        k = f[0].lower()
        count[k] = count.get(k, 0) + 1
        first.setdefault(k, f[1].strip() if len(f) > 1 else "")
    return first, count


def config_lines(text):
    """Of sshd_config's text: the line numbers of its Include of the drop-ins, every line that sets an authentication
    keyword - (number, keyword, value) - and the count of its Match lines. Pure."""
    includes, setters, matches = [], [], 0
    for i, ln in enumerate((text or "").split("\n"), 1):
        f = ln.strip().split(None, 1)
        if not f or f[0].startswith("#"):
            continue
        k = f[0].lower()
        v = f[1].strip() if len(f) > 1 else ""
        if k == "include":
            includes.append((i, v))
        elif k == "match":
            matches += 1
        if k in AUTH_KEYWORDS and k != "match":
            setters.append((i, k, v))
    return includes, setters, matches


def include_first(includes, setters):
    """Whether one Include of the drop-ins' glob stands before every line of sshd_config that sets one of the three
    keywords the drop-in sets: else a line before it would win, sshd keeping the first value it reads. Pure."""
    own = [n for n, v in includes if INCLUDE_GLOB in v.split()]
    three = [n for n, k, _v in setters if k in ("passwordauthentication", "kbdinteractiveauthentication",
                                                "permitrootlogin", "challengeresponseauthentication")]
    return bool(own) and all(min(own) < n for n in three)


def shadow_class(field):
    """A password field's class, never the field: P a usable hash, L locked, NP empty. Pure."""
    if field is None:
        return "?"
    if field == "":
        return "NP"
    if field.startswith("!") or field.startswith("*"):
        return "L"
    if field.startswith("$"):
        return "P"
    return "?"


def accounts_of(passwd_text, shadow_text):
    """Every account with a login shell: name, uid, shell, home and its password's class. Pure."""
    cls = {}
    for ln in (shadow_text or "").split("\n"):
        f = ln.split(":")
        if len(f) >= 2 and f[0]:
            cls[f[0]] = shadow_class(f[1])
    rows = []
    for ln in (passwd_text or "").split("\n"):
        f = ln.split(":")
        if len(f) >= 7 and f[0] and f[6] not in NOLOGIN and f[6]:
            rows.append({"name": f[0], "uid": int(f[2]) if f[2].isdigit() else None, "shell": f[6], "home": f[5],
                         "password": cls.get(f[0], "?")})
    return rows


def accepted_of(text):
    """Every acceptance in journalctl's JSON lines: (realtime in microseconds, method, user, address, fingerprint or
    None). The address is kept for counting and never printed. Pure."""
    rows = []
    for ln in (text or "").split("\n"):
        if not ln.strip():
            continue
        try:
            doc = json.loads(ln)
        except ValueError:
            continue
        msg = doc.get("MESSAGE")
        if isinstance(msg, list):
            msg = bytes(x & 255 for x in msg if isinstance(x, int)).decode("utf-8", "replace")
        if not isinstance(msg, str):
            continue
        m = ACCEPT_RE.match(msg)
        if not m:
            continue
        try:
            t = int(doc.get("__REALTIME_TIMESTAMP"))
        except (TypeError, ValueError):
            continue
        fp = FP_RE.search(msg)
        rows.append((t, m.group(1), m.group(2), m.group(3), fp.group(1) if fp else None))
    return rows


def accept_summary(rows):
    """By account and method: the count, the distinct addresses' count, the first and the last; and by key, of the
    acceptances by key. No address. Pure."""
    by, keys = {}, {}
    for t, method, user, addr, fp in rows:
        s = by.setdefault((user, method), {"count": 0, "addrs": set(), "first": t, "last": t})
        s["count"] += 1
        s["addrs"].add(addr)
        s["first"], s["last"] = min(s["first"], t), max(s["last"], t)
        if fp:
            k = keys.setdefault((user, fp), {"count": 0, "first": t, "last": t})
            k["count"] += 1
            k["first"], k["last"] = min(k["first"], t), max(k["last"], t)
    for s in by.values():
        s["addrs"] = len(s["addrs"])
    return by, keys


def password_users(by):
    """The accounts that logged in by a password or by keyboard-interactive. Pure."""
    return sorted({u for (u, m) in by if m == "password" or m.startswith("keyboard-interactive")})


def methods_of(text):
    """The lists of authentication methods an sshd offered, from `ssh -v` text, each once, sorted - nothing else of
    the text, which carries the address. Pure."""
    return sorted(set(METHODS_RE.findall(text or "")))


def keyonly(eff_root, eff_others, methods):
    """Whether root and every login account are refused a password already. Pure."""
    def no_pw(e):
        return e.get("passwordauthentication") == "no" and e.get("kbdinteractiveauthentication") == "no"
    return (no_pw(eff_root) and eff_root.get("permitrootlogin") in NO_ROOT_PASSWORD
            and all(no_pw(e) for e in eff_others.values())
            and bool(methods) and all(not ({"password", "keyboard-interactive"} & set(m.split(","))) for m in methods))


def pre_verdict(f):
    """G-PRE over the facts `ssh before` read: KEYONLY - nothing to change; OPEN - B-SSH may run; HOLD - it may not,
    with every reason. Pure."""
    if f.get("sshd_t") == 0 and keyonly(f.get("eff_root") or {}, f.get("eff_others") or {}, f.get("methods")):
        return "KEYONLY", []
    why = []
    if f.get("sshd_t") != 0:
        why.append("sshd -t does not pass on the configuration standing")
    if not f.get("eff_root"):
        why.append("sshd -T unreadable")
    if not f.get("include_first"):
        why.append("no Include of %s before every line of sshd_config that sets a password keyword" % INCLUDE_GLOB)
    if f.get("matches", 1) != 0:
        why.append("a Match block in sshd's files: the drop-in's settings would not bind every connection")
    if f.get("dropin") != "absent":
        why.append("the drop-in %s stands already" % DROPIN)
    if f.get("guard") != "inactive":
        why.append("the guard %s.timer is not inactive" % GUARD)
    if not f.get("journal_ok"):
        why.append("the journal's acceptances unreadable")
    if f.get("others_by_password"):
        why.append("an account other than root logs in by password: %s" % ",".join(f["others_by_password"]))
    if not f.get("methods"):
        why.append("the methods sshd offers unreadable")
    if f.get("sshd_d_listing") is None:
        why.append("sshd's drop-ins unreadable")
    return ("HOLD", why) if why else ("OPEN", [])


def ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, boss_fp, root_fps, boss_seen):
    """G-SSH's K1 to K6 after B-SSH: `dropin` the drop-in's (SHA-256, mode, uid) or None. Pure."""
    checks = {"K1 the drop-in at its SHA-256, 0644, root's": dropin == (SSHD_SHA256, 0o644, 0)}
    checks["K2 root, from an address outside: " + ", ".join("%s %s" % kv for kv in SSHD_IN_FORCE)] = all(
        eff_root.get(k) == v for k, v in SSHD_IN_FORCE)
    checks["K3 every login account refused a password"] = bool(eff_others) and all(
        e.get("passwordauthentication") == "no" and e.get("kbdinteractiveauthentication") == "no"
        for e in eff_others.values())
    checks["K4 %s alone offered" % ",".join(METHODS_ONLY)] = methods == METHODS_ONLY
    checks["K5 the guard inactive and sshd -t passing"] = guard == "inactive" and sshd_t == 0
    checks["K6 the Boss's key among root's, and his login by it after the reload"] = bool(boss_fp) and \
        boss_fp in root_fps and bool(boss_seen)
    return all(checks.values()), checks


def recorder_reading(props, procs, unit_sha, want=RECORDER_UNIT_SHA):
    """G-RECORDER's five checks after B-RECORDER. Pure."""
    checks = {"R1 ActiveState inactive": props.get("ActiveState") == "inactive",
              "R2 UnitFileState disabled": props.get("UnitFileState") == "disabled",
              "R3 MainPID 0": props.get("MainPID") == "0",
              "R4 no process runs the recorder's command line": procs == [],
              "R5 its unit file kept, byte for byte": unit_sha == want}
    return all(checks.values()), checks


def feed_counts(rows):
    """Of (T0, {stream: messages}) rows: the intervals, those holding any message, by stream, and the last that holds
    one. Pure."""
    by = {s: sum(1 for _t, m in rows if m.get(s, 0) > 0) for s in STREAMS}
    anyrow = [t for t, m in rows if any(m.get(s, 0) > 0 for s in STREAMS)]
    return {"intervals": len(rows), "with_any": len(anyrow), "by_stream": by, "last_with_any": max(anyrow)
            if anyrow else None}


def final_reading(text):
    """Every final line of B-SSH's log, in order: (verdict, exit). Pure."""
    return [(m.group(1), int(m.group(2))) for m in (FINAL_RE.search(ln) for ln in (text or "").split("\n")) if m]

# ---- the capture host's modes, TZ-73's under TZ-70's names -----------------------------------------------------------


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
    lit = literal_reading({r[0]: r[4] for r in rows if r[3] == "frozen"})
    for k, v in sorted(lit.items()):
        out("LITERAL %s: %s" % (k, "equal" if v else "DIFFERS"))
    assert all(lit.values()), "BLOCKED: a literal of this file differs from what it quotes"
    out("FINGERPRINT PASS: revision %s; anchors 6 of 6, 4 re-derived; rows %d: frozen %d of %d equal, tracked %d, "
        "reported %d; literals %d of %d equal" % (MAP_REVISION, len(rows), states["frozen"], MAP_ROWS["frozen"],
                                                 states["tracked"], states["reported"], sum(lit.values()), len(lit)))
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
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), DISK_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the recorder: read, and G-RECORDER after B-RECORDER --------------------------------------------------------------


def unit_props(unit, extra=()):
    rc, so, se = run_read(["systemctl", "show", unit, "-p", "Id", "-p", "LoadState", "-p", "MainPID", "-p",
                           "NRestarts", "-p", "ActiveState", "-p", "SubState", "-p", "UnitFileState", "-p",
                           "ActiveEnterTimestamp", "-p", "InactiveEnterTimestamp", "-p", "Result"] + list(extra))
    return props_of(so) if rc == 0 else {"unreadable": mask(se.strip()[:200])}


def recorder_procs(root=None):
    """The processes whose command line is the recorder's ExecStart, whole: their pids."""
    root = ROOT[0] if root is None else root
    found = []
    for pid in sorted((p for p in (names_in(root + "/proc") or []) if p.isdigit()), key=int):
        try:
            with open("%s/proc/%s/cmdline" % (root, pid), "rb") as fh:
                argv = tuple(a.decode("utf-8", "replace") for a in fh.read().split(b"\0") if a)
        except OSError:
            continue
        if argv == RECORDER_ARGV:
            found.append(int(pid))
    return found


def feed_rows(root=None):
    """(T0, {stream: messages}) of every interval of the recorder's store opening at FEED_FROM or later that holds a
    manifest - read from the manifests alone; and the count of intervals opening then or later."""
    root = ROOT[0] if root is None else root
    names = names_in(root + RECORDER_5M)
    if names is None:
        return None, None
    t0s = sorted(int(n) for n in names if n.isdigit() and int(n) >= FEED_FROM)
    rows = []
    for t in t0s:
        p = "%s/%d/manifest.json" % (root + RECORDER_5M, t)
        if not os.path.isfile(p):
            continue
        try:
            with open(p, encoding="utf-8") as fh:
                s = json.load(fh).get("streams") or {}
        except (OSError, ValueError):
            continue
        rows.append((t, {k: int((s.get(k) or {}).get("messages") or 0) for k in STREAMS}))
    return rows, len(t0s)


def mode_recorder(label, want=RECORDER_UNIT_SHA):
    assert label in ("before", "after"), "recorder takes before or after"
    root = ROOT[0]
    props = unit_props(RECORDER_UNIT)
    for k in sorted(props):
        out("RECORDER %s %s=%s" % (label, k, props[k]))
    procs = recorder_procs()
    unit_sha = sha_of(root + RECORDER_UNIT_FILE)
    out("RECORDER %s processes on its command line: %d; its unit file %s, %s" % (
        label, len(procs), file_state(root + RECORDER_UNIT_FILE),
        "at map section 0's SHA-256" if unit_sha == want else "OTHER: %s" % unit_sha))
    rows, n = feed_rows()
    if rows is None:
        out("RECORDER %s the store's intervals: unreadable" % label)
        fc = None
    else:
        fc = feed_counts(rows)
        out("RECORDER %s intervals opening from %s: %d, with a manifest %d, holding any message %d; by stream %s; "
            "the last holding one %s" % (label, utc(FEED_FROM), n, fc["intervals"], fc["with_any"],
                                         " ".join("%s %d" % (s, fc["by_stream"][s]) for s in STREAMS),
                                         utc(fc["last_with_any"]) if fc["last_with_any"] else "none"))
    write_json(os.path.join(W[0], "state", "recorder-%s.json" % label),
               {"props": props, "procs": len(procs), "unit_sha": unit_sha, "feed": fc, "intervals_from": n})
    if label == "before":
        return 0
    good, checks = recorder_reading(props, procs, unit_sha, want)
    for k, v in checks.items():
        out("G-RECORDER %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-RECORDER %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- sshd: read, G-PRE before B-SSH and G-SSH after it --------------------------------------------------------------


def sshd_t():
    rc, _so, se = run_read(["sshd", "-t"])
    return rc, mask(se.strip()[:300])


def sshd_effective(user):
    rc, so, se = run_read(["sshd", "-T", "-C", "user=%s,host=%s,addr=%s" % (user, PROBE_HOST, PROBE_ADDR)])
    return effective_of(so)[0] if rc == 0 else {}


def guard_state():
    rc, so, _se = run_read(["systemctl", "is-active", GUARD + ".timer"])
    if rc is None:
        return "unreadable"
    return "active" if rc == 0 and so.strip() == "active" else "inactive"


def global_ipv4():
    rc, so, _se = run_read(["ip", "-4", "-o", "addr", "show", "scope", "global"])
    return re.findall(r"\binet ([0-9.]+)/", so) if rc == 0 else []


def probe_methods(port, tries=5, sleep=None):
    """The methods sshd offers root, read by connections from this host that offer no key and answer no prompt -
    to loopback first, then to each global address of the host - and which address answered, never the address."""
    sleep = sleep or SLEEP[0]
    targets = [("loopback", "127.0.0.1")] + [("a global address of the host, #%d" % (i + 1), a)
                                              for i, a in enumerate(global_ipv4())]
    for k in range(tries):
        for name, addr in targets:
            rc, so, se = run_read(["ssh", "-F", "/dev/null", "-T", "-v", "-p", str(port), "-o", "BatchMode=yes",
                                   "-o", "ConnectTimeout=10", "-o", "PubkeyAuthentication=no", "-o",
                                   "PreferredAuthentications=password,keyboard-interactive", "-o",
                                   "NumberOfPasswordPrompts=0", "-o", "StrictHostKeyChecking=no", "-o",
                                   "UserKnownHostsFile=/dev/null", "-o", "GlobalKnownHostsFile=/dev/null",
                                   "root@" + addr, "true"], timeout=40)
            found = methods_of(so + "\n" + se)
            if found:
                return found, name
        if k + 1 < tries:
            sleep(1)
    return [], "none answered"


def journal_accepts(since=None, timeout=1800):
    argv = ["journalctl", "-o", "json", "--no-pager", "-g", "^Accepted ", "SYSLOG_IDENTIFIER=sshd",
            "SYSLOG_IDENTIFIER=sshd-session"]
    if since is not None:
        argv[4:4] = ["--since", "@%d" % (int(since) - 1)]
    rc, so, se = run_read(argv, timeout=timeout)
    if rc is None:
        return None, mask(se)
    if rc != 0 and not so.strip():
        return ([] if "No entries" in se or not se.strip() else None), mask(se.strip()[:200])
    return accepted_of(so), ""


def journal_head():
    rc, so, _se = run_read(["journalctl", "--list-boots", "--no-pager"], timeout=120)
    if rc != 0:
        return None
    m = re.search(r"([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2})", so)
    return m.group(1) if m else None


def btmp_records(root):
    rows = []
    for p in ("/var/log/btmp", "/var/log/btmp.1"):
        try:
            rows.append((p, os.path.getsize(root + p) // 384))
        except OSError:
            rows.append((p, None))
    return rows


def ssh_facts(with_journal=True):
    """Every fact `ssh` reads, each guarded: a fact the host does not yield is None or empty and fails its condition,
    never ending the read."""
    root = ROOT[0]
    f = {}
    f["sshd_t"], f["sshd_t_err"] = sshd_t()
    accts = accounts_of(read_text(root + "/etc/passwd", ""), read_text(root + "/etc/shadow", ""))
    f["accounts"] = accts
    f["eff_root"] = sshd_effective("root")
    f["eff_others"] = {a["name"]: sshd_effective(a["name"]) for a in accts if a["name"] != "root"}
    main_text = read_text(root + SSHD_CONFIG)
    includes, setters, matches = config_lines(main_text)
    listing = names_in(root + SSHD_D)
    f["sshd_d_listing"] = listing
    drops = []
    for name in listing or []:
        p = os.path.join(root + SSHD_D, name)
        _inc, st, mt = config_lines(read_text(p, "") if name.endswith(".conf") else "")
        matches += mt
        drops.append({"name": name, "state": file_state(p), "sha": sha_of(p),
                      "sets": [(k, v) for _n, k, v in st], "included": name.endswith(".conf")})
    f["main"] = {"present": main_text is not None, "includes": includes, "setters": setters}
    f["dropins"] = drops
    f["matches"] = matches if main_text is not None else None
    f["include_first"] = include_first(includes, setters)
    f["dropin"] = file_state(root + DROPIN)
    f["guard"] = guard_state()
    f["ssh_service"] = {k: unit_props("ssh.service").get(k) for k in ("ActiveState", "UnitFileState", "MainPID")}
    f["ssh_socket"] = {k: unit_props("ssh.socket").get(k) for k in ("ActiveState", "UnitFileState")}
    port = (f["eff_root"].get("port") or "22").split()[0]
    f["methods"], f["methods_from"] = probe_methods(port)
    keys = {}
    for a in accts:
        home = a["home"] if a["name"] != "root" else "/root"
        keys[a["name"]] = {fn: keys_lines(read_text(root + home + "/.ssh/" + fn)) if os.path.isfile(
            root + home + "/.ssh/" + fn) else None for fn in ("authorized_keys", "authorized_keys2")}
    f["keys"] = keys
    f["btmp"] = btmp_records(root)
    if with_journal:
        t = time.monotonic()
        rows, err = journal_accepts()
        f["journal_s"] = round(time.monotonic() - t, 1)
        f["journal_ok"] = rows is not None
        f["journal_err"] = err
        f["journal_head"] = journal_head()
        by, kbs = accept_summary(rows or [])
        f["accepts"] = [{"user": u, "method": m, "count": s["count"], "addresses": s["addrs"], "first": s["first"],
                         "last": s["last"]} for (u, m), s in sorted(by.items())]
        f["accepts_by_key"] = [{"user": u, "fp": fp, "count": s["count"], "first": s["first"], "last": s["last"]}
                               for (u, fp), s in sorted(kbs.items())]
        f["others_by_password"] = [u for u in password_users(by) if u != "root"]
    return f


def print_facts(label, f):
    out("SSH %s sshd -t exit %s%s" % (label, f["sshd_t"], (": " + f["sshd_t_err"]) if f["sshd_t_err"] else ""))
    for k in SHOWN:
        out("SSH %s in force for root, from an address outside: %s %s" % (label, k, f["eff_root"].get(k, "-")))
    for name, e in sorted(f["eff_others"].items()):
        out("SSH %s in force for %s: passwordauthentication %s, kbdinteractiveauthentication %s" % (
            label, name, e.get("passwordauthentication", "-"), e.get("kbdinteractiveauthentication", "-")))
    out("SSH %s sshd_config: %s; Include lines %s; lines setting an authentication keyword %s; Match lines in "
        "sshd's files %s" % (label, "present" if f["main"]["present"] else "ABSENT", f["main"]["includes"],
                             f["main"]["setters"], f["matches"]))
    out("SSH %s the drop-ins' directory: %s" % (label, f["sshd_d_listing"]))
    for d in f["dropins"]:
        out("SSH %s drop-in %s: %s sha256 %s, read by sshd %s, sets %s" % (label, d["name"], d["state"], d["sha"],
                                                                         d["included"], d["sets"]))
    out("SSH %s Include of the drop-ins before every password keyword of sshd_config: %s" % (label,
                                                                                        f["include_first"]))
    out("SSH %s %s: %s; guard %s.timer: %s" % (label, DROPIN, f["dropin"], GUARD, f["guard"]))
    out("SSH %s ssh.service %s; ssh.socket %s" % (label, f["ssh_service"], f["ssh_socket"]))
    out("SSH %s methods sshd offers root: %s (read from %s)" % (label, f["methods"], f["methods_from"]))
    for a in f["accounts"]:
        out("SSH %s account %s uid %s shell %s password %s" % (label, a["name"], a["uid"], a["shell"],
                                                              a["password"]))
    for name in sorted(f["keys"]):
        for fn, rows in sorted(f["keys"][name].items()):
            if rows is None:
                out("SSH %s %s's %s: absent" % (label, name, fn))
                continue
            out("SSH %s %s's %s: %d key lines" % (label, name, fn, len(rows)))
            for i, r in enumerate(rows, 1):
                out("SSH %s %s's %s #%d: %s" % (label, name, fn, i, ("%s %s bits %s, options %s, comment %s" % (
                    r["type"], r["bits"], r["fp"], "yes" if r["options"] else "no",
                    "yes" if r["comment"] else "no")) if r["parsed"] else "a line this read does not parse"))
    for p, n in f["btmp"]:
        out("SSH %s %s: %s failed login records" % (label, p, "absent" if n is None else n))
    if "journal_ok" in f:
        out("SSH %s the journal from %s, read in %s s: %s" % (label, f["journal_head"], f["journal_s"],
                                                             "read" if f["journal_ok"] else "UNREADABLE " +
                                                             f["journal_err"]))
        for a in f["accepts"]:
            out("SSH %s accepted %s by %s: %d logins from %d addresses, the first %s, the last %s" % (
                label, a["user"], a["method"], a["count"], a["addresses"], utc(a["first"] / 1e6),
                utc(a["last"] / 1e6)))
        for k in f["accepts_by_key"]:
            out("SSH %s accepted %s by the key %s: %d logins, the first %s, the last %s" % (
                label, k["user"], k["fp"], k["count"], utc(k["first"] / 1e6), utc(k["last"] / 1e6)))
        out("SSH %s accounts other than root that logged in by password: %s" % (label, f["others_by_password"]))


def root_fps(f):
    return [r["fp"] for rows in (f["keys"].get("root") or {}).values() if rows for r in rows if r.get("parsed")]


def mode_ssh(label):
    assert label in ("before", "after"), "ssh takes before or after"
    f = ssh_facts(with_journal=label == "before")
    print_facts(label, f)
    write_json(os.path.join(W[0], "state", "ssh-%s.json" % label), f)
    if label == "before":
        verdict, why = pre_verdict(f)
        for w in why:
            out("G-PRE reason: %s" % w)
        out("G-PRE %s" % verdict)
        return 4 if verdict == "HOLD" else 0
    bdoc0 = read_text(os.path.join(W[0], "state", "ssh-before.json"))
    if bdoc0 and pre_verdict(json.loads(bdoc0))[0] == "KEYONLY":
        good = f["sshd_t"] == 0 and keyonly(f["eff_root"], f["eff_others"], f["methods"])
        out("G-SSH KEYONLY %s: root and every login account refused a password, as before B-SSH" % (
            "PASS" if good else "FAIL"))
        return 0 if good else 4
    boss = read_text(os.path.join(W[0], "state", "ssh-boss.json"))
    bdoc = json.loads(boss) if boss else {}
    seen = []
    if bdoc.get("fp") and bdoc.get("reload_at"):
        rows, _err = journal_accepts(since=bdoc["reload_at"], timeout=120)
        seen = [r for r in rows or [] if r[1] == "publickey" and r[2] == "root" and r[4] == bdoc["fp"]
                and r[0] >= int(bdoc["reload_at"] * 1e6)]
    try:
        st = os.lstat(ROOT[0] + DROPIN)
        dstate = (sha_of(ROOT[0] + DROPIN), st.st_mode & 0o7777, st.st_uid)
    except OSError:
        dstate = None
    good, checks = ssh_reading(dstate, f["eff_root"], f["eff_others"] or {"(none but root)": f["eff_root"]},
                               f["methods"], f["guard"], f["sshd_t"], bdoc.get("fp"), root_fps(f), seen)
    for k, v in checks.items():
        out("G-SSH %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- B-SSH: the Boss's own terminal ---------------------------------------------------------------------------------

RU = {
    "intro": "ТЗ-70: вход на сервер в Варшаве — только по ключу.\n"
             "Вставьте ПУБЛИЧНЫЙ ключ из Termius (Keychain → ваш ключ → Copy public key) и нажмите Enter:",
    "again": "Это не публичный ключ (%s). В Termius: Keychain → ключ → Copy public key. Ещё раз:",
    "added": "Ключ добавлен: %s.\nТеперь в Termius откройте НОВОЕ подключение к серверу в Варшаве — оно войдёт по ключу. "
             "Это окно не закрывайте; если оно закроется — вставьте ту же строку снова. Жду до 15 минут.",
    "present": "Этот ключ уже стоит на сервере: %s.\nОткройте в Termius НОВОЕ подключение к серверу в Варшаве. Жду до "
               "15 минут.",
    "password": "Вход был по паролю, а не по ключу. В Termius у сервера в Варшаве: Edit → Key → выберите этот ключ, "
                "затем снова откройте новое подключение.",
    "proved": "Вход по ключу виден. Выключаю вход по паролю…",
    "keyonly": "Готово: вход по паролю выключен. Откройте ЕЩЁ ОДНО новое подключение к серверу в Варшаве — ключом. "
               "Если его не будет 9 минут, сервер сам вернёт вход по паролю — ничего не потеряется.",
    "confirmed": "Подтверждено: на сервер в Варшаве теперь входят только по ключу. Консоль Vultr с паролем root "
                 "работает как прежде.",
    "nokey": "За 15 минут входа по ключу не было — ничего не изменено, пароль работает как раньше.",
    "restored": "Второго входа по ключу не было — вход по паролю возвращён, ничего не изменено.",
    "failed": "Ошибка на сервере — всё возвращено как было, пароль работает.",
    "aborted": "Прервано — всё возвращено как было, пароль работает.",
    "refused": "Сейчас этот шаг выполнить нельзя: %s. Ничего не изменено.",
}


def blog(msg):
    with open(os.path.join(W[0], "logs", "35-B-SSH.log"), "a", encoding="utf-8") as fh:
        fh.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))


def add_key(line_type, blob, root=None):
    """The Boss's key appended to root's authorized keys - the file replaced by exclusive create, fsync and rename at
    0600, every line it held kept - unless its blob is there already. Returns 'added' or 'present'."""
    root = ROOT[0] if root is None else root
    d, path, tmp = root + SSH_DIR, root + AUTH_KEYS, root + AUTH_KEYS + TMP_SUFFIX
    if not os.path.isdir(d):
        os.mkdir(d, 0o700)
        os.chmod(d, 0o700)
    old = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors="surrogateescape") as fh:
            old = fh.read()
    want = base64.b64encode(blob).decode("ascii")
    for ln in old.split("\n"):
        f = ln.split()
        if want in f:
            return "present"
    text = old + ("" if not old or old.endswith("\n") else "\n") + "%s %s %s\n" % (line_type, want, KEY_COMMENT)
    if os.path.lexists(tmp):
        os.remove(tmp)
    with open(tmp, "x", encoding="utf-8", errors="surrogateescape") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, 0o600)
    os.rename(tmp, path)
    return "added"


def wait_login(fp, since, deadline, now, sleep, say, said=None, after=None):
    """The Boss's login as root by the key `fp`, read in the journal from `since` - and strictly after the login
    `after`, where one is given - until `deadline`: its realtime, or None. A login by password in the meantime is
    told him once."""
    said = said if said is not None else set()
    floor = max(int(since * 1e6), int(after * 1e6) + 1 if after is not None else 0)
    while True:
        rows, _err = journal_accepts(since=since, timeout=60)
        for t, method, user, _addr, kfp in rows or []:
            if t < floor or user != "root":
                continue
            if method == "publickey" and kfp == fp:
                return t / 1e6
            if method == "password" and "password" not in said:
                said.add("password")
                blog("a login of root by password after %s: told the Boss to choose the key" % utc(since))
                say(RU["password"])
        if now() >= deadline:
            return None
        sleep(POLL_S)


def reload_sshd():
    """sshd's configuration read again where ssh.service runs; under socket activation a service not running reads
    it at its next start. Returns the reload's exit, 0 where nothing was to reload."""
    rc, so, _se = run_read(["systemctl", "is-active", "ssh.service"])
    if rc == 0 and so.strip() == "active":
        rc2, _so, se2 = run_read(["systemctl", "reload", "ssh.service"], timeout=60)
        blog("systemctl reload ssh.service exit %s %s" % (rc2, mask(se2.strip()[:200])))
        return rc2
    blog("ssh.service %s: nothing to reload" % (so.strip() or "unreadable"))
    return 0


def undo(why):
    """Every change of B-SSH's second step undone: the drop-in removed, sshd reloaded, the guard stopped. The key
    added stays - a public key of the Boss's."""
    root = ROOT[0]
    for p in (root + DROPIN, root + DROPIN + TMP_SUFFIX):
        if os.path.lexists(p):
            os.remove(p)
    rel = reload_sshd()
    rc, _so, se = run_read(["systemctl", "stop", GUARD + ".timer"])
    blog("UNDO (%s): the drop-in %s, sshd reloaded exit %s, the guard stopped exit %s %s" % (
        why, file_state(root + DROPIN), rel, rc, mask(se.strip()[:120])))


def preconditions():
    """What B-SSH's own run reads before it changes anything: G-PRE's OPEN from `ssh before`, and the facts it read
    that may have moved since - each a reason to refuse."""
    root = ROOT[0]
    why = []
    doc = read_text(os.path.join(W[0], "state", "ssh-before.json"))
    if not doc:
        why.append("ssh before has not run")
    else:
        before = json.loads(doc)
        verdict, reasons = pre_verdict(before)
        if verdict != "OPEN":
            why.append("G-PRE %s %s" % (verdict, reasons))
    rc, err = sshd_t()
    if rc != 0:
        why.append("sshd -t exit %s %s" % (rc, err))
    if file_state(root + DROPIN) != "absent" or os.path.lexists(root + DROPIN + TMP_SUFFIX):
        why.append("the drop-in or its temporary file stands")
    if guard_state() != "inactive":
        why.append("the guard is not inactive")
    includes, setters, matches = config_lines(read_text(root + SSHD_CONFIG))
    for name in names_in(root + SSHD_D) or []:
        if name.endswith(".conf"):
            matches += config_lines(read_text(os.path.join(root + SSHD_D, name), ""))[2]
    if not include_first(includes, setters) or matches:
        why.append("sshd's files moved: an Include or a Match")
    return why


def mode_boss(ask=None, say=None, now=None, sleep=None):
    """B-SSH. Its last log line is `B-SSH <VERDICT> exit=<n>`, the verdict CONFIRMED, NOKEY, RESTORED, FAILED,
    ABORTED or REFUSED; nothing but CONFIRMED leaves a change but the Boss's public key added."""
    ask = ask or (lambda p: input(p + "\n> "))
    say = say or (lambda m: (sys.stdout.write(m + "\n"), sys.stdout.flush()))
    now, sleep = now or time.time, sleep or time.sleep
    root = ROOT[0]
    state_path = os.path.join(W[0], "state", "ssh-boss.json")
    doc = {"started": now()}
    blog("B-SSH started")

    def final(verdict, msg):
        doc["verdict"] = verdict
        write_json(state_path, doc)
        say(msg)
        blog("B-SSH %s exit=%d" % (verdict, BOSS_EXIT[verdict]))
        return BOSS_EXIT[verdict]

    why = preconditions()
    if why:
        for w in why:
            blog("refused: %s" % w)
        return final("REFUSED", RU["refused"] % "; ".join(why))
    armed = False
    try:
        say(RU["intro"])
        parsed = None
        for k in range(ASK_TRIES):
            try:
                line = ask("")
            except EOFError:
                line = None
            if line is None:
                return final("ABORTED", RU["aborted"])
            try:
                parsed = pubkey_line(line)
                break
            except ValueError as exc:
                blog("a line refused: %s" % exc)
                if k + 1 < ASK_TRIES:
                    say(RU["again"] % exc)
                flush_input()
        if parsed is None:
            return final("ABORTED", RU["aborted"])
        ktype, blob, fp, bits = parsed
        doc.update({"fp": fp, "type": ktype, "bits": bits})
        before_sha = sha_of(root + AUTH_KEYS)
        added = add_key(ktype, blob)
        doc["key"] = added
        t_add = now()
        doc["added_at"] = t_add
        write_json(state_path, doc)
        blog("the Boss's key %s %s bits %s: %s; root's authorized keys %s -> %s" % (
            ktype, bits, fp, added, before_sha, sha_of(root + AUTH_KEYS)))
        say((RU["added"] if added == "added" else RU["present"]) % fp)
        said = set()
        t1 = wait_login(fp, t_add, t_add + FIRST_WAIT_S, now, sleep, say, said)
        if t1 is None:
            blog("no login of root by the key %s within %d s" % (fp, FIRST_WAIT_S))
            return final("NOKEY", RU["nokey"])
        doc["first_login"] = t1
        blog("the Boss's login by his key at %s: proved" % utc(t1))
        say(RU["proved"])
        tmp = root + DROPIN + TMP_SUFFIX
        with open(tmp, "x", encoding="utf-8") as fh:
            fh.write(SSHD_TEXT)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        assert sha_of(tmp) == SSHD_SHA256, "the drop-in's text is not its SHA-256"
        revert = "rm -f %s; systemctl is-active --quiet ssh.service && systemctl reload ssh.service; true" % (
            root + DROPIN)
        rc, _so, se = run_read(["systemd-run", "--quiet", "--collect", "--unit=" + GUARD,
                                "--on-active=%d" % GUARD_S, "--timer-property=AccuracySec=1s", "/bin/sh", "-c",
                                revert])
        if rc != 0 or guard_state() != "active":
            os.remove(tmp)
            blog("the guard not armed: systemd-run exit %s %s" % (rc, mask(se.strip()[:200])))
            return final("FAILED", RU["failed"])
        armed = True
        doc["guard_at"] = now()
        blog("guard armed: %d s from now the drop-in is removed and sshd reloaded, unless the Boss's next login by "
             "his key stops it" % GUARD_S)
        os.rename(tmp, root + DROPIN)
        rc, err = sshd_t()
        blog("the drop-in installed, %s; sshd -t exit %s %s" % (file_state(root + DROPIN), rc, err))
        if rc != 0:
            undo("sshd -t")
            armed = False
            return final("FAILED", RU["failed"])
        if reload_sshd() != 0:
            undo("the reload")
            armed = False
            return final("FAILED", RU["failed"])
        t_reload = now()
        doc["reload_at"] = t_reload
        eff = sshd_effective("root")
        bad = [k for k, v in SSHD_IN_FORCE if eff.get(k) != v]
        port = (eff.get("port") or "22").split()[0]
        methods, frm = probe_methods(port, sleep=sleep)
        blog("in force for root from an address outside: %s; methods offered %s (from %s)" % (
            ", ".join("%s %s" % (k, eff.get(k)) for k, _v in SSHD_IN_FORCE), methods, frm))
        if bad or methods != METHODS_ONLY:
            undo("the configuration in force: %s, methods %s" % (bad, methods))
            armed = False
            return final("FAILED", RU["failed"])
        write_json(state_path, doc)
        say(RU["keyonly"])
        t2 = wait_login(fp, t_reload, min(t_reload + SECOND_WAIT_S, doc["guard_at"] + GUARD_S - 30), now, sleep,
                        say, said, after=t1)
        if t2 is None:
            blog("no login of root by the key %s within %d s of the reload" % (fp, SECOND_WAIT_S))
            undo("no second login")
            armed = False
            return final("RESTORED", RU["restored"])
        doc["second_login"] = t2
        rc, _so, se = run_read(["systemctl", "stop", GUARD + ".timer"])
        g = guard_state()
        for _k in range(5):
            if g == "inactive":
                break
            sleep(1)
            g = guard_state()
        blog("the Boss's next login by his key at %s; the guard stopped exit %s %s, now %s; the drop-in %s" % (
            utc(t2), rc, mask(se.strip()[:120]), g, file_state(root + DROPIN)))
        if g != "inactive" or sha_of(root + DROPIN) != SSHD_SHA256:
            undo("the guard or the drop-in after the confirmation")
            armed = False
            return final("FAILED", RU["failed"])
        armed = False
        return final("CONFIRMED", RU["confirmed"])
    except (KeyboardInterrupt, Exception) as exc:
        if isinstance(exc, GuardError):
            raise
        blog("interrupted: %s %s" % (type(exc).__name__, mask(str(exc)[:200])))
        if armed:
            undo("an interruption")
        return final("ABORTED", RU["aborted"])


def flush_input():
    """What a paste left unread on the terminal discarded: a private key's other lines never reach the next ask."""
    try:
        if sys.stdin.isatty():
            termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)
    except (OSError, ValueError):
        pass

# ---- the self-test --------------------------------------------------------------------------------------------------

ST_ED = ("ssh-ed25519", "AAAAC3NzaC1lZDI1NTE5AAAAINnRSp5lxeKESLqDBPP4bIFdWQWssuM7NAhOXjBTUGYR",
         "SHA256:0H0efIOreWdYDuoPbzOwDgvsCV1r6J/uV7ox9bUzDDw", 256)
ST_EC = ("ecdsa-sha2-nistp256", "AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBD46JN2GITLQrqU/Hd6+ycUPNsYXLtp3"
         "VOMat+UHnPrDmLM/oeumh0LXXDZZE7qToG3pH82tfrLjTcSFcbr3hT0=",
         "SHA256:xwtLyqrpIT1I+d2g3JMj397dnZDTB+PpqdUkBnb+AoE", 256)
ST_RSA2048 = ("ssh-rsa", "AAAAB3NzaC1yc2EAAAADAQABAAABAQCipgBClPP8MSbM2MX2QKeZB/t0FkyfaQJ2OVML1st6ko9A0iiaEKpjsFK8hC0o/"
              "8VXQzy/XVQ2AXsM1TPu4X8dXvSVuaQvHTdrW7MThhnKMdwaVPmDhs53eQNQowHsSXtCudZeJwSiTQJSJXGMCRRYWVVp9qflRoI9KZ"
              "kWPHE48hMDbSoyaR+2mAzdXFuzzxhzE5U4MErU/fG4cmnMgeEpBQakbGsGZcDh95kEBXIZYj9VbH9pxF7sP1g3ZQA5/DbWYPvbTJ5"
              "awQe+WUyh3vo9mrcC32QBFJ8ZnyGISEoxQEGH89xqgLnixpxyrI3uQhUTNC0FjMr14TkyiEJxE9eH",
              "SHA256:I8YUAuuEJIHM1zXQUxrbhpHH3DkXLraMPYXzrEcLNpM", 2048)
ST_RSA3072 = ("ssh-rsa", "AAAAB3NzaC1yc2EAAAADAQABAAABgQDE083ccb5rrBboHeJ2sSeaqod7VbX8/FP90Axs4E2hDE4YfNgKu3cA11gMagIm"
              "FaP2c3at9phXccWhApjnjcc4pedIC+QeR6AN38x1MBLjY2mYA3God8XlI8UxD1d99hPvaaQPykejlSUhlFm4kGViaYi6FV0Fh5ezJ"
              "X3L9Jgvn+EtxpJGCWtBvmB6X4rApC2EBxol1vLgjPShhEldsWB4Ax/fXcTWlLBun7qi1fYAysAZlOzWtwEadkzLeub3w6PbebbJhY"
              "LlJ4I0rsVz2aeKzp9efGPD8WGhH0cuUTQ1z9XGi31f+wIg3minBh0+NWG6TRvWf31+VgBPmt0X/TpahrlE5vLAerk3PoimMpEt0LY"
              "jPOXSoxNoBV/wWhC154h4Dji/XKU2o1aCpTy8rQYxf7rcQHzMGwj5NvGYuLD2BRhq26onASJe9dwNCzNR18a8Z9yfejI0ZD4Rpu+l"
              "PxEAnLdx795/3ImvTlkKDC+Z3N6NOEJuqSLpVT6ff0rBVOU=",
              "SHA256:e/1QMfTqiHGkX0uzo0SfR5XmUrE3+Pytnsmee1svVVo", 3072)
#   the four fingerprints are ssh-keygen -lf's of the keys the Architect made for this file, 2026-12-14

STANDIN = r'''#!/usr/bin/env python3
# The capture host's processes in TZ-70's self-test: sshd, ssh, systemctl, journalctl, systemd-run and ip, by name.
import glob, json, os, re, sys
R = os.environ["TZ70_ST_ROOT"]
S = os.path.join(R, "standin.json")
def load():
    with open(S) as fh:
        return json.load(fh)
def save(st):
    with open(S + ".new", "w") as fh:
        json.dump(st, fh)
    os.replace(S + ".new", S)
def lines(path):
    out = []
    with open(path) as fh:
        for ln in fh.read().split("\n"):
            f = ln.strip().split(None, 1)
            if f and not f[0].startswith("#"):
                out.append((f[0].lower(), f[1].strip() if len(f) > 1 else ""))
    return out
def effective():
    eff, seen = {}, []
    def walk(path):
        for k, v in lines(path):
            if k == "include":
                for p in sorted(glob.glob(R + v)):
                    walk(p)
            elif k not in eff:
                eff[k] = v
    walk(R + "/etc/ssh/sshd_config")
    d = {"port": "22", "permitrootlogin": "prohibit-password", "pubkeyauthentication": "yes",
         "passwordauthentication": "yes", "kbdinteractiveauthentication": "yes", "authenticationmethods": "any",
         "usepam": "yes", "permitemptypasswords": "no", "authorizedkeysfile": ".ssh/authorized_keys .ssh/authorized_keys2",
         "maxauthtries": "6"}
    d.update({k: v for k, v in eff.items() if k in d})
    if d["permitrootlogin"] == "prohibit-password":
        d["permitrootlogin"] = "without-password"
    return d
name, a = os.path.basename(sys.argv[0]), sys.argv[1:]
st = load()
st.setdefault("calls", []).append([name] + a[:3])
save(st)
if name == "sshd":
    if a[:1] == ["-t"]:
        if st.get("sshd_t_fail"):
            sys.stderr.write("line 1: Bad configuration option\n")
            sys.exit(255)
        sys.exit(0)
    if a[:1] == ["-T"]:
        for k, v in effective().items():
            print("%s %s" % (k, v))
        sys.exit(0)
    sys.exit(1)
if name == "ssh":
    if not st.get("listen", True) or a[-2].split("@")[-1] in st.get("refuse", []):
        sys.stderr.write("ssh: connect to host port 22: Connection refused\n")
        sys.exit(255)
    e = effective()
    m = ["publickey"] + (["password"] if e["passwordauthentication"] == "yes" else []) + (
        ["keyboard-interactive"] if e["kbdinteractiveauthentication"] == "yes" else [])
    sys.stderr.write("debug1: Authentications that can continue: %s\n" % ",".join(m))
    sys.stderr.write("root@127.0.0.1: Permission denied (%s).\n" % ",".join(m))
    sys.exit(255)
if name == "systemctl":
    units = st.setdefault("units", {})
    if a[:1] == ["show"]:
        u = units.get(a[1], {"Id": a[1], "LoadState": "not-found", "ActiveState": "inactive", "MainPID": "0"})
        for k in [a[i + 1] for i in range(len(a) - 1) if a[i] == "-p"]:
            print("%s=%s" % (k, u.get(k, "")))
        sys.exit(0)
    if a[:1] == ["is-active"]:
        u = units.get(a[-1], {})
        s = u.get("ActiveState", "inactive")
        if u.get("lag"):
            u["lag"] -= 1
            save(st)
            s = "active"
        if "--quiet" not in a:
            print(s)
        sys.exit(0 if s == "active" else 3)
    if a[:2] == ["disable", "--now"]:
        u = units.setdefault(a[2], {})
        u.update({"ActiveState": "inactive", "SubState": "dead", "UnitFileState": "disabled", "MainPID": "0"})
        for pid in u.pop("pids", []):
            p = os.path.join(R, "proc", str(pid))
            for f in glob.glob(p + "/*"):
                os.remove(f)
            os.rmdir(p)
        save(st)
        sys.exit(0)
    if a[:1] == ["reload"] or a[:1] == ["try-reload-or-restart"]:
        st["reloads"] = st.get("reloads", 0) + 1
        save(st)
        sys.exit(st.get("reload_exit", 0))
    if a[:1] == ["stop"]:
        units.setdefault(a[1], {})["ActiveState"] = "inactive"
        units[a[1]]["lag"] = st.get("stop_lag", 0)
        save(st)
        sys.exit(0)
    sys.exit(1)
if name == "systemd-run":
    unit = [x.split("=", 1)[1] for x in a if x.startswith("--unit=")][0]
    if st.get("run_exit", 0):
        sys.exit(st["run_exit"])
    st.setdefault("units", {})[unit + ".timer"] = {"ActiveState": "active"}
    st["guard_cmd"] = a[-1]
    save(st)
    sys.exit(0)
if name == "journalctl":
    if "--list-boots" in a:
        print(" 0 0123456789abcdef0123456789abcdef Sun 2026-08-02 07:24:34 UTC Mon 2026-12-14 21:00:00 UTC")
        sys.exit(0)
    since = None
    if "--since" in a:
        since = int(a[a.index("--since") + 1].lstrip("@")) * 1000000
    rows = []
    p = os.path.join(R, "journal.jsonl")
    if os.path.exists(p):
        with open(p) as fh:
            for ln in fh:
                d = json.loads(ln)
                if since is not None and int(d["__REALTIME_TIMESTAMP"]) < since:
                    continue
                m = d.get("MESSAGE")
                if isinstance(m, str) and not m.startswith("Accepted "):
                    continue
                rows.append(ln.rstrip("\n"))
    if not rows:
        sys.stderr.write("-- No entries --\n")
        sys.exit(1)
    print("\n".join(rows))
    sys.exit(0)
if name == "ip":
    print("2: enp1s0    inet 198.51.100.7/23 metric 100 brd 198.51.101.255 scope global dynamic enp1s0")
    sys.exit(0)
sys.exit(1)
'''

VULTR_SSHD = ("# This is the sshd server system-wide configuration file.\n#\n" + "#\n" * 9 +
              "Include /etc/ssh/sshd_config.d/*.conf\n" + "#\n" * 58 + "KbdInteractiveAuthentication no\n" +
              "#\n" * 22 + "UsePAM yes\n" + "#\n" * 37 + "PermitRootLogin yes\n")


def st_tree(tmp, case):
    """A capture host of the self-test's own under `tmp`: sshd's files as Vultr's image ships them, root and one
    other login account, the recorder's store and its unit file, the stand-ins' state - per `case`."""
    for d in ("etc/ssh/sshd_config.d", "etc/systemd/system", "root/.ssh", "home/linuxuser/.ssh", "proc/4242",
              "var/log", "work/state", "work/logs", "bin"):
        os.makedirs(os.path.join(tmp, d), exist_ok=True)
    with open(os.path.join(tmp, "etc/ssh/sshd_config"), "w") as fh:
        fh.write(VULTR_SSHD.replace("Include", "Match User nobody\nInclude") if case == "match" else VULTR_SSHD)
    if case != "keyonly-file":
        with open(os.path.join(tmp, "etc/ssh/sshd_config.d/50-cloud-init.conf"), "w") as fh:
            fh.write("PasswordAuthentication yes\n")
    else:
        with open(os.path.join(tmp, "etc/ssh/sshd_config.d/10-hardening.conf"), "w") as fh:
            fh.write("PasswordAuthentication no\nPermitRootLogin prohibit-password\n")
    with open(os.path.join(tmp, "etc/passwd"), "w") as fh:
        fh.write("root:x:0:0:root:/root:/bin/bash\ndaemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin\n"
                 "linuxuser:x:1000:1000::/home/linuxuser:/bin/bash\n")
    with open(os.path.join(tmp, "etc/shadow"), "w") as fh:
        fh.write("root:$y$j9T$abcdefghijklmnop$qrstuvwxyz0123456789ABCDEFGHIJKLM:20000:0:99999:7:::\n"
                 "daemon:*:20000:0:99999:7:::\nlinuxuser:!:20000:0:99999:7:::\n")
    with open(os.path.join(tmp, "root/.ssh/authorized_keys"), "w") as fh:
        fh.write("%s %s vultr-panel\n" % ST_EC[:2])
    with open(os.path.join(tmp, "etc/systemd/system", RECORDER_UNIT), "w") as fh:
        fh.write("unit file of the self-test\n")
    with open(os.path.join(tmp, "proc/4242/cmdline"), "wb") as fh:
        fh.write(b"\0".join(a.encode() for a in RECORDER_ARGV) + b"\0")
    with open(os.path.join(tmp, "var/log/btmp"), "wb") as fh:
        fh.write(b"\0" * 384 * 7)
    for i, t in enumerate((1795996800, 1795997100, 1796100000, 1797206400)):
        d = os.path.join(tmp, "var/lib/btc-recorder/btc-updown-5m", str(t))
        os.makedirs(d)
        with open(os.path.join(d, "manifest.json"), "w") as fh:
            json.dump({"streams": {s: {"messages": (415 if i < 2 else 0)} for s in STREAMS}}, fh)
        with open(os.path.join(d, "quotes.jsonl.gz"), "wb") as fh:
            fh.write(b"not to be opened")
    rows = [(1790000000, "password", "root", "203.0.113.5"), (1797000000, "password", "root", "203.0.113.9")]
    if case == "other-password":
        rows.append((1796000000, "password", "linuxuser", "203.0.113.7"))
    with open(os.path.join(tmp, "journal.jsonl"), "w") as fh:
        for t, m, u, a in rows:
            fh.write(json.dumps({"__REALTIME_TIMESTAMP": str(t * 1000000),
                                 "MESSAGE": "Accepted %s for %s from %s port 51000 ssh2" % (m, u, a)}) + "\n")
        fh.write(json.dumps({"__REALTIME_TIMESTAMP": "1797000001000000",
                             "MESSAGE": [ord(c) for c in "Accepted publickey for root from 203.0.113.9 port 2 ssh2: "
                                                         "ECDSA " + ST_EC[2]]}) + "\n")
    st = {"units": {RECORDER_UNIT: {"Id": RECORDER_UNIT, "LoadState": "loaded", "ActiveState": "active",
                                    "SubState": "running", "UnitFileState": "enabled", "MainPID": "4242",
                                    "NRestarts": "0", "pids": [4242]},
                    "ssh.service": {"Id": "ssh.service", "ActiveState": "active", "UnitFileState": "disabled",
                                    "MainPID": "900"},
                    "ssh.socket": {"Id": "ssh.socket", "ActiveState": "active", "UnitFileState": "enabled"}}}
    if case == "sshd-t-fail":
        st["sshd_t_fail"] = True
    if case == "no-listen":
        st["listen"] = False
    with open(os.path.join(tmp, "standin.json"), "w") as fh:
        json.dump(st, fh)
    with open(os.path.join(tmp, "bin", "standin.py"), "w") as fh:
        fh.write(STANDIN)
    os.chmod(os.path.join(tmp, "bin", "standin.py"), 0o755)
    for name in ("sshd", "ssh", "systemctl", "journalctl", "systemd-run", "ip"):
        os.symlink(os.path.join(tmp, "bin", "standin.py"), os.path.join(tmp, "bin", name))


def st_state(tmp):
    with open(os.path.join(tmp, "standin.json")) as fh:
        return json.load(fh)


def st_set(tmp, **kw):
    st = st_state(tmp)
    st.update(kw)
    with open(os.path.join(tmp, "standin.json"), "w") as fh:
        json.dump(st, fh)


def st_login(tmp, t, method, fp=None):
    msg = "Accepted %s for root from 203.0.113.44 port 40000 ssh2" % method + (": ED25519 %s" % fp if fp else "")
    with open(os.path.join(tmp, "journal.jsonl"), "a") as fh:
        fh.write(json.dumps({"__REALTIME_TIMESTAMP": str(int(t * 1000000)), "MESSAGE": msg}) + "\n")


class Clock:
    """The self-test's clock: `sleep` advances it and runs the scenario's step at the instants it names."""

    def __init__(self, t0, steps):
        self.t, self.steps = t0, sorted(steps, key=lambda s: s[0])

    def now(self):
        return self.t

    def sleep(self, s):
        self.t += s
        while self.steps and self.steps[0][0] <= self.t:
            prev, MODE[0] = MODE[0], "selftest"
            try:
                self.steps.pop(0)[1](self.t)
            finally:
                MODE[0] = prev


LAST_OUT = [""]


def pty_case(tmp, key_line, budget=90):
    """B-SSH at a real pseudo-terminal (map section 7 item 189): `boss` in a child whose controlling terminal is a new
    pseudo-terminal, under its own policy and the stand-ins, real time and its own defaults - input() and the screen;
    this parent types the key once the screen asks for it, and makes the Boss's two logins once the screen tells him
    to. Returns (the child's exit, the screen's text)."""
    sys.stdout.flush()
    pid, fd = pty.fork()
    if pid == 0:
        MODE[0] = "boss"
        rc = 1
        try:
            rc = mode_boss()
        finally:
            os._exit(rc if isinstance(rc, int) else 1)
    screen, end = b"", time.time() + budget
    steps = [("ПУБЛИЧНЫЙ ключ", lambda: os.write(fd, key_line.encode("utf-8") + b"\n")),
             ("НОВОЕ подключение", lambda: st_login(tmp, time.time(), "publickey", ST_ED[2])),
             ("ЕЩЁ ОДНО", lambda: (time.sleep(1.1), st_login(tmp, time.time(), "publickey", ST_ED[2])))]
    while time.time() < end:
        r, _w, _x = select.select([fd], [], [], 0.5)
        if r:
            try:
                chunk = os.read(fd, 4096)
            except OSError:
                break
            if not chunk:
                break
            screen += chunk
        if steps and steps[0][0] in screen.decode("utf-8", "replace"):
            steps.pop(0)[1]()
    _pid, status = os.waitpid(pid, 0)
    os.close(fd)
    return (os.WEXITSTATUS(status) if os.WIFEXITED(status) else -1), screen.decode("utf-8", "replace")


def in_mode(mode, fn, *a, **kw):
    """fn run under `mode`'s own audit policy, its printed lines kept aside for a failing check to show: its exit, or
    BLOCKED where it stops on an assert. A refusal by the hook is not caught."""
    prev, prev_out, buf = MODE[0], sys.stdout, io.StringIO()
    MODE[0], sys.stdout = mode, buf
    try:
        return fn(*a, **kw)
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        return "BLOCKED"
    finally:
        MODE[0], sys.stdout = prev, prev_out
        LAST_OUT[0] = buf.getvalue()


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if not cond:
            sys.stderr.write(LAST_OUT[0][-4000:])
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    base = W[0] + "/selftest-tmp" if is_capture_host() else "/tmp/tz70-selftest"
    assert not os.path.lexists(base), "BLOCKED: %s stands" % base
    SELF_TMP[0] = base
    os.mkdir(base)
    saved = (ROOT[0], W[0], os.environ.get("PATH", ""), os.environ.get("TZ70_ST_ROOT"), SLEEP[0])
    SLEEP[0] = lambda s: None
    # ---- the capture host's readings, TZ-73's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-73-sofia-retire.md", "CryptoReports/TZ-73-sofia-retire-report.md"],
                      OWN_TZ)[0] and not number_reading([OWN_TZ, "CryptoTZ/TZ-70-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-70-capture-host-ssh-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-73-sofia-retire.md"], OWN_TZ)[0], "NUMBER")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-70-capture-host-ssh\nd\trefs/pull/70/head\n"
                             "e\trefs/tags/rewardbook-streams-1796692600\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-73-sofia-retire\nd\trefs/heads/tz-70a-capture-host-ssh\n")[1],
       "refs: TZ-73's branch and a TZ-70a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    lit = literal_reading({"deploy/systemd/btc-recorder.service": RECORDER_UNIT_SHA})
    ok(all(lit.values()) and len(lit) == 2, "the literals equal")
    ok(not all(literal_reading({"deploy/systemd/btc-recorder.service": "0" * 64}).values()), "a literal differing")
    # ---- the Boss's key line
    for t, b64, fp, bits in (ST_ED, ST_EC, ST_RSA3072):
        got = pubkey_line("%s %s some comment\n" % (t, b64))
        ok(got[0] == t and got[2] == fp and got[3] == bits, "a %s key read, its fingerprint ssh-keygen's" % t)
    for bad, what in (("%s %s" % ST_RSA2048[:2], "RSA of 2048 bits"), ("-----BEGIN OPENSSH PRIVATE KEY-----", "a "
                      "private key's first line"), ("%s %s\n%s %s" % (ST_ED[:2] + ST_EC[:2]), "two lines"),
                      ('command="x" %s %s' % ST_ED[:2], "options before the key"), ("ssh-ed25519 AAAA====", "garbage"),
                      ("ssh-ed25519 " + ST_EC[1], "a blob of another type"), ("", "nothing"),
                      ("ssh-dss AAAAB3NzaC1kc3M=", "a DSA key"), ("%s %s" % (ST_ED[0], ST_ED[1][:-4]), "a cut blob")):
        try:
            pubkey_line(bad)
            refused = False
        except ValueError:
            refused = True
        ok(refused, "the key line refused: %s" % what)
    rows = keys_lines('%s %s\n# c\ncommand="true" %s %s boss\n%s %s\n\nnot a key\n' % (ST_ED[:2] + ST_EC[:2] +
                                                                                         ST_RSA2048[:2]))
    ok([r.get("fp") for r in rows] == [ST_ED[2], ST_EC[2], ST_RSA2048[2], None]
       and [r.get("options") for r in rows] == [False, True, False, None]
       and [r.get("comment") for r in rows] == [False, True, False, None] and rows[2]["bits"] is None,
       "authorized keys by fingerprint, options and comment, an RSA of 2048 bits listed and not judged")
    # ---- sshd's files and what is in force
    inc, setters, mt = config_lines(VULTR_SSHD)
    ok(inc == [(12, INCLUDE_GLOB)] and setters == [(71, "kbdinteractiveauthentication", "no"), (94, "usepam", "yes"),
                                                   (132, "permitrootlogin", "yes")] and mt == 0,
       "Vultr's sshd_config: Include at 12, PermitRootLogin yes at 132")
    ok(include_first(inc, setters), "the Include first")
    ok(not include_first(*config_lines("PermitRootLogin yes\nInclude %s\n" % INCLUDE_GLOB)[:2]),
       "a PermitRootLogin before the Include")
    ok(not include_first(*config_lines("Include /etc/ssh/other/*.conf\n")[:2]), "no Include of the drop-ins")
    ok(config_lines("Match User x\n  PasswordAuthentication yes\n")[2] == 1, "a Match counted")
    eff, cnt = effective_of("port 22\nport 2222\nPermitRootLogin without-password\n")
    ok(eff == {"port": "22", "permitrootlogin": "without-password"} and cnt["port"] == 2, "sshd -T read")
    ok(methods_of("debug1: Authentications that can continue: publickey,password\nx\n"
                  "debug1: Authentications that can continue: publickey,password\n") == ["publickey,password"]
       and methods_of("nothing") == [], "the methods offered")
    ok(shadow_class("$y$x") == "P" and shadow_class("!") == "L" and shadow_class("*") == "L"
       and shadow_class("!$6$x") == "L" and shadow_class("") == "NP" and shadow_class(None) == "?", "shadow's class")
    acc = accounts_of("root:x:0:0:root:/root:/bin/bash\nd:x:1:1::/:/usr/sbin/nologin\nu:x:1000:1000::/home/u:/bin/sh\n",
                      "root:$y$a:1::\nd:*:1::\n")
    ok([(a["name"], a["password"]) for a in acc] == [("root", "P"), ("u", "?")], "the login accounts")
    jl = "\n".join([json.dumps({"__REALTIME_TIMESTAMP": "1000000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.1 port 5 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "3000000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.2 port 5 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "3500000", "MESSAGE": "Accepted password for root from "
                                "198.51.100.2 port 9 ssh2"}),
                    json.dumps({"__REALTIME_TIMESTAMP": "2000000", "MESSAGE": [ord(c) for c in "Accepted publickey "
                                "for root from 198.51.100.1 port 6 ssh2: ED25519 " + ST_ED[2]]}),
                    json.dumps({"__REALTIME_TIMESTAMP": "4000000", "MESSAGE": "Failed password for root from "
                                "198.51.100.3 port 7 ssh2"}),
                    "not json",
                    json.dumps({"__REALTIME_TIMESTAMP": "5000000", "MESSAGE": "Accepted keyboard-interactive/pam "
                                "for linuxuser from 198.51.100.4 port 8 ssh2"})])
    ar = accepted_of(jl)
    ok(len(ar) == 5 and ar[3][4] == ST_ED[2] and ar[0][4] is None, "the acceptances, a byte message among them")
    by, kbs = accept_summary(ar)
    ok(by[("root", "password")] == {"count": 3, "addrs": 2, "first": 1000000, "last": 3500000}
       and kbs[("root", ST_ED[2])]["count"] == 1, "the acceptances counted, the addresses by count alone")
    ok(password_users(by) == ["linuxuser", "root"], "keyboard-interactive is a password")
    good_f = {"sshd_t": 0, "eff_root": {"passwordauthentication": "yes"}, "include_first": True, "matches": 0,
              "dropin": "absent", "guard": "inactive", "journal_ok": True, "others_by_password": [],
              "methods": ["publickey,password"], "sshd_d_listing": ["50-cloud-init.conf"], "eff_others": {}}
    ok(pre_verdict(good_f) == ("OPEN", []), "G-PRE OPEN")
    for k, v in (("sshd_t", 255), ("include_first", False), ("matches", 1), ("dropin", "file mode 0644 uid 0 bytes 9"),
                 ("guard", "active"), ("journal_ok", False), ("others_by_password", ["linuxuser"]), ("methods", []),
                 ("sshd_d_listing", None), ("eff_root", {})):
        ok(pre_verdict(dict(good_f, **{k: v}))[0] == "HOLD", "G-PRE HOLD on %s" % k)
    ko = dict(good_f, eff_root={"passwordauthentication": "no", "kbdinteractiveauthentication": "no",
                                "permitrootlogin": "without-password"}, methods=["publickey"])
    ok(pre_verdict(ko)[0] == "KEYONLY", "G-PRE KEYONLY")
    ok(pre_verdict(dict(ko, eff_others={"u": {"passwordauthentication": "yes"}}))[0] == "OPEN",
       "another account taking a password is not KEYONLY")
    ok(pre_verdict(dict(ko, methods=["publickey,keyboard-interactive"]))[0] == "OPEN",
       "keyboard-interactive offered is not KEYONLY")
    ok(final_reading("[t] x\n[t] B-SSH NOKEY exit=4\n[t] B-SSH CONFIRMED exit=0\n") == [("NOKEY", 4), ("CONFIRMED", 0)],
       "B-SSH's final lines")
    rr = recorder_reading({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [],
                          RECORDER_UNIT_SHA)
    ok(rr[0] and len(rr[1]) == 5, "G-RECORDER 5 of 5")
    for props, procs, sha in (({"ActiveState": "active", "UnitFileState": "disabled", "MainPID": "0"}, [], None),
                              ({"ActiveState": "inactive", "UnitFileState": "enabled", "MainPID": "0"}, [], None),
                              ({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [7], None),
                              ({"ActiveState": "inactive", "UnitFileState": "disabled", "MainPID": "0"}, [], "0")):
        ok(not recorder_reading(props, procs, sha or RECORDER_UNIT_SHA)[0], "G-RECORDER FAIL on one condition")
    fc = feed_counts([(1, {"twap60": 3}), (2, {}), (3, {"binance": 1})])
    ok(fc == {"intervals": 3, "with_any": 2, "by_stream": {"twap60": 1, "twap30": 0, "chainlink": 0, "binance": 1},
              "last_with_any": 3}, "the feed counted")
    eff_ok = dict(SSHD_IN_FORCE)
    sr = ssh_reading((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2],
                     [ST_ED[2]], [1])
    ok(sr[0] and len(sr[1]) == 6, "G-SSH 6 of 6")
    for args in (((SSHD_SHA256, 0o600, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_ED[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), dict(eff_ok, permitrootlogin="yes"), {"u": eff_ok}, ["publickey"],
                  "inactive", 0, ST_ED[2], [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": {"passwordauthentication": "yes"}}, ["publickey"],
                  "inactive", 0, ST_ED[2], [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey,password"], "inactive", 0, ST_ED[2],
                  [ST_ED[2]], [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "active", 0, ST_ED[2], [ST_ED[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_EC[2]],
                  [1]),
                 ((SSHD_SHA256, 0o644, 0), eff_ok, {"u": eff_ok}, ["publickey"], "inactive", 0, ST_ED[2], [ST_ED[2]],
                  [])):
        ok(not ssh_reading(*args)[0], "G-SSH FAIL on one condition")
    ok(sha256_bytes(SSHD_TEXT.encode()) == SSHD_SHA256 and SSHD_TEXT.count("\n") == 6, "the drop-in's text")
    ok(mask("from 203.0.113.5 port 22, 10.0.0.1") == "from <ipv4> port 22, <ipv4>", "an address masked")
    # ---- the hook, as a pure function
    r = ""
    pol = [("ssh", "open", ("/etc/shadow", "r", 0), True), ("recorder", "open", ("/etc/shadow", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/kalshi-host", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/config", "r", 0), False),
           ("ssh", "open", ("/root/.ssh/authorized_keys", "r", 0), True),
           ("ssh", "open", ("/root/.ssh/authorized_keys", "w", 0), False),
           ("boss", "open", ("/root/.ssh/authorized_keys.tz70", "x", 0), True),
           ("boss", "open", ("/root/.ssh/authorized_keys", "a", 0), False),
           ("boss", "open", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf.tz70", "x", 0), True),
           ("boss", "open", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf", "w", 0), False),
           ("boss", "open", ("/etc/ssh/sshd_config", "w", 0), False),
           ("ssh", "open", ("/etc/ssh/ssh_host_ed25519_key", "r", 0), False),
           ("ssh", "open", ("/etc/ssh/ssh_host_ed25519_key.pub", "r", 0), True),
           ("recorder", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/manifest.json", "r", 0), True),
           ("recorder", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/quotes.jsonl.gz", "rb", 0), False),
           ("ssh", "open", ("/var/lib/btc-recorder/btc-updown-5m/1796000000/manifest.json", "r", 0), False),
           ("recorder", "open", ("/var/lib/btc-recorder/runtime.jsonl", "r", 0), False),
           ("recorder", "os.listdir", ("/var/lib/btc-recorder/btc-updown-5m",), True),
           ("recorder", "os.listdir", ("/var/lib/btc-recorder",), False),
           ("ssh", "os.listdir", ("/root/.ssh",), False),
           ("ssh", "os.listdir", ("/etc/ssh/sshd_config.d",), True),
           ("recorder", "os.listdir", ("/etc/ssh/sshd_config.d",), False),
           ("ssh", "open", ("/var/lib/liq-guard/state.json", "r", 0), False),
           ("ssh", "open", ("/home/linuxuser/.ssh/authorized_keys", "r", 0), True),
           ("boss", "os.rename", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf.tz70",
                                  "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"), True),
           ("boss", "os.remove", ("/etc/ssh/sshd_config.d/50-cloud-init.conf",), False),
           ("boss", "os.rename", ("/root/.ssh/authorized_keys.tz70", "/root/.ssh/authorized_keys"), True),
           ("boss", "os.remove", ("/root/.ssh/authorized_keys",), False),
           ("ssh", "os.remove", ("/etc/ssh/sshd_config.d/00-btc-5m-twap.conf",), False),
           ("boss", "os.remove", ("relative/x",), False),
           ("recorder", "os.remove", ("/var/lib/btc-recorder/btc-updown-5m/1/manifest.json",), False),
           ("ssh", "subprocess.Popen", ("sshd", ["sshd", "-t"]), True),
           ("ssh", "subprocess.Popen", ("systemd-run", ["systemd-run"]), False),
           ("boss", "subprocess.Popen", ("systemd-run", ["systemd-run"]), True),
           ("recorder", "subprocess.Popen", ("ssh", ["ssh"]), False),
           ("ssh", "subprocess.Popen", ("bash", ["bash"]), False),
           ("ssh", "socket.__new__", (None, socket.AF_INET, 1), False),
           ("reclaim", "open", ("/root/btc-forensics/x", "xb", 0), True),
           ("reclaim", "open", ("/root/btc-forensics/x", "wb", 0), False),
           ("ssh", "open", (WORK + "/state/ssh-before.json", "w", 0), True),
           ("ssh", "open", ("/root/elsewhere", "w", 0), False)]
    for mode, event, args, allowed in pol:
        why = policy(mode, event, args, r)
        ok((why is None) == allowed, "the hook: %s %s %s %s" % (mode, event, args[0], "allowed" if allowed else
                                                                 "refused"))
    # ---- the modes, each on a tree of its own under its own policy, the host's processes stood in on PATH
    try:
        def tree(case):
            tmp = os.path.join(base, case)
            os.makedirs(tmp)
            st_tree(tmp, case)
            ROOT[0], W[0] = tmp, os.path.join(tmp, "work")
            os.environ["TZ70_ST_ROOT"] = tmp
            os.environ["PATH"] = os.path.join(tmp, "bin") + os.pathsep + saved[2]
            return tmp

        tmp = tree("vultr")
        ok(in_mode("recorder", mode_recorder, "before") == 0, "recorder before")
        with open(os.path.join(W[0], "state", "recorder-before.json")) as fh:
            rb = json.load(fh)
        ok(rb["procs"] == 1 and rb["feed"]["intervals"] == 4 and rb["feed"]["with_any"] == 2
           and rb["feed"]["last_with_any"] == 1795997100, "recorder before: one process, the feed counted")
        ok(in_mode("recorder", mode_recorder, "after") == 4, "recorder after, before B-RECORDER: FAIL")
        rc, _so, _se = in_mode("recorder", run, ["systemctl", "disable", "--now", RECORDER_UNIT])
        ok(rc == 0 and in_mode("recorder", mode_recorder, "after") == 4, "the unit file not the map's: FAIL")
        with open(os.path.join(tmp, "etc/systemd/system", RECORDER_UNIT), "w") as fh:
            fh.write("other bytes\n")
        ok(in_mode("recorder", mode_recorder, "after", want=sha256_bytes(b"other bytes\n")) == 0,
           "G-RECORDER PASS after B-RECORDER, its unit file at the SHA-256 wanted")
        try:
            in_mode("ssh", feed_rows)
            refused = False
        except GuardError:
            refused = True
        ok(refused and REFUSED.pop()[0] == "os.listdir", "the store listed in mode ssh: refused by the hook")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before on Vultr's files: OPEN")
        with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
            sb = json.load(fh)
        ok(sb["methods"] == ["publickey,password"] and sb["eff_root"]["permitrootlogin"] == "yes"
           and sb["others_by_password"] == [] and root_fps(sb) == [ST_EC[2]]
           and [a["count"] for a in sb["accepts"]] == [2, 1] and sb["journal_head"] == "2026-08-02 07:24:34",
           "ssh before: what it read")

        def boss_case(steps, lines, t0=1797300000.0):
            clock = Clock(t0, steps)
            told = []
            it = iter(lines)

            def ask(_p):
                try:
                    v = next(it)
                except StopIteration:
                    raise EOFError
                return v
            rc = in_mode("boss", mode_boss, ask=ask, say=told.append, now=clock.now, sleep=clock.sleep)
            return rc, told, clock

        key_line = "%s %s my-phone" % ST_ED[:2]
        rc, told, clock = boss_case([(1797300010, lambda t: st_login(tmp, t, "password")),
                                     (1797300030, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300060, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))],
                                    ["-----BEGIN OPENSSH PRIVATE KEY-----", key_line])
        st = st_state(tmp)
        akeys = read_text(os.path.join(tmp, "root/.ssh/authorized_keys"))
        ok(rc == 0 and sha_of(tmp + DROPIN) == SSHD_SHA256 and st["units"][GUARD + ".timer"]["ActiveState"] ==
           "inactive" and st["reloads"] == 1 and akeys.count("\n") == 2 and ST_ED[1] in akeys
           and "my-phone" not in akeys and KEY_COMMENT in akeys and ST_EC[1] in akeys,
           "B-SSH CONFIRMED: the drop-in in place, the guard stopped, one reload, the key added, the panel's kept")
        ok(any(m == RU["password"] for m in told) and any(m == RU["again"] % "a private key: the PUBLIC line alone"
                                                          for m in told),
           "the Boss told of a private key's line and of a login by password")
        logt = read_text(os.path.join(W[0], "logs", "35-B-SSH.log"))
        ok(final_reading(logt) == [("CONFIRMED", 0)] and "BEGIN OPENSSH" not in logt and IPV4.search(logt) is None
           and ST_ED[1] not in logt, "B-SSH's log: its final line, no key's text and no address")
        ok(st["guard_cmd"].startswith("rm -f %s;" % (tmp + DROPIN)), "the guard removes the drop-in")
        ok(in_mode("ssh", mode_ssh, "after") == 0, "G-SSH PASS after CONFIRMED")
        ok(boss_case([], [key_line], t0=1797400000.0)[0] == BOSS_EXIT["REFUSED"],
           "B-SSH refused once the drop-in stands")
        # NOKEY: no login by the key
        tmp = tree("nokey")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, told, clock = boss_case([(1797300040, lambda t: st_login(tmp, t, "publickey", ST_EC[2]))], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["NOKEY"] and file_state(tmp + DROPIN) == "absent" and GUARD + ".timer" not in st["units"]
           and clock.t >= 1797300000 + FIRST_WAIT_S and ST_ED[1] in read_text(tmp + AUTH_KEYS),
           "B-SSH NOKEY, a login by another key not his: nothing changed but the key, after %d s" % FIRST_WAIT_S)
        ok(in_mode("ssh", mode_ssh, "after") == 4, "G-SSH FAIL after NOKEY")
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line],
                                    t0=1797300000.0)
        ok(rc == BOSS_EXIT["RESTORED"] and file_state(tmp + DROPIN) == "absent"
           and st_state(tmp)["units"][GUARD + ".timer"]["ActiveState"] == "inactive"
           and st_state(tmp)["reloads"] == 2
           and read_text(tmp + AUTH_KEYS).count(ST_ED[1]) == 1,
           "B-SSH again, the key present once: RESTORED, the drop-in removed, the guard stopped")
        ok([v for v, _e in final_reading(read_text(os.path.join(W[0], "logs", "35-B-SSH.log")))] == ["NOKEY",
                                                                                                    "RESTORED"],
           "B-SSH's log: two runs")
        # CONFIRMED where the guard reads active for a moment after its stop
        tmp = tree("lag")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        st_set(tmp, stop_lag=2)
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300050, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line])
        ok(rc == 0 and sha_of(tmp + DROPIN) == SSHD_SHA256, "B-SSH CONFIRMED, the guard read inactive on its third read "
                                                             "after its stop")
        # FAILED: sshd -t refuses the drop-in
        tmp = tree("sshd-late")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, told, clock = boss_case([(1797300020, lambda t: (st_login(tmp, t, "publickey", ST_ED[2]),
                                                             st_set(tmp, sshd_t_fail=True)))], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["FAILED"] and file_state(tmp + DROPIN) == "absent"
           and st["units"][GUARD + ".timer"]["ActiveState"] == "inactive", "B-SSH FAILED on sshd -t: undone")
        # FAILED: the guard not armed
        tmp = tree("norun")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        st_set(tmp, run_exit=1)
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2]))], [key_line])
        ok(rc == BOSS_EXIT["FAILED"] and file_state(tmp + DROPIN) == "absent"
           and not os.path.lexists(tmp + DROPIN + TMP_SUFFIX) and st_state(tmp).get("reloads", 0) == 0,
           "B-SSH FAILED, the guard not armed: no drop-in, no reload")
        # ABORTED: an interruption after the guard is armed
        tmp = tree("interrupt")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")

        def boom(t):
            raise KeyboardInterrupt
        rc, told, clock = boss_case([(1797300020, lambda t: st_login(tmp, t, "publickey", ST_ED[2])),
                                     (1797300030, boom)], [key_line])
        st = st_state(tmp)
        ok(rc == BOSS_EXIT["ABORTED"] and file_state(tmp + DROPIN) == "absent"
           and st["units"][GUARD + ".timer"]["ActiveState"] == "inactive", "B-SSH ABORTED after arming: undone")
        rc, told, clock = boss_case([], ["not a key", "nor this", "nor that"])
        ok(rc == BOSS_EXIT["ABORTED"] and len([m for m in told if "не публичный" in m]) == 2, "three lines refused")
        # HOLD, KEYONLY
        for case, want in (("match", 4), ("other-password", 4), ("sshd-t-fail", 4), ("no-listen", 4),
                           ("keyonly-file", 0)):
            tmp = tree(case)
            got = in_mode("ssh", mode_ssh, "before")
            with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
                v = pre_verdict(json.load(fh))[0]
            ok(got == want and v == ("KEYONLY" if want == 0 else "HOLD"), "ssh before on %s: %s" % (case, v))
            if want == 0:
                ok(in_mode("ssh", mode_ssh, "after") == 0 and "G-SSH KEYONLY PASS" in LAST_OUT[0],
                   "ssh after on %s: G-SSH KEYONLY PASS" % case)
            if want == 4:
                ok(boss_case([], [key_line])[0] == BOSS_EXIT["REFUSED"] and file_state(tmp + DROPIN) == "absent",
                   "B-SSH refused on %s" % case)
        tmp = tree("pty")
        ok(in_mode("ssh", mode_ssh, "before") == 0, "ssh before: OPEN")
        rc, screen = pty_case(tmp, key_line)
        logt = read_text(os.path.join(W[0], "logs", "35-B-SSH.log"))
        ok(rc == 0 and final_reading(logt) == [("CONFIRMED", 0)] and sha_of(tmp + DROPIN) == SSHD_SHA256
           and RU["confirmed"] in screen and ST_ED[1] not in logt and IPV4.search(logt) is None,
           "B-SSH at a real pseudo-terminal: the key typed once asked, CONFIRMED, its log without the key's text")
        tmp = tree("loopback-closed")
        st_set(tmp, refuse=["127.0.0.1"])
        got = in_mode("ssh", mode_ssh, "before")
        with open(os.path.join(W[0], "state", "ssh-before.json")) as fh:
            sb = json.load(fh)
        ok(got == 0 and sb["methods"] == ["publickey,password"] and sb["methods_from"] ==
           "a global address of the host, #1" and IPV4.search(LAST_OUT[0]) is None,
           "loopback closed: the methods read from the host's global address, the address never printed")
    finally:
        ROOT[0], W[0], SLEEP[0] = saved[0], saved[1], saved[4]
        os.environ["PATH"] = saved[2]
        if saved[3] is None:
            os.environ.pop("TZ70_ST_ROOT", None)
        else:
            os.environ["TZ70_ST_ROOT"] = saved[3]
    MODE[0] = "selftest"
    remove_tree(base)
    SELF_TMP[0] = None
    assert not os.path.lexists(base), "the self-test's tree stands"
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] and not REFUSED else 1

# ---- main ------------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "recorder": (1, mode_recorder),
         "ssh": (1, mode_ssh), "boss": (0, mode_boss), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    assert mode == "selftest" or is_capture_host(), "BLOCKED: %s runs on the capture host" % mode
    assert mode == "selftest" or os.getcwd() == WORK, "run from %s" % WORK
    assert mode in ("selftest", "fingerprint", "number", "refs") or os.geteuid() == 0, "run as root"
    MODE[0] = mode
    out("TZ-70 %s %s %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hook %d; exit %s" % (peak(), len(REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```
