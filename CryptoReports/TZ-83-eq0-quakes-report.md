# TZ-83 report — EQ0's gate: BLOCKED at G-READ (§1.7) — `25` of the `860` markets hold no trade, where the gate passes `17` at most; no result was set beside a price and there is no reading

**For the Boss:**

1. There is no reading: the run stopped at its own check on the data, so none of §1.5's three decisions follows from it.
2. The seller's orders, contracts and money on the `86` dates: not computed.
3. Next action: send this report to the Architect. Pull request #82 stays unmerged until the Architect's verdict.

**Status: BLOCKED.** Executor model: Claude Opus 5.6, the first the TZ names; the session's record names it as set and as
last served. Run begun 2026-12-23T10:25:39Z (`ready=1`), blocked at 2026-12-23T10:39:16Z.

## 0. Fingerprint

Required System Map revision `2026-12-23-a`; `SYSTEM-MAP.md` §0 reads `2026-12-23-a`. Anchors read from map §0 and required
by the TZ header, equal: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`,
`A6` `729f0bcdbee3` — `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint`. Primary checkout at `origin/main`
`bad16a3cf695f7e98a4c333b4a77f96bcea459a8`.

`I0 fingerprint` (`logs/02-fingerprint.log`), asserted:
`FINGERPRINT PASS: revision 2026-12-23-a; anchors 6 of 6, 4 re-derived; rows 110: frozen 107 of 107 equal, tracked 2, reported 1`.

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,382 | 623,787 | reported | `d74ceb2da62bbe8d152a345f4469cb05bd6d54bc77feecd81e67b6fe8356635e` |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11,255 | frozen equal | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` |
| `research/twap-divergence.py` | 1,135 | 50,928 | frozen equal | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` |
| `research/selftest-twap-divergence.py` | 376 | 16,736 | frozen equal | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` |
| `research/tz02-distribution.py` | 334 | 14,511 | tracked | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` |
| `research/pfair.py` | 441 | 19,357 | frozen equal | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` |
| `research/selftest-pfair.py` | 619 | 32,559 | frozen equal | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` |
| `research/tz06-calibration.py` | 577 | 27,138 | frozen equal | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` |
| `research/tz07a-variance-time.py` | 623 | 28,414 | frozen equal | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` |
| `research/tz07b-settlement-dispersion.py` | 515 | 24,926 | frozen equal | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` |
| `research/tz08a-out-of-sample.py` | 745 | 38,822 | frozen equal | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` |
| `research/tz09-disk-inventory.py` | 894 | 41,004 | frozen equal | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` |
| `research/tz10b-sigma-or-link.py` | 1,224 | 61,018 | frozen equal | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` |
| `research/tz11a-student-link.py` | 1,231 | 64,732 | frozen equal | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` |
| `research/tz12-sized-gate.py` | 1,157 | 61,637 | frozen equal | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` |
| `research/tz13-sized-gate-test3.py` | 1,074 | 53,901 | frozen equal | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` |
| `research/tz14-quote-inventory.py` | 2,124 | 109,972 | frozen equal | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` |
| `research/tz15-phase2-gate.py` | 1,517 | 73,799 | frozen equal | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` |
| `research/tz16a-phase2-decisive-gate.py` | 2,198 | 111,192 | frozen equal | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` |
| `research/tz17-settlement-chain.py` | 1,102 | 38,622 | frozen equal | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` |
| `research/tz18a-chainbook-capture.py` | 1,683 | 69,517 | frozen equal | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` |
| `research/tz20-capture-under-systemd.py` | 771 | 36,528 | frozen equal | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` |
| `research/tz21-recorder-memory.py` | 1,284 | 59,009 | frozen equal | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` |
| `research/tz23-maker-m0.py` | 1,184 | 54,885 | frozen equal | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` |
| `research/tz24-nesting-b2.py` | 1,535 | 76,142 | frozen equal | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` |
| `research/tz26-nesting-b3-capture.py` | 2,492 | 118,466 | frozen equal | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` |
| `research/tz27-pairbook-archive.py` | 2,078 | 106,284 | frozen equal | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` |
| `research/tz28-pairbook-archive-timer.py` | 1,438 | 74,576 | frozen equal | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` |
| `research/tz29-maker-m0-second-look.py` | 1,225 | 68,959 | frozen equal | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` |
| `research/tz30-nesting-b3-measure.py` | 2,518 | 131,119 | frozen equal | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` |
| `research/tz31-who-earns.py` | 1,523 | 84,775 | frozen equal | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` |
| `research/tz32-our-quoting.py` | 2,576 | 138,209 | frozen equal | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` |
| `research/tz33-reward-book-capture.py` | 3,542 | 175,160 | frozen equal | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` |
| `research/tz34-rewardbook-archive-timer.py` | 1,791 | 99,388 | frozen equal | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` |
| `research/tz35-advisor-deploy.py` | 802 | 42,049 | frozen equal | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` |
| `research/tz36-advisor-trust.py` | 582 | 32,925 | frozen equal | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` |
| `research/tz37-capital-allocation.py` | 808 | 51,269 | frozen equal | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` |
| `research/tz38-adv3-pit-validation.py` | 1,782 | 90,181 | frozen equal | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` |
| `research/tz39-advisor-checks.py` | 1,139 | 73,892 | frozen equal | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` |
| `research/tz40-advisor-strong.py` | 1,436 | 95,474 | frozen equal | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` |
| `research/tz42-advisor-registry.py` | 2,088 | 134,077 | frozen equal | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` |
| `research/tz43-l0-our-quote.py` | 3,056 | 152,905 | frozen equal | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` |
| `research/tz44-l0-inputs-release.py` | 1,616 | 90,703 | frozen equal | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` |
| `research/tz45-l0-rule-w.py` | 4,299 | 233,655 | frozen equal | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` |
| `research/tz46-capture-room.py` | 1,644 | 88,254 | frozen equal | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` |
| `research/tz49-live-host.py` | 2,127 | 113,254 | frozen equal | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` |
| `research/tz53-l1-account.py` | 3,324 | 188,378 | frozen equal | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` |
| `research/tz54-liq-guard.py` | 3,323 | 188,349 | frozen equal | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` |
| `research/tz55-liq-guard-v2.py` | 3,323 | 188,383 | frozen equal | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` |
| `research/tz66-liq-guard-v3.py` | 3,323 | 188,377 | frozen equal | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` |
| `research/tz68-liq-guard-v3-clean.py` | 3,323 | 188,399 | frozen equal | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` |
| `research/tz69-liq-guard-v3-panel.py` | 3,323 | 188,399 | frozen equal | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | frozen equal | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | frozen equal | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `research/tz60-k0-poly-third-look.py` | 1,242 | 70,681 | frozen equal | `0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf` |
| `research/tz61-v2-round-trip.py` | 1,670 | 91,355 | frozen equal | `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f` |
| `research/tz73-sofia-retire.py` | 2,244 | 128,089 | frozen equal | `9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a` |
| `research/tz70-capture-host-ssh.py` | 2,256 | 117,502 | frozen equal | `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` |
| `research/tz74-pm0-maker.py` | 1,097 | 64,937 | frozen equal | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `research/tz75-pm1-weather.py` | 1,191 | 70,766 | frozen equal | `a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1` |
| `research/tz70a-capture-host-ssh.py` | 979 | 56,134 | frozen equal | `7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4` |
| `research/tz77-km1-v4.py` | 1,463 | 80,399 | frozen equal | `16bcd40c8003983b63ee772f4484f3a8282431fe46b26030e6c1deedee06923a` |
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | frozen equal | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `research/tz79-gf1-unit.py` | 209 | 9,191 | frozen equal | `83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9` |
| `research/tz80-wx1-paper.py` | 106 | 4,607 | frozen equal | `11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4` |
| `research/wx1-paper.py` | 1,609 | 88,672 | frozen equal | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `research/tz81a-wx1-past.py` | 1,197 | 68,123 | frozen equal | `9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48` |
| `research/wx1-model.txt` | 390 | 47,185 | frozen equal | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | frozen equal | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `research/tz59-k2-unit.py` | 537 | 25,600 | frozen equal | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` |
| `research/tz62-km0-maker.py` | 895 | 50,054 | frozen equal | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| `research/tz63a-k2-balance.py` | 793 | 40,440 | frozen equal | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` |
| `docs/l1-sign.html` | 218 | 11,846 | frozen equal | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` |
| `research/recorder/recorder.py` | 651 | 27,821 | frozen equal | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` |
| `research/recorder/config.py` | 112 | 4,773 | frozen equal | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` |
| `research/recorder/manifest.py` | 254 | 10,002 | frozen equal | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` |
| `research/recorder/analyze.py` | 813 | 34,705 | frozen equal | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` |
| `research/recorder/probe.py` | 227 | 9,324 | frozen equal | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` |
| `research/recorder/selftest.py` | 573 | 30,591 | frozen equal | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | frozen equal | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | frozen equal | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | frozen equal | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | frozen equal | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | frozen equal | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | frozen equal | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | frozen equal | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | frozen equal | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | frozen equal | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` |
| `deploy/systemd/l1-bot.service` | 29 | 1,014 | frozen equal | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` |
| `engine/l1-bot.py` | 3,656 | 188,968 | frozen equal | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` |
| `deploy/systemd/liq-guard.service` | 30 | 1,086 | frozen equal | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `guard/liq-guard.py` | 4,693 | 266,328 | frozen equal | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | frozen equal | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` |
| `engine/k2-bot.py` | 3,012 | 160,168 | frozen equal | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/km1-bot.py` | 4,127 | 249,043 | frozen equal | `184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2` |
| `engine/gf1-bot.py` | 2,086 | 125,219 | frozen equal | `00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc` |
| `engine/kalshi-attest.py` | 409 | 18,997 | frozen equal | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | frozen equal | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `research/tz71a-km1-v2.py` | 1,046 | 58,211 | frozen equal | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` |
| `research/tz72-km1-v3.py` | 1,063 | 59,536 | frozen equal | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | frozen equal | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `deploy/systemd/gf1-bot.service` | 33 | 1,402 | frozen equal | `013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2` |
| `deploy/systemd/wx1-paper.service` | 30 | 1,116 | frozen equal | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` |
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | frozen equal | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | frozen equal | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

## The blocker

**`read` asserted G-READ and it is FAIL; §1.7 answers that with BLOCKED, its counts quoted, and no repeat.** The gate has three
conditions (§3.3). Two held: `86` of `86` dates, and `86` of them with all ten strikes, where `82` were enough. The third did not:
"at most one market in fifty without a trade" is `17` of `860`, and `25` have none. `reread`, `score` and `pack` did not run;
`score` alone sets a result beside a price, so no result was, and no price, trade or result of a market of the `86` dates was
printed. The threshold was not touched and no request was made to find the cause (§2 item 4; map §7 item 77).

```
[2026-12-23T10:39:16Z] read: {"dates": 86, "inside": 32921, "markets": 860, "reasons": {"date": 270, "ticker": 8}, "sha256": {"answers.jsonl": "1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02", "markets.jsonl": "48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225", "trades.jsonl": "c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94"}, "silent": 25, "trades": 33991, "whole": 86}
[2026-12-23T10:39:16Z] requests {'api.elections.kalshi.com': 848}, retries {}; 0 replies replayed
[2026-12-23T10:39:16Z] G-READ FAIL: 86 of 86 dates, 86 of them with all ten strikes; 860 markets, 25 without a trade; 33991 trades, 32921 in their date
[2026-12-23T10:39:16Z] ASSERT BLOCKED: G-READ
B-RUN END exit=1 at read
```

**What the log says of §1.7's reason, "the venue no longer serves the dates whole".** For at least `15` of the `25` the log
does not bear it out: they are markets in which the venue's own listing counts no contract traded. `read_days` asks for a market's
trades only where the listing's `volume_fp` is above zero, and counts a market never asked as "without a trade" with the
rest. Of the `848` requests, none retried and none replayed, three at least were the cutoff's and the two listings', so `845` at most
were for trades. The `835` markets that hold trades took one each at least, which leaves `10` at most for the `25`. Whether any of those `10`
went to one of the `25` is not printed, and the files under `run/` that would say were not opened (§2 item 5). *This is the
Executor's arithmetic over the log and Appendix A's code, no line of the instrument's.*

## Evidence

**The gates before it, each PASS:** `ready=1`; the stage's three lines; `SELFTEST PASS: 67 of 67 checks` and
`SELFTEST PASS: 33 checks`, `exit 0`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory on the first read;
`NUMBER PASS - 2 of 2`, no ref; the instrument on `origin` at `405b419396e15a11aa7f3958284fb1727fc85fce`, pull request #82
opened, before `probe` began at 10:26:21 UTC and `read` at 10:29:22; `G-PROBE PASS`; `G-REHEARSAL PASS: 25 of 25 dates, 25 equal`.
**Not reached:** DETERMINISM, the reading, G-UPLOAD, G-DOWNLOAD and G-TAG; no Release and no tag was made.

**The files, by SHA-256**, under `/root/tz83-work/`, copied to `/root/btc-forensics/` by §9. **`run/` holds the `86` dates' replies
whole, their prices and results among them, unread;** `state.json` records no G-READ PASS.

| file | bytes | SHA-256 |
|---|---|---|
| `stage/research/tz83-eq0-quakes.py` | 54,550 | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` |
| `stage/research/tz83-shocks.txt` | 56,163 | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` |
| `stage/research/tz56-k0-favourite.py` | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `state.json` | 102 | `3006c4a20fd560b530da2f65e94849f120c76d400bbb88a605bf123acd059c7c` |
| `read-ledger.jsonl` | 250 | `392fe0785d5a98c5d810ee83338f927ec40ab0ac2f5e742b47adf92dac0f7ae4` |
| `rehearsal/markets.jsonl` | 27,223 | `48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9` |
| `rehearsal/answers.jsonl` | 13,578 | `9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f` |
| `rehearsal/trades.jsonl` | 722,693 | `42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0` |
| `rehearsal/raw.jsonl.gz` | 874,297 | `64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299` |
| `rehearsal/raw.jsonl.gz.idx` | 1,758 | `1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616` |
| `run/markets.jsonl` | 92,806 | `48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225` |
| `run/answers.jsonl` | 46,756 | `1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02` |
| `run/trades.jsonl` | 1,281,656 | `c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94` |
| `run/raw.jsonl.gz` | 1,640,011 | `be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c` |
| `run/raw.jsonl.gz.idx` | 6,173 | `1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40` |
| `logs/00-ready.log` | 149 | `6a1ae74b478cb10ccd9a0cf7a5ab0f04c6db933493d35184f025e994a6ba4fcd` |
| `logs/01-selftest.log` | 2,962 | `33f69220894c7db767c3cab8cc5d987457382026a6aaad2f7d9e5deadf53e175` |
| `logs/01-stage.log` | 377 | `7ce5edb892055c2a3f20187ab59d7342027e7a1adc7c7065a7d3d59fd6bf1ff4` |
| `logs/02-fingerprint.log` | 20,318 | `2404d6223841cee275d8de6dea99e3ae5d7dc15f59032c362febc25bcdb3e42f` |
| `logs/03-host-gate.log` | 1,192 | `b154502f3ffad202dd9c9ce73071b226acefcd348a491574f3f5b71f8f28cccd` |
| `logs/05-number.log` | 315 | `9fe533bde8b76c30d57d4e5cdd9b42d78c0faeb70114332b0b547b9752901557` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 2,126 | `d99f54c72a1896999e0e609a146c412e99a0fa98008d6eedce72e2fd5a4b0d52` |
| `logs/31-pr.log` | 66 | `d575804d84bc718662f132efdf7c6763b62a91ffd639814a0e107102a6d36bab` |
| `logs/32-reclaim-scratch.log` | 43 | `db50e2b38adea88c1597af5324eb4b63c089b02e4252c6974ef708a2fbc0bf7d` |
| `logs/32-scratch.log` | 1,128 | `2f577942c67aac80c1d9b9101cfbb64da5c45e94ab07a871f40291d68a8ae528` |
| `logs/33-run.log` | 15,353 | `4cd0cae39b31d42001485b12178dea68093a16e3198627fad9903a37c6e12e27` |
| `logs/35-host.log` | 663 | `e3cf3adc6fa8aa0e5687b0676b1a48415b0c2b08e680dbbf7d5a249490501fdb` |
| `logs/35-refs.log` | 69 | `0becf9c5be6f717e3e9545ca4fc13a7ff5bd108339f17d77e1a0ae2052e0d1c1` |

**`logs/33-run.log`, whole:**

```
== probe 2026-12-23T10:26:21Z
[2026-12-23T10:26:21Z] MemAvailable 214720512 bytes, floor 121940000; free 8225144832 bytes, gate 5661691000
[2026-12-23T10:26:24Z] PROBE cutoff 2026-11-02T00:00:00Z; the older listing 606 markets, 598 of the dates; the newer 643, 623; one market of KXBIGGESTQUAKE-21DEC26-: 89 trades on the newer tape, 0 on the older
[2026-12-23T10:26:24Z] G-PROBE PASS: both listings and both tapes answer
[2026-12-23T10:26:24Z] PEAK 40824832 bytes; refused by the hook 0; exit 0
== rehearse 2026-12-23T10:26:24Z
[2026-12-23T10:26:24Z] MemAvailable 214036480 bytes, floor 121940000; free 8225038336 bytes, gate 5661691000
[2026-12-23T10:26:33Z] 2026-11-27: read; 10 markets, 497 trades, 9 s
[2026-12-23T10:26:40Z] 2026-11-28: read; 20 markets, 1030 trades, 16 s
[2026-12-23T10:26:47Z] 2026-11-29: read; 30 markets, 1816 trades, 23 s
[2026-12-23T10:26:54Z] 2026-11-30: read; 40 markets, 2210 trades, 30 s
[2026-12-23T10:27:01Z] 2026-12-01: read; 50 markets, 3118 trades, 37 s
[2026-12-23T10:27:08Z] 2026-12-02: read; 60 markets, 3851 trades, 44 s
[2026-12-23T10:27:15Z] 2026-12-03: read; 70 markets, 4514 trades, 51 s
[2026-12-23T10:27:22Z] 2026-12-04: read; 80 markets, 5435 trades, 58 s
[2026-12-23T10:27:29Z] 2026-12-05: read; 90 markets, 6131 trades, 65 s
[2026-12-23T10:27:36Z] 2026-12-06: read; 100 markets, 6844 trades, 72 s
[2026-12-23T10:27:43Z] 2026-12-07: read; 110 markets, 7593 trades, 79 s
[2026-12-23T10:27:50Z] 2026-12-08: read; 120 markets, 8403 trades, 86 s
[2026-12-23T10:27:57Z] 2026-12-09: read; 130 markets, 9094 trades, 93 s
[2026-12-23T10:28:04Z] 2026-12-10: read; 140 markets, 9885 trades, 100 s
[2026-12-23T10:28:11Z] 2026-12-11: read; 150 markets, 10637 trades, 107 s
[2026-12-23T10:28:18Z] 2026-12-12: read; 160 markets, 11097 trades, 114 s
[2026-12-23T10:28:25Z] 2026-12-13: read; 170 markets, 11838 trades, 121 s
[2026-12-23T10:28:32Z] 2026-12-14: read; 180 markets, 12658 trades, 128 s
[2026-12-23T10:28:39Z] 2026-12-15: read; 190 markets, 13614 trades, 135 s
[2026-12-23T10:28:46Z] 2026-12-16: read; 200 markets, 14548 trades, 142 s
[2026-12-23T10:28:53Z] 2026-12-17: read; 210 markets, 15321 trades, 149 s
[2026-12-23T10:29:00Z] 2026-12-18: read; 220 markets, 16233 trades, 156 s
[2026-12-23T10:29:07Z] 2026-12-19: read; 230 markets, 17372 trades, 163 s
[2026-12-23T10:29:14Z] 2026-12-20: read; 240 markets, 18456 trades, 170 s
[2026-12-23T10:29:21Z] 2026-12-21: read; 250 markets, 19563 trades, 177 s
[2026-12-23T10:29:21Z] wrote /root/tz83-work/rehearsal/markets.jsonl 27223 bytes sha256 48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9
[2026-12-23T10:29:21Z] wrote /root/tz83-work/rehearsal/answers.jsonl 13578 bytes sha256 9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f
[2026-12-23T10:29:21Z] wrote /root/tz83-work/rehearsal/trades.jsonl 722693 bytes sha256 42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0
[2026-12-23T10:29:21Z] rehearsal: {"dates": 25, "inside": 18832, "markets": 250, "reasons": {"date": 991, "ticker": 8}, "sha256": {"answers.jsonl": "9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f", "markets.jsonl": "48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9", "trades.jsonl": "42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0"}, "silent": 0, "trades": 19563, "whole": 25}; 253 requests, 0 replayed
[2026-12-23T10:29:22Z] REHEARSAL 2026-11-27: 17 orders, 82.07 contracts, 36.4045 USD, 6.2013 by the chance; the Architect's 17, 82.07, 36.4045, 6.2015: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-11-28: 14 orders, 90.00 contracts, -41.5548 USD, 6.6229 by the chance; the Architect's 14, 90.00, -41.5548, 6.6231: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-11-29: 14 orders, 77.09 contracts, 24.5201 USD, 5.7249 by the chance; the Architect's 14, 77.09, 24.5201, 5.7250: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-11-30: 14 orders, 93.87 contracts, -59.0915 USD, 1.8916 by the chance; the Architect's 14, 93.87, -59.0915, 1.8917: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-01: 21 orders, 97.25 contracts, 38.0659 USD, 7.0101 by the chance; the Architect's 21, 97.25, 38.0659, 7.0104: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-02: 20 orders, 95.85 contracts, 21.8873 USD, 5.8755 by the chance; the Architect's 20, 95.85, 21.8873, 5.8757: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-03: 15 orders, 55.72 contracts, 15.5133 USD, 4.3893 by the chance; the Architect's 15, 55.72, 15.5133, 4.3894: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-04: 14 orders, 74.36 contracts, -35.3442 USD, 1.9736 by the chance; the Architect's 14, 74.36, -35.3442, 1.9738: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-05: 18 orders, 77.70 contracts, -6.9728 USD, 4.1487 by the chance; the Architect's 18, 77.70, -6.9728, 4.1488: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-06: 16 orders, 86.92 contracts, 10.2081 USD, 5.9659 by the chance; the Architect's 16, 86.92, 10.2081, 5.9661: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-07: 18 orders, 86.20 contracts, 38.5726 USD, 5.3364 by the chance; the Architect's 18, 86.20, 38.5726, 5.3366: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-08: 15 orders, 90.00 contracts, 19.3713 USD, 6.8341 by the chance; the Architect's 15, 90.00, 19.3713, 6.8342: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-09: 23 orders, 90.00 contracts, -3.5662 USD, 5.4054 by the chance; the Architect's 23, 90.00, -3.5662, 5.4055: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-10: 17 orders, 80.00 contracts, 36.4009 USD, 5.9532 by the chance; the Architect's 17, 80.00, 36.4009, 5.9534: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-11: 16 orders, 70.00 contracts, 26.8502 USD, 6.0379 by the chance; the Architect's 16, 70.00, 26.8502, 6.0380: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-12: 20 orders, 78.61 contracts, 13.2297 USD, 6.2469 by the chance; the Architect's 20, 78.61, 13.2297, 6.2471: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-13: 13 orders, 71.66 contracts, 3.9923 USD, 4.8921 by the chance; the Architect's 13, 71.66, 3.9923, 4.8923: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-14: 16 orders, 43.71 contracts, 0.8686 USD, 2.9257 by the chance; the Architect's 16, 43.71, 0.8686, 2.9258: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-15: 15 orders, 53.92 contracts, 23.9261 USD, 3.6169 by the chance; the Architect's 15, 53.92, 23.9261, 3.6170: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-16: 8 orders, 57.28 contracts, 13.1538 USD, 2.6137 by the chance; the Architect's 8, 57.28, 13.1538, 2.6138: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-17: 15 orders, 51.21 contracts, 23.4566 USD, 3.9599 by the chance; the Architect's 15, 51.21, 23.4566, 3.9600: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-18: 17 orders, 54.06 contracts, -30.9259 USD, 2.2602 by the chance; the Architect's 17, 54.06, -30.9259, 2.2603: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-19: 13 orders, 60.00 contracts, -7.1197 USD, -0.1567 by the chance; the Architect's 13, 60.00, -7.1197, -0.1565: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-20: 17 orders, 53.93 contracts, 0.8977 USD, -4.5349 by the chance; the Architect's 17, 53.93, 0.8977, -4.5348: equal
[2026-12-23T10:29:22Z] REHEARSAL 2026-12-21: 11 orders, 69.10 contracts, 14.1348 USD, 1.9364 by the chance; the Architect's 11, 69.10, 14.1348, 1.9365: equal
[2026-12-23T10:29:22Z] REHEARSAL RULE 397 orders, 1840.51 contracts, 176.8787 USD, 103.1312 by the chance, 44.23 laid out a date; 25 units; a contract by dates +0.0995, t 1.4929; by the chance +0.0540, t 7.4796
[2026-12-23T10:29:22Z] G-REHEARSAL PASS: 25 of 25 dates, 25 equal
[2026-12-23T10:29:22Z] PEAK 40288256 bytes; refused by the hook 0; exit 0
== read 2026-12-23T10:29:22Z
[2026-12-23T10:29:22Z] MemAvailable 199057408 bytes, floor 121940000; free 8222785536 bytes, gate 5661691000
[2026-12-23T10:29:30Z] 2026-09-02: read; 10 markets, 28 trades, 8 s
[2026-12-23T10:29:36Z] 2026-09-03: read; 20 markets, 122 trades, 14 s
[2026-12-23T10:29:43Z] 2026-09-04: read; 30 markets, 306 trades, 20 s
[2026-12-23T10:29:50Z] 2026-09-05: read; 40 markets, 487 trades, 27 s
[2026-12-23T10:29:55Z] 2026-09-06: read; 50 markets, 694 trades, 33 s
[2026-12-23T10:30:02Z] 2026-09-07: read; 60 markets, 787 trades, 39 s
[2026-12-23T10:30:05Z] 2026-09-08: read; 70 markets, 843 trades, 43 s
[2026-12-23T10:30:09Z] 2026-09-09: read; 80 markets, 937 trades, 46 s
[2026-12-23T10:30:13Z] 2026-09-10: read; 90 markets, 985 trades, 51 s
[2026-12-23T10:30:19Z] 2026-09-11: read; 100 markets, 1063 trades, 57 s
[2026-12-23T10:30:23Z] 2026-09-12: read; 110 markets, 1087 trades, 61 s
[2026-12-23T10:30:30Z] 2026-09-13: read; 120 markets, 1188 trades, 68 s
[2026-12-23T10:30:37Z] 2026-09-14: read; 130 markets, 1343 trades, 75 s
[2026-12-23T10:30:44Z] 2026-09-15: read; 140 markets, 1430 trades, 82 s
[2026-12-23T10:30:51Z] 2026-09-16: read; 150 markets, 1495 trades, 89 s
[2026-12-23T10:30:58Z] 2026-09-17: read; 160 markets, 1634 trades, 96 s
[2026-12-23T10:31:05Z] 2026-09-18: read; 170 markets, 1836 trades, 103 s
[2026-12-23T10:31:12Z] 2026-09-19: read; 180 markets, 1893 trades, 110 s
[2026-12-23T10:31:19Z] 2026-09-20: read; 190 markets, 2138 trades, 117 s
[2026-12-23T10:31:26Z] 2026-09-21: read; 200 markets, 2288 trades, 124 s
[2026-12-23T10:31:33Z] 2026-09-22: read; 210 markets, 2541 trades, 131 s
[2026-12-23T10:31:40Z] 2026-09-23: read; 220 markets, 2751 trades, 138 s
[2026-12-23T10:31:47Z] 2026-09-24: read; 230 markets, 2816 trades, 145 s
[2026-12-23T10:31:54Z] 2026-09-25: read; 240 markets, 3166 trades, 152 s
[2026-12-23T10:32:01Z] 2026-09-26: read; 250 markets, 3403 trades, 159 s
[2026-12-23T10:32:08Z] 2026-09-27: read; 260 markets, 3576 trades, 166 s
[2026-12-23T10:32:15Z] 2026-09-28: read; 270 markets, 3722 trades, 173 s
[2026-12-23T10:32:22Z] 2026-09-29: read; 280 markets, 3920 trades, 180 s
[2026-12-23T10:32:29Z] 2026-09-30: read; 290 markets, 4109 trades, 187 s
[2026-12-23T10:32:36Z] 2026-10-01: read; 300 markets, 4262 trades, 194 s
[2026-12-23T10:32:43Z] 2026-10-02: read; 310 markets, 4541 trades, 201 s
[2026-12-23T10:32:50Z] 2026-10-03: read; 320 markets, 4763 trades, 208 s
[2026-12-23T10:32:57Z] 2026-10-04: read; 330 markets, 4947 trades, 215 s
[2026-12-23T10:33:04Z] 2026-10-05: read; 340 markets, 5182 trades, 222 s
[2026-12-23T10:33:11Z] 2026-10-06: read; 350 markets, 5441 trades, 229 s
[2026-12-23T10:33:18Z] 2026-10-07: read; 360 markets, 5717 trades, 236 s
[2026-12-23T10:33:25Z] 2026-10-08: read; 370 markets, 6315 trades, 243 s
[2026-12-23T10:33:32Z] 2026-10-09: read; 380 markets, 6669 trades, 250 s
[2026-12-23T10:33:39Z] 2026-10-10: read; 390 markets, 7295 trades, 257 s
[2026-12-23T10:33:46Z] 2026-10-11: read; 400 markets, 7792 trades, 264 s
[2026-12-23T10:33:53Z] 2026-10-12: read; 410 markets, 8361 trades, 271 s
[2026-12-23T10:34:00Z] 2026-10-13: read; 420 markets, 8830 trades, 278 s
[2026-12-23T10:34:07Z] 2026-10-14: read; 430 markets, 9270 trades, 285 s
[2026-12-23T10:34:15Z] 2026-10-15: read; 440 markets, 9693 trades, 292 s
[2026-12-23T10:34:22Z] 2026-10-16: read; 450 markets, 10206 trades, 299 s
[2026-12-23T10:34:29Z] 2026-10-17: read; 460 markets, 10705 trades, 306 s
[2026-12-23T10:34:36Z] 2026-10-18: read; 470 markets, 11023 trades, 313 s
[2026-12-23T10:34:43Z] 2026-10-19: read; 480 markets, 11545 trades, 320 s
[2026-12-23T10:34:50Z] 2026-10-20: read; 490 markets, 12487 trades, 327 s
[2026-12-23T10:34:57Z] 2026-10-21: read; 500 markets, 12855 trades, 334 s
[2026-12-23T10:35:04Z] 2026-10-22: read; 510 markets, 13183 trades, 341 s
[2026-12-23T10:35:11Z] 2026-10-23: read; 520 markets, 13564 trades, 348 s
[2026-12-23T10:35:18Z] 2026-10-24: read; 530 markets, 14258 trades, 355 s
[2026-12-23T10:35:25Z] 2026-10-25: read; 540 markets, 15180 trades, 362 s
[2026-12-23T10:35:32Z] 2026-10-26: read; 550 markets, 16018 trades, 369 s
[2026-12-23T10:35:39Z] 2026-10-27: read; 560 markets, 16628 trades, 376 s
[2026-12-23T10:35:46Z] 2026-10-28: read; 570 markets, 17398 trades, 383 s
[2026-12-23T10:35:53Z] 2026-10-29: read; 580 markets, 17800 trades, 390 s
[2026-12-23T10:36:00Z] 2026-10-30: read; 590 markets, 18449 trades, 397 s
[2026-12-23T10:36:07Z] 2026-10-31: read; 600 markets, 19160 trades, 404 s
[2026-12-23T10:36:14Z] 2026-11-01: read; 610 markets, 19926 trades, 411 s
[2026-12-23T10:36:28Z] 2026-11-02: read; 620 markets, 20561 trades, 425 s
[2026-12-23T10:36:35Z] 2026-11-03: read; 630 markets, 21156 trades, 432 s
[2026-12-23T10:36:42Z] 2026-11-04: read; 640 markets, 21714 trades, 439 s
[2026-12-23T10:36:49Z] 2026-11-05: read; 650 markets, 22327 trades, 446 s
[2026-12-23T10:36:56Z] 2026-11-06: read; 660 markets, 22838 trades, 453 s
[2026-12-23T10:37:03Z] 2026-11-07: read; 670 markets, 23527 trades, 460 s
[2026-12-23T10:37:10Z] 2026-11-08: read; 680 markets, 24124 trades, 467 s
[2026-12-23T10:37:17Z] 2026-11-09: read; 690 markets, 24921 trades, 474 s
[2026-12-23T10:37:24Z] 2026-11-10: read; 700 markets, 25623 trades, 481 s
[2026-12-23T10:37:31Z] 2026-11-11: read; 710 markets, 26108 trades, 488 s
[2026-12-23T10:37:38Z] 2026-11-12: read; 720 markets, 26607 trades, 496 s
[2026-12-23T10:37:45Z] 2026-11-13: read; 730 markets, 27193 trades, 502 s
[2026-12-23T10:37:52Z] 2026-11-14: read; 740 markets, 27795 trades, 509 s
[2026-12-23T10:37:59Z] 2026-11-15: read; 750 markets, 28167 trades, 516 s
[2026-12-23T10:38:06Z] 2026-11-16: read; 760 markets, 28867 trades, 523 s
[2026-12-23T10:38:13Z] 2026-11-17: read; 770 markets, 29365 trades, 530 s
[2026-12-23T10:38:20Z] 2026-11-18: read; 780 markets, 29810 trades, 537 s
[2026-12-23T10:38:27Z] 2026-11-19: read; 790 markets, 30296 trades, 544 s
[2026-12-23T10:38:34Z] 2026-11-20: read; 800 markets, 30746 trades, 551 s
[2026-12-23T10:38:41Z] 2026-11-21: read; 810 markets, 31208 trades, 558 s
[2026-12-23T10:38:48Z] 2026-11-22: read; 820 markets, 31658 trades, 566 s
[2026-12-23T10:38:55Z] 2026-11-23: read; 830 markets, 32236 trades, 572 s
[2026-12-23T10:39:02Z] 2026-11-24: read; 840 markets, 32914 trades, 579 s
[2026-12-23T10:39:09Z] 2026-11-25: read; 850 markets, 33521 trades, 586 s
[2026-12-23T10:39:16Z] 2026-11-26: read; 860 markets, 33991 trades, 593 s
[2026-12-23T10:39:16Z] wrote /root/tz83-work/run/markets.jsonl 92806 bytes sha256 48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225
[2026-12-23T10:39:16Z] wrote /root/tz83-work/run/answers.jsonl 46756 bytes sha256 1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02
[2026-12-23T10:39:16Z] wrote /root/tz83-work/run/trades.jsonl 1281656 bytes sha256 c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94
[2026-12-23T10:39:16Z] read: {"dates": 86, "inside": 32921, "markets": 860, "reasons": {"date": 270, "ticker": 8}, "sha256": {"answers.jsonl": "1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02", "markets.jsonl": "48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225", "trades.jsonl": "c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94"}, "silent": 25, "trades": 33991, "whole": 86}
[2026-12-23T10:39:16Z] requests {'api.elections.kalshi.com': 848}, retries {}; 0 replies replayed
[2026-12-23T10:39:16Z] G-READ FAIL: 86 of 86 dates, 86 of them with all ten strikes; 860 markets, 25 without a trade; 33991 trades, 32921 in their date
[2026-12-23T10:39:16Z] PEAK 40513536 bytes; refused by the hook 0; exit 1
[2026-12-23T10:39:16Z] ASSERT BLOCKED: G-READ
B-RUN END exit=1 at read
```

**The branch and the pull request** (`logs/31-branch.log`, without git's advice on the committer's name, and `logs/31-pr.log`).
§3.1's commit message carries a trailer, and the pull request was made with `--body` beside `--fill`; each names Claude Code as
the author, as the session's own rules ask.

```
bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888  research/tz83-eq0-quakes.py
02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5  research/tz83-shocks.txt
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
974	0	research/tz83-eq0-quakes.py
1359	0	research/tz83-shocks.txt
push exit=0
405b419396e15a11aa7f3958284fb1727fc85fce	refs/heads/tz-83-eq0-quakes
405b419396e15a11aa7f3958284fb1727fc85fce
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/82
pr exit=0
```

**§3.2:** `scratch` named the four directories beside this session's own live, none earlier; B-RECLAIM-SCRATCH stopped at `earlier: 0`.

**§3.5, the closing reads** (`logs/35-host.log`, `logs/35-refs.log`): the three units as at §0.3, each active with the same process.

```
Wed Dec 23 10:39:40 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     189756 kB
SwapTotal:       3174396 kB
SwapFree:        2290980 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8219410432
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active

MainPID=2953409
NRestarts=0
Id=wx1-paper.service
ActiveState=active
4052
1
/root/btc-5m-twap       bad16a3 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz83-work/wt      405b419 [tz-83-eq0-quakes]
```

```
405b419396e15a11aa7f3958284fb1727fc85fce	refs/heads/tz-83-eq0-quakes
```

**The separation self-check (contract §4.2)**, run before the report's commit:

```
$ git rev-list origin/main | grep -c 405b419396e15a11aa7f3958284fb1727fc85fce
0
$ git diff --name-only origin/main origin/tz-83-eq0-quakes
research/tz83-eq0-quakes.py
research/tz83-shocks.txt
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

The third prints nothing.

**B-RECLAIM** (§9), whole and unfiltered:

```
[2026-12-23T10:40:21Z] reclaim: 5906 report tokens; forensic store holds 4052 files; the Release tz-83-eq0-inputs proved 0 assets
[2026-12-23T10:40:21Z] reclaim: /root/tz83-work/wt skipped: no file but its HEAD's, and HEAD 405b419396e15a11aa7f3958284fb1727fc85fce is its upstream's
[2026-12-23T10:40:21Z] R copied 392fe0785d5a98c5d810ee83338f927ec40ab0ac2f5e742b47adf92dac0f7ae4 /root/btc-forensics/tz83-work--read-ledger.jsonl
[2026-12-23T10:40:21Z] R copied 3006c4a20fd560b530da2f65e94849f120c76d400bbb88a605bf123acd059c7c /root/btc-forensics/tz83-work--state.json
[2026-12-23T10:40:21Z] R copied 6a1ae74b478cb10ccd9a0cf7a5ab0f04c6db933493d35184f025e994a6ba4fcd /root/btc-forensics/tz83-work--logs--00-ready.log
[2026-12-23T10:40:21Z] R copied 33f69220894c7db767c3cab8cc5d987457382026a6aaad2f7d9e5deadf53e175 /root/btc-forensics/tz83-work--logs--01-selftest.log
[2026-12-23T10:40:21Z] R copied 7ce5edb892055c2a3f20187ab59d7342027e7a1adc7c7065a7d3d59fd6bf1ff4 /root/btc-forensics/tz83-work--logs--01-stage.log
[2026-12-23T10:40:21Z] R copied 2404d6223841cee275d8de6dea99e3ae5d7dc15f59032c362febc25bcdb3e42f /root/btc-forensics/tz83-work--logs--02-fingerprint.log
[2026-12-23T10:40:21Z] R copied b154502f3ffad202dd9c9ce73071b226acefcd348a491574f3f5b71f8f28cccd /root/btc-forensics/tz83-work--logs--03-host-gate.log
[2026-12-23T10:40:21Z] R copied 9fe533bde8b76c30d57d4e5cdd9b42d78c0faeb70114332b0b547b9752901557 /root/btc-forensics/tz83-work--logs--05-number.log
[2026-12-23T10:40:21Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz83-work--logs--05-refs.log
[2026-12-23T10:40:21Z] R copied d99f54c72a1896999e0e609a146c412e99a0fa98008d6eedce72e2fd5a4b0d52 /root/btc-forensics/tz83-work--logs--31-branch.log
[2026-12-23T10:40:21Z] R copied d575804d84bc718662f132efdf7c6763b62a91ffd639814a0e107102a6d36bab /root/btc-forensics/tz83-work--logs--31-pr.log
[2026-12-23T10:40:21Z] R copied db50e2b38adea88c1597af5324eb4b63c089b02e4252c6974ef708a2fbc0bf7d /root/btc-forensics/tz83-work--logs--32-reclaim-scratch.log
[2026-12-23T10:40:21Z] R copied 2f577942c67aac80c1d9b9101cfbb64da5c45e94ab07a871f40291d68a8ae528 /root/btc-forensics/tz83-work--logs--32-scratch.log
[2026-12-23T10:40:21Z] R copied 4cd0cae39b31d42001485b12178dea68093a16e3198627fad9903a37c6e12e27 /root/btc-forensics/tz83-work--logs--33-run.log
[2026-12-23T10:40:21Z] R copied e3cf3adc6fa8aa0e5687b0676b1a48415b0c2b08e680dbbf7d5a249490501fdb /root/btc-forensics/tz83-work--logs--35-host.log
[2026-12-23T10:40:21Z] R copied 0becf9c5be6f717e3e9545ca4fc13a7ff5bd108339f17d77e1a0ae2052e0d1c1 /root/btc-forensics/tz83-work--logs--35-refs.log
[2026-12-23T10:40:21Z] R copied 9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f /root/btc-forensics/tz83-work--rehearsal--answers.jsonl
[2026-12-23T10:40:21Z] R copied 48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9 /root/btc-forensics/tz83-work--rehearsal--markets.jsonl
[2026-12-23T10:40:21Z] R copied 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299 /root/btc-forensics/tz83-work--rehearsal--raw.jsonl.gz
[2026-12-23T10:40:21Z] R copied 1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616 /root/btc-forensics/tz83-work--rehearsal--raw.jsonl.gz.idx
[2026-12-23T10:40:21Z] R copied 42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0 /root/btc-forensics/tz83-work--rehearsal--trades.jsonl
[2026-12-23T10:40:21Z] R copied 1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02 /root/btc-forensics/tz83-work--run--answers.jsonl
[2026-12-23T10:40:21Z] R copied 48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225 /root/btc-forensics/tz83-work--run--markets.jsonl
[2026-12-23T10:40:21Z] R copied be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c /root/btc-forensics/tz83-work--run--raw.jsonl.gz
[2026-12-23T10:40:21Z] R copied 1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40 /root/btc-forensics/tz83-work--run--raw.jsonl.gz.idx
[2026-12-23T10:40:21Z] R copied c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94 /root/btc-forensics/tz83-work--run--trades.jsonl
[2026-12-23T10:40:21Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz83-work--stage--research--tz56-k0-favourite.py
[2026-12-23T10:40:21Z] R copied bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888 /root/btc-forensics/tz83-work--stage--research--tz83-eq0-quakes.py
[2026-12-23T10:40:21Z] R copied 02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5 /root/btc-forensics/tz83-work--stage--research--tz83-shocks.txt
[2026-12-23T10:40:21Z] RECLAIM PASS: 38 files considered, 29 named by a report, 0 kept by name, 29 copied, 0 already held, 0 left to the Release tz-83-eq0-inputs that holds them; forensic store 4052 -> 4081 files
[2026-12-23T10:40:21Z] PEAK 33349632 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole:

```
tz83-work exit=1
/root/btc-5m-twap       bad16a3 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
