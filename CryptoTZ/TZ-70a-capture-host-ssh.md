# TZ-70a — The capture host's SSH by key alone: sshd asked whether it accepts the Boss's key for root — his public line offered, no signature, no login made; his login by that key read in the journal, and waited for only where it is not there yet; then TZ-58's drop-in under a guard, kept only where sshd itself answers that every password is refused and his key accepted, else every change undone at once

**Canonical filename:** `TZ-70a-capture-host-ssh.md`. The committed file takes this name and no other.

**Written 2026-12-19.**

**Executor model: Claude Opus 5.5.** sshd's configuration changed under a guard on the host the session itself runs on.

**Required System Map revision:** `2026-12-19-f`, which ships with this TZ in one upload onto `main` at `b98f53c`, which
carries revision `2026-12-19-e`. The revision moves no row and no anchor (CANON hard rule 17).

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
table's row of `research/tz70-capture-host-ssh.py` and the trees on the host; §6, the rows `host`, `host identity, for TZ
host gates`, `the capture host's memory, read by TZ-74, 2026-12-18`, `the capture host's SSH — read by TZ-70,
2026-12-16`, `language`, `git remote`, `disk`, `disk floors and caps, as each code reads them`, `memory`, `sandbox limit
— destructive actions` and `harness — background output`; §7 items 77, 82, 84, 91, 95, 118, 119, 124, 137, 138, 144,
150, 156, 167, 174, 183, 219, 221, 228, 235, 237, 240, 249, 253, 254, 257 and 262; §9, the rows O7 and O15.

**Host gate:** §0.3 — the capture host, by map §6's host identity. It reads nothing of any capture but §0.3's counts.

**Written authorization (contract §10).** **No request of any venue**, and none of any kind from the instrument: its
hooks refuse every socket. On the capture host, by B-HARDEN alone: **the drop-in
`/etc/ssh/sshd_config.d/00-btc-5m-twap.conf` installed, `ssh.service` reloaded, and a transient timer of systemd's,
`tz70a-ssh-revert.timer`, armed and stopped** — every one undone by B-HARDEN itself, or by that timer, where sshd's
answers do not hold (§1.4). `ssh` from this host to its own sshd by the two probes alone — one offers no key, one offers
the Boss's public line and can sign nothing — answering no prompt and logging in nowhere; `sudo -l -U`, which lists and
runs nothing; `git` and `gh` as §3 names them. Nothing on the Kalshi host and no connection to it.

**Money.** None. Nothing trades, nothing moves.

**Before EXECUTE:** the Boss has logged in to this host once by his key — §3.3's first text, which the Architect gave him
with this TZ. It is no gate: where he has not, §3.3 asks him and waits.

**When:** any day and hour. About 30 minutes, and nothing of the Boss's once his login by the key is in the journal.

**What this TZ is.** The second step of map §9 O15. **This host holds the Executor's key to the Kalshi host, so a root
password guessed here is root on every host of the project**, and root's password here has been tried `755,986` times
(TZ-70's report). TZ-70 retired the recorder, added the Boss's key to root's, and changed nothing of sshd: his next
login was made by his password, and both of its waits hung on him. **This TZ asks sshd what it can answer itself, asks
the Boss for one login by his key, at any time before the change, and then makes the change in seconds and lets sshd's
own answers keep it or undo it.** Nothing is asked of him at a terminal and no second login of his is waited for.
**Vultr's console stays his way in by password**: it is not sshd.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz70a-work /root/tz70a-work/logs /root/tz70a-work/state; echo "exit=$?"
```

`exit=0` proves none existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz70a-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument, staged beside the file it loads, and its self-test

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, and copy TZ-70's committed
instrument from the same checkout beside it, with this script, verbatim, its one argument the destination, its output
into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz70a-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-70a-capture-host-ssh.md"
COPIED = "research/tz70-capture-host-ssh.py"
DEST = sys.argv[1]
WANT = {
    "research/tz70a-capture-host-ssh.py": "7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4",
    "research/tz70-capture-host-ssh.py": "e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07",
}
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
assert sorted(found) == ["research/tz70a-capture-host-ssh.py"], sorted(found)
with open(os.path.join("/root/btc-5m-twap", COPIED), "rb") as fh:
    found[COPIED] = fh.read()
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
| `research/tz70a-capture-host-ssh.py` | 979 | 56,134 | `7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4` |
| `research/tz70-capture-host-ssh.py` | 2,256 | 117,502 | `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` |

**This table is the one place the instrument's lines, bytes and hash are written**; every other section names it (map §7
item 249 (1)). The staged instrument is written **`I0`**: `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz70a-work/stage/research/tz70a-capture-host-ssh.py`, run from `/root/tz70a-work` — every mode but `selftest`
asserts that its current directory is the work tree (`main`). It needs the standard library alone, and TZ-70's file
beside it, which it executes from the bytes whose SHA-256 it asserts (`load_t70`): **a file at any other hash is BLOCKED
before any mode runs.**

**Its self-test runs first, before any other mode** (CANON PART VI, its eighth rule): `I0 selftest` into
`logs/01-selftest.log`, as a background command of the session — TZ-70's own checks on this host first, under TZ-70's
own identity, **`SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`**, then this file's, **`SELFTEST PASS:
80 checks, 80 passed; refused by the hooks: 0`**; anything else is BLOCKED. Each makes its own tree,
`/root/tz70a-work/selftest-tmp`, and removes it.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log`, performs contract §1 steps 3 and 4 by TZ-70's `mode_fingerprint`,
pointed at this TZ's revision and row counts, against `SYSTEM-MAP.md` and the files of its §0 table in the primary
checkout `/root/btc-5m-twap`: revision `2026-12-19-f`; the six anchors, `A2`, `A4`, `A5` and `A6` re-derived as the first
12 hex characters of their files' SHA-256; the table's **99** rows each printed in lines, bytes and SHA-256 — **96**
`frozen` rows asserted equal to the map, **2** `tracked`, **1** `reported`; the map's own lines, bytes and SHA-256; and
**two literals** — `T70_SHA256` against the `frozen` row of `research/tz70-capture-host-ssh.py`, and TZ-70's
`SSHD_SHA256` against the drop-in's own text (`literal_reading`). It prints `FINGERPRINT PASS: revision 2026-12-19-f;
anchors 6 of 6, 4 re-derived; rows 99: frozen 96 of 96 equal, tracked 2, reported 1; literals 2 of 2 equal` or stops at
the first mismatch, which is BLOCKED.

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
TZ=UTC systemctl show btc-recorder.service adv3-bot.service liq-guard.service ssh.service ssh.socket -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp -p Result
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /root/btc-forensics
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
command -v sshd ssh journalctl systemd-run
command -v sudo; sshd -V 2>&1 | head -n 1
test -e /etc/ssh/sshd_config.d/00-btc-5m-twap.conf; echo "drop-in exit=$?"
systemctl is-active tz70a-ssh-revert.timer; echo "guard exit=$?"
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c` prints at least `1`. With H1 this is map §6's
  host identity.
- **H3** — the interpreter prints `3.12.` (map §6, language).
- **H4** — `gh auth status` counts at least `1` login: the pull request's route (map §6, git remote).
- **H5** — the first `command -v` prints four paths, one for each of `sshd`, `ssh`, `journalctl` and `systemd-run`.
- **H6** — `drop-in exit=1` and `guard exit=` other than `0`: no drop-in of ours and no guard of this TZ stands.
- **Memory gate** — `MemAvailable` at least `119,900,000` bytes (§0.4) at the first read above or, where it is below, at
  one of four more reads 60 s apart, the last deciding, run as a background command of the session (map §7 items 137 and
  228) and appended to the same log:

```
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 119900000 ] && break; done >> /root/tz70a-work/logs/03-host-gate.log
```

- **Disk gate** — `avail` at least `4,461,691,000` bytes (§0.4).

Any of these eight failing is BLOCKED. **The rest is printed and carries no threshold:** the five units;
`telemetry-watch`'s state, on which map §6's headroom is conditional; the forensic store; `sudo`'s path and sshd's
version; the worktrees; and the listing of the directory that holds the session's own, whose UUID directories `I scratch`
names live or earlier (§3.6).

### 0.4 Resource floors, in exact bytes

**Memory.** `MemAvailable` at least **`119,900,000`** bytes, TZ-70's floor: twice its `PEAK_BOUND`, `50,000,000`, at the
host's ratio TZ-37 measured, `1.199` — `2 × ⌈50,000,000 × 1.199⌉` (map §6, memory; §7 items 137 and 156). `50,000,000`
bounds every peak of this file's modes in the Architect's runs under Python 3.12.3 on 2026-12-19, `28,028,928` to
`30,363,648` bytes, and TZ-70's own modes on the host, `23,883,776` to `27,680,768` (its report). The host read `218,676`
and `222,884` kB available at TZ-74 (map §6).

**Disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while `reclaim` copies (TZ-70's
`DISK_FLOOR`), and at least **`4,461,691,000`** at §0.3. **The floor:** the host's `2,000,000,000`, kept as the reserve of
the units still running and the host's other tenants, and one day of the fastest drain map §6 records on this host, the
consumer's `2,361,691,000` bytes a day. **The gate:** the floor and this run's bound, `100,000,000` — the stage, under
`200,000` bytes; the worktree's checkout, about `29,000,000`; the logs and the state, under `5,000,000`; §9's forensic
copies of them.

### 0.5 The number and the refs

`I0 number`, into `logs/05-number.log`: **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-70a-capture-host-ssh.md` and no other file whose name begins with `TZ-70a-`, and `CryptoReports/` none (CANON
hard rule 2); `FAIL` is BLOCKED. Then `I0 refs`, into `logs/05-refs.log`: `origin`'s refs by kind, printed, and
**BLOCKED** where `refs/heads/tz-70a-capture-host-ssh` already exists.

---

## 1. Why this TZ exists, and what it decides

Function names here are Appendix A's, or TZ-70's instrument's where written `t70.`.

### 1.1 What TZ-70's run left, and what is not known

**Read by TZ-70 on 2026-12-16** (map §6, the capture host's SSH; §7 item 254): sshd offers root `publickey,password`;
`Include` at `sshd_config`'s line 12 before `PermitRootLogin yes` at its line 132, `50-cloud-init.conf` the one drop-in,
no `Match`; root's one authorized key the Boss's, added at 17:28:49 UTC; root by password `244` times since 2026-10-06,
no other account by password and nobody by key. **His next login, at 17:32:35, was made by password. Whether Termius
offered no key, or a key that is not root's, no log of the host says:** at sshd's log level both leave the connection's
close alone, and only a refusal for a mode or an owner on the key's path leaves a line of its own, which TZ-70 did not
read [measured by the Architect on sshd `9.6p1`, 2026-12-19]. **Termius's documentation** [read by the Architect,
2026-12-19]: a key is used only where the host's entry names it, in the field **`SSH ID, Key, Certificate, FIDO2`** of its
credentials, and no key of its keychain is tried otherwise; which of a key and a saved password goes first it does not
say. TZ-70's text named the field «Key» and told him to leave the password.

### 1.2 Decided — replacing TZ-70's flow (map §7 item 262)

1. **sshd is asked first.** `offer_key`: this host's own `ssh` offers the Boss's public line, taken from
   root's authorized keys, and can sign nothing, his private half being on his phone; sshd answers **`Server accepts
   key`** before any signature, or goes on to the next method. One connection reads the key, its file, every mode and
   owner on its path and the configuration in force at once — but `PermitRootLogin`, which sshd applies after the
   signature and §1.4 reads beside it — and no login is made. So a key sshd would refuse is found before the run asks
   anything of him.
2. **One login of his by that key, at any time since it was added, is the proof that his phone holds it** — read in the
   journal by its fingerprint. He makes it when it suits him, before `EXECUTE`; §3.3 waits for it only where it is not
   there. TZ-70 gave him `900` s for it, and `540` for a second.
3. **The change waits for nobody.** TZ-58's three lines change nothing a login by key passes through — they refuse
   passwords, and `prohibit-password` admits root by key, as on both hosts that carry them (map §6, the live host and the
   Kalshi host) — so what must be true after them is what sshd itself answers: its configuration in force for every login
   account, the methods it offers, and his key still accepted. **B-HARDEN reads those answers at new connections and
   keeps the change only where all hold**; his next login, asked for and recorded (§3.5), judges nothing.
4. **The Executor runs it.** With no line of his to paste, B-HARDEN is the Executor's attempt first and the Boss's paste
   only where the session's classifier refuses it.

### 1.3 `ssh before` — G-PRE and G-KEY

`ssh before`, the Executor's, changes nothing. It is TZ-70's `ssh before` whole — sshd's configuration in force from an
address of TEST-NET-1, the files it comes from, the methods offered, every login account's keys by fingerprint and
password by class, and every login the journal accepted by account and method, never an address — and then the key offered
to sshd, the logins by a password since the key was added, and, judging nothing, **two reads for the verdict:**

- **root's logins by a password, by the address they came from** (`by_address`) — each address a number, its network a
  number too, neither ever named, and where an address made five logins or fewer the instant of each. A password tried
  `755,986` times may have been guessed once: these say whether any of root's logins was not the Boss's;
- **what every login account but root may do as root** (`powers`) — its groups, `sudo -l -U`'s answer, its keys file's
  last change. `ai_developer`, an account outside this project, holds a key this TZ leaves as it is (map §7 item 254
  (4)); where that key is a way to root, the verdict takes it up.

**G-PRE** is TZ-70's (`t70.pre_verdict`): `KEYONLY` — passwords refused already, nothing to change; `OPEN`; or `HOLD`
with every reason — `sshd -t` failing, the configuration unreadable, no `Include` of the drop-ins before every password
keyword, a `Match`, the drop-in or the guard standing, the journal unreadable, an account other than root logging in by a
password, the methods or the drop-ins unreadable.

**G-KEY** (`key_verdict`): **`MISSING`** — the Boss's key, `SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE`, on no
line of root's without options; **`NOT-ACCEPTED`** — sshd does not accept it for root, the modes and owners on its path
printed; **`UNPROVEN`** — accepted, and no login of root by it since it was added; **`PROVEN`** — his login by it seen.

### 1.4 B-HARDEN — root by key alone, under a guard, kept on sshd's answers

`harden`, in this order, every step gated on the one before it:

1. **Its own preconditions** (`refusals`): G-PRE `OPEN` in `ssh before`'s record; `sshd -t`; the drop-in and its temporary
   file absent; the guard inactive; the `Include` first and no `Match`; the Boss's key accepted now; his login by it in
   the journal. Any one failing is **`REFUSED`**, nothing changed.
2. **The drop-in written under its temporary name**, `00-btc-5m-twap.conf.tz70`, `0644`, at TZ-70's `SSHD_SHA256`:
   `PasswordAuthentication no`, `KbdInteractiveAuthentication no`, `PermitRootLogin prohibit-password`, sorted before
   `50-cloud-init.conf` because sshd keeps the first value it reads of a keyword (map §7 item 183).
3. **The guard armed and read active before anything takes effect** — `systemd-run --collect --unit=tz70a-ssh-revert
   --on-active=600`: a timer of systemd's own that `600` s later removes the drop-in and reloads sshd, so that it
   outlives this process and the session.
4. **The drop-in renamed into place, `sshd -t`, `ssh.service` reloaded** — a reload ends no session.
5. **sshd's answers**, each read anew, at most five times a second apart, all of them to hold at one read (`answers`):
   for root from an address outside, `passwordauthentication no`, `kbdinteractiveauthentication no`, `permitrootlogin
   without-password` and `pubkeyauthentication yes`; for every other login account, a password and keyboard-interactive
   refused; `publickey` alone offered; the Boss's key accepted.
6. **All hold: the guard stopped and read inactive, the drop-in read at its SHA-256 — `HARDENED`.** Any other case:
   every change undone at once — the drop-in removed, sshd reloaded, the guard stopped — **`FAILED`**; the same on
   SIGINT, SIGTERM or SIGHUP — **`ABORTED`**.

Its last line is **`B-HARDEN <VERDICT> exit=<n>`**: `HARDENED` `0`, `FAILED` `6`, `ABORTED` `7`, `REFUSED` `8`. **Nothing
but `HARDENED` leaves a change.** No account's SSH files are written in any mode: the hook refuses it (`policy`). **What
stays whatever it reads:** root's password, which Vultr's console takes; every session open; the Executor's own session
and the remote-control `claude` processes, which are no SSH logins; this host's access to the Kalshi host, which is
outgoing; the advisor and the liquidation guard. **The way back**, should it ever be needed, is one line in Vultr's
console: `rm /etc/ssh/sshd_config.d/00-btc-5m-twap.conf && systemctl reload ssh.service`.

### 1.5 G-SSH — after

`ssh after` reads §1.3's facts again but the journal's full read, and judges **G-SSH, 6 of 6** (`ssh_reading`): **K1** the
drop-in at its SHA-256, `0644`, root's; **K2** for root from an address outside, the four values; **K3** every other login
account refused a password and keyboard-interactive; **K4** `publickey` alone offered; **K5** the guard inactive and
`sshd -t` passing; **K6** the Boss's key accepted by sshd for root, and his login by it seen since it was added. Where
G-PRE read `KEYONLY` it judges **G-SSH KEYONLY**: the same refusal, as before this run.

### 1.6 The outcomes, fixed before the run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**: nothing on the host has changed |
| **G-PRE `HOLD`** | nothing changes; the report names every reason; the verdict decides |
| **G-PRE `KEYONLY`** | nothing to change: B-HARDEN is not run; `ssh after` judges G-SSH KEYONLY |
| **G-KEY `MISSING`** or **`NOT-ACCEPTED`** | nothing changes and the run asks nothing of the Boss; the report quotes the key's lines; the verdict decides |
| **G-PRE `OPEN`, G-KEY `PROVEN`** | §3.4 at once |
| **G-PRE `OPEN`, G-KEY `UNPROVEN`** | §3.3, then §3.4 on `KEY`; after the sixth `await` with no login by his key, §3.4's second half alone, and the verdict decides |
| **B-HARDEN `HARDENED`, G-SSH PASS** | **root by key alone, kept** — what this TZ exists to leave |
| B-HARDEN `FAILED` or `ABORTED` | every change undone, sshd as before; the log names the answer that failed; B-HARDEN once more — two runs at most — then the verdict decides |
| B-HARDEN `REFUSED` | its preconditions moved since `ssh before`; nothing changed; the verdict decides |
| B-HARDEN `HARDENED`, G-SSH FAIL | the report names each K that failed; the drop-in stays; the verdict decides |
| his next login not seen in §3.5 | recorded; it changes nothing |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz70a-capture-host-ssh.py` — new, byte for byte Appendix A's, on branch `tz-70a-capture-host-ssh`, then a
   pull request. Not merged by the Executor.
2. `CryptoReports/TZ-70a-capture-host-ssh-report.md` — straight to `main`, in one commit. **The one path pushed to
   `main`, and the exemption to item 7 below.**

**Remote objects it creates:** the branch and its pull request.

**Host paths it may write — the capture host alone:** `/root/tz70a-work/**`; `/root/btc-forensics/`, by exclusive create
only (§9); in the primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its
`CryptoReports/` for the report; **by B-HARDEN alone, `/etc/ssh/sshd_config.d/00-btc-5m-twap.conf`**, written through
`00-btc-5m-twap.conf.tz70` and removed by its undo or its guard, `ssh.service` reloaded, and the transient
`tz70a-ssh-revert.timer` with its service. **Host paths it removes, under §3.6 and §9 alone:** `/root/tz70a-work/` with its
worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written by the instrument** — the stores,
   both archives' state, the advisor's and the liquidation guard's trees and credentials, the recorder's worktree and
   store, **the Kalshi host's access key and its pair**: TZ-70's hook refuses each (`t70.policy`). **Of root's SSH files
   the instrument opens `authorized_keys` and `authorized_keys2` alone, and of another login account's the same two, by
   `ssh` alone — to read**, and lists none; no host's private key is opened; `/etc/shadow` is opened by `ssh` alone and only
   its password field's class printed. **Named exemptions, shell reads alone:** §0.3's `df`, `find` and `grep -c` of the
   recorder's store and its `test -e` of the drop-in.
3. **No unit is signalled, started, stopped, enabled, disabled or changed but these, by B-HARDEN:** `ssh.service`,
   reloaded; the transient `tz70a-ssh-revert.timer` and its service, made and stopped, or run once by themselves. The
   remote-control `claude` processes and their tmux session `crypto-rc` are no TZ's (map §3, the trees on the host).
4. `/etc/ssh/sshd_config` and every drop-in but `00-btc-5m-twap.conf` are not modified; **no account's SSH files are
   written**; no account, group or password is changed. Every tree of map §3 is not modified; `/root/btc-forensics/` only
   by §9's exclusive create.
5. **Requests:** none from the instrument — TZ-70's hook refuses every socket, lookup and connection in every mode; `ssh`
   from this host to its own sshd by the two probes alone; `git` against `origin`, `gh` for the pull request and §0.3's
   `gh auth status`. **No other request** — no venue, no Telegram, no Kalshi — and these bind every request of the session,
   the Executor's own included (map §7 item 77).
6. **No process** but those the instrument's hooks allow its mode (`PROCESSES`): `git` and `stat` in the capture modes;
   `sshd`, `ssh`, `systemctl`, `journalctl`, `ip` and `sudo` in `ssh`; `journalctl` in `await`; `sshd`, `ssh`,
   `systemctl`, `journalctl`, `ip` and `systemd-run` in `harden`; in `selftest` its own stand-ins of them, scripts of its
   temporary tree on `PATH`; and the shell's own commands as §0, §3 and §9 name them.
7. Nothing is pushed to `main` except the report of item 2 above.
8. **No address, password hash, private key, key's text, key comment or token is printed or written outside the work
   tree**: every text of the host's a mode prints passes `t70.mask`; the Boss's public line stands in
   `/root/tz70a-work/probe/` for the length of a probe and is removed by it; G-PRINT reads every log (§3.7). **This binds
   the Executor's own reads** (map §7 item 118): no file of `/etc/ssh`, of `/root/.ssh` or of the journal is printed by any
   command but the instrument's modes.
9. No dataset, archive or binary enters git history; nothing goes to a Release (map §7 item 167).

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz70a-work`; the worktree's `research/` holds TZ-70's file at its
frozen hash, which `I` loads beside itself. Every command's output goes to `logs/`, one file per step, and is quoted in
the report. **On a BLOCK before §3.1**, §9 runs B-RECLAIM-OWN without its `worktree remove`; **on any other row of §1.6**
the run goes on as that row says, then §3.6, §3.7 and §9.

**Where the session's permission classifier refuses a command of a block named B-…**, the Executor prints the block
unchanged with one line in Russian — «Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите
Enter — это несколько секунд.» — the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies
it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and 144).
**No block waits in the session's foreground** (map §7 item 228): a block this section calls a background command is run
as one, with the harness's longest limit, `7,200,000` ms, and its log read until its last line. **Where the session's
container restarts and loses a background command**, the Executor runs the same block again: each appends under a new
`date -u` line.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-70a-capture-host-ssh /root/tz70a-work/wt origin/main
install -m 0644 /root/tz70a-work/stage/research/tz70a-capture-host-ssh.py /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py
sha256sum /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py /root/tz70a-work/wt/research/tz70-capture-host-ssh.py
git -C /root/tz70a-work/wt add research/tz70a-capture-host-ssh.py
git -C /root/tz70a-work/wt commit -m "TZ-70a: the capture host's SSH by key alone - research/tz70a-capture-host-ssh.py"
git -C /root/tz70a-work/wt diff --numstat origin/main HEAD
git -C /root/tz70a-work/wt push -u origin tz-70a-capture-host-ssh; echo "push exit=$?"; date -u
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-70a-capture-host-ssh
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's table's two hashes; `--numstat` prints one line — the table's line
count, `0` and the instrument's path; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is
committed and pushed before any run whose output a Validation row compares (map §7 item 84). Where `git push` fails on
the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git remote). Then open the pull
request with `gh pr create --base main --head tz-70a-capture-host-ssh --fill` into `logs/31-pr.log`.

### 3.2 `ssh before` — G-PRE and G-KEY

A background command — the journal's full read took `159.4` s on 2026-12-16 (TZ-70's report):

```
cd /root/tz70a-work && date -u >> logs/32-ssh-before.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py ssh before >> logs/32-ssh-before.log 2>&1; echo "ssh before exit=$?" >> logs/32-ssh-before.log
```

Its last lines are `G-PRE <verdict>`, `G-KEY <verdict>: …`, `PEAK …` and `ssh before exit=`; the Executor takes §1.6's
row. **On `OPEN` and `PROVEN` it goes to §3.4 at once**, and §3.3 is not run.

### 3.3 The Boss's login by his key — only where G-KEY reads `UNPROVEN`

The Executor sends the Boss this text, in Russian:

> **Вход на сервер в Варшаве по ключу — две минуты в Termius.**
> 1. **Hosts** → долгое нажатие на сервер в Варшаве → **Edit**.
> 2. Рядом с логином и паролем нажмите поле ключа — **SSH ID, Key, Certificate, FIDO2** (может называться просто
>    **Key**) — и выберите ключ ED25519, публичную часть которого вы вставили на этот сервер 16 декабря.
> 3. Если пароль root записан только в Termius, сначала сохраните его отдельно — он нужен для аварийной консоли Vultr.
>    Затем очистите поле **Password** → **Save**. Сам пароль на сервере не меняется.
> 4. Откройте **новое** подключение к серверу. Вошло без вопроса о пароле — готово, дальше всё делаю я. Спрашивает
>    пароль — вернитесь к шагу 2: выбран не тот ключ.

and runs **B-AWAIT**, a background command:

```
cd /root/tz70a-work && date -u >> logs/33-await.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py await before >> logs/33-await.log 2>&1; echo "await exit=$?" >> logs/33-await.log
```

It reads root's logins made since `ssh before` began to read — or after the login its own last run ended on — every `5` s
for at most `6,600` s, inside the harness's limit (map §7 item 254), and ends at the first that answers: **`AWAIT KEY
exit=0`** — §3.4 at once; **`AWAIT PASSWORD exit=3`** — the Executor sends the second text and runs B-AWAIT again;
**`AWAIT NONE exit=4`** — B-AWAIT again, no new text. **Six runs at most**; after the sixth with no `KEY`, §1.6's row.
The second text:

> Вход был по паролю: Termius не взял ключ. Проверьте запись сервера в Варшаве (**Hosts** → долгое нажатие → **Edit**): в
> поле ключа — **SSH ID, Key, Certificate, FIDO2** или **Key** — стоит ваш ключ, поле **Password** пустое, затем **Save**.
> Если логин и пароль туда подставляет **Identity** из Keychain, выберите ключ и уберите пароль в ней. После этого
> откройте новое подключение.

### 3.4 B-HARDEN, and `ssh after` — G-SSH

One line, a background command, the Executor's attempt first and, refused, the Boss's paste — the change, then the gate's
own reads, each into its log:

```
cd /root/tz70a-work && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py) && { date -u; "${I[@]}" harden; echo "harden exit=$?"; } >> logs/34-harden.log 2>&1; { date -u; "${I[@]}" ssh after; echo "ssh after exit=$?"; } >> logs/34-ssh-after.log 2>&1; grep 'B-HARDEN' logs/34-harden.log | tail -n 1; grep 'G-SSH' logs/34-ssh-after.log | tail -n 1
```

Seconds. **`B-HARDEN HARDENED exit=0`** and **`G-SSH PASS: 6 of 6`**, or §1.6's row. Where `logs/34-harden.log` holds no
`B-HARDEN … exit=` line of the run — its process was killed — the guard restores sshd within its `600` s by itself, and
the Executor runs the block again after them. **Where §1.6 does not run B-HARDEN, its second half runs alone:**

```
cd /root/tz70a-work && { date -u; nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py ssh after; echo "ssh after exit=$?"; } >> logs/34-ssh-after.log 2>&1
```

### 3.5 The Boss told, and his next login recorded — where B-HARDEN read `HARDENED`

> **Готово: на сервер в Варшаве теперь входят только по ключу, пароль по SSH не принимается.** Откройте в Termius новое
> подключение — оно должно войти сразу. Если у вас есть другое устройство, с которого вы входили туда по паролю, ему
> тоже понадобится ключ. Консоль Vultr с паролем root работает как прежде.

Then, a background command beside §3.6 and §3.7:

```
cd /root/tz70a-work && date -u >> logs/35-await-after.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py await after >> logs/35-await-after.log 2>&1; echo "await exit=$?" >> logs/35-await-after.log
```

`AWAIT KEY exit=0`, or `AWAIT NONE exit=4` after `900` s: recorded, judging nothing. §9 starts once it has ended.

### 3.6 The directories beside this session

`I scratch "$(dirname "$S")"` into `logs/36-scratch.log` — its argument the session's own directory, one level above
`$S`, whose parent it lists (map §7 item 150) — names each UUID directory beside it live or earlier (map §7 items 91 and
95). **B-RECLAIM-SCRATCH**, for the earlier ones alone, one paste:

```
cd /root/tz70a-work && date -u >> logs/36-reclaim-scratch.log && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/36-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/36-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.7 The closing reads, and G-PRINT

§0.3's commands again into `logs/37-host.log` — `drop-in exit=0` where B-HARDEN read `HARDENED` — and `git -C
/root/btc-5m-twap ls-remote origin` into `logs/37-refs.log`, the branch now among them. Then, into `logs/37-print.log`:

```
cd /root/tz70a-work && grep -H -c -E '([0-9]{1,3}\.){3}[0-9]{1,3}' logs/* state/* | grep -v ':0$'; echo "G-PRINT IPv4 grep exit=$?"; grep -H -c -E '\$(1|2[abxy]|5|6|7|y|gy)\$' logs/* state/* | grep -v ':0$'; echo "G-PRINT hash grep exit=$?"; grep -H -c -E 'PRIVATE KEY|AAAAC3NzaC1|ghp_|github_pat_' logs/* state/* | grep -v ':0$'; echo "G-PRINT key grep exit=$?"
```

**G-PRINT** — no log and no state file holds four dotted groups of digits, a password hash's prefix, a private key's
header, an ED25519 key's text or a GitHub token: all three `grep`s list no file, each `exit=1`. Where it FAILs, the report
names each file and its count and quotes no line of it.

---

## 4. The gates — fixed here, before any of their data exists

| gate | PASS | read from |
|---|---|---|
| §0 | `FINGERPRINT PASS`; H1 to H6, memory and disk; `NUMBER PASS - 2 of 2`; the branch absent; both self-tests | `logs/01-` to `05-` |
| **G-PRE** | `OPEN` or `KEYONLY` (`t70.pre_verdict`) | `logs/32-ssh-before.log` |
| **G-KEY** | `PROVEN`, at `ssh before` or by `AWAIT KEY` (`key_verdict`, `next_login`) | `logs/32-ssh-before.log`, `logs/33-await.log` |
| **B-HARDEN** | `B-HARDEN HARDENED exit=0` | `logs/34-harden.log` |
| **G-SSH** | `6 of 6`, K1 to K6 (`ssh_reading`), or `G-SSH KEYONLY PASS` | `logs/34-ssh-after.log` |
| **G-PRINT** | three `exit=1` | `logs/37-print.log` |

**§0 alone BLOCKs.** A gate after it that does not PASS reads as it reads, and the run goes on as §1.6 says: it is a
measurement of the host and of the Boss's login. The verdict this TZ exists for is **B-HARDEN `HARDENED` and G-SSH
PASS**.

---

## 5. The instrument

`research/tz70a-capture-host-ssh.py` — its lines, bytes and SHA-256 in §0.1's table — standard library alone, over
TZ-70's committed instrument, loaded from beside it by its SHA-256 (`load_t70`) and pointed at this TZ's identity, work
tree and guard (`T70_SET`). **TZ-70's, never written again:** the capture-host modes; every read of sshd, the accounts,
the keys and the journal, `t70.ssh_facts`, `t70.print_facts`, `t70.journal_accepts`, `t70.sshd_effective`,
`t70.probe_methods`; G-PRE; the drop-in's text; `t70.preconditions`, `t70.reload_sshd`, `t70.guard_state`, `t70.undo`.
**Its own:** `offer_key`, sshd asked for the key, and `own_line`, the key's line without options; `key_verdict`, G-KEY;
`logins_by`, `by_password` and `next_login`, the journal's acceptances; `by_address` and `facts`, root's logins by a
password by address, from TZ-70's one read of the journal; `powers`, `groups_of` and `sudo_reading`, what another account
may do as root; `ssh_reading`, G-SSH; `mode_await`; `refusals`, `answers`, `undo` and `mode_harden`, B-HARDEN; `policy`,
beside TZ-70's. **Two audit hooks govern every mode:** TZ-70's, under the mode `T70_MODE` names, and
this file's, which refuses what TZ-70's would still give — a write of any account's SSH files, a process beyond the
mode's own.

**Its self-test runs every mode the host runs under that mode's own policies** (map §7 item 219), on trees of its own,
the host's processes stood in by TZ-70's scripts and this file's: `ssh before` on every verdict of G-KEY, on G-PRE `HOLD`
and `KEYONLY`, with loopback closed; `await` ended by a password, by the key with a password beside it, by nothing in its
bound, and after the change; **B-HARDEN `HARDENED`** — also where sshd's first answers after the reload are the old ones
and where the guard reads active for a moment after its stop — **`FAILED` and undone** on `sshd -t`, on the reload, on the
guard not armed or not stopped, on a password still offered, on his key no longer accepted, on another account still
taking a password; **`ABORTED` and undone** by a real SIGTERM and a real SIGHUP; **`REFUSED`** before his login, once the
drop-in stands and on every gate that holds; `ssh after` on each.

**Measured by the Architect, 2026-12-19:** the self-test in `50` s under Python 3.12.3 and `51` under 3.13.18; **`51` defects put back
one at a time** — in the readings, this file's hook, the probe, the waits and every step of B-HARDEN — **each failing it**.
**And every block of §0 to §9, verbatim from this file, on a double of this host, `88` of `88` checks:** a real Ubuntu
24.04 booted under its own systemd — sshd at the host's version, `9.6p1 Ubuntu-3ubuntu13.20`, configured as TZ-70 read it,
PAM, `sudo`, the journal and the timers its own; the Boss's phone an `ssh` client outside it; `df`, `gh`, the other units
and the `claude` process stood in:

1. **the file as sent**, root's keys holding another key than the Boss's: G-KEY `MISSING`, B-HARDEN `REFUSED`, nothing
   changed, the run to its end;
2. **a copy whose one change is the key's fingerprint**, a test key's, as in every case below: his login by it before
   `EXECUTE` — `PROVEN`, then `HARDENED` in under a second; a session he held open by the password still standing; a
   password refused and his key taken after it, and again after a reboot; §1.4's way back;
3. root's `.ssh` at `0777` — `NOT-ACCEPTED`; a `Match` in a drop-in — `HOLD`; then `UNPROVEN`, B-AWAIT `PASSWORD`, then
   `KEY`; a reload that reached no sshd — `FAILED` on the running sshd's own answer, undone; then `HARDENED`;
4. **§3.4's block pasted into his own session by the key**: the connection lost inside the reload — `ABORTED`, undone;
   then whole — `HARDENED`, that session standing;
5. **the process killed inside the reload**: the change in force at `595` s and undone by the guard alone at `600`; the
   block again — `HARDENED`.

---

## 6. Cost

`selftest`: `50` s in the Architect's runs, two or three times that on the host's one processor. `fingerprint`:
the `98` files of its rows and the map, under 2 s. `number`, `refs`, `scratch`: one `git` or `stat` call each, seconds.
**`ssh before`: the journal's full read**, `159.4` s at TZ-70 for `71` days and a little more with every day since, bounded
at `1,800` s (`t70.journal_accepts`), once for every use of it (`facts`); `sshd -T` once an account, two probes, `sudo`
once an account, under 60 s. **B-AWAIT: idle**, one `journalctl` read every `5` s of the entries since the instant it
starts from, at most `6,600` s a run, six runs. **B-HARDEN: seconds** — `0.6` s on the Architect's double — its read of the
journal since 2026-12-16 bounded at `600` s, each probe at `40`, five reads of sshd's answers at most. `ssh after`: the same
read of the journal, and under 60 s. `await after`: idle, `900` s. `reclaim`: the stage, the logs and the state, seconds.
**No check reaches `3,600` s of compute.**

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.1's script | two lines, each its path, lines, bytes and SHA-256 as §0.1's table | the script's asserts |
| V2 | `I0 selftest` | `SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`, then `SELFTEST PASS: 80 checks, 80 passed; refused by the hooks: 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-19-f; anchors 6 of 6, 4 re-derived; rows 99: frozen 96 of 96 equal, tracked 2, reported 1; literals 2 of 2 equal` | yes |
| V4 | §0.3 | H1 to H6, the memory and the disk gates | yes |
| V5 | `I0 number`, `I0 refs` | `NUMBER PASS - 2 of 2`; the branch absent | yes |
| V6 | §3.1 | §0.1's two hashes; one file on the branch, `--numstat` §0.1's table's line count and `0`; the pull request opened | yes |
| V7 | `ssh before` | its facts; `G-PRE`, `G-KEY`; `ssh before exit=` | read |
| V8 | B-AWAIT | `AWAIT <KEY, PASSWORD or NONE> exit=<n>` a run | read, where run |
| V9 | B-HARDEN, `ssh after` | `B-HARDEN <VERDICT> exit=<n>`; `G-SSH PASS: 6 of 6`, `G-SSH KEYONLY PASS` or the FAIL it reads | read |
| V10 | `await after` | `AWAIT KEY exit=0` or `AWAIT NONE exit=4` | recorded, where run |
| V11 | `I scratch`, B-RECLAIM-SCRATCH | each directory named; each removed `exit=1` | yes, where run |
| V12 | §3.7 | §0.3's reads again; `G-PRINT IPv4 grep exit=1`, `G-PRINT hash grep exit=1`, `G-PRINT key grep exit=1` | G-PRINT, yes |
| V13 | every mode | `refused by the hooks 0`; `PEAK` under `50,000,000` | recorded |
| V14 | §9 | `RECLAIM PASS`; `tz70a-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`, each log whole: `ssh before`'s every line; B-AWAIT's runs; B-HARDEN's;
`ssh after`'s; `await after`'s; §0.3's and §3.7's reads; §9's `<S>/reclaim.log`. In `## 4. Gate`: §4's table filled from
the logs, and **§1.6's row the run took**. **A plain line for the Boss:** root by key alone or not, and his next action.
Every figure is quoted from a line the instrument or a block printed (map §7 item 82). The report names by SHA-256 every
log it quotes.

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.5 and §3.7 have ended:

1. **The report's draft**, `CryptoReports/TZ-70a-capture-host-ssh-report.md` in the primary checkout, uncommitted, naming
   by SHA-256 every file it cites.
2. **B-RECLAIM-OWN**, one paste, its output into `<S>/reclaim.log` — the one exception of §0.0, outside the tree it
   reclaims; the Executor fills `<S>` with §0.3's `S` before it tries the block, and hands over the filled block
   unchanged. `reclaim /root/tz70a-work` copies every file of the work tree but the worktree's and the self-test's into
   `/root/btc-forensics/` as `tz70a-work--<path with / as -->` by exclusive create, each checked by its SHA-256, and
   asserts that the worktree holds no file but its `HEAD`'s, at its upstream's; then the worktree is removed, the work
   tree removed and read absent, and the worktrees listed:

```
cd /root/tz70a-work && date -u >> <S>/reclaim.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz70a-work/stage/research/tz70a-capture-host-ssh.py reclaim /root/tz70a-work >> <S>/reclaim.log 2>&1 && git -C /root/btc-5m-twap worktree remove /root/tz70a-work/wt >> <S>/reclaim.log 2>&1 && cd / && rm -rf /root/tz70a-work && test -e /root/tz70a-work; echo "tz70a-work exit=$?" >> <S>/reclaim.log; git -C /root/btc-5m-twap worktree list >> <S>/reclaim.log; cat <S>/reclaim.log
```

   `RECLAIM PASS`; `tz70a-work exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone,
   map §3's two (map §7 item 221). **No `reclaim`'s output is filtered** (map §7 item 119). **On a BLOCK before §3.1** the
   block runs without its `git -C /root/btc-5m-twap worktree remove /root/tz70a-work/wt >> <S>/reclaim.log 2>&1 &&`.
3. **The report**, finished from the logs' forensic copies and `<S>/reclaim.log`, committed and pushed to `main`.

**Kept on the host, and why:** where B-HARDEN read `HARDENED`, the drop-in — the state this TZ exists to leave.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-19 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-13-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-70a-capture-host-ssh.md` and `SYSTEM-MAP.md`, read by §0.1's script, `number` and `fingerprint`; the `98` files of map §0's rows but the `reported` one, read by `fingerprint`; `research/tz70-capture-host-ssh.py`, copied to the stage by §0.1's script and loaded by every mode; `research/tz70a-capture-host-ssh.py`, new on the branch; `CryptoReports/TZ-70a-capture-host-ssh-report.md`, new on `main`. **Entry points:** §0.1's script; the instrument's nine modes, `ssh` and `await` each with `before` and `after`; the shell blocks of §0.0, §0.3, §3.1 to §3.7 and §9. **Outputs:** the eighteen logs; the five state files, `ssh-before.json`, `ssh-after.json`, `await-before.json`, `await-after.json` and `harden.json`; the stage; the worktree; `probe/boss-key.pub` for the length of a probe; the forensic copies; `<S>/reclaim.log`; the branch, its pull request and the report; on the host the drop-in, `ssh.service` reloaded, the guard's timer and its service. **Intersections by path:** §2 item 2 — the two keys files of root and of every other login account, `/etc/shadow`, §0.3's `df`, `find`, `grep -c` and `test -e`: each named in it, **the other accounts' keys files added in this reading**; item 3 — the reload and the guard: named; item 4 — the drop-in by B-HARDEN, the forensic store by §9: named; items 5 and 6 — the probes' `ssh`, `sudo -l -U`, `systemd-run`, `git`, `gh`: named; item 7 — the report alone on `main`. **By content class:** the journal's acceptances carry the addresses logins came from — counted, or numbered by `by_address`, never printed or written; `/etc/shadow` carries password hashes — its field's class alone; the keys files carry comments — never printed; the Boss's public line — the probe's file alone, removed with it; `sudo`'s answer — how many rules and whether one needs no password, never a rule; a host's text a mode prints passes `t70.mask`: item 8, which G-PRINT reads over `logs/` and `state/` |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over Appendix A as §0.1's own script extracts it, run by the Architect on the assembled file; V6's line count — the same table; §0.4's floors, TZ-70's — `2 × ⌈50,000,000 × 1.199⌉ = 119,900,000`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000`, `+ 100,000,000 = 4,461,691,000`; `KEY_ADDED` `1797442129` — `calendar.timegm` of 2026-12-16 17:28:49 UTC. **Quoted from committed artifacts:** the revision, `99`, `96`, `2`, `1` and the six anchors — map §0; `31612203008`, `e3975b5d…`, `218,676` and `222,884` kB — map §6; the Boss's fingerprint, 17:28:49 and 17:32:35 UTC, `244`, `755,986` and `159.4` s, TZ-70's own peaks and its modes' — TZ-70's report; `600`, `900` and `540` s, the drop-in's text and `SSHD_SHA256` — TZ-70's instrument; `144` — its self-test's count, in its report; `7,200,000` ms — map §7 item 254 (3). **Appendix A's own:** `80`, `6 of 6`, the verdicts and their exits — its counts and format strings, read off its runs on its final bytes; `exit=` lines — the blocks' own text. **No expectation depends on a quantity this TZ measures:** G-PRE, G-KEY, B-HARDEN and G-SSH are verdicts over the run's own reads, and G-PRINT three `grep`s |
| **C3** | shape of every diff | `research/tz70a-capture-host-ssh.py` and `CryptoReports/TZ-70a-capture-host-ssh-report.md` — new, each absent at `b98f53c` (`git cat-file -e`, exit `128`): replaced lines none. No committed file is modified, and the phrase C3 bars stands nowhere in this file |
| **C4** | cost of every check | Each at its population's upper bound (§6): `selftest` its own fixed population; `fingerprint` the `98` files of its rows, `6,831,157` bytes, and the map; `number`, `refs` and `scratch` one `git` or `stat` call each; `ssh before` the journal whole, once, bounded at `1,800` s, `sshd -T` and `sudo` once an account at `20` s each, two probes of at most five tries at `40` s a connection; `ssh after` and `harden` the journal since 2026-12-16 at `600` s, `harden` at most five reads of sshd's answers; `reclaim` the stage, the logs and the state. **Fail-fast bounds, idle:** §0.3's memory reads, four at `60` s apart, `240` s; B-AWAIT `6,600` s a run, `1,320` reads, six runs at most; `await after` `900` s, `180` reads; the guard `600` s. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines, by a script over the assembled file where it names them: `99` rows, `98` files; two literals; thirteen blocks in §0 to §9; §0.3's eight conditions — H1 to H6, memory and disk; G-PRE's three verdicts and ten reasons (`t70.pre_verdict`); G-KEY's four verdicts; B-HARDEN's four and their exits `0`, `6`, `7` and `8`; `await`'s three exits; G-SSH's six; §1.6's eleven rows, §4's six, §7's fourteen; the self-test's `80` checks after TZ-70's `144`; `51` defects; the double's `88` checks — `20`, `27`, `17`, `11` and `13`; eighteen logs and five state files. **The instrument's lines, bytes and hash** stand in §0.1's table and its script's `WANT` alone: this file was searched for them (map §7 item 249 (1)) |
| **C6** | every population | `PEAK` — each mode's own process; `MemAvailable` and free space — the host at §0.3 and §3.7; the forensic store's count — `find /root/btc-forensics -type f`, before and after; refs by kind — `origin`'s at §0.5; the acceptances — every entry of `sshd` the journal holds from its first; `by_address` — root's by a password among them; the logins by a password since the key was added — any account's; the logins by his key, in G-KEY, `refusals` and K6 — root's by that one fingerprint since it was added; the accounts — `/etc/passwd`'s with a login shell, root apart in `powers`; the keys — their two keys files; the methods — the probe's connections; G-PRINT — every file of `logs/` and `state/`; the self-test's figures — its own trees; the double's — its own host |
| **C7** | every signature and every behaviour | **`research/tz70-capture-host-ssh.py` at `b98f53c`, by line:** `def preconditions()` (1365) — `if verdict != "OPEN":` over `state/ssh-before.json` (1376), `sshd_t()` (1378), `if file_state(root + DROPIN) != "absent" or os.path.lexists(root + DROPIN + TMP_SUFFIX):` (1381), `if guard_state() != "inactive":` (1383), `if not include_first(includes, setters) or matches:` (1389); `def undo(why)` (1352) — both files removed (1356 to 1358), `rel = reload_sshd()` (1359), `systemctl stop` of `GUARD + ".timer"` (1360), in that order; `def reload_sshd()` (1340) — `["systemctl", "reload", "ssh.service"]` where `is-active` answers `active`, else `0` (1343 to 1349); `def guard_state()` (1052) — `return "active" if rc == 0 and so.strip() == "active" else "inactive"` (1056); `def sshd_effective(user)` (1047) — `sshd -T -C` at `PROBE_ADDR`, `192.0.2.70`; `def probe_methods(port, tries=5, sleep=None)` (1064) — `PubkeyAuthentication=no`, `NumberOfPasswordPrompts=0`, loopback first; `def journal_accepts(since=None, timeout=1800)` (1086) — `-g "^Accepted "`, `--since` one second before `since`, `return None, mask(se)` where unreadable; `def ssh_facts(with_journal=True)` (1117) — `rows, err = journal_accepts()` (1157), the module's global, which `facts` wraps for that one call and gives back; `def print_facts(label, f)` (1171); `def pre_verdict(f)` (711) — ten `why.append`; `def ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, boss_fp, root_fps, boss_seen)` (740) — K1 to K5 taken, its K6 dropped by its name; `def mode_fingerprint()` (781) — `MAP_REVISION`, `MAP_ROWS` and `literal_reading` read as globals, which `point(T70_SET)` sets; `def mode_reclaim(trees)` (932) — `(wt, tmp)` skipped, `pristine(wt)`, exclusive create; `def policy(mode, event, args, root="")` (226) — in mode `boss` it lets root's `authorized_keys` be replaced by `add_key`'s rename (213) and `/root/.ssh` be made (219): **this file's own `policy` refuses both**. **`sshd` `9.6p1` itself, on the double:** `Server accepts key` is answered to the public line alone, and is answered still under `PermitRootLogin no`, where the login itself is refused — so K2 and `answers` read that keyword beside the probe. **Appendix A:** `main` asserts `os.getcwd() == WORK` in every mode but `selftest`, and passes `mode_await` and `mode_harden` no clock of its own |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-19-e` and as this TZ's revision carries it: 77, 82, 84, 91, 95, 118, 119, 124, 137, 138, 144, 150, 156, 167, 174, 183, 219, 221, 228, 235, 237, 240, 249, 253, 254, 257 and 262; every §6 row by its name; §0, §3's code table row and trees, §9's O7 and O15; contract §1 steps 1 to 4, §8 and §10; CANON hard rules 2, 13, 14, 15 and 17 and PART VI; TZ-70 §0.4, §1.3 to §1.6, §3.5 to §3.8 and its report. **Duties discharged before this TZ (CANON PART VI's fifth rule):** item 235 — the Boss's key proved by his login, then key-only by a drop-in sorted first, armed against itself, Vultr's console his way in: §1.2 and §1.4; item 253 (3) and its rule, replaced: §1.2, item 262; item 254 (1) to (3) — the key named in his entry and no password saved there, no paste asked, the wait inside the harness's limit: §3.3; item 237 (3) — the root password given to no one: kept. The Boss's own words are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A and over §0.1's script — no finding; `bash -n` over all thirteen blocks. **Every mode run** — the self-test under Python 3.12.3 and 3.13.18, and each mode on the double — and **every block of §0 to §9 verbatim from this file, `88 of 88`** (§5; map §7 item 257 (e)). **Found and repaired in writing it:** a probe's file left by a killed process ended the next probe; three defects the self-test let through — a password still offered, the signals' handlers kept, TZ-70's file at another hash — each now caught; a signal after the change was kept, now ignored. **In this reading:** a key refused for a mode on its path does leave a line in the journal (§1.1); the key probe does not read `PermitRootLogin` (§1.2); the caution about root's password stood after the step that clears it (§3.3); the other accounts' keys files stood unnamed (§2); and no read of this host said whether every login of root's by a password was the Boss's — `by_address` added (§1.3) |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that the host stands as TZ-70 left it — H6, G-PRE and `harden`'s own preconditions; **(2)** that sshd there
accepts the Boss's key and that he has logged in by it — G-KEY, at `ssh before` and again in `harden`; **(3)** what his
phone's version of Termius calls the key's field — §3.3 names both its names, and B-AWAIT tells his login by the password
from his login by the key; **(4)** whether the session's classifier lets the Executor run B-HARDEN — §3's paste.

---

## Appendix A — `research/tz70a-capture-host-ssh.py`, byte for byte

```python file=research/tz70a-capture-host-ssh.py
#!/usr/bin/env python3
"""TZ-70a - the capture host's SSH by key alone. TZ-70 added the Boss's key to root's and changed nothing else: his next
login was made by password. This file reads whether sshd accepts that key for root - by a connection that offers its
public line alone and is told so before any signature - and whether he has logged in by it; waits for that login where
he has not; and then installs TZ-58's drop-in, in TZ-70's text, under a guard, and keeps it only where sshd itself
answers that a password is refused and his key accepted: else every change is undone at once. It asks nothing at a
terminal and waits for no login of his once sshd is changed. The reads, the judgements and the changes it shares with
TZ-70 are TZ-70's committed instrument, research/tz70-capture-host-ssh.py, loaded by its SHA-256 from this file's
directory.

On the capture host, from /root/tz70a-work, under /root/tz04a-env:
    fingerprint     map section 0 against the primary checkout (TZ-70's code)
    number          CANON hard rule 2, of the number TZ-70a (TZ-70's code)
    refs            origin's refs by kind; no branch of this TZ yet (TZ-70's code)
    scratch OWN     the UUID directories beside this session's own, each named live or earlier (TZ-70's code)
    reclaim TREE... the work tree's files into the forensic store (TZ-70's code)
    ssh before      TZ-70's facts of sshd and G-PRE; root's logins by a password by the address they came from, each
                    address a number; what every login account but root may do as root; G-KEY
    ssh after       the facts again and G-SSH
    await before    the Boss's next login as root: by his key, KEY; by a password, PASSWORD; none in its bound, NONE
    await after     his next login by his key once sshd is changed; recorded, judging nothing
    harden          B-HARDEN: root by key alone under a guard, kept where sshd's own answers hold, else undone
    selftest        TZ-70's 144 checks under TZ-70's own identity, then this file's own: each mode on a tree of its own
                    under that mode's own audit policy, the host's processes stood in by scripts on PATH

No mode prints an address, a password hash, a key's text, a key's comment or a token. Two audit hooks, TZ-70's and this
file's, each refuse what TZ-70a section 2 does not give the running mode; no mode opens a socket.

Written for CryptoTZ/TZ-70a-capture-host-ssh.md. The TZ is the specification.
"""

import calendar
import hashlib
import json
import os
import re
import signal
import sys
import time
import types

if not __debug__:
    sys.stderr.write("tz70a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz70a-capture-host-ssh.py"

# ---- TZ-70's instrument, by its SHA-256 (map section 0: a frozen row) ----------------------------------------------

T70_REL = "research/tz70-capture-host-ssh.py"
T70_SHA256 = "e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07"


def load_t70(path):
    """TZ-70's instrument, executed from the very bytes whose SHA-256 is asserted; its audit hook is installed then and
    governs this process beside this file's."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T70_SHA256, "BLOCKED: %s sha256 %s, required %s" % (path, got, T70_SHA256)
    mod = types.ModuleType("tz70")
    mod.__file__ = path
    sys.modules["tz70"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t70 = load_t70(os.path.join(HERE, os.path.basename(T70_REL)))
out, utc = t70.out, t70.utc
W, ROOT = t70.W, t70.ROOT                 # the work tree and the root every host path is read under: one list, shared

# ---- this TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-19-f"
MAP_ROWS = {"frozen": 96, "tracked": 2, "reported": 1}
NUMBER = "TZ-70a-"
OWN_TZ = "CryptoTZ/TZ-70a-capture-host-ssh.md"
BRANCH = "tz-70a-capture-host-ssh"
WORK = "/root/tz70a-work"
GUARD = "tz70a-ssh-revert"                # the guard's transient timer: t70.GUARD_S, 600 s
BOSS_FP = ["SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE"]     # his key, as TZ-70 added it (its report, 2.6)
KEY_ADDED = 1797442129                    # 2026-12-16 17:28:49 UTC, the instant TZ-70 added it
POLL_S = 5
AWAIT_S = {"before": 6600, "after": 900}  # inside Claude Code's 7,200 s for a background command (map section 7, 254)
AWAIT_EXIT = {"KEY": 0, "PASSWORD": 3, "NONE": 4}
IN_FORCE_TRIES = 5                        # reads of sshd's answers after the reload, a second apart: all hold at one
SHOWN_LOGINS = 5                          # an address with no more logins than these has each instant printed
HARDEN_EXIT = {"HARDENED": 0, "FAILED": 6, "ABORTED": 7, "REFUSED": 8}
SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
POWER_GROUPS = ("root", "sudo", "admin", "wheel", "docker", "lxd", "disk", "shadow")      # a way to root each
ACCEPTS_RE = re.compile(r"^debug1: Server accepts key: .* (SHA256:[A-Za-z0-9+/]{43})(?: |$)", re.M)

# ---- this file's audit hook: TZ-70a section 2, beside TZ-70's own policy -------------------------------------------

MODE = [None]
REFUSED = []
T70_MODE = {"fingerprint": "fingerprint", "number": "number", "refs": "refs", "scratch": "scratch",
            "reclaim": "reclaim", "ssh": "ssh", "await": "ssh", "harden": "boss", "selftest": "selftest"}
PROCESSES = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"),
             "ssh": ("sshd", "ssh", "systemctl", "journalctl", "ip", "sudo"), "await": ("journalctl",),
             "harden": ("sshd", "ssh", "systemctl", "journalctl", "ip", "systemd-run")}


class GuardError(RuntimeError):
    pass


def ssh_directory(p):
    """Whether `p` is an account's .ssh directory or anything in it. Pure."""
    return "/.ssh/" in p + "/"


def policy(mode, event, args):
    """None where TZ-70a section 2 allows the event in this mode; otherwise the reason it is refused. It refuses what
    TZ-70's policy would give the modes this file runs under its names - any change to an account's SSH files, a
    process beyond the mode's own - and leaves every other rule to TZ-70's, which governs the same process. Pure."""
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in PROCESSES.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in t70.CHANGE_EVENTS:
        for a in args[:2]:
            if isinstance(a, (str, bytes)) and ssh_directory(os.path.normpath(os.fsdecode(a))):
                return "%s of %s: no account's SSH files are changed" % (event, os.fsdecode(a))
    if event == "open":
        p = t70._path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p and ssh_directory(p) and t70._writing(args[1] if len(args) > 1 else None,
                                                   args[2] if len(args) > 2 else None):
            return "a write to %s: no account's SSH files are changed" % p
    return None


def _audit(event, args):
    if MODE[0] in (None, "selftest") or (event not in ("open", "subprocess.Popen") and event not in t70.CHANGE_EVENTS):
        return
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- TZ-70's code pointed at this TZ: its identity, its work tree, its guard, its log ------------------------------


def literal_reading(sha_by):
    """This file's literals of committed artifacts against map section 0's frozen rows they quote. Pure."""
    return {"T70_SHA256 " + T70_REL: sha_by.get(T70_REL) == T70_SHA256,
            "SSHD_SHA256 t70.SSHD_TEXT": t70.sha256_bytes(t70.SSHD_TEXT.encode("utf-8")) == t70.SSHD_SHA256}


T70_IDENTITY = {k: getattr(t70, k) for k in ("NUMBER", "OWN_TZ", "BRANCH", "GUARD", "EXECS", "literal_reading",
                                             "blog", "MAP_REVISION", "MAP_ROWS")}      # TZ-70's own, its self-test's
T70_SET = {"NUMBER": NUMBER, "OWN_TZ": OWN_TZ, "BRANCH": BRANCH, "GUARD": GUARD, "literal_reading": literal_reading,
           "EXECS": dict(t70.EXECS, ssh=t70.EXECS["ssh"] + ("sudo",)), "blog": out, "MAP_REVISION": MAP_REVISION,
           "MAP_ROWS": MAP_ROWS}


def point(table):
    for k, v in table.items():
        setattr(t70, k, v)


t70.WORK, W[0] = WORK, WORK
point(T70_SET)

# ---- the readings: pure --------------------------------------------------------------------------------------------


def own_line(text, fp):
    """The type and base64 of the key `fp` in an authorized_keys text, on a line that carries no options; else None.
    Pure."""
    for ln in (text or "").split("\n"):
        f = ln.split()
        if len(f) >= 2 and f[0] in t70.KEY_TYPES:
            try:
                if t70.key_of(f[0], f[1])[2] == fp:
                    return f[0], f[1]
            except ValueError:
                continue
    return None


def key_verdict(line, accepted, logins):
    """G-KEY: MISSING - the Boss's key on no line of root's without options; NOT-ACCEPTED - sshd does not take it for
    root; UNPROVEN - accepted, and no login of root by it since it was added; PROVEN - his login by it seen. Pure."""
    if line is None:
        return "MISSING"
    if not accepted:
        return "NOT-ACCEPTED"
    return "PROVEN" if logins > 0 else "UNPROVEN"


def logins_by(rows, fp, floor_us=0):
    """Of the journal's acceptances, root's by the key `fp` after `floor_us`: their realtimes in microseconds. Pure."""
    return sorted(t for t, method, user, _addr, kfp in rows
                  if t > floor_us and user == "root" and method == "publickey" and kfp == fp)


def by_password(rows, floor_us=0, user=None):
    """Of the journal's acceptances, those by a password or keyboard-interactive after `floor_us`, of `user` or of any
    account: their realtimes in microseconds. Pure."""
    return sorted(t for t, method, u, _addr, _kfp in rows if t > floor_us and user in (None, u)
                  and (method == "password" or method.startswith("keyboard-interactive")))


def by_address(rows):
    """Root's logins by a password or keyboard-interactive, by the address they came from: each address a number in the
    order of its first login, its network - an IPv4 address's first two octets, an IPv6 address's first three groups -
    a number too, and its logins' realtimes. No address is returned. Pure."""
    nets, found = {}, {}
    for t, method, user, addr, _kfp in sorted(rows, key=lambda r: r[0]):
        if user == "root" and (method == "password" or method.startswith("keyboard-interactive")):
            net = ".".join(addr.split(".")[:2]) if "." in addr else ":".join(addr.split(":")[:3])
            found.setdefault(addr, (nets.setdefault(net, len(nets) + 1), []))[1].append(t)
    return [{"address": i, "network": net, "at_us": ts} for i, (net, ts) in enumerate(found.values(), 1)]


def next_login(rows, floor_us, fp, label):
    """The Boss's next login as root after `floor_us`: ("KEY", t) by his key; before the change, and only where none
    is by his key, ("PASSWORD", t); else (None, None). Pure."""
    own = logins_by(rows, fp, floor_us)
    if own:
        return "KEY", own[0]
    pw = by_password(rows, floor_us, "root") if label == "before" else []
    return ("PASSWORD", pw[-1]) if pw else (None, None)


def sudo_reading(rc, text):
    """`sudo -l -U <account>`'s answer: (may it, its rules, any without a password) - None where unreadable. Pure."""
    if rc is None:
        return None, 0, False
    m = re.search(r"may run the following commands on [^\n]*:\n((?:[ \t]+[^\n]+\n?)+)", text)
    if m:
        rules = [ln.strip() for ln in m.group(1).split("\n") if ln.strip()]
        return True, len(rules), any("NOPASSWD" in r for r in rules)
    return (False, 0, False) if "is not allowed to run sudo" in text else (None, 0, False)


def groups_of(name, passwd_text, group_text):
    """Every group of an account, its primary one among them. Pure."""
    gid = next((f[3] for f in (ln.split(":") for ln in (passwd_text or "").split("\n")) if len(f) > 3 and
                f[0] == name), None)
    rows = [ln.split(":") for ln in (group_text or "").split("\n") if ln.count(":") == 3]
    return sorted(f[0] for f in rows if f[2] == gid or name in f[3].split(","))


def ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, accepted, logins):
    """G-SSH's six checks: K1 to K5 TZ-70's, and K6 this TZ's own - his key accepted by sshd now and his login by it
    seen. Pure."""
    _good, checks = t70.ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, None, [], [])
    checks = {k: v for k, v in checks.items() if not k.startswith("K6 ")}
    checks["K6 the Boss's key accepted by sshd for root, and his login by it seen since it was added"] = \
        bool(accepted) and logins > 0
    return all(checks.values()), checks

# ---- the reads of the host -----------------------------------------------------------------------------------------


def offer_key(port, tries=5, sleep=None):
    """Whether this host's sshd accepts the Boss's key for root, and who answered. A connection of this host's own ssh
    offers his public line - root's authorized keys hold it; its private half is on his phone - and sshd answers
    `Server accepts key` before any signature, so no login is made: the one answer that reads the key, its file, every
    mode and owner on its path and the configuration in force at once - but PermitRootLogin, which sshd applies after
    the signature and `sshd -T` answers. The line stands in a file of the work tree for the connection and is removed
    with its directory."""
    sleep = sleep or t70.SLEEP[0]
    line = own_line(t70.read_text(ROOT[0] + t70.AUTH_KEYS), BOSS_FP[0])
    if line is None:
        return False, "no line of root's"
    d = W[0] + "/probe"
    pub = d + "/boss-key.pub"
    if os.path.lexists(pub):              # a probe cut short by a killed process left it
        os.remove(pub)
    if not os.path.isdir(d):
        os.mkdir(d, 0o700)
    try:
        with open(pub, "x", encoding="ascii") as fh:
            fh.write("%s %s\n" % line)
        os.chmod(pub, 0o600)
        targets = [("loopback", "127.0.0.1")] + [("a global address of the host, #%d" % (i + 1), a)
                                                  for i, a in enumerate(t70.global_ipv4())]
        for k in range(tries):
            for name, addr in targets:
                _rc, so, se = t70.run_read(
                    ["ssh", "-F", "/dev/null", "-T", "-v", "-p", str(port), "-o", "BatchMode=yes", "-o",
                     "ConnectTimeout=10", "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none", "-o",
                     "IdentityFile=" + pub, "-o", "PreferredAuthentications=publickey", "-o",
                     "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null", "-o",
                     "GlobalKnownHostsFile=/dev/null", "root@" + addr, "true"], timeout=40)
                if BOSS_FP[0] in ACCEPTS_RE.findall(se):
                    return True, name
                if t70.methods_of(so + "\n" + se):
                    return False, name
            if k + 1 < tries:
                sleep(1)
        return False, "none answered"
    finally:
        if os.path.lexists(pub):
            os.remove(pub)
        os.rmdir(d)


def modes_on_path():
    """The modes and owners sshd's StrictModes reads on the way to root's authorized keys."""
    return ["%s %s" % (p, t70.file_state(ROOT[0] + p)) for p in ("/root", t70.SSH_DIR, t70.AUTH_KEYS)]


def powers(accounts):
    """What every login account but root may do as root: its groups, sudo's own answer, its keys file's last change."""
    rows = []
    passwd, group = t70.read_text(ROOT[0] + "/etc/passwd", ""), t70.read_text(ROOT[0] + "/etc/group", "")
    for a in accounts:
        if a["name"] == "root":
            continue
        rc, so, se = t70.run_read(["sudo", "-n", "-l", "-U", a["name"]])
        may, n, nopw = sudo_reading(rc, so + "\n" + se)
        try:
            changed = os.stat(ROOT[0] + a["home"] + "/.ssh/authorized_keys").st_mtime
        except OSError:
            changed = None
        groups = groups_of(a["name"], passwd, group)
        rows.append({"name": a["name"], "groups": groups, "power_groups": [g for g in groups if g in POWER_GROUPS],
                     "sudo": may, "rules": n, "nopasswd": nopw, "keys_changed": changed})
    return rows


def state_json(name):
    text = t70.read_text(os.path.join(W[0], "state", name))
    return json.loads(text) if text else None


def port_of(eff):
    return (eff.get("port") or "22").split()[0]


def facts(label):
    """TZ-70's facts and, at `before`, every acceptance its full read of the journal returned - one read for both;
    None where the journal was unreadable, and at `after`."""
    real, kept = t70.journal_accepts, []

    def keep(*a, **kw):
        kept.append(real(*a, **kw))
        return kept[-1]

    t70.journal_accepts = keep
    try:
        f = t70.ssh_facts(with_journal=label == "before")
    finally:
        t70.journal_accepts = real
    return f, kept[0][0] if kept else None


def mode_ssh(label):
    assert label in ("before", "after"), "ssh takes before or after"
    read_at = time.time()
    f, rows = facts(label)
    t70.print_facts(label, f)
    f["read_at"] = read_at
    line = own_line(t70.read_text(ROOT[0] + t70.AUTH_KEYS), BOSS_FP[0])
    accepted, who = offer_key(port_of(f["eff_root"]))
    out("SSH %s sshd accepts the Boss's key %s for root: %s (asked of %s)" % (label, BOSS_FP[0],
                                                                            "yes" if accepted else "NO", who))
    if not accepted:
        out("SSH %s on the way to his key: %s" % (label, "; ".join(modes_on_path())))
    if label == "before":
        own = [k for k in f["accepts_by_key"] if k["user"] == "root" and k["fp"] == BOSS_FP[0]]
        logins = own[0]["count"] if own else 0
        f["root_by_address"] = by_address(rows or [])
        for r in f["root_by_address"]:
            at = [utc(t / 1e6) for t in r["at_us"]]
            out("SSH before root by a password from address %d, network %d: %d logins, %s" % (
                r["address"], r["network"], len(at), ", ".join(at) if len(at) <= SHOWN_LOGINS else
                "the first %s, the last %s" % (at[0], at[-1])))
        pw = by_password(rows or [], KEY_ADDED * 10 ** 6)
        out("SSH before logins by a password since %s: %s%s" % (
            utc(KEY_ADDED), len(pw) if rows is not None else "unreadable", ", from %d addresses, the last %s" % (
                len({r[3] for r in rows if r[0] in pw}), utc(pw[-1] / 1e6)) if pw else ""))
        f["powers"] = powers(f["accounts"])
        for p in f["powers"]:
            out("SSH before account %s as root: groups %s, of them a way to root %s; sudo %s; its authorized keys "
                "changed %s" % (p["name"], ",".join(p["groups"]) or "none", ",".join(p["power_groups"]) or "none",
                                "unreadable" if p["sudo"] is None else ("no" if not p["sudo"] else "%d rules, %s" % (
                                    p["rules"], "without a password" if p["nopasswd"] else "by its password")),
                                utc(p["keys_changed"]) if p["keys_changed"] else "never"))
        f["boss"] = {"fp": BOSS_FP[0], "accepted": accepted, "logins": logins}
        t70.write_json(os.path.join(W[0], "state", "ssh-before.json"), f)
        verdict, why = t70.pre_verdict(f)
        for w in why:
            out("G-PRE reason: %s" % w)
        out("G-PRE %s" % verdict)
        kv = key_verdict(line, accepted, logins)
        out("G-KEY %s: logins of root by the Boss's key since %s: %d%s" % (
            kv, utc(KEY_ADDED), logins, ", the last %s" % utc(own[0]["last"] / 1e6) if own else ""))
        return 0 if verdict != "HOLD" and kv in ("PROVEN", "UNPROVEN") else 4
    before = state_json("ssh-before.json")
    rows, err = t70.journal_accepts(since=KEY_ADDED, timeout=600)
    logins = logins_by(rows or [], BOSS_FP[0])
    out("SSH after logins of root by the Boss's key since %s: %s%s" % (utc(KEY_ADDED), len(logins) if rows is not None
                                                                     else "unreadable " + err,
                                                                     ", the last %s" % utc(logins[-1] / 1e6) if logins
                                                                     else ""))
    h = state_json("harden.json") or {}
    if h.get("reload_at"):
        floor = int(h["reload_at"] * 1e6)
        out("SSH after since the change at %s: logins of root by the Boss's key %d, logins of any account by a "
            "password %d" % (utc(h["reload_at"]), len([t for t in logins if t > floor]),
                             len(by_password(rows or [], floor))))
    f["boss"] = {"fp": BOSS_FP[0], "accepted": accepted, "logins": len(logins)}
    t70.write_json(os.path.join(W[0], "state", "ssh-after.json"), f)
    if before and t70.pre_verdict(before)[0] == "KEYONLY":
        good = f["sshd_t"] == 0 and t70.keyonly(f["eff_root"], f["eff_others"], f["methods"])
        out("G-SSH KEYONLY %s: root and every login account refused a password, as before this run" % (
            "PASS" if good else "FAIL"))
        return 0 if good else 4
    try:
        st = os.lstat(ROOT[0] + t70.DROPIN)
        dropin = (t70.sha_of(ROOT[0] + t70.DROPIN), st.st_mode & 0o7777, st.st_uid)
    except OSError:
        dropin = None
    good, checks = ssh_reading(dropin, f["eff_root"], f["eff_others"] or {"(none but root)": f["eff_root"]},
                               f["methods"], f["guard"], f["sshd_t"], accepted, len(logins))
    for k, v in checks.items():
        out("G-SSH %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- the Boss's login, read in the journal -------------------------------------------------------------------------


def mode_await(label, now=None, sleep=None):
    """The Boss's next login as root, read in the journal every 5 s: made since `ssh before` began to read - after the
    change, since the reload - or after the login the last run of this mode ended on. Its last line is
    `AWAIT <KEY|PASSWORD|NONE> exit=<n>`."""
    assert label in AWAIT_S, "await takes before or after"
    now, sleep = now or time.time, sleep or time.sleep
    path = os.path.join(W[0], "state", "await-%s.json" % label)
    last = state_json("await-%s.json" % label)
    source, field = ("ssh-before.json", "read_at") if label == "before" else ("harden.json", "reload_at")
    first = (state_json(source) or {}).get(field)
    assert last or first, "await %s: no %s in state/%s" % (label, field, source)
    floor = last["next_from_us"] if last else int(first * 1e6)
    deadline = now() + AWAIT_S[label]
    out("AWAIT %s: root's logins after %s, for at most %d s" % (label, utc(floor / 1e6), AWAIT_S[label]))
    unread = 0
    while True:
        rows, _err = t70.journal_accepts(since=floor / 1e6, timeout=60)
        unread += rows is None
        kind, t = next_login(rows or [], floor, BOSS_FP[0], label)
        if kind or now() >= deadline:
            break
        sleep(POLL_S)
    kind = kind or "NONE"
    t70.write_json(path, {"kind": kind, "at_us": t, "next_from_us": t if t else floor, "unread": unread})
    if t:
        out("AWAIT %s: a login of root by %s at %s" % (label, "the Boss's key" if kind == "KEY" else "a password",
                                                      utc(t / 1e6)))
    if unread:
        out("AWAIT %s: the journal unreadable at %d reads" % (label, unread))
    out("AWAIT %s exit=%d" % (kind, AWAIT_EXIT[kind]))
    return AWAIT_EXIT[kind]

# ---- B-HARDEN: root by key alone -----------------------------------------------------------------------------------


def answers(others):
    """What sshd answers now, each read made anew: root's four values and every other login account's two from an
    address outside, publickey alone offered, and the Boss's key accepted."""
    eff = t70.sshd_effective("root")
    c = {"root %s %s" % kv: eff.get(kv[0]) == kv[1] for kv in t70.SSHD_IN_FORCE}
    for name in others:
        e = t70.sshd_effective(name)
        c["%s refused a password" % name] = (e.get("passwordauthentication") == "no"
                                             and e.get("kbdinteractiveauthentication") == "no")
    methods, _who = t70.probe_methods(port_of(eff), tries=1)
    c["publickey alone offered"] = methods == t70.METHODS_ONLY
    c["the Boss's key accepted"] = offer_key(port_of(eff), tries=1)[0]
    return c


def refusals():
    """Every reason B-HARDEN may not start: TZ-70's preconditions - G-PRE OPEN in `ssh before`'s record, sshd -t, the
    drop-in and its temporary file absent, the guard inactive, the Include first, no Match - and the Boss's key not
    proved: not accepted now, or no login of root by it in the journal since it was added."""
    why = t70.preconditions()
    accepted, who = offer_key(port_of(t70.sshd_effective("root")))
    if not accepted:
        why.append("sshd does not accept the Boss's key for root (asked of %s)" % who)
    rows, err = t70.journal_accepts(since=KEY_ADDED, timeout=600)
    if not logins_by(rows or [], BOSS_FP[0]):
        why.append("no login of root by the Boss's key since %s %s" % (utc(KEY_ADDED), err))
    return why


def _interrupt(signum, _frame):
    raise KeyboardInterrupt("signal %d" % signum)


def undo(why):
    """TZ-70's undo - the drop-in removed, sshd reloaded, the guard stopped - which no signal interrupts."""
    for s in SIGNALS:
        signal.signal(s, signal.SIG_IGN)
    t70.undo(why)


def mode_harden(now=None, sleep=None):
    """B-HARDEN. Its last line is `B-HARDEN <VERDICT> exit=<n>`: HARDENED - the drop-in in force, the guard stopped;
    REFUSED - not started, nothing changed; FAILED or ABORTED - every change undone."""
    now, sleep = now or time.time, sleep or time.sleep
    root = ROOT[0]
    doc = {"started": now()}

    def final(verdict):
        doc["verdict"], doc["ended"] = verdict, now()
        t70.write_json(os.path.join(W[0], "state", "harden.json"), doc)
        out("B-HARDEN %s exit=%d" % (verdict, HARDEN_EXIT[verdict]))
        return HARDEN_EXIT[verdict]

    why = refusals()
    if why:
        for w in why:
            out("refused: %s" % w)
        return final("REFUSED")
    others = [a["name"] for a in t70.accounts_of(t70.read_text(root + "/etc/passwd", ""), "") if a["name"] != "root"]
    dropin, tmp, armed = root + t70.DROPIN, root + t70.DROPIN + t70.TMP_SUFFIX, False
    handlers = {s: signal.signal(s, _interrupt) for s in SIGNALS}
    try:
        with open(tmp, "x", encoding="utf-8") as fh:
            fh.write(t70.SSHD_TEXT)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        assert t70.sha_of(tmp) == t70.SSHD_SHA256, "the drop-in's text is not its SHA-256"
        revert = "rm -f %s %s; systemctl is-active --quiet ssh.service && systemctl reload ssh.service; true" % (dropin,
                                                                                                                tmp)
        armed = True                      # from here on an interruption undoes, whether the guard was armed or not
        rc, _so, se = t70.run_read(["systemd-run", "--quiet", "--collect", "--unit=" + GUARD, "--on-active=%d" %
                                    t70.GUARD_S, "--timer-property=AccuracySec=1s", "/bin/sh", "-c", revert])
        if rc != 0 or t70.guard_state() != "active":
            undo("the guard not armed: systemd-run exit %s %s" % (rc, t70.mask(se.strip()[:200])))
            return final("FAILED")
        doc["guard_at"] = now()
        out("guard armed: in %d s the drop-in is removed and sshd reloaded, unless this run stops it" % t70.GUARD_S)
        os.rename(tmp, dropin)
        rc, err = t70.sshd_t()
        out("the drop-in installed, %s; sshd -t exit %s %s" % (t70.file_state(dropin), rc, err))
        if rc != 0:
            undo("sshd -t")
            return final("FAILED")
        doc["reload_at"] = now()
        if t70.reload_sshd() != 0:
            undo("the reload")
            return final("FAILED")
        for k in range(IN_FORCE_TRIES):
            c = answers(others)
            if all(c.values()):
                break
            if k + 1 < IN_FORCE_TRIES:
                sleep(1)
        for name, good in c.items():
            out("sshd answers at read %d: %s: %s" % (k + 1, name, "yes" if good else "NO"))
        if not all(c.values()):
            undo("sshd's answers: %s" % "; ".join(n for n, good in c.items() if not good))
            return final("FAILED")
        rc, _so, se = t70.run_read(["systemctl", "stop", GUARD + ".timer"])
        g = t70.guard_state()
        for _k in range(5):
            if g == "inactive":
                break
            sleep(1)
            g = t70.guard_state()
        out("the guard stopped exit %s %s, now %s; the drop-in %s" % (rc, t70.mask(se.strip()[:120]), g,
                                                                     t70.file_state(dropin)))
        if g != "inactive" or t70.sha_of(dropin) != t70.SSHD_SHA256:
            undo("the guard or the drop-in after the answers")
            return final("FAILED")
        for s in SIGNALS:
            signal.signal(s, signal.SIG_IGN)      # kept: no signal from here on is an interruption
        armed = False
        return final("HARDENED")
    except (KeyboardInterrupt, Exception) as exc:
        out("interrupted: %s %s" % (type(exc).__name__, t70.mask(str(exc)[:200])))
        if armed or os.path.lexists(tmp):
            undo("an interruption")
        if isinstance(exc, (GuardError, t70.GuardError)):
            raise
        return final("ABORTED")
    finally:
        for s, old in handlers.items():
            signal.signal(s, old)

# ---- the self-test -------------------------------------------------------------------------------------------------

ST_BOSS = t70.ST_ED                       # the self-test's own key of the Boss's: TZ-70's, its fingerprint ssh-keygen's
ST_CLIENT = """debug1: Authentications that can continue: publickey,password
debug1: Next authentication method: publickey
debug1: Will attempt key: /x/probe/boss-key.pub ED25519 %s explicit
debug1: Offering public key: /x/probe/boss-key.pub ED25519 %s explicit
debug1: Server accepts key: /x/probe/boss-key.pub ED25519 %s explicit
Load key "/x/probe/boss-key.pub": error in libcrypto
root@127.0.0.1: Permission denied (publickey,password).
"""                                       # OpenSSH 9.6p1's own words, read by the Architect from that version's sshd

WRAP = r'''#!/usr/bin/env python3
# ssh, sshd and sudo in TZ-70a's self-test: what TZ-70's stand-ins do not answer, answered here; the rest is theirs.
import base64, hashlib, json, os, signal, sys, time
R = os.environ["TZ70_ST_ROOT"]
S, name, a = os.path.join(R, "standin.json"), os.path.basename(sys.argv[0]), sys.argv[1:]
with open(S) as fh:
    st = json.load(fh)
dropin = os.path.exists(R + "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf")
def theirs():
    os.execv(os.path.join(R, "bin", "t70", name), [os.path.join(R, "bin", "t70", name)] + a)
def say(text, code):
    sys.stderr.write(text)
    sys.exit(code)
if name == "sudo":
    u = a[-1]
    if u in st.get("sudo", {}):
        print("Matching Defaults entries for %s on vultr:\n    env_reset\n\nUser %s may run the following commands "
              "on vultr:\n    %s" % (u, u, st["sudo"][u]))
    else:
        print("User %s is not allowed to run sudo on vultr." % u)
    sys.exit(0)
if name == "sshd":
    if a[:1] == ["-t"] and dropin and st.get("t_fail_dropin"):
        say("line 1: Bad configuration option\n", 255)
    if a[:1] == ["-T"] and st.get("takes_password") and ("user=" + st["takes_password"] + ",") in a[2]:
        print("passwordauthentication yes\nkbdinteractiveauthentication no")
        sys.exit(0)
    theirs()
if st.get("signal") and dropin:
    os.kill(os.getppid(), getattr(signal, st["signal"]))
    time.sleep(5)
if st.get("stale", 0) > 0 and st.get("reloads", 0) > 0:
    st["stale"] -= 1
    with open(S + ".new", "w") as fh:
        json.dump(st, fh)
    os.replace(S + ".new", S)
    say("debug1: Authentications that can continue: publickey,password\n", 255)
pub = [x.split("=", 1)[1] for x in a if x.startswith("IdentityFile=")]
if not pub and dropin and st.get("still_offers"):
    say("debug1: Authentications that can continue: publickey,password\n", 255)
if not pub:
    theirs()
if not st.get("listen", True) or a[-2].split("@")[-1] in st.get("refuse", []):
    say("ssh: connect to host port 22: Connection refused\n", 255)
with open(pub[0]) as fh:
    b64 = fh.read().split()[1]
fp = "SHA256:" + base64.b64encode(hashlib.sha256(base64.b64decode(b64)).digest()).decode().rstrip("=")
with open(R + "/root/.ssh/authorized_keys") as fh:
    held = any(b64 in ln.split() for ln in fh)
refused = st.get("key_refused") or (st.get("key_refused_after") and dropin)
sys.stderr.write("debug1: Authentications that can continue: publickey\ndebug1: Offering public key: %s ED25519 %s "
                 "explicit\n" % (pub[0], fp))
if held and not refused:
    sys.stderr.write("debug1: Server accepts key: %s ED25519 %s explicit\n" % (pub[0], fp))
say("root@127.0.0.1: Permission denied (publickey).\n", 255)
'''


def st_host(base, name, case="vultr", keys=None, login=False, **state):
    """A capture host of the self-test's own: TZ-70's tree of `case`, the Boss's key among root's as TZ-70 left it, an
    account of another project with a key and sudo, this file's stand-ins before TZ-70's, `state` set in theirs."""
    tmp = os.path.join(base, name)
    os.makedirs(tmp)
    t70.st_tree(tmp, case)
    with open(tmp + "/etc/passwd", "a") as fh:
        fh.write("ai_developer:x:1001:1001::/home/ai_developer:/bin/bash\n")
    with open(tmp + "/etc/shadow", "a") as fh:
        fh.write("ai_developer:$y$j9T$abcdefghijklmnop$qrstuvwxyz0123456789ABCDEFGHIJKLM:20000:0:99999:7:::\n")
    with open(tmp + "/etc/group", "w") as fh:
        fh.write("root:x:0:\nsudo:x:27:ai_developer\nlinuxuser:x:1000:\nai_developer:x:1001:\n")
    os.makedirs(tmp + "/home/ai_developer/.ssh")
    with open(tmp + "/home/ai_developer/.ssh/authorized_keys", "w") as fh:
        fh.write("%s %s theirs\n" % t70.ST_EC[:2])
    os.utime(tmp + "/home/ai_developer/.ssh/authorized_keys", (1796000000, 1796000000))
    with open(tmp + t70.AUTH_KEYS, "w") as fh:
        fh.write("%s %s boss-termius-tz70\n" % ST_BOSS[:2] if keys is None else keys)
    os.makedirs(tmp + "/bin/t70")
    for n in ("ssh", "sshd"):
        os.rename(tmp + "/bin/" + n, tmp + "/bin/t70/" + n)
    with open(tmp + "/bin/wrap.py", "w") as fh:
        fh.write(WRAP)
    os.chmod(tmp + "/bin/wrap.py", 0o755)
    for n in ("ssh", "sshd", "sudo"):
        os.symlink(tmp + "/bin/wrap.py", tmp + "/bin/" + n)
    t70.st_set(tmp, sudo={"ai_developer": "(ALL : ALL) NOPASSWD: ALL"}, **state)
    if login:
        t70.st_login(tmp, KEY_ADDED + 3600, "publickey", ST_BOSS[2])
    ROOT[0], W[0] = tmp, tmp + "/work"
    os.environ["TZ70_ST_ROOT"] = tmp
    os.environ["PATH"] = tmp + "/bin" + os.pathsep + ST_PATH[0]
    return tmp


ST_PATH = [""]


def in_mode(mode, fn, *a, **kw):
    """fn under `mode`'s own audit policies, this file's and TZ-70's, its printed lines kept in t70.LAST_OUT."""
    prev, MODE[0] = MODE[0], mode
    try:
        return t70.in_mode(T70_MODE[mode], fn, *a, **kw)
    finally:
        MODE[0] = prev


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if not cond:
            sys.stderr.write(t70.LAST_OUT[0][-4000:])
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    said = lambda: t70.LAST_OUT[0]
    # ---- TZ-70's own checks, under TZ-70's identity and this TZ's work tree; then this TZ's identity again
    heard, t70_out = [], t70.out
    point(T70_IDENTITY)
    t70.out = lambda msg: (heard.append(msg), t70_out(msg))
    try:
        rc = t70.mode_selftest()
    finally:
        t70.out = t70_out
        point(T70_SET)
    ok(rc == 0 and heard[-1:] == ["SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0"],
       "TZ-70's 144 checks on this host, under its own identity")
    ok(all(getattr(t70, k) == v for k, v in T70_SET.items()) and t70.WORK == W[0] == WORK and
       t70.EXECS["ssh"] == ("sshd", "ssh", "systemctl", "journalctl", "ip", "sudo") and "sudo" not in
       t70.EXECS["boss"], "this TZ's identity, work tree, guard and log in TZ-70's code")
    # ---- the literals
    ok(KEY_ADDED == calendar.timegm((2026, 12, 16, 17, 28, 49)) and sum(MAP_ROWS.values()) == 99 and
       re.fullmatch(r"SHA256:[A-Za-z0-9+/]{43}", BOSS_FP[0]) is not None and t70.GUARD_S == 600 and
       max(AWAIT_S.values()) + 2 * 60 + POLL_S < 7200, "the key's instant, the map's rows, the waits inside 7,200 s")
    good = {T70_REL: T70_SHA256}
    ok(all(literal_reading(good).values()) and len(literal_reading(good)) == 2 and
       not all(literal_reading({T70_REL: "0" * 64}).values()), "the literals")
    ok(t70.number_reading([OWN_TZ, "CryptoTZ/TZ-70-capture-host-ssh.md", "CryptoReports/TZ-70-capture-host-ssh-"
                           "report.md"], OWN_TZ)[0] and not t70.number_reading([OWN_TZ, "CryptoReports/TZ-70a-capture-"
                                                                               "host-ssh-report.md"], OWN_TZ)[0],
       "NUMBER: TZ-70's file and report are not this TZ's")
    ok(t70.refs_reading("a\trefs/heads/tz-70a-capture-host-ssh\n")[1] and
       not t70.refs_reading("a\trefs/heads/tz-70-capture-host-ssh\n")[1], "refs: this TZ's branch alone")
    # ---- the key, the logins, the readings
    boss, other = "%s %s" % ST_BOSS[:2], "%s %s" % t70.ST_EC[:2]
    ok(own_line(other + " a\n" + boss + " b c\n", ST_BOSS[2]) == ST_BOSS[:2] and own_line(other + "\n", ST_BOSS[2])
       is None and own_line('from="10.0.0.1" ' + boss + "\n", ST_BOSS[2]) is None and own_line(None, ST_BOSS[2])
       is None and own_line("# " + boss + "\n", ST_BOSS[2]) is None, "the key's line: no options, no comment line")
    ok(ACCEPTS_RE.findall(ST_CLIENT % ((ST_BOSS[2],) * 3)) == [ST_BOSS[2]] and
       ACCEPTS_RE.findall((ST_CLIENT % ((ST_BOSS[2],) * 3)).replace("Server accepts", "Server refuses")) == [],
       "`Server accepts key` in the client's own words; the offer alone is not it")
    ok([key_verdict(*a) for a in ((None, True, 3), (ST_BOSS[:2], False, 3), (ST_BOSS[:2], True, 0),
                                  (ST_BOSS[:2], True, 1))] == ["MISSING", "NOT-ACCEPTED", "UNPROVEN", "PROVEN"],
       "G-KEY's four verdicts")
    rows = [(5, "password", "root", "a", None), (9, "publickey", "root", "a", ST_BOSS[2]),
            (7, "publickey", "root", "a", t70.ST_EC[2]), (8, "publickey", "linuxuser", "a", ST_BOSS[2]),
            (6, "keyboard-interactive/pam", "ai_developer", "a", None), (3, "password", "root", "a", None)]
    ok(logins_by(rows, ST_BOSS[2]) == [9] and logins_by(rows, ST_BOSS[2], 9) == [] and by_password(rows) == [3, 5, 6]
       and by_password(rows, 4, "root") == [5], "root's logins by his key; the logins by a password")
    far = [(4, "password", "root", "203.0.113.9", None), (2, "password", "root", "198.51.100.1", None),
           (6, "keyboard-interactive/pam", "root", "198.51.7.7", None), (8, "password", "root", "203.0.113.9", None),
           (1, "publickey", "root", "192.0.2.1", ST_BOSS[2]), (3, "password", "linuxuser", "192.0.2.2", None)]
    ok(by_address(far) == [{"address": 1, "network": 1, "at_us": [2]}, {"address": 2, "network": 2, "at_us": [4, 8]},
                           {"address": 3, "network": 1, "at_us": [6]}] and by_address([]) == [],
       "root's logins by a password by address: numbered, their networks too, no other account's and none by a key")
    ok(next_login(rows, 0, ST_BOSS[2], "before") == ("KEY", 9) and next_login(rows[:1] + rows[2:], 0, ST_BOSS[2],
                                                                              "before") == ("PASSWORD", 5)
       and next_login(rows[:1] + rows[2:], 0, ST_BOSS[2], "after") == (None, None) and
       next_login(rows, 9, ST_BOSS[2], "before") == (None, None), "his next login: his key first, then a password")
    may = "User u may run the following commands on h:\n    (ALL : ALL) ALL\n    (root) NOPASSWD: /bin/x\n"
    ok(sudo_reading(0, may) == (True, 2, True) and sudo_reading(0, may.replace("NOPASSWD: ", "")) == (True, 2, False)
       and sudo_reading(1, "User u is not allowed to run sudo on h.\n") == (False, 0, False)
       and sudo_reading(None, "") == (None, 0, False) and sudo_reading(1, "sudo: error") == (None, 0, False),
       "sudo's answer")
    ok(groups_of("u", "u:x:7:7::/:/bin/sh\n", "root:x:0:\nsudo:x:27:v,u\nu:x:7:\nuu:x:8:uu\n") == ["sudo", "u"],
       "an account's groups")
    e = dict(t70.SSHD_IN_FORCE)
    full = ((t70.SSHD_SHA256, 0o644, 0), e, {"u": e}, ["publickey"], "inactive", 0, True, 1)
    ok(ssh_reading(*full)[0] and len(ssh_reading(*full)[1]) == 6, "G-SSH 6 of 6")
    for i, bad in ((0, None), (1, dict(e, permitrootlogin="yes")), (2, {"u": {"passwordauthentication": "yes"}}),
                   (3, ["publickey,password"]), (4, "active"), (5, 255), (6, False), (7, 0)):
        ok(not ssh_reading(*(full[:i] + (bad,) + full[i + 1:]))[0], "G-SSH FAIL on its condition %d" % i)
    # ---- this file's policy, pure, and TZ-70's beside it
    for mode, event, args, allowed in (
            ("harden", "os.rename", ("/root/.ssh/authorized_keys.tz70", "/root/.ssh/authorized_keys"), False),
            ("harden", "open", ("/root/.ssh/authorized_keys.tz70", "x", 0), False),
            ("harden", "open", ("/root/.ssh/authorized_keys", "r", 0), True),
            ("harden", "os.mkdir", ("/root/.ssh",), False), ("harden", "os.chmod", ("/root/.ssh",), False),
            ("harden", "os.rename", (t70.DROPIN + t70.TMP_SUFFIX, t70.DROPIN), True),
            ("harden", "subprocess.Popen", ("systemd-run", ["systemd-run"]), True),
            ("harden", "subprocess.Popen", ("sudo", ["sudo"]), False),
            ("ssh", "subprocess.Popen", ("sudo", ["sudo"]), True),
            ("ssh", "subprocess.Popen", ("systemd-run", ["systemd-run"]), False),
            ("await", "subprocess.Popen", ("journalctl", ["journalctl"]), True),
            ("await", "subprocess.Popen", ("ssh", ["ssh"]), False),
            ("fingerprint", "subprocess.Popen", ("git", ["git"]), False)):
        ok((policy(mode, event, args) is None) == allowed, "the hook: %s %s %s" % (mode, event, args[0]))
    ok(t70.policy("boss", "open", (t70.DROPIN, "w", 0)) is not None and
       t70.policy("ssh", "open", (t70.DROPIN + t70.TMP_SUFFIX, "x", 0)) is not None and
       t70.policy("ssh", "socket.__new__", (None, 2, 1)) is not None, "TZ-70's policy governs beside it")
    # ---- the modes, each on a tree of its own, under its own policies, the host's processes stood in
    base = WORK + "/selftest-tmp" if t70.is_capture_host() else "/tmp/tz70a-selftest"
    assert not os.path.lexists(base), "BLOCKED: %s stands" % base
    saved = (ROOT[0], W[0], os.environ.get("PATH", ""), os.environ.get("TZ70_ST_ROOT"), t70.SLEEP[0], BOSS_FP[0])
    t70.SELF_TMP[0], t70.SLEEP[0], ST_PATH[0], BOSS_FP[0] = base, lambda s: None, saved[2], ST_BOSS[2]
    os.mkdir(base)
    before = lambda: in_mode("ssh", mode_ssh, "before")
    harden = lambda now=None: in_mode("harden", mode_harden, now=now, sleep=lambda s: None)
    gone = lambda tmp: not os.path.lexists(tmp + t70.DROPIN) and not os.path.lexists(tmp + t70.DROPIN + t70.TMP_SUFFIX)
    guard = lambda tmp: t70.st_state(tmp)["units"].get(GUARD + ".timer", {}).get("ActiveState", "absent")
    caught = [signal.getsignal(s) for s in SIGNALS]
    try:
        with open(base + "/t70.py", "wb") as fh, open(os.path.join(HERE, os.path.basename(T70_REL)), "rb") as src:
            fh.write(src.read() + b"# one more line\n")
        try:
            load_t70(base + "/t70.py")
            refused = False
        except AssertionError as exc:
            refused = str(exc).startswith("BLOCKED: ")
        ok(refused, "TZ-70's file at another SHA-256: BLOCKED before it runs")
        tmp = st_host(base, "whole")
        keys, journal = t70.read_text(tmp + t70.AUTH_KEYS), t70.journal_accepts
        ok(before() == 0 and "G-PRE OPEN" in said() and "G-KEY UNPROVEN: logins of root by the Boss's key since "
           "2026-12-16T17:28:49Z: 0" in said() and "for root: yes (asked of loopback)" in said(),
           "ssh before: OPEN, the key accepted and not proved")
        ok("account ai_developer as root: groups ai_developer,sudo, of them a way to root sudo; sudo 1 rules, without "
           "a password; its authorized keys changed 2026-11-30T" in said() and "account linuxuser as root: groups "
           "linuxuser, of them a way to root none; sudo no; its authorized keys changed never" in said(),
           "ssh before: what each other account may do as root")
        ok("root by a password from address 1, network 1: 1 logins, 2026-09-21T14:13:20Z\n" in said() and "root by a "
           "password from address 2, network 1: 1 logins, 2026-12-11T14:40:00Z\n" in said() and
           len([c for c in t70.st_state(tmp)["calls"] if c[:2] == ["journalctl", "-o"]]) == 1 and
           t70.journal_accepts is journal and t70.IPV4.search(t70.read_text(W[0] + "/state/ssh-before.json")) is None,
           "ssh before: root's logins by a password by address, from the one read of the journal; no address kept")
        ok(not os.path.lexists(W[0] + "/probe") and t70.IPV4.search(said()) is None and ST_BOSS[1] not in said() and
           ST_BOSS[1] not in t70.read_text(W[0] + "/state/ssh-before.json") and
           "logins by a password since 2026-12-16T17:28:49Z: 0\n" in said(),
           "ssh before: the probe's file removed; no address and no key's text printed or kept; no password since")
        ok(harden() == HARDEN_EXIT["REFUSED"] and "refused: no login of root by the Boss's key" in said() and gone(tmp)
           and t70.st_state(tmp).get("reloads", 0) == 0, "B-HARDEN refused before his login: nothing changed")
        doc = state_json("ssh-before.json")
        doc["read_at"] = t1 = KEY_ADDED + 7200.0
        t70.write_json(W[0] + "/state/ssh-before.json", doc)
        clock = t70.Clock(t1 + 10, [(t1 + 50, lambda t: t70.st_login(tmp, t, "password"))])
        wait = lambda label, pace=1: in_mode("await", mode_await, label, now=clock.now,
                                             sleep=lambda s: clock.sleep(pace * s))
        ok(wait("before") == 3 and "AWAIT PASSWORD exit=3" in said() and clock.t < t1 + 60,
           "await: a login by a password ends it")
        clock = t70.Clock(t1 + 100, [(t1 + 300, lambda t: (t70.st_login(tmp, t, "password"),
                                                           t70.st_login(tmp, t, "publickey", ST_BOSS[2])))])
        ok(wait("before") == 0 and "AWAIT KEY exit=0" in said() and "by the Boss's key at" in said(),
           "await again, from the last read on: his login by his key, though a password's stands beside it")
        ok(harden(lambda: t1 + 400) == 0 and "B-HARDEN HARDENED exit=0" in said() and
           t70.sha_of(tmp + t70.DROPIN) == t70.SSHD_SHA256
           and t70.file_state(tmp + t70.DROPIN).startswith("file mode 0644") and guard(tmp) == "inactive" and
           t70.st_state(tmp)["reloads"] == 1, "B-HARDEN: HARDENED, the drop-in in place, the guard stopped")
        ok(t70.read_text(tmp + t70.AUTH_KEYS) == keys and t70.st_state(tmp)["guard_cmd"].startswith(
            "rm -f %s %s;" % (tmp + t70.DROPIN, tmp + t70.DROPIN + t70.TMP_SUFFIX)) and t70.IPV4.search(said()) is None,
           "root's authorized keys unchanged; the guard removes the drop-in; no address printed")
        ok(in_mode("ssh", mode_ssh, "after") == 0 and "G-SSH PASS: 6 of 6" in said() and "logins of any account by a "
           "password 0" in said(), "ssh after: G-SSH 6 of 6")
        clock = t70.Clock(t1 + 405, [(t1 + 460, lambda t: t70.st_login(tmp, t, "publickey", ST_BOSS[2]))])
        ok(wait("after") == 0 and "AWAIT KEY exit=0" in said(), "await after: his next login by his key")
        ok(wait("after", 12) == 4 and "AWAIT NONE exit=4" in said() and clock.t >= t1 + 460 + 900,
           "await after: none more in its bound")
        ok(harden() == HARDEN_EXIT["REFUSED"] and t70.sha_of(tmp + t70.DROPIN) == t70.SSHD_SHA256,
           "B-HARDEN refused once the drop-in stands, and it stands")
        tmp = st_host(base, "silent")
        for t in (60, 90):
            t70.st_login(tmp, KEY_ADDED + t, "password")
        os.makedirs(W[0] + "/probe")
        with open(W[0] + "/probe/boss-key.pub", "w") as fh:
            fh.write("cut short\n")
        ok(wait("after") == "BLOCKED" and before() == 0 and "for root: yes" in said() and "logins by a password since "
           "2026-12-16T17:28:49Z: 2, from 1 addresses, the last 2026-12-16T17:30:19Z" in said(),
           "ssh before after a probe cut short; the passwords since the key counted; await before the change BLOCKED")
        clock = t70.Clock(time.time(), [])
        t0 = clock.t
        ok(wait("before", 12) == 4 and 6600 <= clock.t - t0 < 6700, "await: none in its bound, 6,600 s")
        # HARDENED where sshd's first answers after the reload are the old ones, and where the guard lags its stop
        for name, st in (("stale", {"stale": 4}), ("lag", {"stop_lag": 3})):
            tmp = st_host(base, name, login=True, **st)
            ok(before() == 0 and "G-KEY PROVEN" in said() and harden() == 0 and not gone(tmp) and
               guard(tmp) == "inactive", "B-HARDEN on %s: HARDENED" % name)
        # every failure undone: the drop-in gone, sshd reloaded again, the guard stopped
        for name, st, why in (("t-fails", {"t_fail_dropin": True}, "sshd -t"), ("reload", {"reload_exit": 1}, "reload"),
                              ("stays-old", {"stale": 99}, "publickey alone offered"),
                              ("still-offered", {"still_offers": True}, "sshd's answers: publickey alone offered)"),
                              ("key-lost", {"key_refused_after": True}, "the Boss's key accepted"),
                              ("another", {"takes_password": "ai_developer"}, "ai_developer refused a password"),
                              ("guard-stays", {"stop_lag": 99}, "the guard or the drop-in")):
            tmp = st_host(base, name, login=True, **st)
            ok(before() == 0 and harden() == HARDEN_EXIT["FAILED"] and gone(tmp) and why in said() and
               guard(tmp) == "inactive" and "B-HARDEN FAILED exit=6" in said(), "B-HARDEN on %s: FAILED, undone" % name)
        tmp = st_host(base, "no-guard", login=True, run_exit=1)
        ok(before() == 0 and harden() == HARDEN_EXIT["FAILED"] and gone(tmp) and "the drop-in installed" not in said(),
           "B-HARDEN, the guard not armed: FAILED before the drop-in")
        for sig in ("SIGTERM", "SIGHUP"):
            tmp = st_host(base, sig.lower(), login=True, signal=sig)
            ok(before() == 0 and harden() == HARDEN_EXIT["ABORTED"] and gone(tmp) and guard(tmp) == "inactive" and
               "interrupted: KeyboardInterrupt signal %d" % getattr(signal, sig) in said(),
               "B-HARDEN on %s: ABORTED, undone" % sig)
        # G-PRE's HOLD, the key missing, under options, or not accepted: nothing handed on
        for name, kw, want in (("match", {"case": "match"}, "G-PRE HOLD"),
                               ("other", {"case": "other-password"}, "G-PRE HOLD"),
                               ("missing", {"keys": other + " x\n"}, "G-KEY MISSING"),
                               ("options", {"keys": 'command="x" ' + boss + "\n"}, "G-KEY MISSING"),
                               ("refused", {"key_refused": True}, "G-KEY NOT-ACCEPTED")):
            tmp = st_host(base, name, login=True, **kw)
            ok(before() == 4 and want in said(), "ssh before on %s: %s" % (name, want))
            ok(harden() == HARDEN_EXIT["REFUSED"] and gone(tmp), "B-HARDEN refused on %s" % name)
        ok(before() == 4 and "on the way to his key: /root dir mode 0" in said(), "a key refused: the modes printed")
        tmp = st_host(base, "keyonly", case="keyonly-file")
        ok(before() == 0 and "G-PRE KEYONLY" in said() and in_mode("ssh", mode_ssh, "after") == 0 and
           "G-SSH KEYONLY PASS" in said(), "a host key-only already: KEYONLY before and after")
        tmp = st_host(base, "loopback-closed", login=True, refuse=["127.0.0.1"])
        ok(before() == 0 and "asked of a global address of the host, #1" in said() and t70.IPV4.search(said()) is None,
           "loopback closed: the key offered at the host's global address, never printed")
        try:
            in_mode("harden", os.remove, tmp + t70.AUTH_KEYS)
            refused = False
        except (GuardError, t70.GuardError):
            refused = True
        ok(refused and (REFUSED or t70.REFUSED) and os.path.isfile(tmp + t70.AUTH_KEYS),
           "root's authorized keys removed in mode harden: refused by the hook")
        del REFUSED[:], t70.REFUSED[:]
        ok([signal.getsignal(s) for s in SIGNALS] == caught, "the signals' handlers as before B-HARDEN's runs")
    finally:
        ROOT[0], W[0], t70.SLEEP[0], BOSS_FP[0] = saved[0], saved[1], saved[4], saved[5]
        os.environ["PATH"] = saved[2]
        if saved[3] is None:
            os.environ.pop("TZ70_ST_ROOT", None)
        else:
            os.environ["TZ70_ST_ROOT"] = saved[3]
    t70.remove_tree(base)
    t70.SELF_TMP[0] = None
    assert not os.path.lexists(base), "the self-test's tree stands"
    refused = len(REFUSED) + len(t70.REFUSED)
    out("SELFTEST %s: %d checks, %d passed; refused by the hooks: %d" % ("PASS" if n[0] == n[1] else "FAIL", n[0], n[1],
                                                                       refused))
    return 0 if n[0] == n[1] and not refused else 1

# ---- main ----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, t70.mode_fingerprint), "number": (0, t70.mode_number), "refs": (0, t70.mode_refs),
         "scratch": (1, t70.mode_scratch), "reclaim": (-1, t70.mode_reclaim), "ssh": (1, mode_ssh),
         "await": (1, mode_await), "harden": (0, mode_harden), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    assert mode == "selftest" or t70.is_capture_host(), "BLOCKED: %s runs on the capture host" % mode
    assert mode == "selftest" or os.getcwd() == WORK, "run from %s" % WORK
    assert mode in ("selftest", "fingerprint", "number", "refs") or os.geteuid() == 0, "run as root"
    MODE[0], t70.MODE[0] = mode, T70_MODE[mode]
    out("TZ-70a %s %s %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hooks %d; exit %s" % (t70.peak(), len(REFUSED) + len(t70.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
```
