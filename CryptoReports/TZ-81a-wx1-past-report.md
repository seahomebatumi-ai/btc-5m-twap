# TZ-81a report — WX1's rule on past days no one has read: **READING EARN; THE ROBOT'S TZ**

**For the Boss:**

1. **The reading is EARN, and the autumn units' mean, 10.8 cents a share, stands above one cent.** By the TZ's §1.5 the live robot's TZ is written next, without waiting for the paper run's first look. The Architect's verdict acts on it, not this run.
2. **The rule made 790 purchases on the past days; 427 won.** They earned 8.1 cents a share pooled, 7.2 cents as the mean of the 88 units, and 546.39 USD in all, after the fee. These are other traders' purchases, not a robot's, so this is a reason to risk a small, limited sum and no proof of income (TZ §1.6).
3. **Your next action:** send this report to the Architect. Pull request #80 stays unmerged until the Architect's verdict.

**Canonical filename:** `TZ-81a-wx1-past-report.md`. **Executor model:** Claude Opus 5.6, the first the TZ names; the session's
record gives it as set and as last served. Executed 2026-12-22 on the capture host from 21:44:57 UTC (`ready=1`). Every
figure is quoted from a line the instrument or a block printed; the logs are named by their files under
`/root/tz81a-work/logs/`, their forensic copies by the SHA-256 in §1.

## 0. Fingerprint

Required System Map revision `2026-12-22-c`; `SYSTEM-MAP.md` §0 reads `2026-12-22-c`. Anchors in map §0, each equal to the
TZ header's: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`,
`A6` `729f0bcdbee3`; `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint`. Primary checkout at `origin/main`
`1af1dc1bd3cf70e8f31fd46f0e2f90d1477025a5`.

`I0 fingerprint` (`logs/02-fingerprint.log`), asserted:
`FINGERPRINT PASS: revision 2026-12-22-c; anchors 6 of 6, 4 re-derived; rows 109: frozen 106 of 106 equal, tracked 2, reported 1`.

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,371 | 610,070 | reported | `584f5c0bb20c79f7de47dedf932ee94bccdeb09673e534a46907434f5301d474` |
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

## 1. Input

**What was read:** from Polymarket's `gamma-api`, `254` pages of events; from its `data-api`, `2016` pages of fills; from Iowa
State's archive, `178` requests, and from Ogimet's, `2`, the stations' reports — all of the past days, collected afresh by
this run. Beside them the rehearsal's `614` requests, of 2026-12-01 to 2026-12-16, read already and collected again, and the
probe's. Nothing of TZ-81's kept replies was used. The model and the rule are the committed files staged below.

**Every file this report cites, by SHA-256**, under `/root/tz81a-work/`:

| file | bytes | SHA-256 |
|---|---|---|
| `stage/research/tz81a-wx1-past.py` | 68,123 | `9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48` |
| `stage/research/tz56-k0-favourite.py` | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/research/wx1-paper.py` | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `stage/research/wx1-model.txt` | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |
| `state.json` | 873 | `c2fee3a98cf3187a8cd0e2e69cf7288adc94b92816b9c878bacd4033f4b633be` |
| `release-set.json` | 1,529 | `e12066c2aa2cef7935e4d5575a063e570a07a5976e74f4d364e93eff14ca0e19` |
| `release-notes.md` | 512 | `6844364ac0f63ccced90bd050bb8a1fe997863186e395e1a7ea7046ec81c4686` |
| `verify.json` | 2,907 | `138f5215cdf859b062f48c309d2ee43c70c81eec5004b5b60716e437359a085e` |
| `read-ledger.jsonl` | 869 | `f1be5170d6205ed3729ce9f0c44413319b0217c47ba187596b6727f4394eebde` |
| `run/score.json` | 28,185 | `0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d` |
| `run/events.jsonl` | 631,390 | `f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc` |
| `run/answers.jsonl` | 42,288 | `981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c` |
| `run/fills.jsonl` | 927,482 | `f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527` |
| `run/raw.jsonl.gz` | 75,402,610 | `a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb` |
| `run/raw.jsonl.gz.idx` | 22,519 | `3b5ddc19f788297ea1035aa6ba62a755d55ee2f413d3ae16c135be3c1f67cd00` |
| `rehearsal/events.jsonl` | 153,592 | `5cd29157bb3b9d128d5990c24d18a4703b1c09265f2a5341b9b3311290e8a0cf` |
| `rehearsal/answers.jsonl` | 10,676 | `fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c` |
| `rehearsal/fills.jsonl` | 140,627 | `d0737062300c235e2308c748ae7478ce51d84b8b73553d8809530633dd6cd8f4` |
| `rehearsal/raw.jsonl.gz` | 7,260,664 | `14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad` |
| `rehearsal/raw.jsonl.gz.idx` | 4,870 | `ed8ee525a34f9feb91b5a28153952f51ef920645f8d61df8731584f79ad76700` |
| `logs/00-ready.log` | 149 | `15f0f0193130bd677590985631ff98279a98354d3fef05db3ceb577e721f08dd` |
| `logs/01-selftest.log` | 5,353 | `05f938c84738313030a3617c712c01266e9335f4d3bdd68f381c603ad084ccc7` |
| `logs/01-stage.log` | 498 | `e16b69ba866fe294e1382fe4b1f917f131cc5753a894b2331662fcb860c3c713` |
| `logs/02-fingerprint.log` | 20,123 | `293aae7873a8c63ae131f73110171fe840c38473969863ddfb722ed81e35467a` |
| `logs/03-host-gate.log` | 1,112 | `35f0d0fc041d7a0a0670b34f4b7cf57b27f7a39e0124e5b324b5f6d11fb00c40` |
| `logs/05-number.log` | 303 | `32416d22ececfb9dcec657a59fe1fd47cefe744930f89e64d592cd50e8fb6f15` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,774 | `c379b4b2a045c000be56f100bdac97edf54e801ceed79c6d6ea3b91b7b2465c9` |
| `logs/31-pr.log` | 193 | `14108aa41be345d754a54552af4701248c1de1d532dc9315568e25c70cefe72d` |
| `logs/32-reclaim-scratch.log` | 557 | `2a2e5d08dbb89940cea0450fb6973a55e520520215ff2f98ba4cadcfb2c9b27b` |
| `logs/32-scratch.log` | 814 | `5bf70a78fa67d5f2cad41e0fef2bd06d9b16ac3701dda34078d2c884d6c73b0d` |
| `logs/33-run.log` | 54,397 | `c011cfc437027850dd5893b4398077696a68fc3087f3fe78801bbe4fe14cd9e1` |
| `logs/34-upload.log` | 130 | `9c6043541958cff252980d58f5db35ed90f0080cf46a649ae7e22b8fe7a1d3cf` |
| `logs/34-verify.log` | 2,397 | `a927532506815f304992f2ce93b2954bb869cf744f0eeda2a47691b42557daab` |
| `logs/35-host.log` | 662 | `72164e3aa5e96fe08937e2408c06965f33cfc240005be314f3af189a76bad8a7` |
| `logs/35-refs.log` | 209 | `d86574a48673e70f42d86ce6ef8a45cf94939934c941d668b9070b9f28d33294` |

The three files of `reread/` are `run/`'s byte for byte (DETERMINISM, §2.6).

## 2. Measurements

### 2.1 §0.0 and §0.1 — whether the run may begin, and the stage (`logs/00-ready.log`, `logs/01-stage.log`)

```
ready=1 ; map ['2026-12-22-c']; 8274305024 bytes free on /var/lib, 5661691000 needed; MemAvailable 223760384, 121940000 needed; 2026-12-22T21:45:18Z
```

```
/root/tz81a-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz81a-work/stage/research/tz81a-wx1-past.py 1197 68123 9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48
/root/tz81a-work/stage/research/wx1-model.txt 390 47185 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e
/root/tz81a-work/stage/research/wx1-paper.py 1609 88672 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578
```

### 2.2 §0.3 — the capture host (`logs/03-host-gate.log`)

```
Tue Dec 22 09:45:20 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     206636 kB
SwapTotal:       3174396 kB
SwapFree:        2552556 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8273805312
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
3973
1
/root/btc-5m-twap       1af1dc1 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/5f05e2cb-1416-5537-bd66-5e08e0bfe2e7/scratchpad
total 32
drwx------  6 root root  4096 Dec 22 10:55 .
drwx------ 57 root root 12288 Dec 22 10:54 ..
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 22 10:54 d67a1e9a-967b-4491-b106-f83f120bd941
drwx------  5 root root  4096 Dec 22 10:54 f6237bf1-d9f7-525b-ba12-528588554f38
```

H1 one path; H2 `/dev/vda2`, `31612203008`, count `10`; H3 `3.12.3`; H4 `1`; `avail` `8273805312` bytes against
`5,661,691,000`; `MemAvailable` `206636` kB, `211,595,264` bytes, against `121,940,000`, on the first read.

### 2.3 §0.5 — the number and the refs

```
[2026-12-22T21:45:20Z] origin/main 1af1dc1bd3cf70e8f31fd46f0e2f90d1477025a5: 189 paths under CryptoTZ/ and CryptoReports/; of the number TZ-81a-: ['CryptoTZ/TZ-81a-wx1-past.md'] and []
[2026-12-22T21:45:20Z] NUMBER PASS - 2 of 2
[2026-12-22T21:45:20Z] PEAK 36515840 bytes; refused by the hook 0; exit 0
```

```
refs exit=0
```

### 2.4 G-PROBE and G-REHEARSAL (`logs/33-run.log`)

```
== probe 2026-12-22T21:46:02Z
[2026-12-22T21:46:02Z] MemAvailable 257916928 bytes, floor 121940000; free 8241352704 bytes, gate 5661691000
[2026-12-22T21:46:02Z] PROBE events: 9 of 10 listed followed
[2026-12-22T21:46:02Z] PROBE fills: 118 of one event, each of a side its document names
[2026-12-22T21:46:09Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T21:46:11Z] PROBE iowa state: 48 of the 48 routine reports of London City
[2026-12-22T21:46:11Z] PROBE ogimet: 48 of the 48 routine reports of London City
[2026-12-22T21:46:11Z] G-PROBE PASS: events, fills and 2 of 2 archives: iowa state, ogimet
[2026-12-22T21:46:11Z] PEAK 39018496 bytes; refused by the hook 0; exit 0
```

```
== rehearse 2026-12-22T21:46:11Z
[2026-12-22T21:46:12Z] MemAvailable 260456448 bytes, floor 121940000; free 8241315840 bytes, gate 5661691000
[2026-12-22T21:46:20Z] rehearsal: 16 dates, 464 events followed; not followed so far {'source': 16}; 8 s
[2026-12-22T21:48:27Z] iowa state holds 0.353 of MMMX's hours
[2026-12-22T21:48:49Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T21:49:58Z] rehearsal: read to 2026-12-16; 53417 fills of 464 events, 226 s
[2026-12-22T21:49:58Z] wrote /root/tz81a-work/rehearsal/events.jsonl 153592 bytes sha256 5cd29157bb3b9d128d5990c24d18a4703b1c09265f2a5341b9b3311290e8a0cf
[2026-12-22T21:49:58Z] wrote /root/tz81a-work/rehearsal/answers.jsonl 10676 bytes sha256 fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c
[2026-12-22T21:49:58Z] wrote /root/tz81a-work/rehearsal/fills.jsonl 140627 bytes sha256 d0737062300c235e2308c748ae7478ce51d84b8b73553d8809530633dd6cd8f4
[2026-12-22T21:49:58Z] rehearsal: {"bare": 0, "events": 464, "fills": 53417, "inside": 11774, "kept": 1549, "pages": 464, "reasons": {"source": 16}, "reports of iowa state": 28, "reports of ogimet": 1, "sha256": {"answers.jsonl": "fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c", "events.jsonl": "5cd29157bb3b9d128d5990c24d18a4703b1c09265f2a5341b9b3311290e8a0cf", "fills.jsonl": "d0737062300c235e2308c748ae7478ce51d84b8b73553d8809530633dd6cd8f4"}}; 614 requests, 0 replayed
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-01: 6 purchases, 43.5100 shares, 9.0262 USD; the Architect's 6, 43.51000000000000, 9.02621104883844: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-02: 4 purchases, 25.3100 shares, 6.7031 USD; the Architect's 4, 25.31000000000000, 6.70306821781297: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-03: 14 purchases, 118.7200 shares, 25.7561 USD; the Architect's 14, 118.72000000000000, 25.75610192338108: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-04: 4 purchases, 31.1500 shares, 13.9937 USD; the Architect's 4, 31.15000000000000, 13.99374979728651: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-05: 11 purchases, 92.7429 shares, -5.9407 USD; the Architect's 11, 92.74285600000000, -5.94069116884357: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-06: 11 purchases, 85.3994 shares, -1.5913 USD; the Architect's 11, 85.39938600000000, -1.59130493312460: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-07: 22 purchases, 186.4343 shares, 4.5263 USD; the Architect's 22, 186.43428600000000, 4.52630826974450: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-08: 15 purchases, 130.0000 shares, 32.8029 USD; the Architect's 15, 130.00000000000000, 32.80286785543341: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-09: 17 purchases, 140.0000 shares, 38.3112 USD; the Architect's 17, 140.00000000000000, 38.31117326989992: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-10: 7 purchases, 59.8790 shares, 7.7459 USD; the Architect's 7, 59.87903100000000, 7.74586940197901: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-11: 13 purchases, 98.1880 shares, -2.0331 USD; the Architect's 13, 98.18803200000000, -2.03311750142706: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-12: 11 purchases, 85.1358 shares, 20.8284 USD; the Architect's 11, 85.13575400000000, 20.82838327199822: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-13: 8 purchases, 65.0000 shares, 19.7171 USD; the Architect's 8, 65.00000000000000, 19.71706090000000: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-14: 9 purchases, 70.9143 shares, -6.2109 USD; the Architect's 9, 70.91428200000000, -6.21091362578890: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-15: 10 purchases, 69.5208 shares, 13.8948 USD; the Architect's 10, 69.52083400000000, 13.89478439184889: equal
[2026-12-22T21:49:58Z] REHEARSAL 2026-12-16: 13 purchases, 101.4100 shares, 4.9356 USD; the Architect's 13, 101.41000000000000, 4.93561771759153: equal
[2026-12-22T21:49:58Z] G-REHEARSAL PASS: 464 of 464 events, 16 of 16 days equal, 0 purchases apart
[2026-12-22T21:49:58Z] PEAK 42856448 bytes; refused by the hook 0; exit 0
```

### 2.5 G-READ

```
== read 2026-12-22T21:49:58Z
[2026-12-22T21:49:58Z] MemAvailable 244326400 bytes, floor 121940000; free 8233889792 bytes, gate 5661691000
[2026-12-22T21:50:18Z] spring and summer: 122 dates, 1141 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 149, 'station': 18}; 20 s
[2026-12-22T21:50:31Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T21:53:37Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T21:57:21Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T21:58:51Z] iowa state holds 0.271 of MMMX's hours
[2026-12-22T22:03:18Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T22:03:32Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T22:06:07Z] spring and summer: read to 2026-08-29; 590676 fills of 1141 events, 969 s
[2026-12-22T22:06:18Z] autumn: 18 dates, 747 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 167, 'station': 18}; 980 s
[2026-12-22T22:09:40Z] iowa state holds 0.436 of MMMX's hours
[2026-12-22T22:10:40Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 8; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T22:13:11Z] autumn: read to 2026-11-15; 652008 fills of 1888 events, 1393 s
[2026-12-22T22:13:11Z] wrote /root/tz81a-work/run/events.jsonl 631390 bytes sha256 f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc
[2026-12-22T22:13:11Z] wrote /root/tz81a-work/run/answers.jsonl 42288 bytes sha256 981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c
[2026-12-22T22:13:11Z] wrote /root/tz81a-work/run/fills.jsonl 927482 bytes sha256 f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527
[2026-12-22T22:13:11Z] read: {"bare": 0, "events": 1888, "fills": 652008, "inside": 162325, "kept": 13534, "pages": 2016, "reasons": {"answer": 13, "slug": 35, "source": 167, "station": 18}, "reports of iowa state": 87, "reports of ogimet": 2, "sha256": {"answers.jsonl": "981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c", "events.jsonl": "f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc", "fills.jsonl": "f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527"}}
[2026-12-22T22:13:11Z] requests {'gamma-api.polymarket.com': 254, 'mesonet.agron.iastate.edu': 178, 'data-api.polymarket.com': 2016, 'www.ogimet.com': 2}, retries {'mesonet.agron.iastate.edu': 6}; 0 replies replayed
[2026-12-22T22:13:11Z] G-READ PASS: 1888 events, 652008 fills, 0 events without a report
[2026-12-22T22:13:11Z] PEAK 52137984 bytes; refused by the hook 0; exit 0
```

| count | value |
|---|---|
| dates | `140`: `122` and `18` |
| events followed | `1888`: `1141` of spring and summer, `747` of autumn |
| not followed, by reason | `source` `167`, `slug` `35`, `station` `18`, `answer` `13` |
| fills read; from 08:00 local to the end of the date; kept as candidates | `652008`; `162325`; `13534` |
| events without a report of their day | `0` |
| stations of a period, by archive | Iowa State `87`, Ogimet `2` — both Mexico City's (`MMMX`), whose hours Iowa State held `0.271` and `0.436` of |
| requests | `gamma-api` `254`, `data-api` `2016`, Iowa State `178`, Ogimet `2` |
| retries | Iowa State `6`, each a `429` waited out at the first wait |
| replies replayed | `0`: B-RUN ran once |

### 2.6 DETERMINISM, and the second runs of `score` and `pack`

```
== reread 2026-12-22T22:13:11Z
[2026-12-22T22:13:13Z] spring and summer: 122 dates, 1141 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 149, 'station': 18}; 1 s
[2026-12-22T22:13:26Z] spring and summer: read to 2026-08-29; 590676 fills of 1141 events, 15 s
[2026-12-22T22:13:28Z] autumn: 18 dates, 747 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 167, 'station': 18}; 16 s
[2026-12-22T22:13:30Z] autumn: read to 2026-11-15; 652008 fills of 1888 events, 18 s
[2026-12-22T22:13:30Z] wrote /root/tz81a-work/reread/events.jsonl 631390 bytes sha256 f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc
[2026-12-22T22:13:30Z] wrote /root/tz81a-work/reread/answers.jsonl 42288 bytes sha256 981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c
[2026-12-22T22:13:30Z] wrote /root/tz81a-work/reread/fills.jsonl 927482 bytes sha256 f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527
[2026-12-22T22:13:30Z] DETERMINISM PASS: 3 of 3 files from the kept replies, byte for byte
[2026-12-22T22:13:30Z] PEAK 53170176 bytes; refused by the hook 0; exit 0
```

```
== score 2026-12-22T22:13:30Z
[2026-12-22T22:13:31Z] answer gate: the files as recorded, both passes, HEAD d3a24c35c35870ee4adabd3a90d3e56aef9693b1 on origin
[2026-12-22T22:13:31Z] wrote /root/tz81a-work/run/score.json 28185 bytes sha256 0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d
[2026-12-22T22:13:31Z] PEAK 45170688 bytes; refused by the hook 0; exit 0
== score 2026-12-22T22:13:31Z
[2026-12-22T22:13:31Z] answer gate: the files as recorded, both passes, HEAD d3a24c35c35870ee4adabd3a90d3e56aef9693b1 on origin
[2026-12-22T22:13:32Z] unchanged /root/tz81a-work/run/score.json 28185 bytes sha256 0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d
[2026-12-22T22:13:32Z] PEAK 45174784 bytes; refused by the hook 0; exit 0
```

```
== pack 2026-12-22T22:13:32Z
[2026-12-22T22:13:32Z] answer gate: the files as recorded, both passes, HEAD d3a24c35c35870ee4adabd3a90d3e56aef9693b1 on origin
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-events.jsonl.gz 48950 bytes sha256 3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-answers.jsonl.gz 8211 bytes sha256 e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-fills.jsonl.gz 185420 bytes sha256 63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-rehearsal-events.jsonl.gz 11267 bytes sha256 27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-rehearsal-answers.jsonl.gz 1967 bytes sha256 50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release/tz81a-rehearsal-fills.jsonl.gz 23967 bytes sha256 5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release-set.json 1529 bytes sha256 e12066c2aa2cef7935e4d5575a063e570a07a5976e74f4d364e93eff14ca0e19
[2026-12-22T22:13:32Z] wrote /root/tz81a-work/release-notes.md 512 bytes sha256 6844364ac0f63ccced90bd050bb8a1fe997863186e395e1a7ea7046ec81c4686
[2026-12-22T22:13:32Z] PACK: 9 assets, 82971241 bytes
[2026-12-22T22:13:32Z] PEAK 38617088 bytes; refused by the hook 0; exit 0
== pack 2026-12-22T22:13:32Z
[2026-12-22T22:13:33Z] answer gate: the files as recorded, both passes, HEAD d3a24c35c35870ee4adabd3a90d3e56aef9693b1 on origin
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-events.jsonl.gz 48950 bytes sha256 3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-answers.jsonl.gz 8211 bytes sha256 e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-fills.jsonl.gz 185420 bytes sha256 63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-rehearsal-events.jsonl.gz 11267 bytes sha256 27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-rehearsal-answers.jsonl.gz 1967 bytes sha256 50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release/tz81a-rehearsal-fills.jsonl.gz 23967 bytes sha256 5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release-set.json 1529 bytes sha256 e12066c2aa2cef7935e4d5575a063e570a07a5976e74f4d364e93eff14ca0e19
[2026-12-22T22:13:33Z] unchanged /root/tz81a-work/release-notes.md 512 bytes sha256 6844364ac0f63ccced90bd050bb8a1fe997863186e395e1a7ea7046ec81c4686
[2026-12-22T22:13:33Z] PACK: 9 assets, 82971241 bytes
[2026-12-22T22:13:33Z] PEAK 38617088 bytes; refused by the hook 0; exit 0
B-RUN END exit=0 at pack
```

### 2.7 The reading — `score`'s lines but the barred

The lines are `score`'s, whole, in its order, without their instants; the second run printed the same.

```
UNIT 1 spring and summer, 2026-04-22 to 2026-04-23: 11 purchases, 5 won, 94.45 shares, 10.1626 USD, 0.1076 a share
UNIT 2 spring and summer, 2026-04-24 to 2026-04-25: 8 purchases, 4 won, 60.33 shares, 10.0066 USD, 0.1659 a share
UNIT 3 spring and summer, 2026-04-26 to 2026-04-27: 6 purchases, 3 won, 58.18 shares, 11.8981 USD, 0.2045 a share
UNIT 4 spring and summer, 2026-04-28 to 2026-04-29: 13 purchases, 9 won, 96.94 shares, 23.8157 USD, 0.2457 a share
UNIT 5 spring and summer, 2026-04-30 to 2026-04-30: 7 purchases, 4 won, 48.25 shares, 4.1910 USD, 0.0869 a share
UNIT 6 spring and summer, 2026-05-01 to 2026-05-03: 10 purchases, 1 won, 70.25 shares, -11.7722 USD, -0.1676 a share
UNIT 7 spring and summer, 2026-05-04 to 2026-05-05: 7 purchases, 3 won, 55.27 shares, 2.7171 USD, 0.0492 a share
UNIT 8 spring and summer, 2026-05-07 to 2026-05-08: 5 purchases, 2 won, 44.95 shares, -0.9353 USD, -0.0208 a share
UNIT 9 spring and summer, 2026-05-09 to 2026-05-10: 8 purchases, 3 won, 66.06 shares, -5.2495 USD, -0.0795 a share
UNIT 10 spring and summer, 2026-05-11 to 2026-05-11: 6 purchases, 3 won, 46.81 shares, -7.2806 USD, -0.1555 a share
UNIT 11 spring and summer, 2026-05-12 to 2026-05-12: 11 purchases, 6 won, 95.24 shares, 6.0099 USD, 0.0631 a share
UNIT 12 spring and summer, 2026-05-13 to 2026-05-13: 6 purchases, 3 won, 43.27 shares, 2.3444 USD, 0.0542 a share
UNIT 13 spring and summer, 2026-05-14 to 2026-05-14: 12 purchases, 6 won, 87.79 shares, 1.6545 USD, 0.0188 a share
UNIT 14 spring and summer, 2026-05-15 to 2026-05-25: 6 purchases, 4 won, 59.34 shares, 18.6666 USD, 0.3146 a share
UNIT 15 spring and summer, 2026-05-26 to 2026-05-27: 13 purchases, 7 won, 102.91 shares, 16.6985 USD, 0.1623 a share
UNIT 16 spring and summer, 2026-05-28 to 2026-05-28: 11 purchases, 5 won, 98.50 shares, 12.8599 USD, 0.1306 a share
UNIT 17 spring and summer, 2026-05-29 to 2026-05-29: 12 purchases, 6 won, 94.76 shares, 18.0348 USD, 0.1903 a share
UNIT 18 spring and summer, 2026-05-30 to 2026-05-31: 8 purchases, 2 won, 61.06 shares, -7.4476 USD, -0.1220 a share
UNIT 19 spring and summer, 2026-06-01 to 2026-06-01: 8 purchases, 4 won, 73.46 shares, 3.2316 USD, 0.0440 a share
UNIT 20 spring and summer, 2026-06-02 to 2026-06-02: 15 purchases, 8 won, 126.68 shares, 12.0949 USD, 0.0955 a share
UNIT 21 spring and summer, 2026-06-03 to 2026-06-03: 6 purchases, 2 won, 55.00 shares, -3.5216 USD, -0.0640 a share
UNIT 22 spring and summer, 2026-06-04 to 2026-06-04: 14 purchases, 9 won, 132.17 shares, 16.6174 USD, 0.1257 a share
UNIT 23 spring and summer, 2026-06-05 to 2026-06-05: 8 purchases, 4 won, 65.88 shares, 11.6815 USD, 0.1773 a share
UNIT 24 spring and summer, 2026-06-06 to 2026-06-06: 5 purchases, 3 won, 40.95 shares, -7.9783 USD, -0.1948 a share
UNIT 25 spring and summer, 2026-06-07 to 2026-06-07: 9 purchases, 4 won, 75.35 shares, -2.2545 USD, -0.0299 a share
UNIT 26 spring and summer, 2026-06-08 to 2026-06-08: 16 purchases, 10 won, 122.46 shares, 11.4279 USD, 0.0933 a share
UNIT 27 spring and summer, 2026-06-10 to 2026-06-10: 10 purchases, 6 won, 78.61 shares, 7.1673 USD, 0.0912 a share
UNIT 28 spring and summer, 2026-06-12 to 2026-06-12: 8 purchases, 5 won, 51.61 shares, -2.8063 USD, -0.0544 a share
UNIT 29 spring and summer, 2026-06-13 to 2026-06-13: 8 purchases, 4 won, 64.27 shares, 6.6615 USD, 0.1036 a share
UNIT 30 spring and summer, 2026-06-14 to 2026-06-14: 14 purchases, 7 won, 126.48 shares, 2.1864 USD, 0.0173 a share
UNIT 31 spring and summer, 2026-06-15 to 2026-06-15: 5 purchases, 2 won, 36.15 shares, -1.3523 USD, -0.0374 a share
UNIT 32 spring and summer, 2026-06-18 to 2026-06-18: 7 purchases, 4 won, 70.00 shares, 4.9544 USD, 0.0708 a share
UNIT 33 spring and summer, 2026-06-19 to 2026-06-19: 7 purchases, 5 won, 70.00 shares, 15.2206 USD, 0.2174 a share
UNIT 34 spring and summer, 2026-06-20 to 2026-06-20: 13 purchases, 6 won, 117.21 shares, 1.6515 USD, 0.0141 a share
UNIT 35 spring and summer, 2026-06-21 to 2026-06-22: 16 purchases, 7 won, 143.22 shares, 5.0281 USD, 0.0351 a share
UNIT 36 spring and summer, 2026-06-23 to 2026-06-23: 6 purchases, 3 won, 50.00 shares, 1.1445 USD, 0.0229 a share
UNIT 37 spring and summer, 2026-06-24 to 2026-06-24: 6 purchases, 3 won, 45.00 shares, 12.4474 USD, 0.2766 a share
UNIT 38 spring and summer, 2026-06-25 to 2026-06-27: 10 purchases, 5 won, 91.54 shares, 9.3510 USD, 0.1022 a share
UNIT 39 spring and summer, 2026-06-28 to 2026-06-28: 8 purchases, 3 won, 71.71 shares, 5.5163 USD, 0.0769 a share
UNIT 40 spring and summer, 2026-06-30 to 2026-07-01: 5 purchases, 3 won, 33.00 shares, 1.7462 USD, 0.0529 a share
UNIT 41 spring and summer, 2026-07-02 to 2026-07-03: 15 purchases, 8 won, 113.32 shares, -0.8275 USD, -0.0073 a share
UNIT 42 spring and summer, 2026-07-04 to 2026-07-04: 9 purchases, 7 won, 83.00 shares, 10.8418 USD, 0.1306 a share
UNIT 43 spring and summer, 2026-07-05 to 2026-07-05: 8 purchases, 4 won, 72.49 shares, 2.0836 USD, 0.0287 a share
UNIT 44 spring and summer, 2026-07-06 to 2026-07-06: 13 purchases, 7 won, 106.97 shares, -6.0091 USD, -0.0562 a share
UNIT 45 spring and summer, 2026-07-08 to 2026-07-09: 6 purchases, 5 won, 54.62 shares, 16.6268 USD, 0.3044 a share
UNIT 46 spring and summer, 2026-07-10 to 2026-07-10: 10 purchases, 6 won, 81.22 shares, 14.9593 USD, 0.1842 a share
UNIT 47 spring and summer, 2026-07-11 to 2026-07-12: 5 purchases, 5 won, 46.97 shares, 13.3995 USD, 0.2853 a share
UNIT 48 spring and summer, 2026-07-13 to 2026-07-13: 7 purchases, 4 won, 55.10 shares, 4.4488 USD, 0.0807 a share
UNIT 49 spring and summer, 2026-07-14 to 2026-07-15: 5 purchases, 0 won, 45.00 shares, -16.9883 USD, -0.3775 a share
UNIT 50 spring and summer, 2026-07-17 to 2026-07-17: 7 purchases, 2 won, 60.29 shares, -8.5316 USD, -0.1415 a share
UNIT 51 spring and summer, 2026-07-18 to 2026-07-18: 12 purchases, 8 won, 110.00 shares, 8.7848 USD, 0.0799 a share
UNIT 52 spring and summer, 2026-07-19 to 2026-07-19: 7 purchases, 2 won, 63.62 shares, -0.3228 USD, -0.0051 a share
UNIT 53 spring and summer, 2026-07-20 to 2026-07-21: 11 purchases, 4 won, 91.34 shares, -3.2558 USD, -0.0356 a share
UNIT 54 spring and summer, 2026-07-22 to 2026-07-22: 6 purchases, 3 won, 50.16 shares, -4.2381 USD, -0.0845 a share
UNIT 55 spring and summer, 2026-07-23 to 2026-07-25: 9 purchases, 6 won, 81.28 shares, 4.9976 USD, 0.0615 a share
UNIT 56 spring and summer, 2026-07-26 to 2026-07-27: 13 purchases, 8 won, 116.47 shares, 17.5376 USD, 0.1506 a share
UNIT 57 spring and summer, 2026-07-28 to 2026-08-05: 7 purchases, 3 won, 55.62 shares, -2.7764 USD, -0.0499 a share
UNIT 58 spring and summer, 2026-08-06 to 2026-08-07: 9 purchases, 4 won, 84.51 shares, 0.1989 USD, 0.0024 a share
UNIT 59 spring and summer, 2026-08-08 to 2026-08-08: 11 purchases, 4 won, 103.57 shares, -21.9039 USD, -0.2115 a share
UNIT 60 spring and summer, 2026-08-09 to 2026-08-10: 9 purchases, 3 won, 82.75 shares, -9.7962 USD, -0.1184 a share
UNIT 61 spring and summer, 2026-08-11 to 2026-08-11: 7 purchases, 4 won, 65.00 shares, 12.9738 USD, 0.1996 a share
UNIT 62 spring and summer, 2026-08-12 to 2026-08-12: 7 purchases, 4 won, 55.91 shares, 1.6987 USD, 0.0304 a share
UNIT 63 spring and summer, 2026-08-13 to 2026-08-19: 10 purchases, 4 won, 91.24 shares, 8.0165 USD, 0.0879 a share
UNIT 64 spring and summer, 2026-08-20 to 2026-08-21: 13 purchases, 12 won, 106.03 shares, 20.1671 USD, 0.1902 a share
UNIT 65 spring and summer, 2026-08-22 to 2026-08-22: 19 purchases, 14 won, 163.90 shares, 37.6092 USD, 0.2295 a share
UNIT 66 spring and summer, 2026-08-23 to 2026-08-23: 5 purchases, 3 won, 38.11 shares, -4.5493 USD, -0.1194 a share
UNIT 67 spring and summer, 2026-08-24 to 2026-08-24: 7 purchases, 7 won, 53.00 shares, 14.7632 USD, 0.2786 a share
UNIT 68 spring and summer, 2026-08-25 to 2026-08-25: 11 purchases, 9 won, 102.35 shares, 37.2437 USD, 0.3639 a share
UNIT 69 spring and summer, 2026-08-26 to 2026-08-26: 7 purchases, 3 won, 61.26 shares, 4.2511 USD, 0.0694 a share
UNIT 70 spring and summer, 2026-08-27 to 2026-08-27: 9 purchases, 4 won, 86.99 shares, 16.6165 USD, 0.1910 a share
UNIT 71 spring and summer, 2026-08-28 to 2026-08-28: 8 purchases, 6 won, 70.23 shares, 17.1239 USD, 0.2438 a share
UNIT 72 spring and summer, 2026-08-29 to 2026-08-29: 14 purchases, 8 won, 119.15 shares, 20.7027 USD, 0.1738 a share
UNIT 73 autumn, 2026-10-28 to 2026-10-29: 7 purchases, 4 won, 65.00 shares, 16.8412 USD, 0.2591 a share
UNIT 74 autumn, 2026-10-30 to 2026-10-31: 12 purchases, 5 won, 90.64 shares, -6.0018 USD, -0.0662 a share
UNIT 75 autumn, 2026-11-01 to 2026-11-01: 7 purchases, 5 won, 58.26 shares, 6.5975 USD, 0.1132 a share
UNIT 76 autumn, 2026-11-02 to 2026-11-02: 6 purchases, 3 won, 57.90 shares, 2.6393 USD, 0.0456 a share
UNIT 77 autumn, 2026-11-03 to 2026-11-03: 7 purchases, 3 won, 60.00 shares, -7.9394 USD, -0.1323 a share
UNIT 78 autumn, 2026-11-04 to 2026-11-04: 8 purchases, 6 won, 65.10 shares, 11.3951 USD, 0.1750 a share
UNIT 79 autumn, 2026-11-05 to 2026-11-05: 12 purchases, 5 won, 118.27 shares, 3.2076 USD, 0.0271 a share
UNIT 80 autumn, 2026-11-06 to 2026-11-06: 18 purchases, 12 won, 164.18 shares, 39.0510 USD, 0.2379 a share
UNIT 81 autumn, 2026-11-07 to 2026-11-07: 7 purchases, 3 won, 59.64 shares, 10.9729 USD, 0.1840 a share
UNIT 82 autumn, 2026-11-08 to 2026-11-08: 9 purchases, 3 won, 88.70 shares, 7.2942 USD, 0.0822 a share
UNIT 83 autumn, 2026-11-09 to 2026-11-09: 7 purchases, 2 won, 55.00 shares, -8.4924 USD, -0.1544 a share
UNIT 84 autumn, 2026-11-10 to 2026-11-10: 5 purchases, 5 won, 40.00 shares, 12.3922 USD, 0.3098 a share
UNIT 85 autumn, 2026-11-11 to 2026-11-11: 8 purchases, 7 won, 60.00 shares, 23.0175 USD, 0.3836 a share
UNIT 86 autumn, 2026-11-13 to 2026-11-13: 6 purchases, 4 won, 48.89 shares, 4.4250 USD, 0.0905 a share
UNIT 87 autumn, 2026-11-14 to 2026-11-14: 5 purchases, 2 won, 50.00 shares, 4.8687 USD, 0.0974 a share
UNIT 88 autumn, 2026-11-15 to 2026-11-15: 6 purchases, 4 won, 45.00 shares, 3.6892 USD, 0.0820 a share
```

```
RULE 790 purchases, 427 won, 0.0813 a share pooled, 546.39 USD in all, 88 units, mean 0.0725, t 4.795, 64 above 0
PERIOD spring and summer: 660 purchases, 354 won, 0.0755 a share pooled, 422.44 USD in all, 72 units, mean 0.0645, t 3.914, 51 above 0
PERIOD autumn: 130 purchases, 73 won, 0.1100 a share pooled, 123.96 USD in all, 16 units, mean 0.1084, t 2.898, 13 above 0
over 88 units: mean 0.072480 a share; t against 0 4.795068, against 0.01 4.133500; critical t 2.880386 at 1/400
the units of autumn: mean 0.108407 a share
READING EARN; THE ROBOT'S TZ
```

### 2.8 Barred — these decide nothing

Twelve terms, three settling sites, 43 cities.

```
BARRED the taker's own side alone: 715 purchases, 390 won, 0.0870 a share pooled, 534.70 USD in all, 83 units, mean 0.0842, t 5.732, 62 above 0
BARRED odds five minutes late: 781 purchases, 415 won, 0.0744 a share pooled, 493.62 USD in all, 88 units, mean 0.0671, t 4.412, 61 above 0
BARRED a purchase a minute later: 463 purchases, 251 won, 0.0793 a share pooled, 316.56 USD in all, 63 units, mean 0.0754, t 3.668, 47 above 0
BARRED 5 cents under the odds: 1095 purchases, 638 won, 0.0507 a share pooled, 475.69 USD in all, 103 units, mean 0.0463, t 3.984, 70 above 0
BARRED 15 cents: 617 purchases, 324 won, 0.0943 a share pooled, 497.60 USD in all, 76 units, mean 0.0881, t 4.656, 51 above 0
BARRED 20 cents: 490 purchases, 246 won, 0.1059 a share pooled, 441.33 USD in all, 62 units, mean 0.0921, t 3.910, 42 above 0
BARRED 08:00 to 16:00: 786 purchases, 392 won, 0.0487 a share pooled, 320.93 USD in all, 91 units, mean 0.0374, t 2.240, 51 above 0
BARRED from 20:00: 475 purchases, 259 won, 0.0941 a share pooled, 378.46 USD in all, 65 units, mean 0.0940, t 4.461, 48 above 0
BARRED 50 shares at most: 790 purchases, 427 won, 0.0788 a share pooled, 1137.37 USD in all, 88 units, mean 0.0662, t 3.500, 62 above 0
BARRED 200 shares at most: 790 purchases, 427 won, 0.0704 a share pooled, 1311.22 USD in all, 88 units, mean 0.0626, t 3.021, 62 above 0
BARRED fills of any size: 819 purchases, 439 won, 0.0882 a share pooled, 553.00 USD in all, 89 units, mean 0.0758, t 5.035, 62 above 0
BARRED the old fee, 0.05: 790 purchases, 427 won, 0.0746 a share pooled, 501.38 USD in all, 88 units, mean 0.0658, t 4.352, 63 above 0
BARRED settled by aviationweather.gov: the routine low its answer in 746 of 747 events; 130 purchases, 73 won, 0.1100 a share pooled, 123.96 USD in all, 16 units, mean 0.1084, t 2.898, 13 above 0
BARRED settled by www.weather.gov: the routine low its answer in 275 of 281 events; 55 purchases, 37 won, 0.2283 a share pooled, 109.47 USD in all, 6 units, mean 0.2204, t 4.478, 6 above 0
BARRED settled by www.wunderground.com: the routine low its answer in 843 of 860 events; 605 purchases, 317 won, 0.0612 a share pooled, 312.96 USD in all, 66 units, mean 0.0494, t 2.950, 45 above 0
BARRED CYYZ: 3 purchases, 3 won, 0.4674 a share pooled, 11.69 USD in all
BARRED EDDM: 5 purchases, 4 won, 0.4314 a share pooled, 19.47 USD in all
BARRED EFHK: 8 purchases, 4 won, -0.0327 a share pooled, -2.06 USD in all
BARRED EGLC: 51 purchases, 24 won, 0.0383 a share pooled, 16.34 USD in all
BARRED EHAM: 3 purchases, 1 won, 0.0340 a share pooled, 0.89 USD in all
BARRED EPWA: 7 purchases, 6 won, 0.4000 a share pooled, 22.07 USD in all
BARRED FACT: 3 purchases, 3 won, 0.4104 a share pooled, 12.31 USD in all
BARRED KATL: 4 purchases, 3 won, 0.2970 a share pooled, 11.36 USD in all
BARRED KAUS: 6 purchases, 1 won, 0.0168 a share pooled, 1.01 USD in all
BARRED KBKF: 1 purchases, 1 won, 0.9394 a share pooled, 9.39 USD in all
BARRED KDAL: 3 purchases, 2 won, 0.3907 a share pooled, 11.56 USD in all
BARRED KHOU: 3 purchases, 2 won, -0.0219 a share pooled, -0.44 USD in all
BARRED KLAX: 1 purchases, 0 won, -0.0908 a share pooled, -0.91 USD in all
BARRED KLGA: 109 purchases, 60 won, 0.0446 a share pooled, 42.05 USD in all
BARRED KMIA: 121 purchases, 68 won, 0.1147 a share pooled, 117.06 USD in all
BARRED KSEA: 4 purchases, 2 won, 0.0116 a share pooled, 0.41 USD in all
BARRED LEMD: 3 purchases, 3 won, 0.3727 a share pooled, 7.45 USD in all
BARRED LFPB: 33 purchases, 15 won, 0.0176 a share pooled, 4.53 USD in all
BARRED LIMC: 6 purchases, 4 won, 0.1656 a share pooled, 9.48 USD in all
BARRED LLBG: 3 purchases, 0 won, -0.3910 a share pooled, -11.59 USD in all
BARRED LTAC: 2 purchases, 0 won, -0.1138 a share pooled, -2.13 USD in all
BARRED LTFM: 2 purchases, 2 won, 0.4979 a share pooled, 9.96 USD in all
BARRED MPMG: 1 purchases, 1 won, 0.4069 a share pooled, 3.44 USD in all
BARRED NZWN: 1 purchases, 0 won, -0.2110 a share pooled, -2.11 USD in all
BARRED OEJN: 1 purchases, 1 won, 0.2979 a share pooled, 1.49 USD in all
BARRED RCSS: 4 purchases, 3 won, 0.2281 a share pooled, 7.15 USD in all
BARRED RJTT: 108 purchases, 51 won, 0.0457 a share pooled, 40.68 USD in all
BARRED RKPK: 6 purchases, 5 won, 0.1717 a share pooled, 8.41 USD in all
BARRED RKSI: 116 purchases, 57 won, 0.0294 a share pooled, 30.31 USD in all
BARRED RPLL: 3 purchases, 3 won, 0.2123 a share pooled, 5.66 USD in all
BARRED SAEZ: 3 purchases, 1 won, -0.4215 a share pooled, -9.70 USD in all
BARRED SBGR: 4 purchases, 4 won, 0.5122 a share pooled, 14.50 USD in all
BARRED UUWW: 2 purchases, 2 won, 0.3247 a share pooled, 4.87 USD in all
BARRED VILK: 2 purchases, 2 won, 0.1811 a share pooled, 3.06 USD in all
BARRED WSSS: 1 purchases, 1 won, 0.2481 a share pooled, 2.14 USD in all
BARRED ZBAA: 5 purchases, 5 won, 0.5733 a share pooled, 25.80 USD in all
BARRED ZGGG: 6 purchases, 5 won, 0.3802 a share pooled, 18.80 USD in all
BARRED ZGSZ: 7 purchases, 6 won, 0.2979 a share pooled, 17.87 USD in all
BARRED ZHHH: 2 purchases, 2 won, 0.3811 a share pooled, 5.72 USD in all
BARRED ZSPD: 130 purchases, 67 won, 0.0662 a share pooled, 73.50 USD in all
BARRED ZSQD: 2 purchases, 1 won, 0.0154 a share pooled, 0.23 USD in all
BARRED ZUCK: 4 purchases, 1 won, -0.0330 a share pooled, -1.15 USD in all
BARRED ZUUU: 1 purchases, 1 won, 0.5776 a share pooled, 5.78 USD in all
```

### 2.9 §3.2 — the directories beside this session (`logs/32-scratch.log`, `logs/32-reclaim-scratch.log`)

```
[2026-12-22T21:45:50Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-22T21:45:50Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-22T21:45:50Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-22T21:45:50Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-22T21:45:50Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-22T21:45:50Z] d67a1e9a-967b-4491-b106-f83f120bd941 born 2026-12-22T10:54:30Z: earlier
[2026-12-22T21:45:50Z] f6237bf1-d9f7-525b-ba12-528588554f38 born 2026-12-22T10:54:31Z: earlier
[2026-12-22T21:45:50Z] PEAK 36384768 bytes; refused by the hook 0; exit 0
```

```
Tue Dec 22 09:46:02 PM UTC 2026
earlier: 2
[2026-12-22T21:46:02Z] reclaim: 5802 report tokens; forensic store holds 3973 files; the Release tz-81a-wx1-past-inputs proved 0 assets
[2026-12-22T21:46:02Z] RECLAIM PASS: 7 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-81a-wx1-past-inputs that holds them; forensic store 3973 -> 3973 files
[2026-12-22T21:46:02Z] PEAK 37560320 bytes; refused by the hook 0; exit 0
d67a1e9a-967b-4491-b106-f83f120bd941 exit=1
f6237bf1-d9f7-525b-ba12-528588554f38 exit=1
```

### 2.10 §3.5 — the closing reads (`logs/35-host.log`, `logs/35-refs.log`)

```
Tue Dec 22 10:16:11 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     233128 kB
SwapTotal:       3174396 kB
SwapFree:        2521108 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8155131904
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
3973
1
/root/btc-5m-twap       1af1dc1 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz81a-work/wt     d3a24c3 [tz-81a-wx1-past]
```

```
dd50a4d8e723820692574d07cc4ebfc63ee05036	refs/heads/tz-81-wx1-past
d3a24c35c35870ee4adabd3a90d3e56aef9693b1	refs/heads/tz-81a-wx1-past
d3a24c35c35870ee4adabd3a90d3e56aef9693b1	refs/tags/tz-81a-wx1-past-inputs
```

The three units read the same as at §0.3 — `adv3-bot` `2495523`, `liq-guard` `2495552`, `wx1-paper` `2953409`, each active,
`NRestarts` `0`.

## 3. Publication

| what | value |
|---|---|
| branch | `tz-81a-wx1-past` at `d3a24c35c35870ee4adabd3a90d3e56aef9693b1`, on `origin` |
| pull request | #80, `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/80`, open, not merged |
| closed | #79, TZ-81's, unmerged; its branch kept at `dd50a4d8e723820692574d07cc4ebfc63ee05036` |
| Release | tag `tz-81a-wx1-past-inputs` at `d3a24c35c35870ee4adabd3a90d3e56aef9693b1`, not the latest, nine assets, `82971241` bytes |

**The order of push and reading** (map §7 item 84): the branch stood on `origin` by 21:45:34 UTC; `read` began at 21:49:58; the
first `score` began at 22:13:30.

`logs/31-branch.log` and `logs/31-pr.log`:

```
Tue Dec 22 09:45:31 PM UTC 2026
Preparing worktree (new branch 'tz-81a-wx1-past')
branch 'tz-81a-wx1-past' set up to track 'origin/main'.
HEAD is now at 1af1dc1 Add files via upload
9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48  research/tz81a-wx1-past.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  research/wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  research/wx1-model.txt
[tz-81a-wx1-past d3a24c3] TZ-81a: WX1's rule on past days no one has read, by days - research/tz81a-wx1-past.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 1197 insertions(+)
 create mode 100644 research/tz81a-wx1-past.py
1197	0	research/tz81a-wx1-past.py
remote: 
remote: Create a pull request for 'tz-81a-wx1-past' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-81a-wx1-past        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-81a-wx1-past -> tz-81a-wx1-past
branch 'tz-81a-wx1-past' set up to track 'origin/tz-81a-wx1-past'.
push exit=0
d3a24c35c35870ee4adabd3a90d3e56aef9693b1	refs/heads/tz-81a-wx1-past
d3a24c35c35870ee4adabd3a90d3e56aef9693b1
Tue Dec 22 09:45:34 PM UTC 2026
```

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/80
pr exit=0
✓ Closed pull request #79 (TZ-81: WX1's rule on past days no one has read, by days - research/tz81-wx1-past.py)
close exit=0
```

**The assets**, local against downloaded with no credential:

| asset | bytes | local SHA-256 | SHA-256 GitHub records; the download equal to it | |
|---|---|---|---|---|
| `tz81a-events.jsonl.gz` | 48,950 | `3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f` | `3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f` | equal |
| `tz81a-answers.jsonl.gz` | 8,211 | `e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2` | `e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2` | equal |
| `tz81a-fills.jsonl.gz` | 185,420 | `63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8` | `63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8` | equal |
| `tz81a-raw.jsonl.gz` | 75,402,610 | `a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb` | `a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb` | equal |
| `tz81a-score.json` | 28,185 | `0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d` | `0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d` | equal |
| `tz81a-rehearsal-events.jsonl.gz` | 11,267 | `27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95` | `27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95` | equal |
| `tz81a-rehearsal-answers.jsonl.gz` | 1,967 | `50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d` | `50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d` | equal |
| `tz81a-rehearsal-fills.jsonl.gz` | 23,967 | `5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c` | `5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c` | equal |
| `tz81a-rehearsal-raw.jsonl.gz` | 7,260,664 | `14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad` | `14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad` | equal |

`logs/34-upload.log` and `logs/34-verify.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-81a-wx1-past-inputs
upload exit=0
Tue Dec 22 10:13:53 PM UTC 2026
```

```
[2026-12-22T22:15:54Z] V tz81a-events.jsonl.gz                        api True digest sha256:3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f download True 48950 bytes
[2026-12-22T22:15:55Z] V tz81a-answers.jsonl.gz                       api True digest sha256:e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2 download True 8211 bytes
[2026-12-22T22:15:55Z] V tz81a-fills.jsonl.gz                         api True digest sha256:63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8 download True 185420 bytes
[2026-12-22T22:15:59Z] V tz81a-raw.jsonl.gz                           api True digest sha256:a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb download True 75402610 bytes
[2026-12-22T22:16:00Z] V tz81a-score.json                             api True digest sha256:0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d download True 28185 bytes
[2026-12-22T22:16:00Z] V tz81a-rehearsal-events.jsonl.gz              api True digest sha256:27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95 download True 11267 bytes
[2026-12-22T22:16:01Z] V tz81a-rehearsal-answers.jsonl.gz             api True digest sha256:50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d download True 1967 bytes
[2026-12-22T22:16:01Z] V tz81a-rehearsal-fills.jsonl.gz               api True digest sha256:5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c download True 23967 bytes
[2026-12-22T22:16:02Z] V tz81a-rehearsal-raw.jsonl.gz                 api True digest sha256:14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad download True 7260664 bytes
[2026-12-22T22:16:02Z] tag tz-81a-wx1-past-inputs on origin: [['d3a24c35c35870ee4adabd3a90d3e56aef9693b1', 'refs/tags/tz-81a-wx1-past-inputs']]; the pack's commit d3a24c35c35870ee4adabd3a90d3e56aef9693b1; the Release's target d3a24c35c35870ee4adabd3a90d3e56aef9693b1; assets beyond the set []
[2026-12-22T22:16:02Z] wrote /root/tz81a-work/verify.json 2907 bytes sha256 138f5215cdf859b062f48c309d2ee43c70c81eec5004b5b60716e437359a085e
[2026-12-22T22:16:02Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 82971241 bytes; G-TAG PASS: tz-81a-wx1-past-inputs at d3a24c35c35870ee4adabd3a90d3e56aef9693b1
[2026-12-22T22:16:02Z] PEAK 39411712 bytes; refused by the hook 0; exit 0
verify exit=0
```

**The separation self-check (contract §4.2)**, run before the report's commit:

```
$ git rev-list origin/main | grep -c d3a24c35c35870ee4adabd3a90d3e56aef9693b1
0
$ git diff --name-only origin/main origin/tz-81a-wx1-past
research/tz81a-wx1-past.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

The third prints nothing.

## 4. Gate

| gate | PASS | read | result |
|---|---|---|---|
| §0 | `ready=1`; the stage's four lines; both self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | each, §2.1 to §2.3 and §5 | **PASS** |
| **G-PROBE** | `G-PROBE PASS`, the archives that serve named | `2 of 2 archives: iowa state, ogimet` | **PASS** |
| **G-REHEARSAL** | `464` of `464` events, `14` of `16` days equal or more, `4` purchases apart or fewer | `464 of 464 events, 16 of 16 days equal, 0 purchases apart` | **PASS** |
| **G-READ**, **DETERMINISM** | `G-READ PASS`; `DETERMINISM PASS: 3 of 3`, the second runs unchanged | `1888 events, 652008 fills, 0 events without a report`; `3 of 3`; `score.json`, the packed files, `release-set.json` and `release-notes.md` `unchanged` | **PASS** |
| **the reading** | EARN, NO EARN or UNDECIDABLE | t against 0 **`4.795`** at or above the critical t `2.880`; t against one cent `4.134`; `88` units; mean `0.072480` a share | **EARN** |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `9 of 9` each, the tag at the pack's commit | `9 of 9`, `9 of 9`, `G-TAG PASS` | **PASS** |

**The late units' mean**, 2026-10-28 to 2026-11-15, `16` units: `0.108407` a share, above one cent. **`score`'s last line:**
`READING EARN; THE ROBOT'S TZ`.

**§1.5's row:** "**READING EARN; THE ROBOT'S TZ** — the late units' mean above one cent": "**the live robot's TZ is written
next**, without waiting for the paper run's first look". The Executor acts on no part of it. **§1.7's row:** `B-RUN END exit=0`,
on B-RUN's first run.

## 5. Validation

### V1 — §0.0, §0.1's script
`ready=1`; `4` of `4` lines at §0.1's lines, bytes and SHA-256; the script's exit `0`. **Asserted** by the script; `ready` read.

### V2 — `I0 selftest`
`SELFTEST PASS: 67 of 67 checks`, `SELFTEST PASS: 41 checks`, `exit 0` (`logs/01-selftest.log`). **Asserted.**

### V3 — `I0 fingerprint`
`106` of `106` frozen rows equal, `6` of `6` anchors, §0's line. **Asserted.**

### V4 — §0.3, §0.5
Six of six conditions on the first read; `NUMBER PASS - 2 of 2`; `refs exit=0`, no ref. **Asserted** by the instrument for the
number; the host's read off the log against the TZ's thresholds.

### V5 — §3.1
§0.1's four hashes; one file, `1197` and `0`; `push exit=0`; `ls-remote` the worktree's `HEAD`; #80 opened, `pr exit=0`; #79 closed,
`close exit=0`. **Read** off the logs; `answer_gate` **asserts** the commit on `origin` and the file's hash.

### V6 — B-RUN
`G-PROBE PASS`, `G-REHEARSAL PASS`, `G-READ PASS`, `DETERMINISM PASS: 3 of 3`, the second runs `unchanged`, `B-RUN END exit=0 at pack`.
**Asserted.**

### V7 — `score`'s units
`88` of `88` units printed and numbered in order; each unit's first date after the last date of the one before it, so no date in
two units; the fewest purchases in a unit `5`; their purchases sum to `790` and their won to `427`, `RULE`'s. **Asserted** by a short
script of the Executor's over `logs/33-run.log`'s lines, which is not the instrument's.

### V8 — §3.4
`upload exit=0`; `9 of 9` twice, `G-TAG PASS`, `verify exit=0`. **Asserted.**

### V9 — every mode
**Recorded, not asserted.** `refused by the hook 0` in every mode. `PEAK` in bytes, each under `60,000,000`: `selftest` `46370816`, `fingerprint` `39079936`, `number` `36515840`, `scratch` `36384768`, `reclaim` (§3.2) `37560320`, `probe` `39018496`, `rehearse` `42856448`, `read` `52137984`, `reread` `53170176`, `score` `45170688`, `score` `45174784`, `pack` `38617088`, `pack` `38617088`, `verify` `39411712`.

### V10 — §9
`RECLAIM PASS`, `reclaim exit=0`, `tz81a-work exit=1` and the worktree list — §7. **Asserted** by `reclaim`; the rest read.

## 6. What could not be implemented as written

No gate, step, rule or figure was changed. Five small departures and notes:

1. **The pull request's and the comment's text.** §3.1's `gh pr create … --fill` was run with `--body` beside it, one line that
   names Claude Code as the author; the comment that closed #79 is the TZ's sentence with a footer that says the same. The session's
   own rules ask for both. The commit's message is the TZ's, verbatim.
2. **Lines added to logs.** `logs/31-branch.log` carries `date -u` at its start and end and the worktree's `HEAD`, which date the
   push; `logs/34-verify.log` ends with `verify exit=`. No command of the TZ was changed for them.
3. **The map's reading was finished late.** §0's notes under its table and the ends of a few long rows the header names were cut in
   the first read and read in full only after §3.5. Nothing in them changed a step.
4. **`1888` events were followed, not the `1901` the TZ counts by name:** thirteen are out as `answer`, no one market alone resolved
   Yes, as in TZ-81's run (TZ §1.2).
5. **The primary checkout holds an untracked directory, `.claude/`,** there before the run. It was neither opened nor touched, and
   it is in no commit.

No block was refused and none was the Boss's.

## 7. Reclaim (TZ §9)

1. **The report's draft** stood uncommitted in the primary checkout before B-RECLAIM, naming by SHA-256 every file it cites.
2. **B-RECLAIM**, its output in the scratchpad as `9-reclaim.log`, whole and unfiltered:

```
[2026-12-22T22:17:30Z] reclaim: 5842 report tokens; forensic store holds 3973 files; the Release tz-81a-wx1-past-inputs proved 9 assets
[2026-12-22T22:17:30Z] reclaim: /root/tz81a-work/wt skipped: no file but its HEAD's, and HEAD d3a24c35c35870ee4adabd3a90d3e56aef9693b1 is its upstream's
[2026-12-22T22:17:30Z] R copied f1be5170d6205ed3729ce9f0c44413319b0217c47ba187596b6727f4394eebde /root/btc-forensics/tz81a-work--read-ledger.jsonl
[2026-12-22T22:17:30Z] R copied 6844364ac0f63ccced90bd050bb8a1fe997863186e395e1a7ea7046ec81c4686 /root/btc-forensics/tz81a-work--release-notes.md
[2026-12-22T22:17:30Z] R copied e12066c2aa2cef7935e4d5575a063e570a07a5976e74f4d364e93eff14ca0e19 /root/btc-forensics/tz81a-work--release-set.json
[2026-12-22T22:17:30Z] R copied c2fee3a98cf3187a8cd0e2e69cf7288adc94b92816b9c878bacd4033f4b633be /root/btc-forensics/tz81a-work--state.json
[2026-12-22T22:17:30Z] R copied 138f5215cdf859b062f48c309d2ee43c70c81eec5004b5b60716e437359a085e /root/btc-forensics/tz81a-work--verify.json
[2026-12-22T22:17:30Z] R copied 15f0f0193130bd677590985631ff98279a98354d3fef05db3ceb577e721f08dd /root/btc-forensics/tz81a-work--logs--00-ready.log
[2026-12-22T22:17:30Z] R copied 05f938c84738313030a3617c712c01266e9335f4d3bdd68f381c603ad084ccc7 /root/btc-forensics/tz81a-work--logs--01-selftest.log
[2026-12-22T22:17:30Z] R copied e16b69ba866fe294e1382fe4b1f917f131cc5753a894b2331662fcb860c3c713 /root/btc-forensics/tz81a-work--logs--01-stage.log
[2026-12-22T22:17:30Z] R copied 293aae7873a8c63ae131f73110171fe840c38473969863ddfb722ed81e35467a /root/btc-forensics/tz81a-work--logs--02-fingerprint.log
[2026-12-22T22:17:30Z] R copied 35f0d0fc041d7a0a0670b34f4b7cf57b27f7a39e0124e5b324b5f6d11fb00c40 /root/btc-forensics/tz81a-work--logs--03-host-gate.log
[2026-12-22T22:17:30Z] R copied 32416d22ececfb9dcec657a59fe1fd47cefe744930f89e64d592cd50e8fb6f15 /root/btc-forensics/tz81a-work--logs--05-number.log
[2026-12-22T22:17:30Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz81a-work--logs--05-refs.log
[2026-12-22T22:17:30Z] R copied c379b4b2a045c000be56f100bdac97edf54e801ceed79c6d6ea3b91b7b2465c9 /root/btc-forensics/tz81a-work--logs--31-branch.log
[2026-12-22T22:17:30Z] R copied 14108aa41be345d754a54552af4701248c1de1d532dc9315568e25c70cefe72d /root/btc-forensics/tz81a-work--logs--31-pr.log
[2026-12-22T22:17:30Z] R copied 2a2e5d08dbb89940cea0450fb6973a55e520520215ff2f98ba4cadcfb2c9b27b /root/btc-forensics/tz81a-work--logs--32-reclaim-scratch.log
[2026-12-22T22:17:30Z] R copied 5bf70a78fa67d5f2cad41e0fef2bd06d9b16ac3701dda34078d2c884d6c73b0d /root/btc-forensics/tz81a-work--logs--32-scratch.log
[2026-12-22T22:17:30Z] R copied c011cfc437027850dd5893b4398077696a68fc3087f3fe78801bbe4fe14cd9e1 /root/btc-forensics/tz81a-work--logs--33-run.log
[2026-12-22T22:17:30Z] R copied 9c6043541958cff252980d58f5db35ed90f0080cf46a649ae7e22b8fe7a1d3cf /root/btc-forensics/tz81a-work--logs--34-upload.log
[2026-12-22T22:17:30Z] R copied a927532506815f304992f2ce93b2954bb869cf744f0eeda2a47691b42557daab /root/btc-forensics/tz81a-work--logs--34-verify.log
[2026-12-22T22:17:30Z] R copied 72164e3aa5e96fe08937e2408c06965f33cfc240005be314f3af189a76bad8a7 /root/btc-forensics/tz81a-work--logs--35-host.log
[2026-12-22T22:17:30Z] R copied d86574a48673e70f42d86ce6ef8a45cf94939934c941d668b9070b9f28d33294 /root/btc-forensics/tz81a-work--logs--35-refs.log
[2026-12-22T22:17:30Z] R copied fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c /root/btc-forensics/tz81a-work--rehearsal--answers.jsonl
[2026-12-22T22:17:30Z] R copied 5cd29157bb3b9d128d5990c24d18a4703b1c09265f2a5341b9b3311290e8a0cf /root/btc-forensics/tz81a-work--rehearsal--events.jsonl
[2026-12-22T22:17:30Z] R copied d0737062300c235e2308c748ae7478ce51d84b8b73553d8809530633dd6cd8f4 /root/btc-forensics/tz81a-work--rehearsal--fills.jsonl
[2026-12-22T22:17:30Z] R release 14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad /root/tz81a-work/rehearsal/raw.jsonl.gz is tz81a-rehearsal-raw.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R copied ed8ee525a34f9feb91b5a28153952f51ef920645f8d61df8731584f79ad76700 /root/btc-forensics/tz81a-work--rehearsal--raw.jsonl.gz.idx
[2026-12-22T22:17:30Z] R release e08cc23180ee19c898a3122dcaa4eb915f4598b69fc2710f54244061c4d477c2 /root/tz81a-work/release/tz81a-answers.jsonl.gz is tz81a-answers.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 3695270b38b8849725bc2b721c125e98e82482ee1cad8e959fec14818f1bb31f /root/tz81a-work/release/tz81a-events.jsonl.gz is tz81a-events.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 63635bec4eda8f54fa8aa40353f30fb2c62efe5548dab3ce977aa29635c5f4b8 /root/tz81a-work/release/tz81a-fills.jsonl.gz is tz81a-fills.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb /root/tz81a-work/release/tz81a-raw.jsonl.gz is tz81a-raw.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 50bd1b1d24aff007d67d543e9e10ea00b56ddc29e980e636e195a4f7aaf00b0d /root/tz81a-work/release/tz81a-rehearsal-answers.jsonl.gz is tz81a-rehearsal-answers.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 27ed5df962047db325db1928fcacf1d5896981d5f978215ea7034a0776f75d95 /root/tz81a-work/release/tz81a-rehearsal-events.jsonl.gz is tz81a-rehearsal-events.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 5237fcb379ce156cd84035f68e9d2d11a4e0f1f650f787e894c2a70cbad08a3c /root/tz81a-work/release/tz81a-rehearsal-fills.jsonl.gz is tz81a-rehearsal-fills.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 14eb1bdce661f3113fe6811c03109a073afbd3fd6bfb2be7119d23b1457b5bad /root/tz81a-work/release/tz81a-rehearsal-raw.jsonl.gz is tz81a-rehearsal-raw.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R release 0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d /root/tz81a-work/release/tz81a-score.json is tz81a-score.json of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R copied 981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c /root/btc-forensics/tz81a-work--reread--answers.jsonl
[2026-12-22T22:17:30Z] R copied f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc /root/btc-forensics/tz81a-work--reread--events.jsonl
[2026-12-22T22:17:30Z] R copied f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527 /root/btc-forensics/tz81a-work--reread--fills.jsonl
[2026-12-22T22:17:30Z] R copied 981835c60ab4f2a60af859b754b9f2317dbc53c0034d95fc0cdd65f417623b4c /root/btc-forensics/tz81a-work--run--answers.jsonl
[2026-12-22T22:17:30Z] R copied f3a752a593222ebaee765e710fab279b9d861d1dccc0325539f1c803ba4144cc /root/btc-forensics/tz81a-work--run--events.jsonl
[2026-12-22T22:17:30Z] R copied f1ac3086039a1d014b2637d0c091165966738567d6e090dcc54ae450522e2527 /root/btc-forensics/tz81a-work--run--fills.jsonl
[2026-12-22T22:17:30Z] R release a9bf8f5d85a60a5577a49c2b5968f16c282aa0e435f251d2cbc3313235f110fb /root/tz81a-work/run/raw.jsonl.gz is tz81a-raw.jsonl.gz of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R copied 3b5ddc19f788297ea1035aa6ba62a755d55ee2f413d3ae16c135be3c1f67cd00 /root/btc-forensics/tz81a-work--run--raw.jsonl.gz.idx
[2026-12-22T22:17:30Z] R release 0375985022d1ed0de98949294c513bd72739db36292a1739dafe34da4b282b0d /root/tz81a-work/run/score.json is tz81a-score.json of tz-81a-wx1-past-inputs
[2026-12-22T22:17:30Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz81a-work--stage--research--tz56-k0-favourite.py
[2026-12-22T22:17:30Z] R copied 9ebcbd2808c16873920eee04212b9674b3a0d6bbf5aaedb93a3b422d54e37e48 /root/btc-forensics/tz81a-work--stage--research--tz81a-wx1-past.py
[2026-12-22T22:17:30Z] R copied 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e /root/btc-forensics/tz81a-work--stage--research--wx1-model.txt
[2026-12-22T22:17:30Z] R copied 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578 /root/btc-forensics/tz81a-work--stage--research--wx1-paper.py
[2026-12-22T22:17:30Z] RECLAIM PASS: 67 files considered, 48 named by a report, 0 kept by name, 36 copied, 0 already held, 12 left to the Release tz-81a-wx1-past-inputs that holds them; forensic store 3973 -> 4009 files
[2026-12-22T22:17:30Z] PEAK 38686720 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

3. **B-RECLAIM-OWN**, its output in the scratchpad as `9-own.log`, whole:

```
tz81a-work exit=1
/root/btc-5m-twap       1af1dc1 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

4. **This report** was finished from the logs already quoted in its draft, checked against their forensic copies
   (33 of the 36 files §1 names equal there by SHA-256, the other 3 held by the Release), and from the two outputs above, then committed and pushed to `main` alone.
