# TZ-72 report — KM1's third version, its messages alone: its results three times a day, the attestation's reminders and its renewal, «Статус» without the list — on the Kalshi host, its rule, money, stops, reading and requests unchanged

**Status: G-DEPLOY PASS — KM1 quotes the favourite from subaccount `1` by its third version:** its code replaced byte
for byte on the Kalshi host (`83ad1562…`), proved over its own state — G-REPROVE PASS, three bids placed post-only and
read resting, a cross refused, one cancelled by its id, its own stop, its ledger reconciled at read 1 — and running since
11:23:58 UTC, MainPID `421176`, `NRestarts` `0`; **its digest's slot and mark in its state at G-UNIT** — slot
2026-12-07T06:00:00Z, mark `{'n': 167, 'won': 144, 'result': '-16/625'}` — so its first results digest comes at 12:00 UTC
(16:00 in Batumi); at G-LIVE, 900 s on, 3 passes of the scan more than at its start, no stop, no restart, `0` Telegram
errors in its journal; 138 bids resting at §3.5 against 147 before this run; its unit's `MemoryPeak` `86,474,752` bytes.
G-STOP1 (the second version stopped by `systemctl`, its bids cancelled by its own shutdown), KH, G-LOGINS 5 of 5, the
three self-tests, G-K2 before and after PASS; K2 stays stopped, its record `UNRECONCILED`; the reader untouched, its
record `http 200`, the attestation's end 2026-12-13T20:35:38Z. **G-STUDIO, a report: `14 of 15 conditions hold`,
`exit=4`** — Docker's root and the studio's data on `/` (§6, first). PR #67 open.

Executor: the model the TZ's header names. Run from 11:10:49 UTC to about 11:47 UTC on 2026-12-07 (a Monday), outside
both windows of the header; nothing refused by the session's classifier; the Boss had no step.

---

## 0. Fingerprint

**Map revision read:** `2026-12-07-d`, as the TZ's header requires. **Anchors**, compared by `mode_fingerprint` at
§0.2 (staged instrument, 11:13:18 UTC) and §3.1 (committed instrument, 11:14:25 UTC), `A2`, `A4`, `A5` and `A6`
re-derived from their files:

| anchor | required | read |
|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` |
| `A2` — collector | `6c5089330629` | `6c5089330629`, re-derived |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | equal |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc`, re-derived |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd`, re-derived |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3`, re-derived |

`FINGERPRINT PASS: revision 2026-12-07-d; anchors 6 of 6, 4 re-derived; rows 92: frozen 89 of 89 equal, tracked 2,
reported 1` — both runs. The table below is the §3.1 run's (`logs/12-fingerprint.log`), every row of map §0's table, in
the primary checkout `/root/btc-5m-twap` at `39ecf0a` — `engine/km1-bot.py`'s `frozen` row read from the primary
checkout, at TZ-71a's `361887d2…`, not the worktree's:

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1265 | 375916 | reported | `ba77c2c74a7fee83e12b36f795825ba052d4ba2995aed6ee597a6b80ee758f14` |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11255 | frozen | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` |
| `research/twap-divergence.py` | 1135 | 50928 | frozen | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` |
| `research/selftest-twap-divergence.py` | 376 | 16736 | frozen | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` |
| `research/tz02-distribution.py` | 334 | 14511 | tracked | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` |
| `research/pfair.py` | 441 | 19357 | frozen | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` |
| `research/selftest-pfair.py` | 619 | 32559 | frozen | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` |
| `research/tz06-calibration.py` | 577 | 27138 | frozen | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` |
| `research/tz07a-variance-time.py` | 623 | 28414 | frozen | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` |
| `research/tz07b-settlement-dispersion.py` | 515 | 24926 | frozen | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` |
| `research/tz08a-out-of-sample.py` | 745 | 38822 | frozen | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` |
| `research/tz09-disk-inventory.py` | 894 | 41004 | frozen | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` |
| `research/tz10b-sigma-or-link.py` | 1224 | 61018 | frozen | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` |
| `research/tz11a-student-link.py` | 1231 | 64732 | frozen | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` |
| `research/tz12-sized-gate.py` | 1157 | 61637 | frozen | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` |
| `research/tz13-sized-gate-test3.py` | 1074 | 53901 | frozen | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` |
| `research/tz14-quote-inventory.py` | 2124 | 109972 | frozen | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` |
| `research/tz15-phase2-gate.py` | 1517 | 73799 | frozen | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` |
| `research/tz16a-phase2-decisive-gate.py` | 2198 | 111192 | frozen | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` |
| `research/tz17-settlement-chain.py` | 1102 | 38622 | frozen | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` |
| `research/tz18a-chainbook-capture.py` | 1683 | 69517 | frozen | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` |
| `research/tz20-capture-under-systemd.py` | 771 | 36528 | frozen | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` |
| `research/tz21-recorder-memory.py` | 1284 | 59009 | frozen | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` |
| `research/tz23-maker-m0.py` | 1184 | 54885 | frozen | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` |
| `research/tz24-nesting-b2.py` | 1535 | 76142 | frozen | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` |
| `research/tz26-nesting-b3-capture.py` | 2492 | 118466 | frozen | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` |
| `research/tz27-pairbook-archive.py` | 2078 | 106284 | frozen | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` |
| `research/tz28-pairbook-archive-timer.py` | 1438 | 74576 | frozen | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` |
| `research/tz29-maker-m0-second-look.py` | 1225 | 68959 | frozen | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` |
| `research/tz30-nesting-b3-measure.py` | 2518 | 131119 | frozen | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` |
| `research/tz31-who-earns.py` | 1523 | 84775 | frozen | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` |
| `research/tz32-our-quoting.py` | 2576 | 138209 | frozen | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` |
| `research/tz33-reward-book-capture.py` | 3542 | 175160 | frozen | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` |
| `research/tz34-rewardbook-archive-timer.py` | 1791 | 99388 | frozen | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` |
| `research/tz35-advisor-deploy.py` | 802 | 42049 | frozen | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` |
| `research/tz36-advisor-trust.py` | 582 | 32925 | frozen | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` |
| `research/tz37-capital-allocation.py` | 808 | 51269 | frozen | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` |
| `research/tz38-adv3-pit-validation.py` | 1782 | 90181 | frozen | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` |
| `research/tz39-advisor-checks.py` | 1139 | 73892 | frozen | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` |
| `research/tz40-advisor-strong.py` | 1436 | 95474 | frozen | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` |
| `research/tz42-advisor-registry.py` | 2088 | 134077 | frozen | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` |
| `research/tz43-l0-our-quote.py` | 3056 | 152905 | frozen | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` |
| `research/tz44-l0-inputs-release.py` | 1616 | 90703 | frozen | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` |
| `research/tz45-l0-rule-w.py` | 4299 | 233655 | frozen | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` |
| `research/tz46-capture-room.py` | 1644 | 88254 | frozen | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` |
| `research/tz49-live-host.py` | 2127 | 113254 | frozen | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` |
| `research/tz53-l1-account.py` | 3324 | 188378 | frozen | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` |
| `research/tz54-liq-guard.py` | 3323 | 188349 | frozen | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` |
| `research/tz55-liq-guard-v2.py` | 3323 | 188383 | frozen | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` |
| `research/tz66-liq-guard-v3.py` | 3323 | 188377 | frozen | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` |
| `research/tz68-liq-guard-v3-clean.py` | 3323 | 188399 | frozen | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` |
| `research/tz69-liq-guard-v3-panel.py` | 3323 | 188399 | frozen | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` |
| `research/tz56-k0-favourite.py` | 2269 | 116543 | frozen | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz57-k0-poly-second-look.py` | 751 | 40826 | frozen | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `research/tz58-kalshi-host.py` | 2359 | 118906 | frozen | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `research/tz59-k2-unit.py` | 537 | 25600 | frozen | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` |
| `research/tz62-km0-maker.py` | 895 | 50054 | frozen | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| `research/tz63a-k2-balance.py` | 793 | 40440 | frozen | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` |
| `docs/l1-sign.html` | 218 | 11846 | frozen | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` |
| `research/recorder/recorder.py` | 651 | 27821 | frozen | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` |
| `research/recorder/config.py` | 112 | 4773 | frozen | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` |
| `research/recorder/manifest.py` | 254 | 10002 | frozen | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` |
| `research/recorder/analyze.py` | 813 | 34705 | frozen | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` |
| `research/recorder/probe.py` | 227 | 9324 | frozen | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` |
| `research/recorder/selftest.py` | 573 | 30591 | frozen | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | frozen | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | frozen | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | frozen | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | frozen | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | frozen | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | frozen | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | frozen | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | frozen | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | frozen | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` |
| `deploy/systemd/l1-bot.service` | 29 | 1014 | frozen | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` |
| `engine/l1-bot.py` | 3656 | 188968 | frozen | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` |
| `deploy/systemd/liq-guard.service` | 30 | 1086 | frozen | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `guard/liq-guard.py` | 4693 | 266328 | frozen | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` |
| `deploy/systemd/k2-bot.service` | 30 | 1082 | frozen | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` |
| `engine/k2-bot.py` | 3012 | 160168 | frozen | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/km1-bot.py` | 3237 | 183942 | frozen | `361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24` |
| `engine/kalshi-attest.py` | 409 | 18997 | frozen | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` |
| `research/tz64-km1-unit.py` | 1027 | 57219 | frozen | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `research/tz71a-km1-v2.py` | 1046 | 58211 | frozen | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` |
| `deploy/systemd/km1-bot.service` | 32 | 1329 | frozen | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `deploy/systemd/kalshi-attest.service` | 24 | 1069 | frozen | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | frozen | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | frozen | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51834 | frozen | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2548 | 157438 | frozen | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19111 | frozen | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

---

## 1. Input

- **Read:** `CryptoTZ/TZ-72-km1-v3.md` (5,894 lines, 384,175 bytes) in full; `SYSTEM-MAP.md` revision `2026-12-07-d`
  (1,265 lines, 375,916 bytes, `ba77c2c7…`) — §0, and §1, §3, §5's row KM1, §6's rows, §7's items and §9's rows the
  header names; `BTC-EXECUTOR-INSTRUCTIONS.md`; TZ-71a's report for its form. `main` at `39ecf0a` after `git pull`
  (`Already up to date`): the map's revision is `cb3b1c8`, "Update SYSTEM-MAP.md", and this TZ's upload `39ecf0a`, "Add
  files via upload" — two commits of the Boss's (§6).
- **Staged by §0.1's script, unchanged — eight files, `864,016` bytes, each at the TZ's SHA-256** (`logs/01-stage.log`):

```
2026-12-07T11:13:10.267735449Z
/root/tz72-work/stage/b-deploy.sh 228 13279 63b5f880597739d859e251fa0f8483fb3d585c35d5c20caab45b191bed0b7a38 created
/root/tz72-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 created
/root/tz72-work/stage/engine/km1-bot.py 3595 210313 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 created
/root/tz72-work/stage/engine/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 created
/root/tz72-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz72-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz72-work/stage/research/tz72-km1-v3.py 1063 59536 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 created
/root/tz72-work/stage/v2/km1-bot.py 3237 183942 361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24 created
exit=0
```

- **Nothing was re-collected.** No dataset is read: KM1's state, orders and journal on the Kalshi host are read by its
  own modes alone (`status`, `unit`, `reprove`), and B-DEPLOY's reads print their fields as §2 item 6 allows.

---

## 2. Measurements

### 2.1 The Kalshi host — its access, its identity, its logins and the studio, before anything of this TZ's was installed

`logs/06-access.log` and `logs/07-copy.log`, whole:

```
2026-12-07T11:13:41.956253374Z
exit=0
256 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II btc-5m-twap executor, capture host to kalshi host (ED25519)
user root
identitiesonly yes
serveraliveinterval 15
hostkeyalias kalshi-host
identityfile /root/.ssh/kalshi-host
# Host kalshi-host found: line 10 
kalshi-host ED25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
# Host kalshi-host found: line 11 
kalshi-host RSA SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
# Host kalshi-host found: line 12 
kalshi-host ECDSA SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
vultr
root
work tree exit=1
km1 key-id exit=0
km1 ed25519.key exit=0
km1 ed25519.pub exit=0
km1 telegram-token exit=0
km1 chat-id exit=0
reader code exit=0
reader record exit=0
active enabled 
202414 0 active enabled 
361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/k2-bot-svc/k2-bot.py
KM1 stop record exit=1
failed
K2 stop record exit=0
     Avail
7643209728
```

```
2026-12-07T11:13:51.263817882Z
exit=0
scp exit=0
scp exit=0
83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  engine/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  engine/km1-bot.service
361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24  v2/km1-bot.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  research/tz72-km1-v3.py
63b5f880597739d859e251fa0f8483fb3d585c35d5c20caab45b191bed0b7a38  b-deploy.sh
  3595 210313 engine/km1-bot.py
  1063  59536 research/tz72-km1-v3.py
   228  13279 b-deploy.sh
  4886 283128 total
```

`40-host.log` — KH, before anything of this TZ's was installed (the Kalshi host, copied):

```
2026-12-07T11:14:01.375360906Z
[2026-12-07T11:14:01Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-07T11:14:01Z] KH1 Ubuntu 24.04 PASS
[2026-12-07T11:14:01Z] KH2 Python 3.12 PASS
[2026-12-07T11:14:01Z] KH3 not the capture host PASS
[2026-12-07T11:14:01Z] KH4 not the live host in Sofia PASS
[2026-12-07T11:14:01Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-07T11:14:01Z] KH PASS: 5 of 5
[2026-12-07T11:14:01Z] END host; peak 53862400 bytes; refused 0; lookups 0, requests 0
exit=0
```

`41-logins.log` — G-LOGINS, whole:

```
2026-12-07T11:14:05.140944152Z
[2026-12-07T11:14:05Z] K2 k2-bot.py logins, python 3.12.3
[2026-12-07T11:14:06Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 88241 lines
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:15:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:20:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:20:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:31:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:31:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:32:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:33:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:34:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:36:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:37:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:38:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:38:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:39:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:39:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:40:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:40:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:41:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:41:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:44:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:44:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:44:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:44:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:45:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T10:45:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:57:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:57:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:58:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:59:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T11:59:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:03:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:04:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:04:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:04:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:05:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:06:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:07:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:08:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:09:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:11:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:12:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:13:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:14:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:17:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:18:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:19:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:20:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:21:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:22:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-11-30T12:24:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-04T16:56:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:51:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:52:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:52:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:56:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:57:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:57:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:58:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:58:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:59:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T09:59:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:00:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:00:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:01:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:01:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:02:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:02:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:03:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:03:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:04:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:05:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:06:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:06:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:06:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:07:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:07:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:07:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:08:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:09:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:10:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:11:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:12:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:12:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:13:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:14:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:15:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:16:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:17:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:18:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:19:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:20:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:21:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:22:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:23:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:24:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:25:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:26:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:27:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:27:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:28:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:31:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T10:58:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T11:46:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T13:07:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T13:16:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T13:40:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T14:30:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T14:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T14:45:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T14:59:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T14:59:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T15:54:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T16:21:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T17:00:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:28:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:29:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:29:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:29:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T19:40:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:19:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:19:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:20:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:21:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:27:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:27:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:27:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:27:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:28:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:28:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:29:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:29:55Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:30:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:31:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:31:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:31:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:31:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:31:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:32:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:32:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:34:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:35:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:36:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:37:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:38:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:39:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:40:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:41:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:43:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:44:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:45:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T21:46:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-06T22:34:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T04:52:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:11:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:52Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:13:55Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:14:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] ACCEPTED 2026-12-07T11:14:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-07T11:14:06Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-07T11:11:07Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-07T04:52:14Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T22:34:38Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T19:40:17Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T17:00:13Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T16:21:32Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T15:54:22Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T14:59:22Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T14:59:08Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T14:45:03Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T14:35:30Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T14:30:04Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T13:40:38Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T13:16:38Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T13:07:36Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T11:46:51Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T10:58:57Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-06T10:06:46Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-12-04T16:56:10Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-12-07T11:14:06Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-07T11:14:06Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-12-07T11:14:06Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-07T11:14:06Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-07T11:14:06Z] L1 the journal holds this boot from its first minute PASS
[2026-12-07T11:14:06Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-07T11:14:06Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-07T11:14:06Z] L4 root's one authorized key the Executor's PASS
[2026-12-07T11:14:06Z] L5 no other account holds a key PASS
[2026-12-07T11:14:06Z] G-LOGINS PASS: 5 of 5; acceptances 333, foreign 0; sessions 180
[2026-12-07T11:14:06Z] END logins; peak 46170112 bytes; refused 0; lookups 0, requests 0
exit=0
```

`42-studio.log` — G-STUDIO at §0.6, whole:

```
2026-12-07T11:14:10.725791383Z
[2026-12-07T11:14:10Z] TZ-72 tz72-km1-v3.py studio , python 3.12.3
[2026-12-07T11:14:11Z] STUDIO installed True: studio-* users 7; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-07T11:14:11Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-07T11:14:11Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-07T11:14:11Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-07T11:14:11Z] STUDIO PASS (2) / keeps 6 GB: 7642226688 bytes available
[2026-12-07T11:14:11Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-07T11:14:11Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-07T11:14:11Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-07T11:14:11Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-07T11:14:11Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-07T11:14:11Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 7; breaching []; sudoers naming them []
[2026-12-07T11:14:11Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 35 commands, upgrades []
[2026-12-07T11:14:11Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-07T11:14:11Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-07T11:14:11Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-07T11:14:11Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-07T11:14:11Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-07T11:14:11Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-07T11:14:11Z] PEAK 21757952 bytes; refused by the hook 0; lookups 0, requests 0; exit 4
exit=4
```

`72-host-after.log` — KH at §3.5, whole:

```
2026-12-07T11:39:28.367160704Z
[2026-12-07T11:39:28Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-07T11:39:28Z] KH1 Ubuntu 24.04 PASS
[2026-12-07T11:39:28Z] KH2 Python 3.12 PASS
[2026-12-07T11:39:28Z] KH3 not the capture host PASS
[2026-12-07T11:39:28Z] KH4 not the live host in Sofia PASS
[2026-12-07T11:39:28Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-07T11:39:28Z] KH PASS: 5 of 5
[2026-12-07T11:39:28Z] END host; peak 53997568 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.2 KM1 — B-DEPLOY, `60-deploy.log` whole (the Kalshi host, copied)

Started by the Executor's line at 11:22:13 UTC (`logs/36-deploy-start.log`: `Running as unit: tz72-deploy.service`,
its invocation ID `8b76112e…`, `exit=0`); read by the session's background command every 60 s into
`logs/37-deploy-reads.log` until its last line read `B-DEPLOY END exit=0`, at its 18th read (§6).

```
2026-12-07T11:22:13.666Z B-DEPLOY BEGIN pid 420427
[2026-12-07T11:22:13Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-07T11:22:13Z] KH1 Ubuntu 24.04 PASS
[2026-12-07T11:22:13Z] KH2 Python 3.12 PASS
[2026-12-07T11:22:13Z] KH3 not the capture host PASS
[2026-12-07T11:22:13Z] KH4 not the live host in Sofia PASS
[2026-12-07T11:22:13Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-07T11:22:13Z] KH PASS: 5 of 5
[2026-12-07T11:22:13Z] END host; peak 53870592 bytes; refused 0; lookups 0, requests 0
[2026-12-07T11:22:14Z] TZ-72 tz72-km1-v3.py studio , python 3.12.3
[2026-12-07T11:22:14Z] STUDIO installed True: studio-* users 7; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-07T11:22:14Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-07T11:22:14Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-07T11:22:14Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-07T11:22:14Z] STUDIO PASS (2) / keeps 6 GB: 7642062848 bytes available
[2026-12-07T11:22:14Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-07T11:22:14Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-07T11:22:14Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-07T11:22:14Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-07T11:22:14Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-07T11:22:14Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 7; breaching []; sudoers naming them []
[2026-12-07T11:22:14Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 35 commands, upgrades []
[2026-12-07T11:22:14Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-07T11:22:14Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-07T11:22:14Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-07T11:22:14Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-07T11:22:14Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-07T11:22:14Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-07T11:22:14Z] PEAK 21626880 bytes; refused by the hook 0; lookups 0, requests 0; exit 4
2026-12-07T11:22:14.317Z B-DEPLOY G-STUDIO read: a condition fails - reported, not a gate of this run
/root/k2-bot-svc/k2-bot.py: OK
2026-12-07T11:22:14.373Z B-DEPLOY G-K2 before: failed, MainPID 0, its stop record: UNRECONCILED
2026-12-07T11:22:14.386Z B-DEPLOY KM1 before: MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-07T11:22:14Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-07T11:22:15Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 15431, 'crossed': 25, 'live': 147}; keys {'occupied': 147, 'owned': 297, 'free': 106}; scans 304; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-07T11:22:15Z] END status; peak 52850688 bytes; refused 0; lookups 0, requests 0
km1-bot.py: OK
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
km1-bot.py: OK
2026-12-07T11:22:15.759Z B-DEPLOY KM1 before: running, no hold
/root/kalshi-attest-svc/kalshi-attest.py: OK
/root/kalshi-attest-svc/tz58-kalshi-host.py: OK
/etc/systemd/system/kalshi-attest.service: OK
/etc/systemd/system/kalshi-attest.timer: OK
2026-12-07T11:22:15.766Z B-DEPLOY the reader: its four files as TZ-71a installed them
2026-12-07T11:22:15.797Z B-DEPLOY the reader: its timer Result=success ActiveState=active SubState=waiting UnitFileState=enabled its service Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=static 
2026-12-07T11:22:15.830Z B-DEPLOY the reader's record: http 200, keys 2, the attestation 2026-12-13T20:35:38Z, written 2026-12-07T10:23:50Z
2026-12-07T11:22:21.070Z B-DEPLOY KM1 stopped, exit=0: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-07T11:22:21.094Z B-DEPLOY G-STOP1 its last term event: {"cancel_all":204,"k":"term","resting_gone":2,"t":1796642540.67}
2026-12-07T11:22:21.113Z B-DEPLOY G-STOP1 PASS: its bids cancelled and read gone by its own shutdown; its passes of the scan 304
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
total 616
drwx------ 2 root root   4096 Dec  7 11:22 .
drwx------ 9 root root   4096 Dec  7 11:13 ..
-rw------- 1 root root 160168 Dec  6 10:09 k2-bot.py
-rw------- 1 root root 210313 Dec  7 11:22 km1-bot.py
-rw------- 1 root root   1329 Dec  6 10:09 km1-bot.service
-rw------- 1 root root 116543 Dec  6 10:09 tz56-k0-favourite.py
-rw------- 1 root root 118906 Dec  6 10:09 tz58-kalshi-host.py
2026-12-07T11:22:21.126Z B-DEPLOY G-REPROVE: the order path by KM1's own code - at most three bids placed and read resting, a cross refused, one cancelled - its own stop, its ledger
[2026-12-07T11:22:21Z] KM1 km1-bot.py reprove, python 3.12.3
[2026-12-07T11:22:21Z] MemAvailable read 1: 421879808 bytes, floor 230208000
[2026-12-07T11:22:21Z] available on /: 7642046464 bytes, floor 2247483648
[2026-12-07T11:22:22Z] Q1 the exchange trading PASS
[2026-12-07T11:22:22Z] Q2 this key restricted to subaccount 1: Kalshi's listing of subaccount balances holds its rows alone PASS
[2026-12-07T11:22:22Z] Q3 the unit's state: its start, B0 and ceiling PASS
[2026-12-07T11:22:22Z] Q4 a prove of an earlier code of KM1's read PASS PASS
[2026-12-07T11:22:22Z] Q5 no stop record stands PASS
[2026-12-07T11:22:22Z] Q6 the bot answers, its chat pinned PASS
[2026-12-07T11:22:22Z] G-REPROVE Q PASS: 6 of 6
[2026-12-07T11:23:51Z] PROVE bid on KXNFL3QSPREAD-26DEC07DALSEA-SEA8 no at 21/25: live
[2026-12-07T11:23:51Z] PROVE bid on KXNFLTDPROT-26DEC07DALSEA-DALJWILLIAMS33-2 no at 83/100: live
[2026-12-07T11:23:51Z] PROVE bid on KXNFLRECYDS-26DEC07DALSEA-SEAJSMITHNJIGBA11-170 no at 83/100: live
[2026-12-07T11:23:57Z] G-POST PASS
[2026-12-07T11:23:57Z] G-REST PASS
[2026-12-07T11:23:57Z] G-CROSS PASS
[2026-12-07T11:23:57Z] G-CANCEL PASS
[2026-12-07T11:23:57Z] G-STOP PASS
[2026-12-07T11:23:57Z] G-LEDGER PASS
[2026-12-07T11:23:57Z] REPROVE record prove-3.json: prior ['361887d23878', '800d956cd7f8']; bids [{'ticker': 'KXNFL3QSPREAD-26DEC07DALSEA-SEA8', 'side': 'no', 'price': '21/25', 'count': '1/10', 'status': 'live', 'series': 'KXNFL3QSPREAD', 'category': 'Sports'}, {'ticker': 'KXNFLTDPROT-26DEC07DALSEA-DALJWILLIAMS33-2', 'side': 'no', 'price': '83/100', 'count': '1/10', 'status': 'live', 'series': 'KXNFLTDPROT', 'category': 'Sports'}, {'ticker': 'KXNFLRECYDS-26DEC07DALSEA-SEAJSMITHNJIGBA11-170', 'side': 'no', 'price': '83/100', 'count': '1/10', 'status': 'live', 'series': 'KXNFLRECYDS', 'category': 'Sports'}]; cross ['crossed']; cancel {'reduced': '1/10', 'gone_reads': 2, 'final_reads': 1}; final reads 1, the cash less the unit's money 189/5000; ledger {'orders': 10681, 'pruned': 4926, 'fills': 299, 'settlements': 167, 'at_risk': '14531/1250'}
[2026-12-07T11:23:57Z] G-REPROVE PASS
[2026-12-07T11:23:57Z] END reprove; peak 96833536 bytes; refused 0; lookups 2, requests 413
[2026-12-07T11:23:57Z] KM1 km1-bot.py clear-stop, python 3.12.3
[2026-12-07T11:23:58Z] CLEARED the stop record reprove into /var/lib/km1-bot/stops/3-reprove.json; the chat read past 0 update(s)
[2026-12-07T11:23:58Z] END clear-stop; peak 54034432 bytes; refused 0; lookups 1, requests 1
2026-12-07T11:23:58.210Z B-DEPLOY started; read in 60 s
2026-12-07T11:24:58.284Z B-DEPLOY G-UNIT read: MainPID=421176 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-07T11:24:58Z] KM1 km1-bot.py unit start, python 3.12.3
[2026-12-07T11:24:58Z] UNIT start MainPID=421176 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=79859712 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-12-07 11:23:58 UTC
[2026-12-07T11:24:58Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-07T11:24:58Z] END unit; peak 54034432 bytes; refused 0; lookups 0, requests 0
[2026-12-07T11:24:58Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-07T11:25:00Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 15581, 'crossed': 26}; keys {'owned': 297, 'free': 253}; scans 305; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-07T11:25:00Z] END status; peak 53866496 bytes; refused 0; lookups 0, requests 0
2026-12-07T11:25:00.330Z B-DEPLOY G-UNIT its digest: slot 2026-12-07T06:00:00Z, mark {'n': 167, 'won': 144, 'result': '-16/625'}
2026-12-07T11:25:00.332Z B-DEPLOY G-UNIT PASS
2026-12-07T11:25:00.346Z B-DEPLOY G-LIVE read in 838 s
2026-12-07T11:38:58.364Z B-DEPLOY G-LIVE read: MainPID=421176 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-07T11:38:58Z] KM1 km1-bot.py unit live, python 3.12.3
[2026-12-07T11:38:58Z] UNIT live MainPID=421176 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=86474752 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-12-07 11:23:58 UTC
[2026-12-07T11:38:58Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-07T11:38:58Z] END unit; peak 54034432 bytes; refused 0; lookups 0, requests 0
[2026-12-07T11:38:58Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-07T11:38:59Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 15773, 'crossed': 26, 'live': 138}; keys {'owned': 300, 'free': 114, 'occupied': 138}; scans 308; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-07T11:38:59Z] END status; peak 53862400 bytes; refused 0; lookups 0, requests 0
2026-12-07T11:39:00.024Z B-DEPLOY G-LIVE the unit's passes of the scan: 308, 305 at its start
2026-12-07T11:39:00.048Z B-DEPLOY G-LIVE memory: MemAvailable 352460800; KM1 80293888 now, 86474752 at its peak; its anon 79564800; system.slice 236093440; the studio 365191168
2026-12-07T11:39:00.112Z B-DEPLOY G-LIVE its Telegram: 0 error(s) in its journal since its start - reported, not a gate of this run
2026-12-07T11:39:00.152Z B-DEPLOY G-LIVE PASS
/root/k2-bot-svc/k2-bot.py: OK
2026-12-07T11:39:00.215Z B-DEPLOY G-K2 PASS: K2 stopped as before, its stop record UNRECONCILED
2026-12-07T11:39:00.231Z B-DEPLOY the reader's timer: Result=success ActiveState=active SubState=waiting UnitFileState=enabled 
2026-12-07T11:39:00.234Z B-DEPLOY END exit=0
```

`70-status.log` and `71-unit.log` — §3.5, after G-LIVE, whole:

```
2026-12-07T11:39:21.901150640Z
[2026-12-07T11:39:22Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-07T11:39:23Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 15777, 'crossed': 26, 'live': 138}; keys {'occupied': 138, 'owned': 300, 'free': 114}; scans 308; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-07T11:39:23Z] END status; peak 53993472 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-12-07T11:39:27.284463286Z
[2026-12-07T11:39:27Z] KM1 km1-bot.py unit closing, python 3.12.3
[2026-12-07T11:39:27Z] UNIT closing MainPID=421176 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=86474752 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-12-07 11:23:58 UTC
[2026-12-07T11:39:27Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-07T11:39:27Z] END unit; peak 54145024 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.3 The self-tests

| self-test | where | its line | its peak |
|---|---|---|---|
| the instrument, staged, before its first use | the capture host, 11:13:15 UTC | `SELFTEST PASS: 37 checks, 37 passed; refused by the hook: 0` | `20,709,376` |
| the instrument, committed | the capture host, 11:14:43 UTC | `SELFTEST PASS: 37 checks, 37 passed; refused by the hook: 0` | `20,578,304` |
| KM1's third version | the capture host, 11:14:47 to 11:21:52 UTC, Python 3.12.3 under `nice -n 19` | `SELFTEST PASS: 137 checks` | `65,769,472` |
| KM1's third version | the Kalshi host, 11:14:48 to 11:21:58 UTC, Python 3.12.3, a scope of its own, `MemoryMax=192M`, `MemorySwapMax=0` | `SELFTEST PASS: 137 checks` | `80,465,920` |

No traceback in either KM1 log (`grep -c Traceback`: `0` and `0`). Their `SELFTEST`, `SCAN MEMORY` and closing lines:

```
[2026-12-07T11:13:15Z] SELFTEST PASS: 37 checks, 37 passed; refused by the hook: 0
[2026-12-07T11:13:15Z] PEAK 20709376 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-12-07T11:14:43Z] SELFTEST PASS: 37 checks, 37 passed; refused by the hook: 0
[2026-12-07T11:14:43Z] PEAK 20578304 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-12-07T11:14:47.627530532Z
[2026-12-07T11:21:10Z] SCAN MEMORY 24 pages of 1000 markets, 1950028 bytes a page: 24000 candidates held 11591637 bytes, 483.0 a candidate, the pass's peak 17470947; at 144 pages 75429132 bytes, its bound 96000000
[2026-12-07T11:21:51Z] SELFTEST PASS: 137 checks; peak 65769472 bytes; refused 0; lookups 0, requests 0
[2026-12-07T11:21:52Z] END selftest; peak 65769472 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-12-07T11:14:48.976617838Z
[2026-12-07T11:21:15Z] SCAN MEMORY 24 pages of 1000 markets, 1950028 bytes a page: 24000 candidates held 11591691 bytes, 483.0 a candidate, the pass's peak 17470767; at 144 pages 75429222 bytes, its bound 96000000
[2026-12-07T11:21:58Z] SELFTEST PASS: 137 checks; peak 80465920 bytes; refused 0; lookups 0, requests 0
[2026-12-07T11:21:58Z] END selftest; peak 80465920 bytes; refused 0; lookups 0, requests 0
exit=0
```

The `FAIL` lines inside both KM1 logs are printed by the flows the self-test runs in its own worlds — a `ready` short of
its cash, a reprove with a stop record standing — whose outcomes its checks assert; the run's last line is `SELFTEST
PASS: 137 checks`, `exit=0`.

### 2.4 The capture host — §0.3's and §3.5's reads, the room and its margin

`logs/03-host-gate.log`, whole (§0.3, 11:13:27 UTC):

```
Mon Dec  7 11:13:27 AM UTC 2026
1796642007
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     302200 kB
SwapTotal:       3174396 kB
SwapFree:        2243668 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8706019328
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
8
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
MainPID=441254
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=441351
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:13 UTC

MainPID=0
NRestarts=0
Id=btc-rewardbook-archive.service
ActiveState=inactive
UnitFileState=static
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Tue 2026-11-17 16:05:49 UTC

MainPID=441261
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=724256
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 18:39:20 UTC
disabled
exit=1
676623225	/var/lib/btc-rewardbook
834817293	/root/btc-forensics
75905256
3480
/root/.ssh/kalshi-host exit=0
1
/root/tz71a-work exit=1
/root/btc-5m-twap       39ecf0a [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/ecbda950-18a1-5360-b4a9-b406fc918f28/scratchpad
total 40
drwx------  8 root root  4096 Dec  7 04:46 .
drwx------ 55 root root 12288 Dec  7 04:46 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec  6 21:18 1c03c3cb-0973-48ed-bbbb-b31dfb74a844
drwx------  5 root root  4096 Dec  6 21:18 b178dc4e-e3ce-5cd9-95ee-d535c106c1a9
drwx------  3 root root  4096 Dec  7 04:46 bef1c43b-e77d-4c72-926f-fd2020f034ae
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  5 root root  4096 Dec  7 04:46 ecbda950-18a1-5360-b4a9-b406fc918f28
```

`logs/90-closing.log`, whole (§3.5, 11:39:52 UTC — §0.3's reads again, the Kalshi host's names, modes, sizes and
states, and contract §4.2's separation self-check):

```
# section 0.3's reads again
Mon Dec  7 11:39:52 AM UTC 2026
1796643592
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     161568 kB
SwapTotal:       3174396 kB
SwapFree:        2252400 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8642203648
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
8
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
MainPID=441254
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=441351
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:13 UTC

MainPID=0
NRestarts=0
Id=btc-rewardbook-archive.service
ActiveState=inactive
UnitFileState=static
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Tue 2026-11-17 16:05:49 UTC

MainPID=441261
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=724256
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 18:39:20 UTC
disabled
exit=1
711661251	/var/lib/btc-rewardbook
834817293	/root/btc-forensics
110676019
3480
/root/.ssh/kalshi-host exit=0
1
/root/tz71a-work exit=1
/root/btc-5m-twap       39ecf0a [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz72-work/wt      4b6af67 [tz-72-km1-v3]
/tmp/claude-0/-root-btc-5m-twap/ecbda950-18a1-5360-b4a9-b406fc918f28/scratchpad
total 32
drwx------  6 root root  4096 Dec  7 11:15 .
drwx------ 55 root root 12288 Dec  7 04:46 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec  7 04:46 bef1c43b-e77d-4c72-926f-fd2020f034ae
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  5 root root  4096 Dec  7 04:46 ecbda950-18a1-5360-b4a9-b406fc918f28
# the Kalshi host: names, modes, sizes and states
/etc/kalshi-bot:
total 32
drwx------   3 root root 4096 Nov 30 10:40 .
drwxr-xr-x 118 root root 4096 Dec  6 12:04 ..
-rw-------   1 root root   10 Nov 29 11:50 chat-id
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
drwx------   2 root root 4096 Dec  6 10:09 km1
-rw-------   1 root root   47 Nov 29 11:49 telegram-token

/etc/kalshi-bot/km1:
total 28
drwx------ 2 root root 4096 Dec  6 10:09 .
drwx------ 3 root root 4096 Nov 30 10:40 ..
-rw------- 1 root root   10 Dec  6 10:09 chat-id
-rw------- 1 root root  119 Nov 30 10:20 ed25519.key
-rw------- 1 root root  113 Nov 30 10:20 ed25519.pub
-rw------- 1 root root   37 Nov 30 10:31 key-id
-rw------- 1 root root   47 Dec  6 10:06 telegram-token

/root/kalshi-attest-svc:
total 148
drwx------ 2 root root   4096 Dec  6 21:27 .
drwx------ 9 root root   4096 Dec  7 11:13 ..
-rw------- 1 root root  18997 Dec  6 21:27 kalshi-attest.py
-rw------- 1 root root 118906 Dec  6 21:27 tz58-kalshi-host.py

/root/km1-bot-svc:
total 616
drwx------ 2 root root   4096 Dec  7 11:22 .
drwx------ 9 root root   4096 Dec  7 11:13 ..
-rw------- 1 root root 160168 Dec  6 10:09 k2-bot.py
-rw------- 1 root root 210313 Dec  7 11:22 km1-bot.py
-rw------- 1 root root   1329 Dec  6 10:09 km1-bot.service
-rw------- 1 root root 116543 Dec  6 10:09 tz56-k0-favourite.py
-rw------- 1 root root 118906 Dec  6 10:09 tz58-kalshi-host.py

/var/lib/kalshi-attest:
total 20
drwx------  2 root root 4096 Dec  7 11:23 .
drwxr-xr-x 56 root root 4096 Dec  6 21:27 ..
-rw-------  1 root root   65 Dec  7 11:23 attest.json
-rw-r--r--  1 root root 4380 Dec  7 11:23 service.log
MainPID=0
NRestarts=0
Id=k2-bot.service
ActiveState=failed
UnitFileState=enabled

MainPID=421176
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=0
NRestarts=0
Id=kalshi-attest.service
ActiveState=inactive
UnitFileState=static

Id=kalshi-attest.timer
ActiveState=active
UnitFileState=enabled
ssh exit=0
# contract section 4.2's separation self-check, after a fetch
fetch exit=0
$ git rev-list origin/main | grep -c 4b6af670abfb9c33813f2bf474a9775f42a9b0e1
0
$ git diff --name-only origin/main origin/tz-72-km1-v3
engine/km1-bot.py
research/tz72-km1-v3.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
```

**The room and its margin** (map §7 item 175): at §0.3, `avail` `8,706,019,328` and the reward book's stream files
`75,905,256`, less `7,300,000,000` and `445,535,636` — **`1,036,388,948` bytes**; at §3.5, `8,642,203,648` and
`110,676,019` — **`1,007,344,031`**; both above item 175's `1,000,000,000`, below TZ-71a's `1,044,104,381` (§6). The
six units this TZ leaves alone read the same MainPID, `NRestarts` `0` and states at both reads; `telemetry-watch.service`
`disabled`; TZ-71a's work tree absent (`exit=1`); the forensic store `3,480` files at both reads.

### 2.5 Every free-space and `MemAvailable` read, with its instant and its bound

| instant (UTC) | host, read | free bytes | bound | `MemAvailable` | bound |
|---|---|---|---|---|---|
| 11:10:49 | capture, §0.0 read 1 | `8,710,709,248` on `/var/lib` | `7,845,535,636` | `197,173,248` — short, read again | `201,432,000` |
| 11:11:49 | capture, §0.0 read 2, `ready=1` | `8,709,181,440` | `7,845,535,636` | `208,384,000` | `201,432,000` |
| 11:11:58 | capture, §0.0 run again, read 1 | `8,708,947,968` | `7,845,535,636` | `178,733,056` — short, read again | `201,432,000` |
| 11:12:58 | capture, §0.0 run again, read 2, `ready=1` | `8,707,633,152` | `7,845,535,636` | `214,327,296` | `201,432,000` |
| 11:13:27 | capture, §0.3 | `8,706,019,328` on `/var/lib` | `7,845,535,636` | `309,452,800` (`302,200 kB`) | `201,432,000` |
| 11:13:41 | Kalshi, §0.6 | `7,643,209,728` on `/` | `2,247,483,648` | — | — |
| 11:14:11 | Kalshi, G-STUDIO at §0.6, (2) | `7,642,226,688` on `/` | `6 GB`, item 233 (2) | — | — |
| 11:22:14 | Kalshi, G-STUDIO at B-DEPLOY step 0, (2) | `7,642,062,848` on `/` | `6 GB`, item 233 (2) | — | — |
| 11:22:21 | Kalshi, the reprove's floors | `7,642,046,464` on `/` | `2,247,483,648` (`DISK_FLOOR`) | `421,879,808` | `230,208,000` (`MEM_FLOOR`) |
| 11:39:00 | Kalshi, G-LIVE | — | — | `352,460,800` | none |
| 11:39:52 | capture, §3.5 | `8,642,203,648` on `/var/lib` | none at §3.5 | `165,445,632` (`161,568 kB`) | none at §3.5 |

KM1's `serve` reads its own floors at its start, in `service.log`, which this run does not read.

---

## 3. Publication

- **Branch** `tz-72-km1-v3`, from `origin/main` at `39ecf0a`; **commit `4b6af670abfb9c33813f2bf474a9775f42a9b0e1`** —
  the two files, `2 files changed, 1470 insertions(+), 49 deletions(-)`, each at §0.1's SHA-256
  (`logs/11-worktree.log`); pushed and read on `origin` (`logs/13-push.log`). **Pull request #67**, `TZ-72: KM1's third
  version`, open — not to be merged before the Architect's verdict (`logs/14-pr.log`).
- **On the Kalshi host, kept:** `/root/km1-bot-svc/km1-bot.py`, replaced `0600` at `83ad1562…`, its three frozen files
  and its unit file's copy unchanged (B-DEPLOY step 5, and `90-closing.log`'s listing); KM1's `/var/lib/km1-bot/`
  carried on — `prove-3.json`, the reprove's record, and `stops/3-reprove.json`, its stop moved into the history by
  `clear-stop`.

`logs/11-worktree.log`, `logs/13-push.log` and `logs/14-pr.log`, whole:

```
2026-12-07T11:14:18.794295538Z
Preparing worktree (new branch 'tz-72-km1-v3')
branch 'tz-72-km1-v3' set up to track 'origin/main'.
HEAD is now at 39ecf0a Add files via upload
83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  /root/tz72-work/wt/engine/km1-bot.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  /root/tz72-work/wt/research/tz72-km1-v3.py
 engine/km1-bot.py       |  456 +++++++++++++++++---
 research/tz72-km1-v3.py | 1063 +++++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 1470 insertions(+), 49 deletions(-)
```

```
2026-12-07T11:14:30.136825499Z
[tz-72-km1-v3 4b6af67] TZ-72: KM1's third version - its messages alone: the results digest three times a day, the attestation's reminders and its renewal, «Статус» without the list; engine/km1-bot.py, research/tz72-km1-v3.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 2 files changed, 1470 insertions(+), 49 deletions(-)
 create mode 100644 research/tz72-km1-v3.py
commit exit=0
remote: 
remote: Create a pull request for 'tz-72-km1-v3' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-72-km1-v3        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-72-km1-v3 -> tz-72-km1-v3
branch 'tz-72-km1-v3' set up to track 'origin/tz-72-km1-v3'.
push exit=0
4b6af670abfb9c33813f2bf474a9775f42a9b0e1	refs/heads/tz-72-km1-v3
4b6af670abfb9c33813f2bf474a9775f42a9b0e1
```

```
2026-12-07T11:14:36.642925641Z
Warning: 1 uncommitted change
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/67
exit=0
```

**Contract §4.2's separation self-check** (`logs/90-closing.log`, after a fetch), verbatim:

```
$ git rev-list origin/main | grep -c 4b6af670abfb9c33813f2bf474a9775f42a9b0e1
0
$ git diff --name-only origin/main origin/tz-72-km1-v3
engine/km1-bot.py
research/tz72-km1-v3.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
```

No Release: the TZ names none.

---

## 4. Gate

**G-DEPLOY PASS** — every gate from FINGERPRINT to G-K2 after read PASS (§5), G-STUDIO and the reader's read a report:
KM1 quotes the favourite from subaccount `1` by its third version, its reading carried on; its reading at every 100th
unit stays the next step of its track.

**G-REPROVE's bids:** `KXNFL3QSPREAD-26DEC07DALSEA-SEA8` `no` at `0.84`, `KXNFLTDPROT-26DEC07DALSEA-DALJWILLIAMS33-2`
`no` at `0.83` and `KXNFLRECYDS-26DEC07DALSEA-SEAJSMITHNJIGBA11-170` `no` at `0.83` — each Sports, `0.10` contract,
`live` and read resting; the cross — a post-only bid at the favourite's ask — refused, `crossed`; one bid cancelled by
its id, `reduced` `0.10`, read gone at read 2 and final at read 1; its own stop `reprove`; G-LEDGER at read 1, the cash
less the unit's money `189/5000` (`0.0378`), the ledger `10,681` orders kept — `4,926` pruned — `299` fills, `167`
settlements, at risk `14531/1250` (`11.6248`); prior codes `361887d23878` and `800d956cd7f8`; record `prove-3.json`.

**The reader's record:** Kalshi answered K2's key `200`, `2` keys listed; **the account's location attestation ends
2026-12-13T20:35:38Z**; written 2026-12-07T10:23:50Z by the reader's hourly run; its four files as TZ-71a installed them,
its timer `active`, `waiting`, `enabled`.

**KM1's reading, its passes of the scan and its digest's slot and mark, as B-DEPLOY and its `status` give them after
G-LIVE:** `reading {'n': 0, 'verdict': 'UNDECIDABLE'}`; scans `308` at G-LIVE and §3.5 — `305` at its start, `304` when
its second version stopped; its digest — **slot 2026-12-07T06:00:00Z, mark `{'n': 167, 'won': 144, 'result':
'-16/625'}`** (167 positions settled, 144 won, `−0.0256` USD); orders `closed` `15,777`, `crossed` `26`, `live`
`138`; keys `owned` `300`, `occupied` `138`, `free` `114`; `attestation read 403, reader, ends 2026-12-13T20:35:38Z`;
`hold None`; `stop None`.

| gate | deciding read | result |
|---|---|---|
| §0.0 | `ready=1`, twice; `mkdir` `exit=0` | PASS |
| SELFTEST, the instrument, before its first use | `37 of 37` | PASS |
| FINGERPRINT | `89 of 89` frozen rows equal, twice | PASS |
| H1 to H5, memory, disk | `8 of 8` | PASS |
| NUMBER, refs | `2 of 2`; `refs/heads/tz-72-km1-v3 absent`, twice | PASS |
| access, the copy | §0.6's reads; eight SHA-256 equal | PASS |
| KH | `5 of 5`, at §0.6, B-DEPLOY's start and §3.5 | PASS |
| G-LOGINS | `5 of 5`; acceptances 333, foreign 0; sessions 180 | PASS |
| G-STUDIO, a report | `14 of 15 conditions hold`, `exit=4`, at §0.6 and B-DEPLOY step 0 | reported |
| the branch | two files, the push, PR #67 | PASS |
| SELFTEST | the instrument's `37 of 37`; KM1's `137` on each host | PASS |
| G-K2 before | code `OK`; `failed`, its stop record `UNRECONCILED` | PASS |
| KM1 before | `active`, MainPID `202414`, no stop record; its code `361887d2…` `OK`; the staged bytes `OK`; its unit file `cmp` equal; no hold | PASS |
| the reader, read | its four files `OK`; timer `active`; record `http 200`, `keys 2`, end 2026-12-13T20:35:38Z | reported |
| G-STOP1 | `inactive`; `"cancel_all":204`, `"resting_gone":2` | PASS |
| the replacement | five files `OK` at the third version's SHA-256s | PASS |
| G-REPROVE | Q `6 of 6`; G-POST, G-REST, G-CROSS, G-CANCEL, G-STOP, G-LEDGER; `G-REPROVE PASS`; `CLEARED the stop record reprove` | PASS |
| G-UNIT | `active`, `enabled`, `SERVE start: `, `memory.low` `104857600`; its digest's slot a number and mark a record at the first read | PASS |
| G-LIVE | `active`, MainPID `421176` unchanged, `NRestarts` `0`, no stop record, scans `308` ≥ `305 + 2` | PASS |
| G-K2 after | code `OK`; `UNRECONCILED` as before | PASS |
| G-RESTORE | not run: no FAIL | — |
| the Kalshi host's logs | eight files, `cmp` equal | PASS |
| G-PRINT | `0` of each form in every log | PASS |

---

## 5. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit.

### V1 — §0.0, §0.1 and the instrument's self-test before its first use

`ready=1` at 11:11:49 and 11:12:58 UTC, each at its read 2, `mkdir` `exit=0` (`logs/00-ready.log`); eight `created`
lines at their SHA-256, `exit=0` (§1); `SELFTEST PASS: 37 checks, 37 passed; refused by the hook: 0`, peak
`20,709,376`, `exit=0` (`logs/01-selftest.log`, 11:13:15 UTC) — before `fingerprint`. Asserted by §0.0's block, §0.1's
script and the instrument's `mode_selftest`. `logs/00-ready.log`, whole — its first two lines the background command's
output, copied once the work tree existed; then the read run again under its `date -u` line:

```
ready=0: read 1 of 30; second 40249 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8710709248 bytes free on /var/lib, 7845535636 needed; MemAvailable 197173248, 201432000 needed; at 1796641849 2026-12-07T11:10:49Z
ready=1: read 2 of 30; second 40309 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8709181440 bytes free on /var/lib, 7845535636 needed; MemAvailable 208384000, 201432000 needed; at 1796641909 2026-12-07T11:11:49Z
2026-12-07T11:11:58.220157082Z
ready=0: read 1 of 30; second 40318 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8708947968 bytes free on /var/lib, 7845535636 needed; MemAvailable 178733056, 201432000 needed; at 1796641918 2026-12-07T11:11:58Z
ready=1: read 2 of 30; second 40378 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8707633152 bytes free on /var/lib, 7845535636 needed; MemAvailable 214327296, 201432000 needed; at 1796641978 2026-12-07T11:12:58Z
```

### V2 — FINGERPRINT

```
[2026-12-07T11:13:18Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-07T11:13:18Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-07T11:13:18Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-07T11:13:18Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-07T11:13:18Z] SYSTEM-MAP.md 1265 lines 375916 bytes sha256 ba77c2c74a7fee83e12b36f795825ba052d4ba2995aed6ee597a6b80ee758f14
[2026-12-07T11:13:18Z] FINGERPRINT PASS: revision 2026-12-07-d; anchors 6 of 6, 4 re-derived; rows 92: frozen 89 of 89 equal, tracked 2, reported 1
[2026-12-07T11:13:18Z] PEAK 22347776 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-12-07T11:14:25Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-07T11:14:25Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-07T11:14:25Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-07T11:14:25Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-07T11:14:25Z] SYSTEM-MAP.md 1265 lines 375916 bytes sha256 ba77c2c74a7fee83e12b36f795825ba052d4ba2995aed6ee597a6b80ee758f14
[2026-12-07T11:14:25Z] FINGERPRINT PASS: revision 2026-12-07-d; anchors 6 of 6, 4 re-derived; rows 92: frozen 89 of 89 equal, tracked 2, reported 1
[2026-12-07T11:14:25Z] PEAK 22380544 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### V3 — §0.3

**H1** `find` printed one path; **H2** `/dev/vda2`, `31612203008`, and `grep -c` `8`; **H3** `3.12.3`; **H4** four
paths; **H5** `/root/.ssh/kalshi-host exit=0` and `grep -c` `1`; **memory** `309,452,800` ≥ `201,432,000` at the first
read; **disk** `8,706,019,328` ≥ `7,845,535,636` — **eight of eight**, the shell's own reads (§2.4). TZ-71a's tree:
`/root/tz71a-work exit=1`.

### V4 — NUMBER and refs

```
2026-12-07T11:13:34.100093180Z
[2026-12-07T11:13:34Z] TZ-72 tz72-km1-v3.py number , python 3.12.3
[2026-12-07T11:13:34Z] origin/main 39ecf0ae1967478d7ae0386a3189d43c03990797: 163 paths under CryptoTZ/ and CryptoReports/; of the number TZ-72-: ['CryptoTZ/TZ-72-km1-v3.md'] and []
[2026-12-07T11:13:34Z] NUMBER PASS - 2 of 2
[2026-12-07T11:13:34Z] PEAK 20578304 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-12-07T11:13:34.162090722Z
[2026-12-07T11:13:34Z] TZ-72 tz72-km1-v3.py refs , python 3.12.3
[2026-12-07T11:13:34Z] REF 39ecf0ae1967478d7ae0386a3189d43c03990797	HEAD
[2026-12-07T11:13:34Z] REF 39ecf0ae1967478d7ae0386a3189d43c03990797	refs/heads/main
[2026-12-07T11:13:34Z] REFS HEAD                                     1
[2026-12-07T11:13:34Z] REFS refs/heads/main                          1
[2026-12-07T11:13:34Z] REFS refs/heads/tz-*                          42
[2026-12-07T11:13:34Z] REFS refs/pull/*/head                         65
[2026-12-07T11:13:34Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-07T11:13:34Z] REFS refs/tags/rewardbook-streams-*           191
[2026-12-07T11:13:34Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-07T11:13:34Z] REFS refs/tags/tz-64-k2-records               1
[2026-12-07T11:13:34Z] REFS 370 lines; refs/heads/tz-72-km1-v3 absent
[2026-12-07T11:13:34Z] PEAK 20578304 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

At §3.1, again: `NUMBER PASS - 2 of 2` and `REFS 370 lines; refs/heads/tz-72-km1-v3 absent`, each `exit=0`
(`logs/10-number.log`, `logs/10-refs.log`). Map §1's counts, read at 2026-11-30, differ — 42 `tz-*` heads, 65 pull
heads and 191 `rewardbook-streams-*` tags now: named, not BLOCKING (§0.5).

### V5 — §0.6, access and the copy

`R true` `exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; one `ED25519` key pinned,
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, RSA and ECDSA beside it; `root`, `work tree exit=1`, KM1's five
files `exit=0`; KM1 `202414 0 active enabled` at `361887d2…`, `KM1 stop record exit=1`; K2 `bbc0b7ef…`, `failed`, `K2
stop record exit=0`; `avail` `7,643,209,728` ≥ `2,247,483,648`; the reader's code and record `exit=0`, its timer `active
enabled`. The copy: `exit=0`, two `scp exit=0`, the eight SHA-256 and the three `wc -lc` lines equal to §0.1's (§2.1).

### V6 — KH, G-LOGINS, G-STUDIO

`KH PASS: 5 of 5`, `exit=0`; `G-LOGINS PASS: 5 of 5; acceptances 333, foreign 0; sessions 180`, `exit=0`; `G-STUDIO
FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run`, `exit=4`, each `STUDIO` line in §2.1 —
and again at B-DEPLOY step 0, `14 of 15`, `exit=4`, `G-STUDIO read: a condition fails - reported, not a gate of this
run` (§2.2).

### V7 — the branch

The two files at §0.1's SHA-256; `diff --stat` naming `engine/km1-bot.py` and `research/tz72-km1-v3.py` alone; the
push, `4b6af670abfb9c33813f2bf474a9775f42a9b0e1` read on `origin`; pull request #67 (§3).

### V8 — the self-tests

`SELFTEST PASS: 37 checks, 37 passed` (11:14:43 UTC); `SELFTEST PASS: 137 checks` on the capture host (11:21:51 UTC)
and on the Kalshi host in its scope (11:21:58 UTC), each with its `SCAN MEMORY` line (§2.3).

### V9 — B-DEPLOY

`G-STUDIO read: a condition fails - reported`; `G-K2 before: failed, MainPID 0, its stop record: UNRECONCILED`; `KM1
before` with its `status`; the staged bytes `OK`; `KM1 before: running, no hold`; the reader's four files `OK`, its
units and its record; `G-STOP1 PASS` with its `term` event `{"cancel_all":204,"k":"term","resting_gone":2,…}`; the
replacement's five `OK` lines; `G-REPROVE Q PASS: 6 of 6`, every gate line, the `REPROVE` line, `G-REPROVE PASS`;
`CLEARED the stop record reprove`; `G-UNIT its digest: slot 2026-12-07T06:00:00Z, mark {'n': 167, 'won': 144, 'result':
'-16/625'}`; `G-UNIT PASS`; `G-LIVE PASS` with the passes of the scan `308, 305 at its start`, its memory line and its
Telegram's line, `0` errors; `G-K2 PASS`; `B-DEPLOY END exit=0` (§2.2).

### V10 — §3.5

KM1's `status` and `unit closing` (§2.2); `KH PASS: 5 of 5` after (§2.1); the Kalshi host's logs copied, eight files,
`cmp exit=0`; G-PRINT `0` of each form; contract §4.2's separation self-check (§3).

```
2026-12-07T11:39:36.933667898Z
tar exit=0
remote sha exit=0
local sha exit=0
cmp exit=0
9dbd662c86d9d090db5a972a293b74e528f3ae1f8393af05a9c37613381489db  logs/40-host.log
19c35eb116fbc713322b70ec3c50cc5896fa7585cba99f297827fc25a9291a9d  logs/41-logins.log
36d46f3cc0361462a5e0a05d95498188a5f2ffdf308ea2c51952375a620e9491  logs/42-studio.log
5d4dc00d4c0107a76efe4e6165626874dd1213e8c45f6fa1a33b6e2b9d3f598f  logs/51-unit-selftest.log
f8751c760d4596715e66a7be365780dc11722474f8b3a4d634b7f7541dec5977  logs/60-deploy.log
1d4fee1efbfb7eda4eed98ae73ebad7fd2b174f4668a891eaadae39aab62b8cf  logs/70-status.log
51f753a09467a754f53bd6c2313c87db2d99e0ab1c0a6d0519a82c704c6750de  logs/71-unit.log
baa77eb1f6218d8dbe3ee08e08bb1e67294714bfe931ffc1f031e56554a5d1e3  logs/72-host-after.log
```

`logs/99-selfcheck.log`, G-PRINT, whole — `-` for the UUID in the four logs whose UUIDs are session directories' names:

```
logs/00-ready.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-stage.log ipv4 0 token 0 private-key 0 uuid 0
logs/02-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/03-host-gate.log ipv4 0 token 0 private-key 0 uuid -
logs/05-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/05-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/06-access.log ipv4 0 token 0 private-key 0 uuid 0
logs/07-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/11-worktree.log ipv4 0 token 0 private-key 0 uuid 0
logs/12-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/13-push.log ipv4 0 token 0 private-key 0 uuid 0
logs/14-pr.log ipv4 0 token 0 private-key 0 uuid 0
logs/20-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/21-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/30-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/32-reclaim-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/36-deploy-start.log ipv4 0 token 0 private-key 0 uuid 0
logs/37-deploy-reads.log ipv4 0 token 0 private-key 0 uuid 0
logs/80-kh-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/90-closing.log ipv4 0 token 0 private-key 0 uuid -
logs/99-selfcheck.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/40-host.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/41-logins.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/42-studio.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/51-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/60-deploy.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/70-status.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/71-unit.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/72-host-after.log ipv4 0 token 0 private-key 0 uuid 0
```

### V11 — §9

**The Kalshi host** (`logs/95-kh-reclaim.log`) — `tz72-deploy.service` read `inactive` first, then the removal, `exit=1`:

```
2026-12-07T11:40:13.395181898Z
# the Executor's read beyond the text, reading and changing nothing:
inactive
# section 9:
exit=1
```

**B-RECLAIM-SCRATCH** (§3.3): `scratch` named two `earlier` directories, both born 2026-12-06T21:18:10Z, and three live,
made by running `claude` processes; each earlier one reclaimed — `0` files kept of either — and removed, `exit=1`:

```
2026-12-07T11:14:51.725948608Z
[2026-12-07T11:14:51Z] TZ-72 tz72-km1-v3.py scratch /tmp/claude-0/-root-btc-5m-twap/ecbda950..., python 3.12.3
[2026-12-07T11:14:51Z] running 710109 started 2026-12-05T16:59:01Z claude
[2026-12-07T11:14:51Z] running 710121 started 2026-12-05T16:59:03Z claude
[2026-12-07T11:14:51Z] running 710143 started 2026-12-05T16:59:19Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-07T11:14:51Z] running 710166 started 2026-12-05T16:59:20Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-07T11:14:51Z] running 990375 started 2026-12-07T04:46:51Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-07T11:14:51Z] 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-07T11:14:51Z] 1c03c3cb-0973-48ed-bbbb-b31dfb74a844 born 2026-12-06T21:18:10Z: earlier
[2026-12-07T11:14:51Z] b178dc4e-e3ce-5cd9-95ee-d535c106c1a9 born 2026-12-06T21:18:10Z: earlier
[2026-12-07T11:14:51Z] bef1c43b-e77d-4c72-926f-fd2020f034ae born 2026-12-07T04:46:52Z: live, process [990375]
[2026-12-07T11:14:51Z] c561adbf-57c7-4438-8705-1efbc4db15e8 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-07T11:14:51Z] PEAK 20578304 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-12-07T11:14:59.790081020Z
[2026-12-07T11:14:59Z] TZ-72 tz72-km1-v3.py reclaim /tmp/claude-0/-root-btc-5m-twap/1c03c3cb..., python 3.12.3
[2026-12-07T11:14:59Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/1c03c3cb-0973-48ed-bbbb-b31dfb74a844, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-07T11:14:59Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3480 -> 3480 files
[2026-12-07T11:14:59Z] PEAK 20971520 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
2026-12-07T11:15:06.891532546Z
exit=1
2026-12-07T11:15:06.916211926Z
[2026-12-07T11:15:06Z] TZ-72 tz72-km1-v3.py reclaim /tmp/claude-0/-root-btc-5m-twap/b178dc4e..., python 3.12.3
[2026-12-07T11:15:06Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/b178dc4e-e3ce-5cd9-95ee-d535c106c1a9, an earlier session's directory of 9 files: nothing of it is kept
[2026-12-07T11:15:06Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3480 -> 3480 files
[2026-12-07T11:15:06Z] PEAK 20971520 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
2026-12-07T11:15:13.805281875Z
exit=1
```

**B-RECLAIM-OWN** — `S/reclaim.log`, whole, then the worktree's removal and the work tree's:

```
2026-12-07T11:43:28.296808323Z
[2026-12-07T11:43:28Z] TZ-72 tz72-km1-v3.py reclaim /root/tz72-work, python 3.12.3
[2026-12-07T11:43:28Z] reclaim: /root/tz72-work/wt skipped: no file but its HEAD's, and HEAD 4b6af670abfb9c33813f2bf474a9775f42a9b0e1 is its upstream's
[2026-12-07T11:43:28Z] R copied 91d490962896251ccfa242680b0b9a3f9d663f719e32a1227509fb0c994b1377 /root/btc-forensics/tz72-work--aux--assemble.py
[2026-12-07T11:43:28Z] R copied 75f1e59f4b9e32c0216091e87ef52fbbd2f4224b1e350061d3f2a3b98af48265 /root/btc-forensics/tz72-work--aux--fp-table.md
[2026-12-07T11:43:28Z] R copied 06ea284afcdaeb2605ce7dfb731fa826b8da1acfa8f1b0e1741f791e8877f6b3 /root/btc-forensics/tz72-work--aux--kh-local.sha
[2026-12-07T11:43:28Z] R copied 06ea284afcdaeb2605ce7dfb731fa826b8da1acfa8f1b0e1741f791e8877f6b3 /root/btc-forensics/tz72-work--aux--kh-remote.sha
[2026-12-07T11:43:28Z] R copied a2971aedcec8822596100b72a8b224c0618afd693ce2a598caae099229712c3b /root/btc-forensics/tz72-work--aux--last-read.txt
[2026-12-07T11:43:28Z] R copied 62c434ac855730f7d07b6d804bd719401e447eb2dcc5b618cf74109ae310c0b7 /root/btc-forensics/tz72-work--aux--report-template.md
[2026-12-07T11:43:28Z] R copied 9dbd662c86d9d090db5a972a293b74e528f3ae1f8393af05a9c37613381489db /root/btc-forensics/tz72-work--kh--logs--40-host.log
[2026-12-07T11:43:28Z] R copied 19c35eb116fbc713322b70ec3c50cc5896fa7585cba99f297827fc25a9291a9d /root/btc-forensics/tz72-work--kh--logs--41-logins.log
[2026-12-07T11:43:28Z] R copied 36d46f3cc0361462a5e0a05d95498188a5f2ffdf308ea2c51952375a620e9491 /root/btc-forensics/tz72-work--kh--logs--42-studio.log
[2026-12-07T11:43:28Z] R copied 5d4dc00d4c0107a76efe4e6165626874dd1213e8c45f6fa1a33b6e2b9d3f598f /root/btc-forensics/tz72-work--kh--logs--51-unit-selftest.log
[2026-12-07T11:43:28Z] R copied f8751c760d4596715e66a7be365780dc11722474f8b3a4d634b7f7541dec5977 /root/btc-forensics/tz72-work--kh--logs--60-deploy.log
[2026-12-07T11:43:28Z] R copied 1d4fee1efbfb7eda4eed98ae73ebad7fd2b174f4668a891eaadae39aab62b8cf /root/btc-forensics/tz72-work--kh--logs--70-status.log
[2026-12-07T11:43:28Z] R copied 51f753a09467a754f53bd6c2313c87db2d99e0ab1c0a6d0519a82c704c6750de /root/btc-forensics/tz72-work--kh--logs--71-unit.log
[2026-12-07T11:43:28Z] R copied baa77eb1f6218d8dbe3ee08e08bb1e67294714bfe931ffc1f031e56554a5d1e3 /root/btc-forensics/tz72-work--kh--logs--72-host-after.log
[2026-12-07T11:43:28Z] R copied 6ff43ea1c8eba8078799b71d1922959fb7314527e8e484682a1dcd41287e580c /root/btc-forensics/tz72-work--logs--00-ready.log
[2026-12-07T11:43:28Z] R copied f475700a7e5451d1708b31aa01d6621cd3130adab0624a17733c002de56125ce /root/btc-forensics/tz72-work--logs--01-selftest.log
[2026-12-07T11:43:28Z] R copied 7a74a301eb24d6002d637e6148930979e346f81215c28626345c4409408eda13 /root/btc-forensics/tz72-work--logs--01-stage.log
[2026-12-07T11:43:28Z] R copied aaaf0bbef660d7f79cd09afdf322de437fd310d349b8b48fceb228218035e245 /root/btc-forensics/tz72-work--logs--02-fingerprint.log
[2026-12-07T11:43:28Z] R copied c57a337d100411682fd7454c762c6be9426f2f6f4df26eb4b36f01ca2d8656e5 /root/btc-forensics/tz72-work--logs--03-host-gate.log
[2026-12-07T11:43:28Z] R copied 38590312764563a657391d468dc3c468648599603d54b221fed2673d29400d31 /root/btc-forensics/tz72-work--logs--05-number.log
[2026-12-07T11:43:28Z] R copied 34eb7280c213006fb9a1e633a54650606853e40f08a864f26a3099da1232f42e /root/btc-forensics/tz72-work--logs--05-refs.log
[2026-12-07T11:43:28Z] R copied c4d2dbec592ff9f337ce8d1842b01ade703263c129d3860d2edb917752569270 /root/btc-forensics/tz72-work--logs--06-access.log
[2026-12-07T11:43:28Z] R copied e44a5366b0eaae1fe02215afdb4b30de00568852b1e81c5d4cbe20e9db8c1457 /root/btc-forensics/tz72-work--logs--07-copy.log
[2026-12-07T11:43:28Z] R copied a5e63b27d6e7207f6b8111107fe238ad75317f6a9f2fe35b471bd996e57b68d8 /root/btc-forensics/tz72-work--logs--10-number.log
[2026-12-07T11:43:28Z] R copied 236658620c9e86ce65c22b0ebd1c6c7a76733034fa909d216b71cae31cc2f216 /root/btc-forensics/tz72-work--logs--10-refs.log
[2026-12-07T11:43:28Z] R copied ea1ef0df7b0463717f0b5615c83f5fbab439ba458a648ff0d035f837c064d586 /root/btc-forensics/tz72-work--logs--11-worktree.log
[2026-12-07T11:43:28Z] R copied 5296da4701a9437992c1d6bb90bb25365f612bd80e62640f1b4ea655462027d5 /root/btc-forensics/tz72-work--logs--12-fingerprint.log
[2026-12-07T11:43:28Z] R copied 5d429066dd48ebe1f500868e12c684573b659a11cf35f54fee120ee2bd63c275 /root/btc-forensics/tz72-work--logs--13-push.log
[2026-12-07T11:43:28Z] R copied 2c1c603c7106d1bdf885e784eb0d69c4982fab01d7a51a1f29c11057328ee2c1 /root/btc-forensics/tz72-work--logs--14-pr.log
[2026-12-07T11:43:28Z] R copied cdb5763fb19d36d3d2d5cdd79e9dac2238050748567078cdeb7cd6d7a981c5a9 /root/btc-forensics/tz72-work--logs--20-selftest.log
[2026-12-07T11:43:28Z] R copied 7edc23cbb1cc41c3010144ab8c72e0483d0128da20fb7e7a0bb08e4df12d9a11 /root/btc-forensics/tz72-work--logs--21-unit-selftest.log
[2026-12-07T11:43:28Z] R copied b6fa6fc1224cf4665350a00679009b8dce46a1bf0cd57ac41a9aef58dee39f9b /root/btc-forensics/tz72-work--logs--30-scratch.log
[2026-12-07T11:43:28Z] R copied 170bd4d3319caf7e7aebeee6b2830968c7a3d194a7ca23262a3d182bc6cc1a46 /root/btc-forensics/tz72-work--logs--32-reclaim-scratch.log
[2026-12-07T11:43:28Z] R copied 240604c62c025b130c1f654845f94146ec3243acf4b59b3154428b4a23bb9b2c /root/btc-forensics/tz72-work--logs--36-deploy-start.log
[2026-12-07T11:43:28Z] R copied cc7b10fb7fe661052cc0e870b1d1c7526d259a1742947b9fc716459c35b1a873 /root/btc-forensics/tz72-work--logs--37-deploy-reads.log
[2026-12-07T11:43:28Z] R copied 029fc9ba0eafa8744513c574870543772994d654eb804d8c6545d6e2870bd4ab /root/btc-forensics/tz72-work--logs--80-kh-copy.log
[2026-12-07T11:43:28Z] R copied 3d930b7c3d21746de0a90ea40dafb828bc21c20fca782b7e72265b48bc764c43 /root/btc-forensics/tz72-work--logs--90-closing.log
[2026-12-07T11:43:28Z] R copied 72f17674ae4078167aa55c6559a766ba9fdbbdbd7a81e27f3fe5f80696854263 /root/btc-forensics/tz72-work--logs--95-kh-reclaim.log
[2026-12-07T11:43:28Z] R copied 95a1b993698a0bb4787ffb84c8dd8baf7e69779b21fe4f0055542f135b6e424c /root/btc-forensics/tz72-work--logs--99-selfcheck.log
[2026-12-07T11:43:28Z] R copied 63b5f880597739d859e251fa0f8483fb3d585c35d5c20caab45b191bed0b7a38 /root/btc-forensics/tz72-work--stage--b-deploy.sh
[2026-12-07T11:43:28Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz72-work--stage--engine--k2-bot.py
[2026-12-07T11:43:28Z] R copied 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 /root/btc-forensics/tz72-work--stage--engine--km1-bot.py
[2026-12-07T11:43:28Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz72-work--stage--engine--km1-bot.service
[2026-12-07T11:43:28Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz72-work--stage--engine--tz56-k0-favourite.py
[2026-12-07T11:43:28Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz72-work--stage--engine--tz58-kalshi-host.py
[2026-12-07T11:43:28Z] R copied 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 /root/btc-forensics/tz72-work--stage--research--tz72-km1-v3.py
[2026-12-07T11:43:28Z] R copied 361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24 /root/btc-forensics/tz72-work--stage--v2--km1-bot.py
[2026-12-07T11:43:28Z] RECLAIM PASS: 47 files considered, 47 copied, 0 already held; the forensic store 3480 -> 3527 files
[2026-12-07T11:43:28Z] PEAK 21102592 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
# git -C /root/btc-5m-twap worktree remove /root/tz72-work/wt
exit=0
# cd / && rm -rf /root/tz72-work
exit=0
exit=1
# git -C /root/btc-5m-twap worktree list
/root/btc-5m-twap       39ecf0a [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

The forensic store held `3,480` files before this run's §3.3 and B-RECLAIM-OWN and `3,527` after: §3.3 copied none, B-RECLAIM-OWN the work tree's `47` files named above — every log of both hosts, the stage's eight files and `aux/`'s — each by exclusive create under its SHA-256. The session's own scratchpad directory, which holds `reclaim.log`, is the next TZ's to reclaim (map §7 item 150).

---

## 6. What could not be implemented as written

**G-STUDIO read `exit=4` — the condition that failed, for the Boss to give the studio's architect** (map §7 item 233;
the same read at §0.6, 11:14:11 UTC, and at B-DEPLOY step 0, 11:22:14 UTC):

- **(2) Docker's root and the studio's data off `/`:** read `/srv/studio/docker` and `/var/lib/studio` on the root file
  system, not on a fixed-size file system of their own. `/` held `7,642,062,848` bytes free at B-DEPLOY's read, above
  (2)'s `6 GB`, which passed — **but `6,421,282,816` bytes less than the `14,064,492,544` TZ-71a read at 21:27 UTC on
  2026-12-06**, about fourteen hours before; over this run's own reads, 11:13:41 to 11:22:21 UTC, `/` fell `1,163,264`
  bytes. KM1 stops itself at `2,247,483,648` bytes free on `/` (`DISK_FLOOR`).

The fourteen other conditions read PASS — (1) among them, the slice at `400M`/`450M` judged at or under item 233's, as
item 242 accepted it. Printed and not judged, as §0.6 says: the boot `2026-11-28T13:23:40Z`, `uninstall []`, and the
studio's eleven units.

**G-LOGINS read PASS: no key need be deleted. G-RESTORE did not run: KM1 runs its third version. KM1 had no stop record
at §0.6.**

1. **Blocks:** nothing was refused by the session's classifier, and the Boss ran nothing — B-RECLAIM-SCRATCH, B-DEPLOY,
   the Kalshi host's reclaim and B-RECLAIM-OWN the Executor ran.
2. **The upload:** the header asks for one upload of this file and the map; `main` holds two commits of the Boss's —
   `cb3b1c8`, "Update SYSTEM-MAP.md", the map's revision `2026-12-07-d`, and `39ecf0a`, "Add files via upload", this
   file. FINGERPRINT and NUMBER read both as required.
3. **Commands beyond the text, each reading and changing nothing — most of them not logged, a departure from §3's
   rule that such a command goes into its step's log:** `date -u`, `git log -1`, `git status --short`, `git show
   --stat HEAD`, `ls`, `wc` and `grep -n '^#'` of the TZ, the map and the contract, and `sed` and `cat` of them; `ps
   -eo pid,rss,comm` and `grep` of `/proc/meminfo` after §0.0's first short read; `cat` of the background commands'
   output files; `tail` and `grep` of `21-unit-selftest.log` while it ran and after (`grep -c Traceback` `0`); on the
   Kalshi host by `R`, `tail -n 2` and `tail -n 3` of `51-unit-selftest.log`, `grep -c Traceback` (`0`), `grep "SCAN
   MEMORY"`, `head -n 1`, and a poll every 30 s of its `SELFTEST`, `FAIL` and `exit=` lines while both KM1 self-tests
   ran; `git ls-remote origin refs/heads/tz-72-km1-v3` before B-DEPLOY; a poll every 45 s of `60-deploy.log`'s gate
   lines by `R 'grep -E …'` while B-DEPLOY ran, and one `grep -vE` of it whole at 11:25; one `R true` while this
   report was written; `systemctl is-active tz72-deploy.service` (`inactive`), logged in `95-kh-reclaim.log` before the
   removal; `grep` of the logs for long hexadecimal strings — the invocation ID `36-deploy-start.log` prints, masked
   here as `8b76112e…`, and SHA-256 and commit hashes; `wc`, `grep`, `sed`, `awk` and `cat` of this run's logs and of
   TZ-71a's report to write this one.
4. **Additions to the logs:** `00-ready.log` opens with the first read's two `ready=` lines as the background command
   printed them, before the read run again under its `date -u` line; `date -u` lines and `exit=` lines echoed after the
   TZ's commands in `01-stage.log`, `01-selftest.log`, the number, refs and fingerprint logs, `11-worktree.log`,
   `13-push.log` (with `git rev-parse HEAD` beside `ls-remote`), `14-pr.log`, `20-` and `21-…selftest.log`,
   `32-reclaim-scratch.log`, `36-deploy-start.log` (`ssh exit=`) and `80-kh-copy.log` (`tar`, the two `sha` and `cmp`
   exits and the local list); `06-access.log` and `07-copy.log` open with a `date -u` line; `90-closing.log` carries
   three `#` headers, the fetch's `exit=` and the separation self-check's commands echoed; `37-deploy-reads.log` is the
   session's loop's — each read headed by its `date -u` line and closed by `ssh exit=`, eighteen reads, the last ending
   `B-DEPLOY END exit=0`.
5. **Files under `aux/`:** `last-read.txt`, §3.4's last read; `fp-table.md`, §0's table; this report's template and
   `assemble.py`; `kh-remote.sha` and `kh-local.sha`, §3.5's comparison. Copied into the forensic store with the logs
   (§9).
6. **The waits:** §0.0's reads, KM1's self-tests on both hosts and §3.4's reads ran as background commands of the
   session; §3.4's loop read every 60 s, bounded at 7,140 s, and ended at its 18th read. The session's watchers —
   polls of §0.0's log, of the self-tests' logs and of `60-deploy.log` — wrote nothing on either host.
7. **The pull request's body** carries the session's attribution line beneath the text §3.1 gives; the commit, the
   trailer §3.1 allows. The commit's committer is the capture host's default identity, as in earlier TZs.
8. **`diff --stat` against C3:** git counts `engine/km1-bot.py`'s change as `407` insertions and `49` deletions, where
   §10 C3 counts `50` lines replaced and `408` inserted; both give its `3,595` lines from `3,237` — the diff algorithm
   pairs one line otherwise. `diff --stat` names the two files alone, as §3.1 requires.
9. **KM1's first digest:** G-UNIT read slot 2026-12-07T06:00:00Z — the slot it started in, taken as sent (`run`) — so the
   first results digest is due at 12:00 UTC, 16:00 in Batumi, its "since the last" counting from the mark `n 167, won
   144, result −0.0256 USD`. This run reads no message of Telegram's: its timing live is the Boss's to read in his chat
   (§1.7). G-LIVE counted `0` Telegram errors in KM1's journal since its start.
10. **KM1 down:** its second version's `term` event at 11:22:20.67 UTC, `resting_gone` `2`; the reprove's bids resting
    from 11:23:51 to its stop at 11:23:57; the third version started at 11:23:58 — about one minute and thirty-seven
    seconds without KM1's own bids. **Bids resting: 147 before this run, 138 at §3.5**; keys owned 297 then 300.
11. **KM1's memory, deciding no gate:** its unit's `MemoryPeak` `79,859,712` bytes at G-UNIT and `86,474,752` at G-LIVE
    and §3.5, `anon` `79,564,800` at G-LIVE — against `MemoryMax` `192M` and the second version's `74,559,488`; the
    reprove, run outside the unit, peaked at `96,833,536` bytes by its own count. At G-LIVE the studio's slice held
    `365,191,168` bytes and the host `352,460,800` available.
12. **The capture host's margin** read `1,036,388,948` bytes at §0.3 and `1,007,344,031` at §3.5, above item 175's
    `1,000,000,000` and below TZ-71a's `1,044,104,381`: the reward book's stream files grew from `75,905,256` to
    `110,676,019` bytes during the run, its archive's next run at 13:30:20 UTC. **`MemAvailable` at §3.5 read
    `165,445,632`**, under §0.0's and §0.3's `201,432,000`, which binds no read at §3.5.
13. **`systemctl show` prints its properties in its own order:** `06-access.log`'s KM1 line reads `202414 0 active
    enabled` — MainPID, `NRestarts`, `ActiveState`, `UnitFileState`. K2's unit reads `failed`: not `active`, as §0.6
    and G-K2 require.
14. **Seen in §3.5's listing, deciding nothing:** the reader's `/var/lib/kalshi-attest/service.log` is `0644`, its
    `attest.json` `0600` — TZ-71a's install, untouched by this run.
