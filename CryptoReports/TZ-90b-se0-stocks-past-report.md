# TZ-90b report — SE0's gate: in Polymarket's daily markets on single stocks, buying the side that the stock's own public price says is too cheap, held to settlement — **UNDECIDABLE; a paper run on today's books comes next**

**For the Boss:**

1. **The reading is UNDECIDABLE, and the money is two cents a share or more: no order; a paper run on today's books comes next** (TZ §1.6, second row).
2. **The rule made 101 purchases, 77 won, +6.1318 cents a share after the fee, and 12 of the 20 dates that hold a purchase stood above zero.** Its t is 2.128 where the gate asks 2.433.
3. **Your next action:** send the Architect `DONE TZ-90b`, and no report. Pull request #91 is merged only after the Architect's verdict.

**Status: executed whole.** On the capture host, 2026-12-26: `ready=1` at 07:03:50 UTC, B-RUN from 07:05:19 to 08:17:23, one run, no block run twice. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in no repository file, by the session's standing instruction. Every figure is quoted from a line the instrument printed; where one is a sum or a count of the Executor's, it says so.

## 0. Fingerprint

**Map revision read:** `2026-12-26-b`. **Anchors read from map §0, each the TZ header's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`; `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6`. Primary checkout at `main` `48f505f`. `logs/02-fingerprint.log`, its first line and its last two:

```
[2026-12-26T07:04:14Z] SYSTEM-MAP.md 1453 lines sha256 20517a364cca68d4badbd7aee1a0bf059d3dc585678dc9e46127af3b230ace43, revision ['2026-12-26-b']; the least this TZ asks 2026-12-26-b
[2026-12-26T07:04:14Z] FINGERPRINT PASS: revision 2026-12-26-b; anchors 6 of 6, 4 re-derived; 125 rows, frozen 122 of 122 equal
[2026-12-26T07:04:14Z] PEAK 42176512 bytes; refused by the hooks 0; exit 0
```

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,453 | 733,205 | `20517a364cca68d4badbd7aee1a0bf059d3dc585678dc9e46127af3b230ace43` | reported |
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

### The gates before the work

**§0.0**, `logs/00-ready.log`, the second read; the first, at 07:03:50 UTC, was `ready=1` too, and `mkdir` printed `exit=0`:

```
ready=1 ; map ['2026-12-26-b']; 7541854208 bytes free on /var/lib, 5661691000 needed; MemAvailable 174112768, 157499106 needed; 2026-12-26T07:04:00Z
```

**§0.1**, `logs/01-stage.log`, `logs/01-library.log` and the last two lines of `logs/01-selftest.log`:

```
/root/tz90b-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz90b-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz90b-work/stage/research/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
/root/tz90b-work/stage/research/tz90b-se0-stocks.py 1328 80020 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6
```

```
[2026-12-26T07:04:12Z] LIBRARY PASS: DuckDB 2.0.1, sha256 39ffeb136abed770a496e5592a464f18a07b1543e7ddb1ff6453215e179f1647
[2026-12-26T07:04:12Z] PEAK 81825792 bytes; refused by the hooks 0; exit 0
```

```
[2026-12-26T07:04:14Z] SELFTEST PASS: 40 checks
[2026-12-26T07:04:14Z] PEAK 116776960 bytes; refused by the hooks 0; exit 0
```

**§0.3**, `logs/03-host-gate.log`, whole:

```
Sat Dec 26 07:04:15 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     198996 kB
SwapTotal:       3174396 kB
SwapFree:        2516532 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7471128576
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4414
1
/root/btc-5m-twap       48f505f [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/ea4e7249-b44b-486d-b36f-7b9c0cf206e4/scratchpad
total 36
drwx------  7 root root  4096 Dec 26 07:03 .
drwx------ 57 root root 12288 Dec 25 19:59 ..
drwx------  3 root root  4096 Dec 25 19:59 32866568-b998-4878-857a-68e4c1d7da86
drwx------  5 root root  4096 Dec 25 20:01 76321735-4daf-5544-b9d2-6009dcb6874c
drwx------  4 root root  4096 Dec 25 22:29 d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5
drwx------  4 root root  4096 Dec 26 07:03 ea4e7249-b44b-486d-b36f-7b9c0cf206e4
drwx------  4 root root  4096 Dec 26 07:00 ecba897e-5527-475a-957a-cd6dc18cd2f2
```

H1: one path. H2: `/dev/vda2`, `31612203008`, and `10`. H3: `3.12.3`. H4: `1`. The disk: `7471128576` bytes, at least `5,661,691,000`. The memory: `198996` kB, which is `203,771,904` bytes, at least `157,499,106`, on the first read. All six PASS.

**§0.5**, `logs/05-number.log` and `logs/05-refs.log`; no `tz-90b` ref existed:

```
[2026-12-26T07:04:15Z] origin/main 48f505f850c1a05cf68d172d7e972a4a0beb9ab1: 212 paths under CryptoTZ/ and CryptoReports/; of the number TZ-90b-: ['CryptoTZ/TZ-90b-se0-stocks-past.md'] and []
[2026-12-26T07:04:15Z] NUMBER PASS - 2 of 2
[2026-12-26T07:04:15Z] PEAK 38772736 bytes; refused by the hooks 0; exit 0
refs exit=0
```

## 1. Input

**Read:** the TZ and the map at `main` `48f505f`, the map's sections, rows and items the TZ's header names; and, anonymously, DuckDB's wheel from `files.pythonhosted.org`, Gamma's listings from `gamma-api.polymarket.com`, `56` monthly files from `data.binance.vision` and `12` and `138` hours of the books' archive from `dl.pendulumflow.com`. **Everything was collected again in this run:** no file that TZ-90 or TZ-90a kept was opened. By the Executor's sum of the hour lines, the set's `138` hours are `57,212,722,497` bytes and `918,742` states, the figures TZ §5 gives; `census` counts `916,870` states, because two hours' files' states of one minute are one there (`merged`).

**The set's census stands at SHA-256 `2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd` and its hours joined at `d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e`: both are the values map §7 item 314 recorded before this run.**

**The files, by SHA-256,** under `/root/tz90b-work/`; the staged code is §0.1's. The hours' own files, `run/states/` and `rehearsal/states/`, are not listed one by one: the Release holds them, member after member, as `tz90b-states.jsonl.gz` and `tz90b-rehearsal-states.jsonl.gz`. The `49` hours of the set and the `12` of the rehearsal that TZ-90a's run kept are among them byte for byte, `61` of `61`, compared by SHA-256 in the forensic store after B-RECLAIM. Every log is kept there as `tz90b-work--logs--<name>`.

| file | bytes | SHA-256 |
|---|---|---|
| `closes.jsonl.gz` | 530,196 | `d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2` |
| `logs/00-ready.log` | 149 | `ee1c2a0d760053024ebe18512dc0c9136435960ad3426340de1169bd4ce66b08` |
| `logs/01-library.log` | 198 | `f28fbe9d340c7123a3c1899c5ac9c01778ef02225d229fbc846926d9106e0905` |
| `logs/01-selftest.log` | 25,865 | `fffd2b7d78f69758989ec97ec60d92029f190d931a1ecc71b92efaf9afd87e54` |
| `logs/01-stage.log` | 515 | `9482332932044433573d35740d45c1e938f9f7e4333ae0209e3909b01dd51032` |
| `logs/02-fingerprint.log` | 22,623 | `35e2520a19a4cd3592d92950d42ca196fc0a43d3ff19a45ee9ad4868fec0248e` |
| `logs/03-host-gate.log` | 987 | `baf293bf84ba4aaa6d2ea7aba074ac15364acf961e24f6eeeb6ce2515d647374` |
| `logs/05-number.log` | 311 | `178834f803221537bf956d180d77274217c236627f4cc8595137fb648c7136de` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,858 | `520deeae2eb2d0f1f656b2e4c1e6cc0f80db8d52fdd8e162b182bfa0dd75894f` |
| `logs/31-pr.log` | 273 | `58f80296c4546b0f49073c2bd4f5ae56e9b86398354205ae785b515a86d43590` |
| `logs/32-reclaim-scratch.log` | 548 | `2cde3dda5b94de4485057264cd18f0f4c5f49003b471a00b4a7e41eeb24ced9b` |
| `logs/32-scratch.log` | 953 | `c4c37dcbd6d6720613d0a18aa7c0091e1a356716242342ce1d5096d96a3922a7` |
| `logs/33-run.log` | 47,049 | `3cc1dd5a059bd1ed3d2e30902824c09c1a93a231fb054e5c8af31af2a7c52ff6` |
| `logs/34-upload.log` | 125 | `d4304aeac6aa83bbcd0f4f3ea30c4cacf9d6fe3d3ffeccd567850613d353c05e` |
| `logs/34-verify.log` | 2,191 | `a995cdf07ca5d3926baa91aa2bf6f784d6b8fa225335d0fcccc3b00d4cd03186` |
| `logs/35-host.log` | 464 | `fc23bbf5eb38e28a75e27fe095ea395b287eca362a635ab908150b7e5bc21995` |
| `logs/35-refs.log` | 144 | `42af9fed0cad31a4c8a5d03be3b4fbc51c8d50e5b63c9bb7b4eadb16b9ce2ca0` |
| `read-ledger.jsonl` | 1,709 | `4b1310b557c2e31743eab9360eaa56e034216ab1f77996e3c5a8457b858b53c4` |
| `recensus/census-kalshi.jsonl` | 390,116 | `2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd` |
| `recensus/frame-kalshi.jsonl` | 592,510 | `d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e` |
| `rehearsal/census-kalshi.jsonl` | 57,597 | `91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880` |
| `rehearsal/frame-kalshi.jsonl` | 84,244 | `92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c` |
| `rehearsal/raw-frame-kalshi.jsonl.gz.idx` | 342 | `63e42bb073e9f0690b5dd818122fd71ad7abbae976a6d45d6d6b2382a05e8ab4` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 921,528 | `79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b` |
| `release-notes.md` | 614 | `01e57f6461749a35122722be4e09236489b3d4ca5b1424363c29e704b5c361eb` |
| `release-set.json` | 1,376 | `f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406` |
| `release/tz90b-census.jsonl.gz` | 16,129 | `18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd` |
| `release/tz90b-closes.jsonl.gz` | 530,196 | `d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2` |
| `release/tz90b-frame.jsonl.gz` | 216,166 | `c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb` |
| `release/tz90b-raw-frame.jsonl.gz` | 1,359,691 | `270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1` |
| `release/tz90b-rehearsal-raw-frame.jsonl.gz` | 921,528 | `79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b` |
| `release/tz90b-rehearsal-states.jsonl.gz` | 1,813,318 | `3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d` |
| `release/tz90b-score.json` | 21,125 | `4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3` |
| `release/tz90b-states.jsonl.gz` | 13,939,622 | `d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e` |
| `run/census-kalshi.jsonl` | 390,116 | `2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd` |
| `run/frame-kalshi.jsonl` | 592,510 | `d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e` |
| `run/raw-frame-kalshi.jsonl.gz.idx` | 360 | `d85f30534c0f3f5f67ecd48bd7934f61d8966712f60f13654b0ddb867e32f8f3` |
| `run/raw-frame-kalshi.jsonl.gz` | 1,359,691 | `270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1` |
| `run/score.json` | 21,125 | `4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3` |
| `state.json` | 690 | `eac409cb9c4c0d3960d7de773f19df04f9f9cd3e95baac88081e5325e3de15db` |
| `verify.json` | 2,601 | `43c6df4bc42954d7cf1ee7ec660b929efb6ef792b5bf4d345081bcd985fed7bb` |

## 2. Measurements

All from `logs/33-run.log`, in its order. Only the `138` hour lines and the barred lines are moved, each under its own heading.

### 2.1 The rehearsal

```
== rehearse 2026-12-26T07:05:19Z
[2026-12-26T07:05:19Z] read ledger: {"at": "2026-12-26T07:05:19Z", "at_ns": 1798268719789670800, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "rehearse"}
[2026-12-26T07:05:19Z] MemAvailable 222715904 bytes, floor 157499106; free 7435071488 bytes, gate 5661691000
[2026-12-26T07:05:24Z] wrote /root/tz90b-work/rehearsal/frame-kalshi.jsonl 84244 bytes sha256 92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c
[2026-12-26T07:05:24Z] rehearsal frame: 227 markets; left out {'another date': 1834}; 50 requests, 0 replayed; retries {}
[2026-12-26T07:05:24Z] rehearsal frame: markets by date {"04-27": 48, "06-05": 179}
[2026-12-26T07:06:41Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T07:07:11Z] hour 2026-04-27T14: 444859377 bytes in 28.1 s, 5418 states read in 1.6 s; 1 of 12
[2026-12-26T07:07:38Z] hour 2026-04-27T15: 444135255 bytes in 25.7 s, 5254 states read in 1.1 s; 2 of 12
[2026-12-26T07:08:04Z] hour 2026-04-27T16: 417058584 bytes in 25.8 s, 5230 states read in 0.9 s; 3 of 12
[2026-12-26T07:08:33Z] hour 2026-04-27T17: 450207881 bytes in 27.1 s, 5086 states read in 1.0 s; 4 of 12
[2026-12-26T07:08:58Z] hour 2026-04-27T18: 405657544 bytes in 24.1 s, 5044 states read in 0.9 s; 5 of 12
[2026-12-26T07:09:22Z] hour 2026-04-27T19: 395700639 bytes in 23.1 s, 5364 states read in 1.0 s; 6 of 12
[2026-12-26T07:09:44Z] hour 2026-06-05T14: 377984826 bytes in 20.3 s, 13382 states read in 2.4 s; 7 of 12
[2026-12-26T07:10:14Z] hour 2026-06-05T15: 450775768 bytes in 26.5 s, 16638 states read in 2.9 s; 8 of 12
[2026-12-26T07:10:43Z] hour 2026-06-05T16: 417830562 bytes in 26.6 s, 14603 states read in 2.7 s; 9 of 12
[2026-12-26T07:11:06Z] hour 2026-06-05T17: 340000868 bytes in 21.3 s, 12681 states read in 2.2 s; 10 of 12
[2026-12-26T07:11:32Z] hour 2026-06-05T18: 339727798 bytes in 23.5 s, 12946 states read in 2.4 s; 11 of 12
[2026-12-26T07:11:58Z] hour 2026-06-05T19: 364534397 bytes in 23.4 s, 12395 states read in 2.2 s; 12 of 12
[2026-12-26T07:11:58Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T07:11:58Z] wrote /root/tz90b-work/rehearsal/census-kalshi.jsonl 57597 bytes sha256 91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880
[2026-12-26T07:11:58Z] rehearsal census: 227 markets, 16 of them without a chance; 12 of the archive's hours, 12 new; 112756 states, 87644 looks, 26 purchases
[2026-12-26T07:11:58Z] rehearsal census: 2026-04-27, label-free: {"breaks": 0, "files": 6, "lag_s": 3, "markets": 48, "purchases": 18, "sides": 96, "unrecorded_s": 0}
[2026-12-26T07:11:58Z] rehearsal census: 2026-06-05, label-free: {"breaks": 30, "files": 6, "lag_s": 328, "markets": 179, "purchases": 8, "sides": 358, "unrecorded_s": 7839}
[2026-12-26T07:11:58Z] G-REHEARSAL markets   227, the Architect's 227: equal
[2026-12-26T07:11:58Z] G-REHEARSAL states    112756, the Architect's 112756: equal
[2026-12-26T07:11:58Z] G-REHEARSAL looks     87644, the Architect's 87644: equal
[2026-12-26T07:11:58Z] G-REHEARSAL purchases 26, the Architect's 26: equal
[2026-12-26T07:11:58Z] G-REHEARSAL won       24, the Architect's 24: equal
[2026-12-26T07:11:58Z] G-REHEARSAL money     26306281/5000000, the Architect's 26306281/5000000: equal
[2026-12-26T07:11:58Z] G-REHEARSAL PASS: 6 of 6 figures equal
[2026-12-26T07:11:58Z] PEAK 114053120 bytes; refused by the hooks 0; exit 0
```

### 2.2 The frame

```
== frame 2026-12-26T07:11:59Z
[2026-12-26T07:11:59Z] read ledger: {"at": "2026-12-26T07:11:59Z", "at_ns": 1798269119259031077, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "frame"}
[2026-12-26T07:11:59Z] MemAvailable 333287424 bytes, floor 157499106; free 7431094272 bytes, gate 5661691000
[2026-12-26T07:12:04Z] wrote /root/tz90b-work/run/frame-kalshi.jsonl 592510 bytes sha256 d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e
[2026-12-26T07:12:04Z] the set's frame: 1590 markets; left out {'another date': 1604}; 51 requests, 0 replayed; retries {}
[2026-12-26T07:12:04Z] the set's frame: markets by date {"04-14": 48, "04-16": 48, "04-20": 48, "04-22": 48, "04-24": 165, "04-28": 48, "04-30": 48, "05-04": 48, "05-06": 48, "05-08": 165, "05-12": 48, "05-14": 48, "05-18": 48, "05-20": 48, "05-22": 165, "05-26": 48, "05-28": 48, "06-02": 49, "06-04": 49, "06-08": 49, "06-10": 48, "06-12": 179, "06-16": 49}
[2026-12-26T07:12:04Z] G-FRAME PASS: 1590 markets over 23 dates
[2026-12-26T07:12:04Z] PEAK 42659840 bytes; refused by the hooks 0; exit 0
```

### 2.3 The census, by date

```
== census 2026-12-26T07:12:04Z
[2026-12-26T07:12:04Z] read ledger: {"at": "2026-12-26T07:12:04Z", "at_ns": 1798269124708060123, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "census"}
[2026-12-26T07:12:04Z] MemAvailable 338718720 bytes, floor 157499106; free 7429111808 bytes, gate 5661691000
[2026-12-26T07:12:04Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T07:17:00Z] census: 3398 s projected for 138 hours
[2026-12-26T08:17:09Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T08:17:15Z] wrote /root/tz90b-work/run/census-kalshi.jsonl 390116 bytes sha256 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd
[2026-12-26T08:17:15Z] the set's census: 1590 markets, 98 of them without a chance; 138 of the archive's hours, 138 new; 916870 states, 777014 looks, 101 purchases
[2026-12-26T08:17:15Z] the set's census: 2026-04-14, label-free: {"breaks": 1, "files": 6, "lag_s": 4, "markets": 48, "purchases": 1, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-04-16, label-free: {"breaks": 4, "files": 6, "lag_s": 12, "markets": 48, "purchases": 4, "sides": 96, "unrecorded_s": 327}
[2026-12-26T08:17:15Z] the set's census: 2026-04-20, label-free: {"breaks": 3, "files": 6, "lag_s": 9, "markets": 48, "purchases": 6, "sides": 96, "unrecorded_s": 5044}
[2026-12-26T08:17:15Z] the set's census: 2026-04-22, label-free: {"breaks": 0, "files": 6, "lag_s": 7, "markets": 48, "purchases": 5, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-04-24, label-free: {"breaks": 0, "files": 6, "lag_s": 9, "markets": 165, "purchases": 14, "sides": 330, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-04-28, label-free: {"breaks": 2, "files": 6, "lag_s": 6, "markets": 48, "purchases": 13, "sides": 96, "unrecorded_s": 70}
[2026-12-26T08:17:15Z] the set's census: 2026-04-30, label-free: {"breaks": 0, "files": 6, "lag_s": 2, "markets": 48, "purchases": 1, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-04, label-free: {"breaks": 0, "files": 6, "lag_s": 12, "markets": 48, "purchases": 2, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-06, label-free: {"breaks": 0, "files": 6, "lag_s": 5, "markets": 48, "purchases": 3, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-08, label-free: {"breaks": 0, "files": 6, "lag_s": 7, "markets": 165, "purchases": 6, "sides": 330, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-12, label-free: {"breaks": 0, "files": 6, "lag_s": 1, "markets": 48, "purchases": 0, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-14, label-free: {"breaks": 0, "files": 6, "lag_s": 16, "markets": 48, "purchases": 3, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-18, label-free: {"breaks": 3, "files": 6, "lag_s": 13, "markets": 48, "purchases": 6, "sides": 96, "unrecorded_s": 34}
[2026-12-26T08:17:15Z] the set's census: 2026-05-20, label-free: {"breaks": 3, "files": 6, "lag_s": 16, "markets": 48, "purchases": 5, "sides": 72, "unrecorded_s": 244}
[2026-12-26T08:17:15Z] the set's census: 2026-05-22, label-free: {"breaks": 8, "files": 6, "lag_s": 236, "markets": 165, "purchases": 0, "sides": 330, "unrecorded_s": 11397}
[2026-12-26T08:17:15Z] the set's census: 2026-05-26, label-free: {"breaks": 0, "files": 6, "lag_s": 17, "markets": 48, "purchases": 2, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-05-28, label-free: {"breaks": 0, "files": 6, "lag_s": 100, "markets": 48, "purchases": 4, "sides": 96, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-06-02, label-free: {"breaks": 0, "files": 6, "lag_s": 14, "markets": 49, "purchases": 7, "sides": 98, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-06-04, label-free: {"breaks": 0, "files": 6, "lag_s": 133, "markets": 49, "purchases": 3, "sides": 98, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-06-08, label-free: {"breaks": 17, "files": 6, "lag_s": 334, "markets": 49, "purchases": 6, "sides": 98, "unrecorded_s": 4199}
[2026-12-26T08:17:15Z] the set's census: 2026-06-10, label-free: {"breaks": 14, "files": 6, "lag_s": 356, "markets": 48, "purchases": 2, "sides": 96, "unrecorded_s": 4055}
[2026-12-26T08:17:15Z] the set's census: 2026-06-12, label-free: {"breaks": 0, "files": 6, "lag_s": 11, "markets": 179, "purchases": 8, "sides": 260, "unrecorded_s": 0}
[2026-12-26T08:17:15Z] the set's census: 2026-06-16, label-free: {"breaks": -1, "files": 6, "lag_s": 0, "markets": 49, "purchases": 0, "sides": 0, "unrecorded_s": 19203}
[2026-12-26T08:17:15Z] G-CENSUS PASS: 1590 markets over 23 dates, every hour of the archive read
[2026-12-26T08:17:15Z] PEAK 110956544 bytes; refused by the hooks 0; exit 0
```

### 2.4 The census's hours, with their seconds

```
[2026-12-26T07:12:29Z] hour 2026-04-14T14: 378713971 bytes in 23.2 s, 5368 states read in 1.1 s; 1 of 138
[2026-12-26T07:12:53Z] hour 2026-04-14T15: 358362680 bytes in 23.7 s, 5062 states read in 0.8 s; 2 of 138
[2026-12-26T07:13:17Z] hour 2026-04-14T16: 349449563 bytes in 23.3 s, 4272 states read in 1.0 s; 3 of 138
[2026-12-26T07:13:40Z] hour 2026-04-14T17: 345601834 bytes in 21.7 s, 3686 states read in 1.1 s; 4 of 138
[2026-12-26T07:14:02Z] hour 2026-04-14T18: 338061616 bytes in 20.5 s, 3678 states read in 0.9 s; 5 of 138
[2026-12-26T07:14:22Z] hour 2026-04-14T19: 354791516 bytes in 19.3 s, 4534 states read in 1.1 s; 6 of 138
[2026-12-26T07:14:51Z] hour 2026-04-16T14: 388850420 bytes in 27.6 s, 4710 states read in 1.2 s; 7 of 138
[2026-12-26T07:15:15Z] hour 2026-04-16T15: 361143148 bytes in 22.9 s, 4484 states read in 1.2 s; 8 of 138
[2026-12-26T07:15:38Z] hour 2026-04-16T16: 386776541 bytes in 21.8 s, 4508 states read in 1.2 s; 9 of 138
[2026-12-26T07:16:04Z] hour 2026-04-16T17: 399957114 bytes in 24.5 s, 4232 states read in 1.2 s; 10 of 138
[2026-12-26T07:16:32Z] hour 2026-04-16T18: 385378336 bytes in 27.6 s, 4182 states read in 1.2 s; 11 of 138
[2026-12-26T07:17:00Z] hour 2026-04-16T19: 414139813 bytes in 26.1 s, 4896 states read in 1.3 s; 12 of 138
[2026-12-26T07:17:28Z] hour 2026-04-20T14: 424702567 bytes in 26.7 s, 5160 states read in 1.2 s; 13 of 138
[2026-12-26T07:17:32Z] hour 2026-04-20T15: 36480662 bytes in 4.0 s, 166 states read in 0.2 s; 14 of 138
[2026-12-26T07:17:46Z] hour 2026-04-20T16: 221325428 bytes in 13.2 s, 3048 states read in 0.7 s; 15 of 138
[2026-12-26T07:18:13Z] hour 2026-04-20T17: 412947259 bytes in 25.7 s, 4816 states read in 1.2 s; 16 of 138
[2026-12-26T07:18:42Z] hour 2026-04-20T18: 420136333 bytes in 28.0 s, 4810 states read in 1.2 s; 17 of 138
[2026-12-26T07:19:08Z] hour 2026-04-20T19: 411092973 bytes in 25.4 s, 4980 states read in 1.2 s; 18 of 138
[2026-12-26T07:19:40Z] hour 2026-04-22T14: 459759600 bytes in 29.8 s, 5276 states read in 1.3 s; 19 of 138
[2026-12-26T07:20:13Z] hour 2026-04-22T15: 476435449 bytes in 31.9 s, 5122 states read in 1.3 s; 20 of 138
[2026-12-26T07:20:45Z] hour 2026-04-22T16: 469784849 bytes in 30.8 s, 4946 states read in 1.2 s; 21 of 138
[2026-12-26T07:21:17Z] hour 2026-04-22T17: 476801681 bytes in 30.7 s, 5002 states read in 1.3 s; 22 of 138
[2026-12-26T07:21:50Z] hour 2026-04-22T18: 440456863 bytes in 31.8 s, 4990 states read in 1.2 s; 23 of 138
[2026-12-26T07:22:19Z] hour 2026-04-22T19: 438537200 bytes in 28.1 s, 5144 states read in 1.1 s; 24 of 138
[2026-12-26T07:22:52Z] hour 2026-04-24T14: 468191272 bytes in 30.0 s, 18688 states read in 3.5 s; 25 of 138
[2026-12-26T07:23:28Z] hour 2026-04-24T15: 457551471 bytes in 32.0 s, 18258 states read in 3.5 s; 26 of 138
[2026-12-26T07:24:01Z] hour 2026-04-24T16: 456878476 bytes in 29.8 s, 18538 states read in 3.2 s; 27 of 138
[2026-12-26T07:24:33Z] hour 2026-04-24T17: 439991785 bytes in 29.5 s, 17966 states read in 2.9 s; 28 of 138
[2026-12-26T07:25:05Z] hour 2026-04-24T18: 439243800 bytes in 29.1 s, 18102 states read in 2.9 s; 29 of 138
[2026-12-26T07:25:38Z] hour 2026-04-24T19: 446824784 bytes in 30.1 s, 18920 states read in 3.1 s; 30 of 138
[2026-12-26T07:25:56Z] hour 2026-04-28T14: 288311056 bytes in 17.1 s, 5506 states read in 0.9 s; 31 of 138
[2026-12-26T07:26:14Z] hour 2026-04-28T15: 284667479 bytes in 16.5 s, 5170 states read in 0.9 s; 32 of 138
[2026-12-26T07:26:38Z] hour 2026-04-28T16: 333792189 bytes in 23.7 s, 5246 states read in 1.0 s; 33 of 138
[2026-12-26T07:27:03Z] hour 2026-04-28T17: 338676995 bytes in 23.7 s, 5286 states read in 1.0 s; 34 of 138
[2026-12-26T07:27:28Z] hour 2026-04-28T18: 337793156 bytes in 24.3 s, 5220 states read in 1.0 s; 35 of 138
[2026-12-26T07:27:52Z] hour 2026-04-28T19: 338485764 bytes in 22.8 s, 5090 states read in 1.0 s; 36 of 138
[2026-12-26T07:28:20Z] hour 2026-04-30T14: 427614252 bytes in 26.3 s, 5760 states read in 1.2 s; 37 of 138
[2026-12-26T07:28:48Z] hour 2026-04-30T15: 419200434 bytes in 27.6 s, 5680 states read in 1.1 s; 38 of 138
[2026-12-26T07:29:18Z] hour 2026-04-30T16: 441050818 bytes in 28.7 s, 5730 states read in 1.1 s; 39 of 138
[2026-12-26T07:29:49Z] hour 2026-04-30T17: 439822693 bytes in 30.0 s, 5556 states read in 1.1 s; 40 of 138
[2026-12-26T07:30:19Z] hour 2026-04-30T18: 435101648 bytes in 28.0 s, 5556 states read in 1.3 s; 41 of 138
[2026-12-26T07:30:46Z] hour 2026-04-30T19: 419371949 bytes in 26.1 s, 5374 states read in 1.2 s; 42 of 138
[2026-12-26T07:31:11Z] hour 2026-05-04T14: 364778541 bytes in 24.4 s, 5710 states read in 1.0 s; 43 of 138
[2026-12-26T07:31:39Z] hour 2026-05-04T15: 367369904 bytes in 26.2 s, 5711 states read in 1.1 s; 44 of 138
[2026-12-26T07:32:05Z] hour 2026-05-04T16: 376670721 bytes in 25.3 s, 5420 states read in 1.0 s; 45 of 138
[2026-12-26T07:32:30Z] hour 2026-05-04T17: 358181328 bytes in 23.6 s, 5144 states read in 1.0 s; 46 of 138
[2026-12-26T07:33:01Z] hour 2026-05-04T18: 403771399 bytes in 30.1 s, 5684 states read in 1.1 s; 47 of 138
[2026-12-26T07:33:29Z] hour 2026-05-04T19: 397144717 bytes in 27.1 s, 5778 states read in 1.2 s; 48 of 138
[2026-12-26T07:33:57Z] hour 2026-05-06T14: 433475548 bytes in 26.6 s, 5668 states read in 1.4 s; 49 of 138
[2026-12-26T07:34:26Z] hour 2026-05-06T15: 421260256 bytes in 27.2 s, 5578 states read in 1.3 s; 50 of 138
[2026-12-26T07:34:52Z] hour 2026-05-06T16: 420914440 bytes in 25.1 s, 5750 states read in 1.3 s; 51 of 138
[2026-12-26T07:35:21Z] hour 2026-05-06T17: 390853871 bytes in 27.9 s, 5758 states read in 1.2 s; 52 of 138
[2026-12-26T07:35:47Z] hour 2026-05-06T18: 385822074 bytes in 24.6 s, 5762 states read in 1.2 s; 53 of 138
[2026-12-26T07:36:10Z] hour 2026-05-06T19: 381980577 bytes in 21.8 s, 5692 states read in 1.3 s; 54 of 138
[2026-12-26T07:36:34Z] hour 2026-05-08T14: 367788141 bytes in 20.9 s, 19288 states read in 2.6 s; 55 of 138
[2026-12-26T07:37:01Z] hour 2026-05-08T15: 380972030 bytes in 24.8 s, 19138 states read in 2.7 s; 56 of 138
[2026-12-26T07:37:28Z] hour 2026-05-08T16: 366365451 bytes in 24.4 s, 18968 states read in 2.6 s; 57 of 138
[2026-12-26T07:37:54Z] hour 2026-05-08T17: 367587749 bytes in 23.2 s, 18978 states read in 2.5 s; 58 of 138
[2026-12-26T07:38:23Z] hour 2026-05-08T18: 408568489 bytes in 26.7 s, 19308 states read in 2.9 s; 59 of 138
[2026-12-26T07:38:53Z] hour 2026-05-08T19: 417416478 bytes in 27.2 s, 19168 states read in 3.0 s; 60 of 138
[2026-12-26T07:39:24Z] hour 2026-05-12T14: 440003782 bytes in 29.7 s, 5402 states read in 1.3 s; 61 of 138
[2026-12-26T07:39:52Z] hour 2026-05-12T15: 442633152 bytes in 26.0 s, 5132 states read in 1.4 s; 62 of 138
[2026-12-26T07:40:23Z] hour 2026-05-12T16: 434827834 bytes in 29.7 s, 5372 states read in 1.3 s; 63 of 138
[2026-12-26T07:40:56Z] hour 2026-05-12T17: 475386717 bytes in 32.3 s, 5426 states read in 1.4 s; 64 of 138
[2026-12-26T07:41:32Z] hour 2026-05-12T18: 473527024 bytes in 34.5 s, 5664 states read in 1.4 s; 65 of 138
[2026-12-26T07:42:03Z] hour 2026-05-12T19: 463097319 bytes in 29.8 s, 5718 states read in 1.3 s; 66 of 138
[2026-12-26T07:42:31Z] hour 2026-05-14T14: 379721033 bytes in 26.8 s, 5042 states read in 1.2 s; 67 of 138
[2026-12-26T07:42:57Z] hour 2026-05-14T15: 392180163 bytes in 24.8 s, 5430 states read in 1.0 s; 68 of 138
[2026-12-26T07:43:22Z] hour 2026-05-14T16: 392807560 bytes in 23.9 s, 5678 states read in 1.0 s; 69 of 138
[2026-12-26T07:43:50Z] hour 2026-05-14T17: 446722659 bytes in 26.8 s, 5514 states read in 1.1 s; 70 of 138
[2026-12-26T07:44:20Z] hour 2026-05-14T18: 472306315 bytes in 28.8 s, 5554 states read in 1.1 s; 71 of 138
[2026-12-26T07:44:52Z] hour 2026-05-14T19: 471318802 bytes in 30.9 s, 5696 states read in 1.1 s; 72 of 138
[2026-12-26T07:45:22Z] hour 2026-05-18T14: 404533846 bytes in 28.5 s, 5761 states read in 1.4 s; 73 of 138
[2026-12-26T07:45:47Z] hour 2026-05-18T15: 373994878 bytes in 24.0 s, 5676 states read in 1.3 s; 74 of 138
[2026-12-26T07:46:14Z] hour 2026-05-18T16: 382787844 bytes in 25.9 s, 5601 states read in 1.3 s; 75 of 138
[2026-12-26T07:46:40Z] hour 2026-05-18T17: 360270840 bytes in 24.5 s, 5570 states read in 1.2 s; 76 of 138
[2026-12-26T07:47:04Z] hour 2026-05-18T18: 373717344 bytes in 22.2 s, 5606 states read in 1.4 s; 77 of 138
[2026-12-26T07:47:28Z] hour 2026-05-18T19: 355890273 bytes in 22.8 s, 5776 states read in 1.3 s; 78 of 138
[2026-12-26T07:47:54Z] hour 2026-05-20T14: 375319367 bytes in 25.1 s, 4140 states read in 1.3 s; 79 of 138
[2026-12-26T07:48:17Z] hour 2026-05-20T15: 353707128 bytes in 21.5 s, 4062 states read in 1.2 s; 80 of 138
[2026-12-26T07:48:43Z] hour 2026-05-20T16: 369371693 bytes in 24.8 s, 4318 states read in 1.2 s; 81 of 138
[2026-12-26T07:49:12Z] hour 2026-05-20T17: 377577648 bytes in 27.7 s, 4150 states read in 1.2 s; 82 of 138
[2026-12-26T07:49:38Z] hour 2026-05-20T18: 377572076 bytes in 24.9 s, 4000 states read in 1.1 s; 83 of 138
[2026-12-26T07:50:02Z] hour 2026-05-20T19: 367430446 bytes in 23.1 s, 3990 states read in 1.2 s; 84 of 138
[2026-12-26T07:50:26Z] hour 2026-05-22T14: 286698783 bytes in 21.2 s, 13840 states read in 2.2 s; 85 of 138
[2026-12-26T07:50:48Z] hour 2026-05-22T15: 297430275 bytes in 19.7 s, 13828 states read in 2.2 s; 86 of 138
[2026-12-26T07:50:59Z] hour 2026-05-22T16: 153596596 bytes in 10.5 s, 6184 states read in 1.2 s; 87 of 138
[2026-12-26T07:51:01Z] hour 2026-05-22T17: 1536217 bytes in 2.1 s, 0 states read in 0.1 s; 88 of 138
[2026-12-26T07:51:03Z] hour 2026-05-22T18: 1611563 bytes in 1.9 s, 0 states read in 0.1 s; 89 of 138
[2026-12-26T07:51:16Z] hour 2026-05-22T19: 189510629 bytes in 11.8 s, 7946 states read in 1.3 s; 90 of 138
[2026-12-26T07:51:47Z] hour 2026-05-26T14: 477825146 bytes in 28.6 s, 5730 states read in 1.5 s; 91 of 138
[2026-12-26T07:52:19Z] hour 2026-05-26T15: 473987790 bytes in 31.2 s, 5784 states read in 1.4 s; 92 of 138
[2026-12-26T07:52:47Z] hour 2026-05-26T16: 441984859 bytes in 26.0 s, 5778 states read in 1.4 s; 93 of 138
[2026-12-26T07:53:18Z] hour 2026-05-26T17: 447354015 bytes in 30.3 s, 5760 states read in 1.4 s; 94 of 138
[2026-12-26T07:53:45Z] hour 2026-05-26T18: 423270478 bytes in 25.1 s, 5670 states read in 1.4 s; 95 of 138
[2026-12-26T07:54:17Z] hour 2026-05-26T19: 429288520 bytes in 30.6 s, 5740 states read in 1.4 s; 96 of 138
[2026-12-26T07:54:53Z] hour 2026-05-28T14: 542277621 bytes in 34.3 s, 5772 states read in 1.7 s; 97 of 138
[2026-12-26T07:55:31Z] hour 2026-05-28T15: 549266920 bytes in 36.7 s, 5716 states read in 1.6 s; 98 of 138
[2026-12-26T07:56:07Z] hour 2026-05-28T16: 527762909 bytes in 34.8 s, 5682 states read in 1.6 s; 99 of 138
[2026-12-26T07:56:40Z] hour 2026-05-28T17: 508644568 bytes in 31.2 s, 5610 states read in 1.4 s; 100 of 138
[2026-12-26T07:57:13Z] hour 2026-05-28T18: 520972717 bytes in 31.8 s, 5758 states read in 1.4 s; 101 of 138
[2026-12-26T07:57:51Z] hour 2026-05-28T19: 510811413 bytes in 36.5 s, 5778 states read in 1.5 s; 102 of 138
[2026-12-26T07:58:32Z] hour 2026-06-02T14: 539091608 bytes in 39.5 s, 5882 states read in 1.5 s; 103 of 138
[2026-12-26T07:59:08Z] hour 2026-06-02T15: 536002036 bytes in 34.1 s, 5864 states read in 1.4 s; 104 of 138
[2026-12-26T07:59:40Z] hour 2026-06-02T16: 531535655 bytes in 31.1 s, 5828 states read in 1.3 s; 105 of 138
[2026-12-26T08:00:11Z] hour 2026-06-02T17: 543915540 bytes in 29.8 s, 5790 states read in 1.2 s; 106 of 138
[2026-12-26T08:00:44Z] hour 2026-06-02T18: 524662076 bytes in 31.0 s, 5758 states read in 1.3 s; 107 of 138
[2026-12-26T08:01:18Z] hour 2026-06-02T19: 519341376 bytes in 33.2 s, 5908 states read in 1.4 s; 108 of 138
[2026-12-26T08:01:53Z] hour 2026-06-04T14: 581775039 bytes in 33.8 s, 5884 states read in 1.6 s; 109 of 138
[2026-12-26T08:02:38Z] hour 2026-06-04T15: 605691408 bytes in 43.3 s, 5836 states read in 1.6 s; 110 of 138
[2026-12-26T08:03:18Z] hour 2026-06-04T16: 593527790 bytes in 38.4 s, 5888 states read in 1.5 s; 111 of 138
[2026-12-26T08:04:04Z] hour 2026-06-04T17: 608303785 bytes in 44.0 s, 5829 states read in 1.6 s; 112 of 138
[2026-12-26T08:04:44Z] hour 2026-06-04T18: 620086433 bytes in 38.6 s, 5786 states read in 1.7 s; 113 of 138
[2026-12-26T08:05:23Z] hour 2026-06-04T19: 585329497 bytes in 37.1 s, 5830 states read in 1.6 s; 114 of 138
[2026-12-26T08:05:58Z] hour 2026-06-08T14: 570891211 bytes in 33.4 s, 4712 states read in 1.3 s; 115 of 138
[2026-12-26T08:06:37Z] hour 2026-06-08T15: 632868397 bytes in 38.3 s, 5009 states read in 1.3 s; 116 of 138
[2026-12-26T08:07:09Z] hour 2026-06-08T16: 506461476 bytes in 30.3 s, 4466 states read in 1.3 s; 117 of 138
[2026-12-26T08:07:38Z] hour 2026-06-08T17: 473440470 bytes in 28.0 s, 4585 states read in 1.2 s; 118 of 138
[2026-12-26T08:08:11Z] hour 2026-06-08T18: 484656245 bytes in 32.5 s, 4768 states read in 1.1 s; 119 of 138
[2026-12-26T08:08:48Z] hour 2026-06-08T19: 563030068 bytes in 34.6 s, 5308 states read in 1.5 s; 120 of 138
[2026-12-26T08:09:26Z] hour 2026-06-10T14: 544254866 bytes in 37.1 s, 5662 states read in 1.4 s; 121 of 138
[2026-12-26T08:10:04Z] hour 2026-06-10T15: 586780173 bytes in 36.7 s, 5536 states read in 1.4 s; 122 of 138
[2026-12-26T08:10:39Z] hour 2026-06-10T16: 547060856 bytes in 33.4 s, 5263 states read in 1.3 s; 123 of 138
[2026-12-26T08:11:12Z] hour 2026-06-10T17: 470016654 bytes in 31.9 s, 5240 states read in 1.2 s; 124 of 138
[2026-12-26T08:11:37Z] hour 2026-06-10T18: 378173780 bytes in 23.5 s, 4266 states read in 1.1 s; 125 of 138
[2026-12-26T08:11:57Z] hour 2026-06-10T19: 320409877 bytes in 19.4 s, 3284 states read in 1.0 s; 126 of 138
[2026-12-26T08:12:37Z] hour 2026-06-12T14: 499465849 bytes in 36.5 s, 14576 states read in 3.3 s; 127 of 138
[2026-12-26T08:13:11Z] hour 2026-06-12T15: 472413051 bytes in 31.2 s, 15038 states read in 2.9 s; 128 of 138
[2026-12-26T08:13:42Z] hour 2026-06-12T16: 420532385 bytes in 28.9 s, 15162 states read in 2.6 s; 129 of 138
[2026-12-26T08:14:12Z] hour 2026-06-12T17: 400229006 bytes in 26.5 s, 15204 states read in 2.8 s; 130 of 138
[2026-12-26T08:14:40Z] hour 2026-06-12T18: 377899978 bytes in 25.5 s, 15449 states read in 2.6 s; 131 of 138
[2026-12-26T08:15:06Z] hour 2026-06-12T19: 403158013 bytes in 23.3 s, 15056 states read in 2.6 s; 132 of 138
[2026-12-26T08:15:25Z] hour 2026-06-16T14: 291475915 bytes in 18.8 s, 0 states read in 0.6 s; 133 of 138
[2026-12-26T08:15:48Z] hour 2026-06-16T15: 309151671 bytes in 22.4 s, 0 states read in 0.7 s; 134 of 138
[2026-12-26T08:16:07Z] hour 2026-06-16T16: 300296032 bytes in 18.1 s, 0 states read in 0.6 s; 135 of 138
[2026-12-26T08:16:28Z] hour 2026-06-16T17: 323060200 bytes in 20.9 s, 0 states read in 0.7 s; 136 of 138
[2026-12-26T08:16:49Z] hour 2026-06-16T18: 316449281 bytes in 19.9 s, 0 states read in 0.6 s; 137 of 138
[2026-12-26T08:17:09Z] hour 2026-06-16T19: 317568887 bytes in 19.7 s, 0 states read in 0.6 s; 138 of 138
```

### 2.5 The rebuild

```
== recensus 2026-12-26T08:17:15Z
[2026-12-26T08:17:15Z] read ledger: {"at": "2026-12-26T08:17:15Z", "at_ns": 1798273035381690640, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "recensus"}
[2026-12-26T08:17:15Z] wrote /root/tz90b-work/recensus/frame-kalshi.jsonl 592510 bytes sha256 d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e
[2026-12-26T08:17:15Z] closes: 56 files of Binance's minutes, 8 absent; 723 sessions of 14 stocks; sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T08:17:20Z] wrote /root/tz90b-work/recensus/census-kalshi.jsonl 390116 bytes sha256 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd
[2026-12-26T08:17:20Z] frame-kalshi.jsonl d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e and d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e: equal
[2026-12-26T08:17:20Z] census-kalshi.jsonl 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd and 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd: equal
[2026-12-26T08:17:20Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-26T08:17:20Z] PEAK 58068992 bytes; refused by the hooks 0; exit 0
```

### 2.6 The reading

```
== score 2026-12-26T08:17:20Z
[2026-12-26T08:17:20Z] read ledger: {"at": "2026-12-26T08:17:20Z", "at_ns": 1798273040974865843, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "score"}
[2026-12-26T08:17:21Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 742122b632002c025961fcdc5c4ee240d1a2d0bf on origin; this file 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6, committed
[2026-12-26T08:17:21Z] date 2026-04-14: 1 purchases, 1 won, money 0.2817 at one share each
[2026-12-26T08:17:21Z] date 2026-04-16: 4 purchases, 4 won, money 0.9143 at one share each
[2026-12-26T08:17:21Z] date 2026-04-20: 6 purchases, 5 won, money 0.2502 at one share each
[2026-12-26T08:17:21Z] date 2026-04-22: 5 purchases, 5 won, money 0.9506 at one share each
[2026-12-26T08:17:21Z] date 2026-04-24: 14 purchases, 11 won, money 1.1815 at one share each
[2026-12-26T08:17:21Z] date 2026-04-28: 13 purchases, 10 won, money 1.4141 at one share each
[2026-12-26T08:17:21Z] date 2026-04-30: 1 purchases, 0 won, money -0.2080 at one share each
[2026-12-26T08:17:21Z] date 2026-05-04: 2 purchases, 1 won, money -0.3810 at one share each
[2026-12-26T08:17:21Z] date 2026-05-06: 3 purchases, 2 won, money 0.5456 at one share each
[2026-12-26T08:17:21Z] date 2026-05-08: 6 purchases, 4 won, money -0.2314 at one share each
[2026-12-26T08:17:21Z] date 2026-05-12: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T08:17:21Z] date 2026-05-14: 3 purchases, 2 won, money -0.0030 at one share each
[2026-12-26T08:17:21Z] date 2026-05-18: 6 purchases, 5 won, money 1.2821 at one share each
[2026-12-26T08:17:21Z] date 2026-05-20: 5 purchases, 4 won, money 0.5398 at one share each
[2026-12-26T08:17:21Z] date 2026-05-22: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T08:17:21Z] date 2026-05-26: 2 purchases, 1 won, money -0.4304 at one share each
[2026-12-26T08:17:21Z] date 2026-05-28: 4 purchases, 3 won, money 0.3548 at one share each
[2026-12-26T08:17:21Z] date 2026-06-02: 7 purchases, 6 won, money 1.0729 at one share each
[2026-12-26T08:17:21Z] date 2026-06-04: 3 purchases, 2 won, money -0.0425 at one share each
[2026-12-26T08:17:21Z] date 2026-06-08: 6 purchases, 4 won, money -0.8553 at one share each
[2026-12-26T08:17:21Z] date 2026-06-10: 2 purchases, 2 won, money 0.6088 at one share each
[2026-12-26T08:17:21Z] date 2026-06-12: 8 purchases, 5 won, money -1.0518 at one share each
[2026-12-26T08:17:21Z] date 2026-06-16: 0 purchases, 0 won, money 0.0000 at one share each
[2026-12-26T08:17:21Z] LOOK at 101 purchases over 20 dates: 0.061318 a share, t 2.128084 against 0, 1.781026 against a cent, critical 2.433440212
[2026-12-26T08:17:21Z] wrote /root/tz90b-work/run/score.json 21125 bytes sha256 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3
[2026-12-26T08:17:21Z] READING UNDECIDABLE over 20 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT
[2026-12-26T08:17:21Z] PEAK 41271296 bytes; refused by the hooks 0; exit 0
```

### 2.7 Barred: the parts and the variants, which decide nothing

```
[2026-12-26T08:17:21Z] barred, parts: up or down: {"a_share": "0.0956", "chance": "0.766", "dates": 18, "dates_above_0": 10, "money": "4.88", "paid": "0.659", "purchases": 51, "size_median": 111, "t": "1.86", "won": 39, "worst": "-0.67"}
[2026-12-26T08:17:21Z] barred, parts: close above: {"a_share": "0.0263", "chance": "0.826", "dates": 15, "dates_above_0": 10, "money": "1.32", "paid": "0.725", "purchases": 50, "size_median": 100, "t": "0.54", "won": 38, "worst": "-1.26"}
[2026-12-26T08:17:21Z] barred, parts: 2026-04: {"a_share": "0.1087", "chance": "0.805", "dates": 7, "dates_above_0": 6, "money": "4.78", "paid": "0.700", "purchases": 44, "size_median": 100, "t": "4.94", "won": 36, "worst": "-0.21"}
[2026-12-26T08:17:21Z] barred, parts: 2026-05: {"a_share": "0.0541", "chance": "0.749", "dates": 8, "dates_above_0": 4, "money": "1.68", "paid": "0.645", "purchases": 31, "size_median": 103, "t": "1.10", "won": 22, "worst": "-0.43"}
[2026-12-26T08:17:21Z] barred, parts: 2026-06: {"a_share": "-0.0103", "chance": "0.836", "dates": 5, "dates_above_0": 2, "money": "-0.27", "paid": "0.732", "purchases": 26, "size_median": 100, "t": "-0.13", "won": 19, "worst": "-1.05"}
[2026-12-26T08:17:21Z] barred, parts: Fridays: {"a_share": "-0.0036", "chance": "0.809", "dates": 3, "dates_above_0": 1, "money": "-0.10", "paid": "0.709", "purchases": 28, "size_median": 110, "t": "-0.05", "won": 20, "worst": "-1.05"}
[2026-12-26T08:17:21Z] barred, parts: other days: {"a_share": "0.0862", "chance": "0.791", "dates": 17, "dates_above_0": 11, "money": "6.29", "paid": "0.685", "purchases": 73, "size_median": 100, "t": "2.82", "won": 57, "worst": "-0.86"}
[2026-12-26T08:17:21Z] barred, parts: three hours or more before the close: {"a_share": "0.1362", "chance": "0.836", "dates": 18, "dates_above_0": 14, "money": "8.72", "paid": "0.729", "purchases": 64, "size_median": 103, "t": "2.41", "won": 56, "worst": "-1.28"}
[2026-12-26T08:17:21Z] barred, parts: less than three: {"a_share": "-0.0683", "chance": "0.726", "dates": 19, "dates_above_0": 8, "money": "-2.53", "paid": "0.626", "purchases": 37, "size_median": 100, "t": "-1.13", "won": 21, "worst": "-1.20"}
[2026-12-26T08:17:21Z] barred, parts: asks under 0.50: {"a_share": "0.2330", "chance": "0.440", "dates": 8, "dates_above_0": 5, "money": "2.10", "paid": "0.313", "purchases": 9, "size_median": 85, "t": "1.15", "won": 5, "worst": "-0.80"}
[2026-12-26T08:17:21Z] barred, parts: asks from 0.50: {"a_share": "0.0445", "chance": "0.830", "dates": 19, "dates_above_0": 11, "money": "4.10", "paid": "0.729", "purchases": 92, "size_median": 100, "t": "1.24", "won": 72, "worst": "-1.05"}
[2026-12-26T08:17:21Z] barred, parts: fifty shares or more at the ask: {"a_share": "0.0740", "chance": "0.802", "dates": 19, "dates_above_0": 13, "money": "5.03", "paid": "0.696", "purchases": 68, "size_median": 178, "t": "1.62", "won": 53, "worst": "-1.28"}
[2026-12-26T08:17:21Z] barred, variants: the rule: {"a_share": "0.0613", "chance": "0.796", "dates": 20, "dates_above_0": 12, "money": "6.19", "paid": "0.692", "purchases": 101, "size_median": 100, "t": "2.12", "won": 77, "worst": "-1.05"}
[2026-12-26T08:17:21Z] barred, variants: an edge of 0.05: {"a_share": "0.0578", "chance": "0.797", "dates": 22, "dates_above_0": 15, "money": "10.53", "paid": "0.719", "purchases": 182, "size_median": 100, "t": "2.17", "won": 143, "worst": "-1.61"}
[2026-12-26T08:17:21Z] barred, variants: an edge of 0.09: {"a_share": "0.0397", "chance": "0.793", "dates": 19, "dates_above_0": 10, "money": "2.66", "paid": "0.667", "purchases": 67, "size_median": 100, "t": "0.84", "won": 48, "worst": "-1.29"}
[2026-12-26T08:17:21Z] barred, variants: a minute late: {"a_share": "0.1015", "chance": "0.791", "dates": 16, "dates_above_0": 11, "money": "5.68", "paid": "0.675", "purchases": 56, "size_median": 100, "t": "2.21", "won": 44, "worst": "-1.08"}
[2026-12-26T08:17:21Z] barred, variants: whether or not the ask stands: {"a_share": "0.0776", "chance": "0.795", "dates": 21, "dates_above_0": 14, "money": "8.38", "paid": "0.691", "purchases": 108, "size_median": 100, "t": "2.95", "won": 84, "worst": "-0.84"}
[2026-12-26T08:17:21Z] barred, variants: from 09:45 to 15:55: {"a_share": "0.0781", "chance": "0.787", "dates": 21, "dates_above_0": 15, "money": "9.22", "paid": "0.684", "purchases": 118, "size_median": 100, "t": "2.37", "won": 91, "worst": "-1.61"}
```

### 2.8 The second runs, and the pack

`score`'s second run: every date, barred, `LOOK` and `READING` line equal to the first's, compared by the Executor's script, so only the lines that name its file and its end stand here:

```
== score 2026-12-26T08:17:21Z
[2026-12-26T08:17:22Z] LOOK at 101 purchases over 20 dates: 0.061318 a share, t 2.128084 against 0, 1.781026 against a cent, critical 2.433440212
[2026-12-26T08:17:22Z] unchanged /root/tz90b-work/run/score.json 21125 bytes sha256 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3
[2026-12-26T08:17:22Z] READING UNDECIDABLE over 20 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT
[2026-12-26T08:17:22Z] PEAK 41267200 bytes; refused by the hooks 0; exit 0
```

`pack`, twice:

```
== pack 2026-12-26T08:17:22Z
[2026-12-26T08:17:22Z] read ledger: {"at": "2026-12-26T08:17:22Z", "at_ns": 1798273042250665739, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "pack"}
[2026-12-26T08:17:22Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 742122b632002c025961fcdc5c4ee240d1a2d0bf on origin; this file 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6, committed
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release/tz90b-frame.jsonl.gz 216166 bytes sha256 c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb
[2026-12-26T08:17:22Z] asset tz90b-frame.jsonl.gz                      216166 bytes sha256 c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release/tz90b-census.jsonl.gz 16129 bytes sha256 18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd
[2026-12-26T08:17:22Z] asset tz90b-census.jsonl.gz                      16129 bytes sha256 18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd
[2026-12-26T08:17:22Z] asset tz90b-raw-frame.jsonl.gz                 1359691 bytes sha256 270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1
[2026-12-26T08:17:22Z] asset tz90b-closes.jsonl.gz                     530196 bytes sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release/tz90b-states.jsonl.gz 13939622 bytes sha256 d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e
[2026-12-26T08:17:22Z] asset tz90b-states.jsonl.gz                   13939622 bytes sha256 d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e
[2026-12-26T08:17:22Z] asset tz90b-score.json                           21125 bytes sha256 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3
[2026-12-26T08:17:22Z] asset tz90b-rehearsal-raw-frame.jsonl.gz        921528 bytes sha256 79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release/tz90b-rehearsal-states.jsonl.gz 1813318 bytes sha256 3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d
[2026-12-26T08:17:22Z] asset tz90b-rehearsal-states.jsonl.gz          1813318 bytes sha256 3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release-set.json 1376 bytes sha256 f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406
[2026-12-26T08:17:22Z] wrote /root/tz90b-work/release-notes.md 614 bytes sha256 01e57f6461749a35122722be4e09236489b3d4ca5b1424363c29e704b5c361eb
[2026-12-26T08:17:22Z] PACK: 8 assets, 18817775 bytes, at commit 742122b632002c025961fcdc5c4ee240d1a2d0bf; set sha256 f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406
[2026-12-26T08:17:22Z] PEAK 38559744 bytes; refused by the hooks 0; exit 0
```

```
== pack 2026-12-26T08:17:22Z
[2026-12-26T08:17:22Z] read ledger: {"at": "2026-12-26T08:17:22Z", "at_ns": 1798273042932502975, "file_sha256": "908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6", "head": "742122b632002c025961fcdc5c4ee240d1a2d0bf", "mode": "pack"}
[2026-12-26T08:17:23Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 742122b632002c025961fcdc5c4ee240d1a2d0bf on origin; this file 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6, committed
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release/tz90b-frame.jsonl.gz 216166 bytes sha256 c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb
[2026-12-26T08:17:23Z] asset tz90b-frame.jsonl.gz                      216166 bytes sha256 c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release/tz90b-census.jsonl.gz 16129 bytes sha256 18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd
[2026-12-26T08:17:23Z] asset tz90b-census.jsonl.gz                      16129 bytes sha256 18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd
[2026-12-26T08:17:23Z] asset tz90b-raw-frame.jsonl.gz                 1359691 bytes sha256 270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1
[2026-12-26T08:17:23Z] asset tz90b-closes.jsonl.gz                     530196 bytes sha256 d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release/tz90b-states.jsonl.gz 13939622 bytes sha256 d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e
[2026-12-26T08:17:23Z] asset tz90b-states.jsonl.gz                   13939622 bytes sha256 d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e
[2026-12-26T08:17:23Z] asset tz90b-score.json                           21125 bytes sha256 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3
[2026-12-26T08:17:23Z] asset tz90b-rehearsal-raw-frame.jsonl.gz        921528 bytes sha256 79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release/tz90b-rehearsal-states.jsonl.gz 1813318 bytes sha256 3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d
[2026-12-26T08:17:23Z] asset tz90b-rehearsal-states.jsonl.gz          1813318 bytes sha256 3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release-set.json 1376 bytes sha256 f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406
[2026-12-26T08:17:23Z] unchanged /root/tz90b-work/release-notes.md 614 bytes sha256 01e57f6461749a35122722be4e09236489b3d4ca5b1424363c29e704b5c361eb
[2026-12-26T08:17:23Z] PACK: 8 assets, 18817775 bytes, at commit 742122b632002c025961fcdc5c4ee240d1a2d0bf; set sha256 f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406
[2026-12-26T08:17:23Z] PEAK 38424576 bytes; refused by the hooks 0; exit 0
B-RUN END exit=0 at pack
```

## 3. Publication

**The branch** `tz-90b-se0-stocks-past`, commit `742122b632002c025961fcdc5c4ee240d1a2d0bf`, one new file, byte for byte Appendix A. The deciding lines of `logs/31-branch.log`: the four hashes, `--numstat`, the push, `ls-remote` and the worktree's `HEAD`:

```
908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6  research/tz90b-se0-stocks.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  research/tz88-te0-truev.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1328	0	research/tz90b-se0-stocks.py
push exit=0
742122b632002c025961fcdc5c4ee240d1a2d0bf	refs/heads/tz-90b-se0-stocks-past
742122b632002c025961fcdc5c4ee240d1a2d0bf
```

**The pull request** #91, open, not merged; **#90 closed, unmerged,** its branch kept. `logs/31-pr.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/91
pr exit=0
✓ Closed pull request #90 (TZ-90a: SE0's gate - the daily markets on single stocks against the stocks' own prices, asks counted while the archive recorded them - research/tz90a-se0-stocks.py)
close exit=0
```

**The Release** `tz-90b-se0-inputs`, `logs/34-upload.log` and `logs/34-verify.log`, the second read with no credential, with each asset's local and downloaded hash:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-90b-se0-inputs
upload exit=0
Sat Dec 26 08:17:50 AM UTC 2026
```

```
[2026-12-26T08:19:51Z] V tz90b-frame.jsonl.gz                         api True digest sha256:c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb download True 216166 bytes
[2026-12-26T08:19:52Z] V tz90b-census.jsonl.gz                        api True digest sha256:18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd download True 16129 bytes
[2026-12-26T08:19:52Z] V tz90b-raw-frame.jsonl.gz                     api True digest sha256:270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1 download True 1359691 bytes
[2026-12-26T08:19:53Z] V tz90b-closes.jsonl.gz                        api True digest sha256:d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2 download True 530196 bytes
[2026-12-26T08:19:54Z] V tz90b-states.jsonl.gz                        api True digest sha256:d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e download True 13939622 bytes
[2026-12-26T08:19:55Z] V tz90b-score.json                             api True digest sha256:4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3 download True 21125 bytes
[2026-12-26T08:19:55Z] V tz90b-rehearsal-raw-frame.jsonl.gz           api True digest sha256:79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b download True 921528 bytes
[2026-12-26T08:19:56Z] V tz90b-rehearsal-states.jsonl.gz              api True digest sha256:3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d download True 1813318 bytes
[2026-12-26T08:19:56Z] tag tz-90b-se0-inputs on origin: [['742122b632002c025961fcdc5c4ee240d1a2d0bf', 'refs/tags/tz-90b-se0-inputs']]; the pack's commit 742122b632002c025961fcdc5c4ee240d1a2d0bf; the Release's target 742122b632002c025961fcdc5c4ee240d1a2d0bf; assets beyond the set []
[2026-12-26T08:19:56Z] wrote /root/tz90b-work/verify.json 2601 bytes sha256 43c6df4bc42954d7cf1ee7ec660b929efb6ef792b5bf4d345081bcd985fed7bb
[2026-12-26T08:19:56Z] G-UPLOAD PASS: 8 of 8 assets by name, size, state and digest; G-DOWNLOAD PASS: 8 of 8 downloads, 18817775 bytes; G-TAG PASS: tz-90b-se0-inputs at 742122b632002c025961fcdc5c4ee240d1a2d0bf
[2026-12-26T08:19:56Z] PEAK 41062400 bytes; refused by the hooks 0; exit 0
```

**The §4.2 separation self-check,** read before this report's commit:

```
$ git rev-list origin/main | grep -c 742122b632002c025961fcdc5c4ee240d1a2d0bf
0
$ git diff --name-only origin/main origin/tz-90b-se0-stocks-past
research/tz90b-se0-stocks.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`:

```
[2026-12-26T07:04:45Z] running 3430730 started 2026-12-25T19:59:25Z claude
[2026-12-26T07:04:45Z] running 3430742 started 2026-12-25T19:59:27Z claude
[2026-12-26T07:04:45Z] running 3430751 started 2026-12-25T19:59:27Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-26T07:04:45Z] running 3430777 started 2026-12-25T19:59:29Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-26T07:04:45Z] 32866568-b998-4878-857a-68e4c1d7da86 born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-26T07:04:45Z] 76321735-4daf-5544-b9d2-6009dcb6874c born 2026-12-25T19:59:30Z: live, process [3430730, 3430742, 3430751, 3430777]
[2026-12-26T07:04:45Z] d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5 born 2026-12-25T22:28:52Z: earlier
[2026-12-26T07:04:45Z] ecba897e-5527-475a-957a-cd6dc18cd2f2 born 2026-12-26T07:00:09Z: earlier
[2026-12-26T07:04:45Z] PEAK 38817792 bytes; refused by the hooks 0; exit 0
```

```
Sat Dec 26 07:05:11 AM UTC 2026
earlier: 2
[2026-12-26T07:05:12Z] reclaim: 6255 report tokens; forensic store holds 4414 files; the Release tz-90b-se0-inputs proved 0 assets
[2026-12-26T07:05:12Z] RECLAIM PASS: 4 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-90b-se0-inputs that holds them; forensic store 4414 -> 4414 files
[2026-12-26T07:05:12Z] PEAK 39964672 bytes; refused by the hooks 0; exit 0
d212a6c7-a1c1-41a7-9530-5d5fcbec3cf5 exit=1
ecba897e-5527-475a-957a-cd6dc18cd2f2 exit=1
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Sat Dec 26 08:20:03 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     227264 kB
SwapTotal:       3174396 kB
SwapFree:        2501540 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 7395405824
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4414
1
/root/btc-5m-twap       48f505f [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz90b-work/wt     742122b [tz-90b-se0-stocks-past]
```

```
742122b632002c025961fcdc5c4ee240d1a2d0bf	refs/heads/tz-90b-se0-stocks-past
742122b632002c025961fcdc5c4ee240d1a2d0bf	refs/tags/tz-90b-se0-inputs
```

### Reclaim (TZ §9)

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Sat Dec 26 08:20:12 AM UTC 2026
[2026-12-26T08:20:12Z] reclaim: 6297 report tokens; forensic store holds 4414 files; the Release tz-90b-se0-inputs proved 8 assets
[2026-12-26T08:20:12Z] reclaim: /root/tz90b-work/wt skipped: no file but its HEAD's, and HEAD 742122b632002c025961fcdc5c4ee240d1a2d0bf is its upstream's
[2026-12-26T08:20:12Z] R release d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2 /root/tz90b-work/closes.jsonl.gz is tz90b-closes.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:12Z] R copied 4b1310b557c2e31743eab9360eaa56e034216ab1f77996e3c5a8457b858b53c4 /root/btc-forensics/tz90b-work--read-ledger.jsonl
[2026-12-26T08:20:12Z] R copied 01e57f6461749a35122722be4e09236489b3d4ca5b1424363c29e704b5c361eb /root/btc-forensics/tz90b-work--release-notes.md
[2026-12-26T08:20:12Z] R copied f4fa64454a850efcb1afe8b8b7cac721c26d2a7c0bb0e4d56b0702987eb9d406 /root/btc-forensics/tz90b-work--release-set.json
[2026-12-26T08:20:12Z] R copied eac409cb9c4c0d3960d7de773f19df04f9f9cd3e95baac88081e5325e3de15db /root/btc-forensics/tz90b-work--state.json
[2026-12-26T08:20:12Z] R copied 43c6df4bc42954d7cf1ee7ec660b929efb6ef792b5bf4d345081bcd985fed7bb /root/btc-forensics/tz90b-work--verify.json
[2026-12-26T08:20:12Z] R copied e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 /root/btc-forensics/tz90b-work--lib--duckdb--py.typed
[2026-12-26T08:20:13Z] R copied ee1c2a0d760053024ebe18512dc0c9136435960ad3426340de1169bd4ce66b08 /root/btc-forensics/tz90b-work--logs--00-ready.log
[2026-12-26T08:20:13Z] R copied f28fbe9d340c7123a3c1899c5ac9c01778ef02225d229fbc846926d9106e0905 /root/btc-forensics/tz90b-work--logs--01-library.log
[2026-12-26T08:20:13Z] R copied fffd2b7d78f69758989ec97ec60d92029f190d931a1ecc71b92efaf9afd87e54 /root/btc-forensics/tz90b-work--logs--01-selftest.log
[2026-12-26T08:20:13Z] R copied 9482332932044433573d35740d45c1e938f9f7e4333ae0209e3909b01dd51032 /root/btc-forensics/tz90b-work--logs--01-stage.log
[2026-12-26T08:20:13Z] R copied 35e2520a19a4cd3592d92950d42ca196fc0a43d3ff19a45ee9ad4868fec0248e /root/btc-forensics/tz90b-work--logs--02-fingerprint.log
[2026-12-26T08:20:13Z] R copied baf293bf84ba4aaa6d2ea7aba074ac15364acf961e24f6eeeb6ce2515d647374 /root/btc-forensics/tz90b-work--logs--03-host-gate.log
[2026-12-26T08:20:13Z] R copied 178834f803221537bf956d180d77274217c236627f4cc8595137fb648c7136de /root/btc-forensics/tz90b-work--logs--05-number.log
[2026-12-26T08:20:13Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz90b-work--logs--05-refs.log
[2026-12-26T08:20:13Z] R copied 520deeae2eb2d0f1f656b2e4c1e6cc0f80db8d52fdd8e162b182bfa0dd75894f /root/btc-forensics/tz90b-work--logs--31-branch.log
[2026-12-26T08:20:13Z] R copied 58f80296c4546b0f49073c2bd4f5ae56e9b86398354205ae785b515a86d43590 /root/btc-forensics/tz90b-work--logs--31-pr.log
[2026-12-26T08:20:13Z] R copied 2cde3dda5b94de4485057264cd18f0f4c5f49003b471a00b4a7e41eeb24ced9b /root/btc-forensics/tz90b-work--logs--32-reclaim-scratch.log
[2026-12-26T08:20:13Z] R copied c4c37dcbd6d6720613d0a18aa7c0091e1a356716242342ce1d5096d96a3922a7 /root/btc-forensics/tz90b-work--logs--32-scratch.log
[2026-12-26T08:20:13Z] R copied 3cc1dd5a059bd1ed3d2e30902824c09c1a93a231fb054e5c8af31af2a7c52ff6 /root/btc-forensics/tz90b-work--logs--33-run.log
[2026-12-26T08:20:13Z] R copied d4304aeac6aa83bbcd0f4f3ea30c4cacf9d6fe3d3ffeccd567850613d353c05e /root/btc-forensics/tz90b-work--logs--34-upload.log
[2026-12-26T08:20:13Z] R copied a995cdf07ca5d3926baa91aa2bf6f784d6b8fa225335d0fcccc3b00d4cd03186 /root/btc-forensics/tz90b-work--logs--34-verify.log
[2026-12-26T08:20:13Z] R copied fc23bbf5eb38e28a75e27fe095ea395b287eca362a635ab908150b7e5bc21995 /root/btc-forensics/tz90b-work--logs--35-host.log
[2026-12-26T08:20:13Z] R copied 42af9fed0cad31a4c8a5d03be3b4fbc51c8d50e5b63c9bb7b4eadb16b9ce2ca0 /root/btc-forensics/tz90b-work--logs--35-refs.log
[2026-12-26T08:20:13Z] R copied 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd /root/btc-forensics/tz90b-work--recensus--census-kalshi.jsonl
[2026-12-26T08:20:13Z] R copied d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e /root/btc-forensics/tz90b-work--recensus--frame-kalshi.jsonl
[2026-12-26T08:20:13Z] R copied 91368416228ad0261e726e2d4dccd1a78a490f5738f68d10cc27e1ced4ad7880 /root/btc-forensics/tz90b-work--rehearsal--census-kalshi.jsonl
[2026-12-26T08:20:13Z] R copied 92def8f2f7dbf02e8dfe90574382264b9bfd221d6d350d5ae2640dc72554b76c /root/btc-forensics/tz90b-work--rehearsal--frame-kalshi.jsonl
[2026-12-26T08:20:13Z] R release 79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b /root/tz90b-work/rehearsal/raw-frame-kalshi.jsonl.gz is tz90b-rehearsal-raw-frame.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R copied 63e42bb073e9f0690b5dd818122fd71ad7abbae976a6d45d6d6b2382a05e8ab4 /root/btc-forensics/tz90b-work--rehearsal--raw-frame-kalshi.jsonl.gz.idx
[2026-12-26T08:20:13Z] R copied fe03eed5d1a9cb73b604df84de59c74dc21790a317e2a68a39c7d5764d78d4b2 /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied 4bb3418cba45d3b115b7f34e157090387788f6977358d8e9ff12f0d4d1764621 /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied 8c56f1b1a3be026edb6bbdcabb36641c36e16259b0bd03cd390470f53af7f43c /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 25c7c80d8a5d633949d4b18cdd00033b73dac8f2e2fb664e6ad27aaff5b7aa28 /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied ebe6af544a464dd5641cd399e8839c180cf37c3919c20a74955d998607447ea6 /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied ffae32924e1dbacdc13c5520e1a98725456ef8baf4351139ace4ed5099bfeae6 /root/btc-forensics/tz90b-work--rehearsal--states--2026-04-27T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 84fee28eb4602a07ee71fcc455b1123fa8c97ea674ce75a16f696e07e50cd928 /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied e20eed21313e2c9306c2f43666e8ed103b856b39d3bee60d2e67e37fdcd42e1a /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied 760a879a7b6c7f9de9093444a487b57ff66dc42a061658d6baee1fd5b47f9ea7 /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 36ca8e80c8c8cfee3d908b7f301a37ca5b0e643efeb338db28e22502b5571c37 /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied c94c62224b2b56c586345f3d47a2a48b0e35c4c60d0cb1754ce029499c66983a /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied 510d1c05772d557b58daafaa5b9a929a3ef30a6b1b4ab16f2ae051faed89e8bb /root/btc-forensics/tz90b-work--rehearsal--states--2026-06-05T19.jsonl.gz
[2026-12-26T08:20:13Z] R release 18dabe325de695c443054e1ca390e95f3356be0bea5045f57af061361cbca2dd /root/tz90b-work/release/tz90b-census.jsonl.gz is tz90b-census.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release d203946a684a98674895f89a8fbfcd51df48d0a87c65c610d04438b1ffbc77f2 /root/tz90b-work/release/tz90b-closes.jsonl.gz is tz90b-closes.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release c11bd65fba9129ba8b7721ee4014b87d7d0f82f9418b0fb76797c4edbb7830cb /root/tz90b-work/release/tz90b-frame.jsonl.gz is tz90b-frame.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release 270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1 /root/tz90b-work/release/tz90b-raw-frame.jsonl.gz is tz90b-raw-frame.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release 79367e69a5b9bf419ee3d9ace589ecffc077d0c8a06bf038ec6388dc2025300b /root/tz90b-work/release/tz90b-rehearsal-raw-frame.jsonl.gz is tz90b-rehearsal-raw-frame.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release 3b216323d077d41bb73576783db82058611ca7291d24008b11aac3528977172d /root/tz90b-work/release/tz90b-rehearsal-states.jsonl.gz is tz90b-rehearsal-states.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3 /root/tz90b-work/release/tz90b-score.json is tz90b-score.json of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R release d6a2e849b5b5de8d6c4b03ac598a1ddb0b24f96796d3126f0023701f54c6706e /root/tz90b-work/release/tz90b-states.jsonl.gz is tz90b-states.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R copied 2d2c85aaab251fc469fcfa922aea254a19e8521b40d68cf597e3714c72af11cd /root/btc-forensics/tz90b-work--run--census-kalshi.jsonl
[2026-12-26T08:20:13Z] R copied d38b23f69708f6e2787423c3623e875aca8aabd99f3ac575a5e106a1cf3a464e /root/btc-forensics/tz90b-work--run--frame-kalshi.jsonl
[2026-12-26T08:20:13Z] R release 270cbcb930c5a6a50b5cc836b5be6846843159c9ebc02bddd418668b19bd8ba1 /root/tz90b-work/run/raw-frame-kalshi.jsonl.gz is tz90b-raw-frame.jsonl.gz of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R copied d85f30534c0f3f5f67ecd48bd7934f61d8966712f60f13654b0ddb867e32f8f3 /root/btc-forensics/tz90b-work--run--raw-frame-kalshi.jsonl.gz.idx
[2026-12-26T08:20:13Z] R release 4d9ba1d4bfe1e1de981944d00f7fd656ec6a4b2b328199aa220aa9c581de1bc3 /root/tz90b-work/run/score.json is tz90b-score.json of tz-90b-se0-inputs
[2026-12-26T08:20:13Z] R copied 2766ff15ef2449a8c2e7e015f9684104bbf7c687b64298c58ab75ae4c605971c /root/btc-forensics/tz90b-work--run--states--2026-04-14T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied dcb5777afd45e2cc12cddcf331c745c0ecea002ffa9a5679c40a74f9a56b3baa /root/btc-forensics/tz90b-work--run--states--2026-04-14T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied d9dabb8d539a0db34c773e5d69d93349c0fd3baab7b5806a6dff31ca801b52ae /root/btc-forensics/tz90b-work--run--states--2026-04-14T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied c35edd94cb54785c27c024714649dfbb02089db48ca59cdfc12355eb4abcc6a4 /root/btc-forensics/tz90b-work--run--states--2026-04-14T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied daf83409b1edb266a37d7b1b27dd927034c9fc826772a82a0892f107094931ad /root/btc-forensics/tz90b-work--run--states--2026-04-14T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied fcb24b54f7de69b06e536ec5a44809b3deb195d0160a0b2a0135aebfd43fb097 /root/btc-forensics/tz90b-work--run--states--2026-04-14T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied e4a20969d5ac2009bd95c2913ab80249d4c917bbb6adf5d4c3988e503aa02443 /root/btc-forensics/tz90b-work--run--states--2026-04-16T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9332e2a0576db36ee796657fbac46b8fce98808ab1656f9c09c3eb2a1d07e531 /root/btc-forensics/tz90b-work--run--states--2026-04-16T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied 50b3f082c9cdcf0fd86058a2e93b9833e4dc3702ae7b26f93df178484872683e /root/btc-forensics/tz90b-work--run--states--2026-04-16T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 867d483556b13360c4a73d2ea1cc19921bbbc75edda0bce3fa604866938b62ac /root/btc-forensics/tz90b-work--run--states--2026-04-16T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 993cb54d86508e09b26d83aa46633b6654eb9c8d1d59fa425aa7911b4ea37fd9 /root/btc-forensics/tz90b-work--run--states--2026-04-16T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied b868429d982162a447d992a96a5ae95aca3d9fde37973684795e846d231c23d5 /root/btc-forensics/tz90b-work--run--states--2026-04-16T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2f26f54141f71cecf0735d32260d5340054de9f36c17385eea5cbf90e1c17f4b /root/btc-forensics/tz90b-work--run--states--2026-04-20T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied d23302e47e6505dc7552290213342237125aed76d23401bf30a6d1bf8522f196 /root/btc-forensics/tz90b-work--run--states--2026-04-20T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2f37b9725fd4c3a902e2eda41722d80af59695ad9edfafc6b48c657875d167cf /root/btc-forensics/tz90b-work--run--states--2026-04-20T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied f9b8a8a28c59d72bcf5013fe7902b372711cdf25a3f56c7335ffd8966dab1593 /root/btc-forensics/tz90b-work--run--states--2026-04-20T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9c311ec81417467554754839fbc09b0fb780507a598ca01f3926cf5c1f4919a8 /root/btc-forensics/tz90b-work--run--states--2026-04-20T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied b5cba074d36df50b111519e13feb126da61f343c9cd449be30f15cc2838648a7 /root/btc-forensics/tz90b-work--run--states--2026-04-20T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2b9d46f6b2d2da66f583916c8ce1af69ef22342e20e167bedbcf8972d441c634 /root/btc-forensics/tz90b-work--run--states--2026-04-22T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2206899e3f4191bab7a087a2473209105499e7054590c142c2e8d1d40b323d32 /root/btc-forensics/tz90b-work--run--states--2026-04-22T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied faf4d2a28f7b167078631b146c9d20d015e649c9642d5571a2786c50e9b1a93d /root/btc-forensics/tz90b-work--run--states--2026-04-22T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 19c04c639bdaa7ee1698736fa065100aace08c66d407c611fdc30dd2d6bce145 /root/btc-forensics/tz90b-work--run--states--2026-04-22T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9fb223f5a5a55630a9a88094c7010ff37df03288dbc4ac6527984a7046432fb9 /root/btc-forensics/tz90b-work--run--states--2026-04-22T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied 56f5c39142180f477eb92190a58c2dc782ad381cc2868ee089f21ca8d19171b5 /root/btc-forensics/tz90b-work--run--states--2026-04-22T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 0691a3ebe6d0ea0432e3576ea38b1adee53094787a940a0bcf1629686d7cc8c6 /root/btc-forensics/tz90b-work--run--states--2026-04-24T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied cd1813c7fdaab63a99419eece9d76ae571b7d5b82d9e92d97c0bc64de6203764 /root/btc-forensics/tz90b-work--run--states--2026-04-24T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied a4a2b968f1987e2de42c9b4dd1335c1837f485049345631a97f1fa7b6d8c8ea3 /root/btc-forensics/tz90b-work--run--states--2026-04-24T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9674dc541093a6e50cb5ef2c69f801dbc249d4b352db2997a81ba940dde21161 /root/btc-forensics/tz90b-work--run--states--2026-04-24T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 1221bfc7b2634a280094a5d565f16c2e685a872bc2989244586c2aceb49197c9 /root/btc-forensics/tz90b-work--run--states--2026-04-24T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9afd59511dcdf1f5c3ebf077c9a6bbbb0e25c97d28c29e1845dd3aab7a30620a /root/btc-forensics/tz90b-work--run--states--2026-04-24T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2b4780cc1104d234edf0e6f5543d9bbb653e5ac017608a6ea3ab7cfc4f4beb0b /root/btc-forensics/tz90b-work--run--states--2026-04-28T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied 9880e37899df3e80765b20b0dd9c897586be5f37acd3b69e5bb95a11ac83f551 /root/btc-forensics/tz90b-work--run--states--2026-04-28T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied c1a5395b25997b05c92edbae6372fa8eafe9b57ae2cc25025f1f9f519beccb96 /root/btc-forensics/tz90b-work--run--states--2026-04-28T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied b9106fe0d47bff3060716bc0e551aea2a0fa8ea988af72e135739e7c4de55df3 /root/btc-forensics/tz90b-work--run--states--2026-04-28T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 57f361d7e46febc3e3c97f5fbdce544b95380e199967792d5a3d74ba2ea138ac /root/btc-forensics/tz90b-work--run--states--2026-04-28T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied 42c7b9b53218f2316055178a7c17b330cbbd12ae82b0f2ffad2cacc69a845f6c /root/btc-forensics/tz90b-work--run--states--2026-04-28T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied fb76594e70baa8043f75e5a5f17f44dca9567b78af590a9bbd21df5bea648d17 /root/btc-forensics/tz90b-work--run--states--2026-04-30T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied be3525d0a179756ae18c493507bb263df27e7c8953d65b79d57bb8801f45b051 /root/btc-forensics/tz90b-work--run--states--2026-04-30T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied 0de6a61bb18d161c644fc7eb9643b41d8badca585d58d289c686305c01d7d08e /root/btc-forensics/tz90b-work--run--states--2026-04-30T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied 796cd9619889e7ad30546d819f1008503255241a8a0792b47311e96dcfee99c7 /root/btc-forensics/tz90b-work--run--states--2026-04-30T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 027b0c83b27f7831a633848eb0dff10bab879e75244d606915df279487dc4544 /root/btc-forensics/tz90b-work--run--states--2026-04-30T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied 2529911404f9f1c246432d3a40d3e1aed89ab6f3b6d64fbf99139b8e5f207c69 /root/btc-forensics/tz90b-work--run--states--2026-04-30T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 3f75d0f7ac0a795454fca3ad4d923567abb9214f228a74a5492f47d4876c2233 /root/btc-forensics/tz90b-work--run--states--2026-05-04T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied c1a5e7e0b0b3ab2809143642665ec71a9be768b62e8b296ced29c5c89e8c31e3 /root/btc-forensics/tz90b-work--run--states--2026-05-04T15.jsonl.gz
[2026-12-26T08:20:13Z] R copied c2b64c55d36fa278469fa9c976034786923f584e492ad1b25203badf8f5be896 /root/btc-forensics/tz90b-work--run--states--2026-05-04T16.jsonl.gz
[2026-12-26T08:20:13Z] R copied d42bb450094f33f5a6f0c4d02e4c64bc536bce1f181d7416550f9e4300f185c7 /root/btc-forensics/tz90b-work--run--states--2026-05-04T17.jsonl.gz
[2026-12-26T08:20:13Z] R copied 5f1700cfce96fbb8caeb511f0c3ee2804ed5f46324d2a1cfccacac4aba139725 /root/btc-forensics/tz90b-work--run--states--2026-05-04T18.jsonl.gz
[2026-12-26T08:20:13Z] R copied b98d45320a35255db8b781e72a5c2c112357fc0d13b56f9f6b6845e08d59aabc /root/btc-forensics/tz90b-work--run--states--2026-05-04T19.jsonl.gz
[2026-12-26T08:20:13Z] R copied 417cba315960ebc6898bdfef8d7205dff06d2a6ab6b7f3e2346218779bf78055 /root/btc-forensics/tz90b-work--run--states--2026-05-06T14.jsonl.gz
[2026-12-26T08:20:13Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz90b-work--stage--research--tz56-k0-favourite.py
[2026-12-26T08:20:13Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz90b-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-26T08:20:13Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz90b-work--stage--research--tz88-te0-truev.py
[2026-12-26T08:20:13Z] R copied 908e2dd48d0de0ecfacbab961307a4c4b4312f5b267c6b29568c8fa8671755d6 /root/btc-forensics/tz90b-work--stage--research--tz90b-se0-stocks.py
[2026-12-26T08:20:13Z] RECLAIM PASS: 264 files considered, 108 named by a report, 0 kept by name, 96 copied, 0 already held, 12 left to the Release tz-90b-se0-inputs that holds them; forensic store 4414 -> 4510 files
[2026-12-26T08:20:13Z] PEAK 40996864 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Sat Dec 26 08:20:24 AM UTC 2026
tz90b-work exit=1
/root/btc-forensics/tz90a-work--hour.parquet: OK
hour exit=1
/root/btc-5m-twap       48f505f [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

## 4. Gate

The gate, quoted from TZ §1.4: «EARN — the t against `0` is at least the critical value for `n` dates … NO EARN — otherwise, where the t against one cent a share is at most its negative. UNDECIDABLE — neither».

**The deciding numbers:** over `20` dates the t against `0` is `2.128`, under the critical `2.433`: not EARN. The t against a cent is `1.781`, not at most `−2.433`: not NO EARN. **UNDECIDABLE.** The money is `0.061` a share, two cents or more, so the decision is §1.6's second row: `A PAPER RUN ON TODAY'S BOOKS COMES NEXT`.

| gate | what the log says | result |
|---|---|---|
| §0 | `ready=1`; four stage lines; `LIBRARY PASS`; `SELFTEST PASS: 40 checks`; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | PASS |
| G-REHEARSAL | `6 of 6 figures equal` | PASS |
| G-FRAME | `1590 markets over 23 dates` | PASS |
| G-CENSUS | `1590 markets over 23 dates, every hour of the archive read` | PASS |
| DETERMINISM | `2 of 2 files rebuilt`; `score`'s and `pack`'s second runs `unchanged` | PASS |
| the reading | `READING UNDECIDABLE over 20 dates; A PAPER RUN ON TODAY'S BOOKS COMES NEXT` | valid |
| G-UPLOAD, G-DOWNLOAD, G-TAG | `8 of 8`, `8 of 8`, the tag at the pack's commit | PASS |

**§1.8's row the run took:** `B-RUN END exit=0` — the reading is made, whatever it says; §3.4 on.

## 5. Validation

### V1 — §0.0 and §0.1

`ready=1`; 4 of 4 files at §0.1's lines, bytes and SHA-256. The hashes are asserted by the script; the lines and bytes were compared by the Executor.

### V2 — the library and the self-test

`LIBRARY PASS`; `40` checks, `exit 0`. Asserted.

### V3 — the fingerprint

Anchors 6 of 6, 4 re-derived; 125 rows, frozen 122 of 122 equal; revision `2026-12-26-b`. Asserted.

### V4 — §0.3 and §0.5

6 of 6 host conditions; `NUMBER PASS - 2 of 2`, asserted by the mode; no ref. The host conditions and the refs were compared by the Executor from the logs; `rehearse`, `frame` and `census` asserted the disk and the memory again.

### V5 — §3.1

4 of 4 hashes; one file, `1328` and `0`; the push read on `origin`; #91 opened, `pr exit=0`; #90 closed, `close exit=0`. The commit on `origin` is asserted by `score`'s label gate; the rest was compared from the logs.

### V6 — B-RUN

4 of 4 gates from G-REHEARSAL to DETERMINISM, and the reading made; the second runs `unchanged`; `B-RUN END exit=0 at pack`. Asserted.

### V7 — `score`'s dates

23 of 23 lines, in date order, each with its purchases; three dates hold none: 2026-05-12, 2026-05-22 and 2026-06-16. Read, not asserted.

### V8 — §3.4

`upload exit=0`; 8 of 8 twice; `G-TAG PASS`. Asserted by `verify`.

### V9 — every mode

Every `PEAK` under `157,499,106`, no hook refused anything. Recorded, not asserted. `reclaim`'s own two lines stand in §3.

| mode | PEAK, bytes | refused | exit |
|---|---|---|---|
| `selftest` | 116,776,960 | 0 | 0 |
| `library` | 81,825,792 | 0 | 0 |
| `fingerprint` | 42,176,512 | 0 | 0 |
| `number` | 38,772,736 | 0 | 0 |
| `scratch` | 38,817,792 | 0 | 0 |
| `rehearse` | 114,053,120 | 0 | 0 |
| `frame` | 42,659,840 | 0 | 0 |
| `census` | 110,956,544 | 0 | 0 |
| `recensus` | 58,068,992 | 0 | 0 |
| `score` | 41,271,296 | 0 | 0 |
| `score` | 41,267,200 | 0 | 0 |
| `pack` | 38,559,744 | 0 | 0 |
| `pack` | 38,424,576 | 0 | 0 |
| `verify` | 41,062,400 | 0 | 0 |

### V10 — §9

`RECLAIM PASS`, asserted by the mode; `tz90b-work exit=1`; the stopped hour's file `OK`, then `hour exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone. The last three were read from the block's output.

## 6. What could not be implemented as written

No gate, figure or term of the rule was touched. Four small departures and one observation, none of which reaches a measurement:

1. **The commit** carries a second `-m`, Claude Code's `Co-Authored-By` line, as TZ-90's and TZ-90a's did; the subject is the TZ's.
2. **#91's body** was set through `gh api` after `--fill`; the title is the commit's.
3. **The comment that closed #90** carries, under the TZ's sentence, a footer naming Claude Code, by the session's standing instruction.
4. **`logs/31-branch.log`** was written through a filter that would mask a credential in a URL.
5. **The two directories B-RECLAIM-SCRATCH removed came back empty.** `test -e` printed `exit=1` for both; within the same second, 07:05:12 UTC, both names were born again, each holding an empty `started` directory and nothing else. That the running Claude Code process made them again is an inference, not a measurement. They were not removed a second time: the TZ gives the block once.
