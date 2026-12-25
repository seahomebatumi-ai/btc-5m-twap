# TZ-90a report — SE0's gate: BLOCKED in `census` — DuckDB refused an overflow in the instrument's own query on the 50th of the set's 138 hours; no purchase of the set was computed and there is no reading

**For the Boss:**

1. There is no reading: the run stopped while it was reading the set's books, so none of §1.6's four decisions follows from it.
2. The set's purchases, how many won, their money and the dates above zero: not computed.
3. Your next action: forward this report to the Architect. Pull request #90 stays unmerged until the Architect's verdict.

**Status: BLOCKED.** Executed on the capture host on 2026-12-25: `ready=1` at 22:29:47 UTC, B-RUN from 22:30:45, stopped at 23:01:43. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in no repository file, by the session's standing instruction.

## 0. Fingerprint

**Map revision read:** `2026-12-26-a`. **Anchors read from map §0, each the TZ header's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`; `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6`. Primary checkout at `main` `10313df`. `logs/02-fingerprint.log`, its last two lines:

```
[2026-12-25T22:30:10Z] FINGERPRINT PASS: revision 2026-12-26-a; anchors 6 of 6, 4 re-derived; 125 rows, frozen 122 of 122 equal
[2026-12-25T22:30:10Z] PEAK 42008576 bytes; refused by the hooks 0; exit 0
```

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,450 | 726,132 | `5878b1167025c3c19a05938b464521870830ecab815645449cc96f6a61652159` | reported |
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

## The blocker

**`census` ended on an uncaught `_duckdb.OutOfRangeException` in `states_of`, at `HOUR_SQL`, reading the hour after `2026-05-06T14`, the 50th of 138.** The message is an overflow in a multiplication of `DECIMAL(18)` by `1000000`. In `HOUR_SQL` that factor stands in one expression alone, `(size * 1000000)::bigint z`, the size of a price level in millionths of a share; this is a reading of the code and of the message, not a test. `read_hour` tries again under more memory after an `OutOfMemoryException` only, so this exception left the mode. It is not TZ-90's fault met again: no line of the log says that `64` MB were not enough, and `2026-04-20T15`, the hour TZ-90 stopped at, was read in `0.2` s. By `SET` and `HOURS` the hour is `2026-05-06T15`; its download was left at `/root/tz90a-work/hour.parquet`, `421,260,256` bytes, and `grab` returned it, so its length was the one the archive's reply declared.

**Why it was not run again.** `B-RUN END exit=1` stands in the log after no `ASSERT` line. §1.8 allows the block again after an `ASSERT` that names `MemAvailable`, the bytes free, `no reply in` or `not whole in`, or where the process ended without its `END` line; `exit=1` after any other line is BLOCKED. The file was not opened, no request was made about it and nothing of the instrument was changed (§2 items 4 and 5; map §7 items 77 and 118).

**One figure of the set was printed by the traceback, and is masked here.** The exception's message carries the number it could not multiply, which by the reading above is the size of one price level of a book of the set. It names no market, side, price or result. DuckDB printed it into `logs/33-run.log`, and so into the session's transcript, against §2 item 5's words; the Executor met it on reading the log. It is replaced below by `[masked]`, the only change to the quote; the log's forensic copy holds it.

The log's end, from the exception on:

```
Traceback (most recent call last):
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 1317, in <module>
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 1307, in main
    table[mode](*rest)
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 816, in mode_census
    sm = hours_and_census(SET, g.RUN, fpath, "the set's")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 772, in hours_and_census
    n = gather(days, by_day_of(fpath, days), root)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 404, in gather
    seen, lines = ([], []) if got is None else read_hour(TMP, rows_by_day[d], d)
                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 380, in read_hour
    return states_of(con, path, rows, d)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90a-work/wt/research/tz90a-se0-stocks.py", line 371, in states_of
    return seen, [list(x) for x in con.execute(HOUR_SQL, [path, d // 60, STAND_MS]).fetchall()]
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_duckdb.OutOfRangeException: Out of Range Error: Overflow in multiplication of DECIMAL(18) ([masked] * 1000000). You might want to add an explicit cast to a bigger decimal.
B-RUN END exit=1 at census
```

## Evidence

**What of the set was read, for the Architect's account of read books:** Gamma's listing of the 23 dates, results among it, in `run/`; and the books' states of 49 hours, in `run/states/`: the six of each of 2026-04-14, 04-16, 04-20, 04-22, 04-24, 04-28, 04-30 and 05-04, and `2026-05-06T14`. **But for the masked figure, no price, state or result of a market of the set was printed, and no result was set beside a price:** `census` stopped before it computed a purchase, and `score` did not run.

**The gates before it, each PASS:** `ready=1`; the stage's four lines; `LIBRARY PASS`; `SELFTEST PASS: 39 checks`, `exit 0`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory on the first read; `NUMBER PASS - 2 of 2`, no ref; the instrument on `origin` before B-RUN; `G-REHEARSAL PASS: 6 of 6`; `G-FRAME PASS: 1590 markets over 23 dates`. **Not reached:** G-CENSUS, DETERMINISM, the reading, G-UPLOAD, G-DOWNLOAD and G-TAG. No Release and no tag was made. **§1.8's row the run took:** `B-RUN END exit=1` after any other line.

**`logs/33-run.log` up to the exception, whole:**

```
== rehearse 2026-12-25T22:30:45Z
[2026-12-25T22:30:45Z] read ledger: {"at": "2026-12-25T22:30:45Z", "at_ns": 1798237845749984113, "file_sha256": "916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031", "head": "76b0e0c5ebec6d72480203b56a087bb4f5bb9dae", "mode": "rehearse"}
[2026-12-25T22:30:45Z] MemAvailable 302411776 bytes, floor 157499106; free 7882031104 bytes, gate 5661691000
[2026-12-25T22:30:50Z] wrote /root/tz90a-work/rehearsal/frame-kalshi.jsonl 84244 bytes sha256 92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c
[2026-12-25T22:30:50Z] rehearsal frame: 227 markets; left out {'another date': 1834}; 50 requests, 0 replayed; retries {}
[2026-12-25T22:30:50Z] rehearsal frame: markets by date {"04-27": 48, "06-05": 179}
[2026-12-25T22:32:05Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T22:32:35Z] hour 2026-04-27T14: 444859377 bytes in 28.7 s, 5418 states read in 1.7 s; 1 of 12
[2026-12-25T22:33:03Z] hour 2026-04-27T15: 444135255 bytes in 27.3 s, 5254 states read in 1.2 s; 2 of 12
[2026-12-25T22:33:04Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-27T16.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:33:41Z] hour 2026-04-27T16: 417058584 bytes in 36.8 s, 5230 states read in 1.1 s; 3 of 12
[2026-12-25T22:34:10Z] hour 2026-04-27T17: 450207881 bytes in 27.5 s, 5086 states read in 1.2 s; 4 of 12
[2026-12-25T22:34:10Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-27T18.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:34:45Z] hour 2026-04-27T18: 405657544 bytes in 34.0 s, 5044 states read in 1.1 s; 5 of 12
[2026-12-25T22:35:08Z] hour 2026-04-27T19: 395700639 bytes in 22.0 s, 5364 states read in 1.1 s; 6 of 12
[2026-12-25T22:35:32Z] hour 2026-06-05T14: 377984826 bytes in 20.7 s, 13382 states read in 2.4 s; 7 of 12
[2026-12-25T22:36:01Z] hour 2026-06-05T15: 450775768 bytes in 26.1 s, 16638 states read in 3.0 s; 8 of 12
[2026-12-25T22:36:01Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-06-05T16.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:36:39Z] hour 2026-06-05T16: 417830562 bytes in 36.0 s, 14603 states read in 2.6 s; 9 of 12
[2026-12-25T22:37:03Z] hour 2026-06-05T17: 340000868 bytes in 22.0 s, 12681 states read in 2.0 s; 10 of 12
[2026-12-25T22:37:29Z] hour 2026-06-05T18: 339727798 bytes in 23.6 s, 12946 states read in 1.9 s; 11 of 12
[2026-12-25T22:37:52Z] hour 2026-06-05T19: 364534397 bytes in 21.5 s, 12395 states read in 2.0 s; 12 of 12
[2026-12-25T22:37:52Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T22:37:53Z] wrote /root/tz90a-work/rehearsal/census-kalshi.jsonl 57597 bytes sha256 91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880
[2026-12-25T22:37:53Z] rehearsal census: 227 markets, 16 of them without a chance; 12 of the archive's hours, 12 new; 112756 states, 87644 looks, 26 purchases
[2026-12-25T22:37:53Z] rehearsal census: 2026-04-27, label-free: {"breaks": 0, "files": 6, "lag_s": 3, "markets": 48, "purchases": 18, "sides": 96, "unrecorded_s": 0}
[2026-12-25T22:37:53Z] rehearsal census: 2026-06-05, label-free: {"breaks": 30, "files": 6, "lag_s": 328, "markets": 179, "purchases": 8, "sides": 358, "unrecorded_s": 7839}
[2026-12-25T22:37:53Z] G-REHEARSAL markets   227, the Architect's 227: equal
[2026-12-25T22:37:53Z] G-REHEARSAL states    112756, the Architect's 112756: equal
[2026-12-25T22:37:53Z] G-REHEARSAL looks     87644, the Architect's 87644: equal
[2026-12-25T22:37:53Z] G-REHEARSAL purchases 26, the Architect's 26: equal
[2026-12-25T22:37:53Z] G-REHEARSAL won       24, the Architect's 24: equal
[2026-12-25T22:37:53Z] G-REHEARSAL money     26306281/5000000, the Architect's 26306281/5000000: equal
[2026-12-25T22:37:53Z] G-REHEARSAL PASS: 6 of 6 figures equal
[2026-12-25T22:37:53Z] PEAK 111898624 bytes; refused by the hooks 0; exit 0
== frame 2026-12-25T22:37:53Z
[2026-12-25T22:37:53Z] read ledger: {"at": "2026-12-25T22:37:53Z", "at_ns": 1798238273900359522, "file_sha256": "916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031", "head": "76b0e0c5ebec6d72480203b56a087bb4f5bb9dae", "mode": "frame"}
[2026-12-25T22:37:53Z] MemAvailable 337985536 bytes, floor 157499106; free 7878250496 bytes, gate 5661691000
[2026-12-25T22:37:59Z] wrote /root/tz90a-work/run/frame-kalshi.jsonl 592510 bytes sha256 d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e
[2026-12-25T22:37:59Z] the set's frame: 1590 markets; left out {'another date': 1604}; 51 requests, 0 replayed; retries {}
[2026-12-25T22:37:59Z] the set's frame: markets by date {"04-14": 48, "04-16": 48, "04-20": 48, "04-22": 48, "04-24": 165, "04-28": 48, "04-30": 48, "05-04": 48, "05-06": 48, "05-08": 165, "05-12": 48, "05-14": 48, "05-18": 48, "05-20": 48, "05-22": 165, "05-26": 48, "05-28": 48, "06-02": 49, "06-04": 49, "06-08": 49, "06-10": 48, "06-12": 179, "06-16": 49}
[2026-12-25T22:37:59Z] G-FRAME PASS: 1590 markets over 23 dates
[2026-12-25T22:37:59Z] PEAK 42909696 bytes; refused by the hooks 0; exit 0
== census 2026-12-25T22:37:59Z
[2026-12-25T22:37:59Z] read ledger: {"at": "2026-12-25T22:37:59Z", "at_ns": 1798238279560041268, "file_sha256": "916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031", "head": "76b0e0c5ebec6d72480203b56a087bb4f5bb9dae", "mode": "census"}
[2026-12-25T22:37:59Z] MemAvailable 364847104 bytes, floor 157499106; free 7876276224 bytes, gate 5661691000
[2026-12-25T22:37:59Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T22:38:23Z] hour 2026-04-14T14: 378713971 bytes in 22.9 s, 5368 states read in 1.0 s; 1 of 138
[2026-12-25T22:38:24Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-14T15.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:39:00Z] hour 2026-04-14T15: 358362680 bytes in 36.2 s, 5062 states read in 0.9 s; 2 of 138
[2026-12-25T22:39:24Z] hour 2026-04-14T16: 349449563 bytes in 22.9 s, 4272 states read in 1.1 s; 3 of 138
[2026-12-25T22:39:46Z] hour 2026-04-14T17: 345601834 bytes in 21.3 s, 3686 states read in 0.8 s; 4 of 138
[2026-12-25T22:40:10Z] hour 2026-04-14T18: 338061616 bytes in 23.0 s, 3678 states read in 0.8 s; 5 of 138
[2026-12-25T22:40:32Z] hour 2026-04-14T19: 354791516 bytes in 21.2 s, 4534 states read in 1.0 s; 6 of 138
[2026-12-25T22:40:33Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-16T14.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:41:11Z] hour 2026-04-16T14: 388850420 bytes in 37.6 s, 4710 states read in 1.2 s; 7 of 138
[2026-12-25T22:41:37Z] hour 2026-04-16T15: 361143148 bytes in 24.3 s, 4484 states read in 1.2 s; 8 of 138
[2026-12-25T22:42:03Z] hour 2026-04-16T16: 386776541 bytes in 24.7 s, 4508 states read in 1.3 s; 9 of 138
[2026-12-25T22:42:30Z] hour 2026-04-16T17: 399957114 bytes in 26.1 s, 4232 states read in 1.1 s; 10 of 138
[2026-12-25T22:42:55Z] hour 2026-04-16T18: 385378336 bytes in 24.0 s, 4182 states read in 1.0 s; 11 of 138
[2026-12-25T22:42:55Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-16T19.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:43:36Z] hour 2026-04-16T19: 414139813 bytes in 40.2 s, 4896 states read in 1.2 s; 12 of 138
[2026-12-25T22:43:36Z] census: 3876 s projected for 138 hours
[2026-12-25T22:44:02Z] hour 2026-04-20T14: 424702567 bytes in 24.5 s, 5160 states read in 1.0 s; 13 of 138
[2026-12-25T22:44:06Z] hour 2026-04-20T15: 36480662 bytes in 4.0 s, 166 states read in 0.2 s; 14 of 138
[2026-12-25T22:44:18Z] hour 2026-04-20T16: 221325428 bytes in 12.1 s, 3048 states read in 0.5 s; 15 of 138
[2026-12-25T22:44:48Z] hour 2026-04-20T17: 412947259 bytes in 28.0 s, 4816 states read in 1.0 s; 16 of 138
[2026-12-25T22:45:16Z] hour 2026-04-20T18: 420136333 bytes in 27.4 s, 4810 states read in 1.0 s; 17 of 138
[2026-12-25T22:45:41Z] hour 2026-04-20T19: 411092973 bytes in 24.3 s, 4980 states read in 1.2 s; 18 of 138
[2026-12-25T22:46:10Z] hour 2026-04-22T14: 459759600 bytes in 27.6 s, 5276 states read in 1.2 s; 19 of 138
[2026-12-25T22:46:43Z] hour 2026-04-22T15: 476435449 bytes in 31.7 s, 5122 states read in 1.1 s; 20 of 138
[2026-12-25T22:47:15Z] hour 2026-04-22T16: 469784849 bytes in 30.5 s, 4946 states read in 1.1 s; 21 of 138
[2026-12-25T22:47:47Z] hour 2026-04-22T17: 476801681 bytes in 31.0 s, 5002 states read in 1.1 s; 22 of 138
[2026-12-25T22:48:19Z] hour 2026-04-22T18: 440456863 bytes in 30.9 s, 4990 states read in 1.1 s; 23 of 138
[2026-12-25T22:48:48Z] hour 2026-04-22T19: 438537200 bytes in 28.3 s, 5144 states read in 1.0 s; 24 of 138
[2026-12-25T22:49:24Z] hour 2026-04-24T14: 468191272 bytes in 32.7 s, 18688 states read in 3.3 s; 25 of 138
[2026-12-25T22:50:00Z] hour 2026-04-24T15: 457551471 bytes in 33.0 s, 18258 states read in 2.9 s; 26 of 138
[2026-12-25T22:50:33Z] hour 2026-04-24T16: 456878476 bytes in 29.8 s, 18538 states read in 3.1 s; 27 of 138
[2026-12-25T22:51:04Z] hour 2026-04-24T17: 439991785 bytes in 28.9 s, 17966 states read in 2.7 s; 28 of 138
[2026-12-25T22:51:34Z] hour 2026-04-24T18: 439243800 bytes in 27.1 s, 18102 states read in 2.7 s; 29 of 138
[2026-12-25T22:52:06Z] hour 2026-04-24T19: 446824784 bytes in 28.6 s, 18920 states read in 2.7 s; 30 of 138
[2026-12-25T22:52:24Z] hour 2026-04-28T14: 288311056 bytes in 17.8 s, 5506 states read in 0.7 s; 31 of 138
[2026-12-25T22:52:24Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-28T15.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:52:52Z] hour 2026-04-28T15: 284667479 bytes in 27.6 s, 5170 states read in 0.7 s; 32 of 138
[2026-12-25T22:52:53Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-28T16.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:53:25Z] hour 2026-04-28T16: 333792189 bytes in 32.3 s, 5246 states read in 0.8 s; 33 of 138
[2026-12-25T22:53:26Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-28T17.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:53:37Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-28T17.parquet: HTTP 429, try 2 of 6
[2026-12-25T22:54:22Z] hour 2026-04-28T17: 338676995 bytes in 55.2 s, 5286 states read in 0.9 s; 34 of 138
[2026-12-25T22:54:22Z] https://dl.pendulumflow.com/pmxt/v2/polymarket_orderbook_2026-04-28T18.parquet: HTTP 429, try 1 of 6
[2026-12-25T22:54:56Z] hour 2026-04-28T18: 337793156 bytes in 33.1 s, 5220 states read in 1.0 s; 35 of 138
[2026-12-25T22:55:19Z] hour 2026-04-28T19: 338485764 bytes in 22.7 s, 5090 states read in 1.0 s; 36 of 138
[2026-12-25T22:55:46Z] hour 2026-04-30T14: 427614252 bytes in 25.3 s, 5760 states read in 1.2 s; 37 of 138
[2026-12-25T22:56:14Z] hour 2026-04-30T15: 419200434 bytes in 27.4 s, 5680 states read in 1.1 s; 38 of 138
[2026-12-25T22:56:47Z] hour 2026-04-30T16: 441050818 bytes in 31.5 s, 5730 states read in 1.1 s; 39 of 138
[2026-12-25T22:57:17Z] hour 2026-04-30T17: 439822693 bytes in 29.1 s, 5556 states read in 1.1 s; 40 of 138
[2026-12-25T22:57:46Z] hour 2026-04-30T18: 435101648 bytes in 28.3 s, 5556 states read in 1.1 s; 41 of 138
[2026-12-25T22:58:12Z] hour 2026-04-30T19: 419371949 bytes in 24.9 s, 5374 states read in 1.1 s; 42 of 138
[2026-12-25T22:58:36Z] hour 2026-05-04T14: 364778541 bytes in 23.0 s, 5710 states read in 1.0 s; 43 of 138
[2026-12-25T22:59:01Z] hour 2026-05-04T15: 367369904 bytes in 23.3 s, 5711 states read in 1.1 s; 44 of 138
[2026-12-25T22:59:25Z] hour 2026-05-04T16: 376670721 bytes in 23.0 s, 5420 states read in 1.0 s; 45 of 138
[2026-12-25T22:59:49Z] hour 2026-05-04T17: 358181328 bytes in 23.0 s, 5144 states read in 0.9 s; 46 of 138
[2026-12-25T23:00:15Z] hour 2026-05-04T18: 403771399 bytes in 25.0 s, 5684 states read in 1.0 s; 47 of 138
[2026-12-25T23:00:41Z] hour 2026-05-04T19: 397144717 bytes in 25.5 s, 5778 states read in 1.1 s; 48 of 138
[2026-12-25T23:01:11Z] hour 2026-05-06T14: 433475548 bytes in 28.8 s, 5668 states read in 1.3 s; 49 of 138
[2026-12-25T23:01:43Z] PEAK 106549248 bytes; refused by the hooks 0; exit 1
```

**The gates of §0,** `logs/00-ready.log`, `01-stage.log`, `01-library.log`, the last two lines of `01-selftest.log`, `03-host-gate.log`, `05-number.log` and `05-refs.log`:

```
ready=1 ; map ['2026-12-26-a']; 7988518912 bytes free on /var/lib, 5661691000 needed; MemAvailable 251883520, 157499106 needed; 2026-12-25T22:29:56Z
/root/tz90a-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz90a-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz90a-work/stage/research/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
/root/tz90a-work/stage/research/tz90a-se0-stocks.py 1320 79130 916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031
[2026-12-25T22:30:08Z] LIBRARY PASS: DuckDB 2.0.1, sha256 39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647
[2026-12-25T22:30:08Z] PEAK 80736256 bytes; refused by the hooks 0; exit 0
[2026-12-25T22:30:10Z] SELFTEST PASS: 39 checks
[2026-12-25T22:30:10Z] PEAK 115867648 bytes; refused by the hooks 0; exit 0
Fri Dec 25 10:30:10 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     269412 kB
SwapTotal:       3174396 kB
SwapFree:        2473964 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7917785088
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4322
1
/root/btc-5m-twap       10313df [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5/scratchpad
total 28
drwx------  5 root root  4096 Dec 25 22:28 .
drwx------ 57 root root 12288 Dec 25 19:59 ..
drwx------  3 root root  4096 Dec 25 19:59 32866568-b998-4878-857a-68e4c1d7da86
drwx------  5 root root  4096 Dec 25 20:01 76321735-4daf-5544-b9d2-6009dcb6874c
drwx------  4 root root  4096 Dec 25 22:29 d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5
[2026-12-25T22:30:11Z] origin/main 10313dfd4b58a3901ab97d14494ff5ba100e1769: 210 paths under CryptoTZ/ and CryptoReports/; of the number TZ-90a-: ['CryptoTZ/TZ-90a-se0-stocks-past.md'] and []
[2026-12-25T22:30:11Z] NUMBER PASS - 2 of 2
[2026-12-25T22:30:11Z] PEAK 38764544 bytes; refused by the hooks 0; exit 0
refs exit=0
```

**The branch** `tz-90a-se0-stocks-past`, commit `76b0e0c5ebec6d72480203b56a087bb4f5bb9dae`, one new file, byte for byte Appendix A; **the pull request** #90, open, not merged; **#89 closed, unmerged,** its branch kept. The commit carries a second `-m`, Claude Code's `Co-Authored-By` line, and #90's body was set through `gh api` after `--fill`, as TZ-90's was; the subject, the title and the file are the TZ's. The deciding lines of `logs/31-branch.log`, then `logs/31-pr.log`:

```
916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031  research/tz90a-se0-stocks.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  research/tz88-te0-truev.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1320	0	research/tz90a-se0-stocks.py
push exit=0
76b0e0c5ebec6d72480203b56a087bb4f5bb9dae	refs/heads/tz-90a-se0-stocks-past
76b0e0c5ebec6d72480203b56a087bb4f5bb9dae
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/90
pr exit=0
✓ Closed pull request #89 (TZ-90: SE0's gate - the daily markets on single stocks against the stocks' own prices - research/tz90-se0-stocks.py)
close exit=0
```

**The §4.2 separation self-check,** read before this report's commit:

```
$ git rev-list origin/main | grep -c 76b0e0c5ebec6d72480203b56a087bb4f5bb9dae
0
$ git diff --name-only origin/main origin/tz-90a-se0-stocks-past
research/tz90a-se0-stocks.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`; none was earlier, so none was removed:

```
[2026-12-25T22:30:34Z] running 3430730 started 2026-12-25T19:59:25Z claude
[2026-12-25T22:30:34Z] running 3430742 started 2026-12-25T19:59:27Z claude
[2026-12-25T22:30:34Z] running 3430751 started 2026-12-25T19:59:27Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T22:30:34Z] running 3430777 started 2026-12-25T19:59:29Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T22:30:34Z] 32866568-b998-4878-857a-68e4c1d7da86 born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-25T22:30:34Z] 76321735-4daf-5544-b9d2-6009dcb6874c born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-25T22:30:34Z] PEAK 38526976 bytes; refused by the hooks 0; exit 0
Fri Dec 25 10:30:45 PM UTC 2026
earlier: 0
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Fri Dec 25 11:01:58 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     238036 kB
SwapTotal:       3174396 kB
SwapFree:        2475096 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7451258880
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4322
1
/root/btc-5m-twap       10313df [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz90a-work/wt     76b0e0c [tz-90a-se0-stocks-past]
76b0e0c5ebec6d72480203b56a087bb4f5bb9dae	refs/heads/tz-90a-se0-stocks-past
```

**The files, by SHA-256,** under `/root/tz90a-work/`, copied to `/root/btc-forensics/` by §9 as `tz90a-work--<path with / as -->`. **`run/` and `hour.parquet` hold quotes of the set, and `run/`'s frame its results, unread.** `hour.parquet`, the hour that failed, is kept as evidence and takes the store `421,260,256` bytes, above the `120,000,000` that §0.4 reckons for what a whole run keeps; the archive serves the same file publicly, so the copy may be removed by a later TZ.

| file | bytes | SHA-256 |
|---|---|---|
| `closes.jsonl.gz` | 530,196 | `d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2` |
| `hour.parquet` | 421,260,256 | `58bd4cbc892775de6e50afdfd9a4ffbf17242a8e8e7ed3da285c959195f18a8f` |
| `logs/00-ready.log` | 149 | `14ddf376b066b0bc1f1e5d60f37a8013cc056902f40a4a8f8ca913f0b24e9bc6` |
| `logs/01-library.log` | 198 | `79b9a9e4407ef86530aed97c3cd02f3929606861264a10abd34992541ec5c853` |
| `logs/01-selftest.log` | 25,865 | `750d2a6a815450404f74b9c7abc049eb974134ef7db7cbc3d185520ccdbb89b2` |
| `logs/01-stage.log` | 515 | `5610512e643b7b2a464843dbeede6d100420d01a55bc79c4b1c4a7a1fa040608` |
| `logs/02-fingerprint.log` | 22,623 | `d473a2c829fa1b77ba046170847979073d2e1b1349fb7c207bae28b54c53d5d3` |
| `logs/03-host-gate.log` | 827 | `b1bc43746906409b5420750d43a8f5126c2b32f1685710e78b961feba71ec788` |
| `logs/05-number.log` | 311 | `b7a308c31d1e5fd524920ef5ff4a99ea0adbd7ac0d3b1c4507c1613b7ce2eb03` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,878 | `cbd2946a9e6d6c57a6645da863b48b9bdf88b0c8e4df438524026a09c03571ab` |
| `logs/31-pr.log` | 225 | `180722d229e515e66277c70ba1f6a5aee0a5b520c57543643098ab228164363f` |
| `logs/32-reclaim-scratch.log` | 43 | `a5c6a8d9bc4dfce02a9e74edec3dc935ca5a759d6dea7faec4f3247cf9870dee` |
| `logs/32-scratch.log` | 763 | `490106a124ad857d1e34e3139e766ebee81fe6fb6092cdc286ddd87f62357aa6` |
| `logs/33-run.log` | 13,672 | `1a9022e24dcd630f33df887bf303040693f11c94f6d5a6f723a252879c229bfd` |
| `logs/35-host.log` | 464 | `b77a9f501e279e60360a7de9baf7ae8c9d69557ff1a64a73df88835a4669d74d` |
| `logs/35-refs.log` | 75 | `43a3912747e3d1d53a34c6d052427def6d34660b4de312b40aab50b252976311` |
| `read-ledger.jsonl` | 643 | `b5c400691dc4a5be8f65c3c462001452fc54f98ef803a95c1131e252697fd08c` |
| `rehearsal/census-kalshi.jsonl` | 57,597 | `91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880` |
| `rehearsal/frame-kalshi.jsonl` | 84,244 | `92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 920,622 | `c0878d2aee20050ab60e056ca3933910f119940df83257357a7b10a07134d381` |
| `rehearsal/raw-frame-kalshi.jsonl.gz.idx` | 342 | `4db4b24dfb56f4b6ce0af2b63648daed88011271bb349be4818a11dbd2bb1a0c` |
| `rehearsal/states/2026-04-27T14.jsonl.gz` | 96,032 | `fe03eed5d1a9cb73b604df84de59c74dc21790a317e2a68a39c7d5764d78d4b2` |
| `rehearsal/states/2026-04-27T15.jsonl.gz` | 88,313 | `4bb3418cba45d3b115b7f34e157090387788f6977358d8e9ff12f0d4d1764621` |
| `rehearsal/states/2026-04-27T16.jsonl.gz` | 85,298 | `8c56f1b1a3be026edb6bbdcabb36641c36e16259b0bd03cd390470f53af7f43c` |
| `rehearsal/states/2026-04-27T17.jsonl.gz` | 79,547 | `25c7c80d8a5d633949d4b18cdd00033b73dac8f2e2fb664e6ad27aaff5b7aa28` |
| `rehearsal/states/2026-04-27T18.jsonl.gz` | 77,918 | `ebe6af544a464dd5641cd399e8839c180cf37c3919c20a74955d998607447ea6` |
| `rehearsal/states/2026-04-27T19.jsonl.gz` | 80,335 | `ffae32924e1dbacdc13c5520e1a98725456ef8baf4351139ace4ed5099bfeae6` |
| `rehearsal/states/2026-06-05T14.jsonl.gz` | 227,704 | `84fee28eb4602a07ee71fcc455b1123fa8c97ea674ce75a16f696e07e50cd928` |
| `rehearsal/states/2026-06-05T15.jsonl.gz` | 270,062 | `e20eed21313e2c9306c2f43666e8ed103b856b39d3bee60d2e67e37fdcd42e1a` |
| `rehearsal/states/2026-06-05T16.jsonl.gz` | 227,532 | `760a879a7b6c7f9de9093444a487b57ff66dc42a061658d6baee1fd5b47f9ea7` |
| `rehearsal/states/2026-06-05T17.jsonl.gz` | 198,417 | `36ca8e80c8c8cfee3d908b7f301a37ca5b0e643efeb338db28e22502b5571c37` |
| `rehearsal/states/2026-06-05T18.jsonl.gz` | 200,241 | `c94c62224b2b56c586345f3d47a2a48b0e35c4c60d0cb1754ce029499c66983a` |
| `rehearsal/states/2026-06-05T19.jsonl.gz` | 181,919 | `510d1c05772d557b58daafaa5b9a929a3ef30a6b1b4ab16f2ae051faed89e8bb` |
| `run/frame-kalshi.jsonl` | 592,510 | `d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e` |
| `run/raw-frame-kalshi.jsonl.gz` | 1,358,459 | `2ff3896d2c93aebfb62743aeaf5861dfd920886a8df9cd8008d37b9589a8d29a` |
| `run/raw-frame-kalshi.jsonl.gz.idx` | 360 | `61d2c50c42faa00e2cb84eeb6025e53e477228e879549ae51e0c92351ef8aa39` |
| `run/states/2026-04-14T14.jsonl.gz` | 81,576 | `2766ff15ef2449a8c2e7e015f9684104bbf7c687b64298c58ab75ae4c605971c` |
| `run/states/2026-04-14T15.jsonl.gz` | 72,848 | `dcb5777afd45e2cc12cddcf331c745c0ecea002ffa9a5679c40a74f9a56b3baa` |
| `run/states/2026-04-14T16.jsonl.gz` | 60,206 | `d9dabb8d539a0db34c773e5d69d93349c0fd3baab7b5806a6dff31ca801b52ae` |
| `run/states/2026-04-14T17.jsonl.gz` | 50,059 | `c35edd94cb54785c27c024714649dfbb02089db48ca59cdfc12355eb4abcc6a4` |
| `run/states/2026-04-14T18.jsonl.gz` | 50,464 | `daf83409b1edb266a37d7b1b27dd927034c9fc826772a82a0892f107094931ad` |
| `run/states/2026-04-14T19.jsonl.gz` | 57,583 | `fcb24b54f7de69b06e536ec5a44809b3deb195d0160a0b2a0135aebfd43fb097` |
| `run/states/2026-04-16T14.jsonl.gz` | 82,176 | `e4a20969d5ac2009bd95c2913ab80249d4c917bbb6adf5d4c3988e503aa02443` |
| `run/states/2026-04-16T15.jsonl.gz` | 74,297 | `9332e2a0576db36ee796657fbac46b8fce98808ab1656f9c09c3eb2a1d07e531` |
| `run/states/2026-04-16T16.jsonl.gz` | 71,020 | `50b3f082c9cdcf0fd86058a2e93b9833e4dc3702ae7b26f93df178484872683e` |
| `run/states/2026-04-16T17.jsonl.gz` | 68,242 | `867d483556b13360c4a73d2ea1cc19921bbbc75edda0bce3fa604866938b62ac` |
| `run/states/2026-04-16T18.jsonl.gz` | 65,599 | `993cb54d86508e09b26d83aa46633b6654eb9c8d1d59fa425aa7911b4ea37fd9` |
| `run/states/2026-04-16T19.jsonl.gz` | 71,399 | `b868429d982162a447d992a96a5ae95aca3d9fde37973684795e846d231c23d5` |
| `run/states/2026-04-20T14.jsonl.gz` | 90,086 | `2f26f54141f71cecf0735d32260d5340054de9f36c17385eea5cbf90e1c17f4b` |
| `run/states/2026-04-20T15.jsonl.gz` | 3,053 | `d23302e47e6505dc7552290213342237125aed76d23401bf30a6d1bf8522f196` |
| `run/states/2026-04-20T16.jsonl.gz` | 49,687 | `2f37b9725fd4c3a902e2eda41722d80af59695ad9edfafc6b48c657875d167cf` |
| `run/states/2026-04-20T17.jsonl.gz` | 78,739 | `f9b8a8a28c59d72bcf5013fe7902b372711cdf25a3f56c7335ffd8966dab1593` |
| `run/states/2026-04-20T18.jsonl.gz` | 75,813 | `9c311ec81417467554754839fbc09b0fb780507a598ca01f3926cf5c1f4919a8` |
| `run/states/2026-04-20T19.jsonl.gz` | 72,042 | `b5cba074d36df50b111519e13feb126da61f343c9cd449be30f15cc2838648a7` |
| `run/states/2026-04-22T14.jsonl.gz` | 88,266 | `2b9d46f6b2d2da66f583916c8ce1af69ef22342e20e167bedbcf8972d441c634` |
| `run/states/2026-04-22T15.jsonl.gz` | 82,484 | `2206899e3f4191bab7a087a2473209105499e7054590c142c2e8d1d40b323d32` |
| `run/states/2026-04-22T16.jsonl.gz` | 78,719 | `faf4d2a28f7b167078631b146c9d20d015e649c9642d5571a2786c50e9b1a93d` |
| `run/states/2026-04-22T17.jsonl.gz` | 78,098 | `19c04c639bdaa7ee1698736fa065100aace08c66d407c611fdc30dd2d6bce145` |
| `run/states/2026-04-22T18.jsonl.gz` | 74,361 | `9fb223f5a5a55630a9a88094c7010ff37df03288dbc4ac6527984a7046432fb9` |
| `run/states/2026-04-22T19.jsonl.gz` | 70,296 | `56f5c39142180f477eb92190a58c2dc782ad381cc2868ee089f21ca8d19171b5` |
| `run/states/2026-04-24T14.jsonl.gz` | 274,487 | `0691a3ebe6d0ea0432e3576ea38b1adee53094787a940a0bcf1629686d7cc8c6` |
| `run/states/2026-04-24T15.jsonl.gz` | 265,470 | `cd1813c7fdaab63a99419eece9d76ae571b7d5b82d9e92d97c0bc64de6203764` |
| `run/states/2026-04-24T16.jsonl.gz` | 272,292 | `a4a2b968f1987e2de42c9b4dd1335c1837f485049345631a97f1fa7b6d8c8ea3` |
| `run/states/2026-04-24T17.jsonl.gz` | 256,159 | `9674dc541093a6e50cb5ef2c69f801dbc249d4b352db2997a81ba940dde21161` |
| `run/states/2026-04-24T18.jsonl.gz` | 250,860 | `1221bfc7b2634a280094a5d565f16c2e685a872bc2989244586c2aceb49197c9` |
| `run/states/2026-04-24T19.jsonl.gz` | 259,751 | `9afd59511dcdf1f5c3ebf077c9a6bbbb0e25c97d28c29e1845dd3aab7a30620a` |
| `run/states/2026-04-28T14.jsonl.gz` | 88,989 | `2b4780cc1104d234edf0e6f5543d9bbb653e5ac017608a6ea3ab7cfc4f4beb0b` |
| `run/states/2026-04-28T15.jsonl.gz` | 76,273 | `9880e37899df3e80765b20b0dd9c897586be5f37acd3b69e5bb95a11ac83f551` |
| `run/states/2026-04-28T16.jsonl.gz` | 73,856 | `c1a5395b25997b05c92edbae6372fa8eafe9b57ae2cc25025f1f9f519beccb96` |
| `run/states/2026-04-28T17.jsonl.gz` | 73,287 | `b9106fe0d47bff3060716bc0e551aea2a0fa8ea988af72e135739e7c4de55df3` |
| `run/states/2026-04-28T18.jsonl.gz` | 71,238 | `57f361d7e46febc3e3c97f5fbdce544b95380e199967792d5a3d74ba2ea138ac` |
| `run/states/2026-04-28T19.jsonl.gz` | 67,960 | `42c7b9b53218f2316055178a7c17b330cbbd12ae82b0f2ffad2cacc69a845f6c` |
| `run/states/2026-04-30T14.jsonl.gz` | 92,731 | `fb76594e70baa8043f75e5a5f17f44dca9567b78af590a9bbd21df5bea648d17` |
| `run/states/2026-04-30T15.jsonl.gz` | 87,305 | `be3525d0a179756ae18c493507bb263df27e7c8953d65b79d57bb8801f45b051` |
| `run/states/2026-04-30T16.jsonl.gz` | 87,585 | `0de6a61bb18d161c644fc7eb9643b41d8badca585d58d289c686305c01d7d08e` |
| `run/states/2026-04-30T17.jsonl.gz` | 80,393 | `796cd9619889e7ad30546d819f1008503255241a8a0792b47311e96dcfee99c7` |
| `run/states/2026-04-30T18.jsonl.gz` | 81,213 | `027b0c83b27f7831a633848eb0dff10bab879e75244d606915df279487dc4544` |
| `run/states/2026-04-30T19.jsonl.gz` | 75,890 | `2529911404f9f1c246432d3a40d3e1aed89ab6f3b6d64fbf99139b8e5f207c69` |
| `run/states/2026-05-04T14.jsonl.gz` | 99,417 | `3f75d0f7ac0a795454fca3ad4d923567abb9214f228a74a5492f47d4876c2233` |
| `run/states/2026-05-04T15.jsonl.gz` | 98,148 | `c1a5e7e0b0b3ab2809143642665ec71a9be768b62e8b296ced29c5c89e8c31e3` |
| `run/states/2026-05-04T16.jsonl.gz` | 91,767 | `c2b64c55d36fa278469fa9c976034786923f584e492ad1b25203badf8f5be896` |
| `run/states/2026-05-04T17.jsonl.gz` | 84,654 | `d42bb450094f33f5a6f0c4d02e4c64bc536bce1f181d7416550f9e4300f185c7` |
| `run/states/2026-05-04T18.jsonl.gz` | 88,993 | `5f1700cfce96fbb8caeb511f0c3ee2804ed5f46324d2a1cfccacac4aba139725` |
| `run/states/2026-05-04T19.jsonl.gz` | 87,417 | `b98d45320a35255db8b781e72a5c2c112357fc0d13b56f9f6b6845e08d59aabc` |
| `run/states/2026-05-06T14.jsonl.gz` | 98,234 | `417cba315960ebc6898bdfef8d7205dff06d2a6ab6b7f3e2346218779bf78055` |
| `stage/research/tz56-k0-favourite.py` | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/research/tz78-gf0-gas-follow.py` | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `stage/research/tz88-te0-truev.py` | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` |
| `stage/research/tz90a-se0-stocks.py` | 79,130 | `916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031` |
| `state.json` | 254 | `95e8a7f581a700af2aeea4f7a4ec744f0f990761ee014e4d2a154bc9a77f1f97` |

**Reclaim (TZ §9)**

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Fri Dec 25 11:02:54 PM UTC 2026
[2026-12-25T23:02:54Z] reclaim: 6255 report tokens; forensic store holds 4322 files; the Release tz-90a-se0-inputs proved 0 assets
[2026-12-25T23:02:54Z] reclaim: /root/tz90a-work/wt skipped: no file but its HEAD's, and HEAD 76b0e0c5ebec6d72480203b56a087bb4f5bb9dae is its upstream's
[2026-12-25T23:02:54Z] R copied d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2 /root/btc-forensics/tz90a-work--closes.jsonl.gz
[2026-12-25T23:02:58Z] R copied 58bd4cbc892775de6e50afdfd9a4ffbf17242a8e8e7ed3da285c959195f18a8f /root/btc-forensics/tz90a-work--hour.parquet
[2026-12-25T23:02:58Z] R copied b5c400691dc4a5be8f65c3c462001452fc54f98ef803a95c1131e252697fd08c /root/btc-forensics/tz90a-work--read-ledger.jsonl
[2026-12-25T23:02:58Z] R copied 95e8a7f581a700af2aeea4f7a4ec744f0f990761ee014e4d2a154bc9a77f1f97 /root/btc-forensics/tz90a-work--state.json
[2026-12-25T23:02:58Z] R copied e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 /root/btc-forensics/tz90a-work--lib--duckdb--py.typed
[2026-12-25T23:02:58Z] R copied 14ddf376b066b0bc1f1e5d60f37a8013cc056902f40a4a8f8ca913f0b24e9bc6 /root/btc-forensics/tz90a-work--logs--00-ready.log
[2026-12-25T23:02:58Z] R copied 79b9a9e4407ef86530aed97c3cd02f3929606861264a10abd34992541ec5c853 /root/btc-forensics/tz90a-work--logs--01-library.log
[2026-12-25T23:02:58Z] R copied 750d2a6a815450404f74b9c7abc049eb974134ef7db7cbc3d185520ccdbb89b2 /root/btc-forensics/tz90a-work--logs--01-selftest.log
[2026-12-25T23:02:58Z] R copied 5610512e643b7b2a464843dbeede6d100420d01a55bc79c4b1c4a7a1fa040608 /root/btc-forensics/tz90a-work--logs--01-stage.log
[2026-12-25T23:02:58Z] R copied d473a2c829fa1b77ba046170847979073d2e1b1349fb7c207bae28b54c53d5d3 /root/btc-forensics/tz90a-work--logs--02-fingerprint.log
[2026-12-25T23:02:58Z] R copied b1bc43746906409b5420750d43a8f5126c2b32f1685710e78b961feba71ec788 /root/btc-forensics/tz90a-work--logs--03-host-gate.log
[2026-12-25T23:02:58Z] R copied b7a308c31d1e5fd524920ef5ff4a99ea0adbd7ac0d3b1c4507c1613b7ce2eb03 /root/btc-forensics/tz90a-work--logs--05-number.log
[2026-12-25T23:02:58Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz90a-work--logs--05-refs.log
[2026-12-25T23:02:58Z] R copied cbd2946a9e6d6c57a6645da863b48b9bdf88b0c8e4df438524026a09c03571ab /root/btc-forensics/tz90a-work--logs--31-branch.log
[2026-12-25T23:02:58Z] R copied 180722d229e515e66277c70ba1f6a5aee0a5b520c57543643098ab228164363f /root/btc-forensics/tz90a-work--logs--31-pr.log
[2026-12-25T23:02:58Z] R copied a5c6a8d9bc4dfce02a9e74edec3dc935ca5a759d6dea7faec4f3247cf9870dee /root/btc-forensics/tz90a-work--logs--32-reclaim-scratch.log
[2026-12-25T23:02:58Z] R copied 490106a124ad857d1e34e3139e766ebee81fe6fb6092cdc286ddd87f62357aa6 /root/btc-forensics/tz90a-work--logs--32-scratch.log
[2026-12-25T23:02:58Z] R copied 1a9022e24dcd630f33df887bf303040693f11c94f6d5a6f723a252879c229bfd /root/btc-forensics/tz90a-work--logs--33-run.log
[2026-12-25T23:02:58Z] R copied b77a9f501e279e60360a7de9baf7ae8c9d69557ff1a64a73df88835a4669d74d /root/btc-forensics/tz90a-work--logs--35-host.log
[2026-12-25T23:02:58Z] R copied 43a3912747e3d1d53a34c6d052427def6d34660b4de312b40aab50b252976311 /root/btc-forensics/tz90a-work--logs--35-refs.log
[2026-12-25T23:02:58Z] R copied 91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880 /root/btc-forensics/tz90a-work--rehearsal--census-kalshi.jsonl
[2026-12-25T23:02:58Z] R copied 92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c /root/btc-forensics/tz90a-work--rehearsal--frame-kalshi.jsonl
[2026-12-25T23:02:58Z] R copied c0878d2aee20050ab60e056ca3933910f119940df83257357a7b10a07134d381 /root/btc-forensics/tz90a-work--rehearsal--raw-frame-kalshi.jsonl.gz
[2026-12-25T23:02:58Z] R copied 4db4b24dfb56f4b6ce0af2b63648daed88011271bb349be4818a11dbd2bb1a0c /root/btc-forensics/tz90a-work--rehearsal--raw-frame-kalshi.jsonl.gz.idx
[2026-12-25T23:02:58Z] R copied fe03eed5d1a9cb73b604df84de59c74dc21790a317e2a68a39c7d5764d78d4b2 /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied 4bb3418cba45d3b115b7f34e157090387788f6977358d8e9ff12f0d4d1764621 /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied 8c56f1b1a3be026edb6bbdcabb36641c36e16259b0bd03cd390470f53af7f43c /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 25c7c80d8a5d633949d4b18cdd00033b73dac8f2e2fb664e6ad27aaff5b7aa28 /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied ebe6af544a464dd5641cd399e8839c180cf37c3919c20a74955d998607447ea6 /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied ffae32924e1dbacdc13c5520e1a98725456ef8baf4351139ace4ed5099bfeae6 /root/btc-forensics/tz90a-work--rehearsal--states--2026-04-27T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 84fee28eb4602a07ee71fcc455b1123fa8c97ea674ce75a16f696e07e50cd928 /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied e20eed21313e2c9306c2f43666e8ed103b856b39d3bee60d2e67e37fdcd42e1a /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied 760a879a7b6c7f9de9093444a487b57ff66dc42a061658d6baee1fd5b47f9ea7 /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 36ca8e80c8c8cfee3d908b7f301a37ca5b0e643efeb338db28e22502b5571c37 /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied c94c62224b2b56c586345f3d47a2a48b0e35c4c60d0cb1754ce029499c66983a /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied 510d1c05772d557b58daafaa5b9a929a3ef30a6b1b4ab16f2ae051faed89e8bb /root/btc-forensics/tz90a-work--rehearsal--states--2026-06-05T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e /root/btc-forensics/tz90a-work--run--frame-kalshi.jsonl
[2026-12-25T23:02:58Z] R copied 2ff3896d2c93aebfb62743aeaf5861dfd920886a8df9cd8008d37b9589a8d29a /root/btc-forensics/tz90a-work--run--raw-frame-kalshi.jsonl.gz
[2026-12-25T23:02:58Z] R copied 61d2c50c42faa00e2cb84eeb6025e53e477228e879549ae51e0c92351ef8aa39 /root/btc-forensics/tz90a-work--run--raw-frame-kalshi.jsonl.gz.idx
[2026-12-25T23:02:58Z] R copied 2766ff15ef2449a8c2e7e015f9684104bbf7c687b64298c58ab75ae4c605971c /root/btc-forensics/tz90a-work--run--states--2026-04-14T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied dcb5777afd45e2cc12cddcf331c745c0ecea002ffa9a5679c40a74f9a56b3baa /root/btc-forensics/tz90a-work--run--states--2026-04-14T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied d9dabb8d539a0db34c773e5d69d93349c0fd3baab7b5806a6dff31ca801b52ae /root/btc-forensics/tz90a-work--run--states--2026-04-14T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied c35edd94cb54785c27c024714649dfbb02089db48ca59cdfc12355eb4abcc6a4 /root/btc-forensics/tz90a-work--run--states--2026-04-14T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied daf83409b1edb266a37d7b1b27dd927034c9fc826772a82a0892f107094931ad /root/btc-forensics/tz90a-work--run--states--2026-04-14T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied fcb24b54f7de69b06e536ec5a44809b3deb195d0160a0b2a0135aebfd43fb097 /root/btc-forensics/tz90a-work--run--states--2026-04-14T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied e4a20969d5ac2009bd95c2913ab80249d4c917bbb6adf5d4c3988e503aa02443 /root/btc-forensics/tz90a-work--run--states--2026-04-16T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9332e2a0576db36ee796657fbac46b8fce98808ab1656f9c09c3eb2a1d07e531 /root/btc-forensics/tz90a-work--run--states--2026-04-16T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied 50b3f082c9cdcf0fd86058a2e93b9833e4dc3702ae7b26f93df178484872683e /root/btc-forensics/tz90a-work--run--states--2026-04-16T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 867d483556b13360c4a73d2ea1cc19921bbbc75edda0bce3fa604866938b62ac /root/btc-forensics/tz90a-work--run--states--2026-04-16T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 993cb54d86508e09b26d83aa46633b6654eb9c8d1d59fa425aa7911b4ea37fd9 /root/btc-forensics/tz90a-work--run--states--2026-04-16T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied b868429d982162a447d992a96a5ae95aca3d9fde37973684795e846d231c23d5 /root/btc-forensics/tz90a-work--run--states--2026-04-16T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2f26f54141f71cecf0735d32260d5340054de9f36c17385eea5cbf90e1c17f4b /root/btc-forensics/tz90a-work--run--states--2026-04-20T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied d23302e47e6505dc7552290213342237125aed76d23401bf30a6d1bf8522f196 /root/btc-forensics/tz90a-work--run--states--2026-04-20T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2f37b9725fd4c3a902e2eda41722d80af59695ad9edfafc6b48c657875d167cf /root/btc-forensics/tz90a-work--run--states--2026-04-20T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied f9b8a8a28c59d72bcf5013fe7902b372711cdf25a3f56c7335ffd8966dab1593 /root/btc-forensics/tz90a-work--run--states--2026-04-20T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9c311ec81417467554754839fbc09b0fb780507a598ca01f3926cf5c1f4919a8 /root/btc-forensics/tz90a-work--run--states--2026-04-20T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied b5cba074d36df50b111519e13feb126da61f343c9cd449be30f15cc2838648a7 /root/btc-forensics/tz90a-work--run--states--2026-04-20T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2b9d46f6b2d2da66f583916c8ce1af69ef22342e20e167bedbcf8972d441c634 /root/btc-forensics/tz90a-work--run--states--2026-04-22T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2206899e3f4191bab7a087a2473209105499e7054590c142c2e8d1d40b323d32 /root/btc-forensics/tz90a-work--run--states--2026-04-22T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied faf4d2a28f7b167078631b146c9d20d015e649c9642d5571a2786c50e9b1a93d /root/btc-forensics/tz90a-work--run--states--2026-04-22T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 19c04c639bdaa7ee1698736fa065100aace08c66d407c611fdc30dd2d6bce145 /root/btc-forensics/tz90a-work--run--states--2026-04-22T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9fb223f5a5a55630a9a88094c7010ff37df03288dbc4ac6527984a7046432fb9 /root/btc-forensics/tz90a-work--run--states--2026-04-22T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied 56f5c39142180f477eb92190a58c2dc782ad381cc2868ee089f21ca8d19171b5 /root/btc-forensics/tz90a-work--run--states--2026-04-22T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 0691a3ebe6d0ea0432e3576ea38b1adee53094787a940a0bcf1629686d7cc8c6 /root/btc-forensics/tz90a-work--run--states--2026-04-24T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied cd1813c7fdaab63a99419eece9d76ae571b7d5b82d9e92d97c0bc64de6203764 /root/btc-forensics/tz90a-work--run--states--2026-04-24T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied a4a2b968f1987e2de42c9b4dd1335c1837f485049345631a97f1fa7b6d8c8ea3 /root/btc-forensics/tz90a-work--run--states--2026-04-24T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9674dc541093a6e50cb5ef2c69f801dbc249d4b352db2997a81ba940dde21161 /root/btc-forensics/tz90a-work--run--states--2026-04-24T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 1221bfc7b2634a280094a5d565f16c2e685a872bc2989244586c2aceb49197c9 /root/btc-forensics/tz90a-work--run--states--2026-04-24T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9afd59511dcdf1f5c3ebf077c9a6bbbb0e25c97d28c29e1845dd3aab7a30620a /root/btc-forensics/tz90a-work--run--states--2026-04-24T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2b4780cc1104d234edf0e6f5543d9bbb653e5ac017608a6ea3ab7cfc4f4beb0b /root/btc-forensics/tz90a-work--run--states--2026-04-28T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied 9880e37899df3e80765b20b0dd9c897586be5f37acd3b69e5bb95a11ac83f551 /root/btc-forensics/tz90a-work--run--states--2026-04-28T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied c1a5395b25997b05c92edbae6372fa8eafe9b57ae2cc25025f1f9f519beccb96 /root/btc-forensics/tz90a-work--run--states--2026-04-28T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied b9106fe0d47bff3060716bc0e551aea2a0fa8ea988af72e135739e7c4de55df3 /root/btc-forensics/tz90a-work--run--states--2026-04-28T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 57f361d7e46febc3e3c97f5fbdce544b95380e199967792d5a3d74ba2ea138ac /root/btc-forensics/tz90a-work--run--states--2026-04-28T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied 42c7b9b53218f2316055178a7c17b330cbbd12ae82b0f2ffad2cacc69a845f6c /root/btc-forensics/tz90a-work--run--states--2026-04-28T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied fb76594e70baa8043f75e5a5f17f44dca9567b78af590a9bbd21df5bea648d17 /root/btc-forensics/tz90a-work--run--states--2026-04-30T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied be3525d0a179756ae18c493507bb263df27e7c8953d65b79d57bb8801f45b051 /root/btc-forensics/tz90a-work--run--states--2026-04-30T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied 0de6a61bb18d161c644fc7eb9643b41d8badca585d58d289c686305c01d7d08e /root/btc-forensics/tz90a-work--run--states--2026-04-30T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied 796cd9619889e7ad30546d819f1008503255241a8a0792b47311e96dcfee99c7 /root/btc-forensics/tz90a-work--run--states--2026-04-30T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 027b0c83b27f7831a633848eb0dff10bab879e75244d606915df279487dc4544 /root/btc-forensics/tz90a-work--run--states--2026-04-30T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied 2529911404f9f1c246432d3a40d3e1aed89ab6f3b6d64fbf99139b8e5f207c69 /root/btc-forensics/tz90a-work--run--states--2026-04-30T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 3f75d0f7ac0a795454fca3ad4d923567abb9214f228a74a5492f47d4876c2233 /root/btc-forensics/tz90a-work--run--states--2026-05-04T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied c1a5e7e0b0b3ab2809143642665ec71a9be768b62e8b296ced29c5c89e8c31e3 /root/btc-forensics/tz90a-work--run--states--2026-05-04T15.jsonl.gz
[2026-12-25T23:02:58Z] R copied c2b64c55d36fa278469fa9c976034786923f584e492ad1b25203badf8f5be896 /root/btc-forensics/tz90a-work--run--states--2026-05-04T16.jsonl.gz
[2026-12-25T23:02:58Z] R copied d42bb450094f33f5a6f0c4d02e4c64bc536bce1f181d7416550f9e4300f185c7 /root/btc-forensics/tz90a-work--run--states--2026-05-04T17.jsonl.gz
[2026-12-25T23:02:58Z] R copied 5f1700cfce96fbb8caeb511f0c3ee2804ed5f46324d2a1cfccacac4aba139725 /root/btc-forensics/tz90a-work--run--states--2026-05-04T18.jsonl.gz
[2026-12-25T23:02:58Z] R copied b98d45320a35255db8b781e72a5c2c112357fc0d13b56f9f6b6845e08d59aabc /root/btc-forensics/tz90a-work--run--states--2026-05-04T19.jsonl.gz
[2026-12-25T23:02:58Z] R copied 417cba315960ebc6898bdfef8d7205dff06d2a6ab6b7f3e2346218779bf78055 /root/btc-forensics/tz90a-work--run--states--2026-05-06T14.jsonl.gz
[2026-12-25T23:02:58Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz90a-work--stage--research--tz56-k0-favourite.py
[2026-12-25T23:02:58Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz90a-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-25T23:02:58Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz90a-work--stage--research--tz88-te0-truev.py
[2026-12-25T23:02:58Z] R copied 916598c4b478e59dd81d8e31aa54560d2255de534c73dedf20e63a8e9b733031 /root/btc-forensics/tz90a-work--stage--research--tz90a-se0-stocks.py
[2026-12-25T23:02:58Z] RECLAIM PASS: 159 files considered, 92 named by a report, 0 kept by name, 92 copied, 0 already held, 0 left to the Release tz-90a-se0-inputs that holds them; forensic store 4322 -> 4414 files
[2026-12-25T23:02:58Z] PEAK 39419904 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Fri Dec 25 11:03:05 PM UTC 2026
tz90a-work exit=1
/root/btc-5m-twap       10313df [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
