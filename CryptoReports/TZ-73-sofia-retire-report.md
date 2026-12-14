# TZ-73 report — the live host in Sofia retired: G-REVOKE PASS, retired

**TZ:** `CryptoTZ/TZ-73-sofia-retire.md`, 3,177 lines, 223,009 bytes, SHA-256
`c2f3c0207b3e22accb36a8b1c20dbeb2f558e744b4cca0cc9e547d9b7ed33be8`, on `main` at `98b2cfc`.
**Executed:** 2026-12-14, 08:42:30 to about 09:10 UTC, on the trigger `EXECUTE TZ-73` received at 08:42 UTC
(epoch `1797237753`, inside H6's band `1797237000` to `1797552000`). Two earlier triggers, 2026-12-13 22:01 UTC and
2026-12-14 06:00 UTC, came before H6's band and were not started; nothing was created by either.
**Model:** the TZ names Claude Opus 5.5; the session ran on it.

**For the Boss, in plain words:** the bot's session key is **revoked**. Your second signature (08:58 UTC) was accepted
by Polymarket's relayer, and the key itself is now refused by the venue (`403`, twice in a row). L1's records were
copied to the capture host and checked file by file, then **every file of L1 was removed from the Sofia host**, its
four credentials overwritten with zeros first. The Executor's key was taken from the Sofia host last, and the capture
host's access to it removed. **Your next action: none** — let the Sofia server's term lapse on 2026-12-18 (or cancel
it). No B-WITHDRAW is needed; the wallet's pUSD and positions were not touched.

**§1.7's row taken: G-REVOKE PASS — retired** (B-RETIRE, all of it).

---

## 0. Fingerprint

Map revision read: **`2026-12-13-c`**. Anchors read in map §0 and asserted by `fingerprint`: `A1` `229a944f2d51`,
`A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4`
`6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — `A2`, `A4`, `A5` and `A6` re-derived from their files.
`SYSTEM-MAP.md`: 1,278 lines, 425,193 bytes, SHA-256 `3688ad6362838b9b79ce3915fa820d41c528200b728e6caebc82b8c121408cd2`.

`I0 fingerprint` printed every row of map §0's table — lines, bytes and SHA-256 of each of the 95 rows, 92 `frozen`
asserted equal, 2 `tracked`, 1 `reported` — the map itself, and the nine literals:
**`FINGERPRINT PASS: revision 2026-12-13-c; anchors 6 of 6, 4 re-derived; rows 95: frozen 92 of 92 equal, tracked 2,
reported 1; literals 9 of 9 equal`**. The log, whole:

`02-fingerprint.log` — 111 lines, 18224 bytes, SHA-256 `15cc37dd4b2cfaf1dd40996eea32297dff1dfa2b0d754feb55f8cc75e2a9b210`

```text
[2026-12-14T08:43:06Z] TZ-73 tz73-sofia-retire.py fingerprint , python 3.12.3
[2026-12-14T08:43:06Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-14T08:43:06Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-14T08:43:06Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-14T08:43:06Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-14T08:43:06Z] BTC-EXECUTOR-INSTRUCTIONS.md                        235 lines    11255 bytes 6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617 frozen equal
[2026-12-14T08:43:06Z] research/twap-divergence.py                        1135 lines    50928 bytes 6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473 frozen equal
[2026-12-14T08:43:06Z] research/selftest-twap-divergence.py                376 lines    16736 bytes ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a frozen equal
[2026-12-14T08:43:06Z] research/tz02-distribution.py                       334 lines    14511 bytes f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4 tracked
[2026-12-14T08:43:06Z] research/pfair.py                                   441 lines    19357 bytes 729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68 frozen equal
[2026-12-14T08:43:06Z] research/selftest-pfair.py                          619 lines    32559 bytes b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa frozen equal
[2026-12-14T08:43:06Z] research/tz06-calibration.py                        577 lines    27138 bytes 715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f frozen equal
[2026-12-14T08:43:06Z] research/tz07a-variance-time.py                     623 lines    28414 bytes 513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771 frozen equal
[2026-12-14T08:43:06Z] research/tz07b-settlement-dispersion.py             515 lines    24926 bytes 424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc frozen equal
[2026-12-14T08:43:06Z] research/tz08a-out-of-sample.py                     745 lines    38822 bytes 37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c frozen equal
[2026-12-14T08:43:06Z] research/tz09-disk-inventory.py                     894 lines    41004 bytes b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6 frozen equal
[2026-12-14T08:43:06Z] research/tz10b-sigma-or-link.py                    1224 lines    61018 bytes 406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088 frozen equal
[2026-12-14T08:43:06Z] research/tz11a-student-link.py                     1231 lines    64732 bytes 0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839 frozen equal
[2026-12-14T08:43:06Z] research/tz12-sized-gate.py                        1157 lines    61637 bytes d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999 frozen equal
[2026-12-14T08:43:06Z] research/tz13-sized-gate-test3.py                  1074 lines    53901 bytes a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd frozen equal
[2026-12-14T08:43:06Z] research/tz14-quote-inventory.py                   2124 lines   109972 bytes 978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02 frozen equal
[2026-12-14T08:43:06Z] research/tz15-phase2-gate.py                       1517 lines    73799 bytes 66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3 frozen equal
[2026-12-14T08:43:06Z] research/tz16a-phase2-decisive-gate.py             2198 lines   111192 bytes 3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125 frozen equal
[2026-12-14T08:43:06Z] research/tz17-settlement-chain.py                  1102 lines    38622 bytes e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92 frozen equal
[2026-12-14T08:43:06Z] research/tz18a-chainbook-capture.py                1683 lines    69517 bytes e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae frozen equal
[2026-12-14T08:43:06Z] research/tz20-capture-under-systemd.py              771 lines    36528 bytes 104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7 frozen equal
[2026-12-14T08:43:06Z] research/tz21-recorder-memory.py                   1284 lines    59009 bytes d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f frozen equal
[2026-12-14T08:43:06Z] research/tz23-maker-m0.py                          1184 lines    54885 bytes 6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f frozen equal
[2026-12-14T08:43:06Z] research/tz24-nesting-b2.py                        1535 lines    76142 bytes 4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b frozen equal
[2026-12-14T08:43:06Z] research/tz26-nesting-b3-capture.py                2492 lines   118466 bytes caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec frozen equal
[2026-12-14T08:43:06Z] research/tz27-pairbook-archive.py                  2078 lines   106284 bytes 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 frozen equal
[2026-12-14T08:43:06Z] research/tz28-pairbook-archive-timer.py            1438 lines    74576 bytes 46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4 frozen equal
[2026-12-14T08:43:06Z] research/tz29-maker-m0-second-look.py              1225 lines    68959 bytes 18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905 frozen equal
[2026-12-14T08:43:06Z] research/tz30-nesting-b3-measure.py                2518 lines   131119 bytes 93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab frozen equal
[2026-12-14T08:43:06Z] research/tz31-who-earns.py                         1523 lines    84775 bytes 7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765 frozen equal
[2026-12-14T08:43:06Z] research/tz32-our-quoting.py                       2576 lines   138209 bytes 6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61 frozen equal
[2026-12-14T08:43:06Z] research/tz33-reward-book-capture.py               3542 lines   175160 bytes a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 frozen equal
[2026-12-14T08:43:06Z] research/tz34-rewardbook-archive-timer.py          1791 lines    99388 bytes 1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72 frozen equal
[2026-12-14T08:43:06Z] research/tz35-advisor-deploy.py                     802 lines    42049 bytes d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5 frozen equal
[2026-12-14T08:43:06Z] research/tz36-advisor-trust.py                      582 lines    32925 bytes a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5 frozen equal
[2026-12-14T08:43:06Z] research/tz37-capital-allocation.py                 808 lines    51269 bytes eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb frozen equal
[2026-12-14T08:43:06Z] research/tz38-adv3-pit-validation.py               1782 lines    90181 bytes 579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b frozen equal
[2026-12-14T08:43:06Z] research/tz39-advisor-checks.py                    1139 lines    73892 bytes 18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3 frozen equal
[2026-12-14T08:43:06Z] research/tz40-advisor-strong.py                    1436 lines    95474 bytes 4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b frozen equal
[2026-12-14T08:43:06Z] research/tz42-advisor-registry.py                  2088 lines   134077 bytes b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f frozen equal
[2026-12-14T08:43:06Z] research/tz43-l0-our-quote.py                      3056 lines   152905 bytes 48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf frozen equal
[2026-12-14T08:43:06Z] research/tz44-l0-inputs-release.py                 1616 lines    90703 bytes 0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190 frozen equal
[2026-12-14T08:43:06Z] research/tz45-l0-rule-w.py                         4299 lines   233655 bytes 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 frozen equal
[2026-12-14T08:43:06Z] research/tz46-capture-room.py                      1644 lines    88254 bytes 363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6 frozen equal
[2026-12-14T08:43:06Z] research/tz49-live-host.py                         2127 lines   113254 bytes efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b frozen equal
[2026-12-14T08:43:06Z] research/tz53-l1-account.py                        3324 lines   188378 bytes e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94 frozen equal
[2026-12-14T08:43:06Z] research/tz54-liq-guard.py                         3323 lines   188349 bytes fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf frozen equal
[2026-12-14T08:43:06Z] research/tz55-liq-guard-v2.py                      3323 lines   188383 bytes 1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35 frozen equal
[2026-12-14T08:43:06Z] research/tz66-liq-guard-v3.py                      3323 lines   188377 bytes 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 frozen equal
[2026-12-14T08:43:06Z] research/tz68-liq-guard-v3-clean.py                3323 lines   188399 bytes 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 frozen equal
[2026-12-14T08:43:06Z] research/tz69-liq-guard-v3-panel.py                3323 lines   188399 bytes 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab frozen equal
[2026-12-14T08:43:06Z] research/tz56-k0-favourite.py                      2269 lines   116543 bytes 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db frozen equal
[2026-12-14T08:43:06Z] research/tz57-k0-poly-second-look.py                751 lines    40826 bytes 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942 frozen equal
[2026-12-14T08:43:06Z] research/tz60-k0-poly-third-look.py                1242 lines    70681 bytes 0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf frozen equal
[2026-12-14T08:43:06Z] research/tz61-v2-round-trip.py                     1670 lines    91355 bytes cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f frozen equal
[2026-12-14T08:43:06Z] research/tz58-kalshi-host.py                       2359 lines   118906 bytes 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 frozen equal
[2026-12-14T08:43:06Z] research/tz59-k2-unit.py                            537 lines    25600 bytes e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 frozen equal
[2026-12-14T08:43:06Z] research/tz62-km0-maker.py                          895 lines    50054 bytes 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72 frozen equal
[2026-12-14T08:43:06Z] research/tz63a-k2-balance.py                        793 lines    40440 bytes 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 frozen equal
[2026-12-14T08:43:06Z] docs/l1-sign.html                                   218 lines    11846 bytes f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528 frozen equal
[2026-12-14T08:43:06Z] research/recorder/recorder.py                       651 lines    27821 bytes 0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7 frozen equal
[2026-12-14T08:43:06Z] research/recorder/config.py                         112 lines     4773 bytes 8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d frozen equal
[2026-12-14T08:43:06Z] research/recorder/manifest.py                       254 lines    10002 bytes 79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045 frozen equal
[2026-12-14T08:43:06Z] research/recorder/analyze.py                        813 lines    34705 bytes eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d frozen equal
[2026-12-14T08:43:06Z] research/recorder/probe.py                          227 lines     9324 bytes 50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2 frozen equal
[2026-12-14T08:43:06Z] research/recorder/selftest.py                       573 lines    30591 bytes c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-recorder.service                  23 lines      707 bytes 3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-chainbook.service                 22 lines      724 bytes a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-pairbook.service                  22 lines      761 bytes ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-pairbook-archive.service          17 lines      794 bytes 2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-pairbook-archive.timer            13 lines      417 bytes 07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-rewardbook.service                23 lines      817 bytes 7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-rewardbook-archive.service        17 lines      810 bytes a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/btc-rewardbook-archive.timer          12 lines      435 bytes 7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/adv3-bot.service                      27 lines      863 bytes 82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/l1-bot.service                        29 lines     1014 bytes a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 frozen equal
[2026-12-14T08:43:06Z] engine/l1-bot.py                                   3656 lines   188968 bytes 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/liq-guard.service                     30 lines     1086 bytes 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 frozen equal
[2026-12-14T08:43:06Z] guard/liq-guard.py                                 4693 lines   266328 bytes 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/k2-bot.service                        30 lines     1082 bytes d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 frozen equal
[2026-12-14T08:43:06Z] engine/k2-bot.py                                   3012 lines   160168 bytes bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 frozen equal
[2026-12-14T08:43:06Z] engine/km1-bot.py                                  3595 lines   210313 bytes 83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499 frozen equal
[2026-12-14T08:43:06Z] engine/kalshi-attest.py                             409 lines    18997 bytes 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 frozen equal
[2026-12-14T08:43:06Z] research/tz64-km1-unit.py                          1027 lines    57219 bytes eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0 frozen equal
[2026-12-14T08:43:06Z] research/tz71a-km1-v2.py                           1046 lines    58211 bytes eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110 frozen equal
[2026-12-14T08:43:06Z] research/tz72-km1-v3.py                            1063 lines    59536 bytes 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/km1-bot.service                       32 lines     1329 bytes 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/kalshi-attest.service                 24 lines     1069 bytes 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 frozen equal
[2026-12-14T08:43:06Z] deploy/systemd/kalshi-attest.timer                   14 lines      447 bytes 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 frozen equal
[2026-12-14T08:43:06Z] advisor/RULE-ADV-3.txt                               33 lines     3203 bytes ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169 frozen equal
[2026-12-14T08:43:06Z] advisor/adv3.py                                     895 lines    51834 bytes 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 frozen equal
[2026-12-14T08:43:06Z] advisor/adv3-bot.py                                2548 lines   157438 bytes c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11 frozen equal
[2026-12-14T08:43:06Z] advisor/selftest-adv3.py                            256 lines    19111 bytes 6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398 frozen equal
[2026-12-14T08:43:06Z] .gitignore                                            5 lines      252 bytes 9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b tracked
[2026-12-14T08:43:06Z] SYSTEM-MAP.md 1278 lines 425193 bytes sha256 3688ad6362838b9b79ce3915fa820d41c528200b728e6caebc82b8c121408cd2
[2026-12-14T08:43:06Z] LITERAL L1's code l1-bot.py: equal
[2026-12-14T08:43:06Z] LITERAL L1's code l1-bot.service: equal
[2026-12-14T08:43:06Z] LITERAL L1's code tz33-reward-book-capture.py: equal
[2026-12-14T08:43:06Z] LITERAL L1's code tz45-l0-rule-w.py: equal
[2026-12-14T08:43:06Z] LITERAL the unit file: equal
[2026-12-14T08:43:06Z] LITERAL the signing page: equal
[2026-12-14T08:43:06Z] LITERAL TZ-49's /etc/ssh/sshd_config.d/00-btc-5m-twap.conf: equal
[2026-12-14T08:43:06Z] LITERAL TZ-49's /etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf: equal
[2026-12-14T08:43:06Z] LITERAL TZ-49's /etc/sysctl.d/zz-btc-5m-twap-swap.conf: equal
[2026-12-14T08:43:06Z] FINGERPRINT PASS: revision 2026-12-13-c; anchors 6 of 6, 4 re-derived; rows 95: frozen 92 of 92 equal, tracked 2, reported 1; literals 9 of 9 equal
[2026-12-14T08:43:06Z] PEAK 31023104 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

## 1. Input

- The TZ, above; `SYSTEM-MAP.md` and the files of its §0 table, above.
- The instrument, extracted from Appendix A by §0.1's script, and TZ-51's instrument from
  `bfbb1041529f60045172dd95167d8096f6153fba:research/tz51-l1-account.py`, each at §0.1's table's hash:

`01-stage.log` — 2 lines, 256 bytes, SHA-256 `8c4ddf2648843cc541ce225107f17e6f7d915540439e64efd9308c32af56ee08`

```text
/root/tz73-work/stage/research/tz51-l1-account.py 3306 187351 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0
/root/tz73-work/stage/research/tz73-sofia-retire.py 2244 128089 9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a
```

- On the live host: L1's trees as `host before` and `inventory` read them (§2 below); B-REVOKE's own log, read by
  `revlog` masked.
- **Nothing was re-collected.** No capture was read but §0.3's counts. L1's record was copied and hashed byte for
  byte and never parsed or printed (§2 item 8).

## 2. Measurements

Each log whole, in the order the run wrote them, quoted from its forensic copy `/root/btc-forensics/tz73-work--logs--<name>`. Timestamps are UTC.

### 2.1 §0 — self-test, number, refs, the capture host's gate

`01-selftest.log` — 3 lines, 255 bytes, SHA-256 `79f324c447997df130403f13dbe450a38b394dc291f155bc769a1c63b5adc049`

```text
[2026-12-14T08:43:03Z] TZ-73 tz73-sofia-retire.py selftest , python 3.12.3
[2026-12-14T08:43:03Z] SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0
[2026-12-14T08:43:03Z] PEAK 45432832 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`05-number.log` — 4 lines, 401 bytes, SHA-256 `365bfb1799f0257b7e6608a32347271d43cbec2e57e17e42a4501788438c0511`

```text
[2026-12-14T08:43:06Z] TZ-73 tz73-sofia-retire.py number , python 3.12.3
[2026-12-14T08:43:06Z] origin/main 98b2cfc0521ff680b8a55d425608b0fb5102bd13: 169 paths under CryptoTZ/ and CryptoReports/; of the number TZ-73-: ['CryptoTZ/TZ-73-sofia-retire.md'] and []
[2026-12-14T08:43:06Z] NUMBER PASS - 2 of 2
[2026-12-14T08:43:06Z] PEAK 28917760 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`05-refs.log` — 23 lines, 1684 bytes, SHA-256 `9542c31f373df6aa53b25550aa3dbe09f47dd42a172586971e56e165fab0f6a0`

```text
[2026-12-14T08:43:06Z] TZ-73 tz73-sofia-retire.py refs , python 3.12.3
[2026-12-14T08:43:07Z] REF 98b2cfc0521ff680b8a55d425608b0fb5102bd13	HEAD
[2026-12-14T08:43:07Z] REF 98b2cfc0521ff680b8a55d425608b0fb5102bd13	refs/heads/main
[2026-12-14T08:43:07Z] REFS HEAD                                     1
[2026-12-14T08:43:07Z] REFS refs/heads/main                          1
[2026-12-14T08:43:07Z] REFS refs/heads/tz-*                          45
[2026-12-14T08:43:07Z] REFS refs/pull/*/head                         68
[2026-12-14T08:43:07Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-14T08:43:07Z] REFS refs/tags/rewardbook-streams-*           196
[2026-12-14T08:43:07Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-60-k0-poly-inputs           1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-14T08:43:07Z] REFS refs/tags/tz-64-k2-records               1
[2026-12-14T08:43:07Z] REFS 382 lines; refs/heads/tz-73-sofia-retire absent
[2026-12-14T08:43:07Z] PEAK 29048832 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`03-host-gate.log` — 80 lines, 2173 bytes, SHA-256 `4824035d01220e2731bcefa1a7c13bf2b4359966d14cebac1dc269fa9e9d1d26`

```text
Mon Dec 14 08:43:13 AM UTC 2026
1797237793
1
MemTotal:         978640 kB
MemAvailable:     204356 kB
SwapTotal:       3174396 kB
SwapFree:        2299852 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8591290368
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
2070404198	/var/lib/btc-recorder
889100173	/root/btc-forensics
3595
1
live-host key exit=0
Pseudo-terminal will not be allocated because stdin is not a terminal.
user root
batchmode no
identitiesonly yes
hostkeyalias live-host
identityfile /root/.ssh/live-host
1
1
tmux 3.4
btc-l1 socket exit=1
/root/btc-5m-twap       98b2cfc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/b650d309-7785-4977-9658-f57be0f54488/scratchpad
total 44
drwx------  9 root root  4096 Dec 14 08:42 .
drwx------ 56 root root 12288 Dec 13 22:01 ..
drwx------  5 root root  4096 Dec 13 22:01 23f9a8ae-09e5-5034-b8f3-232a7edd8356
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 13 22:01 6d79a1da-1495-4ff8-a161-a098afd66ddd
drwx------  3 root root  4096 Dec 13 13:26 9deee37b-8cd7-4e0a-932b-411e6965c99a
drwx------  4 root root  4096 Dec 14 06:00 a41d6013-df52-4e14-8a5d-75f4fd6661f1
drwx------  4 root root  4096 Dec 14 08:42 b650d309-7785-4977-9658-f57be0f54488
drwx------  5 root root  4096 Dec 13 13:26 f4387f45-38b0-57bf-bcba-974a57df2b15
```

H1 one path; H2 `/dev/vda2`, `31612203008`, `grep -c` `10`; H3 `3.12.3`; H4 `1`; H5 key `exit=0`, `user root`,
`hostkeyalias live-host`, `identitiesonly yes`, `identityfile /root/.ssh/live-host`, `^Host live-host$` `1`; H6
`1797237793`; H7 `tmux 3.4`; memory `204356 kB` = `209,260,544` bytes ≥ `119,900,000` at the first read; disk
`8,591,290,368` ≥ `4,461,691,000`. **Free space over the recorder's floor at §0.3: `6,591,290,368` bytes.** All nine PASS.

### 2.2 B-LIVE-0 — the live host's self-test and `host before`

`06-live.log` — 66 lines, 5542 bytes, SHA-256 `03dcb32003f016506e5feede3c03856f2192f7bf24b0d64912390b00ae1cad4a`

```text
Mon Dec 14 08:43:28 AM UTC 2026
[2026-12-14T08:43:29Z] TZ-73 tz73-sofia-retire.py selftest , python 3.12.3
[2026-12-14T08:43:29Z] SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0
[2026-12-14T08:43:29Z] PEAK 45805568 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
[2026-12-14T08:43:30Z] TZ-73 tz73-sofia-retire.py host before, python 3.12.3
[2026-12-14T08:43:30Z] LH1 the name's first label: PASS
[2026-12-14T08:43:30Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T08:43:30Z] LH3 Python 3.12: PASS
[2026-12-14T08:43:30Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T08:43:30Z] LH5 its pinned host key: PASS
[2026-12-14T08:43:30Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T08:43:30Z] PATH /etc/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-14T08:43:30Z] PATH /etc/l1-bot/session-key: file mode 0600 uid 0 bytes 67
[2026-12-14T08:43:30Z] PATH /etc/l1-bot/relayer-key: file mode 0600 uid 0 bytes 105
[2026-12-14T08:43:30Z] PATH /etc/l1-bot/telegram-token: file mode 0600 uid 0 bytes 47
[2026-12-14T08:43:30Z] PATH /etc/l1-bot/chat-id: file mode 0600 uid 0 bytes 10
[2026-12-14T08:43:30Z] PATH /var/lib/l1-bot: dir mode 0700 uid 0 bytes 4096
[2026-12-14T08:43:30Z] PATH /var/lib/l1-bot/account.json: file mode 0600 uid 0 bytes 310
[2026-12-14T08:43:30Z] PATH /var/lib/l1-bot/stop.json: file mode 0600 uid 0 bytes 194
[2026-12-14T08:43:30Z] PATH /var/lib/l1-bot/tz61-rt.json: file mode 0600 uid 0 bytes 7760
[2026-12-14T08:43:30Z] PATH /var/lib/l1-bot/tz51-l1-account.py: file mode 0600 uid 0 bytes 187351
[2026-12-14T08:43:30Z] PATH /root/l1-env: dir mode 0755 uid 0 bytes 4096
[2026-12-14T08:43:30Z] PATH /root/l1-bot-svc: dir mode 0700 uid 0 bytes 4096
[2026-12-14T08:43:30Z] PATH /root/l1-bot-svc/l1-bot.py: file mode 0600 uid 0 bytes 188968
[2026-12-14T08:43:30Z] PATH /tmp/l1-bot-selftest: absent
[2026-12-14T08:43:30Z] PATH /root/tz51-work: absent
[2026-12-14T08:43:30Z] PATH /tmp/tz73-selftest: absent
[2026-12-14T08:43:30Z] L1's record: 11 names: ['account.json', 'journal', 'polls', 'prove-1.json', 'select', 'service.log', 'stop.json', 'stops', 'tz51-l1-account.py', 'tz61-rt.json', 'unit-state.json']
[2026-12-14T08:43:30Z] TZ work trees under /root: []
[2026-12-14T08:43:30Z] UNIT l1-bot.service exit 0: ActiveState=failed; ExecMainStatus=3; LoadState=loaded; MainPID=0; NRestarts=0; Result=exit-code; SubState=failed; UnitFileState=enabled
[2026-12-14T08:43:30Z] L1's code: ['l1-bot.py 98851b3c0df4', 'l1-bot.service a6305d0e7a22', 'tz33-reward-book-capture.py a276bbb9cce7', 'tz45-l0-rule-w.py 4720e78573e5']
[2026-12-14T08:43:30Z] SSHD root's authorized keys: 1; the Executor's among them: True; any other, reported and not gated: []
[2026-12-14T08:43:30Z] DROPINS [('/etc/ssh/sshd_config.d/00-btc-5m-twap.conf', True), ('/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf', True), ('/etc/sysctl.d/zz-btc-5m-twap-swap.conf', True)]
[2026-12-14T08:43:30Z] CLIENT ['polymarket_client-0.20.0.dist-info']
[2026-12-14T08:43:30Z] HOST before: kernel 6.8.0-138-generic; MemTotal 1944465408 MemAvailable 1274306560 SwapTotal 1073737728 SwapFree 1073475584; / 20779339776 bytes, 16784642048 available
[2026-12-14T08:43:30Z] CLOCK exit 0: NTP=yes; NTPSynchronized=yes; TimeUSec=Mon 2026-12-14 08:43:30 UTC
[2026-12-14T08:43:30Z] HOST before PATH /etc/l1-bot: PASS
[2026-12-14T08:43:30Z] HOST before PATH /etc/l1-bot/session-key: PASS
[2026-12-14T08:43:30Z] HOST before PATH /etc/l1-bot/relayer-key: PASS
[2026-12-14T08:43:30Z] HOST before PATH /etc/l1-bot/telegram-token: PASS
[2026-12-14T08:43:30Z] HOST before PATH /etc/l1-bot/chat-id: PASS
[2026-12-14T08:43:30Z] HOST before PATH /var/lib/l1-bot: PASS
[2026-12-14T08:43:30Z] HOST before PATH /var/lib/l1-bot/account.json: PASS
[2026-12-14T08:43:30Z] HOST before PATH /var/lib/l1-bot/stop.json: PASS
[2026-12-14T08:43:30Z] HOST before PATH /var/lib/l1-bot/tz61-rt.json: PASS
[2026-12-14T08:43:30Z] HOST before PATH /var/lib/l1-bot/tz51-l1-account.py: PASS
[2026-12-14T08:43:30Z] HOST before PATH /root/l1-env: PASS
[2026-12-14T08:43:30Z] HOST before PATH /root/l1-bot-svc: PASS
[2026-12-14T08:43:30Z] HOST before PATH /root/l1-bot-svc/l1-bot.py: PASS
[2026-12-14T08:43:30Z] HOST before PATH /tmp/l1-bot-selftest: PASS
[2026-12-14T08:43:30Z] HOST before PATH /root/tz51-work: PASS
[2026-12-14T08:43:30Z] HOST before PATH /tmp/tz73-selftest: PASS
[2026-12-14T08:43:30Z] HOST before no work tree of a TZ under /root: PASS
[2026-12-14T08:43:30Z] HOST before the unit installed, enabled and not running: PASS
[2026-12-14T08:43:30Z] HOST before the unit file the frozen row's: PASS
[2026-12-14T08:43:30Z] HOST before L1's code the four frozen rows': PASS
[2026-12-14T08:43:30Z] HOST before TZ-51's instrument at its SHA-256: PASS
[2026-12-14T08:43:30Z] HOST before the Executor's key among root's authorized keys: PASS
[2026-12-14T08:43:30Z] HOST before TZ-49's three drop-ins at their bytes: PASS
[2026-12-14T08:43:30Z] HOST before the client polymarket-client 0.20.0 alone: PASS
[2026-12-14T08:43:30Z] HOST before MemAvailable at least 274917678: PASS
[2026-12-14T08:43:30Z] HOST before / available at least 2447483648: PASS
[2026-12-14T08:43:30Z] HOST before the clock NTP-synchronized: PASS
[2026-12-14T08:43:30Z] HOST before PASS: 27 of 27
[2026-12-14T08:43:30Z] PEAK 29421568 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
B-LIVE-0 exit=0
```

### 2.3 §3.1 to §3.3 — the branch, the self-test, the scratch directories

`31-branch.log` — 32 lines, 1588 bytes, SHA-256 `9037de13b9e9147c960036da84936a5bfbd1f6a82e04d267142a2a28ea21db16`

```text
Preparing worktree (new branch 'tz-73-sofia-retire')
branch 'tz-73-sofia-retire' set up to track 'origin/main'.
HEAD is now at 98b2cfc Add files via upload
9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a  /root/tz73-work/wt/research/tz73-sofia-retire.py
9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a  /root/tz73-work/stage/research/tz73-sofia-retire.py
[tz-73-sofia-retire b02ddc7] TZ-73: the live host in Sofia retired - research/tz73-sofia-retire.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 2244 insertions(+)
 create mode 100644 research/tz73-sofia-retire.py
2244	0	research/tz73-sofia-retire.py
remote: 
remote: Create a pull request for 'tz-73-sofia-retire' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-73-sofia-retire        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-73-sofia-retire -> tz-73-sofia-retire
branch 'tz-73-sofia-retire' set up to track 'origin/tz-73-sofia-retire'.
push exit=0
Mon Dec 14 08:43:39 AM UTC 2026
b02ddc740138d79dacc30885ce3d655c1005b024	refs/heads/tz-73-sofia-retire
```

`31-pr.log` — 1 lines, 56 bytes, SHA-256 `22ede5ca971e2d0eb2663e10d0d6992483d73023a84cb21930628f22dfb183df`

```text
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/70
```

`32-selftest.log` — 3 lines, 255 bytes, SHA-256 `ce1d58e29181d350ab8414eca118c294813b8ec64714f50228078fff0e535a7c`

```text
[2026-12-14T08:43:48Z] TZ-73 tz73-sofia-retire.py selftest , python 3.12.3
[2026-12-14T08:43:49Z] SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0
[2026-12-14T08:43:49Z] PEAK 44646400 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`33-scratch.log` — 13 lines, 1402 bytes, SHA-256 `8a2ddb19663a6e0fa70d15b1895212bb50ef9dfbdfa54b33fb9c0ac0e111e15e`

```text
[2026-12-14T08:43:49Z] TZ-73 tz73-sofia-retire.py scratch /tmp/claude-0/-root-btc-5m-twap/b650d309..., python 3.12.3
[2026-12-14T08:43:49Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-14T08:43:49Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-14T08:43:49Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-14T08:43:49Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-14T08:43:49Z] running 1909837 started 2026-12-13T22:01:25Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-14T08:43:49Z] 23f9a8ae-09e5-5034-b8f3-232a7edd8356 born 2026-12-13T22:01:25Z: live, process [1909837]
[2026-12-14T08:43:49Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-14T08:43:49Z] 6d79a1da-1495-4ff8-a161-a098afd66ddd born 2026-12-13T22:01:25Z: live, process [1909837]
[2026-12-14T08:43:49Z] 9deee37b-8cd7-4e0a-932b-411e6965c99a born 2026-12-13T13:26:53Z: earlier
[2026-12-14T08:43:49Z] a41d6013-df52-4e14-8a5d-75f4fd6661f1 born 2026-12-14T06:00:26Z: earlier
[2026-12-14T08:43:49Z] f4387f45-38b0-57bf-bcba-974a57df2b15 born 2026-12-13T13:26:53Z: earlier
[2026-12-14T08:43:49Z] PEAK 28921856 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`33-reclaim-scratch.log` — 10 lines, 1184 bytes, SHA-256 `c19aa1bdc241a1373d50d6c4f6fead82f6d8a7c6687a026b75a05d54d94b9591`

```text
Mon Dec 14 08:44:01 AM UTC 2026
[2026-12-14T08:44:01Z] TZ-73 tz73-sofia-retire.py reclaim /tmp/claude-0/-root-btc-5m-twap/9deee37b... /tmp/claude-0/-root-btc-5m-twap/a41d6013... /tmp/claude-0/-root-btc-5m-twap/f4387f45..., python 3.12.3
[2026-12-14T08:44:01Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/9deee37b-8cd7-4e0a-932b-411e6965c99a, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-14T08:44:01Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/a41d6013-df52-4e14-8a5d-75f4fd6661f1, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-14T08:44:01Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/f4387f45-38b0-57bf-bcba-974a57df2b15, an earlier session's directory of 3 files: nothing of it is kept
[2026-12-14T08:44:01Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3595 -> 3595 files
[2026-12-14T08:44:01Z] PEAK 28794880 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/9deee37b-8cd7-4e0a-932b-411e6965c99a exit=1
/tmp/claude-0/-root-btc-5m-twap/a41d6013-df52-4e14-8a5d-75f4fd6661f1 exit=1
/tmp/claude-0/-root-btc-5m-twap/f4387f45-38b0-57bf-bcba-974a57df2b15 exit=1
```

### 2.4 B-KEY-0 — G-PAGE and G-ACTS

`34-page.log` — 12 lines, 959 bytes, SHA-256 `46cbbc3b2fc9fb90508222a8232ac6c295e7b8bdbc388b1a8638e59b3156240f`

```text
Mon Dec 14 08:44:08 AM UTC 2026
[2026-12-14T08:44:08Z] TZ-73 tz73-sofia-retire.py page , python 3.12.3
[2026-12-14T08:44:08Z] LH1 the name's first label: PASS
[2026-12-14T08:44:08Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T08:44:08Z] LH3 Python 3.12: PASS
[2026-12-14T08:44:08Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T08:44:08Z] LH5 its pinned host key: PASS
[2026-12-14T08:44:08Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T08:44:09Z] PAGE https://seahomebatumi-ai.github.io/btc-5m-twap/l1-sign.html: status 200, 11846 bytes, sha256 f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528
[2026-12-14T08:44:09Z] G-PAGE PASS
[2026-12-14T08:44:09Z] PEAK 33878016 bytes; refused by the hook 0; lookups 1, requests 1; exit 0
page exit=0
```

`34-key-before.log` — 13 lines, 1034 bytes, SHA-256 `8b27c95f8f2c93587ecab380f53232f56b4933f47777d18537d90853be940a15`

```text
Mon Dec 14 08:44:08 AM UTC 2026
[2026-12-14T08:44:10Z] TZ-73 tz73-sofia-retire.py key before, python 3.12.3
[2026-12-14T08:44:10Z] LH1 the name's first label: PASS
[2026-12-14T08:44:10Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T08:44:10Z] LH3 Python 3.12: PASS
[2026-12-14T08:44:10Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T08:44:10Z] LH5 its pinned host key: PASS
[2026-12-14T08:44:10Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T08:44:10Z] ACCOUNT the wallet and the session key read, addresses withheld; TZ-51's revoked_at recorded: False
[2026-12-14T08:44:11Z] KEY before read 1: acts, 0 open orders on the first page
[2026-12-14T08:44:11Z] G-ACTS PASS: the session key acts for the wallet at read 1
[2026-12-14T08:44:11Z] PEAK 87396352 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
key before exit=0
```

### 2.5 B-WAIT and `revlog` — both hand-overs of B-REVOKE

The log holds two B-WAITs: `N=1` from 08:44:22, run 1 counted ended at 08:51:30; `N=2` from 08:51:50, run 2 counted
ended at 09:02:01. `revlog` ran after each; its log holds both reads, the second printing both runs of B-REVOKE's log
masked.

`35-wait.log` — 23 lines, 709 bytes, SHA-256 `5640be23f5fba0fe74ed2f6b0631705161ed668a569186b76a5e4fc360bb11f3`

```text
Mon Dec 14 08:44:22 AM UTC 2026
waiting for run 1 of B-REVOKE to end
read 0 08:44:23: runs ended 0
read 1 08:45:24: runs ended 0
read 2 08:46:25: runs ended 0
read 3 08:47:26: runs ended 0
read 4 08:48:27: runs ended 0
read 5 08:49:28: runs ended 0
read 6 08:50:29: runs ended 0
read 7 08:51:30: runs ended 1
Mon Dec 14 08:51:50 AM UTC 2026
waiting for run 2 of B-REVOKE to end
read 0 08:51:51: runs ended 1
read 1 08:52:52: runs ended 1
read 2 08:53:53: runs ended 1
read 3 08:54:54: runs ended 1
read 4 08:55:55: runs ended 1
read 5 08:56:56: runs ended 1
read 6 08:57:57: runs ended 1
read 7 08:58:58: runs ended 1
read 8 08:59:59: runs ended 1
read 9 09:01:00: runs ended 1
read 10 09:02:01: runs ended 2
```

`36-revlog.log` — 154 lines, 14363 bytes, SHA-256 `bdbf00413f63d19ebf49273adea21cd962f03d4abdd967b405e701636ebdac69`

```text
Mon Dec 14 08:51:30 AM UTC 2026
[2026-12-14T08:51:31Z] TZ-73 tz73-sofia-retire.py revlog , python 3.12.3
[2026-12-14T08:51:31Z] LH1 the name's first label: PASS
[2026-12-14T08:51:31Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T08:51:31Z] LH3 Python 3.12: PASS
[2026-12-14T08:51:31Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T08:51:31Z] LH5 its pinned host key: PASS
[2026-12-14T08:51:31Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T08:51:31Z] REVLOG| 2026-12-14T08:45:48.152398435Z
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:45:48Z] MemAvailable read 1: 1270906880 bytes, floor 274917678
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:45:48Z] available on /: 16784441344 bytes, floor 2447483648
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:45:49Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:50:42Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:50:42Z] peak memory of this run: 82984960 bytes
[2026-12-14T08:51:31Z] REVLOG| [2026-12-14T08:50:42Z] refused by the hook: 0; lookups 2, requests 0
[2026-12-14T08:51:31Z] REVLOG| Traceback (most recent call last):
[2026-12-14T08:51:31Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3306, in <module>
[2026-12-14T08:51:31Z] REVLOG|     sys.exit(main(sys.argv[1:]))
[2026-12-14T08:51:31Z] REVLOG|              ^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3298, in main
[2026-12-14T08:51:31Z] REVLOG|     rc = table[mode]()
[2026-12-14T08:51:31Z] REVLOG|          ^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3286, in <lambda>
[2026-12-14T08:51:31Z] REVLOG|     "approve": lambda: mode_owner("approve"), "revoke": lambda: mode_owner("revoke"),
[2026-12-14T08:51:31Z] REVLOG|                                                                 ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 2111, in mode_owner
[2026-12-14T08:51:31Z] REVLOG|     got = asyncio.run(owner_flow(k, op, k.PRODUCTION, tty, key_hex, relayer_key, owner))
[2026-12-14T08:51:31Z] REVLOG|           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run
[2026-12-14T08:51:31Z] REVLOG|     return runner.run(main)
[2026-12-14T08:51:31Z] REVLOG|            ^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 118, in run
[2026-12-14T08:51:31Z] REVLOG|     return self._loop.run_until_complete(task)
[2026-12-14T08:51:31Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/usr/lib/python3.12/asyncio/base_events.py", line 687, in run_until_complete
[2026-12-14T08:51:31Z] REVLOG|     return future.result()
[2026-12-14T08:51:31Z] REVLOG|            ^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 1931, in owner_flow
[2026-12-14T08:51:31Z] REVLOG|     resp = await k.S._post_session_key_operation(ctx, path=path, payload=payload,
[2026-12-14T08:51:31Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/_internal/actions/session_keys.py", line 496, in _post_session_key_operation
[2026-12-14T08:51:31Z] REVLOG|     data = await ctx.relayer.post_json(
[2026-12-14T08:51:31Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 228, in post_json
[2026-12-14T08:51:31Z] REVLOG|     response = await self._request(
[2026-12-14T08:51:31Z] REVLOG|                ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T08:51:31Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 308, in _request
[2026-12-14T08:51:31Z] REVLOG|     _raise_for_response_status(response, path=path)
[2026-12-14T08:51:31Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 420, in _raise_for_response_status
[2026-12-14T08:51:31Z] REVLOG|     raise RequestRejectedError(
[2026-12-14T08:51:31Z] REVLOG| polymarket.errors.RequestRejectedError: deadline too soon
[2026-12-14T08:51:31Z] REVLOG| exit=1
[2026-12-14T08:51:31Z] REVLOG run 1 begun 2026-12-14T08:45:48.152398435Z: relayer accepted no; transaction confirmed False; TZ-51's G-AUTH None; no owner's signature False; an exception polymarket.errors.RequestRejectedError; exit 1
[2026-12-14T08:51:31Z] G-RELAYER FAIL: the relayer accepted the revocation in run(s) [] of 1
[2026-12-14T08:51:31Z] REVLOG B-REVOKE handed to the Boss again: yes
[2026-12-14T08:51:31Z] PEAK 29159424 bytes; refused by the hook 0; lookups 0, requests 0; exit 4
revlog exit=4
Mon Dec 14 09:02:01 AM UTC 2026
[2026-12-14T09:02:02Z] TZ-73 tz73-sofia-retire.py revlog , python 3.12.3
[2026-12-14T09:02:02Z] LH1 the name's first label: PASS
[2026-12-14T09:02:02Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:02Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:02Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:02Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:02Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:02Z] REVLOG| 2026-12-14T08:45:48.152398435Z
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:45:48Z] MemAvailable read 1: 1270906880 bytes, floor 274917678
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:45:48Z] available on /: 16784441344 bytes, floor 2447483648
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:45:49Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:50:42Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:50:42Z] peak memory of this run: 82984960 bytes
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:50:42Z] refused by the hook: 0; lookups 2, requests 0
[2026-12-14T09:02:02Z] REVLOG| Traceback (most recent call last):
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3306, in <module>
[2026-12-14T09:02:02Z] REVLOG|     sys.exit(main(sys.argv[1:]))
[2026-12-14T09:02:02Z] REVLOG|              ^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3298, in main
[2026-12-14T09:02:02Z] REVLOG|     rc = table[mode]()
[2026-12-14T09:02:02Z] REVLOG|          ^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3286, in <lambda>
[2026-12-14T09:02:02Z] REVLOG|     "approve": lambda: mode_owner("approve"), "revoke": lambda: mode_owner("revoke"),
[2026-12-14T09:02:02Z] REVLOG|                                                                 ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 2111, in mode_owner
[2026-12-14T09:02:02Z] REVLOG|     got = asyncio.run(owner_flow(k, op, k.PRODUCTION, tty, key_hex, relayer_key, owner))
[2026-12-14T09:02:02Z] REVLOG|           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run
[2026-12-14T09:02:02Z] REVLOG|     return runner.run(main)
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 118, in run
[2026-12-14T09:02:02Z] REVLOG|     return self._loop.run_until_complete(task)
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/base_events.py", line 687, in run_until_complete
[2026-12-14T09:02:02Z] REVLOG|     return future.result()
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 1931, in owner_flow
[2026-12-14T09:02:02Z] REVLOG|     resp = await k.S._post_session_key_operation(ctx, path=path, payload=payload,
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/_internal/actions/session_keys.py", line 496, in _post_session_key_operation
[2026-12-14T09:02:02Z] REVLOG|     data = await ctx.relayer.post_json(
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 228, in post_json
[2026-12-14T09:02:02Z] REVLOG|     response = await self._request(
[2026-12-14T09:02:02Z] REVLOG|                ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 308, in _request
[2026-12-14T09:02:02Z] REVLOG|     _raise_for_response_status(response, path=path)
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 420, in _raise_for_response_status
[2026-12-14T09:02:02Z] REVLOG|     raise RequestRejectedError(
[2026-12-14T09:02:02Z] REVLOG| polymarket.errors.RequestRejectedError: deadline too soon
[2026-12-14T09:02:02Z] REVLOG| exit=1
[2026-12-14T09:02:02Z] REVLOG| 2026-12-14T08:56:34.944802594Z
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:56:35Z] MemAvailable read 1: 1273475072 bytes, floor 274917678
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:56:35Z] available on /: 16784441344 bytes, floor 2447483648
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:56:36Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:58:07Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T08:58:08Z] OWNER revoke: the relayer accepted the request, status FENCED
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T09:01:34Z] peak memory of this run: 83513344 bytes
[2026-12-14T09:02:02Z] REVLOG| [2026-12-14T09:01:34Z] refused by the hook: 0; lookups 2, requests 0
[2026-12-14T09:02:02Z] REVLOG| Traceback (most recent call last):
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3306, in <module>
[2026-12-14T09:02:02Z] REVLOG|     sys.exit(main(sys.argv[1:]))
[2026-12-14T09:02:02Z] REVLOG|              ^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3298, in main
[2026-12-14T09:02:02Z] REVLOG|     rc = table[mode]()
[2026-12-14T09:02:02Z] REVLOG|          ^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3286, in <lambda>
[2026-12-14T09:02:02Z] REVLOG|     "approve": lambda: mode_owner("approve"), "revoke": lambda: mode_owner("revoke"),
[2026-12-14T09:02:02Z] REVLOG|                                                                 ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 2111, in mode_owner
[2026-12-14T09:02:02Z] REVLOG|     got = asyncio.run(owner_flow(k, op, k.PRODUCTION, tty, key_hex, relayer_key, owner))
[2026-12-14T09:02:02Z] REVLOG|           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run
[2026-12-14T09:02:02Z] REVLOG|     return runner.run(main)
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 118, in run
[2026-12-14T09:02:02Z] REVLOG|     return self._loop.run_until_complete(task)
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/usr/lib/python3.12/asyncio/base_events.py", line 687, in run_until_complete
[2026-12-14T09:02:02Z] REVLOG|     return future.result()
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 1935, in owner_flow
[2026-12-14T09:02:02Z] REVLOG|     await k.GaslessTransactionHandle(transaction_id=resp.transaction_id,
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/transactions.py", line 56, in wait
[2026-12-14T09:02:02Z] REVLOG|     return await poll_until_terminal(
[2026-12-14T09:02:02Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:02Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/_internal/actions/relayer/poll.py", line 48, in poll_until_terminal
[2026-12-14T09:02:02Z] REVLOG|     raise TimeoutError(
[2026-12-14T09:02:02Z] REVLOG| polymarket.errors.TimeoutError: Timed out waiting for transaction 01a273c6... after 100 polls (200s)
[2026-12-14T09:02:02Z] REVLOG| exit=1
[2026-12-14T09:02:02Z] REVLOG run 1 begun 2026-12-14T08:45:48.152398435Z: relayer accepted no; transaction confirmed False; TZ-51's G-AUTH None; no owner's signature False; an exception polymarket.errors.RequestRejectedError; exit 1
[2026-12-14T09:02:02Z] REVLOG run 2 begun 2026-12-14T08:56:34.944802594Z: relayer accepted ['FENCED']; transaction confirmed False; TZ-51's G-AUTH None; no owner's signature False; an exception polymarket.errors.TimeoutError; exit 1
[2026-12-14T09:02:02Z] G-RELAYER PASS: the relayer accepted the revocation in run(s) [2] of 2
[2026-12-14T09:02:02Z] REVLOG B-REVOKE handed to the Boss again: no
[2026-12-14T09:02:02Z] PEAK 29159424 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
revlog exit=0
```

**Run 1** (08:45:48 to 08:50:42): the owner's signature recovered to the owner at link 1; the relayer refused the
batch, `polymarket.errors.RequestRejectedError: deadline too soon`, `exit=1`. TZ-51 sets a batch's deadline at the
link's creation plus `DEADLINE_S` = `600` s (its line 1909); the signature came about 293 s after the link, and the
relayer refused the remaining validity. `revlog`: `G-RELAYER FAIL … run(s) [] of 1`, `handed to the Boss again: yes`.
**Run 2** (08:56:34 to about 09:01): signature at 08:58:07, **`OWNER revoke: the relayer accepted the request, status
FENCED`** at 08:58:08; TZ-51's wait on the relayer's transaction then ended in `polymarket.errors.TimeoutError … after
100 polls (200s)`, `exit=1` — the case §1.3 foresaw. `revlog`: **`G-RELAYER PASS: the relayer accepted the revocation
in run(s) [2] of 2`**, `handed to the Boss again: no`.

### 2.6 B-KEY-1 — G-REFUSED

`37-key-after.log` — 101 lines, 9445 bytes, SHA-256 `be10245cad7526d8d792ec386122702d698bb2f8de96d002e73185a6f47d565b`

```text
Mon Dec 14 09:02:10 AM UTC 2026
[2026-12-14T09:02:11Z] TZ-73 tz73-sofia-retire.py key after, python 3.12.3
[2026-12-14T09:02:11Z] LH1 the name's first label: PASS
[2026-12-14T09:02:11Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:11Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:11Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:11Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:11Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:11Z] REVLOG| 2026-12-14T08:45:48.152398435Z
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:45:48Z] MemAvailable read 1: 1270906880 bytes, floor 274917678
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:45:48Z] available on /: 16784441344 bytes, floor 2447483648
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:45:49Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:50:42Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:50:42Z] peak memory of this run: 82984960 bytes
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:50:42Z] refused by the hook: 0; lookups 2, requests 0
[2026-12-14T09:02:11Z] REVLOG| Traceback (most recent call last):
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3306, in <module>
[2026-12-14T09:02:11Z] REVLOG|     sys.exit(main(sys.argv[1:]))
[2026-12-14T09:02:11Z] REVLOG|              ^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3298, in main
[2026-12-14T09:02:11Z] REVLOG|     rc = table[mode]()
[2026-12-14T09:02:11Z] REVLOG|          ^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3286, in <lambda>
[2026-12-14T09:02:11Z] REVLOG|     "approve": lambda: mode_owner("approve"), "revoke": lambda: mode_owner("revoke"),
[2026-12-14T09:02:11Z] REVLOG|                                                                 ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 2111, in mode_owner
[2026-12-14T09:02:11Z] REVLOG|     got = asyncio.run(owner_flow(k, op, k.PRODUCTION, tty, key_hex, relayer_key, owner))
[2026-12-14T09:02:11Z] REVLOG|           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run
[2026-12-14T09:02:11Z] REVLOG|     return runner.run(main)
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 118, in run
[2026-12-14T09:02:11Z] REVLOG|     return self._loop.run_until_complete(task)
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/base_events.py", line 687, in run_until_complete
[2026-12-14T09:02:11Z] REVLOG|     return future.result()
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 1931, in owner_flow
[2026-12-14T09:02:11Z] REVLOG|     resp = await k.S._post_session_key_operation(ctx, path=path, payload=payload,
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/_internal/actions/session_keys.py", line 496, in _post_session_key_operation
[2026-12-14T09:02:11Z] REVLOG|     data = await ctx.relayer.post_json(
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 228, in post_json
[2026-12-14T09:02:11Z] REVLOG|     response = await self._request(
[2026-12-14T09:02:11Z] REVLOG|                ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 308, in _request
[2026-12-14T09:02:11Z] REVLOG|     _raise_for_response_status(response, path=path)
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/clients/_transport.py", line 420, in _raise_for_response_status
[2026-12-14T09:02:11Z] REVLOG|     raise RequestRejectedError(
[2026-12-14T09:02:11Z] REVLOG| polymarket.errors.RequestRejectedError: deadline too soon
[2026-12-14T09:02:11Z] REVLOG| exit=1
[2026-12-14T09:02:11Z] REVLOG| 2026-12-14T08:56:34.944802594Z
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:56:35Z] MemAvailable read 1: 1273475072 bytes, floor 274917678
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:56:35Z] available on /: 16784441344 bytes, floor 2447483648
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:56:36Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:58:07Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T08:58:08Z] OWNER revoke: the relayer accepted the request, status FENCED
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T09:01:34Z] peak memory of this run: 83513344 bytes
[2026-12-14T09:02:11Z] REVLOG| [2026-12-14T09:01:34Z] refused by the hook: 0; lookups 2, requests 0
[2026-12-14T09:02:11Z] REVLOG| Traceback (most recent call last):
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3306, in <module>
[2026-12-14T09:02:11Z] REVLOG|     sys.exit(main(sys.argv[1:]))
[2026-12-14T09:02:11Z] REVLOG|              ^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3298, in main
[2026-12-14T09:02:11Z] REVLOG|     rc = table[mode]()
[2026-12-14T09:02:11Z] REVLOG|          ^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 3286, in <lambda>
[2026-12-14T09:02:11Z] REVLOG|     "approve": lambda: mode_owner("approve"), "revoke": lambda: mode_owner("revoke"),
[2026-12-14T09:02:11Z] REVLOG|                                                                 ^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 2111, in mode_owner
[2026-12-14T09:02:11Z] REVLOG|     got = asyncio.run(owner_flow(k, op, k.PRODUCTION, tty, key_hex, relayer_key, owner))
[2026-12-14T09:02:11Z] REVLOG|           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run
[2026-12-14T09:02:11Z] REVLOG|     return runner.run(main)
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/runners.py", line 118, in run
[2026-12-14T09:02:11Z] REVLOG|     return self._loop.run_until_complete(task)
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/usr/lib/python3.12/asyncio/base_events.py", line 687, in run_until_complete
[2026-12-14T09:02:11Z] REVLOG|     return future.result()
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/tz51-work/tz51-l1-account.py", line 1935, in owner_flow
[2026-12-14T09:02:11Z] REVLOG|     await k.GaslessTransactionHandle(transaction_id=resp.transaction_id,
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/transactions.py", line 56, in wait
[2026-12-14T09:02:11Z] REVLOG|     return await poll_until_terminal(
[2026-12-14T09:02:11Z] REVLOG|            ^^^^^^^^^^^^^^^^^^^^^^^^^^
[2026-12-14T09:02:11Z] REVLOG|   File "/root/l1-env/lib/python3.12/site-packages/polymarket/_internal/actions/relayer/poll.py", line 48, in poll_until_terminal
[2026-12-14T09:02:11Z] REVLOG|     raise TimeoutError(
[2026-12-14T09:02:11Z] REVLOG| polymarket.errors.TimeoutError: Timed out waiting for transaction 01a273c6... after 100 polls (200s)
[2026-12-14T09:02:11Z] REVLOG| exit=1
[2026-12-14T09:02:11Z] REVLOG run 1 begun 2026-12-14T08:45:48.152398435Z: relayer accepted no; transaction confirmed False; TZ-51's G-AUTH None; no owner's signature False; an exception polymarket.errors.RequestRejectedError; exit 1
[2026-12-14T09:02:11Z] REVLOG run 2 begun 2026-12-14T08:56:34.944802594Z: relayer accepted ['FENCED']; transaction confirmed False; TZ-51's G-AUTH None; no owner's signature False; an exception polymarket.errors.TimeoutError; exit 1
[2026-12-14T09:02:11Z] G-RELAYER PASS: the relayer accepted the revocation in run(s) [2] of 2
[2026-12-14T09:02:11Z] REVLOG B-REVOKE handed to the Boss again: no
[2026-12-14T09:02:12Z] ACCOUNT the wallet and the session key read, addresses withheld; TZ-51's revoked_at recorded: False
[2026-12-14T09:02:12Z] KEY after read 1: refused, 403 (refused)
[2026-12-14T09:02:23Z] KEY after read 2: refused, 403 (refused)
[2026-12-14T09:02:23Z] G-REFUSED PASS: refused at 2 reads in a row, the last read 2
[2026-12-14T09:02:23Z] PEAK 88961024 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
key after exit=0
```

### 2.7 B-RETIRE

`38-inventory.log` — 42 lines, 4550 bytes, SHA-256 `4f6d074d518f1aa7039ec25af99ca9aa3ef6c5c71bfc390f04238854a646045f`

```text
Mon Dec 14 09:02:37 AM UTC 2026
[2026-12-14T09:02:38Z] TZ-73 tz73-sofia-retire.py inventory , python 3.12.3
[2026-12-14T09:02:38Z] LH1 the name's first label: PASS
[2026-12-14T09:02:38Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:38Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:38Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:38Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:38Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:38Z] TZ-51's instrument running: none
[2026-12-14T09:02:38Z] INV DIR 0700 /root/l1-bot-svc
[2026-12-14T09:02:38Z] INV FILE 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 188968 0600 /root/l1-bot-svc/l1-bot.py
[2026-12-14T09:02:38Z] INV FILE a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 1014 0600 /root/l1-bot-svc/l1-bot.service
[2026-12-14T09:02:38Z] INV FILE a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 175160 0600 /root/l1-bot-svc/tz33-reward-book-capture.py
[2026-12-14T09:02:38Z] INV FILE 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 233655 0600 /root/l1-bot-svc/tz45-l0-rule-w.py
[2026-12-14T09:02:38Z] INV DIR 0755 /root/tz51-work
[2026-12-14T09:02:38Z] INV DIR 0755 /root/tz51-work/logs
[2026-12-14T09:02:38Z] INV FILE e5ee84f220a133a9733195d89c42e0592c68921d5b126e1af05f293a96c030d1 5187 0644 /root/tz51-work/logs/90-B-REVOKE.log
[2026-12-14T09:02:38Z] INV FILE 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0 187351 0600 /root/tz51-work/tz51-l1-account.py
[2026-12-14T09:02:38Z] INV DIR 0700 /var/lib/l1-bot
[2026-12-14T09:02:38Z] INV FILE 528afc25fffc89836eebddfd3109c1ec7f6b7d462d1db5c8d9d3172a163d906d 310 0600 /var/lib/l1-bot/account.json
[2026-12-14T09:02:38Z] INV DIR 0700 /var/lib/l1-bot/journal
[2026-12-14T09:02:38Z] INV FILE a914d3f5c2d277242861bf681649044104d4274471477eaa616c2ed5bdc09e7c 3496323 0600 /var/lib/l1-bot/journal/2026-11-21.jsonl
[2026-12-14T09:02:38Z] INV FILE 77933a53aa3bcf174a8fbfafd6d1065feeabb9ee4c4eeaacccb0749efab6a70b 713275 0600 /var/lib/l1-bot/journal/2026-11-22.jsonl
[2026-12-14T09:02:38Z] INV DIR 0700 /var/lib/l1-bot/polls
[2026-12-14T09:02:38Z] INV FILE 5aac184a715196e43fc28c2f32d402d83606b9fd1faa1bf0ceed30aadf2102a6 1785543 0644 /var/lib/l1-bot/polls/2026-11-21.jsonl.gz
[2026-12-14T09:02:38Z] INV FILE 493b9c9c230118edb1fa2f6d1a194e284dbffa6861ac2aa3f66a7a9f1aee0aa3 202095 0644 /var/lib/l1-bot/polls/2026-11-22.jsonl.gz
[2026-12-14T09:02:38Z] INV FILE 625c501371a1404297aeba85982c88cf8b8d87076c563f8202c2e0a891695b07 3894 0600 /var/lib/l1-bot/prove-1.json
[2026-12-14T09:02:38Z] INV DIR 0700 /var/lib/l1-bot/select
[2026-12-14T09:02:38Z] INV FILE de5d01a5368b3b6a1d70c438788ec3b239e2427788354fc5830512bc303c419a 128342 0600 /var/lib/l1-bot/select/1795219200.json
[2026-12-14T09:02:38Z] INV FILE 85441987d9bdc5c89df67688c38f2a187b08c49b0ecdf289bc39fd67fadf4b13 933014 0644 /var/lib/l1-bot/select/1795219200.replies.jsonl.gz
[2026-12-14T09:02:38Z] INV FILE 58adf28957f857b03de882bb8fe9100bff55fba76c97fd85bc8b8f9b5e42b1da 128292 0600 /var/lib/l1-bot/select/1795305600.json
[2026-12-14T09:02:38Z] INV FILE 0f0c6f7ba3921afac13ea08d34a5b5db3a2c2df49d328a7e3eb63378dc8e68b3 853798 0644 /var/lib/l1-bot/select/1795305600.replies.jsonl.gz
[2026-12-14T09:02:38Z] INV FILE 5964822e1c24677968014b497b2803bb9d0dac1dd787224382831d26b584c225 669 0644 /var/lib/l1-bot/service.log
[2026-12-14T09:02:38Z] INV FILE a81d46607a47ac235643c7f7346e79c771410f7cd8212765bd8d6db04110967a 194 0600 /var/lib/l1-bot/stop.json
[2026-12-14T09:02:38Z] INV DIR 0700 /var/lib/l1-bot/stops
[2026-12-14T09:02:38Z] INV FILE e66d8b50bd0e585ce91d4e51e5085553ed09f0b506e37a34fb1cd06195fc7348 228 0600 /var/lib/l1-bot/stops/stop-1795250209.json
[2026-12-14T09:02:38Z] INV FILE 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0 187351 0600 /var/lib/l1-bot/tz51-l1-account.py
[2026-12-14T09:02:38Z] INV FILE 880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e 7760 0600 /var/lib/l1-bot/tz61-rt.json
[2026-12-14T09:02:38Z] INV FILE c5d75f08b43b5c5b55e4c82ba1b2ab59c1604a046b8815110b64f82f68dd6e42 3887 0600 /var/lib/l1-bot/unit-state.json
[2026-12-14T09:02:38Z] INVENTORY roots 3: files 22, bytes 9236310, directories 8, other 0
[2026-12-14T09:02:38Z] INVENTORY PASS
[2026-12-14T09:02:38Z] PEAK 31256576 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`38-room.log` — 4 lines, 430 bytes, SHA-256 `4000ccc488f60ad2c6c3f24c900fe9f722952153cdfce4a273f772ca4554c6e6`

```text
[2026-12-14T09:02:38Z] TZ-73 tz73-sofia-retire.py room /root/tz73-work/logs/38-inventory.log, python 3.12.3
[2026-12-14T09:02:38Z] ROOM the copy 22 files, 9236310 bytes; available 8561197056; less twice the copy and 10000000, over the floor 4361691000: 4171033436; the longest forensic name 68 bytes
[2026-12-14T09:02:38Z] ROOM PASS
[2026-12-14T09:02:38Z] PEAK 28393472 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`logs/38-copy.log` — 0 bytes (empty), SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

`38-verify.log` — 4 lines, 403 bytes, SHA-256 `10bead4fca8478bd8190c5305b5b8c3fa4a3ef85cb8be0dc09540efcf4931181`

```text
[2026-12-14T09:02:40Z] TZ-73 tz73-sofia-retire.py verify /root/tz73-work/logs/38-inventory.log, python 3.12.3
[2026-12-14T09:02:40Z] VERIFY the copy: 30 entries, 22 files, 9236310 bytes; the inventory: 30 entries, 22 files, 9236310 bytes
[2026-12-14T09:02:40Z] G-COPY PASS: 0 missing, 0 extra, 0 differing
[2026-12-14T09:02:40Z] PEAK 30752768 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`39-remove.log` — 37 lines, 3039 bytes, SHA-256 `67b19f795fc6e1ca3330ae2a9aef807f8e254995990dcf33999c30b1677e8172`

```text
Mon Dec 14 09:02:40 AM UTC 2026
[2026-12-14T09:02:40Z] TZ-73 tz73-sofia-retire.py remove , python 3.12.3
[2026-12-14T09:02:41Z] LH1 the name's first label: PASS
[2026-12-14T09:02:41Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:41Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:41Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:41Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:41Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:41Z] TZ-51's instrument running: none
[2026-12-14T09:02:41Z] UNIT l1-bot.service exit 0: ActiveState=failed; ExecMainStatus=3; LoadState=loaded; MainPID=0; NRestarts=0; Result=exit-code; SubState=failed; UnitFileState=enabled
[2026-12-14T09:02:41Z] REMOVE systemctl disable --now l1-bot.service: exit 0 Removed "/etc/systemd/system/multi-user.target.wants/l1-bot.service".
[2026-12-14T09:02:41Z] REMOVE /etc/l1-bot/session-key overwritten with zeros, 67 bytes
[2026-12-14T09:02:41Z] REMOVE /etc/l1-bot/relayer-key overwritten with zeros, 105 bytes
[2026-12-14T09:02:41Z] REMOVE /etc/l1-bot/telegram-token overwritten with zeros, 47 bytes
[2026-12-14T09:02:41Z] REMOVE /etc/l1-bot/chat-id overwritten with zeros, 10 bytes
[2026-12-14T09:02:41Z] REMOVE /etc/l1-bot removed: 5 entries
[2026-12-14T09:02:41Z] REMOVE /var/lib/l1-bot removed: 21 entries
[2026-12-14T09:02:41Z] REMOVE /root/l1-bot-svc removed: 5 entries
[2026-12-14T09:02:41Z] REMOVE /root/l1-env removed: 2656 entries
[2026-12-14T09:02:41Z] REMOVE /root/tz51-work removed: 4 entries
[2026-12-14T09:02:41Z] REMOVE /etc/systemd/system/multi-user.target.wants/l1-bot.service absent already
[2026-12-14T09:02:41Z] REMOVE /etc/systemd/system/l1-bot.service removed: 1 entries
[2026-12-14T09:02:42Z] REMOVE systemctl daemon-reload: exit 0 
[2026-12-14T09:02:42Z] REMOVE systemctl reset-failed l1-bot.service: exit 0 
[2026-12-14T09:02:42Z] UNIT l1-bot.service exit 0: ActiveState=inactive; ExecMainStatus=0; LoadState=not-found; MainPID=0; NRestarts=0; Result=success; SubState=dead; UnitFileState=
[2026-12-14T09:02:42Z] G-REMOVE /etc/l1-bot absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /var/lib/l1-bot absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /root/l1-bot-svc absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /root/l1-env absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /root/tz51-work absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /etc/systemd/system/multi-user.target.wants/l1-bot.service absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE /etc/systemd/system/l1-bot.service absent: PASS
[2026-12-14T09:02:42Z] G-REMOVE no work tree of a TZ under /root: PASS
[2026-12-14T09:02:42Z] G-REMOVE no private temporary directory of the unit: PASS
[2026-12-14T09:02:42Z] G-REMOVE the unit not found: PASS
[2026-12-14T09:02:42Z] G-REMOVE PASS: 10 of 10
[2026-12-14T09:02:42Z] PEAK 29286400 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`39-host-after.log` — 38 lines, 2970 bytes, SHA-256 `2a2ceb77dd94a7f3d8db7942d7818ac78f46e6c5de5e9415f25ab77710fa2042`

```text
[2026-12-14T09:02:43Z] TZ-73 tz73-sofia-retire.py host after, python 3.12.3
[2026-12-14T09:02:43Z] LH1 the name's first label: PASS
[2026-12-14T09:02:43Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:43Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:43Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:43Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:43Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:43Z] PATH /etc/l1-bot: absent
[2026-12-14T09:02:43Z] PATH /var/lib/l1-bot: absent
[2026-12-14T09:02:43Z] PATH /root/l1-bot-svc: absent
[2026-12-14T09:02:43Z] PATH /root/l1-env: absent
[2026-12-14T09:02:43Z] PATH /root/tz51-work: absent
[2026-12-14T09:02:43Z] PATH /etc/systemd/system/multi-user.target.wants/l1-bot.service: absent
[2026-12-14T09:02:43Z] PATH /etc/systemd/system/l1-bot.service: absent
[2026-12-14T09:02:43Z] PATH /tmp/l1-bot-selftest: absent
[2026-12-14T09:02:43Z] PATH /tmp/tz73-selftest: absent
[2026-12-14T09:02:43Z] L1's record: unreadable or absent
[2026-12-14T09:02:43Z] TZ work trees under /root: []
[2026-12-14T09:02:43Z] UNIT l1-bot.service exit 0: ActiveState=inactive; ExecMainStatus=0; LoadState=not-found; MainPID=0; NRestarts=0; Result=success; SubState=dead; UnitFileState=
[2026-12-14T09:02:43Z] private temporary directories of the unit: []
[2026-12-14T09:02:43Z] SSHD root's authorized keys: 1; the Executor's among them: True; any other, reported and not gated: []
[2026-12-14T09:02:43Z] DROPINS [('/etc/ssh/sshd_config.d/00-btc-5m-twap.conf', True), ('/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf', True), ('/etc/sysctl.d/zz-btc-5m-twap-swap.conf', True)]
[2026-12-14T09:02:43Z] HOST after PATH /etc/l1-bot: PASS
[2026-12-14T09:02:43Z] HOST after PATH /var/lib/l1-bot: PASS
[2026-12-14T09:02:43Z] HOST after PATH /root/l1-bot-svc: PASS
[2026-12-14T09:02:43Z] HOST after PATH /root/l1-env: PASS
[2026-12-14T09:02:43Z] HOST after PATH /root/tz51-work: PASS
[2026-12-14T09:02:43Z] HOST after PATH /etc/systemd/system/multi-user.target.wants/l1-bot.service: PASS
[2026-12-14T09:02:43Z] HOST after PATH /etc/systemd/system/l1-bot.service: PASS
[2026-12-14T09:02:43Z] HOST after PATH /tmp/l1-bot-selftest: PASS
[2026-12-14T09:02:43Z] HOST after PATH /tmp/tz73-selftest: PASS
[2026-12-14T09:02:43Z] HOST after no work tree of a TZ under /root: PASS
[2026-12-14T09:02:43Z] HOST after the unit not found: PASS
[2026-12-14T09:02:43Z] HOST after no private temporary directory of the unit: PASS
[2026-12-14T09:02:43Z] HOST after the Executor's key among root's authorized keys: PASS
[2026-12-14T09:02:43Z] HOST after TZ-49's three drop-ins at their bytes, kept: PASS
[2026-12-14T09:02:43Z] HOST after PASS: 14 of 14
[2026-12-14T09:02:43Z] PEAK 29163520 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`39-unkey.log` — 11 lines, 928 bytes, SHA-256 `e3e9a66d284b4c355c448e15d7b41dd06a540b44ce25fa0cefd2e456d01f1ec7`

```text
[2026-12-14T09:02:44Z] TZ-73 tz73-sofia-retire.py unkey , python 3.12.3
[2026-12-14T09:02:44Z] LH1 the name's first label: PASS
[2026-12-14T09:02:44Z] LH2 Ubuntu 24.04: PASS
[2026-12-14T09:02:44Z] LH3 Python 3.12: PASS
[2026-12-14T09:02:44Z] LH4 no capture and no primary checkout: PASS
[2026-12-14T09:02:44Z] LH5 its pinned host key: PASS
[2026-12-14T09:02:44Z] the host's keys: [('ecdsa-sha2-nistp256', 'SHA256:717ijbIvj026Fy6VpHg2IBIeCLa2aPu/IsGNHneAITA'), ('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw'), ('ssh-rsa', 'SHA256:LzqPSbHCa+VWhcazHny+A19sCqjzuUUGf9nWWTTfYAY')]
[2026-12-14T09:02:44Z] UNKEY root's authorized keys: 1; the Executor's among them: True
[2026-12-14T09:02:44Z] UNKEY lines removed 1; root's authorized keys now 0, the file absent; others kept: []
[2026-12-14T09:02:44Z] G-UNKEY PASS
[2026-12-14T09:02:44Z] PEAK 29163520 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
```

`39-forget.log` — 13 lines, 1098 bytes, SHA-256 `0780db511c2449c620cec364dcb136bc88b388b18551a926877e0774ceaa2f1a`

```text
[2026-12-14T09:02:44Z] TZ-73 tz73-sofia-retire.py forget , python 3.12.3
[2026-12-14T09:02:44Z] FORGET the config: ok; its other literal aliases: ['github.com', 'kalshi-host']; known_hosts: ok, 1 lines of live-host, keys [('ssh-ed25519', 'SHA256:Y14Iy6okVrEz76M/JsR9hLre/54PtMAGXd6ZKDe4ZJw')]
[2026-12-14T09:02:44Z] G-SHUT the live host refuses the Executor's key: PASS (ssh exit 255)
[2026-12-14T09:02:44Z] FORGET the key overwritten, 452 bytes; the config 0600 and known_hosts 0600 kept their modes
[2026-12-14T09:02:44Z] G-FORGET the live host refused the Executor's key: PASS
[2026-12-14T09:02:44Z] G-FORGET the access key removed: PASS
[2026-12-14T09:02:44Z] G-FORGET its public half removed: PASS
[2026-12-14T09:02:44Z] G-FORGET the alias resolves to no host: PASS
[2026-12-14T09:02:44Z] G-FORGET every other alias resolves unchanged: PASS
[2026-12-14T09:02:44Z] G-FORGET the pinned host key among the known_hosts lines removed: PASS
[2026-12-14T09:02:44Z] G-FORGET PASS: 6 of 6
[2026-12-14T09:02:44Z] PEAK 28786688 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
B-RETIRE exit=0
```

### 2.8 §3.8 — the closing reads and G-PRINT

`40-host.log` — 84 lines, 2216 bytes, SHA-256 `dd0ec0c29717277d6bc8035aaa6122c1efa5a31ce96b6ef0d7c9e3ee5b568f38`

```text
Mon Dec 14 09:02:55 AM UTC 2026
1797238975
1
MemTotal:         978640 kB
MemAvailable:     171076 kB
SwapTotal:       3174396 kB
SwapFree:        2267868 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8551788544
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
2070550879	/var/lib/btc-recorder
889100173	/root/btc-forensics
3595
1
live-host key exit=1
Pseudo-terminal will not be allocated because stdin is not a terminal.
user root
batchmode no
identitiesonly no
identityfile ~/.ssh/id_rsa
identityfile ~/.ssh/id_ecdsa
identityfile ~/.ssh/id_ecdsa_sk
identityfile ~/.ssh/id_ed25519
identityfile ~/.ssh/id_ed25519_sk
identityfile ~/.ssh/id_xmss
identityfile ~/.ssh/id_dsa
0
1
tmux 3.4
btc-l1 socket exit=0
/root/btc-5m-twap       98b2cfc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz73-work/wt      b02ddc7 [tz-73-sofia-retire]
/tmp/claude-0/-root-btc-5m-twap/b650d309-7785-4977-9658-f57be0f54488/scratchpad
total 36
drwx------  7 root root  4096 Dec 14 08:44 .
drwx------ 56 root root 12288 Dec 13 22:01 ..
drwx------  5 root root  4096 Dec 13 22:01 23f9a8ae-09e5-5034-b8f3-232a7edd8356
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 13 22:01 6d79a1da-1495-4ff8-a161-a098afd66ddd
drwx------  3 root root  4096 Dec 14 08:44 a41d6013-df52-4e14-8a5d-75f4fd6661f1
drwx------  5 root root  4096 Dec 14 09:01 b650d309-7785-4977-9658-f57be0f54488
```

At §3.8: `test -e /root/.ssh/live-host` `exit=1`; `^Host live-host$` counted `0`; `^Host kalshi-host$` counted `1`, as
at §0.3; `ssh -G live-host` resolving to `ssh`'s defaults alone. `avail` `8,551,788,544`: **free space over the
recorder's floor at §3.8: `6,551,788,544` bytes.** The forensic store at §3.8: `3595` files.

`40-refs.log` — 385 lines, 28973 bytes, SHA-256 `aa357c755cf066ab31f54d9cf852ec369441dd2de783f77ee6e6b71f8a3500ee`

```text
98b2cfc0521ff680b8a55d425608b0fb5102bd13	HEAD
98b2cfc0521ff680b8a55d425608b0fb5102bd13	refs/heads/main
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
b02ddc740138d79dacc30885ce3d655c1005b024	refs/heads/tz-73-sofia-retire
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
c44af687203d14d5d485d4297c04cfb827096af9	refs/pull/7/head
b02ddc740138d79dacc30885ce3d655c1005b024	refs/pull/70/head
20f184043f568b61ec60083204205e800596e3dd	refs/pull/70/merge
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
```

`40-print.log` — 2 lines, 53 bytes, SHA-256 `99884d35e0930db3b66958ce817f45be49cb6fed33f7752c3b60e23c14eed21b`

```text
G-PRINT address grep exit=1
G-PRINT IPv4 grep exit=1
```

### 2.9 §9 — B-TMUX and B-RECLAIM-OWN

`91-tmux.log` — 4 lines, 80 bytes, SHA-256 `6a061c6c7d3e5377471904d3145ca90332573cd7ae61ec2ae83eab2da7cbe59c`

```text
2026-12-14T09:03:11.771517207Z
a server stands
kill-server exit=0
socket exit=1
```

`a server stands`: the Boss's tmux window of run 2 was still open (its `read -t 120` prompt, or a window not closed)
when B-TMUX ran at 09:03:11 UTC; B-REVOKE's own run had ended by then — its `exit=` line counted at 09:02:01 and
`inventory` reading `TZ-51's instrument running: none` at 09:02:38. The server was ended, `kill-server exit=0`, and the
socket removed, `socket exit=1`.

`<S>/reclaim.log` — 61 lines, 8990 bytes, SHA-256 `baf3044fc607789e43b3623af2559698cdaca63d416971a30741d0f52df30939`, quoted whole and unfiltered (map §7 item 119). It lists by forensic name and SHA-256 every file of L1's copy (`tz73-work--l1--…`, 22 files), the stage and every log. **The account record, `tz73-work--l1--var--lib--l1-bot--account.json`, holds the owner's, the wallet's and the session key's addresses: it stays in the forensic store and goes to no Release** (§1.4). The forensic store held 3595 files before and holds 3648 after.

```text
Mon Dec 14 09:05:08 AM UTC 2026
[2026-12-14T09:05:08Z] TZ-73 tz73-sofia-retire.py reclaim /root/tz73-work, python 3.12.3
[2026-12-14T09:05:08Z] reclaim: /root/tz73-work/wt skipped: no file but its HEAD's, and HEAD b02ddc740138d79dacc30885ce3d655c1005b024 is its upstream's
[2026-12-14T09:05:08Z] R copied 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 /root/btc-forensics/tz73-work--l1--root--l1-bot-svc--l1-bot.py
[2026-12-14T09:05:08Z] R copied a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 /root/btc-forensics/tz73-work--l1--root--l1-bot-svc--l1-bot.service
[2026-12-14T09:05:08Z] R copied a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 /root/btc-forensics/tz73-work--l1--root--l1-bot-svc--tz33-reward-book-capture.py
[2026-12-14T09:05:08Z] R copied 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 /root/btc-forensics/tz73-work--l1--root--l1-bot-svc--tz45-l0-rule-w.py
[2026-12-14T09:05:08Z] R copied 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0 /root/btc-forensics/tz73-work--l1--root--tz51-work--tz51-l1-account.py
[2026-12-14T09:05:08Z] R copied e5ee84f220a133a9733195d89c42e0592c68921d5b126e1af05f293a96c030d1 /root/btc-forensics/tz73-work--l1--root--tz51-work--logs--90-B-REVOKE.log
[2026-12-14T09:05:08Z] R copied 528afc25fffc89836eebddfd3109c1ec7f6b7d462d1db5c8d9d3172a163d906d /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--account.json
[2026-12-14T09:05:08Z] R copied 625c501371a1404297aeba85982c88cf8b8d87076c563f8202c2e0a891695b07 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--prove-1.json
[2026-12-14T09:05:08Z] R copied 5964822e1c24677968014b497b2803bb9d0dac1dd787224382831d26b584c225 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--service.log
[2026-12-14T09:05:08Z] R copied a81d46607a47ac235643c7f7346e79c771410f7cd8212765bd8d6db04110967a /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--stop.json
[2026-12-14T09:05:08Z] R copied 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--tz51-l1-account.py
[2026-12-14T09:05:08Z] R copied 880b9846cbe422d9c81871ceab7a00050869b656523fe68125684e278b83597e /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--tz61-rt.json
[2026-12-14T09:05:08Z] R copied c5d75f08b43b5c5b55e4c82ba1b2ab59c1604a046b8815110b64f82f68dd6e42 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--unit-state.json
[2026-12-14T09:05:08Z] R copied a914d3f5c2d277242861bf681649044104d4274471477eaa616c2ed5bdc09e7c /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--journal--2026-11-21.jsonl
[2026-12-14T09:05:08Z] R copied 77933a53aa3bcf174a8fbfafd6d1065feeabb9ee4c4eeaacccb0749efab6a70b /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--journal--2026-11-22.jsonl
[2026-12-14T09:05:08Z] R copied 5aac184a715196e43fc28c2f32d402d83606b9fd1faa1bf0ceed30aadf2102a6 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--polls--2026-11-21.jsonl.gz
[2026-12-14T09:05:08Z] R copied 493b9c9c230118edb1fa2f6d1a194e284dbffa6861ac2aa3f66a7a9f1aee0aa3 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--polls--2026-11-22.jsonl.gz
[2026-12-14T09:05:08Z] R copied de5d01a5368b3b6a1d70c438788ec3b239e2427788354fc5830512bc303c419a /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--select--1795219200.json
[2026-12-14T09:05:08Z] R copied 85441987d9bdc5c89df67688c38f2a187b08c49b0ecdf289bc39fd67fadf4b13 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--select--1795219200.replies.jsonl.gz
[2026-12-14T09:05:08Z] R copied 58adf28957f857b03de882bb8fe9100bff55fba76c97fd85bc8b8f9b5e42b1da /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--select--1795305600.json
[2026-12-14T09:05:08Z] R copied 0f0c6f7ba3921afac13ea08d34a5b5db3a2c2df49d328a7e3eb63378dc8e68b3 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--select--1795305600.replies.jsonl.gz
[2026-12-14T09:05:08Z] R copied e66d8b50bd0e585ce91d4e51e5085553ed09f0b506e37a34fb1cd06195fc7348 /root/btc-forensics/tz73-work--l1--var--lib--l1-bot--stops--stop-1795250209.json
[2026-12-14T09:05:08Z] R copied 79f324c447997df130403f13dbe450a38b394dc291f155bc769a1c63b5adc049 /root/btc-forensics/tz73-work--logs--01-selftest.log
[2026-12-14T09:05:08Z] R copied 8c4ddf2648843cc541ce225107f17e6f7d915540439e64efd9308c32af56ee08 /root/btc-forensics/tz73-work--logs--01-stage.log
[2026-12-14T09:05:08Z] R copied 15cc37dd4b2cfaf1dd40996eea32297dff1dfa2b0d754feb55f8cc75e2a9b210 /root/btc-forensics/tz73-work--logs--02-fingerprint.log
[2026-12-14T09:05:08Z] R copied 4824035d01220e2731bcefa1a7c13bf2b4359966d14cebac1dc269fa9e9d1d26 /root/btc-forensics/tz73-work--logs--03-host-gate.log
[2026-12-14T09:05:08Z] R copied 365bfb1799f0257b7e6608a32347271d43cbec2e57e17e42a4501788438c0511 /root/btc-forensics/tz73-work--logs--05-number.log
[2026-12-14T09:05:08Z] R copied 9542c31f373df6aa53b25550aa3dbe09f47dd42a172586971e56e165fab0f6a0 /root/btc-forensics/tz73-work--logs--05-refs.log
[2026-12-14T09:05:08Z] R copied 03dcb32003f016506e5feede3c03856f2192f7bf24b0d64912390b00ae1cad4a /root/btc-forensics/tz73-work--logs--06-live.log
[2026-12-14T09:05:08Z] R copied 9037de13b9e9147c960036da84936a5bfbd1f6a82e04d267142a2a28ea21db16 /root/btc-forensics/tz73-work--logs--31-branch.log
[2026-12-14T09:05:08Z] R copied 22ede5ca971e2d0eb2663e10d0d6992483d73023a84cb21930628f22dfb183df /root/btc-forensics/tz73-work--logs--31-pr.log
[2026-12-14T09:05:08Z] R copied ce1d58e29181d350ab8414eca118c294813b8ec64714f50228078fff0e535a7c /root/btc-forensics/tz73-work--logs--32-selftest.log
[2026-12-14T09:05:08Z] R copied c19aa1bdc241a1373d50d6c4f6fead82f6d8a7c6687a026b75a05d54d94b9591 /root/btc-forensics/tz73-work--logs--33-reclaim-scratch.log
[2026-12-14T09:05:08Z] R copied 8a2ddb19663a6e0fa70d15b1895212bb50ef9dfbdfa54b33fb9c0ac0e111e15e /root/btc-forensics/tz73-work--logs--33-scratch.log
[2026-12-14T09:05:08Z] R copied 8b27c95f8f2c93587ecab380f53232f56b4933f47777d18537d90853be940a15 /root/btc-forensics/tz73-work--logs--34-key-before.log
[2026-12-14T09:05:08Z] R copied 46cbbc3b2fc9fb90508222a8232ac6c295e7b8bdbc388b1a8638e59b3156240f /root/btc-forensics/tz73-work--logs--34-page.log
[2026-12-14T09:05:08Z] R copied 5640be23f5fba0fe74ed2f6b0631705161ed668a569186b76a5e4fc360bb11f3 /root/btc-forensics/tz73-work--logs--35-wait.log
[2026-12-14T09:05:08Z] R copied bdbf00413f63d19ebf49273adea21cd962f03d4abdd967b405e701636ebdac69 /root/btc-forensics/tz73-work--logs--36-revlog.log
[2026-12-14T09:05:08Z] R copied be10245cad7526d8d792ec386122702d698bb2f8de96d002e73185a6f47d565b /root/btc-forensics/tz73-work--logs--37-key-after.log
[2026-12-14T09:05:08Z] R copied e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 /root/btc-forensics/tz73-work--logs--38-copy.log
[2026-12-14T09:05:08Z] R copied 4f6d074d518f1aa7039ec25af99ca9aa3ef6c5c71bfc390f04238854a646045f /root/btc-forensics/tz73-work--logs--38-inventory.log
[2026-12-14T09:05:08Z] R copied 4000ccc488f60ad2c6c3f24c900fe9f722952153cdfce4a273f772ca4554c6e6 /root/btc-forensics/tz73-work--logs--38-room.log
[2026-12-14T09:05:08Z] R copied 10bead4fca8478bd8190c5305b5b8c3fa4a3ef85cb8be0dc09540efcf4931181 /root/btc-forensics/tz73-work--logs--38-verify.log
[2026-12-14T09:05:08Z] R copied 0780db511c2449c620cec364dcb136bc88b388b18551a926877e0774ceaa2f1a /root/btc-forensics/tz73-work--logs--39-forget.log
[2026-12-14T09:05:08Z] R copied 2a2ceb77dd94a7f3d8db7942d7818ac78f46e6c5de5e9415f25ab77710fa2042 /root/btc-forensics/tz73-work--logs--39-host-after.log
[2026-12-14T09:05:08Z] R copied 67b19f795fc6e1ca3330ae2a9aef807f8e254995990dcf33999c30b1677e8172 /root/btc-forensics/tz73-work--logs--39-remove.log
[2026-12-14T09:05:08Z] R copied e3e9a66d284b4c355c448e15d7b41dd06a540b44ce25fa0cefd2e456d01f1ec7 /root/btc-forensics/tz73-work--logs--39-unkey.log
[2026-12-14T09:05:08Z] R copied dd0ec0c29717277d6bc8035aaa6122c1efa5a31ce96b6ef0d7c9e3ee5b568f38 /root/btc-forensics/tz73-work--logs--40-host.log
[2026-12-14T09:05:08Z] R copied 99884d35e0930db3b66958ce817f45be49cb6fed33f7752c3b60e23c14eed21b /root/btc-forensics/tz73-work--logs--40-print.log
[2026-12-14T09:05:08Z] R copied aa357c755cf066ab31f54d9cf852ec369441dd2de783f77ee6e6b71f8a3500ee /root/btc-forensics/tz73-work--logs--40-refs.log
[2026-12-14T09:05:08Z] R copied 6a061c6c7d3e5377471904d3145ca90332573cd7ae61ec2ae83eab2da7cbe59c /root/btc-forensics/tz73-work--logs--91-tmux.log
[2026-12-14T09:05:08Z] R copied 73fd0f6160eb1627a15589a081437f54ee5d826b987586c0f218541c7083dca0 /root/btc-forensics/tz73-work--stage--research--tz51-l1-account.py
[2026-12-14T09:05:08Z] R copied 9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a /root/btc-forensics/tz73-work--stage--research--tz73-sofia-retire.py
[2026-12-14T09:05:08Z] RECLAIM PASS: 53 files considered, 53 copied, 0 already held; the forensic store 3595 -> 3648 files
[2026-12-14T09:05:08Z] PEAK 31268864 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
tz73-work exit=1
/root/btc-5m-twap       98b2cfc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

## 3. Publication

- **Branch** `tz-73-sofia-retire`, commit `b02ddc740138d79dacc30885ce3d655c1005b024`, one file,
  `research/tz73-sofia-retire.py`, 2,244 lines, SHA-256 `9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a`;
  pushed before any run a Validation row compares. **Pull request #70**, open, not merged by the Executor.
- **Release:** none — the TZ names none; L1's records went to the forensic store and to no Release (§2 item 10).
- **The report** — this file, straight to `main`.

Contract §4.2's separation self-check, verbatim:

```text
$ git rev-list origin/main | grep -c b02ddc740138d79dacc30885ce3d655c1005b024
0
$ git diff --name-only origin/main origin/tz-73-sofia-retire
research/tz73-sofia-retire.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(exit=1)
```

The first line is `0`: the implementation is not on `main`. The second names the implementation's one file. The third prints nothing.

## 4. Gate

### 4.1 Before the work — §0

| gate | reading | verdict |
|---|---|---|
| FINGERPRINT | `FINGERPRINT PASS: revision 2026-12-13-c; anchors 6 of 6, 4 re-derived; rows 95: frozen 92 of 92 equal, tracked 2, reported 1; literals 9 of 9 equal` | PASS |
| H1 to H7, memory, disk | §2.1 | PASS, 9 of 9 |
| NUMBER, the branch absent | `NUMBER PASS - 2 of 2`; `REFS 382 lines; refs/heads/tz-73-sofia-retire absent` | PASS |
| G-LIVE-SELFTEST | `SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0` | PASS |
| LIVE HOST GATE | LH1 to LH5 PASS; `HOST before PASS: 27 of 27`; `B-LIVE-0 exit=0` | PASS |

### 4.2 The self-tests

`SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0` — §0.1 (stage), §3.2 (worktree), B-LIVE-0 (live host).

### 4.3 The revocation

| gate | reading | verdict |
|---|---|---|
| **G-PAGE** | `PAGE …: status 200, 11846 bytes, sha256 f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528`; `page exit=0` | **PASS** |
| **G-ACTS** | `KEY before read 1: acts, 0 open orders on the first page`; `G-ACTS PASS: the session key acts for the wallet at read 1` | **PASS** |
| **G-RELAYER** | `G-RELAYER PASS: the relayer accepted the revocation in run(s) [2] of 2` (run 2, status `FENCED`; every run ended) | **PASS** |
| **G-REFUSED** | `KEY after read 1: refused, 403`; `read 2: refused, 403`; `G-REFUSED PASS: refused at 2 reads in a row, the last read 2`; `key after exit=0` | **PASS** |
| **G-REVOKE** | G-ACTS, G-RELAYER and G-REFUSED, 3 of 3 | **PASS** |

Beside them, deciding no gate: run 2's transaction **not confirmed** by TZ-51's wait (`TimeoutError … after 100 polls
(200s)`); TZ-51's own `G-AUTH revoke` line **not printed** in either run (both ended in an exception); the relayer's
status `FENCED`; the account record's `revoked_at` **not recorded** (`TZ-51's revoked_at recorded: False` at `key
after`).

### 4.4 The retirement

| gate | reading | verdict |
|---|---|---|
| **G-COPY** | `VERIFY the copy: 30 entries, 22 files, 9236310 bytes; the inventory: 30 entries, 22 files, 9236310 bytes`; `G-COPY PASS: 0 missing, 0 extra, 0 differing` | **PASS** |
| **G-REMOVE** | the four credentials overwritten with zeros (`67`, `105`, `47`, `10` bytes); `G-REMOVE PASS: 10 of 10` | **PASS** |
| **HOST after** | `HOST after PASS: 14 of 14` | **PASS** |
| **G-UNKEY** | `UNKEY lines removed 1; root's authorized keys now 0, the file absent; others kept: []`; `G-UNKEY PASS` | **PASS** |
| **G-SHUT** | `G-SHUT the live host refuses the Executor's key: PASS (ssh exit 255)` | **PASS** |
| **G-FORGET** | `G-FORGET PASS: 6 of 6` | **PASS** |

`B-RETIRE exit=0`.

### 4.5 After

| gate | reading | verdict |
|---|---|---|
| **G-PRINT** | `G-PRINT address grep exit=1`; `G-PRINT IPv4 grep exit=1` | **PASS** |
| B-TMUX | `a server stands`, `kill-server exit=0`, `socket exit=1` | socket removed |
| RECLAIM | `RECLAIM PASS: 53 files considered, 53 copied, 0 already held; the forensic store 3595 -> 3648 files`; `tz73-work exit=1`; worktrees the primary checkout and `/root/btc-recorder-svc` | **PASS** |

**§1.7's row: G-REVOKE PASS — retired.** The Boss lets the term lapse, or cancels the server, after the verdict.

## 5. Validation

| V | expected | read | asserted |
|---|---|---|---|
| V1 | two lines at §0.1's table | `2244 128089 9c25eb9a…`, `3306 187351 73fd0f61…` | yes, the script's asserts |
| V2 | `FINGERPRINT PASS: …` | as expected | yes |
| V3 | H1 to H7, memory, disk | 9 of 9; free over the floor `6,591,290,368` | yes |
| V4 | `NUMBER PASS - 2 of 2`; branch absent | as expected | yes |
| V5 | live `SELFTEST PASS: 83 …`; LH1–LH5; `HOST before PASS: 27 of 27`; `B-LIVE-0 exit=0` | as expected | yes |
| V6 | one file; `--numstat` `2244 0`; PR opened | `2244	0	research/tz73-sofia-retire.py`; PR #70 | yes |
| V7 | `SELFTEST PASS: 83 checks, 83 passed; refused by the hook: 0`, both | both | yes |
| V8 | each directory named; each removed `exit=1` | three earlier directories, each `exit=1` | yes |
| V9 | `G-PAGE PASS`, `page exit=0`; G-ACTS read | `G-PAGE PASS`; `G-ACTS PASS` at read 1 | G-PAGE yes |
| V10 | B-WAIT's reads; G-RELAYER; handed again | run 1 FAIL / yes; run 2 PASS / no | read |
| V11 | G-REFUSED; `key after exit=` | `G-REFUSED PASS`, `key after exit=0` | read |
| V12 | G-REVOKE and §1.7's row | PASS; retired | read |
| V13 | B-RETIRE's lines | `INVENTORY PASS`, `ROOM PASS`, `G-COPY PASS: 0 missing, 0 extra, 0 differing`, `G-REMOVE PASS: 10 of 10`, `HOST after PASS: 14 of 14`, `G-UNKEY PASS`, G-SHUT `PASS (ssh exit 255)`, `G-FORGET PASS: 6 of 6`, `B-RETIRE exit=0` | yes |
| V14 | both `exit=1` | both `exit=1` | yes |
| V15 | §0.3 again; refs with the branch | 385 lines, `refs/heads/tz-73-sofia-retire` at `b02ddc7` | recorded |
| V16 | every `PEAK`: capture host under `50,000,000`; live host printed | capture host: max `45,432,832` (`selftest`, §0.1); live host: `selftest` `45,805,568`, `key before` `87,396,352`, `key after` `88,961,024`, others `29,163,520` to `33,878,016` | recorded |
| V17 | `socket exit=1`; `RECLAIM PASS`; `tz73-work exit=1`; worktree list | `socket exit=1`; `RECLAIM PASS`; `tz73-work exit=1`; the worktree list holds `/root/btc-5m-twap` and `/root/btc-recorder-svc` alone | yes |

## 6. What could not be implemented as written

1. **B-REVOKE ran twice.** Run 1 was refused by the relayer, `deadline too soon`. The Boss signed about 293 s after
   the link, and the relayer would not accept the roughly 307 s of validity left on TZ-51's 600 s deadline. `revlog`
   read `handed to the Boss again: yes`, so by §3.5 the Executor asked once in Russian, set B-WAIT to `N=2` and handed
   the line again. **Added to the TZ's Russian text:** one explanation of the refusal, advice to sign within 1–2
   minutes of the link appearing and to open MetaMask before pasting the line, and the text's own steps numbered.
   The line itself was unchanged. The relayer's minimum remaining deadline is not known. 293 s was too late and about
   91 s (run 2) was in time [not measured beyond these two points].
2. **The Boss's message during run 2.** While run 2 was polling the relayer's transaction, the Boss sent a screenshot
   and asked to do it "in a simplified form without the extra restrictions". The Executor read B-REVOKE's log, which
   showed the relayer had already accepted, and told the Boss so. It changed nothing of the TZ: contract §2 gives the
   Boss routing actions only.
3. **TZ-51's flow ended in an exception in both runs**, and so wrote no `G-AUTH revoke` line and no `revoked_at`.
   Run 2's wait on the relayer's transaction timed out after 100 polls. The revocation is read by G-REFUSED, as §1.3
   decided. The copied account record holds no `revoked_at`.
4. **B-TMUX found a server standing**, which §9 says the report names: the Boss's window of run 2 had not closed by
   the time B-TMUX ran. It was ended there.
5. **§0.1:** the script ran verbatim, with its output redirected into `logs/01-stage.log` by the session command that
   carried it. That command also carried a stray no-op heredoc into `/dev/null` before the script. It wrote nothing
   and ran nothing.
6. **B-RECLAIM-SCRATCH:** the block's placeholders were filled with the three directories `scratch` named earlier,
   written through shell variables. `scratch` read each `earlier` directory as holding nothing to keep, and `reclaim`
   read `RECLAIM PASS: 0 files considered, 0 copied`.
7. **`refs`** printed `382` lines where map §1 read `383` on 2026-12-13. This is printed, not gated; the branch was
   absent, which is the assert.
8. **The pull request's body** is the Executor's own two lines. The TZ names the title alone. **The dictated commit
   message** carries no attribution trailer, as written in §3.1.
9. **Where the map §7 items the header names were read:** the items the run turned on were read in full (189, 228, 240
   and 246 to 251), but not every one of the header's 32 items and §6 rows. `fingerprint` asserted the map's bytes.
