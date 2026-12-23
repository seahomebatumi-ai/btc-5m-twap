# TZ-83a — EQ0's gate, its reading made from the replies TZ-83 kept: the same `86` dates, rule, reading and decisions, with the one condition of G-READ corrected that took a market nobody traded for a market the venue no longer serves — no money, no key, no order, no request of the venue

**Canonical filename:** `TZ-83a-eq0-quakes.md`. The committed file takes this name and no other.

**Written 2026-12-23. It corrects `CryptoTZ/TZ-83-eq0-quakes.md`**, whose run is BLOCKED at G-READ
(`CryptoReports/TZ-83-eq0-quakes-report.md`), and replaces that text wherever the two differ.

**Executor model: Claude Opus 5.6** — or Claude Opus 5.5, where this host's Claude Code does not offer it or Anthropic's
safeguards hand the session to it; the report says which, and neither is a BLOCK (CANON PART III, model selection).
A gate's arithmetic and the first reading of prices no one has read.

**Required System Map revision:** `2026-12-23-c`, the one on `main` as this TZ is sent.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**The map's sections, rows and items this run rests on** (map §7 item 174), each read in full: §0 and its table; §3, the
code table's rows of `research/tz56-k0-favourite.py` and `research/tz83-eq0-quakes.py`; §6, its rows `host`, `host
identity, for TZ host gates`, `git remote`, `disk`, `disk floors and caps, as each code reads them`, `memory`, `sandbox
limit — network`, `GitHub Releases — the archives' destination`, `sandbox limit — destructive actions` and `harness —
background output`; §7 items 77, 82, 91, 95, 118, 119, 124, 132, 137, 138, 144, 150, 167, 174, 228, 254, 268, 270, 281,
283 and 285; §9, the row O17. **And of `CryptoTZ/TZ-83-eq0-quakes.md`: §1.1 to §1.6**, which this TZ keeps word for word
(§1.2 below).

**Host gate:** §0.3 — the capture host, for its forensic store, its interpreter and `gh`. Its paper run,
`wx1-paper.service`, is neither read nor touched.

**Written authorization (contract §10).** `git` and `gh` for the branch, its pull request and the Release, and GitHub's
public pages for the Release's proof. **No venue is asked for anything:** the instrument's hook refuses every request of
one in every mode.

**Money: none. When:** at any hour, once the Boss has merged pull requests #81 and #82 and uploaded this file with the
map. About a quarter of an hour of wall clock. **No step is the Boss's** between his `EXECUTE` and the report.

---

## 0. Gates

### 0.0 Whether the run may begin, then its work tree

After contract §1 steps 1 and 2, and before anything else, verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOR'
import os, re, time
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="ascii") as fh:
    mem = [int(x.split()[1]) * 1024 for x in fh if x.startswith("MemAvailable:")][0]
with open("/root/btc-5m-twap/SYSTEM-MAP.md", encoding="utf-8") as fh:
    rev = re.findall(r"^\*\*Revision string:\*\* `([^`]+)`$", fh.read(), re.M)
why = []
if rev != ["2026-12-23-c"]:
    why.append("MAP")
if not all(os.path.exists("/root/btc-5m-twap/" + x) for x in ("engine/wx2-bot.py", "research/tz83-eq0-quakes.py")):
    why.append("MERGE")
if not all(os.path.exists("/root/btc-forensics/tz83-work--%s--raw.jsonl.gz%s" % (d, x)) for d in (
        "run", "rehearsal") for x in ("", ".idx")):
    why.append("STORE")
if free < 5661691000 or mem < 121940000:
    why.append("ROOM")
print("ready=%d %s; map %s; %d bytes free on /var/lib, 5661691000 needed; MemAvailable %d, 121940000 needed; %s" % (
    not why, " ".join(why), rev, free, mem, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
EOR
```

**`ready=1` begins the run. `ready=0` begins nothing:** no directory is made, nothing is written, committed or pushed
and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the printed
line and, for each word in it, this one, in Russian: `MAP` — «На GitHub другая версия SYSTEM-MAP.md, чем просит ТЗ-83a:
загрузите в корень файл SYSTEM-MAP.md из последнего сообщения Архитектора и снова отправьте EXECUTE TZ-83a.»; `MERGE` —
«Сначала слейте на GitHub pull request #81 и #82, затем снова отправьте EXECUTE TZ-83a.»; `STORE` — «На сервере нет
сохранённых ответов ТЗ-83: пришлите Архитектору эту строку.»; `ROOM` — «На сервере сейчас мало места или памяти:
отправьте EXECUTE TZ-83a через час.» Then:

```
mkdir /root/tz83a-work /root/tz83a-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. The read is run again into `logs/00-ready.log`. **From here
every command's output goes to `/root/tz83a-work/logs/`, one file per step**, but §9's two, which go to the session's
scratchpad. **No block waits in the foreground** (map §7 item 228): one this text calls a background command is run as
one, with the harness's longest limit, its log read until its last line.

### 0.1 The instrument, staged beside the committed files it stands on

Verbatim, its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz83a-work/stage <<'EOR'
import hashlib, os, sys
REPO, DEST = "/root/btc-5m-twap/", sys.argv[1]
WANT = {"research/tz83a-eq0-quakes.py": "bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52",
        "research/tz83-eq0-quakes.py": "bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888",
        "research/tz83-shocks.txt": "02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5",
        "research/tz56-k0-favourite.py": "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db"}
with open(REPO + "CryptoTZ/TZ-83a-eq0-quakes.md", encoding="utf-8") as fh:
    lines = fh.read().split("\n")
i = lines.index("```python file=research/tz83a-eq0-quakes.py")
found = {"research/tz83a-eq0-quakes.py": ("\n".join(lines[i + 1:lines.index("```", i)]) + "\n").encode("utf-8")}
for name in WANT:
    if name not in found:
        with open(REPO + name, "rb") as fh:
            found[name] = fh.read()
os.makedirs(os.path.join(DEST, "research"))
for name, data in sorted(found.items()):
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    with open(os.path.join(DEST, name), "xb") as fh:
        fh.write(data)
    print(os.path.join(DEST, name), data.count(b"\n"), len(data), WANT[name])
EOR
```

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz83a-eq0-quakes.py`, Appendix A | 303 | 15,682 | `bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52` |
| `research/tz83-eq0-quakes.py` | 974 | 54,550 | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` |
| `research/tz83-shocks.txt` | 1,359 | 56,163 | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

Four lines, or BLOCKED; the last three files are map §0's rows. **`I0`** is `nice -n 19 /root/tz04a-env/venv/bin/python -B
/root/tz83a-work/stage/research/tz83a-eq0-quakes.py`, and **`I`** the same of `/root/tz83a-work/wt/`, the committed
instrument, from §3.1 on; each run from `/root/tz83a-work`, which every mode asserts. **Its self-test, before its first
use here** (CANON PART VI, its eighth rule), `I0 selftest` into `logs/01-selftest.log`: `SELFTEST PASS: 67 of 67
checks`, `SELFTEST PASS: 33 checks`, `SELFTEST PASS: 13 checks of TZ-83a's own` and `exit 0`, or BLOCKED. No request leaves
the host.

### 0.2 Fingerprint

`I0 fingerprint` into `logs/02-fingerprint.log` performs contract §1 steps 3 and 4 by TZ-56a's `mode_fingerprint`,
against the map and the files of its §0 table in `/root/btc-5m-twap`: revision `2026-12-23-c`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived; the table's **115** rows — **112** `frozen`, each asserted equal in lines, bytes and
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
git worktree list
echo "$S" | tee /root/tz83a-work/scratchpad.path; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c`
  prints at least `1`. With H1 this is map §6's host identity.
- **H3** — the interpreter prints `3.12.`. **H4** — `gh auth status` counts at least `1` login: the pull request's and
  the Release's route.
- **The disk** — `avail` at least `5,661,691,000` bytes; **the memory** — `MemAvailable` at least `121,940,000` (§0.4),
  read again, three times at most and `60` s apart in a background command, before it BLOCKS (map §7 item 137).

Any of these six failing is BLOCKED. The rest is printed and carries no threshold: the three units are read here and at
§3.5, a change printed and named, never a FAIL.

### 0.4 Resource floors, in exact bytes

TZ-83 §0.4's, unchanged, for the same code over the same files: **memory `121,940,000` bytes available** —
`⌈60,000,000 × 1.199⌉ + 50,000,000`, TZ-83's own run having peaked at `40,824,832` and this file's modes at §5's figures
on the double; **disk `4,361,691,000` bytes free** while anything is written and `5,661,691,000` at a mode's start. The run
writes under `100,000,000` bytes, the worktree's `32,500,000` among them.

### 0.5 The number and the refs

`I0 number` into `logs/05-number.log`: **`NUMBER PASS - 2 of 2`** — `CryptoTZ/` on `origin/main` holds this file and no
other of its number, `CryptoReports/` none (CANON hard rule 2) — or BLOCKED. Then, into `logs/05-refs.log`, BLOCKED
where it prints a ref:

```
git -C /root/btc-5m-twap ls-remote origin 'refs/heads/tz-83a*' 'refs/tags/tz-83a*'; echo "refs exit=$?"
```

---

## 1. What is fixed, and what this run decides

Function names are Appendix A's, or TZ-83's instrument's where its name stands before them.

### 1.1 What stopped TZ-83, and the one term corrected

TZ-83 read the `86` dates whole — every date, each with all ten strikes, `860` markets, `33,991` trades — and its G-READ
answered FAIL, because it allowed one market in fifty without a trade, `17`, and `25` have none. **The defect is the
Architect's.** TZ-83's `read_days` asks the tapes for no market in which the listing counts no contract, and G-READ
counts such a market with those whose trades did not come; the series was days old, and in exactly `25` of the `860`
nothing was ever traded, all of them of 2026-09-02 to 2026-09-12 [read by him from the public listings on 2026-12-23,
volumes and times alone]. He had read those counts before he wrote the threshold, and did not set the one beside the other.

**Corrected (`silent`, `read_ok`):** a market stands against the gate where the venue counts contracts in it and its tapes
gave no trade. **G-READ passes on all `86` dates, `82` or more with all ten strikes, and no such market.** Nothing else of
the gate moves: not a date, a term of the rule, a test, a threshold of the reading, or a decision.

**No score has been computed by anyone** — not by TZ-83, whose `score` did not run and whose report prints no price, trade
or result of the dates, and not by the Architect, who has read neither (CANON PART II: a sampling rule may be corrected
only so). *What is known of the outcome of the corrected condition is known in full: `25` markets without a trade, `25` in
which the venue counts nothing. It says nothing of the reading. A market whose only trades were block trades, which the
rule leaves out, would stand against it; by those counts there is none.*

### 1.2 What stands of TZ-83, word for word

Its §1.1, what stands behind the gate; §1.2, the dates; §1.3, the seller; §1.4, the reading, one look; §1.5, the
decisions; §1.6, what the gate cannot say. They are read there, and TZ-83's instrument, which carries them, is executed
unchanged: `tz83.read_days`, `tz83.sold`, `tz83.units_of`, `tz83.reading_of`, `tz83.score_doc`, `tz83.DECISIONS`.

| `score`'s last line | what follows (TZ-83 §1.5) |
|---|---|
| **READING OPEN; EQ1'S TZ, A LIVE UNIT AT THE LEAST SIZE** | the live unit's TZ is written next: one contract a strike, a loss limit and a ceiling of its own, its own fills deciding whether it grows |
| **READING CLOSED; THE ROUTE CLOSES** | no unit; the earthquakes close in map §9 O17 |
| **READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK** | the same instrument, on the dates 2026-12-23 to 2027-01-20, on 2027-01-21, at the same terms |

**No part of it is the Executor's to act on:** he reports the line, and the Architect's verdict acts.

### 1.3 The replies, and why the venue is not asked again

TZ-83 kept every reply of the venue before it used it, and its reclaim left them in the forensic store. **This run makes
its reading from those bytes and no others**, fixed by the SHA-256 a committed report names before the correction was
written:

| kept file, under `/root/btc-forensics/` | bytes | SHA-256 |
|---|---|---|
| `tz83-work--run--raw.jsonl.gz` | 1,640,011 | `be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c` |
| `tz83-work--run--raw.jsonl.gz.idx` | 6,173 | `1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40` |
| `tz83-work--rehearsal--raw.jsonl.gz` | 874,297 | `64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299` |
| `tz83-work--rehearsal--raw.jsonl.gz.idx` | 1,758 | `1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616` |

and the six files made of them must come out as TZ-83 made them, byte for byte (`MADE`): `markets.jsonl`,
`answers.jsonl` and `trades.jsonl` of the `86` dates and of the rehearsal's `25`.

### 1.4 The outcomes of this run

| what is read | what follows |
|---|---|
| a §0 gate FAILs | **BLOCKED**, §9 with `I0` |
| `G-RESTORE` is not PASS | **BLOCKED**: a kept file is not TZ-83's, or is gone; the venue is not asked in its place |
| `B-RUN END exit=1` after an `ASSERT` that names `MemAvailable` or the bytes free | the block again after an hour, once — `sleep 3600;` and the block unchanged, one background command; then **BLOCKED** |
| `B-RUN END exit=1` after any other `ASSERT` — `DETERMINISM FAIL`, `REPLAY`, `G-REHEARSAL`, `G-READ`, the answer gate's | **BLOCKED**, the line quoted; no result is set beside a price |
| B-RUN's process ends without its `END` line | the block again, once |
| `B-RUN END exit=0` | the reading is made, whatever it says; §3.4 on |

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz83a-eq0-quakes.py`, new, byte for byte Appendix A, on branch `tz-83a-eq0-quakes`, then a pull request. Not
   merged by the Executor.
2. `CryptoReports/TZ-83a-eq0-quakes-report.md` — straight to `main`, in one commit. **The one path pushed to `main`, and
   the exemption to item 6 below.**

**Remote objects it creates:** the branch and its pull request; **by B-UPLOAD alone, the Release on the lightweight tag
`tz-83a-eq0-inputs` at the instrument's commit**, published and not the latest, its nine assets — **the named exemption to
items 5 and 6:** they carry the set's prices and results, because a reading's inputs leave the host with it (CANON hard
rule 16).

**Host paths it may write:** `/root/tz83a-work/**`; `/root/btc-forensics/`, by exclusive create only (§9); in the
primary checkout, its `.git` for the branch and the worktree and its `CryptoReports/` for the report. **Read:** the four
kept files of §1.3, by `restore`. **Removed, under §3.2 and §9 alone:** `/root/tz83a-work/` with its worktree, and the
directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or a unit's own tree is opened, listed or written** — the paper run's record,
   `/var/lib/wx1-paper`, first among them: the instrument's hook refuses it. Named exemptions, shell reads alone: §0.3's
   `df`, `find` and `grep -c` of the recorder's store, and `systemctl show`.
3. No unit is started, stopped, enabled, disabled or changed. No key, account, package or setting of the host is
   changed. No other host is reached.
4. **Requests:** the header's authorization, and no other — these bind every request of the session, the Executor's own
   included (map §7 item 77). **No venue is asked, by the instrument or by hand.**
5. **No result of the `86` dates is set beside a price before their three files are on disk under the SHA-256
   `state.json` records, the rehearsal and G-READ have passed, and the instrument's commit is on `origin`** — `score`
   asserts all of it (`tz83.answer_gate`). **No price, trade or result of a single market is printed** but in `score`'s own
   lines, sums over a date, a strike or the set. This binds the Executor's own reads (map §7 item 118): no file under
   `run/`, `rehearsal/` or `release/`, and none of the forensic store's `tz83-work--run--…`, is printed by any command but
   the instrument's modes and `sha256sum`, `stat`, `wc` and `du`.
6. Nothing is pushed to `main` except the report; no dataset, archive or binary enters git history.

---

## 3. The work, in this order

Every command's output goes to `logs/`, one file per step, and is quoted in the report. **Where the session's permission
classifier refuses a command of a block named B-…**, the Executor prints the block unchanged with one line in Russian —
«Вставьте этот блок целиком в Termius на сервере в Варшаве (под root) и нажмите Enter.» — the Boss runs it verbatim, and
the Executor verifies it through the logs it appends, never from the Boss's account (map §6, destructive actions; §7
items 124, 138 and 144). **On a BLOCK before §3.1**, §9 runs with `I0` in place of `I` and B-RECLAIM-OWN without its
`worktree remove`; after it, the run goes to §3.5 and §9, skipping what needs a PASS it lacks.

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-83a-eq0-quakes /root/tz83a-work/wt origin/main
install -m 0644 /root/tz83a-work/stage/research/tz83a-eq0-quakes.py /root/tz83a-work/wt/research/tz83a-eq0-quakes.py
git -C /root/tz83a-work/wt add research/tz83a-eq0-quakes.py
(cd /root/tz83a-work/wt && sha256sum research/tz83a-eq0-quakes.py research/tz83-eq0-quakes.py research/tz83-shocks.txt research/tz56-k0-favourite.py)
git -C /root/tz83a-work/wt commit -m "TZ-83a: EQ0's gate from the replies TZ-83 kept, its G-READ corrected - research/tz83a-eq0-quakes.py"
git -C /root/tz83a-work/wt diff --numstat origin/main HEAD
git -C /root/tz83a-work/wt push -u origin tz-83a-eq0-quakes; echo "push exit=$?"
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-83a-eq0-quakes
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's four hashes; `--numstat` one line, §0.1's line count and `0`;
`ls-remote` the commit the worktree's `HEAD` names. Where `git push` fails on the URL's credential, push through
`credential.helper=!gh auth git-credential` (map §6, git remote). Then:

```
cd /root/tz83a-work/wt && { gh pr create --base main --head tz-83a-eq0-quakes --fill; echo "pr exit=$?"; } >> ../logs/31-pr.log 2>&1; cat ../logs/31-pr.log
```

The pull request's address and `pr exit=0`. **B-RUN is not run before the push is read on `origin`:** the correction
stands on GitHub before a result is set beside a price.

### 3.2 The directories beside this session

`I scratch "$(dirname "$(cat /root/tz83a-work/scratchpad.path)")"` into `logs/32-scratch.log` — its argument the
session's own directory, one level above the scratchpad — names each UUID directory beside it live or earlier (map §7
items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for the earlier ones, reads their names from that log itself; one paste:

```
cd /root/tz83a-work && date -u >> logs/32-reclaim-scratch.log && P="$(dirname "$(dirname "$(cat scratchpad.path)")")" && mapfile -t D < <(sed -n 's/^\[[^]]*\] \([0-9a-f-]\{36\}\) born .*: earlier$/\1/p' logs/32-scratch.log | sort -u) && echo "earlier: ${#D[@]}" >> logs/32-reclaim-scratch.log && [ "${#D[@]}" -gt 0 ] && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83a-eq0-quakes.py reclaim "${D[@]/#/$P/}" >> logs/32-reclaim-scratch.log 2>&1 && rm -rf "${D[@]/#/$P/}" && for d in "${D[@]}"; do test -e "$P/$d"; echo "$d exit=$?"; done >> logs/32-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block stops at `earlier: 0` and the report says
so.

### 3.3 B-RUN — the kept replies, the files, the reading

One background command, its log read until its last line; the Executor's attempt first, the Boss's where it is refused:

```
cd /root/tz83a-work && { s=0; for m in restore read score score pack pack; do echo "== $m $(date -u +%FT%TZ)"; nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83a-eq0-quakes.py "$m" || { s=1; break; }; done; echo "B-RUN END exit=$s at $m"; } >> logs/33-run.log 2>&1; tail -n 40 logs/33-run.log
```

**`B-RUN END exit=0 at pack`.** Its steps, each gated on the one before it:

- **`restore`** (G-RESTORE) — §1.3's four files into `run/` and `rehearsal/`, each asserted at its bytes and SHA-256.
- **`read`** — the rehearsal's three files from its kept replies, TZ-83's byte for byte (DETERMINISM), and its `25` dates against
  the Architect's figures (G-REHEARSAL: `25` dates, `23` equal or more); then the `86` dates' three files the same way
  (DETERMINISM), and **G-READ** as §1.1 corrects it.
- **`score`**, twice — `tz83.answer_gate`, then the units, the rule's line, and the barred ones, which decide nothing; the
  figures, and **`READING …; …`**; the second run writes the same bytes.
- **`pack`**, twice — the Release's nine assets, their bytes and SHA-256; the second run the same.

### 3.4 B-UPLOAD — the Release, and its proof

One paste, the Executor's attempt first:

```
cd /root/tz83a-work && C=$(git -C wt rev-parse HEAD) && test "$(git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-83a-eq0-quakes | cut -f1)" = "$C" && grep -q "\"commit\": \"$C\"" release-set.json && gh release create tz-83a-eq0-inputs --repo seahomebatumi-ai/btc-5m-twap --target "$C" --title "TZ-83a EQ0, inputs" --notes-file release-notes.md --latest=false >> logs/34-upload.log 2>&1 && gh release upload tz-83a-eq0-inputs --repo seahomebatumi-ai/btc-5m-twap release/tz83-* >> logs/34-upload.log 2>&1; echo "upload exit=$?" >> logs/34-upload.log; date -u >> logs/34-upload.log
```

`upload exit=0`. A failed upload of some assets is answered by `gh release upload … --clobber` of the same files, one
paste, and nothing else; the Release is never deleted. Then, as a background command, `sleep 120 && I verify` into
`logs/34-verify.log` (TZ-56a's `mode_verify`), with no credential: **`G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 …
G-TAG PASS`**.

### 3.5 The closing reads

§0.3's commands again, but its last line, into `logs/35-host.log`; `git -C /root/btc-5m-twap ls-remote origin
'refs/heads/tz-83a*' 'refs/tags/tz-83a*'` into `logs/35-refs.log`.

---

## 4. The gates — TZ-83's, with the one condition corrected

| gate | PASS | read from |
|---|---|---|
| §0 | `ready=1`; the stage's four lines; the three self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-RESTORE** | `G-RESTORE PASS: 4 of 4` | `logs/33-run.log` |
| **DETERMINISM** | `3 of 3` for the rehearsal and `3 of 3` for the run; `score`'s and `pack`'s second runs `unchanged` | the same |
| **G-REHEARSAL** | `25` of `25` dates, `23` equal or more | the same |
| **G-READ**, corrected | `86` of `86` dates, `82` or more with all ten strikes, `0` markets without a trade in which the venue counts a contract | the same |
| **the reading** | TZ-83 §1.4's table — OPEN, CLOSED or UNDECIDABLE, each a valid result | `score`'s lines `over … units:` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `9 of 9` each, the tag at the pack's commit | `logs/34-verify.log` |

---

## 5. The instrument, and what proves it

Appendix A, standard library alone: it loads TZ-83's committed instrument by its SHA-256, gives it this TZ's tree, branch,
tag, number, map revision and an empty list of modes that may ask a venue, and adds `restore`, `again`, `silent`, `read_ok`
and the modes that call them. `score`, `pack`, `verify`, `reclaim`, the audit hook and every formula are the loaded files'
own.

**Its self-test** runs TZ-56a's `67` checks and TZ-83's `33` under this TZ's names, then `13` of its own: no name of TZ-83's
tree left standing in either loaded file; the kept files restored, another refused before a byte is written; a phase made
again from its kept replies, a file at another hash, another set's requests and a reply left over each refused; the
corrected condition; the order of the modes; the venue refused in every mode. **Each of `24` defects put back one at a time
fails it.**

**On a double of the capture host** [the Architect, 2026-12-23: Python 3.12.3, the repository and an `origin` of its own,
the host's `df`, `systemctl` and `gh` stood in]:
**every block of §0 to §9, verbatim from this file**, over the rehearsal's own `25` dates — read again from the venue
that day with TZ-83's instrument, their three files byte for byte TZ-83's, `48fbd0a6…`, `9cca652f…` and `42231c72…` — and
an invented tape of the `86` as large as theirs, `33,713` trades, with the same `25` empty markets on the same dates; only
KEPT's literals and MADE's three of the run stand at the double's own files. TZ-83's own G-READ answers FAIL on it, as on
the host; this one PASS, and the whole run ends `RECLAIM PASS`, `tz83a-work exit=1`. **A tape of its own for each reading**
— OPEN where the invented takers overpay, CLOSED where every strike is reached, UNDECIDABLE where too few trade — **and a
double of its own for each refusal:** every word of `ready=0`; the work tree there already; a second file of the number;
a kept file with one bit changed, nothing written of it; two markets counted and not served; `score` before the read, and
with the instrument's commit not on `origin`; the run killed in the middle and run again; §9 after a BLOCK before the
branch. **Peaks:** `selftest` under `48,000,000` bytes, `read` and
`score` under `45,000,000`, every other mode under `40,000,000`.

---

## 6. Cost

| step | requests | wall clock |
|---|---|---|
| `selftest`, `fingerprint`, `restore` | 0 | seconds |
| `read` | 0 | under 1 min: `1,101` kept replies replayed |
| `score` ×2, `pack` ×2 | 0 | under 4 min each: `24` books over `33,991` trades, less than TZ-83 §6's bound |
| `verify` | 2 API, 9 downloads | under 2 min; the assets under `10,000,000` bytes |

No check reaches `3,600` s of compute, and there is no fail-fast: every input is on the host's disk before the run.

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; four lines, each file at §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `67 of 67`, `33` and `13` checks, `exit 0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-23-c; anchors 6 of 6, 4 re-derived; rows 115: frozen 112 of 112 equal, tracked 2, reported 1` | yes |
| V4 | §0.3, §0.5 | H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | yes |
| V5 | §3.1 | §0.1's four hashes; one file on the branch, its line count and `0`; the pull request opened | yes |
| V6 | B-RUN | `G-RESTORE PASS`, `DETERMINISM PASS` twice, `G-REHEARSAL PASS`, `G-READ PASS`, the second runs `unchanged`, `B-RUN END exit=0 at pack` | yes |
| V7 | `score`'s units | every unit printed, one a date, in order, ten contracts or more in each | read |
| V8 | §3.4 | `upload exit=0`; `9 of 9` twice, `G-TAG PASS` | yes |
| V9 | every mode | `PEAK` under `60,000,000`; `refused by the hook 0` | recorded |
| V10 | §9 | `RECLAIM PASS`; `tz83a-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8. **First in the report, three plain lines for the Boss:** the reading and what follows from it by §1.2;
the seller's orders, contracts, money a contract and in all; his next action. In `## 2. Measurements`: the rehearsal's
lines, `read`'s, and `score`'s every line, whole, the barred under their own heading. In `## 4. Gate`: §4's table filled
from the logs, and **§1.4's row the run took**. Every figure is quoted from a line the instrument printed (map §7 item
82).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

In this order, once §3.4 and §3.5 have ended:

1. **The report's draft**, `CryptoReports/TZ-83a-eq0-quakes-report.md` in the primary checkout, uncommitted, naming by
   SHA-256 every file it cites.
2. **B-RECLAIM** — TZ-56a's `mode_reclaim`, its output in the scratchpad, because a log under the tree is cut at the line
   that copies it (map §7 item 270):

```
S=$(cat /root/tz83a-work/scratchpad.path) && mkdir -p "${S:?}" && date -u >> "$S/9-reclaim.log" && cd /root/tz83a-work && nice -n 19 /root/tz04a-env/venv/bin/python -B wt/research/tz83a-eq0-quakes.py reclaim /root/tz83a-work >> "$S/9-reclaim.log" 2>&1; echo "reclaim exit=$?" >> "$S/9-reclaim.log"; cat "$S/9-reclaim.log"
```

   `RECLAIM PASS` and `reclaim exit=0`: every file the report names by hash and the Release does not hold, and every file
   under `logs/`, copied into `/root/btc-forensics/` as `tz83a-work--<path with / as -->` by exclusive create, its hash
   checked; the worktree asserted to hold no file but its `HEAD`'s, at its upstream's. **Its output is not filtered** (map
   §7 item 119): it is quoted whole in the report.
3. **B-RECLAIM-OWN**, one paste, its output in the scratchpad too and quoted whole in the report:

```
S=$(cat /root/tz83a-work/scratchpad.path) && cd /root && { date -u; git -C /root/btc-5m-twap worktree remove /root/tz83a-work/wt && rm -rf /root/tz83a-work && test -e /root/tz83a-work; echo "tz83a-work exit=$?"; git -C /root/btc-5m-twap worktree list; } >> "$S/9-own.log" 2>&1; cat "$S/9-own.log"
```

   `tz83a-work exit=1`, and the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.
4. **The report**, finished from the logs' forensic copies and B-RECLAIM-OWN's output, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-23 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-22-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-83a-eq0-quakes.md` and `SYSTEM-MAP.md`, read by §0.0, §0.1's script, `number` and `fingerprint`; `CryptoTZ/TZ-83-eq0-quakes.md`, read by the Executor; the files of map §0's `115` rows, read by `fingerprint`; `engine/wx2-bot.py` and `research/tz83-eq0-quakes.py`, looked for by §0.0; that file, `research/tz83-shocks.txt` and `research/tz56-k0-favourite.py`, copied by §0.1 and loaded by their hashes; `research/tz83a-eq0-quakes.py`, new on the branch; the report, new on `main`. **Entry points:** §0.0's read, §0.1's script, the instrument's ten modes, the shell blocks. **Outputs:** the logs and §9's two in the scratchpad; the stage, the worktree, `run/`, `rehearsal/`, `release/` and the state's files; the forensic copies; the branch, its pull request, the Release and the report. **Intersections by path:** item 2 — §0.3's shell reads, named; item 6 — the report alone on `main`. **By content class:** prices, trades and results enter `run/`, `rehearsal/` and the Release — item 5, the Release its named exemption; `score` prints sums over a date, a strike or the set, `read` counts and the sums of dates read already |
| **C2** | origin of every expectation | **Quoted from committed artifacts:** KEPT's four sizes and hashes and MADE's six, `86`, `860`, `33,991`, `25`, `17`, `1,101 = 848 + 253`, `40,824,832` — TZ-83's report, its table and its logs, each literal compared with it by a script; `67` and `33` — its self-tests; the revision, `115`, `112`, `2`, `1` and the anchors — map §0; `31612203008` and `e3975b5d…` — map §6; `EXPECTED`, `23` of `25` and the floors — TZ-83's own. **Computed by code independent of the code under test:** §0.1's table — `hashlib` over the appendix as §0.1's own script extracts it; MADE's three of the rehearsal — the venue's pages read again by the Architect on 2026-12-23, the same SHA-256; the `25` markets in which nothing was traded — his own count over the venue's listings. **The appendix's own:** `13` and `24`, nine assets. **No expectation depends on a quantity this TZ measures:** what the corrected condition will read is known and named in §1.1, and no reading of the `86` is expected |
| **C3** | shape of every diff | `research/tz83a-eq0-quakes.py` and the report — new, each absent at `5ead82f` (`git cat-file -e`, exit `128`): replaced lines none; no committed file is changed |
| **C4** | cost of every check | §6, each over the set's own size: `read` replays every kept reply once, `3` s on the double, and `score`'s `24` books of the set take `12` to `18` s there; `verify` nine downloads; the self-test its fixed worlds; `fingerprint` the `112` files of its rows and the map. **Every mode's peak** in §5, over a tape of the set's size. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived by a script over the assembled file: `115` rows; four kept files and six made; four staged; six modes in B-RUN, four different; nine assets; §0.3's six conditions; §1.4's six rows, §4's seven, §7's ten; `13` checks and `24` defects. **The appendix's lines, bytes and hash** stand in §0.1's table and its script alone: this file was searched for them |
| **C6** | every population | `PEAK` and §5's peaks — each mode's own process; `MemAvailable` and free space — the capture host; `25` and `17` — the `860` markets; a unit — the seller's contracts on one date; the reading — every unit of the `86` dates; the barred lines — the same dates under the term, the strike or the half each names |
| **C7** | every signature and every behaviour | **Read at `5ead82f`:** `research/tz56-k0-favourite.py` — `class Source` (609), `def __init__(self, sink, net=None)`, whose `self.kept = sink.trim() if net is not None else len(sink.lengths())` leaves a kept file as it is, and `assert got_url == url`; `def write_once(path, data)` (296) and `def finish_once(tmp, path)` (308), a second run's bytes the first's; `def mode_fingerprint()` (1286), `def mode_number()` (1324), `def mode_verify()` (1687), `def mode_reclaim(trees)` (1779); `def mode_scratch(own)` (1383), whose `parent = os.path.dirname(own)` is why §3.2 passes the session's own directory. **At `405b419`:** `research/tz83-eq0-quakes.py` — `def read_days(days, src, root)` (358), `if asked and Fr(volume) > 0:` and `silent=not rows`, the defect's two halves; `def compare(book, expected)` (597); `def answer_gate(st)` (662), `assert st.get("rehearse") and st.get("read") and st.get("reread")` and `assert remote == head`; `def mode_score()` (678); `def mode_pack()` (686), its assets `"tz83-%s%s%s"`. **Appendix A, by line:** `restore` (104), the assert before `k0.write_once`; `again` (116), `assert src.i == src.kept`; `silent` (128); `read_ok` (134), `return dates == need and whole >= need - 4 and not unserved`; `mode_read` (157) |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on this TZ's revision; each §6 row by its name; §0, §3's rows and §9's O17; TZ-83 §0.4 and §1.1 to §1.6; contract §1, §2, §4, §5, §8 to §10; CANON hard rules 2, 5, 13, 15 and 16, PART II, PART III and PART VI. **Duties discharged (CANON PART VI's fifth rule):** item 285 — its bound derived from the venue's own count: §1.1; item 270 — `reclaim`'s log beside the tree: §9; item 124 — every paste appends under a `date -u` line. **The Boss's own words** are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A, §0.0's read and §0.1's script — no finding; `bash -n` and `shellcheck` 0.12.0 over every shell block — no finding. **Every mode and every block of §0 to §9, verbatim from this file, on the double** (§5), GitHub's API, its downloads and `gh` stood in; none recorded unrun |

**Not performable in the session that wrote this TZ, and converted into conditions the run evaluates** (CANON hard rule
13): **(1)** that the four kept files stand on the host as TZ-83's report names them — §0.0's `STORE` and G-RESTORE;
**(2)** that the files made of the run's replies come out again byte for byte — DETERMINISM; **(3)** the host's room and
memory — §0.0 and §0.3; **(4)** GitHub's own API, which refuses this session — §4's last row; **(5)** whether the
classifier lets the Executor run a B- block — §3's paste.

---

## Appendix A — `research/tz83a-eq0-quakes.py`, the instrument, byte for byte

```python file=research/tz83a-eq0-quakes.py
#!/usr/bin/env python3
"""TZ-83a - EQ0's gate, made from the replies TZ-83 kept: its dates, its rule, its reading and its decisions are TZ-83's,
whose committed instrument, research/tz83-eq0-quakes.py, is loaded by its SHA-256 and executed as it stands. One term is
corrected, the last of its G-READ: it counted a market in which the venue itself counts no contract as a market the venue
no longer serves whole. Here a market counts against the gate where the venue counts contracts in it and its tapes gave
no trade.

    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-83a
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-83's, then this file's own; no request
    restore         the replies TZ-83 kept, from the forensic store, each file at the SHA-256 its report names
    read            the rehearsal and the 86 dates once more from those replies alone, byte for byte TZ-83's; then G-READ
    score           TZ-83's reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: GitHub's in verify, git against origin, and no other - the venue is not asked. It writes under
/root/tz83a-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held. Exit 1: one
failed, and its message names it.

Written for CryptoTZ/TZ-83a-eq0-quakes.md; the TZ is the specification.
"""

import contextlib
import hashlib
import json
import os
import resource
import shutil
import sys
import time
import types
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz83a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz83a-eq0-quakes.py"
EQ = ("tz83-eq0-quakes.py", "bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888")
WORK = "/root/tz83a-work"


def load():
    """TZ-83's committed instrument, executed from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, EQ[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == EQ[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, EQ[1])
    mod = types.ModuleType("tz83")
    mod.__file__ = path
    sys.modules["tz83"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


q = load()
k0, out, was = q.k0, q.out, q.WORK


def moved(value):
    """A path of TZ-83's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


OWN = {"BRANCH": "tz-83a-eq0-quakes", "TAG": "tz-83a-eq0-inputs", "UA": "btc-5m-twap-tz83a"}
SET = {name: moved(value) for name, value in q.K0_SET.items()}
SET.update(OWN, HEADERS=dict(q.K0_SET["HEADERS"], **{"User-Agent": OWN["UA"]}), MAP_REVISION="2026-12-23-c",
           MAP_ROWS={"frozen": 112, "tracked": 2, "reported": 1}, NUMBER="TZ-83a-",
           OWN_TZ="CryptoTZ/TZ-83a-eq0-quakes.md", NET_MODES=())
for _name in ("WORK", "WT", "RUN", "REH", "REREAD", "ST_ROOT"):
    setattr(q, _name, moved(getattr(q, _name)))
for _name, _value in dict(OWN, PYFILE=PYFILE).items():
    setattr(q, _name, _value)


def settle(names):
    """TZ-56a's instrument, and TZ-83's own table of its names, at `names`."""
    q.K0_SET.update(names)
    for name, value in names.items():
        setattr(k0, name, value)


settle(SET)

# ---- the replies TZ-83 kept, and the files it made of them: the report's own bytes and SHA-256 (TZ-83a section 1.3) --

KEPT = (("run/raw.jsonl.gz", 1640011, "be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c"),
        ("run/raw.jsonl.gz.idx", 6173, "1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40"),
        ("rehearsal/raw.jsonl.gz", 874297, "64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299"),
        ("rehearsal/raw.jsonl.gz.idx", 1758, "1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616"))
MADE = {"rehearsal": ("48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9",
                      "9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f",
                      "42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0"),
        "run": ("48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225",
                "1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02",
                "c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94")}


def restore(kept, store, dest):
    """Each kept file from the forensic store to its place under `dest`, asserted at its bytes and SHA-256 first."""
    for rel, size, sha in kept:
        src, path = os.path.join(store, os.path.basename(was) + "--" + rel.replace("/", "--")), os.path.join(dest, rel)
        with open(src, "rb") as fh:
            data = fh.read()
        assert (len(data), k0.sha256_bytes(data)) == (size, sha), "BLOCKED: G-RESTORE: %s is not TZ-83's" % src
        os.makedirs(os.path.dirname(path), exist_ok=True)
        k0.write_once(path, data)
    return len(kept)


def again(days, root, made):
    """A phase's three files once more from its kept replies alone, every reply used, each at TZ-83's SHA-256."""
    src = k0.Source(k0.Sink(os.path.join(root, q.RAW)))
    got = q.read_days(days, src, root)
    assert src.i == src.kept, "DETERMINISM FAIL: %d of %d kept replies used" % (src.i, src.kept)
    same = sum(got["sha256"][name] == sha for name, sha in zip(q.FILES, made))
    assert same == len(q.FILES), "DETERMINISM FAIL: %d of %d files are TZ-83's" % (same, len(q.FILES))
    out("DETERMINISM PASS: %s: %d of %d files TZ-83's byte for byte, from its %d kept replies" % (
        os.path.basename(root), same, len(q.FILES), src.kept))
    return got


def silent(rows):
    """(the markets without a trade; those among them in which the venue counts a contract). Pure."""
    none = [r for r in rows if not r["trades"]]
    return len(none), sum(Fr(r["volume"]) > 0 for r in none)


def read_ok(dates, whole, unserved, need):
    """G-READ: every date, four at most short of a strike, and no market whose trades the venue counts and does not
    serve. Pure."""
    return dates == need and whole >= need - 4 and not unserved


def restored(st):
    """Nothing is read before the kept files are TZ-83's. Pure."""
    assert st.get("restore"), "BLOCKED: no G-RESTORE PASS recorded"


# ---- modes -----------------------------------------------------------------------------------------------------------


def mode_restore():
    k0.floor_check()
    n = restore(KEPT, k0.FORENSICS, WORK)
    st = k0.load_state()
    st["restore"] = k0.utc(time.time())
    k0.save_state(st)
    out("G-RESTORE PASS: %d of %d files, each at the SHA-256 TZ-83's report names" % (n, len(KEPT)))


def mode_read():
    """The rehearsal against the Architect's figures, then the 86 dates, both from the kept replies; G-READ corrected."""
    k0.floor_check()
    st = k0.load_state()
    restored(st)
    got = again(q.REHEARSAL, q.REH, MADE["rehearsal"])
    shocks = q.the_shocks()
    equal, lines = q.compare(q.book_of(q.REH, {d: q.Odds(shocks, d) for d in q.REHEARSAL}), q.EXPECTED)
    for ln in lines:
        out(ln)
    ok = got["dates"] == len(q.REHEARSAL) and equal >= q.REH_EQUAL
    out("G-REHEARSAL %s: %d of %d dates, %d equal" % ("PASS" if ok else "FAIL", got["dates"], len(q.REHEARSAL), equal))
    assert ok, "BLOCKED: G-REHEARSAL"
    got = again(q.UNREAD, q.RUN, MADE["run"])
    none, unserved = silent(q.jsonl(q.RUN, q.FILES[0]))
    ok = read_ok(got["dates"], got["whole"], unserved, len(q.UNREAD))
    out("G-READ %s: %d of %d dates, %d of them with all ten strikes; %d markets, %d without a trade, %d of these with a "
        "contract by the venue's own count; %d trades, %d in their date" % (
            "PASS" if ok else "FAIL", got["dates"], len(q.UNREAD), got["whole"], got["markets"], none, unserved,
            got["trades"], got["inside"]))
    assert ok and none == got["silent"], "BLOCKED: G-READ"
    now = k0.utc(time.time())
    st.update(rehearse={"at": now, "equal": equal}, read=dict(got, at=now), reread=now)
    k0.save_state(st)


# ---- the self-test ---------------------------------------------------------------------------------------------------


@contextlib.contextmanager
def as_tz83():
    """TZ-83's own number and asking modes, for its self-test alone, which asserts them; this TZ's again after."""
    names = ("NUMBER", "NET_MODES")
    settle({"NUMBER": "TZ-83-", "NET_MODES": q.NET_MODES})
    try:
        yield
    finally:
        settle({name: SET[name] for name in names})


def mode_selftest():
    with as_tz83():
        q.mode_selftest()
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args):
        try:
            fn(*args)
        except (AssertionError, k0.GuardError, OSError) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-83's nowhere
    left = [(m.__name__, name) for m in (q, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"], k0.NET_MODES) == (
        "TZ-83a-", "CryptoTZ/TZ-83a-eq0-quakes.md", q.TAG, q.BRANCH, "btc-5m-twap-tz83a", "btc-5m-twap-tz83a", ()) and
       (q.TAG, q.BRANCH, q.PYFILE) == ("tz-83a-eq0-inputs", "tz-83a-eq0-quakes", PYFILE),
       "a name of TZ-83's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7] and
       (q.RUN, q.REH, k0.STATE, k0.RELEASE_SET) == tuple(WORK + x for x in (
           "/run", "/rehearsal", "/state.json", "/release-set.json")), "a path of the tree moved, and no other")
    # the kept replies
    ok([rel for rel, _n, _s in KEPT] == ["%s/%s%s" % (d, q.RAW, x) for d in ("run", "rehearsal") for x in ("", ".idx")] and
       sorted(MADE) == ["rehearsal", "run"] and all(len(v) == len(q.FILES) for v in MADE.values()) and
       len({s for _r, _n, s in KEPT} | set(sum(MADE.values(), ()))) == 10 and
       all(k0.TOKEN.fullmatch(s) and len(s) == 64 for s in [s for _r, _n, s in KEPT] + list(sum(MADE.values(), ()))),
       "four kept files and six made, each at a SHA-256 of its own")
    root = q.ST_ROOT
    store, dest = root + "/store", root + "/dest"
    os.makedirs(store)
    kept = []
    for rel, src in (("run/raw.jsonl.gz", "/raw"), ("run/raw.jsonl.gz.idx", "/raw.idx")):
        shutil.copyfile(root + src, store + "/tz83-work--" + rel.replace("/", "--"))
        kept.append((rel, os.path.getsize(root + src), k0.sha256_file(root + src)))
    ok(restore(kept, store, dest) == 2 and [k0.sha256_file(dest + "/" + r) for r, _n, _s in kept] == [k[2] for k in kept] and
       restore(kept, store, dest) == 2, "the kept files restored, and once more the same")
    ok(all("is not TZ-83's" in says(restore, [x], store, root + "/other") for x in (
        (kept[0][0], kept[0][1], "0" * 64), (kept[0][0], kept[0][1] + 1, kept[0][2]))) and
       not os.path.exists(root + "/other") and "No such file" in says(restore, [("run/none", 1, "0" * 64)], store, dest),
       "another file refused before a byte of it is written")
    made = tuple(k0.sha256_file(root + "/one/" + x) for x in q.FILES)
    got = again(q.ST_DAYS, dest + "/run", made)
    ok(got["silent"] == 15 and got["markets"] == 19, "a phase again from its kept replies")
    ok("2 of 3 files" in says(again, q.ST_DAYS, dest + "/run", made[:2] + ("0" * 64,)) and
       "is " in says(again, q.ST_DAYS[1:], dest + "/run", made), "a file that is not TZ-83's; another set's requests")
    sink = k0.Sink(dest + "/run/" + q.RAW)
    used = len(sink.lengths())
    sink.append(used, "https://api.elections.kalshi.com/more", b"{}")
    ok("%d of %d kept replies used" % (used, used + 1) in says(again, q.ST_DAYS, dest + "/run", made), "a reply left over")
    # the corrected condition
    rows = list(q.jsonl(root + "/one", q.FILES[0]))
    ok(silent(rows) == (15, 15) and silent([dict(r, volume="0.00") if not r["trades"] else r for r in rows]) == (15, 0) and
       silent([{"trades": 0, "volume": "0"}, {"trades": 0, "volume": "0.01"}, {"trades": 3, "volume": "9"}]) == (2, 1),
       "a market the venue counts nothing in is whole; one whose contracts it counts and does not serve is not")
    ok([read_ok(*x) for x in ((86, 86, 0, 86), (86, 82, 0, 86), (86, 81, 0, 86), (85, 85, 0, 86), (86, 86, 1, 86))] == [
        True, True, False, False, False], "G-READ's three conditions")
    # the order of the modes, and what the hook lets through
    ok("no G-RESTORE PASS" in says(restored, {}) and not says(restored, {"restore": 1}) and
       "a PASS before the score" in says(q.answer_gate, {"restore": 1}), "nothing before the pass it needs")
    ok(not any(k0.policy(mode, "urllib.Request", (q.KALSHI,)) is None for mode in (
        "restore", "read", "score", "pack", "probe", "rehearse", "verify")) and
       k0.policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None, "the venue asked by no mode")
    held = k0.FORENSICS + "/tz83-work--run--raw.jsonl.gz"
    ok(k0.policy("restore", "open", (held, "rb", 0)) is None and k0.policy("restore", "open", (held, "wb", 0)) and
       k0.policy("read", "open", ("/root/tz83-work/run/x", "w", 0)) and
       k0.policy("read", "open", ("/var/lib/wx1-paper/state.json", "r", 0)),
       "the forensic store read and never written, TZ-83's tree and the paper run's record left alone")
    shutil.rmtree(root)
    out("SELFTEST PASS: %d checks of TZ-83a's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
             "selftest": mode_selftest, "restore": mode_restore, "read": mode_read, "score": q.mode_score,
             "pack": q.mode_pack, "verify": k0.mode_verify, "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0.MODE[0], rc = mode, 1
    try:
        if mode in ("restore", "read", "score", "pack"):
            rec = {"mode": mode, "at": k0.utc(time.time()), "file": k0.sha256_file(os.path.join(HERE, PYFILE))}
            with open(k0.LEDGER, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
```
