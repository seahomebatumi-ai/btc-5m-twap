# TZ-77 report — KM1's fourth version: its stop of 2026-12-19 read, its records and Kalshi's rows of subaccount 1 published, and KM1 started again on the new code

**For the Boss, four plain lines:**

1. **Why KM1 stopped, and when:** at 21:43:51 UTC on 2026-12-19 its third version stopped itself `UNCONFIRMED` — "the record of KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s" (`logs/32-why.log`, `WHY the stop record`). A code defect, not a loss: Kalshi still does not list that order today (`STOPPED ORDER 01a28f92 … not listed by Kalshi`, `logs/33-records.log`).
2. **Its result since 2026-12-06, from Kalshi's own rows:** `RESULT all: settled 3831, won 3318, lost 513; contracts 382.64; cost 335.8453; result -0.8853 USD; -0.231 cents a contract; won 86.61%, needed 87.77%` (`logs/33-records.log`). Its reading stays `UNDECIDABLE` at every 100th unit to 1400.
3. **KM1's fourth version runs** since 17:46:21 UTC on 2026-12-20: `DECIDE START: 6 of 6`, `G-REPROVE PASS`, `G-UNIT PASS`, `B-DEPLOY END exit=0`, and twenty minutes on `G-LIVE PASS: 5 of 5` with `519` bids placed and resting.
4. **Your next action:** none is needed for KM1. Its new «Сделки» button shows its trades in its chat. Pass G-STUDIO's one failed condition (§6 item 1) to the studio's architect, and merge pull request #75 only after the Architect's verdict.

**Status: every gate PASS. §1.6's row taken: `B-DEPLOY END exit=0` — KM1's fourth version runs; G-LIVE 20 minutes after its start.** G-WHY `class CLEAR`. G-STREAM PASS and G-RECORDS PASS. B-DEPLOY: `DECIDE START: 6 of 6`, G-REPROVE PASS (six gates), G-UNIT PASS, `END exit=0`. G-LIVE PASS `5 of 5`. G-UPLOAD, G-DOWNLOAD and G-TAG PASS `30 of 30`. G-PRINT: three `exit=1`. The Release is `tz-77-km1-records`, and pull request #75 is open.

Run from 17:37:25 UTC (§0.0's first read) to about 18:15 UTC on 2026-12-20, a Sunday, outside Kalshi's Thursday window. The session's classifier refused nothing: B-DEPLOY, B-UPLOAD, both reclaims and every `rm -rf` ran in the session, and the Boss had no step.

---

## 0. Fingerprint

**Map revision read:** `2026-12-20-b`, as the header requires (`logs/00-ready.log`; `logs/02-fingerprint.log`). **Anchors**, compared by TZ-56a's `mode_fingerprint` through `I0 fingerprint` at 17:37:40 UTC; `A2`, `A4`, `A5` and `A6` were re-derived from their files:

| anchor | required | read |
|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` |
| `A2` — collector | `6c5089330629` | `6c5089330629`, re-derived |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | equal |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc`, re-derived |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd`, re-derived |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3`, re-derived |

**`FINGERPRINT PASS: revision 2026-12-20-b; anchors 6 of 6, 4 re-derived; rows 100: frozen 97 of 97 equal, tracked 2, reported 1`.** `SYSTEM-MAP.md` itself: 1317 lines, 503,550 bytes, `c51821b689969b9e25e0f2ff62a3f37db1a7d204c01df0f1b290070bbed75316`. The map's §0 table, every row with `wc -l`, bytes and SHA-256 as the mode printed them, is `logs/02-fingerprint.log`, whole:

```
[2026-12-20T17:37:40Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-20T17:37:40Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-20T17:37:40Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-20T17:37:40Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-20T17:37:40Z] SYSTEM-MAP.md                                      1317 lines   503550 bytes c51821b689969b9e25e0f2ff62a3f37db1a7d204c01df0f1b290070bbed75316 reported
[2026-12-20T17:37:40Z] BTC-EXECUTOR-INSTRUCTIONS.md                        235 lines    11255 bytes 6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617 frozen equal
[2026-12-20T17:37:40Z] research/twap-divergence.py                        1135 lines    50928 bytes 6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473 frozen equal
[2026-12-20T17:37:40Z] research/selftest-twap-divergence.py                376 lines    16736 bytes ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a frozen equal
[2026-12-20T17:37:40Z] research/tz02-distribution.py                       334 lines    14511 bytes f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4 tracked
[2026-12-20T17:37:40Z] research/pfair.py                                   441 lines    19357 bytes 729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68 frozen equal
[2026-12-20T17:37:40Z] research/selftest-pfair.py                          619 lines    32559 bytes b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa frozen equal
[2026-12-20T17:37:40Z] research/tz06-calibration.py                        577 lines    27138 bytes 715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f frozen equal
[2026-12-20T17:37:40Z] research/tz07a-variance-time.py                     623 lines    28414 bytes 513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771 frozen equal
[2026-12-20T17:37:40Z] research/tz07b-settlement-dispersion.py             515 lines    24926 bytes 424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc frozen equal
[2026-12-20T17:37:40Z] research/tz08a-out-of-sample.py                     745 lines    38822 bytes 37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c frozen equal
[2026-12-20T17:37:40Z] research/tz09-disk-inventory.py                     894 lines    41004 bytes b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6 frozen equal
[2026-12-20T17:37:40Z] research/tz10b-sigma-or-link.py                    1224 lines    61018 bytes 406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088 frozen equal
[2026-12-20T17:37:40Z] research/tz11a-student-link.py                     1231 lines    64732 bytes 0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839 frozen equal
[2026-12-20T17:37:40Z] research/tz12-sized-gate.py                        1157 lines    61637 bytes d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999 frozen equal
[2026-12-20T17:37:40Z] research/tz13-sized-gate-test3.py                  1074 lines    53901 bytes a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd frozen equal
[2026-12-20T17:37:40Z] research/tz14-quote-inventory.py                   2124 lines   109972 bytes 978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02 frozen equal
[2026-12-20T17:37:40Z] research/tz15-phase2-gate.py                       1517 lines    73799 bytes 66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3 frozen equal
[2026-12-20T17:37:40Z] research/tz16a-phase2-decisive-gate.py             2198 lines   111192 bytes 3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125 frozen equal
[2026-12-20T17:37:40Z] research/tz17-settlement-chain.py                  1102 lines    38622 bytes e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92 frozen equal
[2026-12-20T17:37:40Z] research/tz18a-chainbook-capture.py                1683 lines    69517 bytes e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae frozen equal
[2026-12-20T17:37:40Z] research/tz20-capture-under-systemd.py              771 lines    36528 bytes 104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7 frozen equal
[2026-12-20T17:37:40Z] research/tz21-recorder-memory.py                   1284 lines    59009 bytes d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f frozen equal
[2026-12-20T17:37:40Z] research/tz23-maker-m0.py                          1184 lines    54885 bytes 6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f frozen equal
[2026-12-20T17:37:40Z] research/tz24-nesting-b2.py                        1535 lines    76142 bytes 4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b frozen equal
[2026-12-20T17:37:40Z] research/tz26-nesting-b3-capture.py                2492 lines   118466 bytes caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec frozen equal
[2026-12-20T17:37:40Z] research/tz27-pairbook-archive.py                  2078 lines   106284 bytes 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 frozen equal
[2026-12-20T17:37:40Z] research/tz28-pairbook-archive-timer.py            1438 lines    74576 bytes 46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4 frozen equal
[2026-12-20T17:37:40Z] research/tz29-maker-m0-second-look.py              1225 lines    68959 bytes 18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905 frozen equal
[2026-12-20T17:37:40Z] research/tz30-nesting-b3-measure.py                2518 lines   131119 bytes 93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab frozen equal
[2026-12-20T17:37:40Z] research/tz31-who-earns.py                         1523 lines    84775 bytes 7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765 frozen equal
[2026-12-20T17:37:40Z] research/tz32-our-quoting.py                       2576 lines   138209 bytes 6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61 frozen equal
[2026-12-20T17:37:40Z] research/tz33-reward-book-capture.py               3542 lines   175160 bytes a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 frozen equal
[2026-12-20T17:37:40Z] research/tz34-rewardbook-archive-timer.py          1791 lines    99388 bytes 1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72 frozen equal
[2026-12-20T17:37:40Z] research/tz35-advisor-deploy.py                     802 lines    42049 bytes d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5 frozen equal
[2026-12-20T17:37:40Z] research/tz36-advisor-trust.py                      582 lines    32925 bytes a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5 frozen equal
[2026-12-20T17:37:40Z] research/tz37-capital-allocation.py                 808 lines    51269 bytes eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb frozen equal
[2026-12-20T17:37:40Z] research/tz38-adv3-pit-validation.py               1782 lines    90181 bytes 579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b frozen equal
[2026-12-20T17:37:40Z] research/tz39-advisor-checks.py                    1139 lines    73892 bytes 18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3 frozen equal
[2026-12-20T17:37:40Z] research/tz40-advisor-strong.py                    1436 lines    95474 bytes 4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b frozen equal
[2026-12-20T17:37:40Z] research/tz42-advisor-registry.py                  2088 lines   134077 bytes b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f frozen equal
[2026-12-20T17:37:40Z] research/tz43-l0-our-quote.py                      3056 lines   152905 bytes 48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf frozen equal
[2026-12-20T17:37:40Z] research/tz44-l0-inputs-release.py                 1616 lines    90703 bytes 0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190 frozen equal
[2026-12-20T17:37:40Z] research/tz45-l0-rule-w.py                         4299 lines   233655 bytes 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 frozen equal
[2026-12-20T17:37:40Z] research/tz46-capture-room.py                      1644 lines    88254 bytes 363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6 frozen equal
[2026-12-20T17:37:40Z] research/tz49-live-host.py                         2127 lines   113254 bytes efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b frozen equal
[2026-12-20T17:37:40Z] research/tz53-l1-account.py                        3324 lines   188378 bytes e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94 frozen equal
[2026-12-20T17:37:40Z] research/tz54-liq-guard.py                         3323 lines   188349 bytes fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf frozen equal
[2026-12-20T17:37:40Z] research/tz55-liq-guard-v2.py                      3323 lines   188383 bytes 1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35 frozen equal
[2026-12-20T17:37:40Z] research/tz66-liq-guard-v3.py                      3323 lines   188377 bytes 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 frozen equal
[2026-12-20T17:37:40Z] research/tz68-liq-guard-v3-clean.py                3323 lines   188399 bytes 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 frozen equal
[2026-12-20T17:37:40Z] research/tz69-liq-guard-v3-panel.py                3323 lines   188399 bytes 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab frozen equal
[2026-12-20T17:37:40Z] research/tz56-k0-favourite.py                      2269 lines   116543 bytes 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db frozen equal
[2026-12-20T17:37:40Z] research/tz57-k0-poly-second-look.py                751 lines    40826 bytes 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942 frozen equal
[2026-12-20T17:37:40Z] research/tz60-k0-poly-third-look.py                1242 lines    70681 bytes 0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf frozen equal
[2026-12-20T17:37:40Z] research/tz61-v2-round-trip.py                     1670 lines    91355 bytes cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f frozen equal
[2026-12-20T17:37:40Z] research/tz73-sofia-retire.py                      2244 lines   128089 bytes 9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a frozen equal
[2026-12-20T17:37:40Z] research/tz70-capture-host-ssh.py                  2256 lines   117502 bytes e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07 frozen equal
[2026-12-20T17:37:40Z] research/tz74-pm0-maker.py                         1097 lines    64937 bytes e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7 frozen equal
[2026-12-20T17:37:40Z] research/tz75-pm1-weather.py                       1191 lines    70766 bytes a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1 frozen equal
[2026-12-20T17:37:40Z] research/tz70a-capture-host-ssh.py                  979 lines    56134 bytes 7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4 frozen equal
[2026-12-20T17:37:40Z] research/tz58-kalshi-host.py                       2359 lines   118906 bytes 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 frozen equal
[2026-12-20T17:37:40Z] research/tz59-k2-unit.py                            537 lines    25600 bytes e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 frozen equal
[2026-12-20T17:37:40Z] research/tz62-km0-maker.py                          895 lines    50054 bytes 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72 frozen equal
[2026-12-20T17:37:40Z] research/tz63a-k2-balance.py                        793 lines    40440 bytes 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 frozen equal
[2026-12-20T17:37:40Z] docs/l1-sign.html                                   218 lines    11846 bytes f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528 frozen equal
[2026-12-20T17:37:40Z] research/recorder/recorder.py                       651 lines    27821 bytes 0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7 frozen equal
[2026-12-20T17:37:40Z] research/recorder/config.py                         112 lines     4773 bytes 8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d frozen equal
[2026-12-20T17:37:40Z] research/recorder/manifest.py                       254 lines    10002 bytes 79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045 frozen equal
[2026-12-20T17:37:40Z] research/recorder/analyze.py                        813 lines    34705 bytes eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d frozen equal
[2026-12-20T17:37:40Z] research/recorder/probe.py                          227 lines     9324 bytes 50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2 frozen equal
[2026-12-20T17:37:40Z] research/recorder/selftest.py                       573 lines    30591 bytes c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-recorder.service                  23 lines      707 bytes 3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-chainbook.service                 22 lines      724 bytes a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-pairbook.service                  22 lines      761 bytes ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-pairbook-archive.service          17 lines      794 bytes 2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-pairbook-archive.timer            13 lines      417 bytes 07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-rewardbook.service                23 lines      817 bytes 7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-rewardbook-archive.service        17 lines      810 bytes a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/btc-rewardbook-archive.timer          12 lines      435 bytes 7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/adv3-bot.service                      27 lines      863 bytes 82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/l1-bot.service                        29 lines     1014 bytes a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 frozen equal
[2026-12-20T17:37:40Z] engine/l1-bot.py                                   3656 lines   188968 bytes 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/liq-guard.service                     30 lines     1086 bytes 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 frozen equal
[2026-12-20T17:37:40Z] guard/liq-guard.py                                 4693 lines   266328 bytes 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/k2-bot.service                        30 lines     1082 bytes d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 frozen equal
[2026-12-20T17:37:40Z] engine/k2-bot.py                                   3012 lines   160168 bytes bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 frozen equal
[2026-12-20T17:37:40Z] engine/km1-bot.py                                  3595 lines   210313 bytes 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 frozen equal
[2026-12-20T17:37:40Z] engine/kalshi-attest.py                             409 lines    18997 bytes 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 frozen equal
[2026-12-20T17:37:40Z] research/tz64-km1-unit.py                          1027 lines    57219 bytes eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0 frozen equal
[2026-12-20T17:37:40Z] research/tz71a-km1-v2.py                           1046 lines    58211 bytes eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110 frozen equal
[2026-12-20T17:37:40Z] research/tz72-km1-v3.py                            1063 lines    59536 bytes 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/km1-bot.service                       32 lines     1329 bytes 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/kalshi-attest.service                 24 lines     1069 bytes 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 frozen equal
[2026-12-20T17:37:40Z] deploy/systemd/kalshi-attest.timer                   14 lines      447 bytes 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 frozen equal
[2026-12-20T17:37:40Z] advisor/RULE-ADV-3.txt                               33 lines     3203 bytes ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169 frozen equal
[2026-12-20T17:37:40Z] advisor/adv3.py                                     895 lines    51834 bytes 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 frozen equal
[2026-12-20T17:37:40Z] advisor/adv3-bot.py                                2548 lines   157438 bytes c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11 frozen equal
[2026-12-20T17:37:40Z] advisor/selftest-adv3.py                            256 lines    19111 bytes 6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398 frozen equal
[2026-12-20T17:37:40Z] .gitignore                                            5 lines      252 bytes 9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b tracked
[2026-12-20T17:37:40Z] SYSTEM-MAP.md 1317 lines 503550 bytes sha256 c51821b689969b9e25e0f2ff62a3f37db1a7d204c01df0f1b290070bbed75316
[2026-12-20T17:37:40Z] FINGERPRINT PASS: revision 2026-12-20-b; anchors 6 of 6, 4 re-derived; rows 100: frozen 97 of 97 equal, tracked 2, reported 1
[2026-12-20T17:37:40Z] PEAK 36761600 bytes; refused by the hooks 0; exit 0
```

**On `main` at run end** every `frozen` row is unchanged. This run pushed only this report to `main`. `engine/km1-bot.py` is replaced on the branch alone; its `frozen` row moves with the Architect's verdict.

---

## 1. Input

- **Read:** `CryptoTZ/TZ-77-km1-v4.md` (6,539 lines, 413,393 bytes): its text in full, and Appendix C's script. Appendices A and B were extracted by §0.1's script and checked by SHA-256. Of `SYSTEM-MAP.md` revision `2026-12-20-b`: §0 and its table; §3's code-table rows the header names, the units and the trees; §6's rows the header names; §7's thirty-six items the header lists, each read whole; §9's rows O7, O9 and O14. `BTC-EXECUTOR-INSTRUCTIONS.md` was read in full. `main` was at `3b90afe` after `git pull`, PR #74's merge: `research/tz70a-capture-host-ssh.py` was present, so §0.0 read no `MERGE`.
- **Staged by §0.1's script — fourteen lines, each at the TZ's SHA-256** (`logs/01-stage.log`):

```
/root/tz77-work/stage/b-deploy.sh 112 6404 3bdf7a23631491a77b24e974bf617171603af5bf9e33d07c28c11bfee16039af
/root/tz77-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906
/root/tz77-work/stage/engine/km1-bot.py 4127 249043 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2
/root/tz77-work/stage/engine/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6
/root/tz77-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz77-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07
/root/tz77-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz77-work/stage/research/tz72-km1-v3.py 1063 59536 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34
/root/tz77-work/stage/research/tz77-km1-v4.py 1463 80399 16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a
/root/tz77-work/stage/v3/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906
/root/tz77-work/stage/v3/km1-bot.py 3595 210313 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499
/root/tz77-work/stage/v3/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6
/root/tz77-work/stage/v3/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz77-work/stage/v3/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07
```

- **KM1's records and Kalshi's rows, read once by `records` and sent as one gzip stream** (`stream.gz`). They were unpacked by `unpack` and are now the Release's 30 assets (§3). They hold KM1's `orders.jsonl` (500,866 lines, 90,342,418 bytes after the cut), fourteen days of journal, its state, series, prove and stop records and service log, and Kalshi's fills (3,853 rows), settlements (3,831), positions (3) and resting orders (0) of subaccount `1`. The trades table has 3,835 lines. Every UUID was cut to 8 characters: `uuids cut:176963`. The masked secret forms counted 0 each.
- **Nothing was re-collected.** No dataset of the capture host is read.

---

## 2. Measurements

### 2.1 §0.3 — the capture host at the start

`logs/03-host-gate.log`, whole:

```
Sun Dec 20 05:37:46 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     161040 kB
SwapTotal:       3174396 kB
SwapFree:        2450732 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8427343872
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled

MainPID=1301404
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
3794
1
tz70a-work exit=1
/root/btc-5m-twap       3b90afe [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/3be2b803-249e-4bc1-8d65-c33375b29d0d/scratchpad
total 40
drwx------  8 root root  4096 Dec 20 17:36 .
drwx------ 56 root root 12288 Dec 20 17:32 ..
drwx------  5 root root  4096 Dec 19 18:34 27af6fb2-2e09-54b9-b683-41495522d921
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  4 root root  4096 Dec 20 17:36 3be2b803-249e-4bc1-8d65-c33375b29d0d
drwx------  3 root root  4096 Dec 20 17:32 53d069ca-888b-4ade-be38-52b9d7ccf03e
drwx------  3 root root  4096 Dec 19 18:34 8f8dcfd4-100e-4c2f-8cc5-9047d224ad00
drwx------  5 root root  4096 Dec 20 17:32 fecc9991-1faf-5f92-9002-13a92ae97ca2
```

H1 is one `manifest.json`. H2 is `/dev/vda2` at `31612203008` bytes, and `grep -c` printed `10`. H3 is `3.12.3`. H4 is `1` login. The disk had `8,427,343,872` bytes available against `5,661,691,000`. Memory read `MemAvailable` `161,040` kB (`164,904,960` bytes) against `157,499,106`, at the first read.

### 2.2 §0.6 — the Kalshi host: access, identity, the copy and KH

`logs/06-access.log`, whole:

```
access exit=0
256 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II btc-5m-twap executor, capture host to kalshi host (ED25519)
# Host kalshi-host found: line 9 
kalshi-host ED25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
# Host kalshi-host found: line 10 
kalshi-host RSA SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
# Host kalshi-host found: line 11 
kalshi-host ECDSA SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
vultr
root
work tree exit=1
83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/km1-bot-svc/k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  /root/km1-bot-svc/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  /root/km1-bot-svc/tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  /root/km1-bot-svc/km1-bot.service
stop record exit=0
Id=km1-bot.service
ActiveState=failed
UnitFileState=enabled

Id=k2-bot.service
ActiveState=failed
UnitFileState=enabled

Id=kalshi-attest.timer
ActiveState=active
UnitFileState=enabled
     Avail
7359352832
mkdir exit=0
copy exit=0
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  engine/km1-bot.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  engine/km1-bot.service
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499  v3/km1-bot.py
3bdf7a23631491a77b24e974bf617171603af5bf9e33d07c28c11bfee16039af  b-deploy.sh
16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a  tz77-km1-v4.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  tz72-km1-v3.py
[2026-12-20T17:38:22Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-20T17:38:22Z] KH1 Ubuntu 24.04 PASS
[2026-12-20T17:38:22Z] KH2 Python 3.12 PASS
[2026-12-20T17:38:22Z] KH3 not the capture host PASS
[2026-12-20T17:38:22Z] KH4 not the live host in Sofia PASS
[2026-12-20T17:38:22Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-20T17:38:22Z] KH PASS: 5 of 5
[2026-12-20T17:38:22Z] END host; peak 56160256 bytes; refused 0; lookups 0, requests 0
KH exit=0
```

### 2.3 §0.6 — G-LOGINS

`logs/06-logins.log`, whole:

```
[2026-12-20T17:38:34Z] K2 k2-bot.py logins, python 3.12.3
[2026-12-20T17:38:39Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 214316 lines
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:15:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:20:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:20:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:31:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:31:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:32:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:33:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:34:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:36:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:37:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:38:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:38:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:39:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:39:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:40:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:40:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:41:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:41:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:44:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:44:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:44:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:44:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:45:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T10:45:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:57:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:57:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:58:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:59:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T11:59:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:03:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:04:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:04:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:04:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:05:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:06:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:07:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:08:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:09:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:11:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:12:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:13:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:14:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:17:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:18:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:19:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:20:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:21:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:22:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-11-30T12:24:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-04T16:56:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:51:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:52:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:52:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:56:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:57:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:57:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:58:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:58:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:59:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T09:59:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:00:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:00:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:01:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:01:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:02:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:02:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:03:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:03:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:04:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:05:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:06:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:06:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:06:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:07:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:07:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:07:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:08:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:09:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:10:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:11:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:12:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:12:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:13:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:14:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:15:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:16:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:17:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:18:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:19:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:20:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:21:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:22:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:23:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:24:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:25:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:26:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:27:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:27:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:28:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:31:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T10:58:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T11:46:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T13:07:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T13:16:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T13:40:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T14:30:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T14:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T14:45:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T14:59:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T14:59:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T15:54:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T16:21:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T17:00:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:28:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:29:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:29:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:29:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T19:40:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:19:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:19:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:20:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:21:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:27:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:27:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:27:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:27:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:28:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:28:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:29:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:29:55Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:30:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:31:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:31:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:31:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:31:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:31:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:32:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:32:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:34:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:35:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:36:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:37:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:38:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:39:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:40:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:41:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:43:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:44:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:45:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T21:46:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-06T22:34:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T04:52:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:11:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:52Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:13:55Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:14:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:14:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:14:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:14:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:15:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:15:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:15:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:16:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:16:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:17:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:17:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:18:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:19:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:19:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:20:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:20:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:21:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:21:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:22:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:23:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:23:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:24:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:24:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:24:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:25:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:25:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:25:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:26:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:26:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:27:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:27:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:27:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:28:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:28:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:29:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:29:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:30:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:30:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:30:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:31:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:31:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:32:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:32:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:33:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:33:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:33:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:34:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:34:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:35:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:35:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:36:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:36:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:36:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:37:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:37:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:38:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:38:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:39:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:40:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:40:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T11:41:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T13:45:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T16:26:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-07T21:36:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-12T10:18:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-12T19:51:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-12T23:26:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-13T12:17:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-14T06:11:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] ACCEPTED 2026-12-20T17:38:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-20T17:38:39Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-14T06:11:56Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-13T12:17:28Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-12T23:26:36Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-12T19:51:34Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-12T10:18:45Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-07T21:36:38Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-07T16:26:16Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-07T13:45:28Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-07T11:11:07Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-07T04:52:14Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T22:34:38Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T19:40:17Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T17:00:13Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T16:21:32Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T15:54:22Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T14:59:22Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T14:59:08Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T14:45:03Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T14:35:30Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T14:30:04Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T13:40:38Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T13:16:38Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T13:07:36Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T11:46:51Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T10:58:57Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-06T10:06:46Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-12-04T16:56:10Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-12-20T17:38:39Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-20T17:38:39Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-12-20T17:38:39Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-20T17:38:39Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-20T17:38:39Z] L1 the journal holds this boot from its first minute PASS
[2026-12-20T17:38:39Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-20T17:38:39Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-20T17:38:39Z] L4 root's one authorized key the Executor's PASS
[2026-12-20T17:38:39Z] L5 no other account holds a key PASS
[2026-12-20T17:38:39Z] G-LOGINS PASS: 5 of 5; acceptances 419, foreign 0; sessions 188
[2026-12-20T17:38:39Z] END logins; peak 46190592 bytes; refused 0; lookups 0, requests 0
logins exit=0
sessions of another address but the Boss's own of 2026-11-28: 0
```

### 2.4 §3.2 — `why`: the stop and its host

`logs/32-why.log`, whole:

```
[2026-12-20T17:40:35Z] WHY the stop record: {"cancel_all": 204, "code_sha256": "83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499", "detail": "the record of KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s", "reason": "UNCONFIRMED", "resting_gone": 2, "t": 1797716631.237601}
[2026-12-20T17:40:35Z] WHY stopped at 2026-12-19T21:43:51Z
[2026-12-20T17:40:35Z] WHY the unit: ActiveState=failed ExecMainExitTimestamp=Sat 2026-12-19 21:43:52 UTC ExecMainStartTimestamp=Thu 2026-12-17 06:20:03 UTC ExecMainStatus=3 MainPID=0 MemoryPeak=132386816 NRestarts=0 Result=exit-code SubState=failed UnitFileState=enabled
[2026-12-20T17:40:35Z] WHY the stop history: 1-drill.json 2-reprove.json 3-reprove.json
[2026-12-20T17:40:35Z] WHY the state: {"attest_exp": 1797750289, "attest_read": 403, "attest_src": "reader", "b0": "50", "cash": "385707/10000", "cash_t": 1797716569.466768, "ceil": "50", "digest_mark": {"n": 3641, "result": "-9769/10000", "t": 1797703200, "won": 3153}, "fills_ts": 1797716549.097036, "hold": null, "reading": {"at": 1797663611.4529083, "earn": "-4.46622988662619212699834717962734771997920706752275297798589", "n": 1200, "no_earn": "1.75641243845022980111845253816271583176212135941878857926819", "verdict": "UNDECIDABLE"}, "scans": 3834, "settles_ts": 1797716618.84502, "start_ts": 1796551767}
[2026-12-20T17:40:35Z] WHY its files: orders.jsonl:94477518 prove-1.json:1816 prove-2.json:1555 prove-3.json:1664 series.json:166632 service.log:3271 state.json:886 stop.json:287 journal/2026-12-06.jsonl:2365413 journal/2026-12-07.jsonl:9928491 journal/2026-12-08.jsonl:5391005 journal/2026-12-09.jsonl:5487500 journal/2026-12-10.jsonl:3196728 journal/2026-12-11.jsonl:3279140 journal/2026-12-12.jsonl:6870785 journal/2026-12-13.jsonl:8806958 journal/2026-12-14.jsonl:5160401 journal/2026-12-15.jsonl:5839185 journal/2026-12-16.jsonl:2746548 journal/2026-12-17.jsonl:5441241 journal/2026-12-18.jsonl:6921892 journal/2026-12-19.jsonl:10270701 stops/1-drill.json:273 stops/2-reprove.json:212 stops/3-reprove.json:212
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-06: attest:16 cancel:4730 closed:165 command:2 fill:262 prune:4 queue:776 recon:3 replace:3779 result:4932 scan:167 settle:60 start:2 stop:2 term:1
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-07: attest:24 cancel:19911 closed:488 fill:936 hour:12 prune:71 queue:1433 recon:5 replace:17076 result:20141 scan:289 settle:652 start:1 stop:1 term:1 tg:4
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-08: attest:24 cancel:11251 closed:213 fill:206 hour:24 prune:73 queue:1436 reading:1 recon:13 replace:9240 result:11295 scan:288 settle:257 tg:2
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-09: attest:25 cancel:10683 closed:288 fill:1663 hour:24 ledger:6 prune:79 queue:1427 reading:1 recon:3 replace:8658 result:10858 scan:288 settle:1517 start:2 term:2 tg:2
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-10: attest:24 cancel:6522 closed:341 fill:217 hour:22 ledger:1 prune:74 queue:1317 reading:1 replace:4804 result:6744 scan:288 settle:182 tg:1
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-11: attest:24 cancel:6652 closed:300 fill:297 hour:24 prune:67 queue:1436 replace:4785 result:6843 scan:288 settle:330 tg:1
[2026-12-20T17:40:35Z] WHY the journal of 2026-12-12: attest:24 cancel:13874 closed:400 fill:403 hour:24 prune:65 queue:1432 reading:1 recon:1 replace:11711 result:14058 scan:288 settle:384
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-13: attest:24 cancel:17592 closed:434 fill:429 hour:24 prune:75 queue:1429 reading:2 recon:2 replace:14619 result:17643 scan:287 settle:402
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-14: attest:24 cancel:10721 closed:329 fill:324 hour:24 prune:85 queue:1435 reading:2 replace:8043 result:10822 scan:288 settle:314
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-15: attest:24 cancel:11753 closed:202 command:1 fill:198 hour:24 prune:72 queue:1436 reading:1 replace:9943 result:11833 scan:288 settle:238 tg:6
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-16: attest:24 cancel:5812 closed:230 fill:230 hour:24 prune:83 queue:1436 reading:1 replace:3708 result:5876 scan:288 settle:233 tg:5
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-17: attest:24 cancel:9549 closed:430 fill:3251 hour:22 ledger:2 prune:88 queue:1315 reading:1 replace:7703 result:9891 scan:288 settle:3104 start:1 term:1 tg:5
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-18: attest:24 cancel:14234 closed:310 fill:309 hour:24 prune:80 queue:1433 replace:11950 result:14385 scan:288 settle:326 tg:8
[2026-12-20T17:40:36Z] WHY the journal of 2026-12-19: attest:22 cancel:20071 closed:345 fill:347 hour:22 prune:53 queue:1291 reading:1 replace:18105 result:20244 scan:260 settle:327 stop:1 tg:5
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"code_sha256":"800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1","detail":"\u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043a\u043d\u043e\u043f\u043a\u0438","k":"stop","reason":"drill","resting_gone":1,"t":1796551902.4654996}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1","fills":0,"k":"start","orders":4,"settles":0,"t":1796551953.187}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"k":"term","resting_gone":3,"t":1796592533.206}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"code_sha256":"361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24","detail":"the reprove's own stop","k":"stop","reason":"reprove","resting_gone":2,"t":1796592605.1732333}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24","fills":53,"k":"start","orders":1271,"settles":5,"t":1796592608.18}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"k":"term","resting_gone":2,"t":1796642540.67}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","detail":"the reprove's own stop","k":"stop","reason":"reprove","resting_gone":2,"t":1796642635.9835372}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","fills":299,"k":"start","orders":10681,"settles":167,"t":1796642640.846}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-0.701057104275552709511737679431637228798194734413710756156651","k":"reading","n":100,"no_earn":"0.509363744981760693935706026439134727716454376268797160230818","t":1796713223.063,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"k":"term","resting_gone":1,"t":1796798337.171}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","fills":734,"k":"start","orders":5524,"settles":667,"t":1796798362.378}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"k":"term","resting_gone":1,"t":1796798412.608}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","fills":734,"k":"start","orders":5524,"settles":667,"t":1796798417.947}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-2.21655138384804260922374773834021723143046135328863480873366","k":"reading","n":200,"no_earn":"1.70019268065490072464970298482905692142538900754943525810101","t":1796799636.223,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-1.92569309681823121108740073500831353461998890934078266512682","k":"reading","n":300,"no_earn":"1.32500883329275870751141377139188037921935831488703248254419","t":1796886000.727,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-1.75146955419232762745070894815527835354387210080474876215064","k":"reading","n":400,"no_earn":"0.967821348900410122084216318830118305935862562220767302035411","t":1797058824.136,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-1.93958183442259628702340153183753662025026325792016303483599","k":"reading","n":500,"no_earn":"0.957560082907554617322381257606165771084897026397031545079072","t":1797145244.911,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-1.57368151067329854191970539686555713884711297501767063057161","k":"reading","n":600,"no_earn":"0.492106079354512190222284714177673622428659093996777634362107","t":1797145244.978,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-2.44085592696452285293917387562388359485703159983793045319507","k":"reading","n":700,"no_earn":"1.06767057224189387498629672138166789514181638581467031125158","t":1797231605.075,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-3.88598583156494185611730372834862598890832299895074203470434","k":"reading","n":800,"no_earn":"2.06531348077750292488921945890900554344535128677698172843156","t":1797231605.174,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-3.76080576359950305114122521409004611695536854095575667431061","k":"reading","n":900,"no_earn":"1.79149224451086440047916521670768051997336455657761200808975","t":1797318050.404,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-3.67734784757510902504769968042166396690498164198694360849905","k":"reading","n":1000,"no_earn":"1.61954370743893278109789173430368405166313910857584606292628","t":1797404406.872,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"k":"term","resting_gone":2,"t":1797488403.162}
[2026-12-20T17:40:36Z] WHY event: {"b0":"50","ceil":"50","code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","fills":3047,"k":"start","orders":7312,"settles":2932,"t":1797488438.541}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-3.02828932094358520838905382503862883176522388065586090687501","k":"reading","n":1100,"no_earn":"0.823418279440224701864363625933301638852694552717068196973172","t":1797490812.36,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"earn":"-4.46622988662619212699834717962734771997920706752275297798589","k":"reading","n":1200,"no_earn":"1.75641243845022980111845253816271583176212135941878857926819","t":1797663611.453,"verdict":"UNDECIDABLE"}
[2026-12-20T17:40:36Z] WHY event: {"cancel_all":204,"code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","detail":"the record of KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s","k":"stop","reason":"UNCONFIRMED","resting_gone":2,"t":1797716631.237601}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-2cb0c947d42946de","fill":"1/10","k":"closed","status":"executed","t":1797716561.632,"ticker":"KXNFLRECPROT-26DEC19SEAPHI-PHISBARKLEY26-4"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"http":400,"k":"queue","t":1797716569.331}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-807770f935b95a08","fill":"0","k":"cancel","reduced":"1/10","t":1797716570.976,"ticker":"KXEREDIVISIE1H-26DEC20NIJADO-ADO","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-72743ada8daa5f06","fill":"0","k":"result","ms":270,"oid":"01a29041...","price":"21/25","side":"no","status":"live","t":1797716571.33,"ticker":"KXEREDIVISIE1H-26DEC20NIJADO-ADO"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXEREDIVISIE1H|2026-12-20","new":"21/25","old":"83/100","t":1797716571.331,"ticker":"KXEREDIVISIE1H-26DEC20NIJADO-ADO","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-ab7ea509291ec663","fill":"0","k":"cancel","reduced":"1/10","t":1797716571.46,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-51cafda5704b6cc1","fill":"0","k":"result","ms":263,"oid":"01a29041...","price":"23/25","side":"no","status":"live","t":1797716571.85,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716571.851,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-51cafda5704b6cc1","fill":"0","k":"cancel","reduced":"1/10","t":1797716575.932,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-20d9474832a8f087","fill":"0","k":"result","ms":274,"oid":"01a29042...","price":"93/100","side":"no","status":"live","t":1797716576.29,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"93/100","old":"23/25","t":1797716576.291,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-20d9474832a8f087","fill":"0","k":"cancel","reduced":"1/10","t":1797716581.086,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-d5fcedbb1dc83817","fill":"0","k":"result","ms":274,"oid":"01a29042...","price":"23/25","side":"no","status":"live","t":1797716581.45,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716581.45,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-d5fcedbb1dc83817","fill":"0","k":"cancel","reduced":"1/10","t":1797716585.924,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-fe51a2a14e025b0d","fill":"0","k":"result","ms":260,"oid":"01a29042...","price":"93/100","side":"no","status":"live","t":1797716586.28,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"93/100","old":"23/25","t":1797716586.281,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-fe51a2a14e025b0d","fill":"0","k":"cancel","reduced":"1/10","t":1797716590.93,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-15bfce2ed1e763c2","fill":"0","k":"result","ms":272,"oid":"01a29042...","price":"23/25","side":"no","status":"live","t":1797716591.29,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716591.291,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-15bfce2ed1e763c2","fill":"0","k":"cancel","reduced":"1/10","t":1797716596.058,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-42aa0dbec6a78e7d","fill":"0","k":"result","ms":276,"oid":"01a29042...","price":"93/100","side":"no","status":"live","t":1797716596.42,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"93/100","old":"23/25","t":1797716596.421,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-42aa0dbec6a78e7d","fill":"0","k":"cancel","reduced":"1/10","t":1797716601.109,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-b4f7e5de24f192e2","fill":"0","k":"result","ms":274,"oid":"01a29042...","price":"23/25","side":"no","status":"live","t":1797716601.47,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716601.47,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-b4f7e5de24f192e2","fill":"0","k":"cancel","reduced":"1/10","t":1797716606.059,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-c41270586a24efa8","fill":"0","k":"result","ms":268,"oid":"01a29042...","price":"93/100","side":"no","status":"live","t":1797716606.42,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"93/100","old":"23/25","t":1797716606.42,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-c41270586a24efa8","fill":"0","k":"cancel","reduced":"1/10","t":1797716611.068,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-d94ca23804e75f12","fill":"0","k":"result","ms":271,"oid":"01a29042...","price":"23/25","side":"no","status":"live","t":1797716611.43,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716611.431,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-d94ca23804e75f12","fill":"0","k":"cancel","reduced":"1/10","t":1797716615.927,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-5402c83070b1c40c","fill":"0","k":"result","ms":263,"oid":"01a29042...","price":"93/100","side":"no","status":"live","t":1797716616.28,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"93/100","old":"23/25","t":1797716616.281,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-5402c83070b1c40c","fill":"0","k":"cancel","reduced":"1/10","t":1797716620.969,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","why":"price"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"coid":"km1-bfdf455c113e9668","fill":"0","k":"result","ms":263,"oid":"01a29042...","price":"23/25","side":"no","status":"live","t":1797716621.32,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"replace","key":"KXNFLTEAMFIRSTTD|2026-12-20","new":"23/25","old":"93/100","t":1797716621.321,"ticker":"KXNFLTEAMFIRSTTD-26DEC19CHIBUF-BUF-DKINCAID86","what":"live"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"k":"settle","result":"no","revenue":"0","t":1797716622.28,"ticker":"KXSERIEATEAMTOTAL-26DEC19ROMJUV-ROM1"}
[2026-12-20T17:40:36Z] WHY the journal's end: {"cancel_all":204,"code_sha256":"83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499","detail":"the record of KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s","k":"stop","reason":"UNCONFIRMED","resting_gone":2,"t":1797716631.237601}
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:11:43Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:11:43Z] SERVE the stop record stands: drill at 2026-12-06T10:11:42Z; peak 49807360 bytes; refused 0; lookups 0, requests 0
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:11:43Z] END serve; peak 49807360 bytes; refused 0; lookups 0, requests 0
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:12:32Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:12:32Z] MemAvailable read 1: 632205312 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:12:32Z] available on /: 16606367744 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T10:12:33Z] SERVE start: 4 orders, 0 live, 0 fills, 0 settlements, at risk 0,00
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:28:53Z] SERVE exit 0; peak 198324224 bytes; refused 0; lookups 13, requests 56751
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:28:53Z] END serve; peak 198324224 bytes; refused 0; lookups 13, requests 56751
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:30:07Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:30:07Z] MemAvailable read 1: 395427840 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:30:07Z] available on /: 14064259072 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-06T21:30:08Z] SERVE start: 1271 orders, 0 live, 53 fills, 5 settlements, at risk 4,42
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:22:20Z] SERVE exit 0; peak 88764416 bytes; refused 0; lookups 17, requests 85249
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:22:20Z] END serve; peak 88764416 bytes; refused 0; lookups 17, requests 85249
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:23:58Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:23:58Z] MemAvailable read 1: 408354816 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:23:58Z] available on /: 7641882624 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-07T11:24:00Z] SERVE start: 10681 orders, 0 live, 299 fills, 167 settlements, at risk 11,62
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:38:57Z] SERVE exit 0; peak 99332096 bytes; refused 0; lookups 82, requests 197162
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:38:58Z] END serve; peak 99332096 bytes; refused 0; lookups 82, requests 197162
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:39:01Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:39:02Z] MemAvailable read 1: 392429568 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:39:02Z] available on /: 7254130688 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:39:22Z] SERVE start: 5524 orders, 2 live, 734 fills, 667 settlements, at risk 6,75
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:12Z] SERVE exit 0; peak 64757760 bytes; refused 0; lookups 2, requests 245
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:12Z] END serve; peak 64757760 bytes; refused 0; lookups 2, requests 245
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:13Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:13Z] MemAvailable read 1: 430895104 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:13Z] available on /: 6801784832 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-09T06:40:17Z] SERVE start: 5524 orders, 0 live, 734 fills, 667 settlements, at risk 6,58
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:03Z] SERVE exit 0; peak 113311744 bytes; refused 0; lookups 220, requests 956323
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:03Z] END serve; peak 113311744 bytes; refused 0; lookups 220, requests 956323
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:04Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:04Z] MemAvailable read 1: 444248064 bytes, floor 230208000
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:04Z] available on /: 7259635712 bytes, floor 2247483648
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-17T06:20:38Z] SERVE start: 7312 orders, 0 live, 3047 fills, 2932 settlements, at risk 9,03
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-19T21:43:51Z] SERVE exit 3; peak 114176000 bytes; refused 0; lookups 84, requests 374468
[2026-12-20T17:40:36Z] WHY the log's end: [2026-12-19T21:43:51Z] END serve; peak 115748864 bytes; refused 0; lookups 84, requests 374468
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T10:11:43+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T10:11:43+00:00 vultr systemd[1]: km1-bot.service: Main process exited, code=exited, status=3/NOTIMPLEMENTED
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T10:11:43+00:00 vultr systemd[1]: km1-bot.service: Failed with result 'exit-code'.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T10:12:32+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T21:28:23+00:00 vultr systemd[1]: Stopping km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host...
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T21:28:53+00:00 vultr systemd[1]: km1-bot.service: Deactivated successfully.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T21:28:53+00:00 vultr systemd[1]: Stopped km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T21:28:53+00:00 vultr systemd[1]: km1-bot.service: Consumed 37min 48.903s CPU time, 182.5M memory peak, 125.6M memory swap peak.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-06T21:30:06+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-07T11:22:15+00:00 vultr systemd[1]: Stopping km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host...
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-07T11:22:21+00:00 vultr systemd[1]: km1-bot.service: Deactivated successfully.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-07T11:22:21+00:00 vultr systemd[1]: Stopped km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-07T11:22:21+00:00 vultr systemd[1]: km1-bot.service: Consumed 39min 15.894s CPU time, 78.6M memory peak, 14.8M memory swap peak.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-07T11:23:58+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:38:56+00:00 vultr systemd[1]: Stopping km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host...
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:39:00+00:00 vultr systemd[1]: km1-bot.service: Deactivated successfully.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:39:00+00:00 vultr systemd[1]: Stopped km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:39:00+00:00 vultr systemd[1]: km1-bot.service: Consumed 1h 39min 40.378s CPU time, 83.8M memory peak, 26.6M memory swap peak.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:39:00+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:40:11+00:00 vultr systemd[1]: Stopping km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host...
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:40:13+00:00 vultr systemd[1]: km1-bot.service: Deactivated successfully.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:40:13+00:00 vultr systemd[1]: Stopped km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:40:13+00:00 vultr systemd[1]: km1-bot.service: Consumed 8.022s CPU time, 63.5M memory peak, 14.6M memory swap peak.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-09T06:40:13+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-17T06:19:59+00:00 vultr systemd[1]: Stopping km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host...
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-17T06:20:03+00:00 vultr systemd[1]: km1-bot.service: Deactivated successfully.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-17T06:20:03+00:00 vultr systemd[1]: Stopped km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-17T06:20:03+00:00 vultr systemd[1]: km1-bot.service: Consumed 9h 50min 23.524s CPU time, 110.5M memory peak, 54.5M memory swap peak.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-17T06:20:03+00:00 vultr systemd[1]: Started km1-bot.service - KM1 - resting bids for the favourite on Kalshi from subaccount 1, from the Kalshi host.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-19T21:43:52+00:00 vultr systemd[1]: km1-bot.service: Main process exited, code=exited, status=3/NOTIMPLEMENTED
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-19T21:43:52+00:00 vultr systemd[1]: km1-bot.service: Failed with result 'exit-code'.
[2026-12-20T17:40:36Z] WHY systemd: 2026-12-19T21:43:52+00:00 vultr systemd[1]: km1-bot.service: Consumed 4h 40min 8.121s CPU time, 126.2M memory peak, 21.2M memory swap peak.
[2026-12-20T17:40:38Z] WHY the kernel out of memory: 0 lines
[2026-12-20T17:40:38Z] WHY `/`: 24566575104 bytes, 7358304256 available; KM1 holds below 2247483648; a start needs 3247483648
[2026-12-20T17:40:38Z] WHY the memory: MemTotal=1002115072 MemAvailable=455684096 SwapTotal=2516578304 SwapFree=2074910720
[2026-12-20T17:40:38Z] WHY booted 2026-11-28T13:23:40Z
[2026-12-20T17:40:44Z] WHY room taken:    16046039040 /
[2026-12-20T17:40:44Z] WHY room taken:     9497202688 /var
[2026-12-20T17:40:44Z] WHY room taken:     9050992640 /var/lib
[2026-12-20T17:40:44Z] WHY room taken:     8589955072 /var/lib/studio-disk
[2026-12-20T17:40:44Z] WHY room taken:     3811901440 /usr
[2026-12-20T17:40:44Z] WHY room taken:     2382790656 /usr/lib
[2026-12-20T17:40:44Z] WHY room taken:      755646464 /usr/lib/x86_64-linux-gnu
[2026-12-20T17:40:44Z] WHY room taken:      695373824 /usr/lib/firmware
[2026-12-20T17:40:44Z] WHY room taken:      476467200 /usr/share
[2026-12-20T17:40:44Z] WHY room taken:      423817216 /usr/bin
[2026-12-20T17:40:44Z] WHY room taken:      326189056 /usr/src
[2026-12-20T17:40:44Z] WHY room taken:      324653056 /usr/lib/modules
[2026-12-20T17:40:44Z] WHY room taken:      234885120 /var/cache
[2026-12-20T17:40:44Z] WHY room taken:      223432704 /var/lib/apt
[2026-12-20T17:40:44Z] WHY room taken:      210886656 /boot
[2026-12-20T17:40:44Z] WHY room taken:      208887808 /var/log
[2026-12-20T17:40:44Z] WHY room taken:      188022784 /usr/lib/llvm-18
[2026-12-20T17:40:44Z] WHY room taken:      184745984 /var/cache/apt
[2026-12-20T17:40:44Z] WHY room taken:      176488448 /var/lib/km1-bot
[2026-12-20T17:40:44Z] WHY room taken:      172888064 /var/log/journal
[2026-12-20T17:40:44Z] WHY room taken:      149950464 /usr/share/dict
[2026-12-20T17:40:44Z] WHY room taken:      134713344 /usr/lib/python3
[2026-12-20T17:40:44Z] WHY room taken:      133455872 /usr/src/linux-headers-6.8.0-155
[2026-12-20T17:40:44Z] WHY room taken:      133410816 /usr/src/linux-headers-6.8.0-149
[2026-12-20T17:40:44Z] WHY room taken:      131371008 /usr/libexec
[2026-12-20T17:40:45Z] WHY Docker: Images: 564.8MB, 0B (0%) to free
[2026-12-20T17:40:45Z] WHY Docker: Containers: 0B, 0B to free
[2026-12-20T17:40:45Z] WHY Docker: Local Volumes: 67.4MB, 0B (0%) to free
[2026-12-20T17:40:45Z] WHY Docker: Build Cache: 0B, 0B to free
[2026-12-20T17:40:45Z] WHY the attestation: {"exp": 1798391727, "http": 200, "keys": 2, "t": 1797787940.778}
[2026-12-20T17:40:45Z] WHY the attestation ends 2026-12-27T17:15:27Z
[2026-12-20T17:40:45Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-20T17:40:45Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-20T17:40:45Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-20T17:40:45Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-20T17:40:45Z] STUDIO PASS (2) / keeps 6 GB: 7358304256 bytes available
[2026-12-20T17:40:45Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-20T17:40:45Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-20T17:40:45Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-20T17:40:45Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-20T17:40:45Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-20T17:40:45Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-20T17:40:45Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 76 commands, upgrades []
[2026-12-20T17:40:45Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-20T17:40:45Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-20T17:40:45Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-20T17:40:45Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-20T17:40:45Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-20T17:40:45Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-20T17:40:45Z] G-WHY READ: class CLEAR; nothing unread
[2026-12-20T17:40:45Z] PEAK 102490112 bytes; refused by the hooks 0; exit 0
why exit=0
```

### 2.5 §3.3 — `records`: KM1's results from Kalshi's rows, and the order its stop names

`logs/33-records.log`, whole:

```
Sun Dec 20 05:40:51 PM UTC 2026
[2026-12-20T17:40:53Z] RECORD km1--journal--2026-12-06.jsonl: 14901 lines, 2365413 bytes, sha256 dab90369a0e1c713ff41d4abbf889dc5fde28ae3eda663f25fcd41ac5b96f887
[2026-12-20T17:40:55Z] RECORD km1--journal--2026-12-07.jsonl: 61045 lines, 9928491 bytes, sha256 5b9a5c5b26c8e464831b0665d4a082639213e39e040d826cca60a0b49ac296c3
[2026-12-20T17:40:57Z] RECORD km1--journal--2026-12-08.jsonl: 34323 lines, 5391005 bytes, sha256 dba0adfa50b5831609ae62254e828e1885dc50f579d8299ad6eaca1401dd4c82
[2026-12-20T17:40:58Z] RECORD km1--journal--2026-12-09.jsonl: 35526 lines, 5487500 bytes, sha256 859a733fd72b259c737ac907945b2354df683d350d2f6bdb10407746463fadfb
[2026-12-20T17:40:59Z] RECORD km1--journal--2026-12-10.jsonl: 20538 lines, 3196728 bytes, sha256 b852d9c19eb5f04077ec216d225818cefd6b00b7c205adc535c750fa8dfa36e0
[2026-12-20T17:41:00Z] RECORD km1--journal--2026-12-11.jsonl: 21047 lines, 3279140 bytes, sha256 11217ee7cb7ed5ee03ce8e32af156a2d66f816bc61bb74ea24e884e96039a687
[2026-12-20T17:41:02Z] RECORD km1--journal--2026-12-12.jsonl: 42665 lines, 6870785 bytes, sha256 55eab36d872492f9fb804d3fbbfff3cad8db3ff309fb256bec9323c9e5adf54e
[2026-12-20T17:41:05Z] RECORD km1--journal--2026-12-13.jsonl: 52962 lines, 8806958 bytes, sha256 d96c0e1fc1090c8f8ec02ba9367b5b776c9e1a3d24c26f98e482e5b57791d9b2
[2026-12-20T17:41:06Z] RECORD km1--journal--2026-12-14.jsonl: 32411 lines, 5160401 bytes, sha256 6f32927e31cd3f5ea213d28e823e6e8c350c0493ce3ce8035a28ef16e78da232
[2026-12-20T17:41:08Z] RECORD km1--journal--2026-12-15.jsonl: 36019 lines, 5839185 bytes, sha256 6184a8f102c0d8ec2ffd9c311b2312a954d78c052e005ee4ae3df0190d0723d9
[2026-12-20T17:41:08Z] RECORD km1--journal--2026-12-16.jsonl: 17950 lines, 2746548 bytes, sha256 b4a8895887dd059e96a8510c2ff47367b3c2dd5555b35137ab92aef9e2947110
[2026-12-20T17:41:10Z] RECORD km1--journal--2026-12-17.jsonl: 35675 lines, 5441241 bytes, sha256 d6c9b2bc5235b9c2f3870e264679940d0d9a8545ed0c3b1c13adc2cc01c720dd
[2026-12-20T17:41:12Z] RECORD km1--journal--2026-12-18.jsonl: 43371 lines, 6921892 bytes, sha256 c366dab7e441d0d0808b77559252abfc7f505edbebd32c165422de96215efdc1
[2026-12-20T17:41:14Z] RECORD km1--journal--2026-12-19.jsonl: 61094 lines, 10270701 bytes, sha256 e96671360bfcc16d4329e4258ccc624e2d621f3c326b76c110e7b0b9154eec00
[2026-12-20T17:41:36Z] RECORD km1--orders.jsonl: 500866 lines, 90342418 bytes, sha256 e05ef3da215572a72c8b7e17ff0f063128e3bcc00101e3d564782780f1c689de
[2026-12-20T17:41:36Z] RECORD km1--prove-1.json: 77 lines, 1816 bytes, sha256 51f011c95d5ac4d7322f3ee0b86d416f9f9ad677b47b069d83de69ed2c88f64b
[2026-12-20T17:41:36Z] RECORD km1--prove-2.json: 70 lines, 1555 bytes, sha256 bfe5f58da1839532a2cd7fe3d83e2fa8d37bf14db3ecb0e30d74664c386b1b66
[2026-12-20T17:41:36Z] RECORD km1--prove-3.json: 71 lines, 1664 bytes, sha256 2ea7b968397db7c17d62921ecec9bc2ca09a1269093ab7fd5c737e6167e5beeb
[2026-12-20T17:41:37Z] RECORD km1--series.json: 1 lines, 166632 bytes, sha256 ea5fbbaf0756b963f5d6e264440f8283d348f1776ac8cec765be4d8391fdf123
[2026-12-20T17:41:37Z] RECORD km1--service.log: 39 lines, 3271 bytes, sha256 dac7d59ea20af4c5fd4ea5feb0d380ae6240cace0d55686bc9d8b5af282373cd
[2026-12-20T17:41:37Z] RECORD km1--state.json: 38 lines, 886 bytes, sha256 a419c0653113a139c33ed21ee4f3f894c7c86acdc7d04c3455276b2afdb76c2b
[2026-12-20T17:41:37Z] RECORD km1--stop.json: 8 lines, 287 bytes, sha256 bcdb4f3c0f97c913995520a69ca0de8c44e014dbf43abf1c3a38a804752e6216
[2026-12-20T17:41:37Z] RECORD km1--stops--1-drill.json: 8 lines, 273 bytes, sha256 1834970d8eac06d329c4a3b061ca68205988e81a4b181ba491157c7482515ed5
[2026-12-20T17:41:37Z] RECORD km1--stops--2-reprove.json: 8 lines, 212 bytes, sha256 4894dd2686283ebade3638685f6ac16eeddb33079a7c6c27d55a8116df0e3e99
[2026-12-20T17:41:37Z] RECORD km1--stops--3-reprove.json: 8 lines, 212 bytes, sha256 037ded0e358b6c7adc1b91e601025aa71eab85546e0bcef0874c6ee031653cab
[2026-12-20T17:41:45Z] VENUE fills: 3853 rows, 1736006 bytes, sha256 2cd2192f369bafc7cec128acef373e4df060d32f00a6c9626190fdd53b538b43
[2026-12-20T17:41:47Z] VENUE settlements: 3831 rows, 1473973 bytes, sha256 b3edcf3aedf9f75587b91c44c599c9588af3af10135ddbcf391bd4b7a7903c4a
[2026-12-20T17:41:47Z] VENUE positions: 3 rows, 845 bytes, sha256 8c3dee44a0e5bc58060d21ca7539638213693fd8bf22633f58b4cc6a74898f72
[2026-12-20T17:41:47Z] VENUE resting: 0 rows, 0 bytes, sha256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
[2026-12-20T17:41:54Z] STOPPED ORDER 01a28f92 on KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110: not listed by Kalshi; orders of its market unread
[2026-12-20T17:42:22Z] LEDGER KM1's own code over them: no stop
[2026-12-20T17:42:24Z] TRADES km1--trades.csv: 3835 lines, 496564 bytes, sha256 e9d4900174ffa8173b2e80323d8413ea61848066a117d921b1dd75e50ed4eae1
[2026-12-20T17:42:24Z] RESULT all: settled 3831, won 3318, lost 513; contracts 382.64; cost 335.8453; result -0.8853 USD; -0.231 cents a contract; won 86.61%, needed 87.77%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-06: settled 51, won 45, lost 6; contracts 5.10; cost 4.5030; result -0.0030 USD; -0.059 cents a contract; won 88.24%, needed 88.29%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-07: settled 317, won 266, lost 51; contracts 31.54; cost 27.7676; result -0.9976 USD; -3.163 cents a contract; won 83.91%, needed 88.04%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-08: settled 257, won 219, lost 38; contracts 25.66; cost 22.5130; result -0.3530 USD; -1.376 cents a contract; won 85.21%, needed 87.74%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-09: settled 183, won 161, lost 22; contracts 18.24; cost 16.0712; result -0.0312 USD; -0.171 cents a contract; won 87.98%, needed 88.11%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-10: settled 182, won 162, lost 20; contracts 18.20; cost 15.9480; result +0.2520 USD; +1.385 cents a contract; won 89.01%, needed 87.63%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-11: settled 330, won 291, lost 39; contracts 32.91; cost 28.8633; result +0.6067 USD; +1.844 cents a contract; won 88.18%, needed 87.70%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-12: settled 384, won 330, lost 54; contracts 38.40; cost 33.5438; result -0.5438 USD; -1.416 cents a contract; won 85.94%, needed 87.35%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-13: settled 402, won 342, lost 60; contracts 40.20; cost 35.2092; result -0.7492 USD; -1.864 cents a contract; won 85.07%, needed 87.59%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-14: settled 314, won 274, lost 40; contracts 31.40; cost 27.6771; result +0.3029 USD; +0.965 cents a contract; won 87.26%, needed 88.14%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-15: settled 238, won 211, lost 27; contracts 23.78; cost 20.9862; result +0.6238 USD; +2.623 cents a contract; won 88.66%, needed 88.25%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-16: settled 233, won 209, lost 24; contracts 23.30; cost 20.4090; result +0.5710 USD; +2.451 cents a contract; won 89.70%, needed 87.59%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-17: settled 172, won 147, lost 25; contracts 17.20; cost 15.0730; result -0.1330 USD; -0.773 cents a contract; won 85.47%, needed 87.63%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-18: settled 326, won 282, lost 44; contracts 32.60; cost 28.5243; result +0.2057 USD; +0.631 cents a contract; won 86.50%, needed 87.50%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-19: settled 359, won 307, lost 52; contracts 35.81; cost 31.4152; result -0.8052 USD; -2.249 cents a contract; won 85.52%, needed 87.73%
[2026-12-20T17:42:24Z] RESULT settled on 2026-12-20: settled 83, won 72, lost 11; contracts 8.30; cost 7.3414; result +0.1686 USD; +2.031 cents a contract; won 86.75%, needed 88.45%
[2026-12-20T17:42:24Z] RESULT price 0.80-0.85: settled 1147, won 924, lost 223; contracts 114.66; cost 94.1851; result -1.2751 USD; -1.112 cents a contract; won 80.56%, needed 82.14%
[2026-12-20T17:42:24Z] RESULT price 0.85-0.90: settled 1074, won 940, lost 134; contracts 107.24; cost 93.3124; result +1.1876 USD; +1.107 cents a contract; won 87.52%, needed 87.01%
[2026-12-20T17:42:24Z] RESULT price 0.90-0.95: settled 1610, won 1454, lost 156; contracts 160.74; cost 148.3478; result -0.7978 USD; -0.496 cents a contract; won 90.31%, needed 92.29%
[2026-12-20T17:42:24Z] RESULT category Climate and Weather: settled 629, won 561, lost 68; contracts 62.68; cost 55.8731; result +0.0969 USD; +0.155 cents a contract; won 89.19%, needed 89.14%
[2026-12-20T17:42:24Z] RESULT category Economics: settled 58, won 51, lost 7; contracts 5.79; cost 5.1107; result -0.0207 USD; -0.358 cents a contract; won 87.93%, needed 88.27%
[2026-12-20T17:42:24Z] RESULT category Entertainment: settled 15, won 15, lost 0; contracts 1.49; cost 1.3647; result +0.1253 USD; +8.409 cents a contract; won 100.00%, needed 91.59%
[2026-12-20T17:42:24Z] RESULT category Financials: settled 209, won 184, lost 25; contracts 20.90; cost 18.4810; result -0.0810 USD; -0.388 cents a contract; won 88.04%, needed 88.43%
[2026-12-20T17:42:24Z] RESULT category Mentions: settled 1, won 1, lost 0; contracts 0.10; cost 0.0840; result +0.0160 USD; +16.000 cents a contract; won 100.00%, needed 84.00%
[2026-12-20T17:42:24Z] RESULT category Politics: settled 50, won 40, lost 10; contracts 4.99; cost 4.4067; result -0.4067 USD; -8.150 cents a contract; won 80.00%, needed 88.31%
[2026-12-20T17:42:24Z] RESULT category Science and Technology: settled 27, won 23, lost 4; contracts 2.70; cost 2.4880; result -0.1880 USD; -6.963 cents a contract; won 85.19%, needed 92.15%
[2026-12-20T17:42:24Z] RESULT category Sports: settled 2842, won 2443, lost 399; contracts 283.99; cost 248.0371; result -0.4271 USD; -0.150 cents a contract; won 85.96%, needed 87.34%
[2026-12-20T17:42:24Z] RESULT not settled: 3 positions, contracts 0.30, cost 0.2680 USD
[2026-12-20T17:42:24Z] RESULT the cash of subaccount 1 49.0983; KM1's start 50.0000 less out 336.1133 plus back 334.9600; fees 0.0009; fills 3853, settlements 3831
[2026-12-20T17:42:24Z] READING KM1's own record: {"at": 1797663611.4529083, "earn": "-4.46622988662619212699834717962734771997920706752275297798589", "n": 1200, "no_earn": "1.75641243845022980111845253816271583176212135941878857926819", "verdict": "UNDECIDABLE"}
[2026-12-20T17:42:24Z] READING at 100 units from Kalshi's records: EARN -0.701, NO EARN 0.509, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 200 units from Kalshi's records: EARN -2.217, NO EARN 1.700, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 300 units from Kalshi's records: EARN -1.926, NO EARN 1.325, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 400 units from Kalshi's records: EARN -1.751, NO EARN 0.968, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 500 units from Kalshi's records: EARN -1.940, NO EARN 0.958, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 600 units from Kalshi's records: EARN -1.574, NO EARN 0.492, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 700 units from Kalshi's records: EARN -2.441, NO EARN 1.068, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 800 units from Kalshi's records: EARN -3.886, NO EARN 2.065, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 900 units from Kalshi's records: EARN -3.761, NO EARN 1.791, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 1000 units from Kalshi's records: EARN -3.677, NO EARN 1.620, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 1100 units from Kalshi's records: EARN -3.028, NO EARN 0.823, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 1200 units from Kalshi's records: EARN -4.466, NO EARN 1.756, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 1300 units from Kalshi's records: EARN -4.970, NO EARN 1.994, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING at 1400 units from Kalshi's records: EARN -6.960, NO EARN 3.482, threshold 5.991: UNDECIDABLE
[2026-12-20T17:42:24Z] READING units final 1440; their mean -0.834 cents a contract
[2026-12-20T17:42:24Z] SCRUBBED a bot token's form:0 a private key's form:0 an IPv4 address:0 chat-id:0 key-id:0 telegram-token:0 uuids cut:176963
[2026-12-20T17:42:24Z] G-STREAM PASS: 30 files; 278 requests, every one a read
[2026-12-20T17:42:24Z] PEAK 81752064 bytes; refused by the hooks 0; exit 0
records exit=0
```

### 2.6 §3.3 — `unpack`

`logs/33-unpack.log`, whole:

```
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-06.jsonl: 14901 lines, 2365413 bytes, sha256 dab90369a0e1c713ff41d4abbf889dc5fde28ae3eda663f25fcd41ac5b96f887
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-07.jsonl: 61045 lines, 9928491 bytes, sha256 5b9a5c5b26c8e464831b0665d4a082639213e39e040d826cca60a0b49ac296c3
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-08.jsonl: 34323 lines, 5391005 bytes, sha256 dba0adfa50b5831609ae62254e828e1885dc50f579d8299ad6eaca1401dd4c82
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-09.jsonl: 35526 lines, 5487500 bytes, sha256 859a733fd72b259c737ac907945b2354df683d350d2f6bdb10407746463fadfb
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-10.jsonl: 20538 lines, 3196728 bytes, sha256 b852d9c19eb5f04077ec216d225818cefd6b00b7c205adc535c750fa8dfa36e0
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-11.jsonl: 21047 lines, 3279140 bytes, sha256 11217ee7cb7ed5ee03ce8e32af156a2d66f816bc61bb74ea24e884e96039a687
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-12.jsonl: 42665 lines, 6870785 bytes, sha256 55eab36d872492f9fb804d3fbbfff3cad8db3ff309fb256bec9323c9e5adf54e
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-13.jsonl: 52962 lines, 8806958 bytes, sha256 d96c0e1fc1090c8f8ec02ba9367b5b776c9e1a3d24c26f98e482e5b57791d9b2
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-14.jsonl: 32411 lines, 5160401 bytes, sha256 6f32927e31cd3f5ea213d28e823e6e8c350c0493ce3ce8035a28ef16e78da232
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-15.jsonl: 36019 lines, 5839185 bytes, sha256 6184a8f102c0d8ec2ffd9c311b2312a954d78c052e005ee4ae3df0190d0723d9
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-16.jsonl: 17950 lines, 2746548 bytes, sha256 b4a8895887dd059e96a8510c2ff47367b3c2dd5555b35137ab92aef9e2947110
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-17.jsonl: 35675 lines, 5441241 bytes, sha256 d6c9b2bc5235b9c2f3870e264679940d0d9a8545ed0c3b1c13adc2cc01c720dd
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-18.jsonl: 43371 lines, 6921892 bytes, sha256 c366dab7e441d0d0808b77559252abfc7f505edbebd32c165422de96215efdc1
[2026-12-20T17:42:38Z] UNPACKED km1--journal--2026-12-19.jsonl: 61094 lines, 10270701 bytes, sha256 e96671360bfcc16d4329e4258ccc624e2d621f3c326b76c110e7b0b9154eec00
[2026-12-20T17:42:38Z] UNPACKED km1--orders.jsonl: 500866 lines, 90342418 bytes, sha256 e05ef3da215572a72c8b7e17ff0f063128e3bcc00101e3d564782780f1c689de
[2026-12-20T17:42:38Z] UNPACKED km1--prove-1.json: 77 lines, 1816 bytes, sha256 51f011c95d5ac4d7322f3ee0b86d416f9f9ad677b47b069d83de69ed2c88f64b
[2026-12-20T17:42:38Z] UNPACKED km1--prove-2.json: 70 lines, 1555 bytes, sha256 bfe5f58da1839532a2cd7fe3d83e2fa8d37bf14db3ecb0e30d74664c386b1b66
[2026-12-20T17:42:38Z] UNPACKED km1--prove-3.json: 71 lines, 1664 bytes, sha256 2ea7b968397db7c17d62921ecec9bc2ca09a1269093ab7fd5c737e6167e5beeb
[2026-12-20T17:42:38Z] UNPACKED km1--series.json: 1 lines, 166632 bytes, sha256 ea5fbbaf0756b963f5d6e264440f8283d348f1776ac8cec765be4d8391fdf123
[2026-12-20T17:42:38Z] UNPACKED km1--service.log: 39 lines, 3271 bytes, sha256 dac7d59ea20af4c5fd4ea5feb0d380ae6240cace0d55686bc9d8b5af282373cd
[2026-12-20T17:42:38Z] UNPACKED km1--state.json: 38 lines, 886 bytes, sha256 a419c0653113a139c33ed21ee4f3f894c7c86acdc7d04c3455276b2afdb76c2b
[2026-12-20T17:42:38Z] UNPACKED km1--stop.json: 8 lines, 287 bytes, sha256 bcdb4f3c0f97c913995520a69ca0de8c44e014dbf43abf1c3a38a804752e6216
[2026-12-20T17:42:38Z] UNPACKED km1--stops--1-drill.json: 8 lines, 273 bytes, sha256 1834970d8eac06d329c4a3b061ca68205988e81a4b181ba491157c7482515ed5
[2026-12-20T17:42:38Z] UNPACKED km1--stops--2-reprove.json: 8 lines, 212 bytes, sha256 4894dd2686283ebade3638685f6ac16eeddb33079a7c6c27d55a8116df0e3e99
[2026-12-20T17:42:38Z] UNPACKED km1--stops--3-reprove.json: 8 lines, 212 bytes, sha256 037ded0e358b6c7adc1b91e601025aa71eab85546e0bcef0874c6ee031653cab
[2026-12-20T17:42:38Z] UNPACKED venue--fills.jsonl: 3853 lines, 1736006 bytes, sha256 2cd2192f369bafc7cec128acef373e4df060d32f00a6c9626190fdd53b538b43
[2026-12-20T17:42:38Z] UNPACKED venue--settlements.jsonl: 3831 lines, 1473973 bytes, sha256 b3edcf3aedf9f75587b91c44c599c9588af3af10135ddbcf391bd4b7a7903c4a
[2026-12-20T17:42:38Z] UNPACKED venue--positions.jsonl: 3 lines, 845 bytes, sha256 8c3dee44a0e5bc58060d21ca7539638213693fd8bf22633f58b4cc6a74898f72
[2026-12-20T17:42:38Z] UNPACKED venue--resting.jsonl: 0 lines, 0 bytes, sha256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
[2026-12-20T17:42:38Z] UNPACKED km1--trades.csv: 3835 lines, 496564 bytes, sha256 e9d4900174ffa8173b2e80323d8413ea61848066a117d921b1dd75e50ed4eae1
[2026-12-20T17:42:38Z] COUNT a bot token's form: 0
[2026-12-20T17:42:38Z] COUNT a private key's form: 0
[2026-12-20T17:42:38Z] COUNT a whole UUID: 0
[2026-12-20T17:42:38Z] COUNT an IPv4 address: 0
[2026-12-20T17:42:38Z] G-RECORDS PASS: 30 files, each as sent; 7 of 7 needed; forms found 0
[2026-12-20T17:42:38Z] PEAK 34672640 bytes; refused by the hooks 0; exit 0
unpack exit=0
```

### 2.7 §3.4 — B-DEPLOY

`logs/34-start.log`, whole:

```
Sun Dec 20 05:42:49 PM UTC 2026
Running as unit: tz77-deploy-1797788570.service; invocation ID: 71321c83459246a79be31d90ab1920a4
run exit=0
```

`logs/34-deploy.log` is B-DEPLOY's own log, `/root/tz77-work/logs/60-deploy.log` on the Kalshi host, copied whole. It holds one run under one `BEGIN`:

```
2026-12-20T17:42:50.335Z B-DEPLOY BEGIN pid 1581136
[2026-12-20T17:42:50Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-20T17:42:50Z] KH1 Ubuntu 24.04 PASS
[2026-12-20T17:42:50Z] KH2 Python 3.12 PASS
[2026-12-20T17:42:50Z] KH3 not the capture host PASS
[2026-12-20T17:42:50Z] KH4 not the live host in Sofia PASS
[2026-12-20T17:42:50Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-20T17:42:50Z] KH PASS: 5 of 5
[2026-12-20T17:42:50Z] END host; peak 56160256 bytes; refused 0; lookups 0, requests 0
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
km1-bot.py: OK
2026-12-20T17:42:51.080Z B-DEPLOY KM1 before: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=enabled its stop record: UNCONFIRMED at 2026-12-19T21:43:51Z: the record of KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110's order 01a28f92... not found for 600 s
[2026-12-20T17:43:40Z] DRY RUN 1 of 10 at most: {"apart": [], "cash less KM1's money": "629/2500", "cash reconciled": true, "clock strikes": 0, "fills": 3853, "hold": null, "holds": true, "lagging": [], "reading": "UNDECIDABLE", "requests": 232, "resting": 0, "settlements": 3831, "stop": null, "with no record": 0}
[2026-12-20T17:43:40Z] D1 the table allows a start: class CLEAR, the stop UNCONFIRMED PASS
[2026-12-20T17:43:40Z] D2 KM1's third version, its files and its unit file as TZ-72 installed them, the unit enabled, its prove on record PASS
[2026-12-20T17:43:40Z] D3 the fourth version's own start and ledger, run dry on Kalshi's records now: no stop, nothing apart but by Kalshi's lag, the cash reconciled, no order resting PASS
[2026-12-20T17:43:40Z] D4 its reading not NO EARN PASS
[2026-12-20T17:43:40Z] D5 `/` at least 3247483648 bytes available: 7358300160 PASS
[2026-12-20T17:43:40Z] D6 MemAvailable at least 230208000 bytes: 456491008 PASS
[2026-12-20T17:43:40Z] DECIDE START: 6 of 6
[2026-12-20T17:43:40Z] PEAK 81879040 bytes; refused by the hooks 0; exit 0
2026-12-20T17:43:40.168Z B-DEPLOY decide: START
[2026-12-20T17:43:40Z] KM1 km1-bot.py clear-stop, python 3.12.3
[2026-12-20T17:43:40Z] CLEARED the stop record UNCONFIRMED into /var/lib/km1-bot/stops/4-UNCONFIRMED.json; the chat read past 0 update(s)
[2026-12-20T17:43:40Z] END clear-stop; peak 53903360 bytes; refused 0; lookups 1, requests 1
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
2026-12-20T17:43:40.848Z B-DEPLOY G-REPROVE: the order path by KM1's own code - at most three bids placed and read resting, a cross refused, one cancelled - its own stop, its ledger
[2026-12-20T17:43:41Z] KM1 km1-bot.py reprove, python 3.12.3
[2026-12-20T17:43:41Z] MemAvailable read 1: 475836416 bytes, floor 230208000
[2026-12-20T17:43:41Z] available on /: 7358259200 bytes, floor 2247483648
[2026-12-20T17:43:42Z] Q1 the exchange trading PASS
[2026-12-20T17:43:42Z] Q2 this key restricted to subaccount 1: Kalshi's listing of subaccount balances holds its rows alone PASS
[2026-12-20T17:43:42Z] Q3 the unit's state: its start, B0 and ceiling PASS
[2026-12-20T17:43:42Z] Q4 a prove of an earlier code of KM1's read PASS PASS
[2026-12-20T17:43:42Z] Q5 no stop record stands PASS
[2026-12-20T17:43:42Z] Q6 the bot answers, its chat pinned PASS
[2026-12-20T17:43:42Z] G-REPROVE Q PASS: 6 of 6
[2026-12-20T17:46:12Z] PROVE bid on KXTSAW-26DEC20-A2.35 yes at 47/50: live
[2026-12-20T17:46:12Z] PROVE bid on KXHIGHAUS-26DEC20-B66.5 no at 4/5: live
[2026-12-20T17:46:12Z] PROVE bid on KXCFNAI-26DEC21-T-0.10 no at 21/25: live
[2026-12-20T17:46:20Z] G-POST PASS
[2026-12-20T17:46:20Z] G-REST PASS
[2026-12-20T17:46:20Z] G-CROSS PASS
[2026-12-20T17:46:20Z] G-CANCEL PASS
[2026-12-20T17:46:20Z] G-STOP PASS
[2026-12-20T17:46:20Z] G-LEDGER PASS
[2026-12-20T17:46:20Z] REPROVE record prove-4.json: prior ['361887d23878', '800d956cd7f8', '83ad1562d6d5']; bids [{'ticker': 'KXTSAW-26DEC20-A2.35', 'side': 'yes', 'price': '47/50', 'count': '1/10', 'status': 'live', 'series': 'KXTSAW', 'category': 'Economics'}, {'ticker': 'KXHIGHAUS-26DEC20-B66.5', 'side': 'no', 'price': '4/5', 'count': '1/10', 'status': 'live', 'series': 'KXHIGHAUS', 'category': 'Climate and Weather'}, {'ticker': 'KXCFNAI-26DEC21-T-0.10', 'side': 'no', 'price': '21/25', 'count': '1/10', 'status': 'live', 'series': 'KXCFNAI', 'category': 'Economics'}]; cross ['crossed']; cancel {'reduced': '1/10', 'gone_reads': 2, 'final_reads': 1}; final reads 1, the cash less the unit's money 629/2500; ledger {'orders': 4643, 'pruned': 160926, 'fills': 3853, 'settlements': 3831, 'at_risk': '11533/10000'}
[2026-12-20T17:46:20Z] G-REPROVE PASS
[2026-12-20T17:46:20Z] END reprove; peak 140902400 bytes; refused 0; lookups 2, requests 655
[2026-12-20T17:46:20Z] KM1 km1-bot.py clear-stop, python 3.12.3
[2026-12-20T17:46:21Z] CLEARED the stop record reprove into /var/lib/km1-bot/stops/5-reprove.json; the chat read past 0 update(s)
[2026-12-20T17:46:21Z] END clear-stop; peak 56049664 bytes; refused 0; lookups 1, requests 1
2026-12-20T17:46:21.314Z B-DEPLOY since=1797788781
2026-12-20T17:47:01.370Z B-DEPLOY G-UNIT read: MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled its stop record: none
[2026-12-20T17:47:01Z] KM1 km1-bot.py unit start, python 3.12.3
[2026-12-20T17:47:01Z] UNIT start MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=138522624 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-20 17:46:21 UTC
[2026-12-20T17:47:01Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-20T17:47:01Z] END unit; peak 56303616 bytes; refused 0; lookups 0, requests 0
2026-12-20T17:47:01.818Z B-DEPLOY G-UNIT its memory.low, of its unchanged unit file: 104857600
2026-12-20T17:47:01.878Z B-DEPLOY G-UNIT PASS: KM1's fourth version runs
2026-12-20T17:47:01.880Z B-DEPLOY END exit=0
```

### 2.8 §3.7 — G-LIVE

`logs/37-live.log`, whole:

```
Sun Dec 20 06:06:21 PM UTC 2026
[2026-12-20T18:06:22Z] LIVE the unit: ActiveState=active ExecMainExitTimestamp= ExecMainStartTimestamp=Sun 2026-12-20 17:46:21 UTC ExecMainStatus=0 MainPID=1583591 MemoryPeak=184991744 NRestarts=0 Result=success SubState=running UnitFileState=enabled
[2026-12-20T18:06:22Z] LIVE events since 2026-12-20T17:46:21Z: attest:1 cancel:348 closed:18 fill:3871 hour:2 prune:1 queue:15 replace:208 result:526 scan:3 settle:3831 start:1
[2026-12-20T18:06:22Z] LIVE event: {"b0": "50", "ceil": "50", "code_sha256": "184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2", "fills": 3853, "k": "start", "orders": 4643, "settles": 3831, "t": 1797788794.94}
[2026-12-20T18:06:22Z] LIVE `/` 7355719680 bytes available; MemAvailable 380416000
[2026-12-20T18:06:22Z] L1 the unit active and running PASS
[2026-12-20T18:06:22Z] L2 no stop record PASS
[2026-12-20T18:06:22Z] L3 one start since, the fourth version's, no error, no stop: starts 1, errors 0 PASS
[2026-12-20T18:06:22Z] L4 at least 2 complete passes of the scan: 3 PASS
[2026-12-20T18:06:22Z] L5 bids placed and resting since: 519 PASS
[2026-12-20T18:06:22Z] G-LIVE PASS: 5 of 5
[2026-12-20T18:06:22Z] PEAK 30400512 bytes; refused by the hooks 0; exit 0
live exit=0
```

### 2.9 §3.5 — the directories beside this session

`logs/35-scratch.log` and `logs/35-reclaim-scratch.log`, whole:

```
[2026-12-20T17:47:35Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-20T17:47:35Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-20T17:47:35Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-20T17:47:35Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-20T17:47:35Z] running 2816661 started 2026-12-20T17:32:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-20T17:47:35Z] 27af6fb2-2e09-54b9-b683-41495522d921 born 2026-12-19T18:34:47Z: earlier
[2026-12-20T17:47:35Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-20T17:47:35Z] 53d069ca-888b-4ade-be38-52b9d7ccf03e born 2026-12-20T17:32:50Z: live, process [2816661]
[2026-12-20T17:47:35Z] 8f8dcfd4-100e-4c2f-8cc5-9047d224ad00 born 2026-12-19T18:34:46Z: earlier
[2026-12-20T17:47:35Z] fecc9991-1faf-5f92-9002-13a92ae97ca2 born 2026-12-20T17:32:51Z: live, process [2816661]
[2026-12-20T17:47:35Z] PEAK 35074048 bytes; refused by the hooks 0; exit 0
```

```
Sun Dec 20 05:47:45 PM UTC 2026
[2026-12-20T17:47:46Z] reclaim: 5508 report tokens; forensic store holds 3794 files; the Release tz-77-km1-records proved 0 assets
[2026-12-20T17:47:46Z] R copied 010daaf6a126bd578f548b286028e4c6c84c69cfbc446cdfca16fd6b5c7fbd60 /root/btc-forensics/27af6fb2-2e09-54b9-b683-41495522d921--scratchpad--reclaim.log
[2026-12-20T17:47:46Z] RECLAIM PASS: 12 files considered, 1 named by a report, 0 kept by name, 1 copied, 0 already held, 0 left to the Release tz-77-km1-records that holds them; forensic store 3794 -> 3795 files
[2026-12-20T17:47:46Z] PEAK 35074048 bytes; refused by the hooks 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/27af6fb2-2e09-54b9-b683-41495522d921 exit=1
/tmp/claude-0/-root-btc-5m-twap/8f8dcfd4-100e-4c2f-8cc5-9047d224ad00 exit=1
```

### 2.10 §3.6 — the pack and the upload

`logs/36-pack.log`, whole. It holds two runs; the second wrote nothing and printed `unchanged`:

```
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-06.jsonl.gz 263835 bytes sha256 318692d4b2ca135025595110632294e39096e00549dc05ffc0a222fa2fab24f1
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-07.jsonl.gz 1065086 bytes sha256 d0849b5fa4225c8f5241b4f0bc876885196faae98d4c30d537b29fba2b2643e0
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-08.jsonl.gz 581850 bytes sha256 aae2ee24af09e3819c0063705c727efba8a118a2ba336c8b0c73d1421839eb4c
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-09.jsonl.gz 605630 bytes sha256 2004090fe9c2df1339c03df4d2041131cf3ec146f21c09f430973df7506f78ab
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-10.jsonl.gz 371308 bytes sha256 6b6f7ed806d03d218f99cbeb5cd03a18a220abbaf49b159ae85ae3ba25a6cab0
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-11.jsonl.gz 384475 bytes sha256 c014e3e1613b262c9f71f89be6196e8f054de09e0bf84a3c5ae53b605ee78289
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-12.jsonl.gz 728841 bytes sha256 4f1bf20f6600d211ab91feb23ffdfdf13f9aa6b440e36875d1dfb7660b21d33a
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-13.jsonl.gz 964602 bytes sha256 73487462e0750e16ed61ec8a68ebd74961b7c35e1c47703ef1e65f1d282d98e5
[2026-12-20T17:48:00Z] wrote /root/tz77-work/release/km1--journal--2026-12-14.jsonl.gz 568383 bytes sha256 43acaa4c5ee42b80d485a104ecb57f51846a3099b126b68ac66b6feb18dcdb75
[2026-12-20T17:48:01Z] wrote /root/tz77-work/release/km1--journal--2026-12-15.jsonl.gz 574821 bytes sha256 09d70dd9024f1ad94d1189c0714bbe4f8a2ed85aac6bb5569560451f23ea7f43
[2026-12-20T17:48:01Z] wrote /root/tz77-work/release/km1--journal--2026-12-16.jsonl.gz 325906 bytes sha256 ac06fabd2364815e8f2f7580b9ec95b0ba55d02b3f449db58db7ea8edc7ab6c7
[2026-12-20T17:48:01Z] wrote /root/tz77-work/release/km1--journal--2026-12-17.jsonl.gz 600114 bytes sha256 649a0c093f5c0b6258fbb4f2be5cfe3a5e546bf375145d944d93692199119afd
[2026-12-20T17:48:01Z] wrote /root/tz77-work/release/km1--journal--2026-12-18.jsonl.gz 748758 bytes sha256 d6340455ad435871e05f28212b2903b62a6300121e4790e9035595144b8bc952
[2026-12-20T17:48:01Z] wrote /root/tz77-work/release/km1--journal--2026-12-19.jsonl.gz 1028725 bytes sha256 26b80e5fdf3698483dc6c838def732d72baec0ee0b2c3f6742b0a43c246562ed
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--orders.jsonl.gz 8709838 bytes sha256 00271100d832d04db07bb39054105b395d51b4d26eb5d8ea9a4f04e82ca70ac5
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--prove-1.json.gz 788 bytes sha256 a096495f14afd05162dff6904349e090ec03b94c0fc4dd59723556c1c52b2a31
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--prove-2.json.gz 753 bytes sha256 9f36cb79ecec2922dbde96ad4e96dd6c478b8c517d1d8d58e6b9e6d00d2d1c1a
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--prove-3.json.gz 793 bytes sha256 0fb745453753019b429220e7f27c4ccce33d14b442c390875285de55f7a397b8
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--series.json.gz 19602 bytes sha256 246446e14296be23e71a193c8d1f823a300c1bee272fc09ad6c54ab1484a55bb
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--service.log.gz 724 bytes sha256 37799c8513a2d80157d7dd19810f16190a46cce2a31c0f08204e5edf3702ba9f
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--state.json.gz 503 bytes sha256 a15b908f7c13e6b38d546081c0ef94592c0bbbfd7a6d50c398a28cdf422c8355
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--stop.json.gz 251 bytes sha256 8cb4f172013e523e592c1d70edea40a2aa844d5a99b3411c5f676cdd43d9e60f
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--stops--1-drill.json.gz 190 bytes sha256 a55d5b0b8d49b9e6470eb803c2e5983bf6fb13c9c6a5fa88ff35ea9d2a7459db
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--stops--2-reprove.json.gz 177 bytes sha256 4b78cf101c34339a44ef635f8d0ed13978e4b7aa6c34f560284ca5e13a99161f
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--stops--3-reprove.json.gz 176 bytes sha256 20def9587db7cf44d3974eb9a1b84c4d846f4de397b937b2435b8de3dec85148
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/km1--trades.csv.gz 87715 bytes sha256 6747baaf1eec3b63b024a093cc053b87c66a26a0087c384aa0146be2906a952f
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/venue--fills.jsonl.gz 184228 bytes sha256 a3625e4c4b426532737b33712c5cf75e3a6b9db392332f78444da9319562bd19
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/venue--positions.jsonl.gz 286 bytes sha256 30fd8409af9190118708b6ed851e0a745943045545be8b252141b73127c9f12d
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/venue--resting.jsonl.gz 20 bytes sha256 59869db34853933b239f1e2219cf7d431da006aa919635478511fabbfc8849d2
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release/venue--settlements.jsonl.gz 105852 bytes sha256 16809833e4c12992ed6a6859bcab05d79e81031c6140d73590f0aa3b98a2619d
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-06.jsonl.gz             263835 bytes sha256 318692d4b2ca135025595110632294e39096e00549dc05ffc0a222fa2fab24f1
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-07.jsonl.gz            1065086 bytes sha256 d0849b5fa4225c8f5241b4f0bc876885196faae98d4c30d537b29fba2b2643e0
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-08.jsonl.gz             581850 bytes sha256 aae2ee24af09e3819c0063705c727efba8a118a2ba336c8b0c73d1421839eb4c
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-09.jsonl.gz             605630 bytes sha256 2004090fe9c2df1339c03df4d2041131cf3ec146f21c09f430973df7506f78ab
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-10.jsonl.gz             371308 bytes sha256 6b6f7ed806d03d218f99cbeb5cd03a18a220abbaf49b159ae85ae3ba25a6cab0
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-11.jsonl.gz             384475 bytes sha256 c014e3e1613b262c9f71f89be6196e8f054de09e0bf84a3c5ae53b605ee78289
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-12.jsonl.gz             728841 bytes sha256 4f1bf20f6600d211ab91feb23ffdfdf13f9aa6b440e36875d1dfb7660b21d33a
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-13.jsonl.gz             964602 bytes sha256 73487462e0750e16ed61ec8a68ebd74961b7c35e1c47703ef1e65f1d282d98e5
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-14.jsonl.gz             568383 bytes sha256 43acaa4c5ee42b80d485a104ecb57f51846a3099b126b68ac66b6feb18dcdb75
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-15.jsonl.gz             574821 bytes sha256 09d70dd9024f1ad94d1189c0714bbe4f8a2ed85aac6bb5569560451f23ea7f43
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-16.jsonl.gz             325906 bytes sha256 ac06fabd2364815e8f2f7580b9ec95b0ba55d02b3f449db58db7ea8edc7ab6c7
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-17.jsonl.gz             600114 bytes sha256 649a0c093f5c0b6258fbb4f2be5cfe3a5e546bf375145d944d93692199119afd
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-18.jsonl.gz             748758 bytes sha256 d6340455ad435871e05f28212b2903b62a6300121e4790e9035595144b8bc952
[2026-12-20T17:48:02Z] asset km1--journal--2026-12-19.jsonl.gz            1028725 bytes sha256 26b80e5fdf3698483dc6c838def732d72baec0ee0b2c3f6742b0a43c246562ed
[2026-12-20T17:48:02Z] asset km1--orders.jsonl.gz                         8709838 bytes sha256 00271100d832d04db07bb39054105b395d51b4d26eb5d8ea9a4f04e82ca70ac5
[2026-12-20T17:48:02Z] asset km1--prove-1.json.gz                             788 bytes sha256 a096495f14afd05162dff6904349e090ec03b94c0fc4dd59723556c1c52b2a31
[2026-12-20T17:48:02Z] asset km1--prove-2.json.gz                             753 bytes sha256 9f36cb79ecec2922dbde96ad4e96dd6c478b8c517d1d8d58e6b9e6d00d2d1c1a
[2026-12-20T17:48:02Z] asset km1--prove-3.json.gz                             793 bytes sha256 0fb745453753019b429220e7f27c4ccce33d14b442c390875285de55f7a397b8
[2026-12-20T17:48:02Z] asset km1--series.json.gz                            19602 bytes sha256 246446e14296be23e71a193c8d1f823a300c1bee272fc09ad6c54ab1484a55bb
[2026-12-20T17:48:02Z] asset km1--service.log.gz                              724 bytes sha256 37799c8513a2d80157d7dd19810f16190a46cce2a31c0f08204e5edf3702ba9f
[2026-12-20T17:48:02Z] asset km1--state.json.gz                               503 bytes sha256 a15b908f7c13e6b38d546081c0ef94592c0bbbfd7a6d50c398a28cdf422c8355
[2026-12-20T17:48:02Z] asset km1--stop.json.gz                                251 bytes sha256 8cb4f172013e523e592c1d70edea40a2aa844d5a99b3411c5f676cdd43d9e60f
[2026-12-20T17:48:02Z] asset km1--stops--1-drill.json.gz                      190 bytes sha256 a55d5b0b8d49b9e6470eb803c2e5983bf6fb13c9c6a5fa88ff35ea9d2a7459db
[2026-12-20T17:48:02Z] asset km1--stops--2-reprove.json.gz                    177 bytes sha256 4b78cf101c34339a44ef635f8d0ed13978e4b7aa6c34f560284ca5e13a99161f
[2026-12-20T17:48:02Z] asset km1--stops--3-reprove.json.gz                    176 bytes sha256 20def9587db7cf44d3974eb9a1b84c4d846f4de397b937b2435b8de3dec85148
[2026-12-20T17:48:02Z] asset km1--trades.csv.gz                             87715 bytes sha256 6747baaf1eec3b63b024a093cc053b87c66a26a0087c384aa0146be2906a952f
[2026-12-20T17:48:02Z] asset venue--fills.jsonl.gz                         184228 bytes sha256 a3625e4c4b426532737b33712c5cf75e3a6b9db392332f78444da9319562bd19
[2026-12-20T17:48:02Z] asset venue--positions.jsonl.gz                        286 bytes sha256 30fd8409af9190118708b6ed851e0a745943045545be8b252141b73127c9f12d
[2026-12-20T17:48:02Z] asset venue--resting.jsonl.gz                           20 bytes sha256 59869db34853933b239f1e2219cf7d431da006aa919635478511fabbfc8849d2
[2026-12-20T17:48:02Z] asset venue--settlements.jsonl.gz                   105852 bytes sha256 16809833e4c12992ed6a6859bcab05d79e81031c6140d73590f0aa3b98a2619d
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release-set.json 4718 bytes sha256 462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c
[2026-12-20T17:48:02Z] wrote /root/tz77-work/release-notes.md 621 bytes sha256 ad095b646d57282c9da615fa18163c356d7ad123e3e71bd66e89f6fe44b7fa37
[2026-12-20T17:48:02Z] PACK: 30 assets, 17924230 bytes, at commit 22a8d139d3968c4954f40a93800f014791903c04; set sha256 462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c
[2026-12-20T17:48:02Z] PEAK 35074048 bytes; refused by the hooks 0; exit 0
pack 1 exit=0
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-06.jsonl.gz 263835 bytes sha256 318692d4b2ca135025595110632294e39096e00549dc05ffc0a222fa2fab24f1
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-07.jsonl.gz 1065086 bytes sha256 d0849b5fa4225c8f5241b4f0bc876885196faae98d4c30d537b29fba2b2643e0
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-08.jsonl.gz 581850 bytes sha256 aae2ee24af09e3819c0063705c727efba8a118a2ba336c8b0c73d1421839eb4c
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-09.jsonl.gz 605630 bytes sha256 2004090fe9c2df1339c03df4d2041131cf3ec146f21c09f430973df7506f78ab
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-10.jsonl.gz 371308 bytes sha256 6b6f7ed806d03d218f99cbeb5cd03a18a220abbaf49b159ae85ae3ba25a6cab0
[2026-12-20T17:48:13Z] unchanged /root/tz77-work/release/km1--journal--2026-12-11.jsonl.gz 384475 bytes sha256 c014e3e1613b262c9f71f89be6196e8f054de09e0bf84a3c5ae53b605ee78289
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-12.jsonl.gz 728841 bytes sha256 4f1bf20f6600d211ab91feb23ffdfdf13f9aa6b440e36875d1dfb7660b21d33a
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-13.jsonl.gz 964602 bytes sha256 73487462e0750e16ed61ec8a68ebd74961b7c35e1c47703ef1e65f1d282d98e5
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-14.jsonl.gz 568383 bytes sha256 43acaa4c5ee42b80d485a104ecb57f51846a3099b126b68ac66b6feb18dcdb75
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-15.jsonl.gz 574821 bytes sha256 09d70dd9024f1ad94d1189c0714bbe4f8a2ed85aac6bb5569560451f23ea7f43
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-16.jsonl.gz 325906 bytes sha256 ac06fabd2364815e8f2f7580b9ec95b0ba55d02b3f449db58db7ea8edc7ab6c7
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-17.jsonl.gz 600114 bytes sha256 649a0c093f5c0b6258fbb4f2be5cfe3a5e546bf375145d944d93692199119afd
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-18.jsonl.gz 748758 bytes sha256 d6340455ad435871e05f28212b2903b62a6300121e4790e9035595144b8bc952
[2026-12-20T17:48:14Z] unchanged /root/tz77-work/release/km1--journal--2026-12-19.jsonl.gz 1028725 bytes sha256 26b80e5fdf3698483dc6c838def732d72baec0ee0b2c3f6742b0a43c246562ed
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--orders.jsonl.gz 8709838 bytes sha256 00271100d832d04db07bb39054105b395d51b4d26eb5d8ea9a4f04e82ca70ac5
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--prove-1.json.gz 788 bytes sha256 a096495f14afd05162dff6904349e090ec03b94c0fc4dd59723556c1c52b2a31
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--prove-2.json.gz 753 bytes sha256 9f36cb79ecec2922dbde96ad4e96dd6c478b8c517d1d8d58e6b9e6d00d2d1c1a
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--prove-3.json.gz 793 bytes sha256 0fb745453753019b429220e7f27c4ccce33d14b442c390875285de55f7a397b8
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--series.json.gz 19602 bytes sha256 246446e14296be23e71a193c8d1f823a300c1bee272fc09ad6c54ab1484a55bb
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--service.log.gz 724 bytes sha256 37799c8513a2d80157d7dd19810f16190a46cce2a31c0f08204e5edf3702ba9f
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--state.json.gz 503 bytes sha256 a15b908f7c13e6b38d546081c0ef94592c0bbbfd7a6d50c398a28cdf422c8355
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--stop.json.gz 251 bytes sha256 8cb4f172013e523e592c1d70edea40a2aa844d5a99b3411c5f676cdd43d9e60f
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--stops--1-drill.json.gz 190 bytes sha256 a55d5b0b8d49b9e6470eb803c2e5983bf6fb13c9c6a5fa88ff35ea9d2a7459db
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--stops--2-reprove.json.gz 177 bytes sha256 4b78cf101c34339a44ef635f8d0ed13978e4b7aa6c34f560284ca5e13a99161f
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--stops--3-reprove.json.gz 176 bytes sha256 20def9587db7cf44d3974eb9a1b84c4d846f4de397b937b2435b8de3dec85148
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/km1--trades.csv.gz 87715 bytes sha256 6747baaf1eec3b63b024a093cc053b87c66a26a0087c384aa0146be2906a952f
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/venue--fills.jsonl.gz 184228 bytes sha256 a3625e4c4b426532737b33712c5cf75e3a6b9db392332f78444da9319562bd19
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/venue--positions.jsonl.gz 286 bytes sha256 30fd8409af9190118708b6ed851e0a745943045545be8b252141b73127c9f12d
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/venue--resting.jsonl.gz 20 bytes sha256 59869db34853933b239f1e2219cf7d431da006aa919635478511fabbfc8849d2
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release/venue--settlements.jsonl.gz 105852 bytes sha256 16809833e4c12992ed6a6859bcab05d79e81031c6140d73590f0aa3b98a2619d
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-06.jsonl.gz             263835 bytes sha256 318692d4b2ca135025595110632294e39096e00549dc05ffc0a222fa2fab24f1
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-07.jsonl.gz            1065086 bytes sha256 d0849b5fa4225c8f5241b4f0bc876885196faae98d4c30d537b29fba2b2643e0
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-08.jsonl.gz             581850 bytes sha256 aae2ee24af09e3819c0063705c727efba8a118a2ba336c8b0c73d1421839eb4c
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-09.jsonl.gz             605630 bytes sha256 2004090fe9c2df1339c03df4d2041131cf3ec146f21c09f430973df7506f78ab
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-10.jsonl.gz             371308 bytes sha256 6b6f7ed806d03d218f99cbeb5cd03a18a220abbaf49b159ae85ae3ba25a6cab0
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-11.jsonl.gz             384475 bytes sha256 c014e3e1613b262c9f71f89be6196e8f054de09e0bf84a3c5ae53b605ee78289
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-12.jsonl.gz             728841 bytes sha256 4f1bf20f6600d211ab91feb23ffdfdf13f9aa6b440e36875d1dfb7660b21d33a
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-13.jsonl.gz             964602 bytes sha256 73487462e0750e16ed61ec8a68ebd74961b7c35e1c47703ef1e65f1d282d98e5
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-14.jsonl.gz             568383 bytes sha256 43acaa4c5ee42b80d485a104ecb57f51846a3099b126b68ac66b6feb18dcdb75
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-15.jsonl.gz             574821 bytes sha256 09d70dd9024f1ad94d1189c0714bbe4f8a2ed85aac6bb5569560451f23ea7f43
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-16.jsonl.gz             325906 bytes sha256 ac06fabd2364815e8f2f7580b9ec95b0ba55d02b3f449db58db7ea8edc7ab6c7
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-17.jsonl.gz             600114 bytes sha256 649a0c093f5c0b6258fbb4f2be5cfe3a5e546bf375145d944d93692199119afd
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-18.jsonl.gz             748758 bytes sha256 d6340455ad435871e05f28212b2903b62a6300121e4790e9035595144b8bc952
[2026-12-20T17:48:15Z] asset km1--journal--2026-12-19.jsonl.gz            1028725 bytes sha256 26b80e5fdf3698483dc6c838def732d72baec0ee0b2c3f6742b0a43c246562ed
[2026-12-20T17:48:15Z] asset km1--orders.jsonl.gz                         8709838 bytes sha256 00271100d832d04db07bb39054105b395d51b4d26eb5d8ea9a4f04e82ca70ac5
[2026-12-20T17:48:15Z] asset km1--prove-1.json.gz                             788 bytes sha256 a096495f14afd05162dff6904349e090ec03b94c0fc4dd59723556c1c52b2a31
[2026-12-20T17:48:15Z] asset km1--prove-2.json.gz                             753 bytes sha256 9f36cb79ecec2922dbde96ad4e96dd6c478b8c517d1d8d58e6b9e6d00d2d1c1a
[2026-12-20T17:48:15Z] asset km1--prove-3.json.gz                             793 bytes sha256 0fb745453753019b429220e7f27c4ccce33d14b442c390875285de55f7a397b8
[2026-12-20T17:48:15Z] asset km1--series.json.gz                            19602 bytes sha256 246446e14296be23e71a193c8d1f823a300c1bee272fc09ad6c54ab1484a55bb
[2026-12-20T17:48:15Z] asset km1--service.log.gz                              724 bytes sha256 37799c8513a2d80157d7dd19810f16190a46cce2a31c0f08204e5edf3702ba9f
[2026-12-20T17:48:15Z] asset km1--state.json.gz                               503 bytes sha256 a15b908f7c13e6b38d546081c0ef94592c0bbbfd7a6d50c398a28cdf422c8355
[2026-12-20T17:48:15Z] asset km1--stop.json.gz                                251 bytes sha256 8cb4f172013e523e592c1d70edea40a2aa844d5a99b3411c5f676cdd43d9e60f
[2026-12-20T17:48:15Z] asset km1--stops--1-drill.json.gz                      190 bytes sha256 a55d5b0b8d49b9e6470eb803c2e5983bf6fb13c9c6a5fa88ff35ea9d2a7459db
[2026-12-20T17:48:15Z] asset km1--stops--2-reprove.json.gz                    177 bytes sha256 4b78cf101c34339a44ef635f8d0ed13978e4b7aa6c34f560284ca5e13a99161f
[2026-12-20T17:48:15Z] asset km1--stops--3-reprove.json.gz                    176 bytes sha256 20def9587db7cf44d3974eb9a1b84c4d846f4de397b937b2435b8de3dec85148
[2026-12-20T17:48:15Z] asset km1--trades.csv.gz                             87715 bytes sha256 6747baaf1eec3b63b024a093cc053b87c66a26a0087c384aa0146be2906a952f
[2026-12-20T17:48:15Z] asset venue--fills.jsonl.gz                         184228 bytes sha256 a3625e4c4b426532737b33712c5cf75e3a6b9db392332f78444da9319562bd19
[2026-12-20T17:48:15Z] asset venue--positions.jsonl.gz                        286 bytes sha256 30fd8409af9190118708b6ed851e0a745943045545be8b252141b73127c9f12d
[2026-12-20T17:48:15Z] asset venue--resting.jsonl.gz                           20 bytes sha256 59869db34853933b239f1e2219cf7d431da006aa919635478511fabbfc8849d2
[2026-12-20T17:48:15Z] asset venue--settlements.jsonl.gz                   105852 bytes sha256 16809833e4c12992ed6a6859bcab05d79e81031c6140d73590f0aa3b98a2619d
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release-set.json 4718 bytes sha256 462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c
[2026-12-20T17:48:15Z] unchanged /root/tz77-work/release-notes.md 621 bytes sha256 ad095b646d57282c9da615fa18163c356d7ad123e3e71bd66e89f6fe44b7fa37
[2026-12-20T17:48:15Z] PACK: 30 assets, 17924230 bytes, at commit 22a8d139d3968c4954f40a93800f014791903c04; set sha256 462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c
[2026-12-20T17:48:15Z] PEAK 35205120 bytes; refused by the hooks 0; exit 0
pack 2 exit=0
```

`logs/36-upload.log`, whole:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-77-km1-records
exit=0
Sun Dec 20 05:48:32 PM UTC 2026
```

### 2.11 §3.8 — the closing reads

`logs/38-host.log`, whole:

```
Sun Dec 20 06:06:33 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     177556 kB
SwapTotal:       3174396 kB
SwapFree:        2408856 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8185970688
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled

MainPID=1301404
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
3795
1
tz70a-work exit=1
/root/btc-5m-twap       3b90afe [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz77-work/wt      22a8d13 [tz-77-km1-v4]
/tmp/claude-0/-root-btc-5m-twap/3be2b803-249e-4bc1-8d65-c33375b29d0d/scratchpad
total 32
drwx------  6 root root  4096 Dec 20 17:47 .
drwx------ 56 root root 12288 Dec 20 17:32 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  4 root root  4096 Dec 20 17:36 3be2b803-249e-4bc1-8d65-c33375b29d0d
drwx------  3 root root  4096 Dec 20 17:32 53d069ca-888b-4ade-be38-52b9d7ccf03e
drwx------  5 root root  4096 Dec 20 17:32 fecc9991-1faf-5f92-9002-13a92ae97ca2
```

`logs/38-refs.log`, whole:

```
22a8d139d3968c4954f40a93800f014791903c04	refs/heads/tz-77-km1-v4
22a8d139d3968c4954f40a93800f014791903c04	refs/tags/tz-77-km1-records
```

---

## 3. Publication

- **Branch** `tz-77-km1-v4` at `22a8d139d3968c4954f40a93800f014791903c04`, one commit on `origin/main` `3b90afe`. Its message is the TZ's own. `git diff --numstat` prints `655 123 engine/km1-bot.py` and `1463 0 research/tz77-km1-v4.py`. `ls-remote` gives the same commit (`logs/31-branch.log`). **Pull request #75**: `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/75` (`logs/31-pr.log`). Not merged.
- **Release `tz-77-km1-records`**, its tag at `22a8d139…`, the pack's commit: **30 assets, `17,924,230` bytes**. `release-set.json` is `462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c` (4,718 bytes). `release-notes.md` is `ad095b646d57282c9da615fa18163c356d7ad123e3e71bd66e89f6fe44b7fa37`. Each asset's local SHA-256 is in `logs/36-pack.log`. **`verify` downloaded each one anonymously and compared it to the API's digest and the set** (`logs/36-verify.log`; `verify.json` is `e66eeeb1b1bd379502e438ff272cf06535b7b750f800bb0a9bbf6af85bc66424`, 9,427 bytes):

```
[2026-12-20T17:50:43Z] V km1--journal--2026-12-06.jsonl.gz            api True digest sha256:318692d4b2ca135025595110632294e39096e00549dc05ffc0a222fa2fab24f1 download True 263835 bytes
[2026-12-20T17:50:44Z] V km1--journal--2026-12-07.jsonl.gz            api True digest sha256:d0849b5fa4225c8f5241b4f0bc876885196faae98d4c30d537b29fba2b2643e0 download True 1065086 bytes
[2026-12-20T17:50:44Z] V km1--journal--2026-12-08.jsonl.gz            api True digest sha256:aae2ee24af09e3819c0063705c727efba8a118a2ba336c8b0c73d1421839eb4c download True 581850 bytes
[2026-12-20T17:50:46Z] V km1--journal--2026-12-09.jsonl.gz            api True digest sha256:2004090fe9c2df1339c03df4d2041131cf3ec146f21c09f430973df7506f78ab download True 605630 bytes
[2026-12-20T17:50:46Z] V km1--journal--2026-12-10.jsonl.gz            api True digest sha256:6b6f7ed806d03d218f99cbeb5cd03a18a220abbaf49b159ae85ae3ba25a6cab0 download True 371308 bytes
[2026-12-20T17:50:47Z] V km1--journal--2026-12-11.jsonl.gz            api True digest sha256:c014e3e1613b262c9f71f89be6196e8f054de09e0bf84a3c5ae53b605ee78289 download True 384475 bytes
[2026-12-20T17:50:47Z] V km1--journal--2026-12-12.jsonl.gz            api True digest sha256:4f1bf20f6600d211ab91feb23ffdfdf13f9aa6b440e36875d1dfb7660b21d33a download True 728841 bytes
[2026-12-20T17:50:48Z] V km1--journal--2026-12-13.jsonl.gz            api True digest sha256:73487462e0750e16ed61ec8a68ebd74961b7c35e1c47703ef1e65f1d282d98e5 download True 964602 bytes
[2026-12-20T17:50:49Z] V km1--journal--2026-12-14.jsonl.gz            api True digest sha256:43acaa4c5ee42b80d485a104ecb57f51846a3099b126b68ac66b6feb18dcdb75 download True 568383 bytes
[2026-12-20T17:50:50Z] V km1--journal--2026-12-15.jsonl.gz            api True digest sha256:09d70dd9024f1ad94d1189c0714bbe4f8a2ed85aac6bb5569560451f23ea7f43 download True 574821 bytes
[2026-12-20T17:50:50Z] V km1--journal--2026-12-16.jsonl.gz            api True digest sha256:ac06fabd2364815e8f2f7580b9ec95b0ba55d02b3f449db58db7ea8edc7ab6c7 download True 325906 bytes
[2026-12-20T17:50:51Z] V km1--journal--2026-12-17.jsonl.gz            api True digest sha256:649a0c093f5c0b6258fbb4f2be5cfe3a5e546bf375145d944d93692199119afd download True 600114 bytes
[2026-12-20T17:50:51Z] V km1--journal--2026-12-18.jsonl.gz            api True digest sha256:d6340455ad435871e05f28212b2903b62a6300121e4790e9035595144b8bc952 download True 748758 bytes
[2026-12-20T17:50:52Z] V km1--journal--2026-12-19.jsonl.gz            api True digest sha256:26b80e5fdf3698483dc6c838def732d72baec0ee0b2c3f6742b0a43c246562ed download True 1028725 bytes
[2026-12-20T17:50:53Z] V km1--orders.jsonl.gz                         api True digest sha256:00271100d832d04db07bb39054105b395d51b4d26eb5d8ea9a4f04e82ca70ac5 download True 8709838 bytes
[2026-12-20T17:50:53Z] V km1--prove-1.json.gz                         api True digest sha256:a096495f14afd05162dff6904349e090ec03b94c0fc4dd59723556c1c52b2a31 download True 788 bytes
[2026-12-20T17:50:54Z] V km1--prove-2.json.gz                         api True digest sha256:9f36cb79ecec2922dbde96ad4e96dd6c478b8c517d1d8d58e6b9e6d00d2d1c1a download True 753 bytes
[2026-12-20T17:50:54Z] V km1--prove-3.json.gz                         api True digest sha256:0fb745453753019b429220e7f27c4ccce33d14b442c390875285de55f7a397b8 download True 793 bytes
[2026-12-20T17:50:55Z] V km1--series.json.gz                          api True digest sha256:246446e14296be23e71a193c8d1f823a300c1bee272fc09ad6c54ab1484a55bb download True 19602 bytes
[2026-12-20T17:50:55Z] V km1--service.log.gz                          api True digest sha256:37799c8513a2d80157d7dd19810f16190a46cce2a31c0f08204e5edf3702ba9f download True 724 bytes
[2026-12-20T17:50:55Z] V km1--state.json.gz                           api True digest sha256:a15b908f7c13e6b38d546081c0ef94592c0bbbfd7a6d50c398a28cdf422c8355 download True 503 bytes
[2026-12-20T17:50:56Z] V km1--stop.json.gz                            api True digest sha256:8cb4f172013e523e592c1d70edea40a2aa844d5a99b3411c5f676cdd43d9e60f download True 251 bytes
[2026-12-20T17:50:56Z] V km1--stops--1-drill.json.gz                  api True digest sha256:a55d5b0b8d49b9e6470eb803c2e5983bf6fb13c9c6a5fa88ff35ea9d2a7459db download True 190 bytes
[2026-12-20T17:50:57Z] V km1--stops--2-reprove.json.gz                api True digest sha256:4b78cf101c34339a44ef635f8d0ed13978e4b7aa6c34f560284ca5e13a99161f download True 177 bytes
[2026-12-20T17:50:57Z] V km1--stops--3-reprove.json.gz                api True digest sha256:20def9587db7cf44d3974eb9a1b84c4d846f4de397b937b2435b8de3dec85148 download True 176 bytes
[2026-12-20T17:50:58Z] V km1--trades.csv.gz                           api True digest sha256:6747baaf1eec3b63b024a093cc053b87c66a26a0087c384aa0146be2906a952f download True 87715 bytes
[2026-12-20T17:50:58Z] V venue--fills.jsonl.gz                        api True digest sha256:a3625e4c4b426532737b33712c5cf75e3a6b9db392332f78444da9319562bd19 download True 184228 bytes
[2026-12-20T17:50:58Z] V venue--positions.jsonl.gz                    api True digest sha256:30fd8409af9190118708b6ed851e0a745943045545be8b252141b73127c9f12d download True 286 bytes
[2026-12-20T17:50:59Z] V venue--resting.jsonl.gz                      api True digest sha256:59869db34853933b239f1e2219cf7d431da006aa919635478511fabbfc8849d2 download True 20 bytes
[2026-12-20T17:50:59Z] V venue--settlements.jsonl.gz                  api True digest sha256:16809833e4c12992ed6a6859bcab05d79e81031c6140d73590f0aa3b98a2619d download True 105852 bytes
[2026-12-20T17:51:00Z] tag tz-77-km1-records on origin: [['22a8d139d3968c4954f40a93800f014791903c04', 'refs/tags/tz-77-km1-records']]; the pack's commit 22a8d139d3968c4954f40a93800f014791903c04; the Release's target 22a8d139d3968c4954f40a93800f014791903c04; assets beyond the set []
[2026-12-20T17:51:00Z] wrote /root/tz77-work/verify.json 9427 bytes sha256 e66eeeb1b1bd379502e438ff272cf06535b7b750f800bb0a9bbf6af85bc66424
[2026-12-20T17:51:00Z] G-UPLOAD PASS: 30 of 30 assets by name, size, state and digest; G-DOWNLOAD PASS: 30 of 30 downloads, 17924230 bytes; G-TAG PASS: tz-77-km1-records at 22a8d139d3968c4954f40a93800f014791903c04
[2026-12-20T17:51:00Z] PEAK 35983360 bytes; refused by the hooks 0; exit 0
verify exit=0
```

- **§4.2's separation self-check**, run at 18:08 UTC before this report's commit:

```
$ git rev-list origin/main | grep -c 22a8d139d3968c4954f40a93800f014791903c04
0
$ git diff --name-only origin/main origin/tz-77-km1-v4
engine/km1-bot.py
research/tz77-km1-v4.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(exit 1)
```

---

## 4. Gate

TZ-77 §4, filled from the logs:

| gate | PASS | read | verdict |
|---|---|---|---|
| §0 | `ready=1`; the stage's fourteen lines; the four self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS | `ready=1`; 14 lines; `SELFTEST PASS: 61 of 61 checks`, `67 of 67`, `the capture host's 4 of 4` and `180 checks` here; `61 of 61` and `180 checks`, `km1 selftest exit=0` on the Kalshi host; `FINGERPRINT PASS … frozen 97 of 97 equal`; H1–H4, disk `8,427,343,872`, memory `164,904,960`; `NUMBER PASS - 2 of 2`, `refs exit=0` and no ref; `access exit=0`, `copy exit=0`, nine hashes, `KH PASS: 5 of 5`, `KH exit=0`; `G-LOGINS PASS: 5 of 5; acceptances 419, foreign 0; sessions 188`, last line `0` | **PASS** |
| **G-WHY** | `G-WHY READ: class …` | `G-WHY READ: class CLEAR; nothing unread`, `why exit=0` | **READ — CLEAR** |
| **G-STREAM, G-RECORDS** | `G-STREAM PASS`; `G-RECORDS PASS` | `G-STREAM PASS: 30 files; 278 requests, every one a read`, `records exit=0`; `G-RECORDS PASS: 30 files, each as sent; 7 of 7 needed; forms found 0`, `unpack exit=0` — first run | **PASS** |
| **B-DEPLOY** | `DECIDE START: 6 of 6`; the five files at the fourth version's SHA-256; `G-REPROVE PASS`, each of its six gates; `G-UNIT PASS`; `END exit=0` | `DECIDE START: 6 of 6` (D1 to D6, D5 `7358300160`, D6 `456491008`); five `OK` after the replacement; G-POST, G-REST, G-CROSS, G-CANCEL, G-STOP, G-LEDGER PASS, `G-REPROVE PASS`; `G-UNIT PASS: KM1's fourth version runs`; `B-DEPLOY END exit=0` | **PASS** |
| **G-RESTORE** | where B-DEPLOY FAILs after the replacement | not run: no FAIL | — |
| **G-LIVE** | `5 of 5` | `G-LIVE PASS: 5 of 5`, `live exit=0` | **PASS** |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `n of n` each | `30 of 30`, `30 of 30` (`17924230` bytes), `G-TAG PASS: tz-77-km1-records at 22a8d139…` | **PASS** |
| **G-PRINT** | three `exit=1` | `G-PRINT IPv4 grep exit=1`, `G-PRINT secret grep exit=1`, `G-PRINT UUID grep exit=1` | **PASS** |

**§1.6's row taken: `B-DEPLOY END exit=0` — KM1's fourth version runs; G-LIVE 20 minutes after its start.** The deciding read is `DECIDE START: 6 of 6`. The verdict this TZ exists for: **KM1 runs on its fourth version** (`184eb36e…`, MainPID `1583591`, since 17:46:21 UTC); **it stopped `UNCONFIRMED` at 21:43:51 UTC on 2026-12-19** on an order whose record Kalshi never listed; **and its records are public** in the Release `tz-77-km1-records`.

`logs/38-print.log`, whole:

```
G-PRINT IPv4 grep exit=1
G-PRINT secret grep exit=1
G-PRINT UUID grep exit=1
```

---

## 5. Validation

| V | what | expected | read | asserted |
|---|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; fourteen lines | `ready=1 ; map ['2026-12-20-b']` (`logs/00-ready.log`); 14 lines, every hash asserted by the script (`exit=0`) | yes |
| V2 | the self-tests on each host | `61 of 61`, `67 of 67`, `the capture host's 4 of 4`; KM1's `180 checks` | here: `SELFTEST PASS: 61 of 61 checks`, `SELFTEST PASS: 67 of 67 checks`, `SELFTEST PASS: the capture host's 4 of 4 checks`, `selftest exit=0`; `SELFTEST PASS: 180 checks; peak 82288640 bytes`, `km1 selftest exit=0`. Kalshi host: `SELFTEST PASS: 61 of 61 checks`, `selftest exit=0`; `SELFTEST PASS: 180 checks; peak 84258816 bytes`, `km1 selftest exit=0` | yes |
| V3 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-20-b; anchors 6 of 6, 4 re-derived; rows 100: frozen 97 of 97 equal, tracked 2, reported 1` | the same line | yes |
| V4 | §0.3, §0.5 | H1–H4, disk, memory; `NUMBER PASS - 2 of 2`; no ref | all hold; `NUMBER PASS - 2 of 2`; `logs/05-refs.log` holds only `refs exit=0` | yes |
| V5 | §0.6 | access, hashes, `KH PASS: 5 of 5`; G-LOGINS | `access exit=0`, the two fingerprints, `work tree exit=1`, KM1's five files at `v3/`'s hashes, `stop record exit=0`, `mkdir exit=0`, `copy exit=0`, nine hashes, `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`, L1 PASS | yes |
| V6 | §3.1 | three hashes; two files, `655` and `123`; PR | `184eb36e…`, `16bcd40c…`, `7241a14a…`; `655 123` and `1463 0`; PR #75 | yes |
| V7 | `why` | its facts; `G-WHY READ: class …` | `G-WHY READ: class CLEAR; nothing unread` | read |
| V8 | `records`, `unpack` | results; the order; `G-STREAM PASS`; `G-RECORDS PASS` | `RESULT all …`; `STOPPED ORDER 01a28f92 … not listed by Kalshi; orders of its market unread`; both gates PASS at the first run | the two gates, yes |
| V9 | B-DEPLOY | `DECIDE …`; `G-REPROVE PASS`, `G-UNIT PASS`, `END exit=0` | `DECIDE START: 6 of 6`, `G-REPROVE PASS`, `G-UNIT PASS`, `B-DEPLOY END exit=0` | read |
| V10 | `live` | `G-LIVE PASS: 5 of 5` | `G-LIVE PASS: 5 of 5` | read |
| V11 | `pack` twice, B-UPLOAD, `verify` | one set of bytes; `exit=0`; `n of n` three times | set `462d62e9…` at both runs, the second `unchanged`; `exit=0`; `30 of 30` three times | yes |
| V12 | §3.5, §3.8 | each earlier directory removed; G-PRINT | two directories, each `exit=1`; three `exit=1` | yes |
| V13 | every mode of the instrument's | `refused by the hooks 0`; `PEAK` under `65,679,360` | `refused by the hooks 0` in every mode on both hosts. **PEAK above the bound in four modes:** `selftest` on the capture host `65,740,800`; on the Kalshi host `why` `102,490,112`, `records` `81,752,064` and `decide` `81,879,040`. The others are under it: `fingerprint` `36,761,600`, `number` `34,930,688`, `unpack` `34,672,640`, `scratch` and `reclaim` `35,074,048`, `pack` `35,205,120`, `verify` `35,983,360`, `live` `30,400,512`, `selftest` on the Kalshi host `56,098,816` | recorded, not asserted |
| V14 | §9 | `RECLAIM PASS`; `tz77-work exit=1` on both hosts; the worktree list | `RECLAIM PASS: 79 files considered, 45 named by a report, 1 kept by name, 46 copied, 0 already held, 0 left to the Release tz-77-km1-records that holds them; forensic store 3795 -> 3841 files`; `kalshi tz77-work exit=1`; `tz77-work exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone | yes |

---

## 6. What could not be implemented as written

1. **G-STUDIO, a report: `14 of 15 conditions hold`. For the Boss, to give the studio's architect.** The failed condition is **(2) Docker's root and the studio's data off `/`: `/srv/studio/docker /var/lib/studio`**. Both are still on `/`. `/` held `7,358,304,256` bytes available at `why` and `7,355,719,680` at G-LIVE. The largest directories under `/` (`WHY room taken`): `/var` `9,497,202,688`; `/var/lib` `9,050,992,640`; **`/var/lib/studio-disk` `8,589,955,072`**; `/usr` `3,811,901,440`; `/usr/lib` `2,382,790,656`. Docker reports images `564.8MB` and local volumes `67.4MB`, with nothing to free. `/var/lib/studio-disk` holds 8.6 GB on `/` itself, which suggests a file-backed volume made for the studio, but Docker's root is not on it. That is the Executor's reading; nothing measured it. Nothing of the studio's was touched.
2. **KM1's unit `MemoryPeak` at G-LIVE was `184,991,744` bytes**, against its unit's `MemoryMax` `192M` (`201,326,592`). That leaves `16,334,848` bytes of room. B-DEPLOY's G-UNIT, 40 s after the start, read `138,522,624`. The reprove alone peaked at `140,902,400`. §0.4 modelled KM1's start at "under `100,000,000` bytes at its peak". This start replayed `4,643` orders, `3,853` fills and `3,831` settlements (`LIVE event`, `start`). TZ-72's G-LIVE read `86,474,752`. G-LIVE judges nothing on memory, so this is recorded and not asserted. A peak over `MemoryMax` would end the unit, and systemd would restart it up to 5 times an hour. That is the Architect's to weigh.
3. **The self-test's order (CANON PART VI, eighth rule).** On the capture host, `I0 fingerprint` (17:37:40 UTC) and `I0 number` (17:37:51 UTC) ran while the instrument's self-test, started a few seconds before as a background command, was still running. Its `SELFTEST PASS: 61 of 61 checks` came at 17:37:50, and TZ-56a's `67 of 67` and `4 of 4` at 17:37:52. So `fingerprint` ran before the self-test passed, and `number` ran before TZ-56a's part did. Both modes read and wrote nothing, both PASSed, and neither was run again. On the Kalshi host every mode ran after both self-tests.
4. **§0.0's first read** was the TZ's block, byte for byte (compared by `diff`). It ran from a file the Executor wrote to the session's scratchpad before `mkdir`, and that file was removed right after. The TZ asks that nothing but B-RECLAIM-OWN's output go to the scratchpad. Its rerun into `logs/00-ready.log` was fed from the same file. Two more such steps: §0.1's script was fed from a temporary file under `/root/tz77-work`, and the map's §7 items were read through two temporary files there. All three were removed before §3.
5. **Commands beyond the text.** Each one read and changed nothing, and none is logged:
   - progress reads of this run's own logs (`tail`, `grep`, `cut`, `wc`);
   - `ls -la` of `stream.gz`;
   - `git rev-parse HEAD` of the worktree;
   - `sha256sum` of the logs for this report;
   - during B-DEPLOY, reads of B-DEPLOY's own log on the Kalshi host by `ssh` (`grep`, `sed`, `cut`), and a monitor that polled the same log every 30 s.

   No file of `/etc/kalshi-bot`, `/var/lib/km1-bot` or `/root/.ssh` was printed by any command but the TZ's.
6. **§0.6's G-LOGINS and its two self-tests ran as one background command**, one after another, each appending to its own log as written. A hash loop of this report's own reads included a bare `cat` that waited on its input. The Executor stopped it by the harness's TaskStop after it had printed the hashes, and it wrote nothing.
7. **`logs/36-pack.log` holds both runs of `pack`**, as §3.6 implies. Each run's own `exit` line was appended by the Executor (`pack 1 exit=0`, `pack 2 exit=0`).
8. **The order the stop names**: `records` printed `STOPPED ORDER 01a28f92 on KXNFLRECYDS-26DEC19SEAPHI-PHIDSMITH6-110: not listed by Kalshi; orders of its market unread`. Twenty hours on, Kalshi still does not list the order's record. Its market's orders were not read.
9. **The branch's commit** carries the TZ's dictated message alone. Its author and committer are the host's default identity, `root <root@vultr.guest>`, as `git` set them.
10. **KM1's own messages** of the reprove's stop and of its start went to the Boss's chat, as §3.4 says. The Executor did not read the chat.

### 6.1 §9's reclaim

`logs/9-reclaim.log`, whole, read from `/root/tz77-work/logs/` before B-RECLAIM-OWN, 7481 bytes, `fcd2542dba1e358a9b07848a943b405181ba99d1c26b48ccb3d8cd82f43963e8`. Its forensic copy, `tz77-work--logs--9-reclaim.log`, is the log as it stood when `reclaim` copied it, in the middle of the run: 5158 bytes, `74c324f98650a87f2f9a31331be5b3192faf464d1b15cf51ad5536f70ea9d6c1`, a prefix of it: True.

```
[2026-12-20T18:10:31Z] reclaim: 5544 report tokens; forensic store holds 3795 files; the Release tz-77-km1-records proved 30 assets
[2026-12-20T18:10:31Z] reclaim: /root/tz77-work/wt skipped: no file but its HEAD's, and HEAD 22a8d139d3968c4954f40a93800f014791903c04 is its upstream's
[2026-12-20T18:10:31Z] R copied ad095b646d57282c9da615fa18163c356d7ad123e3e71bd66e89f6fe44b7fa37 /root/btc-forensics/tz77-work--release-notes.md
[2026-12-20T18:10:31Z] R copied 462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c /root/btc-forensics/tz77-work--release-set.json
[2026-12-20T18:10:31Z] R copied 67823e5a3519d36f1258403598992bffda93421af0643cc71c6c2666ea08c729 /root/btc-forensics/tz77-work--state.json
[2026-12-20T18:10:31Z] R copied e66eeeb1b1bd379502e438ff272cf06535b7b750f800bb0a9bbf6af85bc66424 /root/btc-forensics/tz77-work--verify.json
[2026-12-20T18:10:31Z] R copied 1eaf508d940d856c43b1ca7245d1c01207ddf10a880553dbdcb9386093934daf /root/btc-forensics/tz77-work--logs--00-ready.log
[2026-12-20T18:10:31Z] R copied 63d6578b88c292150be7483db683602e68b6e97d6715d82c420a50edd3773c03 /root/btc-forensics/tz77-work--logs--01-km1-selftest.log
[2026-12-20T18:10:31Z] R copied e10d1148eefd2541eba09d810550da14081976e7ebd9ab2baa50a6084769923d /root/btc-forensics/tz77-work--logs--01-selftest.log
[2026-12-20T18:10:31Z] R copied 68741e1c97b8081783636ee658a2a85122ada2f2f0ef900d7f267d29d0d14e78 /root/btc-forensics/tz77-work--logs--01-stage.log
[2026-12-20T18:10:31Z] R copied b70c104a0d0bcc2b79cb7ed2fa5aaa3ce8116fd5e3533db64ed179d55b1bc831 /root/btc-forensics/tz77-work--logs--02-fingerprint.log
[2026-12-20T18:10:31Z] R copied fa5bc7022623fb9c9e59e0cdfa1cf6a0488659c271fef2284542505563aa9d44 /root/btc-forensics/tz77-work--logs--03-host-gate.log
[2026-12-20T18:10:31Z] R copied fde5825665fa8c960067262619d77a315d468e2cd0b82cddd92829bd8aa81903 /root/btc-forensics/tz77-work--logs--05-number.log
[2026-12-20T18:10:31Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz77-work--logs--05-refs.log
[2026-12-20T18:10:31Z] R copied 06eca34430ef6489f9877c1f5e174e0b697dd98d5004629a01dbd0a1d03514e4 /root/btc-forensics/tz77-work--logs--06-access.log
[2026-12-20T18:10:31Z] R copied 7eee5a6ca0f14a4b2b24eb527db686d1a831bd3c4e5a56c2b0de30f68ef72294 /root/btc-forensics/tz77-work--logs--06-km1-selftest.log
[2026-12-20T18:10:31Z] R copied 454805b0f659a17702956009e2a7c39eb53bdacb5c501bb57552bff7b00b3311 /root/btc-forensics/tz77-work--logs--06-logins.log
[2026-12-20T18:10:31Z] R copied 5f93875987087917210d48ac6b4690b09b8cdd44ace79ea1910a3abf703e71f7 /root/btc-forensics/tz77-work--logs--06-selftest.log
[2026-12-20T18:10:31Z] R copied 00f6b7666566d4969d6464f9c4ecb9b0fca02e88e095b9d9a6d90f6cc1aec9b4 /root/btc-forensics/tz77-work--logs--31-branch.log
[2026-12-20T18:10:31Z] R copied 7a432dbf18f220ce798e70c4cfcc7067671a688b031a4711546f1d4c069470aa /root/btc-forensics/tz77-work--logs--31-pr.log
[2026-12-20T18:10:31Z] R copied 2a16bc18f84828c15d327a219cc9c37948354873c5b24dc2ed34b722bce6fc86 /root/btc-forensics/tz77-work--logs--32-why.log
[2026-12-20T18:10:31Z] R copied 81eb5f187dcc8fd7ba3022caf8d54d4991853a814de7e24628c97188fcee3f27 /root/btc-forensics/tz77-work--logs--33-records.log
[2026-12-20T18:10:31Z] R copied 10f465fdefdb18077da9b879e817d27dc3b55821428f179833db7ab982ebf0f4 /root/btc-forensics/tz77-work--logs--33-unpack.log
[2026-12-20T18:10:31Z] R copied 20d18a03538b03b98b422781380b97c32918704d8fab5db27c9e044938f6ee60 /root/btc-forensics/tz77-work--logs--34-deploy.log
[2026-12-20T18:10:31Z] R copied 2c151230c6d8b094f7ab2f7aeb2868cdda65449a35a12d753982c1650aec914a /root/btc-forensics/tz77-work--logs--34-start.log
[2026-12-20T18:10:31Z] R copied 5bf4a6082bc702159b826dcc2012cd03bcddf1b75fa39b876a7ffafccd594778 /root/btc-forensics/tz77-work--logs--35-reclaim-scratch.log
[2026-12-20T18:10:31Z] R copied 61970078187d76ece143d68732da932953d92740ba13f5a998b1ae64315d00c1 /root/btc-forensics/tz77-work--logs--35-scratch.log
[2026-12-20T18:10:31Z] R copied 4c67a29c50e3d494b883a322e535a964c12c5c42026bdb9a86c5a2d1edd0f2c1 /root/btc-forensics/tz77-work--logs--36-pack.log
[2026-12-20T18:10:31Z] R copied 66a9c24869421542687bfd943af5586767d80106de25aacf23c20575b4638361 /root/btc-forensics/tz77-work--logs--36-upload.log
[2026-12-20T18:10:31Z] R copied 1d62f13b88504c54ff1f182acc777f0dbd91e3493a1a30d0bfd4583b4358f6f1 /root/btc-forensics/tz77-work--logs--36-verify.log
[2026-12-20T18:10:31Z] R copied 5b1c31cb761094d90b9e56ecafc7854effd6682ad60b8217d43a4083f05a6ad7 /root/btc-forensics/tz77-work--logs--37-live.log
[2026-12-20T18:10:31Z] R copied 168bb0f6cdee6e8d662c9e6dbd8f58018efbaab23f33c26822d40d6a38fbc390 /root/btc-forensics/tz77-work--logs--38-host.log
[2026-12-20T18:10:31Z] R copied 0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b /root/btc-forensics/tz77-work--logs--38-print.log
[2026-12-20T18:10:31Z] R copied c3f45e86202b00148d632647f03d6fdf8fdf8622a8a3cb0c3e739e2bc1bd3444 /root/btc-forensics/tz77-work--logs--38-refs.log
[2026-12-20T18:10:31Z] R copied 2b9678d321a301dbf2aa48aeb38954d09b92190169046fc7f0e1b167a9f6f8bc /root/btc-forensics/tz77-work--logs--9-kalshi.log
[2026-12-20T18:10:31Z] R copied 74c324f98650a87f2f9a31331be5b3192faf464d1b15cf51ad5536f70ea9d6c1 /root/btc-forensics/tz77-work--logs--9-reclaim.log
[2026-12-20T18:10:31Z] R copied 45e6c76d9c9f007e71d1ee21e261045b25afcc0cf813e9b5e2f95f762b89450e /root/btc-forensics/tz77-work--logs--9-records.log
[2026-12-20T18:10:31Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz77-work--stage--engine--k2-bot.py
[2026-12-20T18:10:31Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz77-work--stage--engine--km1-bot.service
[2026-12-20T18:10:31Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz77-work--stage--engine--tz56-k0-favourite.py
[2026-12-20T18:10:31Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz77-work--stage--engine--tz58-kalshi-host.py
[2026-12-20T18:10:31Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz77-work--stage--research--tz56-k0-favourite.py
[2026-12-20T18:10:31Z] R copied 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 /root/btc-forensics/tz77-work--stage--research--tz72-km1-v3.py
[2026-12-20T18:10:31Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz77-work--stage--v3--k2-bot.py
[2026-12-20T18:10:31Z] R copied 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 /root/btc-forensics/tz77-work--stage--v3--km1-bot.py
[2026-12-20T18:10:31Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz77-work--stage--v3--km1-bot.service
[2026-12-20T18:10:31Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz77-work--stage--v3--tz56-k0-favourite.py
[2026-12-20T18:10:31Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz77-work--stage--v3--tz58-kalshi-host.py
[2026-12-20T18:10:31Z] RECLAIM PASS: 79 files considered, 45 named by a report, 1 kept by name, 46 copied, 0 already held, 0 left to the Release tz-77-km1-records that holds them; forensic store 3795 -> 3841 files
[2026-12-20T18:10:31Z] PEAK 36225024 bytes; refused by the hooks 0; exit 0
```

B-RECLAIM-OWN's output, from the session's scratchpad, whole:

```
tz77-work exit=1
/root/btc-5m-twap       3b90afe [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`logs/9-kalshi.log` and `logs/9-records.log` are in the forensic store and in the table below. `records/` and `stream.gz` were removed after G-DOWNLOAD PASS; their bytes are the Release's assets.

---

**Files this report names by SHA-256**, every one under `/root/tz77-work/` at the run's end and copied by `reclaim` into `/root/btc-forensics/` as `tz77-work--…`:

| file | bytes | SHA-256 |
|---|---|---|
| `logs/00-ready.log` | 149 | `1eaf508d940d856c43b1ca7245d1c01207ddf10a880553dbdcb9386093934daf` |
| `logs/01-km1-selftest.log` | 32525 | `63d6578b88c292150be7483db683602e68b6e97d6715d82c420a50edd3773c03` |
| `logs/01-selftest.log` | 2642 | `e10d1148eefd2541eba09d810550da14081976e7ebd9ab2baa50a6084769923d` |
| `logs/01-stage.log` | 1669 | `68741e1c97b8081783636ee658a2a85122ada2f2f0ef900d7f267d29d0d14e78` |
| `logs/02-fingerprint.log` | 18520 | `b70c104a0d0bcc2b79cb7ed2fa5aaa3ce8116fd5e3533db64ed179d55b1bc831` |
| `logs/03-host-gate.log` | 1350 | `fa5bc7022623fb9c9e59e0cdfa1cf6a0488659c271fef2284542505563aa9d44` |
| `logs/05-number.log` | 300 | `fde5825665fa8c960067262619d77a315d468e2cd0b82cddd92829bd8aa81903` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/06-access.log` | 2518 | `06eca34430ef6489f9877c1f5e174e0b697dd98d5004629a01dbd0a1d03514e4` |
| `logs/06-km1-selftest.log` | 32524 | `7eee5a6ca0f14a4b2b24eb527db686d1a831bd3c4e5a56c2b0de30f68ef72294` |
| `logs/06-logins.log` | 80706 | `454805b0f659a17702956009e2a7c39eb53bdacb5c501bb57552bff7b00b3311` |
| `logs/06-selftest.log` | 145 | `5f93875987087917210d48ac6b4690b09b8cdd44ace79ea1910a3abf703e71f7` |
| `logs/31-branch.log` | 1768 | `00f6b7666566d4969d6464f9c4ecb9b0fca02e88e095b9d9a6d90f6cc1aec9b4` |
| `logs/31-pr.log` | 56 | `7a432dbf18f220ce798e70c4cfcc7067671a688b031a4711546f1d4c069470aa` |
| `logs/32-why.log` | 35397 | `2a16bc18f84828c15d327a219cc9c37948354873c5b24dc2ed34b722bce6fc86` |
| `logs/33-records.log` | 12404 | `81eb5f187dcc8fd7ba3022caf8d54d4991853a814de7e24628c97188fcee3f27` |
| `logs/33-unpack.log` | 5035 | `10f465fdefdb18077da9b879e817d27dc3b55821428f179833db7ab982ebf0f4` |
| `logs/34-deploy.log` | 6040 | `20d18a03538b03b98b422781380b97c32918704d8fab5db27c9e044938f6ee60` |
| `logs/34-start.log` | 140 | `2c151230c6d8b094f7ab2f7aeb2868cdda65449a35a12d753982c1650aec914a` |
| `logs/35-reclaim-scratch.log` | 781 | `5bf4a6082bc702159b826dcc2012cd03bcddf1b75fa39b876a7ffafccd594778` |
| `logs/35-scratch.log` | 1168 | `61970078187d76ece143d68732da932953d92740ba13f5a998b1ae64315d00c1` |
| `logs/36-pack.log` | 20754 | `4c67a29c50e3d494b883a322e535a964c12c5c42026bdb9a86c5a2d1edd0f2c1` |
| `logs/36-upload.log` | 118 | `66a9c24869421542687bfd943af5586767d80106de25aacf23c20575b4638361` |
| `logs/36-verify.log` | 6243 | `1d62f13b88504c54ff1f182acc777f0dbd91e3493a1a30d0bfd4583b4358f6f1` |
| `logs/37-live.log` | 1252 | `5b1c31cb761094d90b9e56ecafc7854effd6682ad60b8217d43a4083f05a6ad7` |
| `logs/38-host.log` | 1237 | `168bb0f6cdee6e8d662c9e6dbd8f58018efbaab23f33c26822d40d6a38fbc390` |
| `logs/38-print.log` | 77 | `0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b` |
| `logs/38-refs.log` | 134 | `c3f45e86202b00148d632647f03d6fdf8fdf8622a8a3cb0c3e739e2bc1bd3444` |
| `logs/9-kalshi.log` | 24 | `2b9678d321a301dbf2aa48aeb38954d09b92190169046fc7f0e1b167a9f6f8bc` |
| `logs/9-records.log` | 79 | `45e6c76d9c9f007e71d1ee21e261045b25afcc0cf813e9b5e2f95f762b89450e` |
| `release-set.json` | 4718 | `462d62e95fbe9127287381b0402ec4beb4eaf9a486e005d1fd958da21895909c` |
| `verify.json` | 9427 | `e66eeeb1b1bd379502e438ff272cf06535b7b750f800bb0a9bbf6af85bc66424` |
| `state.json` | 202 | `67823e5a3519d36f1258403598992bffda93421af0643cc71c6c2666ea08c729` |
| `release-notes.md` | 621 | `ad095b646d57282c9da615fa18163c356d7ad123e3e71bd66e89f6fe44b7fa37` |
