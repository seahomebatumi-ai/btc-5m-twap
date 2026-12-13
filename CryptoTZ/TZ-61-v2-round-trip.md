# TZ-61 — Polymarket Protocol V2: one order's round trip from the live host in Sofia, at no cost — the bot's account, its session key and the venue's client at its pinned version, through L1's own order path, on a V2 market and, where one qualifies, a V2 negative-risk market

**Canonical filename:** `TZ-61-v2-round-trip.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** An authenticated order path with money in the wallet, on two hosts, and a
selection fixed before its data.

**Required System Map revision:** `2026-12-08-b`, which ships with this TZ: the Boss uploads `SYSTEM-MAP.md` and this
file in one upload onto `main` at `bf9fe7a`, PR #68's merge, which carries revision `2026-12-08-a`. The revision moves
no row and no anchor (CANON hard rule 17).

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
notes on `engine/l1-bot.py` and `deploy/systemd/l1-bot.service`; §1; §3, the code table's rows of `engine/l1-bot.py` and
`research/tz72-km1-v3.py`, the units — `l1-bot.service` — and the trees on the host, the Executor's access to the live
host and L1's trees there among them; §5, its rows Phase 4 and K0, and "What has been read", its row of Polymarket's
markets outside the reward book; §6, its rows — each by its name, less the date and source that end some names — host;
host identity, for TZ host gates; language; git remote; egress; venue edge — the User-Agent; venue geoblock; live host;
live host identity, for TZ host gates; live host — the venue's geoblock; live host — the venue's CLOB from Sofia; disk;
disk floors and caps, as each code reads them; headroom — measured on total free space, and conditional; the consumer;
CLOB order book, REST; venue constants; taker delay, crypto; memory; process supervision; sandbox limit — network;
sandbox limit — destructive actions; and harness — background output; §7 items 77, 82, 84, 91, 95, 118, 119, 124, 131,
137, 138, 144, 150, 156, 167, 174, 175, 180, 181, 183, 185, 186, 189 to 193, 219, 228, 234, 237, 240, 241, 246, 247 and
248; §9, the rows O4, O7 and O15.

**Host gates:** §0.3 — the capture host, for its interpreter, `gh`, the forensic store and the Executor's access to the
live host; §0.6 — the live host, LH1 to LH5 and `host before`'s twenty-four conditions, before any request of the
session key. It reads nothing of any capture but §0.3's counts.

**Written authorization (contract §10).** From the live host, over IPv4 alone, by this TZ's instrument's mode `rt`
alone, through `engine/l1-bot.py`'s own functions: the geoblock read; the venue's client created for the session key and
the bot's Deposit Wallet — the relayer's read that the wallet is deployed and the CLOB's derivation of the key's API
credentials; the account's reads — closed-only mode, the CLOB's view of the wallet's cash and of a V2 position's balance
(`/balance-allowance/update` and `/balance-allowance`), the wallet's open orders by the key, the key's trades in the
markets chosen; the wallet's reads on chain by `eth_call` through the client's RPC; gamma's one listing page and at most
twenty books of the CLOB; **at most two orders resting — each a post-only buy at the lowest price of its market's tick,
of its market's minimum size, at most 20 shares, on the token its book qualified or, where the venue reads that one
crossing the book, on the market's other token, as L1's `prove_order` places it — each cancelled by its id, and
`cancel_all` of the key once, at the end.** **Nothing is submitted to the relayer**; no approval, authorization,
revocation, withdrawal, transfer or deposit is made by any code of this run; no Telegram request and no websocket. From
the capture host: `git` and `gh` as §3 names them, and `ssh` and `scp` to the live host through its alias `live-host`
alone.

**Money.** Each order rests at the lowest price of its tick, below every bid its book showed, and is cancelled within
seconds of its placement; a fill would cost at most the order's reserve, `0.20` pUSD — 20 shares at `0.01` — `0.40` for
both, and reads FAIL (§4).

**Before EXECUTE:** nothing is needed from the Boss.

**When:** begun at any hour; about 40 minutes, the round trips about two. **B-LIVE waits out, in its own text, the
venue's maintenance windows announced for this month** (map §7 item 248): 2026-12-14 06:00 to 08:00 UTC, NEX's launch,
and its five minutes close-only after; 2026-12-18 and 2026-12-29, 15:00 to 16:00 UTC — each with margins, 05:50 to 08:30
and 14:50 to 16:15 UTC.

**What this TZ is.** K0's third look read **EARN on Polymarket** (TZ-60), and the live step there begins with an
order path no order of ours has taken: since 2026-12-01 every new crypto, finance, commodities and weather market is a
**Protocol V2** market, signed under domain version `"3"` for the V2 exchange, its positions V2's position IDs — and no
V2 order of the bot's account has ever been placed (map §7 items 186 and 248). **This TZ places one, at no cost:** from
the live host in Sofia, through the venue's client at its pinned version `0.20.0` and **L1's own order path** —
`engine/l1-bot.py`'s `round_trip`, loaded from the file map §0 freezes, by its SHA-256 — on the V2 market of largest
volume whose book qualifies, and on the first V2 negative-risk market likewise: a post-only buy at the lowest price of
the market's tick, seen in the wallet's open orders, cancelled by its id, seen gone, no fill, the wallet's pUSD
unchanged, and the V2 position's balance read before and after. It proves the path a Polymarket unit will inherit
before PM0 fixes the unit's rule (map §9 O4). **It writes one file, its record, on the live host, and changes nothing
there:** L1's unit stays stopped, its stop record untouched. No new server, no money moved.

---

## 0. Gates

### 0.0 The work tree, first

After contract §1 steps 1 and 2, and before anything else:

```
mkdir /root/tz61-work /root/tz61-work/logs; echo "exit=$?"
```

`exit=0` proves neither existed; anything else is BLOCKED. **From here every command's output goes to
`/root/tz61-work/logs/`, one file per step, §0's included**, and nothing to the session's scratchpad; the one exception
is B-RECLAIM-OWN, §9.

### 0.1 The instrument, staged beside the file it loads

Extract Appendix A from this TZ as the primary checkout carries it after contract §1's pull, and copy L1's committed
unit code from the same checkout into the same root, `engine/` beside `research/`, with this script, verbatim, its one
argument the destination, into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz61-work/stage <<'EOF'
import hashlib, os, sys
SRC = "/root/btc-5m-twap/CryptoTZ/TZ-61-v2-round-trip.md"
L1 = "/root/btc-5m-twap/engine/l1-bot.py"
DEST = sys.argv[1]
WANT = {
    "research/tz61-v2-round-trip.py": "cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f",
    "engine/l1-bot.py": "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214",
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
assert sorted(found) == ["research/tz61-v2-round-trip.py"], sorted(found)
with open(L1, "rb") as fh:
    found["engine/l1-bot.py"] = fh.read()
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
| `research/tz61-v2-round-trip.py` | 1,670 | 91,355 | `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f` |
| `engine/l1-bot.py` | 3,656 | 188,968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` |

The staged instrument runs §0.2's `fingerprint` and §0.5's `number` and `refs`, written **`I0`**: `nice -n 19
/root/tz04a-env/venv/bin/python -B /root/tz61-work/stage/research/tz61-v2-round-trip.py`, run from `/root/tz61-work` —
every mode asserts that its current directory is the work tree (`main`). It needs the standard library alone; its
`selftest` and `rt` load `engine/l1-bot.py` from the same root, from the bytes whose SHA-256 they assert (`load_l1`),
and `host` asserts that hash of the stage's copy and of L1's installed one: **a file at any other hash is BLOCKED before
it runs.** **Its self-test runs first, before any other mode** (map §7 item 240): `I0 selftest` into
`logs/01-selftest.log`, **`SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`**; anything else is BLOCKED.

### 0.2 Fingerprint

`I0 fingerprint`, into `logs/02-fingerprint.log`, performs contract §1 steps 3 and 4 against `SYSTEM-MAP.md` and the
files of its §0 table in the primary checkout `/root/btc-5m-twap`: revision `2026-12-08-b`; the six anchors, `A2`,
`A4`, `A5` and `A6` re-derived as the first 12 hex characters of their files' SHA-256; the table's **94** rows each
printed in lines, bytes and SHA-256 — **91** `frozen` rows asserted equal to the map, `engine/l1-bot.py` and
`deploy/systemd/l1-bot.service` among them, **2** `tracked`, **1** `reported`; and the map's own lines, bytes and
SHA-256. It prints `FINGERPRINT PASS: revision 2026-12-08-b; anchors 6 of 6, 4 re-derived; rows 94: frozen 91 of 91
equal, tracked 2, reported 1` or stops at the first mismatch, which is BLOCKED.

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
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p MainPID -p NRestarts -p ActiveState -p UnitFileState -p ActiveEnterTimestamp -p Result
systemctl is-enabled telemetry-watch.service; echo "exit=$?"
du -sb /var/lib/btc-recorder /root/btc-forensics
find /root/btc-forensics -type f | wc -l
gh auth status 2>&1 | grep -c 'Logged in'
test -e /root/.ssh/live-host; echo "live-host key exit=$?"
ssh -G live-host | grep -E '^(user|batchmode|stricthostkeychecking) '
git worktree list
echo "$S"; ls -la "$(dirname "$(dirname "$S")")"
```

- **H1** — `find` prints exactly one path.
- **H2** — `df` names source `/dev/vda2` and size `31612203008`; `grep -c` prints at least `1`. With H1 this is map §6's
  host identity.
- **H3** — the interpreter prints `3.12.` (map §6, language).
- **H4** — `gh auth status` counts at least `1` login: the pull request's route (map §6, git remote).
- **H5** — the Executor's key to the live host present, `live-host key exit=0`, and `ssh -G live-host` prints `user
  root`: the alias alone carries the live host's address, which no file of the repository and no log holds (map §3, the
  trees on the host; §7 item 180).
- **Memory gate** — `MemAvailable` at least `119,900,000` bytes (§0.4) at the first read above or, where it is below, at
  one of four more reads 60 s apart, the last deciding, run as a background command of the session (map §7 items 137 and
  228) and appended to the same log:

```
for k in 1 2 3 4; do sleep 60; m=$(( $(awk '/^MemAvailable:/ {print $2}' /proc/meminfo) * 1024 )); echo "MemAvailable read $((k + 1)) $(date -u +%T): $m"; [ "$m" -ge 119900000 ] && break; done >> /root/tz61-work/logs/03-host-gate.log
```

- **Disk gate** — `avail` at least `4,461,691,000` bytes (§0.4).

Any of these seven failing is BLOCKED. **The rest is printed and carries no threshold:** the five units — the
recorder, which captures nothing since 2026-11-30 and retires at TZ-70, the reward book and its archive's timer, both
stopped since 2026-12-08, the advisor and the liquidation guard (map §3, the units; §7 item 247); `telemetry-watch`'s
state, on which map §6's headroom is conditional; the recorder's store and the forensic store beside `df`; **free space
over the recorder's floor** — `avail` − `2,000,000,000` — the margin every TZ that touches the host prints since the
reward book's stop (map §7 items 175 and 246 (4)); the worktrees; and the listing of the directory that holds the
session's own, whose UUID directories `I scratch` names live or earlier (§3.3).

### 0.4 Resource floors, in exact bytes

**Capture host, memory.** `MemAvailable` at least **`119,900,000`** bytes: twice `PEAK_BOUND`, `50,000,000`, at the
host's ratio TZ-37 measured, `1.199` — `2 × ⌈50,000,000 × 1.199⌉ = 119,900,000` (map §6 memory; §7 items 131 and 156).
`PEAK_BOUND` bounds every peak this file's capture-host modes reached in the Architect's runs under Python 3.12.3 on
2026-12-13 — `selftest` `46,571,520` and `47,026,176` under 3.13.18, `fingerprint` `30,969,856`, `number` `28,319,744`,
`refs` `28,258,304`, `scratch` `28,372,992`, `reclaim` `28,307,456` — and the host's last measured peaks of the capture
modes this file takes from TZ-72's, `20,578,304` to `22,380,544` (TZ-72's report). Map §6 records the host:
`1,002,127,360` bytes in all, one processor, `MemAvailable` from `136,404,992` to `562,360,320` across the TZs' reads.

**Capture host, disk** (map §6, disk). `/dev/vda2` free at least **`4,361,691,000`** bytes while `reclaim` copies
(`DISK_FLOOR`, asserted before each copy) and at least **`4,461,691,000`** at §0.3 (`DISK_GATE`). **The floor:** the
recorder's, `2,000,000,000` free, below which it stops itself, not restarted (map §2.3, §6 disk floors), and one day of
the fastest drain map §6 records on this host, the consumer's `2,361,691,000` bytes a day — TZ-60's floor, the reward
book's `STREAM_FLOOR` binding nothing since its stop (map §7 item 246 (4)). **The gate:** the floor and this run's
bound, `100,000,000` — the stage, `271,149` bytes; the worktree's checkout, about `27,300,000`, `main`'s `27,197,555`
bytes at `bf9fe7a` and the instrument; the logs, under `1,000,000`; §9's forensic copies of the stage and the logs,
under `1,300,000`. TZ-60 read `8,439,894,016` bytes free at its close (map §7 item 247 (5)).

**Live host.** `MemAvailable` at least **`274,917,678`** bytes and `/` available at least **`2,447,483,648`** —
`engine/l1-bot.py`'s `MEM_FLOOR` and `DISK_FLOOR`, TZ-52's client floor and the journal's kept room with its work,
asserted by `host` and again by `rt` through L1's own `floors()` before the client loads; the self-test asserts the
instrument's literals equal to L1's. Map §6 records the live host: `1,944,465,408` bytes in all, `MemAvailable`
`1,455,759,360` to `1,513,070,592` across TZ-49's and TZ-50's reads, `/` `16,987,521,024` available; nothing of this
project runs there since L1's stop (map §3, the units).

### 0.5 Refs and the number

`I0 number`, into `logs/05-number.log`: **NUMBER** — `CryptoTZ/` on `origin/main` holds
`CryptoTZ/TZ-61-v2-round-trip.md` and no other file whose name begins with `TZ-61-`, and `CryptoReports/` none (CANON
hard rule 2); `FAIL` is BLOCKED. Then `I0 refs`, into `logs/05-refs.log`: `origin`'s refs by kind — map §1 read `380`
lines on 2026-12-08 — and **BLOCKED** where `refs/heads/tz-61-v2-round-trip` already exists.

### 0.6 The live host — staged, and its gate

**B-LIVE-0**, one paste, the Executor's attempt first and, refused, the Boss's (§3's rule): the live host's work tree
made, the stage copied into it by `scp` through the alias, its two files' SHA-256 printed there, the instrument's
self-test run there before its first use (map §7 item 240), then **`host before`** — both under `/usr/bin/python3 -I -B`
and `LC_ALL=C` (map §7 item 185):

```
cd /root/tz61-work && date -u >> logs/06-live.log && ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'locale; test -e /root/tz61-work; echo "live tz61-work before exit=$?"' >> logs/06-live.log 2>&1 && ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'mkdir /root/tz61-work /root/tz61-work/stage' >> logs/06-live.log 2>&1 && scp -o BatchMode=yes -o ConnectTimeout=30 -r -p stage/research stage/engine live-host:/root/tz61-work/stage/ >> logs/06-live.log 2>&1 && ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'cd /root/tz61-work && sha256sum stage/research/tz61-v2-round-trip.py stage/engine/l1-bot.py && LC_ALL=C /usr/bin/python3 -I -B stage/research/tz61-v2-round-trip.py selftest && LC_ALL=C /usr/bin/python3 -I -B stage/research/tz61-v2-round-trip.py host before' >> logs/06-live.log 2>&1; echo "B-LIVE-0 exit=$?" >> logs/06-live.log; tail -n 6 logs/06-live.log
```

- **G-LIVE-STAGE** — `live tz61-work before exit=1`; `sha256sum` prints §0.1's two hashes; the self-test prints
  `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`.
- **LIVE HOST GATE** — `host before` prints LH1 to LH5 each `PASS` — the name's first label `vs-2348`, Ubuntu 24.04,
  Python 3.12, neither `/var/lib/btc-recorder` nor `/root/btc-5m-twap`, the pinned host key
  `SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw` among its own (map §6, live host identity; §7 item 180) — and
  **`HOST before PASS: 24 of 24`**, `B-LIVE-0 exit=0`: L1's fourteen paths as `path_expect("before")` reads them — its
  credentials `0600` and their directory `0700`, the session key `67` bytes, its account record, **the stop record
  standing**, **no record of this TZ yet**, its client's tree, its code's directory `0700` and its code `0600`, **no
  `/tmp/l1-bot-selftest/`** (map §7 item 193) and this work tree; **L1's unit installed, enabled and not running**,
  `MainPID` `0` (map §3, the units); its unit file, its installed code and the stage's copy each at map §0's SHA-256;
  **the Executor's key among root's authorized keys** — any other printed for the audit and not gated (§1.6); the sshd
  drop-in TZ-49 installed, `94fff8f1…`, root by key alone (map §7 item 183); the client `polymarket_client-0.20.0` and
  no other in `/root/l1-env`; §0.4's live floors; the clock NTP-synchronized.

Any of them failing is BLOCKED, and §9's B-LIVE-CLEAN removes the live host's tree where B-LIVE-0 made it; **where it
read `live tz61-work before exit=0`, the tree is not this TZ's: B-LIVE-CLEAN is not run, and the report names the tree
for the next TZ.** The live host's `locale` is printed once (map §7 item 185).

---

## 1. Why this TZ exists, and what it decides

### 1.1 The state

K0 read **EARN on Polymarket** over three looks, one sequence of 15,000 members (TZ-60; map §7 item 247), and map §9 O4
fixed the live step's order: this TZ, then PM0 — the bot's rule explored on the three looks' published members and gated
on days from 2026-12-01 no one has read — then the unit, from the live host in Sofia, where the bot's wallet, its key
and its client stand, until a bot's earning allows the Stockholm host a larger plan (map §7 items 234, 237 and 241).
**The account stands as L1 left it** (map §3; §6, live host): the bot's Deposit Wallet, its session key authorized to
2027-05-19, scope `CLOB` — it trades and cannot withdraw — its pUSD allowances to the three exchanges the maximum the
venue set and its position approvals given (TZ-53's G-READY, map §7 item 190); L1's unit stopped on its loss limit since
2026-11-22, its stop record standing; six positions in the wallet (map §7 item 247 (7)). **The venue since:** every new
crypto, finance, commodities and weather market is V2 since 2026-12-01 19:00 UTC, major sports' future games since
2026-12-02, existing CTF markets stay CTF (map §6, venue constants); a V2 order is signed under domain version `"3"` for
the V2 exchange `0xe3333700cA9d93003F00f0F71f8515005F6c00Aa`, a V2 position's balance read as `CONDITIONAL-V2`; and the
venue's client changed through `0.21.0` without a change to its order path (map §7 item 248). **From 2026-12-14** the
venue matches on NEX, its new engine, its CLOB's routes, payloads and responses kept; that day's changes to the CLOB's
reads touch none this path makes — its open orders are read at `/data/wallet-open-orders` by the key and its fills from
`/data/trades` by market — and from 2026-12-29 only a maximum pUSD allowance is accepted, the one the bot's wallet holds
(map §7 item 248; CANON PART IV). **No V2 order of ours has been placed**: TZ-53's prove proved CTF and negative-risk
markets alone, and L1's unit quotes a kind only once its prove's round trip on it read PASS (map §7 item 186; CANON PART
IV).

### 1.2 L1's own order path, loaded by its hash — decided

The round trip is `engine/l1-bot.py`'s **`round_trip`** (its lines 2198 to 2226) over its `prove_order`, `wait_seen` and
`seen_reading`, through its **`Venue`** — `place`, a post-only GTC order by `create_limit_order` and `post_order`;
`open_orders`, the wallet's open orders read by the key, never a read by id (map §7 item 192); `cancel` by id;
`cancel_all`; `fills_of`; `balance_of`, `CONDITIONAL-V2` for kind `v` — its **`Chain`**, its **`account_reads`**, its
**`geo_read`**, its **`client()`**, which asserts the pinned version and the client's exchanges, and its
**`load_session_key`** and **`load_account`**. The instrument loads the file from beside itself, asserts its bytes at
map §0's row, and sets its mode to `prove`, whose policy — IPv4 alone, its hosts, writes under `/var/lib/l1-bot` — is
the one TZ-53's prove ran under; its own hook narrows that to §2. **So the V2 kind is proved by the code a Polymarket
unit inherits**, and nothing of the order path is written again. **Rejected:** a round trip written anew in this file —
a second implementation of a path measured on the venue (CANON PART III, code standard); and L1's `prove` mode itself,
which needs the reward book's selection and the Boss's «Стоп».

### 1.3 Two kinds, V2 and V2 negative-risk — decided

**`v`** — a V2 market that is not negative-risk; **`v-nr`** — a V2 negative-risk market. The client signs both alike —
any position ID whose reserved bits are zero routes to the V2 exchange, negative-risk or not (map §7 item 248) — but a
unit will meet both, `16` of the `100` largest V2 markets ending two days on being negative-risk: one order more, at no
cost, spares a later TZ. **`v` decides:** without it no order is sent. `v-nr` is read where a market of its kind
qualifies, and `not read` otherwise.

### 1.4 The selection — fixed before its data

`rt` reads **one page** of gamma's keyset listing — `GET /markets/keyset?limit=100&closed=false&version=v2&end_date_min=
<the read's instant plus 172,800 s>&order=volumeNum&ascending=false` (`listing_path`) — and walks it in its order. **A
market qualifies by its document** (`doc_kind`): `version` `v2`; `active`, `acceptingOrders`, `enableOrderBook` and
`tradingEligible` true and `closed` false; **no game's market** — no `secondsDelay` and no `gameStartTime`, because an
order delay and a live price would confound the path this TZ proves; `negRisk` a boolean, deciding the kind; two
`positionIds`, each V2's by L1's own `kind_of`, equal to its `clobTokenIds`; its tick `0.01` or `0.001`; its minimum
size from 1 to 20 shares, the range in which `prove_order` takes it; its end two days on at least; a condition id and a
slug. **Of the first qualifying market of a kind not yet chosen**, its first position's book is read and then its
second's (`book_facts`, `book_verdict`; the reply puts the worst price first, map §6, CLOB order book, REST), and the
first that qualifies is the order's token: **a V2 book of the document's negative risk, its tick `0.01` or `0.001`, its
minimum size from 1 to 20 shares, a best bid of `0.05` at least, and no ask at or below the tick** — so that a post-only
buy at the lowest tick stands far below every bid shown and crosses nothing; a post-only order that would match is
rejected, not executed (map §6, taker delay, crypto). A market whose two books fail is passed over; **at most ten books
a kind**, five markets; the walk ends once both kinds are chosen. The order is L1's `prove_order`'s: a buy at the book's
tick, of the book's minimum size, on the chosen token — on the market's other token only where the venue reads the first
crossing the book. **Measured by the Architect on 2026-12-08** (map §7 item 248): on the live listing the rule chose a
V2 market and a V2 negative-risk market in four requests; a game's market stood first by volume.

### 1.5 The venue's refusal — what the run does

**This run rests on one venue behaviour no TZ has measured: an order of the session key on a V2 market.** Where the
venue refuses the `v` order for any reason but crossing the book, the round trip records the venue's words — L1's
`said`, every hexadecimal string of six digits or more after `0x`, every bare key and every UUID masked — G-RT-V reads
FAIL and **no other order is sent**: `v-nr` is not tried (map §7 item 191). Every exit of `rt` ends in `cancel_all` of
the key and a read of the wallet's open orders, and writes the record.

### 1.6 What is kept and printed

**The record, `/var/lib/l1-bot/tz61-rt.json`**, by exclusive create, `0600` — a second run is BLOCKED by its presence —
holds every gate's reading, L1's account facts as `ready_lines` prints them (amounts, no address), the listing's
status, bytes and SHA-256, each market considered with its slug, kind and verdict, each book read with its status,
bytes and verdict, the chosen markets with their slugs, gamma ids, condition ids cut to ten characters and position IDs
to twelve digits, each round trip as `round_trip` returns it, the V2 balances, the last `cancel_all` and the open orders
after it. **No price, size or outcome of a market is kept or printed but this run's own order's**, no address, no order
id and no full condition id: `rt` asserts the record holds no `0x` string of forty hexadecimal digits or more before it
writes it. **The markets this TZ trades on are excluded from PM0's set by name**, as are the two the Architect's dry run
chose (map §5). **Root's authorized keys** are printed by `host`: the Executor's must be among them; a key not his is
named for the audit and not gated, the round trip costing nothing either way.

### 1.7 The outcomes, fixed before the run

- **G-RT61 PASS** — the V2 path is proved through L1's code: PM0's exploration is next (map §9 O4, step 3), and a
  Polymarket unit may trade `v` — and `v-nr` where G-RT-VNR read PASS — once its own prove repeats the round trip.
- **G-RT-V FAIL on the venue's refusal** — its words decide the next TZ before any unit: the client's version, or the
  order's form.
- **G-RT-V FAIL on a read** — an order placed and not seen, not cancelled or not seen gone — the next TZ fixes the read
  path; the record names which.
- **G-RT-VNR FAIL alone** — a unit trades no V2 negative-risk market until a TZ proves it.
- **G-READY FAIL** — the account is not as L1 left it: the record names the check, and the Boss's step, if any — pUSD
  short of `0.20` on the bot's wallet, say — comes in the verdict.

**PM0's exploration waits on none of them:** it reads markets already read, publishes nothing and places nothing.

### 1.8 What runs

**On the capture host:** `fingerprint`, `number`, `refs`, `selftest`, `scratch` and `reclaim`. **On the live host:**
`host before`, `selftest`, `rt` and `host after`. **Not run, and not in this file:** L1's `serve`, `prove`, `ready`,
`clear-stop`, `status` and `unit`; no unit is started, stopped or changed. **No mode asks the Boss anything** (map §7
item 189).

---

## 2. Scope

**Repository paths this TZ may write, and no others:**

1. `research/tz61-v2-round-trip.py` — new, byte for byte Appendix A's, on branch `tz-61-v2-round-trip`, then a pull
   request. Not merged by the Executor.
2. `CryptoReports/TZ-61-v2-round-trip-report.md` — straight to `main`, in one commit. **The one path pushed to `main`.**

**Remote objects it creates:** the branch and its pull request; on the venue, at most two orders, each cancelled.

**Host paths it may write:** on the capture host `/root/tz61-work/**`; `/root/btc-forensics/`, by exclusive create only
(§9); in the primary checkout `/root/btc-5m-twap`, its `.git` for the branch and the worktree, and its `CryptoReports/`
for the report. **On the live host:** `/root/tz61-work/**`, removed by §9; **`/var/lib/l1-bot/tz61-rt.json`**, by `rt`
alone, by exclusive create, kept as L1's record. **Removed, under §9 alone:** `/root/tz61-work/` on both hosts with the
worktree, and the directories `I scratch` names earlier.

**Prohibited, each absolutely:**

1. No committed file is modified; every `frozen` row of map §0 is byte-identical at run end.
2. **Nothing under a capture's or another unit's own tree is opened, listed or written by the instrument** — the four
   captures' stores, both archives' state, the advisor's, the liquidation guard's and the Kalshi units' trees and
   credentials (`PROTECTED`), its hook refusing each. **Of L1's trees on the live host:** `host` reads paths' kinds,
   modes, owners and sizes, the names in `/var/lib/l1-bot`, the names of the distributions in its client's
   `site-packages`, and the SHA-256 of L1's code and unit file — never another file's content; `rt` opens the session
   key — **the one credential opened**, never in another mode, never written, its directory never listed — and L1's
   account record, and writes its own record alone. **The stop record is never opened for writing, moved or removed**;
   L1's `relayer-key`, `telegram-token` and `chat-id` are never opened. **Named exemptions, shell reads alone:** §0.3's
   `df`, `find`, `grep -c` and `du -sb`; B-LIVE's `scp` of this TZ's own record and B-LIVE-CLEAN's `test -e` of it; and
   §9's `test -e`.
3. **No unit is signalled, started, stopped, enabled, disabled or changed** on either host (map §6, process
   supervision). `systemctl show` and `is-enabled` are this TZ's reads of a unit.
4. `/root/tz04a-env/`, `/root/tz01-env/`, `/root/l1-env/`, `/root/l1-bot-svc/` and every tree of map §3 are not
   modified; `/root/btc-forensics/` only by §9's exclusive create.
5. **Requests:** from the live host by `rt` alone, as the header's written authorization names them, to
   `polymarket.com`, `clob.polymarket.com`, `gamma-api.polymarket.com`, `relayer-v2.polymarket.com` and
   `polygon.drpc.org` — every lookup in `AF_INET`, every connection to an IPv4 address its lookup gave, both hooks
   refusing any other host (map §7 item 181); every request carries `User-Agent: btc-5m-twap-l1`, L1's own, set by its
   `client()` and its `Net` (map §6, venue edge); and from the capture host — which holds no trading credential and
   whose address the venue reads blocked (map §6, egress and venue geoblock) — `git` against `origin`, `gh` for the
   pull request, git's credential and §0.3's `gh auth status`, and `ssh` and `scp` to the live host through its alias
   (item 6). **No other request** — no Telegram, no websocket, no Data API, no Kalshi, no order
   but §1's, no submission to the relayer — and these bind every request of the session, the Executor's own included
   (map §7 item 77).
6. **No process** but `git` and `stat` from the instrument on the capture host, `systemctl` and `timedatectl` in `host`,
   and `timedatectl` and `file` in `rt`, as L1's prove (`policy`); in `selftest`, on both hosts, its own stand-ins of
   `systemctl` and `timedatectl` — two scripts of its temporary tree, run under `host`'s policy; the shell's own
   commands as §0, §3 and §9 name them; `ssh` and `scp` to the live host by B-LIVE-0, B-LIVE and B-LIVE-CLEAN alone.
7. Nothing is pushed to `main` except the report, the first list's item 2.
8. **No price, size or outcome of a market is printed or written but this run's own order's** — its price and size, its
   placement's result and its matched size — the record and `rt`'s lines carrying verdicts alone (§1.6). **This binds
   the Executor's own reads** (map §7 item 118): no reply of the venue is printed by any command but the instrument's
   modes.
9. **The address of the bot's wallet, the session key, any order's id and any market's full condition id are printed,
   written and sent nowhere** but in the requests the client makes; G-PRINT reads every log (§4).
10. No dataset, archive or binary enters git history.

---

## 3. The work, in this order

From §3.1 on, `nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz61-work/wt/research/tz61-v2-round-trip.py` is
written **`I`**; a mode is `I <mode>`, run from `/root/tz61-work`. The worktree's `engine/` holds L1's file at its
frozen hash (map §0), which `I selftest` loads. Every command's output goes to `logs/`, one file per step, and is quoted
in the report. **On a BLOCK before §3.1**, §9 runs B-RECLAIM-OWN without its `worktree remove`, and B-LIVE-CLEAN where
B-LIVE-0 made the live host's tree; **on a BLOCK or a FAIL after it**, the run goes to §3.5 and §9, skipping every step
that needs a PASS it lacks.

**Where the session's permission classifier refuses a command of a block named B-…**, the Executor prints the block
unchanged, the Boss runs it verbatim in a root shell on the capture host, and the Executor verifies it through the logs
it appends — never from the Boss's account (map §6, destructive actions; §7 items 124, 138 and 144). **No block waits
in the session's foreground** (map §7 item 228).

### 3.1 The branch and its file

```
git -C /root/btc-5m-twap fetch origin
git -C /root/btc-5m-twap worktree add -b tz-61-v2-round-trip /root/tz61-work/wt origin/main
install -m 0644 /root/tz61-work/stage/research/tz61-v2-round-trip.py /root/tz61-work/wt/research/tz61-v2-round-trip.py
sha256sum /root/tz61-work/wt/research/tz61-v2-round-trip.py /root/tz61-work/wt/engine/l1-bot.py
git -C /root/tz61-work/wt add research/tz61-v2-round-trip.py
git -C /root/tz61-work/wt commit -m "TZ-61: a Protocol V2 order's round trip from the live host, through L1's own order path - research/tz61-v2-round-trip.py"
git -C /root/tz61-work/wt diff --numstat origin/main HEAD
git -C /root/tz61-work/wt push -u origin tz-61-v2-round-trip; echo "push exit=$?"; date -u
git -C /root/btc-5m-twap ls-remote origin refs/heads/tz-61-v2-round-trip
```

Into `logs/31-branch.log`. `sha256sum` prints §0.1's two hashes; `--numstat` prints one line, `1505`, `0` and the
instrument's path; `ls-remote` prints the commit the worktree's `HEAD` names. The instrument is committed and pushed
before any run whose output a Validation row compares (map §7 item 84).
Where `git push` fails on the URL's credential, push through `credential.helper=!gh auth git-credential` (map §6, git
remote); the Architect's session cannot reach GitHub's API, so nothing of this TZ waits on it (map §6, sandbox limit —
network). Then open the pull request with `gh pr create --base main --head tz-61-v2-round-trip`, its title the commit's,
into `logs/31-pr.log`.

### 3.2 The self-test, on the capture host

`I selftest` into `logs/32-selftest.log`: **`SELFTEST PASS: 65 checks, 65 passed`** — the capture host's readings and
hook as TZ-72's, the live host's modes' hook, LH1 to LH5, `host`'s path and unit expectations, the selection's every
test on literals, G-READY's six checks, the store's copies; **`host` itself under its own audit policy on a live host's
tree of its own** — `systemctl` and `timedatectl` stood in by scripts on `PATH` alone (map §7 items 219 and 240): `24 of
24` before and after, and `19 of 24` with five facts the host does not yield — a mode, a file, a directory, a command, a
key — none ending the read; then L1's file loaded by its SHA-256, its floors, hosts, client version, paths and host
identity asserted this file's, and `rt_flow` run through L1's own `round_trip`, `account_reads` and `geo_read` against
stand-ins of the venue, the chain and the network in eight cases — both kinds; no negative-risk market; the venue's
refusal; a fill; a geoblock read of blocked; the V2 allowance short; no book qualifying; the book bound — **and the both
kinds' case again under `rt`'s own audit policy and L1's `prove`'s**. No request, no file written once L1 is loaded.

### 3.3 The directories beside this session

`I scratch "$(dirname "$S")"` into `logs/33-scratch.log` — its argument the session's own directory, one level above
`$S` — names each UUID directory beside it live or earlier (map §7 items 91, 95 and 150). **B-RECLAIM-SCRATCH**, for
the earlier ones alone, one paste:

```
cd /root/tz61-work && date -u >> logs/33-reclaim-scratch.log && I=(nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz61-work/wt/research/tz61-v2-round-trip.py) && "${I[@]}" reclaim <each directory scratch named earlier> >> logs/33-reclaim-scratch.log 2>&1 && rm -rf <the same directories> && for d in <the same directories>; do test -e "$d"; echo "$d exit=$?"; done >> logs/33-reclaim-scratch.log
```

Each `test -e` prints `exit=1`. Where `scratch` names none earlier, the block is not run and the report says so.

### 3.4 B-LIVE — the self-test on the live host, the round trips, `host after`

**B-LIVE, one paste**, the Executor's attempt first and, refused, the Boss's: the instrument's self-test on the live
host and, only on its PASS, **`rt`** under `/root/l1-env/bin/python -I -B`, its record copied back by `scp`; then `host
after` whatever `rt` read. **It waits first, in its own text, while the clock is inside one of the venue's announced
maintenance windows** (the header's «When»), a line a minute in its log. The Executor runs it as a background command of
the session, its output to the same logs (map §6, harness — background output; §7 item 228), and hands it to the Boss
only outside the windows, so that its wait is seconds (map §7 item 124):

```
cd /root/tz61-work && date -u >> logs/34-live.log && inwin() { t=$(date -u +%s); for w in 1797227400:1797237000 1797605400:1797610500 1798555800:1798560900; do [ "$t" -ge "${w%:*}" ] && [ "$t" -lt "${w#*:}" ] && return 0; done; return 1; } && while inwin; do echo "inside a maintenance window $(date -u +%FT%TZ): waiting" >> logs/34-live.log; sleep 60; done && if ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'cd /root/tz61-work && LC_ALL=C /usr/bin/python3 -I -B stage/research/tz61-v2-round-trip.py selftest' >> logs/34-live.log 2>&1; then date -u >> logs/35-rt.log && ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'cd /root/tz61-work && LC_ALL=C /root/l1-env/bin/python -I -B stage/research/tz61-v2-round-trip.py rt' >> logs/35-rt.log 2>&1; echo "rt exit=$?" >> logs/35-rt.log; scp -o BatchMode=yes -o ConnectTimeout=30 -p live-host:/var/lib/l1-bot/tz61-rt.json logs/35-tz61-rt.json >> logs/35-rt.log 2>&1; echo "scp exit=$?" >> logs/35-rt.log; else echo "live selftest FAIL: rt not run" >> logs/34-live.log; fi; date -u >> logs/36-host-after.log; ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'cd /root/tz61-work && LC_ALL=C /usr/bin/python3 -I -B stage/research/tz61-v2-round-trip.py host after' >> logs/36-host-after.log 2>&1; echo "host after exit=$?" >> logs/36-host-after.log; tail -n 3 logs/34-live.log logs/35-rt.log logs/36-host-after.log
```

**On the live host:** `SELFTEST PASS: 65 checks, 65 passed`; then `rt`'s lines — L1's `floors()` line, G-GEO,
G-READY's six checks, the listing and every market considered, the chosen markets, per kind the placements with
their result, time and the venue's words, the reads that saw the order and saw it gone, the cancel, the matched size,
the balance before and after and L1's six checks, the V2 balances, the last `cancel_all` and the open orders after it,
every gate, **`G-RT61 PASS`** and `rt exit=0`; `scp exit=0`; then `HOST after PASS: 24 of 24`, the record now a file
`0600`, the stop record still standing and L1's unit still not running; `host after exit=0`. **Where `rt` wrote no
record** — the live self-test FAILed, or `rt` stopped on an `ASSERT` line before its flow — `scp` reads no file, `host
after` reads the record absent, `23 of 24`, and the report says why from `rt`'s own lines.

### 3.5 The closing reads, G-COPY and G-PRINT

§0.3's commands again into `logs/37-host.log`, and `git -C /root/btc-5m-twap ls-remote origin` into `logs/37-refs.log`
— printed, the branch now among them; `I refs` is not run again, its assert being the branch's absence. Then, into
`logs/37-print.log`:

```
cd /root/tz61-work && sha256sum logs/35-tz61-rt.json && grep -h 'RT record' logs/35-rt.log && grep -c -E '0x[0-9a-fA-F]{40,}' logs/* | grep -v ':0$'; echo "G-PRINT grep exit=$?"
```

**G-COPY** — the copy's SHA-256 is the one `rt` printed on its `RT record` line. **G-PRINT** — no log holds a `0x`
string of forty hexadecimal digits or more: the `grep` lists no file and ends `G-PRINT grep exit=1`. **Where G-PRINT
FAILs**, the report names each file and its count and quotes no line of it; §9 copies the files all the same, and the
verdict says what becomes of them.

---

## 4. The gates — fixed here, before any of their data exists

### 4.1 Before the work — §0

`FINGERPRINT PASS` as §0.2 prints it; H1 to H5 and the memory and disk gates (§0.3); `NUMBER PASS - 2 of 2` and the
branch absent (§0.5); G-LIVE-STAGE and the LIVE HOST GATE, **`HOST before PASS: 24 of 24`** (§0.6). Any FAIL is
BLOCKED.

### 4.2 The self-tests

`SELFTEST PASS: 65 checks, 65 passed`, on both hosts, each before its first use there (§0.1, §0.6, §3.2, §3.4).

### 4.3 The round trips — `rt`'s record

| gate | PASS |
|---|---|
| **G-GEO** | the venue reads the live host's address not blocked — L1's `geo_read`, `reading` `PASS`, the country printed; `BG` at TZ-48, TZ-49 and TZ-50 (map §6, live host — the venue's geoblock) |
| **G-READY** | `6 of 6`: a Deposit Wallet signed for by the session key; not in closed-only mode; the V2 exchange's pUSD allowance the maximum; the key authorized 7 days ahead at least; no open order of the wallet by the key; its pUSD on chain at least the largest order's reserve, `0.200000` (`ready61`) |
| **G-SELECT** | a `v` market chosen by §1.4's rule |
| **G-RT-V** | L1's six checks on the `v` order — placed live; seen in the wallet's open orders at its price, size, side, token and nothing matched; cancelled by its id; seen gone from them; no fill in its trades; the wallet's pUSD on chain unchanged (`round_trip`) |
| **G-RT-VNR** | the same six on the `v-nr` order where a `v-nr` market was chosen; **not read** where none qualified — not a FAIL |
| **G-V2BAL** | the V2 position's balance, `CONDITIONAL-V2`, read for each order before and after as an integer, equal |
| **G-CLEAN** | the wallet's open orders by the key read `0` after the last `cancel_all` |
| **G-RT61** | G-GEO, G-READY, G-SELECT, G-RT-V, G-V2BAL and G-CLEAN PASS, and G-RT-VNR PASS or not read — `rt`'s last line, exit `0`; `4` otherwise (`gates_of`) |

**A gate of this table that FAILs reads FAIL and the run goes on to §3.5 and §9**: it is a measurement of the venue,
not a BLOCK, and §1.7 says what follows each.

### 4.4 After — `HOST after PASS: 24 of 24` (§3.4); G-COPY and G-PRINT (§3.5).

---

## 5. The instrument

`research/tz61-v2-round-trip.py`, 1,670 lines, 91,355 bytes,
`cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f`, standard library alone at its top. **Its
capture-host modes are TZ-72's instrument's under TZ-61's names** — `fingerprint`, `number`, `refs`, `scratch` and
`reclaim` with their readings, `number_reading`, `refs_reading`, `map_reading`, `copy_tree` — the reclaim's floor
`DISK_FLOOR` the recorder's (§0.4), its earlier trees none. **Its own rules, each pure and each in its self-test:**
`policy`, §2 as a function; `live_gate`, LH1 to LH5; `path_expect`, `path_ok` and `unit_ok`, `host`'s conditions;
`listing_path`, `thousandths`, `hundredths`, `epoch`, `doc_kind`, `book_facts`, `book_verdict`, `market_of` and `shown`,
§1.4 and §1.6; `ready61`, G-READY; `gates_of` and `placed_count`, §4.3. **Its reads of the live host take a root and a
runner, and every fact is guarded** (map §7 item 240): `is_live` and `mode_host` read under `LIVE.root` — the host's
own, `""`, or the self-test's tree — through `names_in`, `sha_of`, `read_text` and `run_read`, a fact the host does not
yield failing its condition and never ending the read; a refusal by the hook is not caught. **Its flows:** `select61`
and `rt_flow`, over L1's functions passed in; `mode_host`; `mode_rt`, which loads L1, sets its mode to `prove`, asserts
the live host, the floors and the clock by L1's own functions, creates the client, runs `rt_flow`, writes the record by
L1's `write_private` and prints `rt_lines`. **Its self-test runs every mode the live host runs under that mode's own
audit policy** (map §7 item 219): `host` on a live host's tree of its own, `systemctl` and `timedatectl` stood in by
scripts on `PATH`, before L1 is loaded; `rt_flow` against stand-ins of the venue, the chain and the network under
`selftest`'s policy in eight cases and under `rt`'s and L1's `prove`'s in one more. **What it takes from
`engine/l1-bot.py`, by name, after `load_l1` asserts its bytes:** `MODE`, `SELF_SHA`, `P`, `C`, `COUNTS`, `MAX_READ`,
`client`, `Net`, `Venue`, `Chain`, `geo_read`, `account_reads`, `kinds_usable`, `ready_lines`, `kind_of`, `round_trip`,
`json_of`, `said`, `scrub`, `units`, `write_private`, `assert_live`, `floors`, `ntp_synchronized`, `load_session_key`
and `load_account`; the self-test reads also `EXCHANGES`, `MEM_FLOOR`, `DISK_FLOOR`, the five hosts, `SDK_VERSION`,
`L1_ETC`, `L1_VAR`, `SVC`, `UNIT`, `LIVE_HOSTNAME`, `LIVE_HOST_KEY`, `price_text`, `size_text` and `reserve_of`; and it
holds the unit file's and the sshd drop-in's frozen bytes, `L1_UNIT_TEXT` and `SSHD_TEXT`, asserted at their SHA-256.
**Measured by the Architect, 2026-12-08 and 2026-12-13:** the self-test under Python 3.12.3 and 3.13.18; twenty-two
defects put back, each failing it — the ask at the tick, the V2 test, the stop after a refusal, the last `cancel_all`, a
sixth host, a record not exclusive, the book bound, a game's market, a full condition id kept, the V2 allowance
unchecked, the chosen token not first, the bid of `0.05`, the V2 balance gate, the session key opened in `host`, the
end, `host` refused `timedatectl`, a host path read outside the root, `run_read` and `names_in` unguarded, `rt` refusing
asyncio's pipe, the pinned host key ignored and the Executor's key unchecked; **`rt` end to end in the Architect's
harness** — `main`'s own `rt` under its own policy and L1's `prove`'s, the live host's identity read from a tree of its
own, L1's `client()` real with `polymarket-client` `0.20.0` installed from PyPI at its wheel's SHA-256 `677e0743…`, the
pin of `research/tz53-l1-account.py`, the venue, the chain and the network stood in: G-RT61 PASS and exit `0`; a
refusal, exit `4`, no order counted; an exception whose words held an address, exit `4`, its words masked — each record
written `0600` by `write_private`, no address in it or in the lines, nothing refused; `pyflakes` 4.1.0, no finding; and
§1.4's rule on the live listing, 2026-12-08.

## 6. Cost

`selftest`: 65 checks, `0.24` s in the Architect's run, under 1 s on each host. `fingerprint`: the 93 files of its rows,
`6,358,508` bytes, and the map, under 1 s. `number`, `refs`, `scratch`: one `git` or `stat` call each, seconds. `host`:
two `systemctl`/`timedatectl` calls and four files hashed, under 1 s. `rt`: the client's import and creation, about 5 s;
its requests — the geoblock, the relayer's read, the credential's derivation, about ten reads of the account and the
chain, one listing page, at most twenty books, and per order its placement, at most ten reads of the open orders before
it is seen and ten after its cancel, L1's `C.seen_gap_s`, `1` s, apart, its trades and two balance reads — under 120 s
at the venue's pace, an order read live `0.13` to `0.23` s after it is sent from this host (TZ-52, TZ-53), a one-way
bound of `28.148` ms to the CLOB (map §6, live host — the venue's CLOB from Sofia). B-LIVE's wait: none outside the
windows, 2 h 40 min at most inside the first. `reclaim`: under `1,000,000` bytes, under 1 s. **No check reaches `3,600`
s of compute.**

## 7. Validation

| V | what | expected | asserted |
|---|---|---|---|
| V1 | §0.1's script | two lines, each its path, lines, bytes and SHA-256 as §0.1's table | the script's asserts |
| V2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-08-b; anchors 6 of 6, 4 re-derived; rows 94: frozen 91 of 91 equal, tracked 2, reported 1` | yes |
| V3 | §0.3 | H1 to H5, the memory and the disk gates; free space over the recorder's floor printed | yes |
| V4 | `I0 number`, `I0 refs` | `NUMBER PASS - 2 of 2`; the branch absent | yes |
| V5 | B-LIVE-0 | `live tz61-work before exit=1`; the two hashes; `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`; LH1 to LH5; `HOST before PASS: 24 of 24`; `B-LIVE-0 exit=0` | yes |
| V6 | §3.1 | one file on the branch, `--numstat` `1505 0`; the pull request opened | yes |
| V7 | `I0 selftest` (§0.1), `I selftest` (§3.2) | `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`, both | yes |
| V8 | `I scratch`, B-RECLAIM-SCRATCH | each directory named; each removed `exit=1` where run | yes, where run |
| V9 | B-LIVE: the live host's self-test | `SELFTEST PASS: 65 checks, 65 passed` | yes |
| V10 | B-LIVE: `rt` | G-GEO, G-READY `6 of 6`, G-SELECT, G-RT-V, G-RT-VNR, G-V2BAL, G-CLEAN, `G-RT61` — §4.3 | read, not BLOCKED |
| V11 | B-LIVE: `host after` | `HOST after PASS: 24 of 24` | yes |
| V12 | G-COPY | the copy's SHA-256 the `RT record` line's | yes |
| V13 | G-PRINT | `G-PRINT grep exit=1` | yes |
| V14 | §3.5 | §0.3's reads again; `origin`'s refs, the branch among them | recorded |
| V15 | every mode's `PEAK` line | the capture host's under `50,000,000`; `rt`'s printed | recorded |
| V16 | §9 | the live host's tree `exit=1`, its record kept `exit=0`; `RECLAIM PASS`; `tz61-work exit=1`; the worktree list | yes |

## 8. The report

The contract's §8, and in its `## 2. Measurements`: B-LIVE-0's log, whole — the live host's `locale`, its paths, its
unit, its keys, its client, its floors and clock; **`rt`'s every line**, and **the record, `logs/35-tz61-rt.json`,
quoted whole** (CANON hard rule 16), its SHA-256 beside it; `host after`'s log; §0.3's and §3.5's reads, free space over
the recorder's floor at both; and **a plain line for the Boss: the bot's wallet's pUSD on chain as `rt` read it**. In
`## 4. Gate`: §4.3's table filled from the record, each gate's reading, and §1.7's outcome it takes. **The chosen
markets' slugs are named in the report**, for PM0's exclusion (§1.6). Every figure is quoted from a line the instrument
or a block printed (map §7 item 82). The report names by SHA-256 the record and `logs/35-rt.log`.

---

## 9. Reclaim — the hosts left clean (CANON hard rule 15)

In this order, once §3.5 has run:

1. **The report's draft**, `CryptoReports/TZ-61-v2-round-trip-report.md` in the primary checkout, uncommitted, naming
   by SHA-256 every file it cites.
2. **B-LIVE-CLEAN**, one paste — the live host's work tree removed, its record kept:

```
cd /root/tz61-work && date -u >> logs/9-live-clean.log && ssh -o BatchMode=yes -o ConnectTimeout=30 live-host 'test -d /root/tz61-work/stage && rm -rf /root/tz61-work; test -e /root/tz61-work; echo "live tz61-work exit=$?"; test -e /tmp/l1-bot-selftest; echo "l1-bot-selftest exit=$?"; test -e /var/lib/l1-bot/tz61-rt.json; echo "record kept exit=$?"' >> logs/9-live-clean.log 2>&1; cat logs/9-live-clean.log
```

   `live tz61-work exit=1`, `l1-bot-selftest exit=1`, and `record kept exit=0` where `rt` ran — `exit=1` where it did
   not.
3. **B-RECLAIM-OWN**, one paste, its output into `<S>/reclaim.log` — the one exception of §0.0, outside the tree it
   reclaims; the Executor fills `<S>` with §0.3's `S` before it tries the block, and hands over the filled block
   unchanged. `reclaim /root/tz61-work` copies every file of the work tree but the worktree's and the self-test's —
   the stage, every log, the record's copy — into `/root/btc-forensics/` as `tz61-work--<path with / as -->` by
   exclusive create, each checked by its SHA-256, and asserts that the worktree holds no file but its `HEAD`'s, at its
   upstream's; then the worktree is removed, the work tree removed and read absent, and the worktrees listed:

```
cd /root/tz61-work && date -u >> <S>/reclaim.log && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz61-work/stage/research/tz61-v2-round-trip.py reclaim /root/tz61-work >> <S>/reclaim.log 2>&1 && git -C /root/btc-5m-twap worktree remove /root/tz61-work/wt >> <S>/reclaim.log 2>&1 && cd / && rm -rf /root/tz61-work && test -e /root/tz61-work; echo "tz61-work exit=$?" >> <S>/reclaim.log; git -C /root/btc-5m-twap worktree list >> <S>/reclaim.log; cat <S>/reclaim.log
```

   It runs the stage's copy of the instrument, byte-identical to the worktree's (§3.1). `RECLAIM PASS`; `tz61-work
   exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two registers.
   **No `reclaim`'s output is filtered** (map §7 item 119): the report quotes `<S>/reclaim.log` whole, and names every
   file it copied and the forensic store's count before and after. No file of this run is held by a Release (map §7
   item 167). **On a BLOCK before §3.1** the block runs without its `git -C /root/btc-5m-twap worktree remove
   /root/tz61-work/wt >> <S>/reclaim.log 2>&1 &&`. The session's own scratchpad directory is reclaimed by the next TZ
   (map §7 item 150).
4. **The report**, finished from the logs' forensic copies and `<S>/reclaim.log`, committed and pushed to `main`.

---

## 10. Pre-send checks

Performed by the Architect on 2026-12-13 against this file as sent, start to end, as a reading of its own after its last
section was written (CANON PART VI, revision `2026-12-13-a`).

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Repository paths the body names:** `CryptoTZ/TZ-61-v2-round-trip.md` and `SYSTEM-MAP.md`, read by §0.1's script, `number` and `fingerprint`; `engine/l1-bot.py`, read, staged, loaded and hashed; `deploy/systemd/l1-bot.service`, hashed by `fingerprint`, its installed copy by `host`; `research/tz72-km1-v3.py` and `research/tz53-l1-account.py`, cited; `research/tz61-v2-round-trip.py`, new on the branch; `CryptoReports/TZ-61-v2-round-trip-report.md`, new on `main`; the 93 files of map §0's table, read by `fingerprint`. **Entry points:** §0.1's script; the instrument's eight modes; L1's functions §1.2 names, called by `rt` — no mode of L1's. **Outputs:** the logs `01-stage`, `01-selftest`, `02-fingerprint`, `03-host-gate`, `05-number`, `05-refs`, `06-live`, `31-branch`, `31-pr`, `32-selftest`, `33-scratch`, `33-reclaim-scratch`, `34-live`, `35-rt`, `35-tz61-rt.json`, `36-host-after`, `37-host`, `37-refs`, `37-print` and `9-live-clean`; the stage; the worktree; the live host's `/root/tz61-work/**`; the record `/var/lib/l1-bot/tz61-rt.json`; the forensic copies; `<S>/reclaim.log`; the branch, its pull request and the report. **Intersections by path:** §2 item 2 — `host`'s reads of L1's trees, `rt`'s opening of the session key and the account record and its write of the record, B-LIVE's `scp` and B-LIVE-CLEAN's `test -e` of the record, §0.3's reads of the recorder's store: each a named exemption, **the names in the client's `site-packages` added in this reading**; item 4 — the forensic store, by §9's exclusive create; item 5 — **`ssh`, `scp` and `gh auth status` added in this reading**; item 6 — **the self-test's two stand-in scripts added in this reading**; item 7 — the report alone on `main`. **By content class:** the record and `rt`'s lines carry this run's own order's price and size — the tick and the minimum size in `shown` — and verdicts, the listing and the books kept as status, bytes and SHA-256: item 8's exemption; an address, a key, an order's id or a full condition id — `rt`'s assert on the record, L1's `said` on every word, G-PRINT on every log: item 9 |
| **C2** | origin of every expectation | **Computed by code independent of the code under test:** §0.1's table — Python's `hashlib` over Appendix A as §0.1's own script extracts it from this file, run by the Architect on the assembled file, and over `engine/l1-bot.py` at `bf9fe7a`; V6's `1670`, `0` — the file's line count; §0.4's floors — `2 × ⌈50,000,000 × 1.199⌉ = 119,900,000`, `2,000,000,000 + 2,361,691,000 = 4,361,691,000` and `+ 100,000,000 = 4,461,691,000`; G-READY's `0.200000` — 20 shares at `0.01`, `200,000` in six decimals; B-LIVE's six epochs — `calendar.timegm` of the announced instants and their margins. **Quoted from committed artifacts:** the revision, `94`, `91`, `2`, `1` and the six anchors — map §0; H2's `31612203008` and `e3975b5d…` — map §6, host identity; `vs-2348` and `SHA256:Y14I…` — map §6, live host identity; `94fff8f1…` — `research/tz49-live-host.py`'s drop-in; `a6305d0e…` — map §0's row of the unit file; `274,917,678` and `2,447,483,648` — `engine/l1-bot.py`'s `MEM_FLOOR` and `DISK_FLOOR`; `65`, `24 of 24`, `19 of 24` and every verdict line — Appendix A's own counts and format strings, read off its runs on its final bytes; `exit=` lines and `G-PRINT grep exit=1` — the blocks' own text. **No expectation depends on a quantity this TZ measures:** every gate of §4.3 is an equality, a bound or a boolean over the run's own reads |
| **C3** | shape of every diff | `research/tz61-v2-round-trip.py` — new, the path absent at `bf9fe7a` (`git cat-file -e`, exit `128`): replaced lines none; `CryptoReports/TZ-61-v2-round-trip-report.md` — new, absent at `bf9fe7a`: none. No committed file is modified; "insertions only" appears nowhere in this file |
| **C4** | cost of every check | Each at its population's upper bound: `selftest` `0.24` s, its own fixed population, run four times — §0.1 and §3.2 on the capture host, B-LIVE-0 and B-LIVE on the live host; `fingerprint` the 93 files of its rows, `6,358,508` bytes, and the map's `405,713`, under 1 s; `number`, `refs` and `scratch` one `git` or `stat` call each; `host` twice, two processes and four files hashed, under 1 s each; `rt` at most about 95 requests — one geoblock read, the client's creation, about twelve reads of the account and the chain, one listing page, twenty books, and per kind at most two placements, twenty reads of the open orders `1` s apart, one cancel, its trades and four balance reads, then one `cancel_all` and one read after it — under 120 s at `0.13` to `0.23` s a read; `reclaim` under `1,300,000` bytes. **Fail-fast bounds:** §0.3's memory reads, four at 60 s apart, 240 s at most; B-LIVE's wait, idle, `9,600` s at most inside the first window, `05:50` to `08:30` UTC. Nothing reaches `3,600` s of compute |
| **C5** | every count | Re-derived from the sets this file defines: `94` rows — `91` frozen, `2` tracked, `1` reported, map §0's table; `24` conditions of `host` — the fourteen paths of `LS` and ten facts: the unit's state, its unit file, L1's code, the staged copy, the Executor's key, the drop-in, the client, `MemAvailable`, `/` available and the clock; `19 of 24` in the self-test — five facts withheld; G-READY's `6` — `ready61`'s six; L1's `6` — `round_trip`'s six checks once an order is placed; `2 of 2` — NUMBER's two conditions; `65` — the self-test's checks on its path, `60` before this reading and five added; twenty-two defects; at most `2` orders resting — two kinds, one each, a second placement on a market's other token only after the venue reads the first crossing the book, four placements at most; `20` books — two kinds of `BOOKS_MAX` `10`; three windows; five hosts; twenty files in `logs/` |
| **C6** | every population | `PEAK` — each mode's own process; free space over the recorder's floor — `df` of `/dev/vda2` at §0.3 and §3.5; the forensic store's count — `find /root/btc-forensics -type f`, before and after; refs by kind — `origin`'s refs at §0.5; the wallet's pUSD — one read on chain of the bot's wallet by `rt`; the self-test's figures — its synthetic worlds under its temporary tree; the dry run's — the live listing of 2026-12-08. No statistic is taken over markets: the listing is walked, never summarised |
| **C7** | every signature and every behaviour | Read at `origin/main`, `bf9fe7a`. **`engine/l1-bot.py` at `98851b3c…`:** `async def round_trip(unit, m)`, lines 2198 to 2226 — `checks = {"placed live": "oid" in o}`, then, where placed, `"seen in the wallet's open orders"`, `"cancelled by its id"`, `"seen gone from them"`, `"no fill in its trades"`, and `checks["the wallet's pUSD on chain unchanged"] = isinstance(bal0, int) and bal0 == bal1`; `async def prove_order(unit, m)` — `size = m.min_order if isinstance(m.min_order, int) and 100 <= m.min_order <= 2000 else 500`, a buy at `px = tick` on `m.toks[0]`, on `m.toks[1]` only after `"crosses"`; `Venue.place(self, tok, op, px, size, tick, perf=time.perf_counter_ns)` — `create_limit_order(asset_id=tok, price=price_text(px, tick), size=size_text(size), side=op, post_only=True)`; `Venue.open_orders(self, pages=20)` — `list_wallet_open_orders(signer_addresses=[self.session])`; `Venue.fills_of(self, cid, after_s, oids)` — `list_account_trades(market=cid, after=str(int(after_s)))`, its `maker_orders`, never `associate_trades`; `Venue.balance_of(self, kind, tok)` — `at = "CONDITIONAL-V2" if kind == "v" else "CONDITIONAL"`; `Venue.cancel(self, oids)` — `cancel_order(order_id=oids[0])`; `def client()` — asserts the pinned version and the client's exchanges, `httpx._client.USER_AGENT = UA`; `def write_private(path, data)` — `os.open(path, os.O_WRONLY \| os.O_CREAT \| os.O_EXCL, 0o600)`; `def scrub(text)` and `def said(exc)` — `0x` and six or more hexadecimal digits, a bare 64-digit key and a UUID masked; `async def geo_read(net)` — `(reading, country, status)`; `class Chain` — "The wallet's reads on chain through the client's own Polygon RPC, eth_call alone."; `def policy(mode, event, args, paths=None)` — prove's seven hosts, `AF_UNIX` let through, `EXECS["prove"] = ("file", "timedatectl")`; `seen_reads, seen_gap_s = 10, 1.0`. **Appendix A:** `def mode_scratch(own)` — `parent = os.path.dirname(own)`, `for name in sorted(os.listdir(parent))`, its own directory skipped by `if path == own`: §3.3 passes `"$(dirname "$S")"`, the session's own directory, and its parent is listed (map §7 item 150). **`polymarket-client` 0.20.0:** `build_list_wallet_open_orders_request` returns `"/data/wallet-open-orders"`, `build_list_account_trades_request` `"/data/trades"`, `OpenOrder.associate_trades` defaults to `()` — none of 2026-12-14's changed reads. **Rewritten in this reading:** the authorization, which named one placement a kind where `prove_order` may make two; `said`'s masking; §3.5's refs, which named a mode whose assert is the branch's absence |
| **C8** | every cross-reference | Every map item the header names read in full, its disposition column included, on revision `2026-12-08-b`: 77, 82, 84, 91, 95, 118, 119, 124, 131, 137, 138, 144, 150, 156, 167, 174, 175, 180, 181, 183, 185, 186, 189 to 193, 219, 228, 234, 237, 240, 241, 246, 247 and 248; every §6 row by its name; §0, §1, §2.3, §3's rows and trees, §5's rows and §9's O4, O7 and O15; contract §1 steps 1 to 4, §8 and §10; CANON hard rules 2, 15, 16 and 17, PART III's code standard and PART IV; TZ-72's report's peaks, `20,578,304` to `22,380,544`; TZ-60's report, `l1-bot-selftest exit=1`; `research/tz53-l1-account.py`'s pin, `677e0743…`. **Duties discharged before this TZ (CANON PART VI's fifth rule):** items 219 and 240 — the self-test runs `host` and `rt`'s flow under their own policies, the live host is read under a root and a runner with every fact guarded, the self-test runs on each host before its first use, and C9 below; item 193 — `/tmp/l1-bot-selftest/` read absent, TZ-60 having removed it; item 248 (1) to (8). **Found and repaired in this reading:** the map's §3 still named `/tmp/l1-bot-selftest/` the next live TZ's to remove — corrected in `2026-12-08-b`; and the CANON `2026-12-08-a` left out items 219's and 240's rules, which both owed to PART VI — `2026-12-13-a` carries them. **The venue's changelog of December** was read through the search engine's index and its developers' notices; the fetch tool served only a copy of 2026-10-28, so B-LIVE waits out the windows they announce rather than resting on them. The Boss's own words are quoted nowhere |
| **C9** | names, modes and paths | **Static:** `pyflakes` 4.1.0 over Appendix A and over §0.1's script — no finding. **Every mode run:** `selftest` under Python 3.12.3 and 3.13.18, `65` checks, nothing refused, `host` and `rt`'s flow each under its own audit policy within it; `fingerprint`, `number`, `refs`, `scratch` and `reclaim` on a rehearsal host — a bare origin holding `bf9fe7a` and this upload, its clone the primary checkout, `/var/lib/btc-recorder` and the forensic store made empty: `FINGERPRINT PASS: revision 2026-12-08-b; anchors 6 of 6, 4 re-derived; rows 94: frozen 91 of 91 equal, tracked 2, reported 1`, `NUMBER PASS - 2 of 2`, `refs/heads/tz-61-v2-round-trip absent`, an earlier directory named `earlier`, `RECLAIM PASS` on it and on the work tree; `rt` end to end in the Architect's harness, three scenarios, §5. **Every path of every block end to end:** §0.0, §0.1's script, §3.1's commands, B-RECLAIM-SCRATCH and B-RECLAIM-OWN, verbatim from this file on the rehearsal host — the stage at §0.1's hashes, `--numstat` `1670`, `0`, `push exit=0`, the directory `exit=1`, `RECLAIM PASS: 12 files considered, 12 copied`, `tz61-work exit=1`; B-LIVE-0, B-LIVE, §3.5's G-PRINT block and B-LIVE-CLEAN in a two-host harness — `ssh` and `scp` stood in by scripts on `PATH`, the live host's `/root` and `/var/lib/l1-bot` bound in a mount namespace of their own, the instrument stood in: the PASS path, `B-LIVE-0 exit=0` to `record kept exit=0`; a live tree already present, stopping at `mkdir` with `B-LIVE-0 exit=1`; the live self-test FAIL, `live selftest FAIL: rt not run`, `HOST after FAIL: 23 of 24`, `record kept exit=1`; B-LIVE's window predicate at each of its six boundaries and beside them, eleven instants; `bash -n` over every block, eleven of eleven |

**Unperformed checks:** none. **The live host itself cannot be read from this session;** every fact of it is guarded or
read by B-LIVE-0's own gates. **Measured beside them, deciding nothing:** the self-test's peaks `46,571,520` and
`47,026,176` bytes; each of the twenty-two defects of §5 put back, failing it.

---

## Appendix A — `research/tz61-v2-round-trip.py`, byte for byte

```python file=research/tz61-v2-round-trip.py
#!/usr/bin/env python3
"""TZ-61 - a Protocol V2 order's round trip from the live host in Sofia, at no cost: the bot's account, its session
key and the venue's client at its pinned version, through L1's own order path - engine/l1-bot.py's round_trip, taken
from the file map section 0 freezes - on one V2 market and, where one qualifies, one V2 negative-risk market. The
capture host's instrument of this run too.

On the capture host, from /root/tz61-work, under /root/tz04a-env:
    fingerprint       map section 0 against the primary checkout
    number            CANON hard rule 2: of the number TZ-61, this TZ's file alone under CryptoTZ/, no report
    refs              origin's refs by kind; no branch of this TZ yet
    scratch OWN       the UUID directories beside this session's own, each named live or earlier
    reclaim TREE...   the work tree's files into the forensic store; an earlier session's directory checked
    selftest          every rule of this file on literals and temporary trees; host on a live host's tree of its
                      own and rt's flow on stand-ins, each under its own audit policy; L1's round trip itself

On the live host, from /root/tz61-work:
    host LABEL        under /usr/bin/python3 -I: the live host by its fixed facts, and L1's files, unit, client and
                      floors as this run needs them; exit 4 where a condition fails. LABEL before or after
    rt                under /root/l1-env/bin/python -I: G-GEO, G-READY, the selection of TZ-61 section 1, and per kind
                      one post-only buy at the lowest price of its tick and its minimum size - placed, seen in the
                      wallet's open orders, cancelled by its id, seen gone, no fill, the wallet's pUSD unchanged: L1's
                      round_trip itself - its V2 position's balance read before and after; the record
                      /var/lib/l1-bot/tz61-rt.json, written once; exit 4 where a gate fails
    selftest          as on the capture host, under /usr/bin/python3 -I

engine/l1-bot.py is loaded from beside this file's directory, engine/ under the same root, by its SHA-256 - map section
0's frozen row - and installs its own audit hook beside this file's: both hold. rt sets L1's mode to prove, whose
policy - IPv4 alone, its hosts, writes under /var/lib/l1-bot - is the one L1's prove ran under (TZ-53); this file's hook
narrows it to TZ-61 section 2: five hosts, no Telegram and no websocket, the session key the one credential opened, one
file written. No mode prints a key, an address, an order's id or a market's full condition id; a price, size or
outcome of a market is neither printed nor kept but this run's own order's.

Written for CryptoTZ/TZ-61-v2-round-trip.md, its capture-host modes TZ-72's instrument's under TZ-61's names, the
reclaim's floor the recorder's since the reward book's stop. The TZ is the specification.
"""

import asyncio
import collections
import datetime
import decimal
import hashlib
import importlib.util
import io
import json
import os
import re
import resource
import shutil
import socket
import subprocess
import sys
import time
import traceback
import types
import urllib.parse

if not __debug__:
    sys.stderr.write("tz61: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

PYFILE = "tz61-v2-round-trip.py"

# ---- the TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-08-b"
ANCHORS = {"A1": "229a944f2d51", "A2": "6c5089330629",
           "A3": "0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable",
           "A4": "6ac6e10aeabc", "A5": "0f6c90451cbd", "A6": "729f0bcdbee3"}
ANCHOR_FILES = {"A2": "research/twap-divergence.py", "A4": "BTC-EXECUTOR-INSTRUCTIONS.md",
                "A5": "research/recorder/recorder.py", "A6": "research/pfair.py"}
MAP_ROWS = {"frozen": 91, "tracked": 2, "reported": 1}
ROW = re.compile(r"^\| `([^`]+)` \| ([0-9,]+|—) \| ([0-9,]+|—) \| (frozen|tracked|reported) \| "
                 r"(?:`([0-9a-f]{64})`|[^|]*) \|$", re.M)
ANCHOR_ROW = re.compile(r"^\| `(A[0-9])` — [^|]*\| `([^`]+)` \|$", re.M)
NUMBER = "TZ-61-"
OWN_TZ = "CryptoTZ/TZ-61-v2-round-trip.md"
BRANCH = "tz-61-v2-round-trip"

PRIMARY = "/root/btc-5m-twap"
WORK = "/root/tz61-work"
WT = WORK + "/wt"
TMP = WORK + "/selftest-tmp"
EARLIER = ()                              # no earlier TZ's tree stands: TZ-60's run removed its own (hard rule 15)
FORENSICS = "/root/btc-forensics"
CAPTURE_MARK = "/var/lib/btc-recorder"     # map section 6, host identity: on the capture host alone
PROTECTED = ("/var/lib/btc-recorder", "/var/lib/btc-chainbook", "/var/lib/btc-pairbook", "/var/lib/btc-rewardbook",
             "/var/lib/btc-rewardbook-archive", "/var/lib/btc-pairbook-archive", "/var/lib/adv3-bot", "/etc/adv3-bot",
             "/var/lib/liq-guard", "/etc/liq-guard", "/var/lib/k2-bot", "/root/k2-bot-svc", "/etc/kalshi-bot",
             "/var/lib/km1-bot", "/root/km1-bot-svc", "/var/lib/kalshi-attest", "/root/kalshi-attest-svc")
DISK_FLOOR = 4361691000                   # the capture host, while reclaim copies: the recorder's floor, 2,000,000,000
#                                           free, and one day of the consumer's drain, 2,361,691,000 (map section 6)
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_ANY_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
LIVE_S = 60
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}

# the live host (map section 6, live host and its identity; section 3, the units and L1's trees)
LIVE_HOSTNAME = "vs-2348"
LIVE_HOST_KEY = ("ssh-ed25519", "SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw")
EXECUTOR_KEY = ("ssh-ed25519", "SHA256:1xbA0Mhjj0NDXcLaefl9D8run7ZKh/oo0xUOmc06Qzo")
AUTHORIZED_KEYS = "/root/.ssh/authorized_keys"
L1_ETC = "/etc/l1-bot"
L1_VAR = "/var/lib/l1-bot"
L1_SVC = "/root/l1-bot-svc"
L1_ENV = "/root/l1-env"
SESSION_KEY = L1_ETC + "/session-key"
ACCOUNT = L1_VAR + "/account.json"
STOP = L1_VAR + "/stop.json"
RECORD = L1_VAR + "/tz61-rt.json"
L1_SHA = "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214"         # map section 0: engine/l1-bot.py
L1_UNIT = "l1-bot.service"
L1_UNIT_FILE = "/etc/systemd/system/" + L1_UNIT
L1_UNIT_SHA = "a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266"    # map section 0: its unit file
SSHD_DROPIN = "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf"
SSHD_SHA = "94fff8f1f044b31d393eecf24700dabc5b7316c70a37d0f3984cbc5957563624"      # TZ-49's SSHD_SHA256
SELFTEST_ROOT = "/tmp/l1-bot-selftest"    # L1's self-tests' tree: removed by TZ-60 (map section 7 item 193)
CLIENT_SITE = L1_ENV + "/lib/python3.12/site-packages"
CLIENT_DIST = "polymarket_client-0.20.0.dist-info"
LIVE_MEM_FLOOR = 274917678                # engine/l1-bot.py's MEM_FLOOR: TZ-52's client floor
LIVE_DISK_FLOOR = 2447483648              # engine/l1-bot.py's DISK_FLOOR, bytes available on /
# The unit file and the drop-in as their frozen bytes hold them, so that the self-test builds a live host of its
# own and reads it under host's own audit policy (map section 7 items 219 and 240)
L1_UNIT_TEXT = ("# btc-5m-twap: L1's unit, rule W live at the minimum size from the live host in Sofia (TZ-53, CANO"
                'N PART II).\n'
                '# Installed byte for byte as /etc/systemd/system/l1-bot.service on the live host alone. Its stop i'
                's\n'
                "# systemctl disable --now; the Boss's is «Стоп» in its Telegram chat; the last, the session key's "
                'revocation.\n'
                '[Unit]\n'
                "Description=L1 - rule W live at the minimum size, the bot's orders from the live host\n"
                'Wants=network-online.target\n'
                'After=network-online.target time-sync.target\n'
                'StartLimitIntervalSec=3600\n'
                'StartLimitBurst=5\n'
                '\n'
                '[Service]\n'
                'Type=simple\n'
                'WorkingDirectory=/root/l1-bot-svc\n'
                'ExecStart=/root/l1-env/bin/python -B -u /root/l1-bot-svc/l1-bot.py serve\n'
                'Environment=LC_ALL=C TZ=UTC\n'
                'Restart=on-failure\n'
                'RestartSec=30\n'
                'RestartPreventExitStatus=2 3\n'
                'TimeoutStopSec=60\n'
                'MemoryMax=384M\n'
                'NoNewPrivileges=yes\n'
                'PrivateTmp=yes\n'
                'ProtectSystem=strict\n'
                'ReadWritePaths=/var/lib/l1-bot\n'
                'StandardOutput=append:/var/lib/l1-bot/service.log\n'
                'StandardError=append:/var/lib/l1-bot/service.log\n'
                '\n'
                '[Install]\n'
                'WantedBy=multi-user.target\n')
SSHD_TEXT = ('# btc-5m-twap, TZ-49: root by key alone. Installed byte for byte as\n'
             '# /etc/ssh/sshd_config.d/00-btc-5m-twap.conf from research/tz49-live-host.py; named to sort\n'
             '# before every other drop-in, because sshd keeps the first value it reads of a keyword.\n'
             'PasswordAuthentication no\n'
             'KbdInteractiveAuthentication no\n'
             'PermitRootLogin prohibit-password\n')
LIVE = types.SimpleNamespace(root="", hostname=None, version=None, host_key=LIVE_HOST_KEY, executor=EXECUTOR_KEY,
                             mem_floor=LIVE_MEM_FLOOR, disk_floor=LIVE_DISK_FLOOR)   # the live host, read as itself
LS = (L1_ETC, SESSION_KEY, L1_ETC + "/relayer-key", L1_ETC + "/telegram-token", L1_ETC + "/chat-id", L1_VAR, ACCOUNT,
      STOP, RECORD, L1_ENV, L1_SVC, L1_SVC + "/l1-bot.py", SELFTEST_ROOT, WORK)

# the selection: TZ-61 section 1, fixed before its data
NET_HOSTS = ("polymarket.com", "clob.polymarket.com", "gamma-api.polymarket.com", "relayer-v2.polymarket.com",
             "polygon.drpc.org")          # L1's geo, CLOB, gamma, relayer and RPC hosts: no Telegram, no websocket
GAMMA_PATH = "/markets/keyset"
LIST_LIMIT = 100                          # one page of gamma's keyset listing
END_MIN_S = 172800                        # a market ending two days after the read at least
MIN_BID = 50                              # thousandths: the order's token shows a best bid of 0.05 at least
BOOKS_MAX = 10                            # book replies read per kind at most
SIZE_MIN, SIZE_MAX = 100, 2000            # hundredths: a market's minimum order size from 1 to 20 shares, the range
#                                           in which engine/l1-bot.py's prove_order takes it for its order's size
KINDS = ("v", "v-nr")                     # a V2 market not negative-risk; a V2 negative-risk market
CASH_MIN = 200000                         # six-decimal units: the largest order's reserve, 20 shares at 0.01
KEY_DAYS = 7                              # the session key's authorization valid this long at least
CID = re.compile(r"0x[0-9a-fA-F]{64}")
ADDRESS_LIKE = re.compile(r"0x[0-9a-fA-F]{40,}")

# ---- the audit hook: TZ-61 section 2 as a pure function, and the hook that applies it -----------------------------

MODE = [None]
REFUSED = []
COUNTS = {"lookups": 0, "requests": 0}
CAPTURE_MODES = ("fingerprint", "number", "refs", "scratch", "reclaim")
LIVE_MODES = ("host", "rt")
EXECS = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"), "selftest": (),
         "host": ("systemctl", "timedatectl"), "rt": ("file", "timedatectl")}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
CHANGE_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.truncate", "os.chmod", "os.chown",
                 "os.utime", "os.link", "os.symlink", "shutil.rmtree", "shutil.copyfile")
HOOKED = ("open", "socket.__new__", "socket.getaddrinfo", "socket.connect", "subprocess.Popen", "os.listdir",
          "os.scandir") + CHANGE_EVENTS
IPV4 = re.compile(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}")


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
    """Where a mode may write: its work tree; reclaim, the forensic store by exclusive create; rt, its record by
    exclusive create and nothing else; host, nothing. Pure."""
    if mode == "selftest":
        return _under(p, WORK)
    if mode in CAPTURE_MODES:
        return _under(p, WORK) or (mode == "reclaim" and _under(p, FORENSICS) and excl)
    if mode == "rt":
        return p == RECORD and excl
    return False


def policy(mode, event, args):
    """None where TZ-61 section 2 allows the event in this mode; otherwise the reason it is refused. Pure."""
    if event == "socket.__new__":
        fam = args[1] if len(args) > 1 else None
        if fam == socket.AF_UNIX and mode in ("rt", "selftest"):
            return None                    # asyncio's self-pipe: it never connects
        if fam == socket.AF_INET and mode == "rt":
            return None
        return "a socket of family %r in mode %s" % (fam, mode)
    if event == "socket.getaddrinfo":
        host = args[0] if args else None
        if isinstance(host, bytes):
            host = host.decode("ascii", "replace")
        fam = args[2] if len(args) > 2 else None
        if mode == "rt" and host in NET_HOSTS and fam == socket.AF_INET:
            return None
        return "a lookup of %r in family %r in mode %s" % (host, fam, mode)
    if event == "socket.connect":
        addr = args[1] if len(args) > 1 else None
        if mode == "rt" and isinstance(addr, tuple) and len(addr) == 2 and isinstance(addr[0], str) \
                and IPV4.fullmatch(addr[0]):
            return None
        return "a connection to %r in mode %s" % (addr, mode)
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in EXECS.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in ("os.listdir", "os.scandir"):
        p = _path(args[0]) if args else None
        if p and any(_under(p, r) for r in PROTECTED):
            return "a listing under a capture's or another unit's own tree"
        if p and _under(p, L1_ETC):
            return "a listing of L1's credentials"
        return None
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
            return "an open under a capture's or another unit's own tree"
        if _under(p, L1_ETC):
            return None if mode == "rt" and p == SESSION_KEY and not _writing(wmode, flags) else \
                "an open of %s in mode %s: the session key alone, in rt alone" % (p, mode)
        if _under(p, L1_VAR) and mode not in LIVE_MODES:
            return "an open of L1's record in mode %s" % mode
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


def file_state(path):
    """A path's kind, mode, owner and size - never its content."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return "absent"
    kind = "dir" if os.path.isdir(path) and not os.path.islink(path) else (
        "file" if os.path.isfile(path) and not os.path.islink(path) else "other")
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
        return sha256_file(path)[0] if os.path.isfile(path) else None
    except OSError:
        return None


def masked(text):
    """Every UUID in a text cut to its first eight characters. Pure."""
    return UUID_ANY_RE.sub(lambda m: m.group(0)[:8] + "...", str(text))


def run(argv, timeout=20):
    """A command under TZ=UTC and the C locale: (exit, stdout, stderr)."""
    cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def run_read(argv):
    """`run`, guarded: a command the host does not run is a fact unreadable - (None, '', why) - never the end of the
    read (map section 7 item 240). A refusal by the hook is not caught."""
    try:
        return run(argv)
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


def key_fingerprints(text):
    """(type, SHA256:...) of every public key line of a text. Pure."""
    import base64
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


def live_gate(hostname, osrel, version, present, keys, pinned=LIVE_HOST_KEY):
    """LH1 to LH5 (map section 6, live host identity): its name's first label, Ubuntu 24.04, Python 3.12, no capture's
    store and no primary checkout, its pinned host key among its own. Pure."""
    lines = osrel.split("\n")
    return {"LH1 the name's first label": hostname.split(".")[0] == LIVE_HOSTNAME,
            "LH2 Ubuntu 24.04": "ID=ubuntu" in lines and 'VERSION_ID="24.04"' in lines,
            "LH3 Python 3.12": tuple(version[:2]) == (3, 12),
            "LH4 no capture and no primary checkout": not present,
            "LH5 its pinned host key": pinned in keys}


def path_expect(label):
    """What `host` asserts of LS's paths: (path, the kinds and modes it may read as). Pure."""
    rec = "absent" if label == "before" else "file mode 0600 uid 0"
    return ((L1_ETC, "dir mode 0700 uid 0"), (SESSION_KEY, "file mode 0600 uid 0 bytes 67"),
            (L1_ETC + "/relayer-key", "file mode 0600 uid 0"), (L1_ETC + "/telegram-token", "file mode 0600 uid 0"),
            (L1_ETC + "/chat-id", "file mode 0600 uid 0"), (L1_VAR, "dir mode 0700 uid 0"),
            (ACCOUNT, "file mode 0600 uid 0"), (STOP, "file mode 0600 uid 0"), (RECORD, rec),
            (L1_ENV, "dir"), (L1_SVC, "dir mode 0700 uid 0"), (L1_SVC + "/l1-bot.py", "file mode 0600 uid 0"),
            (SELFTEST_ROOT, "absent"), (WORK, "dir"))


def path_ok(state, want):
    """A path's state against its expectation: equal where the expectation is absent, else beginning with it. Pure."""
    return state == want if want == "absent" else state == want or state.startswith(want + " ")


def unit_ok(props):
    """L1's unit installed, enabled and not running: its stop record keeps it so (map section 3, the units). Pure."""
    return (props.get("LoadState") == "loaded" and props.get("UnitFileState") == "enabled"
            and props.get("ActiveState") in ("inactive", "failed") and props.get("MainPID") == "0")


def iso(t):
    return datetime.datetime.fromtimestamp(int(t), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def listing_path(t):
    """Gamma's keyset page of the open V2 markets ending END_MIN_S after t at least, the largest volume first. Pure."""
    q = [("limit", LIST_LIMIT), ("closed", "false"), ("version", "v2"), ("end_date_min", iso(t + END_MIN_S)),
         ("order", "volumeNum"), ("ascending", "false")]
    return GAMMA_PATH + "?" + urllib.parse.urlencode(q)


def _dec(x):
    if isinstance(x, bool) or x is None:
        return None
    try:
        return decimal.Decimal(str(x))
    except decimal.InvalidOperation:
        return None


def thousandths(x):
    """A price as the venue writes it, in thousandths; None where it is not a multiple of 0.001 inside (0, 1). Pure."""
    d = _dec(x)
    if d is None or not d.is_finite():
        return None
    v = d * 1000
    return int(v) if v == v.to_integral_value() and 0 < v < 1000 else None


def hundredths(x):
    """A size as the venue writes it, in hundredths of a share; None where it is not a positive multiple of 0.01.
    Pure."""
    d = _dec(x)
    if d is None or not d.is_finite():
        return None
    v = d * 100
    return int(v) if v == v.to_integral_value() and v > 0 else None


def epoch(s):
    """An instant as gamma writes it, 2026-12-10T15:00:00Z, in epoch seconds; None otherwise. Pure."""
    try:
        return int(datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc).timestamp())
    except (TypeError, ValueError):
        return None


def doc_kind(m, t, kind_of):
    """A listed market's kind for this run and its facts: v where its document reads a V2 market - version v2, open,
    taking orders on its book, trading-eligible, no game's market (no order delay, no game start), its two position
    IDs V2's by L1's own kind_of and equal to its clobTokenIds, its tick 0.01 or 0.001, its minimum size from 1 to 20
    shares, its end END_MIN_S after t at least - that is not negative-risk; v-nr the same that is; else None and the
    first test it fails. Pure but for kind_of, L1's."""
    if not isinstance(m, dict):
        return None, "shape", None
    if m.get("version") != "v2":
        return None, "version", None
    if not all(m.get(k) is True for k in ("active", "acceptingOrders", "enableOrderBook", "tradingEligible")) \
            or m.get("closed") is not False:
        return None, "state", None
    if m.get("secondsDelay") not in (None, 0) or m.get("gameStartTime") not in (None, ""):
        return None, "a game's market", None
    nr = m.get("negRisk")
    if not isinstance(nr, bool):
        return None, "negRisk", None
    pids = m.get("positionIds")
    if not (isinstance(pids, list) and len(pids) == 2 and all(isinstance(p, str) and p.isdigit() for p in pids)):
        return None, "positionIds", None
    if kind_of({"token_ids": list(pids), "neg_risk": nr}) != "v":
        return None, "not V2 position IDs", None
    try:
        ct = json.loads(m.get("clobTokenIds") or "null")
    except (TypeError, ValueError):
        ct = None
    if ct != pids:
        return None, "clobTokenIds", None
    tick = thousandths(m.get("orderPriceMinTickSize"))
    if tick not in (10, 1):
        return None, "tick", None
    size = hundredths(m.get("orderMinSize"))
    if size is None or not SIZE_MIN <= size <= SIZE_MAX:
        return None, "minimum size", None
    end = epoch(m.get("endDate"))
    if end is None or end < t + END_MIN_S:
        return None, "end", None
    cid, slug = m.get("conditionId"), m.get("slug")
    if not (isinstance(cid, str) and CID.fullmatch(cid)):
        return None, "conditionId", None
    if not (isinstance(slug, str) and slug):
        return None, "slug", None
    return ("v-nr" if nr else "v"), "ok", {"slug": slug, "id": str(m.get("id")), "cid": cid, "toks": list(pids),
                                          "tick": tick, "size": size, "end": end, "neg_risk": nr}


def book_facts(doc):
    """A /book reply's best bid and best ask in thousandths - the most over its bids and the least over its asks, the
    reply putting the worst first (map section 6) - its tick, minimum size, negative risk and version; None where it
    is malformed. Pure."""
    if not isinstance(doc, dict) or not isinstance(doc.get("bids", []), list) or \
            not isinstance(doc.get("asks", []), list):
        return None
    side = {}
    for name in ("bids", "asks"):
        px = []
        for lv in doc.get(name) or []:
            if not isinstance(lv, dict):
                return None
            p, s = thousandths(lv.get("price")), hundredths(lv.get("size"))
            if p is None or s is None:
                return None
            px.append(p)
        side[name] = px
    return {"bid": max(side["bids"]) if side["bids"] else None, "ask": min(side["asks"]) if side["asks"] else None,
            "tick": thousandths(doc.get("tick_size")), "size": hundredths(doc.get("min_order_size")),
            "neg_risk": doc.get("neg_risk"), "version": doc.get("version")}


def book_verdict(b, facts):
    """Whether a token's book takes this run's order: a V2 book of the document's negative risk, its tick 0.01 or
    0.001 and its minimum size from 1 to 20 shares; a best bid of MIN_BID at least, so that a bid at the tick stands
    far below every bid shown; and no ask at or below the tick, so that a bid there crosses nothing. (ok, why). Pure."""
    if b is None:
        return False, "book unreadable"
    if b["version"] != "v2":
        return False, "book version"
    if b["neg_risk"] is not facts["neg_risk"]:
        return False, "book negative risk"
    if b["tick"] not in (10, 1):
        return False, "book tick"
    if b["size"] is None or not SIZE_MIN <= b["size"] <= SIZE_MAX:
        return False, "book minimum size"
    if b["bid"] is None or b["bid"] < MIN_BID:
        return False, "no bid of 0.05"
    if b["ask"] is not None and b["ask"] <= b["tick"]:
        return False, "an ask at the tick"
    return True, "ok"


def market_of(c, kind):
    """The market as engine/l1-bot.py's round_trip reads it: slug, kind, toks - the chosen token first - cid,
    min_order in hundredths and book.tick in thousandths. Pure."""
    toks = [c["toks"][c["oi"]], c["toks"][1 - c["oi"]]]
    return types.SimpleNamespace(slug=c["slug"], kind=kind, toks=toks, cid=c["cid"], min_order=c["size"],
                                 book=types.SimpleNamespace(tick=c["tick"]))


def shown(c):
    """A chosen market as the record keeps it: its condition id cut to ten characters and its position IDs to twelve
    digits. Pure."""
    return {"slug": c["slug"], "id": c["id"], "cid": c["cid"][:10] + "...", "toks": [t[:12] + "..." for t in c["toks"]],
            "oi": c["oi"], "tick": c["tick"], "size": c["size"], "end": utc(c["end"]), "neg_risk": c["neg_risk"],
            "i": c["i"]}


def ready61(f, acct, now, max_read):
    """G-READY's checks from L1's account reads. Pure."""
    until = acct.get("valid_until")
    return {"a Deposit Wallet signed for by the session key": f["session"] is True,
            "not in closed-only mode": f["closed_only"] is False,
            "the V2 exchange's pUSD allowance the maximum": isinstance(f["allowance"].get("v"), int)
            and f["allowance"]["v"] >= max_read,
            "the key authorized %d days ahead at least" % KEY_DAYS: isinstance(until, int)
            and until >= now + KEY_DAYS * 86400,
            "no open order of the wallet by the key": f["open"] == 0,
            "its pUSD on chain at least the largest order's reserve, 0.200000": isinstance(f["cash"], int)
            and f["cash"] >= CASH_MIN}


def gates_of(rec):
    """The run's gates from its record, and its PASS: G-RT-VNR is None where no V2 negative-risk market qualified.
    Pure."""
    g = dict(rec["gates"])
    g["G-RT-V"] = (rec["rt"].get("v") or {}).get("pass") is True
    vnr = rec["rt"].get("v-nr")
    g["G-RT-VNR"] = None if vnr is None and "v-nr" not in (rec.get("select") or {}).get("chosen", {}) \
        else (vnr or {}).get("pass") is True
    bal = rec["v2_balance"]
    g["G-V2BAL"] = bool(bal) and set(bal) == set(rec["rt"]) and all(
        isinstance(b["before"], int) and b["before"] == b["after"] for b in bal.values())
    g["G-CLEAN"] = rec.get("open_after") == 0
    need = ("G-GEO", "G-READY", "G-SELECT", "G-RT-V", "G-V2BAL", "G-CLEAN")
    return g, all(g.get(n) is True for n in need) and g["G-RT-VNR"] is not False


def placed_count(rec):
    return sum(1 for r in rec["rt"].values() for p in r.get("placements", [])
               if p["result"] == "live" or p["result"].startswith("accepted"))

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
        c, k, h = copy_tree(tree, FORENSICS, (wt, tmp), DISK_FLOOR)
        considered, copied, held = considered + c, copied + k, held + h
    after = tree_count(FORENSICS)
    assert after == before + copied, "reclaim: store %d, expected %d" % (after, before + copied)
    out("RECLAIM PASS: %d files considered, %d copied, %d already held; the forensic store %d -> %d files" % (
        considered, copied, held, before, after))
    return 0

# ---- the live host: L1's code, its account and the round trips ------------------------------------------------------


def l1_path():
    """engine/l1-bot.py under the root this file stands in: the stage's or the worktree's."""
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "l1-bot.py")


def load_l1(path=None):
    """engine/l1-bot.py as a module, after its bytes are asserted at map section 0's SHA-256. Loading it installs its
    own audit hook, its mode unset until the caller sets it, and its IPv4-only lookup."""
    path = path or l1_path()
    with open(path, "rb") as fh:
        data = fh.read()
    assert sha256_bytes(data) == L1_SHA, "BLOCKED: %s is not engine/l1-bot.py at map section 0's %s" % (
        path, L1_SHA[:12])
    spec = importlib.util.spec_from_file_location("l1bot", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["l1bot"] = mod
    spec.loader.exec_module(mod)
    assert mod.SELF_SHA == L1_SHA, "BLOCKED: the module loaded is not the bytes read"
    return mod


async def balance61(venue, tok):
    """The CLOB's view of the wallet's V2 position in hundredths of a share, through L1's balance_of and
    CONDITIONAL-V2; the refusal's words where it is not served."""
    try:
        return await venue.balance_of("v", tok)
    except Exception as exc:      # the record holds the venue's words (map section 7 item 191)
        return "error %s" % type(exc).__name__


async def select61(l1, net, now):
    """TZ-61 section 1's selection: one listing page; each market's document judged by doc_kind; of a qualifying
    market of a kind not yet chosen, its first position's book and then its second's, until one qualifies - two
    books a market, so BOOKS_MAX, ten, is five markets a kind. No price, size or outcome is kept: of the listing its
    status, bytes and SHA-256, of each book its status, bytes and verdict."""
    status, body, reason = await net.call("GET", "gamma", listing_path(now))
    doc = l1.json_of(body) if status == 200 else None
    ms = doc.get("markets") if isinstance(doc, dict) else None
    sel = {"listing": {"path": listing_path(now), "status": status if status is not None else reason,
                       "bytes": len(body), "sha256": sha256_bytes(body),
                       "markets": len(ms) if isinstance(ms, list) else None},
           "considered": [], "chosen": {}, "books": {k: 0 for k in KINDS}}
    if not isinstance(ms, list):
        return sel
    for i, m in enumerate(ms):
        kind, why, facts = doc_kind(m, now, l1.kind_of)
        row = {"i": i, "slug": str(m.get("slug"))[:80] if isinstance(m, dict) else None, "kind": kind, "why": why}
        if kind is not None and kind in sel["chosen"]:
            row["why"] = "its kind chosen already"
        elif kind is not None and sel["books"][kind] >= BOOKS_MAX:
            row["why"] = "its kind's books read: %d" % BOOKS_MAX
        elif kind is not None:
            row["books"] = []
            for oi in (0, 1):
                sel["books"][kind] += 1
                st, bb, rr = await net.call("GET", "clob", "/book?token_id=" + facts["toks"][oi])
                b = book_facts(l1.json_of(bb)) if st == 200 else None
                ok, w = book_verdict(b, facts)
                row["books"].append({"outcome": oi, "status": st if st is not None else rr, "bytes": len(bb),
                                     "verdict": w})
                if ok:
                    sel["chosen"][kind] = dict(facts, oi=oi, tick=b["tick"], size=b["size"], i=i)
                    break
        sel["considered"].append(row)
        if all(k in sel["chosen"] for k in KINDS):
            break
    return sel


async def rt_flow(l1, acct, net_fn, venue_fn, chain_fn, clock=time.time):
    """G-GEO, G-READY, the selection and the round trips, and the record of every one; every order of the key
    cancelled on every exit by cancel_all, and the wallet's open orders read after it."""
    rec = {"tz": "TZ-61", "code_sha256": sha256_file(os.path.abspath(__file__))[0], "l1_sha256": l1.SELF_SHA,
           "at": utc(clock()), "gates": {}, "rt": {}, "v2_balance": {}, "times": {}}
    g = rec["gates"]
    net = net_fn()
    venue = None
    try:
        reading, country, st = await l1.geo_read(net)
        rec["geo"] = {"reading": reading, "country": country, "status": st}
        g["G-GEO"] = reading == "PASS"
        if not g["G-GEO"]:
            return rec
        venue = await venue_fn()
        chain = chain_fn(net)
        f = await l1.account_reads(venue, chain)
        checks = ready61(f, acct, clock(), l1.MAX_READ)
        rec["ready"] = {"facts": l1.ready_lines(f), "checks": checks, "may buy on": l1.kinds_usable(f),
                        "may sell on": sorted(x for x, v in f["approved"].items() if v is True),
                        "cash": f["cash"], "clob_cash": f["clob_cash"]}
        g["G-READY"] = all(checks.values())
        if not g["G-READY"]:
            return rec
        rec["times"]["select"] = utc(clock())
        sel = await select61(l1, net, int(clock()))
        rec["select"] = dict(sel, chosen={k: shown(c) for k, c in sel["chosen"].items()})
        g["G-SELECT"] = "v" in sel["chosen"]
        if not g["G-SELECT"]:
            return rec
        unit = types.SimpleNamespace(chain=chain, v=venue, c=l1.C, counts=collections.Counter(), clock=clock)
        for kind in KINDS:
            c = sel["chosen"].get(kind)
            if c is None:
                continue
            m = market_of(c, kind)
            rec["times"][kind] = utc(clock())
            b0 = await balance61(venue, m.toks[0])
            r = await l1.round_trip(unit, m)
            b1 = await balance61(venue, m.toks[0])
            rec["rt"][kind] = r
            rec["v2_balance"][kind] = {"before": b0, "after": b1}
            if any(p["result"] == "refused" for p in r.get("placements", [])):
                rec["stopped"] = "the venue refused %s's order: no other order is sent" % kind
                break
        return rec
    except Exception as exc:     # the record is written on every exit (map section 7 item 192)
        rec["error"] = {"words": l1.said(exc), "trace": l1.scrub("".join(traceback.format_exception(exc)))[-3000:]}
        return rec
    finally:
        if venue is not None:
            try:
                n, nn = await venue.cancel_all()
                rec["last_cancel_all"] = {"canceled": n, "not_canceled": nn}
            except Exception as exc:
                rec["last_cancel_all"] = "error %s" % l1.said(exc)
            try:
                rec["open_after"] = len(await venue.open_orders())
            except Exception as exc:
                rec["open_after"] = "error %s" % l1.said(exc)
            await venue.close()
        await net.close()
        rec["gates"], rec["pass"] = gates_of(rec)
        rec["orders"] = placed_count(rec)
        rec["at_end"] = utc(clock())


def rt_lines(rec, units):
    """The record as the report quotes it, a line a fact: no key, address, order id or full condition id. Pure but
    for units, L1's."""
    lines = ["RT G-GEO %s" % rec.get("geo")]
    rd = rec.get("ready") or {}
    lines.append("RT READY %s" % rd.get("facts"))
    lines.append("RT READY may buy on %s; may sell on %s" % (rd.get("may buy on"), rd.get("may sell on")))
    for name, v in (rd.get("checks") or {}).items():
        lines.append("RT G-READY %s: %s" % (name, "PASS" if v else "FAIL"))
    sel = rec.get("select") or {}
    lines.append("RT SELECT listing %s" % sel.get("listing"))
    for row in sel.get("considered", []):
        lines.append("RT SELECT %s" % row)
    for k, c in sorted((sel.get("chosen") or {}).items()):
        lines.append("RT CHOSEN %s %s" % (k, c))
    lines.append("RT SELECT books read %s" % sel.get("books"))
    for k in KINDS:
        r = rec["rt"].get(k)
        if r is None:
            continue
        lines.append("RT G-RT %s (%s): placements %s; seen in %s reads %s; cancel %s; gone in %s reads; matched %s; "
                     "balance %s -> %s" % (k, r.get("market"), [(p["outcome"], p["result"], p["ms"], p["words"])
                                                                  for p in r.get("placements", [])],
                                           r.get("seen_reads"), r.get("seen"), r.get("cancel"), r.get("gone_reads"),
                                           r.get("matched"), units(r["balance"]["before"]),
                                           units(r["balance"]["after"])))
        for name, v in r["checks"].items():
            lines.append("RT G-RT %s %s: %s" % (k, name, "PASS" if v else "FAIL"))
        lines.append("RT V2 balance %s: %s" % (k, rec["v2_balance"].get(k)))
    for key in ("stopped", "error", "last_cancel_all", "open_after", "times"):
        if key in rec:
            lines.append("RT %s %s" % (key, rec[key]))
    for name in ("G-GEO", "G-READY", "G-SELECT", "G-RT-V", "G-RT-VNR", "G-V2BAL", "G-CLEAN"):
        v = rec["gates"].get(name)
        lines.append("RT %s: %s" % (name, "PASS" if v is True else ("not read" if v is None else "FAIL")))
    lines.append("G-RT61 %s; orders placed %d; at %s to %s" % ("PASS" if rec["pass"] else "FAIL", rec["orders"],
                                                             rec["at"], rec.get("at_end")))
    return lines


def is_live(h=LIVE):
    """The live host by its fixed facts (LH1 to LH5), read under h.root - the host's own, or a self-test's tree - each
    guarded: a fact the host does not yield fails its condition (map section 7 item 240)."""
    keys = []
    for n in names_in(h.root + "/etc/ssh") or []:
        if n.startswith("ssh_host_") and n.endswith("_key.pub"):
            keys += key_fingerprints(read_text(os.path.join(h.root + "/etc/ssh", n), "") or "")
    present = [p for p in (CAPTURE_MARK, PRIMARY) if os.path.exists(h.root + p)]
    osrel = read_text(h.root + "/etc/os-release", "") or ""
    return live_gate(h.hostname or socket.gethostname(), osrel, h.version or sys.version_info, present, keys,
                     h.host_key), keys


def mode_host(label, h=LIVE):
    """The live host gate and the facts this run starts and ends from, each a condition: L1's paths by kind, mode,
    owner and size - never a file's content but the code's and the unit file's SHA-256 - its unit installed and
    stopped, its code the frozen row's, the Executor's key among root's, the drop-in TZ-49 installed, the client's
    pinned version, the floors, the clock; root's authorized keys printed, any but the Executor's reported and not
    gated. Every fact read under h.root and guarded: one the host does not yield fails its condition. Exit 4 where any
    condition fails."""
    assert label in ("before", "after"), "host takes before or after"
    gate, keys = is_live(h)
    for k, v in gate.items():
        out("%s: %s" % (k, "PASS" if v else "FAIL"))
    out("the host's keys: %s" % keys)
    assert all(gate.values()), "BLOCKED: not the live host"
    cond = {}
    for p, want in path_expect(label):
        st = file_state(h.root + p)
        cond["PATH %s" % p] = path_ok(st, want)
        out("PATH %s: %s" % (p, st))
    names = names_in(h.root + L1_VAR)
    out("L1's record: %s" % ("unreadable" if names is None else "%d names: %s" % (len(names), names)))
    rc, so, se = run_read(["systemctl", "show", L1_UNIT, "-p", "LoadState", "-p", "UnitFileState", "-p",
                           "ActiveState", "-p", "SubState", "-p", "Result", "-p", "ExecMainStatus", "-p", "NRestarts",
                           "-p", "MainPID", "-p", "InactiveEnterTimestamp"])
    props = dict(ln.split("=", 1) for ln in so.strip().split("\n") if "=" in ln)
    out("UNIT %s exit %s: %s" % (L1_UNIT, rc, "; ".join("%s=%s" % kv for kv in sorted(props.items())) or se.strip()))
    cond["the unit installed, enabled and not running"] = rc == 0 and unit_ok(props)
    cond["the unit file the frozen row's"] = sha_of(h.root + L1_UNIT_FILE) == L1_UNIT_SHA
    cond["L1's code the frozen row's"] = sha_of(h.root + L1_SVC + "/l1-bot.py") == L1_SHA
    cond["the staged copy the frozen row's"] = sha_of(l1_path()) == L1_SHA
    ak = key_fingerprints(read_text(h.root + AUTHORIZED_KEYS, "") or "")
    out("SSHD root's authorized keys: %d; the Executor's among them: %s; any other, reported and not gated: %s" % (
        len(ak), h.executor in ak, [x for x in ak if x != h.executor]))
    cond["the Executor's key among root's authorized keys"] = h.executor in ak
    cond["the sshd drop-in TZ-49's"] = sha_of(h.root + SSHD_DROPIN) == SSHD_SHA
    site = names_in(h.root + CLIENT_SITE)
    dists = None if site is None else [n for n in site if n.startswith("polymarket_client-")]
    out("CLIENT %s" % ("unreadable" if dists is None else dists))
    cond["the client polymarket-client 0.20.0 alone"] = dists == [CLIENT_DIST]
    mem = {}
    for ln in (read_text(h.root + "/proc/meminfo", "") or "").split("\n"):
        f = ln.split()
        if len(f) >= 2 and f[0].endswith(":") and f[1].isdigit():
            mem[f[0][:-1]] = int(f[1]) * 1024
    try:
        total, avail = fs_bytes(h.root + "/")
    except OSError:
        total, avail = -1, -1
    out("HOST %s: kernel %s; MemTotal %d MemAvailable %d SwapTotal %d SwapFree %d; / %d bytes, %d available" % (
        label, os.uname().release, mem.get("MemTotal", -1), mem.get("MemAvailable", -1), mem.get("SwapTotal", -1),
        mem.get("SwapFree", -1), total, avail))
    cond["MemAvailable at least %d" % h.mem_floor] = mem.get("MemAvailable", 0) >= h.mem_floor
    cond["/ available at least %d" % h.disk_floor] = avail >= h.disk_floor
    rc, so, se = run_read(["timedatectl", "show", "-p", "NTP", "-p", "NTPSynchronized", "-p", "TimeUSec"])
    out("CLOCK exit %s: %s" % (rc, "; ".join(x for x in so.split("\n") if x) or se.strip()))
    cond["the clock NTP-synchronized"] = rc == 0 and "NTPSynchronized=yes" in so.split("\n")
    for k, v in cond.items():
        out("HOST %s %s: %s" % (label, k, "PASS" if v else "FAIL"))
    ok = all(cond.values())
    out("HOST %s %s: %d of %d" % (label, "PASS" if ok else "FAIL", sum(cond.values()), len(cond)))
    return 0 if ok else 4


def mode_rt():
    gate, _keys = is_live()
    assert all(gate.values()), "BLOCKED: rt runs on the live host"
    assert not os.path.exists(RECORD), "BLOCKED: %s stands: the round trips run once" % RECORD
    l1 = load_l1()
    l1.MODE[0] = "prove"
    l1.assert_live()
    assert l1.floors(), "BLOCKED: below a floor"
    assert l1.ntp_synchronized(), "BLOCKED: the clock is not NTP-synchronized"
    k = l1.client()
    key_hex, acct = l1.load_session_key(l1.P), l1.load_account(l1.P)
    rec = asyncio.run(rt_flow(l1, acct, l1.Net, lambda: l1.Venue.open(k, k.PRODUCTION, key_hex, acct),
                              lambda net: l1.Chain(net, acct["wallet"])))
    data = (json.dumps(rec, sort_keys=True, indent=1, default=str) + "\n").encode()
    assert not ADDRESS_LIKE.search(data.decode("utf-8", "replace")), "the record holds an address-like string"
    nb = l1.write_private(RECORD, data)
    out("RT record %s: %d bytes, 0600, sha256 %s" % (RECORD, nb, sha256_bytes(data)))
    for ln in rt_lines(rec, l1.units):
        out(ln)
    out("RT lookups %d, requests %d (L1's counts)" % (l1.COUNTS["lookups"], l1.COUNTS["requests"]))
    return 0 if rec["pass"] else 4

# ---- the self-test -------------------------------------------------------------------------------------------------


class FakeNet:
    """The geoblock, gamma's listing and the CLOB's books, served from literals."""

    def __init__(self, geo, listing, books):
        self.geo, self.listing, self.books, self.calls, self.closed = geo, listing, books, [], False

    async def call(self, method, kind, path, body=None, timeout=15):
        self.calls.append((kind, path))
        if kind == "geo":
            return 200, json.dumps(self.geo).encode(), None
        if kind == "gamma":
            return 200, json.dumps(self.listing).encode(), None
        if kind == "clob" and path.startswith("/book?token_id="):
            b = self.books.get(path.split("=", 1)[1])
            return (200, json.dumps(b).encode(), None) if b is not None else (404, b"{}", None)
        return 404, b"", None

    async def close(self):
        self.closed = True


class FakeChain:
    def __init__(self, cash, allowance):
        self.c, self.a = cash, allowance

    async def cash(self):
        return self.c

    async def allowance(self, spender):
        return self.a.get(spender, 0)

    async def approved(self, token, operator):
        return True


class FakeVenue:
    """The session key's venue as engine/l1-bot.py's Venue answers: an order placed rests and is listed, a cancel by
    id lists it gone; refuse makes the venue refuse every order in its own words; fill fills the next order whole."""

    def __init__(self, refuse=False, fill=False, chain=None):
        self.orders, self.n, self.refuse, self.fill, self.chain, self.placed = {}, 0, refuse, fill, chain, []
        self.balances, self.canceled_all, self.closed = {}, 0, False

    def is_session(self):
        return True

    async def closed_only(self):
        return False

    async def clob_cash(self):
        return self.chain.c

    async def open_orders(self, pages=20):
        return [dict(o) for o in self.orders.values()]

    async def place(self, tok, op, px, size, tick, perf=None):
        self.placed.append((tok, op, px, size, tick))
        if self.refuse:
            return {"result": "refused", "oid": None, "ms": 5, "words": "invalid_order: invalid order version"}
        self.n += 1
        oid = "0x" + "%064x" % self.n
        if self.fill:
            self.balances[tok] = self.balances.get(tok, 0) + size
            self.chain.c -= px * size * 10
            self.fill = False
            return {"result": "accepted matched", "oid": oid, "ms": 5, "words": None}
        self.orders[oid] = {"id": oid, "asset": tok, "side": op, "price": px, "size": size, "matched": 0,
                            "status": "LIVE"}
        return {"result": "live", "oid": oid, "ms": 5, "words": None}

    async def cancel(self, oids):
        got = {o for o in oids if self.orders.pop(o, None) is not None}
        return got, {o: "not found" for o in oids if o not in got}

    async def cancel_all(self):
        n = len(self.orders)
        self.orders.clear()
        self.canceled_all += 1
        return n, 0

    async def fills_of(self, cid, after_s, oids):
        return {}

    async def balance_of(self, kind, tok):
        assert kind == "v"
        return self.balances.get(tok, 0)

    async def close(self):
        self.closed = True


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    # the capture host's readings, TZ-72's instrument's under this TZ's names
    ok(number_reading([OWN_TZ, "CryptoTZ/TZ-60-k0-poly-third-look.md",
                       "CryptoReports/TZ-60-k0-poly-third-look-report.md", "CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoTZ/TZ-61-other.md"], OWN_TZ)[0]
       and not number_reading([OWN_TZ, "CryptoReports/TZ-61-v2-round-trip-report.md"], OWN_TZ)[0]
       and not number_reading(["CryptoTZ/TZ-62-km0-maker.md"], OWN_TZ)[0],
       "NUMBER: TZ-60's and TZ-62's files are other numbers'; this file absent - FAIL")
    kinds, br = refs_reading("a\tHEAD\nb\trefs/heads/main\nc\trefs/heads/tz-61-v2-round-trip\nd\trefs/pull/68/head\n"
                             "e\trefs/tags/rewardbook-streams-1796692600\n")
    ok(br and kinds == {"HEAD": 1, "refs/heads/main": 1, "refs/heads/tz-*": 1, "refs/pull/*/head": 1,
                        "refs/tags/rewardbook-streams-*": 1}, "refs: this TZ's branch, the kinds")
    ok(not refs_reading("c\trefs/heads/tz-60-k0-poly-third-look\nd\trefs/heads/tz-61a-v2-round-trip\n")[1],
       "refs: TZ-60's branch and a TZ-61a's name are not this TZ's")
    txt = ("**Revision string:** `%s`\n\n| `A1` — observation set | `229a944f2d51` |\n"
           "| `SYSTEM-MAP.md` | — | — | reported | self-reference; report the value you compute |\n"
           "| `a/b.py` | 1,135 | 50,928 | frozen | `%s` |\n" % (MAP_REVISION, "0" * 64))
    rev, anc, rows = map_reading(txt)
    ok(rev == [MAP_REVISION] and anc == {"A1": "229a944f2d51"} and rows[1] == ("a/b.py", "1,135", "50,928",
                                                                                "frozen", "0" * 64), "the map's rows")
    ok(DISK_FLOOR == 2000000000 + 2361691000, "the store's floor: the recorder's and one day of the consumer's drain")
    ok(reclaimable(WORK) and EARLIER == () and not reclaimable("/root/tz60-work") and not reclaimable("/root") and
       not reclaimable("/tmp/x/" + "0" * 8), "reclaimable: this TZ's tree alone")
    ok(masked("a 9238c066-0000-4000-8000-000000000001 b") == "a 9238c066... b" and
       utc(1796688000) == "2026-12-08T00:00:00Z" and iso(1796688000) == "2026-12-08T00:00:00Z",
       "a masked UUID, the instant")
    # the hook: the capture host's modes, as TZ-72's
    for p, why in ((policy("fingerprint", "socket.__new__", (None, socket.AF_INET)), "a socket in fingerprint"),
                   (policy("refs", "socket.getaddrinfo", ("example.com", 443, socket.AF_INET)), "a lookup"),
                   (policy("number", "subprocess.Popen", ("ssh", ["ssh"])), "ssh in number"),
                   (policy("fingerprint", "subprocess.Popen", ("git", ["git"])), "git in fingerprint"),
                   (policy("reclaim", "open", (FORENSICS + "/x", "w", None)), "a store write not exclusive"),
                   (policy("selftest", "open", ("/var/lib/km1-bot/state.json", "r", None)), "KM1's own tree"),
                   (policy("number", "open", ("/etc/kalshi-bot/km1/ed25519.key", "rb", None)), "KM1's key"),
                   (policy("refs", "os.listdir", ("/var/lib/btc-recorder",)), "a listing of the capture"),
                   (policy("number", "open", (ACCOUNT, "r", None)), "L1's record in a capture mode"),
                   (policy("selftest", "open", (SESSION_KEY, "r", None)), "the session key in selftest")):
        ok(p is not None, "the hook refuses " + why)
    ok(policy("reclaim", "open", (FORENSICS + "/x", "xb", None)) is None and
       policy("number", "subprocess.Popen", ("git", ["git"])) is None and
       policy("scratch", "open", (WORK + "/logs/x", "a", None)) is None, "the hook allows each capture mode its own")
    ok(all(policy(m, "open", (os.devnull, None, os.O_RDWR)) is None for m in CAPTURE_MODES + ("selftest", "host", "rt"))
       and policy("number", "open", ("/dev/sda", None, os.O_RDWR)) is not None,
       "the null device opened in every mode, a sink; no other device")
    # the hook: the live host's modes (TZ-61 section 2)
    ok(policy("rt", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET)) is None and
       policy("rt", "socket.getaddrinfo", ("api.telegram.org", 443, socket.AF_INET)) is not None and
       policy("rt", "socket.getaddrinfo", ("ws-subscriptions-clob.polymarket.com", 443, socket.AF_INET)) is not None
       and policy("rt", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET6)) is not None and
       policy("rt", "socket.getaddrinfo", ("data-api.polymarket.com", 443, socket.AF_INET)) is not None and
       policy("host", "socket.getaddrinfo", ("clob.polymarket.com", 443, socket.AF_INET)) is not None,
       "rt looks up its five hosts alone, in AF_INET; host none")
    ok(policy("rt", "socket.__new__", (None, socket.AF_INET)) is None and
       policy("rt", "socket.__new__", (None, socket.AF_INET6)) is not None and
       policy("selftest", "socket.__new__", (None, socket.AF_UNIX)) is None and
       policy("selftest", "socket.__new__", (None, socket.AF_INET)) is not None and
       policy("rt", "socket.connect", (None, ("104.18.1.1", 443))) is None and
       policy("rt", "socket.connect", (None, ("2606:4700::1", 443, 0, 0))) is not None,
       "rt: IPv4 sockets and connections alone; asyncio's self-pipe in rt and selftest")
    ok(policy("rt", "open", (SESSION_KEY, "r", None)) is None and
       policy("rt", "open", (L1_ETC + "/relayer-key", "r", None)) is not None and
       policy("rt", "open", (L1_ETC + "/telegram-token", "r", None)) is not None and
       policy("host", "open", (SESSION_KEY, "r", None)) is not None and
       policy("rt", "open", (SESSION_KEY, "w", None)) is not None and
       policy("rt", "os.listdir", (L1_ETC,)) is not None,
       "the session key the one credential opened, in rt alone, never written, its directory never listed")
    ok(policy("rt", "open", (RECORD, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is None and
       policy("rt", "open", (RECORD, None, os.O_WRONLY | os.O_CREAT | os.O_TRUNC)) is not None and
       policy("rt", "open", (STOP, None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is not None and
       policy("rt", "open", (L1_VAR + "/prove-2.json", None, os.O_WRONLY | os.O_CREAT | os.O_EXCL)) is not None and
       policy("rt", "open", (ACCOUNT, "r", None)) is None and policy("host", "open", (ACCOUNT, "w", None)) is not None
       and policy("host", "open", (STOP, "r", None)) is None and
       policy("rt", "os.remove", (STOP,)) is not None and policy("host", "os.mkdir", (WORK + "/x",)) is not None,
       "rt writes its record alone, by exclusive create; host writes nothing; neither touches the stop record")
    ok(policy("host", "subprocess.Popen", ("systemctl", ["systemctl"])) is None and
       policy("host", "subprocess.Popen", ("timedatectl", ["timedatectl"])) is None and
       policy("rt", "subprocess.Popen", ("timedatectl", ["timedatectl"])) is None and
       policy("rt", "subprocess.Popen", ("file", ["file"])) is None and
       policy("rt", "subprocess.Popen", ("systemctl", ["systemctl"])) is not None and
       policy("selftest", "subprocess.Popen", ("git", ["git"])) is not None,
       "host runs systemctl and timedatectl; rt timedatectl and file, as L1's prove; selftest nothing")
    # the live host's readings
    osr = 'PRETTY_NAME="Ubuntu 24.04.5 LTS"\nID=ubuntu\nVERSION_ID="24.04"\n'
    good = live_gate("vs-2348.example", osr, (3, 12, 3), [], [("ssh-rsa", "SHA256:x"), LIVE_HOST_KEY])
    ok(all(good.values()) and len(good) == 5, "LH1 to LH5 on the live host's facts")
    ok(not live_gate("vultr", osr, (3, 12, 3), [], [LIVE_HOST_KEY])["LH1 the name's first label"] and
       not live_gate("vs-2348", osr.replace("24.04", "22.04"), (3, 12, 3), [], [LIVE_HOST_KEY])["LH2 Ubuntu 24.04"]
       and not live_gate("vs-2348", osr, (3, 13, 0), [], [LIVE_HOST_KEY])["LH3 Python 3.12"] and
       not live_gate("vs-2348", osr, (3, 12, 3), [CAPTURE_MARK], [LIVE_HOST_KEY])[
           "LH4 no capture and no primary checkout"] and
       not live_gate("vs-2348", osr, (3, 12, 3), [], [("ssh-ed25519", "SHA256:y")])["LH5 its pinned host key"],
       "each LH fails on its own fact")
    ok(path_ok("file mode 0600 uid 0 bytes 67", "file mode 0600 uid 0 bytes 67") and
       path_ok("file mode 0600 uid 0 bytes 310", "file mode 0600 uid 0") and
       not path_ok("file mode 0644 uid 0 bytes 310", "file mode 0600 uid 0") and
       not path_ok("file mode 0600 uid 0 bytes 3100", "file mode 0600 uid 0 bytes 310") and
       path_ok("absent", "absent") and not path_ok("dir mode 0700 uid 0 bytes 4096", "absent") and
       path_ok("dir mode 0755 uid 0 bytes 4096", "dir"),
       "a path's state against its expectation: a prefix, word for word, or absent")
    pe = dict(path_expect("before"))
    ok(pe[RECORD] == "absent" and dict(path_expect("after"))[RECORD] == "file mode 0600 uid 0" and
       pe[SELFTEST_ROOT] == "absent" and pe[STOP] == "file mode 0600 uid 0" and len(path_expect("before")) == len(LS)
       and [p for p, _w in path_expect("before")] == list(LS), "LS's expectations: the record absent before, a file "
                                                               "after; the stop record standing; L1's test tree absent")
    ok(unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "inactive", "MainPID": "0"}) and
       unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "failed", "MainPID": "0"}) and
       not unit_ok({"LoadState": "loaded", "UnitFileState": "enabled", "ActiveState": "active", "MainPID": "88"}) and
       not unit_ok({"LoadState": "loaded", "UnitFileState": "disabled", "ActiveState": "inactive", "MainPID": "0"}),
       "L1's unit: installed, enabled and not running")
    import base64
    blob = b"\x00\x00\x00\x0bssh-ed25519" + b"\x01" * 36
    ok(key_fingerprints("ssh-ed25519 " + base64.b64encode(blob).decode() + " c") == [
        ("ssh-ed25519", "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("="))] and
       key_fingerprints("# a comment\n") == [], "a key's fingerprint")
    # the selection's readings
    t0 = 1796688000                                   # 2026-12-08 00:00:00 UTC
    ok(listing_path(t0) == "/markets/keyset?limit=100&closed=false&version=v2&end_date_min=2026-12-10T00%3A00%3A00Z"
                           "&order=volumeNum&ascending=false", "the listing's request")
    ok(thousandths("0.01") == 10 and thousandths(0.001) == 1 and thousandths("0.455") == 455 and
       thousandths("1") is None and thousandths("0") is None and thousandths("0.0005") is None and
       thousandths(True) is None and hundredths("5") == 500 and hundredths(20) == 2000 and
       hundredths("0.001") is None and hundredths("0") is None and epoch("2026-12-10T15:00:00Z") == t0 + 2 * 86400 +
       15 * 3600 and epoch("2026-12-10") is None, "prices, sizes and instants as the venue writes them")
    V2A = str((7 << 200) | 3)
    V2B = str(5 << 200)
    CTFA = str(int("a1" * 32, 16))

    def kind_of(member):                              # a stand-in for L1's, until L1 is loaded below
        return "v" if all(int(x) & (((1 << 64) - 1) << 40) == 0 for x in member["token_ids"]) else "c"

    def doc(**kw):
        d = {"version": "v2", "active": True, "closed": False, "acceptingOrders": True, "enableOrderBook": True,
             "tradingEligible": True, "negRisk": False, "positionIds": [V2A, V2B],
             "clobTokenIds": json.dumps([V2A, V2B]), "orderPriceMinTickSize": 0.01, "orderMinSize": 5,
             "endDate": "2026-12-31T12:00:00Z", "conditionId": "0x" + "ab" * 32, "slug": "will-x", "id": "7"}
        d.update(kw)
        return d

    k1, w1, f1 = doc_kind(doc(), t0, kind_of)
    ok(k1 == "v" and w1 == "ok" and f1["tick"] == 10 and f1["size"] == 500 and f1["toks"] == [V2A, V2B] and
       f1["neg_risk"] is False and doc_kind(doc(negRisk=True), t0, kind_of)[0] == "v-nr",
       "a V2 market: v; negative-risk: v-nr")
    fails = (("version", doc(version="v1")), ("state", doc(closed=True)), ("state", doc(acceptingOrders=False)),
             ("state", doc(tradingEligible=None)), ("a game's market", doc(secondsDelay=1)),
             ("a game's market", doc(gameStartTime="2026-12-08 03:05:00+00")), ("negRisk", doc(negRisk=None)),
             ("positionIds", doc(positionIds=[V2A])), ("not V2 position IDs", doc(positionIds=[CTFA, V2B],
                                                                                 clobTokenIds=json.dumps([CTFA, V2B]))),
             ("clobTokenIds", doc(clobTokenIds=json.dumps([V2B, V2A]))), ("tick", doc(orderPriceMinTickSize=0.1)),
             ("minimum size", doc(orderMinSize=50)), ("minimum size", doc(orderMinSize=0.5)),
             ("end", doc(endDate="2026-12-09T23:59:59Z")), ("conditionId", doc(conditionId="0x12")),
             ("slug", doc(slug="")), ("shape", "x"))
    ok([w for w, d in fails if doc_kind(d, t0, kind_of)[1] != w] == [], "each document test fails on its own field")
    ok(doc_kind(doc(endDate="2026-12-10T00:00:00Z"), t0, kind_of)[0] == "v", "an end exactly two days on qualifies")
    bk = {"bids": [{"price": "0.02", "size": "100"}, {"price": "0.43", "size": "12.5"}],
          "asks": [{"price": "0.99", "size": "3"}, {"price": "0.47", "size": "10"}], "tick_size": "0.01",
          "min_order_size": "5", "neg_risk": False, "version": "v2"}
    b1 = book_facts(bk)
    ok(b1 == {"bid": 430, "ask": 470, "tick": 10, "size": 500, "neg_risk": False, "version": "v2"} and
       book_verdict(b1, f1) == (True, "ok"), "a book: its best bid the most and its best ask the least; it qualifies")
    bv = (("book version", dict(bk, version="v1")), ("book negative risk", dict(bk, neg_risk=True)),
          ("book tick", dict(bk, tick_size="0.1")), ("book minimum size", dict(bk, min_order_size="50")),
          ("no bid of 0.05", dict(bk, bids=[{"price": "0.04", "size": "1"}])), ("no bid of 0.05", dict(bk, bids=[])),
          ("an ask at the tick", dict(bk, asks=[{"price": "0.01", "size": "1"}])), ("book unreadable", None),
          ("book unreadable", dict(bk, bids=[{"price": "x", "size": "1"}])))
    ok([w for w, b in bv if book_verdict(book_facts(b) if b is not None else None, f1)[1] != w] == [],
       "each book test fails on its own field")
    ok(book_verdict(book_facts(dict(bk, asks=[])), f1) == (True, "ok") and
       book_verdict(book_facts(dict(bk, tick_size="0.001", asks=[{"price": "0.002", "size": "1"}])), f1) ==
       (True, "ok"),
       "no ask crosses nothing; at a tick of 0.001 an ask at 0.002 crosses nothing")
    mm = market_of(dict(f1, oi=1, i=3), "v")
    ok(mm.toks == [V2B, V2A] and mm.min_order == 500 and mm.book.tick == 10 and mm.cid == "0x" + "ab" * 32 and
       mm.kind == "v" and mm.slug == "will-x", "the market as round_trip reads it: the chosen token first")
    sh = shown(dict(f1, oi=1, i=3))
    ok(sh["cid"] == "0xabababab..." and all(len(t) == 15 for t in sh["toks"]) and
       not ADDRESS_LIKE.search(json.dumps(sh)),
       "a chosen market as the record keeps it: no full condition id")
    fr = {"session": True, "closed_only": False, "allowance": {"c": 1 << 256, "n": 1 << 256, "v": (1 << 256) - 1},
          "cash": 26940000, "open": 0}
    acct = {"valid_until": t0 + 162 * 86400}
    ok(all(ready61(fr, acct, t0, 1 << 255).values()) and len(ready61(fr, acct, t0, 1 << 255)) == 6,
       "G-READY: six checks hold")
    ok(not all(ready61(dict(fr, allowance={"v": 10 ** 6}), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, cash=CASH_MIN - 1), acct, t0, 1 << 255).values()) and
       all(ready61(dict(fr, cash=CASH_MIN), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, open=1), acct, t0, 1 << 255).values()) and
       not all(ready61(fr, {"valid_until": t0 + 6 * 86400}, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, closed_only=True), acct, t0, 1 << 255).values()) and
       not all(ready61(dict(fr, session=False), acct, t0, 1 << 255).values()), "G-READY: each check fails on its own")
    # the capture host's copies into the store - every file write of the self-test, before L1 is loaded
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
    # host under its own audit policy, on a live host's tree of its own, its processes stood in by scripts on PATH
    # alone (map section 7 items 219 and 240): every fact holding before and after, then four facts the host does not
    # yield - each failing its condition, none ending the read
    ok(sha256_bytes(L1_UNIT_TEXT.encode()) == L1_UNIT_SHA and sha256_bytes(SSHD_TEXT.encode()) == SSHD_SHA,
       "the unit file's and the drop-in's texts: their frozen bytes")
    lv, bindir = TMP + "/live", TMP + "/bin"

    def put(path, data, mode):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "xb") as fh:
            fh.write(data)
        os.chmod(path, mode)

    def key_line(seed, name):
        import base64
        line = "ssh-ed25519 %s %s\n" % (base64.b64encode(b"\x00\x00\x00\x0bssh-ed25519\x00\x00\x00\x20" +
                                                         bytes([seed]) * 32).decode(), name)
        return line, key_fingerprints(line)[0]

    host_line, host_fp = key_line(5, "root@" + LIVE_HOSTNAME)
    exec_line, exec_fp = key_line(7, "executor")
    other_line, other_fp = key_line(9, "other")
    for d, m in ((L1_ETC, 0o700), (L1_VAR, 0o700), (L1_SVC, 0o700), (L1_ENV, 0o755), (WORK, 0o755),
                 (CLIENT_SITE + "/" + CLIENT_DIST, 0o755)):
        os.makedirs(lv + d, exist_ok=True)
        os.chmod(lv + d, m)
    put(lv + SESSION_KEY, b"0x" + b"1" * 64 + b"\n", 0o600)
    for name in ("relayer-key", "telegram-token", "chat-id"):
        put(lv + L1_ETC + "/" + name, b"x\n", 0o600)
    put(lv + ACCOUNT, b"{}\n", 0o600)
    put(lv + STOP, b"{}\n", 0o600)
    with open(l1_path(), "rb") as fh:
        put(lv + L1_SVC + "/l1-bot.py", fh.read(), 0o600)
    put(lv + L1_UNIT_FILE, L1_UNIT_TEXT.encode(), 0o644)
    put(lv + SSHD_DROPIN, SSHD_TEXT.encode(), 0o644)
    put(lv + "/etc/ssh/ssh_host_ed25519_key.pub", host_line.encode(), 0o644)
    put(lv + "/etc/os-release", b'NAME="Ubuntu"\nVERSION_ID="24.04"\nID=ubuntu\n', 0o644)
    put(lv + AUTHORIZED_KEYS, (exec_line + other_line).encode(), 0o600)
    put(lv + "/proc/meminfo", b"MemTotal: 1898892 kB\nMemAvailable: 1421640 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n",
        0o644)
    put(bindir + "/systemctl", b"#!/bin/sh\nprintf 'LoadState=loaded\\nUnitFileState=enabled\\nActiveState=failed\\n"
                               b"SubState=failed\\nResult=exit-code\\nExecMainStatus=3\\nNRestarts=0\\nMainPID=0\\n'\n",
        0o755)
    put(bindir + "/timedatectl", b"#!/bin/sh\nprintf 'NTP=yes\\nNTPSynchronized=yes\\n'\n", 0o755)
    hv = types.SimpleNamespace(root=lv, hostname=LIVE_HOSTNAME, version=(3, 12), host_key=host_fp, executor=exec_fp,
                               mem_floor=1, disk_floor=1)

    def host_run(label):
        """mode_host under host's own policy, PATH its stand-ins alone, its lines kept out of the self-test's log."""
        path0, so0 = os.environ.get("PATH"), sys.stdout
        os.environ["PATH"], sys.stdout, MODE[0] = bindir, io.StringIO(), "host"
        try:
            rc = mode_host(label, hv)
            return rc, sys.stdout.getvalue()
        finally:
            MODE[0], sys.stdout = "selftest", so0
            if path0 is None:
                del os.environ["PATH"]
            else:
                os.environ["PATH"] = path0

    def host_failed(text, label):
        return sorted(ln.split("] HOST %s " % label, 1)[1][:-len(": FAIL")] for ln in text.split("\n")
                      if "] HOST %s " % label in ln and ln.endswith(": FAIL"))

    rc_b, txt_b = host_run("before")
    ok(rc_b == 0 and "HOST before PASS: 24 of 24" in txt_b and "LH5 its pinned host key: PASS" in txt_b and
       "the Executor's among them: True; any other, reported and not gated: [('ssh-ed25519', '%s')]" % other_fp[1]
       in txt_b and "CLOCK exit 0: NTP=yes; NTPSynchronized=yes" in txt_b,
       "host before, under its own policy on a tree of its own: 24 of 24, another key reported and not gated")
    put(lv + RECORD, b"{}\n", 0o600)
    rc_a, txt_a = host_run("after")
    ok(rc_a == 0 and "HOST after PASS: 24 of 24" in txt_a, "host after: the record a file 0600, 24 of 24")
    os.chmod(lv + STOP, 0o644)
    os.remove(lv + SSHD_DROPIN)
    shutil.rmtree(lv + CLIENT_SITE)
    os.remove(bindir + "/timedatectl")
    os.remove(lv + AUTHORIZED_KEYS)
    put(lv + AUTHORIZED_KEYS, other_line.encode(), 0o600)
    rc_g, txt_g = host_run("after")
    ok(rc_g == 4 and "HOST after FAIL: 19 of 24" in txt_g and host_failed(txt_g, "after") ==
       sorted(["PATH " + STOP, "the sshd drop-in TZ-49's", "the client polymarket-client 0.20.0 alone",
               "the clock NTP-synchronized", "the Executor's key among root's authorized keys"]) and
       "CLIENT unreadable" in txt_g and "CLOCK exit None: unreadable: FileNotFoundError" in txt_g,
       "facts the host does not yield - a mode, a file, a directory, a command, a key - each failing its condition, "
       "none ending the read")
    shutil.rmtree(TMP)
    # L1's own code, loaded from beside this file by its SHA-256: no file is written from here on
    l1 = load_l1()
    l1.MODE[0] = "selftest"
    ok(l1.SELF_SHA == L1_SHA and l1.MEM_FLOOR == LIVE_MEM_FLOOR and l1.DISK_FLOOR == LIVE_DISK_FLOOR and
       set(NET_HOSTS) == {l1.GEO_HOST, l1.CLOB_HOST, l1.GAMMA_HOST, l1.RELAYER_HOST, l1.RPC_HOST} and
       l1.SDK_VERSION == "0.20.0" and l1.L1_ETC == L1_ETC and l1.L1_VAR == L1_VAR and l1.SVC == L1_SVC and
       l1.P.key == SESSION_KEY and l1.P.account == ACCOUNT and l1.P.stop == STOP and l1.UNIT == L1_UNIT and
       l1.LIVE_HOSTNAME == LIVE_HOSTNAME and l1.LIVE_HOST_KEY == LIVE_HOST_KEY and l1.C.seen_reads == 10,
       "L1's file at the frozen row's bytes: its floors, hosts, client, paths, unit and host identity this file's")
    ok(l1.kind_of({"token_ids": [V2A, V2B], "neg_risk": True}) == "v" and
       l1.kind_of({"token_ids": [CTFA, CTFA], "neg_risk": True}) == "n" and
       [w for w, d in fails if doc_kind(d, t0, l1.kind_of)[1] != w] == [] and
       doc_kind(doc(), t0, l1.kind_of)[0] == "v", "L1's kind_of: V2 position IDs by their reserved bits; "
                                                    "the document tests by it")
    ok(l1.price_text(10, 10) == "0.01" and l1.price_text(1, 1) == "0.001" and l1.size_text(500) == "5.00" and
       l1.reserve_of("BUY", 10, SIZE_MAX) == CASH_MIN, "L1's order texts at this run's prices and sizes; the largest "
                                                       "reserve CASH_MIN")
    bad = "0x" + "cd" * 20
    ok(l1.said("refused for " + bad + " key 019a2b3c-4d5e-6f70-8192-a3b4c5d6e7f8") == "refused for 0x… key <uuid>",
       "L1's said masks an address and a UUID")
    l1.C.seen_gap_s = 0.0                 # the stand-in lists an order at once and its cancel at once

    def listing_of(*docs_):
        return {"markets": list(docs_), "next_cursor": None}

    V3A, V3B = str((9 << 200) | 1), str(11 << 200)
    V4A, V4B = str((13 << 200) | 7), str(17 << 200)
    d_v = doc(slug="a-v2", positionIds=[V2A, V2B], clobTokenIds=json.dumps([V2A, V2B]))
    d_thin = doc(slug="b-thin", positionIds=[V4A, V4B], clobTokenIds=json.dumps([V4A, V4B]))
    d_nr = doc(slug="c-nr", negRisk=True, positionIds=[V3A, V3B], clobTokenIds=json.dumps([V3A, V3B]),
               orderPriceMinTickSize=0.001, conditionId="0x" + "cd" * 32)
    d_ctf = doc(slug="d-v1", version="v1")
    books = {V2A: dict(bk, bids=[{"price": "0.03", "size": "9"}]), V2B: bk,
             V3A: dict(bk, tick_size="0.001", neg_risk=True), V4A: dict(bk, bids=[]), V4B: dict(bk, bids=[])}
    geo_ok = {"blocked": False, "country": "BG", "ip": "192.0.2.1", "region": "22"}

    def run_flow(listing, venue_kw=None, geo=geo_ok, allowance_v=(1 << 256) - 1, cash=26940000, bks=None):
        chain = FakeChain(cash, {l1.EXCHANGES["c"]: (1 << 256) - 1, l1.EXCHANGES["n"]: (1 << 256) - 1,
                                 l1.EXCHANGES["v"]: allowance_v})
        venue = FakeVenue(chain=chain, **(venue_kw or {}))
        net = FakeNet(geo, listing, books if bks is None else bks)
        clock = [t0]

        def tick():
            clock[0] += 1
            return clock[0]

        async def vopen():
            return venue
        rec = asyncio.run(rt_flow(l1, {"valid_until": t0 + 162 * 86400, "wallet": "0x" + "ee" * 20},
                                  lambda: net, vopen, lambda _n: chain, clock=tick))
        return rec, venue, net

    rec, venue, net = run_flow(listing_of(d_ctf, d_v, d_thin, d_nr))
    ok(rec["pass"] and rec["gates"] == {"G-GEO": True, "G-READY": True, "G-SELECT": True, "G-RT-V": True,
                                        "G-RT-VNR": True, "G-V2BAL": True, "G-CLEAN": True}
       and rec["orders"] == 2 and venue.canceled_all == 1 and venue.closed and net.closed,
       "both kinds: two round trips through L1's round_trip, every gate PASS, cancel_all on the way out")
    ok(venue.placed == [(V2B, "BUY", 10, 500, 10), (V3A, "BUY", 1, 500, 1)] and
       rec["select"]["chosen"]["v"]["oi"] == 1 and rec["select"]["chosen"]["v-nr"]["oi"] == 0 and
       rec["select"]["books"] == {"v": 2, "v-nr": 1} and [r["why"] for r in rec["select"]["considered"]] ==
       ["version", "ok", "its kind chosen already", "ok"] and len(net.calls) == 5,
       "the selection: a v1 document passed over; the V2 market's first token without a bid of 0.05, its second "
       "chosen; a second V2 market passed over unread; the negative-risk market's first token; the walk ends once "
       "both kinds are chosen; each order a buy at the tick")
    ok(all(r["checks"] == {"placed live": True, "seen in the wallet's open orders": True, "cancelled by its id": True,
                           "seen gone from them": True, "no fill in its trades": True,
                           "the wallet's pUSD on chain unchanged": True} for r in rec["rt"].values()) and
       rec["v2_balance"] == {"v": {"before": 0, "after": 0}, "v-nr": {"before": 0, "after": 0}},
       "L1's six checks per kind, and the V2 balance read before and after")
    text = json.dumps(rec, sort_keys=True, default=str)
    lines = rt_lines(rec, l1.units)
    ok(not ADDRESS_LIKE.search(text) and not ADDRESS_LIKE.search("\n".join(lines)) and
       lines[-1].startswith("G-RT61 PASS; orders placed 2"), "the record and its lines: no address, no full id")
    rec, venue, net = run_flow(listing_of(d_v, d_thin))
    ok(rec["pass"] and rec["gates"]["G-RT-VNR"] is None and rec["orders"] == 1 and
       any(x.startswith("RT G-RT-VNR: not read") for x in rt_lines(rec, l1.units)),
       "no negative-risk market qualified: G-RT-VNR not read, the run PASS on the V2 kind")
    rec, venue, net = run_flow(listing_of(d_v, d_nr), {"refuse": True})
    ok(not rec["pass"] and not rec["gates"]["G-RT-V"] and "v-nr" not in rec["rt"] and rec.get("stopped") and
       venue.placed == [(V2B, "BUY", 10, 500, 10)] and rec["orders"] == 0 and
       rec["rt"]["v"]["placements"][0]["words"] == "invalid_order: invalid order version",
       "the venue refuses the V2 order: its words kept, no other order sent, FAIL")
    rec, venue, net = run_flow(listing_of(d_v), {"fill": True})
    ok(not rec["pass"] and not rec["gates"]["G-RT-V"] and not rec["gates"]["G-V2BAL"] and
       rec["v2_balance"]["v"] == {"before": 0, "after": 500}, "a fill: G-RT and G-V2BAL FAIL")
    rec, venue, net = run_flow(listing_of(d_v), geo=dict(geo_ok, blocked=True))
    ok(not rec["pass"] and rec["gates"]["G-GEO"] is False and venue.placed == [] and venue.canceled_all == 0 and
       [k for k, _p in net.calls] == ["geo"], "a geoblock read of blocked: no venue opened, nothing sent")
    rec, venue, net = run_flow(listing_of(d_v), allowance_v=10 ** 6)
    ok(not rec["pass"] and rec["gates"]["G-READY"] is False and venue.placed == [] and venue.canceled_all == 1 and
       [k for k, _p in net.calls] == ["geo"], "the V2 exchange's allowance short: no selection, no order")
    rec, venue, net = run_flow(listing_of(d_thin, d_ctf), bks=books)
    ok(not rec["pass"] and rec["gates"]["G-SELECT"] is False and venue.placed == [],
       "no V2 market's book qualifies: G-SELECT FAIL, no order")
    many = [doc(slug="m%d" % i, positionIds=[V4A, V4B], clobTokenIds=json.dumps([V4A, V4B])) for i in range(7)]
    rec, venue, net = run_flow(listing_of(*many))
    ok(rec["select"]["books"]["v"] == BOOKS_MAX and sum(1 for _k, p in net.calls if p.startswith("/book")) == BOOKS_MAX
       and rec["select"]["considered"][-1]["why"] == "its kind's books read: %d" % BOOKS_MAX,
       "at most BOOKS_MAX books read a kind")
    MODE[0], l1.MODE[0] = "rt", "prove"
    try:
        rec, venue, net = run_flow(listing_of(d_ctf, d_v, d_thin, d_nr))
    finally:
        MODE[0], l1.MODE[0] = "selftest", "selftest"
    ok(rec["pass"] and rec["orders"] == 2 and "error" not in rec and venue.canceled_all == 1 and venue.closed,
       "rt's flow under rt's own audit policy and L1's prove's: both kinds, every gate PASS, nothing refused")
    out("SELFTEST %s: %d checks, %d passed; refused by the hook: %d" % (
        "PASS" if n[0] == n[1] else "FAIL", n[0], n[1], len(REFUSED)))
    return 0 if n[0] == n[1] else 1

# ---- main -----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, mode_fingerprint), "number": (0, mode_number), "refs": (0, mode_refs),
         "scratch": (1, mode_scratch), "reclaim": (-1, mode_reclaim), "selftest": (0, mode_selftest),
         "host": (1, mode_host), "rt": (0, mode_rt)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    MODE[0] = mode
    assert os.getcwd() == WORK, "run from %s" % WORK
    out("TZ-61 %s %s %s, python %s" % (PYFILE, mode, masked(" ".join(args)), sys.version.split()[0]))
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
