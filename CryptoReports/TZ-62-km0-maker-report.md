# TZ-62 report — KM0, the maker's side of the favourite on Kalshi: **EARN**

**Specification:** `CryptoTZ/TZ-62-km0-maker.md`. **Executor model:** Claude Opus 5.5 — the session's
`session_context.model` and `last_served_model` both `claude-opus-5-5`, read at the start (`logs/00-model.log`), the
model the TZ names. **Run:** 2026-11-29, 18:40 to about 20:00 UTC, on the capture host. Every figure below is quoted
from a log line the instrument or a command printed; every log is kept in `/root/btc-forensics/` as
`tz62-work--logs--<name>` (§9 below).

**The reading.** On Kalshi's binary markets closing 2026-11-22 to 2026-11-28, 5,000 members drawn by K0's rule under
the salt `TZ-62-KM0` (9,222 draws considered). Counted on the maker's side, the mean money is **`+0.0272`** a contract
(`0.027221576174`), with the maker's fee `0`. The log capitals are **EARN `23.534141`** and **NO EARN `-41.282734`**,
against `ln 400 = 5.991465`: **EARN.** By §1's decisions, fixed before any label of the set was read, an EARN opens the
maker's live step on Kalshi as a TZ of its own. That step rests bids for the favourite at the minimum size with a fixed
loss limit, on `quadratic` series, held to settlement, with K2's rule and reading unchanged. This report opens nothing
itself.

---

## 0. Fingerprint

`I0 fingerprint` (`logs/02-fingerprint.log`), run against the primary checkout at `origin/main`
`c0f792fffac1cfc59c05a32f78161da9f80ce151`:

```
FINGERPRINT PASS: revision 2026-11-29-g; anchors 6 of 6, 4 re-derived; rows 80: frozen 77 of 77 equal, tracked 2, reported 1
```

**Revision string read:** `2026-11-29-g`. **Anchors**, as the map states them and as the TZ requires them:

| anchor | map §0 | required | re-derived |
|---|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` | — |
| `A2` — collector | `6c5089330629` | `6c5089330629` | `research/twap-divergence.py` sha256[:12] `6c5089330629` equal |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | the same | — |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc` | `BTC-EXECUTOR-INSTRUCTIONS.md` sha256[:12] `6ac6e10aeabc` equal |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd` | `research/recorder/recorder.py` sha256[:12] `0f6c90451cbd` equal |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3` | `research/pfair.py` sha256[:12] `729f0bcdbee3` equal |

**Every row of the map's §0 table**, read at authoring time. Lines, bytes and SHA-256 are as `fingerprint` printed
them; for each `frozen` row it asserted equality with the map:

| path | lines | bytes | SHA-256 | state | vs map |
|---|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,199 | 281,949 | `20a276b6d397a8897bf8a9f94d7b212e74cc2ec1f57f3ee472e5559a83ad6064` | reported | — |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11,255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | frozen | equal |
| `research/twap-divergence.py` | 1,135 | 50,928 | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` | frozen | equal |
| `research/selftest-twap-divergence.py` | 376 | 16,736 | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` | frozen | equal |
| `research/tz02-distribution.py` | 334 | 14,511 | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` | tracked | — |
| `research/pfair.py` | 441 | 19,357 | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` | frozen | equal |
| `research/selftest-pfair.py` | 619 | 32,559 | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` | frozen | equal |
| `research/tz06-calibration.py` | 577 | 27,138 | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` | frozen | equal |
| `research/tz07a-variance-time.py` | 623 | 28,414 | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` | frozen | equal |
| `research/tz07b-settlement-dispersion.py` | 515 | 24,926 | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` | frozen | equal |
| `research/tz08a-out-of-sample.py` | 745 | 38,822 | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` | frozen | equal |
| `research/tz09-disk-inventory.py` | 894 | 41,004 | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` | frozen | equal |
| `research/tz10b-sigma-or-link.py` | 1,224 | 61,018 | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` | frozen | equal |
| `research/tz11a-student-link.py` | 1,231 | 64,732 | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` | frozen | equal |
| `research/tz12-sized-gate.py` | 1,157 | 61,637 | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` | frozen | equal |
| `research/tz13-sized-gate-test3.py` | 1,074 | 53,901 | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` | frozen | equal |
| `research/tz14-quote-inventory.py` | 2,124 | 109,972 | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` | frozen | equal |
| `research/tz15-phase2-gate.py` | 1,517 | 73,799 | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` | frozen | equal |
| `research/tz16a-phase2-decisive-gate.py` | 2,198 | 111,192 | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` | frozen | equal |
| `research/tz17-settlement-chain.py` | 1,102 | 38,622 | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` | frozen | equal |
| `research/tz18a-chainbook-capture.py` | 1,683 | 69,517 | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` | frozen | equal |
| `research/tz20-capture-under-systemd.py` | 771 | 36,528 | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` | frozen | equal |
| `research/tz21-recorder-memory.py` | 1,284 | 59,009 | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` | frozen | equal |
| `research/tz23-maker-m0.py` | 1,184 | 54,885 | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` | frozen | equal |
| `research/tz24-nesting-b2.py` | 1,535 | 76,142 | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` | frozen | equal |
| `research/tz26-nesting-b3-capture.py` | 2,492 | 118,466 | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` | frozen | equal |
| `research/tz27-pairbook-archive.py` | 2,078 | 106,284 | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` | frozen | equal |
| `research/tz28-pairbook-archive-timer.py` | 1,438 | 74,576 | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` | frozen | equal |
| `research/tz29-maker-m0-second-look.py` | 1,225 | 68,959 | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` | frozen | equal |
| `research/tz30-nesting-b3-measure.py` | 2,518 | 131,119 | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` | frozen | equal |
| `research/tz31-who-earns.py` | 1,523 | 84,775 | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` | frozen | equal |
| `research/tz32-our-quoting.py` | 2,576 | 138,209 | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` | frozen | equal |
| `research/tz33-reward-book-capture.py` | 3,542 | 175,160 | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` | frozen | equal |
| `research/tz34-rewardbook-archive-timer.py` | 1,791 | 99,388 | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` | frozen | equal |
| `research/tz35-advisor-deploy.py` | 802 | 42,049 | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` | frozen | equal |
| `research/tz36-advisor-trust.py` | 582 | 32,925 | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` | frozen | equal |
| `research/tz37-capital-allocation.py` | 808 | 51,269 | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` | frozen | equal |
| `research/tz38-adv3-pit-validation.py` | 1,782 | 90,181 | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` | frozen | equal |
| `research/tz39-advisor-checks.py` | 1,139 | 73,892 | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` | frozen | equal |
| `research/tz40-advisor-strong.py` | 1,436 | 95,474 | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` | frozen | equal |
| `research/tz42-advisor-registry.py` | 2,088 | 134,077 | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` | frozen | equal |
| `research/tz43-l0-our-quote.py` | 3,056 | 152,905 | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` | frozen | equal |
| `research/tz44-l0-inputs-release.py` | 1,616 | 90,703 | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` | frozen | equal |
| `research/tz45-l0-rule-w.py` | 4,299 | 233,655 | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` | frozen | equal |
| `research/tz46-capture-room.py` | 1,644 | 88,254 | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` | frozen | equal |
| `research/tz49-live-host.py` | 2,127 | 113,254 | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` | frozen | equal |
| `research/tz53-l1-account.py` | 3,324 | 188,378 | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` | frozen | equal |
| `research/tz54-liq-guard.py` | 3,323 | 188,349 | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` | frozen | equal |
| `research/tz55-liq-guard-v2.py` | 3,323 | 188,383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | frozen | equal |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` | frozen | equal |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` | frozen | equal |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` | frozen | equal |
| `research/tz59-k2-unit.py` | 537 | 25,600 | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` | frozen | equal |
| `docs/l1-sign.html` | 218 | 11,846 | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` | frozen | equal |
| `research/recorder/recorder.py` | 651 | 27,821 | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` | frozen | equal |
| `research/recorder/config.py` | 112 | 4,773 | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` | frozen | equal |
| `research/recorder/manifest.py` | 254 | 10,002 | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` | frozen | equal |
| `research/recorder/analyze.py` | 813 | 34,705 | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` | frozen | equal |
| `research/recorder/probe.py` | 227 | 9,324 | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` | frozen | equal |
| `research/recorder/selftest.py` | 573 | 30,591 | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` | frozen | equal |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` | frozen | equal |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` | frozen | equal |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` | frozen | equal |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` | frozen | equal |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` | frozen | equal |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` | frozen | equal |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` | frozen | equal |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` | frozen | equal |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` | frozen | equal |
| `deploy/systemd/l1-bot.service` | 29 | 1,014 | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` | frozen | equal |
| `engine/l1-bot.py` | 3,656 | 188,968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` | frozen | equal |
| `deploy/systemd/liq-guard.service` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | frozen | equal |
| `guard/liq-guard.py` | 2,772 | 148,628 | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` | frozen | equal |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen | equal |
| `engine/k2-bot.py` | 2,777 | 143,294 | `128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c` | frozen | equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen | equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen | equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen | equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen | equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked | — |

**The staged instrument** (§0.1's script, `logs/01-stage.log`, `exit=0`):

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz62-km0-maker.py` | 895 | 50,054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

**§0.0:** `mkdir /root/tz62-work /root/tz62-work/logs` printed `exit=0`.

**§0.3 host gate** (`logs/03-host-gate.log`, 18:41:20 UTC, epoch `1795977680`):

| gate | read | result |
|---|---|---|
| H1 | `find` printed one path, `/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json` | PASS |
| H2 | `df`: source `/dev/vda2`, size `31612203008`; `grep -c e3975b5…` `5` | PASS |
| H3 | interpreter `3.12.3` | PASS |
| H4 | `gh auth status` logins `1` | PASS |
| memory | `MemAvailable` `209532 kB` = `214,560,768` bytes ≥ `157,499,106` | PASS |
| disk | `avail` `9,121,525,760` bytes ≥ `8,200,000,000` | PASS |

**Printed, no threshold:**

- `nproc` `1`. `MemTotal` `978640 kB`; `SwapTotal` `3174396 kB`, `SwapFree` `2481844 kB`. Booted `2026-08-02 07:24:32`.
- **Units:** the recorder `MainPID` `3525462`, the reward book `3525511`, the advisor `3525469` and the liquidation guard
  `3525503` — each `active`, `enabled`, `NRestarts` `0`. The reward book's archive service is `inactive` (`static`) and
  its timer `active`.
- `telemetry-watch.service`: `disabled`, `exit=1`.
- **Stores:** the reward book `662,285,450` bytes, of which its stream files are `167,002,167`. The forensic store is
  `749,622,809` bytes in `3,101` files.
- **The margin:** `9,121,525,760 + 167,002,167 − 7,300,000,000 − 445,535,636 = 1,542,992,291`.
- **Worktrees:** `/root/btc-5m-twap` at `c0f792f [main]` and `/root/btc-recorder-svc` at `e3975b5` (detached).

**§0.5:** `NUMBER PASS - 2 of 2` (`logs/05-number.log`). `origin/main` `c0f792f…` holds 145 paths under `CryptoTZ/` and
`CryptoReports/`; of the number `TZ-62-`, only `['CryptoTZ/TZ-62-km0-maker.md']` and `[]`. The refs read
(`logs/05-refs.log`) found 289 lines: `HEAD` 1, `refs/heads` 35, `refs/pull` 57, `refs/tags` 196. Against map §1's
read, 288 lines, the differences were:

- `HEAD` and `refs/heads/main` at `c0f792fffac1cfc59c05a32f78161da9f80ce151`. That commit is this TZ's upload, above
  `d395709`, which is where revision `2026-11-29-g` was committed.
- One new tag, `rewardbook-streams-1795969820`.

There was no `refs/heads/tz-62-km0-maker` and no `refs/tags/tz-62-km0-inputs`, and `main` carries revision
`2026-11-29-g`: **no BLOCK.**

## 1. Input

**Nothing was re-collected that any earlier TZ collected. The seven days were read once, by `frame` and `draw`.**

| input | source | size | SHA-256 | read by |
|---|---|---|---|---|
| `CryptoTZ/TZ-62-km0-maker.md` | primary checkout at `c0f792f` | 1,730 lines | — | §0.1's script |
| `research/tz56-k0-favourite.py` | primary checkout, then the worktree | 116,543 bytes | `7241a14a…335db` | §0.1, `load_k0` |
| `tz56a-raw-frame-kalshi.jsonl.gz` | Release `tz-56a-k0-inputs`, anonymous | 41,042,366 bytes, 693 kept replies | `bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389` | `fetch56`, `rehearse` |
| `tz56a-raw-draw-kalshi.jsonl.gz` | the same | 108,392,880 bytes, 10,886 kept replies | `ae5317f2fd44a59731afa17fe90d33abfef35885378d344e2414b02a26871560` | `fetch56`, `rehearse` |
| `tz56a-score.json` | the same | 4,329 bytes | `ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e` | `fetch56`, `rehearse` |
| Kalshi `GET /markets`, the seven days | `api.elections.kalshi.com`, anonymous | 826 pages, `run/raw-frame-kalshi.jsonl.gz` 50,616,031 bytes | `c6fe82c3c330cdca9f2cb86cc980b57840a4ebfea17703ebeface3591f04724b` | `frame` |
| Kalshi series, fee lists, trades of the drawn markets | the same | 12,759 requests, `run/raw-draw-kalshi.jsonl.gz` 136,077,194 bytes | `5ddaff4e58284e9617504d6ee97bfd48433825714342af5c75a4dc00079fee05` | `draw` |

`fetch56` printed `FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256` (`logs/35-fetch56.log`).

**Files this report names by SHA-256:**

| file | bytes | SHA-256 |
|---|---|---|
| `/root/tz62-work/state.json` | — | `8f299364384f5332fc6681c17a94d391a579ea72e898fdd3bc9ba3e12d8bda33` |
| `/root/tz62-work/release-set.json` | 941 | `0c7fd0f9f6b42f27c56a026cd3f5d68344b30aa33f88709aae30a1787e51f65a` |
| `/root/tz62-work/verify.json` | 1,687 | `0ca378822f4376373a7af8bd3158a2034ea5df9d7af2f045274e599d4c657342` |
| `/root/tz62-work/run/score.json` | 2,111 | `9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b` |
| `/root/tz62-work/release-notes.md` | 475 | `4088c6ba202956036c74dae33444c5a622dd60726db504801fdc421ad4233f19` |
| `/root/tz62-work/read-ledger.jsonl` | — | `534d632d88e08640cbd63ff88f9d7653db2a29ecfbbcf5aa63297cc5adb6187d` |
| `run/frame-kalshi.jsonl` | 35,570,591 | `2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6` |
| `run/draws-kalshi.jsonl` | 2,668,762 | `575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39` |

## 2. Measurements

### 2.1 G-PROBE (§3.4, `logs/34-probe.log`)

The headers of every venue request were `{"Accept": "application/json", "Accept-Encoding": "gzip", "User-Agent":
"btc-5m-twap-tz62"}`. Every endpoint answered `200`.

| endpoint | bytes | SHA-256 |
|---|---|---|
| `/historical/cutoff` | 188 | `8bf11b8fb5c5cf57000f0d47f29cba112eba61d35011536a703eca0a1e67cfd6` |
| `/markets` of 2026-11-12 | 1,997,939 | `7d6a4445fe867089c185bc1601f61fe8cdecf18858a814443524a2cf866d955e` |
| `/markets/trades?ticker=KXZEC15M-26NOV121900-00&limit=5` | 1,565 | `f45adfe989b20d0267f4e3fd7a1e547ba1d6c132fd519833f61ca99915ad1bb4` |
| `/series/KXBTCD` | 1,178 | `ab961b0bbf53c0223b3ff240f0df1a046057781417ddaa7d42f8c874ec5ba61c` |
| `/series/fee_changes?show_historical=true` | 17,840 | `c13cb76fbcfcfcb14ae6d43c7e8841e89404062b22fc1c2f09b6bab300c8c598` |
| `/events/fee_changes?limit=1000` | 36 | `4d755a11d76cd85bec7a4758a2d226815fd2a935a5563dbafae35ee9d373da45` |

The cutoff, whole: `{"market_positions_last_updated_ts": "2026-09-30T00:00:00Z", "market_settled_ts":
"2026-09-30T00:00:00Z", "orders_updated_ts": "2026-11-15T00:00:00Z", "trades_created_ts": "2026-09-30T00:00:00Z"}`.
There were no retries. Both fee lists are the same bytes the Architect read on 2026-11-29 (`c13cb76f…`, `4d755a11…`).
**`G-PROBE PASS: 6 of 6 endpoints served and parsed`.**

### 2.2 `fetch56`'s three assets and the rehearsal's fifteen figures (§3.5)

Assets: see §1. Kept replies indexed: 693 for the frame and 10,886 for the draws.

`rehearse` (`logs/35-rehearse.log`) ran from 18:43:11 to 18:47:04 UTC. It rebuilt TZ-56a's frame as 181,682 rows in
3,909 groups from 693 replayed pages, with 0 new, in 42 s. TZ-56a's draws were 7,935 considered, 5,000 members and 6,748
markets fetched; reasons `{'None': 5000, 'no_trade': 2935}`; 10,886 requests, 10,886 replayed, in 95 s. The maker's
draws over the same replies were 7,935 considered, 4,100 members and 6,748 markets fetched; reasons `{'None': 4100,
'maker_fee': 150, 'no_trade': 3685}`; 10,886 requests, 10,886 replayed, in 93 s.

| # | figure | rebuilt | expected | |
|---|---|---|---|---|
| 1 | K0 rows | 181682 | TZ-56a's 181682 | equal |
| 2 | K0 keys | 3909 | 3909 | equal |
| 3 | K0 reasons | `{'outside': 17313, 'result': 3261, 'status': 108, 'volume': 438385}` | the same | equal |
| 4 | K0 draws | 7935 | 7935 | equal |
| 5 | K0 members | 5000 | 5000 | equal |
| 6 | K0 digest | `2b4647446004f68b223ab9533f00afbfc3f1e8efe9b9c22f66d6b6a99f97136a` | the same | equal |
| 7 | K0 frame_sha256 | `c2e97ad87b0c88434145d4c74d34259c8da209a2185b4d03c565dc19f7a200c8` | the same | equal |
| 8 | K0 draws_sha256 | `96943fd7ec919a01d2b3babe91f84e1ab8f08807d273c257908cdbeba3eb3812` | the same | equal |
| 9 | K0 score = TZ-56a's `tz56a-score.json` Kalshi part | True | True | equal |
| 10 | maker draws | 7935 | the reference's 7935 | equal |
| 11 | maker members | 4100 | 4100 | equal |
| 12 | maker reasons | `{'None': 4100, 'maker_fee': 150, 'no_trade': 3685}` | the same | equal |
| 13 | maker digest | `5edfe234ddec434f0cd90a9352cef3d977cf30f5a7720da9b11dae99eeef462b` | the same | equal |
| 14 | maker gross, an exact fraction | `MAKER_WANT["gross"]`, printed whole in the log | the same | equal |
| 15 | maker capitals | `('38.233901', '-55.260979')` | the same | equal |

`TZ-56a's Kalshi capitals at its 5,000th member: EARN 67.938691, NO EARN -109.053683 (its score.json: 67.938691111,
-109.0536826)`.

`rehearse` removed three files after recording their SHA-256 in `state.json`:

- `frame-kalshi.jsonl` `c2e97ad8…7a200c8`
- `draws-kalshi.jsonl` `96943fd7…3eb3812`
- `draws-maker.jsonl` `d878a01789fec60536ea9aca9dcc5b4e9cec512567c35651d4ba7b68eb2edf25`

**`G-REHEARSAL PASS: 15 of 15 figures - 9 equal to TZ-56a's published Kalshi reading, 6 to the reference's maker figures
over the same draws`.**

### 2.3 The frame (§3.6, `logs/36-frame.log`)

`now 2026-11-29T18:47:17Z, at or after 2026-11-29T12:00:00Z`. The wait loop returned at once, at 18:47:17 UTC
(`logs/36-wait.log`). `MemAvailable` was `197,296,128` bytes and free space `8,943,345,664` at the start.

| day (close) | pages | markets listed | rows |
|---|---|---|---|
| 2026-11-22 | 129 | 128,511 | 43,039 |
| 2026-11-23 | 116 | 115,720 | 28,435 |
| 2026-11-24 | 124 | 123,582 | 33,082 |
| 2026-11-25 | 114 | 113,262 | 25,246 |
| 2026-11-26 | 104 | 103,700 | 29,477 |
| 2026-11-27 | 118 | 117,624 | 26,650 |
| 2026-11-28 | 121 | 120,291 | 38,459 |
| **all** | **826** | — | **224,388** |

`kalshi frame: 224388 rows in 4871 groups; others {'outside': 13316, 'result': 4338, 'status': 744, 'volume': 508715};
826 pages, 0 replayed, 826 new, 269 s; retries {}`.

**`G-FRAME PASS: every one of the seven days holds rows`.** The frame file is 35,570,591 bytes,
`2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6`.

### 2.4 The draws (§3.7, `logs/37-draw.log`)

The draws ran in one process from 18:51:56 to 19:47:18 UTC, with no restart and nothing resumed. `MemAvailable` was
`225,157,120` and free space `8,852,492,288` at the start.

| figure | value |
|---|---|
| fail-fast projection after 300 draws | `300 draws, 163 members, 300 markets fetched in 166 s; 9202 draws projected, 5104 s` — below `10,800` s |
| draws considered | 9,222 (bound 20,000) |
| members | 5,000 |
| reasons | `{'None': 5000, 'maker_fee': 167, 'no_trade': 4055}` |
| markets fetched | 7,837 |
| requests | 12,759: 0 replayed, 12,759 new |
| retries | `{}` |
| time | 3,322 s |
| draws file | `run/draws-kalshi.jsonl` 2,668,762 bytes, `575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39` |
| label-free digest (`state.json`) | `5c034034bffb4cfb3c06ce8b08e1cd346e31d974598906f96331c656197fc432` |

**`G-SET PASS: 5000 members`.**

### 2.5 DETERMINISM — redraw (§3.8, `logs/38-redraw.log`)

```
frame-kalshi.jsonl 2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6 and 2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6: equal
draws-kalshi.jsonl 575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39 and 575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39: equal
DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
```

### 2.6 The score — every line (§3.9, `logs/39-score-1.log`, `logs/39-score-2.log`)

`label gate: frame and draws as recorded; G-REHEARSAL passed; HEAD 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de on origin;
this file 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72, committed`

`kalshi maker: 5000 members of 9222 draws; {'None': 5000, 'maker_fee': 167, 'no_trade': 4055}; mean money a contract
0.027221576174 (the maker's fee 0.000000000000)`

`log capital EARN 23.534141, NO EARN -41.282734, threshold ln 400 = 5.991465: EARN`

`wrote /root/tz62-work/run/score.json 2111 bytes sha256 9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b`

`KM0, the maker's side of the favourite on Kalshi: EARN`

The second run printed the same lines and `unchanged /root/tz62-work/run/score.json 2111 bytes sha256 9c53b10e…`
(**DETERMINISM**).

**Push against the first label read** (map §7 item 63): §3.1's push reached `origin` at **18:41:59 UTC**, and `score`'s
first run began at **19:50:37 UTC** (read ledger, `at_ns` `1795981837922156897`).

### 2.7 The barred line — under its own heading, deciding nothing

`barred: {"by_category": {"Climate and Weather": [350, "0.015792891598"], "Commodities": [125, "0.034946796929"],
"Crypto": [237, "0.018718480037"], "Economics": [236, "0.009910396354"], "Financials": [154, "0.033096952202"],
"Politics": [62, "-0.013035545343"], "Sports": [3771, "0.029629548914"]}, "by_day": {"2026-11-22T00:00:00Z": [965,
"0.021216162148"], "2026-11-23T00:00:00Z": [679, "0.022600612248"], "2026-11-24T00:00:00Z": [613, "0.052893063113"],
"2026-11-25T00:00:00Z": [530, "0.038744159508"], "2026-11-26T00:00:00Z": [496, "0.020164335681"],
"2026-11-27T00:00:00Z": [909, "0.023278166219"], "2026-11-28T00:00:00Z": [808, "0.020011451560"]}, "mixed": [578,
"-0.317158404074"], "single": [4422, "0.072235512986"], "slow": [4900, "0.018671304461"]}`

| cell | members | mean money a contract |
|---|---|---|
| day 2026-11-22 | 965 | +0.0212 |
| day 2026-11-23 | 679 | +0.0226 |
| day 2026-11-24 | 613 | +0.0529 |
| day 2026-11-25 | 530 | +0.0387 |
| day 2026-11-26 | 496 | +0.0202 |
| day 2026-11-27 | 909 | +0.0233 |
| day 2026-11-28 | 808 | +0.0200 |
| slow (trades ≥ 300 s before the close) | 4,900 | +0.0187 |
| mixed (the makers bought both sides) | 578 | −0.3172 |
| single (the makers bought one side) | 4,422 | +0.0722 |
| Sports | 3,771 | +0.0296 |
| Climate and Weather | 350 | +0.0158 |
| Crypto | 237 | +0.0187 |
| Economics | 236 | +0.0099 |
| Financials | 154 | +0.0331 |
| Commodities | 125 | +0.0349 |
| Politics | 62 | −0.0130 |

The categories are those of at least 30 members, as TZ-56a's `score_venue` filters them. **No printed cell is under
30.** These figures are printed to show where the money is; per §1 they decide nothing.

### 2.8 The pack and the Release's assets (§3.10)

`I pack` was run twice (`logs/310-pack-1.log`, `logs/310-pack-2.log`). The second run printed `unchanged` for both
gzipped files, `release-set.json` and `release-notes.md`.

| asset | bytes | SHA-256 |
|---|---|---|
| `tz62-frame-kalshi.jsonl.gz` | 1,687,158 | `a1d83214e25e5b37fd5829fdab5dd0f924399b44bc92e164a3fc53f2b53f0db2` |
| `tz62-draws-kalshi.jsonl.gz` | 382,604 | `8933dbad4724964b31342380a1092b18d5fe3cb93e9f2ee0d9ce33db5cdb9fd2` |
| `tz62-raw-frame-kalshi.jsonl.gz` | 50,616,031 | `c6fe82c3c330cdca9f2cb86cc980b57840a4ebfea17703ebeface3591f04724b` |
| `tz62-raw-draw-kalshi.jsonl.gz` | 136,077,194 | `5ddaff4e58284e9617504d6ee97bfd48433825714342af5c75a4dc00079fee05` |
| `tz62-score.json` | 2,111 | `9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b` |

`PACK: 5 assets, 188765098 bytes, at commit 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de; set sha256
0c7fd0f9f6b42f27c56a026cd3f5d68344b30aa33f88709aae30a1787e51f65a`.

### 2.9 The recorder's settlement feed since 2026-11-30 00:00:00 UTC (§3.13, map §7 item 188)

`logs/313-recorder.log`, read at 19:53:53 UTC on 2026-11-29:

```
intervals from 1795996800: 0, with a manifest: 0
twap60 > 0: 0, chainlink > 0: 0, binance > 0: 0
```

This TZ ran before that instant, so the read prints `0` intervals and **TZ-60 reads it** (§3.13). Recorded, not
asserted.

### 2.10 The host's units, memory and disk

**G-STILL** (`logs/313-still.log`, 19:53:42 UTC): `G-STILL PASS: unchanged since 2026-11-29T18:42:20Z`. The five units'
`MainPID`, `NRestarts` and `ActiveState` were as `logs/33-still.log` recorded them.

**Closing host read** (`logs/313-host.log`, 19:53:42 UTC, epoch `1795982022`):

- `MemAvailable` `183312 kB`; free on `/dev/vda2` `8,773,193,728` bytes.
- **Stores:** the reward book `539,398,336` bytes, of which its stream files are `43,449,968`. The forensic store is
  `749,622,809` bytes in `3,101` files, before §9's copies.
- **The margin:** `8,773,193,728 + 43,449,968 − 7,300,000,000 − 445,535,636 = 1,071,108,060`.
- The same units as at §0.3, `telemetry-watch.service` `disabled`.

**Refs at the close** (`logs/313-refs.log`): 294 lines — `HEAD` 1, `refs/heads` 36, `refs/pull` 59, `refs/tags` 198.
Beyond §0.5's read they add:

- `refs/heads/tz-62-km0-maker`, `refs/pull/59/head` and `refs/tags/tz-62-km0-inputs`, each at
  `1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de`.
- `refs/pull/59/merge` at `670868c4f250c357013e9c90ecc7e9274d215665`.
- The tag `rewardbook-streams-1795980620`.

**Memory and disk at each mode's start** (`floor_check`): `MemAvailable` `225,292,288` (probe), `228,745,216` (fetch56),
`255,619,072` (rehearse), `197,296,128` (frame) and `225,157,120` (draw). Free space ran from `9,098,141,696` (probe)
down to `8,852,492,288` (draw). Every read was above its floor, and no mode waited on the floor.

**Peak memory of each run** (V15; recorded, not asserted):

| mode | peak bytes |
|---|---|
| fingerprint | 34,271,232 |
| number | 34,275,328 |
| selftest | 43,790,336 |
| still, §3.3 | 34,357,248 |
| still, §3.13 | 34,287,616 |
| scratch | 34,422,784 |
| reclaim, §3.3 | 34,435,072 |
| probe | 40,620,032 |
| fetch56 | 40,185,856 |
| rehearse | 57,020,416 |
| frame | 55,599,104 |
| draw | 42,541,056 |
| redraw | 56,553,472 |
| score | 46,108,672 and 46,149,632 |
| pack | 34,222,080 and 34,152,448 |
| verify | 35,401,728 |
| reclaim, §9 | 34,414,592 |

Every peak is below `PEAK_BOUND` `65,679,360`.

## 3. Publication

| item | value |
|---|---|
| branch | `tz-62-km0-maker`, pushed at 18:41:59 UTC (`logs/31-branch.log`) |
| implementation commit | `1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de` — `research/tz62-km0-maker.py`, 895 lines, 50,054 bytes, `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| pull request | https://github.com/seahomebatumi-ai/btc-5m-twap/pull/59, base `main`, title the commit's; not merged by the Executor |
| Release | `tz-62-km0-inputs`, lightweight tag at `1a6bbd9…`, title "TZ-62 KM0 inputs", `--latest=false`; created by the Executor's own B-UPLOAD, which the classifier did not refuse (`logs/311-upload.log`: `exit=0`, `Sun Nov 29 07:51:07 PM UTC 2026`) |
| assets | the five of §2.8, 188,765,098 bytes |
| verification | `logs/312-verify.log`, at 19:53:18 UTC, 131 s after B-UPLOAD's date, no credential |

The verification's lines:

```
V tz62-frame-kalshi.jsonl.gz      api True digest sha256:a1d83214e25e5b37fd5829fdab5dd0f924399b44bc92e164a3fc53f2b53f0db2 download True 1687158 bytes
V tz62-draws-kalshi.jsonl.gz      api True digest sha256:8933dbad4724964b31342380a1092b18d5fe3cb93e9f2ee0d9ce33db5cdb9fd2 download True 382604 bytes
V tz62-raw-frame-kalshi.jsonl.gz  api True digest sha256:c6fe82c3c330cdca9f2cb86cc980b57840a4ebfea17703ebeface3591f04724b download True 50616031 bytes
V tz62-raw-draw-kalshi.jsonl.gz   api True digest sha256:5ddaff4e58284e9617504d6ee97bfd48433825714342af5c75a4dc00079fee05 download True 136077194 bytes
V tz62-score.json                 api True digest sha256:9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b download True 2111 bytes
tag tz-62-km0-inputs on origin: [['1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de', 'refs/tags/tz-62-km0-inputs']]; the pack's commit 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de; the Release's target 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de; assets beyond the set []
G-UPLOAD PASS: 5 of 5 assets by name, size, state and digest; G-DOWNLOAD PASS: 5 of 5 downloads, 188765098 bytes; G-TAG PASS: tz-62-km0-inputs at 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de
```

For every asset, the local SHA-256 (§2.8) and the hash of the anonymous download are **equal**, as `verify` asserted
for each. `verify.json` is `0ca378822f4376373a7af8bd3158a2034ea5df9d7af2f045274e599d4c657342`.

**§4.2 separation self-check** (`logs/9-separation.log`, after `git fetch origin`, before this report's commit):

```
$ git rev-list origin/main | grep -c 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de
0
$ git diff --name-only origin/main origin/tz-62-km0-maker
research/tz62-km0-maker.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
```

### Reclaim (TZ-62 §9)

**The report's draft** was written to `CryptoReports/TZ-62-km0-maker-report.md` in the primary checkout, uncommitted,
before `reclaim` ran. It named by SHA-256 `state.json`, `release-set.json`, `verify.json`, `run/score.json` and the
other files of §1.

**`I reclaim /root/tz62-work`** (`logs/9-reclaim.log`) printed:

- `RECLAIM PASS: 60 files considered, 22 named by a report, 34 kept by name, 45 copied, 0 already held, 11 left to the
  Release tz-62-km0-inputs that holds them; forensic store 3101 -> 3146 files`.
- That the worktree held no file but its `HEAD`'s, at its upstream's `1a6bbd9…`.
- Eight `R release` lines: TZ-56a's three assets under `rehearsal/` are left to `tz-56a-k0-inputs`, and this TZ's five
  to `tz-62-km0-inputs`.
- Peak `34,414,592` bytes, refusals `0`, `exit=0`.

Its output, whole and unfiltered:

```
[2026-11-29T19:57:19Z] reclaim: 4811 report tokens; forensic store holds 3101 files; the Release tz-62-km0-inputs proved 8 assets
[2026-11-29T19:57:19Z] reclaim: /root/tz62-work/wt skipped: no file but its HEAD's, and HEAD 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de is its upstream's
[2026-11-29T19:57:19Z] R copied 534d632d88e08640cbd63ff88f9d7653db2a29ecfbbcf5aa63297cc5adb6187d /root/btc-forensics/tz62-work--read-ledger.jsonl
[2026-11-29T19:57:19Z] R copied 4088c6ba202956036c74dae33444c5a622dd60726db504801fdc421ad4233f19 /root/btc-forensics/tz62-work--release-notes.md
[2026-11-29T19:57:19Z] R copied 0c7fd0f9f6b42f27c56a026cd3f5d68344b30aa33f88709aae30a1787e51f65a /root/btc-forensics/tz62-work--release-set.json
[2026-11-29T19:57:19Z] R copied 8f299364384f5332fc6681c17a94d391a579ea72e898fdd3bc9ba3e12d8bda33 /root/btc-forensics/tz62-work--state.json
[2026-11-29T19:57:19Z] R copied 0ca378822f4376373a7af8bd3158a2034ea5df9d7af2f045274e599d4c657342 /root/btc-forensics/tz62-work--verify.json
[2026-11-29T19:57:19Z] R copied 6ffd43f88f4f6ffe04f9f6f5d149fb23c9a511ef9d8aa21d9725d4d555fd03e9 /root/btc-forensics/tz62-work--logs--00-model.log
[2026-11-29T19:57:19Z] R copied 39f10e5c9def0ac00dc1379a2c58b7133f64ea2c805e75d3e2aefa8ccdd3d648 /root/btc-forensics/tz62-work--logs--00-worktree.log
[2026-11-29T19:57:19Z] R copied 521e71ec6da2adaf4b000901e24a5d57cb527d2c4b7909caea693cf5b21a48b9 /root/btc-forensics/tz62-work--logs--01-stage.log
[2026-11-29T19:57:19Z] R copied cba727bb9db9b3159e2d8cbf889d3b4d5023602315fbb56b527167e9d51cf7f3 /root/btc-forensics/tz62-work--logs--02-fingerprint.log
[2026-11-29T19:57:19Z] R copied a772892eaa035fe1adae1b1b1449f8a5f24c5b70fc074f77d7f95fccbeef0ee7 /root/btc-forensics/tz62-work--logs--03-host-gate.log
[2026-11-29T19:57:19Z] R copied a4b759dc9715902c8a3f6f1bcf8c1fd986c85fdba31c06a5874a7abc039bae59 /root/btc-forensics/tz62-work--logs--05-number.log
[2026-11-29T19:57:19Z] R copied 41d4234754540e0915613ec260c05166cf520592db010d942d45c6583fb6c55a /root/btc-forensics/tz62-work--logs--05-refs-raw.log
[2026-11-29T19:57:19Z] R copied 5d0e84907b6dfe8b401a0963a85b39601c6309f7f1e3153694818e50c797b455 /root/btc-forensics/tz62-work--logs--05-refs.log
[2026-11-29T19:57:19Z] R copied de76d3b96494977244871dc92ee34cce9c50c517682862eb6181f659c9d84dfc /root/btc-forensics/tz62-work--logs--31-branch.log
[2026-11-29T19:57:19Z] R copied 33fa5213d7c237d55d348415496d78725c7f0ee33f8cdc7404b7739fa5c6babd /root/btc-forensics/tz62-work--logs--31-pr.log
[2026-11-29T19:57:19Z] R copied 50950d9cf89669089a1a7273e371b9f01835859a660c983d296971eb395ff1f0 /root/btc-forensics/tz62-work--logs--310-pack-1.log
[2026-11-29T19:57:19Z] R copied 65ad627a11dce00115482e2b70248cb794e0d9ca84af18ea06586fbbb3947dc1 /root/btc-forensics/tz62-work--logs--310-pack-2.log
[2026-11-29T19:57:19Z] R copied 0cdaa4f296b6ce2acf1c8ccb397def655abcbc193edc1491e86180c3483dce77 /root/btc-forensics/tz62-work--logs--311-upload.log
[2026-11-29T19:57:19Z] R copied 887e3595b5a444243d12a98c317e5427da59b8d8638fdd08e36913f6d594cf50 /root/btc-forensics/tz62-work--logs--312-verify.log
[2026-11-29T19:57:19Z] R copied ac76909f740530e022802dbd70a9b465fe0b4c217fa103fd019a037bc0cfbfb2 /root/btc-forensics/tz62-work--logs--313-host.log
[2026-11-29T19:57:19Z] R copied 3365c91812af492c1718b88fc627c0f5dd65457a5fe054c2f72acc2a66c10ea1 /root/btc-forensics/tz62-work--logs--313-recorder.log
[2026-11-29T19:57:19Z] R copied 579f98a524863a33c78b35e7ee73a04e11d9529b0be8bf7d066592518b76c89b /root/btc-forensics/tz62-work--logs--313-refs-raw.log
[2026-11-29T19:57:19Z] R copied 63c1e18469ff8079e85dec76d8baf92430af4717d681a701b28e21759a3e4122 /root/btc-forensics/tz62-work--logs--313-refs.log
[2026-11-29T19:57:19Z] R copied 9cc1a6c1a81305d1347410d587dceee388844a649573d3dd5935258b47b10188 /root/btc-forensics/tz62-work--logs--313-still.log
[2026-11-29T19:57:19Z] R copied 9833159d47ebabc5f7a92217a827b9d3c0b383b1895cfb3a5d352d0fa32423f3 /root/btc-forensics/tz62-work--logs--32-selftest.log
[2026-11-29T19:57:19Z] R copied dcfa244436f90a5a01289b6f9ac4eed7377e33495640493c9a9d6d42ffadf5e4 /root/btc-forensics/tz62-work--logs--33-reclaim-scratch.log
[2026-11-29T19:57:19Z] R copied dc10b7c9197a5fbc5f6f4ebf4f53863caa31dbf4fe65f34e166564d15559dd94 /root/btc-forensics/tz62-work--logs--33-scratch.log
[2026-11-29T19:57:19Z] R copied 5ffd6646270d8db2d3d10ecaf1b453d5e750f0e883d0c99a5b4a6d5cccde8261 /root/btc-forensics/tz62-work--logs--33-still.log
[2026-11-29T19:57:19Z] R copied e16f947c4a48aa4f61060cb890fb73d86390658fffcf3aa2a31131216af081c5 /root/btc-forensics/tz62-work--logs--34-probe.log
[2026-11-29T19:57:19Z] R copied c7b757090cfc49c8bc8bf1822fe16618b8e4789f8cd9e995d076b0f7b7fd947e /root/btc-forensics/tz62-work--logs--35-fetch56.log
[2026-11-29T19:57:19Z] R copied 8925ae8ca8ec952a35078e8b7aa8dbbf6fcec785d04fb4c9980ef0d0d3d855eb /root/btc-forensics/tz62-work--logs--35-rehearse.log
[2026-11-29T19:57:19Z] R copied 70b8b71684b15709f014d62eb756d12aa1ef3d7f6e65f2fa114a62c3cd577ee3 /root/btc-forensics/tz62-work--logs--36-frame.log
[2026-11-29T19:57:19Z] R copied aa5c2dd64852fb0935aaa9592f9d1230110f7b257b116d05d91d249f23e0a4a5 /root/btc-forensics/tz62-work--logs--36-wait.log
[2026-11-29T19:57:19Z] R copied 8bb667d99253c8e3f08ec406853b2e33f50af4d14d2e0668a6ce3e3cafbf6b4d /root/btc-forensics/tz62-work--logs--37-draw.log
[2026-11-29T19:57:19Z] R copied c4e1b1c13adea45c0c4977f10a2f8da936a9c62eed0010e809597848cf7ac858 /root/btc-forensics/tz62-work--logs--38-redraw.log
[2026-11-29T19:57:19Z] R copied 6be46ea270cc7bdfc34b3fe00cf4e9ec808c0f0bdaf0b7eb944a4de9c8e5ddcc /root/btc-forensics/tz62-work--logs--39-score-1.log
[2026-11-29T19:57:19Z] R copied 0bbee7edfae668cd5a60dab2e8e3ed5ced7faee69399eecc3c2e2e234c3ff141 /root/btc-forensics/tz62-work--logs--39-score-2.log
[2026-11-29T19:57:19Z] R copied 7b6667c361a70cfee3be6a3a7c71817f7b94fe3f2ee1770509c49194b02a2fb3 /root/btc-forensics/tz62-work--logs--9-reclaim.log
[2026-11-29T19:57:19Z] R copied 4f22c9950e4f29c4cc16d1324a6913ea651eefe3e000b925a19c3021f53a93b1 /root/btc-forensics/tz62-work--logs--9-separation.log
[2026-11-29T19:57:19Z] R copied 575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39 /root/btc-forensics/tz62-work--redraw--draws-kalshi.jsonl
[2026-11-29T19:57:19Z] R copied 2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6 /root/btc-forensics/tz62-work--redraw--frame-kalshi.jsonl
[2026-11-29T19:57:19Z] R release ae5317f2fd44a59731afa17fe90d33abfef35885378d344e2414b02a26871560 /root/tz62-work/rehearsal/raw-draw-kalshi.jsonl.gz is tz-56a-k0-inputs/tz56a-raw-draw-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:19Z] R release bed859a687e6b94a85449e70cf80a60b1211be3af2951853d20b26ea9a671389 /root/tz62-work/rehearsal/raw-frame-kalshi.jsonl.gz is tz-56a-k0-inputs/tz56a-raw-frame-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:19Z] R release ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e /root/tz62-work/rehearsal/tz56a-score.json is tz-56a-k0-inputs/tz56a-score.json of tz-62-km0-inputs
[2026-11-29T19:57:19Z] R release 8933dbad4724964b31342380a1092b18d5fe3cb93e9f2ee0d9ce33db5cdb9fd2 /root/tz62-work/release/tz62-draws-kalshi.jsonl.gz is tz62-draws-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:19Z] R release a1d83214e25e5b37fd5829fdab5dd0f924399b44bc92e164a3fc53f2b53f0db2 /root/tz62-work/release/tz62-frame-kalshi.jsonl.gz is tz62-frame-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:19Z] R release 5ddaff4e58284e9617504d6ee97bfd48433825714342af5c75a4dc00079fee05 /root/tz62-work/release/tz62-raw-draw-kalshi.jsonl.gz is tz62-raw-draw-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R release c6fe82c3c330cdca9f2cb86cc980b57840a4ebfea17703ebeface3591f04724b /root/tz62-work/release/tz62-raw-frame-kalshi.jsonl.gz is tz62-raw-frame-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R release 9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b /root/tz62-work/release/tz62-score.json is tz62-score.json of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R copied 575eecb52096c63a7afe8357b87bc57a5ef86ed4b9cb33f4f9b311006e99bc39 /root/btc-forensics/tz62-work--run--draws-kalshi.jsonl
[2026-11-29T19:57:20Z] R copied 2d8f950b828e7d37a6ecbc1f43d3ce87cb82c04d2204e89ac7ab2d45a2a170f6 /root/btc-forensics/tz62-work--run--frame-kalshi.jsonl
[2026-11-29T19:57:20Z] R release 5ddaff4e58284e9617504d6ee97bfd48433825714342af5c75a4dc00079fee05 /root/tz62-work/run/raw-draw-kalshi.jsonl.gz is tz62-raw-draw-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R release c6fe82c3c330cdca9f2cb86cc980b57840a4ebfea17703ebeface3591f04724b /root/tz62-work/run/raw-frame-kalshi.jsonl.gz is tz62-raw-frame-kalshi.jsonl.gz of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R release 9c53b10eaa5c097d26f621cf5ea4a70f9e80af3f38474178e60d077ad362102b /root/tz62-work/run/score.json is tz62-score.json of tz-62-km0-inputs
[2026-11-29T19:57:20Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz62-work--stage--research--tz56-k0-favourite.py
[2026-11-29T19:57:20Z] R copied 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72 /root/btc-forensics/tz62-work--stage--research--tz62-km0-maker.py
[2026-11-29T19:57:20Z] RECLAIM PASS: 60 files considered, 22 named by a report, 34 kept by name, 45 copied, 0 already held, 11 left to the Release tz-62-km0-inputs that holds them; forensic store 3101 -> 3146 files
[2026-11-29T19:57:20Z] malloc tuned: True
[2026-11-29T19:57:20Z] peak memory of this run: 34414592 bytes
[2026-11-29T19:57:20Z] opens, requests and processes refused: 0
exit=0
```

**B-RECLAIM-OWN**, its output written to the scratchpad and quoted whole:

```
tz62-work exit=1
/root/btc-5m-twap       c0f792f [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

## 4. Gate

The gate is TZ-62 §4.6, quoted: *"**EARN** — the log of the EARN capital over the 5,000 members at or above `ln 400`
= `5.991464547107981986870447152285081551353203245978056460308015820921932`; **NO EARN** — not EARN, and the log of the
NO EARN capital over the 5,000 at or above `ln 400`; **UNDECIDABLE** — neither."* It is read once, at the 5,000th
member.

| figure | value |
|---|---|
| members | 5,000 of 9,222 draws |
| log capital EARN | **23.534141** |
| log capital NO EARN | **−41.282734** |
| `ln 400` | 5.991465 |
| mean money a contract, the maker's fee `0` | **+0.0272** |
| **reading** | **EARN** — `23.534141 ≥ 5.991465` |

The false-reading probability is at most `1/400` (Ville's inequality, §1). Nothing was tuned to reach the gate, and the
gate is not reinterpreted.

**§1's decision it takes:** *EARN — the maker's live step on Kalshi opens, its own TZ: resting bids for the favourite at
the minimum size with a fixed loss limit, on `quadratic` series, held to settlement, designed so that K2's rule and its
reading stand unchanged.* Per §1, the reading measures every maker's fills on those days, not the fills our own queue
position would get. So it opens a live step that measures our own fills, and it opens nothing else. K2 runs unchanged.

**The other gates:**

| gate | result |
|---|---|
| G-PROBE | 6 of 6, PASS |
| G-REHEARSAL | 15 of 15, PASS |
| G-FRAME | 7 of 7 days with rows, PASS |
| G-SET | 5,000 members in 9,222 draws; fail-fast projection 5,104 s ≤ 10,800 s, PASS |
| DETERMINISM | redraw 2 of 2, score unchanged, pack unchanged, PASS |
| G-UPLOAD / G-DOWNLOAD / G-TAG | 5 of 5 / 5 of 5 / PASS |
| G-STILL | PASS |

## 5. Validation

Every row below is an assert of the named mode, quoted from its log; V13 and V15 are recorded, not asserted, as the TZ
says.

| # | read | printed | asserted |
|---|---|---|---|
| V1 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-11-29-g; anchors 6 of 6, 4 re-derived; rows 80: frozen 77 of 77 equal, tracked 2, reported 1` | yes |
| V2 | `I0 number` | `NUMBER PASS - 2 of 2` | yes |
| V3 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 37 of 37 checks`; `opens, requests and processes refused: 0` | yes |
| V4 | `I probe` | `G-PROBE PASS: 6 of 6 endpoints served and parsed` | yes |
| V5 | `I fetch56`, `I rehearse` | three `fetched` lines, `FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256`; fifteen `G-REHEARSAL … equal` lines; capitals `EARN 67.938691, NO EARN -109.053683`; three `removed` lines; `G-REHEARSAL PASS: 15 of 15 figures - 9 equal to TZ-56a's published Kalshi reading, 6 to the reference's maker figures over the same draws` | yes |
| V6 | `I frame` | `now 2026-11-29T18:47:17Z, at or after 2026-11-29T12:00:00Z`; seven days with pages and markets listed; rows by day, all seven above 0; `G-FRAME PASS: every one of the seven days holds rows` | yes |
| V7 | `I draw` | the projection line; `G-SET PASS: 5000 members` | yes |
| V8 | `I redraw` | two `… equal` lines; `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` | yes |
| V9 | `I score` ×2 | `label gate: …`; `kalshi maker: 5000 members of 9222 draws`, fee `0.000000000000`; capitals; the barred line; `KM0, the maker's side of the favourite on Kalshi: EARN`; second run `unchanged …score.json` | yes |
| V10 | `I pack` ×2 | five `asset` lines; `PACK: 5 assets, 188765098 bytes, …`; second run's `unchanged` lines | yes |
| V11 | B-UPLOAD | `exit=0`, `Sun Nov 29 07:51:07 PM UTC 2026` | exit code |
| V12 | `I verify` | five `V` lines, each `api True`, `download True`; `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 … G-TAG PASS: tz-62-km0-inputs at 1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de` | yes |
| V13 | `I still`, the recorder's read | `G-STILL PASS: unchanged since 2026-11-29T18:42:20Z`; `intervals from 1795996800: 0, with a manifest: 0` | G-STILL asserted; recorder recorded, not asserted |
| V14 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: 60 files considered, 22 named by a report, 34 kept by name, 45 copied, 0 already held, 11 left to the Release tz-62-km0-inputs that holds them; forensic store 3101 -> 3146 files`; `tz62-work exit=1`, and the worktree list holds `/root/btc-5m-twap` and `/root/btc-recorder-svc` alone | yes |
| V15 | every mode | `peak memory of this run: …` (§2.10), recorded, not asserted; `malloc tuned: True` and `opens, requests and processes refused: 0` on every run | refusals and malloc printed; not asserted |

**§3.3, the directories beside this session** (`logs/33-scratch.log`): `scratch` named three live directories,
`1d468f06…`, `6d6d6fb9…` and `d5790b82…`, each held by a running `claude` process. It named 14 earlier ones:
`00293517…`, `2138dced…`, `22f5b129…`, `26cc5127…`, `42bd26f7…`, `53d350dd…`, `82c0188e…`, `835a46dc…`, `99317e59…`,
`a73535a8…`, `c038a30f…`, `c04f9fb5…`, `e49bd329…` and `edfd5742…`.

B-RECLAIM-SCRATCH ran on those 14 from the Executor's session; the classifier did not refuse it
(`logs/33-reclaim-scratch.log`):

- `RECLAIM PASS: 12 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release
  tz-62-km0-inputs that holds them; forensic store 3101 -> 3101 files`.
- `rm -rf` of the 14 directories.
- Each `test -e` then printed `exit=1`, 14 of 14.

## 6. What could not be implemented as written

1. **Reads outside `logs/`.** §0.0 requires every command's output to go to `logs/`. A few of the Executor's own reads
   printed to the session alone and are not logged:
   - while the draws ran, one progress read: `tail` of `logs/37-draw.log`, `ls -la /root/tz62-work/run/` (names and
     sizes only, no contents), `df` and `MemAvailable`;
   - `df` after the frame;
   - before B-RECLAIM-SCRATCH, a word count of the 14 paths (`14`) and `du -sb` of them (`492,309` bytes in all).

   No file under `run/`, `rehearsal/`, `redraw/` or `release/` was printed, whole or in part, by any command but the
   instrument's modes and `sha256sum`.
2. **B-RECLAIM-SCRATCH's form.** The block was run with the 14 directories held in one shell variable, expanded at each
   of its three places, rather than pasted literally three times. The commands, their order and their logging are the
   block's.
3. **Logs the TZ does not name**, each holding only what its file name says:
   - `logs/00-worktree.log`: §0.0's `exit=0`.
   - `logs/00-model.log`: the model read.
   - `logs/01-stage.log`: §0.1's output.
   - `logs/05-refs-raw.log` and `logs/313-refs-raw.log`: the raw `ls-remote` output, from which `05-refs.log` and
     `313-refs.log` print the counts by prefix and the differing lines.
   - `logs/36-wait.log`: §3.6's wait loop.
   - `logs/31-pr.log`: the pull request's URL.
   - `logs/9-separation.log`: §4.2's self-check.
4. **The pull request's body.** The TZ fixes only the title. The body is two sentences written by the Executor: the
   file's SHA-256, and that it is not to be merged before the verdict.
5. **The implementation commit** carries exactly the message §3.1 gives, with no trailer added.
6. **B-UPLOAD's timing.** The upload of 188,765,098 bytes completed within seconds of the pack, at 19:51:07 UTC. `verify`
   ran 131 s after that date, over the 120 s the TZ requires.
7. **The forensic copy of `logs/9-reclaim.log`** (`7b6667c3…`) is that log as it stood when `reclaim` copied it, part
   way through its own run. The whole log is quoted above in §3, "Reclaim". To quote it, the Executor copied it to the
   session's scratchpad before B-RECLAIM-OWN removed the work tree. That copy is a second exception to §0.0's rule
   beside B-RECLAIM-OWN's own output.
8. **§3.13's recorder read** printed `0` intervals, because this run ended before 2026-11-30 00:00:00 UTC. Per §3.13,
   that read passes to TZ-60.

Nothing else.
