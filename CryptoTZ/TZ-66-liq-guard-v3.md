# TZ-66 — the liquidation guard, its third version: «Детали», a card for each open position whose quote opens with its arrow; every trade followed from its opening to its close — told when opened, added to, cut or given margin, and closed with its result after fees and funding read from Binance's own fills — into a record with three months of history and «Итоги», the success rate and what the record shows; the margin to add kept in every alarm's preview beside a button that copies it, the Binance button gone; «Сторож активен» at 10:00 in Batumi; a pinned live panel — the second version replaced on the capture host, and the third's request paths, views and look proved by its own code before it starts, the positions watched by the prove while the Boss answers

**Canonical filename:** `TZ-66-liq-guard-v3.md`. The committed file takes this name and no other.

**Executor model: Claude Opus 5.5.** A running guard of the Boss's money replaced, an alarm on his phone, a unit that outlives the run.

**Required System Map revision:** `2026-12-04-a` — **it ships with this TZ, in the same upload**, and moves no row of map §0: it opens §9 rows O10 and O11 and §7 item 230, marks item 198 specified by this TZ, and names `TZ-66` and `TZ-67` in §1's row of `CryptoTZ/`. **This TZ's merge replaces one `frozen` row — `guard/liq-guard.py` — and adds one, `research/tz66-liq-guard-v3.py`; the verdict's revision carries them.** No other uploaded TZ waits to run (CANON hard rule 17). **The unit file is the second version's, byte for byte, and is not touched.**

**Map sections this TZ rests on**, copied from §10's C8 (map §7 item 174): §0, the fingerprint gate and its table; §1, the repository; §3, the units and the trees on the host; §6, its rows host, host identity for TZ host gates, language, git remote, egress, disk, disk floors and caps, memory, process supervision, sandbox limit — destructive actions, and harness — background output; §7 items 86, 91, 95, 115, 118, 137, 138, 144, 167, 174, 176, 195, 196, 197, 198 and 230; §9 rows O10 and O11.

**Required anchors**, from map §0. A mismatch on any one is BLOCKED before any work:

| anchor | required |
|---|---|
| `A1` — observation set | `229a944f2d51` |
| `A2` — collector | `6c5089330629` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` |
| `A4` — executor contract | `6ac6e10aeabc` |
| `A5` — recorder | `0f6c90451cbd` |
| `A6` — pricer | `729f0bcdbee3` |

**Written authorization (contract §10).** From the capture host, every connection IPv4 (`V4HTTPS.connect`, Appendix A lines 272 to 276), by `guard/liq-guard.py`'s modes and nothing else: **Binance, with the Boss's key, GET reads alone** — `fapi.binance.com`'s `/fapi/v1/time`, unsigned; its `/fapi/v3/positionRisk` — `/fapi/v2/positionRisk` where v3 answers `404` — `/fapi/v1/leverageBracket`, and **since this TZ** `/fapi/v3/account`, `/fapi/v1/openAlgoOrders`, `/fapi/v1/openOrders`, `/fapi/v1/userTrades`, `/fapi/v1/income` and `/fapi/v1/forceOrders`, signed (`Binance`, lines 339 to 445); **since this TZ, unsigned:** `/fapi/v1/klines` — daily candles, `250` a coin — and `/fapi/v1/ticker/price`, read only where a fee was paid in another asset (`Binance.klines`, `Binance.ticker`, lines 439 to 441 and lines 443 to 445); and `api.binance.com`'s `/sapi/v1/account/apiRestrictions`, signed. **No order, no transfer, no change of margin, leverage or any setting — no request to Binance but these GETs** — and **with a key that can read and nothing else**, its permissions read by the guard itself and every other key refused, as TZ-54 and TZ-55 proved them. **Pushover**, `api.pushover.net`, as TZ-55 authorized it: `/1/users/validate.json`, `/1/messages.json`, `/1/receipts/<receipt>.json` and its `cancel.json`. **Telegram**, `api.telegram.org`, the guard's own bot: `getMe`, `getUpdates`, `sendMessage` — since this TZ with `message_effect_id` on a trade closed in profit — `editMessageText`, `answerCallbackQuery`, and **since this TZ** `pinChatMessage` and `unpinChatMessage` (`Telegram`, lines 491 to 533). **`hc-ping.com`**, the dead-man's ping. Headers as TZ-55 fixed them: `User-Agent: btc-5m-twap-liq-guard` on every request (`Net._call`, lines 296 to 321); `Accept: application/json` and, signed, `X-MBX-APIKEY` at Binance (`Binance._get`, lines 344 to 351); `Content-Type: application/x-www-form-urlencoded` on Pushover's POSTs and `application/json` on Telegram's. **No other venue, exchange or key is called by this TZ, no credential is made or typed, and the live host and the Kalshi host are not reached.**

**Before EXECUTE.** The Boss approves the canvas «Сторож v3 — Детали, сделки, итоги» — the views this file sends, drawn from its own texts — or writes what to change, and the Architect sends a corrected TZ before any upload. **No new credential:** the key, the tokens and the chat are the second version's. **He is at his phone for the run's middle half hour:** he answers «да» or «нет» twice — to «Детали» of his own positions and to four examples — and acknowledges the test alarm (§3 step 9). **The prove reads his positions and calls their stages itself while he answers** (§1.10; map §7 item 198).

**When: at any hour he is awake.** The third version runs from then on.

---

## 0. The readiness, the files and the host

### 0.0 The readiness, then the work tree

After contract §1 steps 1 and 2, and before anything else, in the session — verbatim, read-only:

```
/root/tz04a-env/venv/bin/python -B - <<'EOF2'
import os, time
now = int(time.time())
v = os.statvfs("/var/lib"); free = v.f_bavail * v.f_frsize
with open("/proc/meminfo", encoding="utf-8") as fh:
    mem = [int(ln.split()[1]) * 1024 for ln in fh if ln.startswith("MemAvailable:")][0]
ready = free >= 7450000000 and mem >= 100663296
print("ready=%d: %d bytes free on /var/lib, 7450000000 needed; MemAvailable %d, 100663296 needed; at %d %s" % (ready, free, mem, now, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))))
EOF2
```

**The two floors, each derived from map §6 as TZ-55 derived them:** `7,450,000,000` free bytes — the reclaim's floor at §9, `7,400,000,000`, and this session's writes, at most `50,000,000`; `100,663,296` bytes of `MemAvailable` — the unit's `MemoryMax`, `96` MiB.

**`ready=1` begins the run. `ready=0`, or a read without its `ready=` line, begins nothing:** no directory is made and no report is written — this TZ has not executed (CANON hard rule 5) — and the Executor gives the Boss the line as printed and, in one line in Russian, that `EXECUTE TZ-66` is sent again an hour later. This is not BLOCKED and owes no report (contract §5). Then `mkdir /root/tz66-work /root/tz66-work/logs; echo "exit=$?"` — `exit=0` proves neither existed; anything else is BLOCKED — and the readiness read again into `logs/00-ready.log`. **From here every command's output goes to a log under `/root/tz66-work/logs/`, one file per step, under the names §3 fixes; nothing to the session's scratchpad** but §9's last block (map §7 item 118).

Four abbreviations, written out in full in every block handed to the Boss:

- **`P`** — `nice -n 19 /root/tz04a-env/venv/bin/python -B`.
- **`C M NN`** — the checker's mode `M`: `cd /root/tz66-work && { date -u +%FT%T.%NZ; P /root/tz66-work/stage/research/tz66-liq-guard-v3.py M; echo "exit=$?"; } >> /root/tz66-work/logs/NN.log 2>&1; tail -n 60 /root/tz66-work/logs/NN.log`. The checker asserts it runs from `/root/tz66-work`.
- **`G M NN`** — the third version's mode `M` from the stage: the same with `/root/tz04a-env/venv/bin/python -B /root/tz66-work/stage/guard/liq-guard.py M`, without `nice`.
- **`S`** — the scratchpad directory the session's system prompt names.

### 0.1 The files, staged

**The checker is TZ-55's, renamed:** `research/tz55-liq-guard-v2.py` read from `main`, at its map §0 hash, changed by the edits below, each asserted to occur the number of times it names — so that its capture-host modes, `fingerprint`, `number`, `refs`, `scratch` and `reclaim`, run under this TZ's number, paths and map revision; it reaches no host but GitHub's through `git`. **The guard and B-DEPLOY are this file's Appendices A and B**, each extracted by its fence and the next line that is a fence alone. **The unit file and ADV-3's file are `main`'s own**, read by `git show` at their map §0 hashes: the unit file is staged for B-DEPLOY's comparison and not changed; ADV-3's file is installed beside the guard, which loads the rule's own functions from it (§1.5). **On the branch, the guard replaces the second version's**, read first at TZ-55's hash. **This script, verbatim**, its first argument the destination and its second `stage` — five files — or `branch` — the branch's two — its output into `logs/01-stage.log`:

```
/root/tz04a-env/venv/bin/python -B - /root/tz66-work/stage stage <<'EOF3'
import hashlib, os, subprocess, sys
REPO = "/root/btc-5m-twap"
TZ = REPO + "/CryptoTZ/TZ-66-liq-guard-v3.md"
DEST, WHAT = sys.argv[1], sys.argv[2]
assert WHAT in ("stage", "branch"), WHAT
WANT = {
    "research/tz66-liq-guard-v3.py": "9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681",
    "guard/liq-guard.py": "2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a",
    "deploy/systemd/liq-guard.service": "11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157",
    "advisor/adv3.py": "81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1",
    "b-deploy.sh": "1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c"}
SECOND = {"guard/liq-guard.py": "6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a"}
FILES = {"branch": ("research/tz66-liq-guard-v3.py", "guard/liq-guard.py"),
         "stage": ("research/tz66-liq-guard-v3.py", "guard/liq-guard.py", "deploy/systemd/liq-guard.service",
                   "advisor/adv3.py", "b-deploy.sh")}


def fenced(fence):
    lines = open(TZ, encoding="utf-8").read().split("\n")
    i = lines.index(fence)
    j = lines.index("```", i + 1)
    return ("\n".join(lines[i + 1:j]) + "\n").encode("utf-8")


def on_main(rel):
    return subprocess.run(["git", "-C", REPO, "show", "origin/main:" + rel], capture_output=True, check=True).stdout


def checker():
    b = on_main("research/tz55-liq-guard-v2.py")
    assert hashlib.sha256(b).hexdigest() == "1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35", "base"
    t = b.decode("utf-8")
    EDITS = [
        ('"""TZ-55 - the liquidation guard\'s second version deployed on the capture host: this file is the first version\'s\n'
         "checker renamed, of which TZ-55 runs the capture host's modes alone - the fingerprint, the number, the refs, the\n"
         "scratch and the reclaim - and the self-test. The guard itself and every check of its own - its credentials, its\n"
         "request paths, its key's permissions, its alerts, its state under systemd - are guard/liq-guard.py's modes (TZ-55\n"
         "section 5). Every other mode of this file is TZ-51's, TZ-52's and TZ-53's, kept and tested; TZ-55 runs none.\n",
         '"""TZ-66 - the liquidation guard\'s third version deployed on the capture host: this file is the second version\'s\n'
         "checker renamed, of which TZ-66 runs the capture host's modes alone - the fingerprint, the number, the refs, the\n"
         "scratch and the reclaim - and the self-test. The guard itself and every check of its own - its request paths, its\n"
         "key's permissions, its views, its record, its state under systemd - are guard/liq-guard.py's modes (TZ-66 section\n"
         "5). Every other mode of this file is TZ-51's, TZ-52's and TZ-53's, kept and tested; TZ-66 runs none.\n", 1),
        ("TZ-55-liq-guard-v2", "TZ-66-liq-guard-v3", 3),
        ("tz-55-liq-guard-v2", "tz-66-liq-guard-v3", 1),
        ("tz55", "tz66", 21),
        ("TZ-55", "TZ-66", 7),
        ("ТЗ-55", "ТЗ-66", 3),
        ('MAP_REVISION = "2026-11-21-e"', 'MAP_REVISION = "2026-12-04-a"', 1),
        ('MAP_ROWS = {"frozen": 70, "tracked": 2, "reported": 1}', 'MAP_ROWS = {"frozen": 79, "tracked": 2, "reported": 1}', 1),
    ]
    for old, new, n in EDITS:
        assert t.count(old) == n, (old[:60], t.count(old), n)
        t = t.replace(old, new)
    return t.encode("utf-8")


data = {"research/tz66-liq-guard-v3.py": checker(),
        "guard/liq-guard.py": fenced("```python file=guard/liq-guard.py"),
        "deploy/systemd/liq-guard.service": on_main("deploy/systemd/liq-guard.service"),
        "advisor/adv3.py": on_main("advisor/adv3.py"),
        "b-deploy.sh": fenced("```bash file=b-deploy.sh")}
for rel in FILES[WHAT]:
    b = data[rel]
    assert hashlib.sha256(b).hexdigest() == WANT[rel], rel
    path = os.path.join(DEST, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        with open(path, "rb") as fh:
            old = fh.read()
        if old == b:
            state = "equal, kept"
        else:
            assert WHAT == "branch" and hashlib.sha256(old).hexdigest() == SECOND.get(rel), path + " exists with other bytes"
            with open(path, "wb") as fh:
                fh.write(b)
            state = "replaced the second version"
    else:
        with open(path, "xb") as fh:
            fh.write(b)
        state = "created"
    print(path, b.count(b"\n"), len(b), WANT[rel], state)
EOF3
```

| file | lines | bytes | SHA-256 |
|---|---|---|---|
| base: `research/tz55-liq-guard-v2.py` on `main`, map §0 | 3,323 | 188,383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` |
| `research/tz66-liq-guard-v3.py` — the checker | 3,323 | 188,377 | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` |
| `guard/liq-guard.py` — Appendix A, the guard's third version | 4,568 | 257,328 | `2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a` |
| `deploy/systemd/liq-guard.service` — `main`'s, map §0, unchanged | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `advisor/adv3.py` — `main`'s, map §0, ADV-3's only implementation | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `b-deploy.sh` — Appendix B | 148 | 8,843 | `1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c` |
| the second version on `main`: `guard/liq-guard.py`, map §0 | 2,772 | 148,628 | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` |

A failed assert or another hash is BLOCKED; on `stage` every line reads `created`. **`b-deploy.sh` is staged and never committed:** the report quotes it by this hash, and §9 keeps it in the forensic store.

### 0.2 Fingerprint

`C fingerprint 02-fingerprint` performs contract §1 steps 3 and 4 inside the checker against `SYSTEM-MAP.md` and the files of its §0 table in the primary checkout, and must print `FINGERPRINT PASS: revision 2026-12-04-a; anchors 6 of 6, 4 re-derived; rows 82: frozen 79 of 79 equal, tracked 2, reported 1; the signing page on main equal to TZ-50's Appendix B` (`mode_fingerprint`, the checker's lines 1087 to 1122). Anything else is BLOCKED — **a `main` without this revision of the map among them.**

### 0.3 Host gate

On the capture host, where the Executor runs (map §6, host), from `/root/btc-5m-twap`, output verbatim into `logs/03-host-gate.log`:

```
date -u; uptime -s
nproc; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
df -B1 --output=source,size,avail /var/lib/btc-recorder
find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit
grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl
/root/tz04a-env/venv/bin/python -c 'import sys; print(sys.version.split()[0])'
TZ=UTC systemctl show btc-recorder.service btc-rewardbook.service btc-rewardbook-archive.timer adv3-bot.service liq-guard.service -p Id -p LoadState -p ActiveState -p SubState -p UnitFileState -p NRestarts -p MainPID
sha256sum /root/liq-guard-svc/liq-guard.py /root/liq-guard-svc/liq-guard.service /etc/systemd/system/liq-guard.service
ls -la /root/liq-guard-svc /etc/liq-guard /var/lib/liq-guard
/root/tz04a-env/venv/bin/python -B /root/liq-guard-svc/liq-guard.py status
echo "global IPv4 addresses: $(ip -4 -o addr show scope global | wc -l)"; command -v ip df systemd-run install cmp sha256sum stat
```

- **H1** — `find` prints exactly one path. **H2** — `df` names source `/dev/vda2` and size `31612203008`, and `grep -c` prints at least `1`: with H1, map §6's host identity.
- **H3** — the interpreter prints `3.12.` (map §6, language).
- **H4** — **the second version is what runs:** `liq-guard.service` reads `LoadState=loaded`, `UnitFileState=enabled`, `ActiveState=active`; `sha256sum` prints `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` for the guard and `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` for both unit files; `/root/liq-guard-svc` holds no `adv3.py`; `/etc/liq-guard` holds `binance-key`, `binance-secret`, `pushover-user`, `pushover-token`, `tg-token` and `tg-chat`, each `0600`, root's. The other units' lines, the optional credentials' presence and `status`'s `dead_man` are recorded, not judged (map §7 items 86 and 195).
- **H5** — at least one global IPv4 address, **counted and never printed**, and the seven commands found.

Any of H1 to H5 failing is BLOCKED.

### 0.4 The number and the refs

Into `04-number.log`: `git -C /root/btc-5m-twap fetch origin`, then `C number 04-number`, which must print `NUMBER PASS - 2 of 2` — of the number `TZ-66`, this file alone under `CryptoTZ/` and no report (CANON hard rule 2) — and `C refs 04-number`, which must find no `refs/heads/tz-66-liq-guard-v3` on `origin`. Either failing is BLOCKED.

---

## 1. What this TZ decides

### 1.1 The Boss's specification of 2026-12-04, decided (map §7 item 230)

His points, in his words: "I am missing a (DETAILS) button. When pressed, it should display up-to-date information about my open trades!"; "THE DISPLAY MUST ABSOLUTELY BE A BLOCK WITH A DYNAMIC PANEL CONTAINING A DOWNWARD ARROW"; "IT MUST BE VISUALLY CLEAR AND EASY TO READ, USING COLOR-CODED ALERTS, SEPARATE LINES, AND COMPLETE INFORMATION ABOUT ALL ACTIVE TRADES!"; "IMPLEMENT TRACKING AND ANALYTICS FOR MY OPEN BINANCE FUTURES TRADES, so that we can calculate a success rate for the overall results!"; "We are keeping this logic and button" — «Статус»; "When I open a new trade, the watchdog does not actually send me a notification about the new trade."; "I DID NOT SEE A RECOMMENDATION IN THE ACTUAL CHAT NOTIFICATION INDICATING HOW MUCH ADDITIONAL MARGIN I NEED TO ADD!"; "The (Binance) button below the alert must be removed; I do not use it."; the morning notice "must arrive exactly at 10:00" and read "(🛡 Watchdog Active · 1 position · Everything is under control ♻️)"; "each trade is a card or block with an expandable section". **Found in the second version** — the Boss's specification of 2026-11-21, built by TZ-55 (map §7 item 196): it sends nothing when a position opens; its stage card put the margin under its table — below the notification's preview — and its edit to «Опасность миновала» dropped it, the hint shown only while ringing (`liq_card` at TZ-55's bytes); and its morning «Сторож запущен» is a restart — needrestart's after `unattended-upgrade`, about 06:00 to 06:30 UTC, 10:00 to 10:30 in Batumi (map §7 item 176). **The decisions** are §1.2 to §1.11. **The language:** every text the bot sends is Russian, as the second version's: his morning line is «🛡 Сторож активен · 1 позиция · Всё под контролем ♻️». **The guard still never trades, adds margin or holds a key that can** (CANON PART VII): **his automatic top-up is TZ-67** (§1.11).

### 1.2 «Детали» — a card a position, its quote opening with the arrow

**The keyboard** keeps every button and adds two: «Статус» · «Детали» / «Итоги» · «Настройки» / «Тест» · «Помощь» (`KEYBOARD`, lines 131 to 133). **«Статус» is the second version's, byte for byte** (`status_card`, lines 1039 to 1054). **«Детали»** sends a head — the time, the count, the account's equity and free balance from `/fapi/v3/account`, the open positions' PnL — and **one card a position, nearest the liquidation first** (`details_messages`, lines 1351 to 1368; `position_card`, lines 1294 to 1337): **three lines that read collapsed** — the side's colour, coin, side, leverage, margin type and age; **the risk line**, its colour the danger: ⚠️ 🚨 🆘 at the Boss's three stages, **🟡 beyond them where the distance is less than one ordinary day of the coin**, ✅ else, ♾ with no liquidation price (`risk_mark`, lines 1166 to 1174) — with the distance in the coin's ordinary days, ADV-3's `N` (§1.5); and the PnL, 📈 or 📉, from the entry and as ROE — **then Telegram's expandable quote**, whose arrow opens the rest: price, entry and break-even; liquidation; margin and size; **the margin to the target and the liquidation price it buys**; **the stop and the take-profit standing on Binance, a stop beyond the liquidation price flagged «за ликвидацией»** (`order_view`, lines 1192 to 1216; `orders_line`, lines 1245 to 1257) — Binance keeps conditional orders in its algo service since 2025-12-09, so they are read from `/fapi/v1/openAlgoOrders`, limit orders from `/fapi/v1/openOrders` (`parse_orders`, lines 1219 to 1242); the best and worst prices since the guard first read it; its adds, and those made in loss; and ADV-3's state for the coin (§1.5). **Cards fill a message to `3,900` characters and the rest go on in the next**, Telegram's limit `4,096`. **The last message's buttons:** «📋 XMR +90 USDT» for each of the three positions nearest the liquidation that is short of the target — Telegram's `copy_text`, one tap puts the sum on the clipboard for Binance's margin field — and «🔄 Обновить», which edits the view in place (`details_buttons`, lines 1371 to 1381; `Guard.details`, lines 2964 to 2983).

### 1.3 Every trade followed, and its result read from Binance

**A position is followed from the read that first shows it** (`Guard.track`, lines 2600 to 2674): **opened — 🆕 its card, with sound**: entry, size and margin, its distance to liquidation, what it risks to liquidation as a share of the account, its stop and ADV-3's state (`new_card`, lines 1384 to 1413); **the card stays live `600` s**, so that a stop placed after it shows on it (`NEW_LIVE_S`, line 103; `Guard.orders_step`, lines 2771 to 2796). **An add** — the size up `1`% — **a partial close** — down `1`% — **and margin added** — an isolated wallet up `0.5`% and `1` USDT with the size unchanged — are each told quietly (`change_card`, lines 1416 to 1435; `ADD_REL`, `WALLET_REL`, line 108 and line 109); **margin added to a watched position is told once, by its watch**, as the second version does. **Its memory** — entry, size, worst and best prices, the nearest liquidation and the deepest stage, adds and adds in loss, margin added, whether a stop stood, ADV-3 at the entry — **is kept in `trades-open.json`**, written when a trade opens or ends and every `30` s with the state (`STATE_S`, line 71). **At the third version's first start every open position is adopted in silence** — no 🆕 — its start unknown. **Closed:** absent from two reads in a row, ten seconds; **its result is read from Binance's own fills** (`Guard.settle`, lines 2683 to 2738): `/fapi/v1/userTrades` week by week back from now — seven days, its longest window — until they hold the whole trip, **the trip rebuilt from the fills** (`trips_of`, lines 1539 to 1597): each fill's size before it known by walking back from the size now, a trip running from the fill that leaves `0` to the fill that returns there, **a fill that crosses `0` split by its quantity**, its fee shared the same way, **an add an opening fill of another order than the one before it** — one order filled in many fills is one entry — a fee paid in another asset converted at its price now and marked ≈; **a closing fill not yet listed is read again every `10` s** — the walk back then shows no whole trip — **and after `3,600` s the last read's PnL stands, marked ≈** (CANON PART VI, the sixth rule; `SETTLE_EVERY_S`, `SETTLE_GIVEUP_S`, line 104). Then its funding from `/fapi/v1/income` `FUNDING_FEE` of its symbol inside its time (`funding_for`, lines 1600 to 1604) and **whether Binance liquidated it**, its closing order among `/fapi/v1/forceOrders`' liquidations. **Its card** — ✅, ❌ or 💀 — its result after fees and funding, ROE, prices, time held, and in a quote how it went (`close_card`, lines 1438 to 1479) — **with Telegram's 🎉 effect on a gain** (`EFFECT_WIN`, line 113); its line in `trades.jsonl`, append-only, never pruned (`Guard.finish_trade`, lines 2740 to 2769). **One request a pass outside the positions' read** — a settlement, ADV-3's state or the history — so that no history slows an alarm (`Guard.background`, lines 2593 to 2598; `Guard.cycle`, lines 2524 to 2545).

### 1.4 The history: three months, written once

**Binance keeps three months of fills and income** — read by the Architect from its documentation on 2026-12-04 — so the record starts with **the last `89` days** (`HIST_DAYS`, line 105; `Guard.history`, lines 2842 to 2922): the symbols with realized PnL, their funding, the liquidation orders week by week, every fill of each symbol week by week, **each symbol's round trips rebuilt by `trips_of` from the sizes when the history begins**, those closed before it kept, each with ADV-3's state at its entry, **written once** (`state.json`'s `history_done`) — **a trip the record holds already, its symbol and side and its close within `900` s, not written again**, so that a history started again counts no trade twice. At one request a pass, after every settlement, it takes about `14` passes a symbol — its `13` weeks of fills and its candles — twenty symbols about `25` minutes, and «Итоги» says so while it runs. **A restart before it ends starts it again.**

### 1.5 ADV-3 beside each trade — its own functions, from its frozen file

**The guard imports nothing of the advisor's unit and writes no rule again:** it loads `signs`, `signal`, `true_range`, `unit` and their constants, and `RELIABILITY`, from `advisor/adv3.py` installed beside it, **its bytes asserted at map §0's hash**, those definitions compiled alone, every name they read asserted to be theirs or `bisect`, `dt` or `math` (`load_adv3`, lines 1756 to 1783; `ADV3`, line 112) — CANON PART VII: ADV-3's only implementation. **A coin's daily candles**, once a UTC day (`Guard.candles`, lines 2807 to 2814), give **the rule's state at the last close before an instant** — its signal, the sum of its four signs, the advisor's rating, and **`N`, the mean true range of 20 days, as a share of the price** (`rule_state`, lines 1795 to 1809). **Shown:** «🧭 ADV-3: SHORT (−2) — против правила · 1/5» in each card (`rule_line`, lines 1260 to 1269), the distance to liquidation in the coin's ordinary days, and in «Итоги» the trades by the rule's state at their entry. **It is the frozen rule's state, rated `1/5`, and no advice** — the guard publishes it as the advisor does (CANON PART VII); **the split by it is the one figure of his record that can grow into evidence** — whether trading with the rule pays him. Where the file is absent or another hash, the guard runs without it and journals why; **G-HIST fails without it** (§1.10).

### 1.6 «Итоги» — the success rate, and what the record shows

**From the record** (`Guard.record`, lines 2564 to 2578; `results_text`, lines 1673 to 1723): the trades and since when; **the share closed in profit after fees and funding**, with its `95`% Wilson interval from `10` trades (`wilson`, lines 1607 to 1614); the result after fees and funding with its line (`spark`, lines 1617 to 1629); **a table — longs, shorts, by ADV-3 and against it — trades, share, result**; in a quote the average gain and loss, the profit factor, the expectation a trade, the median time held of gains and of losses, fees and funding, the best and worst coins; **and «Что видно по цифрам», at most three facts with their numbers** (`facts_of`, lines 1643 to 1670): liquidations and what they cost, first, wherever there is one; adds in loss against none, trades without a stop against with one, and against ADV-3 against with it, **each only where both its groups hold `5` trades** (`FACT_MIN`, line 110); losses held `1.5` times or more as long as gains, at `5` of each — **each a fact, never advice** — and **«мало для выводов» under `30` trades** (`STATS_MIN`, line 110). **His request for advice that maximizes profit is answered so:** a forecast of direction stays closed (CANON §1.6), and a recommendation the record has not earned would spend his money on a guess (CANON, the Boss's standing instruction of 2026-11-13); his own numbers, split by what he controls, are what the record can measure.

### 1.7 The alarm's card: the margin in the preview, a copy button, no Binance button

**The margin to the target is the card's fourth line** — inside the notification's preview — **and stays in every state but "closed" while the liquidation price is short of the target**, «Опасность миновала» included (`liq_card`, lines 899 to 943); **«📋 Скопировать N USDT»** copies the sum; **«📲 Открыть в Binance» is gone** from every card. «✋ Я в деле» is blue, the copy button green — **Telegram's button colours since its Bot API 9.4** [read by the Architect from Telegram's changelog, 2026-12-04]. **Where Telegram refuses a message for its buttons, it goes again with the second version's — no colour, no copy button**, so that no alarm's card waits on a decoration (`plain_buttons`, lines 1272 to 1276; `Guard.flush`, lines 1971 to 2032; `Telegram.edit`, lines 516 to 530). **Pushover's calls are the second version's**, its link to Binance kept.

### 1.8 10:00 in Batumi, and what a start says

**«🛡 Сторож активен · 1 позиция · Всё под контролем ♻️» at 10:00 in Batumi**, once a day within its first fifteen minutes, quietly; where a position is inside the first stage, the nearest — «⚠️ XMR у ликвидации: 3,1%»; blind, «Сторож не видит Binance» (`morning_text`, lines 1482 to 1492; `Guard.morning`, lines 2924 to 2936; `MORNING_LOCAL`, line 98). **A start says nothing after a clean stop of the same code within `120` s** — needrestart's restart among them; «🛡 Сторож обновлён · версия 3» where the code changed; «⚠️ Сторож перезапущен — не смотрел N» after a stop that was not clean, with sound where the positions went unwatched five minutes (`start_note`, lines 1089 to 1106; `mode_serve`, lines 3450 to 3495). **The 23:00 heartbeat is the second version's.**

### 1.9 The pinned panel

**One message, made and pinned once, edited at most every `60` s** (`Guard.panel`, lines 2938 to 2962; `panel_text`, lines 1495 to 1517): its first line, which Telegram's pinned bar shows above the chat, the count, the PnL and the position nearest the liquidation; then a line a position. **A panel deleted in Telegram turns it off; «Панель выкл» unpins it, «Панель вкл» makes it again**, kept across restarts.

### 1.10 The prove — CANON hard rule 14, the positions watched through its waits

`prove` runs every request path the unit uses through the guard's own functions before the unit starts (`mode_prove`, lines 3176 to 3381), **fourteen gates** (`PROVE_GATES`, lines 115 to 116): the second version's **G-CRED, G-TIME, G-KEY, G-POS, G-BRACKET**; **G-ACCOUNT** — the account's totals served and parsed; **G-ORDERS** — the algo and plain open orders served; **G-HIST** — one symbol's fills of seven days, the realized PnL of seven days, the liquidation orders of seven days and its daily candles, **and ADV-3 loaded at its hash with its state read**; the second version's **G-PUSH** and **G-TG**; **G-SEE — «Детали» of his own positions, sent as the unit sends them, then «Совпадает с твоими позициями в Binance? Ответь «да» или «нет»»**; **G-LOOK — four examples: the second version's two through each side's Pushover application with their cards, and a position opened and a trade closed with its effect** (`samples3`, lines 3151 to 3159); **G-ALARM**; and **G-HC**, last. **Map §7 item 198 discharged here:** while the prove waits, **it reads the positions and calls their stages itself** — a second `Guard` that reads no chat and follows no trade, its alarms journaled as the unit's, between short polls of `5` s (`Guard.watch_step`, lines 3004 to 3014; `PROVE_POLL_S`, line 117) — so **the positions go unwatched only between the second version's stop and the prove's first wait, and between the prove's end and the third's start**, seconds each; **and the waits are stated as the code runs them: an answer read in a poll begun before `900` s is taken — up to `905` s.** **PASS is the fourteen gates in this order, each PASS.**

### 1.11 What this TZ does not do, and why

- **The automatic top-up is TZ-67, after this TZ's verdict (map §9 O11).** It needs a second key — Binance has no permission for margin alone, so a key that can add margin can trade — made by the Boss, bound to this host's address, typed by him here; its own request path proved with money; his caps; and CANON's PART VII rewritten. **Its rule, fixed now:** isolated positions alone; at the third stage's threshold; **only where stages 1 and 2 of the same descent went unanswered — no call acknowledged, no «Я в деле», no margin or size change of his, no «🚫 Не доливать»**; to the target, within his caps per descent and per day; one high-priority notice after, and the third stage's call where it fails. **Its cost, stated once:** a top-up keeps a losing position alive and raises its largest loss by the sum added — CANON PART VII's "a top-up at night adds money to a losing position in exactly the cases that do not recover".
- **Custom emoji** — Bot API 9.4 lets a bot whose owner has Premium send them [read 2026-12-04] — **are not used:** each must be picked from a pack by its id, and an alarm must not depend on a decoration Telegram can refuse when a subscription lapses.
- **Telegram's rich messages** — tables and collapsible sections since June 2026 [read 2026-12-04] — **are not used:** the Boss's own reference is the classic expandable quote, which his app renders as he showed it.

### 1.12 The record, and what is never printed

`/var/lib/liq-guard/`, `0700`, root's — **the second version's files, and since this TZ:** `trades-open.json` — the followed positions — and `trades.jsonl` — every closed trade, append-only, never pruned — each `0600`, **each carrying the Boss's prices and results**; `state.json` gains the version, the code's hash, a clean stop's instant, the morning's day, the panel, the effects, the history's end, the counts of followed and settling trades and ADV-3's presence — no position. **A credential, the chat id and this host's address are never written** (`Scrub`, lines 254 to 264). **No mode the Executor runs prints a symbol, price, size or margin:** `prove`, `status`, `scan` print counts, names, booleans and states (`mode_status`, lines 3384 to 3406). **G-PRINT** (§4) reads every log and the report for every credential, the chat id and this host's addresses (`mode_scan`, lines 3429 to 3447).

### 1.13 The replacement, and the unit

**One poller of the bot at a time**, so the prove runs with the second version stopped: B-DEPLOY (Appendix B) keeps the second's guard beside the stage, stops it, proves the third from its staged copy — ADV-3's file beside it — and, **on PASS**, installs the third and ADV-3's file and restarts the unit; **on any FAIL from the stop on, it puts the second back — ADV-3's file removed — and restarts it: the guard is never left stopped.** **The unit file is the second version's and is not touched** — no `daemon-reload`, so no timer re-arms (map §7 item 115); its `MemoryMax=96M`, `WatchdogSec=300`, `Restart=always`, `RestartPreventExitStatus=2`, `UMask=0077` (map §7 item 197) and its stop, `systemctl disable --now liq-guard.service` (CANON hard rule 14). **At the third's first start** it says «Сторож обновлён · версия 3», adopts the open positions in silence, pins its panel and begins the history.

### 1.14 What a PASS establishes, and what it does not

A PASS establishes that the third version runs, that «Детали» of his own positions matched his Binance and that its examples read right to him, and that its call reached his phone. **It does not establish that a trade's result will always be read exact** — the ≈ marks one that was not — **nor that any fact of «Итоги» predicts anything:** they describe his record. **It measures no edge and moves no rung of PART VII's ladder:** the guard is a tool for his own trading, judged against his trading without it (CANON PART V).

---

## 2. Scope

1. **Repository, written:** `guard/liq-guard.py`, replaced, and `research/tz66-liq-guard-v3.py`, new, on the branch `tz-66-liq-guard-v3`, and its pull request; `CryptoReports/TZ-66-liq-guard-v3-report.md` on `main`. **Read:** this file by §0.1's script; `research/tz55-liq-guard-v2.py`, `deploy/systemd/liq-guard.service` and `advisor/adv3.py` by `git show`; `SYSTEM-MAP.md` and the files of its §0 table by `fingerprint`; `CryptoTZ/` and `CryptoReports/` by `number`; `origin`'s refs by `refs`.
2. **Capture host, written:** `/root/tz66-work/**` — the logs, the stage, the worktree `wt`, B-DEPLOY's `inst` and `first`, the checker's `selftest-tmp` — and the primary checkout's record of the worktree, removed by §9; the guard's self-test's temporary tree under `/tmp`, removed by the self-test; **the guard's, kept:** `/root/liq-guard-svc/liq-guard.py`, replaced by the third version's, and `/root/liq-guard-svc/adv3.py`, new — or the second put back and `adv3.py` removed by B-DEPLOY on a FAIL; `/var/lib/liq-guard/` — `prove.json` replaced, `trades-open.json` and `trades.jsonl` new, `state.json`, `memory.json`, `journal/` and `service.log`. The transient unit `tz66-deploy`, collected when it ends. `/root/btc-forensics/tz66-work--*` by `reclaim`; earlier session directories by B-RECLAIM-SCRATCH (§3 step 8).
3. **Capture host, read:** `/proc`; `df`; the recorder's store by `find` and `grep -c` alone; `systemctl show` of the units §0.3 names; `ip -4`, counted, and by `scan` in memory; the primary checkout; `/root/liq-guard-svc/` and the unit file by `sha256sum`, `cmp` and `ls`; `/etc/liq-guard/` by `ls` — names and modes — and by the guard's modes. **`/var/lib/liq-guard/` is read by the guard's modes, by B-DEPLOY's reads of six fields of `state.json` — `key_ok`, `blind`, `polls_ok`, `disk_faults`, `version`, `adv3` — and of `prove.json`'s `code_sha256` and `pass`, by `ls` and `stat`, by B-DEPLOY's `grep -q` of `service.log`'s last five lines for its start line, and by §3 step 10's reads, which print `prove.json` whole and `service.log`'s last lines; `memory.json`, `trades-open.json`, `trades.jsonl` and the journal by the guard's modes alone, which print none of them.**
4. **Network:** the written authorization's, from the capture host — every host in map §6's egress row; GitHub by `git` and `gh`.
5. **Not changed, and read by nothing but the host gates' reads — §0.3's `systemctl show`, `find`, `df` and `grep -c`, and B-DEPLOY's `find`, `df` and `grep -c` — a named exemption, the host's identity and state:** every other unit and store of this project or another. **Not touched:** the guard's credentials — read by its modes alone; the unit file; the advisor's credentials, record and unit; the live host and the Kalshi host — no `ssh` in this TZ.
6. **Never printed — in a log, the report, a pull request or the chat:** a credential, the chat id, an address of this host, or a symbol, price, size, margin or result of the Boss's positions and trades. The guard's messages to his own chat and his phone carry them: they are the product, and no log holds them.

---

## 3. The work, in this order

| step | logs |
|---|---|
| 1 to 5 | `00-ready.log`, `01-stage.log`, `02-fingerprint.log`, `03-host-gate.log`, `04-number.log` |
| 6 | `10-worktree.log`, `11-push.log`, `12-pr.log` |
| 7 | `20-checker-selftest.log`, `21-guard-selftest.log` |
| 8 | `22-scratch.log`, `23-reclaim-scratch.log` |
| 9 | `59-deploy-start.log`, `60-deploy.log` |
| 10 | `61-unit-after.log` |
| 11 | `62-print.log` |
| 12 | none: the session, §9 |

1. **§0.0**, the readiness and the work tree.
2. **§0.1**, `stage`, into `01-stage.log`: five lines `created`.
3. **§0.2**, `fingerprint`.
4. **§0.3**, the host gate.
5. **§0.4**, the number and the refs.
6. **The branch.** Into `10-worktree.log`: `git -C /root/btc-5m-twap worktree add -b tz-66-liq-guard-v3 /root/tz66-work/wt origin/main`, then §0.1's script verbatim but for its arguments, `/root/tz66-work/wt branch` — `research/tz66-liq-guard-v3.py` `created`, `guard/liq-guard.py` `replaced the second version`. Into `11-push.log`: commit the two files on the branch; push with `git -C /root/tz66-work/wt push -u origin tz-66-liq-guard-v3` — through `credential.helper=!gh auth git-credential` where the URL's credential is refused (map §6, git remote) — then `git -C /root/tz66-work/wt ls-remote origin refs/heads/tz-66-liq-guard-v3`, `git -C /root/tz66-work/wt rev-parse HEAD` and `git -C /root/tz66-work/wt diff --numstat --diff-algorithm=myers origin/main HEAD`: the hash on `origin` the worktree's `HEAD`, and exactly `1876 80 guard/liq-guard.py` and `3323 0 research/tz66-liq-guard-v3.py`. Into `12-pr.log`: the pull request against `main`, opened with `gh pr create`. A failed assert or a non-zero exit is BLOCKED.
7. **The self-tests.** `C selftest 20-checker-selftest` must print `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own` — TZ-55's checker, every one of its checks, under this TZ's names. `G selftest 21-guard-selftest` must print `SELFTEST PASS: 177 checks` (§7): it reaches no network — Binance, Pushover, Telegram and healthchecks.io are stand-ins in the process (`FakeNet`, lines 3515 to 3646) — loads ADV-3 from the stage's `advisor/adv3.py`, and runs `secrets` at a real pseudo-terminal of its own (`on_terminal`, lines 3655 to 3721), on a temporary tree under `/tmp` that it removes. Anything else is BLOCKED.
8. **The directories beside this session, and B-RECLAIM-SCRATCH.** `cd /root/tz66-work && P /root/tz66-work/stage/research/tz66-liq-guard-v3.py scratch "$(dirname "$S")"`, into `22-scratch.log`, names every UUID directory beside this session's own **live** — born from 1 s before to 60 s after the start of a running `claude` process — or **earlier** (map §7 items 91 and 95); with a directory goes the harness's copy of its background output (map §6, harness — background output). For each named earlier, into `23-reclaim-scratch.log`: `cd /root/tz66-work && P /root/tz66-work/stage/research/tz66-liq-guard-v3.py reclaim <its full path>`, `rm -rf <it>; echo "exit=$?"`, `test -e <it>; echo "exit=$?"` — `RECLAIM PASS`, `exit=0`, `exit=1`. **Its paste**, where the classifier refuses it, the same three lines for each, chained with `&&` up to the `test`.
9. **B-DEPLOY — Appendix B, the Executor's first.** The Executor tells the Boss once, in Russian: «Обновляю сторожа до версии 3. На время проверки старый сторож остановится — позиции будет смотреть сама проверка. В Telegram придут «Детали» — карточки ваших позиций: ответьте «да», если они совпадают с Binance; стрелка ⌄ раскрывает подробности. Потом придут примеры — новая позиция 🆕, закрытая сделка с салютом 🎉 и два сигнала 🟢 и 🔴, они же на экране блокировки: ответьте «да», если всё видно и читается. Потом зазвонит Pushover — нажмите «Подтвердить». На каждое — 15 минут.» Then, into `59-deploy-start.log`:

```
systemd-run --unit=tz66-deploy --collect -p RuntimeMaxSec=7200 /bin/bash /root/tz66-work/stage/b-deploy.sh; echo "exit=$?"
```

`exit=0`, the transient unit started. **Its paste**, where the classifier refuses it (map §6, sandbox limit — destructive actions): the same line, by the Boss, as root, in a terminal on the capture host — **one paste for the whole sequence**, its copies, its stop, its prove, its install, its restart and its timed reads in order, each gated on the one before it (map §7 item 138), **and its reads are the gate's reads**: the Executor reads the log and runs none of it again (map §7 item 144). Either way the Executor reads `tail -n 60 /root/tz66-work/logs/60-deploy.log` at most every `570` s until its `B-DEPLOY END` line. **B-DEPLOY's steps, each gated on the one before it** (§4): the host; the second version installed at TZ-55's bytes with its unit file equal to its copy — or the third already, installed and active, when only G-LIVE is read again; `MemAvailable` at or above `100,663,296` at one of five reads a minute apart (map §7 item 137); the third and ADV-3's file staged at §0.1's SHA-256 and the second's two files kept beside them, both read by `sha256sum -c`; **the second stopped and G-PROVE run from the stage**, once for this code; ADV-3's file and the third installed, read at §0.1's SHA-256, the unit file equal to the code's copy by `cmp`, `loaded` and `enabled`, `service.log` `0600`; `systemctl restart`, **G-UNIT** at `60` s; **G-LIVE** `900` s after the start. **`B-DEPLOY END exit=0` is G-DEPLOY PASS.** `END exit=1` is a FAIL at the step its `FAIL at` line names, and B-DEPLOY has put the second version back and restarted it — its lines `the second version installed again` where the third had been installed, and `the second version restarted` with the unit's state — **but at the host, an installed guard of neither version, its unit file unlike its copy, or the memory, where it changed nothing.** Then `systemctl is-active tz66-deploy.service; echo "exit=$?"` must not read `active`. A log that stops without its `END` line for `3,300` s — G-PROVE's three waits of `905` s and a read's `570` beside them — is read again once, then BLOCKED, and the Executor runs `systemctl stop tz66-deploy.service; systemctl restart liq-guard.service; echo "exit=$?"` — its paste the same line — and reports which version `sha256sum /root/liq-guard-svc/liq-guard.py` reads.

**One more B-DEPLOY, at most, and only for this:** **where G-ALARM's FAIL is no acknowledgement in `900` s,** the Executor tells the Boss once to check Pushover's Critical Alerts and its volume, and runs B-DEPLOY once more, nothing reset. **G-SEE or G-LOOK answered «нет», any other gate of G-PROVE, the install, G-UNIT or G-LIVE is BLOCKED** at its first FAIL: a view the Boss does not accept is a design question for the next TZ, not a retry. A second B-DEPLOY that fails is BLOCKED.
10. **The unit after**, into `61-unit-after.log`, from `/root/tz66-work`: `systemctl show liq-guard.service -p ActiveState -p SubState -p NRestarts -p MainPID -p UnitFileState -p ActiveEnterTimestamp -p WatchdogUSec -p MemoryCurrent -p MemoryPeak`; `sha256sum /root/liq-guard-svc/* /etc/systemd/system/liq-guard.service`; `ls -la /root/liq-guard-svc /var/lib/liq-guard /etc/liq-guard`; `tail -n 20 /var/lib/liq-guard/service.log`; `/root/tz04a-env/venv/bin/python -B /root/liq-guard-svc/liq-guard.py status`; `cat /var/lib/liq-guard/prove.json`. The unit `active`, `NRestarts` `0`, its files at §0.1's SHA-256, `service.log` `0600`, the prove's record `"pass": true`, `status`'s `version 3` and `adv3 True`. **`history_done` is recorded, not judged:** the history may run past G-LIVE.
11. **G-PRINT on the logs**, into `62-print.log`: `/root/tz04a-env/venv/bin/python -B /root/liq-guard-svc/liq-guard.py scan /root/tz66-work/logs/*.log` must print `G-PRINT PASS`. A FAIL names the file and the kind found, never the value, and is BLOCKED: the file is copied by §9 to the forensic store alone, and the report names it.
12. **The report, the reclaim and the last scan, in this order:** the report drafted at its path (§8); **§9's B-RECLAIM-OWN**, its lines quoted in the draft's §3; then **G-PRINT on the report**, from the session: `/root/tz04a-env/venv/bin/python -B /root/liq-guard-svc/liq-guard.py scan /root/btc-5m-twap/CryptoReports/TZ-66-liq-guard-v3-report.md` must print `G-PRINT PASS` — the Executor gives its two lines to the Boss in the chat, since the report cannot quote a scan of itself — and only then the report committed and pushed to `main`. A FAIL: the report is written again without what was found, and scanned again.

---

## 4. Gates — fixed here, before any of their data exists

| gate | step | PASS |
|---|---|---|
| READY | §0.0 | `ready=1` |
| STAGE | §0.1 | five lines `created`, each at its SHA-256 |
| FINGERPRINT | §0.2 | the line §0.2 quotes |
| HOST | §0.3 | H1 to H5 |
| NUMBER and REFS | §0.4 | `NUMBER PASS - 2 of 2`; no branch of this TZ on `origin` |
| BRANCH | §3 step 6 | one file `created` and one `replaced the second version`, each at its SHA-256; the push on `origin` at `HEAD`; the numstat's two lines exactly |
| C-SELF | §3 step 7 | `141` of `141`, the hook's refusals `5` |
| G-SELF | §3 step 7 | `SELFTEST PASS: 177 checks` |
| SCRATCH | §3 step 8 | every directory named earlier reclaimed and gone; none named live touched |
| G-SECOND | B-DEPLOY 1 | the second version installed at TZ-55's hashes, its unit file equal to its copy, or the third installed and active |
| G-MEM | B-DEPLOY 2 | `MemAvailable` at or above `100,663,296` at one of five reads |
| G-STAGE | B-DEPLOY 3 | the third's three files at §0.1's SHA-256 in `inst`, the second's two at TZ-55's in `first` |
| G-PROVE | B-DEPLOY 4 | `PROVE PASS: 14 gates of 14 passed`, its record `"pass": true` with this code's SHA-256 — G-CRED, G-TIME, G-KEY, G-POS, G-BRACKET, G-ACCOUNT, G-ORDERS, G-HIST, G-PUSH, G-TG, G-SEE, G-LOOK, G-ALARM, G-HC, in this order, each `PASS` (§1.10) |
| G-INSTALL | B-DEPLOY 5 | the guard, its unit file and ADV-3's file at §0.1's SHA-256 in `/root/liq-guard-svc/`, the unit file equal by `cmp`, `loaded`, `enabled` |
| G-UNIT | B-DEPLOY 6 | `60` s after `restart`: `active`, `running`, `NRestarts` `0`, `enabled`, `WatchdogUSec` `5min`; `key_ok` `True`, `blind` `False`, `polls_ok` at least `1`, `version` `3`, `adv3` `True`; its line `SERVE start: key True, positions read N`; `service.log` `600` |
| G-LIVE | B-DEPLOY 7 | `900` s after the start: `active`, `NRestarts` `0`, the same `MainPID`; `key_ok` `True`, `blind` `False`, `polls_ok` at least `150` — `180` passes of `5` s, a sixth of them spare — `disk_faults` `0` and `version` `3` |
| G-DEPLOY | §3 step 9 | `B-DEPLOY END exit=0` |
| G-AFTER | §3 step 10 | the unit `active`, `NRestarts` `0`; its files at §0.1's SHA-256; `service.log` `0600`; `prove.json` `"pass": true`; `status` `version 3`, `adv3 True` |
| G-PRINT | §3 steps 11 and 12 | `G-PRINT PASS` on every log, and on the report before it is committed |

**Every gate is asserted where it is read** — in the checker, the guard or B-DEPLOY, which exit non-zero — or read by the Executor against the literal above; **a gate read by eye is named so in the report**. A FAIL is BLOCKED but where §3 step 9 allows one more B-DEPLOY.

---

## 5. The files

**Appendix A — `guard/liq-guard.py`**, the third version, fixed by the Architect and written byte for byte; standard library alone. Its sections: the constants (lines 60 to 153); files and credentials (lines 173 to 264); the network, IPv4 alone, and its clients — Binance with its third version's reads, Pushover, Telegram, healthchecks.io and systemd's notify socket (lines 269 to 555); the readings, pure functions (lines 560 to 809); the texts, what a start says among them (lines 814 to 1120); **the third version's views and record, pure functions** (lines 1125 to 1723); **ADV-3's state and the account** (lines 1728 to 1821); the guard's pass, `Guard` (lines 1826 to 3014), **its third version's methods at its end** (lines 2549 to 3014); the modes — `secrets`, `find-chat`, `prove`, `status`, `scan`, `serve` — and `refuse` (lines 3023 to 3510); the self-test's stand-ins, `binance_lp` and `on_terminal` (lines 3515 to 3721); the self-test (lines 3730 to 4550); `main` (lines 4553 to 4564). **Exits:** the second version's — `0` done; `1` a failed assert or a BLOCK; `2` refused — a key that can do more than read, or a credential missing or malformed — which its unit does not restart; `4` a reading's FAIL. **Appendix B — `b-deploy.sh`**, staged and never committed (§3 step 9). **`research/tz66-liq-guard-v3.py`** — §0.1's checker. **Read by the Architect for this TZ:** the second version, TZ-55's Appendix A and `main`'s `guard/liq-guard.py`, from which every definition and text is kept but these, each changed as §1 says: the module's docstring and constants, `KEYBOARD` and `PROVE_GATES`; `parse_positions` — five more fields: the break-even price, the isolated wallet, the initial margin, the position side and the signed size — and `parse_command`, its new words; `liq_card`, `record_card`, `pullback_card`, `settings_card`, `help_card` and `see_text`; the classes `Binance` and `Telegram`, their new methods and `Telegram.send` and `Telegram.edit`; `Guard`, its new methods and `Guard.__init__`, `Guard.say`, `Guard.flush`, `Guard.poll`, `Guard.cycle`, `Guard.command`, `Guard.callback`, `Guard.save_state` and `Guard.end_engaged` — its Binance button gone; `mode_prove` — its texts naming this TZ — `mode_status`, `mode_serve`, and `mode_secrets`'s prompt, which names this TZ; the self-test's stand-in, `FakeNet.__init__` and `FakeNet.call`, and `mode_selftest`; `link_row` removed; `94` definitions new — and `advisor/adv3.py`, whose definitions §1.5 names.

---

## 6. Cost

At the populations' upper bounds (§10 C4): the guard's `selftest` under `1` s — `0.61` to `0.65` s under Python 3.12 and `0.57` to `0.70` s under 3.13 at the Architect's three runs of each, its peak `46,824` to `47,224` KiB with its pseudo-terminal children; the checker's `selftest` under `1` s — `0.70` and `0.72` s at the Architect's two runs under Python 3.12, its peak `35,196` and `35,256` KiB; `fingerprint` under `1` s over 82 rows; `number`, `refs`, `scratch` about `1` s each; `reclaim` under `2` s over at most `50,000,000` bytes; `scan` under `1` s over the logs. **B-DEPLOY:** the memory's reads at most `300` s; the copies and the second's stop under `30` s; G-PROVE's requests under `30` s beside its three waits of at most `905` s each; G-UNIT `60` s; G-LIVE `900` s from the start — **at most about `4,100` s**, under its unit's `RuntimeMaxSec`, `7,200`. **No check reaches `3,600` s of compute.** **The unit:** `MemoryMax` `96` MiB against the second version's `MemoryPeak` of `21,970,944` bytes (map §6, memory) and the third's history — about `13` weeks of one symbol's fills a time, a few thousand rows — **under `60` MB [modelled]**, G-UNIT and G-LIVE reading `MemoryPeak`; **at Binance, at most about `740` request weight a minute of its `2,400`** — the positions' `60`, the open orders' `80` while a position is open, and the history's heaviest step, one liquidation read of weight `50` a pass, `600` — **about `200` once the history is written**; ADV-3's candles weight `2` a coin a day; at Telegram one `getUpdates` a pass, the panel's edit a minute, a live card's edit every `10` s; Pushover the second version's. **On disk:** `trades.jsonl` about `600` bytes a trade, never pruned; `trades-open.json` a few kilobytes, written when a trade opens or ends and every `30` s; the journal's new events — a trade's open, add, cut, margin and close, the views' commands, the morning, the history's start and end — a few dozen lines a day beside the second version's `2,000` at worst, `90` days kept; against map §6's disk margin. **Fail-fast bounds:** the second version's `TIMEOUT_S` `10`, `COOLDOWN_S` `15`, `BLIND_S` `120`, `SEE_WAIT_S` and `TEST_WAIT_S` `900`; this version's: `SETTLE_EVERY_S` `10` — two passes, the fills' lag of seconds; `SETTLE_GIVEUP_S` `3,600` — an hour past any lag Binance has shown, then ≈; `CLEAN_GAP_S` `120` — needrestart's restart costs about `15` s (map §7 item 176); `ORDERS_S` `60` — a stop placed shows within a minute, at weight `80`; `PANEL_S` `60` — Telegram's edit limits far above it; `PROVE_POLL_S` `5` — a pass of the unit.

---

## 7. Validation

**The guard's self-test, `177` checks, fixed by the Architect as this TZ's Validation** (`mode_selftest`, lines 3730 to 4550), each an `assert` that ends the run. **Kept from the second version, every check of its `127`**, three rewritten — two for the cards' buttons, one for G-SEE: **the short's alarm card — the margin its fourth line, a copy button, no link**; the engaged card keeps the copy button; «Детали» shown at the prove, then asked. **New:** **the danger over and the liquidation short of the target: the margin kept**; Russian counts and spans; **`trips_of` — a long's round trip with an add in loss, its entry `95`, exit `110`, PnL `30`, fee `0.3`; a flip split by quantity — the long's fee `0.3` and the short's `0.4` of `0.1` and `0.5`; a trip begun before the fills is not a trip; the closing fill not yet listed, no trip; hedge mode's two books; a fee in BNB converted at `600`, a liquidation; one order in three fills one entry and no add**; funding inside the trip and of its symbol; **Wilson's interval at `5` of `10` and at `2` of `10`**; the line; **the facts — the liquidation first, adds in loss, losses held `10` times as long — and «Итоги»**; the orders — the nearest stop and take-profit, **a stop beyond the liquidation flagged**; **ADV-3's state by its own functions, the open candle left out**; its line; **the start's word — silent after a clean restart, quiet where the code changed, loud after five minutes blind**; the morning's line; «Детали» split into whole cards and its buttons; every new text well formed and within `4,000`. **The flows:** **the first start adopts the open position in silence**; **the panel made and pinned**; **a new position told with its card, with sound**; **its stop read and shown on its live card**; an add told quietly, margin added to a watched position told once, by its watch; **absent from one read and not yet closed, closed after two reads without it; the closing fill not yet listed, read again; the trade settled — its net `820 − 8.1 − 3.25` — its card with the effect on a gain**; an effect refused: sent without it, never again; the second version's buttons for a Telegram that refuses the new kinds, **an alarm's card sent with them**; «Детали» and «Итоги» from his chat, **both refreshed in place**; **the history read once — a short's trip with its liquidation and ADV-3's state — and writing no trade the record holds already**; **10:00: «Сторож активен», once, quietly, not before**; the third version's state kept; the panel edited a minute apart, **turned off where Telegram has lost it**; **and the prove's waits calling a stage of the positions they read** (map §7 item 198). **The Architect's runs on these bytes:** `SELFTEST PASS: 177 checks` under Python 3.12.3 — the host's — and 3.13; **a profiler outside the self-test's own counter counted `177` calls of `check`**; and the self-test **fails** on each of fourteen mutations of the code — the margin kept only while ringing, a flip not split, an add in loss not counted, the morning at 11:00, a clean restart announced, the first start's positions announced, a close after one read, an effect kept after its refusal, plain buttons keeping colours, the prove watching nothing, funding outside the trip counted, Wilson's interval's centre moved, adds counted by fill and the history's trades written twice.

---

## 8. The report

`CryptoReports/TZ-66-liq-guard-v3-report.md`, contract §8's sections in their order. **§2 Measurements:** the readiness and host gate's lines but the counted address; every log's gate lines as printed; the B-DEPLOY log whole; `prove.json` whole; the unit's state after; `status`'s lines; `MemAvailable` at each read; **the instants of the second version's stop, the prove's first wait and the third's start**; the instants of the Boss's two answers and his acknowledgement as the logs carry them. **§3:** the branch, its commit, the pull request, the numstat, contract §4.2's self-check, and `b-deploy.sh`'s SHA-256 with its forensic copy. **§4:** every gate of §4, `PASS` or `FAIL`, asserted or read by eye. **§6:** every departure, every refusal by the classifier with its block, its words and who ran it, every block the Boss ran with its instant, and the second B-DEPLOY where it ran. **The report prints no credential, chat id or address of this host** — G-PRINT reads it for them before it is committed — **and no symbol, price, size, margin or result of the Boss's positions and trades**, which no mode the Executor runs prints (§1.12).

---

## 9. Reclaim — the host left clean (CANON hard rule 15)

**B-RECLAIM-OWN**, with the report drafted and before G-PRINT reads it (§3 step 12). **Its output is written to no file; the report's §3 quotes it verbatim from the session**, every line of it:

```
(cd /root/tz66-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz66-work/wt/research/tz66-liq-guard-v3.py reclaim /root/tz66-work); echo "reclaim exit=$?"
cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz66-work/wt; echo "exit=$?"
rm -rf /root/tz66-work; echo "exit=$?"
test -e /root/tz66-work; echo "exit=$?"
git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list
find /root/btc-forensics -type f | wc -l
df -B1 --output=source,size,avail /var/lib/btc-recorder
```

`reclaim` must print `RECLAIM PASS` before the removals: it copies every regular file of `/root/tz66-work` but the worktree's and the checker's temporary tree's — the logs, the stage's five files, B-DEPLOY's `inst` and `first` copies — into `/root/btc-forensics/` as `tz66-work--<path with / as -->`, by exclusive create, its hash verified, free space at or above `7,400,000,000` after each copy. **No file of this run is held by a Release** (map §7 item 167). The last `test -e` must print `exit=1`. **Its paste**, where the classifier refuses any line: the same lines chained with `&&`, the removals reached only after `RECLAIM PASS`. **Kept on the host — the guard's:** `/root/liq-guard-svc/`, `/var/lib/liq-guard/`, `/etc/liq-guard/` and the enabled unit.

---

## 10. Pre-send checks

Performed on this file as sent, in a reading separate from its writing; every count below re-derived for it.

| # | check | result |
|---|---|---|
| **C1** | scope against body | **Named by the body, each inside §2.** *Repository, written:* the branch's two files — one replaced, one new — its pull request, the report on `main` — §2 item 1. *Read:* this file by §0.1's script; `research/tz55-liq-guard-v2.py`, `deploy/systemd/liq-guard.service` and `advisor/adv3.py` by `git show`; `SYSTEM-MAP.md` and its §0 table's 82 rows' files — `docs/l1-sign.html` among them — by `fingerprint`; `CryptoTZ/` and `CryptoReports/` by `number`; the refs by `refs` — §2 item 1. *Capture host, written:* `/root/tz66-work/**` with `wt`, `inst`, `first`, `selftest-tmp` and the worktree's record; the guard's self-test's tree under `/tmp`; `/root/liq-guard-svc/`'s guard and `adv3.py`, installed or put back; `/var/lib/liq-guard/`'s `prove.json`, `trades-open.json`, `trades.jsonl`, `state.json`, `memory.json`, `journal/` and `service.log`; the transient unit; the forensic store's `tz66-work--*`; earlier session directories — §2 item 2. *Read:* `/proc`, `df`, the recorder's store by `find` and `grep -c`, five units' `systemctl show`, `ip -4` counted, the installed files by `sha256sum`, `cmp`, `ls` and `stat`, `/etc/liq-guard` by `ls` and the guard's modes, six fields of `state.json` and two of `prove.json` by B-DEPLOY, `prove.json` and `service.log`'s tail by §3 step 10 — §2 item 3. *Network:* the written authorization's and GitHub's — §2 item 4. **Intersections found and resolved in this reading:** B-DEPLOY's own host reads — `find`, `df` and `grep -c` of the recorder's store — against §2 item 5's "read by nothing but §0.3's" — item 5 rewritten to name both host gates' reads as its exemption; B-DEPLOY's `grep -q` of `service.log`'s last five lines, absent from item 3 — added. **By content class:** an output carrying a credential, the chat id, the host's address or a figure of the Boss's positions and trades — the guard's messages to his chat and phone carry them and are named in §2 item 6 as the product; `trades.jsonl`, `trades-open.json`, `memory.json` and the journal carry them and are read by the guard's modes alone; `prove`, `status`, `scan`, `ls` and B-DEPLOY print counts, names, sizes, booleans, settings and states alone — `mode_prove`'s fourteen gate lines and `mode_status`'s keys read for it (C7); **G-PRINT seeks credentials, the chat id and the host's addresses, not symbols — §1.12 and §8 rewritten in this reading to say so**, the rest held by what the modes print. **No other intersection.** |
| **C2** | origin of every expectation | **Computed by an implementation independent of the one under test:** the five files' and the base's lines, bytes and SHA-256 — `wc` and `sha256sum` over the bytes, and §0.1's script run by the Architect against this file on a clone of `main` at `3eefdfb`: on `stage`, five lines `created`, again five `equal, kept`; on `branch`, one `created` and one `replaced the second version`; the numstat's `1876 80` and `3323 0` — `git diff --numstat --diff-algorithm=myers` on that branch, histogram's `1875 79` beside it the reason the algorithm is named; **`177` checks — counted by a profiler outside the self-test's own counter, `177` calls of `check`**; the trips' `95`, `110`, `30` and `0.3`, the flip's fees `0.3` and `0.4`, three fills' entry `99`, the BNB fee `1.2` and the settled net `808.65` — exact rationals; Wilson's `23.659` and `76.341` at `5` of `10` and `5.668` and `50.984` at `2` of `10` — `60`-digit decimals, `23.658959361548727`, `76.341040638451273`, `5.668094798069334` and `50.984315327927661`, against the self-test's tolerance `0.01`; the morning's `1796364000` — `2026-12-04 06:00:00` UTC, `10:00` in Batumi at UTC+4. **Quoted from a committed artifact:** the fingerprint line's revision and its `82`, `79`, `2`, `1` — map §0 of revision `2026-12-04-a`, which the staged checker's `fingerprint` printed verbatim on a copy of `main` with this revision; `141` of `141` and `refused by the hook: 5` — TZ-55's report, its lines 18 and 372, and the Architect's two runs of the checker's self-test; the second version's two hashes, lines and bytes and ADV-3's — map §0's rows; `7,400,000,000` — the checker's `RECLAIM_FLOOR`, its line 295, and map §6; `100,663,296` and `5min` — the unit file's `MemoryMax=96M` and `WatchdogSec=300`; `21,970,944` — map §6, memory; `/dev/vda2`, `31612203008` and `e3975b5…` — map §6, host identity. **Inequalities, holding for every admissible value:** `polls_ok` at least `150` in `900` s at `5` s a pass; `MemAvailable` at or above its floor; `NRestarts` `0`. **No expectation depends on a quantity this TZ measures.** |
| **C3** | shape of every diff | **Not additive:** `guard/liq-guard.py` is on `main` since TZ-55's merge, and this TZ replaces it whole — by myers' diff `80` of the second version's lines go and `1,876` come: the module's docstring and constants, and the definitions §5 names. `research/tz66-liq-guard-v3.py` is new: none replaced. The unit file is not touched. **The words "insertions only" appear nowhere in this file.** |
| **C4** | cost of every check | §6, at the populations' upper bounds: the self-tests under `1` s each — the guard's `0.57` to `0.70` s over six runs, the checker's `0.70` and `0.72` s; the checker's modes about `1` s over `82` rows; `reclaim` under `2` s over at most `50,000,000` bytes; `scan` under `1` s over the logs; B-DEPLOY at most about `4,100` s, almost all of it the Boss's three waits of at most `905` s and G-LIVE's `900` s; the positions unwatched only between the second's stop and the prove's first wait, and between the prove's end and the third's start. **No check reaches `3,600` s of compute.** Each fail-fast bound derived beside it in §6; §3 step 9's `3,300` s is G-PROVE's three waits of `905` s and a read's `570`. |
| **C5** | every count | `five` staged files and `two` on the branch — §0.1's `FILES`; `six` credential files in H4 — Appendix A's `CREDENTIALS`, five rows `True`, and `tg-chat`; `fourteen` gates — `PROVE_GATES`; `H1` to `H5` — §0.3's five bullets; `seven` commands in H5 — `ip`, `df`, `systemd-run`, `install`, `cmp`, `sha256sum`, `stat`; `five` reads of memory — B-DEPLOY's loop `1 2 3 4 5`; `three` waits — G-SEE, G-LOOK and G-ALARM; `four` examples — `samples()`'s two and `samples3()`'s two; `six` fields of `state.json` — B-DEPLOY's `state` calls; `fourteen` mutations — §7's list; `82` rows of map §0; `127` checks of the second version — TZ-55 — of whose `108` call sites `105` are kept verbatim and `3` rewritten, and `158` call sites making the third's `177`; `141` checks of the checker; `83` references to Appendix A, `82` distinct; `9` rows of map §9. Each re-derived from the set it counts. |
| **C6** | every population | `polls_ok` — the third version's passes since its start, read at `60` s and `900` s; `disk_faults` — its writes since its start; `MemAvailable` — five reads a minute apart at B-DEPLOY's step 2; `scan` — every `.log` under `/root/tz66-work/logs/`, then the report; `fingerprint` — map §0's `82` rows; `reclaim` — every regular file of `/root/tz66-work` but `wt` and `selftest-tmp`; `scratch` — the UUID directories beside this session's own; G-POS, G-ACCOUNT, G-ORDERS and G-SEE — what Binance serves at the prove's instant; G-HIST — one held symbol's fills of seven days, or `BTCUSDT`'s where none is held, the account's realized PnL and liquidation orders of seven days, that symbol's `250` daily candles; G-LOOK — the four examples; **«Итоги»'s share, interval, result and table — every closed trade of `trades.jsonl`, live and history**, the interval from `10`, the table's groups by side and by ADV-3's state at the entry, a state of `0` or none in neither; the facts — groups of at least `5`; the holds — the medians of gains and of losses; the panel and «Детали» — the positions of the last read; the cost's weights — a minute's passes. |
| **C7** | every signature and every behaviour | **The checker, read in its staged bytes — TZ-55's at `1f7e9e83…` with §0.1's edits, which change no line's number:** `def mode_fingerprint():`, lines 1087 to 1122, printing `FINGERPRINT PASS: revision %s; anchors 6 of 6, 4 re-derived; rows %d: frozen %d of %d equal, tracked %d, reported %d; …` at line 1119; `def mode_number():`, lines 1125 to 1133, `NUMBER %s` `PASS - 2 of 2` at line 1131; `def mode_refs():`, lines 1136 to 1147, `assert not branch, "BLOCKED: refs/heads/%s exists on origin already"` at line 1146; `def mode_scratch(own):`, lines 1231 to 1245; `def mode_reclaim(trees):`, lines 1264 to 1311, `RECLAIM PASS` at line 1309; `RECLAIM_FLOOR = STREAM_FLOOR + 100000000`, line 295; `MAP_REVISION = "2026-12-04-a"`, line 88; `MAP_ROWS = {"frozen": 79, "tracked": 2, "reported": 1}`, line 94; `WORK = "/root/tz66-work"`, line 103. **ADV-3, read from `main` at `81ef0112…`:** `def signs(days, closes, i):`, line 200; `def signal(days, closes, i):`, line 211; `def true_range(c, days, i):`, line 233; `def unit(c, days, i):`, line 238; `LOOKBACKS, ATR_DAYS, STOP_N, …`, line 22; `RELIABILITY, STRONG_JUSTIFIED = 1, False`, line 41 — the names `load_adv3` compiles alone and the self-test runs. **Appendix A's own:** `83` references of the form `name`, lines a to b, or `NAME`, line n, **each filled from Appendix A's syntax tree**. **Every sentence of §1 read against the lines it describes — `Guard.track`, `Guard.settle`, `Guard.finish_trade`, `Guard.orders_step`, `Guard.history`, `Guard.morning`, `Guard.panel`, `start_note`, `liq_card`, `risk_mark`, `details_messages`, `details_buttons`, `position_card`, `new_card`, `facts_of`, `results_text`, `wilson`, `load_adv3`, `mode_prove`'s `ask` and `watch`, `mode_status` and `mode_scan` — and where the code did not do what the sentence said, one or the other changed before sending:** the followed trades written when a trade opens or ends and every `30` s, not at each event; the copy buttons for the three positions nearest the liquidation that are short of the target; the best and worst prices since the guard first read the position; the liquidation fact shown wherever there is one; the prove's watcher journaling its alarms; the history's passes, `14` a symbol; G-PRINT's reach; **and three in the code itself, each pinned by a new check and a mutation it catches — adds counted by order, not by fill; a close after one read not taken; and a history started again writing no trade the record holds already** — and the prove's and `secrets`' texts naming `ТЗ-66`, not `ТЗ-55`. **Every behaviour §1 attributes is pinned by a self-test check §7 names**, run on these bytes. **Telegram's** `blockquote expandable` and `message_effect_id` — Bot API 7.4 — `copy_text` — 7.11 — button `style` and custom emoji for a bot whose owner has Premium — 9.4, 2026-02-09 — and rich messages — 10.1, 2026-06-11 — **are read from Telegram's changelog by the Architect on 2026-12-04, not measured;** G-TG, G-SEE and G-LOOK send them, and a refusal falls back to the second version's buttons. **Binance's** three months of fills and income, `userTrades`' and `forceOrders`' seven-day windows, the algo service's open orders since 2025-12-09 and each endpoint's weight are read from its documentation, not measured; G-ACCOUNT, G-ORDERS and G-HIST measure the paths. |
| **C8** | every cross-reference | **This file:** §0.0 to §0.4, §1.1 to §1.14, §2 items 1 to 6, §3 steps 1 to 12, §4 to §10 — `30` references to its own sections, each resolved to a heading that exists and to the text it names. **CANON `2026-11-29-a`:** hard rules 2, 5, 13, 14, 15 and 17; §1.6 — direction closed; the Boss's standing instruction of 2026-11-13 — "an order placed on an unmeasured rule spends his money on a guess"; PART V's tool "judged against his trading without it"; PART VI's sixth rule — a read before the venue has recorded is read again; PART VII — ADV-3's only implementation, the rating `1/5`, "It never adds margin, opens or closes" and "a top-up with a cap is his decision, a step of its own" — each read in the file and supporting its sentence. **The map, revision `2026-12-04-a`:** §0 and its table, §1, §3's units and trees, §6's eleven rows the header names — `host`, `host identity, for TZ host gates`, `language`, `git remote`, `egress`, `disk`, `disk floors and caps`, `memory`, `process supervision`, `sandbox limit — destructive actions`, `harness — background output` — and §7 items 86, 91, 95, 115, 118, 137, 138, 144, 167, 174, 176, 195, 196, 197, 198 and 230, each read in full, its disposition column included (PART VI, the fifth rule); **items 195 and 196, cited by §0.3 and §1.1 and absent from the first draft's header, added; item 198's duty — the wait stated as the code runs it, the positions watched through the prove — discharged by §1.10, and the map's item marked specified.** §9 rows O10 and O11. **The contract:** §1 steps 1 to 4, §4.2, §5, §8 and §10. **The Boss's own words, compared with his message character by character:** "I am missing a (DETAILS) button. When pressed, it should display up-to-date information about my open trades!", "THE DISPLAY MUST ABSOLUTELY BE A BLOCK WITH A DYNAMIC PANEL CONTAINING A DOWNWARD ARROW", "IT MUST BE VISUALLY CLEAR AND EASY TO READ, USING COLOR-CODED ALERTS, SEPARATE LINES, AND COMPLETE INFORMATION ABOUT ALL ACTIVE TRADES!", "IMPLEMENT TRACKING AND ANALYTICS FOR MY OPEN BINANCE FUTURES TRADES, so that we can calculate a success rate for the overall results!", "We are keeping this logic and button", "When I open a new trade, the watchdog does not actually send me a notification about the new trade.", "I DID NOT SEE A RECOMMENDATION IN THE ACTUAL CHAT NOTIFICATION INDICATING HOW MUCH ADDITIONAL MARGIN I NEED TO ADD!", "The (Binance) button below the alert must be removed; I do not use it.", "must arrive exactly at 10:00", "(🛡 Watchdog Active · 1 position · Everything is under control ♻️)" and "each trade is a card or block with an expandable section" — each a substring of it. |
| **Converted** | hard rule 13 | **The host's state cannot be read from this session:** that the second version runs at TZ-55's bytes, that its unit file is unchanged and that `adv3.py` is absent — H4 and B-DEPLOY's step 1 read them and BLOCK. |

---

## Appendix A — the guard, byte for byte

### `guard/liq-guard.py`

```python file=guard/liq-guard.py
#!/usr/bin/env python3
"""liq-guard.py - the liquidation guard, its third version (TZ-66; TZ-55's second, CANON PART VII): the Boss's Binance
USD-M futures positions read every five seconds through a key that can read and nothing else. Since TZ-66 each position
is followed from its opening to its close - told when opened, added to, cut or given margin, and closed with its result
after fees and funding, read from Binance's own fills - into a record with three months of history, «Итоги»; «Детали»
shows every position as a card whose quote opens; the margin to the target stays in every alarm's preview, beside a
button that copies it; «Сторож активен» comes at 10:00 in Batumi; a pinned panel keeps the state in view. For each position, two things:
its distance from the mark price to the liquidation price, held against his three stages - a loud notice, Pushover's
emergency alarm, a last alarm - each with the margin that moves the liquidation price to his target; and its gain from
the entry price - told from his threshold on, at each new record, and when the price gives back a third and a half of
the record. An alarm he acknowledges, or the card's «Я в деле», silences every call about that position while he
works, and its card in Telegram updates itself; margin he adds is seen and confirmed. Every message about a position
opens with its side's colour - green for a long, red for a short - and goes through that side's own Pushover
application where he made one. The guard's own loss of Binance is alarmed too. It never trades and holds no key that
can. Standard library only; every connection IPv4, because the key is bound to the host's IPv4 address.

Modes:
    secrets     the Boss, at his terminal: each credential not yet on the host - the Binance key and secret, the
                Pushover user key and the three application tokens, the Telegram token, the dead-man's ping address -
                each hidden, each written once, 0600, root's; the optional ones may be skipped
    find-chat   the one private chat that sent /start to the guard's bot, pinned
    prove       every request path proved through this file's own functions, the key's permissions read, what the
                guard sees and how its alerts look confirmed by the Boss, and a test alarm acknowledged on his phone
                (CANON hard rule 14); its record prove.json
    serve       the unit's loop, under systemd, Type=notify with a watchdog
    status      the guard's own state from its files - no symbol, price, size or margin is printed
    scan FILE.. G-PRINT: in each file, the occurrences of every credential, the chat id and this host's own IPv4
                addresses - counts alone; exit 4 where any is found
    selftest    every pure function and every flow against stand-ins, and `secrets` at a real pseudo-terminal
Exits: 0 done; 1 a failed assert or a BLOCK; 2 refused - a key that can do more than read, or a credential missing or
malformed - which the unit does not restart; 4 a reading's FAIL. Never printed by any mode: a key, secret, token,
user key, ping address, chat id, address of this host, or any figure of a position."""
import ast
import bisect
import datetime as dt
import getpass
import hashlib
import hmac
import html
import http.client
import json
import math
import os
import re
import signal
import socket
import ssl
import sys
import threading
import time
import types
import urllib.parse

if not __debug__:
    sys.stderr.write("liq-guard: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

# ---- constants: none is measured by this file -------------------------------------------------------------------

ETC = "/etc/liq-guard"
VAR = "/var/lib/liq-guard"
UA = "btc-5m-twap-liq-guard"
FAPI, SAPI, PUSHOVER, TG, HC = "fapi.binance.com", "api.binance.com", "api.pushover.net", "api.telegram.org", "hc-ping.com"
POSITION_PATHS = ("/fapi/v3/positionRisk", "/fapi/v2/positionRisk")
POLL_S = 5                    # one read of the positions; its weight 5 is 60 a minute of Binance's 2,400
TIMEOUT_S = 10                # a request's socket timeout: two reads and a send fit a watchdog interval
RECV_WINDOW = 10000           # ms; the clock is read from Binance every hour besides
BLIND_S = 120                 # no read for this long: the guard is blind and says so
BLIND_REPEAT_S = 1800
TIME_SYNC_S, BRACKETS_S, PERM_S, PERM_RETRY_S = 3600, 3600, 6 * 3600, 60
HC_S, TICK_S, STATE_S = 60, 600, 30
ERR_EVERY_S = 60             # one journal line a minute for a repeating error
KEEP_DAYS = 90               # journal files older than this are removed at the tick
BACKOFF_S = {429: 60, 418: 300}   # Binance's rate refusals: no request to it until this has passed
DEFAULT_THRESHOLDS = (5.0, 3.0, 1.5)   # percent of the mark price: the three stages; the Boss's own are kept
REARM_PP = 1.0                # a stage re-arms once the distance is this many points above its threshold
TARGET_PCT = 5.0              # the distance the margin hint aims the liquidation price at - the Boss's; «Цель N»
PROFIT_FROM = 7.0             # the gain from the entry, percent of the price, from which records are told; «Прибыль N»
RECORD_STEP_PP, RECORD_STEP_X = 3.0, 1.25   # the next record: 3 points above the last told, or a quarter, the larger
PULLBACK_MIN_PP = 2.0         # a retreat is told once a third of the peak gain is given back, and at least this
ENTRY_MOVE = 0.001            # an entry price moved by this share - margin averaged in - is a new position's gains
ENGAGE_S = 600                # an acknowledged alarm or «Я в деле»: no call about that position for this long
LAST_LINE_PCT = 1.0           # while he works: one alarm at this distance, or the third stage where it is lower ...
LAST_QUIET_S = 180            # ... where no margin has been seen added for this long
TOPUP_REL = 0.002             # a liquidation price moved away by this share of itself is margin added
LIVE_EDIT_S = 10              # a live card is edited at most this often
TREND_S, HIST_S = 300, 900    # the trend shown is over five minutes; fifteen are kept
ALARM_RETRY_S, ALARM_EXPIRE_S = 30, 3600       # Pushover's emergency priority: its minimum retry, an hour
TEST_EXPIRE_S, TEST_WAIT_S, RECEIPT_EVERY_S = 900, 900, 10
PUSH_PER_HOUR = 20
OUTBOX_TRIES = 10
OUTBOX_MAX = 100             # Telegram messages beyond this, oldest first, are dropped; alarms never
TG_PER_PASS = 5              # Telegram messages sent in one pass; the rest wait for the next
COOLDOWN_S = 15              # a host that failed at the network is not tried again for this long
HEARTBEAT_UTC = (19, 0)       # 23:00 in Batumi
LOCAL = dt.timezone(dt.timedelta(hours=4))     # Batumi: UTC+4, no daylight saving
VERSION = 3
MORNING_LOCAL = (10, 0)       # «Сторож активен» at 10:00 in Batumi - the Boss's hour (TZ-66)
CLEAN_GAP_S = 120             # a start this soon after a clean stop of the same code says nothing in the chat
ORDERS_S = 60                 # stop and limit orders read this often while a position is open: weight 40 + 40 a minute
ACCOUNT_S = 30                # the account's totals kept this long for a view
PANEL_S = 60                  # the pinned panel edited at most this often
NEW_LIVE_S = 600              # a new position's card kept live this long: a stop placed after it is shown
SETTLE_EVERY_S, SETTLE_GIVEUP_S = 10, 3600   # a closed trade's fills read again until they account for it
HIST_DAYS = 89                # the history reaches this far back: Binance keeps three months of fills and income
WEEK_MS = 7 * 86400 * 1000    # userTrades' and forceOrders' longest window
QTY_EPS = 1e-9
ADD_REL = 0.01                # a size up by 1% is an add, down by 1% a partial close
WALLET_REL, WALLET_MIN = 0.005, 1.0   # an isolated wallet up this share and this many USDT, its size unchanged: margin
STATS_MIN, FACT_MIN = 30, 5   # below 30 trades «мало для выводов»; a fact compares groups of 5 trades at least
KLINES_N = 250                # daily candles a coin: ADV-3's 112 days and N's 20 behind the oldest entry of the history
ADV3 = ("adv3.py", "81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1")
EFFECT_WIN = "5046509860389126442"   # 🎉, Telegram's message effect in private chats; once refused, never sent again
FIND_CHAT_S = 1800
PROVE_GATES = ("G-CRED", "G-TIME", "G-KEY", "G-POS", "G-BRACKET", "G-ACCOUNT", "G-ORDERS", "G-HIST", "G-PUSH", "G-TG",
               "G-SEE", "G-LOOK", "G-ALARM", "G-HC")
PROVE_POLL_S = 5             # the prove's short polls while it waits: the positions watched between them (item 198)
SEE_WAIT_S = 900             # each of the Boss's answers at prove
LONG_POLL_S = 25             # Telegram's long poll in find-chat and prove; their sockets wait 40 s
YES, NO = ("да", "yes", "совпадает"), ("нет", "no", "не совпадает")
READ_PERMS = ("enableReading", "enableFixReadOnly")
CORE_PERMS = ("enableReading", "ipRestrict", "enableWithdrawals", "enableFutures", "enableSpotAndMarginTrading")
SOUND = {"liq1": "spacealarm", "liq2": "siren", "liq3": "persistent", "record": "cashregister", "pullback": "falling",
         "blind": "mechanical", "test": "siren", "sample": "pushover"}
BINANCE_URL = "https://www.binance.com/ru/futures/%s"
DOT = {"LONG": "🟢", "SHORT": "🔴"}
STAGE = {1: ("⚠️", "Ликвидация близко"), 2: ("🚨", "Тревога"), 3: ("🆘", "Последний рубеж")}
LABEL = {"binance-key": "ключ Binance", "binance-secret": "секрет Binance", "pushover-user": "User Key Pushover",
         "pushover-token": "токен Pushover", "tg-token": "токен бота", "hc-url": "адрес пинга",
         "pushover-long": "токен «Сторож LONG»", "pushover-short": "токен «Сторож SHORT»"}
KEYBOARD = {"keyboard": [[{"text": "Статус"}, {"text": "Детали"}], [{"text": "Итоги"}, {"text": "Настройки"}],
                         [{"text": "Тест"}, {"text": "Помощь"}]],
            "resize_keyboard": True, "is_persistent": True}
IPV4 = re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b")
CREDENTIALS = (   # name, form, required, the Boss's prompt
    ("binance-key", r"[A-Za-z0-9]{32,128}", True,
     "Binance — API Key ключа «только чтение» (ввод скрыт): "),
    ("binance-secret", r"[A-Za-z0-9]{32,128}", True,
     "Binance — Secret Key того же ключа (ввод скрыт): "),
    ("pushover-user", r"[A-Za-z0-9]{30}", True,
     "Pushover — ваш User Key, вверху страницы pushover.net (ввод скрыт): "),
    ("pushover-token", r"[A-Za-z0-9]{30}", True,
     "Pushover — API Token приложения «Сторож» (ввод скрыт): "),
    ("tg-token", r"[0-9]{5,12}:[A-Za-z0-9_-]{30,64}", True,
     "Telegram — токен бота «Сторож» от BotFather (ввод скрыт): "),
    ("hc-url", r"https://hc-ping\.com/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", False,
     "healthchecks.io — адрес пинга (https://hc-ping.com/…), или просто Enter — без него (ввод скрыт): "),
    ("pushover-long", r"[A-Za-z0-9]{30}", False,
     "Pushover — API Token приложения «Сторож LONG» (зелёная иконка), или Enter — без него (ввод скрыт): "),
    ("pushover-short", r"[A-Za-z0-9]{30}", False,
     "Pushover — API Token приложения «Сторож SHORT» (красная иконка), или Enter — без него (ввод скрыт): "),
)
FORM = {n: re.compile(f) for n, f, _r, _p in CREDENTIALS}
FORM["tg-chat"] = re.compile(r"-?[0-9]{1,20}")


def out(*parts):
    sys.stdout.write(" ".join(str(p) for p in parts) + "\n")
    sys.stdout.flush()


def utc(t):
    return dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


# ---- files -------------------------------------------------------------------------------------------------------

def file_state(path):
    """A path's kind, mode, owner and size - never its content: all that is printed of a credential."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return "absent"
    kind = "dir" if os.path.isdir(path) and not os.path.islink(path) else (
        "file" if os.path.isfile(path) and not os.path.islink(path) else "other")
    return "%s mode %04o uid %d bytes %d" % (kind, st.st_mode & 0o7777, st.st_uid, st.st_size)


def private_file_ok(path, mode=0o600, uid=0):
    """A regular file, not a link, of `uid`, of `mode`, not empty."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return False
    return (os.path.isfile(path) and not os.path.islink(path) and st.st_uid == uid
            and st.st_mode & 0o7777 == mode and st.st_size > 0)


def private_dir(path, uid=0):
    """`path` made 0700 where absent; asserted a directory of `uid`, 0700, not a link."""
    if not os.path.isdir(path):
        os.mkdir(path, 0o700)
    st = os.lstat(path)
    assert not os.path.islink(path) and st.st_uid == uid and st.st_mode & 0o7777 == 0o700, \
        "%s: %s" % (path, file_state(path))


def write_private(path, data, uid=0):
    """`data` to `path` by exclusive create, 0600 from its first byte. Returns the bytes written."""
    private_dir(os.path.dirname(path), uid)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    assert private_file_ok(path, uid=uid), "%s: %s" % (path, file_state(path))
    return len(data)


def replace_private(path, data, uid=0):
    """`data` to `path` through a 0600 file beside it and a rename: no reader sees half a file."""
    private_dir(os.path.dirname(path), uid)
    tmp = path + ".tmp"
    if os.path.exists(tmp):
        os.unlink(tmp)
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)


def read_credentials(etc=ETC, uid=0):
    """{name: value} of every credential present; refused (exit 2) where a required one is absent, malformed, or
    not a 0600 file of `uid`. The dead-man's address may be absent."""
    creds, problems = {}, []
    for name in [c[0] for c in CREDENTIALS] + ["tg-chat"]:
        path = os.path.join(etc, name)
        required = name == "tg-chat" or dict((c[0], c[2]) for c in CREDENTIALS)[name]
        if not os.path.lexists(path):
            if required:
                problems.append("%s absent" % name)
            continue
        if not private_file_ok(path, uid=uid):
            problems.append("%s: %s" % (name, file_state(path)))
            continue
        with open(path, encoding="utf-8") as fh:
            v = fh.read().strip()
        if not FORM[name].fullmatch(v):
            problems.append("%s malformed, %d bytes" % (name, len(v)))
            continue
        creds[name] = v
    return creds, problems


class Scrub:
    """Every loaded secret and every IPv4 address out of a text before it is printed, journaled or sent."""

    def __init__(self, creds=None):
        self.values = sorted((v for k, v in (creds or {}).items() if k != "tg-chat" and v), key=len, reverse=True)

    def __call__(self, text):
        t = str(text)
        for v in self.values:
            t = t.replace(v, "***")
        return IPV4.sub("x.x.x.x", t)


# ---- the network: IPv4 alone, one kept connection a host ----------------------------------------------------------

class V4HTTPS(http.client.HTTPSConnection):
    """An HTTPS connection whose every (re)connect resolves the host to IPv4 alone."""

    def connect(self):
        infos = socket.getaddrinfo(self.host, self.port, socket.AF_INET, socket.SOCK_STREAM)
        assert infos, "no IPv4 address for %s" % self.host
        sock = socket.create_connection(infos[0][4], self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class Net:
    """call(host, method, path, body, headers) -> (status, bytes). A kept connection is reopened once where the
    server closed it while idle; a host that failed at the network is not tried again for COOLDOWN_S, so that one
    pass of the loop waits at most one timeout a host."""

    def __init__(self, timeout=TIMEOUT_S, clock=time.monotonic):
        self.timeout, self.clock, self.conns, self.count, self.down_until = timeout, clock, {}, {}, {}

    def call(self, host, method, path, body=None, headers=()):
        if self.clock() < self.down_until.get(host, 0.0):
            raise ConnectionError("%s not tried: it failed less than %d s ago" % (host, COOLDOWN_S))
        try:
            return self._call(host, method, path, body, headers)
        except (OSError, http.client.HTTPException):
            self.down_until[host] = self.clock() + COOLDOWN_S
            raise

    def _call(self, host, method, path, body, headers):
        hdrs = dict(headers)
        hdrs.setdefault("User-Agent", UA)
        self.count[host] = self.count.get(host, 0) + 1
        for attempt in (1, 2):
            c = self.conns.get(host)
            reused = c is not None and c.sock is not None
            if c is None:
                c = self.conns[host] = V4HTTPS(host, 443, timeout=self.timeout,
                                               context=ssl.create_default_context())
            try:
                c.request(method, path, body=body, headers=hdrs)
                r = c.getresponse()
                data = r.read()
                if r.will_close:
                    c.close()
                return r.status, data
            except (http.client.RemoteDisconnected, BrokenPipeError, ConnectionResetError):
                c.close()
                self.conns.pop(host, None)
                if attempt == 2 or not reused:
                    raise
            except Exception:
                c.close()
                self.conns.pop(host, None)
                raise


def json_of(data):
    try:
        return json.loads(data.decode("utf-8"))
    except (ValueError, UnicodeDecodeError, AttributeError):
        return None


class Refused(Exception):
    """A request the far end answered and refused: its status and its own words."""

    def __init__(self, host, status, words):
        Exception.__init__(self, "%s answered %s: %s" % (host, status, words))
        self.status, self.words = status, words


class Binance:
    def __init__(self, net, key, secret, now=time.time):
        self.net, self.key, self.secret, self.now, self.offset_ms = net, key, secret, now, 0
        self.position_path = None

    def _get(self, host, path, signed=False):
        headers = [("Accept", "application/json")] + ([("X-MBX-APIKEY", self.key)] if signed else [])
        status, data = self.net.call(host, "GET", path, None, headers)
        doc = json_of(data)
        if status != 200 or doc is None:
            words = ("%s %s" % (doc.get("code"), doc.get("msg"))) if isinstance(doc, dict) else "%d bytes" % len(data)
            raise Refused(host, status, words)
        return doc

    def signed(self, host, path, params=()):
        ts = int(self.now() * 1000) + self.offset_ms
        q = urllib.parse.urlencode(list(params) + [("recvWindow", RECV_WINDOW), ("timestamp", ts)])
        sig = hmac.new(self.secret.encode(), q.encode(), hashlib.sha256).hexdigest()
        return self._get(host, "%s?%s&signature=%s" % (path, q, sig), signed=True)

    def sync_time(self):
        t0 = self.now()
        doc = self._get(FAPI, "/fapi/v1/time")
        t1 = self.now()
        assert isinstance(doc, dict) and isinstance(doc.get("serverTime"), int), "time: %r" % (doc,)
        self.offset_ms = doc["serverTime"] - int((t0 + t1) * 500)
        return self.offset_ms

    def positions(self):
        paths = (self.position_path,) if self.position_path else POSITION_PATHS
        for k, path in enumerate(paths):
            try:
                doc = self.signed(FAPI, path)
            except Refused as e:
                if e.status == 404 and k + 1 < len(paths):
                    continue
                raise
            self.position_path = path
            return doc
        raise AssertionError("unreachable")

    def brackets(self, symbol):
        return self.signed(FAPI, "/fapi/v1/leverageBracket", [("symbol", symbol)])

    def restrictions(self):
        return self.signed(SAPI, "/sapi/v1/account/apiRestrictions")

    # -- the third version's reads (TZ-66): each a GET, signed but klines and a price ---------------------------------
    def account(self):
        return self.signed(FAPI, "/fapi/v3/account")

    def algo_orders(self):
        return self.signed(FAPI, "/fapi/v1/openAlgoOrders")

    def open_orders(self):
        return self.signed(FAPI, "/fapi/v1/openOrders")

    def user_trades(self, symbol, start_ms, end_ms):
        """Every fill of `symbol` in [start_ms, end_ms], a window of at most seven days, 1,000 a page; a full page is
        followed from its last fill's instant, its rows deduplicated by id."""
        assert 0 < end_ms - start_ms <= WEEK_MS, "a userTrades window over seven days"
        rows, seen, t = [], set(), start_ms
        for _k in range(20):
            page = self.signed(FAPI, "/fapi/v1/userTrades", [("symbol", symbol), ("startTime", t), ("endTime", end_ms),
                                                             ("limit", 1000)])
            assert isinstance(page, list), "userTrades: not a list"
            new = [r for r in page if isinstance(r, dict) and r.get("id") not in seen]
            seen.update(r.get("id") for r in new)
            rows += new
            if len(page) < 1000 or not new:
                return rows
            t = max(r.get("time", t) for r in new)
        raise AssertionError("userTrades: more than 20 pages in one window")

    def income(self, start_ms, end_ms, kind=None, symbol=None):
        """Income rows in [start_ms, end_ms] of one kind and symbol where named, 1,000 a page, followed from the last
        row's instant and deduplicated by kind and transaction id."""
        rows, seen, t = [], set(), start_ms
        for _k in range(50):
            params = [("startTime", t), ("endTime", end_ms), ("limit", 1000)]
            params += [("incomeType", kind)] if kind else []
            params += [("symbol", symbol)] if symbol else []
            page = self.signed(FAPI, "/fapi/v1/income", params)
            assert isinstance(page, list), "income: not a list"
            new = [r for r in page if isinstance(r, dict) and (r.get("incomeType"), r.get("tranId")) not in seen]
            seen.update((r.get("incomeType"), r.get("tranId")) for r in new)
            rows += new
            if len(page) < 1000 or not new:
                return rows
            t = max(r.get("time", t) for r in new)
        raise AssertionError("income: more than 50 pages")

    def force_orders(self, start_ms, end_ms, symbol=None):
        """The account's liquidation orders in a window of at most seven days."""
        assert 0 < end_ms - start_ms <= WEEK_MS, "a forceOrders window over seven days"
        params = [("startTime", start_ms), ("endTime", end_ms), ("limit", 100)] + ([("symbol", symbol)] if symbol else [])
        doc = self.signed(FAPI, "/fapi/v1/forceOrders", params)
        assert isinstance(doc, list), "forceOrders: not a list"
        return doc

    def klines(self, symbol):
        return self._get(FAPI, "/fapi/v1/klines?" + urllib.parse.urlencode([("symbol", symbol), ("interval", "1d"),
                                                                          ("limit", KLINES_N)]))

    def ticker(self, symbol):
        doc = self._get(FAPI, "/fapi/v1/ticker/price?" + urllib.parse.urlencode([("symbol", symbol)]))
        return num(doc.get("price")) if isinstance(doc, dict) else None


class Pushover:
    def __init__(self, net, token, user):
        self.net, self.token, self.user = net, token, user

    def _post(self, path, fields):
        body = urllib.parse.urlencode(fields).encode()
        status, data = self.net.call(PUSHOVER, "POST", path, body,
                                     [("Content-Type", "application/x-www-form-urlencoded")])
        doc = json_of(data)
        if status != 200 or not isinstance(doc, dict) or doc.get("status") != 1:
            words = "; ".join(doc.get("errors") or []) if isinstance(doc, dict) else "%d bytes" % len(data)
            raise Refused(PUSHOVER, status, words)
        return doc

    def validate(self):
        return self._post("/1/users/validate.json", {"token": self.token, "user": self.user})

    def send(self, title, message, priority, expire=ALARM_EXPIRE_S, sound=None, url=None, url_title=None, html=True):
        fields = {"token": self.token, "user": self.user, "title": title[:250], "message": message[:1024],
                  "priority": priority}
        if html:
            fields["html"] = 1
        if sound:
            fields["sound"] = sound
        if url:
            fields.update(url=url[:512], url_title=(url_title or url)[:100])
        if priority == 2:
            fields.update(retry=ALARM_RETRY_S, expire=expire, tags="liq-guard")
        return self._post("/1/messages.json", fields).get("receipt")

    def receipt(self, receipt):
        assert re.fullmatch(r"[A-Za-z0-9]{20,40}", receipt or ""), "receipt: malformed"
        status, data = self.net.call(PUSHOVER, "GET", "/1/receipts/%s.json?token=%s" % (receipt, self.token))
        doc = json_of(data)
        if status != 200 or not isinstance(doc, dict) or doc.get("status") != 1:
            raise Refused(PUSHOVER, status, "receipt")
        return doc

    def cancel(self, receipt):
        assert re.fullmatch(r"[A-Za-z0-9]{20,40}", receipt or ""), "receipt: malformed"
        return self._post("/1/receipts/%s/cancel.json" % receipt, {"token": self.token})


class Telegram:
    def __init__(self, net, token):
        self.net, self.token = net, token

    def call(self, method, **params):
        status, data = self.net.call(TG, "POST", "/bot%s/%s" % (self.token, method),
                                     json.dumps(params).encode(), [("Content-Type", "application/json")])
        doc = json_of(data)
        if not isinstance(doc, dict) or doc.get("ok") is not True:
            raise Refused(TG, status, doc.get("description") if isinstance(doc, dict) else "%d bytes" % len(data))
        return doc["result"]

    def send(self, chat, text, quiet=False, buttons=None, effect=None):
        """A message in HTML; with `buttons`, an inline keyboard of them, else the chat's own keyboard; with `effect`,
        Telegram's animated effect of that id."""
        params = dict(chat_id=int(chat), text=text[:4000], parse_mode="HTML", disable_notification=bool(quiet),
                      link_preview_options={"is_disabled": True},
                      reply_markup={"inline_keyboard": buttons} if buttons else KEYBOARD)
        if effect:
            params["message_effect_id"] = str(effect)
        return self.call("sendMessage", **params)

    def pin(self, chat, message_id):
        return self.call("pinChatMessage", chat_id=int(chat), message_id=int(message_id), disable_notification=True)

    def edit(self, chat, message_id, text, buttons=None):
        """A message of the bot's edited in place - no notification; a text unchanged is no fault."""
        params = dict(chat_id=int(chat), message_id=int(message_id), text=text[:4000], parse_mode="HTML",
                      link_preview_options={"is_disabled": True})
        if buttons:
            params["reply_markup"] = {"inline_keyboard": buttons}
        try:
            return self.call("editMessageText", **params)
        except Refused as e:
            if "not modified" in str(e.words):
                return None
            if not buttons or plain_buttons(buttons) == buttons:
                raise
            params["reply_markup"] = {"inline_keyboard": plain_buttons(buttons) or []}
            return self.call("editMessageText", **params)

    def answer(self, callback_id, text):
        return self.call("answerCallbackQuery", callback_query_id=str(callback_id), text=text[:200])


def hc_ping(net, url):
    u = urllib.parse.urlsplit(url)
    assert u.scheme == "https" and u.hostname == HC, "the dead-man's address is not hc-ping.com"
    status, data = net.call(HC, "GET", u.path)
    if status != 200 or data.strip() != b"OK":
        raise Refused(HC, status, "%d bytes" % len(data))
    return True


def sd_notify(msg):
    """systemd's notify socket, where the unit gives one: READY=1 once, WATCHDOG=1 every cycle."""
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr:
        return False
    if addr.startswith("@"):
        addr = "\0" + addr[1:]
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
        s.connect(addr)
        s.sendall(msg.encode())
    return True


# ---- the readings: pure functions ---------------------------------------------------------------------------------

def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if v == v and v not in (float("inf"), float("-inf")) else None


def parse_positions(doc):
    """The open positions of positionRisk's reply, v3 or v2: symbol, side, quantity, mark, liquidation price,
    notional, isolated or not; the entry price, the unrealized profit and the leverage - v2's own field, or v3's
    notional over its position's initial margin; since TZ-66 the break-even price, the isolated wallet, the initial
    margin, the position side as the book names it and the signed size. Pure."""
    assert isinstance(doc, list), "positionRisk: not a list"
    found = []
    for e in doc:
        assert isinstance(e, dict) and isinstance(e.get("symbol"), str), "positionRisk: an entry %r" % (type(e),)
        amt = num(e.get("positionAmt"))
        if not amt:
            continue
        ps = e.get("positionSide")
        side = ps if ps in ("LONG", "SHORT") else ("LONG" if amt > 0 else "SHORT")
        mark = num(e.get("markPrice"))
        notional = num(e.get("notional"))
        notional = abs(notional) if notional is not None else abs(amt) * (mark or 0.0)
        entry, lev, pim = num(e.get("entryPrice")), num(e.get("leverage")), num(e.get("positionInitialMargin"))
        if not lev and pim and pim > 0 and notional > 0:
            lev = notional / pim
        found.append({"symbol": e["symbol"], "side": side, "key": "%s:%s" % (e["symbol"], side), "qty": abs(amt),
                      "mark": mark, "liq": num(e.get("liquidationPrice")), "notional": notional,
                      "isolated": (num(e.get("isolatedWallet")) or 0.0) > 0 or e.get("marginType") == "isolated",
                      "entry": entry if entry and entry > 0 else None, "upnl": num(e.get("unRealizedProfit")),
                      "lev": max(1, int(round(lev))) if lev and lev > 0 else None,
                      "be": num(e.get("breakEvenPrice")) or None, "wallet": num(e.get("isolatedWallet")) or None,
                      "im": pim or num(e.get("initialMargin")) or None, "ps": ps if ps in ("LONG", "SHORT") else "BOTH",
                      "amt": amt})
    return found


def distance_pct(p):
    """Percent of the mark price between it and the liquidation price, on the side that loses; None where there is
    no liquidation price. At or under 0 the mark is at or past it. Pure."""
    mark, liq = p.get("mark"), p.get("liq")
    if not mark or mark <= 0 or liq is None or liq <= 0:
        return None
    return 100.0 * ((mark - liq) / mark if p["side"] == "LONG" else (liq - mark) / mark)


def crossed(d, th):
    """The highest stage whose threshold `d` is at or under: 3, 2, 1, or 0. Pure."""
    for lvl, t in ((3, th[2]), (2, th[1]), (1, th[0])):
        if d <= t:
            return lvl
    return 0


def step(fired, d, th, rearm=REARM_PP):
    """(the stage to announce now, or 0; the stages announced in this descent after this read). A stage re-arms once
    `d` is above its threshold by `rearm` points; a read that crosses several stages at once announces the highest
    alone and counts the lower ones announced; no liquidation price re-arms every stage. Pure."""
    if d is None:
        return 0, frozenset()
    left = {lvl for lvl in fired if not d > th[lvl - 1] + rearm}
    top = crossed(d, th)
    new = top if top and top not in left else 0
    return new, frozenset(left | set(range(1, top + 1)))


def bracket_for(doc, notional):
    """(maintMarginRatio, cum) of the leverage bracket holding `notional`, or None. `doc` is leverageBracket's
    reply for one symbol - an object, or a list of one. Pure."""
    if isinstance(doc, list):
        doc = doc[0] if len(doc) == 1 else {}
    for b in sorted((doc or {}).get("brackets") or [], key=lambda b: num(b.get("notionalFloor")) or 0.0):
        lo, hi, r = num(b.get("notionalFloor")), num(b.get("notionalCap")), num(b.get("maintMarginRatio"))
        if lo is not None and hi is not None and r is not None and lo <= notional < hi:
            return r, num(b.get("cum")) or 0.0
    return None


def margin_hint(p, mmr, target=TARGET_PCT):
    """USDT of margin that moves the liquidation price to `target` percent from the mark price; 0 where it is there
    already. For an isolated position the liquidation price is linear in its margin M: dLP/dM = 1/(Q(1+mmr)) for a
    short and -1/(Q(1-mmr)) for a long, so this is exact; for a cross position, an estimate. Pure."""
    t = target / 100.0
    if p["side"] == "SHORT":
        need = (p["mark"] * (1 + t) - p["liq"]) * p["qty"] * (1 + mmr)
    else:
        need = (p["liq"] - p["mark"] * (1 - t)) * p["qty"] * (1 - mmr)
    return max(0.0, need)


def target_price(p, target):
    """The liquidation price `target` percent from the mark, on the side that loses. Pure."""
    return p["mark"] * (1 + target / 100.0) if p["side"] == "SHORT" else p["mark"] * (1 - target / 100.0)


def gain_pct(side, entry, price_):
    """The gain from the entry price at `price_`, percent of the entry, on the position's side. Pure."""
    return 100.0 * (price_ / entry - 1.0) if side == "LONG" else 100.0 * (1.0 - price_ / entry)


def roe_pct(p):
    """The unrealized profit over the position's initial margin at its entry, as Binance's app shows ROI; None where
    a figure is missing. Pure."""
    if p.get("upnl") is None or not p.get("entry") or not p.get("lev"):
        return None
    im = p["qty"] * p["entry"] / p["lev"]
    return 100.0 * p["upnl"] / im if im > 0 else None


def next_record(rec):
    """The gain the next record is told at, after one told at `rec`. Pure."""
    return max(rec + RECORD_STEP_PP, rec * RECORD_STEP_X)


def profit_step(m, p, t, start):
    """(the position's profit memory after this read, its events). The memory holds its side, the entry it was
    counted from, its best price since and when, the last record told and the retreats told since. A record is told
    once the gain reaches `start`, then each next_record above the last told; a retreat once the gain falls a third of
    the peak, at least PULLBACK_MIN_PP, below it - stage 1 - and once to half the peak - stage 2 - each once a record,
    the highest of a jump alone. An entry moved by ENTRY_MOVE, or a side changed, starts the memory again. `start` 0
    tells nothing. Pure."""
    e, mark = p.get("entry"), p.get("mark")
    if not e or e <= 0 or not mark or mark <= 0:
        return m, []
    if m is None or m.get("side") != p["side"] or abs(m.get("entry", 0.0) - e) > ENTRY_MOVE * e:
        m = {"side": p["side"], "entry": e, "best": mark, "best_t": t, "rec": None, "pb": 0}
    else:
        m = dict(m)
    if (mark > m["best"]) if p["side"] == "LONG" else (mark < m["best"]):
        m["best"], m["best_t"] = mark, t
    if not start:
        return m, []
    g, gp = gain_pct(p["side"], e, mark), gain_pct(p["side"], e, m["best"])
    if g >= (start if m["rec"] is None else next_record(m["rec"])) - 1e-9:
        m["rec"], m["pb"] = g, 0
        return m, [{"kind": "record", "gain": g, "next": next_record(g)}]
    if m["rec"] is None or gp <= 0:
        return m, []
    first = gp - max(PULLBACK_MIN_PP, gp / 3.0)
    stage = 2 if g <= min(gp / 2.0, first) else 1 if g <= first else 0
    if stage > m["pb"]:
        m["pb"] = stage
        return m, [{"kind": "pullback", "stage": stage, "gain": g, "peak": gp, "given": 100.0 * (gp - g) / gp}]
    return m, []


def topup_seen(side, liq0, liq):
    """True where the liquidation price moved away from where it was by TOPUP_REL of itself - margin added. Pure."""
    if not liq0 or not liq or liq0 <= 0 or liq <= 0:
        return False
    return liq >= liq0 * (1 + TOPUP_REL) if side == "SHORT" else liq <= liq0 * (1 - TOPUP_REL)


def last_line(th):
    """The distance under which a call goes even while the Boss works. Pure."""
    return min(LAST_LINE_PCT, th[2])


def then_of(hist, t, i):
    """(the value at index `i` about TREND_S before `t`, its age in whole minutes) from a position's history of
    (instant, distance, gain), among samples at least 60 s old; None where there is none. Pure."""
    old = [h for h in hist if t - h[0] >= 60 and h[i] is not None]
    if not old:
        return None
    h = min(old, key=lambda h: abs(t - h[0] - TREND_S))
    return h[i], max(1, int(round((t - h[0]) / 60.0)))


def arrow(now, then, eps=0.05):
    """The direction from `then` to `now`. Pure."""
    return "↗" if now - then > eps else "↘" if now - then < -eps else "→"


def key_reading(doc):
    """(read-only and bound to an address, the problems): the key's permissions as Binance reads them. Pure."""
    if not isinstance(doc, dict):
        return False, ["no permissions object"]
    problems = ["%s absent" % k for k in CORE_PERMS if not isinstance(doc.get(k), bool)]
    if doc.get("enableReading") is not True:
        problems.append("enableReading not true")
    if doc.get("ipRestrict") is not True:
        problems.append("ipRestrict not true")
    problems += ["%s true" % k for k, v in sorted(doc.items())
                 if (k.startswith("enable") or k.startswith("permits")) and k not in READ_PERMS and v is True]
    return not problems, problems


def perms_line(doc):
    """Every permission's name and value - booleans alone. Pure."""
    return ", ".join("%s %s" % (k, v) for k, v in sorted(doc.items()) if isinstance(v, bool))


def parse_command(text):
    """(command, arguments) of a chat message, or (None, words). Pure."""
    words = (text or "").strip().lower().replace("ё", "е").split()
    if not words:
        return None, []
    w = words[0].lstrip("/").split("@")[0]
    names = {"статус": "status", "status": "status", "тест": "test", "test": "test", "пороги": "thresholds",
             "thresholds": "thresholds", "помощь": "help", "help": "help", "start": "help", "настройки": "settings",
             "settings": "settings", "цель": "target", "target": "target", "прибыль": "profit", "profit": "profit",
             "детали": "details", "details": "details", "итоги": "results", "results": "results", "панель": "panel",
             "panel": "panel"}
    return names.get(w), words[1:]


def number_of(word):
    try:
        return float(word.replace(",", "."))
    except ValueError:
        return None


def thresholds_of(args):
    """Three thresholds from a message's words, `5 3 1,5`, or None: each a number, 0 < third < second < first <= 30.
    Pure."""
    if len(args) != 3:
        return None
    w, a, c = (number_of(x) for x in args)
    if None in (w, a, c) or not (0 < c < a < w <= 30):
        return None
    return (round(w, 2), round(a, 2), round(c, 2))


def target_of(args):
    """The margin hint's target from `5`, or None: one number, 1 to 30. Pure."""
    v = number_of(args[0]) if len(args) == 1 else None
    return round(v, 2) if v is not None and 1 <= v <= 30 else None


def settings_of(st):
    """(thresholds, target, profit start) from a state.json's document, each its default where absent or not of its
    form. Pure."""
    th, tg, pf = st.get("thresholds"), st.get("target"), st.get("profit_from")
    th = tuple(th) if isinstance(th, list) and thresholds_of([str(x) for x in th]) else DEFAULT_THRESHOLDS
    tg = tg if isinstance(tg, (int, float)) and not isinstance(tg, bool) and target_of([str(tg)]) is not None \
        else TARGET_PCT
    pf = pf if isinstance(pf, (int, float)) and not isinstance(pf, bool) and profit_of([str(pf)]) is not None \
        else PROFIT_FROM
    return th, tg, pf


def profit_of(args):
    """The records' start from `7`, `0` or `выкл`, or None: 0 is off, else 3 to 100. Pure."""
    if len(args) == 1 and args[0] in ("выкл", "off"):
        return 0.0
    v = number_of(args[0]) if len(args) == 1 else None
    return round(v, 2) if v is not None and (v == 0 or 3 <= v <= 100) else None


# ---- the texts: pure functions, HTML for Telegram and Pushover -----------------------------------------------------

def esc(x):
    return html.escape(str(x), quote=False)


def ru(x, d):
    s = "{:,.{}f}".format(x, d)
    return s.replace(",", " ").replace(".", ",").replace("-", "−")


def price(x):
    """A price in Russian notation, to about six significant digits. Pure."""
    if x is None:
        return "—"
    a = abs(x)
    d = 1 if a >= 1000 else 2 if a >= 100 else 3 if a >= 1 else min(8, max(4, 3 - int(f"{a:e}".split("e")[1])))
    return ru(x, d)


def pct(x):
    return "—" if x is None else ru(x, 1) + "%"


def spct(x):
    """A signed percent: +7,3% or −2,1%. Pure."""
    return "—" if x is None else ("+" if x >= 0.05 else "") + ru(x, 1) + "%"


def pct0(x):
    """A setting's percent: 5% or 2,5%. Pure."""
    return (ru(x, 0) if abs(x - round(x)) < 1e-9 else ru(x, 1)) + "%"


def usdt(x):
    return ru(x, 0) + " USDT"


def money(x):
    """A signed sum: +1 240 USDT or −162 USDT. Pure."""
    return ("+" if x >= 0.5 else "") + ru(x, 0) + " USDT"


def coin(symbol):
    for q in ("USDT", "USDC", "BUSD"):
        if symbol.endswith(q) and len(symbol) > len(q):
            return symbol[:-len(q)]
    return symbol


def hm(t):
    """An instant as Batumi's clock reads it. Pure."""
    return dt.datetime.fromtimestamp(t, LOCAL).strftime("%H:%M")


def head(p):
    """A card's first line: the side's colour, the coin, the side and the leverage. Pure."""
    return "%s <b>%s · %s%s</b>" % (DOT[p["side"]], esc(coin(p["symbol"])), p["side"],
                                    " ×%d" % p["lev"] if p.get("lev") else "")


def pre(rows):
    """Aligned label-value rows in a monospace block. Pure."""
    w = max(len(k) for k, _v in rows) + 2
    return "<pre>" + "\n".join(esc(k.ljust(w) + v) for k, v in rows) + "</pre>"


def hint(p, mmr, target):
    """(USDT to add, rounded up, approximate or not), or None where the liquidation price is at the target or beyond
    it. Pure."""
    if distance_pct(p) is None:
        return None
    need = margin_hint(p, mmr or 0.0, target)
    if need <= 0:
        return None
    return float(math.ceil(need)), mmr is None or not p["isolated"]


def hint_html(p, mmr, target):
    h = hint(p, mmr, target)
    if h is None:
        return None
    s = "➕ Добавь <b>%s%s</b> маржи → ликвидация уйдёт на <b>%s</b> от цены (%s)" % (
        "≈ " if h[1] else "", usdt(h[0]), pct0(target), price(target_price(p, target)))
    return s + (" · кросс-маржа — оценка" if not p["isolated"] else "")


def liq_card(p, mmr, target, th, lvl, state, trend=None, until=None):
    """(text, buttons) of a position's liquidation card. `state`: "ring" - its stage's call is out; "engaged" - he is at
    work, its calls silent until `until`; "added" - margin added and the danger over; "eased" - the danger over by
    itself; "closed" - the position closed. `trend` is (distance then, minutes ago) or None. Since TZ-66 the margin to
    the target is the fourth line - inside the notification's preview - and stays in every state but "closed" while
    the liquidation price is short of the target, with a button that copies the sum; no button opens Binance. Pure."""
    d = distance_pct(p)
    em, name = STAGE[lvl]
    lines = [head(p), "%s <b>%s — ступень %d из 3</b>" % (em, name, lvl)]
    tr = ""
    if trend is not None and d is not None:
        tr = " %s <i>%d мин назад %s</i>" % (arrow(d, trend[0]), trend[1], pct(trend[0]))
    lines.append("До ликвидации <b>%s</b>%s" % (pct(d), tr))
    h = hint_html(p, mmr, target) if state != "closed" else None
    if h:
        lines.append(h)
    rows = [("Цена", price(p["mark"])), ("Ликвидация", price(p["liq"]))]
    if p.get("entry"):
        rows.append(("Вход", price(p["entry"])))
    if p.get("upnl") is not None:
        rows.append(("PnL", money(p["upnl"])))
    lines.append(pre(rows))
    c = esc(coin(p["symbol"]))
    if state == "ring" and lvl == 1:
        lines.append("🔔 Следующая ступень — %s до ликвидации: звонок, пока не подтвердишь." % pct0(th[1]))
    elif state == "ring":
        lines.append("🔔 Звонит Pushover. «Подтвердить» или «✋ Я в деле» — и звонки по %s затихнут на %d мин." % (
            c, ENGAGE_S // 60))
    elif state == "engaged":
        lines.append("🔕 <b>Ты в деле</b> — звонки по %s молчат до %s. Карточка обновляется сама." % (c, hm(until)))
    elif state == "added":
        lines.append("✅ <b>Маржа добавлена</b> — до ликвидации %s." % pct(d))
    elif state == "eased":
        lines.append("✅ Опасность миновала — до ликвидации %s." % pct(d))
    else:
        lines.append("Позиция закрыта.")
    buttons = []
    hh = hint(p, mmr, target) if state != "closed" else None
    if hh:
        buttons.append([{"text": "📋 Скопировать %s USDT" % ru(hh[0], 0), "copy_text": {"text": "%d" % hh[0]},
                         "style": "success"}])
    if state == "ring":
        buttons.append([{"text": "✋ Я в деле — тише %d мин" % (ENGAGE_S // 60), "callback_data": "eng:" + p["key"],
                         "style": "primary"}])
    return "\n".join(lines), buttons or None


def liq_push(p, mmr, target, lvl, kind="stage"):
    """(title, message) of a position's liquidation call: `kind` "stage", "timeout" or "last". Pure."""
    d = distance_pct(p)
    em = STAGE[lvl][0]
    c = coin(p["symbol"])
    if kind == "timeout":
        title = "%s %s %s · ⏰ до ликвидации всё ещё %s" % (DOT[p["side"]], c, p["side"], pct(d))
        first = "%d мин после «Подтвердить» — маржа не добавлена" % (ENGAGE_S // 60)
    elif kind == "last":
        title = "%s %s %s · 🆘 до ликвидации %s" % (DOT[p["side"]], c, p["side"], pct(d))
        first = "Маржа не добавлена %d мин — ликвидация совсем близко" % (LAST_QUIET_S // 60)
    else:
        title = "%s %s %s · %s до ликвидации %s" % (DOT[p["side"]], c, p["side"], em, pct(d))
        first = "Ступень %d из 3 · цена %s → ликвидация %s" % (lvl, price(p["mark"]), price(p["liq"]))
    lines = [first]
    h = hint(p, mmr, target)
    if h:
        lines.append("Добавь <b>%s%s</b> → ликвидация на %s" % ("≈ " if h[1] else "", usdt(h[0]), pct0(target)))
    if kind != "stage" or lvl >= 2:
        lines.append("«Подтвердить» — звонки по %s затихнут на %d мин" % (c, ENGAGE_S // 60))
    return title, "\n".join(lines)


def record_card(p, ev, trend=None):
    """(text, buttons) of a record: the gain from the entry, its PnL and ROE, and the next record. Pure."""
    lines = [head(p), "💰 <b>Прибыль %s от входа — новый рекорд</b>" % spct(ev["gain"]), ""]
    rows = [("Вход", price(p["entry"])), ("Цена", price(p["mark"]))]
    if p.get("upnl") is not None:
        rows.append(("PnL", money(p["upnl"])))
    roe = roe_pct(p)
    if roe is not None:
        rows.append(("ROE", spct(roe)))
    lines.append(pre(rows))
    if trend is not None:
        lines.append("Прибыль %s <i>%d мин назад %s</i>" % (arrow(ev["gain"], trend[0]), trend[1], spct(trend[0])))
    lines.append("<blockquote>🎯 Следующий рекорд — на <b>%s</b>. Отдаст цена треть прибыли от пика — сообщу."
                 "</blockquote>" % spct(ev["next"]))
    return "\n".join(lines), None


def record_push(p, ev):
    title = "%s %s %s · 💰 %s от входа" % (DOT[p["side"]], coin(p["symbol"]), p["side"], spct(ev["gain"]))
    parts = ["Новый рекорд"]
    if p.get("upnl") is not None:
        parts.append("PnL <b>%s</b>" % money(p["upnl"]))
    roe = roe_pct(p)
    if roe is not None:
        parts.append("ROE %s" % spct(roe))
    return title, " · ".join(parts) + "\nСледующий — на %s · откат от пика тоже сообщу" % spct(ev["next"])


def pullback_card(p, ev, m):
    """(text, buttons) of a retreat from the record. Pure."""
    if ev["stage"] == 1:
        title = "↩️ <b>Откат от пика — отдано %d%% прибыли</b>" % round(ev["given"])
        note = "Цена развернулась от рекорда. Уйдёт половина прибыли — сообщу ещё раз."
    else:
        title = "↩️ <b>%s</b>" % ("Прибыль ушла" if ev["gain"] <= 0 else "Ушла половина прибыли")
        note = "По этому витку больше не напоминаю — до нового рекорда на %s." % spct(next_record(m["rec"]))
    rows = [("Пик", "%s  %s" % (spct(ev["peak"]), hm(m["best_t"]))), ("Сейчас", spct(ev["gain"])),
            ("Цена", price(p["mark"]))]
    if p.get("upnl") is not None:
        rows.append(("PnL", money(p["upnl"])))
    return "\n".join([head(p), title, "", pre(rows), "<blockquote>%s</blockquote>" % note]), None


def pullback_push(p, ev, m):
    c = "%s %s %s" % (DOT[p["side"]], coin(p["symbol"]), p["side"])
    if ev["stage"] == 1:
        title = "%s · ↩️ откат: отдано %d%%" % (c, round(ev["given"]))
    else:
        title = "%s · ↩️ %s" % (c, "прибыль ушла" if ev["gain"] <= 0 else "ушла половина прибыли")
    text = "Пик %s в %s → сейчас <b>%s</b> от входа" % (spct(ev["peak"]), hm(m["best_t"]), spct(ev["gain"]))
    if p.get("upnl") is not None:
        text += "\nPnL %s" % money(p["upnl"])
    return title, text


def position_row(p, mmr, th, target, gain_then=None):
    """One position's line in the status and the heartbeat. Pure."""
    d = distance_pct(p)
    g = gain_pct(p["side"], p["entry"], p["mark"]) if p.get("entry") and p.get("mark") else None
    s = "%s <b>%s</b> %s%s" % (DOT[p["side"]], esc(coin(p["symbol"])), p["side"], " ×%d" % p["lev"] if p.get("lev") else "")
    if g is not None:
        s += " · <b>%s</b>%s" % (spct(g), " " + arrow(g, gain_then) if gain_then is not None else "")
    s += " · ликв. <b>%s</b>" % pct(d)
    if d is not None and d <= th[0]:
        h = hint(p, mmr, target)
        s += " ⚠️" + ("\n      ➕ добавь %s%s → ликв. на %s" % ("≈ " if h[1] else "", usdt(h[0]), pct0(target))
                      if h else "")
    return s


def status_card(positions, mmrs, th, target, profit_from, now, last_ok, blind, key_ok, dead_man, thens=None):
    """The status: one line a position, nearest the liquidation first; the settings and the guard's health folded
    away. Pure."""
    thens = thens or {}
    state = "⚪ не видит Binance %d мин" % round((now - last_ok) / 60) if blind else "✅ на посту"
    lines = ["🛡 <b>Сторож</b> · %s · %s" % (hm(now), state)]
    if not positions:
        lines.append("Открытых позиций нет.")
    for p in sorted(positions, key=lambda q: (distance_pct(q) is None, distance_pct(q) or 0.0)):
        lines.append(position_row(p, mmrs.get(p["symbol"]), th, target, thens.get(p["key"])))
    lines.append("<blockquote expandable>⚙️ Ступени %s · %s · %s до ликвидации · цель маржи %s · прибыль от %s\n"
                 "📡 Binance %d с назад · ключ только чтение %s · пульс %s</blockquote>" % (
                     ru(th[0], 1), ru(th[1], 1), pct0(th[2]), pct0(target),
                     ("+" + pct0(profit_from)) if profit_from else "выкл", max(0, round(now - last_ok)),
                     "✓" if key_ok else "—", "✓" if dead_man else "нет"))
    return "\n".join(lines)


def settings_card(th, target, profit_from, panel_on=True):
    return ("⚙️ <b>Настройки сторожа</b>\n" + pre([
        ("Ступени ликвидации", "%s · %s · %s" % (ru(th[0], 1), ru(th[1], 1), pct0(th[2]))),
        ("Цель маржи", pct0(target)), ("Прибыль от", ("+" + pct0(profit_from)) if profit_from else "выкл"),
        ("Панель сверху", "вкл" if panel_on else "выкл"), ("Утренний отчёт", "10:00")]) +
        "\nИзменить: «Пороги 4 2,5 1,5» · «Цель 5» · «Прибыль 7» (0 — выключить) · «Панель выкл»")


def help_card(th, target, profit_from):
    return ("🛡 <b>Сторож</b> смотрит твои фьючерсы Binance каждые 5 с — ключом «только чтение». Сам не торгует и "
            "маржу не доливает.\n\n"
            "🔻 <b>Ликвидация — три ступени</b>, расстояние до неё в %% от цены:\n"
            "1️⃣ %s — громкое уведомление\n2️⃣ %s — звонок сквозь беззвучный режим, повторяется до «Подтвердить»\n"
            "3️⃣ %s — последний звонок\nВ каждой — сколько маржи добавить, чтобы ликвидация ушла на %s.\n\n"
            "🔕 <b>Нажал «Подтвердить» или «✋ Я в деле»</b> — по этой позиции %d мин никаких звонков, а карточка в "
            "Telegram обновляется сама. Добавишь маржу — сторож увидит и напишет ✅. Одно исключение: до ликвидации "
            "меньше %s и маржа не добавлена %d мин — один звонок.\n\n"
            "💰 <b>Прибыль</b> — от %s от входа: каждый новый рекорд (+3 пункта, дальше +25%%), откат от пика на треть "
            "и на половину прибыли.\n\n"
            "📋 <b>Детали</b> — карточка каждой позиции; стрелка ⌄ раскрывает всё: цены, маржу, стоп и тейк, сколько "
            "маржи до цели (кнопка копирует сумму), лучшую и худшую цену, правило ADV-3.\n"
            "🆕 Новая позиция, добор, частичное закрытие, маржа — сторож пишет сам; закрытая сделка — с итогом после "
            "комиссий и фандинга.\n"
            "📊 <b>Итоги</b> — успешных сделок, чистый результат, лонги и шорты, по правилу и против; что видно по "
            "цифрам. История — за 3 месяца из Binance.\n"
            "🛡 В 10:00 — «Сторож активен»; сверху чата — живая панель.\n\n"
            "🟢 лонг · 🔴 шорт — цвет в начале каждого сигнала.\nКнопки внизу: Статус · Детали · Итоги · Настройки · "
            "Тест · Помощь." % (
                pct0(th[0]), pct0(th[1]), pct0(th[2]), pct0(target), ENGAGE_S // 60, pct0(last_line(th)),
                LAST_QUIET_S // 60, ("+" + pct0(profit_from)) if profit_from else "— выключено"))


def start_note(prev, code, t, n, key_ok):
    """What a start says in the chat - (text, quiet) or None: nothing after a clean stop of the same code within
    CLEAN_GAP_S - needrestart's restart among them, the mornings' «Сторож запущен» (TZ-66); «обновлён» where the code
    changed; «перезапущен» after a stop that was not clean, loud where the positions went unwatched five minutes. Pure."""
    def when(s):
        try:
            return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).timestamp()
        except (TypeError, ValueError):
            return None
    key = "только чтение ✓" if key_ok else "ещё не проверен"
    if prev.get("code") != code:
        return "🛡 <b>Сторож обновлён</b> · версия %d · %s · ключ %s" % (VERSION, npos(n), key), True
    stopped, last = when(prev.get("stopped_at")), when(prev.get("at"))
    if stopped is not None and 0 <= t - stopped <= CLEAN_GAP_S:
        return None
    gap = t - last if last is not None else None
    return ("⚠️ <b>Сторож перезапущен</b>%s · %s · ключ %s" % (
        " — не смотрел %s" % dur(gap) if gap is not None else "", npos(n), key), gap is not None and gap < 300)


def private_starts(updates):
    """The private chats that sent /start among Telegram updates, sorted. Pure."""
    chats = set()
    for u in updates:
        m = u.get("message") if isinstance(u, dict) else None
        if not isinstance(m, dict):
            continue
        chat = m.get("chat") or {}
        if (m.get("text") or "").startswith("/start") and chat.get("type") == "private" \
                and isinstance(chat.get("id"), int):
            chats.add(chat["id"])
    return sorted(chats)


# ---- the third version: trades, details, results - pure functions (TZ-66) ------------------------------------------

def plural(n, one, few, many):
    """Russian agreement of a count: 1 позиция, 2 позиции, 5 позиций. Pure."""
    n = abs(int(n))
    if n % 10 == 1 and n % 100 != 11:
        return one
    return few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many


def npos(n):
    return "позиций нет" if n == 0 else "%d %s" % (n, plural(n, "позиция", "позиции", "позиций"))


def ntrades(n):
    return "%d %s" % (n, plural(n, "сделка", "сделки", "сделок"))


def dur(s):
    """A span in words: 45 мин, 5 ч 10 мин, 2 д 5 ч. Pure."""
    s = max(0, int(s))
    d, h, m = s // 86400, s % 86400 // 3600, s % 3600 // 60
    if d:
        return "%d д %d ч" % (d, h) if h else "%d д" % d
    if h:
        return "%d ч %d мин" % (h, m) if m else "%d ч" % h
    return "%d мин" % max(1, m)


def ddmm(t):
    return dt.datetime.fromtimestamp(t, LOCAL).strftime("%d.%m")


def roundm(x):
    """A sum of USDT rounded for a view, without a sign when it is zero. Pure."""
    return ru(x, 0) if abs(x) >= 0.5 else "0"


def sm(x):
    """A signed sum for a table: +1 240 or −162. Pure."""
    return ("+" if x >= 0.5 else "") + ru(x, 0)


def risk_mark(d, th, r=None):
    """(emoji, stage) of a distance to liquidation: ⚠️ 🚨 🆘 at the stages; beyond the first, 🟡 where it is less than
    one ordinary day of the coin (`r` < 1), else ✅; ♾ none. Pure."""
    if d is None:
        return "♾", 0
    lvl = crossed(d, th)
    if lvl == 0 and r is not None and r < 1:
        return "🟡", 0
    return ("✅", "⚠️", "🚨", "🆘")[lvl], lvl


def days_of_range(d, n_pct):
    """The distance to liquidation in the coin's ordinary days: `d` over N, ADV-3's mean true range of 20 days as a
    percent of the price; None where either is missing. Pure."""
    if d is None or not n_pct or n_pct <= 0:
        return None
    return d / n_pct


def wallet_of(p):
    """The margin a position holds: its isolated wallet, or for a cross position its initial margin. Pure."""
    if p.get("isolated") and p.get("wallet"):
        return p["wallet"]
    return p.get("im")


def order_view(orders, p):
    """(the nearest stop, the nearest take-profit) of a position among its open orders - each (kind, trigger price,
    percent from the mark) or None. A stop closes on the losing side, a take-profit on the winning; an order of the
    other side or of another position side is not the position's. Pure."""
    close_side = "SELL" if p["side"] == "LONG" else "BUY"
    stops, tps = [], []
    for o in orders or []:
        if o.get("symbol") != p["symbol"] or o.get("side") != close_side:
            continue
        if o.get("positionSide") not in ("BOTH", p["side"], None):
            continue
        kind, px = o.get("kind"), o.get("price")
        if kind == "trail":
            stops.append(("trail", px, o.get("rate")))
            continue
        if not px or not p.get("mark"):
            continue
        rel = 100.0 * (px / p["mark"] - 1.0)
        losing = rel < 0 if p["side"] == "LONG" else rel > 0
        if kind == "stop" or (kind == "limit" and losing):
            stops.append((kind, px, rel))
        elif kind in ("take", "limit"):
            tps.append((kind, px, rel))
    near = lambda xs: min(xs, key=lambda x: abs(x[2]) if x[0] != "trail" else 0.0) if xs else None
    return near(stops), near(tps)


def parse_orders(algo, plain):
    """Open stop and take-profit orders of every symbol from openAlgoOrders and openOrders: (symbol, side, position
    side, kind - stop, take, trail or limit - trigger or limit price, callback rate), the reduce-only and close-position
    ones alone among plain limits. Pure."""
    out = []
    for o in algo if isinstance(algo, list) else []:
        if not isinstance(o, dict) or o.get("algoStatus") not in (None, "NEW"):
            continue
        t = o.get("orderType") or o.get("type") or ""
        kind = "trail" if t.startswith("TRAILING") else "stop" if t.startswith("STOP") else \
            "take" if t.startswith("TAKE") else None
        if kind:
            out.append({"symbol": o.get("symbol"), "side": o.get("side"), "positionSide": o.get("positionSide"),
                        "kind": kind, "price": num(o.get("triggerPrice")) or num(o.get("activatePrice")),
                        "rate": num(o.get("callbackRate") or o.get("priceRate"))})
    for o in plain if isinstance(plain, list) else []:
        if not isinstance(o, dict) or o.get("type") != "LIMIT":
            continue
        if not (o.get("reduceOnly") is True or o.get("closePosition") is True or o.get("positionSide") in
                ("LONG", "SHORT")):
            continue
        out.append({"symbol": o.get("symbol"), "side": o.get("side"), "positionSide": o.get("positionSide"),
                    "kind": "limit", "price": num(o.get("price")), "rate": None})
    return out


def orders_line(stop, tp, liq, side):
    """🛑 and 🎯 of a position in one line; a stop beyond the liquidation price is flagged - liquidation comes first.
    Pure."""
    if stop is None:
        s = "🛑 Стоп: <b>нет</b>"
    elif stop[0] == "trail":
        s = "🛑 Трейлинг-стоп%s" % (" %s%%" % ru(stop[2], 1) if stop[2] else "")
    else:
        s = "🛑 Стоп %s (%s)" % (price(stop[1]), spct(stop[2]))
        if liq and ((side == "LONG" and stop[1] <= liq) or (side == "SHORT" and stop[1] >= liq)):
            s += " ⚠️ за ликвидацией"
    t = "🎯 тейк: нет" if tp is None else "🎯 тейк %s (%s)" % (price(tp[1]), spct(tp[2]))
    return s + " · " + t


def rule_line(rule, side):
    """ADV-3's state for the coin at the last daily close - the frozen rule's signal and its sum of four signs - and
    whether the position goes with it; the advisor's rating beside it. Pure."""
    if not rule:
        return None
    sig, total, rung = rule
    name = {1: "LONG", -1: "SHORT", 0: "вне рынка"}[sig]
    want = 1 if side == "LONG" else -1
    how = "по правилу" if sig == want else "против правила" if sig == -want else "правило вне рынка"
    return "🧭 ADV-3: %s (%s) — %s · %d/5" % (name, ("+" if total > 0 else "") + ru(total, 0), how, rung)


def plain_buttons(buttons):
    """`buttons` as the second version sent them - no colour, no copy button - for a Telegram that refuses the newer
    kinds: an alarm's card never waits on a decoration. Pure."""
    rows = [[{k: v for k, v in b.items() if k != "style"} for b in row if "copy_text" not in b] for row in buttons or []]
    return [r for r in rows if r] or None


def head3(p, extra=""):
    """A third-version card's first line: the side's colour, the coin, the side, the leverage, the margin type. Pure."""
    return "%s <b>%s · %s%s</b>%s%s" % (DOT[p["side"]], esc(coin(p["symbol"])), p["side"],
                                        " ×%d" % p["lev"] if p.get("lev") else "",
                                        " · изол." if p.get("isolated") else " · кросс", extra)


def hint_short(p, mmr, target):
    """«+96 USDT → ликв. 314,8» for the cards, or None. Pure."""
    h = hint(p, mmr, target)
    if h is None:
        return None
    return "%s<b>+%s</b> → ликв. %s" % ("≈ " if h[1] else "", usdt(h[0]), price(target_price(p, target)))


def position_card(p, mmr, th, target, t, trade=None, orders=None, rule=None, n_pct=None):
    """A position's card for «Детали»: three lines that read collapsed - its side and leverage, its distance to
    liquidation and stage, its PnL - and the rest in an expandable quote. `trade` is its tracked memory, `orders` the
    open orders, `rule` ADV-3's state, `n_pct` the coin's ordinary day. Pure."""
    d = distance_pct(p)
    r = days_of_range(d, n_pct)
    em, lvl = risk_mark(d, th, r)
    age = (" · " + dur(t - trade["t0"])) if trade and trade.get("t0") else ""
    lines = [head3(p, age)]
    if d is None:
        lines.append("♾ Ликвидации нет")
    else:
        lines.append("%s До ликвидации <b>%s</b>%s%s" % (em, pct(d), " · ступень %d" % lvl if lvl else "",
                                                       " · %s дн. хода" % ru(r, 1) if r is not None else ""))
    g = gain_pct(p["side"], p["entry"], p["mark"]) if p.get("entry") and p.get("mark") else None
    roe = roe_pct(p)
    if p.get("upnl") is not None:
        lines.append("%s PnL <b>%s</b>%s%s" % ("📈" if p["upnl"] >= 0 else "📉", money(p["upnl"]),
                                              " · %s от входа" % spct(g) if g is not None else "",
                                              " · ROE %s" % spct(roe) if roe is not None else ""))
    q = ["💵 Цена %s · вход %s%s" % (price(p["mark"]), price(p.get("entry")),
                                     " · б/у %s" % price(p["be"]) if p.get("be") else "")]
    if p.get("liq"):
        q.append("💀 Ликвидация %s" % price(p["liq"]))
    w = wallet_of(p)
    q.append("🛡 Маржа %s · объём %s" % (usdt(w) if w else "—", usdt(p["notional"])))
    hs = hint_short(p, mmr, target)
    if hs:
        q.append("➕ До цели %s: %s" % (pct0(target), hs))
    stop, tp = order_view(orders, p)
    if orders is not None:
        q.append(orders_line(stop, tp, p.get("liq"), p["side"]))
    if trade and trade.get("best") and p.get("entry"):
        q.append("↕️ Лучшая %s (%s) · худшая %s (%s)" % (
            price(trade["best"]), spct(gain_pct(p["side"], p["entry"], trade["best"])), price(trade["worst"]),
            spct(gain_pct(p["side"], p["entry"], trade["worst"]))))
    if trade and trade.get("adds"):
        q.append("➕ Доборов %d%s" % (trade["adds"], " · в минус %d" % trade["adds_down"] if trade.get("adds_down")
                                         else ""))
    rl = rule_line(rule, p["side"])
    if rl:
        q.append(rl)
    lines.append("<blockquote expandable>%s</blockquote>" % "\n".join(q))
    return "\n".join(lines)


def details_head(n, t, account, upnl):
    """The first lines of «Детали»: the count, the account's balance and what is free, the open positions' PnL.
    Pure."""
    lines = ["📋 <b>Детали</b> · %s · %s" % (hm(t), npos(n))]
    if account:
        lines.append("💼 Баланс %s · свободно %s" % (usdt(account["balance"]), usdt(account["free"])))
    if n:
        lines.append("%s PnL открытых <b>%s</b>" % ("📈" if upnl >= 0 else "📉", money(upnl)))
    return "\n".join(lines)


def details_messages(positions, mmrs, th, target, t, trades=None, orders=None, rules=None, ranges=None,
                     account=None, limit=3900):
    """«Детали» as messages within Telegram's limit: the head, then one card a position, nearest the liquidation first,
    a message holding as many whole cards as fit. Pure."""
    trades, rules, ranges = trades or {}, rules or {}, ranges or {}
    ps = sorted(positions, key=lambda q: (distance_pct(q) is None, distance_pct(q) or 0.0))
    upnl = sum(p["upnl"] or 0.0 for p in ps)
    msgs = [details_head(len(ps), t, account, upnl)]
    if not ps:
        msgs[0] += "\nОткрытых позиций нет."
    for p in ps:
        c = position_card(p, mmrs.get(p["symbol"]), th, target, t, trades.get(p["key"]), orders,
                          rules.get(p["symbol"]), ranges.get(p["symbol"]))
        if len(msgs[-1]) + 2 + len(c) > limit:
            msgs.append(c)
        else:
            msgs[-1] += "\n\n" + c
    return msgs


def details_buttons(positions, mmrs, target):
    """The last «Детали» message's buttons: a copy button of the margin to the target for each position short of it,
    the nearest three, and «Обновить». Pure."""
    rows = []
    for p in sorted(positions, key=lambda q: (distance_pct(q) is None, distance_pct(q) or 0.0))[:3]:
        h = hint(p, mmrs.get(p["symbol"]), target)
        if h:
            rows.append([{"text": "📋 %s +%s USDT" % (coin(p["symbol"]), ru(h[0], 0)),
                          "copy_text": {"text": "%d" % h[0]}, "style": "success"}])
    rows.append([{"text": "🔄 Обновить", "callback_data": "det:r"}])
    return rows


def new_card(p, mmr, th, t, rule=None, n_pct=None, account=None, stop=None, tp=None, orders_known=False):
    """(text, buttons) of a position opened: its entry, size and margin, its distance to liquidation, and in a quote
    what it risks, its stop and ADV-3's state. Pure."""
    d = distance_pct(p)
    r = days_of_range(d, n_pct)
    em, lvl = risk_mark(d, th, r)
    w = wallet_of(p)
    lines = ["🆕 " + head3(p), "Вход <b>%s</b> · объём %s%s" % (price(p.get("entry")), usdt(p["notional"]),
                                                              " · маржа %s" % usdt(w) if w else "")]
    if d is None:
        lines.append("♾ Ликвидации нет")
    else:
        lines.append("%s До ликвидации <b>%s</b>%s" % (em, pct(d), " · %s дн. хода" % ru(r, 1) if r is not None
                                                      else ""))
    q = []
    if p.get("liq"):
        q.append("💀 Ликвидация %s" % price(p["liq"]))
    if p.get("isolated") and w:
        share = " (%s баланса)" % pct(100.0 * w / account["balance"]) if account and account.get("balance") else ""
        q.append("⚖️ Под риском до ликвидации: %s%s" % (usdt(w), share))
    elif not p.get("isolated"):
        q.append("⚖️ Кросс-маржа: под риском весь баланс фьючерсов")
    if orders_known:
        q.append(orders_line(stop, tp, p.get("liq"), p["side"]))
    rl = rule_line(rule, p["side"])
    if rl:
        q.append(rl)
    q.append("<i>Карточка живая 10 мин: выставишь стоп — появится здесь.</i>")
    lines.append("<blockquote expandable>%s</blockquote>" % "\n".join(q))
    return "\n".join(lines), None


def change_card(p, kind, trade, q0, q1, e0, e1, liq0=None, wallet0=None):
    """A position changed - `kind` "add", "reduce" or "margin": one quiet card. Pure."""
    c = esc(coin(p["symbol"]))
    if kind == "add":
        down = trade and trade.get("last_add_down")
        title = "➕ <b>Добор %s</b>%s" % (c, " · в минус" if down else "")
        body = "Объём %s → <b>%s</b> · вход %s → <b>%s</b>" % (ru(q0, 4).rstrip("0").rstrip(","),
                                                                ru(q1, 4).rstrip("0").rstrip(","), price(e0), price(e1))
    elif kind == "reduce":
        title = "➖ <b>Частично закрыта %s</b>" % c
        body = "Объём %s → <b>%s</b>%s" % (ru(q0, 4).rstrip("0").rstrip(","), ru(q1, 4).rstrip("0").rstrip(","),
                                           " · зафиксировано ≈ %s" % money(trade["last_realized"])
                                           if trade and trade.get("last_realized") is not None else "")
    else:
        title = "🛡 <b>Маржа %s</b>" % c
        body = "%s%s" % ("%s → <b>%s</b>" % (usdt(wallet0), usdt(p.get("wallet") or 0.0)) if wallet0 else "",
                         " · ликв. %s → <b>%s</b>" % (price(liq0), price(p.get("liq"))) if liq0 else "")
    d = distance_pct(p)
    tail = "До ликвидации <b>%s</b>" % pct(d) if d is not None else "Ликвидации нет"
    return "\n".join(["%s %s" % (DOT[p["side"]], title), body, tail])


def close_card(tr, total=None):
    """(text, effect) of a trade closed: its result after fees and funding, its prices and time, and in a quote how it
    went - the worst and best prices, the nearest liquidation, adds, margin, the stop and ADV-3 at the entry; 🎉 on a
    gain. `total` is (trades, wins) of the record with it. Pure."""
    net = tr["net"]
    liq = tr.get("liq")
    mark = "💀" if liq else "✅" if net > 0 else "❌"
    what = "ликвидирована" if liq else "закрыта"
    head = "%s %s <b>%s · %s%s %s</b>" % (mark, DOT[tr["side"]], esc(coin(tr["sym"])), tr["side"],
                                           " ×%d" % tr["lev"] if tr.get("lev") else "", what)
    roe = (" · ROE %s" % spct(100.0 * net / tr["im"])) if tr.get("im") else ""
    lines = [head, "💰 <b>%s</b> чистыми%s%s" % (money(net), roe, " ≈" if tr.get("approx") else "")]
    mv = gain_pct(tr["side"], tr["entry"], tr["exit"]) if tr.get("entry") and tr.get("exit") else None
    lines.append("Вход %s → выход %s%s%s" % (price(tr.get("entry")), price(tr.get("exit")),
                                            " · %s" % spct(mv) if mv is not None else "",
                                            " · " + dur(tr["t1"] - tr["t0"]) if tr.get("t0") else ""))
    q = ["📊 PnL %s · комиссии %s · фандинг %s" % (sm(tr["pnl"]), sm(-tr["fee"]), sm(tr["funding"]))]
    if tr.get("best") and tr.get("entry"):
        q.append("↕️ Лучшая %s (%s) · худшая %s (%s)" % (
            price(tr["best"]), spct(gain_pct(tr["side"], tr["entry"], tr["best"])), price(tr["worst"]),
            spct(gain_pct(tr["side"], tr["entry"], tr["worst"]))))
    if tr.get("min_dist") is not None:
        q.append("💀 Ближе всего к ликвидации: %s%s" % (pct(tr["min_dist"]), " — ступень %d" % tr["min_stage"]
                                                        if tr.get("min_stage") else ""))
    extra = []
    if tr.get("adds"):
        extra.append("доборов %d%s" % (tr["adds"], " (в минус %d)" % tr["adds_down"] if tr.get("adds_down") else ""))
    if tr.get("margin_adds"):
        extra.append("маржу добавлял %d раз" % tr["margin_adds"])
    if extra:
        q.append("➕ " + " · ".join(extra))
    st = []
    if tr.get("stop") is not None:
        st.append("🛑 стоп-ордер %s" % ("был" if tr["stop"] else "не стоял"))
    if tr.get("rule") is not None:
        st.append("🧭 ADV-3 на входе: %s" % {1: "по правилу", -1: "против", 0: "вне рынка"}[tr["rule"]])
    if st:
        q.append(" · ".join(st))
    if total:
        q.append("📒 В итогах: %s · успешных %s%%" % (ntrades(total[0]), ru(100.0 * total[1] / total[0], 0)))
    lines.append("<blockquote expandable>%s</blockquote>" % "\n".join(q))
    return "\n".join(lines), net > 0 and not liq


def morning_text(positions, th, blind, mins_blind):
    """10:00 in Batumi: «🛡 Сторож активен · 1 позиция · Всё под контролем ♻️» where all is well; else the
    position nearest the liquidation inside the first stage, or the guard's blindness. Pure."""
    if blind:
        return "⚪ <b>Сторож не видит Binance</b> %d мин · позиции без присмотра" % mins_blind
    head = "🛡 <b>Сторож активен</b> · %s" % npos(len(positions))
    near = [(distance_pct(p), p) for p in positions if distance_pct(p) is not None and distance_pct(p) <= th[0]]
    if not near:
        return head + " · Всё под контролем ♻️"
    d, p = min(near, key=lambda x: x[0])
    return head + " · ⚠️ %s у ликвидации: %s" % (esc(coin(p["symbol"])), pct(d))


def panel_text(positions, t, th, blind, ranges=None):
    """The pinned panel: its first line is what the pinned bar shows - the count, the PnL and the position nearest the
    liquidation - then one line a position. Pure."""
    ps = sorted(positions, key=lambda q: (distance_pct(q) is None, distance_pct(q) or 0.0))
    if blind:
        first = "⚪ Сторож не видит Binance"
    elif not ps:
        first = "🛡 Сторож · позиций нет · на посту"
    else:
        upnl = sum(p["upnl"] or 0.0 for p in ps)
        near = next((p for p in ps if distance_pct(p) is not None), None)
        first = "🛡 Сторож · %s · PnL %s%s" % (npos(len(ps)), sm(upnl),
                                              " · ближе всех %s %s" % (coin(near["symbol"]), pct(distance_pct(near)))
                                              if near else "")
    lines = [first]
    for p in ps:
        d = distance_pct(p)
        g = gain_pct(p["side"], p["entry"], p["mark"]) if p.get("entry") and p.get("mark") else None
        em, _l = risk_mark(d, th, days_of_range(d, (ranges or {}).get(p["symbol"])))
        lines.append("%s %s %s%s · %s · ликв. %s %s" % (DOT[p["side"]], esc(coin(p["symbol"])), p["side"],
                                                       " ×%d" % p["lev"] if p.get("lev") else "", spct(g), pct(d), em))
    lines.append("<i>обновлено %s · подробно — «Детали»</i>" % hm(t))
    return "\n".join(lines)


# -- the record of closed trades: round trips from fills, and their figures --------------------------------------------

def fill_of(f, rates=None):
    """One fill of userTrades as (time ms, id, position side, signed quantity on the BOTH/LONG/SHORT book, price, realized
    PnL, fee in USDT, order id, fee converted or not); None where malformed. Pure."""
    q, px, t = num(f.get("qty")), num(f.get("price")), f.get("time")
    if not q or not px or not isinstance(t, int) or f.get("side") not in ("BUY", "SELL"):
        return None
    ps = f.get("positionSide") or "BOTH"
    sgn = 1.0 if f["side"] == "BUY" else -1.0
    if ps == "SHORT":
        sgn = -sgn
    fee, asset, approx = num(f.get("commission")) or 0.0, f.get("commissionAsset") or "USDT", False
    if asset not in ("USDT", "USDC", "BUSD", "FDUSD"):
        rate = (rates or {}).get(asset)
        fee, approx = fee * rate if rate else 0.0, True
    return (t, f.get("id") or 0, ps, sgn * q, px, num(f.get("realizedPnl")) or 0.0, fee, f.get("orderId"), approx)


def trips_of(sym, fills, end_pos, liq_orders=(), rates=None):
    """Round trips of one symbol from its fills, walked back from `end_pos` - {position side: signed size after the
    last fill}, BOTH's sign the side, LONG's and SHORT's sizes positive - so that the size before each fill is known.
    A trip runs from the fill that leaves a size of 0 to the fill that returns it there, a fill that crosses 0 split by
    its quantity; an add is an opening fill of another order than the one before it, so that one order filled in many
    fills is one entry; a trip open at the end, or begun before the first fill, is not a trip. Returns (trips, the size
    at the start). Pure."""
    rows = sorted((r for r in (fill_of(f, rates) for f in fills) if r), key=lambda r: (r[0], r[1]))
    out, start = [], {}
    for ps in sorted({r[2] for r in rows} | set(end_pos)):
        mine = [r for r in rows if r[2] == ps]
        pos = (end_pos.get(ps) or 0.0) - sum(r[3] for r in mine)
        start[ps] = pos
        cur = None
        for t, _i, _ps, dq, px, pnl, fee, oid, approx in mine:
            before, after = pos, pos + dq
            if abs(before) < QTY_EPS:
                before = 0.0
            closing = 0.0 if before == 0.0 or (before > 0) == (dq > 0) else min(abs(dq), abs(before))
            opening = abs(dq) - closing
            if cur is not None and closing:
                k = closing / abs(dq)
                cur["exit_q"] += closing
                cur["exit_v"] += closing * px
                cur["pnl"] += pnl
                cur["fee"] += fee * k
                cur["approx"] = cur["approx"] or approx
                cur["liq"] = cur["liq"] or (oid in liq_orders)
                if abs(after) < QTY_EPS or (before > 0) != (after > 0) or opening > QTY_EPS:
                    cur["t1"] = t
                    out.append(cur)
                    cur = None
            if opening > QTY_EPS and (abs(after) >= QTY_EPS):
                k = opening / abs(dq)
                side = ("LONG" if after > 0 else "SHORT") if ps == "BOTH" else ps
                if cur is None and (before == 0.0 or (before > 0) != (after > 0)):
                    cur = {"sym": sym, "side": side, "t0": t, "t1": None, "entry_q": 0.0, "entry_v": 0.0,
                           "exit_q": 0.0, "exit_v": 0.0, "pnl": 0.0, "fee": 0.0, "adds": 0, "adds_down": 0,
                           "qty_max": 0.0, "approx": approx, "liq": False, "oid": None}
                if cur is not None:
                    if cur["entry_q"] > 0 and oid != cur["oid"]:
                        avg = cur["entry_v"] / cur["entry_q"]
                        cur["adds"] += 1
                        if (px < avg) if side == "LONG" else (px > avg):
                            cur["adds_down"] += 1
                    cur["oid"] = oid
                    cur["entry_q"] += opening
                    cur["entry_v"] += opening * px
                    cur["fee"] += fee * k
                    cur["qty_max"] = max(cur["qty_max"], abs(after))
            pos = after
    trips = []
    for c in sorted(out, key=lambda c: (c["t1"], c["sym"])):
        trips.append({"sym": c["sym"], "side": c["side"], "t0": c["t0"] / 1000.0, "t1": c["t1"] / 1000.0,
                      "entry": c["entry_v"] / c["entry_q"] if c["entry_q"] else None,
                      "exit": c["exit_v"] / c["exit_q"] if c["exit_q"] else None, "qty": c["qty_max"],
                      "pnl": c["pnl"], "fee": c["fee"], "funding": 0.0, "adds": c["adds"], "adds_down": c["adds_down"],
                      "liq": c["liq"], "approx": c["approx"]})
    return trips, start


def funding_for(trip, incomes):
    """The funding a trip paid or received: income rows FUNDING_FEE of its symbol inside its time. Pure."""
    t0, t1 = trip["t0"] * 1000, trip["t1"] * 1000
    return sum(num(r.get("income")) or 0.0 for r in incomes if r.get("incomeType") == "FUNDING_FEE"
               and r.get("symbol") == trip["sym"] and isinstance(r.get("time"), int) and t0 <= r["time"] <= t1)


def wilson(k, n, z=1.96):
    """The 95% Wilson interval of a share k of n, in percent. Pure."""
    if n <= 0:
        return None
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100.0 * max(0.0, c - h), 100.0 * min(1.0, c + h)


def spark(values, width=12):
    """The cumulative sum of `values` as a line of eight block heights, at most `width` long. Pure."""
    if not values:
        return ""
    cum, s = [], 0.0
    for v in values:
        s += v
        cum.append(s)
    if len(cum) > width:
        cum = [cum[int(round(i * (len(cum) - 1) / (width - 1)))] for i in range(width)]
    lo, hi = min(cum), max(cum)
    bars = "▁▂▃▄▅▆▇█"
    return "".join(bars[0 if hi == lo else int(round(7 * (v - lo) / (hi - lo)))] for v in cum)


def group(trips):
    """(count, wins, net) of trips. Pure."""
    return len(trips), sum(1 for x in trips if x["net"] > 0), sum(x["net"] for x in trips)


def median(xs):
    xs = sorted(xs)
    n = len(xs)
    return None if not n else xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def facts_of(trips):
    """What the record shows, each a fact with its numbers and never advice - averaging down, holding losers, liquidations,
    trading without a stop, against ADV-3 - each where both its groups hold FACT_MIN trades, the largest difference
    first; at most three. Pure."""
    out = []

    def split(name, yes, no, text):
        a, b = [x for x in trips if yes(x)], [x for x in trips if no(x)]
        if len(a) >= FACT_MIN and len(b) >= FACT_MIN:
            na, nb = group(a), group(b)
            out.append((abs(na[2] / na[0] - nb[2] / nb[0]), text % (ntrades(na[0]), sm(na[2]), sm(nb[2]))))
    split("down", lambda x: x.get("adds_down"), lambda x: not x.get("adds_down"),
          "Доборы в минус: %s, итог %s USDT; без них — %s")
    split("stop", lambda x: x.get("stop") is False, lambda x: x.get("stop") is True,
          "Без стоп-ордера: %s, итог %s USDT; со стопом — %s")
    split("rule", lambda x: x.get("rule") == -1, lambda x: x.get("rule") == 1,
          "Против ADV-3: %s, итог %s USDT; по правилу — %s")
    wins = [x["t1"] - x["t0"] for x in trips if x["net"] > 0]
    loss = [x["t1"] - x["t0"] for x in trips if x["net"] <= 0]
    if len(wins) >= FACT_MIN and len(loss) >= FACT_MIN:
        mw, ml = median(wins), median(loss)
        if mw > 0 and ml / mw >= 1.5:
            out.append((ml / mw, "Убыточные держишь в %s раза дольше прибыльных (медианы %s и %s)" % (
                ru(ml / mw, 1), dur(ml), dur(mw))))
    liq = [x for x in trips if x.get("liq")]
    if liq:
        out.append((1e9, "Ликвидаций: %d, потеряно %s USDT" % (len(liq), sm(sum(x["net"] for x in liq)))))
    return [s for _k, s in sorted(out, key=lambda x: -x[0])[:3]]


def results_text(trips, t, since=None):
    """«Итоги»: the record's success rate with its interval, the result after fees and funding with its line, a table
    by side and by ADV-3 at the entry, and two quotes - the figures and what they show. Pure."""
    if not trips:
        return ("📊 <b>Итоги</b>\nЗакрытых сделок пока нет. Сторож запишет каждую — с комиссиями и фандингом; "
                "история за три месяца подгружается из Binance.")
    n, k, net = group(trips)
    first = min(x["t0"] for x in trips)
    lines = ["📊 <b>Итоги</b> · с %s · %s" % (ddmm(first), ntrades(n))]
    wi = wilson(k, n) if n >= 10 else None
    lines.append("🎯 Успешных <b>%s%%</b> (%d из %d)%s" % (ru(100.0 * k / n, 0), k, n,
                                                         " · 95%%: %s–%s%%" % (ru(wi[0], 0), ru(wi[1], 0)) if wi else ""))
    lines.append("%s Чистыми <b>%s</b> · %s" % ("💰" if net >= 0 else "🔻", money(net),
                                                spark([x["net"] for x in sorted(trips, key=lambda x: x["t1"])])))
    rows = [("", "Сделок", "Успех", "Итог")]
    for name, sel in (("Лонги", lambda x: x["side"] == "LONG"), ("Шорты", lambda x: x["side"] == "SHORT"),
                      ("По ADV-3", lambda x: x.get("rule") == 1), ("Против ADV-3", lambda x: x.get("rule") == -1)):
        g = group([x for x in trips if sel(x)])
        if g[0]:
            rows.append((name, str(g[0]), "%d%%" % round(100.0 * g[1] / g[0]), sm(g[2])))
    w = [max(len(r[i]) for r in rows) for i in range(4)]
    lines.append("<pre>" + "\n".join(esc(r[0].ljust(w[0]) + "  " + r[1].rjust(w[1]) + "  " + r[2].rjust(w[2]) + "  "
                                         + r[3].rjust(w[3])) for r in rows) + "</pre>")
    wins, loss = [x["net"] for x in trips if x["net"] > 0], [x["net"] for x in trips if x["net"] <= 0]
    q = []
    if wins and loss:
        q.append("💚 Средняя прибыль %s · ❤️ средний убыток %s" % (sm(sum(wins) / len(wins)), sm(sum(loss) / len(loss))))
        pf = sum(wins) / -sum(loss) if sum(loss) < 0 else None
        q.append("⚖️ Профит-фактор %s · ожидание %s на сделку" % (ru(pf, 2) if pf else "—", sm(net / n)))
    hw = median([x["t1"] - x["t0"] for x in trips if x["net"] > 0])
    hl = median([x["t1"] - x["t0"] for x in trips if x["net"] <= 0])
    if hw is not None and hl is not None:
        q.append("⏱ Держишь: прибыльные %s · убыточные %s" % (dur(hw), dur(hl)))
    q.append("💸 Комиссии %s · фандинг %s" % (sm(-sum(x["fee"] for x in trips)), sm(sum(x["funding"] for x in trips))))
    by = {}
    for x in trips:
        by[coin(x["sym"])] = by.get(coin(x["sym"]), 0.0) + x["net"]
    best = sorted(by.items(), key=lambda kv: -kv[1])
    if best:
        q.append("🏆 Лучшие: " + " · ".join("%s %s" % (esc(c), sm(v)) for c, v in best[:3] if v > 0) if best[0][1] > 0
                 else "🏆 Прибыльных монет нет")
        worst = [(c, v) for c, v in best[::-1][:3] if v < 0]
        if worst:
            q.append("🥀 Худшие: " + " · ".join("%s %s" % (esc(c), sm(v)) for c, v in worst))
    lines.append("<blockquote expandable>%s</blockquote>" % "\n".join(q))
    fs = facts_of(trips)
    tail = "Факты по твоим сделкам, не прогноз и не совет." + (" До %d сделок — мало для выводов." % STATS_MIN
                                                               if n < STATS_MIN else "")
    lines.append("<blockquote expandable>🔎 <b>Что видно по цифрам</b>\n%s<i>%s</i></blockquote>" % (
        "".join("• %s\n" % esc(f) for f in fs) if fs else "Пока ничего, что держалось бы на числах.\n", tail))
    return "\n".join(lines)


# -- ADV-3's state from its frozen file, the account's totals --------------------------------------------------------

ADV3_NAMES = ("LOOKBACKS", "ATR_DAYS", "STOP_N", "DAY", "RELIABILITY", "signs", "signal", "true_range", "unit")


def free_names(tree):
    """The names a module's code reads that it neither binds nor imports, builtins aside. Pure."""
    import builtins
    bound, used = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            (bound if isinstance(node.ctx, (ast.Store, ast.Del)) else used).add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            bound.add(node.name)
        elif isinstance(node, ast.arg):
            bound.add(node.arg)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            bound.update((a.asname or a.name).split(".")[0] for a in node.names)
    return used - bound - set(dir(builtins))


def adv3_path():
    """ADV-3's file beside this one, as the unit's directory holds it, else the repository's own."""
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, ADV3[0]), os.path.join(here, "..", "advisor", ADV3[0])):
        if os.path.isfile(p):
            return p
    return None


def load_adv3(path):
    """ADV-3's own definitions from its frozen file (CANON PART VII: the rule's only implementation) - its bytes asserted
    at ADV3's SHA-256, the named top-level definitions compiled alone, every name they read one of them or of
    `bisect`, `dt` and `math`; nothing else of the file runs."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert hashlib.sha256(data).hexdigest() == ADV3[1], "adv3.py is not the frozen file %s" % ADV3[1][:12]
    tree = ast.parse(data, filename=path)
    keep, found = [], set()
    for node in tree.body:
        names = []
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names = [node.name]
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            tg = node.targets[0]
            names = [tg.id] if isinstance(tg, ast.Name) else \
                [e.id for e in tg.elts if isinstance(e, ast.Name)] if isinstance(tg, ast.Tuple) else []
        if set(names) & set(ADV3_NAMES):
            keep.append(node)
            found.update(names)
    assert set(ADV3_NAMES) <= found, "adv3.py lacks %s" % sorted(set(ADV3_NAMES) - found)
    mod = ast.Module(body=keep, type_ignores=[])
    env = {"bisect": bisect, "dt": dt, "math": math}
    free = free_names(mod) - set(env)
    assert not free, "adv3.py's rules read %s" % sorted(free)
    ns = dict(env)
    exec(compile(mod, path, "exec"), ns)
    return types.SimpleNamespace(**{n: ns[n] for n in ADV3_NAMES})


def candles_of(doc, now_ms):
    """{UTC day: (open, high, low, close)} of a klines reply's closed daily candles. Pure."""
    out = {}
    for r in doc if isinstance(doc, list) else []:
        if isinstance(r, list) and len(r) >= 7 and isinstance(r[6], int) and r[6] < now_ms:
            out[dt.datetime.fromtimestamp(int(r[0]) / 1000, dt.timezone.utc).date()] = tuple(float(x) for x in r[1:5])
    return out


def rule_state(adv, c, t):
    """ADV-3 at the last daily close before `t`, by the rule's own functions: (signal, the sum of its four signs, the
    advisor's rating, N - the mean true range of 20 days - as a percent of that close); None before the rule's
    lookbacks exist. Pure."""
    day = dt.datetime.fromtimestamp(t, dt.timezone.utc).date()
    days = sorted(d for d in c if d < day)
    if len(days) < 2:
        return None
    closes = [c[d][3] for d in days]
    i = len(days) - 1
    s = adv.signs(days, closes, i)
    if s is None:
        return None
    u = adv.unit(c, days, i)
    return adv.signal(days, closes, i), sum(x for x, _j, _L in s), adv.RELIABILITY, (50.0 * u / closes[i]) if u else None


def account_of(doc):
    """The account's equity, its free balance, its wallet and its unrealized PnL from /fapi/v3/account; None where a
    figure is missing. Pure."""
    if not isinstance(doc, dict):
        return None
    b, f = num(doc.get("totalMarginBalance")), num(doc.get("availableBalance"))
    if b is None or f is None:
        return None
    return {"balance": b, "free": f, "wallet": num(doc.get("totalWalletBalance")),
            "upnl": num(doc.get("totalUnrealizedProfit"))}


# ---- the guard: one cycle at a time, every effect through its stand-ins in the self-test ---------------------------

class Guard:
    def __init__(self, creds, net=None, now=time.time, var=VAR, uid=0, notify=sd_notify, track=True):
        self.creds, self.now, self.var, self.uid, self.notify = creds, now, var, uid, notify
        self.net = net or Net()
        self.scrub = Scrub(creds)
        self.bn = Binance(self.net, creds["binance-key"], creds["binance-secret"], now)
        self.po = Pushover(self.net, creds["pushover-token"], creds["pushover-user"])
        self.apps = {"main": self.po}
        for side, name in (("LONG", "pushover-long"), ("SHORT", "pushover-short")):
            self.apps[side] = Pushover(self.net, creds[name], creds["pushover-user"]) if creds.get(name) else self.po
        self.tg = Telegram(self.net, creds["tg-token"])
        self.chat, self.hc = int(creds["tg-chat"]), creds.get("hc-url")
        t = now()
        st = self.load_state()
        self.th, self.target, self.profit_from = settings_of(st)
        self.mem = self.load_memory()
        self.tg_offset = st.get("tg_offset") if isinstance(st.get("tg_offset"), int) else 0
        self.hb_day = st.get("hb_day")
        self.fired, self.positions, self.mmr, self.outbox, self.pushes = {}, [], {}, [], []
        self.watch, self.alarms, self.hist, self.held = {}, {}, {}, {}
        self.started, self.last_ok, self.polls_ok, self.polls_err, self.last_error = t, t, 0, 0, None
        self.blind, self.blind_next, self.key_ok, self.key_checked = False, 0.0, None, None
        self.next_time = self.next_key = self.next_hc = 0.0
        self.next_tick, self.next_state = t + TICK_S, 0.0
        self.test = None
        self.min_seen = None
        self.bn_error, self.bn_backoff, self.err_last = None, 0.0, (None, 0.0)
        self.disk_faults = 0
        # the third version (TZ-66): trades followed, their record, the views
        self.prev = st
        self.track_on = track
        self.open_trades = self.load_json("trades-open.json", {}) if track and \
            os.path.exists(os.path.join(var, "trades-open.json")) else None if track else {}
        self.settling, self.hist_job, self.bg_left = [], None, 0
        self.history_done = st.get("history_done") if isinstance(st.get("history_done"), str) else None
        self.orders, self.orders_t, self.account, self.account_t = None, 0.0, None, 0.0
        self.rules, self.ranges, self.rules_day, self.kcache = {}, {}, {}, {}
        self.morning_day = st.get("morning_day")
        self.panel_on = st.get("panel") is not False
        self.panel_id = st.get("panel_id") if isinstance(st.get("panel_id"), int) else None
        self.panel_t, self.panel_last = 0.0, None
        self.effects_ok = st.get("effects_ok") is not False
        self.details_ids = []
        self.code = None
        self.adv = None
        if track:
            try:
                path = adv3_path()
                self.adv = load_adv3(path) if path else None
            except Exception as e:
                self.err("adv3", e)

    # -- record ------------------------------------------------------------------------------------------------------
    def load_state(self):
        try:
            with open(os.path.join(self.var, "state.json"), encoding="utf-8") as fh:
                doc = json.load(fh)
            return doc if isinstance(doc, dict) else {}
        except (OSError, ValueError):
            return {}

    def load_memory(self):
        try:
            with open(os.path.join(self.var, "memory.json"), encoding="utf-8") as fh:
                doc = json.load(fh)
        except (OSError, ValueError):
            return {}
        keep = ("side", "entry", "best", "best_t", "rec", "pb")
        return {k: v for k, v in doc.items() if isinstance(v, dict) and all(f in v for f in keep)} \
            if isinstance(doc, dict) else {}

    def save_state(self):
        t = self.now()
        doc = {"at": utc(t), "started": utc(self.started), "thresholds": list(self.th), "target": self.target,
               "profit_from": self.profit_from, "tg_offset": self.tg_offset, "hb_day": self.hb_day,
               "last_ok": utc(self.last_ok), "polls_ok": self.polls_ok, "polls_err": self.polls_err,
               "positions": len(self.positions),
               "with_liquidation": sum(1 for p in self.positions if distance_pct(p) is not None),
               "watched": len(self.watch), "engaged": sum(1 for w in self.watch.values() if w.get("until")),
               "alarms_open": len(self.alarms), "side_apps": sum(1 for s in ("LONG", "SHORT")
                                                                 if self.apps[s] is not self.po),
               "blind": self.blind, "last_error": self.last_error, "key_ok": self.key_ok,
               "key_checked": utc(self.key_checked) if self.key_checked else None, "dead_man": bool(self.hc),
               "outbox": len(self.outbox), "disk_faults": self.disk_faults, "pid": os.getpid(),
               "version": VERSION, "code": self.code, "stopped_at": None, "morning_day": self.morning_day,
               "panel": self.panel_on, "panel_id": self.panel_id, "effects_ok": self.effects_ok,
               "history_done": self.history_done, "trades_open": len(self.open_trades or {}),
               "settling": len(self.settling), "adv3": self.adv is not None}
        self.next_state = t + STATE_S
        if self.track_on and self.open_trades is not None:
            self.save_json("trades-open.json", self.open_trades)
        for name, body in (("state.json", doc), ("memory.json", self.mem)):
            try:
                replace_private(os.path.join(self.var, name), (json.dumps(body, sort_keys=True) + "\n").encode(),
                                self.uid)
            except OSError:
                self.disk_faults += 1

    def journal(self, ev, **fields):
        t = self.now()
        rec = {"t": utc(t), "ev": ev}
        rec.update({k: (self.scrub(v) if isinstance(v, str) else v) for k, v in fields.items()})
        d = os.path.join(self.var, "journal")
        try:
            private_dir(self.var, self.uid)
            private_dir(d, self.uid)
            fd = os.open(os.path.join(d, utc(t)[:10] + ".jsonl"), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            try:
                os.write(fd, (json.dumps(rec, sort_keys=True, ensure_ascii=False) + "\n").encode())
            finally:
                os.close(fd)
        except OSError:
            self.disk_faults += 1

    def err(self, where, e):
        t = self.now()
        self.last_error = self.scrub("%s: %s" % (where, e))[:300]
        if self.err_last[0] != self.last_error or t - self.err_last[1] >= ERR_EVERY_S:
            self.err_last = (self.last_error, t)
            self.journal("error", where=where, error=self.last_error)

    # -- sending -----------------------------------------------------------------------------------------------------
    def say(self, text, quiet=False, buttons=None, card=None, newcard=None, details=None, effect=None):
        """A Telegram message queued; `card` = (key, stage) makes it that position's live card once sent, `newcard` a
        new position's card, `details` the index of a «Детали» message; `effect` its animation."""
        m = {"to": "tg", "text": text, "quiet": quiet, "buttons": buttons, "card": card, "tries": 0,
             "newcard": newcard, "details": details, "effect": effect}
        self.outbox.append(m)
        return m

    def push(self, title, message, priority, expire=ALARM_EXPIRE_S, app="main", sound=None, url=None, key=None,
             kind=None):
        t = self.now()
        self.pushes = [x for x in self.pushes if x > t - 3600]
        if len(self.pushes) >= PUSH_PER_HOUR:
            self.journal("push_capped", title=title)
            self.say("⚠️ Pushover: предел %d сообщений в час — это только здесь:\n<b>%s</b>\n%s" % (
                PUSH_PER_HOUR, title, message))
            return None
        self.pushes.append(t)
        m = {"to": "push", "title": title, "text": message, "priority": priority, "expire": expire, "app": app,
             "sound": sound, "url": url, "key": key, "kind": kind, "tries": 0}
        self.outbox.append(m)
        return m

    def flush(self):
        """Every waiting message tried once, in order; a channel that fails is not tried again in this pass. A call
        about a position he is working on, queued before he engaged, is dropped - but the last line's and the
        timeout's."""
        pending, self.outbox, failed, tg_sent = self.outbox, [], set(), 0
        for m in pending:
            if m["to"] == "push" and m.get("key") and self.engaged(m["key"]) and m.get("kind") not in ("last", "timeout"):
                self.journal("push_held", key=m["key"], kind=m.get("kind"))
                continue
            if m["to"] in failed or (m["to"] == "tg" and tg_sent >= TG_PER_PASS):
                self.outbox.append(m)
                continue
            try:
                if m["to"] == "tg":
                    tg_sent += 1
                    try:
                        r = self.tg.send(self.chat, m["text"], m["quiet"], m["buttons"], m.get("effect"))
                    except Refused as e:
                        if m.get("effect") and "effect" in str(e.words).lower():
                            self.effects_ok, m["effect"] = False, None
                            self.journal("effect_refused")
                        elif m.get("buttons") and m["buttons"] != plain_buttons(m["buttons"]):
                            m["buttons"] = plain_buttons(m["buttons"])
                            self.journal("buttons_refused", words=str(e.words)[:120])
                        else:
                            raise
                        r = self.tg.send(self.chat, m["text"], m["quiet"], m["buttons"], m.get("effect"))
                    if m.get("card") and isinstance(r, dict) and m["card"][0] in self.watch:
                        w = self.watch[m["card"][0]]
                        w["card"], w["lvl"], w["t_edit"] = r.get("message_id"), m["card"][1], self.now()
                    if m.get("newcard") and isinstance(r, dict) and m["newcard"] in (self.open_trades or {}):
                        self.open_trades[m["newcard"]]["card"] = r.get("message_id")
                    if m.get("details") is not None and isinstance(r, dict) and m["details"] < len(self.details_ids):
                        self.details_ids[m["details"]] = r.get("message_id")
                else:
                    t = self.now()
                    r = self.apps[m["app"]].send(m["title"], m["text"], m["priority"], m["expire"], m["sound"],
                                                 m["url"], ("Открыть %s в Binance" % coin(m["key"].split(":")[0]))
                                                 if m.get("key") else None)
                    self.journal("pushed", priority=m["priority"], kind=m.get("kind"), key=m.get("key"),
                                 app=m["app"], receipt=bool(r))
                    if m.get("test") and r:
                        self.test = {"receipt": r, "sent": t, "next": t + RECEIPT_EVERY_S, "deadline": t + TEST_WAIT_S}
                    elif r and m.get("key"):
                        self.alarms[r] = {"key": m["key"], "app": m["app"], "sent": t, "next": t + RECEIPT_EVERY_S,
                                          "until": t + m["expire"]}
            except Exception as e:
                failed.add(m["to"])
                m["tries"] += 1
                self.err("send %s" % m["to"], e)
                if m["tries"] < OUTBOX_TRIES:
                    self.outbox.append(m)
                else:
                    self.journal("dropped", to=m["to"], tries=m["tries"])
                    if m["to"] == "push":
                        self.say("⚠️ Pushover не принял сообщение за %d попыток:\n<b>%s</b>\n%s" % (
                            OUTBOX_TRIES, m["title"], m["text"]))
        tg = [m for m in self.outbox if m["to"] == "tg"]
        if len(tg) > OUTBOX_MAX:
            drop = {id(m) for m in tg[:len(tg) - OUTBOX_MAX]}
            self.outbox = [m for m in self.outbox if id(m) not in drop]
            self.journal("dropped", to="tg", count=len(drop))

    # -- the cycle ---------------------------------------------------------------------------------------------------
    def check_key(self):
        t = self.now()
        try:
            doc = self.bn.restrictions()
        except Exception as e:
            self.err("key", e)
            self.next_key = t + PERM_RETRY_S
            return
        ok, problems = key_reading(doc)
        self.key_checked, self.key_ok, self.next_key = t, ok, t + PERM_S
        self.journal("key", ok=ok, perms=perms_line(doc), problems=problems)
        if not ok:
            raise KeyRefused(problems)

    def engaged(self, key):
        w = self.watch.get(key)
        return bool(w and w.get("until"))

    def any_engaged(self):
        return any(w.get("until") for w in self.watch.values())

    def poll(self):
        t = self.now()
        if t < self.bn_backoff:
            return False
        try:
            pos = parse_positions(self.bn.positions())
        except Exception as e:
            self.polls_err += 1
            self.err("positions", e)
            self.bn_error = self.last_error
            if isinstance(e, Refused):
                self.bn_backoff = t + BACKOFF_S.get(e.status, 0)
                if "-1021" in str(e.words):
                    self.next_time = 0.0
            return False
        stages, fired, gains, mem = [], {}, [], {}
        for p in pos:
            d = distance_pct(p)
            lvl, fired[p["key"]] = step(self.fired.get(p["key"], frozenset()), d, self.th)
            if lvl:
                stages.append((lvl, p, d))
            m, evs = profit_step(self.mem.get(p["key"]), p, t, self.profit_from)
            if m is not None:
                mem[p["key"]] = m
            gains += [(ev, p, m) for ev in evs]
            g = gain_pct(p["side"], p["entry"], p["mark"]) if p["entry"] and p["mark"] else None
            self.hist[p["key"]] = [h for h in self.hist.get(p["key"], []) if t - h[0] <= HIST_S] + [(t, d, g)]
        self.positions = pos
        if stages:
            self.refresh_brackets([p["symbol"] for _l, p, _d in stages])
            for lvl, p, d in stages:
                self.announce(lvl, p)
        for ev, p, m in gains:
            self.tell(ev, p, m)
        self.fired, self.mem = fired, mem       # committed once the calls are queued: a fault before rings them again
        self.hist = {k: v for k, v in self.hist.items() if k in fired}
        for lvl, p, d in stages:
            self.journal("level", key=p["key"], level=lvl, distance=d, mark=p["mark"], liq=p["liq"],
                         engaged=self.engaged(p["key"]))
        for ev, p, _m in gains:
            self.journal(ev["kind"], key=p["key"], gain=ev["gain"], stage=ev.get("stage"), mark=p["mark"])
        if self.track_on:
            try:
                self.track(pos, t)
            except Exception as e:
                self.err("track", e)
        self.polls_ok += 1
        if self.blind:
            self.blind = False
            self.say("✅ Сторож снова видит Binance — слеп был %d мин." % round((t - self.last_ok) / 60), quiet=True)
            self.journal("seen_again", blind_s=round(t - self.last_ok))
        self.last_ok = t
        ds = [d for d in (distance_pct(p) for p in pos) if d is not None]
        self.min_seen = min(ds) if ds else None
        if gains:
            self.next_state = 0.0
        return True

    def trend(self, key, i):
        return then_of(self.hist.get(key, []), self.now(), i)

    def announce(self, lvl, p):
        """A stage reached: the live card, and the call - unless he is working on this position, when the card alone
        changes."""
        t = self.now()
        w = self.watch.get(p["key"])
        if w is None:
            w = self.watch[p["key"]] = {"card": None, "lvl": lvl, "t_edit": t, "liq0": p["liq"], "added": 0,
                                        "added_t": None, "since": None, "until": None, "last": False}
        if w["until"]:
            w["lvl"] = max(w["lvl"], lvl)
            self.edit_card(p["key"], force=True)
            return
        mmr = self.mmr.get(p["symbol"])
        title, text = liq_push(p, mmr, self.target, lvl)
        self.push(title, text, 2 if lvl >= 2 else 1, app=p["side"], sound=SOUND["liq%d" % lvl],
                  url=BINANCE_URL % p["symbol"], key=p["key"], kind="liq%d" % lvl)
        body, buttons = liq_card(p, mmr, self.target, self.th, lvl, "ring", self.trend(p["key"], 1))
        self.say(body, buttons=buttons, card=(p["key"], lvl))

    def tell(self, ev, p, m):
        """A record or a retreat: held while he works on any position, else its card and its notice."""
        if self.any_engaged():
            self.held[p["key"]] = ev["kind"]
            return
        if ev["kind"] == "record":
            body, buttons = record_card(p, ev, self.trend(p["key"], 2))
            title, text = record_push(p, ev)
        else:
            body, buttons = pullback_card(p, ev, m)
            title, text = pullback_push(p, ev, m)
        self.push(title, text, 1, app=p["side"], sound=SOUND[ev["kind"]], url=BINANCE_URL % p["symbol"],
                  key=p["key"], kind=ev["kind"])
        self.say(body, buttons=buttons)

    def engage(self, key, via):
        """He is at work on `key`: no call about it for ENGAGE_S, its other calls stopped, its card says so."""
        t = self.now()
        w = self.watch.get(key)
        if w is None or not any(p["key"] == key for p in self.positions):
            return False
        first = not w["until"]
        w["until"] = t + ENGAGE_S
        if first:
            w["since"], w["last"] = t, False
        for r, a in list(self.alarms.items()):
            if a["key"] == key:
                try:
                    self.apps[a["app"]].cancel(r)
                except Exception as e:
                    self.err("cancel", e)
                del self.alarms[r]
        self.journal("engaged", key=key, via=via, first=first)
        self.edit_card(key, force=True)
        return True

    def edit_card(self, key, state=None, force=False):
        """The position's live card edited to the present, at most every LIVE_EDIT_S unless forced; an edit Telegram
        refuses is tried at the next."""
        t = self.now()
        w = self.watch.get(key)
        p = next((q for q in self.positions if q["key"] == key), None)
        if w is None or w["card"] is None or (not force and t - w["t_edit"] < LIVE_EDIT_S):
            return
        if p is None:
            state = "closed"
            p = {"symbol": key.split(":")[0], "side": key.split(":")[1], "key": key, "mark": None, "liq": None}
        d = distance_pct(p) if state != "closed" else None
        lvl = max(w["lvl"], crossed(d, self.th)) if d is not None else w["lvl"]
        state = state or ("engaged" if w["until"] else "ring")
        try:
            if state == "closed":
                self.tg.edit(self.chat, w["card"], "\n".join([
                    "%s <b>%s · %s</b>" % (DOT[p["side"]], esc(coin(p["symbol"])), p["side"]), "Позиция закрыта."]))
            else:
                body, buttons = liq_card(p, self.mmr.get(p["symbol"]), self.target, self.th, lvl, state,
                                         self.trend(key, 1), w["until"])
                self.tg.edit(self.chat, w["card"], body, buttons)
            w["t_edit"] = t
        except Exception as e:
            self.err("edit", e)

    def end_engaged(self, key, why, p=None):
        """His work on `key` over: `why` "added", "eased", "closed" or "timeout". A timeout with the danger still
        there calls him again; what was held while he worked is told, quietly."""
        w = self.watch[key]
        w["until"], w["since"] = None, None
        self.journal("engaged_end", key=key, why=why)
        if why == "timeout" and p is not None:
            d = distance_pct(p)
            mmr = self.mmr.get(p["symbol"])
            if d is not None and d <= self.th[1]:
                title, text = liq_push(p, mmr, self.target, max(2, crossed(d, self.th)), "timeout")
                self.push(title, text, 2, app=p["side"], sound=SOUND["liq2"], url=BINANCE_URL % p["symbol"],
                          key=key, kind="timeout")
            elif d is not None and d <= self.th[0]:
                title, text = liq_push(p, mmr, self.target, 1, "timeout")
                self.push(title, text, 1, app=p["side"], sound=SOUND["liq1"], url=BINANCE_URL % p["symbol"],
                          key=key, kind="timeout")
            self.edit_card(key, force=True)
        if not self.any_engaged() and self.held:
            held, self.held = self.held, {}
            for k, kind in sorted(held.items()):
                q = next((x for x in self.positions if x["key"] == k), None)
                m = self.mem.get(k)
                if q is None or m is None or not q["entry"]:
                    continue
                g = gain_pct(q["side"], q["entry"], q["mark"])
                self.say("%s\n📊 Пока ты был в деле: %s. Сейчас <b>%s</b> от входа, пик %s в %s." % (
                    head(q), "новый рекорд" if kind == "record" else "откат от пика", spct(g),
                    spct(gain_pct(q["side"], q["entry"], m["best"])), hm(m["best_t"])), quiet=True)

    def tend(self):
        """Every watched position, each pass: margin added seen, his work's end or its last line, the danger's end,
        the card kept live."""
        t = self.now()
        here = {p["key"]: p for p in self.positions}
        for key, w in list(self.watch.items()):
            p = here.get(key)
            if p is None:
                self.edit_card(key, "closed", force=True)
                self.cancel_alarms(key)
                if w["until"]:
                    self.end_engaged(key, "closed")
                del self.watch[key]
                continue
            d = distance_pct(p)
            if w["liq0"] and p["liq"] and p["liq"] > 0 and not topup_seen(p["side"], w["liq0"], p["liq"]):
                w["liq0"] = min(w["liq0"], p["liq"]) if p["side"] == "SHORT" else max(w["liq0"], p["liq"])
            if topup_seen(p["side"], w["liq0"], p["liq"]):
                w["liq0"], w["added"], w["added_t"] = p["liq"], w["added"] + 1, t
                self.journal("margin_added", key=key, distance=d)
                if w["until"]:
                    w["until"] = t + ENGAGE_S
            if w["until"]:
                if d is None or (w["added"] and d > self.th[0]) or d > self.th[0] + REARM_PP:
                    why = "added" if w["added"] else "eased"
                    self.end_engaged(key, why)
                    self.finish(key, w, p, d, why)
                    continue
                if d <= last_line(self.th) and not w["last"] and t - (w["added_t"] or w["since"]) >= LAST_QUIET_S:
                    w["last"] = True
                    title, text = liq_push(p, self.mmr.get(p["symbol"]), self.target, 3, "last")
                    self.push(title, text, 2, app=p["side"], sound=SOUND["liq3"], url=BINANCE_URL % p["symbol"],
                              key=key, kind="last")
                if t >= w["until"]:
                    self.end_engaged(key, "timeout", p)
                    continue
            elif d is None or d > self.th[0] + REARM_PP:
                self.finish(key, w, p, d, "added" if w["added"] else "eased")
                continue
            elif d > self.th[1] + REARM_PP:
                self.cancel_alarms(key)
            self.edit_card(key)

    def finish(self, key, w, p, d, why):
        """The danger over: the card's last edit, its calls stopped, and a quiet word where margin was added."""
        self.edit_card(key, why, force=True)
        self.cancel_alarms(key)
        if why == "added" and d is not None:
            self.say("✅ %s · ликвидация отодвинута: до неё <b>%s</b>." % (head(p), pct(d)), quiet=True)
        del self.watch[key]

    def cancel_alarms(self, key):
        for r, a in list(self.alarms.items()):
            if a["key"] == key:
                try:
                    self.apps[a["app"]].cancel(r)
                except Exception as e:
                    self.err("cancel", e)
                del self.alarms[r]

    def check_alarms(self):
        """Each open call's receipt read every RECEIPT_EVERY_S: acknowledged - he is at work on its position."""
        t = self.now()
        for r, a in list(self.alarms.items()):
            if t < a["next"]:
                continue
            if t > a["until"]:
                del self.alarms[r]
                continue
            a["next"] = t + RECEIPT_EVERY_S
            try:
                doc = self.apps[a["app"]].receipt(r)
            except Exception as e:
                self.err("receipt", e)
                continue
            if doc.get("acknowledged") == 1:
                del self.alarms[r]
                self.journal("acknowledged", key=a["key"], after_s=round(t - a["sent"]))
                self.engage(a["key"], "pushover")
            elif doc.get("expired") == 1:
                del self.alarms[r]

    def check_blind(self):
        t = self.now()
        if t - self.last_ok >= BLIND_S and (not self.blind or t >= self.blind_next):
            first = not self.blind
            self.blind, self.blind_next = True, t + BLIND_REPEAT_S
            why = self.bn_error or "нет ответа"
            mins = round((t - self.last_ok) / 60)
            self.push("⚪ Сторож не видит Binance · %d мин" % mins, "Позиции без присмотра. %s" % esc(why), 1,
                      sound=SOUND["blind"])
            self.say("⚪ <b>Сторож не видит Binance %d мин</b>\nПозиции без присмотра. Причина: <code>%s</code>\n"
                     "%s" % (mins, esc(why), "Напомню через 30 мин, если не пройдёт." if first else "Всё ещё слеп."))
            self.journal("blind", since=utc(self.last_ok), error=why)

    def refresh_brackets(self, first=()):
        t = self.now()
        done = 0
        order = [p for s in first for p in self.positions if p["symbol"] == s]
        for p in order + [p for p in self.positions if p not in order]:
            s = p["symbol"]
            got = self.mmr.get(s)
            if got is not None and self.mmr.get(s + "@t", 0) > t - BRACKETS_S:
                continue
            if done >= 2:
                break
            done += 1
            try:
                b = bracket_for(self.bn.brackets(s), p["notional"])
            except Exception as e:
                self.err("brackets %s" % s, e)
                b = None
            self.mmr[s] = b[0] if b else None
            self.mmr[s + "@t"] = t

    def telegram(self):
        try:
            ups = self.tg.call("getUpdates", offset=self.tg_offset, timeout=0,
                               allowed_updates=["message", "callback_query"])
        except Exception as e:
            self.err("telegram", e)
            return
        for u in ups:
            if isinstance(u.get("update_id"), int):
                self.tg_offset = max(self.tg_offset, u["update_id"] + 1)
            cq = u.get("callback_query")
            if isinstance(cq, dict):
                self.callback(cq)
                continue
            m = u.get("message") or {}
            if (m.get("chat") or {}).get("id") != self.chat:
                self.journal("foreign_chat")
                continue
            cmd, args = parse_command(m.get("text"))
            self.journal("command", cmd=cmd or "none")
            self.command(cmd, args)

    def callback(self, cq):
        """A button of a card pressed: «Я в деле» from his chat alone."""
        data = cq.get("data") or ""
        mine = (cq.get("from") or {}).get("id") == self.chat and \
            ((cq.get("message") or {}).get("chat") or {}).get("id") == self.chat
        if not mine:
            self.journal("foreign_chat")
            return
        if data in ("det:r", "res:r"):
            self.journal("command", cmd=data)
            if data == "det:r":
                self.details(edit=True)
            else:
                self.results(edit_id=(cq.get("message") or {}).get("message_id"))
            try:
                self.tg.answer(cq.get("id"), "🔄 Обновлено")
            except Exception as e:
                self.err("answer", e)
            return
        ok = data.startswith("eng:") and self.engage(data[4:], "telegram")
        self.journal("command", cmd="engage" if ok else "button")
        try:
            self.tg.answer(cq.get("id"), ("🔕 Звонки по %s молчат %d мин" % (coin(data[4:].split(":")[0]),
                                                                          ENGAGE_S // 60)) if ok
                           else "Эта позиция уже вне опасности")
        except Exception as e:
            self.err("answer", e)

    def command(self, cmd, args):
        if cmd == "status":
            thens = {p["key"]: (self.trend(p["key"], 2) or (None,))[0] for p in self.positions}
            self.say(status_card(self.positions, self.mmr, self.th, self.target, self.profit_from, self.now(),
                                 self.last_ok, self.blind, self.key_ok, bool(self.hc), thens))
        elif cmd == "test":
            if self.test:
                self.say("🔔 Тест уже идёт — подтверди звонок в Pushover.")
                return
            m = self.push("🛡 Сторож · проверка звонка", "Это тест. Нажми «Подтвердить» — в Telegram придёт ✅.", 2,
                          TEST_EXPIRE_S, sound=SOUND["test"])
            if m is not None:
                m["test"] = True
                self.say("🔔 Тестовый звонок отправлен — подтверди его в Pushover.")
        elif cmd in ("thresholds", "settings", "target", "profit", "panel") and not args:
            self.say(settings_card(self.th, self.target, self.profit_from, self.panel_on))
        elif cmd in ("thresholds", "target", "profit"):
            v = {"thresholds": thresholds_of, "target": target_of, "profit": profit_of}[cmd](args)
            if v is None:
                self.say({"thresholds": "Не понял. Нужно три числа по убыванию, не больше 30: «Пороги 4 2,5 1,5».",
                          "target": "Не понял. Нужно одно число от 1 до 30: «Цель 5».",
                          "profit": "Не понял. Нужно одно число от 3 до 100, или 0 — выключить: «Прибыль 7»."}[cmd])
                return
            if cmd == "thresholds":
                self.th = v
                self.fired = {p["key"]: frozenset(range(1, crossed(distance_pct(p), v) + 1))
                              for p in self.positions if distance_pct(p) is not None}
            elif cmd == "target":
                self.target = v
            else:
                self.profit_from = v
            self.journal(cmd, value=list(v) if cmd == "thresholds" else v)
            self.save_state()
            self.say("✅ Задано.\n" + settings_card(self.th, self.target, self.profit_from, self.panel_on))
        elif cmd == "settings":
            self.say(settings_card(self.th, self.target, self.profit_from, self.panel_on))
        elif cmd == "help":
            self.say(help_card(self.th, self.target, self.profit_from))
        elif cmd == "details":
            self.details()
        elif cmd == "results":
            self.results()
        elif cmd == "panel" and args[:1] in (["вкл"], ["on"], ["выкл"], ["off"]):
            on = args[0] in ("вкл", "on")
            if not on and self.panel_id:
                try:
                    self.tg.call("unpinChatMessage", chat_id=self.chat, message_id=int(self.panel_id))
                except Exception as e:
                    self.err("unpin", e)
                self.panel_id = None
            self.panel_on, self.panel_t, self.panel_last = on, 0.0, None
            self.journal("panel", on=on)
            self.save_state()
            self.say("✅ Панель %s." % ("включена — закреплю её сверху чата" if on else "выключена и откреплена"))
        else:
            self.say("Команды — на кнопках внизу: Статус · Детали · Итоги · Настройки · Тест · Помощь.")

    def check_test(self):
        t = self.now()
        if not self.test or t < self.test["next"]:
            return
        self.test["next"] = t + RECEIPT_EVERY_S
        try:
            doc = self.po.receipt(self.test["receipt"])
        except Exception as e:
            self.err("receipt", e)
            doc = {}
        if doc.get("acknowledged") == 1:
            at = doc.get("acknowledged_at")
            self.say("✅ <b>Звонок дошёл</b> — подтверждён%s." % (
                " через %d с" % max(0, at - round(self.test["sent"])) if isinstance(at, int) else ""))
            self.journal("test", acknowledged=True, after_s=round(t - self.test["sent"]))
            self.test = None
        elif t >= self.test["deadline"]:
            try:
                self.po.cancel(self.test["receipt"])
            except Exception as e:
                self.err("cancel", e)
            self.say("⚠️ Тест не подтверждён за %d мин. Проверь в Pushover: Настройки → Critical Alerts включены, "
                     "громкость не на нуле." % (TEST_WAIT_S // 60))
            self.journal("test", acknowledged=False)
            self.test = None

    def heartbeat(self):
        t = self.now()
        day = utc(t)[:10]
        h, m = HEARTBEAT_UTC
        now = dt.datetime.fromtimestamp(t, dt.timezone.utc)
        if self.hb_day != day and (now.hour, now.minute) >= (h, m):
            self.hb_day = day
            lines = ["🌙 <b>Сторож на посту</b> · позиций %d" % len(self.positions)]
            for p in sorted(self.positions, key=lambda q: (distance_pct(q) is None, distance_pct(q) or 0.0)):
                lines.append(position_row(p, self.mmr.get(p["symbol"]), self.th, self.target))
            lines.append("<i>Ступени %s · %s · %s · цель %s · прибыль от %s</i>" % (
                ru(self.th[0], 1), ru(self.th[1], 1), pct0(self.th[2]), pct0(self.target),
                ("+" + pct0(self.profit_from)) if self.profit_from else "выкл"))
            self.say("\n".join(lines), quiet=True)
            self.journal("heartbeat")

    def sync(self):
        t = self.now()
        if t >= self.next_time:
            try:
                self.bn.sync_time()
                self.next_time = t + TIME_SYNC_S
            except Exception as e:
                self.err("time", e)
                self.next_time = t + PERM_RETRY_S

    def ping(self):
        t = self.now()
        if self.hc and t >= self.next_hc and t - self.last_ok < 2 * HC_S:
            self.next_hc = t + HC_S
            hc_ping(self.net, self.hc)

    def tick(self):
        t = self.now()
        if t >= self.next_tick:
            self.next_tick = t + TICK_S
            self.journal("tick", polls_ok=self.polls_ok, polls_err=self.polls_err, positions=len(self.positions),
                         min_distance=self.min_seen, blind=self.blind, outbox=len(self.outbox),
                         watched=len(self.watch), alarms_open=len(self.alarms))
            d = os.path.join(self.var, "journal")
            cut = utc(t - KEEP_DAYS * 86400)[:10]
            for f in sorted(os.listdir(d)):
                if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\.jsonl", f) and f[:10] < cut:
                    os.unlink(os.path.join(d, f))
                    self.journal("pruned", file=f)
        if t >= self.next_state:
            self.save_state()

    def cycle(self):
        """One pass: the clock, the key's permissions, the positions, blindness, brackets, the calls' receipts, the
        watched positions, the chat, the test, the heartbeat; since TZ-66 the morning, the orders, a settlement, ADV-3's
        states, the history and the panel - one background request a pass among the last four; the outbox, the
        dead-man, the record, the watchdog. A step's fault is journaled and stops no other step; a key that can do more
        than read stops the guard."""
        if self.now() >= self.next_key:
            self.check_key()
        self.bg_left = 1
        for name, f in (("sync", self.sync), ("poll", self.poll), ("blind", self.check_blind),
                        ("brackets", self.refresh_brackets), ("alarms", self.check_alarms), ("tend", self.tend),
                        ("telegram", self.telegram), ("test", self.check_test), ("heartbeat", self.heartbeat),
                        ("morning", self.morning), ("orders", self.orders_step), ("settle", self.settle),
                        ("rules", self.rules_step), ("history", self.history), ("panel", self.panel),
                        ("flush", self.flush), ("dead-man", self.ping), ("tick", self.tick)):
            try:
                f()
            except KeyRefused:
                raise
            except Exception as e:
                self.err(name, e)
        self.notify("WATCHDOG=1")


    # -- the third version: trades followed, their record, the views (TZ-66) ---------------------------------------
    def load_json(self, name, default=None):
        try:
            with open(os.path.join(self.var, name), encoding="utf-8") as fh:
                doc = json.load(fh)
            return doc if isinstance(doc, type(default)) or default is None else default
        except (OSError, ValueError):
            return default

    def save_json(self, name, doc):
        try:
            replace_private(os.path.join(self.var, name), (json.dumps(doc, sort_keys=True, ensure_ascii=False) +
                                                           "\n").encode(), self.uid)
        except OSError:
            self.disk_faults += 1

    def record(self):
        """Every closed trade of trades.jsonl, oldest first; a line that does not parse is skipped."""
        out = []
        try:
            with open(os.path.join(self.var, "trades.jsonl"), encoding="utf-8") as fh:
                for ln in fh:
                    try:
                        x = json.loads(ln)
                    except ValueError:
                        continue
                    if isinstance(x, dict) and isinstance(x.get("net"), (int, float)) and x.get("t1"):
                        out.append(x)
        except OSError:
            pass
        return sorted(out, key=lambda x: x["t1"])

    def append_trades(self, trips):
        path = os.path.join(self.var, "trades.jsonl")
        try:
            private_dir(self.var, self.uid)
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            try:
                for x in trips:
                    os.write(fd, (json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n").encode())
            finally:
                os.close(fd)
        except OSError:
            self.disk_faults += 1

    def background(self):
        """One request a pass outside the positions' read, so that a history or a settlement never slows an alarm."""
        if self.bg_left <= 0:
            return False
        self.bg_left -= 1
        return True

    def track(self, pos, t):
        """Every position followed from the read that first shows it: a new one told with its card - at the third
        version's first start every open one adopted in silence - an add, a partial close and margin added each told
        quietly, its worst and best prices and its nearest liquidation kept; one absent from two reads in a row is
        closed and its result read from its fills (`settle`)."""
        here = {p["key"]: p for p in pos}
        first, changed = self.open_trades is None, False
        if first:
            self.open_trades = {}
        for key, p in here.items():
            tr = self.open_trades.get(key)
            d = distance_pct(p)
            if tr is None:
                tr = self.open_trades[key] = {
                    "sym": p["symbol"], "side": p["side"], "ps": p.get("ps", "BOTH"), "t0": None if first else t,
                    "adopted": first, "entry": p.get("entry"), "qty": p["qty"], "lev": p.get("lev"),
                    "iso": p.get("isolated"), "liq": p.get("liq"), "wallet": p.get("wallet"), "im": p.get("im"),
                    "best": p.get("mark"), "worst": p.get("mark"), "min_dist": d,
                    "min_stage": crossed(d, self.th) if d is not None else 0, "adds": 0, "adds_down": 0,
                    "margin_adds": 0, "stop": None, "rule": None, "card": None, "card_until": t + NEW_LIVE_S, "gone": 0}
                rs = self.rules.get(p["symbol"])
                if rs and not first:
                    tr["rule"] = rs[0]
                self.journal("trade_adopted" if first else "trade_open", key=key, entry=p.get("entry"), qty=p["qty"],
                             lev=p.get("lev"))
                changed = True
                if not first:
                    stop, tp = order_view(self.orders, p)
                    body, _b = new_card(p, self.mmr.get(p["symbol"]), self.th, t, rs[:3] if rs else None,
                                        self.ranges.get(p["symbol"]), self.account, stop, tp, self.orders is not None)
                    self.say(body, newcard=key)
                continue
            tr["gone"] = 0
            mk = p.get("mark")
            if mk:
                better = (lambda a, b: a > b) if p["side"] == "LONG" else (lambda a, b: a < b)
                tr["best"] = mk if not tr.get("best") or better(mk, tr["best"]) else tr["best"]
                tr["worst"] = mk if not tr.get("worst") or better(tr["worst"], mk) else tr["worst"]
            if d is not None and (tr.get("min_dist") is None or d < tr["min_dist"]):
                tr["min_dist"], tr["min_stage"] = d, max(tr.get("min_stage") or 0, crossed(d, self.th))
            q0, e0, w0, l0 = tr["qty"], tr.get("entry"), tr.get("wallet"), tr.get("liq")
            if p["qty"] > q0 * (1 + ADD_REL):
                down = bool(e0 and mk and ((mk < e0) if p["side"] == "LONG" else (mk > e0)))
                tr["adds"] += 1
                tr["adds_down"] += 1 if down else 0
                tr["last_add_down"] = down
                self.journal("trade_add", key=key, qty0=q0, qty=p["qty"], down=down)
                self.say(change_card(p, "add", tr, q0, p["qty"], e0, p.get("entry")), quiet=True)
            elif p["qty"] < q0 * (1 - ADD_REL):
                sgn = 1.0 if p["side"] == "LONG" else -1.0
                tr["last_realized"] = sgn * (mk - e0) * (q0 - p["qty"]) if mk and e0 else None
                self.journal("trade_reduce", key=key, qty0=q0, qty=p["qty"])
                self.say(change_card(p, "reduce", tr, q0, p["qty"], e0, p.get("entry")), quiet=True)
            elif p.get("isolated") and w0 and p.get("wallet") and \
                    p["wallet"] - w0 > max(WALLET_MIN, WALLET_REL * w0):
                tr["margin_adds"] += 1
                self.journal("trade_margin", key=key, wallet0=w0, wallet=p["wallet"])
                if key not in self.watch:
                    self.say(change_card(p, "margin", tr, q0, p["qty"], e0, e0, l0, w0), quiet=True)
            tr.update(qty=p["qty"], entry=p.get("entry") or e0, liq=p.get("liq"), wallet=p.get("wallet"),
                      lev=p.get("lev") or tr.get("lev"), upnl=p.get("upnl"), mark=mk,
                      im=max(tr.get("im") or 0.0, p.get("im") or 0.0) or None)
        for key in list(self.open_trades):
            if key in here:
                continue
            tr = self.open_trades[key]
            tr["gone"] = tr.get("gone", 0) + 1
            if tr["gone"] >= 2:
                del self.open_trades[key]
                self.settling.append({"key": key, "tr": tr, "t_close": t, "next": t, "tries": 0, "fills": None,
                                      "win": 0, "trip": None})
                self.journal("trade_gone", key=key)
                changed = True
        if first or changed:
            self.save_json("trades-open.json", self.open_trades)

    def end_pos(self, sym, ps):
        """The size of `sym`'s book `ps` now: BOTH signed, LONG and SHORT positive; 0 where nothing is open."""
        for p in self.positions:
            if p["symbol"] == sym and p.get("ps", "BOTH") == ps:
                return p.get("amt", 0.0) if ps == "BOTH" else p["qty"]
        return 0.0

    def settle(self):
        """A closed trade's result read from Binance, one request a pass: its fills, week by week back from now until
        they hold the whole trip - read again every SETTLE_EVERY_S while the closing fill is not yet listed - then its
        funding and whether Binance liquidated it; its card and its line in the record. After SETTLE_GIVEUP_S the
        last read's PnL is the result, marked ≈."""
        t = self.now()
        if not self.settling or t < self.settling[0]["next"] or not self.background():
            return
        job = self.settling[0]
        tr, sym = job["tr"], job["tr"]["sym"]
        now_ms = int(t * 1000) + self.bn.offset_ms
        floor = int(((tr["t0"] - 120) if tr.get("t0") else (t - HIST_DAYS * 86400)) * 1000)
        try:
            if job["trip"] is None:
                if job["fills"] is None:
                    job["fills"], job["win"] = [], 0
                hi = now_ms - job["win"] * WEEK_MS
                lo = max(floor, hi - WEEK_MS + 1)
                if hi > lo:
                    job["fills"] += self.bn.user_trades(sym, lo, hi)
                job["win"] += 1
                rates = {}
                for f in job["fills"]:
                    a = f.get("commissionAsset")
                    if a and a not in ("USDT", "USDC", "BUSD", "FDUSD") and a not in rates:
                        rates[a] = self.bn.ticker(a + "USDT")
                trips, _s = trips_of(sym, job["fills"], {tr.get("ps", "BOTH"): self.end_pos(sym, tr.get("ps", "BOTH"))},
                                     rates=rates)
                mine = [x for x in trips if x["side"] == tr["side"] and job["t_close"] - 900 <= x["t1"] <=
                        job["t_close"] + 60]
                if mine:
                    job["trip"], job["stage"] = mine[-1], "funding"
                elif lo <= floor:
                    job["tries"] += 1
                    job["fills"] = None
                    job["next"] = t + SETTLE_EVERY_S
                    if t - job["t_close"] >= SETTLE_GIVEUP_S:
                        self.finish_trade(job, None)
                return
            x = job["trip"]
            if job["stage"] == "funding":
                inc = self.bn.income(int(x["t0"] * 1000), int(x["t1"] * 1000) + 1000, "FUNDING_FEE", sym)
                x["funding"] = funding_for(x, inc)
                job["stage"] = "liq"
                return
            hi = int(x["t1"] * 1000) + 60000
            force = self.bn.force_orders(max(hi - WEEK_MS + 1, int(x["t0"] * 1000)), hi, sym)
            ids = {o.get("orderId") for o in force if isinstance(o, dict)}
            if ids:
                again, _s = trips_of(sym, job["fills"], {tr.get("ps", "BOTH"): self.end_pos(sym, tr.get("ps", "BOTH"))},
                                     ids)
                x["liq"] = any(y["liq"] for y in again if abs(y["t1"] - x["t1"]) < 1)
            self.finish_trade(job, x)
        except Exception as e:
            self.err("settle", e)
            job["next"] = t + 30

    def finish_trade(self, job, x):
        """A closed trade's line in the record and its card: the fills' figures where they were read, else ≈ from the
        last read; the guard's own memory of it - its worst and best prices, its nearest liquidation, its adds and
        margin, its stop and ADV-3 at the entry - beside them."""
        tr = job["tr"]
        self.settling.pop(0)
        if x is None:
            x = {"sym": tr["sym"], "side": tr["side"], "t0": tr.get("t0"), "t1": job["t_close"], "entry": tr.get("entry"),
                 "exit": tr.get("mark"), "qty": tr["qty"], "pnl": tr.get("upnl") or 0.0, "fee": 0.0, "funding": 0.0,
                 "adds": tr.get("adds", 0), "adds_down": tr.get("adds_down", 0), "liq": False, "approx": True}
        rec = dict(x)
        rec.update(src="live", lev=tr.get("lev"), iso=tr.get("iso"), best=tr.get("best"), worst=tr.get("worst"),
                   min_dist=tr.get("min_dist"), min_stage=tr.get("min_stage"), margin_adds=tr.get("margin_adds", 0),
                   stop=tr.get("stop"), rule=tr.get("rule"), adopted=tr.get("adopted"),
                   im=(tr["im"] if tr.get("im") else None))
        rec["adds"] = max(rec.get("adds") or 0, tr.get("adds", 0))
        rec["adds_down"] = max(rec.get("adds_down") or 0, tr.get("adds_down", 0))
        rec["net"] = rec["pnl"] - rec["fee"] + rec["funding"]
        if not rec.get("t0"):
            rec["t0"] = rec["t1"]
        seen = [v for v in (rec.get("best"), rec.get("worst"), rec.get("entry"), rec.get("exit")) if v]
        if seen:
            hi_, lo_ = max(seen), min(seen)
            rec["best"], rec["worst"] = (hi_, lo_) if rec["side"] == "LONG" else (lo_, hi_)
        self.append_trades([rec])
        rows = self.record()
        body, win = close_card(rec, (len(rows), sum(1 for r in rows if r["net"] > 0)))
        self.say(body, effect=EFFECT_WIN if win and self.effects_ok else None)
        self.journal("trade_closed", key=job["key"], net=round(rec["net"], 2), liq=rec["liq"], approx=rec["approx"],
                     tries=job["tries"])

    def orders_step(self, force=False):
        """The open stop, take-profit and limit orders of every symbol, every ORDERS_S while a position is open: each
        position's memory notes whether a stop stood, and a new position's card, live for NEW_LIVE_S, shows it."""
        t = self.now()
        if not self.positions or (not force and t - self.orders_t < ORDERS_S):
            return
        self.orders_t = t
        try:
            self.orders = parse_orders(self.bn.algo_orders(), self.bn.open_orders())
        except Exception as e:
            self.err("orders", e)
            return
        for p in self.positions:
            tr = (self.open_trades or {}).get(p["key"])
            if tr is None:
                continue
            stop, tp = order_view(self.orders, p)
            tr["stop"] = bool(tr.get("stop")) or stop is not None
            if tr.get("card") and t < tr.get("card_until", 0):
                rs = self.rules.get(p["symbol"])
                body, _b = new_card(p, self.mmr.get(p["symbol"]), self.th, t, rs[:3] if rs else None,
                                    self.ranges.get(p["symbol"]), self.account, stop, tp, True)
                try:
                    self.tg.edit(self.chat, tr["card"], body)
                except Exception as e:
                    self.err("edit", e)

    def account_now(self, max_age=ACCOUNT_S):
        t = self.now()
        if self.account is None or t - self.account_t >= max_age:
            try:
                self.account, self.account_t = account_of(self.bn.account()), t
            except Exception as e:
                self.err("account", e)
        return self.account

    def candles(self, sym):
        """A coin's closed daily candles, read once a UTC day."""
        t = self.now()
        day = utc(t)[:10]
        got = self.kcache.get(sym)
        if got is None or got[0] != day:
            got = self.kcache[sym] = (day, candles_of(self.bn.klines(sym), int(t * 1000) + self.bn.offset_ms))
        return got[1]

    def rules_step(self):
        """ADV-3's state for each open position's coin, a coin a pass, once a UTC day: the rule's signal, the sum of its
        signs and the coin's ordinary day, N; a position opened since takes it as its state at the entry."""
        if self.adv is None:
            return
        t = self.now()
        day = utc(t)[:10]
        for p in self.positions:
            sym = p["symbol"]
            if self.rules_day.get(sym) == day:
                continue
            if not self.background():
                return
            self.rules_day[sym] = day
            try:
                st = rule_state(self.adv, self.candles(sym), t)
            except Exception as e:
                self.err("rules %s" % sym, e)
                continue
            if st:
                self.rules[sym], self.ranges[sym] = st[:3], st[3]
                for tr in (self.open_trades or {}).values():
                    if tr["sym"] == sym and tr.get("rule") is None and not tr.get("adopted"):
                        tr["rule"] = st[0]
            return

    def history(self):
        """The record's past: the last HIST_DAYS days of the account's realized PnL, funding, liquidations and fills -
        one request a pass, after every settlement - turned into round trips that closed before the history began, each
        with ADV-3's state at its entry, written once (state.json's `history_done`); a trip the record holds already -
        its symbol and side, its close within 900 s - is not written again."""
        if self.history_done or self.settling or self.polls_ok < 1:
            return
        h = self.hist_job
        t = self.now()
        if h is None:
            end = int(t * 1000) + self.bn.offset_ms
            h = self.hist_job = {"stage": "income", "end": end, "start": end - HIST_DAYS * 86400 * 1000, "syms": [],
                                 "fund": [], "liq": set(), "fills": {}, "i": 0, "w": 0, "trips": [],
                                 "pos": {(p["symbol"], p.get("ps", "BOTH")): p.get("amt", 0.0) if p.get("ps", "BOTH")
                                         == "BOTH" else p["qty"] for p in self.positions}}
            self.journal("history", stage="start")
        if not self.background():
            return
        try:
            if h["stage"] == "income":
                rows = self.bn.income(h["start"], h["end"], "REALIZED_PNL")
                h["syms"] = sorted({r.get("symbol") for r in rows if r.get("symbol")})
                h["stage"] = "funding"
            elif h["stage"] == "funding":
                h["fund"] = self.bn.income(h["start"], h["end"], "FUNDING_FEE")
                h["stage"] = "force"
            elif h["stage"] == "force":
                hi = h["end"] - h["w"] * WEEK_MS
                lo = max(h["start"], hi - WEEK_MS + 1)
                h["liq"].update(o.get("orderId") for o in self.bn.force_orders(lo, hi) if isinstance(o, dict))
                h["w"] += 1
                if lo <= h["start"]:
                    h["stage"], h["w"] = "fills", 0
            elif h["stage"] == "fills":
                if h["i"] >= len(h["syms"]):
                    h["stage"] = "trips"
                    return
                sym = h["syms"][h["i"]]
                hi = h["end"] - h["w"] * WEEK_MS
                lo = max(h["start"], hi - WEEK_MS + 1)
                h["fills"].setdefault(sym, []).extend(self.bn.user_trades(sym, lo, hi))
                h["w"] += 1
                if lo <= h["start"]:
                    h["i"], h["w"] = h["i"] + 1, 0
            elif h["stage"] == "trips":
                cut = h["end"] / 1000.0
                rates = {}
                for sym, fills in sorted(h["fills"].items()):
                    for f in fills:
                        a = f.get("commissionAsset")
                        if a and a not in ("USDT", "USDC", "BUSD", "FDUSD") and a not in rates:
                            rates[a] = self.bn.ticker(a + "USDT")
                    pos = {ps: v for (s, ps), v in h["pos"].items() if s == sym}
                    trips, _s = trips_of(sym, fills, pos or {"BOTH": 0.0}, h["liq"], rates)
                    for x in trips:
                        if x["t1"] < cut:
                            x["funding"] = funding_for(x, h["fund"])
                            x.update(src="history", net=x["pnl"] - x["fee"] + x["funding"], rule=None)
                            h["trips"].append(x)
                h["stage"], h["i"] = "rules", 0
                h["rsyms"] = sorted({x["sym"] for x in h["trips"]})
            elif h["stage"] == "rules":
                if h["i"] < len(h["rsyms"]):
                    sym = h["rsyms"][h["i"]]
                    h["i"] += 1
                    c = self.candles(sym)
                    for x in h["trips"]:
                        if x["sym"] == sym:
                            st = rule_state(self.adv, c, x["t0"]) if self.adv else None
                            x["rule"] = st[0] if st else None
                    return
                have = [(r["sym"], r["side"], r["t1"]) for r in self.record()]
                new = [x for x in h["trips"] if not any(s == x["sym"] and d == x["side"] and abs(t1 - x["t1"]) <= 900
                                                         for s, d, t1 in have)]
                self.append_trades(sorted(new, key=lambda x: x["t1"]))
                self.history_done, self.hist_job = utc(h["end"] / 1000.0), None
                self.journal("history", stage="done", trips=len(new), held=len(h["trips"]) - len(new),
                             symbols=len(h["syms"]))
                self.save_state()
        except Exception as e:
            self.err("history", e)

    def morning(self):
        """«Сторож активен» at MORNING_LOCAL in Batumi, once a day, within its first fifteen minutes, quietly."""
        t = self.now()
        loc = dt.datetime.fromtimestamp(t, LOCAL)
        h, m = MORNING_LOCAL
        start = loc.replace(hour=h, minute=m, second=0, microsecond=0)
        day = loc.strftime("%Y-%m-%d")
        if self.morning_day == day or not start <= loc < start + dt.timedelta(minutes=15):
            return
        self.morning_day = day
        self.say(morning_text(self.positions, self.th, self.blind, round((t - self.last_ok) / 60)), quiet=True)
        self.journal("morning")
        self.next_state = 0.0

    def panel(self):
        """The pinned panel: made and pinned once, then edited at most every PANEL_S - its first line is what the
        pinned bar shows. A panel Telegram no longer has turns it off: «Панель вкл» makes it again."""
        t = self.now()
        if not self.panel_on or t - self.panel_t < PANEL_S:
            return
        self.panel_t = t
        text = panel_text(self.positions, t, self.th, self.blind, self.ranges)
        try:
            if self.panel_id is None:
                r = self.tg.send(self.chat, text, quiet=True)
                self.panel_id = r.get("message_id") if isinstance(r, dict) else None
                if self.panel_id:
                    self.tg.pin(self.chat, self.panel_id)
                    self.journal("panel", made=True)
                    self.next_state = 0.0
            elif text != self.panel_last:
                self.tg.edit(self.chat, self.panel_id, text)
            self.panel_last = text
        except Exception as e:
            self.err("panel", e)
            if isinstance(e, Refused) and "not found" in str(e.words):
                self.panel_on, self.panel_id = False, None
                self.journal("panel", gone=True)
                self.next_state = 0.0

    def details(self, edit=False):
        """«Детали»: the account's totals and one card a position, its expandable quote holding the rest; the last
        message's buttons copy each margin to the target and refresh the view in place."""
        t = self.now()
        self.orders_step(force=t - self.orders_t >= 15)
        acc = self.account_now()
        msgs = details_messages(self.positions, self.mmr, self.th, self.target, t, self.open_trades, self.orders,
                                self.rules, self.ranges, acc)
        buttons = details_buttons(self.positions, self.mmr, self.target)
        if edit and self.details_ids and len(self.details_ids) == len(msgs):
            for k, (mid, text) in enumerate(zip(self.details_ids, msgs)):
                try:
                    self.tg.edit(self.chat, mid, text, buttons if k == len(msgs) - 1 else None)
                except Exception as e:
                    self.err("edit", e)
            return
        self.details_ids = [None] * len(msgs)
        for k, text in enumerate(msgs):
            self.say(text, quiet=True, buttons=buttons if k == len(msgs) - 1 else None, details=k)
        self.journal("details", positions=len(self.positions), messages=len(msgs))

    def results(self, edit_id=None):
        """«Итоги» from the record, with the history's progress where it is still being read."""
        rows = self.record()
        text = results_text(rows, self.now())
        if not self.history_done:
            h = self.hist_job
            done = (h["i"] / max(1, len(h["syms"]))) if h and h["stage"] == "fills" else 0.0
            text += "\n<i>⏳ История за 3 месяца подгружается из Binance%s — итоги дополнятся.</i>" % (
                " (%d%%)" % round(100 * done) if done else "")
        buttons = [[{"text": "🔄 Обновить", "callback_data": "res:r"}]]
        if edit_id:
            try:
                self.tg.edit(self.chat, edit_id, text, buttons)
            except Exception as e:
                self.err("edit", e)
            return
        self.say(text, quiet=True, buttons=buttons)
        self.journal("results", trades=len(rows))

    def watch_step(self):
        """The prove's own watch while the Boss answers (map section 7 item 198): the positions read and their stages
        called as the unit calls them - no chat read, no view, no record."""
        self.bg_left = 0
        for name, f in (("sync", self.sync), ("poll", self.poll), ("blind", self.check_blind),
                        ("brackets", self.refresh_brackets), ("alarms", self.check_alarms), ("tend", self.tend),
                        ("flush", self.flush), ("dead-man", self.ping)):
            try:
                f()
            except Exception as e:
                self.err(name, e)


class KeyRefused(Exception):
    pass


# ---- the modes ----------------------------------------------------------------------------------------------------

class Tty:
    """The Boss's terminal, as TZ-51 corrected it: two streams, never "r+" (map section 7 item 189); a hidden answer
    read by getpass, which discards what was typed before it; a visible one discards it too."""

    def __init__(self, path="/dev/tty"):
        self.rh = open(path, "r", encoding="utf-8", errors="replace")
        self.fh = open(path, "w", encoding="utf-8", errors="replace")

    def say(self, text):
        self.fh.write(text + "\n")
        self.fh.flush()

    def ask(self, prompt, hidden=False):
        if hidden:
            return getpass.getpass(prompt, stream=self.fh)
        import termios
        termios.tcflush(self.rh.fileno(), termios.TCIFLUSH)
        self.fh.write(prompt)
        self.fh.flush()
        line = self.rh.readline()
        if line == "":
            raise EOFError("the terminal closed")
        return line.rstrip("\r\n")


def mode_secrets(tty=None, etc=ETC, uid=0):
    """The Boss's credentials onto the host, typed by him: each hidden, refused and asked again where it is not of
    its form, three times at most, written once by exclusive create, 0600; one already in place and of its form is
    kept. Printed: written, kept or skipped, and the bytes - never a value."""
    tty = tty or Tty()
    tty.say("Сторож · ТЗ-66: учётные данные. Ввод скрыт; ничего из введённого не попадает ни в журнал, ни в отчёт.")
    rc = 0
    for name, _form, required, prompt in CREDENTIALS:
        path = os.path.join(etc, name)
        if os.path.lexists(path):
            with open(path, encoding="utf-8") as fh:
                ok = FORM[name].fullmatch(fh.read().strip()) is not None
            assert ok and private_file_ok(path, uid=uid), "BLOCKED: %s: %s" % (path, file_state(path))
            out("SECRETS %s: kept" % name)
            continue
        v = None
        for _k in range(3):
            a = tty.ask(prompt, hidden=True).strip()
            if not a and not required:
                break
            if FORM[name].fullmatch(a):
                v = a
                break
            tty.say("Не похоже на %s. Ещё раз." % LABEL[name])
        if v is None:
            out("SECRETS %s: %s" % (name, "skipped" if not required else "not given in 3 tries"))
            rc = rc or (4 if required else 0)
            continue
        out("SECRETS %s: written, %d bytes" % (name, write_private(path, (v + "\n").encode(), uid)))
    tty.say("Готово." if rc == 0 else "Не всё введено — запустите ту же строку ещё раз.")
    return rc


def mode_find_chat(tg=None, etc=ETC, wait_s=FIND_CHAT_S, uid=0, now=time.time, sleep=time.sleep):
    """The one private chat that sent /start to the guard's bot, pinned to tg-chat by exclusive create; one already
    pinned is kept. Waits up to wait_s. Prints counts only, never a chat id."""
    path = os.path.join(etc, "tg-chat")
    if os.path.lexists(path):
        with open(path, encoding="utf-8") as fh:
            ok = FORM["tg-chat"].fullmatch(fh.read().strip()) is not None
        assert ok and private_file_ok(path, uid=uid), "BLOCKED: %s: %s" % (path, file_state(path))
        out("FIND-CHAT pinned already, kept")
        return 0
    if tg is None:
        creds, problems = read_credentials(etc, uid)
        assert "tg-token" in creds, "BLOCKED: tg-token: %s" % problems
        tg = Telegram(Net(timeout=LONG_POLL_S + 15), creds["tg-token"])
    deadline, offset, said = now() + wait_s, 0, False
    while True:
        try:
            ups = tg.call("getUpdates", offset=offset, timeout=min(LONG_POLL_S, max(0, int(deadline - now()))),
                          allowed_updates=["message"])
        except Exception as e:
            out("FIND-CHAT a poll failed: %s" % type(e).__name__)
            if now() >= deadline:
                return 4
            sleep(5)
            continue
        found = private_starts(ups)
        if len(found) == 1:
            break
        if len(found) > 1 or now() >= deadline:
            out("FIND-CHAT updates %d, private chats that sent /start: %d - FAIL" % (len(ups), len(found)))
            return 4
        if ups:
            offset = ups[-1]["update_id"] + 1
        if not said:
            out("FIND-CHAT no /start among %d updates; waiting up to %d s" % (len(ups), wait_s))
            said = True
    write_private(path, ("%d\n" % found[0]).encode(), uid)
    tg.send(found[0], "Сторож на связи. Чат закреплён — сюда будут приходить предупреждения.", quiet=False)
    out("FIND-CHAT updates %d, private chats that sent /start: 1, pinned" % len(ups))
    return 0


def see_text():
    """The question under «Детали» at the prove. Pure."""
    return ("☝️ Это «Детали» — твои позиции, как их видит сторож; стрелка ⌄ раскрывает подробности каждой.\n"
            "Совпадает с твоими позициями в Binance? Ответь «да» или «нет».")


SAMPLE_LONG = {"symbol": "SOLUSDT", "side": "LONG", "key": "SOLUSDT:LONG", "qty": 31.0, "mark": 200.01, "liq": 152.6,
               "notional": 6200.31, "isolated": True, "entry": 186.40, "upnl": 421.91, "lev": 5}
SAMPLE_SHORT = {"symbol": "YFIUSDT", "side": "SHORT", "key": "YFIUSDT:SHORT", "qty": 2.0, "mark": 1808.1,
                "liq": 1851.5, "notional": 3616.2, "isolated": True, "entry": 1646.5, "upnl": -323.2, "lev": 10}


def samples():
    """The two examples G-LOOK shows: a long's record and a short's alarm - (side, title, message, card, buttons). Pure."""
    ev = {"kind": "record", "gain": gain_pct("LONG", SAMPLE_LONG["entry"], SAMPLE_LONG["mark"]), "next": 10.3}
    t1, m1 = record_push(SAMPLE_LONG, ev)
    c1, b1 = record_card(SAMPLE_LONG, ev, (5.1, 5))
    t2, m2 = liq_push(SAMPLE_SHORT, 0.005, TARGET_PCT, 2)
    c2, b2 = liq_card(SAMPLE_SHORT, 0.005, TARGET_PCT, DEFAULT_THRESHOLDS, 2, "ring", (3.3, 5))
    return [("LONG", t1 + " (пример)", m1, c1, b1), ("SHORT", t2 + " (пример)", m2, c2, b2)]


SAMPLE_TRADE = {"sym": "SOLUSDT", "side": "LONG", "lev": 5, "t0": 1795000000.0, "t1": 1795231800.0, "entry": 186.40,
                "exit": 203.10, "qty": 31.0, "pnl": 517.7, "fee": 7.6, "funding": -3.1, "net": 507.0, "im": 1155.7,
                "best": 205.80, "worst": 181.20, "min_dist": 19.4, "min_stage": 0, "adds": 1, "adds_down": 0,
                "margin_adds": 0, "stop": True, "rule": 1, "liq": False, "approx": False}


def samples3():
    """The third version's examples G-LOOK shows besides: a position opened and a trade closed with its effect -
    (card, buttons, effect). Pure."""
    c1, _b = new_card(dict(SAMPLE_LONG, wallet=1240.1, im=1240.1, be=186.55), 0.01, DEFAULT_THRESHOLDS, 1795000000.0,
                      (1, 3, 1), 4.6, {"balance": 12480.0, "free": 6210.0},
                      ("stop", 178.0, 100.0 * (178.0 / SAMPLE_LONG["mark"] - 1)), None, True)
    c2, win = close_card(SAMPLE_TRADE, (24, 15))
    return [(c1.replace("🆕 ", "🆕 (пример) ", 1), None, None),
            (c2.replace(" закрыта</b>", " закрыта</b> (пример)", 1), None, EFFECT_WIN if win else None)]


def answer_of(updates, chat):
    """The first yes or no from `chat` among Telegram updates: True, False or None. Pure."""
    for u in updates:
        m = u.get("message") if isinstance(u, dict) else None
        if not isinstance(m, dict) or (m.get("chat") or {}).get("id") != chat:
            continue
        t = (m.get("text") or "").strip().lower().strip(".!")
        if t in YES:
            return True
        if t in NO:
            return False
    return None


def mode_prove(net=None, etc=ETC, var=VAR, uid=0, now=time.time, sleep=time.sleep, code=None):
    """CANON hard rule 14: every request path the unit uses, through this file's own functions, served and parsed;
    the key read able to read and nothing else, and bound to an address; what it sees confirmed by the Boss in his
    chat as every open position he has; the two examples of its alerts - a long's through its application, a short's
    through its own - confirmed by him as he sees them; a test alarm sent at Pushover's emergency priority and
    acknowledged on his phone; the dead-man pinged, and kept quiet through the waits. Its record, prove.json, carries
    this code's SHA-256."""
    creds, problems = read_credentials(etc, uid)
    gates = []

    def gate(name, ok, detail):
        gates.append({"gate": name, "pass": bool(ok), "detail": detail})
        out("%s %s - %s" % (name, "PASS" if ok else "FAIL", detail))
        return ok
    sides = [s for s in ("LONG", "SHORT") if "pushover-" + s.lower() in creds]
    if not gate("G-CRED", not problems, "%d credentials of their form, 0600, root's; the dead-man %s; side "
                                        "applications %d%s" % (len(creds), "set" if "hc-url" in creds else "not set",
                                                               len(sides), "; " + "; ".join(problems) if problems else "")):
        return 4
    scrub = Scrub(creds)
    net = net or Net(timeout=LONG_POLL_S + 15)
    bn = Binance(net, creds["binance-key"], creds["binance-secret"], now)
    po = Pushover(net, creds["pushover-token"], creds["pushover-user"])
    apps = {s: Pushover(net, creds["pushover-" + s.lower()], creds["pushover-user"]) if s in sides else po
            for s in ("LONG", "SHORT")}
    tg = Telegram(net, creds["tg-token"])
    beat = [0.0]

    def tried(name, f):
        try:
            return f(), None
        except Exception as e:
            return None, scrub("%s: %s" % (type(e).__name__, e))[:300]

    def keep_alive():
        """The dead-man pinged at most once a minute while the prove waits on the Boss, so that no wait reads at
        healthchecks.io as the host's death."""
        if "hc-url" in creds and now() - beat[0] >= HC_S:
            beat[0] = now()
            tried("dead-man", lambda: hc_ping(net, creds["hc-url"]))
    off, e = tried("time", bn.sync_time)
    gate("G-TIME", e is None and abs(off) < 2000, "Binance's clock less this host's: %s ms" % (off if e is None else e))
    doc, e = tried("key", bn.restrictions)
    ok, why = key_reading(doc) if e is None else (False, [e])
    gate("G-KEY", ok, (perms_line(doc) if e is None else "") + ("; refused: " + "; ".join(why) if why else ""))
    raw, e = tried("positions", bn.positions)
    pos = None
    if e is None:
        try:
            pos = parse_positions(raw)
        except AssertionError as x:
            e = scrub(x)
    gate("G-POS", e is None, ("%s served; open positions %d, with a liquidation price %d, with an entry price %d" % (
        bn.position_path, len(pos), sum(1 for p in pos if distance_pct(p) is not None),
        sum(1 for p in pos if p["entry"]))) if e is None else e)
    sym = pos[0]["symbol"] if pos else "BTCUSDT"
    br, e = tried("brackets", lambda: bn.brackets(sym))
    n = len((br[0] if isinstance(br, list) and br else br or {}).get("brackets") or []) if e is None else 0
    gate("G-BRACKET", e is None and n > 0, ("leverage brackets of one held symbol: %d" % n) if e is None else e)
    acc, e = tried("account", lambda: account_of(bn.account()))
    gate("G-ACCOUNT", e is None and acc is not None, "the account's totals served and parsed" if e is None and acc
         else e or "a total missing")
    orders, e = tried("orders", lambda: parse_orders(bn.algo_orders(), bn.open_orders()))
    gate("G-ORDERS", e is None, ("open algo and plain orders served; stop and take-profit orders read %d" % len(orders))
         if e is None else e)

    def hist():
        end = int(now() * 1000) + bn.offset_ms
        fills = bn.user_trades(sym, end - WEEK_MS + 1, end)
        inc = bn.income(end - WEEK_MS + 1, end, "REALIZED_PNL")
        force = bn.force_orders(end - WEEK_MS + 1, end)
        c = candles_of(bn.klines(sym), end)
        path = adv3_path()
        adv = load_adv3(path) if path else None
        st = rule_state(adv, c, now()) if adv else None
        assert adv is not None and st is not None, "ADV-3's file beside the guard or its state: absent"
        return len(fills), len(inc), len(force), len(c)
    hc, e = tried("history", hist)
    gate("G-HIST", e is None, ("one symbol's fills of 7 days %d, realized PnL rows %d, liquidation orders %d, daily "
                               "candles %d; ADV-3 loaded at its SHA-256 and its state read" % hc) if e is None else e)
    errs = []
    for name, app in [("main", po)] + [(s, apps[s]) for s in sides]:
        _v, e = tried("pushover", app.validate)
        if e is not None:
            errs.append("%s: %s" % (name, e))
    gate("G-PUSH", not errs, ("the user key and %d application tokens validated" % (1 + len(sides))) if not errs
         else "; ".join(errs))
    me, e = tried("telegram", lambda: tg.call("getMe"))
    if e is None:
        _s, e = tried("telegram", lambda: tg.send(creds["tg-chat"], "🛡 Сторож · проверка связи (ТЗ-66)."))
    gate("G-TG", e is None, "getMe and one message to the pinned chat" if e is None else e)
    chat = int(creds["tg-chat"])
    offset = [0]
    watcher = [None]

    def watch():
        """The positions read and their stages called through the waits - the unit is stopped (map section 7 item 198)."""
        if watcher[0] is None and all(g["pass"] for g in gates):
            watcher[0] = Guard(creds, net=net, now=now, var=var, uid=uid, notify=lambda _m: None, track=False)
        if watcher[0] is not None:
            watcher[0].watch_step()

    def ask(text, wait=SEE_WAIT_S, sent=False):
        """(the Boss's yes or no or None, the seconds he took, an error): `text` sent, unless `sent`, and his answer
        read by short polls of PROVE_POLL_S, the positions watched between them. A wait is tested before each poll, so
        an answer read in a poll begun before `wait` is taken - up to `wait` and PROVE_POLL_S."""
        e = None
        if not sent:
            _s, e = tried("telegram", lambda: tg.send(chat, text))
        said, t0 = None, now()
        while e is None and said is None and now() - t0 < wait:
            keep_alive()
            watch()
            ups, e2 = tried("telegram", lambda: tg.call("getUpdates", offset=offset[0], timeout=PROVE_POLL_S,
                                                        allowed_updates=["message", "callback_query"]))
            if e2 is not None:
                sleep(PROVE_POLL_S)
                continue
            if ups:
                offset[0] = ups[-1]["update_id"] + 1
            said = answer_of(ups, chat)
        return said, round(now() - t0), e
    if all(g["pass"] for g in gates):
        last, e = tried("telegram", lambda: tg.call("getUpdates", offset=-1, timeout=0,
                                                    allowed_updates=["message", "callback_query"]))
        offset[0] = (last[-1]["update_id"] + 1) if e is None and last else 0
        try:
            with open(os.path.join(var, "state.json"), encoding="utf-8") as fh:
                st = json.load(fh)
        except (OSError, ValueError):
            st = {}
        th, target, profit_from = settings_of(st if isinstance(st, dict) else {})
        msgs = details_messages(pos, {}, th, target, now(), orders=orders, account=acc)
        for k, text in enumerate(msgs):
            _s, e = tried("telegram", lambda: tg.send(chat, text, True, details_buttons(pos, {}, target)
                                                      if k == len(msgs) - 1 else None))
            if e is not None:
                break
        said, took, e = ask(see_text(), sent=False) if e is None else (None, 0, e)
        gate("G-SEE", said is True, e or ("the Boss answered yes to «Детали» of %d positions in %d messages after %d s"
                                          % (len(pos), len(msgs), took) if said is True else "the Boss answered no"
                                          if said is False else "no answer in %d s" % SEE_WAIT_S))
    if all(g["pass"] for g in gates):
        errs = []
        for side, title, text, card, buttons in samples():
            _r, e = tried("sample", lambda: apps[side].send(title, text, 0, sound=SOUND["sample"],
                                                            url=BINANCE_URL % ("SOLUSDT" if side == "LONG" else
                                                                               "YFIUSDT"),
                                                            url_title="Открыть в Binance"))
            if e is None:
                _s, e = tried("telegram", lambda: tg.send(chat, card, False, buttons))
            if e is not None:
                errs.append(e)
        for card, buttons, effect in ([] if errs else samples3()):
            _s, e = tried("telegram", lambda: tg.send(chat, card, False, buttons, effect))
            if e is not None and effect:
                _s, e = tried("telegram", lambda: tg.send(chat, card, False, buttons))
            if e is not None:
                errs.append(e)
        said, took, e = ask("☝️ Примеры: 🟢 лонг и 🔴 шорт — здесь и на экране блокировки (Pushover); 🆕 новая позиция "
                            "и ✅ закрытая сделка с салютом 🎉. Цвета видны, стрелка ⌄ раскрывает подробности, всё "
                            "читается? Ответь «да» или «нет».") if not errs else (None, 0, errs[0])
        gate("G-LOOK", said is True, e or ("four examples, two through %d side applications; the Boss answered yes "
                                           "after %d s" % (len(sides), took) if said is True else "the Boss answered no"
                                           if said is False else "no answer in %d s" % SEE_WAIT_S))
    if all(g["pass"] for g in gates):
        tried("telegram", lambda: tg.call("getUpdates", offset=offset[0], timeout=0,
                                          allowed_updates=["message", "callback_query"]))
        r, e = tried("alarm", lambda: po.send("🛡 Сторож · проверка звонка (ТЗ-66)",
                                               "Нажми «Подтвердить» — так проверяется, что звонок будит тебя.", 2,
                                               TEST_EXPIRE_S, SOUND["test"]))
        acked, waited = False, 0
        if e is None:
            tried("telegram", lambda: tg.send(creds["tg-chat"], "🔔 Сейчас зазвонит Pushover — нажми «Подтвердить»."))
            t0 = last = now()
            while now() - t0 < TEST_WAIT_S:
                sleep(PROVE_POLL_S)
                keep_alive()
                watch()
                if now() - last < RECEIPT_EVERY_S:
                    continue
                last = now()
                d, e2 = tried("receipt", lambda: po.receipt(r))
                if e2 is None and d.get("acknowledged") == 1:
                    acked = True
                    break
            waited = round(now() - t0)
            if not acked:
                tried("cancel", lambda: po.cancel(r))
        gate("G-ALARM", acked, ("acknowledged after %d s" % waited) if acked else (e or "not acknowledged in %d s" %
                                                                                    TEST_WAIT_S))
    if all(g["pass"] for g in gates):
        if "hc-url" in creds:
            _h, e = tried("dead-man", lambda: hc_ping(net, creds["hc-url"]))
            gate("G-HC", e is None, "the dead-man's ping answered OK" if e is None else e)
        else:
            gate("G-HC", True, "not set - no ping")
    passed = all(g["pass"] for g in gates) and [g["gate"] for g in gates] == list(PROVE_GATES)
    code = code or sha256_file(os.path.abspath(__file__))
    rec = {"at": utc(now()), "code_sha256": code, "pass": passed, "gates": gates,
           "requests": {h: c for h, c in sorted(net.count.items())} if hasattr(net, "count") else {}}
    replace_private(os.path.join(var, "prove.json"), (json.dumps(rec, sort_keys=True, ensure_ascii=False) + "\n").encode(),
                    uid)
    out("PROVE %s: %d gates of %d passed; requests %s" % ("PASS" if passed else "FAIL",
                                                          sum(g["pass"] for g in gates), len(gates), rec["requests"]))
    return 0 if passed else 4


def mode_status(var=VAR):
    """The guard's own state from its files: counts, states and instants - no symbol, price, size or margin."""
    path = os.path.join(var, "state.json")
    if not os.path.exists(path):
        out("STATUS no state.json")
        return 4
    with open(path, encoding="utf-8") as fh:
        st = json.load(fh)
    keys = ("at", "started", "last_ok", "polls_ok", "polls_err", "positions", "with_liquidation", "watched", "engaged",
            "alarms_open", "side_apps", "blind", "key_ok", "key_checked", "dead_man", "outbox", "disk_faults",
            "thresholds", "target", "profit_from", "pid", "version", "trades_open", "settling", "history_done",
            "panel", "effects_ok", "adv3")
    out("STATUS " + "; ".join("%s %s" % (k, st.get(k)) for k in keys))
    jd = os.path.join(var, "journal")
    files = sorted(os.listdir(jd)) if os.path.isdir(jd) else []
    evs = {}
    for f in files[-2:]:
        with open(os.path.join(jd, f), encoding="utf-8") as fh:
            for ln in fh:
                e = json.loads(ln).get("ev")
                evs[e] = evs.get(e, 0) + 1
    out("STATUS journal files %d; events in the last two: %s" % (len(files), dict(sorted(evs.items()))))
    return 0


def host_addresses():
    """This host's global IPv4 addresses, as `ip -4 -o addr show scope global` lists them."""
    import subprocess
    r = subprocess.run(["ip", "-4", "-o", "addr", "show", "scope", "global"], capture_output=True, text=True,
                       timeout=20)
    assert r.returncode == 0, "ip: exit %d" % r.returncode
    return sorted(set(re.findall(r"inet ((?:[0-9]{1,3}\.){3}[0-9]{1,3})/", r.stdout)))


def scan_counts(blob, needles):
    """{label: occurrences} of each needle in blob, a number matched whole. Pure."""
    found = {}
    for label, v in needles:
        pat = re.escape(v.encode())
        if v.isdigit() or IPV4.fullmatch(v):
            pat = rb"(?<![0-9.])" + pat + rb"(?![0-9])"
        found[label] = len(re.findall(pat, blob))
    return found


def mode_scan(paths, etc=ETC, uid=0, addresses=None):
    """G-PRINT: every given file read whole for every credential, the chat id and this host's own IPv4 addresses.
    Prints counts per file - never a value; exit 4 where any count is above zero."""
    creds, problems = read_credentials(etc, uid)
    needles = [(k, v) for k, v in sorted(creds.items())]
    addrs = host_addresses() if addresses is None else addresses
    needles += [("host-ipv4-%d" % i, a) for i, a in enumerate(addrs, 1)]
    assert paths, "scan takes files"
    total = 0
    for path in paths:
        with open(path, "rb") as fh:
            found = scan_counts(fh.read(), needles)
        n = sum(found.values())
        total += n
        out("SCAN %s: %d bytes, %s" % (path, os.path.getsize(path), "nothing found" if n == 0 else
                                       ", ".join("%s %d" % (k, c) for k, c in sorted(found.items()) if c)))
    out("G-PRINT %s: %d files, %d values sought - credentials %d, the host's IPv4 addresses %d; found %d" % (
        "PASS" if total == 0 else "FAIL", len(paths), len(needles), len(creds), len(addrs), total))
    return 0 if total == 0 else 4


def mode_serve(etc=ETC, var=VAR):
    creds, problems = read_credentials(etc)
    if problems:
        out("SERVE refused: %s" % "; ".join(problems))
        return 2
    g = Guard(creds, var=var)
    g.code = sha256_file(os.path.abspath(__file__))
    stop = []
    signal.signal(signal.SIGTERM, lambda *_a: stop.append(1))
    g.journal("start", code=g.code, thresholds=list(g.th), target=g.target,
              profit_from=g.profit_from, dead_man=bool(g.hc), side_apps=[s for s in ("LONG", "SHORT")
                                                                          if g.apps[s] is not g.po],
              adv3=g.adv is not None)
    try:
        g.check_key()
    except KeyRefused as e:
        return refuse(g, e)
    g.poll()
    note = start_note(g.prev, g.code, g.now(), len(g.positions), g.key_ok)
    if note:
        g.say(note[0], quiet=note[1])
    g.journal("start_note", said=bool(note))
    g.flush()
    g.save_state()
    g.notify("READY=1")
    out("SERVE start: key %s, positions read %s" % (g.key_ok, g.polls_ok))
    while not stop:
        t0 = time.monotonic()
        try:
            g.cycle()
        except KeyRefused as e:
            return refuse(g, e)
        except Exception as e:
            g.err("cycle", e)
        while not stop and time.monotonic() - t0 < POLL_S:
            time.sleep(min(1.0, max(0.0, POLL_S - (time.monotonic() - t0))))
    g.journal("stop", polls_ok=g.polls_ok, polls_err=g.polls_err)
    g.save_state()
    st = g.load_state()
    st["stopped_at"] = utc(g.now())
    try:
        replace_private(os.path.join(var, "state.json"), (json.dumps(st, sort_keys=True) + "\n").encode(), g.uid)
    except OSError:
        g.disk_faults += 1
    out("SERVE stop on SIGTERM")
    return 0


def refuse(g, e):
    text = "Ключ Binance может больше, чем читать (%s). Создай ключ только с «Enable Reading» и привязкой к IP " \
           "сервера." % esc("; ".join(e.args[0]))
    for f in (lambda: g.po.send("⛔ Сторож остановлен", text, 1), lambda: g.tg.send(g.chat, "⛔ <b>Сторож "
                                                                                     "остановлен</b>\n" + text)):
        try:
            f()
        except Exception as x:
            g.err("refuse", x)
    g.journal("refused", problems=e.args[0])
    g.save_state()
    out("SERVE refused: the key can do more than read: %s" % "; ".join(e.args[0]))
    return 2


# ---- the self-test: stand-ins for Binance, Pushover, Telegram and healthchecks ----------------------------------

class FakeNet:
    """Binance, Pushover, Telegram and healthchecks.io as dictionaries; every request recorded. A question that asks
    for «да» or «нет» is answered from `answer`, the examples' from `look`."""

    def __init__(self, key, secret, positions=(), perms=None):
        self.key, self.secret, self.log, self.count = key, secret, [], {}
        self.positions, self.down = list(positions), set()
        self.perms = perms if perms is not None else {"ipRestrict": True, "enableReading": True,
                                                     "enableWithdrawals": False, "enableInternalTransfer": False,
                                                     "enableMargin": False, "enableFutures": False,
                                                     "permitsUniversalTransfer": False, "enableVanillaOptions": False,
                                                     "enableFixApiTrade": False, "enableFixReadOnly": True,
                                                     "enableSpotAndMarginTrading": False,
                                                     "enablePortfolioMarginTrading": False, "createTime": 1}
        self.pushes, self.receipts, self.tg_sent, self.updates, self.v3 = [], {}, [], [], True
        self.tg_edits, self.tg_answers, self.next_id = [], [], 100
        self.answer, self.look = "Да", "да"
        self.now = time.time
        # the third version's reads (TZ-66)
        self.algo, self.plain, self.fills, self.incomes, self.force, self.pins = [], [], [], [], [], []
        self.effect_refused, self.tg_calls = False, []

    def call(self, host, method, path, body=None, headers=()):
        h = dict(headers)
        self.log.append((host, method, path.split("?")[0]))
        self.count[host] = self.count.get(host, 0) + 1
        if host in self.down:
            raise ConnectionResetError("down")
        u = urllib.parse.urlsplit(path)
        q = urllib.parse.parse_qs(u.query)
        if host in (FAPI, SAPI):
            if u.path == "/fapi/v1/time":
                return 200, json.dumps({"serverTime": int(self.now() * 1000)}).encode()
            if u.path == "/fapi/v1/klines":
                assert "X-MBX-APIKEY" not in h and q["interval"] == ["1d"], "klines: unsigned, daily"
                end = int(self.now() // 86400) * 86400
                rows = []
                for k in range(int(q["limit"][0])):
                    o = (end - (int(q["limit"][0]) - k) * 86400) * 1000
                    c = 100.0 + 10.0 * math.sin(k / 9.0) + k * 0.05
                    rows.append([o, str(c - 0.5), str(c + 2.0), str(c - 2.5), str(c), "1", o + 86399999])
                rows.append([end * 1000, "1", "2", "0.5", "1.5", "1", end * 1000 + 86399999])
                return 200, json.dumps(rows).encode()
            if u.path == "/fapi/v1/ticker/price":
                assert "X-MBX-APIKEY" not in h, "a price: unsigned"
                return 200, json.dumps({"symbol": q["symbol"][0], "price": "600.0"}).encode()
            assert h.get("X-MBX-APIKEY") == self.key, "a signed request without the key"
            raw, sig = u.query.rsplit("&signature=", 1)
            want = hmac.new(self.secret.encode(), raw.encode(), hashlib.sha256).hexdigest()
            if sig != want:
                return 400, b'{"code":-1022,"msg":"Signature for this request is not valid."}'
            if host == SAPI and u.path == "/sapi/v1/account/apiRestrictions":
                return 200, json.dumps(self.perms).encode()
            if host == FAPI and u.path in POSITION_PATHS:
                if u.path.startswith("/fapi/v3") and not self.v3:
                    return 404, b"<html>404</html>"
                return 200, json.dumps(self.positions).encode()
            if host == FAPI and u.path == "/fapi/v3/account":
                return 200, json.dumps({"totalMarginBalance": "12480.5", "availableBalance": "6210.0",
                                        "totalWalletBalance": "11000.0", "totalUnrealizedProfit": "1480.5"}).encode()
            if host == FAPI and u.path == "/fapi/v1/openAlgoOrders":
                return 200, json.dumps(self.algo).encode()
            if host == FAPI and u.path == "/fapi/v1/openOrders":
                return 200, json.dumps(self.plain).encode()
            if host == FAPI and u.path in ("/fapi/v1/userTrades", "/fapi/v1/income", "/fapi/v1/forceOrders"):
                lo, hi = int(q["startTime"][0]), int(q["endTime"][0])
                assert u.path == "/fapi/v1/income" or hi - lo <= WEEK_MS, "a window over seven days"
                src_ = {"/fapi/v1/userTrades": self.fills, "/fapi/v1/income": self.incomes,
                        "/fapi/v1/forceOrders": self.force}[u.path]
                rows = [r for r in src_ if lo <= r["time"] <= hi
                        and ("symbol" not in q or r.get("symbol") == q["symbol"][0])
                        and ("incomeType" not in q or r.get("incomeType") == q["incomeType"][0])]
                return 200, json.dumps(sorted(rows, key=lambda r: r["time"])[:int(q["limit"][0])]).encode()
            if host == FAPI and u.path == "/fapi/v1/leverageBracket":
                return 200, json.dumps({"symbol": q["symbol"][0], "brackets": [
                    {"bracket": 1, "notionalFloor": 0, "notionalCap": 50000, "maintMarginRatio": 0.01, "cum": 0},
                    {"bracket": 2, "notionalFloor": 50000, "notionalCap": 250000, "maintMarginRatio": 0.02,
                     "cum": 500}]}).encode()
            return 404, b"{}"
        if host == PUSHOVER:
            if method == "POST":
                f = urllib.parse.parse_qs(body.decode())
                if u.path == "/1/users/validate.json":
                    return 200, b'{"status":1,"devices":["iphone"]}'
                if u.path == "/1/messages.json":
                    r = "r%029d" % len(self.pushes) if f["priority"][0] == "2" else None
                    self.pushes.append({k: v[0] for k, v in f.items()})
                    if r:
                        self.receipts[r] = {"status": 1, "acknowledged": 0}
                    return 200, json.dumps({"status": 1, "request": "x", **({"receipt": r} if r else {})}).encode()
                m = re.fullmatch(r"/1/receipts/(\w+)/cancel\.json", u.path)
                if m:
                    self.receipts[m.group(1)]["cancelled"] = True
                    return 200, b'{"status":1}'
            m = re.fullmatch(r"/1/receipts/(\w+)\.json", u.path)
            if m and m.group(1) in self.receipts:
                return 200, json.dumps(self.receipts[m.group(1)]).encode()
            return 400, b'{"status":0,"errors":["bad"]}'
        if host == TG:
            meth = u.path.rsplit("/", 1)[1]
            p = json.loads(body.decode())
            if meth == "getMe":
                return 200, b'{"ok":true,"result":{"id":1,"is_bot":true}}'
            self.tg_calls.append(meth)
            if meth in ("pinChatMessage", "unpinChatMessage"):
                self.pins.append((meth, p["message_id"]))
                return 200, b'{"ok":true,"result":true}'
            if meth == "sendMessage" and p.get("message_effect_id") and self.effect_refused:
                return 400, b'{"ok":false,"description":"Bad Request: EFFECT_ID_INVALID"}'
            if meth == "sendMessage":
                self.tg_sent.append(p)
                said = self.look if "Цвета видны" in p["text"] else self.answer
                if "Ответь «да» или «нет»" in p["text"] and said is not None:
                    n = max([x["update_id"] for x in self.updates] or [0]) + 1
                    self.updates.append({"update_id": n, "message": {"text": said,
                                                                    "chat": {"id": p["chat_id"], "type": "private"}}})
                self.next_id += 1
                return 200, json.dumps({"ok": True, "result": {"message_id": self.next_id}}).encode()
            if meth == "editMessageText":
                self.tg_edits.append(p)
                return 200, b'{"ok":true,"result":true}'
            if meth == "answerCallbackQuery":
                self.tg_answers.append(p)
                return 200, b'{"ok":true,"result":true}'
            if meth == "getUpdates":
                off = p.get("offset", 0)          # as Telegram: an offset confirms, and forgets, what is before it
                self.updates = self.updates[off:] if off < 0 else [x for x in self.updates if x["update_id"] >= off]
                return 200, json.dumps({"ok": True, "result": self.updates}).encode()
            return 404, b'{"ok":false,"description":"Not Found"}'
        if host == HC:
            return 200, b"OK"
        raise AssertionError("an unknown host %s" % host)


def binance_lp(side, qty, entry, wallet, mmr, cum):
    """Binance's liquidation price of a one-way isolated position, for the self-test's arithmetic."""
    s = 1 if side == "LONG" else -1
    return (wallet + cum - s * qty * entry) / (qty * mmr - s * qty)


def on_terminal(child, script, timeout=60):
    """child() in a child process whose controlling terminal is a new pseudo-terminal, as sshd gives `ssh -t`, and
    whose standard output and error are a pipe. `script`: (what the screen shows, what is typed), each typed once the
    screen shows its text after the last line typed. Returns (exit status, screen, log, lines left untyped)."""
    import codecs
    import fcntl
    import select
    import termios
    assert threading.active_count() == 1
    sys.stdout.flush()
    sys.stderr.flush()
    master, slave = os.openpty()
    rlog, wlog = os.pipe()
    pid = os.fork()
    if pid == 0:
        rc = 70
        try:
            os.close(master)
            os.close(rlog)
            os.setsid()
            fcntl.ioctl(slave, termios.TIOCSCTTY, 0)
            os.dup2(slave, 0)
            os.dup2(wlog, 1)
            os.dup2(wlog, 2)
            os.close(slave)
            os.close(wlog)
            rc = child()
        except BaseException:
            import traceback
            traceback.print_exc()
            rc = 71
        finally:
            try:
                sys.stdout.flush()
                sys.stderr.flush()
            finally:
                os._exit(rc if isinstance(rc, int) else 72)
    os.close(slave)
    os.close(wlog)
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    screen, log, pending, mark = "", b"", list(script), 0
    fds, deadline = [master, rlog], time.monotonic() + timeout
    try:
        while fds:
            if time.monotonic() > deadline:
                os.kill(pid, signal.SIGKILL)
                break
            ready, _w, _x = select.select(fds, [], [], 0.2)
            for fd in ready:
                try:
                    data = os.read(fd, 65536)
                except OSError:
                    data = b""
                if not data:
                    fds.remove(fd)
                elif fd == master:
                    screen += dec.decode(data)
                else:
                    log += data
            if pending and pending[0][0] in screen[mark:]:
                mark = screen.index(pending[0][0], mark) + len(pending[0][0])
                os.write(master, (pending.pop(0)[1] + "\n").encode())
    finally:
        os.close(master)
        os.close(rlog)
        status = os.waitpid(pid, 0)[1]
    return os.waitstatus_to_exitcode(status), screen, log.decode("utf-8", "replace"), pending


def wellformed(text):
    """Every tag this file sends to Telegram opened and closed as often - b, i, pre, code, blockquote. Pure."""
    return all(text.count("<%s>" % t) + text.count("<%s " % t) == text.count("</%s>" % t)
               for t in ("b", "i", "pre", "code", "blockquote"))


def mode_selftest():
    import shutil
    import tempfile
    n = [0]

    def check(cond, what):
        n[0] += 1
        assert cond, "SELFTEST FAIL: " + what

    root = tempfile.mkdtemp(prefix="liq-guard-selftest-")
    uid = os.getuid()
    try:
        # -- arithmetic: the margin hint against Binance's own liquidation formula --------------------------------
        for side, qty, entry, wallet, mmr, cum, mark in (("SHORT", 25.0, 1787.0, 4100.0, 0.01, 0.0, 1900.0),
                                                        ("LONG", 0.5, 97000.0, 3000.0, 0.004, 0.0, 92000.0),
                                                        ("SHORT", 1200.0, 2.31, 180.0, 0.025, 12.5, 2.40)):
            lp = binance_lp(side, qty, entry, wallet, mmr, cum)
            p = {"side": side, "qty": qty, "mark": mark, "liq": lp, "isolated": True}
            for target in (8.0, TARGET_PCT):
                need = margin_hint(p, mmr, target)
                lp2 = binance_lp(side, qty, entry, wallet + need, mmr, cum)
                d2 = distance_pct({"side": side, "mark": mark, "liq": lp2})
                check(need > 0 and abs(d2 - target) < 1e-9, "the margin hint moves %s's liquidation to %s%%: %r" % (
                    side, target, d2))
                check(abs(target_price(p, target) - lp2) < 1e-6 * lp2, "the target's liquidation price")
            check(margin_hint(dict(p, liq=binance_lp(side, qty, entry, wallet + need + 100, mmr, cum)), mmr) == 0.0,
                  "no hint where the liquidation is beyond the target")
        check(abs(distance_pct({"side": "SHORT", "mark": 100.0, "liq": 103.0}) - 3.0) < 1e-12, "a short's distance")
        check(abs(distance_pct({"side": "LONG", "mark": 100.0, "liq": 97.0}) - 3.0) < 1e-12, "a long's distance")
        check(distance_pct({"side": "LONG", "mark": 100.0, "liq": 0.0}) is None, "no liquidation price, no distance")
        # -- stages: announce once a descent, the highest of a jump, re-arm above threshold + 1 -------------------
        th, f, seq = (5.0, 3.0, 1.5), frozenset(), []
        for d in (6.0, 4.9, 4.5, 2.9, 2.8, 1.4, 1.0, 2.6, 1.4, 8.0, 0.9, None, 4.0):
            lvl, f = step(f, d, th)
            seq.append(lvl)
        check(seq == [0, 1, 0, 2, 0, 3, 0, 0, 3, 0, 3, 0, 1], "the stages announced: %r" % seq)
        check(step(frozenset({1}), 5.5, th)[1] == frozenset({1}) and step(frozenset({1}), 6.01, th)[1] == frozenset(),
              "hysteresis of one point")
        # -- gains: records, retreats, an entry moved, a short, off ---------------------------------------------------
        m, kinds = None, []
        for k, mk in enumerate((105, 107.2, 108, 110.3, 109, 107.5, 106.8, 105.5, 105.1, 104, 113.4)):
            m, evs = profit_step(m, {"side": "LONG", "entry": 100.0, "mark": float(mk)}, 1000.0 + k, PROFIT_FROM)
            kinds.append(evs[0]["kind"] + str(evs[0].get("stage", "")) if evs else "-")
        check(kinds == ["-", "record", "-", "record", "-", "-", "pullback1", "-", "pullback2", "-", "record"],
              "records and retreats - a third given back, not a quarter; half: %r" % kinds)
        check(m["best"] == 113.4 and m["best_t"] == 1010.0 and m["pb"] == 0 and abs(m["rec"] - 13.4) < 1e-9,
              "the memory after: %r" % m)
        m2, evs = profit_step(m, {"side": "LONG", "entry": 101.0, "mark": 113.4}, 2000.0, PROFIT_FROM)
        check(m2["entry"] == 101.0 and m2["best"] == 113.4 and [e["kind"] for e in evs] == ["record"],
              "an entry moved starts the gains again")
        _m, evs = profit_step(None, {"side": "SHORT", "entry": 100.0, "mark": 93.0}, 1.0, PROFIT_FROM)
        check([e["kind"] for e in evs] == ["record"] and abs(evs[0]["gain"] - 7.0) < 1e-9, "a short's record at 7%")
        check(profit_step(None, {"side": "SHORT", "entry": 100.0, "mark": 80.0}, 1.0, 0.0)[1] == [], "off at 0")
        check(profit_step(None, {"side": "LONG", "entry": None, "mark": 80.0}, 1.0, 7.0) == (None, []), "no entry")
        check(next_record(7.2) == 10.2 and abs(next_record(20.0) - 25.0) < 1e-12, "the next record")
        # -- margin added, the last line, the trend --------------------------------------------------------------------
        check(topup_seen("SHORT", 1610.0, 1700.0) and not topup_seen("SHORT", 1610.0, 1612.0)
              and topup_seen("LONG", 50000.0, 49800.0) and not topup_seen("LONG", 50000.0, 49950.0)
              and not topup_seen("LONG", None, 49000.0), "margin added seen")
        check(last_line((4.0, 2.5, 1.5)) == 1.0 and last_line((3.0, 1.0, 0.5)) == 0.5, "the last line")
        hist = [(0.0, 3.3, None), (200.0, 3.0, None), (290.0, 2.8, None)]
        check(then_of(hist, 300.0, 1) == (3.3, 5) and then_of(hist[2:], 300.0, 1) is None
              and arrow(2.4, 3.3) == "↘" and arrow(3.3, 2.4) == "↗" and arrow(3.0, 3.01) == "→", "the trend")
        # -- positions, brackets, the key's permissions, commands ----------------------------------------------------
        raw = [{"symbol": "YFIUSDT", "positionSide": "BOTH", "positionAmt": "-25.000", "markPrice": "1596.20",
                "liquidationPrice": "1700.00", "notional": "-39905.0", "isolatedWallet": "4100.0",
                "entryPrice": "1646.5", "unRealizedProfit": "1257.5", "positionInitialMargin": "3990.5"},
               {"symbol": "BTCUSDT", "positionSide": "LONG", "positionAmt": "0.500", "markPrice": "92000",
                "liquidationPrice": "0", "notional": "46000", "isolatedWallet": "0", "entryPrice": "90000",
                "unRealizedProfit": "1000", "leverage": "20"},
               {"symbol": "ETHUSDT", "positionSide": "BOTH", "positionAmt": "0.000", "markPrice": "3000",
                "liquidationPrice": "0"}]
        ps = parse_positions(raw)
        check([(p["symbol"], p["side"], p["isolated"], p["entry"], p["lev"]) for p in ps] ==
              [("YFIUSDT", "SHORT", True, 1646.5, 10), ("BTCUSDT", "LONG", False, 90000.0, 20)], "positions: %r" % ps)
        check(abs(roe_pct(ps[0]) - 100 * 1257.5 / (25 * 1646.5 / 10)) < 1e-9 and roe_pct(dict(ps[0], lev=None)) is None,
              "ROE over the initial margin at the entry")
        br = {"brackets": [{"notionalFloor": 50000, "notionalCap": 250000, "maintMarginRatio": 0.02, "cum": 500},
                           {"notionalFloor": 0, "notionalCap": 50000, "maintMarginRatio": 0.01, "cum": 0}]}
        check(bracket_for(br, 39905.0) == (0.01, 0.0) and bracket_for([br], 60000) == (0.02, 500.0)
              and bracket_for(br, 9e9) is None, "brackets")
        good = FakeNet("k" * 64, "s" * 64).perms
        check(key_reading(good) == (True, []), "a read-only, bound key")
        for k in ("enableFutures", "enableWithdrawals", "enableSpotAndMarginTrading", "permitsUniversalTransfer",
                  "enableSomethingNew"):
            check(key_reading(dict(good, **{k: True}))[0] is False, "refused: %s" % k)
        check(key_reading(dict(good, ipRestrict=False))[0] is False, "refused: no address")
        check(key_reading({k: v for k, v in good.items() if k != "enableFutures"})[0] is False, "refused: absent field")
        check(parse_command("/status@SomeBot") == ("status", []) and parse_command("Пороги 5 3 1,5")
              == ("thresholds", ["5", "3", "1,5"]) and parse_command("  ТЕСТ ") == ("test", [])
              and parse_command("Цель 5") == ("target", ["5"]) and parse_command("Прибыль выкл") == ("profit", ["выкл"])
              and parse_command("Настройки") == ("settings", []), "commands")
        check(thresholds_of(["5", "3", "1,5"]) == (5.0, 3.0, 1.5) and thresholds_of(["3", "5", "1"]) is None
              and thresholds_of(["40", "3", "1"]) is None and thresholds_of(["5", "3"]) is None
              and thresholds_of(["5", "x", "1"]) is None, "thresholds")
        check(target_of(["5"]) == 5.0 and target_of(["7,5"]) == 7.5 and target_of(["0,5"]) is None
              and target_of(["31"]) is None and profit_of(["7"]) == 7.0 and profit_of(["0"]) == 0.0
              and profit_of(["выкл"]) == 0.0 and profit_of(["2"]) is None and profit_of([]) is None, "target, profit")
        check(settings_of({"thresholds": [4.0, 2.5, 1.5], "target": 6, "profit_from": 0.0}) == ((4.0, 2.5, 1.5), 6, 0.0)
              and settings_of({"thresholds": [1, 2, 3], "target": True}) == (DEFAULT_THRESHOLDS, TARGET_PCT, PROFIT_FROM),
              "settings kept, and defaults where a value is not of its form")
        check(price(1596.2) == "1 596,2" and price(0.00012346) == "0,0001235" and pct(2.94) == "2,9%"
              and spct(7.31) == "+7,3%" and spct(-2.06) == "−2,1%" and money(1240.4) == "+1 240 USDT"
              and money(-162.2) == "−162 USDT" and pct0(5.0) == "5%" and pct0(2.5) == "2,5%"
              and coin("YFIUSDT") == "YFI" and coin("USDT") == "USDT", "notation")
        sc = Scrub({"binance-key": "A" * 64, "tg-chat": "123"})
        check(sc("key %s from 203.0.113.9" % ("A" * 64)) == "key *** from x.x.x.x", "scrub")
        # -- the texts: each colour first, HTML well formed, within the channels' limits ------------------------------
        y = ps[0]
        lc, lb = liq_card(dict(y, liq=1615.0), 0.01, 5.0, (4.0, 2.5, 1.5), 3, "ring", (3.3, 5))
        check(lc.startswith("🔴 <b>YFI · SHORT ×10</b>") and "Последний рубеж — ступень 3 из 3" in lc and "Добавь" in lc
              and "↘ <i>5 мин назад 3,3%</i>" in lc and lb[0][0]["copy_text"]["text"].isdigit()
              and lb[1][0]["callback_data"] == "eng:YFIUSDT:SHORT" and "url" not in json.dumps(lb)
              and lc.split("\n")[3].startswith("➕ Добавь <b>"), "a short's liquidation card: the margin its fourth line, "
                                                                 "a copy button, no link: %r" % lc)
        ec, eb = liq_card(dict(y, liq=1615.0), 0.01, 5.0, (4.0, 2.5, 1.5), 3, "engaged", None, 1.8e9)
        check("Ты в деле" in ec and len(eb) == 1 and "copy_text" in eb[0][0], "the engaged card keeps the copy button")
        xc, xb = liq_card(dict(y, liq=1640.0), 0.01, 5.0, (4.0, 2.5, 1.5), 2, "eased", None)
        check("Опасность миновала" in xc and xc.split("\n")[3].startswith("➕ Добавь <b>") and len(xb) == 1
              and "copy_text" in xb[0][0], "the danger over and the liquidation short of the target: the margin kept")
        tt, tm = liq_push(dict(y, liq=1640.0), 0.01, 5.0, 2)
        check(tt == "🔴 YFI SHORT · 🚨 до ликвидации 2,7%" and "Подтвердить" in tm and "Добавь <b>" in tm, "a push: %r" % tt)
        b = dict(ps[1], liq=None, mark=96400.0)
        rt, rm = record_push(b, {"gain": gain_pct("LONG", 90000.0, 96400.0), "next": 10.1})
        check(rt == "🟢 BTC LONG · 💰 +7,1% от входа" and "Новый рекорд" in rm, "a record's push: %r" % rt)
        texts = [lc, ec, rm, tm, record_card(b, {"gain": 7.1, "next": 10.1}, (5.1, 5))[0],
                 pullback_card(b, {"stage": 1, "gain": 6.7, "peak": 10.3, "given": 35.0},
                               {"best_t": 1.8e9, "rec": 10.3})[0],
                 pullback_card(b, {"stage": 2, "gain": -0.5, "peak": 10.3, "given": 104.9},
                               {"best_t": 1.8e9, "rec": 10.3})[0],
                 status_card(ps, {}, (4.0, 2.5, 1.5), 5.0, 7.0, 1.8e9, 1.8e9 - 3, False, True, True),
                 status_card([], {}, DEFAULT_THRESHOLDS, 5.0, 0.0, 1.8e9, 1.8e9 - 300, True, None, False),
                 settings_card((4.0, 2.5, 1.5), 5.0, 7.0), help_card((4.0, 2.5, 1.5), 5.0, 7.0)]
        texts += [s[3] for s in samples()] + [s[2] for s in samples()]
        check(all(wellformed(t) and len(t) <= 4000 for t in texts), "every text's HTML well formed")
        check(all(len(s[1]) <= 250 and len(s[2]) <= 1024 and s[1][0] in "🟢🔴" for s in samples()),
              "the examples within Pushover's limits, each colour first")
        check("Прибыль ушла" in texts[6] and "⚠️" not in texts[7].split("\n")[1], "a gain gone; no warning far off")
        # -- IPv4 alone ----------------------------------------------------------------------------------------------
        seen = []

        def fake_gai(host, port, family=0, type=0, *a):
            seen.append(family)
            raise OSError("stop")
        real_gai, socket.getaddrinfo = socket.getaddrinfo, fake_gai
        try:
            try:
                V4HTTPS("example.invalid", 443, timeout=1, context=ssl.create_default_context()).connect()
            except OSError:
                pass
        finally:
            socket.getaddrinfo = real_gai
        check(seen == [socket.AF_INET], "every connect resolves IPv4 alone: %r" % seen)
        tick = [100.0]
        net = Net(timeout=1, clock=lambda: tick[0])
        calls = []

        def timing_out(*a, **k):
            calls.append(1)
            raise TimeoutError("timed out")
        net._call = timing_out
        for _k in range(3):
            try:
                net.call(FAPI, "GET", "/x")
            except OSError:
                pass
        tick[0] += COOLDOWN_S
        try:
            net.call(FAPI, "GET", "/x")
        except OSError:
            pass
        check(len(calls) == 2, "a failed host waits out its cooldown: %d tries" % len(calls))
        # -- secrets at a real terminal ------------------------------------------------------------------------------
        etc = os.path.join(root, "etc")
        vals = {"binance-key": "K" * 64, "binance-secret": "S" * 64, "pushover-user": "u" * 30,
                "pushover-token": "a" * 30, "tg-token": "123456789:" + "T" * 35, "pushover-long": "L" * 30}
        script = [("API Key", "not-a-key"), ("API Key", vals["binance-key"]), ("Secret Key", vals["binance-secret"]),
                  ("User Key", vals["pushover-user"]), ("API Token", vals["pushover-token"]),
                  ("BotFather", vals["tg-token"]), ("hc-ping.com", ""), ("Сторож LONG", vals["pushover-long"]),
                  ("Сторож SHORT", "")]
        rc, screen, log, left = on_terminal(lambda: mode_secrets(etc=etc, uid=uid), script)
        check(rc == 0 and not left, "secrets at a real terminal: rc %s, left %d, log %r" % (rc, len(left), log[-300:]))
        check(all(v not in screen + log for v in vals.values()), "no value echoed or logged")
        check(sorted(os.listdir(etc)) == sorted(vals) and all(private_file_ok(os.path.join(etc, k), uid=uid)
                                                              for k in vals), "six files, 0600")
        check("hc-url: skipped" in log and "pushover-short: skipped" in log and "written, 65 bytes" in log,
              "the log: written and skipped")
        rc2, _s, log2, _l = on_terminal(lambda: mode_secrets(etc=etc, uid=uid), [("hc-ping.com", ""),
                                                                                 ("Сторож SHORT", "")])
        check(rc2 == 0 and log2.count(": kept") == 6 and "hc-url: skipped" in log2 and "pushover-short: skipped" in log2,
              "a second run keeps them and asks for the optional ones again: %r" % log2[-200:])
        # -- find-chat -----------------------------------------------------------------------------------------------
        fn = FakeNet(vals["binance-key"], vals["binance-secret"])
        fn.updates = [{"update_id": 7, "message": {"text": "/start", "chat": {"id": 4242, "type": "private"}}}]
        check(mode_find_chat(Telegram(fn, vals["tg-token"]), etc, 5, uid) == 0, "find-chat pins one chat")
        creds, problems = read_credentials(etc, uid)
        check(problems == [] and creds["tg-chat"] == "4242" and "pushover-short" not in creds,
              "credentials read: %r" % problems)
        # -- prove ---------------------------------------------------------------------------------------------------
        clock = [1.8e9]
        var = os.path.join(root, "var")

        def ack_later(_s):
            clock[0] += _s
            for r in fn.receipts.values():
                r["acknowledged"], r["acknowledged_at"] = 1, int(clock[0])
        fn.positions, fn.now = raw, (lambda: clock[0])
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 0, "prove passes")
        rec = json.load(open(os.path.join(var, "prove.json")))
        check(rec["pass"] is True and [g["gate"] for g in rec["gates"]] == list(PROVE_GATES), "prove's eleven gates")
        ex = [x for x in fn.pushes if x["title"].endswith("(пример)")]
        check([(x["title"][0], x["token"], x["priority"]) for x in ex] == [("🟢", vals["pushover-long"], "0"),
                                                                          ("🔴", vals["pushover-token"], "0")]
              and "url" in ex[0] and ex[0]["html"] == "1", "the examples: the long's through its own application")
        write_private(os.path.join(etc, "hc-url"), b"https://hc-ping.com/0f0e0d0c-0b0a-4908-8706-050403020100\n", uid)
        n_hc = fn.count.get(HC, 0)
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 0
              and json.load(open(os.path.join(var, "prove.json")))["gates"][-1]["detail"] == "the dead-man's ping answered OK"
              and fn.count.get(HC, 0) >= n_hc + 2, "the dead-man kept quiet through the waits and pinged last")
        check(any("YFI" in m["text"] and "📋 <b>Детали</b>" in m["text"] and "<blockquote expandable>" in m["text"]
                  for m in fn.tg_sent) and any("Совпадает" in m["text"] for m in fn.tg_sent), "«Детали» shown, then asked")
        fn.answer = "нет"
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 4,
              "prove fails where the Boss answers no")
        check(json.load(open(os.path.join(var, "prove.json")))["gates"][-1]["gate"] == "G-SEE", "no alarm after a no")
        fn.answer, fn.look = "да", "нет"
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 4
              and json.load(open(os.path.join(var, "prove.json")))["gates"][-1]["gate"] == "G-LOOK",
              "prove fails where the Boss rejects the examples")
        fn.look = "да"
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 0, "prove passes again")
        check(fn.pushes[-1]["priority"] == "2" and fn.pushes[-1]["expire"] == str(TEST_EXPIRE_S)
              and fn.pushes[-1]["sound"] == SOUND["test"], "a test alarm")
        fn.perms = dict(fn.perms, enableFutures=True)
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 4,
              "prove refuses a key that can trade")
        fn.perms["enableFutures"] = False
        fn.v3 = False
        bn = Binance(fn, vals["binance-key"], vals["binance-secret"], lambda: clock[0])
        check(bn.positions() == raw and bn.position_path == "/fapi/v2/positionRisk", "v2 where v3 is not served")
        fn.v3 = True
        # -- the guard's cycle: three stages, a short's ------------------------------------------------------------------
        creds, _p = read_credentials(etc, uid)
        notes = []
        g = Guard(creds, net=fn, now=lambda: clock[0], var=var, uid=uid, notify=notes.append)
        g.panel_on = False          # the second version's scenario, unchanged; the panel has its own below
        key = "YFIUSDT:SHORT"

        def at(*liqs, btc=None):
            fn.positions = [dict(raw[0], liquidationPrice=str(liqs[0]))] + (
                [dict(raw[1], markPrice=str(btc))] if btc else [])
        at(1700.0)
        n_push, n_tg = len(fn.pushes), len(fn.tg_sent)
        g.cycle()
        check(g.key_ok is True and g.polls_ok == 1 and len(fn.pushes) == n_push and len(fn.tg_sent) == n_tg,
              "first cycle: 6.5%% from liquidation, nothing sent; the prove's answers confirmed, not read as commands")
        base = len(fn.pushes)
        for liq, want, prio in ((1670.0, 1, "1"), (1640.0, 1, "2"), (1630.0, 0, None), (1615.0, 1, "2")):
            clock[0] += 5
            at(liq)
            g.cycle()
            check(len(fn.pushes) - base == want and (prio is None or fn.pushes[-1]["priority"] == prio),
                  "liq %s: pushes %d" % (liq, len(fn.pushes) - base))
            base = len(fn.pushes)
        alarm = fn.pushes[-1]
        check(alarm["retry"] == "30" and alarm["title"].startswith("🔴 YFI SHORT · 🆘") and "Добавь" in alarm["message"]
              and alarm["sound"] == SOUND["liq3"] and alarm["url"] == BINANCE_URL % "YFIUSDT"
              and alarm["token"] == vals["pushover-token"] and "4242" not in alarm["message"],
              "the last stage's call, through the main application where no short one is: %r" % alarm["title"])
        card = fn.tg_sent[-1]
        check(card["parse_mode"] == "HTML" and card["reply_markup"]["inline_keyboard"][1][0]["callback_data"] ==
              "eng:" + key and g.watch[key]["card"] == fn.next_id and len(g.alarms) == 2, "the live card and two calls")
        # -- acknowledged: he is at work; silence but the last line; margin added ------------------------------------
        r2, r3 = list(g.alarms)
        fn.receipts[r3].update(acknowledged=1, acknowledged_at=int(clock[0]))
        e0 = len(fn.tg_edits)
        clock[0] += RECEIPT_EVERY_S
        g.cycle()
        check(g.engaged(key) and fn.receipts[r2].get("cancelled") and not g.alarms
              and "Ты в деле" in fn.tg_edits[-1]["text"] and len(fn.tg_edits) > e0, "acknowledged: engaged, quiet")
        base = len(fn.pushes)
        clock[0] += 5
        at(1610.0)
        g.cycle()
        check(len(fn.pushes) == base, "under the last line, within three minutes of his work: silent")
        clock[0] += LAST_QUIET_S
        g.cycle()
        clock[0] += 5
        g.cycle()
        check(len(fn.pushes) == base + 1 and "🆘" in fn.pushes[-1]["title"] and fn.pushes[-1]["priority"] == "2",
              "the last line rings once")
        sent0 = len(fn.tg_sent)
        clock[0] += 5
        at(1700.0)
        g.cycle()
        check(not g.watch and not g.alarms and "Маржа добавлена" in fn.tg_edits[-1]["text"]
              and any("ликвидация отодвинута" in m["text"] and m["disable_notification"] for m in fn.tg_sent[sent0:]),
              "margin added: the card closed, a quiet word, his work over")
        # -- «Я в деле» in Telegram, a stranger's button ignored, the timeout calls again ----------------------------------
        clock[0] += 5
        at(1640.0)
        g.cycle()
        rid = list(g.alarms)[0]
        fn.updates = [{"update_id": 30, "callback_query": {"id": "c1", "from": {"id": 4242}, "data": "eng:" + key,
                                                           "message": {"chat": {"id": 4242}}}},
                      {"update_id": 31, "callback_query": {"id": "c2", "from": {"id": 9999}, "data": "eng:" + key,
                                                           "message": {"chat": {"id": 9999}}}}]
        clock[0] += 5
        g.cycle()
        check(g.engaged(key) and fn.receipts[rid].get("cancelled") and len(fn.tg_answers) == 1
              and "молчат" in fn.tg_answers[0]["text"] and g.tg_offset == 32, "«Я в деле» from his chat alone")
        base = len(fn.pushes)
        clock[0] += ENGAGE_S
        g.cycle()
        check(len(fn.pushes) == base + 1 and "⏰" in fn.pushes[-1]["title"] and fn.pushes[-1]["priority"] == "2"
              and not g.engaged(key), "ten minutes on, the danger still there: called again")
        clock[0] += 5
        at(1800.0)
        g.cycle()
        check(not g.watch and not g.alarms, "the danger over: no watch, no open call")
        # -- gains: a long's records and retreats through its own application; kept across a restart -----------------
        base = len(fn.pushes)
        for mk in (95000, 96400, 99300, 96000, 94500):
            clock[0] += 5
            at(1800.0, btc=mk)
            g.cycle()
        gp = fn.pushes[base:]
        check([x["title"] for x in gp] == ["🟢 BTC LONG · 💰 +7,1% от входа", "🟢 BTC LONG · 💰 +10,3% от входа",
                                           "🟢 BTC LONG · ↩️ откат: отдано 35%", "🟢 BTC LONG · ↩️ ушла половина прибыли"]
              and all(x["token"] == vals["pushover-long"] and x["priority"] == "1" for x in gp)
              and gp[0]["sound"] == SOUND["record"] and gp[2]["sound"] == SOUND["pullback"], "gains: %r" % [
                  x["title"] for x in gp])
        g.save_state()
        mem = json.load(open(os.path.join(var, "memory.json")))
        check(abs(mem["BTCUSDT:LONG"]["rec"] - 100 * (99300 / 90000 - 1)) < 1e-9 and mem["BTCUSDT:LONG"]["pb"] == 2,
              "the gains' memory written")
        g2 = Guard(creds, net=fn, now=lambda: clock[0], var=var, uid=uid, notify=notes.append)
        g2.cycle()
        check(len(fn.pushes) == base + 4 and g2.mem["BTCUSDT:LONG"]["pb"] == 2, "a restart tells nothing again")
        # -- a gain while he works: held, then told quietly ----------------------------------------------------------------
        clock[0] += 5
        at(1640.0, btc=94500)
        g.cycle()
        fn.updates = [{"update_id": 40, "callback_query": {"id": "c3", "from": {"id": 4242}, "data": "eng:" + key,
                                                           "message": {"chat": {"id": 4242}}}}]
        clock[0] += 5
        g.cycle()
        base = len(fn.pushes)
        clock[0] += 5
        at(1640.0, btc=103400)
        g.cycle()
        check(g.engaged(key) and len(fn.pushes) == base and g.held == {"BTCUSDT:LONG": "record"}, "a record held")
        sent0 = len(fn.tg_sent)
        clock[0] += 5
        at(1800.0, btc=103400)
        g.cycle()
        check(not g.held and any("Пока ты был в деле" in m["text"] and m["disable_notification"]
                                 for m in fn.tg_sent[sent0:]), "told quietly once his work is over")
        # -- commands: status, thresholds, target, profit, settings, a stranger, the test, a word not a command -----------
        sent0 = len(fn.tg_sent)
        words = ["Статус", "Пороги 6 4 2", "Цель 7", "Прибыль 0", "Настройки", "Тест", "абв"]
        fn.updates = [{"update_id": 50 + k, "message": {"text": w, "chat": {"id": 4242, "type": "private"}}}
                      for k, w in enumerate(words)]
        fn.updates.insert(2, {"update_id": 49, "message": {"text": "Пороги 9 8 7", "chat": {"id": 9999,
                                                                                         "type": "private"}}})
        clock[0] += 5
        g.cycle()
        clock[0] += 5
        g.cycle()
        texts = [m["text"] for m in fn.tg_sent[sent0:]]
        check(g.th == (6.0, 4.0, 2.0) and g.target == 7.0 and g.profit_from == 0.0 and g.tg_offset == 57
              and all(m["chat_id"] == 4242 for m in fn.tg_sent), "commands from the pinned chat alone: %r" % (g.th,))
        check(any(t.startswith("🛡 <b>Сторож</b>") and "✅ на посту" in t for t in texts)
              and sum("Настройки сторожа" in t for t in texts) >= 4 and any("на кнопках" in t for t in texts),
              "status, settings and a hint answered: %r" % [t[:30] for t in texts])
        check(g.test is not None and fn.pushes[-1]["expire"] == str(TEST_EXPIRE_S), "the test alarm sent")
        fn.receipts[g.test["receipt"]].update(acknowledged=1, acknowledged_at=int(clock[0]))
        clock[0] += RECEIPT_EVERY_S
        g.cycle()
        check(g.test is None and any("Звонок дошёл" in m["text"] for m in fn.tg_sent), "the test acknowledged")
        st = json.load(open(os.path.join(var, "state.json")))
        check(st["thresholds"] == [6.0, 4.0, 2.0] and st["target"] == 7.0 and st["profit_from"] == 0.0,
              "settings kept")
        base = len(fn.pushes)
        clock[0] += 5
        at(1800.0, btc=120000)
        g.cycle()
        check(len(fn.pushes) == base, "gains off: a record told nowhere")
        # Binance's rate refusal: no request until its back-off has passed
        real_call = fn.call

        def limited(host, *a, **k):
            if host == FAPI and a[1].startswith("/fapi/v3/positionRisk"):
                return 429, b'{"code":-1003,"msg":"Too many requests"}'
            return real_call(host, *a, **k)
        fn.call = limited
        clock[0] += 5
        g.cycle()
        n_req = sum(1 for h, _m, pth in fn.log if pth.startswith("/fapi/v3/positionRisk"))
        clock[0] += 5
        g.cycle()
        check(sum(1 for h, _m, pth in fn.log if pth.startswith("/fapi/v3/positionRisk")) == n_req
              and g.bn_backoff > clock[0], "a 429 holds the reads back")
        fn.call = real_call
        clock[0] += 60
        g.cycle()
        check(g.polls_ok > 0 and g.bn_backoff <= clock[0], "reads resume after the back-off")
        # blindness: two minutes without a read alarm once, then a reminder after 30 minutes, then seen again
        fn.down.add(FAPI)
        n0 = len(fn.pushes)
        g.heartbeat = lambda: 1 / 0
        for _k in range(30):
            clock[0] += 5
            g.cycle()
        check(g.blind and len(fn.pushes) == n0 + 1 and fn.pushes[-1]["priority"] == "1"
              and fn.pushes[-1]["title"].startswith("⚪ Сторож не видит Binance"), "blind once")
        check("positions" in fn.pushes[-1]["message"], "the blind alarm names Binance's own error")
        del g.heartbeat
        check(any(json.loads(ln).get("where") == "heartbeat" for f in os.listdir(os.path.join(var, "journal"))
                  for ln in open(os.path.join(var, "journal", f), encoding="utf-8")), "the failing step journaled")
        clock[0] += BLIND_REPEAT_S
        g.cycle()
        check(len(fn.pushes) == n0 + 2, "blind, reminded")
        fn.down.discard(FAPI)
        clock[0] += 5
        g.cycle()
        check(not g.blind and any("снова видит" in m["text"] for m in fn.tg_sent), "seen again")
        # a disk that refuses every write: the alarm still goes, the fault is counted
        real_open, faults0 = os.open, g.disk_faults

        def no_room(path, *a, **k):
            if str(path).startswith(var):
                raise OSError(28, "No space left on device")
            return real_open(path, *a, **k)
        os.open = no_room
        try:
            at(1800.0)
            clock[0] += 5
            g.cycle()
            n0 = len(fn.pushes)
            at(1625.0)
            clock[0] += STATE_S
            g.cycle()
        finally:
            os.open = real_open
        check(len(fn.pushes) == n0 + 1 and g.disk_faults > faults0, "a full disk stops no alarm")
        # Pushover down: the alarm waits in the outbox, then goes
        fn.down.add(PUSHOVER)
        at(1800.0)
        clock[0] += 5
        g.cycle()
        at(1620.0)
        clock[0] += 5
        g.cycle()
        check(any(m["to"] == "push" for m in g.outbox), "an alarm kept while Pushover is down")
        fn.down.discard(PUSHOVER)
        n0 = len(fn.pushes)
        clock[0] += 5
        g.cycle()
        check(len(fn.pushes) == n0 + 1 and not any(m["to"] == "push" for m in g.outbox), "sent once it is up")
        at(1800.0)
        clock[0] += 5
        g.cycle()
        check(not g.watch, "the danger over")
        # Telegram down: one try a pass, the alarm channel still served, the queue bounded
        fn.down.add(TG)
        tries0 = sum(1 for h, _m, _p in fn.log if h == TG)
        for k in range(OUTBOX_MAX + 5):
            g.say("m%d" % k)
        clock[0] += 5
        g.cycle()
        check(sum(1 for h, _m, _p in fn.log if h == TG) - tries0 == 2, "Telegram tried once for the outbox and once "
              "for its updates")
        check(len([m for m in g.outbox if m["to"] == "tg"]) == OUTBOX_MAX, "the queue bounded")
        fn.down.discard(TG)
        sent0 = len(fn.tg_sent)
        clock[0] += 5
        g.cycle()
        check(len(fn.tg_sent) - sent0 == TG_PER_PASS, "at most %d Telegram messages a pass" % TG_PER_PASS)
        for _k in range(30):
            clock[0] += 5
            g.cycle()
        check(not g.outbox, "the queue sent, five a pass, once Telegram is up")
        # the heartbeat at 19:00 UTC, once a day, quiet
        day0 = dt.datetime(2027, 1, 5, 18, 59, 0, tzinfo=dt.timezone.utc).timestamp()
        clock[0] = day0
        g.last_ok = clock[0]
        g.cycle()
        clock[0] = day0 + 120
        g.cycle()
        clock[0] = day0 + 600
        g.cycle()
        old = os.path.join(var, "journal", "2026-09-01.jsonl")
        open(old, "w").close()
        os.chmod(old, 0o600)
        g.next_tick = 0
        g.cycle()
        check(not os.path.exists(old), "a journal file older than %d days removed" % KEEP_DAYS)
        hb = [m for m in fn.tg_sent if m["text"].startswith("🌙 <b>Сторож на посту</b>")]
        check(len(hb) == 1 and hb[0]["disable_notification"] is True, "one quiet heartbeat: %d" % len(hb))
        # a key widened at a later check: refused
        fn.perms = dict(fn.perms, enableSpotAndMarginTrading=True)
        g.next_key = 0
        try:
            g.cycle()
            refused = False
        except KeyRefused:
            refused = True
        check(refused, "a key widened later is refused")
        # the record: 0600 files, no secret in any of them, no chat id
        jd = os.path.join(var, "journal")
        blob = b"".join(open(os.path.join(jd, f), "rb").read() for f in os.listdir(jd))
        blob += b"".join(open(os.path.join(var, f), "rb").read() for f in ("state.json", "prove.json", "memory.json"))
        check(all(v.encode() not in blob for v in vals.values()) and b"4242" not in blob, "no secret in the record")
        check(all(private_file_ok(os.path.join(jd, f), uid=uid) for f in os.listdir(jd))
              and all(private_file_ok(os.path.join(var, f), uid=uid) for f in ("state.json", "memory.json")),
              "journal, state and memory files 0600")
        check("WATCHDOG=1" in notes, "the watchdog notified")
        check(all(h in (FAPI, SAPI, PUSHOVER, TG, HC) for h, _m, _p in fn.log), "no other host")
        check(all(wellformed(m["text"]) for m in fn.tg_sent) and all(wellformed(m["text"]) for m in fn.tg_edits),
              "every message sent and every edit well formed")
        clean = os.path.join(root, "clean.log")
        open(clean, "w").write("G-KEY PASS - enableReading True\nat 1795000000 from 10.0.0.2\n")
        dirty = os.path.join(root, "dirty.log")
        open(dirty, "w").write("x %s y 4242 z 203.0.113.7 w 203.0.113.70\n" % vals["pushover-token"])
        check(mode_scan([clean], etc, uid, ["203.0.113.7"]) == 0, "scan: a clean file")
        check(scan_counts(open(dirty, "rb").read(), [("t", vals["pushover-token"]), ("c", "4242"),
                                                     ("a", "203.0.113.7")]) == {"t": 1, "c": 1, "a": 1},
              "scan: a token, the chat id and an address found, a longer address not")
        check(mode_scan([clean, dirty], etc, uid, ["203.0.113.7"]) == 4, "scan: a dirty file fails G-PRINT")
        # -- the third version (TZ-66): its pure functions ---------------------------------------------------------
        check([npos(0), npos(1), npos(3), npos(11), npos(22), ntrades(5)] ==
              ["позиций нет", "1 позиция", "3 позиции", "11 позиций", "22 позиции", "5 сделок"], "Russian counts")
        check([dur(59), dur(3600), dur(3660 * 5), dur(86400 * 2 + 3600 * 5)] == ["1 мин", "1 ч", "5 ч 5 мин", "2 д 5 ч"],
              "spans in words")

        def F(t, side, q, px, pnl=0.0, fee=0.1, ps="BOTH", oid=None, asset="USDT", sym="XMRUSDT"):
            F.n += 1
            return {"symbol": sym, "side": side, "positionSide": ps, "qty": str(q), "price": str(px), "realizedPnl": str(pnl),
                    "commission": str(fee), "commissionAsset": asset, "time": int(t * 1000), "id": F.n,
                    "orderId": oid or F.n}
        F.n = 0
        tr1, st1 = trips_of("XMRUSDT", [F(10, "BUY", 1, 100), F(20, "BUY", 1, 90), F(30, "SELL", 2, 110, 30.0)],
                            {"BOTH": 0.0})
        check(len(tr1) == 1 and tr1[0]["side"] == "LONG" and abs(tr1[0]["entry"] - 95.0) < 1e-9
              and tr1[0]["exit"] == 110.0 and tr1[0]["pnl"] == 30.0 and tr1[0]["adds"] == 1 and tr1[0]["adds_down"] == 1
              and abs(tr1[0]["fee"] - 0.3) < 1e-9 and tr1[0]["t0"] == 10 and tr1[0]["t1"] == 30 and st1 == {"BOTH": 0.0},
              "a long's round trip with an add in loss: %r" % tr1)
        tr7, _s = trips_of("XMRUSDT", [F(10, "BUY", 1, 100, oid=500), F(10.1, "BUY", 1, 99, oid=500),
                                       F(10.2, "BUY", 1, 98, oid=500), F(30, "SELL", 3, 110, 33.0)], {"BOTH": 0.0})
        check(len(tr7) == 1 and tr7[0]["adds"] == 0 and tr7[0]["adds_down"] == 0 and abs(tr7[0]["entry"] - 99.0) < 1e-9,
              "one order in three fills: one entry, no add: %r" % tr7)
        tr2, _s = trips_of("XMRUSDT", [F(10, "BUY", 2, 100), F(20, "SELL", 5, 110, 20.0, 0.5), F(30, "BUY", 3, 100, 30.0)],
                           {"BOTH": 0.0})
        check([(x["side"], x["pnl"], round(x["fee"], 9), x["entry"], x["exit"]) for x in tr2] ==
              [("LONG", 20.0, 0.3, 100.0, 110.0), ("SHORT", 30.0, 0.4, 110.0, 100.0)], "a flip split by quantity: %r" % tr2)
        tr3, st3 = trips_of("XMRUSDT", [F(10, "SELL", 1, 105, 5.0)], {"BOTH": 1.0})
        check(tr3 == [] and st3 == {"BOTH": 2.0}, "a trip begun before the fills is not a trip")
        tr4, _s = trips_of("XMRUSDT", [F(10, "BUY", 1, 100)], {"BOTH": 0.0})
        check(tr4 == [], "the closing fill not yet listed: no trip")
        tr5, _s = trips_of("XMRUSDT", [F(10, "BUY", 1, 100, ps="LONG"), F(11, "SELL", 2, 50, ps="SHORT"),
                                       F(20, "SELL", 1, 120, 20.0, ps="LONG"), F(21, "BUY", 2, 40, 20.0, ps="SHORT")],
                           {"LONG": 0.0, "SHORT": 0.0})
        check(sorted((x["side"], x["pnl"]) for x in tr5) == [("LONG", 20.0), ("SHORT", 20.0)], "hedge mode's two books")
        tr6, _s = trips_of("XMRUSDT", [F(10, "BUY", 1, 100, asset="BNB", fee=0.001),
                                       F(20, "SELL", 1, 101, 1.0, oid=777, fee=0.001, asset="BNB")], {"BOTH": 0.0},
                           {777}, {"BNB": 600.0})
        check(tr6[0]["liq"] and tr6[0]["approx"] and abs(tr6[0]["fee"] - 1.2) < 1e-9, "a fee in BNB converted, a liquidation")
        check(abs(funding_for({"sym": "XMRUSDT", "t0": 10, "t1": 30}, [
            {"symbol": "XMRUSDT", "incomeType": "FUNDING_FEE", "income": "-1.5", "time": 20000},
            {"symbol": "XMRUSDT", "incomeType": "FUNDING_FEE", "income": "-9", "time": 40000},
            {"symbol": "BTCUSDT", "incomeType": "FUNDING_FEE", "income": "-9", "time": 20000}]) + 1.5) < 1e-12,
              "funding inside the trip, of its symbol")
        lo, hi = wilson(5, 10)
        check(abs(lo - 23.659) < 0.01 and abs(hi - 76.341) < 0.01 and wilson(0, 0) is None
              and abs(wilson(2, 10)[0] - 5.668) < 0.01 and abs(wilson(2, 10)[1] - 50.984) < 0.01, "Wilson's interval")
        check(spark([1, 1, 1]) == "▁▅█" and len(spark(list(range(50)))) == 12 and spark([]) == "", "the line")
        mk = lambda net, **k: dict({"sym": "XMRUSDT", "side": "LONG", "t0": 0.0, "t1": 3600.0, "net": net, "pnl": net,
                                    "fee": 1.0, "funding": 0.0}, **k)
        rec = [mk(-100, adds_down=1, t1=36000.0) for _k in range(5)] + [mk(80, t1=3600.0) for _k in range(5)] + \
              [mk(-50, liq=True)]
        fs = facts_of(rec)
        check(fs[0].startswith("Ликвидаций: 1") and any(f.startswith("Доборы в минус: 5 сделок, итог −500") for f in fs)
              and any("в 10,0 раза дольше" in f for f in fs) and len(fs) == 3, "the facts: %r" % fs)
        rt = results_text(rec, 1.8e9)
        check(wellformed(rt) and "Успешных <b>45%</b> (5 из 11)" in rt and "<pre>" in rt and "мало для выводов" in rt
              and rt.count("<blockquote expandable>") == 2, "«Итоги»: %r" % rt[:200])
        check("Закрытых сделок пока нет" in results_text([], 1.8e9), "«Итоги» with no trade")
        ords = parse_orders([{"algoStatus": "NEW", "orderType": "STOP_MARKET", "symbol": "XMRUSDT", "side": "SELL",
                              "positionSide": "BOTH", "triggerPrice": "300"},
                             {"algoStatus": "NEW", "orderType": "TAKE_PROFIT_MARKET", "symbol": "XMRUSDT", "side": "SELL",
                              "positionSide": "BOTH", "triggerPrice": "400"},
                             {"algoStatus": "NEW", "orderType": "STOP_MARKET", "symbol": "XMRUSDT", "side": "BUY",
                              "positionSide": "BOTH", "triggerPrice": "380"}],
                            [{"type": "LIMIT", "reduceOnly": True, "symbol": "XMRUSDT", "side": "SELL", "price": "390",
                              "positionSide": "BOTH"}, {"type": "LIMIT", "reduceOnly": False, "symbol": "XMRUSDT",
                                                        "side": "SELL", "price": "350", "positionSide": "BOTH"}])
        px = {"symbol": "XMRUSDT", "side": "LONG", "mark": 331.4, "liq": 316.47}
        stp, tpp = order_view(ords, px)
        check(len(ords) == 4 and stp[1] == 300.0 and tpp[1] == 390.0, "the nearest stop and take-profit of the long")
        check("⚠️ за ликвидацией" in orders_line(stp, tpp, 316.47, "LONG") and "Стоп: <b>нет</b>" in
              orders_line(None, None, 316.47, "LONG"), "a stop beyond the liquidation flagged")
        adv = load_adv3(adv3_path())
        now_ms = int(1.8e12)
        fk = FakeNet("k", "s")
        fk.now = lambda: 1.8e9
        cs = candles_of(json.loads(fk.call(FAPI, "GET", "/fapi/v1/klines?symbol=XMRUSDT&interval=1d&limit=250")[1]),
                        now_ms)
        rs = rule_state(adv, cs, 1.8e9)
        check(len(cs) == 250 and rs is not None and rs[0] in (-1, 0, 1) and -4 <= rs[1] <= 4 and rs[2] == 1 and rs[3] > 0,
              "ADV-3's state by its own functions, the open candle left out: %r" % (rs,))
        check(rule_line((1, 3, 1), "SHORT") == "🧭 ADV-3: LONG (+3) — против правила · 1/5", "ADV-3's line")
        check(start_note({}, "c1", 1000.0, 2, True) == ("🛡 <b>Сторож обновлён</b> · версия 3 · 2 позиции · ключ только "
                                                         "чтение ✓", True)
              and start_note({"code": "c1", "stopped_at": utc(970.0), "at": utc(965.0)}, "c1", 1000.0, 2, True) is None
              and start_note({"code": "c1", "stopped_at": None, "at": utc(900.0)}, "c1", 1000.0, 1, True)[1] is True
              and start_note({"code": "c1", "stopped_at": None, "at": utc(100.0)}, "c1", 1000.0, 1, True)[1] is False,
              "the start's word: silent after a clean restart, quiet where the code changed, loud after 5 min blind")
        yp = dict(ps[0], wallet=3990.5, im=3990.5, be=1640.0, ps="BOTH", amt=-25.0)
        check(morning_text([yp], (5.0, 3.0, 1.5), False, 0) == "🛡 <b>Сторож активен</b> · 1 позиция · Всё под контролем ♻️"
              and "⚠️ YFI у ликвидации" in morning_text([dict(yp, liq=1640.0)], (5.0, 3.0, 1.5), False, 0)
              and morning_text([], DEFAULT_THRESHOLDS, False, 0).endswith("позиций нет · Всё под контролем ♻️")
              and "не видит" in morning_text([yp], DEFAULT_THRESHOLDS, True, 4), "the morning's line")
        many = [dict(yp, symbol="C%dUSDT" % k, key="C%dUSDT:SHORT" % k) for k in range(6)]
        dm = details_messages(many, {}, (5.0, 3.0, 1.5), 5.0, 1.8e9, limit=1500)
        check(len(dm) >= 2 and sum(m.count("<blockquote expandable>") for m in dm) == 6 and all(len(m) <= 1500 for m in dm)
              and dm[0].startswith("📋 <b>Детали</b>"), "«Детали» split into whole cards: %d messages" % len(dm))
        db = details_buttons([dict(yp, liq=1640.0)], {"YFIUSDT": 0.01}, 5.0)
        check(db[0][0]["copy_text"]["text"].isdigit() and db[-1][0]["callback_data"] == "det:r", "«Детали»' buttons")
        v3texts = dm + [results_text(rec, 1.8e9), new_card(yp, 0.01, (5.0, 3.0, 1.5), 1.8e9, (1, 3, 1), 4.0,
                                                           {"balance": 1e4, "free": 5e3}, stp, tpp, True)[0],
                        change_card(yp, "add", {"last_add_down": True}, 25, 30, 1646.5, 1630.0),
                        change_card(yp, "reduce", {"last_realized": 120.0}, 25, 20, 1646.5, 1646.5),
                        change_card(yp, "margin", {}, 25, 25, 1646.5, 1646.5, 1700.0, 3990.5),
                        close_card(SAMPLE_TRADE, (3, 2))[0], panel_text([yp], 1.8e9, DEFAULT_THRESHOLDS, False),
                        settings_card((4.0, 2.5, 1.5), 5.0, 7.0, True)] + [s[0] for s in samples3()]
        check(all(wellformed(x) and len(x) <= 4000 for x in v3texts), "the third version's texts well formed")
        # -- the third version: its flows -----------------------------------------------------------------------------
        var3, clock3 = os.path.join(root, "var3"), [1796361300.0]      # 2026-12-04 05:15 UTC, 09:15 in Batumi
        fn3 = FakeNet(vals["binance-key"], vals["binance-secret"])
        fn3.now = lambda: clock3[0]
        base = {"symbol": "XMRUSDT", "positionSide": "BOTH", "positionAmt": "55", "markPrice": "331.40",
                "liquidationPrice": "316.47", "notional": "18227", "isolatedWallet": "2883", "entryPrice": "366.36",
                "unRealizedProfit": "-1923", "positionInitialMargin": "2604", "breakEvenPrice": "366.8"}
        fn3.positions = [base]
        g3 = Guard(creds, net=fn3, now=lambda: clock3[0], var=var3, uid=uid, notify=lambda _m: None)
        g3.code = "v3" * 32

        def run3(k=1, dt_=5.0):
            for _k in range(k):
                clock3[0] += dt_
                g3.cycle()
        run3()
        check(g3.open_trades["XMRUSDT:LONG"]["adopted"] and g3.open_trades["XMRUSDT:LONG"]["t0"] is None
              and not any("🆕" in m["text"] for m in fn3.tg_sent), "the first start adopts the open position in silence")
        check(fn3.pins and fn3.pins[0][0] == "pinChatMessage" and any(m["text"].startswith("🛡 Сторож · 1 позиция")
                                                                       for m in fn3.tg_sent), "the panel made and pinned")
        n_tg = len(fn3.tg_sent)
        sol = {"symbol": "SOLUSDT", "positionSide": "BOTH", "positionAmt": "31", "markPrice": "200.01",
               "liquidationPrice": "152.6", "notional": "6200.31", "isolatedWallet": "1240.1", "entryPrice": "186.40",
               "unRealizedProfit": "421.91", "positionInitialMargin": "1240.06", "breakEvenPrice": "186.5"}
        fn3.positions = [base, sol]
        t_open = clock3[0] + 5
        fn3.fills.append(F(t_open - 2, "BUY", 31, 186.40, 0.0, 2.9, sym="SOLUSDT"))
        run3()
        newc = [m for m in fn3.tg_sent[n_tg:] if m["text"].startswith("🆕")]
        check(len(newc) == 1 and "SOL · LONG ×5" in newc[0]["text"] and newc[0]["disable_notification"] is False
              and isinstance(g3.open_trades["SOLUSDT:LONG"]["card"], int)
              and not g3.open_trades["SOLUSDT:LONG"]["adopted"], "a new position told with its card")
        fn3.algo = [{"algoStatus": "NEW", "orderType": "STOP_MARKET", "symbol": "SOLUSDT", "side": "SELL",
                     "positionSide": "BOTH", "triggerPrice": "178"}]
        e0 = len(fn3.tg_edits)
        run3(13)
        check(g3.open_trades["SOLUSDT:LONG"]["stop"] is True and any("🛑 Стоп 178,00" in x["text"]
                                                                       for x in fn3.tg_edits[e0:]),
              "its stop read and shown on its live card")
        n_tg = len(fn3.tg_sent)
        fn3.positions = [base, dict(sol, positionAmt="41", notional="8200", entryPrice="190.0", markPrice="195.0")]
        fn3.fills.append(F(clock3[0] + 3, "BUY", 10, 195.0, 0.0, 1.0, sym="SOLUSDT"))
        run3()
        fn3.positions = [dict(base, isolatedWallet="3383", liquidationPrice="307.4"),
                         dict(sol, positionAmt="41", notional="8200", entryPrice="190.0", markPrice="195.0")]
        run3()
        quiet = [m for m in fn3.tg_sent[n_tg:] if m["disable_notification"]]
        check(any("Добор SOL" in m["text"] for m in quiet) and any("ликвидация отодвинута" in m["text"] for m in quiet)
              and not any("Маржа XMR" in m["text"] for m in quiet)
              and g3.open_trades["SOLUSDT:LONG"]["adds"] == 1 and g3.open_trades["XMRUSDT:LONG"]["margin_adds"] == 1,
              "an add told quietly; margin added to a watched position told once, by its watch")
        n_tg = len(fn3.tg_sent)
        fn3.positions = [dict(base, isolatedWallet="3383", liquidationPrice="307.4")]
        t_close = clock3[0] + 2
        run3()
        check("SOLUSDT:LONG" in g3.open_trades and not g3.settling, "absent from one read: not yet closed")
        run3()
        check(g3.settling and g3.settling[0]["key"] == "SOLUSDT:LONG", "closed after two reads without it")
        run3(3)
        check(g3.settling and g3.settling[0]["tries"] >= 1, "the closing fill not yet listed: read again")
        fn3.fills.append(F(t_close, "SELL", 41, 210.0, 820.0, 4.2, sym="SOLUSDT"))
        fn3.incomes.append({"symbol": "SOLUSDT", "incomeType": "FUNDING_FEE", "income": "-3.25", "asset": "USDT",
                            "time": int((t_close - 1) * 1000), "tranId": 1})
        run3(8, 10.0)
        rows = [json.loads(x) for x in open(os.path.join(var3, "trades.jsonl"), encoding="utf-8")]
        closed = [m for m in fn3.tg_sent[n_tg:] if "SOL · LONG" in m["text"] and "закрыта" in m["text"]]
        check(len(rows) == 1 and abs(rows[0]["net"] - (820.0 - 8.1 + -3.25)) < 1e-6 and rows[0]["stop"] is True
              and rows[0]["adds"] == 1 and rows[0]["src"] == "live" and not g3.settling, "the trade settled: %r" % rows)
        check(len(closed) == 1 and closed[0].get("message_effect_id") == EFFECT_WIN and "✅" in closed[0]["text"],
              "its card, with the effect on a gain")
        fn3.effect_refused = True
        fn3.positions = [dict(base, isolatedWallet="3383", liquidationPrice="307.4"), sol]
        run3()
        fn3.fills.append(F(clock3[0] - 1, "BUY", 31, 186.40, 0.0, 2.9, sym="SOLUSDT"))
        fn3.positions = [dict(base, isolatedWallet="3383", liquidationPrice="307.4")]
        run3(2)
        fn3.fills.append(F(clock3[0], "SELL", 31, 200.0, 421.0, 2.9, sym="SOLUSDT"))
        run3(8, 10.0)
        check(g3.effects_ok is False and sum("закрыта" in m["text"] for m in fn3.tg_sent) == 2,
              "an effect refused: the card sent without it, no effect after")
        check(plain_buttons([[{"text": "a", "copy_text": {"text": "1"}, "style": "success"}],
                             [{"text": "b", "callback_data": "x", "style": "primary"}]]) ==
              [[{"text": "b", "callback_data": "x"}]] and plain_buttons([[{"text": "a", "copy_text": {"text": "1"}}]])
              is None, "the second version's buttons, for a Telegram that refuses the new kinds")
        real_b = fn3.call

        def no_style(host, method, path, body=None, headers=()):
            if host == TG and path.endswith("/sendMessage") and b'"style"' in (body or b""):
                return 400, b'{"ok":false,"description":"Bad Request: can\'t parse inline keyboard button"}'
            return real_b(host, method, path, body, headers)
        fn3.call = no_style
        g3.say("тревога", buttons=[[{"text": "📋 1", "copy_text": {"text": "1"}, "style": "success"}],
                                   [{"text": "✋", "callback_data": "eng:X:LONG", "style": "primary"}]])
        n_tg = len(fn3.tg_sent)
        g3.flush()
        fn3.call = real_b
        check(len(fn3.tg_sent) == n_tg + 1 and fn3.tg_sent[-1]["reply_markup"]["inline_keyboard"] ==
              [[{"text": "✋", "callback_data": "eng:X:LONG"}]], "an alarm's card goes with plain buttons where colours fail")
        # «Детали», «Итоги», their refresh, from his chat alone
        n_tg, e0 = len(fn3.tg_sent), len(fn3.tg_edits)
        fn3.updates = [{"update_id": 900, "message": {"text": "Детали", "chat": {"id": 4242, "type": "private"}}},
                       {"update_id": 901, "message": {"text": "Итоги", "chat": {"id": 4242, "type": "private"}}}]
        run3()
        det = [m for m in fn3.tg_sent[n_tg:] if m["text"].startswith("📋 <b>Детали</b>")]
        res = [m for m in fn3.tg_sent[n_tg:] if m["text"].startswith("📊 <b>Итоги</b>")]
        check(len(det) == 1 and "XMR · LONG ×7" in det[0]["text"] and "<blockquote expandable>" in det[0]["text"]
              and det[0]["reply_markup"]["inline_keyboard"][-1][0]["callback_data"] == "det:r" and g3.details_ids,
              "«Детали»: the head, a card, the buttons")
        check(len(res) == 1 and "2 сделки" in res[0]["text"] and res[0]["reply_markup"]["inline_keyboard"][0][0][
            "callback_data"] == "res:r", "«Итоги» from the record")
        fn3.updates = [{"update_id": 902, "callback_query": {"id": "d1", "from": {"id": 4242}, "data": "det:r",
                                                             "message": {"chat": {"id": 4242}, "message_id": 5}}},
                       {"update_id": 903, "callback_query": {"id": "d2", "from": {"id": 4242}, "data": "res:r",
                                                             "message": {"chat": {"id": 4242}, "message_id": 77}}}]
        run3()
        check(any(x["message_id"] == g3.details_ids[0] and "Детали" in x["text"] for x in fn3.tg_edits[e0:])
              and any(x["message_id"] == 77 and "Итоги" in x["text"] for x in fn3.tg_edits[e0:])
              and len([a for a in fn3.tg_answers if a["text"] == "🔄 Обновлено"]) == 2, "both refreshed in place")
        # the history: three months of fills, funding and liquidations, written once
        past = clock3[0] - 40 * 86400
        fn3.fills += [F(past, "SELL", 2, 50.0, 0.0, 0.1, sym="LINKUSDT", oid=500),
                      F(past + 7200, "BUY", 2, 45.0, 10.0, 0.1, sym="LINKUSDT", oid=501)]
        fn3.incomes += [{"symbol": "LINKUSDT", "incomeType": "REALIZED_PNL", "income": "10", "asset": "USDT",
                         "time": int((past + 7200) * 1000), "tranId": 7}]
        fn3.incomes += [{"symbol": "SOLUSDT", "incomeType": "REALIZED_PNL", "income": "820", "asset": "USDT",
                         "time": int(t_close * 1000), "tranId": 8}]
        fn3.force.append({"orderId": 501, "symbol": "LINKUSDT", "time": int((past + 7200) * 1000)})
        g3.history_done, g3.hist_job = None, None
        for _k in range(80):
            run3(1, 10.0)
            if g3.history_done:
                break
        hist = [json.loads(x) for x in open(os.path.join(var3, "trades.jsonl"), encoding="utf-8")
                if json.loads(x).get("src") == "history"]
        check(g3.history_done and any(h["sym"] == "LINKUSDT" and h["side"] == "SHORT" and h["liq"] and h["rule"] in
                                      (-1, 0, 1) for h in hist), "the history read once: %r" % hist)
        rows3 = [json.loads(x) for x in open(os.path.join(var3, "trades.jsonl"), encoding="utf-8")]
        check(sum(1 for r in rows3 if r["sym"] == "SOLUSDT") == 2 and not any(h["sym"] == "SOLUSDT" for h in hist),
              "the history writes no trade the record holds already")
        # the morning at 10:00 in Batumi, once
        n_tg = len(fn3.tg_sent)
        clock3[0] = 1796364000.0 - 10          # 05:59:50 UTC, 09:59:50 in Batumi
        run3(1, 5.0)
        check(not any("Сторож активен" in m["text"] for m in fn3.tg_sent[n_tg:]), "not before 10:00")
        run3(4, 5.0)
        run3(4, 5.0)
        mor = [m for m in fn3.tg_sent[n_tg:] if "Сторож активен" in m["text"]]
        check(len(mor) == 1 and mor[0]["disable_notification"] is True and mor[0]["text"] ==
              "🛡 <b>Сторож активен</b> · 1 позиция · Всё под контролем ♻️", "10:00: «Сторож активен», once, quiet")
        g3.save_state()
        st3 = json.load(open(os.path.join(var3, "state.json")))
        check(st3["version"] == 3 and st3["adv3"] is True and st3["morning_day"] and st3["panel_id"] and st3["history_done"]
              and st3["trades_open"] == 1 and st3["effects_ok"] is False, "the third version's state kept")
        # the panel edited at most a minute apart; gone in Telegram, turned off
        e0 = len(fn3.tg_edits)
        g3.panel_t = clock3[0]
        run3(2, 5.0)
        check(len([x for x in fn3.tg_edits[e0:] if x["message_id"] == g3.panel_id]) == 0, "no edit within a minute")
        run3(1, 60.0)
        check(len([x for x in fn3.tg_edits[e0:] if x["message_id"] == g3.panel_id]) == 1, "an edit after it")
        real3 = fn3.call

        def gone(host, method, path, body=None, headers=()):
            if host == TG and path.endswith("/editMessageText"):
                return 400, b'{"ok":false,"description":"Bad Request: message to edit not found"}'
            return real3(host, method, path, body, headers)
        fn3.call = gone
        fn3.positions = [dict(base, markPrice="333.0")]
        run3(1, 61.0)
        fn3.call = real3
        check(g3.panel_on is False and g3.panel_id is None, "a panel deleted in Telegram turns the panel off")
        # the prove watches the positions while the Boss answers (map section 7 item 198)
        fn.perms, fn.down = FakeNet("k", "s").perms, set()
        fn.positions = [dict(raw[0], liquidationPrice="1630.0")]
        p0 = len(fn.pushes)
        check(mode_prove(fn, etc, var, uid, lambda: clock[0], ack_later, code="c" * 64) == 0
              and any("до ликвидации" in x["title"] and x["priority"] == "2" for x in fn.pushes[p0:]),
              "the prove's waits call a stage of the positions it reads")
        fn.positions = raw
    finally:
        shutil.rmtree(root, ignore_errors=True)
    check(not os.path.exists(root), "the self-test's tree removed")
    out("SELFTEST PASS: %d checks" % n[0])
    return 0


def main(argv):
    modes = {"secrets": mode_secrets, "find-chat": mode_find_chat, "prove": mode_prove, "serve": mode_serve,
             "status": mode_status, "selftest": mode_selftest}
    if len(argv) >= 3 and argv[1] == "scan":
        assert os.geteuid() == 0, "BLOCKED: scan runs as root"
        return mode_scan(argv[2:])
    if len(argv) != 2 or argv[1] not in modes:
        out("usage: liq-guard.py " + "|".join(modes) + "|scan FILE...")
        return 1
    if argv[1] != "selftest":
        assert os.geteuid() == 0, "BLOCKED: %s runs as root" % argv[1]
    return modes[argv[1]]()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

## Appendix B — B-DEPLOY, byte for byte

### `b-deploy.sh`

```bash file=b-deploy.sh
#!/bin/bash
# TZ-66 B-DEPLOY - the liquidation guard's third version on the capture host, one sequence, each step gated on the
# one before it: the host and its memory; the second version installed at TZ-55's bytes; the third and ADV-3's frozen
# file staged byte for byte and the second's bytes kept beside them; the second stopped - and G-PROVE of the third from
# its staged copy, which reads the positions and calls their stages itself while the Boss answers (map section 7 item
# 198); on a FAIL there, the second started again as it was. On PASS the third installed beside ADV-3's file and
# restarted, G-UNIT and, 15 minutes on, G-LIVE; on a FAIL after the install, the second installed again and restarted.
# The unit file is the second version's and is not touched. Started by the Executor or by the Boss with the same line,
# under systemd-run, so that no dropped connection ends it (TZ-66 section 3, step 9). Its log is
# /root/tz66-work/logs/60-deploy.log. The guard is never left stopped by this script.
exec >>/root/tz66-work/logs/60-deploy.log 2>&1
export LC_ALL=C TZ=UTC
set -u
W=/root/tz66-work
SVC=/root/liq-guard-svc
VAR=/var/lib/liq-guard
PY=/root/tz04a-env/venv/bin/python
UNIT=liq-guard.service
OLD="6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a  liq-guard.py
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  liq-guard.service"
NEW="2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a  liq-guard.py
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  liq-guard.service
81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1  adv3.py"
MEM_FLOOR=100663296        # the unit's MemoryMax, 96 MiB: the most it may hold (TZ-66 section 6)
PHASE=first                # first: the second version installed; second: the third installed

say() { printf '%s B-DEPLOY %s\n' "$(date -u +%FT%T.%3NZ)" "$*"; }
prop() { systemctl show "$UNIT" -p "$1" --value; }
props() { systemctl show "$UNIT" -p ActiveState -p SubState -p Result -p ExecMainStatus -p NRestarts -p MainPID \
          -p UnitFileState -p WatchdogUSec -p MemoryCurrent -p MemoryPeak | tr '\n' ' '; echo; }
grd() { "$PY" -B "$SVC/liq-guard.py" "$@"; }
state() { /usr/bin/python3 -I -B -c 'import json, sys; print(json.load(open(sys.argv[1])).get(sys.argv[2]))' \
          "$VAR/state.json" "$1"; }
sums() { (cd "$1" && printf '%s\n' "$2" | sha256sum -c -); }
first_back() {
    if [ "$PHASE" = second ]; then
        install -m 0600 -o root -g root "$W/first/liq-guard.py" "$SVC/liq-guard.py" &&
        rm -f "$SVC/adv3.py" && sums "$SVC" "$OLD"
        say "the second version installed again, ADV-3's file removed, exit=$?"
    fi
    systemctl restart "$UNIT"
    say "the second version restarted, exit=$?; read in 30 s"
    sleep 30
    say "the second version: $(props)"
}
fail() {
    say "FAIL at $1"
    first_back
    say "END exit=1"
    exit 1
}

say "BEGIN pid $$"
H1=$(find /var/lib/btc-recorder -mindepth 1 -maxdepth 3 -name manifest.json -print -quit)
H2=$(df -B1 --output=source,size /var/lib/btc-recorder | tail -n 1 | tr -s ' ')
H3=$(grep -c e3975b5da44c5328adf3bf3914634cd878842c73 /var/lib/btc-recorder/runtime.jsonl)
say "host: a manifest ${H1:+found}; $H2; runtime.jsonl names e3975b5 $H3 times"
if ! { [ -n "$H1" ] && [ "$H2" = "/dev/vda2 31612203008" ] && [ "${H3:-0}" -ge 1 ]; }; then
    say "FAIL at the host: not the capture host"; say "END exit=1"; exit 1
fi

# -- 1. what is installed: the third already - G-LIVE alone; the second - the whole sequence; anything else - nothing --
if sums "$SVC" "$NEW" >/dev/null 2>&1 && [ "$(prop ActiveState)" = active ]; then
    say "the third version is installed and active already: $(props)"
    PHASE=second
else
    if ! sums "$SVC" "$OLD"; then
        say "FAIL at the install: the installed guard is neither version - nothing changed"; say "END exit=1"; exit 1
    fi
    cmp "$SVC/liq-guard.service" "/etc/systemd/system/$UNIT" || {
        say "FAIL at the install: the unit file differs from its copy - nothing changed"; say "END exit=1"; exit 1; }
    say "the second version installed: $(props)"

    # -- 2. memory, read up to five times a minute apart (map section 7 item 137) ---------------------------------------
    for i in 1 2 3 4 5; do
        avail=$(awk '/^MemAvailable:/ {print $2 * 1024}' /proc/meminfo)
        say "MemAvailable read $i: $avail bytes, the floor $MEM_FLOOR"
        [ "$avail" -ge "$MEM_FLOOR" ] && break
        [ "$i" = 5 ] && { say "FAIL at memory: under the floor at five reads - nothing changed"; say "END exit=1"; exit 1; }
        sleep 60
    done

    # -- 3. the third and ADV-3's file staged byte for byte; the second's bytes kept beside them --------------------------
    install -d -m 0700 -o root -g root "$W/inst" "$W/first" || fail "install: the staged copies"
    install -m 0600 "$W/stage/guard/liq-guard.py" "$W/inst/liq-guard.py" || fail "install: the staged guard"
    install -m 0600 "$W/stage/deploy/systemd/liq-guard.service" "$W/inst/liq-guard.service" || fail "install: staged unit"
    install -m 0600 "$W/stage/advisor/adv3.py" "$W/inst/adv3.py" || fail "install: ADV-3's file staged"
    sums "$W/inst" "$NEW" || fail "install: the staged bytes"
    install -m 0600 "$SVC/liq-guard.py" "$W/first/liq-guard.py" || fail "install: the second's guard kept"
    install -m 0600 "$SVC/liq-guard.service" "$W/first/liq-guard.service" || fail "install: the second's unit kept"
    sums "$W/first" "$OLD" || fail "install: the second's bytes kept"

    # -- 4. G-PROVE, once for this code, the first stopped while it runs: one poller of the bot at a time -------------------
    if /usr/bin/python3 -I -B - "$W/inst/liq-guard.py" "$VAR/prove.json" <<'EOF'
import hashlib, json, os, sys
code = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
rec = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
sys.exit(0 if rec.get("code_sha256") == code and rec.get("pass") is True else 1)
EOF
    then
        say "G-PROVE read PASS for this code already: not run again"
    else
        systemctl stop "$UNIT"
        say "the second version stopped, exit=$?: the prove watches the positions until the third starts: $(props)"
        say "G-PROVE: the Boss answers twice in Telegram and acknowledges the test alarm, each within 15 minutes"
        "$PY" -B "$W/inst/liq-guard.py" prove || fail "G-PROVE"
    fi

    # -- 5. the third installed beside ADV-3's file; the unit file is the second's, untouched ----------------------------
    PHASE=second
    install -m 0600 -o root -g root "$W/inst/adv3.py" "$SVC/adv3.py" || fail "install: ADV-3's file"
    install -m 0600 -o root -g root "$W/inst/liq-guard.py" "$SVC/liq-guard.py" || fail "install: the guard"
    sums "$SVC" "$NEW" || fail "install: the installed bytes"
    cmp "$SVC/liq-guard.service" "/etc/systemd/system/$UNIT" || fail "install: the unit file"
    [ -e "$VAR/service.log" ] && chmod 0600 "$VAR/service.log"
    ls -la "$SVC" "/etc/systemd/system/$UNIT" "$VAR/service.log"
    say "installed: $(props)"
    [ "$(prop LoadState)" = loaded ] && [ "$(prop UnitFileState)" = enabled ] || fail "install: the unit's state"

    # -- 6. G-UNIT ------------------------------------------------------------------------------------------------------
    systemctl restart "$UNIT" || fail "G-UNIT: restart"
    say "restarted; read in 60 s"
    sleep 60
    say "G-UNIT read: $(props)"
    grd status
    [ "$(prop ActiveState)" = active ] && [ "$(prop SubState)" = running ] && [ "$(prop NRestarts)" = 0 ] &&
        [ "$(prop UnitFileState)" = enabled ] && [ "$(prop WatchdogUSec)" = 5min ] || fail "G-UNIT: systemd's reads"
    [ "$(state key_ok)" = True ] && [ "$(state blind)" = False ] && [ "$(state polls_ok)" -ge 1 ] &&
        [ "$(state version)" = 3 ] && [ "$(state adv3)" = True ] || fail "G-UNIT: the guard's own state"
    tail -n 5 "$VAR/service.log" | grep -q '^SERVE start: key True, positions read ' || fail "G-UNIT: the start line"
    [ "$(stat -c %a "$VAR/service.log")" = 600 ] || fail "G-UNIT: service.log not 0600"
    say "G-UNIT PASS"
fi

# -- 7. G-LIVE, 15 minutes after the start ------------------------------------------------------------------------------
PID=$(prop MainPID)
T0=$(date -d "$(prop ActiveEnterTimestamp)" +%s)
WAIT=$(( T0 + 900 - $(date +%s) ))
[ "$WAIT" -gt 0 ] && { say "G-LIVE read in $WAIT s"; sleep "$WAIT"; }
say "G-LIVE read: $(props)"
grd status
[ "$(prop ActiveState)" = active ] && [ "$(prop NRestarts)" = 0 ] && [ "$(prop MainPID)" = "$PID" ] ||
    fail "G-LIVE: systemd's reads"
[ "$(state key_ok)" = True ] && [ "$(state blind)" = False ] && [ "$(state polls_ok)" -ge 150 ] &&
    [ "$(state disk_faults)" = 0 ] && [ "$(state version)" = 3 ] || fail "G-LIVE: the guard's own state"
say "G-LIVE PASS"
say "END exit=0"
exit 0
```
