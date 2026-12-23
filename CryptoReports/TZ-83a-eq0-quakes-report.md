# TZ-83a report — EQ0's gate from the replies TZ-83 kept: **READING UNDECIDABLE** — `79` units, the money a contract `+0.0181` at t `0.5298`, by the chance `+0.0087` at t `0.4747`; the dates from 2026-12-23 are read by a second look

**For the Boss, first:**

1. **The reading: UNDECIDABLE** — `READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK`. No live unit is opened and the route is not closed; by §1.2 the same instrument reads the dates 2026-12-23 to 2027-01-20 on 2027-01-21, at the same terms.
2. **The seller on the `86` dates:** `1051` orders, `5299.91` contracts, `+0.0181` USD a contract by dates, `81.7831` USD in all; no real money was in it.
3. **Your next action:** send `DONE TZ-83a` to the Architect. Pull request #83 waits, unmerged, for his verdict.

**Executed** 2026-12-23 on the capture host, `ready=1` at 19:42:41 UTC. **Executor model:** Claude Opus 5.6, the first the TZ names; the session's record gives it as set and as last served at the start.

## 0. Fingerprint

**Map revision read:** `2026-12-23-c`, the one required. **Anchors read from map §0, each the TZ's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`. Primary checkout at `origin/main` `c540499c03a5e7f79616523065709cfa2a09c2f2`.

```
[2026-12-23T19:42:46Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-23T19:42:46Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-23T19:42:46Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-23T19:42:46Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-23T19:42:46Z] FINGERPRINT PASS: revision 2026-12-23-c; anchors 6 of 6, 4 re-derived; rows 115: frozen 112 of 112 equal, tracked 2, reported 1
[2026-12-23T19:42:46Z] FINGERPRINT PASS: revision 2026-12-23-c; anchors 6 of 6, 4 re-derived; rows 115: frozen 112 of 112 equal, tracked 2, reported 1
```

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,372 | 614,673 | reported | `ecbe9c1fb11942d3b08b8b824d005b3b6ff6a035a205455258ac2277f6f579bc` |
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
| `research/tz82-wx2-unit.py` | 61 | 2,950 | frozen equal | `0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e` |
| `research/tz83-eq0-quakes.py` | 974 | 54,550 | frozen equal | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` |
| `research/tz83-shocks.txt` | 1,359 | 56,163 | frozen equal | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` |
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
| `engine/wx2-bot.py` | 2,648 | 157,419 | frozen equal | `14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f` |
| `engine/kalshi-attest.py` | 409 | 18,997 | frozen equal | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | frozen equal | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `research/tz71a-km1-v2.py` | 1,046 | 58,211 | frozen equal | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` |
| `research/tz72-km1-v3.py` | 1,063 | 59,536 | frozen equal | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | frozen equal | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `deploy/systemd/gf1-bot.service` | 33 | 1,402 | frozen equal | `013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2` |
| `deploy/systemd/wx1-paper.service` | 30 | 1,116 | frozen equal | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` |
| `deploy/systemd/wx2-bot.service` | 33 | 1,444 | frozen equal | `38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad` |
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | frozen equal | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | frozen equal | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

## 1. Input

**Nothing was re-collected and no venue was asked.** The reading is made from the four files TZ-83 kept in `/root/btc-forensics/`, each asserted at §1.3's bytes and SHA-256 by `restore`: `848` replies of the `86` dates and `253` of the rehearsal's `25`. The files made of them are TZ-83's byte for byte: `860` markets and `33991` trades of the `86` dates, `250` markets and `19563` trades of the rehearsal.

```
== restore 2026-12-23T19:43:23Z
[2026-12-23T19:43:23Z] MemAvailable 235331584 bytes, floor 121940000; free 8203939840 bytes, gate 5661691000
[2026-12-23T19:43:23Z] wrote /root/tz83a-work/run/raw.jsonl.gz 1640011 bytes sha256 be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c
[2026-12-23T19:43:23Z] wrote /root/tz83a-work/run/raw.jsonl.gz.idx 6173 bytes sha256 1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40
[2026-12-23T19:43:23Z] wrote /root/tz83a-work/rehearsal/raw.jsonl.gz 874297 bytes sha256 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299
[2026-12-23T19:43:23Z] wrote /root/tz83a-work/rehearsal/raw.jsonl.gz.idx 1758 bytes sha256 1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616
[2026-12-23T19:43:23Z] G-RESTORE PASS: 4 of 4 files, each at the SHA-256 TZ-83's report names
[2026-12-23T19:43:23Z] PEAK 30998528 bytes; refused by the hook 0; exit 0
```

**§0.0 and §0.1** (`logs/00-ready.log`, `logs/01-stage.log`):

```
ready=1 ; map ['2026-12-23-c']; 8237658112 bytes free on /var/lib, 5661691000 needed; MemAvailable 202981376, 121940000 needed; 2026-12-23T19:42:41Z
/root/tz83a-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz83a-work/stage/research/tz83-eq0-quakes.py 974 54550 bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888
/root/tz83a-work/stage/research/tz83-shocks.txt 1359 56163 02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5
/root/tz83a-work/stage/research/tz83a-eq0-quakes.py 303 15682 bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52
```

**§0.3, the host gate** (`logs/03-host-gate.log`, whole): H1 to H4, the disk and the memory held on the first read.

```
Wed Dec 23 07:42:46 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     207604 kB
SwapTotal:       3174396 kB
SwapFree:        2436088 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8237322240
/var/lib/btc-recorder/btc-updown-5m/1795559700/manifest.json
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
4081
1
/root/btc-5m-twap       c540499 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/918ac4e6-65df-4fcd-ad37-bde4653a8f3f/scratchpad
total 44
drwx------  9 root root  4096 Dec 23 19:42 .
drwx------ 57 root root 12288 Dec 23 06:26 ..
drwx------  3 root root  4096 Dec 23 06:26 0807cce8-6592-48c9-abe4-89f994f63a27
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  4 root root  4096 Dec 23 10:25 7d983f7d-b8a2-4f68-9a95-14e5d2bf7b26
drwx------  5 root root  4096 Dec 23 06:26 7f5b4bea-73f5-5b2f-add0-955fe5fc2f58
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  4 root root  4096 Dec 23 19:42 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
drwx------  4 root root  4096 Dec 23 19:13 c253e00a-f707-4b16-8ef8-4d56d827cb19
```

**§0.5** (`logs/05-number.log`, `logs/05-refs.log`):

```
[2026-12-23T19:42:47Z] origin/main c540499c03a5e7f79616523065709cfa2a09c2f2: 195 paths under CryptoTZ/ and CryptoReports/; of the number TZ-83a-: ['CryptoTZ/TZ-83a-eq0-quakes.md'] and []
[2026-12-23T19:42:47Z] NUMBER PASS - 2 of 2
[2026-12-23T19:42:47Z] PEAK 30998528 bytes; refused by the hook 0; exit 0
refs exit=0
```

**Every file of the run, by SHA-256**, under `/root/tz83a-work/` as it stood before §9:

| file | bytes | SHA-256 |
|---|---|---|
| `stage/research/tz56-k0-favourite.py` | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/research/tz83-eq0-quakes.py` | 54,550 | `bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888` |
| `stage/research/tz83-shocks.txt` | 56,163 | `02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5` |
| `stage/research/tz83a-eq0-quakes.py` | 15,682 | `bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52` |
| `read-ledger.jsonl` | 743 | `5cf0c4741e348be7cd87d800ec49cb6226dfb8756ed4bb4f2ad48b87d2cb7f87` |
| `release-notes.md` | 431 | `6ee9856148f69b7f611e2d7ae6aecfc8adbdc7d6e68650639b305e8a53716b04` |
| `release-set.json` | 1,515 | `9f203686ead84e0fcf3eb4ff8061a12e9bebce69bd1cd15bde860805c7e08388` |
| `state.json` | 773 | `2048e9c4500dce6c17cfaca89d351784ccf288c85286cb51da8ef8c2bd3d37c0` |
| `verify.json` | 2,891 | `6f215e1adedf87392c61af3c76c4b98638fa8ed7faba427805ddb34bb7e85b7f` |
| `rehearsal/answers.jsonl` | 13,578 | `9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f` |
| `rehearsal/markets.jsonl` | 27,223 | `48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9` |
| `rehearsal/raw.jsonl.gz` | 874,297 | `64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299` |
| `rehearsal/raw.jsonl.gz.idx` | 1,758 | `1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616` |
| `rehearsal/trades.jsonl` | 722,693 | `42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0` |
| `run/answers.jsonl` | 46,756 | `1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02` |
| `run/markets.jsonl` | 92,806 | `48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225` |
| `run/raw.jsonl.gz` | 1,640,011 | `be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c` |
| `run/raw.jsonl.gz.idx` | 6,173 | `1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40` |
| `run/score.json` | 22,071 | `dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8` |
| `run/trades.jsonl` | 1,281,656 | `c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94` |
| `release/tz83-answers.jsonl.gz` | 2,625 | `6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136` |
| `release/tz83-markets.jsonl.gz` | 12,166 | `6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e` |
| `release/tz83-raw.jsonl.gz` | 1,640,011 | `be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c` |
| `release/tz83-rehearsal-answers.jsonl.gz` | 853 | `b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca` |
| `release/tz83-rehearsal-markets.jsonl.gz` | 3,922 | `03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a` |
| `release/tz83-rehearsal-raw.jsonl.gz` | 874,297 | `64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299` |
| `release/tz83-rehearsal-trades.jsonl.gz` | 152,477 | `b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87` |
| `release/tz83-score.json` | 22,071 | `dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8` |
| `release/tz83-trades.jsonl.gz` | 263,649 | `962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819` |
| `logs/00-ready.log` | 149 | `6aa575b61f31a0656b8899c9ec6982a67f3ffcfc4078eff4208ac4f4cdf5c990` |
| `logs/01-selftest.log` | 5,459 | `0c15c291be3a05f017caa56a7968f120c0d14625b0525be7e5da4fce455e042b` |
| `logs/01-stage.log` | 507 | `724f6a63bcdce06779d21224635846c81e04d80b1bc7620156a984fc1df4b5d8` |
| `logs/02-fingerprint.log` | 21,191 | `b692448d3927a594300848f9a4090f667a50b5d0ba8d465d517bcb30c3ed6303` |
| `logs/03-host-gate.log` | 1,352 | `18517787853c6d4e8f4eb7e8f8a858f48fdcf76fffea4e6c879942e5ba9d918a` |
| `logs/05-number.log` | 305 | `8b4cefbf0b7f0c41a26775aa59bbe206e32752e9be332ffaab4d68a9957c312e` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,715 | `72de6b0004ad381c61f40c61a1a510ae609c780c04f7bf35cc4b68c3c3d18115` |
| `logs/31-pr.log` | 66 | `b12865a4350e8befc2de3c79376bbae735996295e1a8a6a4ba4b604687ed43bb` |
| `logs/32-reclaim-scratch.log` | 636 | `6403d3ff2ea0eb01fb01f9237f81e120f08b1318325831dfbbdb8ff0205a3b0b` |
| `logs/32-scratch.log` | 1,142 | `71e883ae14fc1c3987e3260780e1182d76305df101fc3b3dabb6a932a4a90c71` |
| `logs/33-run.log` | 52,032 | `9670dfba26e75b67b62bb0728319f8944c04f962075caca5a52a5ae4c95eb2e8` |
| `logs/34-upload.log` | 125 | `58fd539f912d49229bb9b83c070de85e1e70f45722670eb9481cefe5d9605b7b` |
| `logs/34-verify.log` | 2,364 | `5ee02455c4f83c8912359f9668cf1537dea12423077ff9f488cc8066a6c9088b` |
| `logs/35-host.log` | 664 | `c1d67a94efb2462e370b2bfaf53769f286fcb893ea1c1bf6d77d98fc36359789` |
| `logs/35-refs.log` | 139 | `2a246f5abdc90c978a40251fd62f1cdcdd3a1d7ebe5d2d2435c02adf7e554887` |

## 2. Measurements

### 2.1 The rehearsal (`logs/33-run.log`, `read`)

```
[2026-12-23T19:43:24Z] DETERMINISM PASS: rehearsal: 3 of 3 files TZ-83's byte for byte, from its 253 kept replies
[2026-12-23T19:43:25Z] REHEARSAL 2026-11-27: 17 orders, 82.07 contracts, 36.4045 USD, 6.2013 by the chance; the Architect's 17, 82.07, 36.4045, 6.2015: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-11-28: 14 orders, 90.00 contracts, -41.5548 USD, 6.6229 by the chance; the Architect's 14, 90.00, -41.5548, 6.6231: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-11-29: 14 orders, 77.09 contracts, 24.5201 USD, 5.7249 by the chance; the Architect's 14, 77.09, 24.5201, 5.7250: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-11-30: 14 orders, 93.87 contracts, -59.0915 USD, 1.8916 by the chance; the Architect's 14, 93.87, -59.0915, 1.8917: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-01: 21 orders, 97.25 contracts, 38.0659 USD, 7.0101 by the chance; the Architect's 21, 97.25, 38.0659, 7.0104: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-02: 20 orders, 95.85 contracts, 21.8873 USD, 5.8755 by the chance; the Architect's 20, 95.85, 21.8873, 5.8757: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-03: 15 orders, 55.72 contracts, 15.5133 USD, 4.3893 by the chance; the Architect's 15, 55.72, 15.5133, 4.3894: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-04: 14 orders, 74.36 contracts, -35.3442 USD, 1.9736 by the chance; the Architect's 14, 74.36, -35.3442, 1.9738: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-05: 18 orders, 77.70 contracts, -6.9728 USD, 4.1487 by the chance; the Architect's 18, 77.70, -6.9728, 4.1488: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-06: 16 orders, 86.92 contracts, 10.2081 USD, 5.9659 by the chance; the Architect's 16, 86.92, 10.2081, 5.9661: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-07: 18 orders, 86.20 contracts, 38.5726 USD, 5.3364 by the chance; the Architect's 18, 86.20, 38.5726, 5.3366: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-08: 15 orders, 90.00 contracts, 19.3713 USD, 6.8341 by the chance; the Architect's 15, 90.00, 19.3713, 6.8342: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-09: 23 orders, 90.00 contracts, -3.5662 USD, 5.4054 by the chance; the Architect's 23, 90.00, -3.5662, 5.4055: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-10: 17 orders, 80.00 contracts, 36.4009 USD, 5.9532 by the chance; the Architect's 17, 80.00, 36.4009, 5.9534: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-11: 16 orders, 70.00 contracts, 26.8502 USD, 6.0379 by the chance; the Architect's 16, 70.00, 26.8502, 6.0380: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-12: 20 orders, 78.61 contracts, 13.2297 USD, 6.2469 by the chance; the Architect's 20, 78.61, 13.2297, 6.2471: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-13: 13 orders, 71.66 contracts, 3.9923 USD, 4.8921 by the chance; the Architect's 13, 71.66, 3.9923, 4.8923: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-14: 16 orders, 43.71 contracts, 0.8686 USD, 2.9257 by the chance; the Architect's 16, 43.71, 0.8686, 2.9258: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-15: 15 orders, 53.92 contracts, 23.9261 USD, 3.6169 by the chance; the Architect's 15, 53.92, 23.9261, 3.6170: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-16: 8 orders, 57.28 contracts, 13.1538 USD, 2.6137 by the chance; the Architect's 8, 57.28, 13.1538, 2.6138: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-17: 15 orders, 51.21 contracts, 23.4566 USD, 3.9599 by the chance; the Architect's 15, 51.21, 23.4566, 3.9600: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-18: 17 orders, 54.06 contracts, -30.9259 USD, 2.2602 by the chance; the Architect's 17, 54.06, -30.9259, 2.2603: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-19: 13 orders, 60.00 contracts, -7.1197 USD, -0.1567 by the chance; the Architect's 13, 60.00, -7.1197, -0.1565: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-20: 17 orders, 53.93 contracts, 0.8977 USD, -4.5349 by the chance; the Architect's 17, 53.93, 0.8977, -4.5348: equal
[2026-12-23T19:43:25Z] REHEARSAL 2026-12-21: 11 orders, 69.10 contracts, 14.1348 USD, 1.9364 by the chance; the Architect's 11, 69.10, 14.1348, 1.9365: equal
[2026-12-23T19:43:25Z] G-REHEARSAL PASS: 25 of 25 dates, 25 equal
```

### 2.2 `read`'s lines, whole

```
== read 2026-12-23T19:43:23Z
[2026-12-23T19:43:23Z] MemAvailable 237973504 bytes, floor 121940000; free 8201396224 bytes, gate 5661691000
[2026-12-23T19:43:23Z] 2026-11-27: read; 10 markets, 497 trades, 0 s
[2026-12-23T19:43:23Z] 2026-11-28: read; 20 markets, 1030 trades, 0 s
[2026-12-23T19:43:23Z] 2026-11-29: read; 30 markets, 1816 trades, 0 s
[2026-12-23T19:43:23Z] 2026-11-30: read; 40 markets, 2210 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-01: read; 50 markets, 3118 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-02: read; 60 markets, 3851 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-03: read; 70 markets, 4514 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-04: read; 80 markets, 5435 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-05: read; 90 markets, 6131 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-06: read; 100 markets, 6844 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-07: read; 110 markets, 7593 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-08: read; 120 markets, 8403 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-09: read; 130 markets, 9094 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-10: read; 140 markets, 9885 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-11: read; 150 markets, 10637 trades, 0 s
[2026-12-23T19:43:23Z] 2026-12-12: read; 160 markets, 11097 trades, 0 s
[2026-12-23T19:43:24Z] 2026-12-13: read; 170 markets, 11838 trades, 0 s
[2026-12-23T19:43:24Z] 2026-12-14: read; 180 markets, 12658 trades, 0 s
[2026-12-23T19:43:24Z] 2026-12-15: read; 190 markets, 13614 trades, 0 s
[2026-12-23T19:43:24Z] 2026-12-16: read; 200 markets, 14548 trades, 1 s
[2026-12-23T19:43:24Z] 2026-12-17: read; 210 markets, 15321 trades, 1 s
[2026-12-23T19:43:24Z] 2026-12-18: read; 220 markets, 16233 trades, 1 s
[2026-12-23T19:43:24Z] 2026-12-19: read; 230 markets, 17372 trades, 1 s
[2026-12-23T19:43:24Z] 2026-12-20: read; 240 markets, 18456 trades, 1 s
[2026-12-23T19:43:24Z] 2026-12-21: read; 250 markets, 19563 trades, 1 s
[2026-12-23T19:43:24Z] wrote /root/tz83a-work/rehearsal/markets.jsonl 27223 bytes sha256 48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9
[2026-12-23T19:43:24Z] wrote /root/tz83a-work/rehearsal/answers.jsonl 13578 bytes sha256 9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f
[2026-12-23T19:43:24Z] wrote /root/tz83a-work/rehearsal/trades.jsonl 722693 bytes sha256 42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0
[2026-12-23T19:43:24Z] DETERMINISM PASS: rehearsal: 3 of 3 files TZ-83's byte for byte, from its 253 kept replies
[2026-12-23T19:43:25Z] 2026-09-02: read; 10 markets, 28 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-03: read; 20 markets, 122 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-04: read; 30 markets, 306 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-05: read; 40 markets, 487 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-06: read; 50 markets, 694 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-07: read; 60 markets, 787 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-08: read; 70 markets, 843 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-09: read; 80 markets, 937 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-10: read; 90 markets, 985 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-11: read; 100 markets, 1063 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-12: read; 110 markets, 1087 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-13: read; 120 markets, 1188 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-14: read; 130 markets, 1343 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-15: read; 140 markets, 1430 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-16: read; 150 markets, 1495 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-17: read; 160 markets, 1634 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-18: read; 170 markets, 1836 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-19: read; 180 markets, 1893 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-20: read; 190 markets, 2138 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-21: read; 200 markets, 2288 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-22: read; 210 markets, 2541 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-23: read; 220 markets, 2751 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-24: read; 230 markets, 2816 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-25: read; 240 markets, 3166 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-26: read; 250 markets, 3403 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-27: read; 260 markets, 3576 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-28: read; 270 markets, 3722 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-29: read; 280 markets, 3920 trades, 0 s
[2026-12-23T19:43:25Z] 2026-09-30: read; 290 markets, 4109 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-01: read; 300 markets, 4262 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-02: read; 310 markets, 4541 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-03: read; 320 markets, 4763 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-04: read; 330 markets, 4947 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-05: read; 340 markets, 5182 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-06: read; 350 markets, 5441 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-07: read; 360 markets, 5717 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-08: read; 370 markets, 6315 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-09: read; 380 markets, 6669 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-10: read; 390 markets, 7295 trades, 0 s
[2026-12-23T19:43:25Z] 2026-10-11: read; 400 markets, 7792 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-12: read; 410 markets, 8361 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-13: read; 420 markets, 8830 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-14: read; 430 markets, 9270 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-15: read; 440 markets, 9693 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-16: read; 450 markets, 10206 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-17: read; 460 markets, 10705 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-18: read; 470 markets, 11023 trades, 0 s
[2026-12-23T19:43:26Z] 2026-10-19: read; 480 markets, 11545 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-20: read; 490 markets, 12487 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-21: read; 500 markets, 12855 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-22: read; 510 markets, 13183 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-23: read; 520 markets, 13564 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-24: read; 530 markets, 14258 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-25: read; 540 markets, 15180 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-26: read; 550 markets, 16018 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-27: read; 560 markets, 16628 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-28: read; 570 markets, 17398 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-29: read; 580 markets, 17800 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-30: read; 590 markets, 18449 trades, 1 s
[2026-12-23T19:43:26Z] 2026-10-31: read; 600 markets, 19160 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-01: read; 610 markets, 19926 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-02: read; 620 markets, 20561 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-03: read; 630 markets, 21156 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-04: read; 640 markets, 21714 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-05: read; 650 markets, 22327 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-06: read; 660 markets, 22838 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-07: read; 670 markets, 23527 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-08: read; 680 markets, 24124 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-09: read; 690 markets, 24921 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-10: read; 700 markets, 25623 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-11: read; 710 markets, 26108 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-12: read; 720 markets, 26607 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-13: read; 730 markets, 27193 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-14: read; 740 markets, 27795 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-15: read; 750 markets, 28167 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-16: read; 760 markets, 28867 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-17: read; 770 markets, 29365 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-18: read; 780 markets, 29810 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-19: read; 790 markets, 30296 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-20: read; 800 markets, 30746 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-21: read; 810 markets, 31208 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-22: read; 820 markets, 31658 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-23: read; 830 markets, 32236 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-24: read; 840 markets, 32914 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-25: read; 850 markets, 33521 trades, 1 s
[2026-12-23T19:43:26Z] 2026-11-26: read; 860 markets, 33991 trades, 1 s
[2026-12-23T19:43:26Z] wrote /root/tz83a-work/run/markets.jsonl 92806 bytes sha256 48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225
[2026-12-23T19:43:26Z] wrote /root/tz83a-work/run/answers.jsonl 46756 bytes sha256 1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02
[2026-12-23T19:43:26Z] wrote /root/tz83a-work/run/trades.jsonl 1281656 bytes sha256 c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94
[2026-12-23T19:43:26Z] DETERMINISM PASS: run: 3 of 3 files TZ-83's byte for byte, from its 848 kept replies
[2026-12-23T19:43:26Z] G-READ PASS: 86 of 86 dates, 86 of them with all ten strikes; 860 markets, 25 without a trade, 0 of these with a contract by the venue's own count; 33991 trades, 32921 in their date
[2026-12-23T19:43:26Z] PEAK 40349696 bytes; refused by the hook 0; exit 0
```

### 2.3 `score`: the units, the rule and the reading

```
== score 2026-12-23T19:43:26Z
[2026-12-23T19:43:27Z] answer gate: the files as recorded, both passes, HEAD b86dadb094347dab3e0b5cd8e532ce83e0668cbc on origin
[2026-12-23T19:43:38Z] UNIT 1 2026-09-04: 18 orders, 78.68 contracts, 11.3146 USD, 3.4232 by the chance, 57.37 laid out
[2026-12-23T19:43:38Z] UNIT 2 2026-09-05: 10 orders, 52.31 contracts, 5.4112 USD, 4.1617 by the chance, 42.72 laid out
[2026-12-23T19:43:38Z] UNIT 3 2026-09-06: 9 orders, 70.00 contracts, 15.5626 USD, 7.5157 by the chance, 54.44 laid out
[2026-12-23T19:43:38Z] UNIT 4 2026-09-07: 10 orders, 68.11 contracts, 16.6362 USD, 8.3147 by the chance, 50.47 laid out
[2026-12-23T19:43:38Z] UNIT 5 2026-09-08: 6 orders, 31.71 contracts, 10.6556 USD, 3.2376 by the chance, 21.05 laid out
[2026-12-23T19:43:38Z] UNIT 6 2026-09-09: 3 orders, 11.08 contracts, 1.4024 USD, 1.0229 by the chance, 9.68 laid out
[2026-12-23T19:43:38Z] UNIT 7 2026-09-10: 4 orders, 14.07 contracts, 2.7424 USD, 1.0830 by the chance, 11.33 laid out
[2026-12-23T19:43:38Z] UNIT 8 2026-09-11: 5 orders, 28.28 contracts, -12.8570 USD, 2.5965 by the chance, 19.69 laid out
[2026-12-23T19:43:38Z] UNIT 9 2026-09-12: 9 orders, 36.48 contracts, 11.1196 USD, 3.5403 by the chance, 25.36 laid out
[2026-12-23T19:43:38Z] UNIT 10 2026-09-13: 14 orders, 63.13 contracts, 8.6768 USD, 5.1726 by the chance, 44.45 laid out
[2026-12-23T19:43:38Z] UNIT 11 2026-09-14: 9 orders, 52.40 contracts, 10.2538 USD, 5.1973 by the chance, 42.15 laid out
[2026-12-23T19:43:38Z] UNIT 12 2026-09-17: 16 orders, 40.09 contracts, -16.3913 USD, -0.7775 by the chance, 28.46 laid out
[2026-12-23T19:43:38Z] UNIT 13 2026-09-18: 11 orders, 70.00 contracts, 6.9348 USD, 6.6032 by the chance, 43.07 laid out
[2026-12-23T19:43:38Z] UNIT 14 2026-09-20: 17 orders, 55.88 contracts, -13.7086 USD, 6.4060 by the chance, 37.07 laid out
[2026-12-23T19:43:38Z] UNIT 15 2026-09-21: 5 orders, 30.57 contracts, 11.5480 USD, 2.1492 by the chance, 19.02 laid out
[2026-12-23T19:43:38Z] UNIT 16 2026-09-22: 9 orders, 41.49 contracts, 17.0734 USD, 2.9838 by the chance, 24.42 laid out
[2026-12-23T19:43:38Z] UNIT 17 2026-09-23: 11 orders, 33.53 contracts, 0.4817 USD, 3.9750 by the chance, 19.59 laid out
[2026-12-23T19:43:38Z] UNIT 18 2026-09-24: 7 orders, 22.73 contracts, 9.1010 USD, 2.0330 by the chance, 13.63 laid out
[2026-12-23T19:43:38Z] UNIT 19 2026-09-25: 11 orders, 57.59 contracts, -44.1646 USD, -36.3167 by the chance, 47.52 laid out
[2026-12-23T19:43:38Z] UNIT 20 2026-09-28: 6 orders, 12.50 contracts, 4.0612 USD, 1.2782 by the chance, 8.19 laid out
[2026-12-23T19:43:38Z] UNIT 21 2026-09-29: 12 orders, 21.59 contracts, -1.2608 USD, 1.9135 by the chance, 11.26 laid out
[2026-12-23T19:43:38Z] UNIT 22 2026-09-30: 7 orders, 20.81 contracts, 4.6690 USD, 1.9885 by the chance, 15.33 laid out
[2026-12-23T19:43:38Z] UNIT 23 2026-10-01: 7 orders, 21.47 contracts, 9.8540 USD, 2.6744 by the chance, 11.62 laid out
[2026-12-23T19:43:38Z] UNIT 24 2026-10-02: 7 orders, 30.61 contracts, -9.0213 USD, -4.4757 by the chance, 19.02 laid out
[2026-12-23T19:43:38Z] UNIT 25 2026-10-03: 3 orders, 18.23 contracts, -5.5066 USD, 1.1012 by the chance, 5.51 laid out
[2026-12-23T19:43:38Z] UNIT 26 2026-10-04: 5 orders, 20.68 contracts, 4.3172 USD, 1.5277 by the chance, 15.68 laid out
[2026-12-23T19:43:38Z] UNIT 27 2026-10-05: 3 orders, 10.00 contracts, 6.6554 USD, 1.0116 by the chance, 3.34 laid out
[2026-12-23T19:43:38Z] UNIT 28 2026-10-06: 8 orders, 33.71 contracts, -8.2213 USD, -1.8242 by the chance, 18.74 laid out
[2026-12-23T19:43:38Z] UNIT 29 2026-10-07: 3 orders, 30.00 contracts, 3.8000 USD, 1.9781 by the chance, 16.20 laid out
[2026-12-23T19:43:38Z] UNIT 30 2026-10-08: 12 orders, 60.00 contracts, -15.0095 USD, -20.1532 by the chance, 45.01 laid out
[2026-12-23T19:43:38Z] UNIT 31 2026-10-09: 6 orders, 42.00 contracts, -28.5700 USD, -27.7214 by the chance, 28.57 laid out
[2026-12-23T19:43:38Z] UNIT 32 2026-10-10: 8 orders, 52.04 contracts, 4.1334 USD, -0.0514 by the chance, 37.91 laid out
[2026-12-23T19:43:38Z] UNIT 33 2026-10-11: 10 orders, 60.47 contracts, -13.9764 USD, -10.7642 by the chance, 44.45 laid out
[2026-12-23T19:43:38Z] UNIT 34 2026-10-12: 9 orders, 70.64 contracts, -14.1761 USD, 1.8084 by the chance, 34.82 laid out
[2026-12-23T19:43:38Z] UNIT 35 2026-10-13: 7 orders, 50.00 contracts, -18.2216 USD, -11.8538 by the chance, 28.22 laid out
[2026-12-23T19:43:38Z] UNIT 36 2026-10-14: 15 orders, 92.15 contracts, -0.3939 USD, 3.8573 by the chance, 52.54 laid out
[2026-12-23T19:43:38Z] UNIT 37 2026-10-15: 8 orders, 80.00 contracts, 5.1000 USD, 6.1688 by the chance, 54.90 laid out
[2026-12-23T19:43:38Z] UNIT 38 2026-10-16: 10 orders, 75.00 contracts, -32.2368 USD, -30.0609 by the chance, 42.24 laid out
[2026-12-23T19:43:38Z] UNIT 39 2026-10-17: 16 orders, 90.23 contracts, 14.2954 USD, 8.7033 by the chance, 45.93 laid out
[2026-12-23T19:43:38Z] UNIT 40 2026-10-18: 16 orders, 100.00 contracts, 29.1344 USD, 4.8847 by the chance, 60.87 laid out
[2026-12-23T19:43:38Z] UNIT 41 2026-10-19: 20 orders, 100.00 contracts, -12.5768 USD, 5.2014 by the chance, 62.58 laid out
[2026-12-23T19:43:38Z] UNIT 42 2026-10-20: 21 orders, 94.92 contracts, -16.7714 USD, -12.1891 by the chance, 56.69 laid out
[2026-12-23T19:43:38Z] UNIT 43 2026-10-21: 28 orders, 80.00 contracts, 23.8763 USD, 7.6660 by the chance, 56.12 laid out
[2026-12-23T19:43:38Z] UNIT 44 2026-10-22: 9 orders, 57.00 contracts, -33.8000 USD, -12.0118 by the chance, 33.80 laid out
[2026-12-23T19:43:38Z] UNIT 45 2026-10-23: 24 orders, 90.61 contracts, 12.1602 USD, 7.5601 by the chance, 57.84 laid out
[2026-12-23T19:43:38Z] UNIT 46 2026-10-24: 14 orders, 82.15 contracts, -34.9924 USD, -23.7854 by the chance, 44.99 laid out
[2026-12-23T19:43:38Z] UNIT 47 2026-10-25: 9 orders, 60.00 contracts, -13.9580 USD, -11.4784 by the chance, 43.96 laid out
[2026-12-23T19:43:38Z] UNIT 48 2026-10-26: 27 orders, 91.26 contracts, 25.7217 USD, 6.8632 by the chance, 54.28 laid out
[2026-12-23T19:43:38Z] UNIT 49 2026-10-27: 20 orders, 92.00 contracts, 4.9816 USD, 8.4184 by the chance, 55.02 laid out
[2026-12-23T19:43:38Z] UNIT 50 2026-10-28: 22 orders, 80.00 contracts, -2.0048 USD, 6.1329 by the chance, 52.00 laid out
[2026-12-23T19:43:38Z] UNIT 51 2026-10-29: 16 orders, 80.00 contracts, -21.0549 USD, 4.3765 by the chance, 51.05 laid out
[2026-12-23T19:43:38Z] UNIT 52 2026-10-30: 30 orders, 100.00 contracts, 45.8507 USD, 8.0804 by the chance, 54.15 laid out
[2026-12-23T19:43:38Z] UNIT 53 2026-10-31: 20 orders, 100.00 contracts, -13.2714 USD, 7.0216 by the chance, 63.27 laid out
[2026-12-23T19:43:38Z] UNIT 54 2026-11-01: 20 orders, 90.00 contracts, -5.3018 USD, 4.7535 by the chance, 55.30 laid out
[2026-12-23T19:43:38Z] UNIT 55 2026-11-02: 12 orders, 90.00 contracts, 36.6325 USD, 9.8858 by the chance, 53.37 laid out
[2026-12-23T19:43:38Z] UNIT 56 2026-11-03: 12 orders, 100.00 contracts, 25.2000 USD, 9.0354 by the chance, 54.80 laid out
[2026-12-23T19:43:38Z] UNIT 57 2026-11-04: 18 orders, 100.00 contracts, 41.1333 USD, 8.8393 by the chance, 58.87 laid out
[2026-12-23T19:43:38Z] UNIT 58 2026-11-05: 23 orders, 100.00 contracts, -12.5133 USD, 7.5891 by the chance, 62.51 laid out
[2026-12-23T19:43:38Z] UNIT 59 2026-11-06: 19 orders, 100.00 contracts, -9.0734 USD, 5.9566 by the chance, 59.07 laid out
[2026-12-23T19:43:38Z] UNIT 60 2026-11-07: 18 orders, 100.00 contracts, 0.7296 USD, 6.7004 by the chance, 59.27 laid out
[2026-12-23T19:43:38Z] UNIT 61 2026-11-08: 17 orders, 100.00 contracts, 39.0917 USD, 7.1477 by the chance, 60.91 laid out
[2026-12-23T19:43:38Z] UNIT 62 2026-11-09: 22 orders, 100.00 contracts, -29.4158 USD, 6.9708 by the chance, 59.42 laid out
[2026-12-23T19:43:38Z] UNIT 63 2026-11-10: 15 orders, 75.70 contracts, 9.3793 USD, 5.4792 by the chance, 46.32 laid out
[2026-12-23T19:43:38Z] UNIT 64 2026-11-11: 21 orders, 88.70 contracts, 31.0888 USD, 6.6234 by the chance, 57.61 laid out
[2026-12-23T19:43:38Z] UNIT 65 2026-11-12: 15 orders, 80.00 contracts, -1.1000 USD, 3.6536 by the chance, 51.10 laid out
[2026-12-23T19:43:38Z] UNIT 66 2026-11-13: 16 orders, 100.00 contracts, -1.1557 USD, 6.5582 by the chance, 61.16 laid out
[2026-12-23T19:43:38Z] UNIT 67 2026-11-14: 17 orders, 85.95 contracts, 19.2660 USD, 5.9163 by the chance, 56.68 laid out
[2026-12-23T19:43:38Z] UNIT 68 2026-11-15: 12 orders, 80.00 contracts, 17.5894 USD, 5.8913 by the chance, 42.41 laid out
[2026-12-23T19:43:38Z] UNIT 69 2026-11-16: 14 orders, 67.26 contracts, -28.7796 USD, 4.4415 by the chance, 38.78 laid out
[2026-12-23T19:43:38Z] UNIT 70 2026-11-17: 11 orders, 83.10 contracts, 30.5142 USD, 6.0835 by the chance, 52.59 laid out
[2026-12-23T19:43:38Z] UNIT 71 2026-11-18: 12 orders, 90.00 contracts, -11.9000 USD, 5.1263 by the chance, 51.90 laid out
[2026-12-23T19:43:38Z] UNIT 72 2026-11-19: 13 orders, 80.00 contracts, 28.0428 USD, 6.0748 by the chance, 51.96 laid out
[2026-12-23T19:43:38Z] UNIT 73 2026-11-20: 17 orders, 85.22 contracts, 10.1614 USD, -1.8382 by the chance, 55.06 laid out
[2026-12-23T19:43:38Z] UNIT 74 2026-11-21: 13 orders, 84.00 contracts, -42.8500 USD, -43.3646 by the chance, 52.85 laid out
[2026-12-23T19:43:38Z] UNIT 75 2026-11-22: 18 orders, 90.00 contracts, 18.2146 USD, 5.7239 by the chance, 51.79 laid out
[2026-12-23T19:43:38Z] UNIT 76 2026-11-23: 17 orders, 90.00 contracts, -31.3689 USD, -4.4248 by the chance, 51.37 laid out
[2026-12-23T19:43:38Z] UNIT 77 2026-11-24: 17 orders, 88.02 contracts, -30.6534 USD, 4.8081 by the chance, 58.67 laid out
[2026-12-23T19:43:38Z] UNIT 78 2026-11-25: 11 orders, 90.00 contracts, -0.8200 USD, -1.3603 by the chance, 50.82 laid out
[2026-12-23T19:43:38Z] UNIT 79 2026-11-26: 14 orders, 82.40 contracts, 11.5194 USD, 4.9131 by the chance, 58.48 laid out
[2026-12-23T19:43:38Z] RULE 1051 orders, 5299.91 contracts, 81.7831 USD, 55.4961 by the chance, 38.60 laid out a date; 79 units; a contract by dates +0.0181, t 0.5298; by the chance +0.0087, t 0.4747
[2026-12-23T19:43:38Z] over 79 units: mean 0.018063, t 0.529786, chance 0.008687, t_chance 0.474704, t_cent -0.071737, t_luck 0.370725, crit 2.889077, doubt 1.664625
[2026-12-23T19:43:38Z] READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK
[2026-12-23T19:43:38Z] wrote /root/tz83a-work/run/score.json 22071 bytes sha256 dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8
[2026-12-23T19:43:38Z] PEAK 34529280 bytes; refused by the hook 0; exit 0
```

### 2.4 `score`: the barred lines, which decide nothing

```
[2026-12-23T19:43:38Z] BARRED the first 43 dates: 327 orders, 1526.39 contracts, -12.3018 USD, -23.2394 by the chance, 23.64 laid out a date; 36 units; a contract by dates +0.0249, t 0.4524; by the chance +0.0020, t 0.0616
[2026-12-23T19:43:38Z] BARRED the last 43: 724 orders, 3773.52 contracts, 94.0849 USD, 78.7355 by the chance, 53.55 laid out a date; 43 units; a contract by dates +0.0124, t 0.2870; by the chance +0.0143, t 0.6868
[2026-12-23T19:43:38Z] BARRED 5.2 or more: 60 orders, 376.99 contracts, 1.9822 USD, 1.3097 by the chance, 0.62 laid out a date; 36 units; a contract by dates -0.0060, t -0.1061; by the chance +0.0001, t 0.0051
[2026-12-23T19:43:38Z] BARRED 5.4 or more: 104 orders, 501.19 contracts, -0.7309 USD, 9.3321 by the chance, 1.56 laid out a date; 47 units; a contract by dates -0.0091, t -0.1432; by the chance +0.0148, t 0.7376
[2026-12-23T19:43:38Z] BARRED 5.6 or more: 154 orders, 632.25 contracts, -0.4269 USD, 5.1643 by the chance, 3.08 laid out a date; 59 units; a contract by dates +0.0135, t 0.2229; by the chance +0.0142, t 0.6042
[2026-12-23T19:43:38Z] BARRED 5.8 or more: 141 orders, 644.46 contracts, -6.4752 USD, 12.6916 by the chance, 4.12 laid out a date; 62 units; a contract by dates -0.0003, t -0.0054; by the chance +0.0198, t 0.7609
[2026-12-23T19:43:38Z] BARRED 6.0 or more: 128 orders, 619.46 contracts, -26.3840 USD, 6.3891 by the chance, 4.81 laid out a date; 58 units; a contract by dates -0.0418, t -0.6471; by the chance +0.0198, t 0.6809
[2026-12-23T19:43:38Z] BARRED 6.2 or more: 111 orders, 591.94 contracts, 2.0846 USD, -9.7493 by the chance, 5.16 laid out a date; 56 units; a contract by dates +0.0014, t 0.0229; by the chance -0.0237, t -0.6275
[2026-12-23T19:43:38Z] BARRED 6.4 or more: 92 orders, 493.02 contracts, 5.0358 USD, 4.1846 by the chance, 4.60 laid out a date; 45 units; a contract by dates +0.0217, t 0.3777; by the chance +0.0099, t 0.2849
[2026-12-23T19:43:38Z] BARRED 6.6 or more: 93 orders, 513.11 contracts, 42.9995 USD, -10.6344 by the chance, 5.05 laid out a date; 48 units; a contract by dates +0.0928, t 2.5294; by the chance -0.0164, t -0.4083
[2026-12-23T19:43:38Z] BARRED 6.8 or more: 79 orders, 446.40 contracts, 34.9262 USD, 14.8751 by the chance, 4.55 laid out a date; 40 units; a contract by dates +0.0982, t 3.8254; by the chance +0.0512, t 2.1126
[2026-12-23T19:43:38Z] BARRED 7.0 or more: 89 orders, 481.09 contracts, 28.7718 USD, 21.9333 by the chance, 5.04 laid out a date; 43 units; a contract by dates +0.0770, t 3.1904; by the chance +0.0435, t 1.8673
[2026-12-23T19:43:38Z] BARRED three cents over the odds or more: 1177 orders, 5811.33 contracts, 55.6527 USD, 72.4716 by the chance, 42.50 laid out a date; 82 units; a contract by dates +0.0278, t 0.7960; by the chance +0.0120, t 0.8059
[2026-12-23T19:43:38Z] BARRED eight or more: 776 orders, 3896.29 contracts, 164.5117 USD, 121.2680 by the chance, 27.49 laid out a date; 78 units; a contract by dates +0.0356, t 0.9994; by the chance +0.0169, t 0.8234
[2026-12-23T19:43:38Z] BARRED twelve at most: 1013 orders, 5078.40 contracts, 69.8227 USD, 65.3256 by the chance, 37.66 laid out a date; 79 units; a contract by dates +0.0114, t 0.3342; by the chance +0.0066, t 0.3557
[2026-12-23T19:43:38Z] BARRED no bound above: 1118 orders, 5612.01 contracts, 82.7966 USD, 79.7647 by the chance, 39.00 laid out a date; 81 units; a contract by dates +0.0377, t 1.1704; by the chance +0.0215, t 1.3394
[2026-12-23T19:43:38Z] BARRED twenty or more: 402 orders, 2126.10 contracts, 119.1832 USD, 113.3433 by the chance, 8.37 laid out a date; 62 units; a contract by dates +0.1594, t 3.7323; by the chance +0.1261, t 4.3818
[2026-12-23T19:43:38Z] BARRED two cents under the price paid: 932 orders, 4798.31 contracts, 64.7881 USD, 42.2665 by the chance, 34.92 laid out a date; 78 units; a contract by dates +0.0106, t 0.3114; by the chance +0.0046, t 0.2469
[2026-12-23T19:43:38Z] BARRED at the price paid: 1128 orders, 5610.30 contracts, 132.6481 USD, 104.1285 by the chance, 40.30 laid out a date; 81 units; a contract by dates +0.0389, t 1.1085; by the chance +0.0171, t 0.9592
[2026-12-23T19:43:38Z] BARRED 30 contracts a strike: 1532 orders, 14347.48 contracts, 171.9322 USD, 52.4965 by the chance, 104.75 laid out a date; 79 units; a contract by dates +0.0134, t 0.3917; by the chance +0.0011, t 0.0571
[2026-12-23T19:43:38Z] BARRED 100 contracts a strike: 2701 orders, 38348.89 contracts, -111.3301 USD, -435.4471 by the chance, 286.22 laid out a date; 79 units; a contract by dates +0.0080, t 0.2286; by the chance -0.0084, t -0.4194
[2026-12-23T19:43:38Z] BARRED from 00:00 to 08:00: 804 orders, 3905.77 contracts, 87.2149 USD, 109.0159 by the chance, 27.15 laid out a date; 62 units; a contract by dates +0.0141, t 0.3462; by the chance +0.0349, t 2.3276
[2026-12-23T19:43:38Z] BARRED from 08:00 to 16:00: 420 orders, 2341.69 contracts, 67.3411 USD, 45.8233 by the chance, 17.98 laid out a date; 64 units; a contract by dates +0.0327, t 0.8072; by the chance +0.0241, t 1.2708
[2026-12-23T19:43:38Z] BARRED from 16:00: 372 orders, 2294.71 contracts, 128.2300 USD, 97.1213 by the chance, 21.45 laid out a date; 71 units; a contract by dates +0.0728, t 2.3525; by the chance +0.0517, t 2.3459
[2026-12-23T19:43:38Z] BARRED the sellers of NO: 58 orders, 386.19 contracts, -10.8784 USD, 35.1553 by the chance, 2.89 laid out a date; 21 units; a contract by dates -0.0459, t -0.5230; by the chance +0.1009, t 4.8743
```

### 2.5 The second `score`, its last lines, and `pack`, twice

The second `score` printed the same units, rule, barred and reading lines.

```
[2026-12-23T19:43:50Z] READING UNDECIDABLE; THE DATES FROM 2026-12-23 ARE READ BY A SECOND LOOK
[2026-12-23T19:43:50Z] unchanged /root/tz83a-work/run/score.json 22071 bytes sha256 dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8
[2026-12-23T19:43:50Z] PEAK 34533376 bytes; refused by the hook 0; exit 0
== pack 2026-12-23T19:43:50Z
[2026-12-23T19:43:50Z] answer gate: the files as recorded, both passes, HEAD b86dadb094347dab3e0b5cd8e532ce83e0668cbc on origin
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-markets.jsonl.gz 12166 bytes sha256 6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e
[2026-12-23T19:43:50Z] asset tz83-markets.jsonl.gz                  12166 bytes sha256 6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-answers.jsonl.gz 2625 bytes sha256 6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136
[2026-12-23T19:43:50Z] asset tz83-answers.jsonl.gz                   2625 bytes sha256 6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-trades.jsonl.gz 263649 bytes sha256 962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819
[2026-12-23T19:43:50Z] asset tz83-trades.jsonl.gz                  263649 bytes sha256 962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819
[2026-12-23T19:43:50Z] asset tz83-raw.jsonl.gz                    1640011 bytes sha256 be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c
[2026-12-23T19:43:50Z] asset tz83-score.json                        22071 bytes sha256 dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-rehearsal-markets.jsonl.gz 3922 bytes sha256 03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a
[2026-12-23T19:43:50Z] asset tz83-rehearsal-markets.jsonl.gz         3922 bytes sha256 03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-rehearsal-answers.jsonl.gz 853 bytes sha256 b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca
[2026-12-23T19:43:50Z] asset tz83-rehearsal-answers.jsonl.gz          853 bytes sha256 b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release/tz83-rehearsal-trades.jsonl.gz 152477 bytes sha256 b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87
[2026-12-23T19:43:50Z] asset tz83-rehearsal-trades.jsonl.gz        152477 bytes sha256 b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87
[2026-12-23T19:43:50Z] asset tz83-rehearsal-raw.jsonl.gz           874297 bytes sha256 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release-set.json 1515 bytes sha256 9f203686ead84e0fcf3eb4ff8061a12e9bebce69bd1cd15bde860805c7e08388
[2026-12-23T19:43:50Z] wrote /root/tz83a-work/release-notes.md 431 bytes sha256 6ee9856148f69b7f611e2d7ae6aecfc8adbdc7d6e68650639b305e8a53716b04
[2026-12-23T19:43:50Z] PACK: 9 assets, 2972071 bytes
[2026-12-23T19:43:50Z] PEAK 30990336 bytes; refused by the hook 0; exit 0
== pack 2026-12-23T19:43:50Z
[2026-12-23T19:43:51Z] answer gate: the files as recorded, both passes, HEAD b86dadb094347dab3e0b5cd8e532ce83e0668cbc on origin
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-markets.jsonl.gz 12166 bytes sha256 6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e
[2026-12-23T19:43:51Z] asset tz83-markets.jsonl.gz                  12166 bytes sha256 6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-answers.jsonl.gz 2625 bytes sha256 6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136
[2026-12-23T19:43:51Z] asset tz83-answers.jsonl.gz                   2625 bytes sha256 6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-trades.jsonl.gz 263649 bytes sha256 962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819
[2026-12-23T19:43:51Z] asset tz83-trades.jsonl.gz                  263649 bytes sha256 962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819
[2026-12-23T19:43:51Z] asset tz83-raw.jsonl.gz                    1640011 bytes sha256 be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c
[2026-12-23T19:43:51Z] asset tz83-score.json                        22071 bytes sha256 dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-rehearsal-markets.jsonl.gz 3922 bytes sha256 03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a
[2026-12-23T19:43:51Z] asset tz83-rehearsal-markets.jsonl.gz         3922 bytes sha256 03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-rehearsal-answers.jsonl.gz 853 bytes sha256 b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca
[2026-12-23T19:43:51Z] asset tz83-rehearsal-answers.jsonl.gz          853 bytes sha256 b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release/tz83-rehearsal-trades.jsonl.gz 152477 bytes sha256 b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87
[2026-12-23T19:43:51Z] asset tz83-rehearsal-trades.jsonl.gz        152477 bytes sha256 b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87
[2026-12-23T19:43:51Z] asset tz83-rehearsal-raw.jsonl.gz           874297 bytes sha256 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release-set.json 1515 bytes sha256 9f203686ead84e0fcf3eb4ff8061a12e9bebce69bd1cd15bde860805c7e08388
[2026-12-23T19:43:51Z] unchanged /root/tz83a-work/release-notes.md 431 bytes sha256 6ee9856148f69b7f611e2d7ae6aecfc8adbdc7d6e68650639b305e8a53716b04
[2026-12-23T19:43:51Z] PACK: 9 assets, 2972071 bytes
[2026-12-23T19:43:51Z] PEAK 30994432 bytes; refused by the hook 0; exit 0
B-RUN END exit=0 at pack
```

### 2.6 The closing reads (`logs/35-host.log`, `logs/35-refs.log`)

The three units stand as at §0.3: the same processes, `active`, no restart.

```
Wed Dec 23 07:46:58 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     249496 kB
SwapTotal:       3174396 kB
SwapFree:        2425836 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8198033408
/var/lib/btc-recorder/btc-updown-5m/1795559700/manifest.json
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
4081
1
/root/btc-5m-twap       c540499 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz83a-work/wt     b86dadb [tz-83a-eq0-quakes]
b86dadb094347dab3e0b5cd8e532ce83e0668cbc	refs/heads/tz-83a-eq0-quakes
b86dadb094347dab3e0b5cd8e532ce83e0668cbc	refs/tags/tz-83a-eq0-inputs
```

### 2.7 The directories beside this session (`logs/32-scratch.log`, `logs/32-reclaim-scratch.log`)

```
[2026-12-23T19:43:06Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-23T19:43:06Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-23T19:43:06Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T19:43:06Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T19:43:06Z] 0807cce8-6592-48c9-abe4-89f994f63a27 born 2026-12-23T06:26:39Z: earlier
[2026-12-23T19:43:06Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T19:43:06Z] 7d983f7d-b8a2-4f68-9a95-14e5d2bf7b26 born 2026-12-23T10:24:55Z: earlier
[2026-12-23T19:43:06Z] 7f5b4bea-73f5-5b2f-add0-955fe5fc2f58 born 2026-12-23T06:26:39Z: earlier
[2026-12-23T19:43:06Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T19:43:06Z] c253e00a-f707-4b16-8ef8-4d56d827cb19 born 2026-12-23T19:13:04Z: earlier
[2026-12-23T19:43:06Z] PEAK 30990336 bytes; refused by the hook 0; exit 0
Wed Dec 23 07:43:22 PM UTC 2026
earlier: 4
[2026-12-23T19:43:23Z] reclaim: 5906 report tokens; forensic store holds 4081 files; the Release tz-83a-eq0-inputs proved 0 assets
[2026-12-23T19:43:23Z] RECLAIM PASS: 18 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-83a-eq0-inputs that holds them; forensic store 4081 -> 4081 files
[2026-12-23T19:43:23Z] PEAK 31395840 bytes; refused by the hook 0; exit 0
0807cce8-6592-48c9-abe4-89f994f63a27 exit=1
7d983f7d-b8a2-4f68-9a95-14e5d2bf7b26 exit=1
7f5b4bea-73f5-5b2f-add0-955fe5fc2f58 exit=1
c253e00a-f707-4b16-8ef8-4d56d827cb19 exit=1
```

## 3. Publication

**Branch** `tz-83a-eq0-quakes` at `b86dadb094347dab3e0b5cd8e532ce83e0668cbc`, pushed before B-RUN began; **pull request** #83, open, not merged; **Release** on the lightweight tag `tz-83a-eq0-inputs` at that commit, nine assets.

```
Preparing worktree (new branch 'tz-83a-eq0-quakes')
branch 'tz-83a-eq0-quakes' set up to track 'origin/main'.
HEAD is now at c540499 Add files via upload
bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52  research/tz83a-eq0-quakes.py
bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888  research/tz83-eq0-quakes.py
02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5  research/tz83-shocks.txt
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
[tz-83a-eq0-quakes b86dadb] TZ-83a: EQ0's gate from the replies TZ-83 kept, its G-READ corrected - research/tz83a-eq0-quakes.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 303 insertions(+)
 create mode 100644 research/tz83a-eq0-quakes.py
303	0	research/tz83a-eq0-quakes.py
remote: 
remote: Create a pull request for 'tz-83a-eq0-quakes' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-83a-eq0-quakes        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-83a-eq0-quakes -> tz-83a-eq0-quakes
branch 'tz-83a-eq0-quakes' set up to track 'origin/tz-83a-eq0-quakes'.
push exit=0
b86dadb094347dab3e0b5cd8e532ce83e0668cbc	refs/heads/tz-83a-eq0-quakes
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/83
pr exit=0
```

**B-UPLOAD and its proof with no credential** (`logs/34-upload.log`, `logs/34-verify.log`): the local, the API's and the downloaded SHA-256 of each asset are equal.

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-83a-eq0-inputs
upload exit=0
Wed Dec 23 07:44:09 PM UTC 2026
[2026-12-23T19:46:10Z] V tz83-markets.jsonl.gz                        api True digest sha256:6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e download True 12166 bytes
[2026-12-23T19:46:11Z] V tz83-answers.jsonl.gz                        api True digest sha256:6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136 download True 2625 bytes
[2026-12-23T19:46:11Z] V tz83-trades.jsonl.gz                         api True digest sha256:962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819 download True 263649 bytes
[2026-12-23T19:46:12Z] V tz83-raw.jsonl.gz                            api True digest sha256:be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c download True 1640011 bytes
[2026-12-23T19:46:13Z] V tz83-score.json                              api True digest sha256:dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8 download True 22071 bytes
[2026-12-23T19:46:13Z] V tz83-rehearsal-markets.jsonl.gz              api True digest sha256:03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a download True 3922 bytes
[2026-12-23T19:46:13Z] V tz83-rehearsal-answers.jsonl.gz              api True digest sha256:b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca download True 853 bytes
[2026-12-23T19:46:14Z] V tz83-rehearsal-trades.jsonl.gz               api True digest sha256:b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87 download True 152477 bytes
[2026-12-23T19:46:14Z] V tz83-rehearsal-raw.jsonl.gz                  api True digest sha256:64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299 download True 874297 bytes
[2026-12-23T19:46:15Z] tag tz-83a-eq0-inputs on origin: [['b86dadb094347dab3e0b5cd8e532ce83e0668cbc', 'refs/tags/tz-83a-eq0-inputs']]; the pack's commit b86dadb094347dab3e0b5cd8e532ce83e0668cbc; the Release's target b86dadb094347dab3e0b5cd8e532ce83e0668cbc; assets beyond the set []
[2026-12-23T19:46:15Z] wrote /root/tz83a-work/verify.json 2891 bytes sha256 6f215e1adedf87392c61af3c76c4b98638fa8ed7faba427805ddb34bb7e85b7f
[2026-12-23T19:46:15Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 2972071 bytes; G-TAG PASS: tz-83a-eq0-inputs at b86dadb094347dab3e0b5cd8e532ce83e0668cbc
[2026-12-23T19:46:15Z] PEAK 32567296 bytes; refused by the hook 0; exit 0
```

**The separation self-check (contract §4.2)**, run before the report's commit:

```
$ git rev-list origin/main | grep -c b86dadb094347dab3e0b5cd8e532ce83e0668cbc
0
$ git diff --name-only origin/main origin/tz-83a-eq0-quakes
research/tz83a-eq0-quakes.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

## 4. Gate

| gate | required | read | result |
|---|---|---|---|
| §0 | `ready=1`; four lines; three self-tests; `FINGERPRINT PASS`; H1 to H4, disk, memory; `NUMBER PASS - 2 of 2`, no ref | each of them; `67 of 67`, `33` and `13` checks, `exit 0`; no ref printed | **PASS** |
| **G-RESTORE** | `4 of 4` | `4 of 4` | **PASS** |
| **DETERMINISM** | `3 of 3` twice; the second runs `unchanged` | `3 of 3` for the rehearsal, `3 of 3` for the run; `score.json`, the packed assets, `release-set.json` and `release-notes.md` `unchanged` | **PASS** |
| **G-REHEARSAL** | `25` of `25` dates, `23` equal or more | `25` of `25`, `25` equal | **PASS** |
| **G-READ**, corrected | `86` of `86` dates, `82` or more with all ten strikes, `0` markets without a trade in which the venue counts a contract | `86` of `86`, `86`, `0` of the `25` without a trade | **PASS** |
| **the reading** | TZ-83 §1.4's table | `over 79 units: mean 0.018063, t 0.529786, chance 0.008687, t_chance 0.474704, t_cent -0.071737, t_luck 0.370725, crit 2.889077, doubt 1.664625` | **UNDECIDABLE** |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | `9 of 9` each, the tag at the pack's commit | `9 of 9`, `9 of 9`, the tag at `b86dadb0…` | **PASS** |

**Why UNDECIDABLE, to three decimals.** OPEN asks t by the chance at or above `2.889`; it is `0.475`. CLOSED asks t against one cent at or below `-2.889`, it is `-0.072`; or t of the luck at or below `-2.889`, it is `0.371`. `79` units, over the `20` needed. No threshold was touched.

**§1.4's row the run took:** `B-RUN END exit=0` — the reading is made, whatever it says; §3.4 on. **What follows by §1.2:** the same instrument, on the dates 2026-12-23 to 2027-01-20, on 2027-01-21, at the same terms; the Architect's verdict acts.

## 5. Validation

| V | what | read | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; four lines, §0.1's lines, bytes and SHA-256 | the script's asserts |
| V2 | `I0 selftest` | `SELFTEST PASS: 67 of 67 checks`, `33 checks`, `13 checks of TZ-83a's own`; `exit 0` | asserted |
| V3 | `I0 fingerprint` | `rows 115: frozen 112 of 112 equal, tracked 2, reported 1`; anchors `6 of 6`, `4` re-derived | asserted |
| V4 | §0.3, §0.5 | H1 to H4, the disk `8237322240` bytes, the memory `207604 kB`; `NUMBER PASS - 2 of 2`; no ref | the number by the instrument; the host's figures compared by the Executor |
| V5 | §3.1 | §0.1's four hashes; one file, `303` and `0`; pull request #83 | compared by the Executor |
| V6 | B-RUN | `G-RESTORE PASS`, `DETERMINISM PASS` twice, `G-REHEARSAL PASS`, `G-READ PASS`, the second runs `unchanged`, `B-RUN END exit=0 at pack` | asserted |
| V7 | `score`'s units | `79` units, one a date, in order, the least of them `10.00` contracts | read |
| V8 | §3.4 | `upload exit=0`; `9 of 9` twice; `G-TAG PASS` | asserted |
| V9 | every mode | `01-selftest.log`: `40,562,688`; `02-fingerprint.log`: `33,476,608`; `05-number.log`: `30,998,528`; `32-scratch.log`: `30,990,336`; `32-reclaim-scratch.log`: `31,395,840`; `33-run.log`: `30,998,528`, `40,349,696`, `34,529,280`, `34,533,376`, `30,990,336`, `30,994,432`; `34-verify.log`: `32,567,296` bytes, each under `60,000,000`, `reclaim`'s own in §7; `refused by the hook 0` in all `12` | recorded, not asserted |
| V10 | §9 | `RECLAIM PASS`; `tz83a-work exit=1`; the worktree list the two of map §3 (§7 below) | asserted by `reclaim`; the list compared by the Executor |

## 6. What could not be implemented as written

1. **§3.1's commit carries a second `-m`, a `Co-Authored-By: Claude Code` trailer, and the pull request was made with `--body` beside `--fill`**, its text naming the TZ and Claude Code: the session's own rules ask for the attribution. The file, its title and the branch are the TZ's.
2. **Before B-RECLAIM-SCRATCH the Executor listed the names, sizes and times in the four directories `scratch` named earlier**, and the host's open files, to see that nothing used them; no file's content was printed. The block then ran unchanged.
3. **TZ-83 §1.4, which stands, writes that `86` units are expected; `79` were read.** `7` of the `86` dates hold under ten contracts sold and make no unit by the rule. The critical values used are those `score` prints for `79`.

The permission classifier refused nothing, and no block was the Boss's. No price, trade or result of a single market was printed.

## 7. Reclaim (TZ §9)

**B-RECLAIM**, whole and unfiltered:

```
Wed Dec 23 07:47:09 PM UTC 2026
[2026-12-23T19:47:09Z] reclaim: 5937 report tokens; forensic store holds 4081 files; the Release tz-83a-eq0-inputs proved 9 assets
[2026-12-23T19:47:09Z] reclaim: /root/tz83a-work/wt skipped: no file but its HEAD's, and HEAD b86dadb094347dab3e0b5cd8e532ce83e0668cbc is its upstream's
[2026-12-23T19:47:09Z] R copied 5cf0c4741e348be7cd87d800ec49cb6226dfb8756ed4bb4f2ad48b87d2cb7f87 /root/btc-forensics/tz83a-work--read-ledger.jsonl
[2026-12-23T19:47:09Z] R copied 6ee9856148f69b7f611e2d7ae6aecfc8adbdc7d6e68650639b305e8a53716b04 /root/btc-forensics/tz83a-work--release-notes.md
[2026-12-23T19:47:09Z] R copied 9f203686ead84e0fcf3eb4ff8061a12e9bebce69bd1cd15bde860805c7e08388 /root/btc-forensics/tz83a-work--release-set.json
[2026-12-23T19:47:09Z] R copied 2048e9c4500dce6c17cfaca89d351784ccf288c85286cb51da8ef8c2bd3d37c0 /root/btc-forensics/tz83a-work--state.json
[2026-12-23T19:47:09Z] R copied 6f215e1adedf87392c61af3c76c4b98638fa8ed7faba427805ddb34bb7e85b7f /root/btc-forensics/tz83a-work--verify.json
[2026-12-23T19:47:09Z] R copied 6aa575b61f31a0656b8899c9ec6982a67f3ffcfc4078eff4208ac4f4cdf5c990 /root/btc-forensics/tz83a-work--logs--00-ready.log
[2026-12-23T19:47:09Z] R copied 0c15c291be3a05f017caa56a7968f120c0d14625b0525be7e5da4fce455e042b /root/btc-forensics/tz83a-work--logs--01-selftest.log
[2026-12-23T19:47:09Z] R copied 724f6a63bcdce06779d21224635846c81e04d80b1bc7620156a984fc1df4b5d8 /root/btc-forensics/tz83a-work--logs--01-stage.log
[2026-12-23T19:47:09Z] R copied b692448d3927a594300848f9a4090f667a50b5d0ba8d465d517bcb30c3ed6303 /root/btc-forensics/tz83a-work--logs--02-fingerprint.log
[2026-12-23T19:47:09Z] R copied 18517787853c6d4e8f4eb7e8f8a858f48fdcf76fffea4e6c879942e5ba9d918a /root/btc-forensics/tz83a-work--logs--03-host-gate.log
[2026-12-23T19:47:09Z] R copied 8b4cefbf0b7f0c41a26775aa59bbe206e32752e9be332ffaab4d68a9957c312e /root/btc-forensics/tz83a-work--logs--05-number.log
[2026-12-23T19:47:09Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz83a-work--logs--05-refs.log
[2026-12-23T19:47:09Z] R copied 72de6b0004ad381c61f40c61a1a510ae609c780c04f7bf35cc4b68c3c3d18115 /root/btc-forensics/tz83a-work--logs--31-branch.log
[2026-12-23T19:47:09Z] R copied b12865a4350e8befc2de3c79376bbae735996295e1a8a6a4ba4b604687ed43bb /root/btc-forensics/tz83a-work--logs--31-pr.log
[2026-12-23T19:47:09Z] R copied 6403d3ff2ea0eb01fb01f9237f81e120f08b1318325831dfbbdb8ff0205a3b0b /root/btc-forensics/tz83a-work--logs--32-reclaim-scratch.log
[2026-12-23T19:47:09Z] R copied 71e883ae14fc1c3987e3260780e1182d76305df101fc3b3dabb6a932a4a90c71 /root/btc-forensics/tz83a-work--logs--32-scratch.log
[2026-12-23T19:47:09Z] R copied 9670dfba26e75b67b62bb0728319f8944c04f962075caca5a52a5ae4c95eb2e8 /root/btc-forensics/tz83a-work--logs--33-run.log
[2026-12-23T19:47:09Z] R copied 58fd539f912d49229bb9b83c070de85e1e70f45722670eb9481cefe5d9605b7b /root/btc-forensics/tz83a-work--logs--34-upload.log
[2026-12-23T19:47:09Z] R copied 5ee02455c4f83c8912359f9668cf1537dea12423077ff9f488cc8066a6c9088b /root/btc-forensics/tz83a-work--logs--34-verify.log
[2026-12-23T19:47:09Z] R copied c1d67a94efb2462e370b2bfaf53769f286fcb893ea1c1bf6d77d98fc36359789 /root/btc-forensics/tz83a-work--logs--35-host.log
[2026-12-23T19:47:09Z] R copied 2a246f5abdc90c978a40251fd62f1cdcdd3a1d7ebe5d2d2435c02adf7e554887 /root/btc-forensics/tz83a-work--logs--35-refs.log
[2026-12-23T19:47:09Z] R copied 9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f /root/btc-forensics/tz83a-work--rehearsal--answers.jsonl
[2026-12-23T19:47:09Z] R copied 48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9 /root/btc-forensics/tz83a-work--rehearsal--markets.jsonl
[2026-12-23T19:47:09Z] R release 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299 /root/tz83a-work/rehearsal/raw.jsonl.gz is tz83-rehearsal-raw.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R copied 1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616 /root/btc-forensics/tz83a-work--rehearsal--raw.jsonl.gz.idx
[2026-12-23T19:47:09Z] R copied 42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0 /root/btc-forensics/tz83a-work--rehearsal--trades.jsonl
[2026-12-23T19:47:09Z] R release 6626bf12abff3659d84b83fec5ae733fc767e043e107b1b51fad0cc8c14ab136 /root/tz83a-work/release/tz83-answers.jsonl.gz is tz83-answers.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release 6e49efffa6a0aed570ef3648858d162ee560490686385256b3fe70f00094e45e /root/tz83a-work/release/tz83-markets.jsonl.gz is tz83-markets.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c /root/tz83a-work/release/tz83-raw.jsonl.gz is tz83-raw.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release b1ae53b5aede0b2bc1a4ce8f0e4fe6a2081481959ef8125ad565b9171d4667ca /root/tz83a-work/release/tz83-rehearsal-answers.jsonl.gz is tz83-rehearsal-answers.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release 03be94a97721b31c6ea0c6011a99dd857338886766c048f38859183fb9cc3f7a /root/tz83a-work/release/tz83-rehearsal-markets.jsonl.gz is tz83-rehearsal-markets.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release 64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299 /root/tz83a-work/release/tz83-rehearsal-raw.jsonl.gz is tz83-rehearsal-raw.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release b64194b663cf69fc2f52b91ea19637c8a49e37f2346d60e92225a0cd18ce0d87 /root/tz83a-work/release/tz83-rehearsal-trades.jsonl.gz is tz83-rehearsal-trades.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8 /root/tz83a-work/release/tz83-score.json is tz83-score.json of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R release 962e3fea36b721c9dacc5ebd5549dc4a3ca4e05f3cccdf10a5ccae9d65ee9819 /root/tz83a-work/release/tz83-trades.jsonl.gz is tz83-trades.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R copied 1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02 /root/btc-forensics/tz83a-work--run--answers.jsonl
[2026-12-23T19:47:09Z] R copied 48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225 /root/btc-forensics/tz83a-work--run--markets.jsonl
[2026-12-23T19:47:09Z] R release be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c /root/tz83a-work/run/raw.jsonl.gz is tz83-raw.jsonl.gz of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R copied 1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40 /root/btc-forensics/tz83a-work--run--raw.jsonl.gz.idx
[2026-12-23T19:47:09Z] R release dd235240b721ce4bcbebc77d88afb50bea4568f6f9c2482e2fbe7b89293fd5c8 /root/tz83a-work/run/score.json is tz83-score.json of tz-83a-eq0-inputs
[2026-12-23T19:47:09Z] R copied c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94 /root/btc-forensics/tz83a-work--run--trades.jsonl
[2026-12-23T19:47:09Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz83a-work--stage--research--tz56-k0-favourite.py
[2026-12-23T19:47:09Z] R copied bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888 /root/btc-forensics/tz83a-work--stage--research--tz83-eq0-quakes.py
[2026-12-23T19:47:09Z] R copied 02653984ab0c9871e682ce806d819ead1e9011397a93d377c2b4f8bc6b8a1cb5 /root/btc-forensics/tz83a-work--stage--research--tz83-shocks.txt
[2026-12-23T19:47:09Z] R copied bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52 /root/btc-forensics/tz83a-work--stage--research--tz83a-eq0-quakes.py
[2026-12-23T19:47:09Z] RECLAIM PASS: 46 files considered, 45 named by a report, 0 kept by name, 33 copied, 0 already held, 12 left to the Release tz-83a-eq0-inputs that holds them; forensic store 4081 -> 4114 files
[2026-12-23T19:47:09Z] PEAK 31920128 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole:

```
Wed Dec 23 07:47:16 PM UTC 2026
tz83a-work exit=1
/root/btc-5m-twap       c540499 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
