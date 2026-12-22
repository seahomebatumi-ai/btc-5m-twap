# TZ-81 report — WX1's rule on past days no one has read: BLOCKED in `read` (§1.7) — Ogimet answered `501` in all three runs of B-RUN; no answer of a past day was scored and there is no reading

**For the Boss:**

1. There is no reading: the weather reports' archive, Ogimet, refused a request in each of the three runs the TZ allows, so none of §1.5's four decisions follows from this run.
2. The rule's purchases on the past days, how many won and their money: not computed.
3. Next action: send this report to the Architect. Pull request #79 stays unmerged until the Architect's verdict.

**Status: BLOCKED.** Executor model: Claude Opus 5.6, the first the TZ names; the session's record names it as set and as
last served. Run begun 2026-12-22T10:55:09Z (`ready=1`), blocked at 2026-12-22T11:59:50Z.

## 0. Fingerprint

Required System Map revision `2026-12-22-b`; `SYSTEM-MAP.md` §0 reads `2026-12-22-b`. Anchors read from map §0 and required
by the TZ header, equal: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`,
`A6` `729f0bcdbee3` — `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint`. Primary checkout at `origin/main`
`33f41fa1c1a99837d1b8a18a20bc41d259317130`.

`I0 fingerprint` (`logs/02-fingerprint.log`), asserted:
`FINGERPRINT PASS: revision 2026-12-22-b; anchors 6 of 6, 4 re-derived; rows 109: frozen 106 of 106 equal, tracked 2, reported 1`.

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,369 | 597,889 | reported | `f987ba6133a9b2374ba2dfb011fbf401079989037d6a8731307b2d99378dbf5c` |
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

## The blocker

**`read` stopped on a site's refusal in each of the three runs of B-RUN, and §1.7 allows no fourth:** "the block again after
thirty minutes, twice at most; then BLOCKED, the refusal quoted". `www.ogimet.com`, the archive `probe` chose, answered HTTP
`501` with an empty message to one request of a station's reports in each run — Munich's (`EDDM`) at 10:58:56 UTC,
Helsinki's (`EFHK`) at 11:29:22 and London City's (`EGLC`) at 11:59:50 — and the instrument BLOCKS at once on any status but
`429` and four `5xx`, `501` not among them (TZ §6). The archive cannot be changed once a past day has been asked (§3.3,
`choose`). Each repeat went past the request refused before it: the stations are read in the order of their names, and the
second run stopped at Helsinki's, the third at London City's. Why Ogimet refused is not known: its replies carry no words,
and no request was made to find out (§2 item 4). `reread`, `score` and `pack` did not run; `score` alone reads an answer,
and no price, fill, report or answer of a past day was printed.

The three refusals, from `logs/33-run.log`:

```
[2026-12-22T10:58:56Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EDDM&begin=202608150000&end=202608302359 answered 501: 
B-RUN END exit=1 at read
[2026-12-22T11:29:22Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EFHK&begin=202608150000&end=202608302359 answered 501: 
B-RUN END exit=1 at read
[2026-12-22T11:59:50Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EGLC&begin=202604160000&end=202605152359 answered 501: 
B-RUN END exit=1 at read
```

## Evidence

**The gates before it, each PASS:** `ready=1`; the stage's four lines; `SELFTEST PASS: 67 of 67 checks` and
`SELFTEST PASS: 38 checks`, `exit 0`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref;
the instrument on `origin` at `dd50a4d8e723820692574d07cc4ebfc63ee05036` by 10:55:36 UTC, before `read`'s first start at
10:58:29; `G-PROBE PASS`, the archive `ogimet`; `G-REHEARSAL PASS: 464 of 464 events, 16 of 16 days equal, 0 purchases
apart`. **Not reached:** G-READ, DETERMINISM, the reading, G-UPLOAD, G-DOWNLOAD and G-TAG; no Release and no tag was made.

**The files, by SHA-256**, under `/root/tz81-work/`. `run/raw.jsonl.gz` holds the `197` replies of the past days kept before
the third refusal, unread; `state.json` records no G-READ PASS.

| file | bytes | SHA-256 |
|---|---|---|
| `stage/research/tz81-wx1-past.py` | 62,706 | `ff0e4bb1a4ec58a8fc7aa7e109701935947426009192305f0030463a76d489c5` |
| `stage/research/tz56-k0-favourite.py` | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/research/wx1-paper.py` | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `stage/research/wx1-model.txt` | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |
| `state.json` | 105 | `6856f366fff2a56cd15ff0ad8d5c120ab1f3addb963ed4cba01ad9f2f1867214` |
| `read-ledger.jsonl` | 750 | `eb9948b3d8c33b9db3e31526b2abd1464f62af36bee7b167614e29fdf0f3281d` |
| `rehearsal/events.jsonl` | 153,592 | `ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18` |
| `rehearsal/answers.jsonl` | 10,676 | `fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c` |
| `rehearsal/fills.jsonl` | 140,627 | `37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e` |
| `rehearsal/raw.jsonl.gz` | 7,219,491 | `90b0586c709130428259fdd2a629f963460589817423098b88998f60846d18e0` |
| `rehearsal/raw.jsonl.gz.idx` | 4,416 | `83df2e7d2b7d984aaef402747cf581f90b9f309aecfc96c12d8d77a4ca359070` |
| `run/raw.jsonl.gz` | 6,389,292 | `f9c1d561bcdbdb0fcc7197771735a4c1475e81276a9c6a1bccab47f7a8b223f8` |
| `run/raw.jsonl.gz.idx` | 1,547 | `8d9786f88b40585a68e5cc7f051274ad15bb165fd8a7688c57e088217150a190` |
| `logs/00-ready.log` | 149 | `eda349fcbf35270ec094d72b330d060953be55d52fde3877e6a346cce6403593` |
| `logs/01-selftest.log` | 6,168 | `fd490e354589b30c3d17f72e06589b85b8bfbc98c0d96048782a1b15ce67e29a` |
| `logs/01-stage.log` | 493 | `16424d3a2ba4be775059cba9597ca889ef1a378b32e97437bc00ea80e4166320` |
| `logs/02-fingerprint.log` | 20,123 | `b49417c6de56bc996ad21907b6480d374875b74618826b0945546cd57ac62a0a` |
| `logs/03-host-gate.log` | 1,272 | `8a8c3ca821c0140eaa566094b217f4f4a48b804ae37bd66b92da2b0adf6364de` |
| `logs/05-number.log` | 301 | `86bbc6dba1b161a8c2a0db8d7d02bed86775bb37205ea1cbda0981a11fc60c31` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,686 | `dafd921961bd172dfec7beb7d7acb3feb60738be30cb37c2fb92a835519b98a2` |
| `logs/31-pr.log` | 56 | `496718ed78925af54aee91619dba782b662fb28f3fcfad133b791954af85fabe` |
| `logs/32-reclaim-scratch.log` | 555 | `8566eb4adde51bab3bd37fd925eed16f42278750082322045ae9ebb9b6c15ded` |
| `logs/32-scratch.log` | 1,194 | `11a9abbd327ff37314913a96c674b34ef77ea80959d8e74c26d9a00f5c3d089d` |
| `logs/33-run.log` | 15,153 | `2a0a5952e8e54ef1affd4e5b47d200bdfd0aad8b5dab8ab20f40af5458ac899a` |
| `logs/35-host.log` | 661 | `9850cb7cc4742747d45e8986cb9717069d90e5d91e6375379c0672a796baacbd` |
| `logs/35-refs.log` | 67 | `04b5c424d2f5062ccc482f7783d345964624eabe5bc4047551b396e4ef304d0e` |

**`logs/33-run.log`, whole:**

```
== probe 2026-12-22T10:56:03Z
[2026-12-22T10:56:03Z] MemAvailable 229281792 bytes, floor 121940000; free 8312115200 bytes, gate 5661691000
[2026-12-22T10:56:04Z] PROBE events: 9 of 10 listed followed
[2026-12-22T10:56:04Z] PROBE fills: 118 of one event, each of a side its document names
[2026-12-22T10:56:04Z] PROBE ogimet: 48 of the 48 routine reports of London City
[2026-12-22T10:56:07Z] PROBE iowa state: 48 of the 48 routine reports of London City
[2026-12-22T10:56:07Z] G-PROBE PASS: events, fills and 2 of 2 archives; the run reads the reports of ogimet
[2026-12-22T10:56:07Z] PEAK 39428096 bytes; refused by the hook 0; exit 0
== rehearse 2026-12-22T10:56:07Z
[2026-12-22T10:56:07Z] MemAvailable 238317568 bytes, floor 121940000; free 8312090624 bytes, gate 5661691000
[2026-12-22T10:56:14Z] rehearsal: 16 dates, 464 events followed; not followed so far {'source': 16}; 8 s
[2026-12-22T10:58:29Z] rehearsal: read to 2026-12-16; 53417 fills of 464 events, 142 s
[2026-12-22T10:58:29Z] wrote /root/tz81-work/rehearsal/events.jsonl 153592 bytes sha256 ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18
[2026-12-22T10:58:29Z] wrote /root/tz81-work/rehearsal/answers.jsonl 10676 bytes sha256 fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c
[2026-12-22T10:58:29Z] wrote /root/tz81-work/rehearsal/fills.jsonl 140627 bytes sha256 37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e
[2026-12-22T10:58:29Z] rehearsal: {"bare": 0, "events": 464, "fills": 53417, "inside": 11774, "kept": 1549, "pages": 464, "reasons": {"source": 16}, "sha256": {"answers.jsonl": "fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c", "events.jsonl": "ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18", "fills.jsonl": "37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e"}}; 557 requests, 0 replayed
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-01: 6 purchases, 43.5100 shares, 9.0262 USD; the Architect's 6, 43.51000000000000, 9.02621104883844: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-02: 4 purchases, 25.3100 shares, 6.7031 USD; the Architect's 4, 25.31000000000000, 6.70306821781297: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-03: 14 purchases, 118.7200 shares, 25.7561 USD; the Architect's 14, 118.72000000000000, 25.75610192338108: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-04: 4 purchases, 31.1500 shares, 13.9937 USD; the Architect's 4, 31.15000000000000, 13.99374979728651: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-05: 11 purchases, 92.7429 shares, -5.9407 USD; the Architect's 11, 92.74285600000000, -5.94069116884357: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-06: 11 purchases, 85.3994 shares, -1.5913 USD; the Architect's 11, 85.39938600000000, -1.59130493312460: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-07: 22 purchases, 186.4343 shares, 4.5263 USD; the Architect's 22, 186.43428600000000, 4.52630826974450: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-08: 15 purchases, 130.0000 shares, 32.8029 USD; the Architect's 15, 130.00000000000000, 32.80286785543341: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-09: 17 purchases, 140.0000 shares, 38.3112 USD; the Architect's 17, 140.00000000000000, 38.31117326989992: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-10: 7 purchases, 59.8790 shares, 7.7459 USD; the Architect's 7, 59.87903100000000, 7.74586940197901: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-11: 13 purchases, 98.1880 shares, -2.0331 USD; the Architect's 13, 98.18803200000000, -2.03311750142706: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-12: 11 purchases, 85.1358 shares, 20.8284 USD; the Architect's 11, 85.13575400000000, 20.82838327199822: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-13: 8 purchases, 65.0000 shares, 19.7171 USD; the Architect's 8, 65.00000000000000, 19.71706090000000: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-14: 9 purchases, 70.9143 shares, -6.2109 USD; the Architect's 9, 70.91428200000000, -6.21091362578890: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-15: 10 purchases, 69.5208 shares, 13.8948 USD; the Architect's 10, 69.52083400000000, 13.89478439184889: equal
[2026-12-22T10:58:29Z] REHEARSAL 2026-12-16: 13 purchases, 101.4100 shares, 4.9356 USD; the Architect's 13, 101.41000000000000, 4.93561771759153: equal
[2026-12-22T10:58:29Z] G-REHEARSAL PASS: 464 of 464 events, 16 of 16 days equal, 0 purchases apart
[2026-12-22T10:58:29Z] PEAK 41861120 bytes; refused by the hook 0; exit 0
== read 2026-12-22T10:58:29Z
[2026-12-22T10:58:29Z] MemAvailable 229003264 bytes, floor 121940000; free 8304771072 bytes, gate 5661691000
[2026-12-22T10:58:48Z] spring and summer: 122 dates, 1141 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 149, 'station': 18}; 19 s
[2026-12-22T10:58:56Z] PEAK 40763392 bytes; refused by the hook 0; exit 1
[2026-12-22T10:58:56Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EDDM&begin=202608150000&end=202608302359 answered 501: 
B-RUN END exit=1 at read
== probe 2026-12-22T11:29:05Z
[2026-12-22T11:29:05Z] MemAvailable 180293632 bytes, floor 121940000; free 8299081728 bytes, gate 5661691000
[2026-12-22T11:29:06Z] PROBE events: 9 of 10 listed followed
[2026-12-22T11:29:06Z] PROBE fills: 118 of one event, each of a side its document names
[2026-12-22T11:29:06Z] PROBE ogimet: 48 of the 48 routine reports of London City
[2026-12-22T11:29:08Z] PROBE iowa state: 48 of the 48 routine reports of London City
[2026-12-22T11:29:08Z] G-PROBE PASS: events, fills and 2 of 2 archives; the run reads the reports of ogimet
[2026-12-22T11:29:08Z] PEAK 39313408 bytes; refused by the hook 0; exit 0
== rehearse 2026-12-22T11:29:08Z
[2026-12-22T11:29:08Z] MemAvailable 182181888 bytes, floor 121940000; free 8299077632 bytes, gate 5661691000
[2026-12-22T11:29:09Z] rehearsal: 16 dates, 464 events followed; not followed so far {'source': 16}; 1 s
[2026-12-22T11:29:11Z] rehearsal: read to 2026-12-16; 53417 fills of 464 events, 2 s
[2026-12-22T11:29:11Z] unchanged /root/tz81-work/rehearsal/events.jsonl 153592 bytes sha256 ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18
[2026-12-22T11:29:11Z] unchanged /root/tz81-work/rehearsal/answers.jsonl 10676 bytes sha256 fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c
[2026-12-22T11:29:11Z] unchanged /root/tz81-work/rehearsal/fills.jsonl 140627 bytes sha256 37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e
[2026-12-22T11:29:11Z] rehearsal: {"bare": 0, "events": 464, "fills": 53417, "inside": 11774, "kept": 1549, "pages": 464, "reasons": {"source": 16}, "sha256": {"answers.jsonl": "fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c", "events.jsonl": "ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18", "fills.jsonl": "37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e"}}; 557 requests, 557 replayed
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-01: 6 purchases, 43.5100 shares, 9.0262 USD; the Architect's 6, 43.51000000000000, 9.02621104883844: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-02: 4 purchases, 25.3100 shares, 6.7031 USD; the Architect's 4, 25.31000000000000, 6.70306821781297: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-03: 14 purchases, 118.7200 shares, 25.7561 USD; the Architect's 14, 118.72000000000000, 25.75610192338108: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-04: 4 purchases, 31.1500 shares, 13.9937 USD; the Architect's 4, 31.15000000000000, 13.99374979728651: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-05: 11 purchases, 92.7429 shares, -5.9407 USD; the Architect's 11, 92.74285600000000, -5.94069116884357: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-06: 11 purchases, 85.3994 shares, -1.5913 USD; the Architect's 11, 85.39938600000000, -1.59130493312460: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-07: 22 purchases, 186.4343 shares, 4.5263 USD; the Architect's 22, 186.43428600000000, 4.52630826974450: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-08: 15 purchases, 130.0000 shares, 32.8029 USD; the Architect's 15, 130.00000000000000, 32.80286785543341: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-09: 17 purchases, 140.0000 shares, 38.3112 USD; the Architect's 17, 140.00000000000000, 38.31117326989992: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-10: 7 purchases, 59.8790 shares, 7.7459 USD; the Architect's 7, 59.87903100000000, 7.74586940197901: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-11: 13 purchases, 98.1880 shares, -2.0331 USD; the Architect's 13, 98.18803200000000, -2.03311750142706: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-12: 11 purchases, 85.1358 shares, 20.8284 USD; the Architect's 11, 85.13575400000000, 20.82838327199822: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-13: 8 purchases, 65.0000 shares, 19.7171 USD; the Architect's 8, 65.00000000000000, 19.71706090000000: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-14: 9 purchases, 70.9143 shares, -6.2109 USD; the Architect's 9, 70.91428200000000, -6.21091362578890: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-15: 10 purchases, 69.5208 shares, 13.8948 USD; the Architect's 10, 69.52083400000000, 13.89478439184889: equal
[2026-12-22T11:29:11Z] REHEARSAL 2026-12-16: 13 purchases, 101.4100 shares, 4.9356 USD; the Architect's 13, 101.41000000000000, 4.93561771759153: equal
[2026-12-22T11:29:11Z] G-REHEARSAL PASS: 464 of 464 events, 16 of 16 days equal, 0 purchases apart
[2026-12-22T11:29:11Z] PEAK 40972288 bytes; refused by the hook 0; exit 0
== read 2026-12-22T11:29:11Z
[2026-12-22T11:29:11Z] MemAvailable 178872320 bytes, floor 121940000; free 8299069440 bytes, gate 5661691000
[2026-12-22T11:29:12Z] spring and summer: 122 dates, 1141 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 149, 'station': 18}; 1 s
[2026-12-22T11:29:22Z] PEAK 39190528 bytes; refused by the hook 0; exit 1
[2026-12-22T11:29:22Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EFHK&begin=202608150000&end=202608302359 answered 501: 
B-RUN END exit=1 at read
== probe 2026-12-22T11:59:31Z
[2026-12-22T11:59:31Z] MemAvailable 270270464 bytes, floor 121940000; free 8294674432 bytes, gate 5661691000
[2026-12-22T11:59:32Z] PROBE events: 9 of 10 listed followed
[2026-12-22T11:59:32Z] PROBE fills: 118 of one event, each of a side its document names
[2026-12-22T11:59:32Z] PROBE ogimet: 48 of the 48 routine reports of London City
[2026-12-22T11:59:34Z] mesonet.agron.iastate.edu answered 429, attempt 1 of 20; waiting 2.0 s: Too many requests from your IP address, slow down.
[2026-12-22T11:59:37Z] PROBE iowa state: 48 of the 48 routine reports of London City
[2026-12-22T11:59:37Z] G-PROBE PASS: events, fills and 2 of 2 archives; the run reads the reports of ogimet
[2026-12-22T11:59:37Z] PEAK 39186432 bytes; refused by the hook 0; exit 0
== rehearse 2026-12-22T11:59:37Z
[2026-12-22T11:59:37Z] MemAvailable 273915904 bytes, floor 121940000; free 8294666240 bytes, gate 5661691000
[2026-12-22T11:59:38Z] rehearsal: 16 dates, 464 events followed; not followed so far {'source': 16}; 1 s
[2026-12-22T11:59:39Z] rehearsal: read to 2026-12-16; 53417 fills of 464 events, 2 s
[2026-12-22T11:59:39Z] unchanged /root/tz81-work/rehearsal/events.jsonl 153592 bytes sha256 ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18
[2026-12-22T11:59:39Z] unchanged /root/tz81-work/rehearsal/answers.jsonl 10676 bytes sha256 fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c
[2026-12-22T11:59:39Z] unchanged /root/tz81-work/rehearsal/fills.jsonl 140627 bytes sha256 37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e
[2026-12-22T11:59:39Z] rehearsal: {"bare": 0, "events": 464, "fills": 53417, "inside": 11774, "kept": 1549, "pages": 464, "reasons": {"source": 16}, "sha256": {"answers.jsonl": "fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c", "events.jsonl": "ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18", "fills.jsonl": "37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e"}}; 557 requests, 557 replayed
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-01: 6 purchases, 43.5100 shares, 9.0262 USD; the Architect's 6, 43.51000000000000, 9.02621104883844: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-02: 4 purchases, 25.3100 shares, 6.7031 USD; the Architect's 4, 25.31000000000000, 6.70306821781297: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-03: 14 purchases, 118.7200 shares, 25.7561 USD; the Architect's 14, 118.72000000000000, 25.75610192338108: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-04: 4 purchases, 31.1500 shares, 13.9937 USD; the Architect's 4, 31.15000000000000, 13.99374979728651: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-05: 11 purchases, 92.7429 shares, -5.9407 USD; the Architect's 11, 92.74285600000000, -5.94069116884357: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-06: 11 purchases, 85.3994 shares, -1.5913 USD; the Architect's 11, 85.39938600000000, -1.59130493312460: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-07: 22 purchases, 186.4343 shares, 4.5263 USD; the Architect's 22, 186.43428600000000, 4.52630826974450: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-08: 15 purchases, 130.0000 shares, 32.8029 USD; the Architect's 15, 130.00000000000000, 32.80286785543341: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-09: 17 purchases, 140.0000 shares, 38.3112 USD; the Architect's 17, 140.00000000000000, 38.31117326989992: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-10: 7 purchases, 59.8790 shares, 7.7459 USD; the Architect's 7, 59.87903100000000, 7.74586940197901: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-11: 13 purchases, 98.1880 shares, -2.0331 USD; the Architect's 13, 98.18803200000000, -2.03311750142706: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-12: 11 purchases, 85.1358 shares, 20.8284 USD; the Architect's 11, 85.13575400000000, 20.82838327199822: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-13: 8 purchases, 65.0000 shares, 19.7171 USD; the Architect's 8, 65.00000000000000, 19.71706090000000: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-14: 9 purchases, 70.9143 shares, -6.2109 USD; the Architect's 9, 70.91428200000000, -6.21091362578890: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-15: 10 purchases, 69.5208 shares, 13.8948 USD; the Architect's 10, 69.52083400000000, 13.89478439184889: equal
[2026-12-22T11:59:39Z] REHEARSAL 2026-12-16: 13 purchases, 101.4100 shares, 4.9356 USD; the Architect's 13, 101.41000000000000, 4.93561771759153: equal
[2026-12-22T11:59:39Z] G-REHEARSAL PASS: 464 of 464 events, 16 of 16 days equal, 0 purchases apart
[2026-12-22T11:59:39Z] PEAK 40980480 bytes; refused by the hook 0; exit 0
== read 2026-12-22T11:59:39Z
[2026-12-22T11:59:39Z] MemAvailable 272044032 bytes, floor 121940000; free 8294658048 bytes, gate 5661691000
[2026-12-22T11:59:41Z] spring and summer: 122 dates, 1141 events followed; not followed so far {'answer': 13, 'slug': 35, 'source': 149, 'station': 18}; 1 s
[2026-12-22T11:59:50Z] PEAK 39079936 bytes; refused by the hook 0; exit 1
[2026-12-22T11:59:50Z] ASSERT BLOCKED: https://www.ogimet.com/cgi-bin/getmetar?icao=EGLC&begin=202604160000&end=202605152359 answered 501: 
B-RUN END exit=1 at read
```

**`logs/00-ready.log`, whole:**

```
ready=1 ; map ['2026-12-22-b']; 8344973312 bytes free on /var/lib, 5661691000 needed; MemAvailable 182439936, 121940000 needed; 2026-12-22T10:55:18Z
```

**`logs/01-stage.log`, whole:**

```
/root/tz81-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz81-work/stage/research/tz81-wx1-past.py 1096 62706 ff0e4bb1a4ec58a8fc7aa7e109701935947426009192305f0030463a76d489c5
/root/tz81-work/stage/research/wx1-model.txt 390 47185 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e
/root/tz81-work/stage/research/wx1-paper.py 1609 88672 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578
```

**`logs/03-host-gate.log`, whole:**

```
Tue Dec 22 10:55:28 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     183784 kB
SwapTotal:       3174396 kB
SwapFree:        2459348 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8344461312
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
3946
1
/root/btc-5m-twap       33f41fa [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/f6237bf1-d9f7-525b-ba12-528588554f38/scratchpad
total 40
drwx------  8 root root  4096 Dec 22 10:54 .
drwx------ 57 root root 12288 Dec 22 10:54 ..
drwx------  5 root root  4096 Dec 21 21:36 4044bbf9-57e6-5aff-b17d-c8a4e276ba18
drwx------  3 root root  4096 Dec 21 21:30 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 21 21:36 c5fd82c0-ac82-45c5-b026-ae738fcff440
drwx------  3 root root  4096 Dec 22 10:54 d67a1e9a-967b-4491-b106-f83f120bd941
drwx------  5 root root  4096 Dec 22 10:54 f6237bf1-d9f7-525b-ba12-528588554f38
```

**`logs/05-number.log`, whole:**

```
[2026-12-22T10:55:27Z] origin/main 33f41fa1c1a99837d1b8a18a20bc41d259317130: 187 paths under CryptoTZ/ and CryptoReports/; of the number TZ-81-: ['CryptoTZ/TZ-81-wx1-past.md'] and []
[2026-12-22T10:55:27Z] NUMBER PASS - 2 of 2
[2026-12-22T10:55:27Z] PEAK 36286464 bytes; refused by the hook 0; exit 0
```

**`logs/05-refs.log`, whole:**

```
refs exit=0
```

**`logs/31-branch.log`, whole:**

```
Preparing worktree (new branch 'tz-81-wx1-past')
branch 'tz-81-wx1-past' set up to track 'origin/main'.
HEAD is now at 33f41fa Add files via upload
ff0e4bb1a4ec58a8fc7aa7e109701935947426009192305f0030463a76d489c5  research/tz81-wx1-past.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  research/wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  research/wx1-model.txt
[tz-81-wx1-past dd50a4d] TZ-81: WX1's rule on past days no one has read, by days - research/tz81-wx1-past.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 1096 insertions(+)
 create mode 100644 research/tz81-wx1-past.py
1096	0	research/tz81-wx1-past.py
remote: 
remote: Create a pull request for 'tz-81-wx1-past' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-81-wx1-past        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-81-wx1-past -> tz-81-wx1-past
branch 'tz-81-wx1-past' set up to track 'origin/tz-81-wx1-past'.
push exit=0
Tue Dec 22 10:55:36 AM UTC 2026
dd50a4d8e723820692574d07cc4ebfc63ee05036	refs/heads/tz-81-wx1-past
```

**`logs/31-pr.log`, whole:**

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/79
```

**`logs/32-scratch.log`, whole:**

```
[2026-12-22T10:55:44Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-22T10:55:44Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-22T10:55:44Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-22T10:55:44Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-22T10:55:44Z] running 3021636 started 2026-12-22T10:54:30Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-22T10:55:44Z] 4044bbf9-57e6-5aff-b17d-c8a4e276ba18 born 2026-12-21T21:36:17Z: earlier
[2026-12-22T10:55:44Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-22T10:55:44Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-22T10:55:44Z] c5fd82c0-ac82-45c5-b026-ae738fcff440 born 2026-12-21T21:36:17Z: earlier
[2026-12-22T10:55:44Z] d67a1e9a-967b-4491-b106-f83f120bd941 born 2026-12-22T10:54:30Z: live, process [3021636]
[2026-12-22T10:55:44Z] PEAK 36442112 bytes; refused by the hook 0; exit 0
```

**`logs/32-reclaim-scratch.log`, whole:**

```
Tue Dec 22 10:55:58 AM UTC 2026
earlier: 2
[2026-12-22T10:55:59Z] reclaim: 5776 report tokens; forensic store holds 3946 files; the Release tz-81-wx1-past-inputs proved 0 assets
[2026-12-22T10:55:59Z] RECLAIM PASS: 7 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-81-wx1-past-inputs that holds them; forensic store 3946 -> 3946 files
[2026-12-22T10:55:59Z] PEAK 37117952 bytes; refused by the hook 0; exit 0
4044bbf9-57e6-5aff-b17d-c8a4e276ba18 exit=1
c5fd82c0-ac82-45c5-b026-ae738fcff440 exit=1
```

**`logs/35-host.log`, whole:**

```
Tue Dec 22 12:00:05 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     224980 kB
SwapTotal:       3174396 kB
SwapFree:        2326100 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8296226816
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
3946
1
/root/btc-5m-twap       33f41fa [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz81-work/wt      dd50a4d [tz-81-wx1-past]
```

**`logs/35-refs.log`, whole:**

```
dd50a4d8e723820692574d07cc4ebfc63ee05036	refs/heads/tz-81-wx1-past
```

The three units' `MainPID`, `NRestarts` and `ActiveState` read the same at §0.3 and at §3.5.

**The branch and the separation self-check** (contract §4.2): `tz-81-wx1-past` at `dd50a4d8e723820692574d07cc4ebfc63ee05036`,
one file, `1096` lines added and `0` removed; pull request https://github.com/seahomebatumi-ai/btc-5m-twap/pull/79, open.

```
$ git rev-list origin/main | grep -c dd50a4d8e723820692574d07cc4ebfc63ee05036
0
$ git diff --name-only origin/main origin/tz-81-wx1-past
research/tz81-wx1-past.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

**The reclaim (§9).** Every file of the table above is in `/root/btc-forensics/` as `tz81-work--<path with / as -->`; the
work tree is removed.

B-RECLAIM, whole:

```
[2026-12-22T12:00:50Z] reclaim: 5802 report tokens; forensic store holds 3946 files; the Release tz-81-wx1-past-inputs proved 0 assets
[2026-12-22T12:00:50Z] reclaim: /root/tz81-work/wt skipped: no file but its HEAD's, and HEAD dd50a4d8e723820692574d07cc4ebfc63ee05036 is its upstream's
[2026-12-22T12:00:50Z] R copied eb9948b3d8c33b9db3e31526b2abd1464f62af36bee7b167614e29fdf0f3281d /root/btc-forensics/tz81-work--read-ledger.jsonl
[2026-12-22T12:00:50Z] R copied 6856f366fff2a56cd15ff0ad8d5c120ab1f3addb963ed4cba01ad9f2f1867214 /root/btc-forensics/tz81-work--state.json
[2026-12-22T12:00:50Z] R copied eda349fcbf35270ec094d72b330d060953be55d52fde3877e6a346cce6403593 /root/btc-forensics/tz81-work--logs--00-ready.log
[2026-12-22T12:00:50Z] R copied fd490e354589b30c3d17f72e06589b85b8bfbc98c0d96048782a1b15ce67e29a /root/btc-forensics/tz81-work--logs--01-selftest.log
[2026-12-22T12:00:50Z] R copied 16424d3a2ba4be775059cba9597ca889ef1a378b32e97437bc00ea80e4166320 /root/btc-forensics/tz81-work--logs--01-stage.log
[2026-12-22T12:00:50Z] R copied b49417c6de56bc996ad21907b6480d374875b74618826b0945546cd57ac62a0a /root/btc-forensics/tz81-work--logs--02-fingerprint.log
[2026-12-22T12:00:50Z] R copied 8a8c3ca821c0140eaa566094b217f4f4a48b804ae37bd66b92da2b0adf6364de /root/btc-forensics/tz81-work--logs--03-host-gate.log
[2026-12-22T12:00:50Z] R copied 86bbc6dba1b161a8c2a0db8d7d02bed86775bb37205ea1cbda0981a11fc60c31 /root/btc-forensics/tz81-work--logs--05-number.log
[2026-12-22T12:00:50Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz81-work--logs--05-refs.log
[2026-12-22T12:00:50Z] R copied dafd921961bd172dfec7beb7d7acb3feb60738be30cb37c2fb92a835519b98a2 /root/btc-forensics/tz81-work--logs--31-branch.log
[2026-12-22T12:00:50Z] R copied 496718ed78925af54aee91619dba782b662fb28f3fcfad133b791954af85fabe /root/btc-forensics/tz81-work--logs--31-pr.log
[2026-12-22T12:00:50Z] R copied 8566eb4adde51bab3bd37fd925eed16f42278750082322045ae9ebb9b6c15ded /root/btc-forensics/tz81-work--logs--32-reclaim-scratch.log
[2026-12-22T12:00:50Z] R copied 11a9abbd327ff37314913a96c674b34ef77ea80959d8e74c26d9a00f5c3d089d /root/btc-forensics/tz81-work--logs--32-scratch.log
[2026-12-22T12:00:50Z] R copied 2a0a5952e8e54ef1affd4e5b47d200bdfd0aad8b5dab8ab20f40af5458ac899a /root/btc-forensics/tz81-work--logs--33-run.log
[2026-12-22T12:00:50Z] R copied 9850cb7cc4742747d45e8986cb9717069d90e5d91e6375379c0672a796baacbd /root/btc-forensics/tz81-work--logs--35-host.log
[2026-12-22T12:00:50Z] R copied 04b5c424d2f5062ccc482f7783d345964624eabe5bc4047551b396e4ef304d0e /root/btc-forensics/tz81-work--logs--35-refs.log
[2026-12-22T12:00:50Z] R copied fbec716fb3994194c7417d6f3f3a3fb35c5e9faa2a72a38720009b5a832c0f5c /root/btc-forensics/tz81-work--rehearsal--answers.jsonl
[2026-12-22T12:00:50Z] R copied ec7ceaebc9fd5a8ceae9906a7918ce1563339dcde28287d8815205287e277a18 /root/btc-forensics/tz81-work--rehearsal--events.jsonl
[2026-12-22T12:00:50Z] R copied 37eeb0322fcb285282915cb026887e17dbef85b06d806b2189e6857a99fe337e /root/btc-forensics/tz81-work--rehearsal--fills.jsonl
[2026-12-22T12:00:50Z] R copied 90b0586c709130428259fdd2a629f963460589817423098b88998f60846d18e0 /root/btc-forensics/tz81-work--rehearsal--raw.jsonl.gz
[2026-12-22T12:00:50Z] R copied 83df2e7d2b7d984aaef402747cf581f90b9f309aecfc96c12d8d77a4ca359070 /root/btc-forensics/tz81-work--rehearsal--raw.jsonl.gz.idx
[2026-12-22T12:00:50Z] R copied f9c1d561bcdbdb0fcc7197771735a4c1475e81276a9c6a1bccab47f7a8b223f8 /root/btc-forensics/tz81-work--run--raw.jsonl.gz
[2026-12-22T12:00:50Z] R copied 8d9786f88b40585a68e5cc7f051274ad15bb165fd8a7688c57e088217150a190 /root/btc-forensics/tz81-work--run--raw.jsonl.gz.idx
[2026-12-22T12:00:50Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz81-work--stage--research--tz56-k0-favourite.py
[2026-12-22T12:00:50Z] R copied ff0e4bb1a4ec58a8fc7aa7e109701935947426009192305f0030463a76d489c5 /root/btc-forensics/tz81-work--stage--research--tz81-wx1-past.py
[2026-12-22T12:00:50Z] R copied 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e /root/btc-forensics/tz81-work--stage--research--wx1-model.txt
[2026-12-22T12:00:50Z] R copied 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578 /root/btc-forensics/tz81-work--stage--research--wx1-paper.py
[2026-12-22T12:00:50Z] RECLAIM PASS: 47 files considered, 27 named by a report, 0 kept by name, 27 copied, 0 already held, 0 left to the Release tz-81-wx1-past-inputs that holds them; forensic store 3946 -> 3973 files
[2026-12-22T12:00:50Z] PEAK 38400000 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

B-RECLAIM-OWN, whole:

```
tz81-work exit=1
/root/btc-5m-twap       33f41fa [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

**Departures and commands beyond the text, each named:**

1. **Two requests outside the header's authorization, the Executor's error:** `gh pr view` of pull requests #77 and #78 at
   GitHub, run before §3.1's `gh pr create` to see how earlier descriptions were written. They read a title and a
   description each, and changed nothing (§2 item 4).
2. **The pull request's description:** `gh pr create` ran with `--body` beside `--fill`, so it carries one line naming Claude
   Code, by which it was opened. Title, base and head are the TZ's.
3. **§1.7's waits:** each repeat ran as `sleep 1800;` and the block unchanged, in one background command; the blocks began at
   11:29:05 and 11:59:31 UTC.
4. **Reads beyond the text:** the session's own record, for the model; `stat`, `wc`, `du` and `sha256sum` of files under
   `run/` and `rehearsal/`, which §2 item 5 allows, and a count of the index's lines, byte offsets alone; the source of
   `Sink` and `mode_reclaim` in `research/tz56-k0-favourite.py`; TZ-71's and TZ-63's reports, for a BLOCKED report's form.
5. **Nothing was refused by the session's classifier**; the Boss ran no block.
