# TZ-63a report — K2 on its own subaccount's cash: G-K2FIX PASS; K2's records published

**Reading: G-K2FIX PASS.** Every gate from FINGERPRINT to G-LIVE read PASS. K2 runs its new code,
`engine/k2-bot.py` at `bbc0b7ef…`, which reads subaccount `0`'s cash from its own row of Kalshi's listing of
subaccount balances. The code proved itself over K2's state with the Boss's «Стоп» (G-REPROVE PASS, drill 46.5 s),
and K2 was started again: active since 12:05:44 UTC on 2026-11-30, `NRestarts` `0`, 276 passes of the scan at
G-LIVE against 273 before the run. **G-REPROVE's balance:** subaccount `0`'s row `28.246200`, the other
subaccounts' rows `50.000000`, the `balance_breakdown` of a read naming none `78.246200`, the top-level
`balance_dollars` of a read naming subaccount `0` and shard `0` `28.246200`. **G-LEDGER PASS at read 1, difference
`0.073400`.** **The records:** G-RECORDS PASS (11 files, every count `0`), G-UPLOAD PASS and G-DOWNLOAD PASS (12 assets,
12 equal) — Release `tz-63a-k2-records`. Pull request #61 replaces pull request #60, which is closed unmerged.
**TZ-64, KM1's unit, is written on this report** (TZ-63a §4.1).

Executor model: Claude Opus 5.5, as the TZ names. Begun at 11:56:57 UTC on Monday 2026-11-30, outside both of
§0.0's windows.

---

## 0. Fingerprint

Read from `SYSTEM-MAP.md` §0 at 11:57:26 UTC by `I0 fingerprint` (`logs/02-fingerprint.log`), and again at
11:58:51 UTC by `I fingerprint` from the committed instrument on the branch (`logs/12-fingerprint.log`).

- Revision string: **`2026-11-30-c`**, as TZ-63a's header requires.
- Anchors: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
  `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`,
  `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`: **6 of 6 equal. `A2`, `A4`, `A5` and `A6` were re-derived** from their files.

`logs/02-fingerprint.log`, its last lines:

```
[2026-11-30T11:57:26Z] advisor/RULE-ADV-3.txt                               33 lines     3203 bytes ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169 frozen equal
[2026-11-30T11:57:26Z] advisor/adv3.py                                     895 lines    51834 bytes 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 frozen equal
[2026-11-30T11:57:26Z] advisor/adv3-bot.py                                2548 lines   157438 bytes c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11 frozen equal
[2026-11-30T11:57:26Z] advisor/selftest-adv3.py                            256 lines    19111 bytes 6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398 frozen equal
[2026-11-30T11:57:26Z] .gitignore                                            5 lines      252 bytes 9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b tracked
[2026-11-30T11:57:26Z] SYSTEM-MAP.md 1211 lines 301066 bytes sha256 1e443077c762e247496051a1355879547b36e2d136af514380fabb6489f08a22
[2026-11-30T11:57:26Z] FINGERPRINT PASS: revision 2026-11-30-c; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1
[2026-11-30T11:57:26Z] PEAK 19660800 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`logs/12-fingerprint.log`, the anchors, `engine/k2-bot.py`'s row on the primary checkout (`main`'s), the map and the verdict:

```
[2026-11-30T11:58:51Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-11-30T11:58:51Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-11-30T11:58:51Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-11-30T11:58:51Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-11-30T11:58:51Z] engine/k2-bot.py                                   2777 lines   143294 bytes 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c frozen equal
[2026-11-30T11:58:51Z] SYSTEM-MAP.md 1211 lines 301066 bytes sha256 1e443077c762e247496051a1355879547b36e2d136af514380fabb6489f08a22
[2026-11-30T11:58:51Z] FINGERPRINT PASS: revision 2026-11-30-c; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1
[2026-11-30T11:58:51Z] PEAK 19136512 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

**The map:** `SYSTEM-MAP.md`, 1,211 lines, 301,066 bytes,
`1e443077c762e247496051a1355879547b36e2d136af514380fabb6489f08a22`, the `reported` row.

**Every file of the map's §0 table**, 80 rows besides the map's own, as `fingerprint` printed them (`wc -l`
lines, bytes, SHA-256). Of them, 78 are `frozen` and equal to the map, and 2 are `tracked`:

| path | lines | bytes | SHA-256 | status |
|---|---|---|---|---|
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | frozen, equal |
| `research/twap-divergence.py` | 1135 | 50928 | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` | frozen, equal |
| `research/selftest-twap-divergence.py` | 376 | 16736 | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` | frozen, equal |
| `research/tz02-distribution.py` | 334 | 14511 | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` | tracked |
| `research/pfair.py` | 441 | 19357 | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` | frozen, equal |
| `research/selftest-pfair.py` | 619 | 32559 | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` | frozen, equal |
| `research/tz06-calibration.py` | 577 | 27138 | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` | frozen, equal |
| `research/tz07a-variance-time.py` | 623 | 28414 | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` | frozen, equal |
| `research/tz07b-settlement-dispersion.py` | 515 | 24926 | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` | frozen, equal |
| `research/tz08a-out-of-sample.py` | 745 | 38822 | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` | frozen, equal |
| `research/tz09-disk-inventory.py` | 894 | 41004 | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` | frozen, equal |
| `research/tz10b-sigma-or-link.py` | 1224 | 61018 | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` | frozen, equal |
| `research/tz11a-student-link.py` | 1231 | 64732 | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` | frozen, equal |
| `research/tz12-sized-gate.py` | 1157 | 61637 | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` | frozen, equal |
| `research/tz13-sized-gate-test3.py` | 1074 | 53901 | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` | frozen, equal |
| `research/tz14-quote-inventory.py` | 2124 | 109972 | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` | frozen, equal |
| `research/tz15-phase2-gate.py` | 1517 | 73799 | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` | frozen, equal |
| `research/tz16a-phase2-decisive-gate.py` | 2198 | 111192 | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` | frozen, equal |
| `research/tz17-settlement-chain.py` | 1102 | 38622 | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` | frozen, equal |
| `research/tz18a-chainbook-capture.py` | 1683 | 69517 | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` | frozen, equal |
| `research/tz20-capture-under-systemd.py` | 771 | 36528 | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` | frozen, equal |
| `research/tz21-recorder-memory.py` | 1284 | 59009 | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` | frozen, equal |
| `research/tz23-maker-m0.py` | 1184 | 54885 | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` | frozen, equal |
| `research/tz24-nesting-b2.py` | 1535 | 76142 | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` | frozen, equal |
| `research/tz26-nesting-b3-capture.py` | 2492 | 118466 | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` | frozen, equal |
| `research/tz27-pairbook-archive.py` | 2078 | 106284 | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` | frozen, equal |
| `research/tz28-pairbook-archive-timer.py` | 1438 | 74576 | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` | frozen, equal |
| `research/tz29-maker-m0-second-look.py` | 1225 | 68959 | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` | frozen, equal |
| `research/tz30-nesting-b3-measure.py` | 2518 | 131119 | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` | frozen, equal |
| `research/tz31-who-earns.py` | 1523 | 84775 | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` | frozen, equal |
| `research/tz32-our-quoting.py` | 2576 | 138209 | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` | frozen, equal |
| `research/tz33-reward-book-capture.py` | 3542 | 175160 | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` | frozen, equal |
| `research/tz34-rewardbook-archive-timer.py` | 1791 | 99388 | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` | frozen, equal |
| `research/tz35-advisor-deploy.py` | 802 | 42049 | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` | frozen, equal |
| `research/tz36-advisor-trust.py` | 582 | 32925 | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` | frozen, equal |
| `research/tz37-capital-allocation.py` | 808 | 51269 | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` | frozen, equal |
| `research/tz38-adv3-pit-validation.py` | 1782 | 90181 | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` | frozen, equal |
| `research/tz39-advisor-checks.py` | 1139 | 73892 | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` | frozen, equal |
| `research/tz40-advisor-strong.py` | 1436 | 95474 | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` | frozen, equal |
| `research/tz42-advisor-registry.py` | 2088 | 134077 | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` | frozen, equal |
| `research/tz43-l0-our-quote.py` | 3056 | 152905 | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` | frozen, equal |
| `research/tz44-l0-inputs-release.py` | 1616 | 90703 | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` | frozen, equal |
| `research/tz45-l0-rule-w.py` | 4299 | 233655 | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` | frozen, equal |
| `research/tz46-capture-room.py` | 1644 | 88254 | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` | frozen, equal |
| `research/tz49-live-host.py` | 2127 | 113254 | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` | frozen, equal |
| `research/tz53-l1-account.py` | 3324 | 188378 | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` | frozen, equal |
| `research/tz54-liq-guard.py` | 3323 | 188349 | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` | frozen, equal |
| `research/tz55-liq-guard-v2.py` | 3323 | 188383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | frozen, equal |
| `research/tz56-k0-favourite.py` | 2269 | 116543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` | frozen, equal |
| `research/tz57-k0-poly-second-look.py` | 751 | 40826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` | frozen, equal |
| `research/tz58-kalshi-host.py` | 2359 | 118906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` | frozen, equal |
| `research/tz59-k2-unit.py` | 537 | 25600 | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` | frozen, equal |
| `research/tz62-km0-maker.py` | 895 | 50054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` | frozen, equal |
| `docs/l1-sign.html` | 218 | 11846 | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` | frozen, equal |
| `research/recorder/recorder.py` | 651 | 27821 | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` | frozen, equal |
| `research/recorder/config.py` | 112 | 4773 | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` | frozen, equal |
| `research/recorder/manifest.py` | 254 | 10002 | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` | frozen, equal |
| `research/recorder/analyze.py` | 813 | 34705 | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` | frozen, equal |
| `research/recorder/probe.py` | 227 | 9324 | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` | frozen, equal |
| `research/recorder/selftest.py` | 573 | 30591 | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` | frozen, equal |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` | frozen, equal |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` | frozen, equal |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` | frozen, equal |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` | frozen, equal |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` | frozen, equal |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` | frozen, equal |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` | frozen, equal |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` | frozen, equal |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` | frozen, equal |
| `deploy/systemd/l1-bot.service` | 29 | 1014 | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` | frozen, equal |
| `engine/l1-bot.py` | 3656 | 188968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` | frozen, equal |
| `deploy/systemd/liq-guard.service` | 30 | 1086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | frozen, equal |
| `guard/liq-guard.py` | 2772 | 148628 | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` | frozen, equal |
| `deploy/systemd/k2-bot.service` | 30 | 1082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen, equal |
| `engine/k2-bot.py` | 2777 | 143294 | `128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c` | frozen, equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen, equal |
| `advisor/adv3.py` | 895 | 51834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen, equal |
| `advisor/adv3-bot.py` | 2548 | 157438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen, equal |
| `advisor/selftest-adv3.py` | 256 | 19111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen, equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

---

## 1. Input

Nothing was re-collected; this TZ reads no dataset.

- **The TZ:** `CryptoTZ/TZ-63a-k2-balance.md`, 2,400 lines, from `main` at `8143d15` after contract §1's pull
  (`git pull` fast-forwarded `8c59dae..8143d15`, the upload of this TZ and the map). **The map:** `SYSTEM-MAP.md`,
  revision `2026-11-30-c`, §0 and the sections, rows and items the TZ header names. **TZ-63**,
  `CryptoTZ/TZ-63-km1-account.md`, and its report were read where the header cites them.
- **The stage** (§0.1): Appendices A and C extracted, K2's new code built from `main`'s `engine/k2-bot.py` by Appendix
  B's 24 edits, with every old text found exactly once. Seven files were `created`, each at the TZ's SHA-256:

`logs/01-stage.log`, whole:

```
Mon Nov 30 11:57:21 AM UTC 2026
/root/tz63a-work/stage/b-k2fix.sh 129 6775 f4b09540c5499a3792c53e95dbb22907e2aa9d57b1bcd1b33a37e44db9ba94b9 created
/root/tz63a-work/stage/engine/k2-bot-main.py 2777 143294 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c created
/root/tz63a-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 created
/root/tz63a-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz63a-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz63a-work/stage/engine/tz63a-k2-balance.py 793 40440 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 created
/root/tz63a-work/stage/research/tz63a-k2-balance.py 793 40440 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 created
exit=0
```

- **K2's state on the Kalshi host** as TZ-63 left it, read by §0.6 and by B-K2FIX's G-K2: `main`'s code
  `128f337c…`, unit `failed`, stop record `UNRECONCILED`, K2's tree `1,088,975` bytes.
- **K2's records**, read by `records` alone: 11 files of `/var/lib/k2-bot` whose names `RECORD_NAMES` admits (§2.4).

---

## 2. Measurements

### 2.1 The Kalshi host — its identity, its logins and its sshd, before anything of K2's changed

`kh/logs/40-host.log`, whole:

```
2026-11-30T11:58:27.113929405Z
[2026-11-30T11:58:27Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T11:58:27Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T11:58:27Z] KH2 Python 3.12 PASS
[2026-11-30T11:58:27Z] KH3 not the capture host PASS
[2026-11-30T11:58:27Z] KH4 not the live host in Sofia PASS
[2026-11-30T11:58:27Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T11:58:27Z] KH PASS: 5 of 5
[2026-11-30T11:58:27Z] END host; peak 46190592 bytes; refused 0; lookups 0, requests 0
exit=0
```

`kh/logs/41-logins.log`, whole:

```
2026-11-30T11:58:28.184849758Z
[2026-11-30T11:58:28Z] K2 k2-bot.py logins, python 3.12.3
[2026-11-30T11:58:28Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 24999 lines
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:15:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:20:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:20:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:31:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:31:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:32:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:33:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:34:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:36:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:37:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:38:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:38:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:39:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:39:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:40:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:40:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:41:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:41:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:44:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:44:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:44:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:44:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:45:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T10:45:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:57:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:57:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] ACCEPTED 2026-11-30T11:58:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T11:58:28Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-11-30T11:58:28Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-11-30T11:58:28Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T11:58:28Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-11-30T11:58:28Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-11-30T11:58:28Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-11-30T11:58:28Z] L1 the journal holds this boot from its first minute PASS
[2026-11-30T11:58:28Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-11-30T11:58:28Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-11-30T11:58:28Z] L4 root's one authorized key the Executor's PASS
[2026-11-30T11:58:28Z] L5 no other account holds a key PASS
[2026-11-30T11:58:28Z] G-LOGINS PASS: 5 of 5; acceptances 143, foreign 0; sessions 161
[2026-11-30T11:58:28Z] END logins; peak 46166016 bytes; refused 0; lookups 0, requests 0
exit=0
```

`logs/08-methods.log`, whole:

```
2026-11-30T11:58:34.278901556Z
[2026-11-30T11:58:34Z] TZ-63a tz63a-k2-balance.py methods after, python 3.12.3
[2026-11-30T11:58:34Z] METHODS after: the methods the Kalshi host's sshd offers root, from outside: ['publickey']; ssh exit 255
[2026-11-30T11:58:34Z] G-SSH publickey alone, from outside: PASS
[2026-11-30T11:58:34Z] PEAK 18612224 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### 2.2 K2 — B-K2FIX, `60-k2fix.log` whole (the Kalshi host, copied)

The Executor started B-K2FIX at 12:04:01 UTC (`36-k2fix-start.log`, §2.5). The bot's ask appeared at 12:04:11 UTC.
**The relay to the Boss**, once, in Russian, the TZ's words, was sent in this session between 12:04:11 and 12:04:58 UTC,
right after the Executor's read of the log showed the `ASK` line; the session did not stamp it more exactly. **The Boss's press:** K2 wrote the drill's stop at
12:04:58 UTC, 46.5 s after its ask.

`kh/logs/60-k2fix.log`, whole:

```
2026-11-30T12:04:02.562Z B-K2FIX BEGIN pid 30357
[2026-11-30T12:04:02Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T12:04:02Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T12:04:02Z] KH2 Python 3.12 PASS
[2026-11-30T12:04:02Z] KH3 not the capture host PASS
[2026-11-30T12:04:02Z] KH4 not the live host in Sofia PASS
[2026-11-30T12:04:02Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T12:04:02Z] KH PASS: 5 of 5
[2026-11-30T12:04:02Z] END host; peak 46182400 bytes; refused 0; lookups 0, requests 0
2026-11-30T12:04:02.936Z B-K2FIX G-K2 read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=enabled 
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
k2-bot.service: OK
[2026-11-30T12:04:03Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T12:04:03Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 823; orders {'filled': 823, 'none': 14}; refused 0; skipped 0; scans 273; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop UNRECONCILED
[2026-11-30T12:04:03Z] END status; peak 32817152 bytes; refused 0; lookups 0, requests 0
2026-11-30T12:04:03.296Z B-K2FIX G-K2 PASS: held by its reconciliation's stop; its passes of the scan: 273
Removed "/etc/systemd/system/multi-user.target.wants/k2-bot.service".
2026-11-30T12:04:03.834Z B-K2FIX K2's unit disabled, disable --now exit=0
k2-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
k2-bot.service: OK
total 408
drwx------ 2 root root   4096 Nov 30 12:04 .
drwx------ 6 root root   4096 Nov 30 11:58 ..
-rw------- 1 root root 160168 Nov 30 12:04 k2-bot.py
-rw------- 1 root root   1082 Nov 29 11:50 k2-bot.service
-rw------- 1 root root 116543 Nov 29 11:50 tz56-k0-favourite.py
-rw------- 1 root root 118906 Nov 29 11:50 tz58-kalshi-host.py
[2026-11-30T12:04:04Z] K2 k2-bot.py clear-stop, python 3.12.3
[2026-11-30T12:04:04Z] CLEARED the stop record UNRECONCILED into /var/lib/k2-bot/stops/2-UNRECONCILED.json; the chat read past 0 update(s)
[2026-11-30T12:04:04Z] END clear-stop; peak 34451456 bytes; refused 0; lookups 1, requests 1
2026-11-30T12:04:04.307Z B-K2FIX G-REPROVE: K2's reads and ledger by its new code; the bot asks the Boss in Telegram to press «Стоп»
[2026-11-30T12:04:04Z] K2 k2-bot.py reprove, python 3.12.3
[2026-11-30T12:04:04Z] MemAvailable read 1: 619872256 bytes, floor 230208000
[2026-11-30T12:04:04Z] available on /: 16666542080 bytes, floor 2247483648
[2026-11-30T12:04:05Z] Q1 the exchange trading PASS
[2026-11-30T12:04:05Z] Q2 this key listed, read and write::trade, bound to no other subaccount PASS
[2026-11-30T12:04:05Z] Q3 the unit's state, its start and B0 PASS
[2026-11-30T12:04:05Z] Q4 a prove of an earlier code of the unit's read PASS PASS
[2026-11-30T12:04:05Z] Q5 no stop record stands PASS
[2026-11-30T12:04:05Z] Q6 the bot answers, its chat pinned PASS
[2026-11-30T12:04:05Z] G-REPROVE Q PASS: 6 of 6
[2026-11-30T12:04:06Z] G-READS fills: 826 naming subaccount 0, 826 naming none: equal
[2026-11-30T12:04:06Z] G-READS settlements: 582 naming subaccount 0, 582 naming none: equal
[2026-11-30T12:04:06Z] G-READS positions: 241 naming subaccount 0, 241 naming none: equal
[2026-11-30T12:04:07Z] G-READS resting: 0 naming subaccount 0, 0 naming none: equal
[2026-11-30T12:04:08Z] G-READS cash on shard 0: subaccount 0 28,246200 and the other subaccounts 50,000000, as Kalshi lists them; the balance_breakdown 78,246200; the top-level balance_dollars of a read naming subaccount 0 and shard 0 28,246200: listed
[2026-11-30T12:04:11Z] G-LEDGER PASS: fills 826, settlements 582, keys 823; at risk 22,8272; the balance less the unit's money 0,073400, at read 1
[2026-11-30T12:04:11Z] ASK the Boss in Telegram: K2 · проверка кнопки «Стоп» после обновления кода: нажмите «Стоп» в течение 30 минут. Бот остановится и запишет остановку; затем его запустят снова на хосте.
[2026-11-30T12:04:58Z] G-READS PASS
[2026-11-30T12:04:58Z] G-LEDGER PASS
[2026-11-30T12:04:58Z] G-STOP PASS
[2026-11-30T12:04:58Z] REPROVE record prove-2.json: prior ['128f337cb14f']; drill 46.5 s
[2026-11-30T12:04:58Z] G-REPROVE PASS
[2026-11-30T12:04:58Z] END reprove; peak 46202880 bytes; refused 0; lookups 2, requests 27
2026-11-30T12:04:58.457Z B-K2FIX started with the stop record standing, exit=0; read in 45 s
2026-11-30T12:05:43.482Z B-K2FIX G-HOLD read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=disabled 
[2026-11-30T12:05:43Z] K2 k2-bot.py unit hold, python 3.12.3
[2026-11-30T12:05:43Z] UNIT hold MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 MemoryPeak=[not set] LoadState=loaded ActiveState=failed SubState=failed UnitFileState=disabled ActiveEnterTimestamp=Mon 2026-11-30 12:04:58 UTC
[2026-11-30T12:05:43Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T12:05:43Z] END unit; peak 31961088 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:04:58Z] K2 k2-bot.py serve, python 3.12.3
[2026-11-30T12:04:58Z] SERVE the stop record stands: drill at 2026-11-30T12:04:58Z; peak 31797248 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:04:58Z] END serve; peak 31797248 bytes; refused 0; lookups 0, requests 0
2026-11-30T12:05:43.732Z B-K2FIX G-HOLD PASS
[2026-11-30T12:05:43Z] K2 k2-bot.py clear-stop, python 3.12.3
[2026-11-30T12:05:44Z] CLEARED the stop record drill into /var/lib/k2-bot/stops/3-drill.json; the chat read past 1 update(s)
[2026-11-30T12:05:44Z] END clear-stop; peak 34455552 bytes; refused 0; lookups 1, requests 2
Created symlink /etc/systemd/system/multi-user.target.wants/k2-bot.service → /etc/systemd/system/k2-bot.service.
2026-11-30T12:05:44.738Z B-K2FIX enabled and started; read in 60 s
2026-11-30T12:06:44.760Z B-K2FIX G-UNIT read: MainPID=30748 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-11-30T12:06:44Z] K2 k2-bot.py unit start, python 3.12.3
[2026-11-30T12:06:44Z] UNIT start MainPID=30748 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=59457536 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-11-30 12:05:44 UTC
[2026-11-30T12:06:44Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T12:06:44Z] END unit; peak 31834112 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:06:45Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T12:06:45Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 826; orders {'filled': 826, 'none': 14}; refused 0; skipped 0; scans 273; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T12:06:45Z] END status; peak 34717696 bytes; refused 0; lookups 0, requests 0
2026-11-30T12:06:45.221Z B-K2FIX G-UNIT PASS
2026-11-30T12:06:45.248Z B-K2FIX G-LIVE read in 839 s
2026-11-30T12:20:44.269Z B-K2FIX G-LIVE read: MainPID=30748 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-11-30T12:20:44Z] K2 k2-bot.py unit live, python 3.12.3
[2026-11-30T12:20:44Z] UNIT live MainPID=30748 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=59457536 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-11-30 12:05:44 UTC
[2026-11-30T12:20:44Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T12:20:44Z] END unit; peak 31965184 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:20:44Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T12:20:44Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 828; orders {'filled': 828, 'none': 14}; refused 0; skipped 0; scans 276; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T12:20:44Z] END status; peak 34451456 bytes; refused 0; lookups 0, requests 0
2026-11-30T12:20:44.649Z B-K2FIX G-LIVE the unit's passes of the scan: 276, 273 before this run
2026-11-30T12:20:44.679Z B-K2FIX G-LIVE PASS
2026-11-30T12:20:44.682Z B-K2FIX END exit=0
```

**After the run**, `L status 70-status`, `L "unit closing" 71-unit` and `L host 72-host-after`:

`kh/logs/70-status.log`, whole:

```
2026-11-30T12:22:13.179735655Z
[2026-11-30T12:22:13Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T12:22:13Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 830; orders {'filled': 830, 'none': 14}; refused 0; skipped 0; scans 277; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T12:22:13Z] END status; peak 34701312 bytes; refused 0; lookups 0, requests 0
exit=0
```

`kh/logs/71-unit.log`, whole:

```
2026-11-30T12:22:13.989072861Z
[2026-11-30T12:22:14Z] K2 k2-bot.py unit closing, python 3.12.3
[2026-11-30T12:22:14Z] UNIT closing MainPID=30748 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=59457536 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-11-30 12:05:44 UTC
[2026-11-30T12:22:14Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T12:22:14Z] END unit; peak 31948800 bytes; refused 0; lookups 0, requests 0
exit=0
```

`kh/logs/72-host-after.log`, whole:

```
2026-11-30T12:22:14.780472616Z
[2026-11-30T12:22:14Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T12:22:15Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T12:22:15Z] KH2 Python 3.12 PASS
[2026-11-30T12:22:15Z] KH3 not the capture host PASS
[2026-11-30T12:22:15Z] KH4 not the live host in Sofia PASS
[2026-11-30T12:22:15Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T12:22:15Z] KH PASS: 5 of 5
[2026-11-30T12:22:15Z] END host; peak 46174208 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.3 G-REPROVE's balance line, and what it measured

```
G-READS cash on shard 0: subaccount 0 28,246200 and the other subaccounts 50,000000, as Kalshi lists them; the balance_breakdown 78,246200; the top-level balance_dollars of a read naming subaccount 0 and shard 0 28,246200: listed
G-LEDGER PASS: fills 826, settlements 582, keys 823; at risk 22,8272; the balance less the unit's money 0,073400, at read 1
```

The code prints these values with a comma as the decimal mark. Read in that form: subaccount `0`'s row is
`28.246200`, the other subaccounts' rows sum to `50.000000`, the breakdown is `78.246200` (their sum), and the top-level
`balance_dollars` of the read naming subaccount `0` and shard `0` is `28.246200`, equal to subaccount `0`'s row.
These are the venue's answers to the readings TZ-63a §1.1 says its pages leave open. Only the listing's row gates;
the other three values are printed and decide nothing.

### 2.4 The records — `61-records.log` whole, the copy, the upload and the download

`kh/logs/61-records.log`, whole:

```
2026-11-30T12:21:26.524625176Z
[2026-11-30T12:21:26Z] TZ-63a tz63a-k2-balance.py records , python 3.12.3
[2026-11-30T12:21:26Z] RECORD k2--journal--2026-11-29.jsonl from journal/2026-11-29.jsonl: 1941 lines 295357 bytes; the copy 1941 lines 295357 bytes sha256 6c7ed1c7762564301eaa3cf5b984330ce52d04df5ba771d46be64a9f05098aa2
[2026-11-30T12:21:26Z] RECORD k2--journal--2026-11-30.jsonl from journal/2026-11-30.jsonl: 4866 lines 668939 bytes; the copy 4866 lines 668939 bytes sha256 1095ed665c6201f692672ee0c569dcc73ebf67701e0caaef4e53695b1a9bd124
[2026-11-30T12:21:26Z] RECORD k2--orders.jsonl from orders.jsonl: 2514 lines 428047 bytes; the copy 2514 lines 406972 bytes sha256 d2a695ebef04d35ed33dc5b3590815a2ae058f5ab6c8d511cd34c661717f5d04
[2026-11-30T12:21:26Z] RECORD k2--prove-1.json from prove-1.json: 57 lines 1098 bytes; the copy 57 lines 1098 bytes sha256 7d11ef03ba021bf2fddd87f87a7d50722975e90582df1bca116a1f157943194a
[2026-11-30T12:21:26Z] RECORD k2--prove-2.json from prove-2.json: 60 lines 1257 bytes; the copy 60 lines 1257 bytes sha256 a884dd406fd1187e05b7b41f9ba3aad1b3387fe150a7248b25f009abba8141f0
[2026-11-30T12:21:26Z] RECORD k2--series.json from series.json: 0 lines 83942 bytes; the copy 0 lines 83942 bytes sha256 10e23105cf3725fcc7bb17f94c48787c54b6c90dd3304d428749bf81b1c34a68
[2026-11-30T12:21:26Z] RECORD k2--service.log from service.log: 20 lines 1633 bytes; the copy 20 lines 1633 bytes sha256 3bcdd3896a0eabd84877f7d9a5adec5b3d1618b62b901e8bc8b1e079a0adb3fc
[2026-11-30T12:21:26Z] RECORD k2--state.json from state.json: 23 lines 598 bytes; the copy 23 lines 598 bytes sha256 44a162590f5ea7e83698394d85a982414ca618ded6a0962500dcc7090eb275d1
[2026-11-30T12:21:26Z] RECORD k2--stops--1-drill.json from stops/1-drill.json: 8 lines 273 bytes; the copy 8 lines 273 bytes sha256 1cee74db0c3c6a2eaeebfdb555fc99c6f56c626b1b84f31c46640aba1d082d0e
[2026-11-30T12:21:26Z] RECORD k2--stops--2-UNRECONCILED.json from stops/2-UNRECONCILED.json: 8 lines 248 bytes; the copy 8 lines 248 bytes sha256 deafc5f7491d49fb9c93737883b071deb3222f2e945396b217e3413befa0a8ef
[2026-11-30T12:21:26Z] RECORD k2--stops--3-drill.json from stops/3-drill.json: 8 lines 272 bytes; the copy 8 lines 272 bytes sha256 7198fa92c4cf55366a093a8a052c0323ceaf374dfc3216b572147b3ac2ed8d1c
[2026-11-30T12:21:26Z] COUNT a bot token's form in the copies: 0
[2026-11-30T12:21:26Z] COUNT a private key's form in the copies: 0
[2026-11-30T12:21:26Z] COUNT a whole UUID in the copies: 0
[2026-11-30T12:21:26Z] COUNT an IPv4 address in the copies: 0
[2026-11-30T12:21:26Z] COUNT chat-id in the copies: 0
[2026-11-30T12:21:26Z] COUNT key-id in the copies: 0
[2026-11-30T12:21:26Z] COUNT km1/key-id in the copies: 0
[2026-11-30T12:21:26Z] COUNT telegram-token in the copies: 0
[2026-11-30T12:21:26Z] G-RECORDS PASS: 11 files, every count 0, /root/tz63a-work/records kept
[2026-11-30T12:21:26Z] PEAK 22728704 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`records` printed no `LEFT` line: every file `RECORD_NAMES` admits was copied (11 `RECORD` lines).

`logs/37-records-copy.log`, whole:

```
Mon Nov 30 12:21:33 PM UTC 2026
tar exit=0
exit=0
records equal: 13 files
```

`logs/38-upload.log`, whole:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-63a-k2-records
exit=0
Mon Nov 30 12:21:49 PM UTC 2026
```

`logs/39-download.log`, whole:

```
G-DOWNLOAD k2--journal--2026-11-29.jsonl equal
G-DOWNLOAD k2--journal--2026-11-30.jsonl equal
G-DOWNLOAD k2--orders.jsonl equal
G-DOWNLOAD k2--prove-1.json equal
G-DOWNLOAD k2--prove-2.json equal
G-DOWNLOAD k2-records-manifest.txt equal
G-DOWNLOAD k2--series.json equal
G-DOWNLOAD k2--service.log equal
G-DOWNLOAD k2--state.json equal
G-DOWNLOAD k2--stops--1-drill.json equal
G-DOWNLOAD k2--stops--2-UNRECONCILED.json equal
G-DOWNLOAD k2--stops--3-drill.json equal
assets 12; tag tz-63a-k2-records; draft false
exit=0
```

**The Release:** https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-63a-k2-records. Its tag
`tz-63a-k2-records` is lightweight, at the branch's commit `c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7`. It holds 12
assets, the files `records/k2-*`: the 11 records and `k2-records-manifest.txt`. `records/notes.md` became the
Release's notes and is not an asset.

### 2.5 The capture host — §0.3's and §3.6's reads, the room and its margin, the earlier tree

`logs/03-host-gate.log`, whole:

```
Mon Nov 30 11:57:35 AM UTC 2026
Mon Nov 30 11:57:35 AM UTC 2026
1796039855
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     191892 kB
SwapTotal:       3174396 kB
SwapFree:        2442516 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9010221056
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
/usr/bin/curl
MainPID=3525462
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525511
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC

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

MainPID=3525469
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525503
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC
disabled
exit=1
618253829	/var/lib/btc-rewardbook
827365946	/root/btc-forensics
112919331
3196
/root/.ssh/kalshi-host exit=0
1
/root/tz63-work exit=1
/root/btc-5m-twap       8143d15 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/c3a7bba5-a103-5090-bf22-a2cd640cba7e/scratchpad
total 40
drwx------  8 root root  4096 Nov 30 11:55 .
drwx------ 50 root root 12288 Nov 30 11:55 ..
drwx------  3 root root  4096 Nov 29 09:57 1d468f06-ba97-5f4c-a235-c6798a408ef6
drwx------  5 root root  4096 Nov 30 10:12 265d354f-6e53-5ae1-882b-f62fe3cadc22
drwx------  3 root root  4096 Nov 30 10:12 808b1b6a-9866-4b43-b51c-16c2606c485e
drwx------  5 root root  4096 Nov 30 11:55 c3a7bba5-a103-5090-bf22-a2cd640cba7e
drwx------  3 root root  4096 Nov 30 11:55 c5acf647-1c5d-4fae-8cd6-d8b8cd4be6c3
drwx------  3 root root  4096 Nov 29 09:57 d5790b82-94a6-43ed-83f0-8f02c1555750
```

**The margin at §0.3:** `avail` 9,010,221,056 less the reward book's stream files 112,919,331, less 7,300,000,000 and
445,535,636, comes to **1,151,766,089** bytes. TZ-63's work tree `/root/tz63-work` was not there (`exit=1`).

`logs/90-closing.log`, whole:

```
Mon Nov 30 12:22:37 PM UTC 2026
1796041357
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     238452 kB
SwapTotal:       3174396 kB
SwapFree:        2312032 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8956211200
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
/usr/bin/curl
MainPID=3525462
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525511
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC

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

MainPID=3525469
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525503
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC
disabled
exit=1
646379147	/var/lib/btc-rewardbook
827365946	/root/btc-forensics
140778812
3196
/root/.ssh/kalshi-host exit=0
1
/root/tz63-work exit=1
/root/btc-5m-twap       8143d15 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz63a-work/wt     c0aff96 [tz-63a-k2-balance]
/tmp/claude-0/-root-btc-5m-twap/c3a7bba5-a103-5090-bf22-a2cd640cba7e/scratchpad
total 32
drwx------  6 root root  4096 Nov 30 12:03 .
drwx------ 50 root root 12288 Nov 30 11:55 ..
drwx------  3 root root  4096 Nov 29 09:57 1d468f06-ba97-5f4c-a235-c6798a408ef6
drwx------  5 root root  4096 Nov 30 11:55 c3a7bba5-a103-5090-bf22-a2cd640cba7e
drwx------  3 root root  4096 Nov 30 11:55 c5acf647-1c5d-4fae-8cd6-d8b8cd4be6c3
drwx------  3 root root  4096 Nov 29 09:57 d5790b82-94a6-43ed-83f0-8f02c1555750
/etc/kalshi-bot:
total 32
drwx------   3 root root 4096 Nov 30 10:40 .
drwxr-xr-x 115 root root 4096 Nov 30 06:02 ..
-rw-------   1 root root   10 Nov 29 11:50 chat-id
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
drwx------   2 root root 4096 Nov 30 10:31 km1
-rw-------   1 root root   47 Nov 29 11:49 telegram-token

/etc/kalshi-bot/km1:
total 20
drwx------ 2 root root 4096 Nov 30 10:31 .
drwx------ 3 root root 4096 Nov 30 10:40 ..
-rw------- 1 root root  119 Nov 30 10:20 ed25519.key
-rw------- 1 root root  113 Nov 30 10:20 ed25519.pub
-rw------- 1 root root   37 Nov 30 10:31 key-id
admin key exit=1
--- contract 4.2 separation self-check
From https://github.com/seahomebatumi-ai/btc-5m-twap
 * [new tag]         tz-63a-k2-records -> tz-63a-k2-records
0
engine/k2-bot.py
research/tz63a-k2-balance.py
ls-tree grep exit=1
```

**The margin at §3.6:** 8,956,211,200 − 140,778,812 − 7,300,000,000 − 445,535,636 = **1,069,896,752** bytes. The six
units this TZ leaves alone stand as at §0.3: the same `MainPID`s, `NRestarts` `0`, and the same states and
`ActiveEnterTimestamp`s. `/etc/kalshi-bot` holds K2's four files and `km1/` with KM1's three; `admin key exit=1`.

`logs/33-reclaim-earlier.log`, whole:

```
Mon Nov 30 12:03:51 PM UTC 2026
§0.3 printed /root/tz63-work exit=1: TZ-63's tree is not there; nothing runs.
```

`logs/36-k2fix-start.log`, whole:

```
Mon Nov 30 12:04:01 PM UTC 2026
Running as unit: tz63a-k2fix.service; invocation ID: 14efda46849942fd8b5e5449026cc69f
exit=0
Mon Nov 30 12:21:25 PM UTC 2026
inactive
exit=4
```

### 2.6 Every free-space and `MemAvailable` read, with its instant and its bound

| instant (UTC) | host | read | value | bound | result |
|---|---|---|---|---|---|
| 11:56:57 | capture | `/var/lib` free (§0.0) | 9,011,716,096 | 7,845,535,636 | above |
| 11:56:57 | capture | `MemAvailable` (§0.0) | 203,268,096 | 115,104,000 | above |
| 11:57:06 | capture | `/var/lib` free (§0.0 in the log) | 9,011,515,392 | 7,845,535,636 | above |
| 11:57:06 | capture | `MemAvailable` (§0.0 in the log) | 184,537,088 | 115,104,000 | above |
| 11:57:35 | capture | `/var/lib/btc-recorder` `avail` (§0.3) | 9,010,221,056 | 7,845,535,636 | above |
| 11:57:35 | capture | `MemAvailable` (§0.3), 191,892 kB | 196,497,408 | 115,104,000 | above |
| 11:57:55 | Kalshi | `/` `avail` (§0.6) | 16,667,377,664 | 2,267,483,648 | above |
| 12:04:04 | Kalshi | `MemAvailable`, read 1 (`reprove`) | 619,872,256 | 230,208,000 | above |
| 12:04:04 | Kalshi | `/` available (`reprove`) | 16,666,542,080 | 2,247,483,648 | above |
| 12:22:37 | capture | `/var/lib/btc-recorder` `avail` (§3.6) | 8,956,211,200 | none (printed) | — |
| 12:22:37 | capture | `MemAvailable` (§3.6), 238,452 kB | 244,174,848 | none (printed) | — |

K2's `serve` under its unit makes its own floor reads at each start. They go to K2's own journal, not to this run's logs.

---

## 3. Publication

- **Branch** `tz-63a-k2-balance`, **commit `c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7`**, two files:
  `research/tz63a-k2-balance.py` (new, 793 lines, 40,440 bytes, `6fdd0661…`) and `engine/k2-bot.py` (3,012 lines,
  160,168 bytes, `bbc0b7ef…`), `diff --stat` 1069 insertions, 41 deletions. **Pull request #61**, not merged.
  **Pull request #60 closed unmerged**, with the TZ's comment; its branch is kept.
- **Release `tz-63a-k2-records`**, tag at `c0aff96`, 12 assets. Each asset was downloaded anonymously and compared
  byte for byte with its local copy (`cmp -s`): 12 of 12 `equal`. The local SHA-256 of each file is in `records`'s
  `RECORD` lines (§2.4); the manifest, `d7e05748608c6962b016456928f358aef8c1a46bf8421267dffcab4caa791dba`, lists them
  by SHA-256.

`logs/11-worktree.log`, whole:

```
Mon Nov 30 11:58:43 AM UTC 2026
Preparing worktree (new branch 'tz-63a-k2-balance')
branch 'tz-63a-k2-balance' set up to track 'origin/main'.
HEAD is now at 8143d15 Add files via upload
6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3  /root/tz63a-work/wt/research/tz63a-k2-balance.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/tz63a-work/wt/engine/k2-bot.py
 engine/k2-bot.py             | 317 ++++++++++++++---
 research/tz63a-k2-balance.py | 793 +++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 1069 insertions(+), 41 deletions(-)
```

`logs/13-push.log`, whole:

```
Mon Nov 30 11:58:51 AM UTC 2026
[tz-63a-k2-balance c0aff96] TZ-63a: K2 on its own subaccount's cash - engine/k2-bot.py; K2's records - research/tz63a-k2-balance.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 2 files changed, 1069 insertions(+), 41 deletions(-)
 create mode 100644 research/tz63a-k2-balance.py
commit exit=0
remote: 
remote: Create a pull request for 'tz-63a-k2-balance' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-63a-k2-balance        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-63a-k2-balance -> tz-63a-k2-balance
branch 'tz-63a-k2-balance' set up to track 'origin/tz-63a-k2-balance'.
push exit=0
Mon Nov 30 11:59:07 AM UTC 2026
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7	refs/heads/tz-63a-k2-balance
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7
```

`logs/14-pr.log`, whole:

```
Mon Nov 30 11:59:08 AM UTC 2026
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/61
exit=0
```

`logs/15-pr60.log`, whole:

```
Mon Nov 30 11:59:19 AM UTC 2026
✓ Closed pull request #60 (TZ-63: KM1's account; K2 reads its own subaccount)
exit=0
CLOSED
```

**Contract §4.2's separation self-check**, from `90-closing.log` (12:22 UTC, after `git fetch origin`). The first line
counts the implementation commit on `origin/main`, the next two lines are the branch's diff, and the last is the
`.parquet`/`.zip` search:

```
0
engine/k2-bot.py
research/tz63a-k2-balance.py
ls-tree grep exit=1
```

**The Kalshi host's logs copied** to the capture host, and **G-PRINT**:

`logs/80-kh-copy.log`, whole:

```
Mon Nov 30 12:22:23 PM UTC 2026
tar exit=0
exit=0
exit=0
kh logs equal: 9 files
```

`logs/99-selfcheck.log`, whole:

```
logs/00-ready.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-stage.log ipv4 0 token 0 private-key 0 uuid 0
logs/02-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/03-host-gate.log ipv4 0 token 0 private-key 0 uuid -
logs/05-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/05-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/06-access.log ipv4 0 token 0 private-key 0 uuid 0
logs/07-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/08-methods.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/11-worktree.log ipv4 0 token 0 private-key 0 uuid 0
logs/12-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/13-push.log ipv4 0 token 0 private-key 0 uuid 0
logs/14-pr.log ipv4 0 token 0 private-key 0 uuid 0
logs/15-pr60.log ipv4 0 token 0 private-key 0 uuid 0
logs/20-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/21-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/30-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/32-reclaim-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/33-reclaim-earlier.log ipv4 0 token 0 private-key 0 uuid 0
logs/36-k2fix-start.log ipv4 0 token 0 private-key 0 uuid 0
logs/37-records-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/38-upload.log ipv4 0 token 0 private-key 0 uuid 0
logs/39-download.log ipv4 0 token 0 private-key 0 uuid 0
logs/80-kh-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/90-closing.log ipv4 0 token 0 private-key 0 uuid -
logs/99-selfcheck.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/40-host.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/41-logins.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/50-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/51-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/60-k2fix.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/61-records.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/70-status.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/71-unit.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/72-host-after.log ipv4 0 token 0 private-key 0 uuid 0
records/k2--journal--2026-11-29.jsonl ipv4 0 token 0 private-key 0 uuid 0
records/k2--journal--2026-11-30.jsonl ipv4 0 token 0 private-key 0 uuid 0
records/k2--orders.jsonl ipv4 0 token 0 private-key 0 uuid 0
records/k2--prove-1.json ipv4 0 token 0 private-key 0 uuid 0
records/k2--prove-2.json ipv4 0 token 0 private-key 0 uuid 0
records/k2-records-manifest.txt ipv4 0 token 0 private-key 0 uuid 0
records/k2--series.json ipv4 0 token 0 private-key 0 uuid 0
records/k2--service.log ipv4 0 token 0 private-key 0 uuid 0
records/k2--state.json ipv4 0 token 0 private-key 0 uuid 0
records/k2--stops--1-drill.json ipv4 0 token 0 private-key 0 uuid 0
records/k2--stops--2-UNRECONCILED.json ipv4 0 token 0 private-key 0 uuid 0
records/k2--stops--3-drill.json ipv4 0 token 0 private-key 0 uuid 0
```

**Reclaim, §9.** The Kalshi host's work tree was removed after §3.6's copy. `/root/k2-bot-svc`, the unit file,
`/var/lib/k2-bot` and `/etc/kalshi-bot` stay:

`logs/95-kh-reclaim.log`, whole:

```
Mon Nov 30 12:24:31 PM UTC 2026
exit=1
```

On the capture host, G-DOWNLOAD read PASS, so `records/` and `dl/` were removed first: the Release holds each copy,
by its SHA-256 in the manifest. B-RECLAIM-OWN followed, with the report drafted and not yet committed:

`S/reclaim.log`, whole. It names every file B-RECLAIM-OWN copied into `/root/btc-forensics/`, each by its SHA-256: 51 files, the forensic store **3,196 → 3,247 files**. §3.3's B-RECLAIM-SCRATCH copied none, so the store stood at 3,196 before and after it.

```
Mon Nov 30 12:27:28 PM UTC 2026
[2026-11-30T12:27:28Z] TZ-63a tz63a-k2-balance.py reclaim /root/tz63a-work, python 3.12.3
[2026-11-30T12:27:28Z] reclaim: /root/tz63a-work/wt skipped: no file but its HEAD's, and HEAD c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7 is its upstream's
[2026-11-30T12:27:28Z] R copied dcf0b9efc964681619152fd875a03c3fdd33e0c69bd4f82d97a275f02ad81654 /root/btc-forensics/tz63a-work--aux--fp-table.md
[2026-11-30T12:27:28Z] R copied fbb25cae7726f0c32c548151e05ee9f6975449c64ca1062a654b40f3a85e507a /root/btc-forensics/tz63a-work--aux--kh-local.sha
[2026-11-30T12:27:28Z] R copied fbb25cae7726f0c32c548151e05ee9f6975449c64ca1062a654b40f3a85e507a /root/btc-forensics/tz63a-work--aux--kh-remote.sha
[2026-11-30T12:27:28Z] R copied 465cb4a8555ca1a60e6dfb9619919b18aab122fa21b01e3ca0e6aa77e0ce54f3 /root/btc-forensics/tz63a-work--aux--ready.py
[2026-11-30T12:27:28Z] R copied 7ea2cbec3dfaa10246146c5fac2b124c0222cb4e38062e237af5c7acb30b4075 /root/btc-forensics/tz63a-work--aux--records-local.sha
[2026-11-30T12:27:28Z] R copied 7ea2cbec3dfaa10246146c5fac2b124c0222cb4e38062e237af5c7acb30b4075 /root/btc-forensics/tz63a-work--aux--records-remote.sha
[2026-11-30T12:27:28Z] R copied f763ad3feadc5540d9023e8aa5596e349f34dd3d808748419bd87e35d93ca127 /root/btc-forensics/tz63a-work--kh--logs--40-host.log
[2026-11-30T12:27:28Z] R copied 0ea7e86dd7309822f21b0f90a9e27a572a7f70175962e6f70d7d5da0a5cd13b8 /root/btc-forensics/tz63a-work--kh--logs--41-logins.log
[2026-11-30T12:27:28Z] R copied 29aec5bfb83ddf9dd574e26dbc75dfd1bb78007a7da5628cad6f7329ec159acb /root/btc-forensics/tz63a-work--kh--logs--50-selftest.log
[2026-11-30T12:27:28Z] R copied 18f31334b58bea07beb49a344cde6d246a12495bc19781e353e9cf6ae804b9ca /root/btc-forensics/tz63a-work--kh--logs--51-unit-selftest.log
[2026-11-30T12:27:28Z] R copied 74fe136b88cfb792f1c2fba84b40531afcd4d091ad72c1579f9fb24a01156493 /root/btc-forensics/tz63a-work--kh--logs--60-k2fix.log
[2026-11-30T12:27:28Z] R copied f50d1559dbb55c0cb1306f67932b72a4035be99cff96d0f249dd7d62f7a50247 /root/btc-forensics/tz63a-work--kh--logs--61-records.log
[2026-11-30T12:27:28Z] R copied 2adaa33e06c32ba3c73d314f3d0770fd22d6bca50eecf6bd814b92a2f3396b54 /root/btc-forensics/tz63a-work--kh--logs--70-status.log
[2026-11-30T12:27:28Z] R copied 9283952a896ebbb1785027c33850dc918a14b8629ae183d77fa4fecc549dd810 /root/btc-forensics/tz63a-work--kh--logs--71-unit.log
[2026-11-30T12:27:28Z] R copied ff2f6f39969bd2e3aaddba257449fe9d4fd1380f0b71ec16375c6ac7389ea1ed /root/btc-forensics/tz63a-work--kh--logs--72-host-after.log
[2026-11-30T12:27:28Z] R copied eb5234b4f5c37196d260185e335ae1bf937bc5e5fa148a5230421daf7743c0e2 /root/btc-forensics/tz63a-work--logs--00-ready.log
[2026-11-30T12:27:28Z] R copied 0a509faa5e5e2203ba1e0706fd1e907cfd30461fe5b0d0a4fdf9cbac5d2e18f3 /root/btc-forensics/tz63a-work--logs--01-stage.log
[2026-11-30T12:27:28Z] R copied a63cccfb65cca8d3b2c1f4857790c22679e20a1f4eddd18c1665ebee107f5aa8 /root/btc-forensics/tz63a-work--logs--02-fingerprint.log
[2026-11-30T12:27:28Z] R copied ed828b41f423880d05bb3218809d02ef70bbb1e041b095824f229075cb3bd4ff /root/btc-forensics/tz63a-work--logs--03-host-gate.log
[2026-11-30T12:27:28Z] R copied 245056cbc7a59853aa5051b6bf73e9f8ac162c8cfc316857864c429a55ff7d15 /root/btc-forensics/tz63a-work--logs--05-number.log
[2026-11-30T12:27:28Z] R copied 336f34f236d07cf8cb1f306c3a79b5757b2b229bae18eecbf0797fcb3b63d197 /root/btc-forensics/tz63a-work--logs--05-refs.log
[2026-11-30T12:27:28Z] R copied 3403ef1a21301a66b1406425598fc2f2b85e36c077b14c1a3d86cdc69a95cc9f /root/btc-forensics/tz63a-work--logs--06-access.log
[2026-11-30T12:27:28Z] R copied e3ad6905cd926908c7e949c6976331536fdd0daaf05ef1d8c1c9c4f8e1814362 /root/btc-forensics/tz63a-work--logs--07-copy.log
[2026-11-30T12:27:28Z] R copied cf8d4ad8c7010dc97bd0e70f39fa070aa7e6e99ae27223b0066d0d272f44e942 /root/btc-forensics/tz63a-work--logs--08-methods.log
[2026-11-30T12:27:28Z] R copied bdeae1d5f0909c2e586ac8e218953db40e5183885b98d67a7ac3d59458522df9 /root/btc-forensics/tz63a-work--logs--10-number.log
[2026-11-30T12:27:28Z] R copied 2b8e8cb091447145a8688b18b8adee00b6541679645f28147fae7d8ff9028781 /root/btc-forensics/tz63a-work--logs--10-refs.log
[2026-11-30T12:27:28Z] R copied b1e5835c4cc4daf8b285fbe0610385b8e1a770608488592f1dd7d5e9af51f5cd /root/btc-forensics/tz63a-work--logs--11-worktree.log
[2026-11-30T12:27:28Z] R copied 4b6d17a26a80e58ee7ceb7c32eaccfccbfd978577c277c854d1cde7243ec8f9b /root/btc-forensics/tz63a-work--logs--12-fingerprint.log
[2026-11-30T12:27:28Z] R copied 80d9f29e2c17b0009124a13c1c9154b7d593d4ca97db2da7ef765febc74f601b /root/btc-forensics/tz63a-work--logs--13-push.log
[2026-11-30T12:27:28Z] R copied a598e9c89bc339611cfc048c061bd188d1fc68434d93bf7f5f3e5a2ce141a859 /root/btc-forensics/tz63a-work--logs--14-pr.log
[2026-11-30T12:27:28Z] R copied bbfc8b6bda807824be3c6b5fac09753c3055b04271c4203e87a4f1e5023e9b91 /root/btc-forensics/tz63a-work--logs--15-pr60.log
[2026-11-30T12:27:28Z] R copied d7a6ed2adbc840dbc2a7cb7a492452f07522526fcd69cd1250ddcc8d05509142 /root/btc-forensics/tz63a-work--logs--20-selftest.log
[2026-11-30T12:27:28Z] R copied 8c5bdf60a828953d550c9af30956a2ad45695be7db33dd4a78e0c18724358939 /root/btc-forensics/tz63a-work--logs--21-unit-selftest.log
[2026-11-30T12:27:28Z] R copied fc8ef079788fce48d9ff1e2af530079d0d9a86bbe3626decddb4dd88eabeee4d /root/btc-forensics/tz63a-work--logs--30-scratch.log
[2026-11-30T12:27:28Z] R copied 1c536fb53c9948773e8ba21ac57ad6e893e506ba796c4d3a94dedf96c4c04147 /root/btc-forensics/tz63a-work--logs--32-reclaim-scratch.log
[2026-11-30T12:27:28Z] R copied 98b71db1b547b0ad8529cce99a407ec26d2801fa87f8f540aa94eecd28210ee6 /root/btc-forensics/tz63a-work--logs--33-reclaim-earlier.log
[2026-11-30T12:27:28Z] R copied 0d3aa3cba718e7248ee4e3ae2d4b78f47deb2bf8a667834c6e4dfa35f1a0c2e8 /root/btc-forensics/tz63a-work--logs--36-k2fix-start.log
[2026-11-30T12:27:28Z] R copied a14bfcb0e57a93ebf7c7772e6f2bd8e5cfeeba4697040c95794a2cd7cb3f46a1 /root/btc-forensics/tz63a-work--logs--37-records-copy.log
[2026-11-30T12:27:28Z] R copied fa386cb2fa9ce482c5200d1e18aeefa284a0ef7300782578fe53e7ed8f619971 /root/btc-forensics/tz63a-work--logs--38-upload.log
[2026-11-30T12:27:28Z] R copied 441be3c3f50c28a8115aca94e7f0c5dab01be00f50f82f96daea9316c24e6012 /root/btc-forensics/tz63a-work--logs--39-download.log
[2026-11-30T12:27:28Z] R copied 989297a9ed0e9ad4e2750ccd5697acb3d957d549b96da0f919cad0a760b99c7b /root/btc-forensics/tz63a-work--logs--80-kh-copy.log
[2026-11-30T12:27:28Z] R copied 2789bee3244b897844abbabde0f5534472909d478d0363ba15eb2fd211b7c425 /root/btc-forensics/tz63a-work--logs--90-closing.log
[2026-11-30T12:27:28Z] R copied f9a4a90199456cfac455d1192e59b181d74805074465440876fef001c671bfd8 /root/btc-forensics/tz63a-work--logs--95-kh-reclaim.log
[2026-11-30T12:27:28Z] R copied 741b53afa072ee2c2e1c9ab3e1264715406dc2b881b88d3d760673adc2881ea6 /root/btc-forensics/tz63a-work--logs--99-selfcheck.log
[2026-11-30T12:27:28Z] R copied f4b09540c5499a3792c53e95dbb22907e2aa9d57b1bcd1b33a37e44db9ba94b9 /root/btc-forensics/tz63a-work--stage--b-k2fix.sh
[2026-11-30T12:27:28Z] R copied 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c /root/btc-forensics/tz63a-work--stage--engine--k2-bot-main.py
[2026-11-30T12:27:28Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz63a-work--stage--engine--k2-bot.py
[2026-11-30T12:27:28Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz63a-work--stage--engine--tz56-k0-favourite.py
[2026-11-30T12:27:28Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz63a-work--stage--engine--tz58-kalshi-host.py
[2026-11-30T12:27:28Z] R copied 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 /root/btc-forensics/tz63a-work--stage--engine--tz63a-k2-balance.py
[2026-11-30T12:27:28Z] R copied 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 /root/btc-forensics/tz63a-work--stage--research--tz63a-k2-balance.py
[2026-11-30T12:27:28Z] RECLAIM PASS: 51 files considered, 51 copied, 0 already held; the forensic store 3196 -> 3247 files
[2026-11-30T12:27:28Z] PEAK 19267584 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
Mon Nov 30 12:27:34 PM UTC 2026
worktree remove exit=0
exit=1
/root/btc-5m-twap       8143d15 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```


---

## 4. Gate

**G-K2FIX PASS** — every gate from FINGERPRINT to G-LIVE PASS; K2 runs its new code on subaccount `0`'s cash.
**G-REPROVE's balance:** subaccount `0`'s row `28.246200` listed once; the other subaccounts' rows `50.000000`; the
breakdown `78.246200`; the top-level `balance_dollars` `28.246200`. **G-LEDGER PASS, the difference `0.073`** (`0.073400`)
within K2's own tolerance, at read 1 of at most 30.
**The records: G-RECORDS PASS** (11 files, every count `0`; the copy equal, 13 files), **G-UPLOAD PASS** (12 assets,
tag `tz-63a-k2-records`, draft false), **G-DOWNLOAD PASS** (12 of 12 equal).

| gate | reading | evidence |
|---|---|---|
| FINGERPRINT, NUMBER, refs | PASS ×2 each | §0; `05-*`, `10-*`: `NUMBER PASS - 2 of 2`, `301 lines; refs/heads/tz-63a-k2-balance absent` |
| H1 to H5, memory, disk | 8 of 8 | §2.5 |
| access, the copy | PASS | §5 V5 |
| KH | 5 of 5 (and again 5 of 5 at §3.6) | §2.1, §2.2 |
| G-LOGINS | 5 of 5; acceptances 143, foreign 0; sessions 161 | §2.1 |
| G-SSH | `publickey` alone | §2.1 |
| the branch, pull request #60 | two files, pushed `c0aff96`, PR #61, #60 `CLOSED` | §3 |
| SELFTEST | 31 of 31 and 102, on each host | §5 V8 |
| G-K2 | PASS, scans 273 | §2.2 |
| G-REPROVE | Q 6 of 6, G-READS, G-LEDGER, G-STOP, PASS | §2.2 |
| G-HOLD | PASS | §2.2 |
| G-UNIT | PASS | §2.2 |
| G-LIVE | PASS, scans 276 ≥ 273 + 2 | §2.2 |
| G-RECORDS | PASS, 11 files, counts 0 ×8 | §2.4 |
| G-UPLOAD, G-DOWNLOAD | PASS, 12 assets, 12 equal | §2.4 |
| G-PRINT | 0 of each form in 49 files | §3 |

No threshold was tuned and no gate reinterpreted.

---

## 5. Validation

Each line is asserted by the code that prints it (an `assert`, or a non-zero exit that ends the step or B-K2FIX), or is
the shell's own exit, as TZ-63a §7 says.

### V1 — `ready=1`, `exit=0`; seven `created`

`logs/00-ready.log`, whole:

```
# earlier read, before the work tree existed (run in the session, verbatim):
ready=1: second 43017 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 9011716096 bytes free on /var/lib, 7845535636 needed; MemAvailable 203268096, 115104000 needed; at 1796039817 2026-11-30T11:56:57Z
Mon Nov 30 11:57:06 AM UTC 2026
ready=1: second 43026 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 9011515392 bytes free on /var/lib, 7845535636 needed; MemAvailable 184537088, 115104000 needed; at 1796039826 2026-11-30T11:57:06Z
```

`mkdir /root/tz63a-work /root/tz63a-work/logs /root/tz63a-work/aux; echo "exit=$?"` printed `exit=0`. §0.1's seven
`created` lines are in §1. Asserted (the script's asserts; the shell's exit).

### V2 — FINGERPRINT, at §0.2 and §3.1

`FINGERPRINT PASS: revision 2026-11-30-c; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1`,
read twice (§0). Asserted by `mode_fingerprint`.

### V3 — §0.3, eight checks

H1: one `manifest.json` path. H2: `/dev/vda2`, size `31612203008`, and `grep -c` `5`. H3: `3.12.3`. H4: five paths.
H5: `/root/.ssh/kalshi-host exit=0` and `1`. Memory: 196,497,408 ≥ 115,104,000. Disk: 9,010,221,056 ≥
7,845,535,636. **8 of 8**, checked by the Executor against the printed reads, as the TZ makes them the shell's checks.
TZ-63's tree printed `exit=1`.

### V4 — NUMBER and refs

`logs/05-number.log`, whole:

```
Mon Nov 30 11:57:42 AM UTC 2026
[2026-11-30T11:57:42Z] TZ-63a tz63a-k2-balance.py number , python 3.12.3
[2026-11-30T11:57:42Z] origin/main 8143d157dee8f496011b205a1ce2a42f1ff4f40b: 149 paths under CryptoTZ/ and CryptoReports/; of the number TZ-63a-: ['CryptoTZ/TZ-63a-k2-balance.md'] and []
[2026-11-30T11:57:42Z] NUMBER PASS - 2 of 2
[2026-11-30T11:57:42Z] PEAK 18743296 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`logs/05-refs.log`, whole:

```
Mon Nov 30 11:57:42 AM UTC 2026
[2026-11-30T11:57:42Z] TZ-63a tz63a-k2-balance.py refs , python 3.12.3
[2026-11-30T11:57:43Z] REF 8143d157dee8f496011b205a1ce2a42f1ff4f40b	HEAD
[2026-11-30T11:57:43Z] REF 8143d157dee8f496011b205a1ce2a42f1ff4f40b	refs/heads/main
[2026-11-30T11:57:43Z] REFS HEAD                                     1
[2026-11-30T11:57:43Z] REFS refs/heads/main                          1
[2026-11-30T11:57:43Z] REFS refs/heads/tz-*                          36
[2026-11-30T11:57:43Z] REFS refs/pull/*/head                         59
[2026-11-30T11:57:43Z] REFS refs/pull/*/merge                        1
[2026-11-30T11:57:43Z] REFS refs/tags/pairbook-streams-*             59
[2026-11-30T11:57:43Z] REFS refs/tags/rewardbook-streams-*           135
[2026-11-30T11:57:43Z] REFS refs/tags/tz-01a-dataset                 1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-11-30T11:57:43Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-11-30T11:57:43Z] REFS 301 lines; refs/heads/tz-63a-k2-balance absent
[2026-11-30T11:57:43Z] PEAK 18874368 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

§3.1's repeat, the last lines of each:

```
[2026-11-30T11:58:43Z] NUMBER PASS - 2 of 2
[2026-11-30T11:58:43Z] PEAK 18350080 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-11-30T11:58:43Z] REFS 301 lines; refs/heads/tz-63a-k2-balance absent
[2026-11-30T11:58:43Z] PEAK 18743296 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### V5 — §0.6, access and the copy

`logs/06-access.log`, whole:

```
Mon Nov 30 11:57:55 AM UTC 2026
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
admin key exit=1
km1 key exit=0
K2 stop record exit=0
failed
K2 unit exit=3
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  /root/k2-bot-svc/k2-bot.py
1088975	/var/lib/k2-bot
      Avail
16667377664
```

`exit=0`; the key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; one `ED25519` pinned key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI` (RSA and ECDSA beside it, allowed); `root`, `work tree exit=1`,
`admin key exit=1`, `km1 key exit=0`; `avail` 16,667,377,664 ≥ 2,267,483,648. K2's tree 1,088,975 bytes ≤ 20,000,000:
G-RECORDS runs.

`logs/07-copy.log`, whole:

```
Mon Nov 30 11:58:09 AM UTC 2026
exit=0
scp exit=0
scp exit=0
6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3  engine/tz63a-k2-balance.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  engine/k2-bot-main.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
f4b09540c5499a3792c53e95dbb22907e2aa9d57b1bcd1b33a37e44db9ba94b9  b-k2fix.sh
   793  40440 engine/tz63a-k2-balance.py
  3012 160168 engine/k2-bot.py
   129   6775 b-k2fix.sh
  3934 207383 total
```

### V6 — KH, G-LOGINS, G-SSH

`KH PASS: 5 of 5`, `G-LOGINS PASS: 5 of 5; acceptances 143, foreign 0; sessions 161`,
`G-SSH publickey alone, from outside: PASS` (§2.1). Asserted by `mode_host`, `mode_logins` and `mode_methods`.

### V7 — the branch, the push, the pull requests

The branch's two files at §0.1's SHA-256; `diff --stat` names those two files alone; `ls-remote` returns
`c0aff9652bd0…` equal to the worktree's `HEAD`; PR #61; PR #60 `CLOSED` (§3).

### V8 — the self-tests, on both hosts

Capture host, `20-selftest.log` and `21-unit-selftest.log`:

```
[2026-11-30T11:59:31Z] SELFTEST PASS: 31 checks, 31 passed; refused by the hook: 0
[2026-11-30T11:59:31Z] PEAK 18481152 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-11-30T12:03:01Z] UNIT selftest LoadState=not-found ActiveState=inactive
[2026-11-30T12:03:01Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: False
[2026-11-30T12:03:01Z] SELFTEST PASS: 102 checks; peak 45527040 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:03:01Z] END selftest; peak 45527040 bytes; refused 0; lookups 0, requests 0
exit=0
```

Kalshi host, `50-selftest.log` and `51-unit-selftest.log`:

```
[2026-11-30T11:59:40Z] SELFTEST PASS: 31 checks, 31 passed; refused by the hook: 0
[2026-11-30T11:59:40Z] PEAK 19398656 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-11-30T12:03:20Z] UNIT selftest LoadState=not-found ActiveState=inactive
[2026-11-30T12:03:20Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T12:03:20Z] SELFTEST PASS: 102 checks; peak 46362624 bytes; refused 0; lookups 0, requests 0
[2026-11-30T12:03:20Z] END selftest; peak 46362624 bytes; refused 0; lookups 0, requests 0
exit=0
```

**31 of 31 on each host, 102 on each host**, no traceback in any of the four logs (`grep -c Traceback`: 0 each). Each
test's temporary tree was removed by the test itself: no `selftest-tmp` stood in either work tree afterwards.

### V9 — the earlier tree

§0.3 printed `/root/tz63-work exit=1`, so nothing ran (`33-reclaim-earlier.log`, §2.5). B-RECLAIM-SCRATCH reclaimed
the two `earlier` session directories, each `RECLAIM PASS` and `exit=1`:

`logs/30-scratch.log`, whole:

```
Mon Nov 30 12:03:35 PM UTC 2026
[2026-11-30T12:03:35Z] TZ-63a tz63a-k2-balance.py scratch /tmp/claude-0/-root-btc-5m-twap/c3a7bba5..., python 3.12.3
[2026-11-30T12:03:35Z] running 3861052 started 2026-11-29T09:36:57Z claude
[2026-11-30T12:03:35Z] running 3861062 started 2026-11-29T09:36:59Z claude
[2026-11-30T12:03:35Z] running 3863059 started 2026-11-29T09:57:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T12:03:35Z] running 3863121 started 2026-11-29T09:58:03Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T12:03:35Z] running 4019966 started 2026-11-30T11:55:51Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T12:03:35Z] 1d468f06-ba97-5f4c-a235-c6798a408ef6 born 2026-11-29T09:57:49Z: live, process [3863059]
[2026-11-30T12:03:35Z] 265d354f-6e53-5ae1-882b-f62fe3cadc22 born 2026-11-30T10:12:25Z: earlier
[2026-11-30T12:03:35Z] 808b1b6a-9866-4b43-b51c-16c2606c485e born 2026-11-30T10:12:25Z: earlier
[2026-11-30T12:03:35Z] c5acf647-1c5d-4fae-8cd6-d8b8cd4be6c3 born 2026-11-30T11:55:52Z: live, process [4019966]
[2026-11-30T12:03:35Z] d5790b82-94a6-43ed-83f0-8f02c1555750 born 2026-11-29T09:57:49Z: live, process [3863059]
[2026-11-30T12:03:35Z] PEAK 18612224 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`logs/32-reclaim-scratch.log`, whole:

```
Mon Nov 30 12:03:47 PM UTC 2026
[2026-11-30T12:03:47Z] TZ-63a tz63a-k2-balance.py reclaim /tmp/claude-0/-root-btc-5m-twap/265d354f..., python 3.12.3
[2026-11-30T12:03:47Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/265d354f-6e53-5ae1-882b-f62fe3cadc22, an earlier session's directory of 2 files: nothing of it is kept
[2026-11-30T12:03:47Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3196 -> 3196 files
[2026-11-30T12:03:47Z] PEAK 19136512 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
/tmp/claude-0/-root-btc-5m-twap/265d354f-6e53-5ae1-882b-f62fe3cadc22 exit=1
Mon Nov 30 12:03:47 PM UTC 2026
[2026-11-30T12:03:47Z] TZ-63a tz63a-k2-balance.py reclaim /tmp/claude-0/-root-btc-5m-twap/808b1b6a..., python 3.12.3
[2026-11-30T12:03:47Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/808b1b6a-9866-4b43-b51c-16c2606c485e, an earlier session's directory of 0 files: nothing of it is kept
[2026-11-30T12:03:47Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3196 -> 3196 files
[2026-11-30T12:03:47Z] PEAK 19136512 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
/tmp/claude-0/-root-btc-5m-twap/808b1b6a-9866-4b43-b51c-16c2606c485e exit=1
```

### V10 — G-K2 and the install

`G-K2 PASS: held by its reconciliation's stop; its passes of the scan: 273`. The install printed its four `OK`
lines: `k2-bot.py`, `tz56-k0-favourite.py`, `tz58-kalshi-host.py` and `k2-bot.service` at the new code's SHA-256 and
the kept files' (§2.2). B-K2FIX asserts each by `sha256sum -c` and `cmp`.

### V11 — G-REPROVE

`G-REPROVE Q PASS: 6 of 6`. Every `G-READS` line: fills 826 = 826, settlements 582 = 582, positions 241 = 241,
resting 0 = 0, and the balance line (§2.3). `G-LEDGER PASS: fills 826, settlements 582, keys 823; … 0,073400, at read
1`; `G-STOP PASS`; `REPROVE record prove-2.json: prior ['128f337cb14f']; drill 46.5 s`; `G-REPROVE PASS`. Asserted
by `reprove_flow`.

### V12 — G-HOLD, the clear, G-UNIT, G-LIVE, END

`G-HOLD PASS`; `CLEARED the stop record drill into /var/lib/k2-bot/stops/3-drill.json`; `G-UNIT PASS`;
`G-LIVE the unit's passes of the scan: 276, 273 before this run`, `G-LIVE PASS`; `B-K2FIX END exit=0` (§2.2).

### V13 — G-RECORDS

`G-RECORDS PASS: 11 files, every count 0`, with 11 `RECORD` lines and 8 `COUNT` lines, each `0`, and no `LEFT` line
(§2.4); `records equal: 13 files`. Asserted by `records_flow` and the shell's `cmp`.

### V14 — B-UPLOAD, G-UPLOAD, G-DOWNLOAD

B-UPLOAD `exit=0` at 12:21:49 UTC; `assets 12; tag tz-63a-k2-records; draft false` against 12 `records/k2-*` files;
12 `G-DOWNLOAD … equal` lines (§2.4).

### V15 — the logs copied, G-PRINT, the separation self-check

`kh logs equal: 9 files`; G-PRINT `0` of each form in all 49 files, `-` for the UUID in the four logs the TZ sets
apart; the separation self-check `0`, two implementation files, no `.parquet`/`.zip` (§3).

### V16 — §9

The Kalshi host's work tree removed, `exit=1` (§3). The capture host's work tree is reclaimed in §3's B-RECLAIM-OWN
block: `RECLAIM PASS`, `exit=1`, and the worktree list naming the primary checkout and `/root/btc-recorder-svc`.

---

## 6. What could not be implemented as written

G-LOGINS read PASS, so the Boss has nothing to do in his Kalshi account.

1. **The readiness read before the work tree.** §0.0's read ran in the session verbatim, at 11:56:57 UTC, before
   `/root/tz63a-work` existed. Its line was put into `logs/00-ready.log` as a quoted line under a `#` comment. The
   read was then run again into the log from a file holding the same text, `aux/ready.py` (TZ-63a §0.0 puts such
   files under `aux/`).
2. **`S` in §0.3 and §3.3.** The session's environment had no `S` variable. The Executor set `S` to the scratchpad
   directory its system prompt names,
   `/tmp/claude-0/-root-btc-5m-twap/c3a7bba5-a103-5090-bf22-a2cd640cba7e/scratchpad`.
3. **The harness refused foreground `sleep`, twice.** No permission classifier refused any command of this run;
   these two refusals came from the session's harness. (a) A first read of `60-k2fix.log` written as
   `sleep 30; R 'tail …'` was refused before it ran: «Blocked: sleep 30 followed by: ssh … To wait for a condition,
   use Monitor with an until-loop … use run_in_background: true». (b) §3.5's G-DOWNLOAD block, `sleep 120 && cd
   /root/tz63a-work && …`, was refused the same way before it ran. The Executor then ran it **unchanged, byte for byte,
   as a background command of the session**, started at about 12:21:58 UTC; its output is `39-download.log`.
4. **The reads of `60-k2fix.log` (§3.4).** The Executor read the log with `R 'tail -n 40 …'` at 12:04 UTC, then
   in background loops of at most nine reads, each `sleep 60` followed by `R 'tail -n 1
   /root/tz63a-work/logs/60-k2fix.log'`, at most about 570 s per call. Each loop stopped at the first line past the
   `ASK`, or at `B-K2FIX END`. The last read was `R 'sed -n "/G-REPROVE PASS/,$p" …; systemctl is-active tz63a-k2fix;
   echo "exit=$?"'`, which printed `inactive` and `exit=4` (the transient unit was collected). **These reads change
   nothing. They were not appended to a step log, so the TZ's "goes into the log of its step" was not met for them.**
   The `systemctl is-active` read was repeated into `36-k2fix-start.log` (§2.5).
5. **Commands beyond the text that read and change nothing:** `git -C wt rev-parse HEAD`, appended to
   `13-push.log` beside `ls-remote`; `echo "exit=$?"` after the commit, the push, `gh pr create` and `gh pr close`;
   `git fetch origin` before contract §4.2's self-check in `90-closing.log`, so that `origin/main` was current;
   `echo "ls-tree grep exit=$?"` after the `.parquet`/`.zip` search; `gh pr view 60` and `gh pr view 59 --json body`
   before §3.1, to read earlier pull requests' bodies; `date -u` and `ls` checks of the work tree; `grep -c Traceback`
   over the four self-test logs on both hosts; `grep` over the logs for a bot's name (none); the margins' arithmetic;
   and building the fingerprint table of §0 from `02-fingerprint.log` into `aux/fp-table.md`. **The Executor printed
   the work tree's logs in the session** with `cat`, `tail` and `sed` to verify each step. It printed `ls -la records`
   and the records' SHA-256 listing, `aux/records-local.sha` (names, sizes and hashes). It printed no line of a record.
6. **`gh pr create` carried `--repo seahomebatumi-ai/btc-5m-twap`**, and its body is the TZ's text followed by the
   session's attribution line, `🤖 Generated with [Claude Code](https://claude.com/claude-code)`. The commit message
   carries the session's `Co-Authored-By` trailer, which the TZ allows.
7. **Two self-tests ran at the same time on the capture host.** K2's new code's self-test ran in the background,
   under `nice -n 19`, while the instrument's ran beside it. Both passed. On the capture host, K2's self-test's
   informational line `UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: False`
   reflects that no K2 unit file exists there. It printed `True` on the Kalshi host. It is not one of the 102 checks.
8. **The code prints money with a comma as the decimal mark** (`28,246200`, `0,073400`), in G-REPROVE's lines and in
   G-LEDGER's. This report quotes the lines as printed and reads them with a point in §2.3 and §4.
9. **No block was handed to the Boss.** Every command ran from the session. The Boss's one step was «Стоп» in K2's
   chat, which K2 recorded at 12:04:58 UTC.
10. **The session's own scratchpad directory** holds `reclaim.log` and the Executor's report generator,
    `gen-report.py` and `report-tpl.md`. The next TZ reclaims it (TZ-63a §9; map §7 item 150).
