# TZ-90 report — SE0's gate: BLOCKED in `census` — DuckDB, under the instrument's own limit of `40MB`, ran out of memory on the 14th of the set's 138 hours; no purchase of the set was computed and there is no reading

**For the Boss:**

1. There is no reading: the run stopped while it was reading the set's books, so none of §1.6's four decisions follows from it.
2. The set's purchases, how many won, their money and the dates above zero: not computed.
3. Your next action: forward this report to the Architect. Pull request #89 stays unmerged until the Architect's verdict.

**Status: BLOCKED.** Executed on the capture host on 2026-12-25: `ready=1` at 20:01:56 UTC, B-RUN from 20:06:19, stopped at 20:16:12. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in the chat, because the session's standing instruction keeps model identifiers out of the repository.

## 0. Fingerprint

**Map revision read:** `2026-12-25-c`. **Anchors read from map §0, each the TZ header's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`; `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6`. Primary checkout at `main` `c821c08`. `logs/02-fingerprint.log`:

```
[2026-12-25T20:05:31Z] FINGERPRINT PASS: revision 2026-12-25-c; anchors 6 of 6, 4 re-derived; 125 rows, frozen 122 of 122 equal
[2026-12-25T20:05:31Z] PEAK 41836544 bytes; refused by the hooks 0; exit 0
```

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,447 | 719,412 | `d331f903a86b1852c96a5f6d4ccefc9ec0ee1e7d6881005dff5d0ed6786b3800` | reported |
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

**`census` ended on an uncaught `_duckdb.OutOfMemoryException` in `states_of`, reading the hour after `2026-04-20T14`, the 14th of 138.** The limit it met is the one the instrument sets itself, `"memory_limit": "40MB"` in `database()`, and not the host's memory: `census` had read `MemAvailable 321982464` at its start against the floor `157499106`, and its `PEAK` was `111091712`. By `SET` and `HOURS` the hour is `2026-04-20T15`; its download is left at `/root/tz90-work/hour.parquet`, and it is `36,480,662` bytes where the 13 hours read before it were `338,061,616` to `424,702,567`. `grab` returned it, so its length was the one the archive's reply declared.

**Why it was not run again.** `B-RUN END exit=1` stands in the log, and no `ASSERT` line does. §1.8 lets the block run again after an `ASSERT` that names `MemAvailable`, the bytes free, `no reply in` or `not whole in`, or where the process ended without its `END` line; this is neither, and no row of §1.8 names it. By contract §9 it is BLOCKED. Whether the same hour fails again was not tried, and why the file is a tenth of its neighbours was not looked into: no request was made for it and the file was not opened (§2 items 4 and 5; map §7 items 77 and 118). Nothing of the instrument was changed.

The log's end, from the exception on:

```
[2026-12-25T20:16:12Z] PEAK 111091712 bytes; refused by the hooks 0; exit 1
Traceback (most recent call last):
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 1219, in <module>
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 1209, in main
    table[mode](*rest)
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 764, in mode_census
    sm = hours_and_census(SET, g.RUN, fpath, "the set's")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 720, in hours_and_census
    n = gather(days, by_day_of(fpath, days), root)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 367, in gather
    lines = [] if got is None else states_of(con, TMP, rows_by_day[d], d)
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/tz90-work/wt/research/tz90-se0-stocks.py", line 348, in states_of
    return [list(x) for x in con.execute(HOUR_SQL, [path, d // 60, STAND_MS]).fetchall()]
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_duckdb.OutOfMemoryException: Out of Memory Error: failed to allocate data of size 2.0 MiB (37.1 MiB/38.1 MiB used)

Possible solutions:
* Reducing the number of threads (SET threads=X)
* Disabling insertion-order preservation (SET preserve_insertion_order=false)
* Increasing the memory limit (SET memory_limit='...GB')

See also https://duckdb.org/docs/current/guides/performance/how_to_tune_workloads
B-RUN END exit=1 at census
```

## Evidence

**What of the set was read, for the Architect's account of read books:** Gamma's listing of the 23 dates, results among it, in `run/`; and the books' states of 13 hours, the six of 2026-04-14, the six of 2026-04-16 and `2026-04-20T14`, in `run/states/`. **No price, state or result of a market of the set was printed, and no result was set beside a price:** `census` stopped before it computed a purchase, and `score` did not run.

**The gates before it, each PASS:** `ready=1`; the stage's four lines; `LIBRARY PASS`; `SELFTEST PASS: 32 checks`, `exit 0`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory on the first read; `NUMBER PASS - 2 of 2`, no ref; the instrument on `origin` before B-RUN; `G-REHEARSAL PASS: 5 of 5`; `G-FRAME PASS: 1590 markets over 23 dates`. **Not reached:** G-CENSUS, DETERMINISM, the reading, G-UPLOAD, G-DOWNLOAD and G-TAG. No Release and no tag was made. `census` projected `3520 s` for the 138 hours, under its `14,400`.

**`logs/33-run.log` up to the exception, whole:**

```
== rehearse 2026-12-25T20:06:19Z
[2026-12-25T20:06:19Z] read ledger: {"at": "2026-12-25T20:06:19Z", "at_ns": 1798229179364901837, "file_sha256": "1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8", "head": "93f167153d750b5775fefb2dd1c3195068409a72", "mode": "rehearse"}
[2026-12-25T20:06:19Z] MemAvailable 279425024 bytes, floor 157499106; free 8004653056 bytes, gate 5661691000
[2026-12-25T20:06:22Z] wrote /root/tz90-work/rehearsal/frame-kalshi.jsonl 18014 bytes sha256 d307fdf3231e170cb1da98c361b6b28d2043a61ac0d497e165be0a25c4ae9699
[2026-12-25T20:06:22Z] rehearsal frame: 48 markets; left out {}; 30 requests, 0 replayed; retries {}
[2026-12-25T20:06:22Z] rehearsal frame: markets by date {"04-27": 48}
[2026-12-25T20:07:29Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T20:07:59Z] hour 2026-04-27T14: 444859377 bytes in 29.3 s, 5418 states read in 0.9 s; 1 of 6
[2026-12-25T20:08:27Z] hour 2026-04-27T15: 444135255 bytes in 27.4 s, 5254 states read in 0.7 s; 2 of 6
[2026-12-25T20:08:57Z] hour 2026-04-27T16: 417058584 bytes in 29.2 s, 5230 states read in 0.6 s; 3 of 6
[2026-12-25T20:09:29Z] hour 2026-04-27T17: 450207881 bytes in 31.4 s, 5086 states read in 0.6 s; 4 of 6
[2026-12-25T20:09:59Z] hour 2026-04-27T18: 405657544 bytes in 29.9 s, 5044 states read in 0.6 s; 5 of 6
[2026-12-25T20:10:27Z] hour 2026-04-27T19: 395700639 bytes in 27.5 s, 5364 states read in 0.6 s; 6 of 6
[2026-12-25T20:10:27Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T20:10:27Z] wrote /root/tz90-work/rehearsal/census-kalshi.jsonl 15066 bytes sha256 160cae10ed03d8c8e105e25cb41c0c7ee00932733cb538876abe903eb7f14dab
[2026-12-25T20:10:27Z] rehearsal census: 48 markets, 2 of them without a chance; 6 of the archive's hours, 6 new; 31358 states, 29284 looks, 18 purchases
[2026-12-25T20:10:27Z] rehearsal census: 2026-04-27, label-free: {"files": 6, "lag_s": 3, "markets": 48, "purchases": 18, "sides": 96}
[2026-12-25T20:10:27Z] G-REHEARSAL markets   48, the Architect's 48: equal
[2026-12-25T20:10:27Z] G-REHEARSAL states    31358, the Architect's 31358: equal
[2026-12-25T20:10:27Z] G-REHEARSAL purchases 18, the Architect's 18: equal
[2026-12-25T20:10:27Z] G-REHEARSAL won       17, the Architect's 17: equal
[2026-12-25T20:10:27Z] G-REHEARSAL money     8420553/2500000, the Architect's 8420553/2500000: equal
[2026-12-25T20:10:27Z] G-REHEARSAL PASS: 5 of 5 figures equal
[2026-12-25T20:10:27Z] PEAK 113610752 bytes; refused by the hooks 0; exit 0
== frame 2026-12-25T20:10:28Z
[2026-12-25T20:10:28Z] read ledger: {"at": "2026-12-25T20:10:28Z", "at_ns": 1798229428343515880, "file_sha256": "1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8", "head": "93f167153d750b5775fefb2dd1c3195068409a72", "mode": "frame"}
[2026-12-25T20:10:28Z] MemAvailable 319721472 bytes, floor 157499106; free 8003022848 bytes, gate 5661691000
[2026-12-25T20:10:34Z] wrote /root/tz90-work/run/frame-kalshi.jsonl 592510 bytes sha256 d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e
[2026-12-25T20:10:34Z] the set's frame: 1590 markets; left out {'another date': 1604}; 51 requests, 0 replayed; retries {}
[2026-12-25T20:10:34Z] the set's frame: markets by date {"04-14": 48, "04-16": 48, "04-20": 48, "04-22": 48, "04-24": 165, "04-28": 48, "04-30": 48, "05-04": 48, "05-06": 48, "05-08": 165, "05-12": 48, "05-14": 48, "05-18": 48, "05-20": 48, "05-22": 165, "05-26": 48, "05-28": 48, "06-02": 49, "06-04": 49, "06-08": 49, "06-10": 48, "06-12": 179, "06-16": 49}
[2026-12-25T20:10:34Z] G-FRAME PASS: 1590 markets over 23 dates
[2026-12-25T20:10:34Z] PEAK 40730624 bytes; refused by the hooks 0; exit 0
== census 2026-12-25T20:10:34Z
[2026-12-25T20:10:34Z] read ledger: {"at": "2026-12-25T20:10:34Z", "at_ns": 1798229434373479120, "file_sha256": "1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8", "head": "93f167153d750b5775fefb2dd1c3195068409a72", "mode": "census"}
[2026-12-25T20:10:34Z] MemAvailable 321982464 bytes, floor 157499106; free 8001044480 bytes, gate 5661691000
[2026-12-25T20:10:34Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-25T20:11:00Z] hour 2026-04-14T14: 378713971 bytes in 25.1 s, 5368 states read in 0.8 s; 1 of 138
[2026-12-25T20:11:24Z] hour 2026-04-14T15: 358362680 bytes in 23.6 s, 5062 states read in 0.5 s; 2 of 138
[2026-12-25T20:11:47Z] hour 2026-04-14T16: 349449563 bytes in 22.8 s, 4272 states read in 0.5 s; 3 of 138
[2026-12-25T20:12:08Z] hour 2026-04-14T17: 345601834 bytes in 20.7 s, 3686 states read in 0.5 s; 4 of 138
[2026-12-25T20:12:33Z] hour 2026-04-14T18: 338061616 bytes in 24.1 s, 3678 states read in 0.5 s; 5 of 138
[2026-12-25T20:12:58Z] hour 2026-04-14T19: 354791516 bytes in 24.1 s, 4534 states read in 0.5 s; 6 of 138
[2026-12-25T20:13:23Z] hour 2026-04-16T14: 388850420 bytes in 25.2 s, 4710 states read in 0.5 s; 7 of 138
[2026-12-25T20:13:50Z] hour 2026-04-16T15: 361143148 bytes in 26.6 s, 4484 states read in 0.6 s; 8 of 138
[2026-12-25T20:14:16Z] hour 2026-04-16T16: 386776541 bytes in 25.0 s, 4508 states read in 0.6 s; 9 of 138
[2026-12-25T20:14:46Z] hour 2026-04-16T17: 399957114 bytes in 29.8 s, 4232 states read in 0.6 s; 10 of 138
[2026-12-25T20:15:13Z] hour 2026-04-16T18: 385378336 bytes in 25.9 s, 4182 states read in 0.5 s; 11 of 138
[2026-12-25T20:15:40Z] hour 2026-04-16T19: 414139813 bytes in 26.6 s, 4896 states read in 0.6 s; 12 of 138
[2026-12-25T20:15:40Z] census: 3520 s projected for 138 hours
[2026-12-25T20:16:08Z] hour 2026-04-20T14: 424702567 bytes in 27.8 s, 5160 states read in 0.5 s; 13 of 138
[2026-12-25T20:16:12Z] PEAK 111091712 bytes; refused by the hooks 0; exit 1
```

**The gates of §0,** `logs/00-ready.log`, `01-stage.log`, `01-library.log`, the last two lines of `01-selftest.log`, `03-host-gate.log`, `05-number.log` and `05-refs.log`:

```
ready=1 ; map ['2026-12-25-c']; pull request 88 merged True; 8110751744 bytes free on /var/lib, 5661691000 needed; MemAvailable 228352000, 157499106 needed; 2026-12-25T20:02:06Z
/root/tz90-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz90-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz90-work/stage/research/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
/root/tz90-work/stage/research/tz90-se0-stocks.py 1222 71603 1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8
[2026-12-25T20:05:12Z] LIBRARY PASS: DuckDB 2.0.1, sha256 39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647
[2026-12-25T20:05:12Z] PEAK 74874880 bytes; refused by the hooks 0; exit 0
[2026-12-25T20:05:22Z] SELFTEST PASS: 32 checks
[2026-12-25T20:05:22Z] PEAK 105476096 bytes; refused by the hooks 0; exit 0
Fri Dec 25 08:05:31 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     229676 kB
SwapTotal:       3174396 kB
SwapFree:        2751996 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8040091648
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4273
1
/root/btc-5m-twap       c821c08 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/76321735-4daf-5544-b9d2-6009dcb6874c/scratchpad
total 32
drwx------  6 root root  4096 Dec 25 19:59 .
drwx------ 57 root root 12288 Dec 25 19:59 ..
drwx------  5 root root  4096 Dec 25 15:08 2b244e11-ed82-52af-bd18-b68822a73210
drwx------  3 root root  4096 Dec 25 19:59 32866568-b998-4878-857a-68e4c1d7da86
drwx------  5 root root  4096 Dec 25 20:01 76321735-4daf-5544-b9d2-6009dcb6874c
drwx------  3 root root  4096 Dec 25 07:28 955bd5c7-2a07-48e2-b0d9-4b35131d5d08
[2026-12-25T20:05:31Z] origin/main c821c08fa78c213193858d2f8c8ec6b8e7ab43ed: 208 paths under CryptoTZ/ and CryptoReports/; of the number TZ-90-: ['CryptoTZ/TZ-90-se0-stocks-past.md'] and []
[2026-12-25T20:05:31Z] NUMBER PASS - 2 of 2
[2026-12-25T20:05:31Z] PEAK 38473728 bytes; refused by the hooks 0; exit 0
refs exit=0
```

**The branch** `tz-90-se0-stocks-past`, commit `93f167153d750b5775fefb2dd1c3195068409a72`, one new file, byte for byte Appendix A; **the pull request** #89, open, not merged. The commit carries a second `-m`, Claude Code's `Co-Authored-By` line, and the pull request's body was set through `gh api` after `--fill`; the subject, the title and the file are the TZ's. The deciding lines of `logs/31-branch.log`, then `logs/31-pr.log`:

```
1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8  research/tz90-se0-stocks.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  research/tz88-te0-truev.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1222	0	research/tz90-se0-stocks.py
push exit=0
93f167153d750b5775fefb2dd1c3195068409a72	refs/heads/tz-90-se0-stocks-past
93f167153d750b5775fefb2dd1c3195068409a72
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/89
pr exit=0
```

**The §4.2 separation self-check,** read before this report's commit:

```
$ git rev-list origin/main | grep -c 93f167153d750b5775fefb2dd1c3195068409a72
0
$ git diff --name-only origin/main origin/tz-90-se0-stocks-past
research/tz90-se0-stocks.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`. Before the block the Executor listed the names in the two earlier directories, checked that no process held one open, and copied three report scripts of theirs to this session's scratchpad:

```
[2026-12-25T20:05:57Z] running 3430730 started 2026-12-25T19:59:25Z claude
[2026-12-25T20:05:57Z] running 3430742 started 2026-12-25T19:59:27Z claude
[2026-12-25T20:05:57Z] running 3430751 started 2026-12-25T19:59:27Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T20:05:57Z] running 3430777 started 2026-12-25T19:59:29Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T20:05:57Z] 2b244e11-ed82-52af-bd18-b68822a73210 born 2026-12-25T07:28:05Z: earlier
[2026-12-25T20:05:57Z] 32866568-b998-4878-857a-68e4c1d7da86 born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-25T20:05:57Z] 955bd5c7-2a07-48e2-b0d9-4b35131d5d08 born 2026-12-25T07:28:05Z: earlier
[2026-12-25T20:05:57Z] PEAK 38502400 bytes; refused by the hooks 0; exit 0
Fri Dec 25 08:06:18 PM UTC 2026
earlier: 2
[2026-12-25T20:06:19Z] reclaim: 6114 report tokens; forensic store holds 4273 files; the Release tz-90-se0-inputs proved 0 assets
[2026-12-25T20:06:19Z] R copied 0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b /root/btc-forensics/2b244e11-ed82-52af-bd18-b68822a73210--scratchpad--36-print.log
[2026-12-25T20:06:19Z] RECLAIM PASS: 34 files considered, 1 named by a report, 0 kept by name, 1 copied, 0 already held, 0 left to the Release tz-90-se0-inputs that holds them; forensic store 4273 -> 4274 files
[2026-12-25T20:06:19Z] PEAK 39301120 bytes; refused by the hooks 0; exit 0
2b244e11-ed82-52af-bd18-b68822a73210 exit=1
955bd5c7-2a07-48e2-b0d9-4b35131d5d08 exit=1
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Fri Dec 25 08:16:31 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     244756 kB
SwapTotal:       3174396 kB
SwapFree:        2705084 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7963021312
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4274
1
/root/btc-5m-twap       c821c08 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz90-work/wt      93f1671 [tz-90-se0-stocks-past]
93f167153d750b5775fefb2dd1c3195068409a72	refs/heads/tz-90-se0-stocks-past
```

**The files, by SHA-256,** under `/root/tz90-work/`, copied to `/root/btc-forensics/` by §9 as `tz90-work--<path with / as -->`; the file of the hour that failed is among them. **`run/` and `hour.parquet` hold quotes of the set, and `run/`'s frame its results, unread.**

| file | bytes | SHA-256 |
|---|---|---|
| `hour.parquet` | 36,480,662 | `785fbac60fce20a7d48dd7313cae260be906ffda8d427d4387d96b4a3f24c7a9` |
| `closes.jsonl.gz` | 530,196 | `d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2` |
| `state.json` | 254 | `32c192a46935aa183f0fd717cbe3d51ed526d6e51d565c7d4dfe6e0426460baa` |
| `read-ledger.jsonl` | 643 | `96f992bc966783485814bfcb4a72d0da7b2e8a24509180da91a0cc41190d7fd9` |
| `run/frame-kalshi.jsonl` | 592,510 | `d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e` |
| `run/raw-frame-kalshi.jsonl.gz` | 1,358,219 | `7af323a73b1401990451f8944014bd18d3df0877bb6b6a16eff15c0eba3b9746` |
| `run/states/2026-04-14T14.jsonl.gz` | 81,549 | `e06f7b381d7fb1ad5345ba20d706b4e5841c57d582576b345bd5922cca892436` |
| `run/states/2026-04-14T15.jsonl.gz` | 72,816 | `ef0f9ed431d24ecdde68bc329c17388784813ee355840b020220973a6274f6e0` |
| `run/states/2026-04-14T16.jsonl.gz` | 60,178 | `7aa6b10f9230073e36fd558cf80d3adaa12e26acaf5918362137afac9386c94f` |
| `run/states/2026-04-14T17.jsonl.gz` | 50,030 | `9cd61e509d78e521c72f02cf27aff4dadcaa8c421f7e9275454b991c6e7a22b3` |
| `run/states/2026-04-14T18.jsonl.gz` | 50,432 | `db5a3f35a0e0d2f5e034fb2fe8bda7a8457a6a239dd393c45b1f6a9bc2b9dceb` |
| `run/states/2026-04-14T19.jsonl.gz` | 57,543 | `e67704fb7e12e74f87e653f9ccf7cb1e271d3fc576b3d274efde676a0bf90277` |
| `run/states/2026-04-16T14.jsonl.gz` | 82,147 | `28eacc75aa04359361b4125c4d2da38398d2c6982bfe8f10f872320c238e833a` |
| `run/states/2026-04-16T15.jsonl.gz` | 74,250 | `acfe823bef16201b34a3617245c1b91f347885a8d3c2a5762ede9f91d1cf05f2` |
| `run/states/2026-04-16T16.jsonl.gz` | 70,970 | `ba80d6dd6c9d406c831a2cd14a9b2153fb3db8f40572998c6b3f611bcd90affd` |
| `run/states/2026-04-16T17.jsonl.gz` | 68,210 | `d1365f485470db81e2b80963c286fca660777cd6eb3494aae0e7cee3863ad48b` |
| `run/states/2026-04-16T18.jsonl.gz` | 65,571 | `96198ea5c7ffe08e9a4ee3e5e7b3ebc6ad62bf11d8286c687aa3b402a046e54c` |
| `run/states/2026-04-16T19.jsonl.gz` | 71,369 | `a10eb2fe61c5fae31c19c22ae0e7ce70f5f39a077a83acd4d6a313501742dee1` |
| `run/states/2026-04-20T14.jsonl.gz` | 90,056 | `a99b3d050c56dc44ddeabaa1b5b94afbc97b81a7181f3d9301e2e669e0228bbb` |
| `rehearsal/census-kalshi.jsonl` | 15,066 | `160cae10ed03d8c8e105e25cb41c0c7ee00932733cb538876abe903eb7f14dab` |
| `rehearsal/frame-kalshi.jsonl` | 18,014 | `d307fdf3231e170cb1da98c361b6b28d2043a61ac0d497e165be0a25c4ae9699` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 74,524 | `7f2a7b2ad0c177b2c83b6c16b48d12b76b48b4267e323737ca045cdd3216e0f2` |
| `rehearsal/states/2026-04-27T14.jsonl.gz` | 96,002 | `063f009cdceaf2ad0ead3559054167a782466ba1f8d6367b9a75986cf6739baa` |
| `rehearsal/states/2026-04-27T15.jsonl.gz` | 88,279 | `2356922e4dc4d19d9c7c902f505f2b77a68a99fa0e8d80f6de84d7bcc555f180` |
| `rehearsal/states/2026-04-27T16.jsonl.gz` | 85,271 | `85ec8e260cf6dc9aec3c0f4eb6be5e6c846d730fac2f91b32e98c8a904961247` |
| `rehearsal/states/2026-04-27T17.jsonl.gz` | 79,516 | `33e2d0a7fe2a4e78c8a72d2ce0811145a8937a8f5668b59ae8adcfa6dd58413f` |
| `rehearsal/states/2026-04-27T18.jsonl.gz` | 77,891 | `7c9c89e2dcc0c7f5a8c7511b46d6200e465e065dbad87b1c350b8bf13dd992a2` |
| `rehearsal/states/2026-04-27T19.jsonl.gz` | 80,306 | `8b9598b93fab1f3aec25fa3b3cda142fcba576a7d21848d0e430881c9ad5de3a` |
| `logs/00-ready.log` | 178 | `1bb3fb792fe0710e770a5a81e2f2afbca68d321ca35b12bab6070fecc79536b4` |
| `logs/01-library.log` | 198 | `20d6f9f29052e57133576da848fb22fcc559b5b74b493d991de9e79559ca03b2` |
| `logs/01-selftest.log` | 24,609 | `9ad092123681343a6c9d4e30d5c2859ecb1a466761f1aa5a88285c90ced3c8e9` |
| `logs/01-stage.log` | 510 | `b293ba1d4565a69bc14cf297b01f87376922f45b8c6f56ed502cf16eb64a5946` |
| `logs/02-fingerprint.log` | 22,623 | `2ed403ebaf7e79a6b087f9fa642accc60f07ad50039c60bc6ebb09d20d92a392` |
| `logs/03-host-gate.log` | 907 | `c697f4c43f5f6b8d8aa4eaf6675caa33386fe6a62a5a7c479518a2c26b7a39e2` |
| `logs/05-number.log` | 309 | `b908b743f882fd8ae392dd5a9a6926eedc6f241b997de8e64d8c1c22b2ec2d44` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,817 | `4f6051988bcc90039d260304840e873c67180fb6d587edf1d71b8109377ee23e` |
| `logs/31-pr.log` | 66 | `bf90a596528c378ceb936eee1fe32f30927231c729c37f9ffb3cd5fedf648954` |
| `logs/32-reclaim-scratch.log` | 727 | `b97451965110cd21feaf3806856aa14434278ff28af1104a444f89345963a2fe` |
| `logs/32-scratch.log` | 815 | `45d51dd1fa786e11671d2cd8975231bf118ce72ea59f118139ec4d61cb00a53b` |
| `logs/33-run.log` | 7,496 | `c898afecdeb83651b706efd69d37e9a99b5467d0740ac168a0eefe2bfc2d4285` |
| `logs/35-host.log` | 463 | `f4416cb1b061b759597c753b6214e83eef042c51454e36c022e2d235d44e97d3` |
| `logs/35-refs.log` | 74 | `40b4dd5671ccf981488acebe331f50d4c51b141b5caf782ba1bb5a0e962c55fc` |

**Reclaim (TZ §9)**

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Fri Dec 25 08:17:16 PM UTC 2026
[2026-12-25T20:17:16Z] reclaim: 6164 report tokens; forensic store holds 4274 files; the Release tz-90-se0-inputs proved 0 assets
[2026-12-25T20:17:16Z] reclaim: /root/tz90-work/wt skipped: no file but its HEAD's, and HEAD 93f167153d750b5775fefb2dd1c3195068409a72 is its upstream's
[2026-12-25T20:17:16Z] R copied d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2 /root/btc-forensics/tz90-work--closes.jsonl.gz
[2026-12-25T20:17:16Z] R copied 785fbac60fce20a7d48dd7313cae260be906ffda8d427d4387d96b4a3f24c7a9 /root/btc-forensics/tz90-work--hour.parquet
[2026-12-25T20:17:16Z] R copied 96f992bc966783485814bfcb4a72d0da7b2e8a24509180da91a0cc41190d7fd9 /root/btc-forensics/tz90-work--read-ledger.jsonl
[2026-12-25T20:17:16Z] R copied 32c192a46935aa183f0fd717cbe3d51ed526d6e51d565c7d4dfe6e0426460baa /root/btc-forensics/tz90-work--state.json
[2026-12-25T20:17:16Z] R copied e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 /root/btc-forensics/tz90-work--lib--duckdb--py.typed
[2026-12-25T20:17:16Z] R copied 1bb3fb792fe0710e770a5a81e2f2afbca68d321ca35b12bab6070fecc79536b4 /root/btc-forensics/tz90-work--logs--00-ready.log
[2026-12-25T20:17:16Z] R copied 20d6f9f29052e57133576da848fb22fcc559b5b74b493d991de9e79559ca03b2 /root/btc-forensics/tz90-work--logs--01-library.log
[2026-12-25T20:17:16Z] R copied 9ad092123681343a6c9d4e30d5c2859ecb1a466761f1aa5a88285c90ced3c8e9 /root/btc-forensics/tz90-work--logs--01-selftest.log
[2026-12-25T20:17:16Z] R copied b293ba1d4565a69bc14cf297b01f87376922f45b8c6f56ed502cf16eb64a5946 /root/btc-forensics/tz90-work--logs--01-stage.log
[2026-12-25T20:17:16Z] R copied 2ed403ebaf7e79a6b087f9fa642accc60f07ad50039c60bc6ebb09d20d92a392 /root/btc-forensics/tz90-work--logs--02-fingerprint.log
[2026-12-25T20:17:16Z] R copied c697f4c43f5f6b8d8aa4eaf6675caa33386fe6a62a5a7c479518a2c26b7a39e2 /root/btc-forensics/tz90-work--logs--03-host-gate.log
[2026-12-25T20:17:16Z] R copied b908b743f882fd8ae392dd5a9a6926eedc6f241b997de8e64d8c1c22b2ec2d44 /root/btc-forensics/tz90-work--logs--05-number.log
[2026-12-25T20:17:16Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz90-work--logs--05-refs.log
[2026-12-25T20:17:16Z] R copied 4f6051988bcc90039d260304840e873c67180fb6d587edf1d71b8109377ee23e /root/btc-forensics/tz90-work--logs--31-branch.log
[2026-12-25T20:17:16Z] R copied bf90a596528c378ceb936eee1fe32f30927231c729c37f9ffb3cd5fedf648954 /root/btc-forensics/tz90-work--logs--31-pr.log
[2026-12-25T20:17:16Z] R copied b97451965110cd21feaf3806856aa14434278ff28af1104a444f89345963a2fe /root/btc-forensics/tz90-work--logs--32-reclaim-scratch.log
[2026-12-25T20:17:16Z] R copied 45d51dd1fa786e11671d2cd8975231bf118ce72ea59f118139ec4d61cb00a53b /root/btc-forensics/tz90-work--logs--32-scratch.log
[2026-12-25T20:17:16Z] R copied c898afecdeb83651b706efd69d37e9a99b5467d0740ac168a0eefe2bfc2d4285 /root/btc-forensics/tz90-work--logs--33-run.log
[2026-12-25T20:17:16Z] R copied f4416cb1b061b759597c753b6214e83eef042c51454e36c022e2d235d44e97d3 /root/btc-forensics/tz90-work--logs--35-host.log
[2026-12-25T20:17:16Z] R copied 40b4dd5671ccf981488acebe331f50d4c51b141b5caf782ba1bb5a0e962c55fc /root/btc-forensics/tz90-work--logs--35-refs.log
[2026-12-25T20:17:16Z] R copied 160cae10ed03d8c8e105e25cb41c0c7ee00932733cb538876abe903eb7f14dab /root/btc-forensics/tz90-work--rehearsal--census-kalshi.jsonl
[2026-12-25T20:17:16Z] R copied d307fdf3231e170cb1da98c361b6b28d2043a61ac0d497e165be0a25c4ae9699 /root/btc-forensics/tz90-work--rehearsal--frame-kalshi.jsonl
[2026-12-25T20:17:16Z] R copied 7f2a7b2ad0c177b2c83b6c16b48d12b76b48b4267e323737ca045cdd3216e0f2 /root/btc-forensics/tz90-work--rehearsal--raw-frame-kalshi.jsonl.gz
[2026-12-25T20:17:16Z] R copied 063f009cdceaf2ad0ead3559054167a782466ba1f8d6367b9a75986cf6739baa /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T14.jsonl.gz
[2026-12-25T20:17:16Z] R copied 2356922e4dc4d19d9c7c902f505f2b77a68a99fa0e8d80f6de84d7bcc555f180 /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T15.jsonl.gz
[2026-12-25T20:17:16Z] R copied 85ec8e260cf6dc9aec3c0f4eb6be5e6c846d730fac2f91b32e98c8a904961247 /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T16.jsonl.gz
[2026-12-25T20:17:16Z] R copied 33e2d0a7fe2a4e78c8a72d2ce0811145a8937a8f5668b59ae8adcfa6dd58413f /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T17.jsonl.gz
[2026-12-25T20:17:16Z] R copied 7c9c89e2dcc0c7f5a8c7511b46d6200e465e065dbad87b1c350b8bf13dd992a2 /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T18.jsonl.gz
[2026-12-25T20:17:16Z] R copied 8b9598b93fab1f3aec25fa3b3cda142fcba576a7d21848d0e430881c9ad5de3a /root/btc-forensics/tz90-work--rehearsal--states--2026-04-27T19.jsonl.gz
[2026-12-25T20:17:16Z] R copied d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e /root/btc-forensics/tz90-work--run--frame-kalshi.jsonl
[2026-12-25T20:17:16Z] R copied 7af323a73b1401990451f8944014bd18d3df0877bb6b6a16eff15c0eba3b9746 /root/btc-forensics/tz90-work--run--raw-frame-kalshi.jsonl.gz
[2026-12-25T20:17:16Z] R copied e06f7b381d7fb1ad5345ba20d706b4e5841c57d582576b345bd5922cca892436 /root/btc-forensics/tz90-work--run--states--2026-04-14T14.jsonl.gz
[2026-12-25T20:17:16Z] R copied ef0f9ed431d24ecdde68bc329c17388784813ee355840b020220973a6274f6e0 /root/btc-forensics/tz90-work--run--states--2026-04-14T15.jsonl.gz
[2026-12-25T20:17:16Z] R copied 7aa6b10f9230073e36fd558cf80d3adaa12e26acaf5918362137afac9386c94f /root/btc-forensics/tz90-work--run--states--2026-04-14T16.jsonl.gz
[2026-12-25T20:17:16Z] R copied 9cd61e509d78e521c72f02cf27aff4dadcaa8c421f7e9275454b991c6e7a22b3 /root/btc-forensics/tz90-work--run--states--2026-04-14T17.jsonl.gz
[2026-12-25T20:17:16Z] R copied db5a3f35a0e0d2f5e034fb2fe8bda7a8457a6a239dd393c45b1f6a9bc2b9dceb /root/btc-forensics/tz90-work--run--states--2026-04-14T18.jsonl.gz
[2026-12-25T20:17:16Z] R copied e67704fb7e12e74f87e653f9ccf7cb1e271d3fc576b3d274efde676a0bf90277 /root/btc-forensics/tz90-work--run--states--2026-04-14T19.jsonl.gz
[2026-12-25T20:17:16Z] R copied 28eacc75aa04359361b4125c4d2da38398d2c6982bfe8f10f872320c238e833a /root/btc-forensics/tz90-work--run--states--2026-04-16T14.jsonl.gz
[2026-12-25T20:17:16Z] R copied acfe823bef16201b34a3617245c1b91f347885a8d3c2a5762ede9f91d1cf05f2 /root/btc-forensics/tz90-work--run--states--2026-04-16T15.jsonl.gz
[2026-12-25T20:17:16Z] R copied ba80d6dd6c9d406c831a2cd14a9b2153fb3db8f40572998c6b3f611bcd90affd /root/btc-forensics/tz90-work--run--states--2026-04-16T16.jsonl.gz
[2026-12-25T20:17:16Z] R copied d1365f485470db81e2b80963c286fca660777cd6eb3494aae0e7cee3863ad48b /root/btc-forensics/tz90-work--run--states--2026-04-16T17.jsonl.gz
[2026-12-25T20:17:16Z] R copied 96198ea5c7ffe08e9a4ee3e5e7b3ebc6ad62bf11d8286c687aa3b402a046e54c /root/btc-forensics/tz90-work--run--states--2026-04-16T18.jsonl.gz
[2026-12-25T20:17:16Z] R copied a10eb2fe61c5fae31c19c22ae0e7ce70f5f39a077a83acd4d6a313501742dee1 /root/btc-forensics/tz90-work--run--states--2026-04-16T19.jsonl.gz
[2026-12-25T20:17:16Z] R copied a99b3d050c56dc44ddeabaa1b5b94afbc97b81a7181f3d9301e2e669e0228bbb /root/btc-forensics/tz90-work--run--states--2026-04-20T14.jsonl.gz
[2026-12-25T20:17:16Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz90-work--stage--research--tz56-k0-favourite.py
[2026-12-25T20:17:16Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz90-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-25T20:17:16Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz90-work--stage--research--tz88-te0-truev.py
[2026-12-25T20:17:16Z] R copied 1ca2b6d999d885411a72c1c47e7333825fa975059fa0a8c6bf03b46be9c4efa8 /root/btc-forensics/tz90-work--stage--research--tz90-se0-stocks.py
[2026-12-25T20:17:16Z] RECLAIM PASS: 117 files considered, 48 named by a report, 0 kept by name, 48 copied, 0 already held, 0 left to the Release tz-90-se0-inputs that holds them; forensic store 4274 -> 4322 files
[2026-12-25T20:17:16Z] PEAK 40157184 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Fri Dec 25 08:17:23 PM UTC 2026
tz90-work exit=1
/root/btc-5m-twap       c821c08 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
