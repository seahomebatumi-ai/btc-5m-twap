# TZ-84 report — the live units' records, published every day: **G-FIRST PASS, 4 of 4 sources** — the timer's first run published GF1's, WX2's, KM1's and WX1's records to 2026-12-22 in the public Release `live-records-2026-12`; the service runs on

**For the Boss, first:**

1. **The robots' records are public every morning from this day on.** The first set, to 2026-12-22, is in the Release `live-records-2026-12`; the next run is due at 00:41:20 UTC on 2026-12-24.
2. **No robot was touched:** GF1, WX2, KM1, WX1, the advisor and the liquidation guard run in the same processes as before, with no restart.
3. **Your next action:** send `DONE TZ-84` to the Architect. Pull request #84 waits, unmerged, for his verdict.

**Executed** 2026-12-23 on the capture host, `ready=1` at 22:26:26 UTC and again, into the log, at 22:26:31. **Executor model:** Claude Opus 5.6, the first the TZ names; the session's record gives it as set and as last served at the start.

## 0. Fingerprint

**Map revision read:** `2026-12-23-d`, the one required. **Anchors read from map §0, each the TZ's:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`. Primary checkout at `origin/main` `31a1926c0f77d705298b42bdc72514125a93335b`.

```
[2026-12-23T22:26:40Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-23T22:26:40Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-23T22:26:40Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-23T22:26:40Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-23T22:26:40Z] FINGERPRINT PASS: revision 2026-12-23-d; anchors 6 of 6, 4 re-derived; rows 116: frozen 113 of 113 equal, tracked 2, reported 1
```

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,379 | 629,416 | reported | `dad84e00aa94d40d3b54b5ea0f4528e65095091fc9621bcca0954c0cef74ebf1` |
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
| `research/tz83a-eq0-quakes.py` | 303 | 15,682 | frozen equal | `bd3946d673468a705ad9cbc30d66bcfbb7a8727b179a0c62b091b99640130d52` |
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

**Readiness and stage** (`logs/00-ready.log`, `logs/01-stage.log`):

```
ready=1 ; map ['2026-12-23-d']; 8232747008 bytes free on /var/lib, 5661691000 needed; MemAvailable 179785728, 121940000 needed; 2026-12-23T22:26:31Z
/root/tz84-work/stage/deploy/systemd/live-records.service 23 990 8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332
/root/tz84-work/stage/deploy/systemd/live-records.timer 14 495 8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db
/root/tz84-work/stage/research/tz27-pairbook-archive.py 2078 106284 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673
/root/tz84-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz84-work/stage/research/tz84-live-records.py 1170 60073 332d304d56223a3de7e9b7c8e860dd6f2c1a1c088013030095ef0de3cfa93543
```

**The self-tests** (`logs/01-selftest.log`, its result lines; `logs/01-selftest-live.log`, whole):

```
[2026-12-23T22:26:32Z] SELFTEST PASS: 60 checks
selftest exit=0
[2026-12-23T22:26:34Z] SELFTEST PASS: 67 of 67 checks
selftest-k0 exit=0
Wed Dec 23 10:26:51 PM UTC 2026
[2026-12-23T22:26:52Z] SELFTEST PASS: 20 checks of the exporter
live exit=0
```

**The capture host** (`logs/03-host-gate.log`), first read:

```
Wed Dec 23 10:26:40 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     160140 kB
SwapTotal:       3174396 kB
SwapFree:        2458084 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8232370176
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
12806822	/var/lib/wx1-paper
4114
1
/root/btc-5m-twap       31a1926 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/a2b39010-f43f-473e-ba99-bd2c8c601a2e/scratchpad
total 32
drwx------  6 root root  4096 Dec 23 22:25 .
drwx------ 57 root root 12288 Dec 23 06:26 ..
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  4 root root  4096 Dec 23 19:42 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
drwx------  4 root root  4096 Dec 23 22:26 a2b39010-f43f-473e-ba99-bd2c8c601a2e
```

**The Kalshi host** (`logs/03-kalshi-host.log`), both reads, §0.3's and §3.6's:

```
Wed Dec 23 10:26:41 PM UTC 2026
kalshi-host identity exit=0
3.12.3
7236157440
MemAvailable:     389636 kB
MainPID=1943428
NRestarts=0
Id=gf1-bot.service
ActiveState=active
SubState=running

MainPID=2629106
NRestarts=0
Id=wx2-bot.service
ActiveState=active
SubState=running

MainPID=1583591
NRestarts=0
Id=km1-bot.service
ActiveState=active
SubState=running
ssh exit=0
Wed Dec 23 10:31:42 PM UTC 2026
kalshi-host identity exit=0
3.12.3
7236091904
MemAvailable:     366580 kB
MainPID=1943428
NRestarts=0
Id=gf1-bot.service
ActiveState=active
SubState=running

MainPID=2629106
NRestarts=0
Id=wx2-bot.service
ActiveState=active
SubState=running

MainPID=1583591
NRestarts=0
Id=km1-bot.service
ActiveState=active
SubState=running
ssh exit=0
```

**The number and the refs** (`logs/05-number.log`, `logs/05-refs.log`):

```
[2026-12-23T22:26:52Z] origin/main 31a1926c0f77d705298b42bdc72514125a93335b: 197 paths under CryptoTZ/ and CryptoReports/; of the number TZ-84-: ['CryptoTZ/TZ-84-live-records.md'] and []
[2026-12-23T22:26:52Z] NUMBER PASS - 2 of 2
refs exit=0
```

**What the service read:** the sources of TZ §1.2, by its first run alone; their lines and bytes are §2.2's. No dataset was collected again and no venue was asked for anything.

**The run's logs**, each kept in the forensic store as `tz84-work--logs--<name>` (§7):

| log | bytes | SHA-256 |
|---|---|---|
| `logs/00-ready.log` | 149 | `a2a415f08b25151bf65f02010fd4971ba89405b90895e56c72295380f573be23` |
| `logs/01-selftest.log` | 1,847 | `dc81128f8098366dfe939696bb871d067d4ebf1db81a209d3aad98d72a5d21ea` |
| `logs/01-selftest-live.log` | 108 | `e9d3fbbd7da3517386a5ca5fe454c1633dcae1ecfaa5fa70a8c9a877562601a0` |
| `logs/01-stage.log` | 648 | `6610d4210d6da09fb523aaa2abcb212adb2dd3e2d26c264e4e866510a2081fe5` |
| `logs/02-fingerprint.log` | 21,295 | `550bca12cc284b2bdfc7976e0ad14e4085dba4ed5b867cb172f64eb4eca4f448` |
| `logs/03-host-gate.log` | 1,140 | `9e1a556f51e3b9182fd61138d247e37a348fbfcccbec1149cf4415dd281aad0a` |
| `logs/03-kalshi-host.log` | 736 | `bf4dafec397432f1d12827cdf99899f6d22033c1cd40618e57532ecd85e0933b` |
| `logs/05-number.log` | 231 | `0fea0b097334eb90a4a104f5decb77eb58656bcd89412ef37efc4344bb91a471` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 2,128 | `102e65db6b671ca713a9eb6e2b2d6010b1ef580ee73d6eab948fef5c50a24410` |
| `logs/31-pr.log` | 66 | `3e1e7eb308e3fe253ba712b058f53487ed0b3b01f4b09f7c5c5cb8d76d2bd955` |
| `logs/32-reclaim-scratch.log` | 436 | `4467aeee733f2145df86ba51e840217cf7cae456c776b0d58f13e92243117726` |
| `logs/32-scratch.log` | 783 | `2937c391d3b82848fce0c572182e6e352d2f6fae0becf94968804c7fda3d3b21` |
| `logs/33-probe.log` | 1,222 | `eac664f7e1758346229c8e7f9656b8dba0d93a175804c0f58446667cf7684aeb` |
| `logs/34-deploy.log` | 949 | `2ab0378ee60e83a2efa1252e534e7e642f8814061cbd7a1918d2faa2922ff243` |
| `logs/35-first.log` | 7,387 | `3af8c806c751ca9374c60ed3f7b42e0b99ec6ad3e34b07e1a4ca2427cc8faa35` |
| `logs/36-host.log` | 693 | `e063759ff2a300b52dace4bcb8c97d76824a5cb63588b00e84af587747132e09` |
| `logs/36-refs.log` | 143 | `35d7f29df95e57ba81d97143e90b51f1824128ba4ee27bc43767c965541365e6` |

## 2. Measurements

### 2.1 The probe (`logs/33-probe.log`)

```
[2026-12-23T22:27:31Z] P-SSH PASS: {"free": 7236145152, "gf1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Mon 2026-12-21 15:01:11 UTC", "MainPID": "1943428", "MemoryCurrent": "19333120", "MemoryPeak": "46628864", "NRestarts": "0", "SubState": "running"}, "k2-bot.service": {"ActiveState": "failed", "ExecMainStartTimestamp": "Wed 2026-12-02 06:09:27 UTC", "MainPID": "0", "MemoryCurrent": "[not set]", "MemoryPeak": "0", "NRestarts": "0", "SubState": "failed"}, "kalshi-attest.timer": {"ActiveState": "active", "SubState": "waiting"}, "km1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Sun 2026-12-20 17:46:21 UTC", "MainPID": "1583591", "MemoryCurrent": "88498176", "MemoryPeak": "184991744", "NRestarts": "0", "SubState": "running"}, "mem": 383938560, "up": 2192631.24, "wx2-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Wed 2026-12-23 07:04:43 UTC", "MainPID": "2629106", "MemoryCurrent": "69287936", "MemoryPeak": "85114880", "NRestarts": "0", "SubState": "running"}}
[2026-12-23T22:27:32Z] P-TOKEN PASS: the repository answers, push allowed
[2026-12-23T22:27:32Z] P-DOWNLOAD PASS: tz83-rehearsal-answers.jsonl.gz at its bytes and SHA-256, no credential
```

### 2.2 `first`, whole (`logs/35-first.log`)

```
Wed Dec 23 10:29:38 PM UTC 2026
[2026-12-23T22:29:39Z] NOT YET: no run began since 2026-12-23T22:27:44Z and ended with its ledger sent
first exit=3
Wed Dec 23 10:31:29 PM UTC 2026
[2026-12-23T22:31:29Z] ASSET live-records-2026-12 gf1--2026-12-22.tar.gz 108989 bytes sha256 368218d728193bacd238b336e06b6a6cea39895fa4348b2e20d17b5925997ef4; 7 files; missing []; left []; masked {'a UUID cut': 189, 'a bare hash cut': 5, 'a bot token': 0, 'a private key': 0, 'an IPv4 address': 0, 'an address or a hash cut': 0, 'chat-id': 0, 'key-id': 0, 'telegram-token': 0}; orders {'again': False, 'from': 0, 'to': 101008}
[2026-12-23T22:31:29Z] FILE gf1/journal/2026-12-21.jsonl: 1476 lines, 509692 bytes
[2026-12-23T22:31:29Z] FILE gf1/journal/2026-12-22.jsonl: 2917 lines, 773578 bytes
[2026-12-23T22:31:29Z] FILE gf1/orders.jsonl: 702 lines, 96283 bytes
[2026-12-23T22:31:29Z] FILE gf1/prove-1.json: 60 lines, 1120 bytes
[2026-12-23T22:31:29Z] FILE gf1/service.log: 7 lines, 572 bytes
[2026-12-23T22:31:29Z] FILE gf1/state.json: 24 lines, 386 bytes
[2026-12-23T22:31:29Z] FILE gf1/stops/1-drill.json: 7 lines, 114 bytes
[2026-12-23T22:31:29Z] HOST gf1: {"free": 7236124672, "gf1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Mon 2026-12-21 15:01:11 UTC", "MainPID": "1943428", "MemoryCurrent": "19333120", "MemoryPeak": "46628864", "NRestarts": "0", "SubState": "running"}, "k2-bot.service": {"ActiveState": "failed", "ExecMainStartTimestamp": "Wed 2026-12-02 06:09:27 UTC", "MainPID": "0", "MemoryCurrent": "[not set]", "MemoryPeak": "0", "NRestarts": "0", "SubState": "failed"}, "kalshi-attest.timer": {"ActiveState": "active", "SubState": "waiting"}, "km1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Sun 2026-12-20 17:46:21 UTC", "MainPID": "1583591", "MemoryCurrent": "88506368", "MemoryPeak": "184991744", "NRestarts": "0", "SubState": "running"}, "mem": 382480384, "up": 2192735.58, "wx2-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Wed 2026-12-23 07:04:43 UTC", "MainPID": "2629106", "MemoryCurrent": "69304320", "MemoryPeak": "85114880", "NRestarts": "0", "SubState": "running"}}
[2026-12-23T22:31:29Z] ASSET live-records-2026-12 wx2--2026-12-22.tar.gz 5430 bytes sha256 d17338fbb0a5367855315a6d3187a1cebbcf33a634a00130df1d6ed0b8f0af7f; 5 files; missing ['2026-12-22']; left [['account.json', 283], ['eyes', 'a directory']]; masked {'a UUID cut': 0, 'a bare hash cut': 3, 'a bot token': 0, 'a private key': 0, 'an IPv4 address': 0, 'an address or a hash cut': 26, 'chat-id': 0, 'telegram-token': 0}; orders {'again': False, 'from': 0, 'to': 12692}
[2026-12-23T22:31:29Z] FILE wx2/orders.jsonl: 49 lines, 11314 bytes
[2026-12-23T22:31:29Z] FILE wx2/prove-1.json: 87 lines, 1950 bytes
[2026-12-23T22:31:29Z] FILE wx2/service.log: 4 lines, 344 bytes
[2026-12-23T22:31:29Z] FILE wx2/state.json: 334 lines, 10004 bytes
[2026-12-23T22:31:29Z] FILE wx2/stops/1-drill.json: 7 lines, 110 bytes
[2026-12-23T22:31:29Z] HOST wx2: {"free": 7236124672, "gf1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Mon 2026-12-21 15:01:11 UTC", "MainPID": "1943428", "MemoryCurrent": "19333120", "MemoryPeak": "46628864", "NRestarts": "0", "SubState": "running"}, "k2-bot.service": {"ActiveState": "failed", "ExecMainStartTimestamp": "Wed 2026-12-02 06:09:27 UTC", "MainPID": "0", "MemoryCurrent": "[not set]", "MemoryPeak": "0", "NRestarts": "0", "SubState": "failed"}, "kalshi-attest.timer": {"ActiveState": "active", "SubState": "waiting"}, "km1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Sun 2026-12-20 17:46:21 UTC", "MainPID": "1583591", "MemoryCurrent": "88506368", "MemoryPeak": "184991744", "NRestarts": "0", "SubState": "running"}, "mem": 386269184, "up": 2192739.86, "wx2-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Wed 2026-12-23 07:04:43 UTC", "MainPID": "2629106", "MemoryCurrent": "69304320", "MemoryPeak": "85114880", "NRestarts": "0", "SubState": "running"}}
[2026-12-23T22:31:29Z] ASSET live-records-2026-12 km1--2026-12-22.tar.gz 3189085 bytes sha256 8f56e1744f0a9c5b8225f4eed3d8f68201dbdc1ae0102d0110263f931bbb9840; 15 files; missing []; left [['series.json', 172097]]; masked {'a UUID cut': 31432, 'a bare hash cut': 18, 'a bot token': 0, 'a private key': 0, 'an IPv4 address': 0, 'an address or a hash cut': 0, 'chat-id': 0, 'key-id': 0, 'telegram-token': 0}; orders {'again': False, 'from': 94477518, 'to': 112477215}
[2026-12-23T22:31:29Z] FILE km1/journal/2026-12-20.jsonl: 33524 lines, 4982605 bytes
[2026-12-23T22:31:29Z] FILE km1/journal/2026-12-21.jsonl: 26254 lines, 4231159 bytes
[2026-12-23T22:31:29Z] FILE km1/journal/2026-12-22.jsonl: 23978 lines, 3739261 bytes
[2026-12-23T22:31:29Z] FILE km1/orders.jsonl: 95572 lines, 17213897 bytes
[2026-12-23T22:31:29Z] FILE km1/prove-1.json: 77 lines, 1763 bytes
[2026-12-23T22:31:29Z] FILE km1/prove-2.json: 70 lines, 1449 bytes
[2026-12-23T22:31:29Z] FILE km1/prove-3.json: 71 lines, 1505 bytes
[2026-12-23T22:31:29Z] FILE km1/prove-4.json: 72 lines, 1473 bytes
[2026-12-23T22:31:29Z] FILE km1/service.log: 43 lines, 3581 bytes
[2026-12-23T22:31:29Z] FILE km1/state.json: 38 lines, 831 bytes
[2026-12-23T22:31:29Z] FILE km1/stops/1-drill.json: 8 lines, 220 bytes
[2026-12-23T22:31:29Z] FILE km1/stops/2-reprove.json: 8 lines, 159 bytes
[2026-12-23T22:31:29Z] FILE km1/stops/3-reprove.json: 8 lines, 159 bytes
[2026-12-23T22:31:29Z] FILE km1/stops/4-UNCONFIRMED.json: 8 lines, 234 bytes
[2026-12-23T22:31:29Z] FILE km1/stops/5-reprove.json: 8 lines, 159 bytes
[2026-12-23T22:31:29Z] HOST km1: {"free": 7236124672, "gf1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Mon 2026-12-21 15:01:11 UTC", "MainPID": "1943428", "MemoryCurrent": "18907136", "MemoryPeak": "46628864", "NRestarts": "0", "SubState": "running"}, "k2-bot.service": {"ActiveState": "failed", "ExecMainStartTimestamp": "Wed 2026-12-02 06:09:27 UTC", "MainPID": "0", "MemoryCurrent": "[not set]", "MemoryPeak": "0", "NRestarts": "0", "SubState": "failed"}, "kalshi-attest.timer": {"ActiveState": "active", "SubState": "waiting"}, "km1-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Sun 2026-12-20 17:46:21 UTC", "MainPID": "1583591", "MemoryCurrent": "88002560", "MemoryPeak": "184991744", "NRestarts": "0", "SubState": "running"}, "mem": 365977600, "up": 2192747.9, "wx2-bot.service": {"ActiveState": "active", "ExecMainStartTimestamp": "Wed 2026-12-23 07:04:43 UTC", "MainPID": "2629106", "MemoryCurrent": "68354048", "MemoryPeak": "85114880", "NRestarts": "0", "SubState": "running"}}
[2026-12-23T22:31:30Z] ASSET live-records-2026-12 wx1--2026-12-22.tar 6072320 bytes sha256 b4300930269974fe2823fa7ffc77164f7b38d564ac13c2149518e2ea042e7fa1; 1 files; missing ['20261221-00', '20261221-01', '20261221-02', '20261221-03', '20261221-04', '20261221-05', '20261221-06', '20261221-07', '20261221-08', '20261221-09', '20261221-10', '20261221-11', '20261221-12', '20261221-13', '20261221-14', '20261221-15', '20261221-16', '20261221-17', '20261221-18', '20261221-19', '20261221-20']; left None; masked None; orders None
[2026-12-23T22:31:30Z] FILE wx1: 337070 lines, 6032299 bytes
[2026-12-23T22:31:30Z] RUN began 2026-12-23T22:29:14Z, ended 2026-12-23T22:29:38Z, trigger live-records.timer, 4 of 4 done, peak 50319360 bytes
[2026-12-23T22:31:30Z] G-FIRST PASS: 4 of 4 sources
first exit=0
FIRST END exit=0
```

### 2.3 The service's own log, `/var/lib/live-records/service.log`, whole

```
[2026-12-23T22:29:14Z] DUE to 2026-12-22: gf1 wx2 km1 wx1; 8197939200 bytes free, MemAvailable 256102400
[2026-12-23T22:29:19Z] PUBLISHED gf1--2026-12-22.tar.gz 108989 bytes sha256 368218d728193bacd238b336e06b6a6cea39895fa4348b2e20d17b5925997ef4: 7 files, 5193 lines
[2026-12-23T22:29:22Z] PUBLISHED wx2--2026-12-22.tar.gz 5430 bytes sha256 d17338fbb0a5367855315a6d3187a1cebbcf33a634a00130df1d6ed0b8f0af7f: 5 files, 481 lines
[2026-12-23T22:29:34Z] PUBLISHED km1--2026-12-22.tar.gz 3189085 bytes sha256 8f56e1744f0a9c5b8225f4eed3d8f68201dbdc1ae0102d0110263f931bbb9840: 15 files, 179739 lines
[2026-12-23T22:29:38Z] PUBLISHED wx1--2026-12-22.tar 6072320 bytes sha256 b4300930269974fe2823fa7ffc77164f7b38d564ac13c2149518e2ea042e7fa1: 30 files, 337070 lines
[2026-12-23T22:29:39Z] PUBLISHED ledger--2026-12-22.jsonl 9685 bytes sha256 ea07b5cca4d9d0943cbbe2cf082ae207866517fa8dd98ca9b37e3ee6aebcaf20
[2026-12-23T22:29:39Z] RUN END: 4 of 4 due
```

### 2.4 The closing reads (`logs/36-host.log`, `logs/36-refs.log`)

```
Wed Dec 23 10:31:42 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     250668 kB
SwapTotal:       3174396 kB
SwapFree:        2427212 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8198131712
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
12969086	/var/lib/wx1-paper
4114
1
/root/btc-5m-twap       31a1926 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz84-work/wt      0e1b478 [tz-84-live-records]
0e1b478cd41a5afcfe3e13b9451342ed952fdd6e	refs/heads/tz-84-live-records
31a1926c0f77d705298b42bdc72514125a93335b	refs/tags/live-records-2026-12
```

### 2.5 The directories beside this session (`logs/32-scratch.log`, `logs/32-reclaim-scratch.log`)

```
[2026-12-23T22:27:11Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-23T22:27:11Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-23T22:27:11Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T22:27:11Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T22:27:11Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T22:27:11Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T22:27:11Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-23T19:42:17Z: earlier
Wed Dec 23 10:27:30 PM UTC 2026
earlier: 1
[2026-12-23T22:27:30Z] reclaim: 5937 report tokens; forensic store holds 4114 files; the Release live-records-2026-12 proved 0 assets
[2026-12-23T22:27:30Z] RECLAIM PASS: 20 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release live-records-2026-12 that holds them; forensic store 4114 -> 4114 files
918ac4e6-65df-4fcd-ad37-bde4653a8f3f exit=1
```

## 3. Publication

**Branch** `tz-84-live-records`, commit `0e1b478cd41a5afcfe3e13b9451342ed952fdd6e`; **pull request #84**, open, not merged (`logs/31-branch.log`, `logs/31-pr.log`):

```
Wed Dec 23 10:27:03 PM UTC 2026
Preparing worktree (new branch 'tz-84-live-records')
branch 'tz-84-live-records' set up to track 'origin/main'.
HEAD is now at 31a1926 Add files via upload
332d304d56223a3de7e9b7c8e860dd6f2c1a1c088013030095ef0de3cfa93543  research/tz84-live-records.py
8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332  deploy/systemd/live-records.service
8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db  deploy/systemd/live-records.timer
2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673  research/tz27-pairbook-archive.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
[tz-84-live-records 0e1b478] TZ-84: the live units' records, published every day - research/tz84-live-records.py, live-records.service and .timer
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 3 files changed, 1207 insertions(+)
 create mode 100644 deploy/systemd/live-records.service
 create mode 100644 deploy/systemd/live-records.timer
 create mode 100644 research/tz84-live-records.py
23	0	deploy/systemd/live-records.service
14	0	deploy/systemd/live-records.timer
1170	0	research/tz84-live-records.py
remote: 
remote: Create a pull request for 'tz-84-live-records' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-84-live-records        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-84-live-records -> tz-84-live-records
branch 'tz-84-live-records' set up to track 'origin/tz-84-live-records'.
push exit=0
0e1b478cd41a5afcfe3e13b9451342ed952fdd6e	refs/heads/tz-84-live-records
0e1b478cd41a5afcfe3e13b9451342ed952fdd6e
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/84
pr exit=0
```

**B-DEPLOY** (`logs/34-deploy.log`), whole, the Executor's own run:

```
Wed Dec 23 10:27:43 PM UTC 2026
[2026-12-23T22:27:44Z] equal 332d304d56223a3de7e9b7c8e860dd6f2c1a1c088013030095ef0de3cfa93543 /root/live-records-svc/tz84-live-records.py
[2026-12-23T22:27:44Z] equal 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 /root/live-records-svc/tz27-pairbook-archive.py
[2026-12-23T22:27:44Z] equal 8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332 /etc/systemd/system/live-records.service
[2026-12-23T22:27:44Z] equal 8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db /etc/systemd/system/live-records.timer
[2026-12-23T22:27:44Z] G-INSTALL PASS: 4 of 4; beside them nothing
Created symlink /etc/systemd/system/timers.target.wants/live-records.timer → /etc/systemd/system/live-records.timer.
since=1798064864
NextElapseUSecRealtime=Thu 2026-12-24 00:41:20 UTC
NextElapseUSecMonotonic=4month 3w 21h 4min 42.365938s
ActiveState=active
UnitFileState=enabled
B-DEPLOY END exit=0
```

**The Release** `live-records-2026-12`, made by the service, its tag at `31a1926c0f77d705298b42bdc72514125a93335b`, `main`'s head. For the four sources' assets the ledger's SHA-256, GitHub's own digest and `first`'s download with no credential are equal; so are the ledger's asset's, whose SHA-256 `first` compares and does not print:

| asset | bytes | SHA-256 |
|---|---|---|
| `gf1--2026-12-22.tar.gz` | 108,989 | `368218d728193bacd238b336e06b6a6cea39895fa4348b2e20d17b5925997ef4` |
| `wx2--2026-12-22.tar.gz` | 5,430 | `d17338fbb0a5367855315a6d3187a1cebbcf33a634a00130df1d6ed0b8f0af7f` |
| `km1--2026-12-22.tar.gz` | 3,189,085 | `8f56e1744f0a9c5b8225f4eed3d8f68201dbdc1ae0102d0110263f931bbb9840` |
| `wx1--2026-12-22.tar` | 6,072,320 | `b4300930269974fe2823fa7ffc77164f7b38d564ac13c2149518e2ea042e7fa1` |
| `ledger--2026-12-22.jsonl` | 9,685 | `ea07b5cca4d9d0943cbbe2cf082ae207866517fa8dd98ca9b37e3ee6aebcaf20` |

**The separation self-check (contract §4.2)**, run before the report's commit:

```
$ git rev-list origin/main | grep -c 0e1b478cd41a5afcfe3e13b9451342ed952fdd6e
0
$ git diff --name-only origin/main origin/tz-84-live-records
deploy/systemd/live-records.service
deploy/systemd/live-records.timer
research/tz84-live-records.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

## 4. Gate

| gate | required | read | result |
|---|---|---|---|
| §0 | `ready=1`; five lines; three self-tests; `FINGERPRINT PASS`; H1 to H4, disk, memory, KH1 to KH3; `NUMBER PASS - 2 of 2`, no ref | each of them on its first read; `60`, `67 of 67` and `20` checks; disk `8232370176` bytes, memory `160140 kB`; the Kalshi host's memory `389636 kB`; no ref printed | **PASS** |
| **P** | `P-SSH`, `P-TOKEN`, `P-DOWNLOAD` | `3` of `3` PASS | **PASS** |
| **G-INSTALL** | `4 of 4`, nothing beside | `4 of 4`; beside them nothing | **PASS** |
| **G-FIRST** | fired by the timer; `4 of 4` sources; every asset downloaded at its SHA-256 | trigger `live-records.timer`; `4 of 4`; `5` of `5` assets | **PASS** |
| **G-UNTOUCHED**, a report | `MainPID` and `NRestarts` the same at both reads | the same for `6` of `6` units: `adv3-bot` `2495523`, `liq-guard` `2495552`, `wx1-paper` `2953409`, `gf1-bot` `1943428`, `wx2-bot` `2629106`, `km1-bot` `1583591`; `NRestarts` `0` in each | **the same** |

The gates count; none has a decimal figure to quote. No threshold was touched.

**§1.4's row the run took:** `G-FIRST PASS` — the service runs on, and the Architect audits from its assets. B-AGAIN and B-STOP were not needed and did not run.

## 5. Validation

| V | what | read | asserted |
|---|---|---|---|
| V1 | §0.0, §0.1's script | `ready=1`; five lines, each file at §0.1's lines, bytes and SHA-256 | the hashes by the script's asserts; the lines and bytes compared by the Executor |
| V2 | the three self-tests | `60 checks`; `67 of 67 checks`; `20 checks of the exporter`, `live exit=0` | asserted |
| V3 | `I0 fingerprint` | `rows 116: frozen 113 of 113 equal, tracked 2, reported 1`; anchors `6 of 6`, `4` re-derived | asserted |
| V4 | §0.3, §0.5 | the nine host conditions; `NUMBER PASS - 2 of 2`; no ref | the number by the instrument; the hosts' figures compared by the Executor |
| V5 | §3.1 | §0.1's five hashes; three files, `23`, `14` and `1170` lines, each `0` removed; pull request #84 | compared by the Executor |
| V6 | §3.3, §3.4 | three P- lines PASS; `G-INSTALL PASS: 4 of 4`; `B-DEPLOY END exit=0` | asserted |
| V7 | §3.5 | `G-FIRST PASS: 4 of 4 sources`; `FIRST END exit=0`, at its second read | asserted |
| V8 | the masks | quoted whole in §2.2; `a bot token`, `a private key` and `telegram-token` `0` in GF1's, WX2's and KM1's; WX1's has no masks and prints `None` — its record is read for a token's and a private key's form, and one found would have stopped it | recorded, not asserted |
| V9 | §3.6 | the units above; the refs the branch and one tag | read |
| V10 | §9 | `RECLAIM PASS`; `tz84-work exit=1`; the worktree list the two of map §3 (§7 below) | asserted by `reclaim`; the list compared by the Executor |

**The days missing, as the instrument names them:** WX2's journal of 2026-12-22, the day before its first, as TZ §1.2 provides; WX1's first `21` hours of 2026-12-21, before its recorder's first file. **Named and left:** WX2's `account.json` and `eyes/`, KM1's `series.json`.

## 6. What could not be implemented as written

1. **§3.1's commit carries a second `-m`, a `Co-Authored-By: Claude Code` trailer, and the pull request was made with `--body` beside `--fill`**, its text naming the TZ and Claude Code: the session's own rules ask for the attribution. The files, the title and the branch are the TZ's.
2. **Map §0 was not read whole before the run began.** The Executor had read its revision, its anchors and the head of its table, with every other row and item the header names; the instrument checked all `116` rows. The rest of §0, its account of the files, was read after G-FIRST and before this report. Nothing in it bears on a step taken.
3. **Reads beyond the text, each changing nothing:** before B-RECLAIM-SCRATCH, the names, sizes and times in the one directory `scratch` named earlier, and the host's open files, to see that nothing used it; while the first run was awaited and after it, `systemctl show` of this TZ's own two units, its `service.log` and a listing of `/var/lib/live-records`; by `gh api`, the text of pull request #83, for its form, and the new Release's record, whose digests §3 compares.
4. **`first`'s first read, at 22:29:39 UTC, printed `NOT YET`**: the run was sending its ledger in that second. The block's own second read passed.

The permission classifier refused nothing, and no block was the Boss's. No line of a record was printed.

## 7. Reclaim (TZ §9)

The service stays: `/root/live-records-svc/`, `/var/lib/live-records/` and its two units.

**B-RECLAIM**, whole and unfiltered:

```
Wed Dec 23 10:32:38 PM UTC 2026
[2026-12-23T22:32:38Z] reclaim: 5965 report tokens; forensic store holds 4114 files; the Release live-records-2026-12 proved 0 assets
[2026-12-23T22:32:38Z] reclaim: /root/tz84-work/wt skipped: no file but its HEAD's, and HEAD 0e1b478cd41a5afcfe3e13b9451342ed952fdd6e is its upstream's
[2026-12-23T22:32:38Z] R copied a2a415f08b25151bf65f02010fd4971ba89405b90895e56c72295380f573be23 /root/btc-forensics/tz84-work--logs--00-ready.log
[2026-12-23T22:32:38Z] R copied e9d3fbbd7da3517386a5ca5fe454c1633dcae1ecfaa5fa70a8c9a877562601a0 /root/btc-forensics/tz84-work--logs--01-selftest-live.log
[2026-12-23T22:32:38Z] R copied dc81128f8098366dfe939696bb871d067d4ebf1db81a209d3aad98d72a5d21ea /root/btc-forensics/tz84-work--logs--01-selftest.log
[2026-12-23T22:32:38Z] R copied 6610d4210d6da09fb523aaa2abcb212adb2dd3e2d26c264e4e866510a2081fe5 /root/btc-forensics/tz84-work--logs--01-stage.log
[2026-12-23T22:32:38Z] R copied 550bca12cc284b2bdfc7976e0ad14e4085dba4ed5b867cb172f64eb4eca4f448 /root/btc-forensics/tz84-work--logs--02-fingerprint.log
[2026-12-23T22:32:38Z] R copied 9e1a556f51e3b9182fd61138d247e37a348fbfcccbec1149cf4415dd281aad0a /root/btc-forensics/tz84-work--logs--03-host-gate.log
[2026-12-23T22:32:38Z] R copied bf4dafec397432f1d12827cdf99899f6d22033c1cd40618e57532ecd85e0933b /root/btc-forensics/tz84-work--logs--03-kalshi-host.log
[2026-12-23T22:32:38Z] R copied 0fea0b097334eb90a4a104f5decb77eb58656bcd89412ef37efc4344bb91a471 /root/btc-forensics/tz84-work--logs--05-number.log
[2026-12-23T22:32:38Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz84-work--logs--05-refs.log
[2026-12-23T22:32:38Z] R copied 102e65db6b671ca713a9eb6e2b2d6010b1ef580ee73d6eab948fef5c50a24410 /root/btc-forensics/tz84-work--logs--31-branch.log
[2026-12-23T22:32:38Z] R copied 3e1e7eb308e3fe253ba712b058f53487ed0b3b01f4b09f7c5c5cb8d76d2bd955 /root/btc-forensics/tz84-work--logs--31-pr.log
[2026-12-23T22:32:38Z] R copied 4467aeee733f2145df86ba51e840217cf7cae456c776b0d58f13e92243117726 /root/btc-forensics/tz84-work--logs--32-reclaim-scratch.log
[2026-12-23T22:32:38Z] R copied 2937c391d3b82848fce0c572182e6e352d2f6fae0becf94968804c7fda3d3b21 /root/btc-forensics/tz84-work--logs--32-scratch.log
[2026-12-23T22:32:38Z] R copied eac664f7e1758346229c8e7f9656b8dba0d93a175804c0f58446667cf7684aeb /root/btc-forensics/tz84-work--logs--33-probe.log
[2026-12-23T22:32:38Z] R copied 2ab0378ee60e83a2efa1252e534e7e642f8814061cbd7a1918d2faa2922ff243 /root/btc-forensics/tz84-work--logs--34-deploy.log
[2026-12-23T22:32:38Z] R copied 3af8c806c751ca9374c60ed3f7b42e0b99ec6ad3e34b07e1a4ca2427cc8faa35 /root/btc-forensics/tz84-work--logs--35-first.log
[2026-12-23T22:32:38Z] R copied e063759ff2a300b52dace4bcb8c97d76824a5cb63588b00e84af587747132e09 /root/btc-forensics/tz84-work--logs--36-host.log
[2026-12-23T22:32:38Z] R copied 35d7f29df95e57ba81d97143e90b51f1824128ba4ee27bc43767c965541365e6 /root/btc-forensics/tz84-work--logs--36-refs.log
[2026-12-23T22:32:38Z] R copied 8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332 /root/btc-forensics/tz84-work--stage--deploy--systemd--live-records.service
[2026-12-23T22:32:38Z] R copied 8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db /root/btc-forensics/tz84-work--stage--deploy--systemd--live-records.timer
[2026-12-23T22:32:38Z] R copied 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 /root/btc-forensics/tz84-work--stage--research--tz27-pairbook-archive.py
[2026-12-23T22:32:38Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz84-work--stage--research--tz56-k0-favourite.py
[2026-12-23T22:32:38Z] R copied 332d304d56223a3de7e9b7c8e860dd6f2c1a1c088013030095ef0de3cfa93543 /root/btc-forensics/tz84-work--stage--research--tz84-live-records.py
[2026-12-23T22:32:38Z] RECLAIM PASS: 24 files considered, 23 named by a report, 0 kept by name, 23 copied, 0 already held, 0 left to the Release live-records-2026-12 that holds them; forensic store 4114 -> 4137 files
reclaim exit=0
```

**B-RECLAIM-OWN**, whole:

```
Wed Dec 23 10:32:42 PM UTC 2026
tz84-work exit=1
/root/btc-5m-twap       31a1926 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
