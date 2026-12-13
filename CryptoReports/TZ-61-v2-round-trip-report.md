# TZ-61 report — Polymarket Protocol V2: one order's round trip from the live host in Sofia, at no cost, through L1's own order path

**Verdict: G-RT61 PASS.** Two V2 orders placed by the bot's session key, from the live host, through `engine/l1-bot.py`'s `round_trip` loaded at its frozen SHA-256 — one on a V2 market (`v`), one on a V2 negative-risk market (`v-nr`). Each was a post-only buy of 5.00 shares at `0.001`. Each was seen in the wallet's open orders, cancelled by its id and seen gone, with no fill. The wallet's pUSD on chain was unchanged and the V2 position's balance read `0` before and after. G-GEO, G-READY 6 of 6, G-SELECT, G-RT-V, G-RT-VNR, G-V2BAL and G-CLEAN all PASS, and `rt exit=0`. Outcome §1.7: **the V2 path is proved through L1's code. PM0's exploration is next (map §9 O4, step 3).** A Polymarket unit may trade `v` and `v-nr` once its own prove repeats the round trip.

**For the Boss:** the bot's wallet holds **47.738288 pUSD on chain**, as `rt` read it (the CLOB's view is the same). No money moved. L1's unit is still stopped and its stop record is untouched.

Executed 2026-12-13, 13:26 to 13:30 UTC, by Claude Opus 5.5, the model the TZ names. Branch `tz-61-v2-round-trip` at `a6f5099525d2e2a7d113b3585581c0731440db49`, PR #69 open, not merged.

## 0. Fingerprint

Required revision `2026-12-08-b`, read `2026-12-08-b`. Anchors: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — all six equal. `A2`, `A4`, `A5` and `A6` were re-derived from their files. The primary checkout was at `main` `45a462384e6e` (the upload of this TZ, on top of `0c42065` *Update SYSTEM-MAP.md* and `bf9fe7a`, PR #68's merge).

### 0.1 Staging (V1) — `logs/01-stage.log` — 3 lines, 252 bytes, SHA-256 `d016163343ef88fb7354baa6e6707f066fe54954caccb2d2b56e1d1b5350ac93`

```text
/root/tz61-work/stage/engine/l1-bot.py 3656 188968 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214
/root/tz61-work/stage/research/tz61-v2-round-trip.py 1670 91355 cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f
exit=0
```

Both match §0.1's table: 1,670 lines, 91,355 bytes, `cf2fb258…`, and 3,656 lines, 188,968 bytes, `98851b3c…`.

### 0.2 Self-test on the capture host, first (V7) — `logs/01-selftest.log` — 8 lines, 834 bytes, SHA-256 `52794bd96b462603eb9d6eb6ddc726d262b438bb60f103836a3be167ddd197d3`

```text
[2026-12-13T13:27:25Z] TZ-61 tz61-v2-round-trip.py selftest , python 3.12.3
[2026-12-13T13:27:25Z] R copied ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:27:25Z] R copied 87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:27:25Z] R held   ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:27:25Z] R held   87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:27:25Z] SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0
[2026-12-13T13:27:25Z] PEAK 46206976 bytes; refused by the hook 0; exit 0
exit=0
```

### 0.3 `I0 fingerprint` (V2) — `logs/02-fingerprint.log` — 102 lines, 17362 bytes, SHA-256 `6bef70a5594c84dbc9e5e59bb56d64b904a154ffbadf70310015743ce3a4db81`

This is every row of map §0's table, with its lines, bytes and SHA-256 as read on this host, then the map itself:

```text
[2026-12-13T13:27:27Z] TZ-61 tz61-v2-round-trip.py fingerprint , python 3.12.3
[2026-12-13T13:27:27Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-13T13:27:27Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-13T13:27:27Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-13T13:27:27Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-13T13:27:27Z] BTC-EXECUTOR-INSTRUCTIONS.md                        235 lines    11255 bytes 6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617 frozen equal
[2026-12-13T13:27:27Z] research/twap-divergence.py                        1135 lines    50928 bytes 6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473 frozen equal
[2026-12-13T13:27:27Z] research/selftest-twap-divergence.py                376 lines    16736 bytes ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a frozen equal
[2026-12-13T13:27:27Z] research/tz02-distribution.py                       334 lines    14511 bytes f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4 tracked
[2026-12-13T13:27:27Z] research/pfair.py                                   441 lines    19357 bytes 729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68 frozen equal
[2026-12-13T13:27:27Z] research/selftest-pfair.py                          619 lines    32559 bytes b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa frozen equal
[2026-12-13T13:27:27Z] research/tz06-calibration.py                        577 lines    27138 bytes 715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f frozen equal
[2026-12-13T13:27:27Z] research/tz07a-variance-time.py                     623 lines    28414 bytes 513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771 frozen equal
[2026-12-13T13:27:27Z] research/tz07b-settlement-dispersion.py             515 lines    24926 bytes 424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc frozen equal
[2026-12-13T13:27:27Z] research/tz08a-out-of-sample.py                     745 lines    38822 bytes 37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c frozen equal
[2026-12-13T13:27:27Z] research/tz09-disk-inventory.py                     894 lines    41004 bytes b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6 frozen equal
[2026-12-13T13:27:27Z] research/tz10b-sigma-or-link.py                    1224 lines    61018 bytes 406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088 frozen equal
[2026-12-13T13:27:27Z] research/tz11a-student-link.py                     1231 lines    64732 bytes 0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839 frozen equal
[2026-12-13T13:27:27Z] research/tz12-sized-gate.py                        1157 lines    61637 bytes d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999 frozen equal
[2026-12-13T13:27:27Z] research/tz13-sized-gate-test3.py                  1074 lines    53901 bytes a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd frozen equal
[2026-12-13T13:27:27Z] research/tz14-quote-inventory.py                   2124 lines   109972 bytes 978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02 frozen equal
[2026-12-13T13:27:27Z] research/tz15-phase2-gate.py                       1517 lines    73799 bytes 66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3 frozen equal
[2026-12-13T13:27:27Z] research/tz16a-phase2-decisive-gate.py             2198 lines   111192 bytes 3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125 frozen equal
[2026-12-13T13:27:27Z] research/tz17-settlement-chain.py                  1102 lines    38622 bytes e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92 frozen equal
[2026-12-13T13:27:27Z] research/tz18a-chainbook-capture.py                1683 lines    69517 bytes e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae frozen equal
[2026-12-13T13:27:27Z] research/tz20-capture-under-systemd.py              771 lines    36528 bytes 104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7 frozen equal
[2026-12-13T13:27:27Z] research/tz21-recorder-memory.py                   1284 lines    59009 bytes d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f frozen equal
[2026-12-13T13:27:27Z] research/tz23-maker-m0.py                          1184 lines    54885 bytes 6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f frozen equal
[2026-12-13T13:27:27Z] research/tz24-nesting-b2.py                        1535 lines    76142 bytes 4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b frozen equal
[2026-12-13T13:27:27Z] research/tz26-nesting-b3-capture.py                2492 lines   118466 bytes caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec frozen equal
[2026-12-13T13:27:27Z] research/tz27-pairbook-archive.py                  2078 lines   106284 bytes 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 frozen equal
[2026-12-13T13:27:27Z] research/tz28-pairbook-archive-timer.py            1438 lines    74576 bytes 46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4 frozen equal
[2026-12-13T13:27:27Z] research/tz29-maker-m0-second-look.py              1225 lines    68959 bytes 18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905 frozen equal
[2026-12-13T13:27:27Z] research/tz30-nesting-b3-measure.py                2518 lines   131119 bytes 93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab frozen equal
[2026-12-13T13:27:27Z] research/tz31-who-earns.py                         1523 lines    84775 bytes 7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765 frozen equal
[2026-12-13T13:27:27Z] research/tz32-our-quoting.py                       2576 lines   138209 bytes 6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61 frozen equal
[2026-12-13T13:27:27Z] research/tz33-reward-book-capture.py               3542 lines   175160 bytes a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 frozen equal
[2026-12-13T13:27:27Z] research/tz34-rewardbook-archive-timer.py          1791 lines    99388 bytes 1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72 frozen equal
[2026-12-13T13:27:27Z] research/tz35-advisor-deploy.py                     802 lines    42049 bytes d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5 frozen equal
[2026-12-13T13:27:27Z] research/tz36-advisor-trust.py                      582 lines    32925 bytes a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5 frozen equal
[2026-12-13T13:27:27Z] research/tz37-capital-allocation.py                 808 lines    51269 bytes eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb frozen equal
[2026-12-13T13:27:27Z] research/tz38-adv3-pit-validation.py               1782 lines    90181 bytes 579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b frozen equal
[2026-12-13T13:27:27Z] research/tz39-advisor-checks.py                    1139 lines    73892 bytes 18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3 frozen equal
[2026-12-13T13:27:27Z] research/tz40-advisor-strong.py                    1436 lines    95474 bytes 4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b frozen equal
[2026-12-13T13:27:27Z] research/tz42-advisor-registry.py                  2088 lines   134077 bytes b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f frozen equal
[2026-12-13T13:27:27Z] research/tz43-l0-our-quote.py                      3056 lines   152905 bytes 48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf frozen equal
[2026-12-13T13:27:27Z] research/tz44-l0-inputs-release.py                 1616 lines    90703 bytes 0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190 frozen equal
[2026-12-13T13:27:27Z] research/tz45-l0-rule-w.py                         4299 lines   233655 bytes 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 frozen equal
[2026-12-13T13:27:27Z] research/tz46-capture-room.py                      1644 lines    88254 bytes 363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6 frozen equal
[2026-12-13T13:27:27Z] research/tz49-live-host.py                         2127 lines   113254 bytes efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b frozen equal
[2026-12-13T13:27:27Z] research/tz53-l1-account.py                        3324 lines   188378 bytes e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94 frozen equal
[2026-12-13T13:27:27Z] research/tz54-liq-guard.py                         3323 lines   188349 bytes fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf frozen equal
[2026-12-13T13:27:27Z] research/tz55-liq-guard-v2.py                      3323 lines   188383 bytes 1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35 frozen equal
[2026-12-13T13:27:27Z] research/tz66-liq-guard-v3.py                      3323 lines   188377 bytes 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 frozen equal
[2026-12-13T13:27:27Z] research/tz68-liq-guard-v3-clean.py                3323 lines   188399 bytes 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 frozen equal
[2026-12-13T13:27:27Z] research/tz69-liq-guard-v3-panel.py                3323 lines   188399 bytes 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab frozen equal
[2026-12-13T13:27:27Z] research/tz56-k0-favourite.py                      2269 lines   116543 bytes 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db frozen equal
[2026-12-13T13:27:27Z] research/tz57-k0-poly-second-look.py                751 lines    40826 bytes 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942 frozen equal
[2026-12-13T13:27:27Z] research/tz60-k0-poly-third-look.py                1242 lines    70681 bytes 0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf frozen equal
[2026-12-13T13:27:27Z] research/tz58-kalshi-host.py                       2359 lines   118906 bytes 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 frozen equal
[2026-12-13T13:27:27Z] research/tz59-k2-unit.py                            537 lines    25600 bytes e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 frozen equal
[2026-12-13T13:27:27Z] research/tz62-km0-maker.py                          895 lines    50054 bytes 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72 frozen equal
[2026-12-13T13:27:27Z] research/tz63a-k2-balance.py                        793 lines    40440 bytes 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 frozen equal
[2026-12-13T13:27:27Z] docs/l1-sign.html                                   218 lines    11846 bytes f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528 frozen equal
[2026-12-13T13:27:27Z] research/recorder/recorder.py                       651 lines    27821 bytes 0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7 frozen equal
[2026-12-13T13:27:27Z] research/recorder/config.py                         112 lines     4773 bytes 8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d frozen equal
[2026-12-13T13:27:27Z] research/recorder/manifest.py                       254 lines    10002 bytes 79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045 frozen equal
[2026-12-13T13:27:27Z] research/recorder/analyze.py                        813 lines    34705 bytes eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d frozen equal
[2026-12-13T13:27:27Z] research/recorder/probe.py                          227 lines     9324 bytes 50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2 frozen equal
[2026-12-13T13:27:27Z] research/recorder/selftest.py                       573 lines    30591 bytes c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-recorder.service                  23 lines      707 bytes 3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-chainbook.service                 22 lines      724 bytes a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-pairbook.service                  22 lines      761 bytes ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-pairbook-archive.service          17 lines      794 bytes 2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-pairbook-archive.timer            13 lines      417 bytes 07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-rewardbook.service                23 lines      817 bytes 7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-rewardbook-archive.service        17 lines      810 bytes a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/btc-rewardbook-archive.timer          12 lines      435 bytes 7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/adv3-bot.service                      27 lines      863 bytes 82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/l1-bot.service                        29 lines     1014 bytes a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 frozen equal
[2026-12-13T13:27:27Z] engine/l1-bot.py                                   3656 lines   188968 bytes 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/liq-guard.service                     30 lines     1086 bytes 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 frozen equal
[2026-12-13T13:27:27Z] guard/liq-guard.py                                 4693 lines   266328 bytes 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/k2-bot.service                        30 lines     1082 bytes d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 frozen equal
[2026-12-13T13:27:27Z] engine/k2-bot.py                                   3012 lines   160168 bytes bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 frozen equal
[2026-12-13T13:27:27Z] engine/km1-bot.py                                  3595 lines   210313 bytes 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 frozen equal
[2026-12-13T13:27:27Z] engine/kalshi-attest.py                             409 lines    18997 bytes 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 frozen equal
[2026-12-13T13:27:27Z] research/tz64-km1-unit.py                          1027 lines    57219 bytes eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0 frozen equal
[2026-12-13T13:27:27Z] research/tz71a-km1-v2.py                           1046 lines    58211 bytes eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110 frozen equal
[2026-12-13T13:27:27Z] research/tz72-km1-v3.py                            1063 lines    59536 bytes 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/km1-bot.service                       32 lines     1329 bytes 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/kalshi-attest.service                 24 lines     1069 bytes 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 frozen equal
[2026-12-13T13:27:27Z] deploy/systemd/kalshi-attest.timer                   14 lines      447 bytes 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 frozen equal
[2026-12-13T13:27:27Z] advisor/RULE-ADV-3.txt                               33 lines     3203 bytes ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169 frozen equal
[2026-12-13T13:27:27Z] advisor/adv3.py                                     895 lines    51834 bytes 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 frozen equal
[2026-12-13T13:27:27Z] advisor/adv3-bot.py                                2548 lines   157438 bytes c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11 frozen equal
[2026-12-13T13:27:27Z] advisor/selftest-adv3.py                            256 lines    19111 bytes 6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398 frozen equal
[2026-12-13T13:27:27Z] .gitignore                                            5 lines      252 bytes 9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b tracked
[2026-12-13T13:27:27Z] SYSTEM-MAP.md 1272 lines 406968 bytes sha256 09af798066ae3aed71030ce7a6adbec682f86e817938defce2d5ffb65328bec7
[2026-12-13T13:27:27Z] FINGERPRINT PASS: revision 2026-12-08-b; anchors 6 of 6, 4 re-derived; rows 94: frozen 91 of 91 equal, tracked 2, reported 1
[2026-12-13T13:27:27Z] PEAK 30134272 bytes; refused by the hook 0; exit 0
exit=0
```

### 0.4 Host gate — the capture host (V3) — `logs/03-host-gate.log` — 81 lines, 2649 bytes, SHA-256 `2d9800546e6345ba2ea328e65091ee4ab96dafacbc9dd78691eb67c9995fe240`

```text
Sun Dec 13 01:27:33 PM UTC 2026
1797168453
1
MemTotal:         978640 kB
MemAvailable:     205468 kB
SwapTotal:       3174396 kB
SwapFree:        2266192 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8630857728
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=1301345
Result=success
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=0
Result=success
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Result=success
Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=1301335
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=1301593
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:28 UTC
disabled
exit=1
2062317125	/var/lib/btc-recorder
888730354	/root/btc-forensics
3573
1
live-host key exit=0
Pseudo-terminal will not be allocated because stdin is not a terminal.
user root
batchmode no
stricthostkeychecking ask
/root/btc-5m-twap       45a4623 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/f4387f45-38b0-57bf-bcba-974a57df2b15/scratchpad
total 72
drwx------ 16 root root  4096 Dec 13 13:26 .
drwx------ 56 root root 12288 Dec 13 13:26 ..
drwx------  3 root root  4096 Dec  9 21:23 093ab08f-dd52-5c7a-90f0-106082dc85cb
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec 10 13:35 2629deb8-ece9-5c0d-9c07-8742c32c72e5
drwx------  3 root root  4096 Dec 10 13:35 2b1584bc-1926-481d-94bc-a28be86e6daf
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 10 13:33 3fa4bd4d-809a-48be-aeb3-a51dfcbe715a
drwx------  3 root root  4096 Dec 13 13:26 9deee37b-8cd7-4e0a-932b-411e6965c99a
drwx------  3 root root  4096 Dec  9 21:23 a3fb3c5a-7463-458f-9af1-58a2830a870e
drwx------  3 root root  4096 Dec 10 13:35 b28a6a56-8503-4d75-b30a-269a9e49d235
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  5 root root  4096 Dec  7 20:45 c624a612-2889-5db2-bc36-9151e5d074d6
drwx------  3 root root  4096 Dec 10 13:35 e414329d-567a-58fc-b753-1b8f89835e91
drwx------  5 root root  4096 Dec 13 13:26 f4387f45-38b0-57bf-bcba-974a57df2b15
drwx------  3 root root  4096 Dec  7 20:45 f4e30cc0-e137-4fae-a33a-e7a247db9fc0
```

- **H1** PASS: one `manifest.json` path. **H2** PASS: `/dev/vda2`, `31612203008`, and `grep -c` `10`. **H3** PASS: `3.12.3`. **H4** PASS: `1`. **H5** PASS: `live-host key exit=0`, `user root`.
- **Memory gate** PASS on the first read: `MemAvailable` 205,468 kB = `210,399,232` bytes ≥ `119,900,000`. The four further reads were not needed.
- **Disk gate** PASS: `avail` `8,630,857,728` ≥ `4,461,691,000`. **Free space over the recorder's floor: `6,630,857,728` bytes.**
- Printed, no threshold: the recorder `active`, `MainPID` 1301345, since 2026-12-09 06:35:24 UTC; the reward book and its archive's timer `inactive`/`disabled`; the advisor and the liquidation guard `active`; `telemetry-watch` `disabled` (`exit=1`); the recorder's store `2,062,317,125` bytes; the forensic store `888,730,354` bytes, `3,573` files.

### 0.5 Number and refs (V4) — `logs/05-number.log` — 5 lines, 387 bytes, SHA-256 `73a36ff959f836953aa3740a36b96fb8e3fa3f1bc325236a8d63995cd0603784`; `logs/05-refs.log` — 24 lines, 1670 bytes, SHA-256 `9176498ac2ad2f4b0c497d970d74295f861c874042c55b70891da2433010ac20`

```text
[2026-12-13T13:27:44Z] TZ-61 tz61-v2-round-trip.py number , python 3.12.3
[2026-12-13T13:27:44Z] origin/main 45a462384e6ef15ed3223fd8c7369300b8338a75: 167 paths under CryptoTZ/ and CryptoReports/; of the number TZ-61-: ['CryptoTZ/TZ-61-v2-round-trip.md'] and []
[2026-12-13T13:27:44Z] NUMBER PASS - 2 of 2
[2026-12-13T13:27:44Z] PEAK 27725824 bytes; refused by the hook 0; exit 0
exit=0
```

```text
[2026-12-13T13:27:44Z] TZ-61 tz61-v2-round-trip.py refs , python 3.12.3
[2026-12-13T13:27:45Z] REF 45a462384e6ef15ed3223fd8c7369300b8338a75	HEAD
[2026-12-13T13:27:45Z] REF 45a462384e6ef15ed3223fd8c7369300b8338a75	refs/heads/main
[2026-12-13T13:27:45Z] REFS HEAD                                     1
[2026-12-13T13:27:45Z] REFS refs/heads/main                          1
[2026-12-13T13:27:45Z] REFS refs/heads/tz-*                          44
[2026-12-13T13:27:45Z] REFS refs/pull/*/head                         67
[2026-12-13T13:27:45Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-13T13:27:45Z] REFS refs/tags/rewardbook-streams-*           196
[2026-12-13T13:27:45Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-60-k0-poly-inputs           1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-13T13:27:45Z] REFS refs/tags/tz-64-k2-records               1
[2026-12-13T13:27:45Z] REFS 380 lines; refs/heads/tz-61-v2-round-trip absent
[2026-12-13T13:27:45Z] PEAK 28250112 bytes; refused by the hook 0; exit 0
exit=0
```

### 0.6 B-LIVE-0 — the live host staged, its self-test, `host before` (V5) — `logs/06-live.log` — 80 lines, 5870 bytes, SHA-256 `0aca6e1933abdd87ef176c5bdbd5c11187b09f03130bc37ff66c554f0ec4b814`

B-LIVE-0 was run by the Executor as written; nothing was refused. Here is the log, whole:

```text
Sun Dec 13 01:27:51 PM UTC 2026
LANG=ru_UA.UTF-8
LANGUAGE=
LC_CTYPE="ru_UA.UTF-8"
LC_NUMERIC="ru_UA.UTF-8"
LC_TIME="ru_UA.UTF-8"
LC_COLLATE="ru_UA.UTF-8"
LC_MONETARY="ru_UA.UTF-8"
LC_MESSAGES="ru_UA.UTF-8"
LC_PAPER="ru_UA.UTF-8"
LC_NAME="ru_UA.UTF-8"
LC_ADDRESS="ru_UA.UTF-8"
LC_TELEPHONE="ru_UA.UTF-8"
LC_MEASUREMENT="ru_UA.UTF-8"
LC_IDENTIFICATION="ru_UA.UTF-8"
LC_ALL=
live tz61-work before exit=1
cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f  stage/research/tz61-v2-round-trip.py
98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214  stage/engine/l1-bot.py
[2026-12-13T13:27:56Z] TZ-61 tz61-v2-round-trip.py selftest , python 3.12.3
[2026-12-13T13:27:56Z] R copied ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:27:56Z] R copied 87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:27:56Z] R held   ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:27:56Z] R held   87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:27:56Z] SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0
[2026-12-13T13:27:56Z] PEAK 46436352 bytes; refused by the hook 0; exit 0
[2026-12-13T13:27:56Z] TZ-61 tz61-v2-round-trip.py host before, python 3.12.3
[2026-12-13T13:27:56Z] LH1 the name's first label: PASS
[2026-12-13T13:27:56Z] LH2 Ubuntu 24.04: PASS
[2026-12-13T13:27:56Z] LH3 Python 3.12: PASS
[2026-12-13T13:27:56Z] LH4 no capture and no primary checkout: PASS
[2026-12-13T13:27:56Z] LH5 its pinned host key: PASS
[2026-12-13T13:27:56Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-13T13:27:56Z] PATH /etc/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:27:56Z] PATH /etc/l1-bot/session-key: file mode 0600 uid 0 bytes 67
[2026-12-13T13:27:56Z] PATH /etc/l1-bot/relayer-key: file mode 0600 uid 0 bytes 105
[2026-12-13T13:27:56Z] PATH /etc/l1-bot/telegram-token: file mode 0600 uid 0 bytes 47
[2026-12-13T13:27:56Z] PATH /etc/l1-bot/chat-id: file mode 0600 uid 0 bytes 10
[2026-12-13T13:27:56Z] PATH /var/lib/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:27:56Z] PATH /var/lib/l1-bot/account.json: file mode 0600 uid 0 bytes 310
[2026-12-13T13:27:56Z] PATH /var/lib/l1-bot/stop.json: file mode 0600 uid 0 bytes 194
[2026-12-13T13:27:56Z] PATH /var/lib/l1-bot/tz61-rt.json: absent
[2026-12-13T13:27:56Z] PATH /root/l1-env: dir mode 0755 uid 0 bytes 4096
[2026-12-13T13:27:56Z] PATH /root/l1-bot-svc: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:27:56Z] PATH /root/l1-bot-svc/l1-bot.py: file mode 0600 uid 0 bytes 188968
[2026-12-13T13:27:56Z] PATH /tmp/l1-bot-selftest: absent
[2026-12-13T13:27:56Z] PATH /root/tz61-work: dir mode 0755 uid 0 bytes 4096
[2026-12-13T13:27:56Z] L1's record: 10 names: ['account.json', 'journal', 'polls', 'prove-1.json', 'select', 'service.log', 'stop.json', 'stops', 'tz51-l1-account.py', 'unit-state.json']
[2026-12-13T13:27:56Z] UNIT l1-bot.service exit 0: ActiveState=failed; ExecMainStatus=3; InactiveEnterTimestamp=Sun 2026-11-22 01:45:02 UTC; LoadState=loaded; MainPID=0; NRestarts=0; Result=exit-code; SubState=failed; UnitFileState=enabled
[2026-12-13T13:27:56Z] SSHD root's authorized keys: 1; the Executor's among them: True; any other, reported and not gated: []
[2026-12-13T13:27:56Z] CLIENT ['polymarket_client-0.20.0.dist-info']
[2026-12-13T13:27:56Z] HOST before: kernel 6.8.0-138-generic; MemTotal 1944465408 MemAvailable 1270562816 SwapTotal 1073737728 SwapFree 1073475584; / 20779339776 bytes, 16784658432 available
[2026-12-13T13:27:56Z] CLOCK exit 0: NTP=yes; NTPSynchronized=yes; TimeUSec=Sun 2026-12-13 13:27:56 UTC
[2026-12-13T13:27:56Z] HOST before PATH /etc/l1-bot: PASS
[2026-12-13T13:27:56Z] HOST before PATH /etc/l1-bot/session-key: PASS
[2026-12-13T13:27:56Z] HOST before PATH /etc/l1-bot/relayer-key: PASS
[2026-12-13T13:27:56Z] HOST before PATH /etc/l1-bot/telegram-token: PASS
[2026-12-13T13:27:56Z] HOST before PATH /etc/l1-bot/chat-id: PASS
[2026-12-13T13:27:56Z] HOST before PATH /var/lib/l1-bot: PASS
[2026-12-13T13:27:56Z] HOST before PATH /var/lib/l1-bot/account.json: PASS
[2026-12-13T13:27:56Z] HOST before PATH /var/lib/l1-bot/stop.json: PASS
[2026-12-13T13:27:56Z] HOST before PATH /var/lib/l1-bot/tz61-rt.json: PASS
[2026-12-13T13:27:56Z] HOST before PATH /root/l1-env: PASS
[2026-12-13T13:27:56Z] HOST before PATH /root/l1-bot-svc: PASS
[2026-12-13T13:27:56Z] HOST before PATH /root/l1-bot-svc/l1-bot.py: PASS
[2026-12-13T13:27:56Z] HOST before PATH /tmp/l1-bot-selftest: PASS
[2026-12-13T13:27:56Z] HOST before PATH /root/tz61-work: PASS
[2026-12-13T13:27:56Z] HOST before the unit installed, enabled and not running: PASS
[2026-12-13T13:27:56Z] HOST before the unit file the frozen row's: PASS
[2026-12-13T13:27:56Z] HOST before L1's code the frozen row's: PASS
[2026-12-13T13:27:56Z] HOST before the staged copy the frozen row's: PASS
[2026-12-13T13:27:56Z] HOST before the Executor's key among root's authorized keys: PASS
[2026-12-13T13:27:56Z] HOST before the sshd drop-in TZ-49's: PASS
[2026-12-13T13:27:56Z] HOST before the client polymarket-client 0.20.0 alone: PASS
[2026-12-13T13:27:56Z] HOST before MemAvailable at least 274917678: PASS
[2026-12-13T13:27:56Z] HOST before / available at least 2447483648: PASS
[2026-12-13T13:27:56Z] HOST before the clock NTP-synchronized: PASS
[2026-12-13T13:27:56Z] HOST before PASS: 24 of 24
[2026-12-13T13:27:56Z] PEAK 28475392 bytes; refused by the hook 0; exit 0
B-LIVE-0 exit=0
```

**G-LIVE-STAGE** PASS: `live tz61-work before exit=1`, both hashes, and `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`. **LIVE HOST GATE** PASS: LH1 to LH5, `HOST before PASS: 24 of 24`, `B-LIVE-0 exit=0`. Root's authorized keys are `1`, the Executor's among them, and no other key. The live host's `locale` is `ru_UA.UTF-8`; the instrument ran under `LC_ALL=C`.

## 1. Input

- `CryptoTZ/TZ-61-v2-round-trip.md` at `main` `45a4623`, read in full. Its Appendix A was extracted by §0.1's script.
- `engine/l1-bot.py` at map §0's frozen hash `98851b3c…`. It was staged, copied to the live host and loaded there by `rt` after the instrument's `load_l1` asserted its bytes. The installed copy `/root/l1-bot-svc/l1-bot.py` was read at the same hash by `host`.
- `SYSTEM-MAP.md` revision `2026-12-08-b`: §0 and the sections, rows and items the TZ header names.
- **Read live from the venue by `rt` (nothing re-collected, no capture read):** the geoblock; the account (relayer, CLOB, chain); gamma's one listing page (`status 200`, `840,089` bytes, SHA-256 `6627df9f795fbb0913d78afd40919a58374bd0402b87e07e2bb4cfca52597ec5`, 100 markets); and two books (one each kind, `5,920` and `3,131` bytes). L1's counts were `lookups 8, requests 15`.
- Nothing of any capture was read except §0.3's counts.

## 2. Measurements

### 2.1 The branch (§3.1, V6) — `logs/31-branch.log` — 32 lines, 1636 bytes, SHA-256 `e78a960f14e3b1a08652d32685e31794d4ee2737d3ba393b94886ca452a454e4`; `logs/31-pr.log` — 2 lines, 63 bytes, SHA-256 `808aa2a57c03d05124c1d8cc00ff1602c15b83d8e6b0877d87fe76b7dffd2a76`

```text
Preparing worktree (new branch 'tz-61-v2-round-trip')
branch 'tz-61-v2-round-trip' set up to track 'origin/main'.
HEAD is now at 45a4623 Add files via upload
cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f  /root/tz61-work/wt/research/tz61-v2-round-trip.py
98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214  /root/tz61-work/wt/engine/l1-bot.py
[tz-61-v2-round-trip a6f5099] TZ-61: a Protocol V2 order's round trip from the live host, through L1's own order path - research/tz61-v2-round-trip.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 1670 insertions(+)
 create mode 100644 research/tz61-v2-round-trip.py
1670	0	research/tz61-v2-round-trip.py
remote: 
remote: Create a pull request for 'tz-61-v2-round-trip' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-61-v2-round-trip        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-61-v2-round-trip -> tz-61-v2-round-trip
branch 'tz-61-v2-round-trip' set up to track 'origin/tz-61-v2-round-trip'.
push exit=0
Sun Dec 13 01:28:06 PM UTC 2026
a6f5099525d2e2a7d113b3585581c0731440db49	refs/heads/tz-61-v2-round-trip
```

```text
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/69
exit=0
```

### 2.2 The self-test from the worktree (§3.2, V7) — `logs/32-selftest.log` — 8 lines, 834 bytes, SHA-256 `9ae0ce5b95ff54f5285f1d63e76a981f8899476a00ab27e93d7c068a0e3bca4a`

```text
[2026-12-13T13:28:34Z] TZ-61 tz61-v2-round-trip.py selftest , python 3.12.3
[2026-12-13T13:28:34Z] R copied ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:28:34Z] R copied 87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:28:34Z] R held   ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:28:34Z] R held   87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:28:34Z] SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0
[2026-12-13T13:28:34Z] PEAK 45813760 bytes; refused by the hook 0; exit 0
exit=0
```

### 2.3 The directories beside this session (§3.3, V8) — `logs/33-scratch.log` — 21 lines, 2036 bytes, SHA-256 `e588c498491d1af45f83134c4284a8dcaf5dde23f8190624f50598c8460ce113`; `logs/33-reclaim-scratch.log` — 26 lines, 3458 bytes, SHA-256 `ddda0f1491c4fd59ecd1a93a32c2baf84f8f47a2acaddd636d4049f6db71e3dd`

```text
[2026-12-13T13:28:34Z] TZ-61 tz61-v2-round-trip.py scratch /tmp/claude-0/-root-btc-5m-twap/f4387f45..., python 3.12.3
[2026-12-13T13:28:34Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-13T13:28:34Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-13T13:28:34Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-13T13:28:34Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-13T13:28:34Z] running 1870263 started 2026-12-13T13:26:53Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-13T13:28:34Z] 093ab08f-dd52-5c7a-90f0-106082dc85cb born 2026-12-09T21:23:13Z: earlier
[2026-12-13T13:28:34Z] 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6 born 2026-12-05T16:59:21Z: earlier
[2026-12-13T13:28:34Z] 2629deb8-ece9-5c0d-9c07-8742c32c72e5 born 2026-12-10T13:35:05Z: earlier
[2026-12-13T13:28:34Z] 2b1584bc-1926-481d-94bc-a28be86e6daf born 2026-12-10T13:35:04Z: earlier
[2026-12-13T13:28:34Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-13T13:28:34Z] 3fa4bd4d-809a-48be-aeb3-a51dfcbe715a born 2026-12-10T13:33:15Z: earlier
[2026-12-13T13:28:34Z] 9deee37b-8cd7-4e0a-932b-411e6965c99a born 2026-12-13T13:26:53Z: live, process [1870263]
[2026-12-13T13:28:34Z] a3fb3c5a-7463-458f-9af1-58a2830a870e born 2026-12-09T21:23:12Z: earlier
[2026-12-13T13:28:34Z] b28a6a56-8503-4d75-b30a-269a9e49d235 born 2026-12-10T13:35:48Z: earlier
[2026-12-13T13:28:34Z] c561adbf-57c7-4438-8705-1efbc4db15e8 born 2026-12-05T16:59:21Z: earlier
[2026-12-13T13:28:34Z] c624a612-2889-5db2-bc36-9151e5d074d6 born 2026-12-07T20:45:18Z: earlier
[2026-12-13T13:28:34Z] e414329d-567a-58fc-b753-1b8f89835e91 born 2026-12-10T13:35:48Z: earlier
[2026-12-13T13:28:34Z] f4e30cc0-e137-4fae-a33a-e7a247db9fc0 born 2026-12-07T20:45:17Z: earlier
[2026-12-13T13:28:34Z] PEAK 27992064 bytes; refused by the hook 0; exit 0
exit=0
```

`scratch` named eleven directories earlier and two live, besides this session's own. B-RECLAIM-SCRATCH was run by the Executor for the eleven earlier ones:

```text
Sun Dec 13 01:28:48 PM UTC 2026
[2026-12-13T13:28:48Z] TZ-61 tz61-v2-round-trip.py reclaim /tmp/claude-0/-root-btc-5m-twap/093ab08f... /tmp/claude-0/-root-btc-5m-twap/1025d5b9... /tmp/claude-0/-root-btc-5m-twap/2629deb8... /tmp/claude-0/-root-btc-5m-twap/2b1584bc... /tmp/claude-0/-root-btc-5m-twap/3fa4bd4d... /tmp/claude-0/-root-btc-5m-twap/a3fb3c5a... /tmp/claude-0/-root-btc-5m-twap/b28a6a56... /tmp/claude-0/-root-btc-5m-twap/c561adbf... /tmp/claude-0/-root-btc-5m-twap/c624a612... /tmp/claude-0/-root-btc-5m-twap/e414329d... /tmp/claude-0/-root-btc-5m-twap/f4e30cc0..., python 3.12.3
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/093ab08f-dd52-5c7a-90f0-106082dc85cb, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/1025d5b9-77f5-5daa-a28e-3c219fd1f5d6, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/2629deb8-ece9-5c0d-9c07-8742c32c72e5, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/2b1584bc-1926-481d-94bc-a28be86e6daf, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/3fa4bd4d-809a-48be-aeb3-a51dfcbe715a, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/a3fb3c5a-7463-458f-9af1-58a2830a870e, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/b28a6a56-8503-4d75-b30a-269a9e49d235, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/c561adbf-57c7-4438-8705-1efbc4db15e8, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/c624a612-2889-5db2-bc36-9151e5d074d6, an earlier session's directory of 6 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/e414329d-567a-58fc-b753-1b8f89835e91, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/f4e30cc0-e137-4fae-a33a-e7a247db9fc0, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-13T13:28:49Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3573 -> 3573 files
[2026-12-13T13:28:49Z] PEAK 28401664 bytes; refused by the hook 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/093ab08f-dd52-5c7a-90f0-106082dc85cb exit=1
/tmp/claude-0/-root-btc-5m-twap/1025d5b9-77f5-5daa-a28e-3c219fd1f5d6 exit=1
/tmp/claude-0/-root-btc-5m-twap/2629deb8-ece9-5c0d-9c07-8742c32c72e5 exit=1
/tmp/claude-0/-root-btc-5m-twap/2b1584bc-1926-481d-94bc-a28be86e6daf exit=1
/tmp/claude-0/-root-btc-5m-twap/3fa4bd4d-809a-48be-aeb3-a51dfcbe715a exit=1
/tmp/claude-0/-root-btc-5m-twap/a3fb3c5a-7463-458f-9af1-58a2830a870e exit=1
/tmp/claude-0/-root-btc-5m-twap/b28a6a56-8503-4d75-b30a-269a9e49d235 exit=1
/tmp/claude-0/-root-btc-5m-twap/c561adbf-57c7-4438-8705-1efbc4db15e8 exit=1
/tmp/claude-0/-root-btc-5m-twap/c624a612-2889-5db2-bc36-9151e5d074d6 exit=1
/tmp/claude-0/-root-btc-5m-twap/e414329d-567a-58fc-b753-1b8f89835e91 exit=1
/tmp/claude-0/-root-btc-5m-twap/f4e30cc0-e137-4fae-a33a-e7a247db9fc0 exit=1
```

### 2.4 B-LIVE — the live self-test (V9) — `logs/34-live.log` — 8 lines, 859 bytes, SHA-256 `d10c1e26da4a45ca89e317c793d0bee297efc43706fb2de4a2cc2935cbde52dd`

B-LIVE was run by the Executor as a background command of the session, starting 13:28:54 UTC. That was outside every announced maintenance window, so it did not wait.

```text
Sun Dec 13 01:29:00 PM UTC 2026
[2026-12-13T13:29:01Z] TZ-61 tz61-v2-round-trip.py selftest , python 3.12.3
[2026-12-13T13:29:01Z] R copied ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:29:01Z] R copied 87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:29:01Z] R held   ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356 /root/tz61-work/selftest-tmp/store/tree--rec.json
[2026-12-13T13:29:01Z] R held   87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz61-work/selftest-tmp/store/tree--logs--a.log
[2026-12-13T13:29:01Z] SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0
[2026-12-13T13:29:01Z] PEAK 46432256 bytes; refused by the hook 0; exit 0
```

### 2.5 B-LIVE — `rt`, every line (V10) — `logs/35-rt.log` — 73 lines, 8299 bytes, SHA-256 `b325727cc9d507b62f2d0092fc7021baf34f7e8c1b14e5fbbd50d3e072e8c314`

```text
Sun Dec 13 01:29:01 PM UTC 2026
[2026-12-13T13:29:02Z] TZ-61 tz61-v2-round-trip.py rt , python 3.12.3
[2026-12-13T13:29:02Z] MemAvailable 1268502528 bytes, floor 274917678; available on / 16784658432 bytes, floor 2447483648
[2026-12-13T13:29:09Z] RT record /var/lib/l1-bot/tz61-rt.json: 7760 bytes, 0600, sha256 880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e
[2026-12-13T13:29:09Z] RT G-GEO {'reading': 'PASS', 'country': 'BG', 'status': 200}
[2026-12-13T13:29:09Z] RT READY pUSD on chain 47.738288, the CLOB's view 47.738288; allowances {'c': 'max', 'n': 'max', 'v': 'max'}; position approvals {'c': True, 'n': True, 'v': True}; open orders of the key 0
[2026-12-13T13:29:09Z] RT READY may buy on ['c', 'n', 'v']; may sell on ['c', 'n', 'v']
[2026-12-13T13:29:09Z] RT G-READY a Deposit Wallet signed for by the session key: PASS
[2026-12-13T13:29:09Z] RT G-READY not in closed-only mode: PASS
[2026-12-13T13:29:09Z] RT G-READY the V2 exchange's pUSD allowance the maximum: PASS
[2026-12-13T13:29:09Z] RT G-READY the key authorized 7 days ahead at least: PASS
[2026-12-13T13:29:09Z] RT G-READY no open order of the wallet by the key: PASS
[2026-12-13T13:29:09Z] RT G-READY its pUSD on chain at least the largest order's reserve, 0.200000: PASS
[2026-12-13T13:29:09Z] RT SELECT listing {'path': '/markets/keyset?limit=100&closed=false&version=v2&end_date_min=2026-12-15T13%3A29%3A05Z&order=volumeNum&ascending=false', 'status': 200, 'bytes': 840089, 'sha256': '6627df9f795fbb0913d78afd40919a58374bd0402b87e07e2bb4cfca52597ec5', 'markets': 100}
[2026-12-13T13:29:09Z] RT SELECT {'i': 0, 'slug': 'will-bitcoin-dip-to-40k-in-december-2026', 'kind': 'v', 'why': 'ok', 'books': [{'outcome': 0, 'status': 200, 'bytes': 5920, 'verdict': 'ok'}]}
[2026-12-13T13:29:09Z] RT SELECT {'i': 1, 'slug': 'atp-iakuben-sarksia-2026-12-13', 'kind': None, 'why': "a game's market"}
[2026-12-13T13:29:09Z] RT SELECT {'i': 2, 'slug': 'will-bitcoin-dip-to-35k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 3, 'slug': 'kim-jong-un-visits-china-by-december-31-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 4, 'slug': 'will-bitcoin-reach-70k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 5, 'slug': 'will-bitcoin-reach-65k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 6, 'slug': 'will-bitcoin-dip-to-37pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 7, 'slug': 'will-bitcoin-reach-60k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 8, 'slug': 'atp-balshaw-baena-2026-12-13', 'kind': None, 'why': "a game's market"}
[2026-12-13T13:29:09Z] RT SELECT {'i': 9, 'slug': 'will-bitcoin-reach-52pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 10, 'slug': 'will-bitcoin-reach-67pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 11, 'slug': 'bkkls-kk13-okk-2026-12-12', 'kind': None, 'why': "a game's market"}
[2026-12-13T13:29:09Z] RT SELECT {'i': 12, 'slug': 'will-bitcoin-reach-62pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 13, 'slug': 'will-bitcoin-dip-to-32pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 14, 'slug': 'will-bitcoin-reach-55k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 15, 'slug': 'will-bitcoin-reach-57pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 16, 'slug': 'will-bitcoin-reach-75k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 17, 'slug': 'will-bitcoin-reach-72pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 18, 'slug': 'will-bitcoin-dip-to-45k-in-december-2026-from-december-6', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 19, 'slug': 'cloudflare-warning-revealed-as-an-elliptic-curve-weakness-by-march-31', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 20, 'slug': 'will-bitcoin-reach-77pt5k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 21, 'slug': 'will-bitcoin-reach-80k-in-december-2026', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 22, 'slug': 'crint-ind-lka-2026-12-13', 'kind': None, 'why': "a game's market"}
[2026-12-13T13:29:09Z] RT SELECT {'i': 23, 'slug': 'will-bitcoin-dip-to-42pt5k-in-december-2026-from-december-5', 'kind': 'v', 'why': 'its kind chosen already'}
[2026-12-13T13:29:09Z] RT SELECT {'i': 24, 'slug': 'will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026', 'kind': 'v-nr', 'why': 'ok', 'books': [{'outcome': 0, 'status': 200, 'bytes': 3131, 'verdict': 'ok'}]}
[2026-12-13T13:29:09Z] RT CHOSEN v {'slug': 'will-bitcoin-dip-to-40k-in-december-2026', 'id': '7494893', 'cid': '0x01b6d731...', 'toks': ['775364221243...', '775364221243...'], 'oi': 0, 'tick': 1, 'size': 500, 'end': '2027-01-01T05:00:00Z', 'neg_risk': False, 'i': 0}
[2026-12-13T13:29:09Z] RT CHOSEN v-nr {'slug': 'will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026', 'id': '7657980', 'cid': '0x02854b69...', 'toks': ['114013683176...', '114013683176...'], 'oi': 0, 'tick': 1, 'size': 500, 'end': '2026-12-26T04:59:00Z', 'neg_risk': True, 'i': 24}
[2026-12-13T13:29:09Z] RT SELECT books read {'v': 1, 'v-nr': 1}
[2026-12-13T13:29:09Z] RT G-RT v (will-bitcoin-dip-to-40k-in-december-2026): placements [(0, 'live', 240, None)]; seen in 2 reads {'price': True, 'size': True, 'side BUY': True, 'the token': True, 'nothing matched': True}; cancel {'canceled': True, 'not_canceled': 0, 'words': []}; gone in 1 reads; matched 0; balance 47.738288 -> 47.738288
[2026-12-13T13:29:09Z] RT G-RT v placed live: PASS
[2026-12-13T13:29:09Z] RT G-RT v seen in the wallet's open orders: PASS
[2026-12-13T13:29:09Z] RT G-RT v cancelled by its id: PASS
[2026-12-13T13:29:09Z] RT G-RT v seen gone from them: PASS
[2026-12-13T13:29:09Z] RT G-RT v no fill in its trades: PASS
[2026-12-13T13:29:09Z] RT G-RT v the wallet's pUSD on chain unchanged: PASS
[2026-12-13T13:29:09Z] RT V2 balance v: {'before': 0, 'after': 0}
[2026-12-13T13:29:09Z] RT G-RT v-nr (will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026): placements [(0, 'live', 230, None)]; seen in 1 reads {'price': True, 'size': True, 'side BUY': True, 'the token': True, 'nothing matched': True}; cancel {'canceled': True, 'not_canceled': 0, 'words': []}; gone in 1 reads; matched 0; balance 47.738288 -> 47.738288
[2026-12-13T13:29:09Z] RT G-RT v-nr placed live: PASS
[2026-12-13T13:29:09Z] RT G-RT v-nr seen in the wallet's open orders: PASS
[2026-12-13T13:29:09Z] RT G-RT v-nr cancelled by its id: PASS
[2026-12-13T13:29:09Z] RT G-RT v-nr seen gone from them: PASS
[2026-12-13T13:29:09Z] RT G-RT v-nr no fill in its trades: PASS
[2026-12-13T13:29:09Z] RT G-RT v-nr the wallet's pUSD on chain unchanged: PASS
[2026-12-13T13:29:09Z] RT V2 balance v-nr: {'before': 0, 'after': 0}
[2026-12-13T13:29:09Z] RT last_cancel_all {'canceled': 0, 'not_canceled': 0}
[2026-12-13T13:29:09Z] RT open_after 0
[2026-12-13T13:29:09Z] RT times {'select': '2026-12-13T13:29:05Z', 'v': '2026-12-13T13:29:06Z', 'v-nr': '2026-12-13T13:29:08Z'}
[2026-12-13T13:29:09Z] RT G-GEO: PASS
[2026-12-13T13:29:09Z] RT G-READY: PASS
[2026-12-13T13:29:09Z] RT G-SELECT: PASS
[2026-12-13T13:29:09Z] RT G-RT-V: PASS
[2026-12-13T13:29:09Z] RT G-RT-VNR: PASS
[2026-12-13T13:29:09Z] RT G-V2BAL: PASS
[2026-12-13T13:29:09Z] RT G-CLEAN: PASS
[2026-12-13T13:29:09Z] G-RT61 PASS; orders placed 2; at 2026-12-13T13:29:03Z to 2026-12-13T13:29:09Z
[2026-12-13T13:29:09Z] RT lookups 8, requests 15 (L1's counts)
[2026-12-13T13:29:09Z] PEAK 90124288 bytes; refused by the hook 0; exit 0
rt exit=0
scp exit=0
```

**Both orders were placed live on their first placement**, with no crossing: `v` in `240` ms, seen in 2 reads, gone in 1; `v-nr` in `230` ms, seen in 1 read, gone in 1. Neither venue reply carried words. **Each order (this run's own, §2 item 8) was a BUY of 5.00 shares at `0.001`.** L1's units are tick `1` and price in thousandths, size `500` in hundredths of a share. Its reserve is `reserve_of` = 1 × 500 × 10 = `5,000` six-decimal units, `0.005` pUSD, so `0.010` for both. That is below the TZ's bound of `0.20` per order.

### 2.6 The record, `/var/lib/l1-bot/tz61-rt.json`, quoted whole — `logs/35-tz61-rt.json` — 361 lines, 7760 bytes, SHA-256 `880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e`

This is the `scp` copy, byte for byte the live host's file. `rt` wrote it `0600` by exclusive create (`7,760` bytes):

```json
{
 "at": "2026-12-13T13:29:03Z",
 "at_end": "2026-12-13T13:29:09Z",
 "code_sha256": "cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f",
 "gates": {
  "G-CLEAN": true,
  "G-GEO": true,
  "G-READY": true,
  "G-RT-V": true,
  "G-RT-VNR": true,
  "G-SELECT": true,
  "G-V2BAL": true
 },
 "geo": {
  "country": "BG",
  "reading": "PASS",
  "status": 200
 },
 "l1_sha256": "98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214",
 "last_cancel_all": {
  "canceled": 0,
  "not_canceled": 0
 },
 "open_after": 0,
 "orders": 2,
 "pass": true,
 "ready": {
  "cash": 47738288,
  "checks": {
   "a Deposit Wallet signed for by the session key": true,
   "its pUSD on chain at least the largest order's reserve, 0.200000": true,
   "no open order of the wallet by the key": true,
   "not in closed-only mode": true,
   "the V2 exchange's pUSD allowance the maximum": true,
   "the key authorized 7 days ahead at least": true
  },
  "clob_cash": 47738288,
  "facts": "pUSD on chain 47.738288, the CLOB's view 47.738288; allowances {'c': 'max', 'n': 'max', 'v': 'max'}; position approvals {'c': True, 'n': True, 'v': True}; open orders of the key 0",
  "may buy on": [
   "c",
   "n",
   "v"
  ],
  "may sell on": [
   "c",
   "n",
   "v"
  ]
 },
 "rt": {
  "v": {
   "balance": {
    "after": 47738288,
    "before": 47738288
   },
   "cancel": {
    "canceled": true,
    "not_canceled": 0,
    "words": []
   },
   "checks": {
    "cancelled by its id": true,
    "no fill in its trades": true,
    "placed live": true,
    "seen gone from them": true,
    "seen in the wallet's open orders": true,
    "the wallet's pUSD on chain unchanged": true
   },
   "gone_reads": 1,
   "kind": "v",
   "market": "will-bitcoin-dip-to-40k-in-december-2026",
   "matched": 0,
   "pass": true,
   "placements": [
    {
     "ms": 240,
     "outcome": 0,
     "result": "live",
     "words": null
    }
   ],
   "seen": {
    "nothing matched": true,
    "price": true,
    "side BUY": true,
    "size": true,
    "the token": true
   },
   "seen_reads": 2
  },
  "v-nr": {
   "balance": {
    "after": 47738288,
    "before": 47738288
   },
   "cancel": {
    "canceled": true,
    "not_canceled": 0,
    "words": []
   },
   "checks": {
    "cancelled by its id": true,
    "no fill in its trades": true,
    "placed live": true,
    "seen gone from them": true,
    "seen in the wallet's open orders": true,
    "the wallet's pUSD on chain unchanged": true
   },
   "gone_reads": 1,
   "kind": "v-nr",
   "market": "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026",
   "matched": 0,
   "pass": true,
   "placements": [
    {
     "ms": 230,
     "outcome": 0,
     "result": "live",
     "words": null
    }
   ],
   "seen": {
    "nothing matched": true,
    "price": true,
    "side BUY": true,
    "size": true,
    "the token": true
   },
   "seen_reads": 1
  }
 },
 "select": {
  "books": {
   "v": 1,
   "v-nr": 1
  },
  "chosen": {
   "v": {
    "cid": "0x01b6d731...",
    "end": "2027-01-01T05:00:00Z",
    "i": 0,
    "id": "7494893",
    "neg_risk": false,
    "oi": 0,
    "size": 500,
    "slug": "will-bitcoin-dip-to-40k-in-december-2026",
    "tick": 1,
    "toks": [
     "775364221243...",
     "775364221243..."
    ]
   },
   "v-nr": {
    "cid": "0x02854b69...",
    "end": "2026-12-26T04:59:00Z",
    "i": 24,
    "id": "7657980",
    "neg_risk": true,
    "oi": 0,
    "size": 500,
    "slug": "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026",
    "tick": 1,
    "toks": [
     "114013683176...",
     "114013683176..."
    ]
   }
  },
  "considered": [
   {
    "books": [
     {
      "bytes": 5920,
      "outcome": 0,
      "status": 200,
      "verdict": "ok"
     }
    ],
    "i": 0,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-40k-in-december-2026",
    "why": "ok"
   },
   {
    "i": 1,
    "kind": null,
    "slug": "atp-iakuben-sarksia-2026-12-13",
    "why": "a game's market"
   },
   {
    "i": 2,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-35k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 3,
    "kind": "v",
    "slug": "kim-jong-un-visits-china-by-december-31-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 4,
    "kind": "v",
    "slug": "will-bitcoin-reach-70k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 5,
    "kind": "v",
    "slug": "will-bitcoin-reach-65k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 6,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-37pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 7,
    "kind": "v",
    "slug": "will-bitcoin-reach-60k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 8,
    "kind": null,
    "slug": "atp-balshaw-baena-2026-12-13",
    "why": "a game's market"
   },
   {
    "i": 9,
    "kind": "v",
    "slug": "will-bitcoin-reach-52pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 10,
    "kind": "v",
    "slug": "will-bitcoin-reach-67pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 11,
    "kind": null,
    "slug": "bkkls-kk13-okk-2026-12-12",
    "why": "a game's market"
   },
   {
    "i": 12,
    "kind": "v",
    "slug": "will-bitcoin-reach-62pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 13,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-32pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 14,
    "kind": "v",
    "slug": "will-bitcoin-reach-55k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 15,
    "kind": "v",
    "slug": "will-bitcoin-reach-57pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 16,
    "kind": "v",
    "slug": "will-bitcoin-reach-75k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 17,
    "kind": "v",
    "slug": "will-bitcoin-reach-72pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 18,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-45k-in-december-2026-from-december-6",
    "why": "its kind chosen already"
   },
   {
    "i": 19,
    "kind": "v",
    "slug": "cloudflare-warning-revealed-as-an-elliptic-curve-weakness-by-march-31",
    "why": "its kind chosen already"
   },
   {
    "i": 20,
    "kind": "v",
    "slug": "will-bitcoin-reach-77pt5k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 21,
    "kind": "v",
    "slug": "will-bitcoin-reach-80k-in-december-2026",
    "why": "its kind chosen already"
   },
   {
    "i": 22,
    "kind": null,
    "slug": "crint-ind-lka-2026-12-13",
    "why": "a game's market"
   },
   {
    "i": 23,
    "kind": "v",
    "slug": "will-bitcoin-dip-to-42pt5k-in-december-2026-from-december-5",
    "why": "its kind chosen already"
   },
   {
    "books": [
     {
      "bytes": 3131,
      "outcome": 0,
      "status": 200,
      "verdict": "ok"
     }
    ],
    "i": 24,
    "kind": "v-nr",
    "slug": "will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026",
    "why": "ok"
   }
  ],
  "listing": {
   "bytes": 840089,
   "markets": 100,
   "path": "/markets/keyset?limit=100&closed=false&version=v2&end_date_min=2026-12-15T13%3A29%3A05Z&order=volumeNum&ascending=false",
   "sha256": "6627df9f795fbb0913d78afd40919a58374bd0402b87e07e2bb4cfca52597ec5",
   "status": 200
  }
 },
 "times": {
  "select": "2026-12-13T13:29:05Z",
  "v": "2026-12-13T13:29:06Z",
  "v-nr": "2026-12-13T13:29:08Z"
 },
 "tz": "TZ-61",
 "v2_balance": {
  "v": {
   "after": 0,
   "before": 0
  },
  "v-nr": {
   "after": 0,
   "before": 0
  }
 }
}
```

### 2.7 `host after` (V11) — `logs/36-host-after.log` — 55 lines, 4498 bytes, SHA-256 `9eea9a9ccfc99f59fa0ba65f7606f036da9e4b0dee71cfa9af3968644ab31a77`

```text
Sun Dec 13 01:29:10 PM UTC 2026
[2026-12-13T13:29:11Z] TZ-61 tz61-v2-round-trip.py host after, python 3.12.3
[2026-12-13T13:29:11Z] LH1 the name's first label: PASS
[2026-12-13T13:29:11Z] LH2 Ubuntu 24.04: PASS
[2026-12-13T13:29:11Z] LH3 Python 3.12: PASS
[2026-12-13T13:29:11Z] LH4 no capture and no primary checkout: PASS
[2026-12-13T13:29:11Z] LH5 its pinned host key: PASS
[2026-12-13T13:29:11Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-13T13:29:11Z] PATH /etc/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:29:11Z] PATH /etc/l1-bot/session-key: file mode 0600 uid 0 bytes 67
[2026-12-13T13:29:11Z] PATH /etc/l1-bot/relayer-key: file mode 0600 uid 0 bytes 105
[2026-12-13T13:29:11Z] PATH /etc/l1-bot/telegram-token: file mode 0600 uid 0 bytes 47
[2026-12-13T13:29:11Z] PATH /etc/l1-bot/chat-id: file mode 0600 uid 0 bytes 10
[2026-12-13T13:29:11Z] PATH /var/lib/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:29:11Z] PATH /var/lib/l1-bot/account.json: file mode 0600 uid 0 bytes 310
[2026-12-13T13:29:11Z] PATH /var/lib/l1-bot/stop.json: file mode 0600 uid 0 bytes 194
[2026-12-13T13:29:11Z] PATH /var/lib/l1-bot/tz61-rt.json: file mode 0600 uid 0 bytes 7760
[2026-12-13T13:29:11Z] PATH /root/l1-env: dir mode 0755 uid 0 bytes 4096
[2026-12-13T13:29:11Z] PATH /root/l1-bot-svc: dir mode 0700 uid 0 bytes 4096
[2026-12-13T13:29:11Z] PATH /root/l1-bot-svc/l1-bot.py: file mode 0600 uid 0 bytes 188968
[2026-12-13T13:29:11Z] PATH /tmp/l1-bot-selftest: absent
[2026-12-13T13:29:11Z] PATH /root/tz61-work: dir mode 0755 uid 0 bytes 4096
[2026-12-13T13:29:11Z] L1's record: 11 names: ['account.json', 'journal', 'polls', 'prove-1.json', 'select', 'service.log', 'stop.json', 'stops', 'tz51-l1-account.py', 'tz61-rt.json', 'unit-state.json']
[2026-12-13T13:29:11Z] UNIT l1-bot.service exit 0: ActiveState=failed; ExecMainStatus=3; InactiveEnterTimestamp=Sun 2026-11-22 01:45:02 UTC; LoadState=loaded; MainPID=0; NRestarts=0; Result=exit-code; SubState=failed; UnitFileState=enabled
[2026-12-13T13:29:11Z] SSHD root's authorized keys: 1; the Executor's among them: True; any other, reported and not gated: []
[2026-12-13T13:29:11Z] CLIENT ['polymarket_client-0.20.0.dist-info']
[2026-12-13T13:29:11Z] HOST after: kernel 6.8.0-138-generic; MemTotal 1944465408 MemAvailable 1279488000 SwapTotal 1073737728 SwapFree 1073475584; / 20779339776 bytes, 16784633856 available
[2026-12-13T13:29:11Z] CLOCK exit 0: NTP=yes; NTPSynchronized=yes; TimeUSec=Sun 2026-12-13 13:29:11 UTC
[2026-12-13T13:29:11Z] HOST after PATH /etc/l1-bot: PASS
[2026-12-13T13:29:11Z] HOST after PATH /etc/l1-bot/session-key: PASS
[2026-12-13T13:29:11Z] HOST after PATH /etc/l1-bot/relayer-key: PASS
[2026-12-13T13:29:11Z] HOST after PATH /etc/l1-bot/telegram-token: PASS
[2026-12-13T13:29:11Z] HOST after PATH /etc/l1-bot/chat-id: PASS
[2026-12-13T13:29:11Z] HOST after PATH /var/lib/l1-bot: PASS
[2026-12-13T13:29:11Z] HOST after PATH /var/lib/l1-bot/account.json: PASS
[2026-12-13T13:29:11Z] HOST after PATH /var/lib/l1-bot/stop.json: PASS
[2026-12-13T13:29:11Z] HOST after PATH /var/lib/l1-bot/tz61-rt.json: PASS
[2026-12-13T13:29:11Z] HOST after PATH /root/l1-env: PASS
[2026-12-13T13:29:11Z] HOST after PATH /root/l1-bot-svc: PASS
[2026-12-13T13:29:11Z] HOST after PATH /root/l1-bot-svc/l1-bot.py: PASS
[2026-12-13T13:29:11Z] HOST after PATH /tmp/l1-bot-selftest: PASS
[2026-12-13T13:29:11Z] HOST after PATH /root/tz61-work: PASS
[2026-12-13T13:29:11Z] HOST after the unit installed, enabled and not running: PASS
[2026-12-13T13:29:11Z] HOST after the unit file the frozen row's: PASS
[2026-12-13T13:29:11Z] HOST after L1's code the frozen row's: PASS
[2026-12-13T13:29:11Z] HOST after the staged copy the frozen row's: PASS
[2026-12-13T13:29:11Z] HOST after the Executor's key among root's authorized keys: PASS
[2026-12-13T13:29:11Z] HOST after the sshd drop-in TZ-49's: PASS
[2026-12-13T13:29:11Z] HOST after the client polymarket-client 0.20.0 alone: PASS
[2026-12-13T13:29:11Z] HOST after MemAvailable at least 274917678: PASS
[2026-12-13T13:29:11Z] HOST after / available at least 2447483648: PASS
[2026-12-13T13:29:11Z] HOST after the clock NTP-synchronized: PASS
[2026-12-13T13:29:11Z] HOST after PASS: 24 of 24
[2026-12-13T13:29:11Z] PEAK 28475392 bytes; refused by the hook 0; exit 0
host after exit=0
```

`HOST after PASS: 24 of 24`. The record is now a file `0600` of `7,760` bytes. `stop.json` is still standing at `194` bytes. L1's unit is installed, enabled and not running (`MainPID=0`, `failed` since 2026-11-22 01:45:02 UTC, as L1 left it).

### 2.8 The closing reads (§3.5, V14) — `logs/37-host.log` — 71 lines, 1823 bytes, SHA-256 `8524644c9dbdf256311fd4378022d7f0bb148660de9003d081675a11fb0ff07a`; `logs/37-refs.log` — 384 lines, 28850 bytes, SHA-256 `02a5b4ffa37584f48d4edde9eb33d489c33e18111600cc8543bbcabd07b448a3`

```text
Sun Dec 13 01:29:33 PM UTC 2026
1797168573
1
MemTotal:         978640 kB
MemAvailable:     198308 kB
SwapTotal:       3174396 kB
SwapFree:        2343212 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8602320896
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=1301345
Result=success
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=0
Result=success
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Result=success
Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=1301335
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=1301593
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:28 UTC
disabled
exit=1
2062374244	/var/lib/btc-recorder
888730354	/root/btc-forensics
3573
1
live-host key exit=0
Pseudo-terminal will not be allocated because stdin is not a terminal.
user root
batchmode no
stricthostkeychecking ask
/root/btc-5m-twap       45a4623 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz61-work/wt      a6f5099 [tz-61-v2-round-trip]
/tmp/claude-0/-root-btc-5m-twap/f4387f45-38b0-57bf-bcba-974a57df2b15/scratchpad
total 28
drwx------  5 root root  4096 Dec 13 13:28 .
drwx------ 56 root root 12288 Dec 13 13:26 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 13 13:26 9deee37b-8cd7-4e0a-932b-411e6965c99a
drwx------  5 root root  4096 Dec 13 13:26 f4387f45-38b0-57bf-bcba-974a57df2b15
```

`MemAvailable` `198,308` kB = `203,067,392` bytes. `avail` is `8,602,320,896`, so **free space over the recorder's floor is `6,602,320,896` bytes** (it was `6,630,857,728` at §0.3). The five units are as at §0.3, with the same `MainPID`s. The forensic store still holds `3,573` files, because these reads ran before §9. The scratch directory now lists two live sessions' directories and this session's own.

`origin`'s refs: `383` lines (plus the `exit=0` line). By kind: `HEAD` 1, `refs/heads` 46, `refs/pull` 69, `refs/tags` 267. That is the 380 of §0.5 plus `refs/heads/tz-61-v2-round-trip` at `a6f5099…` and PR #69's two refs. Here is the file whole:

```text
45a462384e6ef15ed3223fd8c7369300b8338a75	HEAD
45a462384e6ef15ed3223fd8c7369300b8338a75	refs/heads/main
7f5ae3fe343e0e41f2b3d3d79ccda40e869e9da8	refs/heads/tz-23-maker-m0
6f045cffc3601b589d3b8b7a6a9af6f73991e18b	refs/heads/tz-24-nesting-b2
e8b46a85d61e1a17841962846f6d3012046c2d70	refs/heads/tz-26-nesting-b3-capture
bce5a85be7850a33f95192265b916cc9c5e0aaf1	refs/heads/tz-27-pairbook-archive
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/heads/tz-28-pairbook-archive-timer
f6425f713034724210dc120d2108bcfad63cadc6	refs/heads/tz-29-maker-m0-second-look
fcd9ca566e9b948f0426707e7c3b5684f7f03b04	refs/heads/tz-30-nesting-b3-measure
404288fb03ffd3619b2183f121d45688def8fba8	refs/heads/tz-31-who-earns
b601f756edea59adf536d7ef05226d6f06bcef13	refs/heads/tz-32-our-quoting
2dcd70e08b18b93c64bb67d9849ac1216ce40e41	refs/heads/tz-33-reward-book-capture
6a615257277d3c94dafd4d39783499560a344648	refs/heads/tz-34-rewardbook-archive-timer
6c74b62bfef7afad2c71c742411124387327a588	refs/heads/tz-35-advisor-bot
444628905625809f24dd1fa51159b4093b763789	refs/heads/tz-36-advisor-trust-block
6d70c6aaa5457365743d2fb80e13e0817af8d292	refs/heads/tz-37-capital-allocation
8f37199aa4f9e14cb08534b1be3b7c258af917c2	refs/heads/tz-38-adv3-pit-validation
fc687582ebc4064b7483e2ac5cb9ca5b1af9c9f5	refs/heads/tz-39-advisor-checks
433ce139eedc112862ecf678cda6eaa2577d73d3	refs/heads/tz-40-strong-every-rank
4e6db2d16dda3da14957120d636f537dfc0bcc87	refs/heads/tz-42-advisor-registry
ab0f3873a66eb302225c3849da362bfe301e93df	refs/heads/tz-43-l0-our-quote
ab0a8be170786ee9b4c9bfd18ed5a522db669932	refs/heads/tz-44-l0-inputs-release
01756f665893096ab38ae10dfbe58f074f8fb648	refs/heads/tz-45-l0-rule-w
c9d1071bb565b4cc1b22e5debb4ba4c6f87a9c5b	refs/heads/tz-46-capture-room
9515874e613de4987d490f8c4f5cd16fbca9b345	refs/heads/tz-49-live-host-ipv4-keys
0774d7eefec63d7037d7f18487f0ba46919f9a1b	refs/heads/tz-50-l1-account-round-trip
bfbb1041529f60045172dd95167d8096f6153fba	refs/heads/tz-51-l1-account-round-trip-rerun
1719ff46d22444aa7a4f05e7a735cfc4856240ab	refs/heads/tz-52-l1-round-trip
3a2e6f293b716fdcf12d4d7089461cdcdb179c17	refs/heads/tz-53-l1-unit
8a98166a486abf0be0abdcbed2c6065eb04d9808	refs/heads/tz-54-liq-guard
7a9593bf1e060ab95d128ae96ca527fcfd02285b	refs/heads/tz-55-liq-guard-v2
a8f6a8905a8d3a5c374ad33fc6ebad0d3cc56058	refs/heads/tz-56-k0-favourite
bf391748e2f975a579a4abf15b3bffc067799937	refs/heads/tz-56a-k0-favourite
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/heads/tz-57-k0-poly-second-look
8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250	refs/heads/tz-58-kalshi-host
9bfb511a53c7b38eb46da7c040f99935413b8724	refs/heads/tz-59b-k2-unit
595e35cb762e330b913dad7b03896cf7d17d47a0	refs/heads/tz-60-k0-poly-third-look
a6f5099525d2e2a7d113b3585581c0731440db49	refs/heads/tz-61-v2-round-trip
1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de	refs/heads/tz-62-km0-maker
3124d596f93f86baf1922ea791339fa1eedc234a	refs/heads/tz-63-km1-account
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7	refs/heads/tz-63a-k2-balance
b4617d7c735a0e9e13967be3fad06b145c530f44	refs/heads/tz-64-km1-unit
c7dab1efbb04b673d50f0959367b096b05a107f1	refs/heads/tz-66-liq-guard-v3
64eba926122cce1e098b955e6fa575a8b4a4cacc	refs/heads/tz-68-liq-guard-v3-clean
175d0fd4df7acbe66c03128a85c8e5fc7c6171d4	refs/heads/tz-69-liq-guard-v3-panel
3e7ac552077940b8b2cfdb01bd493955dd94d65b	refs/heads/tz-71a-km1-v2
4b6af670abfb9c33813f2bf474a9775f42a9b0e1	refs/heads/tz-72-km1-v3
d9e58e8febd8548221598eed137cf40d31496047	refs/pull/1/head
e45f38e89b5ee18e64a16a654b341d74fadcac26	refs/pull/10/head
d34606ee9a592e51293eaad0996c7cae3b84dfcd	refs/pull/11/head
274651805c765bb977c635d75fd1ebdb2c8f550a	refs/pull/12/head
6dc0e24ae1542f98789967bf48057268731a2030	refs/pull/13/head
7ef972397a12bce0cc76b1f58ceda3e5caa43cdc	refs/pull/14/head
ffef5cd822e2e47ce1edd8fff706471a441e9a5f	refs/pull/15/head
f7f171a2e1e8b4b3eafa810f5022f1ca1c5a65b1	refs/pull/16/head
8f1bc93e454275ddb3f0e060bed3bb9f2f9cf31b	refs/pull/17/head
8caa0b41d5cdf9e74e92b11d4317d59a2ee7b567	refs/pull/18/head
ca4bbc1dd583cbb62f3c0c985938d229b526ce7e	refs/pull/19/head
3895356aff853f2fcb1b030b1502acb95b16f0a5	refs/pull/2/head
5076b4305c7800fc7eed0cd3fe05d9577d1b6cf7	refs/pull/20/head
0956da12bd26decbef0fd643b6f223102c7788ba	refs/pull/21/head
e3975b5da44c5328adf3bf3914634cd878842c73	refs/pull/22/head
7f5ae3fe343e0e41f2b3d3d79ccda40e869e9da8	refs/pull/23/head
6f045cffc3601b589d3b8b7a6a9af6f73991e18b	refs/pull/24/head
e8b46a85d61e1a17841962846f6d3012046c2d70	refs/pull/25/head
bce5a85be7850a33f95192265b916cc9c5e0aaf1	refs/pull/26/head
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/pull/27/head
f6425f713034724210dc120d2108bcfad63cadc6	refs/pull/28/head
fcd9ca566e9b948f0426707e7c3b5684f7f03b04	refs/pull/29/head
ee2f6327390ef4d0c6169d1fba1a2ed4ae936dc3	refs/pull/3/head
404288fb03ffd3619b2183f121d45688def8fba8	refs/pull/30/head
b601f756edea59adf536d7ef05226d6f06bcef13	refs/pull/31/head
2dcd70e08b18b93c64bb67d9849ac1216ce40e41	refs/pull/32/head
6a615257277d3c94dafd4d39783499560a344648	refs/pull/34/head
6c74b62bfef7afad2c71c742411124387327a588	refs/pull/35/head
444628905625809f24dd1fa51159b4093b763789	refs/pull/36/head
6d70c6aaa5457365743d2fb80e13e0817af8d292	refs/pull/37/head
8f37199aa4f9e14cb08534b1be3b7c258af917c2	refs/pull/38/head
fc687582ebc4064b7483e2ac5cb9ca5b1af9c9f5	refs/pull/39/head
0e13a5c76dfa2469ff25b3b0dd282872decf6f25	refs/pull/4/head
433ce139eedc112862ecf678cda6eaa2577d73d3	refs/pull/40/head
4e6db2d16dda3da14957120d636f537dfc0bcc87	refs/pull/41/head
cca11090695ae824c94a6f097959d93355ce3986	refs/pull/42/head
ab0f3873a66eb302225c3849da362bfe301e93df	refs/pull/43/head
ab0a8be170786ee9b4c9bfd18ed5a522db669932	refs/pull/44/head
01756f665893096ab38ae10dfbe58f074f8fb648	refs/pull/45/head
c9d1071bb565b4cc1b22e5debb4ba4c6f87a9c5b	refs/pull/46/head
9515874e613de4987d490f8c4f5cd16fbca9b345	refs/pull/47/head
0774d7eefec63d7037d7f18487f0ba46919f9a1b	refs/pull/48/head
bfbb1041529f60045172dd95167d8096f6153fba	refs/pull/49/head
4216c04673ced76b5b2ac60ef57c9abedc46f9b9	refs/pull/5/head
1719ff46d22444aa7a4f05e7a735cfc4856240ab	refs/pull/50/head
3a2e6f293b716fdcf12d4d7089461cdcdb179c17	refs/pull/51/head
8a98166a486abf0be0abdcbed2c6065eb04d9808	refs/pull/52/head
7a9593bf1e060ab95d128ae96ca527fcfd02285b	refs/pull/53/head
a8f6a8905a8d3a5c374ad33fc6ebad0d3cc56058	refs/pull/54/head
bf391748e2f975a579a4abf15b3bffc067799937	refs/pull/55/head
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/pull/56/head
8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250	refs/pull/57/head
9bfb511a53c7b38eb46da7c040f99935413b8724	refs/pull/58/head
1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de	refs/pull/59/head
5ed667afd1b53f036b9f938fcce13c0d709cd77f	refs/pull/6/head
3124d596f93f86baf1922ea791339fa1eedc234a	refs/pull/60/head
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7	refs/pull/61/head
c7dab1efbb04b673d50f0959367b096b05a107f1	refs/pull/62/head
64eba926122cce1e098b955e6fa575a8b4a4cacc	refs/pull/63/head
175d0fd4df7acbe66c03128a85c8e5fc7c6171d4	refs/pull/64/head
b4617d7c735a0e9e13967be3fad06b145c530f44	refs/pull/65/head
3e7ac552077940b8b2cfdb01bd493955dd94d65b	refs/pull/66/head
4b6af670abfb9c33813f2bf474a9775f42a9b0e1	refs/pull/67/head
595e35cb762e330b913dad7b03896cf7d17d47a0	refs/pull/68/head
a6f5099525d2e2a7d113b3585581c0731440db49	refs/pull/69/head
24e1eaa31ac08c7a25a4d000079d887f1e588b56	refs/pull/69/merge
c44af687203d14d5d485d4297c04cfb827096af9	refs/pull/7/head
26bbb61aed774a88355dd5204d8b69fda9135a68	refs/pull/8/head
e2625ea2b5473c311d59a48f32540ce39d58e591	refs/pull/9/head
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1791731892
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1791774020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1791860420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1791946820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792033220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792045110
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792119620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792206020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792226137
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792292420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792378820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792446859
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792465220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792495417
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792551620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792618744
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792638020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792650248
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792724420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792810820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792850109
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792897220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792908757
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792930875
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1792983620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793070020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793082340
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793156420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793169873
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793187616
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793242820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793260762
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793356734
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793415620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793502020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793588420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793674820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793761220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793774618
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793847620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793861040
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793934020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793968389
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1793990589
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794020420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794106820
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794193220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794279620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794366020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794452420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794521401
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794625220
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794637296
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794711620
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794744627
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794785386
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794798020
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794884420
d8194fd5b6374140b0052a0aa7b0c10fe7ee6ac3	refs/tags/pairbook-streams-1794925184
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793263627
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793286490
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793306720
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793321975
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793323820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793357934
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793410220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793496620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793583020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793669420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793755820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793775818
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793842220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793862240
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793928620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1793991789
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794015020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794101420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794187820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794274220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794360620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794447020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794522601
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794533420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794619820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794638496
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794706220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794745827
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794786586
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794792620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794879020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794928547
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794933020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794943820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794954620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794965420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794976220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794987020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1794997820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795008620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795019420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795030220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795041020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795051820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795062620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795073420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795084220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795095020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795105820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795116620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795127420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795138220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795149020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795159820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795170620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795181420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795192220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795203020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795213820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795224620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795235420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795246220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795257020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795267820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795278620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795289420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795300220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795311020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795321820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795332620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795343420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795354220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795365020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795375820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795386620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795397420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795408220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795419020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795429820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795440620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795451420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795462220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795473020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795483820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795494620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795505420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795516220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795527020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795537820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795548620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795559420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795570220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795581020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795591820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795602620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795613420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795624220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795635020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795645820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795656620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795667420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795678220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795689020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795699820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795710620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795721420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795732220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795743020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795753820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795764620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795775420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795786220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795797020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795807820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795818620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795829420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795840220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795851020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795861820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795872620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795883420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795894220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795905020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795915820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795926620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795937420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795948220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795959020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795969820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795980620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795991420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796002220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796013020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796023820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796034620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796045420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796056220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796067020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796077820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796088620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796099420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796110220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796121020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796131820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796142620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796153420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796164220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796175020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796185820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796196620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796207420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796218220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796229020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796239820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796250620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796261420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796272220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796283020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796293820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796304620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796315420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796326220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796337020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796347820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796358620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796369420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796380220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796391020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796401820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796412620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796423420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796434220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796445020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796455820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796466620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796477420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796488220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796499020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796509820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796520620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796531420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796542220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796553020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796563820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796574620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796585420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796596220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796607020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796617820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796628620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796639420
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796650220
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796661020
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796671820
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796682620
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1796692600
d3251aa2bd312409f7b096bfd5968f3bedbd1be5	refs/tags/tz-01a-dataset
ea9290b92b9fa50c22d0560d5d01dfa392af44df	refs/tags/tz-01a-dataset^{}
e299d4e45f48b7efaa8cb18bd54b139fc0627630	refs/tags/tz-27-pairbook-streams
bce5a85be7850a33f95192265b916cc9c5e0aaf1	refs/tags/tz-27-pairbook-streams^{}
ab0a8be170786ee9b4c9bfd18ed5a522db669932	refs/tags/tz-44-l0-inputs
01756f665893096ab38ae10dfbe58f074f8fb648	refs/tags/tz-45-l0-rule-w-inputs
bf391748e2f975a579a4abf15b3bffc067799937	refs/tags/tz-56a-k0-inputs
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/tags/tz-57-k0-poly-inputs
595e35cb762e330b913dad7b03896cf7d17d47a0	refs/tags/tz-60-k0-poly-inputs
1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de	refs/tags/tz-62-km0-inputs
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7	refs/tags/tz-63a-k2-records
b4617d7c735a0e9e13967be3fad06b145c530f44	refs/tags/tz-64-k2-records
exit=0
```

### 2.9 G-COPY and G-PRINT (V12, V13) — `logs/37-print.log` — 3 lines, 260 bytes, SHA-256 `caf6502cbfe3c9f7234c7810f6a538d9f071ca0605e88a15608fe50389f3156c`

```text
880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e  logs/35-tz61-rt.json
[2026-12-13T13:29:09Z] RT record /var/lib/l1-bot/tz61-rt.json: 7760 bytes, 0600, sha256 880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e
G-PRINT grep exit=1
```

### 2.10 Memory, every mode (V15, recorded)

| host | mode | PEAK bytes |
|---|---|---|
| capture | `selftest` (§0.1, stage) | `46,206,976` |
| capture | `fingerprint` | `30,134,272` |
| capture | `number` | `27,725,824` |
| capture | `refs` | `28,250,112` |
| capture | `selftest` (§3.2, worktree) | `45,813,760` |
| capture | `scratch` | `27,992,064` |
| capture | `reclaim` (B-RECLAIM-SCRATCH) | `28,401,664` |
| capture | `reclaim` (B-RECLAIM-OWN) | `28,254,208` |
| live | `selftest` (B-LIVE-0) | `46,436,352` |
| live | `host before` | `28,475,392` |
| live | `selftest` (B-LIVE) | `46,432,256` |
| live | `rt` | `90,124,288` |
| live | `host after` | `28,475,392` |

Every capture-host peak is under `PEAK_BOUND` `50,000,000`.

### 2.11 Reclaim (§9, V16) — `logs/9-live-clean.log` — 4 lines, 96 bytes, SHA-256 `0bff7956bae304024af53f55b7128006f721d7d9b1e7641956c159b0dd2cb61f`

**B-LIVE-CLEAN**, run by the Executor:

```text
Sun Dec 13 01:29:48 PM UTC 2026
live tz61-work exit=1
l1-bot-selftest exit=1
record kept exit=0
```

**B-RECLAIM-OWN**, run by the Executor with `<S>` filled with this session's scratchpad. Here is `<S>/reclaim.log` whole, unfiltered (30 lines, 3866 bytes, SHA-256 `f97732bbf5c4ce57ab221f9855b166d57ae422280a9c61e13baad24ed44126a2`):

```text
Sun Dec 13 01:29:56 PM UTC 2026
[2026-12-13T13:29:56Z] TZ-61 tz61-v2-round-trip.py reclaim /root/tz61-work, python 3.12.3
[2026-12-13T13:29:56Z] reclaim: /root/tz61-work/wt skipped: no file but its HEAD's, and HEAD a6f5099525d2e2a7d113b3585581c0731440db49 is its upstream's
[2026-12-13T13:29:56Z] R copied 52794bd96b462603eb9d6eb6ddc726d262b438bb60f103836a3be167ddd197d3 /root/btc-forensics/tz61-work--logs--01-selftest.log
[2026-12-13T13:29:56Z] R copied d016163343ef88fb7354baa6e6707f066fe54954caccb2d2b56e1d1b5350ac93 /root/btc-forensics/tz61-work--logs--01-stage.log
[2026-12-13T13:29:56Z] R copied 6bef70a5594c84dbc9e5e59bb56d64b904a154ffbadf70310015743ce3a4db81 /root/btc-forensics/tz61-work--logs--02-fingerprint.log
[2026-12-13T13:29:56Z] R copied 2d9800546e6345ba2ea328e65091ee4ab96dafacbc9dd78691eb67c9995fe240 /root/btc-forensics/tz61-work--logs--03-host-gate.log
[2026-12-13T13:29:56Z] R copied 73a36ff959f836953aa3740a36b96fb8e3fa3f1bc325236a8d63995cd0603784 /root/btc-forensics/tz61-work--logs--05-number.log
[2026-12-13T13:29:56Z] R copied 9176498ac2ad2f4b0c497d970d74295f861c874042c55b70891da2433010ac20 /root/btc-forensics/tz61-work--logs--05-refs.log
[2026-12-13T13:29:56Z] R copied 0aca6e1933abdd87ef176c5bdbd5c11187b09f03130bc37ff66c554f0ec4b814 /root/btc-forensics/tz61-work--logs--06-live.log
[2026-12-13T13:29:56Z] R copied e78a960f14e3b1a08652d32685e31794d4ee2737d3ba393b94886ca452a454e4 /root/btc-forensics/tz61-work--logs--31-branch.log
[2026-12-13T13:29:56Z] R copied 808aa2a57c03d05124c1d8cc00ff1602c15b83d8e6b0877d87fe76b7dffd2a76 /root/btc-forensics/tz61-work--logs--31-pr.log
[2026-12-13T13:29:56Z] R copied 9ae0ce5b95ff54f5285f1d63e76a981f8899476a00ab27e93d7c068a0e3bca4a /root/btc-forensics/tz61-work--logs--32-selftest.log
[2026-12-13T13:29:56Z] R copied ddda0f1491c4fd59ecd1a93a32c2baf84f8f47a2acaddd636d4049f6db71e3dd /root/btc-forensics/tz61-work--logs--33-reclaim-scratch.log
[2026-12-13T13:29:56Z] R copied e588c498491d1af45f83134c4284a8dcaf5dde23f8190624f50598c8460ce113 /root/btc-forensics/tz61-work--logs--33-scratch.log
[2026-12-13T13:29:56Z] R copied d10c1e26da4a45ca89e317c793d0bee297efc43706fb2de4a2cc2935cbde52dd /root/btc-forensics/tz61-work--logs--34-live.log
[2026-12-13T13:29:56Z] R copied b325727cc9d507b62f2d0092fc7021baf34f7e8c1b14e5fbbd50d3e072e8c314 /root/btc-forensics/tz61-work--logs--35-rt.log
[2026-12-13T13:29:56Z] R copied 880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e /root/btc-forensics/tz61-work--logs--35-tz61-rt.json
[2026-12-13T13:29:56Z] R copied 9eea9a9ccfc99f59fa0ba65f7606f036da9e4b0dee71cfa9af3968644ab31a77 /root/btc-forensics/tz61-work--logs--36-host-after.log
[2026-12-13T13:29:56Z] R copied 8524644c9dbdf256311fd4378022d7f0bb148660de9003d081675a11fb0ff07a /root/btc-forensics/tz61-work--logs--37-host.log
[2026-12-13T13:29:56Z] R copied caf6502cbfe3c9f7234c7810f6a538d9f071ca0605e88a15608fe50389f3156c /root/btc-forensics/tz61-work--logs--37-print.log
[2026-12-13T13:29:56Z] R copied 02a5b4ffa37584f48d4edde9eb33d489c33e18111600cc8543bbcabd07b448a3 /root/btc-forensics/tz61-work--logs--37-refs.log
[2026-12-13T13:29:56Z] R copied 0bff7956bae304024af53f55b7128006f721d7d9b1e7641956c159b0dd2cb61f /root/btc-forensics/tz61-work--logs--9-live-clean.log
[2026-12-13T13:29:56Z] R copied 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 /root/btc-forensics/tz61-work--stage--engine--l1-bot.py
[2026-12-13T13:29:56Z] R copied cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f /root/btc-forensics/tz61-work--stage--research--tz61-v2-round-trip.py
[2026-12-13T13:29:56Z] RECLAIM PASS: 22 files considered, 22 copied, 0 already held; the forensic store 3573 -> 3595 files
[2026-12-13T13:29:56Z] PEAK 28254208 bytes; refused by the hook 0; exit 0
tz61-work exit=1
/root/btc-5m-twap       45a4623 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

Twenty-two files were copied into `/root/btc-forensics/` as `tz61-work--…`: the twenty logs (the record's copy among them) and the stage's two files. The forensic store went from `3,573` to `3,595` files. The worktree was skipped (no file but its `HEAD`'s, at its upstream's) and then removed. `tz61-work exit=1`. The worktree list now holds the primary checkout and `/root/btc-recorder-svc` alone. No file of this run is held by a Release.

## 3. Publication

- **Branch** `tz-61-v2-round-trip`, commit `a6f5099525d2e2a7d113b3585581c0731440db49`. One file is new: `research/tz61-v2-round-trip.py`, `1670 0` by `--numstat`, SHA-256 `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f`. Pushed at 13:28:06 UTC, before any run whose output a Validation row compares. `ls-remote` printed the same commit.
- **Pull request** #69, https://github.com/seahomebatumi-ai/btc-5m-twap/pull/69. It is open and not merged.
- **Release:** none. The TZ names none, and no file of this run is held by one.
- **This report** is the one path pushed to `main`.

## 4. Gate

§4.3's table is filled from the record (`logs/35-tz61-rt.json`, `880b9846…`). Each gate is a boolean, so there is no number to three decimals.

| gate | PASS when (TZ §4.3) | reading | verdict |
|---|---|---|---|
| **G-GEO** | the venue reads the live host's address not blocked | `reading` `PASS`, country `BG`, status `200` | **PASS** |
| **G-READY** | `6 of 6` (`ready61`) | Deposit Wallet signed for by the key; not closed-only; V2 allowance `max`; key authorized ≥ 7 days; open orders `0`; pUSD on chain `47.738288` ≥ `0.200000` — 6 of 6 | **PASS** |
| **G-SELECT** | a `v` market chosen by §1.4's rule | `v`: `will-bitcoin-dip-to-40k-in-december-2026` (listing index 0, gamma id `7494893`, cid `0x01b6d731...`); its first book qualified | **PASS** |
| **G-RT-V** | L1's six checks on the `v` order | placed live; seen in the open orders (price, size, side BUY, token, nothing matched); cancelled by its id; seen gone; no fill; pUSD `47.738288` → `47.738288` — 6 of 6 | **PASS** |
| **G-RT-VNR** | the same six on the `v-nr` order, or not read | `v-nr`: `will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026` (index 24, gamma id `7657980`, cid `0x02854b69...`) — 6 of 6 | **PASS** |
| **G-V2BAL** | `CONDITIONAL-V2` balance read before and after for each order, as an integer, equal | `v` `0` → `0`; `v-nr` `0` → `0` | **PASS** |
| **G-CLEAN** | open orders by the key `0` after the last `cancel_all` | `last_cancel_all` `canceled 0`; `open_after` `0` | **PASS** |
| **G-RT61** | all of the above PASS, G-RT-VNR PASS or not read | `G-RT61 PASS; orders placed 2`, `rt exit=0` | **PASS** |

Before the work (§4.1): `FINGERPRINT PASS`; H1 to H5, memory and disk; `NUMBER PASS - 2 of 2`, the branch absent; G-LIVE-STAGE and `HOST before PASS: 24 of 24`. Self-tests (§4.2) were `65 of 65` four times, twice on each host. After (§4.4): `HOST after PASS: 24 of 24`; **G-COPY PASS**, the copy `880b9846…` equal to the `RT record` line; **G-PRINT PASS**, `G-PRINT grep exit=1`.

**§1.7's outcome: G-RT61 PASS.** The V2 path is proved through L1's code, and PM0's exploration is next (map §9 O4, step 3). A Polymarket unit may trade `v` and `v-nr` (G-RT-VNR read PASS) once its own prove repeats the round trip. **For PM0's exclusion by name (§1.6),** the chosen markets are `will-bitcoin-dip-to-40k-in-december-2026` (`v`) and `will-santa-deliver-between-8200000000-and-8300000000-gifts-for-christmas-2026` (`v-nr`).

## 5. Validation

| V | what | read | asserted |
|---|---|---|---|
| V1 | §0.1's script | two lines, each path, lines, bytes and SHA-256 as §0.1's table, `exit=0` | asserted, PASS |
| V2 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-12-08-b; anchors 6 of 6, 4 re-derived; rows 94: frozen 91 of 91 equal, tracked 2, reported 1` | asserted, PASS |
| V3 | §0.3 | H1 to H5, memory `210,399,232` ≥ `119,900,000`, disk `8,630,857,728` ≥ `4,461,691,000`; over the floor `6,630,857,728` | asserted, PASS |
| V4 | `I0 number`, `I0 refs` | `NUMBER PASS - 2 of 2`; `REFS 380 lines; refs/heads/tz-61-v2-round-trip absent` | asserted, PASS |
| V5 | B-LIVE-0 | `live tz61-work before exit=1`; both hashes; `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`; LH1 to LH5; `HOST before PASS: 24 of 24`; `B-LIVE-0 exit=0` | asserted, PASS |
| V6 | §3.1 | one file on the branch, `--numstat` `1670 0` (the TZ's §3.1 and V6 text say `1505`; see §6 item 1); PR #69 opened | asserted, PASS on the file's own line count |
| V7 | `I0 selftest`, `I selftest` | `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0`, both | asserted, PASS |
| V8 | `I scratch`, B-RECLAIM-SCRATCH | 11 earlier and 2 live named; `RECLAIM PASS: 0 files considered`; each of the 11 `exit=1` | asserted, PASS |
| V9 | B-LIVE: the live self-test | `SELFTEST PASS: 65 checks, 65 passed; refused by the hook: 0` | asserted, PASS |
| V10 | B-LIVE: `rt` | G-GEO, G-READY `6 of 6`, G-SELECT, G-RT-V, G-RT-VNR, G-V2BAL, G-CLEAN, `G-RT61 PASS`, `rt exit=0`, `scp exit=0` | read, PASS |
| V11 | B-LIVE: `host after` | `HOST after PASS: 24 of 24`, `host after exit=0` | asserted, PASS |
| V12 | G-COPY | `880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e` both | asserted, PASS |
| V13 | G-PRINT | `G-PRINT grep exit=1` | asserted, PASS |
| V14 | §3.5 | §0.3's reads again; `origin`'s refs, 383, the branch among them | recorded |
| V15 | every mode's `PEAK` | capture host `27,725,824` to `46,206,976`, all < `50,000,000`; `rt` `90,124,288` | recorded |
| V16 | §9 | `live tz61-work exit=1`, `record kept exit=0`; `RECLAIM PASS: 22 files considered, 22 copied`; `tz61-work exit=1`; worktrees: the primary checkout and `/root/btc-recorder-svc` | asserted, PASS |

## 6. What could not be implemented as written

1. **§3.1 and V6 expect `--numstat` `1505 0`; it printed `1670 0`.** The instrument is 1,670 lines at its asserted SHA-256 `cf2fb258…`, which is the line count §0.1's table, §5 and C2/C9 all give (C2: "V6's `1670`, `0` — the file's line count"). So `1505` reads as a figure left over from an earlier draft of the TZ. V6 is taken as PASS on the file's own count. The bytes are the asserted ones, so nothing was changed.
2. **The branch commit has no `Co-Authored-By` trailer.** §3.1 dictates the message verbatim. The Executor's later `commit --amend` and force-push to add the trailer was refused by the session's permission classifier. The commit stands as §3.1 wrote it, at `a6f5099…`.
3. **The primary checkout was not exactly `bf9fe7a` plus one upload.** The header says the Boss uploads the map and this TZ in one upload onto `bf9fe7a`. `main` carried two commits on top of it: `0c42065` *Update SYSTEM-MAP.md* and `45a4623` *Add files via upload*. The fingerprint read revision `2026-12-08-b` with all 91 frozen rows equal, so nothing is blocked.
4. **§0.3 reads the recorder `active`** (`MainPID` 1301345 since 2026-12-09 06:35:24 UTC), as the advisor and the guard are. The TZ's prose says the recorder captures nothing since 2026-11-30. The row is printed with no threshold, and this TZ read nothing of its store but §0.3's counts.
5. **Order size.** The header's money bound is "at most 20 shares", `0.20` pUSD each. The orders placed were 5.00 shares at `0.001` (both chosen markets have tick `0.001`), so the reserve was `0.005` pUSD each. That is within the bound, and is recorded here because the record keeps them in L1's units (`tick 1`, `size 500`).
6. **B-RECLAIM-SCRATCH** kept nothing of the earlier directory `c624a612-…`, which held 6 files (243 bytes). The instrument's `reclaim` read it as an earlier session's directory and kept no file of it, as its rule is.
7. Every B-block (B-LIVE-0, B-RECLAIM-SCRATCH, B-LIVE, B-LIVE-CLEAN, B-RECLAIM-OWN) was run by the Executor and none was refused, so nothing was handed to the Boss.


**Files cited, by SHA-256** (forensic copies `/root/btc-forensics/tz61-work--logs--<name>`):

- `logs/01-stage.log` `d016163343ef88fb7354baa6e6707f066fe54954caccb2d2b56e1d1b5350ac93`

- `logs/01-selftest.log` `52794bd96b462603eb9d6eb6ddc726d262b438bb60f103836a3be167ddd197d3`

- `logs/02-fingerprint.log` `6bef70a5594c84dbc9e5e59bb56d64b904a154ffbadf70310015743ce3a4db81`

- `logs/03-host-gate.log` `2d9800546e6345ba2ea328e65091ee4ab96dafacbc9dd78691eb67c9995fe240`

- `logs/05-number.log` `73a36ff959f836953aa3740a36b96fb8e3fa3f1bc325236a8d63995cd0603784`

- `logs/05-refs.log` `9176498ac2ad2f4b0c497d970d74295f861c874042c55b70891da2433010ac20`

- `logs/06-live.log` `0aca6e1933abdd87ef176c5bdbd5c11187b09f03130bc37ff66c554f0ec4b814`

- `logs/31-branch.log` `e78a960f14e3b1a08652d32685e31794d4ee2737d3ba393b94886ca452a454e4`

- `logs/31-pr.log` `808aa2a57c03d05124c1d8cc00ff1602c15b83d8e6b0877d87fe76b7dffd2a76`

- `logs/32-selftest.log` `9ae0ce5b95ff54f5285f1d63e76a981f8899476a00ab27e93d7c068a0e3bca4a`

- `logs/33-scratch.log` `e588c498491d1af45f83134c4284a8dcaf5dde23f8190624f50598c8460ce113`

- `logs/33-reclaim-scratch.log` `ddda0f1491c4fd59ecd1a93a32c2baf84f8f47a2acaddd636d4049f6db71e3dd`

- `logs/34-live.log` `d10c1e26da4a45ca89e317c793d0bee297efc43706fb2de4a2cc2935cbde52dd`

- `logs/35-rt.log` `b325727cc9d507b62f2d0092fc7021baf34f7e8c1b14e5fbbd50d3e072e8c314`

- `logs/35-tz61-rt.json` `880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e`

- `logs/36-host-after.log` `9eea9a9ccfc99f59fa0ba65f7606f036da9e4b0dee71cfa9af3968644ab31a77`

- `logs/37-host.log` `8524644c9dbdf256311fd4378022d7f0bb148660de9003d081675a11fb0ff07a`

- `logs/37-refs.log` `02a5b4ffa37584f48d4edde9eb33d489c33e18111600cc8543bbcabd07b448a3`

- `logs/37-print.log` `caf6502cbfe3c9f7234c7810f6a538d9f071ca0605e88a15608fe50389f3156c`

- `logs/9-live-clean.log` `0bff7956bae304024af53f55b7128006f721d7d9b1e7641956c159b0dd2cb61f`

- `<S>/reclaim.log` `f97732bbf5c4ce57ab221f9855b166d57ae422280a9c61e13baad24ed44126a2`

- `stage/research/tz61-v2-round-trip.py` `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f`; `stage/engine/l1-bot.py` `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214`
