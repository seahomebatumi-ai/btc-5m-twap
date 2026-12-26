# TZ-92 report — SE2's gate: in Polymarket's daily "up or down" markets on single stocks, buying the side that the stock's own price in dollars says is too cheap, held to settlement — **UNDECIDABLE; a paper run on today's books comes next**

**For the Boss:**

1. **The reading is UNDECIDABLE, and the money is two cents a share or more: no order; the rule is run on paper on today's books, its gate fixed before its first date** (TZ §1.6, second row).
2. **The rule made 48 purchases, 40 won, +10.4911 cents a share after the fee, and 18 of the 23 dates that hold a purchase stood above zero.** Its t is 1.587 where the gate asks 2.405.
3. **Your next action:** send the Architect `DONE TZ-92`, and no report. Pull request #92 is merged only after the Architect's verdict.

**Status: executed whole.** On the capture host, 2026-12-26: `ready=1` at 11:47:30 UTC in the log's read, B-RUN from 11:48:53 to 11:56:41, one run, no block run twice. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in no repository file, by the session's standing instruction. Every figure is quoted from a line the instrument printed; where one is the Executor's own count, it says so.

## 0. Fingerprint

**Map revision read:** `2026-12-26-c`. **Anchors read from map §0, each the TZ header's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`; `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6`. Primary checkout at `main` `e530ac5`. `logs/02-fingerprint.log`, its first line and its last two:

```
[2026-12-26T11:48:09Z] SYSTEM-MAP.md 1462 lines sha256 1e2be51af0313047b98a667be68f81413c3b9aaf26e5447d7e552efa89f0f44a, revision ['2026-12-26-c']; the least this TZ asks 2026-12-26-c
[2026-12-26T11:48:09Z] FINGERPRINT PASS: revision 2026-12-26-c; anchors 6 of 6, 4 re-derived; 126 rows, frozen 123 of 123 equal
[2026-12-26T11:48:09Z] PEAK 41488384 bytes; refused by the hooks 0; exit 0
```

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,462 | 745,629 | `1e2be51af0313047b98a667be68f81413c3b9aaf26e5447d7e552efa89f0f44a` | reported |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11,255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | frozen equal |
| `research/twap-divergence.py` | 1,135 | 50,928 | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` | frozen equal |
| `research/selftest-twap-divergence.py` | 376 | 16,736 | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` | frozen equal |
| `research/tz02-distribution.py` | 334 | 14,511 | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` | tracked |
| `research/pfair.py` | 441 | 19,357 | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` | frozen equal |
| `research/selftest-pfair.py` | 619 | 32,559 | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` | frozen equal |
| `research/tz06-calibration.py` | 577 | 27,138 | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` | frozen equal |
| `research/tz07a-variance-time.py` | 623 | 28,414 | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` | frozen equal |
| `research/tz07b-settlement-dispersion.py` | 515 | 24,926 | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` | frozen equal |
| `research/tz08a-out-of-sample.py` | 745 | 38,822 | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` | frozen equal |
| `research/tz09-disk-inventory.py` | 894 | 41,004 | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` | frozen equal |
| `research/tz10b-sigma-or-link.py` | 1,224 | 61,018 | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` | frozen equal |
| `research/tz11a-student-link.py` | 1,231 | 64,732 | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` | frozen equal |
| `research/tz12-sized-gate.py` | 1,157 | 61,637 | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` | frozen equal |
| `research/tz13-sized-gate-test3.py` | 1,074 | 53,901 | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` | frozen equal |
| `research/tz14-quote-inventory.py` | 2,124 | 109,972 | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` | frozen equal |
| `research/tz15-phase2-gate.py` | 1,517 | 73,799 | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` | frozen equal |
| `research/tz16a-phase2-decisive-gate.py` | 2,198 | 111,192 | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` | frozen equal |
| `research/tz17-settlement-chain.py` | 1,102 | 38,622 | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` | frozen equal |
| `research/tz18a-chainbook-capture.py` | 1,683 | 69,517 | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` | frozen equal |
| `research/tz20-capture-under-systemd.py` | 771 | 36,528 | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` | frozen equal |
| `research/tz21-recorder-memory.py` | 1,284 | 59,009 | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` | frozen equal |
| `research/tz23-maker-m0.py` | 1,184 | 54,885 | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` | frozen equal |
| `research/tz24-nesting-b2.py` | 1,535 | 76,142 | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` | frozen equal |
| `research/tz26-nesting-b3-capture.py` | 2,492 | 118,466 | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` | frozen equal |
| `research/tz27-pairbook-archive.py` | 2,078 | 106,284 | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` | frozen equal |
| `research/tz28-pairbook-archive-timer.py` | 1,438 | 74,576 | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` | frozen equal |
| `research/tz29-maker-m0-second-look.py` | 1,225 | 68,959 | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` | frozen equal |
| `research/tz30-nesting-b3-measure.py` | 2,518 | 131,119 | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` | frozen equal |
| `research/tz31-who-earns.py` | 1,523 | 84,775 | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` | frozen equal |
| `research/tz32-our-quoting.py` | 2,576 | 138,209 | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` | frozen equal |
| `research/tz33-reward-book-capture.py` | 3,542 | 175,160 | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` | frozen equal |
| `research/tz34-rewardbook-archive-timer.py` | 1,791 | 99,388 | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` | frozen equal |
| `research/tz35-advisor-deploy.py` | 802 | 42,049 | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` | frozen equal |
| `research/tz36-advisor-trust.py` | 582 | 32,925 | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` | frozen equal |
| `research/tz37-capital-allocation.py` | 808 | 51,269 | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` | frozen equal |
| `research/tz38-adv3-pit-validation.py` | 1,782 | 90,181 | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` | frozen equal |
| `research/tz39-advisor-checks.py` | 1,139 | 73,892 | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` | frozen equal |
| `research/tz40-advisor-strong.py` | 1,436 | 95,474 | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` | frozen equal |
| `research/tz42-advisor-registry.py` | 2,088 | 134,077 | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` | frozen equal |
| `research/tz43-l0-our-quote.py` | 3,056 | 152,905 | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` | frozen equal |
| `research/tz44-l0-inputs-release.py` | 1,616 | 90,703 | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` | frozen equal |
| `research/tz45-l0-rule-w.py` | 4,299 | 233,655 | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` | frozen equal |
| `research/tz46-capture-room.py` | 1,644 | 88,254 | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` | frozen equal |
| `research/tz49-live-host.py` | 2,127 | 113,254 | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` | frozen equal |
| `research/tz53-l1-account.py` | 3,324 | 188,378 | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` | frozen equal |
| `research/tz54-liq-guard.py` | 3,323 | 188,349 | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` | frozen equal |
| `research/tz55-liq-guard-v2.py` | 3,323 | 188,383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | frozen equal |
| `research/tz66-liq-guard-v3.py` | 3,323 | 188,377 | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` | frozen equal |
| `research/tz68-liq-guard-v3-clean.py` | 3,323 | 188,399 | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` | frozen equal |
| `research/tz69-liq-guard-v3-panel.py` | 3,323 | 188,399 | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` | frozen equal |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` | frozen equal |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` | frozen equal |
| `research/tz60-k0-poly-third-look.py` | 1,242 | 70,681 | `0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf` | frozen equal |
| `research/tz61-v2-round-trip.py` | 1,670 | 91,355 | `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f` | frozen equal |
| `research/tz73-sofia-retire.py` | 2,244 | 128,089 | `9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a` | frozen equal |
| `research/tz70-capture-host-ssh.py` | 2,256 | 117,502 | `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` | frozen equal |
| `research/tz74-pm0-maker.py` | 1,097 | 64,937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` | frozen equal |
| `research/tz75-pm1-weather.py` | 1,191 | 70,766 | `a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1` | frozen equal |
| `research/tz70a-capture-host-ssh.py` | 979 | 56,134 | `7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4` | frozen equal |
| `research/tz77-km1-v4.py` | 1,463 | 80,399 | `16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a` | frozen equal |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` | frozen equal |
| `research/tz79-gf1-unit.py` | 209 | 9,191 | `83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9` | frozen equal |
| `research/tz80-wx1-paper.py` | 106 | 4,607 | `11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4` | frozen equal |
| `research/wx1-paper.py` | 1,609 | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` | frozen equal |
| `research/tz81a-wx1-past.py` | 1,197 | 68,123 | `9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48` | frozen equal |
| `research/tz82-wx2-unit.py` | 61 | 2,950 | `0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e` | frozen equal |
| `research/tz83-eq0-quakes.py` | 974 | 54,550 | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` | frozen equal |
| `research/tz83-shocks.txt` | 1,359 | 56,163 | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` | frozen equal |
| `research/tz83a-eq0-quakes.py` | 303 | 15,682 | `bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52` | frozen equal |
| `research/tz84-live-records.py` | 1,175 | 60,411 | `c1361681aebb9be4c9acf0ed20b8f6b6c40ee945da8b8fe2f1dfa6869bf2eb9c` | frozen equal |
| `research/tz86-gf1-read-host.py` | 62 | 2,987 | `0df021f80185e83b8caa096b45fc99d9893b0839090af5b4bef99e1dba394114` | frozen equal |
| `research/tz87-ng0-natgas-follow.py` | 975 | 59,271 | `534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474` | frozen equal |
| `research/tz88-te0-truev.py` | 1,259 | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` | frozen equal |
| `research/tz90b-se0-stocks.py` | 1,328 | 80,020 | `908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6` | frozen equal |
| `research/tz89-te1-unit.py` | 62 | 2,988 | `022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0` | frozen equal |
| `research/wx1-model.txt` | 390 | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` | frozen equal |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` | frozen equal |
| `research/tz59-k2-unit.py` | 537 | 25,600 | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` | frozen equal |
| `research/tz62-km0-maker.py` | 895 | 50,054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` | frozen equal |
| `research/tz63a-k2-balance.py` | 793 | 40,440 | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` | frozen equal |
| `docs/l1-sign.html` | 218 | 11,846 | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` | frozen equal |
| `research/recorder/recorder.py` | 651 | 27,821 | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` | frozen equal |
| `research/recorder/config.py` | 112 | 4,773 | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` | frozen equal |
| `research/recorder/manifest.py` | 254 | 10,002 | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` | frozen equal |
| `research/recorder/analyze.py` | 813 | 34,705 | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` | frozen equal |
| `research/recorder/probe.py` | 227 | 9,324 | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` | frozen equal |
| `research/recorder/selftest.py` | 573 | 30,591 | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` | frozen equal |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` | frozen equal |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` | frozen equal |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` | frozen equal |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` | frozen equal |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` | frozen equal |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` | frozen equal |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` | frozen equal |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` | frozen equal |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` | frozen equal |
| `deploy/systemd/l1-bot.service` | 29 | 1,014 | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` | frozen equal |
| `engine/l1-bot.py` | 3,656 | 188,968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` | frozen equal |
| `deploy/systemd/liq-guard.service` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | frozen equal |
| `guard/liq-guard.py` | 4,693 | 266,328 | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` | frozen equal |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen equal |
| `engine/k2-bot.py` | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` | frozen equal |
| `engine/km1-bot.py` | 4,127 | 249,043 | `184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2` | frozen equal |
| `engine/gf1-bot.py` | 2,422 | 145,881 | `8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf` | frozen equal |
| `engine/wx2-bot.py` | 2,648 | 157,419 | `14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f` | frozen equal |
| `engine/kalshi-attest.py` | 409 | 18,997 | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` | frozen equal |
| `engine/te1-bot.py` | 1,985 | 122,430 | `b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e` | frozen equal |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` | frozen equal |
| `research/tz71a-km1-v2.py` | 1,046 | 58,211 | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` | frozen equal |
| `research/tz72-km1-v3.py` | 1,063 | 59,536 | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` | frozen equal |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` | frozen equal |
| `deploy/systemd/gf1-bot.service` | 33 | 1,402 | `013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2` | frozen equal |
| `deploy/systemd/wx1-paper.service` | 30 | 1,116 | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` | frozen equal |
| `deploy/systemd/wx2-bot.service` | 33 | 1,444 | `38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad` | frozen equal |
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` | frozen equal |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` | frozen equal |
| `deploy/systemd/live-records.service` | 23 | 990 | `8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332` | frozen equal |
| `deploy/systemd/live-records.timer` | 14 | 495 | `8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db` | frozen equal |
| `deploy/systemd/te1-bot.service` | 33 | 1,443 | `dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897` | frozen equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

### The gates before the work

`logs/00-ready.log`:

```
ready=1 ; map ['2026-12-26-c']; 7944368128 bytes free on /var/lib, 6101691000 needed; MemAvailable 173158400, 157499106 needed; 2026-12-26T11:47:30Z
```

`logs/01-stage.log`:

```
/root/tz92-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz92-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz92-work/stage/research/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
/root/tz92-work/stage/research/tz90b-se0-stocks.py 1328 80020 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6
/root/tz92-work/stage/research/tz92-se2-stocks.py 929 58342 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60
```

`logs/01-library.log`:

```
[2026-12-26T11:47:47Z] LIBRARY PASS: DuckDB 2.0.1, sha256 39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647
[2026-12-26T11:47:47Z] PEAK 80687104 bytes; refused by the hooks 0; exit 0
```

`logs/01-selftest.log`, its last two lines, which decide:

```
[2026-12-26T11:48:09Z] SELFTEST PASS: 31 checks
[2026-12-26T11:48:09Z] PEAK 110211072 bytes; refused by the hooks 0; exit 0
```

`logs/03-host-gate.log`:

```
Sat Dec 26 11:48:09 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     190388 kB
SwapTotal:       3174396 kB
SwapFree:        2504744 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7873437696
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4509
1
/root/btc-5m-twap       e530ac5 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/376a7096-b353-4903-a71a-08b29785a25c/scratchpad
total 40
drwx------  8 root root  4096 Dec 26 11:46 .
drwx------ 57 root root 12288 Dec 25 19:59 ..
drwx------  3 root root  4096 Dec 25 19:59 32866568-b998-4878-857a-68e4c1d7da86
drwx------  4 root root  4096 Dec 26 11:46 376a7096-b353-4903-a71a-08b29785a25c
drwx------  5 root root  4096 Dec 25 20:01 76321735-4daf-5544-b9d2-6009dcb6874c
drwx------  3 root root  4096 Dec 26 07:05 d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5
drwx------  4 root root  4096 Dec 26 07:03 ea4e7249-b44b-486d-b36f-7b9c0cf206e4
drwx------  3 root root  4096 Dec 26 07:05 ecba897e-5527-475a-957a-cd6dc18cd2f2
```

H1 one path; H2 `/dev/vda2`, `31612203008`, the start record counted `10`; H3 `3.12.3`; H4 `1`; `avail` `7873437696` of `6,101,691,000` asked; `MemAvailable` `190388` kB, `194,957,312` bytes, of `157,499,106` asked, on the first read. `logs/05-number.log` and `logs/05-refs.log`, which prints no ref:

```
[2026-12-26T11:48:10Z] origin/main e530ac5829212e258096289d3623d677f869ed8f: 214 paths under CryptoTZ/ and CryptoReports/; of the number TZ-92-: ['CryptoTZ/TZ-92-se2-stocks-past.md'] and []
[2026-12-26T11:48:10Z] NUMBER PASS - 2 of 2
[2026-12-26T11:48:10Z] PEAK 38154240 bytes; refused by the hooks 0; exit 0
refs exit=0
```

## 1. Input

**Read:** the TZ and the map at `main` `e530ac5`; anonymously, DuckDB's wheel from `files.pythonhosted.org`, Gamma's listings from `gamma-api.polymarket.com`, Binance's monthly files from `data.binance.vision` — `80` files, `2` of them absent there — and two assets of TZ-90b's Release; **with the key in `/root/pmdata.key`, `584` books from `api.pmdata.dev`, `584` of the `600` files spent**, each asked for once. The markets, prices and books were all collected in this run; the rehearsal's old states are TZ-90b's own, out of its Release.

**The purchases' own times and sizes and the archive's books stay on this host:** `run/census-kalshi.jsonl`, SHA-256 `e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90`, and `tz92-books.tar`, `584` books, `451,911,680` bytes, SHA-256 `e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4`.

**The files, by SHA-256,** under `/root/tz92-work/`; the staged code is §0.1's. The books' own files under `l2/` are not listed one by one: `tz92-books.tar` holds them, and `tz92-files.jsonl.gz` names each with its bytes and SHA-256. Every log is kept in the forensic store as `tz92-work--logs--<name>`.

| file | bytes | SHA-256 |
|---|---|---|
| `closes.jsonl.gz` | 1,702,670 | `6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09` |
| `logs/00-ready.log` | 149 | `3300457199825a7330ada87f6f12e2669ba8e4d287bf1711bc6f661f5ae1f02a` |
| `logs/01-library.log` | 198 | `d4d78e91b3471c65159b2eb957326f872bc3c231a4f41092ef026b5d880499a7` |
| `logs/01-selftest.log` | 25,649 | `b0487f0be644f79d19f92a1bd9244477e85d958af23f76ef3e18683d9e97b4ac` |
| `logs/01-stage.log` | 636 | `8a649d7803686eb1d8b32d4411c9a232e8a8282628693097f33f7422cba02a73` |
| `logs/02-fingerprint.log` | 22,801 | `a4109a1dd62795b5e0a6bf5a73eadeefee6bc10900cc54c0aa35b0dda7580a5d` |
| `logs/03-host-gate.log` | 1,067 | `860bddf989ec046a75abcf624d097be024e7860276070d5975b2c7ea83f69d34` |
| `logs/05-number.log` | 309 | `1968532a08181583930990d6355756f407658c9c67e849cd1bca7816231987fa` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,910 | `9e192d3ed9f62524d48fe133ce2a618aa3d968085006a65d36d3b85411916f88` |
| `logs/31-pr.log` | 66 | `51acff433e49d47a3d649ec74be8d752e599f9d3d42eab344b560529c2420db2` |
| `logs/32-reclaim-scratch.log` | 590 | `e887c0b51962b5eb1477ef2241cda4c641d814fdf409ef44b8ff0888e0d2bd3b` |
| `logs/32-scratch.log` | 1,048 | `c6a4051386994e22a818cbf0973e04f7a8ceafa9c9749d8c41f2c1474f2a7313` |
| `logs/33-run.log` | 42,410 | `b6b37a470a9344fa34523d11eadb6f0c8ff1f4279f34593532a12b2079499d70` |
| `logs/34-upload.log` | 124 | `d8b636e31422d3845773937324483594bda06cfdfa8b8afd2e010b61e1bac7b4` |
| `logs/34-verify.log` | 1,809 | `59ef2966776669e9d658dfce0d5ae26f98fc16026e230cd94a713dc1f7fa02f8` |
| `logs/35-host.log` | 463 | `48535c0045cb535c7495f79063d9b578de4ab636edc779435dfcc52dd1fe1e93` |
| `logs/35-refs.log` | 142 | `c6a01b6bc445feec6ff10f37215cbdc7818a245101598749160b47b663f14edd` |
| `old/census-kalshi.jsonl` | 4,125 | `86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e` |
| `old/states/2026-06-02T00.jsonl.gz` | 161,588 | `94fcb740da4257f7928b21b75248df4dbdaef5a00ffc91bb4876d70f9146c1a9` |
| `read-ledger.jsonl` | 1,709 | `904d03d0e257943184f8aecfd94506dba8c39dd796046d24e43e16b5b9e25287` |
| `recensus/census-kalshi.jsonl` | 144,719 | `e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90` |
| `recensus/frame-kalshi.jsonl` | 212,281 | `df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21` |
| `rehearsal/census-kalshi.jsonl` | 4,125 | `86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e` |
| `rehearsal/frame-kalshi.jsonl` | 5,147 | `2e00c4d56f778164795e018bc70592667f6c649fdf6f824122dd79a6208bfac2` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 46,897 | `322ef4148223dd907a72ddc4d6faa5198bf18058218cafc450be4da3a863922a` |
| `rehearsal/raw-frame-kalshi.jsonl.gz.idx` | 87 | `ebfb36df1b8bc3307f29364ecf3e8d2b857d5da2902ac881605f05d95da4c9a7` |
| `rehearsal/rehearsal.json` | 352 | `5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264` |
| `rehearsal/states/2026-06-02T00.jsonl.gz` | 180,278 | `01425486c44d964ebea3ae7d253053959049fcb4670e37f8c13a856f5d8dd197` |
| `release-notes.md` | 583 | `8918ad72ad1b6eeb02cf8c5e6666bf63eb2381124d9a54d686cd810038dd8cfa` |
| `release-set.json` | 1,044 | `f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404` |
| `release/tz92-closes.jsonl.gz` | 1,702,670 | `6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09` |
| `release/tz92-files.jsonl.gz` | 29,763 | `e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170` |
| `release/tz92-frame.jsonl.gz` | 77,603 | `b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca` |
| `release/tz92-raw-frame.jsonl.gz` | 374,328 | `935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838` |
| `release/tz92-rehearsal.json` | 352 | `5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264` |
| `release/tz92-score.json` | 13,497 | `2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b` |
| `run/census-kalshi.jsonl` | 144,719 | `e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90` |
| `run/files.jsonl` | 92,040 | `82476e2457342dbb93117776ef0bcb70cfc47dd9ac53d978529b09439b237e24` |
| `run/frame-kalshi.jsonl` | 212,281 | `df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21` |
| `run/raw-frame-kalshi.jsonl.gz` | 374,328 | `935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838` |
| `run/raw-frame-kalshi.jsonl.gz.idx` | 202 | `4280554083a47994959a9cf75c87511715db0c95337a184078eafd1a5f4423aa` |
| `run/score.json` | 13,497 | `2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b` |
| `run/states/2026-08-24T00.jsonl.gz` | 184,825 | `df2e907fed7425fb36d96a876108b92564cd1564819e8f54e58f05534d5f2cfd` |
| `run/states/2026-08-25T00.jsonl.gz` | 192,171 | `66b967254a8dcbde894dedd182be40bdc5983c91df7b956d44a7f330f6ccf7c1` |
| `run/states/2026-08-26T00.jsonl.gz` | 205,479 | `8c5efdf9c72c79cf7a493360fbd0a357452939e0d685e6d876a24c0f615ba116` |
| `run/states/2026-08-27T00.jsonl.gz` | 192,411 | `dfd03aa2da10d5642b31a7c2035d706663b4ce65ccf438c6567eb2dbe2636ffa` |
| `run/states/2026-08-28T00.jsonl.gz` | 185,118 | `632a8652fa758b16d5f30a02031af28181a11fda7a40c719f58afc496110e8b7` |
| `run/states/2026-08-31T00.jsonl.gz` | 197,390 | `45d09e612b20ebc2e1c9ee0173cc2ca00f4145fc6b4e532b96ce544bb721945a` |
| `run/states/2026-09-01T00.jsonl.gz` | 194,286 | `92469999a8e9071c25e6ddeb880417f357e1e4bb3ec7cccbbfb7d81c81dcd81e` |
| `run/states/2026-09-02T00.jsonl.gz` | 200,966 | `88a6e78aaf9e5501f6e8ccc9d97f308719297919fa14f2edee7a775520ec82cb` |
| `run/states/2026-09-03T00.jsonl.gz` | 114,746 | `9bfadfe152749e7fd6e532c4eb46f4d0d278fdb8ae8254bfc6c283836f0d4a90` |
| `run/states/2026-09-04T00.jsonl.gz` | 188,031 | `81858025d3733b048894df04ea07ac370e74e89b06de7675dcc2e3028ea8ca2f` |
| `run/states/2026-09-08T00.jsonl.gz` | 199,863 | `7264237bfa138b6c60dc011610aa4eb8a3eab9427225810f3e999dc6c0125141` |
| `run/states/2026-09-09T00.jsonl.gz` | 200,304 | `f8d59817e50f86ff24775653a42f8718dfbe65a0c2487c5dfe9603da691cdc8d` |
| `run/states/2026-09-10T00.jsonl.gz` | 208,802 | `e73d992507d7317838182e64f1e596a37ecf41794526382141af1f1e827684fd` |
| `run/states/2026-09-11T00.jsonl.gz` | 190,579 | `ff9673b37986446ba52a3c1dd7c31006b2c948d70bb5d71b42fc75f4e691df7c` |
| `run/states/2026-09-14T00.jsonl.gz` | 184,999 | `759d3d0b69b2e991c34e90bfb1e7285ab195a44b23856bea0ce44e0be0119377` |
| `run/states/2026-09-15T00.jsonl.gz` | 195,548 | `511a1d51ef917210fa202ed05dc9a89865f6989d442731bf89655147d80be983` |
| `run/states/2026-09-16T00.jsonl.gz` | 196,883 | `fa7084b510231d2a5ee06334733723deffe2f38ffcdff167b2cfe3969721acb2` |
| `run/states/2026-09-17T00.jsonl.gz` | 155,403 | `be0b17d81580af3c6da3edb6f2d167ec126525e672eb9147c04b7f19aa556f24` |
| `run/states/2026-09-18T00.jsonl.gz` | 177,466 | `01edb439997f84056e0ab965d0f3f8f16737973f080138cf7ecce4647b5c2681` |
| `run/states/2026-09-21T00.jsonl.gz` | 175,098 | `a74350e748829079fcd2ee42a8cfe571a04edc03bfcaef29c61d36d1ff8d4941` |
| `run/states/2026-09-22T00.jsonl.gz` | 208,373 | `102723b64e1e324cc1adc1eeb4254e84cef667527bcdbf89e9ebf038afcdcbf4` |
| `run/states/2026-09-23T00.jsonl.gz` | 189,496 | `5c616bddaeb93353ce8c4249abab647f8cc67617fc01768c731d66242034d0f9` |
| `run/states/2026-09-24T00.jsonl.gz` | 211,301 | `e8010c9c25935552cfae69bd29b20763f20bb06e51e739f92caf0e56d02f77c3` |
| `run/states/2026-09-25T00.jsonl.gz` | 200,111 | `17ebae6b0e09a42107ae8b89c634f9b68e5eb582e4f742b0732f1d12f0383432` |
| `run/states/2026-09-28T00.jsonl.gz` | 179,682 | `ca3824d6161f4e44498e34a47515a377a8ae863a4e8034be853dc7ff95bba9a4` |
| `run/states/2026-09-29T00.jsonl.gz` | 196,691 | `fa449bcfcb7a8ce1c78401f5f585168a724f0d4dad0c61af660eb5fcf4e8e873` |
| `run/states/2026-09-30T00.jsonl.gz` | 184,199 | `8363e2963e5871f6b039737a4e4de2567e434718f731518b05ca6894f987b02c` |
| `run/states/2026-10-01T00.jsonl.gz` | 205,155 | `4e181a88d8fdff94e59a1b051464c7af430b65870ff014c146f017567a8b14f9` |
| `run/states/2026-10-02T00.jsonl.gz` | 183,750 | `0eed97a764ae77114b35c7ab28bdbcf686631b55ece2b7672430155672f5c297` |
| `run/states/2026-10-05T00.jsonl.gz` | 184,177 | `f83e1740e1505ae25299af8457bd79f8deb93a37becd926f472ef379a446b202` |
| `run/states/2026-10-06T00.jsonl.gz` | 201,448 | `a5728802050d3f287a59ffc939cf0ad30be0d00c1be4a078f193f422fbe70e00` |
| `run/states/2026-10-07T00.jsonl.gz` | 173,789 | `ce45548e394d454ab611fcd2b0df748e457986e10181754d69d652fbd7ae8095` |
| `run/states/2026-10-08T00.jsonl.gz` | 171,547 | `1fb4f2ad11e2ee9de1abe1486cac4f4bd10e2e0fecfdb694e6402bbb42325bb4` |
| `run/states/2026-10-09T00.jsonl.gz` | 187,819 | `39a12081d376c41c92672ecb75234ab80a0b1ba561b727866562824979bce944` |
| `run/states/2026-10-12T00.jsonl.gz` | 188,203 | `338f20fb9ae4cf4c8f8b7b85e80f629b93a1f08c94b783e5880ddf65b3329804` |
| `run/states/2026-10-13T00.jsonl.gz` | 192,591 | `2c3f7f94404197bd68488e281daa5e767ad3a522cf3c5bc997b8c80677fd0090` |
| `run/states/2026-10-14T00.jsonl.gz` | 159,792 | `dfabbecb84fdafc5d949711cf0dff6234317ec06628f345ac0dd1c1370098a42` |
| `run/states/2026-10-15T00.jsonl.gz` | 185,340 | `49f5554d02b77539214584c7051355c524cc9b759a3f5b26c7ba46ae27944d36` |
| `scratchpad.path` | 80 | `e8d742d717b866b5e81eede6e0e5cdcd673228352e28035c8778b397f46538c2` |
| `spent.jsonl` | 79,051 | `4a9024606f978dc834c3e56089124241fe337f32d679ba834a01bb2ffe5032bb` |
| `state.json` | 659 | `5d043919607e5a0577e6562169ddcd592b1b99991dcb840187c1a4e5f167981a` |
| `tz92-books.tar` | 451,911,680 | `e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4` |
| `verify.json` | 1,943 | `2b88838ef5a0e074a9c7e2bb650eee75bcff4908e5c1b97734442e048338f502` |

## 2. Measurements

All of it from `logs/33-run.log`, line by line as printed.

### 2.1 The rehearsal

```
== rehearse 2026-12-26T11:48:53Z
[2026-12-26T11:48:53Z] read ledger: {"at": "2026-12-26T11:48:53Z", "at_ns": 1798285733778473200, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "rehearse"}
[2026-12-26T11:48:53Z] MemAvailable 287428608 bytes, floor 157499106; free 7837175808 bytes, gate 5661691000
[2026-12-26T11:48:55Z] wrote /root/tz92-work/rehearsal/frame-kalshi.jsonl 5147 bytes sha256 2e00c4d56f778164795e018bc70592667f6c649fdf6f824122dd79a6208bfac2
[2026-12-26T11:48:55Z] rehearsal frame: 14 markets; left out {}; 15 requests, 0 replayed; retries {}
[2026-12-26T11:48:55Z] rehearsal frame: markets by date {"06-02": 14}
[2026-12-26T11:50:46Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:50:48Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:50:48Z] wrote /root/tz92-work/old/census-kalshi.jsonl 4125 bytes sha256 86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e
[2026-12-26T11:50:48Z] G-REHEARSAL markets   14, the Architect's 14: equal
[2026-12-26T11:50:48Z] G-REHEARSAL looks     8322, the Architect's 8322: equal
[2026-12-26T11:50:48Z] G-REHEARSAL purchases 4, the Architect's 4: equal
[2026-12-26T11:50:48Z] G-REHEARSAL won       4, the Architect's 4: equal
[2026-12-26T11:50:48Z] G-REHEARSAL money     6848699/5000000, the Architect's 6848699/5000000: equal
[2026-12-26T11:50:48Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:50:56Z] books 2026-06-02: 14 of 14 markets, 7558158 bytes, 14 asked for, 11168 states, 8.2 s; 1 of 1; 14 of 600 files spent
[2026-12-26T11:50:56Z] rehearsal books: 14 held; by date {"06-02": 14}
[2026-12-26T11:50:56Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:50:56Z] wrote /root/tz92-work/rehearsal/census-kalshi.jsonl 4125 bytes sha256 86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e
[2026-12-26T11:50:56Z] rehearsal census: 14 markets, 1 of them without a chance; 11168 states, 8322 looks, 4 purchases
[2026-12-26T11:50:56Z] rehearsal census: 2026-06-02, label-free: {"breaks": 0, "files": 1, "lag_s": 2, "markets": 14, "purchases": 4, "sides": 28, "unrecorded_s": 0}
[2026-12-26T11:50:56Z] G-REHEARSAL the two archives: 8962 looks with an ask in the PMXT's, 8962 of them in PMData's too, 8959 of these asks equal, 8961 within a cent; of 7220 sizes both know 7209 equal; the rule buys 4 there and 4 here
[2026-12-26T11:50:56Z] wrote /root/tz92-work/rehearsal/rehearsal.json 352 bytes sha256 5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264
[2026-12-26T11:50:56Z] G-REHEARSAL PASS: 5 of 5 figures equal; the two archives agree
[2026-12-26T11:50:56Z] PEAK 106684416 bytes; refused by the hooks 0; exit 0
```

### 2.2 The frame

```
== frame 2026-12-26T11:50:56Z
[2026-12-26T11:50:56Z] read ledger: {"at": "2026-12-26T11:50:56Z", "at_ns": 1798285856938030897, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "frame"}
[2026-12-26T11:50:56Z] MemAvailable 266924032 bytes, floor 157499106; free 7827095552 bytes, gate 5661691000
[2026-12-26T11:50:59Z] wrote /root/tz92-work/run/frame-kalshi.jsonl 212281 bytes sha256 df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21
[2026-12-26T11:50:59Z] the set's frame: 570 markets; left out {}; 30 requests, 0 replayed; retries {}
[2026-12-26T11:50:59Z] the set's frame: markets by date {"08-24": 15, "08-25": 15, "08-26": 15, "08-27": 15, "08-28": 15, "08-31": 15, "09-01": 15, "09-02": 15, "09-03": 15, "09-04": 15, "09-08": 15, "09-09": 15, "09-10": 15, "09-11": 15, "09-14": 15, "09-15": 15, "09-16": 15, "09-17": 15, "09-18": 15, "09-21": 15, "09-22": 15, "09-23": 15, "09-24": 15, "09-25": 15, "09-28": 15, "09-29": 15, "09-30": 15, "10-01": 15, "10-02": 15, "10-05": 15, "10-06": 15, "10-07": 15, "10-08": 15, "10-09": 15, "10-12": 15, "10-13": 15, "10-14": 15, "10-15": 15}
[2026-12-26T11:50:59Z] G-FRAME PASS: 570 markets over 38 dates
[2026-12-26T11:50:59Z] PEAK 40378368 bytes; refused by the hooks 0; exit 0
```

### 2.3 The books and the census, by date

```
== census 2026-12-26T11:50:59Z
[2026-12-26T11:51:00Z] read ledger: {"at": "2026-12-26T11:51:00Z", "at_ns": 1798285860141350939, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "census"}
[2026-12-26T11:51:00Z] MemAvailable 275501056 bytes, floor 157499106; free 7826481152 bytes, gate 5661691000
[2026-12-26T11:51:00Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:51:06Z] books 2026-08-24: 15 of 15 markets, 4864655 bytes, 15 asked for, 11418 states, 6.3 s; 1 of 38; 29 of 600 files spent
[2026-12-26T11:51:13Z] books 2026-08-25: 15 of 15 markets, 5722662 bytes, 15 asked for, 11658 states, 7.0 s; 2 of 38; 44 of 600 files spent
[2026-12-26T11:51:21Z] books 2026-08-26: 15 of 15 markets, 7435113 bytes, 15 asked for, 12224 states, 7.7 s; 3 of 38; 59 of 600 files spent
[2026-12-26T11:51:30Z] books 2026-08-27: 15 of 15 markets, 10550616 bytes, 15 asked for, 11800 states, 9.0 s; 4 of 38; 74 of 600 files spent
[2026-12-26T11:51:38Z] books 2026-08-28: 15 of 15 markets, 8961188 bytes, 15 asked for, 11318 states, 8.5 s; 5 of 38; 89 of 600 files spent
[2026-12-26T11:51:48Z] books 2026-08-31: 15 of 15 markets, 9689635 bytes, 15 asked for, 11904 states, 9.7 s; 6 of 38; 104 of 600 files spent
[2026-12-26T11:51:55Z] books 2026-09-01: 15 of 15 markets, 9454716 bytes, 15 asked for, 12008 states, 7.3 s; 7 of 38; 119 of 600 files spent
[2026-12-26T11:52:05Z] books 2026-09-02: 15 of 15 markets, 14063783 bytes, 15 asked for, 11852 states, 10.1 s; 8 of 38; 134 of 600 files spent
[2026-12-26T11:52:12Z] books 2026-09-03: 15 of 15 markets, 5414582 bytes, 15 asked for, 7154 states, 6.9 s; 9 of 38; 149 of 600 files spent
[2026-12-26T11:52:20Z] books 2026-09-04: 15 of 15 markets, 7010553 bytes, 15 asked for, 11746 states, 7.5 s; 10 of 38; 164 of 600 files spent
[2026-12-26T11:52:27Z] books 2026-09-08: 15 of 15 markets, 8665885 bytes, 15 asked for, 12182 states, 7.2 s; 11 of 38; 179 of 600 files spent
[2026-12-26T11:52:35Z] books 2026-09-09: 15 of 15 markets, 10671847 bytes, 15 asked for, 11898 states, 7.7 s; 12 of 38; 194 of 600 files spent
[2026-12-26T11:52:43Z] books 2026-09-10: 15 of 15 markets, 11273669 bytes, 15 asked for, 12200 states, 7.8 s; 13 of 38; 209 of 600 files spent
[2026-12-26T11:52:50Z] books 2026-09-11: 15 of 15 markets, 8627185 bytes, 15 asked for, 11408 states, 7.1 s; 14 of 38; 224 of 600 files spent
[2026-12-26T11:52:58Z] books 2026-09-14: 15 of 15 markets, 12039979 bytes, 15 asked for, 11832 states, 8.0 s; 15 of 38; 239 of 600 files spent
[2026-12-26T11:53:06Z] books 2026-09-15: 15 of 15 markets, 12588866 bytes, 15 asked for, 11746 states, 8.5 s; 16 of 38; 254 of 600 files spent
[2026-12-26T11:53:13Z] books 2026-09-16: 15 of 15 markets, 8679935 bytes, 15 asked for, 11532 states, 6.9 s; 17 of 38; 269 of 600 files spent
[2026-12-26T11:53:20Z] books 2026-09-17: 15 of 15 markets, 7773795 bytes, 15 asked for, 9770 states, 7.2 s; 18 of 38; 284 of 600 files spent
[2026-12-26T11:53:28Z] books 2026-09-18: 15 of 15 markets, 9300740 bytes, 15 asked for, 10690 states, 7.7 s; 19 of 38; 299 of 600 files spent
[2026-12-26T11:53:36Z] books 2026-09-21: 15 of 15 markets, 10147070 bytes, 15 asked for, 11320 states, 7.8 s; 20 of 38; 314 of 600 files spent
[2026-12-26T11:53:45Z] books 2026-09-22: 15 of 15 markets, 14893269 bytes, 15 asked for, 11870 states, 9.6 s; 21 of 38; 329 of 600 files spent
[2026-12-26T11:53:55Z] books 2026-09-23: 15 of 15 markets, 15076485 bytes, 15 asked for, 11258 states, 9.5 s; 22 of 38; 344 of 600 files spent
[2026-12-26T11:54:05Z] books 2026-09-24: 15 of 15 markets, 15964933 bytes, 15 asked for, 12028 states, 9.8 s; 23 of 38; 359 of 600 files spent
[2026-12-26T11:54:14Z] books 2026-09-25: 15 of 15 markets, 13033251 bytes, 15 asked for, 11616 states, 9.0 s; 24 of 38; 374 of 600 files spent
[2026-12-26T11:54:22Z] books 2026-09-28: 15 of 15 markets, 12869728 bytes, 15 asked for, 10840 states, 8.3 s; 25 of 38; 389 of 600 files spent
[2026-12-26T11:54:31Z] books 2026-09-29: 15 of 15 markets, 14511369 bytes, 15 asked for, 11616 states, 9.4 s; 26 of 38; 404 of 600 files spent
[2026-12-26T11:54:40Z] books 2026-09-30: 15 of 15 markets, 13052617 bytes, 15 asked for, 11088 states, 8.9 s; 27 of 38; 419 of 600 files spent
[2026-12-26T11:54:54Z] books 2026-10-01: 15 of 15 markets, 20499784 bytes, 15 asked for, 11798 states, 13.6 s; 28 of 38; 434 of 600 files spent
[2026-12-26T11:55:03Z] books 2026-10-02: 15 of 15 markets, 12852795 bytes, 15 asked for, 11040 states, 8.9 s; 29 of 38; 449 of 600 files spent
[2026-12-26T11:55:13Z] books 2026-10-05: 15 of 15 markets, 16887621 bytes, 15 asked for, 10938 states, 10.3 s; 30 of 38; 464 of 600 files spent
[2026-12-26T11:55:24Z] books 2026-10-06: 15 of 15 markets, 14618959 bytes, 15 asked for, 11624 states, 10.5 s; 31 of 38; 479 of 600 files spent
[2026-12-26T11:55:31Z] books 2026-10-07: 15 of 15 markets, 9762085 bytes, 15 asked for, 10670 states, 7.6 s; 32 of 38; 494 of 600 files spent
[2026-12-26T11:55:39Z] books 2026-10-08: 15 of 15 markets, 11206925 bytes, 15 asked for, 10314 states, 7.7 s; 33 of 38; 509 of 600 files spent
[2026-12-26T11:55:47Z] books 2026-10-09: 15 of 15 markets, 11898532 bytes, 15 asked for, 11310 states, 8.4 s; 34 of 38; 524 of 600 files spent
[2026-12-26T11:55:57Z] books 2026-10-12: 15 of 15 markets, 12989738 bytes, 15 asked for, 11220 states, 9.4 s; 35 of 38; 539 of 600 files spent
[2026-12-26T11:56:08Z] books 2026-10-13: 15 of 15 markets, 21376509 bytes, 15 asked for, 10936 states, 11.5 s; 36 of 38; 554 of 600 files spent
[2026-12-26T11:56:16Z] books 2026-10-14: 15 of 15 markets, 11436176 bytes, 15 asked for, 9644 states, 8.0 s; 37 of 38; 569 of 600 files spent
[2026-12-26T11:56:27Z] books 2026-10-15: 15 of 15 markets, 18029054 bytes, 15 asked for, 10444 states, 10.5 s; 38 of 38; 584 of 600 files spent
[2026-12-26T11:56:27Z] the set's books: 570 held; by date {"08-24": 15, "08-25": 15, "08-26": 15, "08-27": 15, "08-28": 15, "08-31": 15, "09-01": 15, "09-02": 15, "09-03": 15, "09-04": 15, "09-08": 15, "09-09": 15, "09-10": 15, "09-11": 15, "09-14": 15, "09-15": 15, "09-16": 15, "09-17": 15, "09-18": 15, "09-21": 15, "09-22": 15, "09-23": 15, "09-24": 15, "09-25": 15, "09-28": 15, "09-29": 15, "09-30": 15, "10-01": 15, "10-02": 15, "10-05": 15, "10-06": 15, "10-07": 15, "10-08": 15, "10-09": 15, "10-12": 15, "10-13": 15, "10-14": 15, "10-15": 15}
[2026-12-26T11:56:27Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:56:29Z] wrote /root/tz92-work/run/census-kalshi.jsonl 144719 bytes sha256 e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90
[2026-12-26T11:56:29Z] the set's census: 570 markets, 0 of them without a chance; 427914 states, 350734 looks, 48 purchases
[2026-12-26T11:56:29Z] the set's census: 2026-08-24, label-free: {"breaks": 0, "files": 1, "lag_s": 33, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-08-25, label-free: {"breaks": 0, "files": 1, "lag_s": 83, "markets": 15, "purchases": 3, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-08-26, label-free: {"breaks": 0, "files": 1, "lag_s": 63, "markets": 15, "purchases": 5, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-08-27, label-free: {"breaks": 0, "files": 1, "lag_s": 11, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-08-28, label-free: {"breaks": 0, "files": 1, "lag_s": 5, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-08-31, label-free: {"breaks": 0, "files": 1, "lag_s": 7, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-01, label-free: {"breaks": 0, "files": 1, "lag_s": 78, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-02, label-free: {"breaks": 0, "files": 1, "lag_s": 104, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-03, label-free: {"breaks": 25, "files": 1, "lag_s": 2327, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 8432}
[2026-12-26T11:56:29Z] the set's census: 2026-09-04, label-free: {"breaks": 2, "files": 1, "lag_s": 102, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-08, label-free: {"breaks": 0, "files": 1, "lag_s": 9, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-09, label-free: {"breaks": 0, "files": 1, "lag_s": 1180, "markets": 15, "purchases": 3, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-10, label-free: {"breaks": 0, "files": 1, "lag_s": 14, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-11, label-free: {"breaks": 4, "files": 1, "lag_s": 1201, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 1479}
[2026-12-26T11:56:29Z] the set's census: 2026-09-14, label-free: {"breaks": 0, "files": 1, "lag_s": 15, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-15, label-free: {"breaks": 0, "files": 1, "lag_s": 354, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-16, label-free: {"breaks": 1, "files": 1, "lag_s": 24, "markets": 15, "purchases": 6, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-17, label-free: {"breaks": 3, "files": 1, "lag_s": 982, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-18, label-free: {"breaks": 2, "files": 1, "lag_s": 9, "markets": 15, "purchases": 5, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-21, label-free: {"breaks": 0, "files": 1, "lag_s": 68, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-22, label-free: {"breaks": 0, "files": 1, "lag_s": 437, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-23, label-free: {"breaks": 0, "files": 1, "lag_s": 37, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-24, label-free: {"breaks": 0, "files": 1, "lag_s": 375, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-25, label-free: {"breaks": 0, "files": 1, "lag_s": 319, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-28, label-free: {"breaks": 1, "files": 1, "lag_s": 1102, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-29, label-free: {"breaks": 0, "files": 1, "lag_s": 85, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-09-30, label-free: {"breaks": 3, "files": 1, "lag_s": 66, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-01, label-free: {"breaks": 2, "files": 1, "lag_s": 170, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-02, label-free: {"breaks": 2, "files": 1, "lag_s": 126, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-05, label-free: {"breaks": 0, "files": 1, "lag_s": 9, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-06, label-free: {"breaks": 0, "files": 1, "lag_s": 271, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-07, label-free: {"breaks": 0, "files": 1, "lag_s": 1931, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-08, label-free: {"breaks": 0, "files": 1, "lag_s": 292, "markets": 15, "purchases": 1, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-09, label-free: {"breaks": 2, "files": 1, "lag_s": 164, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-12, label-free: {"breaks": 0, "files": 1, "lag_s": 92, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-13, label-free: {"breaks": 1, "files": 1, "lag_s": 781, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-14, label-free: {"breaks": 0, "files": 1, "lag_s": 1371, "markets": 15, "purchases": 0, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] the set's census: 2026-10-15, label-free: {"breaks": 0, "files": 1, "lag_s": 1923, "markets": 15, "purchases": 2, "sides": 30, "unrecorded_s": 0}
[2026-12-26T11:56:29Z] G-CENSUS PASS: 570 markets over 38 dates, every hour of the archive read
[2026-12-26T11:56:29Z] PEAK 116289536 bytes; refused by the hooks 0; exit 0
```

### 2.4 The rebuild

```
== recensus 2026-12-26T11:56:29Z
[2026-12-26T11:56:30Z] read ledger: {"at": "2026-12-26T11:56:30Z", "at_ns": 1798286190088699932, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "recensus"}
[2026-12-26T11:56:30Z] wrote /root/tz92-work/recensus/frame-kalshi.jsonl 212281 bytes sha256 df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21
[2026-12-26T11:56:30Z] closes: 80 files of Binance's minutes, 2 absent; 998 sessions of 15 stocks; sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:56:32Z] wrote /root/tz92-work/recensus/census-kalshi.jsonl 144719 bytes sha256 e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90
[2026-12-26T11:56:32Z] frame-kalshi.jsonl df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21 and df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21: equal
[2026-12-26T11:56:32Z] census-kalshi.jsonl e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90 and e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90: equal
[2026-12-26T11:56:32Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-26T11:56:32Z] PEAK 71405568 bytes; refused by the hooks 0; exit 0
```

### 2.5 The reading

```
== score 2026-12-26T11:56:32Z
[2026-12-26T11:56:32Z] read ledger: {"at": "2026-12-26T11:56:32Z", "at_ns": 1798286192965963300, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "score"}
[2026-12-26T11:56:33Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD efb3b57c2622ba45be236f74243c47451ec1017c on origin; this file 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60, committed
[2026-12-26T11:56:33Z] date 2026-08-24: 1 purchases, 1 won, money 0.3386 at one share each
[2026-12-26T11:56:33Z] date 2026-08-25: 3 purchases, 3 won, money 0.6733 at one share each
[2026-12-26T11:56:33Z] date 2026-08-26: 5 purchases, 5 won, money 1.4193 at one share each
[2026-12-26T11:56:33Z] date 2026-08-27: 2 purchases, 2 won, money 0.4618 at one share each
[2026-12-26T11:56:33Z] date 2026-08-28: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-08-31: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-01: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-02: 1 purchases, 1 won, money 0.8540 at one share each
[2026-12-26T11:56:33Z] date 2026-09-03: 1 purchases, 1 won, money 0.2601 at one share each
[2026-12-26T11:56:33Z] date 2026-09-04: 1 purchases, 1 won, money 0.2211 at one share each
[2026-12-26T11:56:33Z] date 2026-09-08: 2 purchases, 1 won, money 0.0126 at one share each
[2026-12-26T11:56:33Z] date 2026-09-09: 3 purchases, 3 won, money 0.8009 at one share each
[2026-12-26T11:56:33Z] date 2026-09-10: 2 purchases, 2 won, money 0.4229 at one share each
[2026-12-26T11:56:33Z] date 2026-09-11: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-14: 1 purchases, 1 won, money 0.3091 at one share each
[2026-12-26T11:56:33Z] date 2026-09-15: 2 purchases, 2 won, money 0.4715 at one share each
[2026-12-26T11:56:33Z] date 2026-09-16: 6 purchases, 3 won, money -1.6325 at one share each
[2026-12-26T11:56:33Z] date 2026-09-17: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-18: 5 purchases, 5 won, money 1.0289 at one share each
[2026-12-26T11:56:33Z] date 2026-09-21: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-22: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-23: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-24: 1 purchases, 1 won, money 0.2046 at one share each
[2026-12-26T11:56:33Z] date 2026-09-25: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-09-28: 1 purchases, 1 won, money 0.1147 at one share each
[2026-12-26T11:56:33Z] date 2026-09-29: 2 purchases, 2 won, money 0.3356 at one share each
[2026-12-26T11:56:33Z] date 2026-09-30: 1 purchases, 1 won, money 0.3682 at one share each
[2026-12-26T11:56:33Z] date 2026-10-01: 2 purchases, 1 won, money -0.6063 at one share each
[2026-12-26T11:56:33Z] date 2026-10-02: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-05: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-06: 1 purchases, 1 won, money 0.2807 at one share each
[2026-12-26T11:56:33Z] date 2026-10-07: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-08: 1 purchases, 0 won, money -0.0733 at one share each
[2026-12-26T11:56:33Z] date 2026-10-09: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-12: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-13: 2 purchases, 1 won, money -0.6444 at one share each
[2026-12-26T11:56:33Z] date 2026-10-14: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T11:56:33Z] date 2026-10-15: 2 purchases, 1 won, money -0.5860 at one share each
[2026-12-26T11:56:33Z] LOOK at 48 purchases over 23 dates: 0.104911 a share, t 1.586691 against 0, 1.435449 against a cent, critical 2.405472747
[2026-12-26T11:56:33Z] wrote /root/tz92-work/run/score.json 13497 bytes sha256 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b
[2026-12-26T11:56:33Z] READING UNDECIDABLE over 23 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT
[2026-12-26T11:56:33Z] PEAK 37965824 bytes; refused by the hooks 0; exit 0
```

### 2.6 Barred: the parts and the variants, which decide nothing

```
[2026-12-26T11:56:33Z] barred, parts: 2026-08: {"a_share": "0.2630", "chance": "0.819", "dates": 4, "dates_above_0": 4, "money": "2.89", "paid": "0.727", "purchases": 11, "size_median": 25, "t": "13.56", "won": 11, "worst": "0.34"}
[2026-12-26T11:56:33Z] barred, parts: 2026-09: {"a_share": "0.1301", "chance": "0.819", "dates": 14, "dates_above_0": 13, "money": "3.77", "paid": "0.723", "purchases": 29, "size_median": 100, "t": "1.38", "won": 25, "worst": "-1.63"}
[2026-12-26T11:56:33Z] barred, parts: 2026-10: {"a_share": "-0.2036", "chance": "0.786", "dates": 5, "dates_above_0": 1, "money": "-1.63", "paid": "0.696", "purchases": 8, "size_median": 20, "t": "-2.36", "won": 4, "worst": "-0.64"}
[2026-12-26T11:56:33Z] barred, parts: Fridays: {"a_share": "0.2083", "chance": "0.880", "dates": 2, "dates_above_0": 2, "money": "1.25", "paid": "0.783", "purchases": 6, "size_median": 330, "t": "48.83", "won": 6, "worst": "0.22"}
[2026-12-26T11:56:33Z] barred, parts: other days: {"a_share": "0.0901", "chance": "0.804", "dates": 21, "dates_above_0": 16, "money": "3.79", "paid": "0.711", "purchases": 42, "size_median": 50, "t": "1.22", "won": 34, "worst": "-1.63"}
[2026-12-26T11:56:33Z] barred, parts: three hours or more before the close: {"a_share": "0.0931", "chance": "0.826", "dates": 15, "dates_above_0": 11, "money": "2.23", "paid": "0.732", "purchases": 24, "size_median": 50, "t": "1.22", "won": 20, "worst": "-0.81"}
[2026-12-26T11:56:33Z] barred, parts: less than three: {"a_share": "0.1168", "chance": "0.801", "dates": 15, "dates_above_0": 12, "money": "2.80", "paid": "0.708", "purchases": 24, "size_median": 50, "t": "1.34", "won": 20, "worst": "-1.02"}
[2026-12-26T11:56:33Z] barred, parts: asks under 0.50: {"a_share": "0.1875", "chance": "0.228", "dates": 3, "dates_above_0": 1, "money": "0.56", "paid": "0.140", "purchases": 3, "size_median": 50, "t": "0.55", "won": 1, "worst": "-0.22"}
[2026-12-26T11:56:33Z] barred, parts: asks from 0.50: {"a_share": "0.0994", "chance": "0.853", "dates": 21, "dates_above_0": 17, "money": "4.47", "paid": "0.758", "purchases": 45, "size_median": 50, "t": "1.45", "won": 39, "worst": "-1.63"}
[2026-12-26T11:56:33Z] barred, parts: up: {"a_share": "0.0333", "chance": "0.794", "dates": 15, "dates_above_0": 12, "money": "0.77", "paid": "0.697", "purchases": 23, "size_median": 50, "t": "0.26", "won": 17, "worst": "-2.28"}
[2026-12-26T11:56:33Z] barred, parts: down: {"a_share": "0.1708", "chance": "0.831", "dates": 15, "dates_above_0": 13, "money": "4.27", "paid": "0.741", "purchases": 25, "size_median": 50, "t": "2.58", "won": 23, "worst": "-0.64"}
[2026-12-26T11:56:33Z] barred, parts: fifty shares or more at the ask: {"a_share": "0.1204", "chance": "0.803", "dates": 17, "dates_above_0": 15, "money": "3.01", "paid": "0.711", "purchases": 25, "size_median": 130, "t": "1.40", "won": 21, "worst": "-1.15"}
[2026-12-26T11:56:33Z] barred, variants: the rule: {"a_share": "0.1049", "chance": "0.814", "dates": 23, "dates_above_0": 18, "money": "5.04", "paid": "0.720", "purchases": 48, "size_median": 50, "t": "1.58", "won": 40, "worst": "-1.63"}
[2026-12-26T11:56:33Z] barred, variants: an edge of 0.05: {"a_share": "0.0662", "chance": "0.793", "dates": 34, "dates_above_0": 24, "money": "6.81", "paid": "0.721", "purchases": 103, "size_median": 30, "t": "1.70", "won": 82, "worst": "-1.33"}
[2026-12-26T11:56:33Z] barred, variants: an edge of 0.09: {"a_share": "0.1493", "chance": "0.822", "dates": 18, "dates_above_0": 15, "money": "4.63", "paid": "0.713", "purchases": 31, "size_median": 50, "t": "2.72", "won": 27, "worst": "-0.68"}
[2026-12-26T11:56:33Z] barred, variants: a minute late: {"a_share": "0.0222", "chance": "0.841", "dates": 14, "dates_above_0": 10, "money": "0.49", "paid": "0.742", "purchases": 22, "size_median": 39, "t": "0.24", "won": 17, "worst": "-1.33"}
[2026-12-26T11:56:33Z] barred, variants: whether or not the ask stands: {"a_share": "0.1123", "chance": "0.809", "dates": 24, "dates_above_0": 18, "money": "6.18", "paid": "0.715", "purchases": 55, "size_median": 39, "t": "1.90", "won": 46, "worst": "-1.59"}
[2026-12-26T11:56:33Z] barred, variants: from 09:45 to 15:55: {"a_share": "0.0599", "chance": "0.695", "dates": 29, "dates_above_0": 17, "money": "4.01", "paid": "0.604", "purchases": 67, "size_median": 49, "t": "1.18", "won": 45, "worst": "-1.43"}
```

### 2.7 The second runs, and the pack

`score`'s second run printed the same `58` lines of dates, parts, variants, look and reading, their times apart (the Executor's comparison of the log); its other lines:

```
== score 2026-12-26T11:56:33Z
[2026-12-26T11:56:33Z] read ledger: {"at": "2026-12-26T11:56:33Z", "at_ns": 1798286193599453882, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "score"}
[2026-12-26T11:56:34Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD efb3b57c2622ba45be236f74243c47451ec1017c on origin; this file 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60, committed
[2026-12-26T11:56:34Z] LOOK at 48 purchases over 23 dates: 0.104911 a share, t 1.586691 against 0, 1.435449 against a cent, critical 2.405472747
[2026-12-26T11:56:34Z] unchanged /root/tz92-work/run/score.json 13497 bytes sha256 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b
[2026-12-26T11:56:34Z] READING UNDECIDABLE over 23 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT
[2026-12-26T11:56:34Z] PEAK 38035456 bytes; refused by the hooks 0; exit 0
```

`pack`, twice:

```
== pack 2026-12-26T11:56:34Z
[2026-12-26T11:56:34Z] read ledger: {"at": "2026-12-26T11:56:34Z", "at_ns": 1798286194174240561, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "pack"}
[2026-12-26T11:56:34Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD efb3b57c2622ba45be236f74243c47451ec1017c on origin; this file 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60, committed
[2026-12-26T11:56:34Z] wrote /root/tz92-work/run/files.jsonl 92040 bytes sha256 82476e2457342dbb93117776ef0bcb70cfc47dd9ac53d978529b09439b237e24
[2026-12-26T11:56:36Z] wrote /root/tz92-work/tz92-books.tar 451911680 bytes sha256 e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4
[2026-12-26T11:56:36Z] KEPT: 584 books, 451911680 bytes, sha256 e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4: tz92-books.tar, for this host alone
[2026-12-26T11:56:36Z] wrote /root/tz92-work/release/tz92-frame.jsonl.gz 77603 bytes sha256 b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca
[2026-12-26T11:56:36Z] asset tz92-frame.jsonl.gz              77603 bytes sha256 b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca
[2026-12-26T11:56:36Z] asset tz92-raw-frame.jsonl.gz         374328 bytes sha256 935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838
[2026-12-26T11:56:36Z] asset tz92-closes.jsonl.gz           1702670 bytes sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:56:36Z] wrote /root/tz92-work/release/tz92-files.jsonl.gz 29763 bytes sha256 e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170
[2026-12-26T11:56:36Z] asset tz92-files.jsonl.gz              29763 bytes sha256 e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170
[2026-12-26T11:56:36Z] asset tz92-score.json                  13497 bytes sha256 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b
[2026-12-26T11:56:36Z] asset tz92-rehearsal.json                352 bytes sha256 5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264
[2026-12-26T11:56:36Z] wrote /root/tz92-work/release-set.json 1044 bytes sha256 f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404
[2026-12-26T11:56:36Z] wrote /root/tz92-work/release-notes.md 583 bytes sha256 8918ad72ad1b6eeb02cf8c5e6666bf63eb2381124d9a54d686cd810038dd8cfa
[2026-12-26T11:56:36Z] PACK: 6 assets, 2198213 bytes, at commit efb3b57c2622ba45be236f74243c47451ec1017c; set sha256 f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404
[2026-12-26T11:56:36Z] PEAK 39047168 bytes; refused by the hooks 0; exit 0
== pack 2026-12-26T11:56:36Z
[2026-12-26T11:56:37Z] read ledger: {"at": "2026-12-26T11:56:37Z", "at_ns": 1798286197105408047, "file_sha256": "9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60", "head": "efb3b57c2622ba45be236f74243c47451ec1017c", "mode": "pack"}
[2026-12-26T11:56:37Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD efb3b57c2622ba45be236f74243c47451ec1017c on origin; this file 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60, committed
[2026-12-26T11:56:37Z] unchanged /root/tz92-work/run/files.jsonl 92040 bytes sha256 82476e2457342dbb93117776ef0bcb70cfc47dd9ac53d978529b09439b237e24
[2026-12-26T11:56:40Z] unchanged /root/tz92-work/tz92-books.tar 451911680 bytes sha256 e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4
[2026-12-26T11:56:40Z] KEPT: 584 books, 451911680 bytes, sha256 e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4: tz92-books.tar, for this host alone
[2026-12-26T11:56:41Z] unchanged /root/tz92-work/release/tz92-frame.jsonl.gz 77603 bytes sha256 b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca
[2026-12-26T11:56:41Z] asset tz92-frame.jsonl.gz              77603 bytes sha256 b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca
[2026-12-26T11:56:41Z] asset tz92-raw-frame.jsonl.gz         374328 bytes sha256 935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838
[2026-12-26T11:56:41Z] asset tz92-closes.jsonl.gz           1702670 bytes sha256 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09
[2026-12-26T11:56:41Z] unchanged /root/tz92-work/release/tz92-files.jsonl.gz 29763 bytes sha256 e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170
[2026-12-26T11:56:41Z] asset tz92-files.jsonl.gz              29763 bytes sha256 e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170
[2026-12-26T11:56:41Z] asset tz92-score.json                  13497 bytes sha256 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b
[2026-12-26T11:56:41Z] asset tz92-rehearsal.json                352 bytes sha256 5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264
[2026-12-26T11:56:41Z] unchanged /root/tz92-work/release-set.json 1044 bytes sha256 f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404
[2026-12-26T11:56:41Z] unchanged /root/tz92-work/release-notes.md 583 bytes sha256 8918ad72ad1b6eeb02cf8c5e6666bf63eb2381124d9a54d686cd810038dd8cfa
[2026-12-26T11:56:41Z] PACK: 6 assets, 2198213 bytes, at commit efb3b57c2622ba45be236f74243c47451ec1017c; set sha256 f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404
[2026-12-26T11:56:41Z] PEAK 39047168 bytes; refused by the hooks 0; exit 0
B-RUN END exit=0 at pack
```

## 3. Publication

**The branch** `tz-92-se2-stocks-past`, commit `efb3b57c2622ba45be236f74243c47451ec1017c`, one new file, byte for byte Appendix A. The deciding lines of `logs/31-branch.log`:

```
9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60  research/tz92-se2-stocks.py
908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6  research/tz90b-se0-stocks.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  research/tz88-te0-truev.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
929	0	research/tz92-se2-stocks.py
push exit=0
efb3b57c2622ba45be236f74243c47451ec1017c	refs/heads/tz-92-se2-stocks-past
```

**The pull request** #92, open, not merged. `logs/31-pr.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/92
pr exit=0
```

**The Release** `tz-92-se2-inputs`, `logs/34-upload.log` and `logs/34-verify.log`, the second read with no credential; the digest and the download are each compared with the local hash, which §2.7 prints:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-92-se2-inputs
upload exit=0
Sat Dec 26 11:57:04 AM UTC 2026
```

```
[2026-12-26T11:59:05Z] V tz92-frame.jsonl.gz                          api True digest sha256:b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca download True 77603 bytes
[2026-12-26T11:59:05Z] V tz92-raw-frame.jsonl.gz                      api True digest sha256:935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838 download True 374328 bytes
[2026-12-26T11:59:06Z] V tz92-closes.jsonl.gz                         api True digest sha256:6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09 download True 1702670 bytes
[2026-12-26T11:59:06Z] V tz92-files.jsonl.gz                          api True digest sha256:e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170 download True 29763 bytes
[2026-12-26T11:59:07Z] V tz92-score.json                              api True digest sha256:2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b download True 13497 bytes
[2026-12-26T11:59:07Z] V tz92-rehearsal.json                          api True digest sha256:5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264 download True 352 bytes
[2026-12-26T11:59:08Z] tag tz-92-se2-inputs on origin: [['efb3b57c2622ba45be236f74243c47451ec1017c', 'refs/tags/tz-92-se2-inputs']]; the pack's commit efb3b57c2622ba45be236f74243c47451ec1017c; the Release's target efb3b57c2622ba45be236f74243c47451ec1017c; assets beyond the set []
[2026-12-26T11:59:08Z] wrote /root/tz92-work/verify.json 1943 bytes sha256 2b88838ef5a0e074a9c7e2bb650eee75bcff4908e5c1b97734442e048338f502
[2026-12-26T11:59:08Z] G-UPLOAD PASS: 6 of 6 assets by name, size, state and digest; G-DOWNLOAD PASS: 6 of 6 downloads, 2198213 bytes; G-TAG PASS: tz-92-se2-inputs at efb3b57c2622ba45be236f74243c47451ec1017c
[2026-12-26T11:59:08Z] PEAK 39936000 bytes; refused by the hooks 0; exit 0
```

**The §4.2 separation self-check,** read before this report's commit:

```
$ git rev-list origin/main | grep -c efb3b57c2622ba45be236f74243c47451ec1017c
0
$ git diff --name-only origin/main origin/tz-92-se2-stocks-past
research/tz92-se2-stocks.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`:

```
[2026-12-26T11:48:35Z] running 3430730 started 2026-12-25T19:59:25Z claude
[2026-12-26T11:48:35Z] running 3430742 started 2026-12-25T19:59:27Z claude
[2026-12-26T11:48:35Z] running 3430751 started 2026-12-25T19:59:27Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-26T11:48:35Z] running 3430777 started 2026-12-25T19:59:29Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-26T11:48:35Z] 32866568-b998-4878-857a-68e4c1d7da86 born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-26T11:48:35Z] 76321735-4daf-5544-b9d2-6009dcb6874c born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-26T11:48:35Z] d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5 born 2026-12-26T07:05:12Z: earlier
[2026-12-26T11:48:35Z] ea4e7249-b44b-486d-b36f-7b9c0cf206e4 born 2026-12-26T07:03:06Z: earlier
[2026-12-26T11:48:35Z] ecba897e-5527-475a-957a-cd6dc18cd2f2 born 2026-12-26T07:05:12Z: earlier
[2026-12-26T11:48:35Z] PEAK 38232064 bytes; refused by the hooks 0; exit 0
```

```
Sat Dec 26 11:48:53 AM UTC 2026
earlier: 3
[2026-12-26T11:48:53Z] reclaim: 6297 report tokens; forensic store holds 4509 files; the Release tz-92-se2-inputs proved 0 assets
[2026-12-26T11:48:53Z] RECLAIM PASS: 5 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-92-se2-inputs that holds them; forensic store 4509 -> 4509 files
[2026-12-26T11:48:53Z] PEAK 39280640 bytes; refused by the hooks 0; exit 0
d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5 exit=1
ea4e7249-b44b-486d-b36f-7b9c0cf206e4 exit=1
ecba897e-5527-475a-957a-cd6dc18cd2f2 exit=1
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Sat Dec 26 11:59:17 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     234932 kB
SwapTotal:       3174396 kB
SwapFree:        2475048 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 6919979008
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4509
1
/root/btc-5m-twap       e530ac5 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz92-work/wt      efb3b57 [tz-92-se2-stocks-past]
```

```
efb3b57c2622ba45be236f74243c47451ec1017c	refs/heads/tz-92-se2-stocks-past
efb3b57c2622ba45be236f74243c47451ec1017c	refs/tags/tz-92-se2-inputs
```

### Reclaim (TZ §9)

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Sat Dec 26 11:59:23 AM UTC 2026
[2026-12-26T11:59:23Z] reclaim: 6387 report tokens; forensic store holds 4509 files; the Release tz-92-se2-inputs proved 6 assets
[2026-12-26T11:59:23Z] reclaim: /root/tz92-work/wt skipped: no file but its HEAD's, and HEAD efb3b57c2622ba45be236f74243c47451ec1017c is its upstream's
[2026-12-26T11:59:23Z] R release 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09 /root/tz92-work/closes.jsonl.gz is tz92-closes.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:23Z] R copied 904d03d0e257943184f8aecfd94506dba8c39dd796046d24e43e16b5b9e25287 /root/btc-forensics/tz92-work--read-ledger.jsonl
[2026-12-26T11:59:23Z] R copied 8918ad72ad1b6eeb02cf8c5e6666bf63eb2381124d9a54d686cd810038dd8cfa /root/btc-forensics/tz92-work--release-notes.md
[2026-12-26T11:59:23Z] R copied f926ffee37d506e9628af52db8df8cd655c38a236815f9cd7765a56eb4ebf404 /root/btc-forensics/tz92-work--release-set.json
[2026-12-26T11:59:23Z] R copied e8d742d717b866b5e81eede6e0e5cdcd673228352e28035c8778b397f46538c2 /root/btc-forensics/tz92-work--scratchpad.path
[2026-12-26T11:59:23Z] R copied 4a9024606f978dc834c3e56089124241fe337f32d679ba834a01bb2ffe5032bb /root/btc-forensics/tz92-work--spent.jsonl
[2026-12-26T11:59:23Z] R copied 5d043919607e5a0577e6562169ddcd592b1b99991dcb840187c1a4e5f167981a /root/btc-forensics/tz92-work--state.json
[2026-12-26T11:59:26Z] R copied e0b6a63425893e84301bbba662dda459308150a5e0eac8fb24e36f7de085aac4 /root/btc-forensics/tz92-work--tz92-books.tar
[2026-12-26T11:59:26Z] R copied 2b88838ef5a0e074a9c7e2bb650eee75bcff4908e5c1b97734442e048338f502 /root/btc-forensics/tz92-work--verify.json
[2026-12-26T11:59:28Z] R copied e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 /root/btc-forensics/tz92-work--lib--duckdb--py.typed
[2026-12-26T11:59:28Z] R copied 3300457199825a7330ada87f6f12e2669ba8e4d287bf1711bc6f661f5ae1f02a /root/btc-forensics/tz92-work--logs--00-ready.log
[2026-12-26T11:59:28Z] R copied d4d78e91b3471c65159b2eb957326f872bc3c231a4f41092ef026b5d880499a7 /root/btc-forensics/tz92-work--logs--01-library.log
[2026-12-26T11:59:28Z] R copied b0487f0be644f79d19f92a1bd9244477e85d958af23f76ef3e18683d9e97b4ac /root/btc-forensics/tz92-work--logs--01-selftest.log
[2026-12-26T11:59:28Z] R copied 8a649d7803686eb1d8b32d4411c9a232e8a8282628693097f33f7422cba02a73 /root/btc-forensics/tz92-work--logs--01-stage.log
[2026-12-26T11:59:28Z] R copied a4109a1dd62795b5e0a6bf5a73eadeefee6bc10900cc54c0aa35b0dda7580a5d /root/btc-forensics/tz92-work--logs--02-fingerprint.log
[2026-12-26T11:59:28Z] R copied 860bddf989ec046a75abcf624d097be024e7860276070d5975b2c7ea83f69d34 /root/btc-forensics/tz92-work--logs--03-host-gate.log
[2026-12-26T11:59:28Z] R copied 1968532a08181583930990d6355756f407658c9c67e849cd1bca7816231987fa /root/btc-forensics/tz92-work--logs--05-number.log
[2026-12-26T11:59:28Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz92-work--logs--05-refs.log
[2026-12-26T11:59:28Z] R copied 9e192d3ed9f62524d48fe133ce2a618aa3d968085006a65d36d3b85411916f88 /root/btc-forensics/tz92-work--logs--31-branch.log
[2026-12-26T11:59:28Z] R copied 51acff433e49d47a3d649ec74be8d752e599f9d3d42eab344b560529c2420db2 /root/btc-forensics/tz92-work--logs--31-pr.log
[2026-12-26T11:59:28Z] R copied e887c0b51962b5eb1477ef2241cda4c641d814fdf409ef44b8ff0888e0d2bd3b /root/btc-forensics/tz92-work--logs--32-reclaim-scratch.log
[2026-12-26T11:59:28Z] R copied c6a4051386994e22a818cbf0973e04f7a8ceafa9c9749d8c41f2c1474f2a7313 /root/btc-forensics/tz92-work--logs--32-scratch.log
[2026-12-26T11:59:28Z] R copied b6b37a470a9344fa34523d11eadb6f0c8ff1f4279f34593532a12b2079499d70 /root/btc-forensics/tz92-work--logs--33-run.log
[2026-12-26T11:59:28Z] R copied d8b636e31422d3845773937324483594bda06cfdfa8b8afd2e010b61e1bac7b4 /root/btc-forensics/tz92-work--logs--34-upload.log
[2026-12-26T11:59:28Z] R copied 59ef2966776669e9d658dfce0d5ae26f98fc16026e230cd94a713dc1f7fa02f8 /root/btc-forensics/tz92-work--logs--34-verify.log
[2026-12-26T11:59:28Z] R copied 48535c0045cb535c7495f79063d9b578de4ab636edc779435dfcc52dd1fe1e93 /root/btc-forensics/tz92-work--logs--35-host.log
[2026-12-26T11:59:28Z] R copied c6a01b6bc445feec6ff10f37215cbdc7818a245101598749160b47b663f14edd /root/btc-forensics/tz92-work--logs--35-refs.log
[2026-12-26T11:59:28Z] R copied 86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e /root/btc-forensics/tz92-work--old--census-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied 94fcb740da4257f7928b21b75248df4dbdaef5a00ffc91bb4876d70f9146c1a9 /root/btc-forensics/tz92-work--old--states--2026-06-02T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90 /root/btc-forensics/tz92-work--recensus--census-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21 /root/btc-forensics/tz92-work--recensus--frame-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied 86043366408bc361cc4e33c1f48ffef1878064b602436150b5f1d91ef993289e /root/btc-forensics/tz92-work--rehearsal--census-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied 2e00c4d56f778164795e018bc70592667f6c649fdf6f824122dd79a6208bfac2 /root/btc-forensics/tz92-work--rehearsal--frame-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied 322ef4148223dd907a72ddc4d6faa5198bf18058218cafc450be4da3a863922a /root/btc-forensics/tz92-work--rehearsal--raw-frame-kalshi.jsonl.gz
[2026-12-26T11:59:28Z] R copied ebfb36df1b8bc3307f29364ecf3e8d2b857d5da2902ac881605f05d95da4c9a7 /root/btc-forensics/tz92-work--rehearsal--raw-frame-kalshi.jsonl.gz.idx
[2026-12-26T11:59:28Z] R release 5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264 /root/tz92-work/rehearsal/rehearsal.json is tz92-rehearsal.json of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R copied 01425486c44d964ebea3ae7d253053959049fcb4670e37f8c13a856f5d8dd197 /root/btc-forensics/tz92-work--rehearsal--states--2026-06-02T00.jsonl.gz
[2026-12-26T11:59:28Z] R release 6ab69488e1bb540eb80c78833e20f94343edb294158e33abcf99217b4217ce09 /root/tz92-work/release/tz92-closes.jsonl.gz is tz92-closes.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R release e6a8162e81e16652aae888a6a9fd5317ce0f74c291d6341aea8259a0eb2a7170 /root/tz92-work/release/tz92-files.jsonl.gz is tz92-files.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R release b8a49a0457d28738531bbf53286d105ba9bc0998dcdc7b4ac8aaf54c71a51dca /root/tz92-work/release/tz92-frame.jsonl.gz is tz92-frame.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R release 935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838 /root/tz92-work/release/tz92-raw-frame.jsonl.gz is tz92-raw-frame.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R release 5f9c4f1ef9ec4860c2a02320d69c9425d35cee4e06046c65ddf72a04d4ca5264 /root/tz92-work/release/tz92-rehearsal.json is tz92-rehearsal.json of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R release 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b /root/tz92-work/release/tz92-score.json is tz92-score.json of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R copied e435083642b97cefba4d9a513072a558d1298af86bba7e744ea067ef3166eb90 /root/btc-forensics/tz92-work--run--census-kalshi.jsonl
[2026-12-26T11:59:28Z] R copied 82476e2457342dbb93117776ef0bcb70cfc47dd9ac53d978529b09439b237e24 /root/btc-forensics/tz92-work--run--files.jsonl
[2026-12-26T11:59:28Z] R copied df0ebef46b9c454427fc2a3c5335db0e6e2a0f7aae53d650a3e1a41bf31eed21 /root/btc-forensics/tz92-work--run--frame-kalshi.jsonl
[2026-12-26T11:59:28Z] R release 935dccf8ef1c64287c3212cf410232ea7b8e7a1478c3065cc879ddbe63b18838 /root/tz92-work/run/raw-frame-kalshi.jsonl.gz is tz92-raw-frame.jsonl.gz of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R copied 4280554083a47994959a9cf75c87511715db0c95337a184078eafd1a5f4423aa /root/btc-forensics/tz92-work--run--raw-frame-kalshi.jsonl.gz.idx
[2026-12-26T11:59:28Z] R release 2e601b9d6a45e9da2db18b77aaeb8939cd50c8194ece488e249510e279a78b0b /root/tz92-work/run/score.json is tz92-score.json of tz-92-se2-inputs
[2026-12-26T11:59:28Z] R copied df2e907fed7425fb36d96a876108b92564cd1564819e8f54e58f05534d5f2cfd /root/btc-forensics/tz92-work--run--states--2026-08-24T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 66b967254a8dcbde894dedd182be40bdc5983c91df7b956d44a7f330f6ccf7c1 /root/btc-forensics/tz92-work--run--states--2026-08-25T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 8c5efdf9c72c79cf7a493360fbd0a357452939e0d685e6d876a24c0f615ba116 /root/btc-forensics/tz92-work--run--states--2026-08-26T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied dfd03aa2da10d5642b31a7c2035d706663b4ce65ccf438c6567eb2dbe2636ffa /root/btc-forensics/tz92-work--run--states--2026-08-27T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 632a8652fa758b16d5f30a02031af28181a11fda7a40c719f58afc496110e8b7 /root/btc-forensics/tz92-work--run--states--2026-08-28T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 45d09e612b20ebc2e1c9ee0173cc2ca00f4145fc6b4e532b96ce544bb721945a /root/btc-forensics/tz92-work--run--states--2026-08-31T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 92469999a8e9071c25e6ddeb880417f357e1e4bb3ec7cccbbfb7d81c81dcd81e /root/btc-forensics/tz92-work--run--states--2026-09-01T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 88a6e78aaf9e5501f6e8ccc9d97f308719297919fa14f2edee7a775520ec82cb /root/btc-forensics/tz92-work--run--states--2026-09-02T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 9bfadfe152749e7fd6e532c4eb46f4d0d278fdb8ae8254bfc6c283836f0d4a90 /root/btc-forensics/tz92-work--run--states--2026-09-03T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 81858025d3733b048894df04ea07ac370e74e89b06de7675dcc2e3028ea8ca2f /root/btc-forensics/tz92-work--run--states--2026-09-04T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 7264237bfa138b6c60dc011610aa4eb8a3eab9427225810f3e999dc6c0125141 /root/btc-forensics/tz92-work--run--states--2026-09-08T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied f8d59817e50f86ff24775653a42f8718dfbe65a0c2487c5dfe9603da691cdc8d /root/btc-forensics/tz92-work--run--states--2026-09-09T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied e73d992507d7317838182e64f1e596a37ecf41794526382141af1f1e827684fd /root/btc-forensics/tz92-work--run--states--2026-09-10T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied ff9673b37986446ba52a3c1dd7c31006b2c948d70bb5d71b42fc75f4e691df7c /root/btc-forensics/tz92-work--run--states--2026-09-11T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 759d3d0b69b2e991c34e90bfb1e7285ab195a44b23856bea0ce44e0be0119377 /root/btc-forensics/tz92-work--run--states--2026-09-14T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 511a1d51ef917210fa202ed05dc9a89865f6989d442731bf89655147d80be983 /root/btc-forensics/tz92-work--run--states--2026-09-15T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied fa7084b510231d2a5ee06334733723deffe2f38ffcdff167b2cfe3969721acb2 /root/btc-forensics/tz92-work--run--states--2026-09-16T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied be0b17d81580af3c6da3edb6f2d167ec126525e672eb9147c04b7f19aa556f24 /root/btc-forensics/tz92-work--run--states--2026-09-17T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 01edb439997f84056e0ab965d0f3f8f16737973f080138cf7ecce4647b5c2681 /root/btc-forensics/tz92-work--run--states--2026-09-18T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied a74350e748829079fcd2ee42a8cfe571a04edc03bfcaef29c61d36d1ff8d4941 /root/btc-forensics/tz92-work--run--states--2026-09-21T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 102723b64e1e324cc1adc1eeb4254e84cef667527bcdbf89e9ebf038afcdcbf4 /root/btc-forensics/tz92-work--run--states--2026-09-22T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 5c616bddaeb93353ce8c4249abab647f8cc67617fc01768c731d66242034d0f9 /root/btc-forensics/tz92-work--run--states--2026-09-23T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied e8010c9c25935552cfae69bd29b20763f20bb06e51e739f92caf0e56d02f77c3 /root/btc-forensics/tz92-work--run--states--2026-09-24T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 17ebae6b0e09a42107ae8b89c634f9b68e5eb582e4f742b0732f1d12f0383432 /root/btc-forensics/tz92-work--run--states--2026-09-25T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied ca3824d6161f4e44498e34a47515a377a8ae863a4e8034be853dc7ff95bba9a4 /root/btc-forensics/tz92-work--run--states--2026-09-28T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied fa449bcfcb7a8ce1c78401f5f585168a724f0d4dad0c61af660eb5fcf4e8e873 /root/btc-forensics/tz92-work--run--states--2026-09-29T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 8363e2963e5871f6b039737a4e4de2567e434718f731518b05ca6894f987b02c /root/btc-forensics/tz92-work--run--states--2026-09-30T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 4e181a88d8fdff94e59a1b051464c7af430b65870ff014c146f017567a8b14f9 /root/btc-forensics/tz92-work--run--states--2026-10-01T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 0eed97a764ae77114b35c7ab28bdbcf686631b55ece2b7672430155672f5c297 /root/btc-forensics/tz92-work--run--states--2026-10-02T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied f83e1740e1505ae25299af8457bd79f8deb93a37becd926f472ef379a446b202 /root/btc-forensics/tz92-work--run--states--2026-10-05T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied a5728802050d3f287a59ffc939cf0ad30be0d00c1be4a078f193f422fbe70e00 /root/btc-forensics/tz92-work--run--states--2026-10-06T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied ce45548e394d454ab611fcd2b0df748e457986e10181754d69d652fbd7ae8095 /root/btc-forensics/tz92-work--run--states--2026-10-07T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 1fb4f2ad11e2ee9de1abe1486cac4f4bd10e2e0fecfdb694e6402bbb42325bb4 /root/btc-forensics/tz92-work--run--states--2026-10-08T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 39a12081d376c41c92672ecb75234ab80a0b1ba561b727866562824979bce944 /root/btc-forensics/tz92-work--run--states--2026-10-09T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 338f20fb9ae4cf4c8f8b7b85e80f629b93a1f08c94b783e5880ddf65b3329804 /root/btc-forensics/tz92-work--run--states--2026-10-12T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 2c3f7f94404197bd68488e281daa5e767ad3a522cf3c5bc997b8c80677fd0090 /root/btc-forensics/tz92-work--run--states--2026-10-13T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied dfabbecb84fdafc5d949711cf0dff6234317ec06628f345ac0dd1c1370098a42 /root/btc-forensics/tz92-work--run--states--2026-10-14T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 49f5554d02b77539214584c7051355c524cc9b759a3f5b26c7ba46ae27944d36 /root/btc-forensics/tz92-work--run--states--2026-10-15T00.jsonl.gz
[2026-12-26T11:59:28Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz92-work--stage--research--tz56-k0-favourite.py
[2026-12-26T11:59:28Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz92-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-26T11:59:28Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz92-work--stage--research--tz88-te0-truev.py
[2026-12-26T11:59:28Z] R copied 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6 /root/btc-forensics/tz92-work--stage--research--tz90b-se0-stocks.py
[2026-12-26T11:59:28Z] R copied 9d2ac2c226e02571a9b949a7c9c0ebb8bb5fe8de20be38cee100c8893ec09c60 /root/btc-forensics/tz92-work--stage--research--tz92-se2-stocks.py
[2026-12-26T11:59:28Z] RECLAIM PASS: 742 files considered, 92 named by a report, 0 kept by name, 82 copied, 0 already held, 10 left to the Release tz-92-se2-inputs that holds them; forensic store 4509 -> 4591 files
[2026-12-26T11:59:28Z] PEAK 40103936 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Sat Dec 26 11:59:40 AM UTC 2026
tz92-work exit=1
key exit=1
/root/btc-5m-twap       e530ac5 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

## 4. Gate

> **EARN** — the t against `0` is at least the critical value for the `n` dates with a purchase, `T_CRIT` … **NO EARN** — otherwise, where the t against one cent a share is at most its negative. **UNDECIDABLE** — neither; and where fewer than `20` dates hold a purchase, the test not made. (TZ §1.4)

**Over `23` dates: t `1.587` against `0`, below the critical `2.405`; t `1.435` against a cent, not at most `-2.405`. UNDECIDABLE.** The money, `0.104911` a share, is two cents or more: `READING UNDECIDABLE over 23 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT`.

| gate | reading | read from |
|---|---|---|
| §0 | PASS — `ready=1`; five lines; `LIBRARY PASS`; `SELFTEST PASS: 31 checks`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | PASS — `5 of 5` figures equal; `8962` of `8962` looks held in both archives, `8959` asks equal | `logs/33-run.log` |
| **G-FRAME** | PASS — `570` markets over `38` dates | the same |
| **G-CENSUS** | PASS — `570` books of the `570`, `15` on every date | the same |
| **DETERMINISM** | PASS — `2 of 2`; `score`'s and `pack`'s second runs `unchanged` | the same |
| **the reading** | **UNDECIDABLE** | `score`'s `LOOK …` and `READING …` |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | PASS — `6 of 6`, `6 of 6`, the tag at the pack's commit | `logs/34-verify.log` |

**§1.8's row the run took:** `B-RUN END exit=0` — the reading is made, whatever it says; §3.4 on.

## 5. Validation

### V1

`ready=1`; the stage's lines, each at §0.1's lines, bytes and SHA-256. **Count:** 5 of 5. **Asserted:** yes.

### V2

`LIBRARY PASS`; `SELFTEST PASS: 31 checks`, `exit 0`. **Count:** 31 of 31. **Asserted:** yes.

### V3

`FINGERPRINT PASS: revision 2026-12-26-c; anchors 6 of 6, 4 re-derived; 126 rows`. **Count:** frozen 123 of 123. **Asserted:** yes.

### V4

H1 to H4, the disk and the memory; `NUMBER PASS`; no ref. **Count:** 6 of 6 conditions; 2 of 2. **Asserted:** the host's conditions and the refs were read by the Executor; `number` asserts.

### V5

§0.1's hashes; one file on the branch, `929` and `0`; pull request #92. **Count:** 5 of 5. **Asserted:** read by the Executor from the log; `score` asserts the commit on `origin`.

### V6

B-RUN: G-REHEARSAL, G-FRAME, G-CENSUS, DETERMINISM, the second runs `unchanged`, `B-RUN END exit=0 at pack`. **Count:** 8 of 8 steps. **Asserted:** yes.

### V7

`score`'s dates, in order, each with its purchases. **Count:** 38 of 38. **Asserted:** read.

### V8

`upload exit=0`; uploaded, downloaded, `G-TAG PASS`. **Count:** 6 of 6 twice. **Asserted:** yes.

### V9

every mode's `PEAK` under `157,499,106`; `refused by the hooks 0`. **Count:** 16 of 16. **Asserted:** recorded, not asserted.

### V10

`RECLAIM PASS`; `tz92-work exit=1`; `key exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone. **Count:** 3 of 3. **Asserted:** `reclaim` asserts; the rest read from its log.


V9's peaks, in bytes:

| mode | peak | refused | exit |
|---|---|---|---|
| `library` | 80,687,104 | 0 | 0 |
| `selftest` | 110,211,072 | 0 | 0 |
| `fingerprint` | 41,488,384 | 0 | 0 |
| `number` | 38,154,240 | 0 | 0 |
| `scratch` | 38,232,064 | 0 | 0 |
| `reclaim, the scratch directories` | 39,280,640 | 0 | 0 |
| `verify` | 39,936,000 | 0 | 0 |
| `rehearse` | 106,684,416 | 0 | 0 |
| `frame` | 40,378,368 | 0 | 0 |
| `census` | 116,289,536 | 0 | 0 |
| `recensus` | 71,405,568 | 0 | 0 |
| `score` | 37,965,824 | 0 | 0 |
| `score` | 38,035,456 | 0 | 0 |
| `pack` | 39,047,168 | 0 | 0 |
| `pack` | 39,047,168 | 0 | 0 |
| `reclaim, the work tree` | 40,103,936 | 0 | 0 |

## 6. What could not be implemented as written

No gate, term or block that computes was changed. Named for completeness:

1. **The commit's message** carries, under §3.1's own line, an attribution trailer the session's standing instruction asks for. The file committed is Appendix A's bytes.
2. **The pull request's description** was replaced once, after `gh pr create --fill`, by a `gh api` request to the same pull request: what the file is, that it waits for the Architect's verdict, and an attribution line.
3. **§0.0's read ran twice before the work,** at 11:47:17 and, into its log, at 11:47:30 UTC; `ready=1` both times.
